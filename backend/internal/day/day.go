// Package day holds calendar days without a time or a zone.
package day

import (
	"fmt"
	"time"
)

// Date is a day as 2026-10-23, so that comparing strings compares days.
type Date string

// Month is a month as 2026-10.
type Month string

const layout = "2006-01-02"

func Of(year, month, d int) (Date, bool) {
	t := time.Date(year, time.Month(month), d, 0, 0, 0, 0, time.UTC)
	if t.Year() != year || int(t.Month()) != month || t.Day() != d || year < 2000 || year > 2100 {
		return "", false
	}
	return Date(t.Format(layout)), true
}

func From(t time.Time) Date { return Date(t.Format(layout)) }

func Parse(s string) (Date, bool) {
	t, err := time.Parse(layout, s)
	if err != nil {
		return "", false
	}
	return From(t), true
}

func (d Date) Time() time.Time {
	t, _ := time.Parse(layout, string(d))
	return t
}

func (d Date) Add(n int) Date       { return From(d.Time().AddDate(0, 0, n)) }
func (d Date) Minus(other Date) int { return int(d.Time().Sub(other.Time()).Hours() / 24) }
func (d Date) RU() string           { return d.Time().Format("02.01.2006") }
func (d Date) Short() string        { return d.Time().Format("02.01") }
func (d Date) Year() int            { return d.Time().Year() }

// Range lists the days from first to last, both included.
func Range(first, last Date) []Date {
	var out []Date
	for d := first; d <= last; d = d.Add(1) {
		out = append(out, d)
	}
	return out
}

func (m Month) first() time.Time {
	t, _ := time.Parse("2006-01", string(m))
	return t
}

func ParseMonth(s string) (Month, bool) {
	t, err := time.Parse("2006-01", s)
	if err != nil {
		return "", false
	}
	return Month(t.Format("2006-01")), true
}

func MonthOf(d Date) Month      { return Month(d[:7]) }
func (m Month) Add(n int) Month { return Month(m.first().AddDate(0, n, 0).Format("2006-01")) }
func (m Month) Year() int       { return m.first().Year() }

// Closing is the closing day in this month; the 31st of a short month is its last day.
func (m Month) Closing(closingDay int) Date {
	last := m.first().AddDate(0, 1, -1).Day()
	return Date(fmt.Sprintf("%s-%02d", string(m), min(closingDay, last)))
}

var names = [...]string{"январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"}

func (m Month) Name() string { return names[int(m.first().Month())-1] }
func (m Month) RU() string   { return fmt.Sprintf("%s %d", m.Name(), m.Year()) }
