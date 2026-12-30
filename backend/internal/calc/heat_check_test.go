package calc_test

import (
	"encoding/json"
	"os"
	"testing"

	"github.com/shopspring/decimal"

	"github.com/spushjo/yourpipe/backend/internal/archive"
	"github.com/spushjo/yourpipe/backend/internal/calc"
	"github.com/spushjo/yourpipe/backend/internal/day"
)

const root = "../../../"

// The checks over every day of the sample: on the readings as they are, and on three wrong profiles.
func TestChecksOverTheSample(t *testing.T) {
	var want struct {
		Sizes map[string]json.Number `json:"sizes"`
	}
	raw, err := os.ReadFile(root + "tools/reference/expected/heat_check.json")
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(raw, &want); err != nil {
		t.Fatal(err)
	}
	days := map[day.Date]calc.Known{}
	for _, name := range []string{"tools/reference/expected/history.csv", "docs/discovery/sources/one_input_example1.csv"} {
		body, err := os.ReadFile(root + name)
		if err != nil {
			t.Fatal(err)
		}
		for _, l := range archive.Read(body, "", "2026-11-23").Lines {
			days[l.Day] = calc.Known{Values: l.Values, Source: calc.Read}
		}
	}
	got := map[string]int{"rows": len(days)}
	for d, k := range days {
		if k.Heat.IsPositive() {
			got["warm"]++
		}
		count := func(name, check, level string, change func(v *calc.Values)) {
			v := k.Values
			change(&v)
			for _, f := range calc.Ask(d, v, true, nil) {
				if f.Check == check && f.Level == level && v.Heat.IsPositive() {
					got[name]++
				}
			}
		}
		same := func(*calc.Values) {}
		count("asks_as_it_is", "heat_mismatch", "ask", same)
		count("balance_asks", "mass_balance", "ask", same)
		count("balance_notes", "mass_balance", "note", same)
		count("asks_volumes_exchanged", "heat_mismatch", "ask", func(v *calc.Values) { v.SupplyVolume, v.ReturnVolume = v.ReturnVolume, v.SupplyVolume })
		count("asks_temperatures_exchanged", "heat_mismatch", "ask", func(v *calc.Values) { v.SupplyTemp, v.ReturnTemp = v.ReturnTemp, v.SupplyTemp })
		count("asks_gigajoules", "heat_mismatch", "ask", func(v *calc.Values) { v.Heat = v.Heat.Mul(decimal.RequireFromString("4.1868")) })
	}
	for name, n := range got {
		if w := want.Sizes[name].String(); w != "" && w != decimal.NewFromInt(int64(n)).String() {
			t.Errorf("%s: %d, want %s", name, n, w)
		}
	}
	t.Log(got)
}
