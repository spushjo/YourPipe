package app

import (
	"context"
	"fmt"
	"slices"
	"strings"

	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
	"github.com/spushjo/yourpipe/backend/internal/form"
)

// Blocker keeps a period open. Info is said before closing and stops nothing.
type Blocker struct {
	Kind  string     `json:"kind"`
	Text  string     `json:"text"`
	Days  []day.Date `json:"days,omitempty"`
	Month day.Month  `json:"month,omitempty"`
}

type PerDay struct {
	Heat    decimal.Decimal     `json:"heat"`
	Month   string              `json:"month,omitempty"`
	Other   decimal.NullDecimal `json:"other"`
	Percent decimal.NullDecimal `json:"percent"`
}

type JournalView struct {
	ID             string   `json:"id"`
	Number         int      `json:"number"`
	MadeOn         day.Date `json:"made_on"`
	ReplacesSentOn day.Date `json:"replaces_sent_on"`
	State          string   `json:"state"` // making, ready, failed, sent, accepted, returned
	Heat           string   `json:"heat"`
	Marks          []Mark   `json:"marks"`
	Notes          []string `json:"notes"`
	CanUndo        bool     `json:"can_undo"`
	Current        bool     `json:"current"`
	Missing        []string `json:"missing"` // contract data the paper leaves empty
	SentFrom       day.Date `json:"sent_from"`
	SentTo         day.Date `json:"sent_to"`
}

type Correction struct {
	Causes   []Cause        `json:"causes"`
	Was      calc.Statement `json:"was"`
	Now      calc.Statement `json:"now"`
	Number   int            `json:"number"`
	SentOn   day.Date       `json:"sent_on"`
	Forced   bool           `json:"forced"` // false: only an estimate was replaced and nothing was handed over yet
	Later    []string       `json:"later"`  // closed periods that have to follow
	Blockers []Blocker      `json:"blockers"`
}

type DayFlags struct {
	Choose bool           `json:"choose"`
	Asks   []calc.Finding `json:"asks"`
	Notes  []calc.Finding `json:"notes"`
	Late   bool           `json:"late"` // a reading came after closing and replaces an estimate
}

type MoveView struct {
	From   day.Date `json:"from,omitempty"`
	Reason string   `json:"reason,omitempty"`
	Min    day.Date `json:"min"`
	Max    day.Date `json:"max"`
	Next   string   `json:"next"`
	NextTo day.Date `json:"next_to"`
	Can    bool     `json:"can"`
}

type PeriodView struct {
	Month       day.Month             `json:"month"`
	Name        string                `json:"name"`
	State       string                `json:"state"` // running, open, closed, stale
	Today       day.Date              `json:"today"`
	Head        form.Head             `json:"head"`
	Due         day.Date              `json:"due"`
	S           calc.Statement        `json:"statement"`
	Fingerprint string                `json:"fingerprint"`
	Previous    day.Month             `json:"previous,omitempty"`
	Next        day.Month             `json:"next,omitempty"`
	PerDay      PerDay                `json:"per_day"`
	Move        MoveView              `json:"move"`
	Blockers    []Blocker             `json:"blockers"`
	Infos       []Blocker             `json:"infos"`
	Flags       map[day.Date]DayFlags `json:"flags"`
	Correction  *Correction           `json:"correction,omitempty"`
	Journals    []JournalView         `json:"journals"`
	Preliminary bool                  `json:"preliminary"` // the opening readings still depend on an open period
}

func title(s string) string { r := []rune(s); return strings.ToUpper(string(r[:1])) + string(r[1:]) }

func count(n int, one, few, many string) string {
	switch {
	case n%10 == 1 && n%100 != 11:
		return fmt.Sprintf("%d %s", n, one)
	case n%10 >= 2 && n%10 <= 4 && (n%100 < 12 || n%100 > 14):
		return fmt.Sprintf("%d %s", n, few)
	}
	return fmt.Sprintf("%d %s", n, many)
}

