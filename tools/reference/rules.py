"""The rules of docs/spec/numbers.md, and of docs/spec/modules/periods/calculation.md for lost hours and the supplier's heat, written a second time and independently, so that the product can be checked against them."""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal, getcontext

from read import Reading

getcontext().prec = 50
CENT, DAY_HOURS, LIMIT_DAYS = Decimal("0.01"), Decimal(24), 15
D = Decimal
KELL = [D("999.83952"), D("16.945176"), D("-7.9870401e-3"), D("-46.170461e-6"), D("105.56302e-9"), D("-280.54253e-12")]
QUANTITIES = ("v1", "v2", "m1", "m2", "heat", "hours")


def rounded(x: Decimal, step: Decimal = CENT) -> Decimal:
    return x.quantize(step, ROUND_HALF_UP)


def density(t: Decimal) -> Decimal:
    """kg/m3 of water at 101.325 kPa from 0 to 150 degrees, G. S. Kell, J. Chem. Eng. Data 20 (1975) 97, equation 16; to 0.01."""
    value = D(0)
    for c in reversed(KELL):
        value = value * t + c
    return rounded(value / (1 + D("16.879850e-3") * t))


def mass(volume: Decimal, t: Decimal) -> Decimal:
    return rounded(volume * density(t) / 1000)


@dataclass
class Day:
    """One day of a journal."""

    day: dt.date
    source: str  # reading, estimate, missing
    reading: Reading | None = None
    estimated_from: tuple[dt.date, ...] = ()  # the full days whose mean an estimate is
    masses: tuple[Decimal, Decimal] | None = None  # of an estimate: the mean of the masses, not the mass of the mean volume
    cause: str | None = None  # heat_off, meter_failed
    typed: str | None = None  # the reason, if a person typed the values; the day counts like a reading

    def value(self, name: str) -> Decimal | None:
        r = self.reading
        if r is None:
            return None
        if self.masses and name in ("m1", "m2"):
            return self.masses[name == "m2"]
        return {"m1": lambda: mass(r.v1, r.t1), "m2": lambda: mass(r.v2, r.t2), "lost": lambda: DAY_HOURS - r.hours}.get(name, lambda: getattr(r, name))()

    def counting_cause(self) -> str | None:
        """A cause counts only while the day has a reading that lost more than an hour; late readings can make it void."""
        return self.cause if self.source == "reading" and not normal(self.reading) else None


@dataclass(frozen=True)
class Settlement:
    """Real readings in place of the estimated days of an earlier journal: a line in the next one (D-41)."""

    first: dt.date  # the earlier period
    last: dt.date
    days: tuple[dt.date, ...]
    estimated: dict[str, Decimal]
    measured: dict[str, Decimal]

    def difference(self, name: str) -> Decimal:
        return self.measured[name] - self.estimated[name]


@dataclass
class Period:
    first: dt.date
    last: dt.date
    opening: dict[str, Decimal]
    days: list[Day] = field(default_factory=list)
    supplier_heat: Decimal | None = None
    settled: list[Settlement] = field(default_factory=list)

    def settlement(self, name: str) -> Decimal:
        return sum((s.difference(name) for s in self.settled), D(0))

    def total(self, name: str, days=None) -> Decimal:
        return sum((d.value(name) for d in (self.days if days is None else days) if d.reading), D(0))

    def closing(self) -> dict[str, Decimal]:
        return {q: self.opening[q] + self.total(q) + self.settlement(q) for q in QUANTITIES}

    def worked(self) -> list[Day]:
        """Days with real readings on which water flowed: the only ones a mean is made of (D-34)."""
        return [d for d in self.days if d.source == "reading" and d.reading.hours > 0 and d.reading.v1 > 0]

    def mean(self, value) -> Decimal | None:
        days = self.worked()
        return rounded(sum((value(d.reading) for d in days), D(0)) / len(days)) if days else None

    def failed(self) -> list[Day]:
        return [d for d in self.days if d.counting_cause() == "meter_failed"]

    def failed_hours(self) -> Decimal:
        return self.total("lost", self.failed())

    def correction(self) -> Decimal:
        """Point 61: measured heat / hours worked x hours lost, for the days whose cause is a failed meter (D-18). None beside the supplier's heat (D-16)."""
        if self.needs_supplier():
            return D("0.00")
        real = [d for d in self.days if d.source == "reading"]
        return rounded(self.total("heat", real) * self.failed_hours() / self.total("hours", real)) if self.failed() else D("0.00")

    def needs_supplier(self) -> bool:
        """More than 15 days without readings, more than 15 days of failure, or a failure in a period without an hour of work."""
        return sum(d.source != "reading" for d in self.days) > LIMIT_DAYS or too_much_failure([d.reading for d in self.days if d.source == "reading"], {d.day: d.cause for d in self.days})

    def heat(self) -> Decimal:
        """The heat a journal reports for the period (D-16, D-33, D-41)."""
        return (self.supplier_heat if self.needs_supplier() else self.total("heat") + self.correction()) + self.settlement("heat")


