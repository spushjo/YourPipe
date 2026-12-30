package calc

import (
	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/day"
)

// Finding is what a check says about a day.
type Finding struct {
	Check  string   `json:"check"`
	Level  string   `json:"level"` // refuse, ask, note
	Field  string   `json:"field,omitempty"`
	Got    string   `json:"got,omitempty"`
	Expect string   `json:"expect,omitempty"`
	Day    day.Date `json:"day,omitempty"` // the day of which this one is a copy
}

var (
	hundredFifty = decimal.NewFromInt(150)
	hundred      = decimal.NewFromInt(100)
)

// Refuse finds values that can't be: such a line isn't taken, such a typed day isn't saved.
func Refuse(d, today day.Date, v Values) []Finding {
	var out []Finding
	if v.Hours.IsNegative() || v.Hours.GreaterThan(decimal.NewFromInt(24)) {
		out = append(out, Finding{Check: "hours_range", Level: "refuse", Field: "hours_worked", Got: v.Hours.String()})
	}
	for _, x := range []struct {
		field string
		v     D
	}{{"heat", v.Heat}, {"supply_volume", v.SupplyVolume}, {"return_volume", v.ReturnVolume}} {
		if x.v.IsNegative() {
			out = append(out, Finding{Check: "negative", Level: "refuse", Field: x.field, Got: x.v.String()})
		}
	}
	if v.Hours.IsPositive() {
		for _, x := range []struct {
			field string
			v     Null
		}{{"supply_temperature", v.SupplyTemp}, {"return_temperature", v.ReturnTemp}} {
			if x.v.Valid && (x.v.Decimal.IsNegative() || x.v.Decimal.GreaterThan(hundredFifty)) {
				out = append(out, Finding{Check: "temperature_range", Level: "refuse", Field: x.field, Got: x.v.Decimal.String()})
			}
		}
	}
	if d > today {
		out = append(out, Finding{Check: "future_day", Level: "refuse", Field: "day"})
	}
	return out
}

// HeatFrom is the heat that volume and temperatures give in a closed system.
func HeatFrom(v Values) Null {
	mass := Mass(v.SupplyVolume, v.SupplyTemp)
	if !mass.Valid || !v.SupplyTemp.Valid || !v.ReturnTemp.Valid {
		return Null{}
	}
	return val(mass.Decimal.Mul(v.SupplyTemp.Decimal.Sub(v.ReturnTemp.Decimal)).Shift(-3))
}

// Ask finds values that count but that a person has to look at, and notes.
func Ask(d day.Date, v Values, closed bool, known map[day.Date]Known) []Finding {
	var out []Finding
	if want := HeatFrom(v); closed && want.Valid && v.Hours.IsPositive() {
		off := v.Heat.Sub(want.Decimal).Abs()
		if off.GreaterThan(dec("0.03")) && off.Mul(hundred).GreaterThan(v.Heat.Abs().Mul(decimal.NewFromInt(3))) {
			out = append(out, Finding{Check: "heat_mismatch", Level: "ask", Field: "heat", Got: v.Heat.String(), Expect: want.Decimal.Round(2).String()})
		}
	}
	m1, m2 := Mass(v.SupplyVolume, v.SupplyTemp), Mass(v.ReturnVolume, v.ReturnTemp)
	if m1.Valid && m2.Valid {
		off := m1.Decimal.Sub(m2.Decimal).Abs().Mul(hundred)
		level := ""
		if off.GreaterThan(m1.Decimal.Mul(decimal.NewFromInt(4))) {
			level = "ask"
		} else if off.GreaterThan(m1.Decimal.Mul(decimal.NewFromInt(2))) {
			level = "note"
		}
		if level != "" {
			out = append(out, Finding{Check: "mass_balance", Level: level, Field: "return_volume", Got: m2.Decimal.String(), Expect: m1.Decimal.String()})
		}
	}
	if v.Hours.IsZero() && (v.Heat.IsPositive() || v.SupplyVolume.IsPositive() || v.ReturnVolume.IsPositive()) {
		out = append(out, Finding{Check: "heat_without_hours", Level: "ask", Field: "hours_worked", Got: v.Heat.String()})
	}
	if v.Heat.IsPositive() {
		for x := d.Add(-1); x >= d.Add(-31); x = x.Add(-1) {
			if k, ok := known[x]; ok && k.equalButHours(v) {
				out = append(out, Finding{Check: "repeated_day", Level: "ask", Day: x})
				break
			}
		}
	}
	return out
}
