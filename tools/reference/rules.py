"""The rules of docs/spec/numbers.md, docs/spec/journal/hard-months.md and docs/spec/meters/models-and-forms.md, written a second time and independently, so that the product can be checked against them."""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal, getcontext

from read import Reading

getcontext().prec = 50
CENT, DAY_HOURS, LIMIT_DAYS, LIMIT_HOURS = Decimal("0.01"), Decimal(24), 15, 360
D = Decimal
KELL = [D("999.83952"), D("16.945176"), D("-7.9870401e-3"), D("-46.170461e-6"), D("105.56302e-9"), D("-280.54253e-12")]
QUANTITIES = ("v1", "v2", "m1", "m2", "heat", "hours")
MWH = D("1.163")  # MWh in a Gcal (D-60)


def rounded(x: Decimal, step: Decimal = CENT) -> Decimal:
    return x.quantize(step, ROUND_HALF_UP)


def density(t: Decimal) -> Decimal:
    """kg/m3 of water at 101.325 kPa from 0 to 150 degrees, G. S. Kell, J. Chem. Eng. Data 20 (1975) 97, equation 16; to 0.01."""
    value = D(0)
    for c in reversed(KELL):
        value = value * t + c
    return rounded(value / (1 + D("16.879850e-3") * t))


def mass(volume: Decimal, t: Decimal | None) -> Decimal:
    return rounded(volume * density(t) / 1000) if volume else D("0.00")


@dataclass(frozen=True)
class Span:
    """Days without readings of their own between two known totals of the meter: what they used together is measured, and spread evenly (D-43, D-47)."""

    first: dt.date
    last: dt.date
    used: dict[str, Decimal]  # of QUANTITIES, those the meter counts, and "mwh" if it counts heat so
    by_hand: bool = False  # between two readings a person typed
    failed: tuple[dt.date, ...] = ()  # of a meter read by hand: the days on which the keeper says that it failed (D-61)

    def count(self) -> int:
        return (self.last - self.first).days + 1

    def lost(self) -> Decimal:
        return DAY_HOURS * self.count() - self.used["hours"] if "hours" in self.used else D(0)

    def lost_on(self, day: dt.date) -> Decimal | None:
        """Of a meter read by hand: the hours the display is short of belong to the days the keeper named, at most 24 to each. Of any other day nobody knows them."""
        if day not in self.failed:
            return None
        return shares(max(D(0), min(self.lost(), DAY_HOURS * len(self.failed))), len(self.failed))[self.failed.index(day)]


@dataclass
class Day:
    """One day of a journal."""

    day: dt.date
    source: str  # reading, estimate, missing, spread
    reading: Reading | None = None
    estimated_from: tuple[dt.date, ...] = ()  # the full days whose mean an estimate is
    masses: tuple[Decimal, Decimal] | None = None  # of an estimate: the mean of the masses, not the mass of the mean volume
    cause: str | None = None  # heat_off, meter_failed
    typed: str | None = None  # the reason, if a person typed the values; the day counts like a reading
    span: Span | None = None  # of a share: the days it was spread over
    repeated: bool = False  # an estimate that repeats one full day, for a supplier who wants it so (D-16)

    def value(self, name: str) -> Decimal | None:
        r = self.reading
        if r is None:
            return None
        if self.masses and name in ("m1", "m2"):
            return self.masses[name == "m2"]
        if name == "lost" and self.by_hand():
            return self.span.lost_on(self.day)
        return {"m1": lambda: supply_mass(r), "m2": lambda: return_mass(r), "lost": lambda: None if r.hours is None else DAY_HOURS - r.hours}.get(name, lambda: getattr(r, name))()

    def by_hand(self) -> bool:
        """A share of what the display counted between two typed readings (D-47)."""
        return self.span is not None and self.span.by_hand

    def measured(self) -> bool:
        """What the meter counted, for this day alone or together with its neighbours."""
        return self.source in ("reading", "spread")

    def failed_day(self) -> bool:
        return self.counting_cause() == "meter_failed"

    def counting_cause(self) -> str | None:
        """A cause counts only while the day has a reading that lost more than an hour; late readings can make it void."""
        if self.by_hand():
            return self.cause
        lost = self.source == "reading" and not normal(self.reading) or self.source == "spread" and self.span.lost() > 1  # nobody knows on which of its days
        return self.cause if lost else None


@dataclass(frozen=True)
class Settlement:
    """Real readings in place of the estimated days of an earlier journal: a line in the next one (D-41)."""

    first: dt.date  # the earlier period
    last: dt.date
    days: tuple[dt.date, ...]
    estimated: dict[str, Decimal]
    measured: dict[str, Decimal]
    explained: tuple[Day, ...] = ()  # those of the days that lost more than an hour, with their cause

    def difference(self, name: str) -> Decimal:
        return self.measured[name] - self.estimated[name]