def normal(r: Reading) -> bool:
    return DAY_HOURS - r.hours <= 1


def full(r: Reading) -> bool:
    """Only such a day feeds an estimate: 24 hours of work, and water flowed (D-16)."""
    return r.hours == DAY_HOURS and r.v1 > 0


def estimate(day: dt.date, sources: list[Reading]) -> Day:
    """The mean of full days, every value rounded as it is printed, so that the days add up."""
    if not sources:
        return Day(day, "missing")
    mean = lambda f: rounded(sum((f(r) for r in sources), D(0)) / len(sources))  # noqa: E731
    values = {name: mean(lambda r, name=name: getattr(r, name)) for name in ("hours", "heat", "v1", "v2", "t1", "t2")}
    return Day(day, "estimate", Reading(day, (), **values), tuple(r.day for r in sources), (mean(lambda r: mass(r.v1, r.t1)), mean(lambda r: mass(r.v2, r.t2))))


def settle(earlier: Period, readings: list[Reading]) -> Settlement | None:
    """What a later file says about the days that an earlier journal estimated (D-41)."""
    real = {r.day: Day(r.day, "reading", r) for r in readings}
    days = [d for d in earlier.days if d.source == "estimate" and d.day in real]
    total = lambda found: {q: sum((d.value(q) for d in found), D(0)) for q in QUANTITIES}  # noqa: E731
    return Settlement(earlier.first, earlier.last, tuple(d.day for d in days), total(days), total([real[d.day] for d in days])) if days else None


def too_much_failure(readings: list[Reading], causes: dict[dt.date, str]) -> bool:
    """D-16 counts days, not hours: a day that lost 2 hours because the meter failed is a day of failure."""
    failed = [r for r in readings if causes.get(r.day) == "meter_failed" and not normal(r)]
    return len(failed) > LIMIT_DAYS or bool(failed and not sum(r.hours for r in readings))


def period(first: dt.date, last: dt.date, readings: list[Reading], opening: dict[str, Decimal], causes: dict[dt.date, str] | None = None,
           before: list[Reading] = (), after: list[Reading] = (), supplier_heat: Decimal | None = None, settled: Settlement | None = None) -> Period:
    """Fill the days: readings, and estimates. A gap with full days on both sides is the mean of the nearest on each side (D-43), any other the mean of the last three before it (D-16).

    `before` and `after` hold the real readings of the periods beside this one, of the same meter."""
    known = {r.day: r for r in [*before, *readings, *after]}
    wanted = [first + dt.timedelta(days=i) for i in range((last - first).days + 1)]
    p = Period(first, last, opening, supplier_heat=supplier_heat, settled=[settled] if settled else [])
    estimating = sum(d not in known for d in wanted) <= LIMIT_DAYS and not too_much_failure(readings, causes or {})
    i = 0
    while i < len(wanted):
        if wanted[i] in known:
            r = known[wanted[i]]
            p.days.append(Day(r.day, "reading", r, cause=(causes or {}).get(r.day)))
            i += 1
            continue
        gap = 0
        while i + gap < len(wanted) and wanted[i + gap] not in known:
            gap += 1
        earlier = [r for d, r in sorted(known.items()) if d < wanted[i] and full(r)][-3:]
        later = [r for d, r in sorted(known.items()) if d > wanted[i + gap - 1] and full(r)][:1]
        sources = (earlier[-1:] + later if earlier and later else earlier) if estimating else []
        p.days += [estimate(d, sources) for d in wanted[i:i + gap]]
        i += gap
    return p
