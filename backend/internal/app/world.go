package app

import (
	"context"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"slices"
	"time"

	"github.com/jackc/pgx/v5"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
	"github.com/spushjo/yourpipe/backend/internal/form"
)

type Reading struct {
	ID       string      `json:"id"`
	Day      day.Date    `json:"day"`
	FileID   string      `json:"file_id"`
	FileName string      `json:"file_name"`
	Seq      int64       `json:"-"`
	Line     int         `json:"line"`
	Values   calc.Values `json:"values"`
	Status   []string    `json:"status"`
	At       time.Time   `json:"at"`
	Person   string      `json:"person"`
}

// Entry is what a person did to a day: typed it, kept the typed value against a file's, or let the file's count.
type Entry struct {
	ID     string       `json:"id"`
	Day    day.Date     `json:"day"`
	Kind   string       `json:"kind"`
	Values *calc.Values `json:"values"`
	Reason string       `json:"reason"`
	Seen   []string     `json:"-"`
	At     time.Time    `json:"at"`
	Person string       `json:"person"`
}

type Answer struct {
	Day    day.Date    `json:"day"`
	Check  string      `json:"check"`
	Values calc.Values `json:"-"`
	Note   string      `json:"note"`
	At     time.Time   `json:"at"`
	Person string      `json:"person"`
}

type Move struct {
	Month  day.Month
	Last   day.Date
	Reason string
}

// Origin of a day of a closed period, as it was when it was closed.
type Origin struct {
	Reading *Reading `json:"reading,omitempty"`
	Entry   *Entry   `json:"entry,omitempty"`
}

type Closed struct {
	ID            string
	Month         day.Month
	Version       int
	S             calc.Statement
	Origins       map[day.Date]Origin
	MovedFrom     day.Date
	MovedReason   string
	OpeningSource string
	Fingerprint   string
	At            time.Time
	Person        string
}

type Mark struct {
	ID     string    `json:"id"`
	Kind   string    `json:"kind"`
	Day    day.Date  `json:"day"`
	Reason string    `json:"reason"`
	At     time.Time `json:"at"`
	Person string    `json:"person"`
}

type Journal struct {
	ID             string
	Month          day.Month
	StatementID    string
	Number         int
	Replaces       string
	ReplacesSentOn day.Date
	Head           form.Head
	At             time.Time
	MadeOn         day.Date
	State          string // making, ready, failed
	Notes          []string
	Marks          []Mark // those that stand, the oldest first
}

func (j Journal) given() bool { return len(j.Marks) > 0 }
func (j Journal) last() string {
	if len(j.Marks) == 0 {
		return ""
	}
	return j.Marks[len(j.Marks)-1].Kind
}

// World is everything known about one meter. All figures are made from it, each time.
type World struct {
	Now      time.Time
	Today    day.Date
	Head     form.Head
	Meter    string
	Building string
	Closing  int
	Due      int

	OpeningDay    day.Date
	Opening       calc.Sums
	OpeningSource string
	ClosedSystem  bool

	Readings map[day.Date][]Reading // the one uploaded last is last
	Entries  map[day.Date][]Entry
	Answers  []Answer
	Moves    []Move
	Closed   map[day.Month][]Closed
	Journals map[day.Month][]Journal

	Known map[day.Date]calc.Known
	lives map[day.Month]calc.Statement
}

