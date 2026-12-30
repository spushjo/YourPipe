// Package form fills a supplier's form with a closed period. It computes no figure.
package form

import (
	_ "embed"
	"encoding/json"
	"fmt"
	"sort"
	"strings"

	"github.com/shopspring/decimal"
	"github.com/xuri/excelize/v2"

	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

// Head is what the paper says about building, meter and contract. It is frozen with the journal.
type Head struct {
	Organisation string            `json:"organisation"`
	Address      string            `json:"address"`
	Street       string            `json:"street"`
	Phone        string            `json:"phone"`
	Contract     string            `json:"contract"`
	Responsible  string            `json:"responsible"`
	Identifier   string            `json:"identifier"`
	Model        string            `json:"model"`
	Serial       string            `json:"serial"`
	Settings     map[string]string `json:"settings"` // device settings by cell, B6 to T6
}

type Input struct {
	Head           Head
	Statement      calc.Statement
	Reasons        map[day.Date]string // of typed days
	Number         int                 // 0 for the first journal, else the number of the corrected one
	MadeOn         day.Date
	Replaces       *calc.Statement // the last one sent
	ReplacesSentOn day.Date
	MovedFrom      day.Date
	MovedReason    string
	OpeningSource  string // only on the first journal of a meter
}

type template struct {
	Columns map[string]float64 `json:"columns"`
	Rows    map[string]float64 `json:"rows"`
	Merged  []string           `json:"merged"`
	Styles  []struct {
		Font   float64   `json:"font"`
		Bold   bool      `json:"bold"`
		H      string    `json:"h"`
		V      string    `json:"v"`
		Wrap   bool      `json:"wrap"`
		Border [4]string `json:"border"`
	} `json:"styles"`
	Cells map[string]struct {
		Style int    `json:"s"`
		Text  string `json:"t"`
	} `json:"cells"`
}

//go:embed template.json
var templateJSON []byte

const (
	formSheet  = "Журнал"
	notesSheet = "Пояснения"
	firstRow   = 15
	lastRow    = 48
)

type cell struct {
	text string
	num  *decimal.Decimal
	date day.Date
}

func fill(in Input, notes []string) map[string]cell {
	s, h := in.Statement, in.Head
	out := map[string]cell{}
	text := func(at, v string) { out[at] = cell{text: v} }
	num := func(at string, v decimal.Decimal) { r := v.Round(2); out[at] = cell{num: &r} }
	null := func(at string, v decimal.NullDecimal) {
		if v.Valid {
			num(at, v.Decimal)
		}
	}

	text("B1", "Управляющая организация "+h.Organisation)
	text("K1", s.Month.Name())
	text("L1", fmt.Sprintf("%d г.", s.Month.Year()))
	text("M1", strings.TrimRight("Договор  № "+h.Contract, " "))
	if in.Number > 0 {
		text("B2", fmt.Sprintf("Исправленный журнал № %d от %s. Заменяет журнал, переданный %s.", in.Number, in.MadeOn.RU(), in.ReplacesSentOn.RU()))
	}
	id := h.Identifier
	if id == "" {
		id = strings.Repeat("_", 22)
	}
	text("B3", fmt.Sprintf("Адрес: %s Телефон: %s  Ответственное лицо: %s Тепловычислитель: %s   №%s  Индификатор: %s", h.Address, h.Phone, h.Responsible, h.Model, h.Serial, id))
	for at, v := range h.Settings {
		text(at, v)
	}

	out["B9"], out["B10"] = cell{date: s.First.Add(-1)}, cell{date: s.Last}
	period := s.Totals.Add(s.Settled)
	for _, x := range []struct {
		col  string
		pick func(calc.Sums) decimal.Decimal
	}{{"D", func(s calc.Sums) decimal.Decimal { return s.SupplyVolume }}, {"E", func(s calc.Sums) decimal.Decimal { return s.ReturnVolume }},
		{"F", func(s calc.Sums) decimal.Decimal { return s.SupplyMass }}, {"G", func(s calc.Sums) decimal.Decimal { return s.ReturnMass }},
		{"P", func(s calc.Sums) decimal.Decimal { return s.Heat }}, {"S", func(s calc.Sums) decimal.Decimal { return s.Hours }}} {
		num(x.col+"9", x.pick(s.Opening))
		num(x.col+"10", x.pick(s.Closing))
		num(x.col+"11", x.pick(period))
	}
	num("U11", s.HoursLost)

	for i, d := range s.Days {
		r := fmt.Sprint(firstRow + i)
		out["B"+r] = cell{date: d.Day}
		for col, v := range map[string]decimal.NullDecimal{"E": d.Hours, "F": d.HoursLost, "I": d.SupplyVolume, "J": d.ReturnVolume, "K": d.SupplyMass,
			"L": d.ReturnMass, "M": d.FlowDiff, "N": d.SupplyTemp, "O": d.ReturnTemp, "P": d.TempDiff, "T": d.Heat} {
			null(col+r, v)
		}
		if mark := map[string]string{calc.Estimate: "расчёт", calc.Typed: "вручную", calc.Missing: "нет данных"}[d.Source]; mark != "" {
			text("G"+r, mark)
		}
	}
	t := s.Totals
	num("E49", t.Hours)
	num("F49", s.HoursLost)
	num("I49", t.SupplyVolume)
	num("J49", t.ReturnVolume)
	num("K49", t.SupplyMass)
	num("L49", t.ReturnMass)
	num("T49", t.Heat)
	null("M49", s.Means.FlowDiff)
	null("N49", s.Means.SupplyTemp)
	null("O49", s.Means.ReturnTemp)
	null("P49", s.Means.TempDiff)
	if n := len(s.Settlements); n > 0 {
		if n == 1 {
			text("B50", "Перерасчёт за "+s.Settlements[0].Month.RU()+":")
		} else {
			text("B50", "Перерасчёт за прошлые периоды:")
		}
		x := s.Settled
		num("E50", x.Hours)
		num("I50", x.SupplyVolume)
		num("J50", x.ReturnVolume)
		num("K50", x.SupplyMass)
		num("L50", x.ReturnMass)
		num("T50", x.Heat)
	}
	if len(notes) > 0 {
		text("B51", "Есть пояснения, см. лист 2")
	}
	text("R55", "Qкорр = Qи ÷ Траб × Тнш")
	num("T55", s.Correction)
	text("R58", "Тепло за период всего, Гкал")
	num("T58", s.PeriodHeat)
	return out
}

// Workbook builds the Excel file from an empty one, so that nothing of anybody's old journal goes along.
func Workbook(in Input) ([]byte, []string, error) {
	var t template
	if err := json.Unmarshal(templateJSON, &t); err != nil {
		return nil, nil, err
	}
	notes := Notes(in)
	values := fill(in, notes)

	f := excelize.NewFile()
	defer f.Close()
	var firstErr error
	must := func(err error) {
		if err != nil && firstErr == nil {
			firstErr = err
		}
	}
	must(f.SetSheetName("Sheet1", formSheet))
	must(f.SetDocProps(&excelize.DocProperties{Creator: "YourPipe", LastModifiedBy: "YourPipe", Title: "Журнал учёта"}))
	for col, w := range t.Columns {
		must(f.SetColWidth(formSheet, col, col, w))
	}
	for r, h := range t.Rows {
		var n int
		fmt.Sscan(r, &n)
		if n >= 50 && n <= 51 {
			h = 22.5 // row 50 was a thin empty line; the settlement stands there now
		}
		must(f.SetRowHeight(formSheet, n, h))
	}
	must(f.SetRowHeight(formSheet, 55, 36))
	must(f.SetRowHeight(formSheet, 58, 36))
	must(f.SetRowHeight(formSheet, 3, 44))
	for _, m := range append(t.Merged, "B2:U2", "B50:D50", "B51:M51", "R58:S58", "T58:U58") {
		a, b, _ := strings.Cut(m, ":")
		must(f.MergeCell(formSheet, a, b))
	}

	type key struct {
		style  int
		format string
		mark   bool
		small  bool
	}
	made := map[key]int{}
	line := map[string]int{"thin": 1, "medium": 2, "thick": 5, "double": 6, "hair": 7}
	style := func(k key) int {
		if id, ok := made[k]; ok {
			return id
		}
		s := t.Styles[k.style]
		x := &excelize.Style{Font: &excelize.Font{Family: "Arial", Size: s.Font, Bold: s.Bold, Italic: k.mark},
			Alignment: &excelize.Alignment{Horizontal: s.H, Vertical: s.V, WrapText: s.Wrap}}
		for i, side := range []string{"left", "right", "top", "bottom"} {
			if n := line[s.Border[i]]; n > 0 {
				x.Border = append(x.Border, excelize.Border{Type: side, Color: "000000", Style: n})
			}
		}
		if k.small {
			x.Font.Size = s.Font * 0.7
			x.Alignment.WrapText = true
		}
		if k.mark {
			x.Fill = excelize.Fill{Type: "pattern", Pattern: 1, Color: []string{"E6E6E6"}}
		}
		if k.format != "" {
			x.CustomNumFmt = &k.format
		}
		id, err := f.NewStyle(x)
		must(err)
		made[k] = id
		return id
	}
	estimated := map[int]bool{}
	for i, d := range in.Statement.Days {
		estimated[firstRow+i] = d.Source == calc.Estimate
	}
	like := map[string]string{"B2": "B3", "B50": "B49", "C50": "C49", "D50": "D49", "E50": "E49", "I50": "I49", "J50": "J49", "K50": "K49", "L50": "L49", "T50": "T49",
		"B51": "B3", "R55": "T55", "S55": "T55", "R58": "T55", "S58": "T55", "T58": "T55", "U58": "U55"}
	names := make([]string, 0, len(t.Cells))
	for at := range t.Cells {
		names = append(names, at)
	}
	for at := range like {
		if _, ok := t.Cells[at]; !ok {
			names = append(names, at)
		}
	}
	sort.Strings(names)
	for _, at := range names {
		from := at
		if x, ok := like[at]; ok && (in.Number > 0 || at != "B2") && (len(in.Statement.Settlements) > 0 || !strings.HasSuffix(at, "50")) {
			from = x
		}
		k := key{style: t.Cells[from].Style}
		_, row, _ := excelize.CellNameToCoordinates(at)
		k.mark = row >= firstRow && row <= lastRow && estimated[row] && at[0] != 'A'
		k.small = at == "R55" || at == "R58" // two columns are narrow for these words
		v, has := values[at]
		switch {
		case has && v.num != nil:
			k.format = "[$-419]0.00" // Russian: a comma, also where the PDF is made
			must(f.SetCellDefault(formSheet, at, v.num.String()))
		case has && v.date != "":
			k.format = "DD.MM.YYYY"
			must(f.SetCellValue(formSheet, at, v.date.Time()))
		case has:
			must(f.SetCellStr(formSheet, at, v.text))
		case t.Cells[at].Text != "":
			must(f.SetCellStr(formSheet, at, t.Cells[at].Text))
		}
		must(f.SetCellStyle(formSheet, at, at, style(k)))
	}

	landscape, a4, one, zero, yes := "landscape", 9, 1, 0, true
	must(f.SetPageLayout(formSheet, &excelize.PageLayoutOptions{Orientation: &landscape, Size: &a4, FitToWidth: &one, FitToHeight: &one}))
	must(f.SetSheetProps(formSheet, &excelize.SheetPropsOptions{FitToPage: &yes}))
	narrow := 0.4
	must(f.SetPageMargins(formSheet, &excelize.PageLayoutMarginsOptions{Left: &narrow, Right: &narrow, Top: &narrow, Bottom: &narrow}))
	must(f.SetDefinedName(&excelize.DefinedName{Name: "_xlnm.Print_Area", RefersTo: "'" + formSheet + "'!$B$1:$U$58", Scope: formSheet}))

	if len(notes) > 0 {
		_, err := f.NewSheet(notesSheet)
		must(err)
		must(f.SetColWidth(notesSheet, "A", "A", 96))
		title, err := f.NewStyle(&excelize.Style{Font: &excelize.Font{Family: "Arial", Size: 14, Bold: true}, Alignment: &excelize.Alignment{WrapText: true, Vertical: "top"}})
		must(err)
		body, err := f.NewStyle(&excelize.Style{Font: &excelize.Font{Family: "Arial", Size: 12}, Alignment: &excelize.Alignment{WrapText: true, Vertical: "top"}})
		must(err)
		must(f.SetCellStr(notesSheet, "A1", fmt.Sprintf("Пояснения к журналу за %s, %s, прибор № %s", in.Statement.Month.RU(), in.Head.Street, in.Head.Serial)))
		must(f.SetCellStyle(notesSheet, "A1", "A1", title))
		must(f.SetRowHeight(notesSheet, 1, 38))
		for i, n := range notes {
			at := fmt.Sprintf("A%d", i+3)
			must(f.SetCellStr(notesSheet, at, n))
			must(f.SetCellStyle(notesSheet, at, at, body))
			must(f.SetRowHeight(notesSheet, i+3, float64(17*(1+len([]rune(n))/84))))
		}
		portrait := "portrait"
		must(f.SetPageLayout(notesSheet, &excelize.PageLayoutOptions{Orientation: &portrait, Size: &a4, FitToWidth: &one, FitToHeight: &zero}))
		must(f.SetSheetProps(notesSheet, &excelize.SheetPropsOptions{FitToPage: &yes}))
	}
	if firstErr != nil {
		return nil, nil, firstErr
	}
	buf, err := f.WriteToBuffer()
	if err != nil {
		return nil, nil, err
	}
	return buf.Bytes(), notes, nil
}

// FileName is the name without its ending.
func FileName(h Head, s calc.Statement, number int) string {
	name := fmt.Sprintf("Журнал %s %s (%s–%s) %s", h.Street, s.Month, s.First.Short(), s.Last.Short(), h.Serial)
	if number > 0 {
		name += fmt.Sprintf(" исправленный %d", number)
	}
	return name
}