func emptyContract(h form.Head) []string {
	out := []string{}
	for _, x := range []struct{ v, name string }{{h.Contract, "номер договора"}, {h.Identifier, "идентификатор"}, {h.Responsible, "ответственное лицо"}} {
		if x.v == "" {
			out = append(out, x.name)
		}
	}
	return out
}

func settledDays(s calc.Statement) []day.Date {
	var out []day.Date
	for _, x := range s.Settlements {
		for _, d := range x.Days {
			out = append(out, d.Day)
		}
	}
	return out
}

func (w *World) offers(m day.Month) []day.Date {
	var out []day.Date
	for _, d := range w.live(m).Days {
		if w.counted(d.Day).Offer != nil {
			out = append(out, d.Day)
		}
	}
	return out
}

// blockers says all at once what keeps a period from being closed, or closed anew.
func (w *World) blockers(m day.Month) []Blocker {
	s := w.live(m)
	out := []Blocker{}
	add := func(kind string, days []day.Date, month day.Month, text string, args ...any) {
		out = append(out, Blocker{kind, fmt.Sprintf(text, args...), days, month})
	}
	if m > w.firstMonth() {
		p := m.Add(-1)
		c, j := w.newest(p), w.journal(p)
		switch {
		case c == nil:
			add("previous", nil, p, "Сначала закройте %s: его показания на конец станут показаниями на начало.", p.RU())
		case len(w.causes(p)) > 0:
			add("previous", nil, p, "%s закрыт, но его показания изменились. Закройте его заново.", title(p.RU()))
		case j != nil && j.last() == "returned":
			add("previous", nil, p, "Журнал за %s вернули. Сделайте его заново и передайте.", p.RU())
		case j != nil && j.Number > 0 && !j.given():
			add("previous", nil, p, "Передайте исправленный журнал № %d за %s и отметьте отправку.", j.Number, p.RU())
		}
		if d := w.offers(p); len(d) > 0 && c != nil {
			add("choose", d, p, "В периоде «%s» введённое вручную отличается от файла. Выберите, что верно.", p.RU())
		}
	}
	var missing, lost []day.Date
	for _, d := range s.Days {
		if d.Source == calc.Missing {
			missing = append(missing, d.Day)
		}
		if d.Real() && d.HoursLost.Decimal.GreaterThan(decimal.NewFromInt(1)) {
			lost = append(lost, d.Day)
		}
	}
	if d := w.offers(m); len(d) > 0 {
		add("choose", d, m, "Введённое вручную отличается от файла. Выберите, что верно.")
	}
	var ask []day.Date
	for _, d := range s.Days {
		if open, _ := w.asks(d.Day); len(open) > 0 {
			ask = append(ask, d.Day)
		}
	}
	if len(ask) > 0 {
		add("check", ask, m, "Похоже на ошибку: %s. Подтвердите значение или исправьте его.", count(len(ask), "день", "дня", "дней"))
	}
	ask = nil
	for _, d := range settledDays(s) {
		if open, _ := w.asks(d); len(open) > 0 {
			ask = append(ask, d)
		}
	}
	if len(ask) > 0 {
		add("check", ask, w.monthOf(ask[0]), "Показания для перерасчёта похожи на ошибку. Подтвердите их или исправьте.")
	}
	if s.TooMany {
		add("too_many", missing, m, "Нет показаний за %s. Рассчитать можно не больше 15: загрузите архив или введите дни вручную.", count(len(missing), "день", "дня", "дней"))
	} else if len(missing) > 0 {
		add("missing", missing, m, "Показаний нет, и рассчитать не из чего. Введите эти дни вручную или загрузите архив.")
	}
	if len(lost) > 0 {
		add("cause", lost, m, "Прибор стоял больше часа. Причину потери часов пробная версия спросить ещё не умеет.")
	}
	if w.Today < s.Last {
		add("not_over", nil, m, "Период идёт до %s. Закрыть его можно с этого дня.", s.Last.RU())
	}
	return out
}

