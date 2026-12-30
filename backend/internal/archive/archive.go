// Package archive reads the daily file of a meter: which device, which day, which values, and what is wrong with a line.
package archive

import (
	"bytes"
	"encoding/csv"
	"errors"
	"io"
	"regexp"
	"strings"
	"unicode/utf8"

	"github.com/shopspring/decimal"
	"golang.org/x/text/encoding/charmap"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

const (
	MonthFirst = "month_first"
	DayFirst   = "day_first"
)

// Reasons for which a whole file waits.
const (
	Unreadable  = "unreadable"
	NoSerial    = "no_serial"
	NoColumns   = "no_columns"
	NoLines     = "no_lines"
	DateOrder   = "date_order"
	MostlyBad   = "mostly_bad"
	SeveralEach = "several_lines_a_day"
)

type Line struct {
	No     int         `json:"line"`
	Day    day.Date    `json:"day"`
	Values calc.Values `json:"values"`
	Status []string    `json:"status"`
}

type Bad struct {
	No     int      `json:"line"`
	Day    day.Date `json:"day,omitempty"`
	Cells  []string `json:"cells"`
	Column int      `json:"column"` // the cell at fault, -1 for the whole line
	Title  string   `json:"title"`
	Reason string   `json:"reason"`
	Got    string   `json:"got"`
	Other  int      `json:"other,omitempty"` // the other line of the same day
}

type Result struct {
	Device  string     `json:"device"`
	Serial  string     `json:"serial"`
	Waits   string     `json:"waits,omitempty"`
	Missing []string   `json:"missing,omitempty"`
	Order   string     `json:"order"`
	Example string     `json:"example"` // the first date as it is written
	Choices []day.Date `json:"choices,omitempty"`
	Total   int        `json:"total"`
	Lines   []Line     `json:"lines"`
	Bad     []Bad      `json:"bad"`
	Head    [][]string `json:"head"`
	Rows    int        `json:"rows"`
}

var columns = []struct{ title, field string }{
	{"Дата", "day"}, {"Наработка", "hours_worked"}, {"Q1_под", "heat"}, {"V1_под", "supply_volume"}, {"V1_обр", "return_volume"},
	{"T1_под", "supply_temperature"}, {"T1_обр", "return_temperature"}, {"Причина ненаработки", "status"},
}

var (
	device = regexp.MustCompile(`([\p{L}][\p{L}\d-]*)\s*\((\d+)\)`)
	date   = regexp.MustCompile(`^\s*(\d{1,2})[./](\d{1,2})[./](\d{4})(?:[ T]+(\d{1,2}):(\d{2})(?::\d{2})?)?\s*$`)
)

func rows(data []byte) ([][]string, error) {
	data = bytes.TrimPrefix(data, []byte("\xef\xbb\xbf"))
	if bytes.IndexByte(data, 0) >= 0 {
		return nil, errors.New("not a text file")
	}
	if !utf8.Valid(data) {
		decoded, err := charmap.Windows1251.NewDecoder().Bytes(data)
		if err != nil {
			return nil, err
		}
		data = decoded
	}
	comma := ','
	most := 0
	for _, c := range []rune{',', ';', '\t'} {
		lines := bytes.SplitN(data, []byte("\n"), 3)
		if len(lines) < 2 {
			break
		}
		if n := bytes.Count(lines[1], []byte(string(c))); n > most {
			comma, most = c, n
		}
	}
	r := csv.NewReader(bytes.NewReader(data))
	r.Comma, r.FieldsPerRecord, r.LazyQuotes = comma, -1, true
	var out [][]string
	for {
		rec, err := r.Read()
		if err == io.EOF {
			return out, nil
		}
		if err != nil {
			return nil, err
		}
		// The reader skips empty lines, and the keeper counts them: fill up to the line's own number.
		no, _ := r.FieldPos(0)
		for len(out) < no-1 {
			out = append(out, nil)
		}
		if len(rec) > 200 || len(out) > 400_000 {
			return nil, errors.New("too large")
		}
		for i := range rec {
			rec[i] = strings.TrimSpace(rec[i])
			if utf8.RuneCountInString(rec[i]) > 200 {
				rec[i] = string([]rune(rec[i])[:200])
			}
		}
		out = append(out, rec)
	}
}

func readDate(text, order string) (day.Date, bool) {
	m := date.FindStringSubmatch(text)
	if m == nil {
		return "", false
	}
	n := func(s string) int {
		v := 0
		for _, c := range s {
			v = v*10 + int(c-'0')
		}
		return v
	}
	if order == MonthFirst {
		return day.Of(n(m[3]), n(m[1]), n(m[2]))
	}
	return day.Of(n(m[3]), n(m[2]), n(m[1]))
}

// score says how many dates fit an order, and how many follow the one before by a day.
func score(texts []string, order string) (fit, follow int) {
	var last day.Date
	for _, t := range texts {
		d, ok := readDate(t, order)
		if !ok {
			last = ""
			continue
		}
		fit++
		if last != "" && d == last.Add(1) {
			follow++
		}
		last = d
	}
	return fit, follow
}

func number(s string) (decimal.Decimal, bool) {
	s = strings.ReplaceAll(s, ",", ".")
	if s == "" || strings.ContainsAny(s, "eE") {
		return decimal.Zero, false
	}
	d, err := decimal.NewFromString(s)
	return d, err == nil
}

// Read reads a file. The order of day and month is found from the lines unless the keeper chose one.
func Read(data []byte, chosen string, today day.Date) Result {
	res := Result{Lines: []Line{}, Bad: []Bad{}}
	all, err := rows(data)
	if err != nil || len(all) == 0 {
		res.Waits = Unreadable
		return res
	}
	res.Rows = len(all)
	res.Head = all[:min(20, len(all))]
	if m := device.FindStringSubmatch(strings.Join(all[0], " ")); m != nil {
		res.Device, res.Serial = m[1], m[2]
	} else {
		res.Waits = NoSerial
		return res
	}
	at := map[string]int{}
	if len(all) > 1 {
		for i, title := range all[1] {
			for _, c := range columns {
				if _, taken := at[c.field]; title == c.title && !taken {
					at[c.field] = i
				}
			}
		}
	}
	for _, c := range columns {
		if _, ok := at[c.field]; !ok {
			res.Missing = append(res.Missing, c.title)
		}
	}
	if len(res.Missing) > 0 {
		res.Waits = NoColumns
		return res
	}

	cell := func(row []string, field string) string {
		if i := at[field]; i < len(row) {
			return row[i]
		}
		return ""
	}
	var texts []string
	for _, row := range all[2:] {
		if strings.Join(row, "") != "" {
			texts = append(texts, cell(row, "day"))
		}
	}
	res.Total = len(texts)
	if res.Total == 0 {
		res.Waits = NoLines
		return res
	}
	res.Example, res.Order = texts[0], chosen
	if chosen == "" {
		mf, mn := score(texts, MonthFirst)
		df, dn := score(texts, DayFirst)
		switch {
		case mf > df || mf == df && mn > dn:
			res.Order = MonthFirst
		case df > mf || dn > mn:
			res.Order = DayFirst
		case mf == 0:
			res.Order = DayFirst // no line has a date at all: they are all bad below
		default:
			a, _ := readDate(texts[0], DayFirst)
			b, _ := readDate(texts[0], MonthFirst)
			if a != b {
				res.Waits, res.Choices = DateOrder, []day.Date{a, b}
				return res
			}
			res.Order = DayFirst
		}
	}

	byDay := map[day.Date][]Line{}
	cells := map[int][]string{}
	var order []day.Date
	bad := func(no int, d day.Date, row []string, field, reason, got string) {
		b := Bad{No: no, Day: d, Cells: row, Column: -1, Reason: reason, Got: got}
		for _, c := range columns {
			if c.field == field {
				b.Column, b.Title = at[field], c.title
			}
		}
		res.Bad = append(res.Bad, b)
	}
	for i, row := range all[2:] {
		no := i + 3
		if strings.Join(row, "") == "" {
			continue
		}
		cells[no] = row
		d, ok := readDate(cell(row, "day"), res.Order)
		if !ok {
			bad(no, "", row, "day", "no_day", cell(row, "day"))
			continue
		}
		l := Line{No: no, Day: d, Status: []string{}}
		for _, code := range strings.Split(cell(row, "status"), ";") {
			if code = strings.TrimSpace(code); code != "" && code != "Ok" {
				l.Status = append(l.Status, code)
			}
		}
		hours, okHours := number(cell(row, "hours_worked"))
		if !okHours {
			bad(no, d, row, "hours_worked", reasonOf(cell(row, "hours_worked")), cell(row, "hours_worked"))
			continue
		}
		l.Values.Hours = hours
		stood := hours.IsZero()
		fine := true
		for _, x := range []struct {
			field string
			to    *decimal.Decimal
			null  *decimal.NullDecimal
		}{{"heat", &l.Values.Heat, nil}, {"supply_volume", &l.Values.SupplyVolume, nil}, {"return_volume", &l.Values.ReturnVolume, nil},
			{"supply_temperature", nil, &l.Values.SupplyTemp}, {"return_temperature", nil, &l.Values.ReturnTemp}} {
			text := cell(row, x.field)
			v, ok := number(text)
			if !ok && !stood {
				bad(no, d, row, x.field, reasonOf(text), text)
				fine = false
				break
			}
			if x.to != nil {
				*x.to = v
			} else if ok {
				*x.null = decimal.NewNullDecimal(v)
			}
		}
		if !fine {
			continue
		}
		if found := calc.Refuse(d, today, l.Values); len(found) > 0 {
			bad(no, d, row, found[0].Field, found[0].Check, found[0].Got)
			continue
		}
		if len(byDay[d]) == 0 {
			order = append(order, d)
		}
		byDay[d] = append(byDay[d], l)
	}

	several := 0
	for _, d := range order {
		lines := byDay[d]
		if len(lines) > 1 {
			several++
		}
		differ := false
		for _, l := range lines[1:] {
			differ = differ || !l.Values.Equal(lines[0].Values)
		}
		if !differ {
			res.Lines = append(res.Lines, lines[0])
			continue
		}
		for i, l := range lines {
			other := lines[0].No
			if i == 0 {
				other = lines[1].No
			}
			res.Bad = append(res.Bad, Bad{No: l.No, Day: d, Cells: cells[l.No], Column: at["day"], Title: "Дата", Reason: "day_twice", Got: d.RU(), Other: other})
		}
	}
	sortBad(res.Bad)
	switch {
	case several*2 > len(order) && len(order) > 0:
		res.Waits = SeveralEach
	case len(res.Bad)*2 > res.Total:
		res.Waits = MostlyBad
	}
	return res
}

func reasonOf(text string) string {
	if text == "" {
		return "empty"
	}
	return "no_number"
}

func sortBad(b []Bad) {
	for i := 1; i < len(b); i++ {
		for j := i; j > 0 && b[j].No < b[j-1].No; j-- {
			b[j], b[j-1] = b[j-1], b[j]
		}
	}
}
