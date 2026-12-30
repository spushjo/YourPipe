export type Source = 'reading' | 'typed' | 'estimate' | 'missing' | 'future'
export interface Figures {
  hours_worked: string | null; hours_lost: string | null; supply_volume: string | null; return_volume: string | null; supply_mass: string | null; return_mass: string | null
  flow_difference: string | null; supply_temperature: string | null; return_temperature: string | null; temperature_difference: string | null; heat: string | null
}
export type Quantity = keyof Figures
export interface Day extends Figures { day: string; source: Source; status: string[] | null; basis?: string[] }
export interface Sums { supply_volume: string; return_volume: string; supply_mass: string; return_mass: string; heat: string; hours_worked: string }
export interface Settlement { month: string; days: { day: string; estimated: Figures; measured: Figures }[]; estimated: Sums; measured: Sums; difference: Sums }
export interface Statement {
  month: string; first_day: string; last_day: string; days: Day[]; opening: Sums; totals: Sums; hours_lost: string; settlements: Settlement[]; settled: Sums; closing: Sums
  means: { supply_temperature: string | null; return_temperature: string | null; temperature_difference: string | null; flow_difference: string | null }
  means_days: number; period_heat: string; estimated_days: number; estimated_heat: string; too_many: boolean
}
export interface Values { heat: string; supply_volume: string; return_volume: string; supply_temperature: string | null; return_temperature: string | null; hours_worked: string }
export interface Finding { check: string; level: string; field?: string; got?: string; expect?: string; day?: string }
export interface Reading { id: string; day: string; file_id: string; file_name: string; line: number; values: Values; at: string; person: string }
export interface Entry { id: string; day: string; kind: 'typed' | 'kept' | 'released'; values: Values | null; reason: string; at: string; person: string }
export interface Origin { reading?: Reading; entry?: Entry }
export interface Answer { day: string; check: string; note: string; at: string; person: string }
export interface DayView {
  day: string; month: string; token: string; now: Day; frozen: Day | null; frozen_origin: Origin; origin: Origin; offer: Reading | null; readings: Reading[]; entries: Entry[]; answers: Answer[]
  asks: Finding[] | null; notes: Finding[] | null; around: Day[]; closed: boolean; can_type: boolean
  bad_line: { file: string; file_id: string; line: number; title: string; got: string; reason: string; values: Record<string, string> } | null
}
export interface Blocker { kind: string; text: string; days?: string[]; month?: string }
export interface Mark { id: string; kind: string; day: string; reason: string; at: string; person: string }
export interface Journal {
  id: string; number: number; made_on: string; replaces_sent_on: string; state: 'making' | 'ready' | 'failed' | 'sent' | 'accepted' | 'returned'; heat: string; marks: Mark[] | null
  notes: string[] | null; can_undo: boolean; current: boolean; missing: string[]; sent_from: string; sent_to: string
}
export interface Cause { kind: string; day?: string; month?: string; file?: Reading; entry?: Entry; arose: string }
export interface Correction { causes: Cause[] | null; was: Statement; now: Statement; number: number; sent_on: string; forced: boolean; later: string[] | null; blockers: Blocker[] }
export interface Head { organisation: string; address: string; street: string; phone: string; contract: string; responsible: string; identifier: string; model: string; serial: string }
export interface Period {
  month: string; name: string; state: 'running' | 'open' | 'closed' | 'stale'; today: string; head: Head; due: string; statement: Statement; fingerprint: string; previous?: string; next?: string
  per_day: { heat: string; month?: string; other: string | null; percent: string | null }
  move: { from?: string; reason?: string; min: string; max: string; next: string; next_to: string; can: boolean }
  blockers: Blocker[]; infos: Blocker[]; flags: Record<string, { choose: boolean; asks: Finding[] | null; notes: Finding[] | null; late: boolean }>
  correction?: Correction; journals: Journal[]; preliminary: boolean
}
export interface Bad { line: number; day?: string; cells: string[] | null; column: number; title: string; reason: string; got: string; other?: number; has: string; month: string }
export interface FileView {
  id: string; name: string; at: string; person: string; state: 'accepted' | 'waiting' | 'unwanted'; waits: string; meter: boolean
  result: { device: string; serial: string; missing?: string[]; order: string; example: string; choices?: string[]; total: number; head: string[][] | null; rows: number; before: number; new: number; same: number; changed: number; bad: Bad[] | null }
  first?: string; last?: string; days: number; counting: string
  stale: { month: string; name: string; was: string; now: string; days: string[]; sent_on: string; number: number }[]
  bad: Bad[]; choose: string[]; check: { day: string; month: string; asks: Finding[] }[]
  missing: { month: string; name: string; days: string[]; over: boolean; new_day: string; heat: string }[]
  settled: { month: string; into: string; days: string[]; heat: string; closed: boolean }[]
  months: { month: string; name: string; first: string; last: string; state: string; new: number; same: number; changed: number }[]
  address: string; device: string
}
export interface AppState { today: string; organisation: string; person: string; months: { month: string; name: string; state: string; needs: boolean }[]; start: string; waiting: number }
