<script setup lang="ts">
import { computed } from 'vue'
import Icon from '../components/Icon.vue'
import { diff, differs, num, ru, short, sourceWord } from '../format'
import type { Cause, Day, Period, Statement } from '../types'
import { quantities } from './quantities'

const props = defineProps<{ p: Period }>()
const emit = defineEmits<{ close: [] }>()
const c = computed(() => props.p.correction!)
const shown = quantities.filter((q) => !q.key.startsWith('hours'))
const pairs = computed(() => c.value.was.days.map((was) => ({ was, now: c.value.now.days.find((d) => d.day === was.day)! })).filter((x) => x.now && (x.was.source !== x.now.source || shown.some((q) => differs(x.was[q.key], x.now[q.key])))))
const cause = (d: string) => c.value.causes?.find((x) => x.day === d)
function why(x: { was: Day; now: Day }) {
  const k: Cause | undefined = cause(x.was.day)
  if (x.was.source === 'estimate' && (x.now.source === 'reading' || x.now.source === 'typed')) return 'вместо расчёта пришли показания'
  if (k?.file) return `в файле «${k.file.file_name}», строка ${k.file.line}, другое значение`
  if (k?.entry?.kind === 'typed') return `исправлено вручную, ${k.entry.person}: ${k.entry.reason}`
  if (k?.entry) return `введённое убрано, ${k.entry.person}: ${k.entry.reason}`
  if (x.now.source === 'estimate') return 'расчёт сделан из изменившихся дней'
  return 'значение изменилось'
}
const other = computed(() => (c.value.causes ?? []).filter((x) => x.kind === 'opening' || x.kind === 'settlement'))
const cells = (s: Statement, kind: 'all' | 'end') => shown.map((q) => (kind === 'end' ? (q.sum ? s.closing[q.sum] : undefined) : q.mean ? s.means[q.mean] : q.key === 'heat' ? s.period_heat : q.sum ? (+s.totals[q.sum] + +s.settled[q.sum]).toFixed(4) : undefined))
const rows = computed(() => [
  { name: 'За период', note: 'сумма или среднее', was: cells(c.value.was, 'all'), now: cells(c.value.now, 'all') },
  ...pairs.value.map((x) => ({ name: short(x.was.day), note: x.was.source === x.now.source ? '' : `${sourceWord[x.was.source]} → ${sourceWord[x.now.source]}`, was: shown.map((q) => x.was[q.key]), now: shown.map((q) => x.now[q.key]) })),
  { name: 'На конец', note: 'показания', was: cells(c.value.was, 'end'), now: cells(c.value.now, 'end') },
])
</script>
<template>
  <section class="card">
    <div class="strip"><span class="sign" :class="c.forced ? 'no' : 'info'"><Icon :name="c.forced ? 'warn' : 'swap'" :size="16" /></span><h2>{{ c.forced ? 'Показания изменились после закрытия' : 'Вместо расчёта пришли показания' }}</h2>
      <div class="end"><button class="btn" :class="{ first: c.forced }" type="button" :disabled="!!c.blockers.length" @click="emit('close')">Закрыть заново</button></div></div>
    <div class="body">
      <p class="sum">Тепло за период: {{ num(c.was.period_heat) }} → <b>{{ num(c.now.period_heat) }} Гкал</b> <span class="nowrap">({{ diff(c.was.period_heat, c.now.period_heat) }})</span></p>
      <p v-if="c.sent_on">Журнал, переданный {{ ru(c.sent_on) }}, не меняется. Рядом с ним встанет исправленный журнал № {{ c.number }}, его нужно передать поставщику.</p>
      <p v-else-if="c.forced">Журнал ещё не передан, поэтому новый просто займёт его место.</p>
      <p v-else>Делать ничего не обязательно: разница войдёт в следующий журнал. Но этот ещё не передан, и его можно закрыть заново, тогда в нём сразу будут показания.</p>
      <p v-if="c.later?.length">После этого заново закройте и {{ c.later.join(', ') }}: там изменятся показания на начало.</p>
      <p v-for="b in c.blockers" :key="b.text" class="row"><span class="mark no"><Icon name="warn" />мешает</span>{{ b.text }}</p>
      <h3>Почему изменилось</h3>
      <div class="why">
        <template v-for="x in pairs" :key="x.was.day"><b>{{ short(x.was.day) }}</b><span>{{ why(x) }}</span><span class="n">{{ num(x.was.heat) }} → {{ num(x.now.heat) }} Гкал</span><b class="n">{{ diff(x.was.heat, x.now.heat) }}</b></template>
        <template v-for="x in other" :key="x.kind + x.day"><b>{{ x.kind === 'opening' ? 'Начало' : 'Перерасчёт' }}</b><span>{{ x.kind === 'opening' ? 'изменились показания прошлого периода на конец' : 'изменилась разница за прошлый период' }}</span><span /><span /></template>
        <b class="all">Всего</b><span class="all" /><span class="n all">{{ num(c.was.period_heat) }} → {{ num(c.now.period_heat) }} Гкал</span><b class="n all">{{ diff(c.was.period_heat, c.now.period_heat) }}</b>
      </div>
    </div>
    <div class="scroll"><table>
      <thead><tr><th scope="col">Было, стало, разница</th><th /><th v-for="q in shown" :key="q.key" scope="col" class="n"><b>{{ q.sign }}</b>{{ q.word }},<br />{{ q.unit }}</th></tr></thead>
      <tbody v-for="r in rows" :key="r.name">
        <tr><th scope="rowgroup" rowspan="3"><b>{{ r.name }}</b><span class="small soft">{{ r.note }}</span></th><td class="soft">было</td><td v-for="(v, i) in r.was" :key="i" class="n">{{ v === undefined ? '' : num(v) }}</td></tr>
        <tr><td class="soft">стало</td><td v-for="(v, i) in r.now" :key="i" class="n"><b>{{ v === undefined ? '' : num(v) }}</b></td></tr>
        <tr><td class="soft">разница</td><td v-for="(v, i) in r.now" :key="i" class="n soft">{{ v === undefined ? '' : diff(r.was[i], v) }}</td></tr>
      </tbody>
    </table></div>
  </section>
</template>
<style scoped>
.body { display: grid; gap: 6px; } .sum { font-size: 17px; line-height: 26px; } h3 { margin-top: 10px; }
.why { display: grid; grid-template-columns: max-content minmax(0, 1fr) max-content max-content; row-gap: 6px; } .why > * { padding-right: 16px; } .why > :nth-child(4n) { padding-right: 0; } .why .all { border-top: 1px solid var(--line); padding-top: 6px; }
.scroll { border-top: 1px solid var(--line); padding-bottom: 14px; }
tbody th { color: inherit; font-size: inherit; line-height: inherit; border-top: 1px solid var(--line); vertical-align: top; } tbody th span { display: block; } tbody tr + tr td { border-top: 0; padding-top: 0; padding-left: 6px; } tbody tr:first-child td { padding-left: 6px; }
@media (max-width: 1220px) {
  table { font-size: 14px; } td, th { padding-left: 3px; padding-right: 3px; } th, th.n, tfoot span.small { font-size: 12px; } th.n b { font-size: 14px; }
  th:first-child, td:first-child { padding-left: 16px; } th:last-child, td:last-child { padding-right: 16px; }
  tbody th { font-size: 14px; } tbody tr td:nth-child(n) { padding-left: 3px; }
}
</style>