func (a *App) world(ctx context.Context, tx Tx) (*World, error) {
	now, err := a.now(ctx, tx)
	if err != nil {
		return nil, err
	}
	org := a.scope.Organisation
	w := &World{Now: now, Today: onDay(now), Readings: map[day.Date][]Reading{}, Entries: map[day.Date][]Entry{}, Closed: map[day.Month][]Closed{},
		Journals: map[day.Month][]Journal{}, Known: map[day.Date]calc.Known{}, lives: map[day.Month]calc.Statement{}}
	var closed *bool
	h := &w.Head
	err = tx.QueryRow(ctx, `select m.id::text, b.id::text, o.name, b.address, b.street, b.phone, b.contract, b.responsible, b.identifier, b.settings, b.closing_day, b.due_day,
		m.model, m.serial, m.opening_day, m.opening, m.opening_source, m.closed_system
		from yp.meter m join yp.building b on b.id = m.building_id and b.organisation_id = m.organisation_id join yp.organisation o on o.organisation_id = m.organisation_id
		where m.organisation_id = $1 order by m.id limit 1`, org).Scan(&w.Meter, &w.Building, &h.Organisation, &h.Address, &h.Street, &h.Phone, &h.Contract, &h.Responsible,
		&h.Identifier, &h.Settings, &w.Closing, &w.Due, &h.Model, &h.Serial, &w.OpeningDay, &w.Opening, &w.OpeningSource, &closed)
	if noRows(err) {
		return nil, notFound
	}
	if err != nil {
		return nil, err
	}
	w.ClosedSystem = closed != nil && *closed

	args := []any{org, w.Meter}
	readings, err := collect(ctx, tx, `select r.id::text, r.day, r.file_id::text, f.name, f.seq, r.line, r.values, r.status, f.at, f.person
		from yp.reading r join yp.file f on f.id = r.file_id and f.organisation_id = r.organisation_id where r.organisation_id = $1 and r.meter_id = $2 order by f.seq`, args,
		func(r pgx.Rows) (x Reading, err error) {
			err = r.Scan(&x.ID, &x.Day, &x.FileID, &x.FileName, &x.Seq, &x.Line, &x.Values, &x.Status, &x.At, &x.Person)
			return
		})
	if err != nil {
		return nil, err
	}
	for _, r := range readings {
		w.Readings[r.Day] = append(w.Readings[r.Day], r)
	}
	entries, err := collect(ctx, tx, `select id::text, day, kind, values, reason, seen, at, person from yp.entry where organisation_id = $1 and meter_id = $2 order by n`, args,
		func(r pgx.Rows) (x Entry, err error) {
			err = r.Scan(&x.ID, &x.Day, &x.Kind, &x.Values, &x.Reason, &x.Seen, &x.At, &x.Person)
			return
		})
	if err != nil {
		return nil, err
	}
	for _, e := range entries {
		w.Entries[e.Day] = append(w.Entries[e.Day], e)
	}
	if w.Answers, err = collect(ctx, tx, `select day, check_name, values, note, at, person from yp.answer where organisation_id = $1 and meter_id = $2 order by at`, args,
		func(r pgx.Rows) (x Answer, err error) {
			err = r.Scan(&x.Day, &x.Check, &x.Values, &x.Note, &x.At, &x.Person)
			return
		}); err != nil {
		return nil, err
	}
	if w.Moves, err = collect(ctx, tx, `select month, last_day, reason from yp.moved_end where organisation_id = $1 and meter_id = $2 order by n`, args,
		func(r pgx.Rows) (x Move, err error) { err = r.Scan(&x.Month, &x.Last, &x.Reason); return }); err != nil {
		return nil, err
	}
	statements, err := collect(ctx, tx, `select id::text, month, version, figures, origins, moved_from, moved_reason, opening_source, fingerprint, at, person
		from yp.statement where organisation_id = $1 and meter_id = $2 order by month, version`, args,
		func(r pgx.Rows) (x Closed, err error) {
			err = r.Scan(&x.ID, &x.Month, &x.Version, &x.S, &x.Origins, &x.MovedFrom, &x.MovedReason, &x.OpeningSource, &x.Fingerprint, &x.At, &x.Person)
			return
		})
	if err != nil {
		return nil, err
	}
	for _, s := range statements {
		w.Closed[s.Month] = append(w.Closed[s.Month], s)
	}
	marks := map[string][]Mark{}
	if _, err = collect(ctx, tx, `select journal_id::text, id::text, kind, day, reason, at, person from yp.mark where organisation_id = $1 order by n`, args[:1],
		func(r pgx.Rows) (x struct{}, err error) {
			var j string
			var m Mark
			err = r.Scan(&j, &m.ID, &m.Kind, &m.Day, &m.Reason, &m.At, &m.Person)
			if m.Kind != "undone" {
				marks[j] = append(marks[j], m)
			} else if n := len(marks[j]); n > 0 {
				marks[j] = marks[j][:n-1]
			}
			return
		}); err != nil {
		return nil, err
	}
	journals, err := collect(ctx, tx, `select j.id::text, j.month, j.statement_id::text, j.number, coalesce(j.replaces::text, ''), j.replaces_sent_on, j.head, j.at, j.made_on, s.state,
		coalesce(f.notes, '[]') from yp.journal j join yp.journal_state s on s.journal_id = j.id and s.organisation_id = j.organisation_id
		left join yp.journal_file f on f.journal_id = j.id and f.organisation_id = j.organisation_id
		where j.organisation_id = $1 and j.meter_id = $2 order by j.n`, args,
		func(r pgx.Rows) (x Journal, err error) {
			err = r.Scan(&x.ID, &x.Month, &x.StatementID, &x.Number, &x.Replaces, &x.ReplacesSentOn, &x.Head, &x.At, &x.MadeOn, &x.State, &x.Notes)
			return
		})
	if err != nil {
		return nil, err
	}
	for _, j := range journals {
		j.Marks = marks[j.ID]
		w.Journals[j.Month] = append(w.Journals[j.Month], j)
	}

	for d := range w.Readings {
		w.know(d)
	}
	for d := range w.Entries {
		w.know(d)
	}
	return w, nil
}

