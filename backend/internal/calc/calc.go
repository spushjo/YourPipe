// Package calc makes the figures of a period from readings. It knows no clock, no database and no form.
package calc

import (
	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/day"
)

// Rules is stored with each closed period.
const Rules = 1

const (
	Read     = "reading"
	Typed    = "typed"
	Estimate = "estimate"
	Missing  = "missing" // no reading and nothing to estimate it from
	Future   = "future"

	MaxEstimated = 15
)

type D = decimal.Decimal
type Null = decimal.NullDecimal

func val(d D) Null { return Null{Decimal: d, Valid: true} }

func dec(s string) D { return decimal.RequireFromString(s) }

// Values are the six a file gives or a person types. Temperatures may be empty on a day without hours.
type Values struct {
	Heat         D    `json:"heat"`
	SupplyVolume D    `json:"supply_volume"`
	ReturnVolume D    `json:"return_volume"`
	SupplyTemp   Null `json:"supply_temperature"`
	ReturnTemp   Null `json:"return_temperature"`
	Hours        D    `json:"hours_worked"`
}

func same(a, b Null) bool {
	return a.Valid == b.Valid && (!a.Valid || a.Decimal.Equal(b.Decimal))
}

func (v Values) Equal(o Values) bool { return v.Hours.Equal(o.Hours) && v.equalButHours(o) }

func (v Values) equalButHours(o Values) bool {
	return v.Heat.Equal(o.Heat) && v.SupplyVolume.Equal(o.SupplyVolume) && v.ReturnVolume.Equal(o.ReturnVolume) &&
		same(v.SupplyTemp, o.SupplyTemp) && same(v.ReturnTemp, o.ReturnTemp)
}

// Flowed says whether water flowed.
func (v Values) Flowed() bool { return v.SupplyVolume.IsPositive() }

// Full days are the only ones that feed an estimate.
func (v Values) Full() bool {
	return v.Hours.Equal(decimal.NewFromInt(24)) && v.Flowed() && v.SupplyTemp.Valid && v.ReturnTemp.Valid
}

// Known is the value that counts for a day.
type Known struct {
	Values
	Source string // Read or Typed
	Status []string
}

// Figures are the eleven of a day as they are printed.
type Figures struct {
	Hours        Null `json:"hours_worked"`
	HoursLost    Null `json:"hours_lost"`
	SupplyVolume Null `json:"supply_volume"`
	ReturnVolume Null `json:"return_volume"`
	SupplyMass   Null `json:"supply_mass"`
	ReturnMass   Null `json:"return_mass"`
	FlowDiff     Null `json:"flow_difference"`
	SupplyTemp   Null `json:"supply_temperature"`
	ReturnTemp   Null `json:"return_temperature"`
	TempDiff     Null `json:"temperature_difference"`
	Heat         Null `json:"heat"`
}

type Day struct {
	Day    day.Date `json:"day"`
	Source string   `json:"source"`
	Status []string `json:"status"`
	Figures
	Basis []day.Date `json:"basis,omitempty"`
}

// Real days have a reading or a typed value.
func (d Day) Real() bool { return d.Source == Read || d.Source == Typed }

type Sums struct {
	SupplyVolume D `json:"supply_volume"`
	ReturnVolume D `json:"return_volume"`
	SupplyMass   D `json:"supply_mass"`
	ReturnMass   D `json:"return_mass"`
	Heat         D `json:"heat"`
	Hours        D `json:"hours_worked"`
}

func (s Sums) Add(o Sums) Sums {
	return Sums{s.SupplyVolume.Add(o.SupplyVolume), s.ReturnVolume.Add(o.ReturnVolume), s.SupplyMass.Add(o.SupplyMass),
		s.ReturnMass.Add(o.ReturnMass), s.Heat.Add(o.Heat), s.Hours.Add(o.Hours)}
}

func (s Sums) Sub(o Sums) Sums {
	return Sums{s.SupplyVolume.Sub(o.SupplyVolume), s.ReturnVolume.Sub(o.ReturnVolume), s.SupplyMass.Sub(o.SupplyMass),
		s.ReturnMass.Sub(o.ReturnMass), s.Heat.Sub(o.Heat), s.Hours.Sub(o.Hours)}
}

func (s Sums) Equal(o Sums) bool {
	d := s.Sub(o)
	return d.SupplyVolume.IsZero() && d.ReturnVolume.IsZero() && d.SupplyMass.IsZero() && d.ReturnMass.IsZero() && d.Heat.IsZero() && d.Hours.IsZero()
}

