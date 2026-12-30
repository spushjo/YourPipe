package app

import (
	"context"
	"crypto/sha256"
	"encoding/hex"
	"path"
	"slices"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"
	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/archive"
	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

const maxFile = 20 << 20

// Kept is what stays about the reading of a file.
type Kept struct {
	archive.Result
	Before  int                  `json:"before"` // days from before the meter's opening day
	New     int                  `json:"new"`
	Same    int                  `json:"same"`
	Changed int                  `json:"changed"`
	ByMonth map[day.Month][3]int `json:"by_month"` // new, same, changed
}

type FileView struct {
	ID       string        `json:"id"`
	Name     string        `json:"name"`
	At       time.Time     `json:"at"`
	Person   string        `json:"person"`
	State    string        `json:"state"` // accepted, waiting, unwanted
	Waits    string        `json:"waits"`
	Meter    bool          `json:"meter"`
	Kept     Kept          `json:"result"`
	First    day.Date      `json:"first,omitempty"`
	Last     day.Date      `json:"last,omitempty"`
	Days     int           `json:"days"`
	Counting day.Date      `json:"counting"` // the first day the platform counts
	Stale    []StaleView   `json:"stale"`
	Bad      []BadView     `json:"bad"`
	Choose   []day.Date    `json:"choose"`
	Check    []CheckView   `json:"check"`
	Ends     []MissingView `json:"missing"`
	Settled  []SettledView `json:"settled"`
	Months   []MonthView   `json:"months"`
	Address  string        `json:"address"`
	Device   string        `json:"device"`
}

type StaleView struct {
	Month  day.Month       `json:"month"`
	Name   string          `json:"name"`
	Was    decimal.Decimal `json:"was"`
	Now    decimal.Decimal `json:"now"`
	Days   []day.Date      `json:"days"`
	SentOn day.Date        `json:"sent_on"`
	Number int             `json:"number"`
}

type BadView struct {
	archive.Bad
	Has   string    `json:"has"` // what counts for this day now, if anything does
	Month day.Month `json:"month"`
}

type CheckView struct {
	Day   day.Date       `json:"day"`
	Month day.Month      `json:"month"`
	Asks  []calc.Finding `json:"asks"`
}

type MissingView struct {
	Month  day.Month       `json:"month"`
	Name   string          `json:"name"`
	Days   []day.Date      `json:"days"`
	Over   bool            `json:"over"` // the period's last day has come
	NewDay day.Date        `json:"new_day"`
	Heat   decimal.Decimal `json:"heat"`
}

type SettledView struct {
	Month  string          `json:"month"`
	Into   string          `json:"into"`
	Days   []day.Date      `json:"days"`
	Heat   decimal.Decimal `json:"heat"`
	Closed bool            `json:"closed"`
}

type MonthView struct {
	Month   day.Month `json:"month"`
	Name    string    `json:"name"`
	First   day.Date  `json:"first"`
	Last    day.Date  `json:"last"`
	State   string    `json:"state"`
	New     int       `json:"new"`
	Same    int       `json:"same"`
	Changed int       `json:"changed"`
}

type fileRow struct {
	FileView
	seq   int64
	order string
	body  []byte
}

func (a *App) files(ctx context.Context, tx Tx, id string) ([]fileRow, error) {
	return collect(ctx, tx, `select f.id::text, f.name, f.at, f.person, f.seq, s.state, s.waits, s.date_order, s.meter_id is not null, s.result
		from yp.file f join yp.file_state s on s.file_id = f.id and s.organisation_id = f.organisation_id
		where f.organisation_id = $1 and ($2 = '' or f.id::text = $2) order by f.seq desc`, []any{a.scope.Organisation, id},
		func(r pgx.Rows) (x fileRow, err error) {
			err = r.Scan(&x.ID, &x.Name, &x.At, &x.Person, &x.seq, &x.State, &x.Waits, &x.order, &x.Meter, &x.Kept)
			return
		})
}

// Upload stores a file and reads it. The same file again changes nothing and leads to the one that is there.
func (a *App) Upload(ctx context.Context, id, name string, body []byte) (string, bool, error) {
	if !validID(id) {
		return "", false, refuse("invalid", "Не хватает номера запроса.")
	}
	if len(body) > maxFile {
		return "", false, refuse("too_large", "Файл больше 20 МБ. Архив за год занимает меньше 1 МБ: проверьте, тот ли это файл.")
	}
	if len(body) == 0 {
		return "", false, refuse("empty", "Файл пустой.")
	}
	name = path.Base(strings.ReplaceAll(name, `\`, "/"))
	sum := sha256.Sum256(body)
	sha := hex.EncodeToString(sum[:])
	repeat := false
	err := a.change(ctx, func(tx Tx, w *World) error {
		var old, state, oldSha string
		err := tx.QueryRow(ctx, `select f.id::text, s.state, f.sha from yp.file f join yp.file_state s on s.file_id = f.id and s.organisation_id = f.organisation_id
			where f.organisation_id = $1 and (f.sha = $2 or f.id = $3) order by f.sha = $2 desc limit 1`, a.scope.Organisation, sha, id).Scan(&old, &state, &oldSha)
		if err == nil {
			if oldSha != sha {
				return notFound
			}
			repeat, id = old != id, old
			if state != "unwanted" && state != "waiting" {
				return nil
			}
			return a.read(ctx, tx, w, old, "")
		}
		if !noRows(err) {
			return err
		}
		tag, err := tx.Exec(ctx, `insert into yp.file (id, organisation_id, name, sha, body, at, person) values ($1,$2,$3,$4,$5,$6,$7) on conflict (id) do nothing`,
			id, a.scope.Organisation, name, sha, body, w.Now, a.scope.Person)
		if err != nil {
			return err
		}
		if tag.RowsAffected() == 0 {
			return notFound
		}
		if _, err := tx.Exec(ctx, `insert into yp.file_state (file_id, organisation_id, state) values ($1,$2,'waiting')`, id, a.scope.Organisation); err != nil {
			return err
		}
		return a.read(ctx, tx, w, id, "")
	})
	return id, repeat, err
}

// read takes a file whole or leaves it waiting.
func (a *App) read(ctx context.Context, tx Tx, w *World, id, order string) error {
	var body []byte
	var at time.Time
	var state, before string
	err := tx.QueryRow(ctx, `select f.body, f.at, s.state, s.date_order from yp.file f join yp.file_state s on s.file_id = f.id and s.organisation_id = f.organisation_id
		where f.id = $1 and f.organisation_id = $2`, id, a.scope.Organisation).Scan(&body, &at, &state, &before)
	if noRows(err) {
		return notFound
	}
	if err != nil {
		return err
	}
	if state == "accepted" {
		return nil
	}
	if order == "" {
		order = before
	}
	res := Kept{Result: archive.Read(body, order, onDay(at)), ByMonth: map[day.Month][3]int{}}
	var meter *string
	if res.Serial != "" && res.Serial == w.Head.Serial {
		meter = &w.Meter
	}
	waits := res.Waits
	if res.Serial != "" && meter == nil {
		waits = "unknown_meter" // the right meter comes first
	}
	state = "waiting"
	if waits == "" {
		state = "accepted"
		var lines []archive.Line
		for _, l := range res.Lines {
			if l.Day <= w.OpeningDay {
				res.Before++
				continue
			}
			lines = append(lines, l)
			kind := 0
			if k, ok := w.Known[l.Day]; ok && k.Values.Equal(l.Values) {
				kind = 1
				res.Same++
			} else if ok {
				kind = 2
				res.Changed++
			} else {
				res.New++
			}
			n := res.ByMonth[w.monthOf(l.Day)]
			n[kind]++
			res.ByMonth[w.monthOf(l.Day)] = n
			if _, err := tx.Exec(ctx, `insert into yp.reading (id, organisation_id, meter_id, day, file_id, line, values, status) values ($1,$2,$3,$4,$5,$6,$7::jsonb,$8::jsonb)`,
				newID(), a.scope.Organisation, w.Meter, string(l.Day), id, l.No, toJSON(l.Values), toJSON(l.Status)); err != nil {
				return err
			}
		}
		res.Lines = lines
	}
	_, err = tx.Exec(ctx, `update yp.file_state set state = $1, waits = $2, date_order = $3, meter_id = $4, result = $5::jsonb where file_id = $6 and organisation_id = $7`,
		state, waits, order, meter, toJSON(res), id, a.scope.Organisation)
	return err
}

// FileAction reads again, reads with the chosen order of day and month, or puts a waiting file aside.
func (a *App) FileAction(ctx context.Context, id, action, order string) error {
	if !validID(id) {
		return notFound
	}
	return a.change(ctx, func(tx Tx, w *World) error {
		switch action {
		case "read":
			if order != "" && order != archive.DayFirst && order != archive.MonthFirst {
				return refuse("invalid", "Неизвестный порядок даты.")
			}
			return a.read(ctx, tx, w, id, order)
		case "unwanted":
			tag, err := tx.Exec(ctx, `update yp.file_state set state = 'unwanted' where file_id = $1 and organisation_id = $2 and state = 'waiting'`, id, a.scope.Organisation)
			if err == nil && tag.RowsAffected() == 0 {
				return notFound
			}
			return err
		}
		return refuse("invalid", "Неизвестное действие.")
	})
}

func (a *App) FileList(ctx context.Context) ([]FileView, error) {
	out := []FileView{}
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		rows, err := a.files(ctx, tx, "")
		for _, r := range rows {
			w.effects(&r)
			r.Kept.Lines, r.Kept.Head = nil, nil
			out = append(out, r.FileView)
		}
		return err
	})
	return out, err
}

func (a *App) File(ctx context.Context, id string) (*FileView, error) {
	if !validID(id) {
		return nil, notFound
	}
	var v *FileView
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		rows, err := a.files(ctx, tx, id)
		if err != nil {
			return err
		}
		if len(rows) == 0 {
			return notFound
		}
		w.effects(&rows[0])
		v = &rows[0].FileView
		return nil
	})
	return v, err
}

func (a *App) FileBody(ctx context.Context, id string) (name string, body []byte, err error) {
	if !validID(id) {
		return "", nil, notFound
	}
	err = a.tx(ctx, func(tx Tx) error {
		err := tx.QueryRow(ctx, `select name, body from yp.file where id = $1 and organisation_id = $2`, id, a.scope.Organisation).Scan(&name, &body)
		if noRows(err) {
			return notFound
		}
		return err
	})
	return
}

// effects says what a file means for the journals, as things stand now.
func (w *World) effects(f *fileRow) {
	f.Counting, f.Address, f.Device = w.OpeningDay.Add(1), w.Head.Street, w.Head.Model
	f.Stale, f.Bad, f.Choose, f.Check, f.Ends, f.Settled, f.Months = []StaleView{}, []BadView{}, []day.Date{}, []CheckView{}, []MissingView{}, []SettledView{}, []MonthView{}
	if f.State != "accepted" {
		return
	}
	lines := f.Kept.Lines
	for _, l := range lines {
		if f.First == "" || l.Day < f.First {
			f.First = l.Day
		}
		f.Last = max(f.Last, l.Day)
	}
	f.Days = len(lines)
	months := w.months()
	touched := map[day.Month]bool{}
	for m := range f.Kept.ByMonth {
		touched[m] = true
	}
	for _, b := range f.Kept.Bad {
		if b.Day != "" && b.Day <= w.OpeningDay {
			continue
		}
		v := BadView{Bad: b}
		if b.Day != "" {
			v.Month = w.monthOf(b.Day)
			if k, ok := w.Known[b.Day]; ok {
				v.Has = k.Source
			}
			if slices.Contains(months, v.Month) {
				touched[v.Month] = true
			} else {
				v.Month = ""
			}
		}
		f.Bad = append(f.Bad, v)
	}
	mine := map[day.Date]bool{}
	for _, l := range lines {
		mine[l.Day] = true
		if o := w.counted(l.Day).Offer; o != nil && o.FileID == f.ID {
			f.Choose = append(f.Choose, l.Day)
		}
		if open, _ := w.asks(l.Day); len(open) > 0 {
			f.Check = append(f.Check, CheckView{l.Day, w.monthOf(l.Day), open})
		}
	}
	slices.Sort(f.Choose)
	slices.Reverse(months)
	for _, m := range months {
		s := w.live(m)
		if touched[m] {
			n := f.Kept.ByMonth[m]
			f.Months = append(f.Months, MonthView{m, title(m.RU()), s.First, s.Last, w.state(m), n[0], n[1], n[2]})
		}
		if causes := w.causes(m); len(causes) > 0 && slices.ContainsFunc(causes, func(c Cause) bool { return c.File != nil && c.File.FileID == f.ID }) {
			v := StaleView{Month: m, Name: title(m.RU()), Was: w.newest(m).S.PeriodHeat, Now: s.PeriodHeat, Number: w.nextNumber(m), Days: []day.Date{}}
			for _, c := range causes {
				if c.Day != "" {
					v.Days = append(v.Days, c.Day)
				}
			}
			if g := w.given(m); g != nil {
				v.SentOn = g.Marks[0].Day
			}
			f.Stale = append(f.Stale, v)
		}
		if w.newest(m) == nil && touched[m] {
			v := MissingView{Month: m, Name: title(m.RU()), Over: w.Today >= s.Last, NewDay: s.Last.Add(1), Days: []day.Date{}, Heat: s.EstimatedHeat}
			for _, d := range s.Days {
				if d.Source == calc.Estimate || d.Source == calc.Missing {
					v.Days = append(v.Days, d.Day)
				}
			}
			if len(v.Days) > 0 {
				f.Ends = append(f.Ends, v)
			}
		}
		for _, x := range w.shown(m).Settlements {
			v := SettledView{Month: x.Month.RU(), Into: m.RU(), Heat: x.Difference.Heat, Closed: w.newest(m) != nil}
			for _, d := range x.Days {
				if mine[d.Day] {
					v.Days = append(v.Days, d.Day)
				}
			}
			if len(v.Days) > 0 {
				f.Settled = append(f.Settled, v)
			}
		}
	}
}

// badLine finds the newest refused line for a day that has no value yet.
func (a *App) badLine(ctx context.Context, tx Tx, w *World, d day.Date) (*BadLine, error) {
	if _, ok := w.Known[d]; ok {
		return nil, nil
	}
	rows, err := a.files(ctx, tx, "")
	if err != nil {
		return nil, err
	}
	names := map[string]string{"Наработка": "hours_worked", "Q1_под": "heat", "V1_под": "supply_volume", "V1_обр": "return_volume", "T1_под": "supply_temperature", "T1_обр": "return_temperature"}
	for _, f := range rows {
		if f.State != "accepted" {
			continue
		}
		for _, b := range f.Kept.Bad {
			if b.Day != d || b.Reason == "day_twice" {
				continue
			}
			v := &BadLine{File: f.Name, FileID: f.ID, Line: b.No, Title: b.Title, Got: b.Got, Reason: b.Reason, Values: map[string]string{}}
			if len(f.Kept.Head) > 1 {
				for i, t := range f.Kept.Head[1] {
					if name, ok := names[t]; ok && i < len(b.Cells) && i != b.Column && typedNumber.MatchString(b.Cells[i]) {
						v.Values[name] = b.Cells[i]
						delete(names, t)
					}
				}
			}
			return v, nil
		}
	}
	return nil, nil
}