func (w *World) know(d day.Date) {
	c := w.counted(d)
	switch {
	case c.Entry != nil:
		w.Known[d] = calc.Known{Values: *c.Entry.Values, Source: calc.Typed}
	case c.Reading != nil:
		w.Known[d] = calc.Known{Values: c.Reading.Values, Source: calc.Read, Status: c.Reading.Status}
	}
}

// Counted says which value of a day counts, and which value of a file waits for a choice.
type Counted struct {
	Origin
	Offer *Reading
}

func (w *World) counted(d day.Date) Counted {
	var file *Reading
	if all := w.Readings[d]; len(all) > 0 {
		file = &all[len(all)-1]
	}
	entries := w.Entries[d]
	if len(entries) == 0 || entries[len(entries)-1].Kind == "released" {
		return Counted{Origin: Origin{Reading: file}}
	}
	last := entries[len(entries)-1]
	typed := last
	for i := len(entries) - 1; i >= 0; i-- { // "kept" repeats the values; the person who typed them is the origin
		if entries[i].Kind == "typed" {
			typed = entries[i]
			break
		}
	}
	c := Counted{Origin: Origin{Entry: &typed}}
	if file == nil || file.Values.Equal(*typed.Values) || slices.Contains(last.Seen, file.ID) {
		return c
	}
	for _, r := range w.Readings[d] {
		if slices.Contains(last.Seen, r.ID) && r.Values.Equal(file.Values) {
			return c
		}
	}
	c.Offer = file
	return c
}

// token names the state of a day, so that nobody overwrites what they haven't seen.
func (w *World) token(d day.Date) string {
	t := "-"
	if all := w.Readings[d]; len(all) > 0 {
		t = all[len(all)-1].ID
	}
	if all := w.Entries[d]; len(all) > 0 {
		t += "/" + all[len(all)-1].ID
	}
	return t
}

// Periods

func (w *World) firstMonth() day.Month {
	m := day.MonthOf(w.OpeningDay)
	for m.Closing(w.Closing) <= w.OpeningDay {
		m = m.Add(1)
	}
	return m
}

func (w *World) lastOf(m day.Month) (day.Date, *Move) {
	for i := len(w.Moves) - 1; i >= 0; i-- {
		if x := w.Moves[i]; x.Month == m {
			if x.Last == m.Closing(w.Closing) {
				break
			}
			return x.Last, &x
		}
	}
	return m.Closing(w.Closing), nil
}

func (w *World) firstOf(m day.Month) day.Date {
	if m <= w.firstMonth() {
		return w.OpeningDay.Add(1)
	}
	last, _ := w.lastOf(m.Add(-1))
	return last.Add(1)
}

func (w *World) monthOf(d day.Date) day.Month {
	m := w.firstMonth()
	for {
		if last, _ := w.lastOf(m); d <= last {
			return m
		}
		m = m.Add(1)
	}
}

// months from the first to the one that holds today, or that has readings.
func (w *World) months() []day.Month {
	until := max(w.monthOf(w.Today), w.firstMonth())
	for d := range w.Known {
		until = max(until, w.monthOf(d))
	}
	var out []day.Month
	for m := w.firstMonth(); m <= until; m = m.Add(1) {
		out = append(out, m)
	}
	return out
}

func (w *World) newest(m day.Month) *Closed {
	if all := w.Closed[m]; len(all) > 0 {
		return &all[len(all)-1]
	}
	return nil
}

func (w *World) byID(id string) *Closed {
	for _, all := range w.Closed {
		for i := range all {
			if all[i].ID == id {
				return &all[i]
			}
		}
	}
	return nil
}

// settlements finds the estimated days of earlier closed periods that have a reading now and stand in no other journal.
func (w *World) settlements(m day.Month) []calc.Settlement {
	taken := map[day.Date]bool{}
	for other := range w.Closed {
		if other == m {
			continue
		}
		for _, s := range w.newest(other).S.Settlements {
			for _, d := range s.Days {
				taken[d.Day] = true
			}
		}
	}
	var out []calc.Settlement
	for e := w.firstMonth(); e < m; e = e.Add(1) {
		c := w.newest(e)
		if c == nil {
			break
		}
		// An open period between the two comes first and takes the line.
		between := false
		for x := e.Add(1); x < m; x = x.Add(1) {
			between = between || w.newest(x) == nil
		}
		if between {
			continue
		}
		var days []calc.SettledDay
		for _, d := range c.S.Days {
			if k, ok := w.Known[d.Day]; ok && d.Source == calc.Estimate && !taken[d.Day] {
				days = append(days, calc.SettledDay{Day: d.Day, Estimated: d.Sums(), Measured: calc.FiguresOf(k.Values).Sums()})
			}
		}
		if len(days) > 0 {
			out = append(out, calc.Settle(e, days))
		}
	}
	return out
}