func (w *World) infos(m day.Month) []Blocker {
	s := w.live(m)
	out := []Blocker{}
	var estimated []day.Date
	basis := ""
	for _, d := range s.Days {
		if d.Source == calc.Estimate {
			estimated = append(estimated, d.Day)
			if b := form.List(d.Basis); !strings.Contains(basis, b) {
				if basis != "" {
					basis += "; "
				}
				basis += b
			}
		}
	}
	if len(estimated) > 0 {
		out = append(out, Blocker{Kind: "estimate", Days: estimated, Text: basis})
	}
	for _, x := range s.Settlements {
		out = append(out, Blocker{Kind: "settlement", Month: x.Month, Text: x.Month.RU()})
	}
	if e := emptyContract(w.Head); len(e) > 0 {
		out = append(out, Blocker{Kind: "contract", Text: strings.Join(e, ", ")})
	}
	var notes []day.Date
	for _, d := range s.Days {
		if _, n := w.asks(d.Day); len(n) > 0 {
			notes = append(notes, d.Day)
		}
	}
	if len(notes) > 0 {
		out = append(out, Blocker{Kind: "note", Days: notes, Text: "Подача и обратка расходятся больше чем на 2 %. Это в пределах погрешности, закрытию не мешает."})
	}
	return out
}

func heatPerDay(s calc.Statement) (decimal.Decimal, bool) {
	n := 0
	for _, d := range s.Days {
		if d.Heat.Valid {
			n++
		}
	}
	if n == 0 {
		return decimal.Zero, false
	}
	return s.Totals.Heat.Div(decimal.NewFromInt(int64(n))), true
}

// shown is what a period says about itself: the frozen figures once it is closed.
func (w *World) shown(m day.Month) calc.Statement {
	if c := w.newest(m); c != nil {
		return c.S
	}
	return w.live(m)
}

func (w *World) perDay(m day.Month) PerDay {
	h, ok := heatPerDay(w.shown(m))
	out := PerDay{Heat: h.Round(2)}
	if !ok {
		return out
	}
	for _, other := range []day.Month{m.Add(-12), m.Add(-1)} {
		if other < w.firstMonth() {
			continue
		}
		if o, ok := heatPerDay(w.shown(other)); ok && o.IsPositive() {
			out.Month, out.Other = other.RU(), decimal.NewNullDecimal(o.Round(2))
			out.Percent = decimal.NewNullDecimal(h.Sub(o).Div(o).Shift(2).Round(0))
			break
		}
	}
	return out
}

// optional says whether a closed month may be closed anew only because real readings replaced its estimates.
func (w *World) optional(m day.Month) bool {
	c := w.newest(m)
	if c == nil || w.given(m) != nil || w.newest(m.Add(1)) != nil {
		return false
	}
	return slices.ContainsFunc(c.S.Days, func(d calc.Day) bool { _, ok := w.Known[d.Day]; return ok && d.Source == calc.Estimate })
}

func (w *World) state(m day.Month) string {
	switch {
	case w.newest(m) != nil && len(w.causes(m)) > 0:
		return "stale"
	case w.newest(m) != nil:
		return "closed"
	case w.Today < w.live(m).Last:
		return "running"
	}
	return "open"
}

func (w *World) correction(m day.Month) *Correction {
	causes := w.causes(m)
	if len(causes) == 0 && !w.optional(m) {
		return nil
	}
	x := &Correction{Causes: causes, Was: w.newest(m).S, Now: w.live(m), Number: w.nextNumber(m), Forced: len(causes) > 0, Blockers: w.blockers(m)}
	if g := w.given(m); g != nil {
		x.SentOn = g.Marks[0].Day
	}
	if !x.Was.Closing.Equal(x.Now.Closing) {
		for n := m.Add(1); w.newest(n) != nil; n = n.Add(1) {
			x.Later = append(x.Later, n.RU())
		}
	}
	return x
}

func (w *World) nextNumber(m day.Month) int {
	n := 0
	for _, j := range w.Journals[m] {
		if j.given() {
			n = max(n, j.Number+1)
		}
	}
	return n
}

