package form

import (
	"fmt"
	"strings"

	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

const nbsp = "\u00a0"

// Num writes a number as the paper does: 35 583,89.
func Num(d decimal.Decimal) string {
	s := d.Abs().StringFixed(2)
	whole, part, _ := strings.Cut(s, ".")
	var b strings.Builder
	if d.Round(2).IsNegative() {
		b.WriteString("−")
	}
	for i, c := range whole {
		if i > 0 && (len(whole)-i)%3 == 0 {
			b.WriteString(nbsp)
		}
		b.WriteRune(c)
	}
	return b.String() + "," + part
}

func signed(d decimal.Decimal) string {
	if d.Round(2).IsNegative() {
		return Num(d)
	}
	return "+" + Num(d)
}

// Span writes neighbouring days: 22.10–23.10.2026.
func Span(first, last day.Date) string {
	switch {
	case first == last:
		return first.RU()
	case first.Year() == last.Year():
		return first.Short() + "–" + last.RU()
	default:
		return first.RU() + "–" + last.RU()
	}
}

// List writes days that needn't be neighbours: 19.10, 20.10 и 21.10.2026.
func List(days []day.Date) string {
	var parts []string
	for i, d := range days {
		if i < len(days)-1 && d.Year() == days[len(days)-1].Year() {
			parts = append(parts, d.Short())
		} else {
			parts = append(parts, d.RU())
		}
	}
	if len(parts) < 2 {
		return strings.Join(parts, "")
	}
	return strings.Join(parts[:len(parts)-1], ", ") + " и " + parts[len(parts)-1]
}

func spans(days []day.Date) string {
	var parts []string
	for i := 0; i < len(days); {
		j := i
		for j+1 < len(days) && days[j+1] == days[j].Add(1) {
			j++
		}
		parts = append(parts, Span(days[i], days[j]))
		i = j + 1
	}
	return strings.Join(parts, ", ")
}

func daysWord(n int) string {
	if n%10 == 1 && n%100 != 11 {
		return "дню"
	}
	return "дням"
}

// group calls out for each run of neighbouring days with the same key; an empty key belongs to no run.
func group(days []calc.Day, key func(calc.Day) string, out func(first, last calc.Day)) {
	for i := 0; i < len(days); {
		k := key(days[i])
		if k == "" {
			i++
			continue
		}
		j := i
		for j+1 < len(days) && key(days[j+1]) == k {
			j++
		}
		out(days[i], days[j])
		i = j + 1
	}
}

type quantity struct {
	name, unit string
	day        func(calc.Figures) decimal.NullDecimal
	sum        func(calc.Sums) decimal.Decimal
}

var quantities = []quantity{
	{"Q", "Гкал", func(f calc.Figures) decimal.NullDecimal { return f.Heat }, func(s calc.Sums) decimal.Decimal { return s.Heat }},
	{"V1", "м³", func(f calc.Figures) decimal.NullDecimal { return f.SupplyVolume }, func(s calc.Sums) decimal.Decimal { return s.SupplyVolume }},
	{"V2", "м³", func(f calc.Figures) decimal.NullDecimal { return f.ReturnVolume }, func(s calc.Sums) decimal.Decimal { return s.ReturnVolume }},
	{"М1", "т", func(f calc.Figures) decimal.NullDecimal { return f.SupplyMass }, func(s calc.Sums) decimal.Decimal { return s.SupplyMass }},
	{"М2", "т", func(f calc.Figures) decimal.NullDecimal { return f.ReturnMass }, func(s calc.Sums) decimal.Decimal { return s.ReturnMass }},
	{"t1", "°C", func(f calc.Figures) decimal.NullDecimal { return f.SupplyTemp }, nil},
	{"t2", "°C", func(f calc.Figures) decimal.NullDecimal { return f.ReturnTemp }, nil},
	{"Тш", "ч", func(f calc.Figures) decimal.NullDecimal { return f.Hours }, func(s calc.Sums) decimal.Decimal { return s.Hours }},
}

func change(name, unit string, a, b decimal.NullDecimal) string {
	text := func(x decimal.NullDecimal) string {
		if !x.Valid {
			return "нет"
		}
		return Num(x.Decimal)
	}
	if text(a) == text(b) {
		return ""
	}
	return fmt.Sprintf("%s %s → %s %s", name, text(a), text(b), unit)
}

func changedSums(a, b calc.Sums) string {
	var parts []string
	for _, q := range quantities {
		if q.sum != nil {
			if c := change(q.name, q.unit, decimal.NewNullDecimal(q.sum(a)), decimal.NewNullDecimal(q.sum(b))); c != "" {
				parts = append(parts, c)
			}
		}
	}
	return strings.Join(parts, "; ")
}

var origin = map[string]string{calc.Read: "показания", calc.Typed: "вручную", calc.Estimate: "расчёт", calc.Missing: "нет данных"}

// Changed lists what differs from the last journal that was sent, in what is printed.
func Changed(was, now calc.Statement) []string {
	var out []string
	if c := changedSums(was.Opening, now.Opening); c != "" {
		out = append(out, "На начало: "+c+".")
	}
	before := map[day.Date]calc.Day{}
	for _, d := range was.Days {
		before[d.Day] = d
	}
	for _, d := range now.Days {
		old, ok := before[d.Day]
		if !ok {
			continue
		}
		var parts []string
		for _, q := range quantities {
			if c := change(q.name, q.unit, q.day(old.Figures), q.day(d.Figures)); c != "" {
				parts = append(parts, c)
			}
		}
		head := d.Day.RU()
		if old.Source != d.Source {
			head += fmt.Sprintf(" (%s → %s)", origin[old.Source], origin[d.Source])
		}
		switch {
		case len(parts) > 0:
			out = append(out, head+": "+strings.Join(parts, "; ")+".")
		case old.Source != d.Source:
			out = append(out, head+": значения те же.")
		}
	}
	if c := changedSums(was.Settled, now.Settled); c != "" {
		out = append(out, "Перерасчёт: "+c+".")
	}
	if c := changedSums(was.Closing, now.Closing); c != "" {
		out = append(out, "На конец: "+c+".")
	}
	if c := changedSums(was.Totals.Add(was.Settled), now.Totals.Add(now.Settled)); c != "" {
		out = append(out, "За период: "+c+".")
	}
	if c := change("", "Гкал", decimal.NewNullDecimal(was.PeriodHeat), decimal.NewNullDecimal(now.PeriodHeat)); c != "" {
		out = append(out, "Тепло за период всего:"+c+".")
	}
	if len(out) == 0 {
		out = append(out, "Показания за период не изменились.")
	}
	return out
}

// Notes are the lines of the second sheet.
func Notes(in Input) []string {
	s := in.Statement
	var out []string
	if in.Number > 0 {
		out = append(out, fmt.Sprintf("Исправленный журнал № %d. Заменяет журнал, переданный %s.", in.Number, in.ReplacesSentOn.RU()))
		out = append(out, Changed(*in.Replaces, s)...)
	}
	group(s.Days, func(d calc.Day) string {
		if d.Source != calc.Estimate {
			return ""
		}
		return fmt.Sprint(d.Basis)
	}, func(a, b calc.Day) {
		how := "среднее за " + List(a.Basis)
		if len(a.Basis) == 1 {
			how = "как за " + List(a.Basis)
		}
		out = append(out, fmt.Sprintf("%s: показаний нет. Расчёт: %s.", Span(a.Day, b.Day), how))
	})
	for _, x := range s.Settlements {
		var days []day.Date
		for _, d := range x.Days {
			days = append(days, d.Day)
		}
		out = append(out, fmt.Sprintf("Перерасчёт за %s: %s в журнале стоял расчёт, теперь есть показания.", x.Month.RU(), spans(days)))
		for _, q := range quantities {
			if q.sum == nil || q.name == "Тш" && q.sum(x.Difference).IsZero() {
				continue
			}
			out = append(out, fmt.Sprintf("%s: расчёт %s, показания %s, разница %s %s.", q.name, Num(q.sum(x.Estimated)), Num(q.sum(x.Measured)), signed(q.sum(x.Difference)), q.unit))
		}
	}
	if len(s.Settlements) > 0 {
		sign := "+"
		if s.Settled.Heat.Round(2).IsNegative() {
			sign = "−"
		}
		out = append(out, fmt.Sprintf("Тепло за период с перерасчётом: %s %s %s = %s Гкал.", Num(s.Totals.Heat), sign, Num(s.Settled.Heat.Abs()), Num(s.PeriodHeat)))
	}
	group(s.Days, func(d calc.Day) string {
		if d.Source != calc.Typed {
			return ""
		}
		return in.Reasons[d.Day] + " "
	}, func(a, b calc.Day) {
		out = append(out, fmt.Sprintf("%s: значения введены вручную. Причина: %s.", Span(a.Day, b.Day), strings.TrimRight(in.Reasons[a.Day], ". ")))
	})
	group(s.Days, func(d calc.Day) string {
		if d.Source == calc.Missing {
			return "x"
		}
		return ""
	}, func(a, b calc.Day) {
		out = append(out, fmt.Sprintf("%s: показаний нет, значения не рассчитаны.", Span(a.Day, b.Day)))
	})
	if s.MeansDays > 0 && s.MeansDays < len(s.Days) {
		which := "которые"
		if s.MeansDays == 1 {
			which = "который"
		}
		out = append(out, fmt.Sprintf("Средние температуры — по %d %s с показаниями, в %s шла вода.", s.MeansDays, daysWord(s.MeansDays), which))
	}
	if in.MovedFrom != "" {
		out = append(out, fmt.Sprintf("Конец периода перенесён с %s на %s. Причина: %s.", in.MovedFrom.RU(), s.Last.RU(), strings.TrimRight(in.MovedReason, ". ")))
	}
	if in.OpeningSource != "" {
		out = append(out, fmt.Sprintf("Показания на начало %s: %s. Масса считается с 0 от этой даты.", s.First.Add(-1).RU(), in.OpeningSource))
	}
	return out
}