@dataclass
class Period:
    first: dt.date
    last: dt.date
    opening: dict[str, Decimal]
    days: list[Day] = field(default_factory=list)
    supplier: dict[str, Decimal] = field(default_factory=dict)  # "unread": for the days nobody read (D-16); "failed": for those on which the meter failed (D-42)
    settled: list[Settlement] = field(default_factory=list)
    system: str = "closed"  # or open: means are weighted by mass (D-45)

    def quantities(self) -> tuple[str, ...]:
        return (*QUANTITIES, "mwh") if "mwh" in self.opening else QUANTITIES

    def settlement(self, name: str) -> Decimal:
        return sum((s.difference(name) for s in self.settled if name in s.measured), D(0))

    def total(self, name: str, days=None) -> Decimal | None:
        """None for what this meter doesn't measure: it has no opening reading either. And for the lost hours of a meter read by hand, unless the keeper said that it failed (D-61)."""
        if self.opening.get("hours" if name == "lost" else name) is None:
            return None
        found = [d.value(name) for d in (self.days if days is None else days) if d.reading]
        return None if name == "lost" and found and not any(x is not None for x in found) else sum((x or D(0) for x in found), D(0))

    def closing(self) -> dict[str, Decimal | None]:
        return {q: None if self.opening[q] is None else self.opening[q] + self.total(q) + self.settlement(q) for q in self.quantities()}

    def worked(self) -> list[Day]:
        """Days with real readings on which water flowed: the only ones a mean is made of (D-34)."""
        return [d for d in self.days if d.source == "reading" and d.reading.hours > 0 and flowed(d.reading)]

    def mean(self, value) -> Decimal | None:
        days = self.worked()
        return rounded(sum((value(d.reading) for d in days), D(0)) / len(days)) if days else None

    def mean_temperatures(self) -> tuple[Decimal | None, Decimal | None, Decimal | None]:
        """t1, t2 and their difference. Closed system: plain means of the days (D-34). Open system: weighted by the mass of the same pipe, and the difference of these two (D-45)."""
        if self.system == "closed":
            return self.mean(lambda r: r.t1), self.mean(lambda r: r.t2), self.mean(lambda r: r.t1 - r.t2)
        if not (days := self.worked()):
            return None, None, None
        weighted = lambda m, t: rounded(sum(d.value(m) * getattr(d.reading, t) for d in days) / sum(d.value(m) for d in days))  # noqa: E731
        t1, t2 = weighted("m1", "t1"), weighted("m2", "t2")
        return t1, t2, t1 - t2

    def balance(self) -> Decimal | None:
        """Supply mass minus return mass over the days with readings and flow, in per cent of the supply (points 92 and 115 judge it over the period)."""
        days = [d for d in self.worked() if d.value("m1") and d.value("m2")]
        m1 = sum((d.value("m1") for d in days), D(0))
        return rounded((m1 - sum((d.value("m2") for d in days), D(0))) / m1 * 100) if m1 else None

    def failed(self) -> list[Day]:
        return [d for d in self.days if d.failed_day()]

    def failed_hours(self) -> Decimal:
        return self.total("lost", self.failed())

    def correction(self) -> Decimal:
        """Point 61: measured heat / hours worked x hours lost, for the days whose cause is a failed meter (D-18), until the supplier's figure for them takes its place (D-42)."""
        if "failed" in self.supplier or "failed" in self.needs_supplier():
            return D("0.00")
        real = [d for d in self.days if d.measured()]
        return rounded(self.total("heat", real) * self.failed_hours() / self.total("hours", real)) if self.failed() else D("0.00")

    def unread(self) -> list[Day]:
        return [d for d in self.days if d.source == "missing"]

    def needs_supplier(self) -> list[str]:
        """What the period waits for: a figure for days that are neither read nor estimated, and one for a failure of more than 360 hours, or in a period without an hour of work."""
        worked = self.total("hours", [d for d in self.days if d.measured()])
        return ["unread"] * bool(self.unread()) + ["failed"] * bool(self.failed_hours() > LIMIT_HOURS or self.failed() and not worked)

    def heat(self) -> Decimal | None:
        """The heat a journal reports for the period (D-16, D-33, D-41, D-42): what was measured always stays. None while a figure is missing."""
        if set(self.needs_supplier()) - set(self.supplier):
            return None
        return self.total("heat") + self.settlement("heat") + self.correction() + sum(self.supplier.values(), D(0))


def supply_mass(r: Reading) -> Decimal | None:
    """As the meter recorded it (D-19), otherwise volume times density; None if there is no volume, or no temperature for it."""
    return r.m1 if r.m1 is not None else None if r.v1 is None or r.v1 and r.t1 is None else mass(r.v1, r.t1)


def return_mass(r: Reading) -> Decimal | None:
    return r.m2 if r.m2 is not None else None if r.v2 is None or r.v2 and r.t2 is None else mass(r.v2, r.t2)


def computed_heat(r: Reading, cold: Decimal | None = None) -> Decimal:
    """What the meter should have counted: a closed system, or with the temperature of the cold water an open one or hot water (D-45)."""
    m1, m2 = supply_mass(r), return_mass(r)
    return m1 * (r.t1 - r.t2) / 1000 if cold is None else (m1 * (r.t1 - cold) - ((m2 or D(0)) * (r.t2 - cold) if r.t2 is not None else 0)) / 1000