func (w *World) moveView(m day.Month) MoveView {
	s := w.live(m)
	next, _ := w.lastOf(m.Add(1))
	v := MoveView{Min: max(s.First, next.Add(-34)), Max: min(s.First.Add(33), next.Add(-1)), Next: m.Add(1).RU(), NextTo: next, Can: w.newest(m) == nil}
	if _, move := w.lastOf(m); move != nil {
		v.From, v.Reason = m.Closing(w.Closing), move.Reason
	}
	return v
}

func (w *World) period(m day.Month) (*PeriodView, error) {
	months := w.months()
	at := slices.Index(months, m)
	if at < 0 {
		return nil, notFound
	}
	v := &PeriodView{Month: m, Name: title(m.RU()), State: w.state(m), Today: w.Today, Head: w.Head, S: w.shown(m), PerDay: w.perDay(m), Move: w.moveView(m),
		Fingerprint: fingerprint(w.live(m)), Blockers: []Blocker{}, Infos: []Blocker{}, Flags: map[day.Date]DayFlags{}, Correction: w.correction(m), Journals: []JournalView{}}
	v.Due = m.Closing(w.Due)
	if at > 0 {
		v.Previous = months[at-1]
	}
	if at < len(months)-1 {
		v.Next = months[at+1]
	}
	c := w.newest(m)
	if c == nil {
		v.Blockers, v.Infos = w.blockers(m), w.infos(m)
		v.Preliminary = m > w.firstMonth() && (w.newest(m.Add(-1)) == nil || len(w.causes(m.Add(-1))) > 0)
	} else if c.MovedFrom != "" {
		v.Move.From, v.Move.Reason = c.MovedFrom, c.MovedReason
	}
	for _, d := range v.S.Days {
		open, notes := w.asks(d.Day)
		_, known := w.Known[d.Day]
		f := DayFlags{Choose: w.counted(d.Day).Offer != nil, Asks: open, Notes: notes, Late: c != nil && d.Source == calc.Estimate && known}
		if f.Choose || len(open)+len(notes) > 0 || f.Late {
			v.Flags[d.Day] = f
		}
	}
	all := w.Journals[m]
	for i := len(all) - 1; i >= 0; i-- {
		j := all[i]
		current := i == len(all)-1
		if !current && !j.given() {
			continue // it was replaced before anybody saw it
		}
		x := JournalView{ID: j.ID, Number: j.Number, MadeOn: j.MadeOn, ReplacesSentOn: j.ReplacesSentOn, State: j.State, Marks: j.Marks, Notes: j.Notes, Current: current,
			Missing: emptyContract(j.Head), Heat: w.byID(j.StatementID).S.PeriodHeat.StringFixed(2)}
		if j.given() {
			x.State = j.last()
			x.CanUndo = w.canUndo(m, j, current)
		}
		x.SentFrom, x.SentTo = w.sentWindow(m, j)
		v.Journals = append(v.Journals, x)
	}
	return v, nil
}

func (w *World) canUndo(m day.Month, j Journal, current bool) bool {
	if !current || len(j.Marks) == 0 {
		return false
	}
	if j.last() == "sent" {
		return onDay(j.Marks[0].At) == w.Today
	}
	return true
}

// sentWindow is from the period's last day to today, or to the day before a correction arose.
func (w *World) sentWindow(m day.Month, j Journal) (day.Date, day.Date) {
	from, to := w.byID(j.StatementID).S.Last, w.Today
	if c := w.causes(m); len(c) > 0 {
		to = min(to, arose(c).Add(-1))
	}
	return from, to
}

func (w *World) origins(s calc.Statement) map[day.Date]Origin {
	out := map[day.Date]Origin{}
	add := func(d day.Date) {
		if _, ok := w.Known[d]; ok {
			out[d] = w.counted(d).Origin
		}
	}
	for _, d := range s.Days {
		add(d.Day)
		for _, b := range d.Basis {
			add(b)
		}
	}
	for _, d := range settledDays(s) {
		add(d)
	}
	return out
}