// Sums of one day; an empty value adds nothing.
func (f Figures) Sums() Sums {
	return Sums{f.SupplyVolume.Decimal, f.ReturnVolume.Decimal, f.SupplyMass.Decimal, f.ReturnMass.Decimal, f.Heat.Decimal, f.Hours.Decimal}
}

type Means struct {
	SupplyTemp Null `json:"supply_temperature"`
	ReturnTemp Null `json:"return_temperature"`
	TempDiff   Null `json:"temperature_difference"`
	FlowDiff   Null `json:"flow_difference"`
}

type SettledDay struct {
	Day       day.Date `json:"day"`
	Estimated Sums     `json:"estimated"`
	Measured  Sums     `json:"measured"`
}

// Settlement replaces estimated days of one earlier period by their readings.
type Settlement struct {
	Month      day.Month    `json:"month"`
	Days       []SettledDay `json:"days"`
	Estimated  Sums         `json:"estimated"`
	Measured   Sums         `json:"measured"`
	Difference Sums         `json:"difference"`
}

func Settle(month day.Month, days []SettledDay) Settlement {
	s := Settlement{Month: month, Days: days}
	for _, d := range days {
		s.Estimated = s.Estimated.Add(d.Estimated)
		s.Measured = s.Measured.Add(d.Measured)
	}
	s.Difference = s.Measured.Sub(s.Estimated)
	return s
}

type Statement struct {
	Month         day.Month    `json:"month"`
	First         day.Date     `json:"first_day"`
	Last          day.Date     `json:"last_day"`
	Rules         int          `json:"rules"`
	Days          []Day        `json:"days"`
	Opening       Sums         `json:"opening"`
	Totals        Sums         `json:"totals"`
	HoursLost     D            `json:"hours_lost"`
	Settlements   []Settlement `json:"settlements"`
	Settled       Sums         `json:"settled"`
	Closing       Sums         `json:"closing"`
	Means         Means        `json:"means"`
	MeansDays     int          `json:"means_days"`
	Correction    D            `json:"correction"`
	PeriodHeat    D            `json:"period_heat"`
	EstimatedDays int          `json:"estimated_days"`
	EstimatedHeat D            `json:"estimated_heat"`
	TooMany       bool         `json:"too_many"` // more than 15 days are missing, so none is estimated
}

var densityOver = []D{dec("999.83952"), dec("16.945176"), dec("-0.0079870401"), dec("-0.000046170461"), dec("0.00000010556302"), dec("-0.00000000028054253")}
var densityUnder = dec("0.01687985")

// Density of water in kg/m³, rounded to 0.01.
func Density(t D) D {
	sum, power := decimal.Zero, decimal.NewFromInt(1)
	for _, c := range densityOver {
		sum = sum.Add(c.Mul(power))
		power = power.Mul(t)
	}
	return sum.DivRound(decimal.NewFromInt(1).Add(densityUnder.Mul(t)), 20).Round(2)
}

// Mass of a day in tonnes, rounded to 0.01.
func Mass(volume D, t Null) Null {
	if volume.IsZero() {
		return val(decimal.Zero)
	}
	if !t.Valid {
		return Null{}
	}
	return val(volume.Mul(Density(t.Decimal)).Shift(-3).Round(2))
}

func diff(a, b Null) Null {
	if !a.Valid || !b.Valid {
		return Null{}
	}
	return val(a.Decimal.Sub(b.Decimal))
}

// FiguresOf completes the six values of a day.
func FiguresOf(v Values) Figures {
	return Figures{
		Hours: val(v.Hours), HoursLost: val(decimal.NewFromInt(24).Sub(v.Hours)),
		SupplyVolume: val(v.SupplyVolume), ReturnVolume: val(v.ReturnVolume),
		SupplyMass: Mass(v.SupplyVolume, v.SupplyTemp), ReturnMass: Mass(v.ReturnVolume, v.ReturnTemp),
		FlowDiff:   val(v.SupplyVolume.Sub(v.ReturnVolume)),
		SupplyTemp: v.SupplyTemp, ReturnTemp: v.ReturnTemp, TempDiff: diff(v.SupplyTemp, v.ReturnTemp), Heat: val(v.Heat),
	}
}

func mean(days []Figures, pick func(Figures) Null) Null {
	if len(days) == 0 {
		return Null{}
	}
	sum := decimal.Zero
	for _, f := range days {
		sum = sum.Add(pick(f).Decimal)
	}
	return val(sum.DivRound(decimal.NewFromInt(int64(len(days))), 20).Round(2))
}