// live makes a period from everything known now, whether it was closed or not.
func (w *World) live(m day.Month) calc.Statement {
	if s, ok := w.lives[m]; ok {
		return s
	}
	last, _ := w.lastOf(m)
	next, _ := w.lastOf(m.Add(1))
	in := calc.Input{Month: m, First: w.firstOf(m), Last: last, From: w.firstOf(m.Add(-1)), To: next, Today: w.Today, Known: w.Known, Opening: w.Opening, Settlements: w.settlements(m)}
	if m > w.firstMonth() {
		if c := w.newest(m.Add(-1)); c != nil {
			in.Opening = c.S.Closing
		} else {
			in.Opening = w.live(m.Add(-1)).Closing
		}
	}
	s := calc.Build(in)
	w.lives[m] = s
	return s
}

func fingerprint(s calc.Statement) string {
	b, _ := json.Marshal(s)
	h := sha256.Sum256(b)
	return hex.EncodeToString(h[:12])
}

// Cause is a reason why a closed period no longer holds.
type Cause struct {
	Kind  string    `json:"kind"` // reading, typed, taken_back, estimate, settlement, opening
	Day   day.Date  `json:"day,omitempty"`
	Month day.Month `json:"month,omitempty"`
	File  *Reading  `json:"file,omitempty"`
	Entry *Entry    `json:"entry,omitempty"`
	Arose day.Date  `json:"arose"`
}

// causes compares the readings of a closed period with what counts now, not its results. A real reading in place of an estimate is none.
func (w *World) causes(m day.Month) []Cause {
	c := w.newest(m)
	if c == nil {
		return nil
	}
	var out []Cause
	changed := func(kind string, d day.Date) {
		o := w.counted(d)
		x := Cause{Kind: kind, Day: d, File: o.Reading, Entry: o.Entry, Arose: w.Today}
		if o.Entry != nil {
			x.Arose = onDay(o.Entry.At)
		} else if entries := w.Entries[d]; len(entries) > 0 {
			x.Arose = onDay(entries[len(entries)-1].At)
		} else if o.Reading != nil {
			x.Arose = onDay(o.Reading.At)
		}
		out = append(out, x)
	}
	frozen := map[day.Date]calc.Values{}
	for _, o := range c.Origins {
		if o.Entry != nil {
			frozen[o.Entry.Day] = *o.Entry.Values
		} else if o.Reading != nil {
			frozen[o.Reading.Day] = o.Reading.Values
		}
	}
	moved := func(d day.Date) bool { k, ok := w.Known[d]; return !ok || !k.Values.Equal(frozen[d]) }
	if prev := w.newest(m.Add(-1)); m > w.firstMonth() && prev != nil && !prev.S.Closing.Equal(c.S.Opening) {
		out = append(out, Cause{Kind: "opening", Month: m.Add(-1), Arose: onDay(prev.At)})
	}
	for _, d := range c.S.Days {
		_, has := w.Known[d.Day]
		switch {
		case d.Real() && moved(d.Day):
			changed("day", d.Day)
		case d.Source == calc.Estimate && !has && slices.ContainsFunc(d.Basis, func(b day.Date) bool { return (b < c.S.First || b > c.S.Last) && moved(b) }):
			changed("estimate", d.Day)
		}
	}
	for _, s := range c.S.Settlements {
		earlier := w.newest(s.Month)
		for _, d := range s.Days {
			i := slices.IndexFunc(earlier.S.Days, func(x calc.Day) bool { return x.Day == d.Day })
			if i < 0 || earlier.S.Days[i].Source != calc.Estimate || moved(d.Day) {
				changed("settlement", d.Day)
			}
		}
	}
	return out
}

func arose(causes []Cause) day.Date {
	d := causes[0].Arose
	for _, c := range causes {
		d = min(d, c.Arose)
	}
	return d
}

// journal helpers

func (w *World) journal(m day.Month) *Journal {
	if all := w.Journals[m]; len(all) > 0 {
		return &all[len(all)-1]
	}
	return nil
}

// given is the last journal of a month that went to the supplier.
func (w *World) given(m day.Month) *Journal {
	all := w.Journals[m]
	for i := len(all) - 1; i >= 0; i-- {
		if all[i].given() {
			return &all[i]
		}
	}
	return nil
}

// asks lists the checks of a day that nobody has answered, and those that are only notes.
func (w *World) asks(d day.Date) (open, notes []calc.Finding) {
	k, ok := w.Known[d]
	if !ok {
		return nil, nil
	}
	for _, f := range calc.Ask(d, k.Values, w.ClosedSystem, w.Known) {
		if f.Level == "note" {
			notes = append(notes, f)
			continue
		}
		if !slices.ContainsFunc(w.Answers, func(a Answer) bool { return a.Day == d && a.Check == f.Check && a.Values.Equal(k.Values) }) {
			open = append(open, f)
		}
	}
	return open, notes
}
