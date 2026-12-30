import type { Finding } from './types'

const nbsp = '\u00a0'

/** A decimal text in hundredths, rounded half away from zero. No binary fraction ever holds a figure. */
export function cents(s: string): bigint {
  const [, sign, whole, part = ''] = /^(-?)(\d+)(?:\.(\d+))?$/.exec(s)!
  const n = BigInt(whole + part.padEnd(2, '0').slice(0, 2)) + (part[2] >= '5' ? 1n : 0n)
  return sign ? -n : n
}
function write(n: bigint, plus: boolean) {
  const digits = (n < 0n ? -n : n).toString().padStart(3, '0')
  const whole = digits.slice(0, -2).replace(/\B(?=(\d{3})+$)/g, nbsp)
  return (n < 0n ? '−' : plus && n > 0n ? '+' : '') + whole + ',' + digits.slice(-2)
}
/** 35 583,89; an empty value is a dash. */
export const num = (s?: string | null, plus = false) => (s == null || s === '' ? '—' : write(cents(s), plus))
export const diff = (a?: string | null, b?: string | null) => (a == null || b == null ? '—' : write(cents(b) - cents(a), true))
export const differs = (a?: string | null, b?: string | null) => (a == null || b == null ? a !== b : cents(a) !== cents(b))
/** For a field: 272,60 without spaces and with a plain minus. */
export const plain = (s?: string | null) => (s == null ? '' : num(s).replaceAll(nbsp, '').replace('−', '-'))

export function count(n: number, one: string, few: string, many: string) {
  const a = n % 10, b = n % 100
  return `${n}${nbsp}${a === 1 && b !== 11 ? one : a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many}`
}
export const days = (n: number) => count(n, 'день', 'дня', 'дней')

// Dates are texts, 2026-10-22, and never pass through a time zone.
export const ru = (d: string) => `${d.slice(8)}.${d.slice(5, 7)}.${d.slice(0, 4)}`
export const short = (d: string) => `${d.slice(8)}.${d.slice(5, 7)}`
const at = (d: string) => new Date(d + 'T00:00:00Z')
export const add = (d: string, n: number) => new Date(at(d).getTime() + n * 864e5).toISOString().slice(0, 10)
export const between = (a: string, b: string) => Math.round((at(b).getTime() - at(a).getTime()) / 864e5) + 1
export const weekday = (d: string) => ['вс', 'пн', 'вт', 'ср', 'чт', 'пт', 'сб'][at(d).getUTCDay()]
const months = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря']
export const long = (d: string) => `${+d.slice(8)} ${months[+d.slice(5, 7) - 1]} ${d.slice(0, 4)}`
export const span = (a: string, b: string) => (a === b ? ru(a) : a.slice(0, 4) === b.slice(0, 4) ? `${short(a)}–${ru(b)}` : `${ru(a)}–${ru(b)}`)
/** Runs of neighbouring days: 12.10–13.10, 22.10–23.10.2026 */
export function runs(list: string[]) {
  const out: [string, string][] = []
  for (const d of list) {
    const last = out.at(-1)
    if (last && add(last[1], 1) === d) last[1] = d
    else out.push([d, d])
  }
  return out.map(([a, b], i) => (i < out.length - 1 && a.slice(0, 4) === out.at(-1)![1].slice(0, 4) ? (a === b ? short(a) : `${short(a)}–${short(b)}`) : span(a, b))).join(', ')
}
export function list(all: string[]) {
  const t = all.map((d, i) => (i < all.length - 1 ? short(d) : ru(d)))
  return t.length < 2 ? t.join('') : t.slice(0, -1).join(', ') + ' и ' + t.at(-1)
}
/** 24.10.2026 as somebody types it; undefined if it is no day. */
export function parse(s: string): string | undefined {
  const m = /^\s*(\d{1,2})[.,/ ](\d{1,2})[.,/ ](\d{4})\s*$/.exec(s)
  if (!m) return
  const d = `${m[3]}-${m[2].padStart(2, '0')}-${m[1].padStart(2, '0')}`
  const t = at(d)
  return isNaN(t.getTime()) || t.toISOString().slice(0, 10) !== d ? undefined : d
}
const clock = new Intl.DateTimeFormat('ru', { timeZone: 'Asia/Vladivostok', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' })
export const moment = (s: string) => clock.format(new Date(s)).replace(',', ' в')

/** What a check has found, in one sentence that names both numbers. */
export function finding(f: Finding) {
  switch (f.check) {
    case 'heat_mismatch': return `Тепло ${num(f.got)} Гкал, а по объёму и температурам выходит ${num(f.expect)}.`
    case 'mass_balance': {
      const off = Math.abs(+f.got! - +f.expect!) / +f.expect! * 100
      return `По подаче ${num(f.expect)} т, по обратке ${num(f.got)} т: расходятся на ${off.toFixed(1).replace('.', ',')} %.`
    }
    case 'heat_without_hours': return `Прибор не работал весь день (Тш 0), а тепло или объём больше нуля.`
    case 'repeated_day': return `Все значения те же, что ${ru(f.day!)}. Так бывает, когда строку скопировали.`
  }
  return 'Значение похоже на ошибку.'
}
export const stateWord: Record<string, string> = { running: 'ещё идёт', open: 'открыт', closed: 'закрыт', stale: 'закрыт, показания изменились' }
export const sourceWord: Record<string, string> = { reading: 'показания', typed: 'вручную', estimate: 'расчёт', missing: 'нет данных', future: '' }