type Input struct {
	Month       day.Month
	First, Last day.Date
	// The neighbouring periods of the same meter, in which full days may lie.
	From, To    day.Date
	Today       day.Date
	Known       map[day.Date]Known
	Opening     Sums
	Settlements []Settlement
}

// basis finds the full days a missing day is estimated from.
func (in Input) basis(d day.Date) []day.Date {
	full := func(x day.Date) bool { k, ok := in.Known[x]; return ok && k.Full() }
	var before []day.Date
	for x := d.Add(-1); x >= in.From && len(before) < 3; x = x.Add(-1) {
		if full(x) {
			before = append([]day.Date{x}, before...)
		}
	}
	if len(before) == 0 {
		return nil
	}
	for x := d.Add(1); x <= in.To; x = x.Add(1) {
		if full(x) {
			return []day.Date{before[len(before)-1], x}
		}
	}
	return before
}

func (in Input) estimate(d day.Date) Day {
	basis := in.basis(d)
	if len(basis) == 0 {
		return Day{Day: d, Source: Missing}
	}
	var from []Figures
	for _, x := range basis {
		from = append(from, FiguresOf(in.Known[x].Values))
	}
	f := Figures{
		Hours: val(decimal.NewFromInt(24)), HoursLost: val(decimal.Zero),
		SupplyVolume: mean(from, func(f Figures) Null { return f.SupplyVolume }),
		ReturnVolume: mean(from, func(f Figures) Null { return f.ReturnVolume }),
		SupplyMass:   mean(from, func(f Figures) Null { return f.SupplyMass }),
		ReturnMass:   mean(from, func(f Figures) Null { return f.ReturnMass }),
		SupplyTemp:   mean(from, func(f Figures) Null { return f.SupplyTemp }),
		ReturnTemp:   mean(from, func(f Figures) Null { return f.ReturnTemp }),
		Heat:         mean(from, func(f Figures) Null { return f.Heat }),
	}
	f.FlowDiff, f.TempDiff = diff(f.SupplyVolume, f.ReturnVolume), diff(f.SupplyTemp, f.ReturnTemp)
	return Day{Day: d, Source: Estimate, Figures: f, Basis: basis}
}

func Build(in Input) Statement {
	s := Statement{Month: in.Month, First: in.First, Last: in.Last, Rules: Rules, Opening: in.Opening, Settlements: in.Settlements}
	missing := 0
	for _, d := range day.Range(in.First, in.Last) {
		if _, ok := in.Known[d]; !ok && d <= in.Today {
			missing++
		}
	}
	s.TooMany = missing > MaxEstimated

	var measured []Figures
	for _, d := range day.Range(in.First, in.Last) {
		k, ok := in.Known[d]
		var one Day
		switch {
		case ok:
			one = Day{Day: d, Source: k.Source, Status: k.Status, Figures: FiguresOf(k.Values)}
			if k.Hours.IsPositive() && k.Flowed() {
				measured = append(measured, one.Figures)
			}
		case d > in.Today:
			one = Day{Day: d, Source: Future}
		case s.TooMany:
			one = Day{Day: d, Source: Missing}
		default:
			one = in.estimate(d)
			if one.Source == Estimate {
				s.EstimatedDays++
				s.EstimatedHeat = s.EstimatedHeat.Add(one.Heat.Decimal)
			}
		}
		if one.Status == nil {
			one.Status = []string{}
		}
		s.Totals = s.Totals.Add(one.Sums())
		s.HoursLost = s.HoursLost.Add(one.HoursLost.Decimal)
		s.Days = append(s.Days, one)
	}
	for _, x := range in.Settlements {
		s.Settled = s.Settled.Add(x.Difference)
	}
	if s.Settlements == nil {
		s.Settlements = []Settlement{}
	}
	s.MeansDays = len(measured)
	s.Means = Means{
		SupplyTemp: mean(measured, func(f Figures) Null { return f.SupplyTemp }),
		ReturnTemp: mean(measured, func(f Figures) Null { return f.ReturnTemp }),
		TempDiff:   mean(measured, func(f Figures) Null { return f.TempDiff }),
		FlowDiff:   mean(measured, func(f Figures) Null { return f.FlowDiff }),
	}
	s.Closing = s.Opening.Add(s.Totals).Add(s.Settled)
	s.PeriodHeat = s.Totals.Heat.Add(s.Settled.Heat).Add(s.Correction)
	return s
}