// lock lets one change at a time through for the organisation's meter.
func (a *App) lock(ctx context.Context, tx Tx) error {
	_, err := tx.Exec(ctx, `select pg_advisory_xact_lock(hashtextextended($1, 0))`, a.scope.Organisation)
	return err
}

// change runs f on the state of now, with nobody else changing it.
func (a *App) change(ctx context.Context, f func(tx Tx, w *World) error) error {
	return a.tx(ctx, func(tx Tx) error {
		if err := a.lock(ctx, tx); err != nil {
			return err
		}
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		return f(tx, w)
	})
}

// ClosePeriod freezes a period with the figures the keeper saw, and asks for its journal.
func (a *App) ClosePeriod(ctx context.Context, m day.Month, id, seen string) error {
	if !validID(id) {
		return refuse("invalid", "Не хватает номера запроса.")
	}
	journal := ""
	err := a.change(ctx, func(tx Tx, w *World) error {
		if !slices.Contains(w.months(), m) {
			return notFound
		}
		c := w.newest(m)
		if c != nil && (c.ID == id || c.Fingerprint == seen && w.correction(m) == nil) {
			return nil // a repeat, or somebody closed it with the same figures
		}
		if c != nil && w.correction(m) == nil {
			return conflict("closed", "Период уже закрыли с другими цифрами. Посмотрите их.")
		}
		s := w.live(m)
		if fingerprint(s) != seen {
			return conflict("moved", "Пока вы смотрели, цифры изменились. Период не закрыт: проверьте новые.")
		}
		if b := w.blockers(m); len(b) > 0 {
			return refuse("blocked", "%s", b[0].Text)
		}
		version := 1
		if c != nil {
			version = c.Version + 1
		}
		var movedFrom day.Date
		reason, source := "", ""
		if _, move := w.lastOf(m); move != nil {
			movedFrom, reason = m.Closing(w.Closing), move.Reason
		}
		if m == w.firstMonth() {
			source = w.OpeningSource
		}
		if _, err := tx.Exec(ctx, `insert into yp.statement (id, organisation_id, meter_id, month, version, figures, origins, moved_from, moved_reason, opening_source, fingerprint, at, person)
			values ($1,$2,$3,$4,$5,$6::jsonb,$7::jsonb,$8,$9,$10,$11,$12,$13)`, id, a.scope.Organisation, w.Meter, string(m), version, toJSON(s), toJSON(w.origins(s)),
			string(movedFrom), reason, source, seen, w.Now, a.scope.Person); err != nil {
			return err
		}
		var err error
		journal, err = a.addJournal(ctx, tx, w, m, id, newID())
		return err
	})
	if err == nil && journal != "" {
		a.work <- journal
	}
	return err
}

// MoveEnd gives a period another last day.
func (a *App) MoveEnd(ctx context.Context, m day.Month, last day.Date, reason string) error {
	reason = strings.TrimSpace(reason)
	return a.change(ctx, func(tx Tx, w *World) error {
		if !slices.Contains(w.months(), m) {
			return notFound
		}
		v := w.moveView(m)
		f := &Fault{Status: 422, Code: "invalid", Text: "Проверьте поля.", Fields: map[string]string{}}
		if !v.Can {
			return conflict("closed", "Период уже закрыт, его конец не перенести.")
		}
		if last < v.Min || last > v.Max {
			f.Fields["last"] = fmt.Sprintf("Подходит дата с %s по %s.", v.Min.RU(), v.Max.RU())
		}
		if reason == "" {
			f.Fields["reason"] = "Напишите причину: она встанет в пояснения к журналу."
		}
		if len(f.Fields) > 0 {
			return f
		}
		_, err := tx.Exec(ctx, `insert into yp.moved_end (id, organisation_id, meter_id, month, last_day, reason, at, person) values ($1,$2,$3,$4,$5,$6,$7,$8)`,
			newID(), a.scope.Organisation, w.Meter, string(m), string(last), reason, w.Now, a.scope.Person)
		return err
	})
}
