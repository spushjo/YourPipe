package app

import (
	"context"
	"fmt"
	"regexp"
	"slices"
	"strings"

	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

type DayView struct {
	Day      day.Date       `json:"day"`
	Month    day.Month      `json:"month"`
	Token    string         `json:"token"`
	Now      calc.Day       `json:"now"`    // what counts today
	Frozen   *calc.Day      `json:"frozen"` // what the closed period holds
	Origin   Origin         `json:"origin"` // of what counts today
	Was      Origin         `json:"frozen_origin"`
	Offer    *Reading       `json:"offer"`    // a file's value that waits for a choice
	Readings []Reading      `json:"readings"` // the newest first
	Entries  []Entry        `json:"entries"`
	Answers  []Answer       `json:"answers"`
	Asks     []calc.Finding `json:"asks"`
	Notes    []calc.Finding `json:"notes"`
	Around   []calc.Day     `json:"around"` // the days before and after
	Closed   bool           `json:"closed"`
	CanType  bool           `json:"can_type"`
	BadLine  *BadLine       `json:"bad_line"`
}

// BadLine is a refused line of a file for this day, so that nobody types the good values again.
type BadLine struct {
	File   string            `json:"file"`
	FileID string            `json:"file_id"`
	Line   int               `json:"line"`
	Title  string            `json:"title"`
	Got    string            `json:"got"`
	Reason string            `json:"reason"`
	Values map[string]string `json:"values"`
}

func (w *World) dayNow(d day.Date) calc.Day {
	s := w.live(w.monthOf(d))
	return s.Days[d.Minus(s.First)]
}

func (a *App) Day(ctx context.Context, d day.Date) (*DayView, error) {
	var v *DayView
	err := a.tx(ctx, func(tx Tx) error {
		w, err := a.world(ctx, tx)
		if err != nil {
			return err
		}
		if d <= w.OpeningDay || !slices.Contains(w.months(), w.monthOf(d)) {
			return notFound
		}
		m := w.monthOf(d)
		c := w.counted(d)
		v = &DayView{Day: d, Month: m, Token: w.token(d), Now: w.dayNow(d), Origin: c.Origin, Offer: c.Offer, Readings: slices.Clone(w.Readings[d]), Entries: slices.Clone(w.Entries[d]),
			Answers: []Answer{}, CanType: d <= w.Today, Around: []calc.Day{}}
		slices.Reverse(v.Readings)
		slices.Reverse(v.Entries)
		if v.Readings == nil {
			v.Readings = []Reading{}
		}
		if v.Entries == nil {
			v.Entries = []Entry{}
		}
		v.Asks, v.Notes = w.asks(d)
		for _, x := range w.Answers {
			if k, ok := w.Known[d]; ok && x.Day == d && x.Values.Equal(k.Values) {
				v.Answers = append(v.Answers, x)
			}
		}
		if closed := w.newest(m); closed != nil {
			v.Closed = true
			if i := slices.IndexFunc(closed.S.Days, func(x calc.Day) bool { return x.Day == d }); i >= 0 {
				v.Frozen, v.Was = &closed.S.Days[i], closed.Origins[d]
			}
		}
		for _, x := range []day.Date{d.Add(-2), d.Add(-1), d.Add(1), d.Add(2)} {
			if x > w.OpeningDay && slices.Contains(w.months(), w.monthOf(x)) {
				v.Around = append(v.Around, w.dayNow(x))
			}
		}
		v.BadLine, err = a.badLine(ctx, tx, w, d)
		return err
	})
	return v, err
}

// Typing is what a person writes into the six fields.
type Typing struct {
	Fields map[string]string `json:"fields"`
	Reason string            `json:"reason"`
	Token  string            `json:"token"`
	Note   string            `json:"note"` // the answer to what the checks ask
	Sure   bool              `json:"sure"`
}

var typedNumber = regexp.MustCompile(`^-?\d{1,9}([.,]\d{1,2})?$`)

var fieldExample = map[string]string{"hours_worked": "24", "supply_volume": "272,60", "return_volume": "270,90", "supply_temperature": "75,40", "return_temperature": "66,10", "heat": "2,75"}

func parseTyped(fields map[string]string, strict bool) (calc.Values, map[string]string) {
	var v calc.Values
	wrong := map[string]string{}
	read := func(name string) (decimal.Decimal, bool) {
		s := strings.NewReplacer(" ", "", "\u00a0", "").Replace(strings.TrimSpace(fields[name]))
		if !typedNumber.MatchString(s) {
			if strict || s != "" {
				wrong[name] = "Введите число, например " + fieldExample[name]
			}
			return decimal.Zero, false
		}
		return decimal.RequireFromString(strings.ReplaceAll(s, ",", ".")), true
	}
	v.Hours, _ = read("hours_worked")
	v.Heat, _ = read("heat")
	v.SupplyVolume, _ = read("supply_volume")
	v.ReturnVolume, _ = read("return_volume")
	if t, ok := read("supply_temperature"); ok {
		v.SupplyTemp = decimal.NewNullDecimal(t)
	}
	if t, ok := read("return_temperature"); ok {
		v.ReturnTemp = decimal.NewNullDecimal(t)
	}
	return v, wrong
}

func refusal(f calc.Finding) string {
	switch f.Check {
	case "hours_range":
		return "Часов в сутках от 0 до 24."
	case "negative":
		return "Не может быть меньше 0."
	case "temperature_range":
		return "Температура бывает от 0 до 150 °C."
	}
	return "Этот день ещё не наступил."
}

// Preview says while somebody types what volume and temperatures give as heat.
func (a *App) Preview(fields map[string]string) decimal.NullDecimal {
	v, wrong := parseTyped(fields, false)
	if len(wrong) > 0 || !v.SupplyTemp.Valid || !v.ReturnTemp.Valid || v.SupplyVolume.IsZero() || v.SupplyTemp.Decimal.IsNegative() || v.SupplyTemp.Decimal.GreaterThan(decimal.NewFromInt(150)) {
		return decimal.NullDecimal{}
	}
	h := calc.HeatFrom(v)
	h.Decimal = h.Decimal.Round(2)
	return h
}

func (a *App) TypeDay(ctx context.Context, d day.Date, t Typing) error {
	return a.change(ctx, func(tx Tx, w *World) error {
		if d <= w.OpeningDay {
			return notFound
		}
		v, wrong := parseTyped(t.Fields, true)
		reason := strings.TrimSpace(t.Reason)
		if reason == "" {
			wrong["reason"] = "Напишите, откуда значения: причина встанет в пояснения к журналу."
		}
		if len(wrong) == 0 {
			for _, f := range calc.Refuse(d, w.Today, v) {
				wrong[f.Field] = refusal(f)
			}
		}
		if len(wrong) > 0 {
			return &Fault{Status: 422, Code: "invalid", Text: "Проверьте поля.", Fields: wrong}
		}
		if w.token(d) != t.Token {
			return conflict("moved", "Пока вы вводили, у этого дня появилось другое значение. Ничего не сохранено: посмотрите его.")
		}
		if k, ok := w.Known[d]; ok && k.Values.Equal(v) {
			return refuse("same", "Эти значения уже стоят в журнале, вводить их не нужно.")
		}
		asks := []calc.Finding{}
		for _, f := range calc.Ask(d, v, w.ClosedSystem, w.Known) {
			if f.Level == "ask" {
				asks = append(asks, f)
			}
		}
		note := strings.TrimSpace(t.Note)
		if len(asks) > 0 && (!t.Sure || note == "") {
			f := &Fault{Status: 422, Code: "asks", Text: "Похоже на ошибку. Проверьте значения.", Asks: asks}
			if t.Sure {
				f.Fields = map[string]string{"note": "Напишите, почему значение верное."}
			}
			return f
		}
		if err := a.entry(ctx, tx, w, d, "typed", &v, reason); err != nil {
			return err
		}
		for _, f := range asks {
			if err := a.answer(ctx, tx, w, d, f.Check, v, note); err != nil {
				return err
			}
		}
		return nil
	})
}

func (a *App) entry(ctx context.Context, tx Tx, w *World, d day.Date, kind string, v *calc.Values, reason string) error {
	seen := []string{}
	for _, r := range w.Readings[d] {
		seen = append(seen, r.ID)
	}
	var values *string
	if v != nil {
		s := toJSON(v)
		values = &s
	}
	_, err := tx.Exec(ctx, `insert into yp.entry (id, organisation_id, meter_id, day, kind, values, reason, seen, at, person) values ($1,$2,$3,$4,$5,$6::jsonb,$7,$8::jsonb,$9,$10)`,
		newID(), a.scope.Organisation, w.Meter, string(d), kind, values, reason, toJSON(seen), w.Now, a.scope.Person)
	return err
}

func (a *App) answer(ctx context.Context, tx Tx, w *World, d day.Date, check string, v calc.Values, note string) error {
	_, err := tx.Exec(ctx, `insert into yp.answer (id, organisation_id, meter_id, day, check_name, values, note, at, person) values ($1,$2,$3,$4,$5,$6::jsonb,$7,$8,$9)`,
		newID(), a.scope.Organisation, w.Meter, string(d), check, toJSON(v), note, w.Now, a.scope.Person)
	return err
}

// Confirm answers what the checks ask about a day.
func (a *App) Confirm(ctx context.Context, d day.Date, token, note string) error {
	note = strings.TrimSpace(note)
	return a.change(ctx, func(tx Tx, w *World) error {
		open, _ := w.asks(d)
		if len(open) == 0 {
			return nil
		}
		if w.token(d) != token {
			return conflict("moved", "У этого дня появилось другое значение. Посмотрите его.")
		}
		if note == "" {
			return &Fault{Status: 422, Code: "invalid", Text: "Проверьте поля.", Fields: map[string]string{"note": "Напишите, почему значение верное."}}
		}
		for _, f := range open {
			if err := a.answer(ctx, tx, w, d, f.Check, w.Known[d].Values, note); err != nil {
				return err
			}
		}
		return nil
	})
}

// Choose settles a typed value against a file's; TakeBack removes a typed one.
func (a *App) Choose(ctx context.Context, d day.Date, token, what, reason string) error {
	return a.change(ctx, func(tx Tx, w *World) error {
		c := w.counted(d)
		if w.token(d) != token {
			return conflict("moved", "У этого дня появилось другое значение. Посмотрите его.")
		}
		if c.Entry == nil {
			return conflict("nothing", "Введённого значения уже нет.")
		}
		switch what {
		case "typed":
			if c.Offer == nil {
				return nil
			}
			return a.entry(ctx, tx, w, d, "kept", c.Entry.Values, "оставлено введённое")
		case "file":
			if c.Offer == nil {
				return nil
			}
			return a.entry(ctx, tx, w, d, "released", nil, fmt.Sprintf("взято из файла «%s»", c.Offer.FileName))
		case "take_back":
			if reason = strings.TrimSpace(reason); reason == "" {
				return &Fault{Status: 422, Code: "invalid", Text: "Проверьте поля.", Fields: map[string]string{"reason": "Напишите, почему убираете введённое."}}
			}
			return a.entry(ctx, tx, w, d, "released", nil, reason)
		}
		return refuse("invalid", "Неизвестный выбор.")
	})
}