def flowed(r: Reading) -> bool:
    """Water went through: by volume, or by mass where a meter gives no volume."""
    return (r.m1 if r.v1 is None else r.v1) > 0


def shares(total: Decimal, count: int) -> list[Decimal]:
    """An even share for each day, rounded so that the days up to any of them add up to the rounded part; the last takes the exact rest."""
    upto = [rounded(total * k / count) for k in range(count)] + [total]
    return [b - a for a, b in zip(upto, upto[1:])]


def spread(span: Span, like: list[Reading] = ()) -> dict[dt.date, Day]:
    """The days of a span. `like`: the full days beside it, whose mean temperatures only serve to turn volume into mass."""
    parts = {q: shares(x, span.count()) for q, x in span.used.items()}
    mean = lambda f: rounded(sum((f(r) for r in like), D(0)) / len(like)) if like else None  # noqa: E731
    out = {}
    for i in range(span.count()):
        day = span.first + dt.timedelta(days=i)
        r = Reading(day, (), *(parts[q][i] if q in parts else None for q in ("hours", "heat", "v1", "v2")), mean(lambda r: r.t1), mean(lambda r: r.t2),
                    m1=parts["m1"][i] if "m1" in parts else None, m2=parts["m2"][i] if "m2" in parts else None, mwh=parts["mwh"][i] if "mwh" in parts else None)
        out[day] = Day(day, "spread", r, span=span, cause="meter_failed" if day in span.failed else None)
    return out


def normal(r: Reading) -> bool:
    return DAY_HOURS - r.hours <= 1


def full(r: Reading) -> bool:
    """Only such a day feeds an estimate: 24 hours of work, and water flowed (D-16)."""
    return r.hours == DAY_HOURS and flowed(r) and not r.constant


def estimate(day: dt.date, sources: list[Reading], repeated: bool = False) -> Day:
    """The mean of full days, every value rounded as it is printed, so that the days add up."""
    if not sources:
        return Day(day, "missing")
    mean = lambda f: rounded(sum((f(r) for r in sources), D(0)) / len(sources))  # noqa: E731
    values = {name: mean(lambda r, name=name: getattr(r, name)) for name in ("hours", "heat", "v1", "v2", "t1", "t2")}
    return Day(day, "estimate", Reading(day, (), **values), tuple(r.day for r in sources), (mean(supply_mass), mean(return_mass)), repeated=repeated)


def settle(earlier: Period, readings: list[Reading], causes: dict[dt.date, str] | None = None) -> Settlement | None:
    """What a later file says about the days that an earlier journal estimated (D-41). A failed meter among them adds heat to the earlier period, so that one is corrected instead (D-25)."""
    real = {r.day: Day(r.day, "reading", r, cause=(causes or {}).get(r.day)) for r in readings}
    assert not any(real[d.day].counting_cause() == "meter_failed" for d in earlier.days if d.source == "estimate" and d.day in real)
    days = [d for d in earlier.days if d.source == "estimate" and d.day in real]
    total = lambda found: {q: sum((d.value(q) for d in found), D(0)) for q in QUANTITIES}  # noqa: E731
    return Settlement(earlier.first, earlier.last, tuple(d.day for d in days), total(days), total([real[d.day] for d in days]),
                      tuple(real[d.day] for d in days if real[d.day].counting_cause())) if days else None


def period(first: dt.date, last: dt.date, readings: list[Reading], opening: dict[str, Decimal], causes: dict[dt.date, str] | None = None,
           before: list[Reading] = (), after: list[Reading] = (), supplier: dict[str, Decimal] | None = None, settled: Settlement | None = None, repeat: bool = False) -> Period:
    """Fill the days: readings, and estimates. A gap with full days on both sides is the mean of the nearest on each side (D-43), any other the mean of the last three before it (D-16).

    `before` and `after` hold the real readings of the periods beside this one, of the same meter. `repeat`: the supplier wants the last full days repeated, not their mean (D-16)."""
    known = {r.day: r for r in [*before, *readings, *after]}
    wanted = [first + dt.timedelta(days=i) for i in range((last - first).days + 1)]
    p = Period(first, last, opening, supplier=supplier or {}, settled=[settled] if settled else [])
    estimating = sum(d not in known for d in wanted) <= LIMIT_DAYS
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
        full_before = [r for d, r in sorted(known.items()) if d < wanted[i] and full(r)]
        earlier = full_before[-3:]
        later = [r for d, r in sorted(known.items()) if d > wanted[i + gap - 1] and full(r)][:1]
        sources = (earlier[-1:] + later if earlier and later else earlier) if estimating else []
        if repeat and sources and not later:
            again = full_before[-gap:]
            p.days += [estimate(d, [again[k % len(again)]], True) for k, d in enumerate(wanted[i:i + gap])]
        else:
            p.days += [estimate(d, sources) for d in wanted[i:i + gap]]
        i += gap
    return p
