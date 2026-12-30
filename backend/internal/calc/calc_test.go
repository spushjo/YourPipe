package calc

import "testing"

func TestDensity(t *testing.T) {
	for in, want := range map[string]string{"0": "999.84", "20": "998.2", "50": "988.04", "65.54": "980.26", "75.45": "974.58", "90": "965.32", "105.41": "954.41", "150": "916.83"} {
		if got := Density(dec(in)); !got.Equal(dec(want)) {
			t.Errorf("density at %s: %s, want %s", in, got, want)
		}
	}
	if got := Mass(dec("292.3"), val(dec("76.39"))); !got.Decimal.Equal(dec("284.7")) {
		t.Errorf("mass %s", got.Decimal)
	}
}
