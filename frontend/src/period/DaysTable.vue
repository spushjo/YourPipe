<script setup lang="ts">
import { computed } from 'vue'
import Icon from '../components/Icon.vue'
import { add, days, diff, num, ru, runs, short, weekday } from '../format'
import type { Day, Period } from '../types'
import { quantities } from './quantities'

const props = defineProps<{ p: Period; day?: string }>()
const emit = defineEmits<{ open: [day: string] }>()
const s = computed(() => props.p.statement)
const shown = computed(() => quantities.filter((q) => !props.day || q.narrow))
const flag = (d: Day) => props.p.flags[d.day]
const needs = (d: Day) => d.source === 'missing' || flag(d)?.choose || !!flag(d)?.asks?.length
const settledDays = computed(() => s.value.settlements.flatMap((x) => x.days.map((d) => d.day)))
</script>
<template>
  <section class="card table" :class="{ narrow: day }" aria-label="Дни периода">
    <div class="scroll"><table>
      <thead><tr>
        <th scope="col">Дата</th><th scope="col">Отметка</th>
        <th v-for="q in shown" :key="q.key" scope="col" class="n"><b>{{ q.sign }}</b>{{ q.word }},<br />{{ q.unit }}</th>
      </tr></thead>
      <tbody>
        <tr v-for="d in s.days" :key="d.day" :class="{ guess: d.source === 'estimate', needs: needs(d), chosen: d.day === day, future: d.source === 'future' }" @click="emit('open', d.day)">
          <th scope="row" class="date"><button type="button" :aria-label="`Открыть ${ru(d.day)}`" :aria-expanded="d.day === day" @click.stop="emit('open', d.day)">{{ short(d.day) }}</button> <span class="small soft">{{ weekday(d.day) }}</span></th>
          <td class="marks">
            <span v-if="d.source === 'missing'" class="mark no"><Icon name="warn" />нет данных</span>
            <span v-if="flag(d)?.choose" class="mark no"><Icon name="choose" />выбрать</span>
            <span v-if="flag(d)?.asks?.length" class="mark no"><Icon name="ask" />проверить</span>
            <span v-if="d.source === 'estimate'" class="mark guess"><Icon name="guess" />расчёт</span>
            <span v-if="d.source === 'typed'" class="mark"><Icon name="pencil" />вручную</span>
            <span v-if="flag(d)?.notes?.length" class="mark soft"><Icon name="note" />расход</span>
          </td>
          <td v-for="q in shown" :key="q.key" class="n" :class="{ heat: q.key === 'heat' }">{{ d.source === 'future' ? '' : num(d[q.key]) }}</td>
        </tr>
      </tbody>
      <tfoot>
        <tr><th scope="row" colspan="2"><b>Сумма за {{ days(s.days.filter((d) => d.source !== 'future').length) }}</b><span class="small soft">{{ s.means_days ? `средние по ${s.means_days} с показаниями` : '' }}</span></th>
          <td v-for="q in shown" :key="q.key" class="n"><span class="small soft">{{ q.mean ? 'среднее' : 'сумма' }}</span><b>{{ num(q.mean ? s.means[q.mean] : q.sum ? s.totals[q.sum] : s.hours_lost) }}</b></td></tr>
        <template v-for="x in s.settlements" :key="x.month">
          <tr class="settle"><th scope="row" colspan="2"><b>Перерасчёт</b><span class="small soft">{{ runs(x.days.map((d) => d.day)) }}: был расчёт, теперь показания</span></th>
            <td v-for="q in shown" :key="q.key" class="n">{{ q.sum ? num(x.difference[q.sum], true) : '' }}</td></tr>
        </template>
        <tr v-if="settledDays.length" class="all"><th scope="row" colspan="2"><b>Всего в журнале</b></th>
          <td v-for="q in shown" :key="q.key" class="n"><b>{{ q.key === 'heat' ? num(s.period_heat) : q.sum ? num((+s.totals[q.sum] + +s.settled[q.sum]).toFixed(4)) : '' }}</b></td></tr>
      </tfoot>
    </table></div>
  </section>
  <section v-if="!day" class="card table" aria-labelledby="ends">
    <div class="strip"><h2 id="ends">Показания на начало и конец</h2><span v-if="p.preliminary" class="end soft small">предварительные: прошлый период ещё не закрыт</span></div>
    <div class="body scroll" style="padding: 0 0 12px"><table>
      <thead><tr><th scope="col">Показания</th><th v-for="q in quantities.filter((q) => q.sum)" :key="q.key" scope="col" class="n"><b>{{ q.sign }}</b>{{ q.word }}, {{ q.unit }}</th></tr></thead>
      <tbody>
        <tr><td>На начало, {{ ru(add(s.first_day, -1)) }}</td><td v-for="q in quantities.filter((q) => q.sum)" :key="q.key" class="n">{{ num(s.opening[q.sum!]) }}</td></tr>
        <tr><td>На конец, {{ ru(s.last_day) }}</td><td v-for="q in quantities.filter((q) => q.sum)" :key="q.key" class="n">{{ num(s.closing[q.sum!]) }}</td></tr>
        <tr><td><b>За период</b></td><td v-for="q in quantities.filter((q) => q.sum)" :key="q.key" class="n"><b>{{ diff(s.opening[q.sum!], s.closing[q.sum!]) .replace('+', '') }}</b></td></tr>
      </tbody>
    </table></div>
  </section>
</template>
<style scoped>
.table { padding: 8px 0; }
tbody th, tfoot th { color: inherit; font-size: inherit; line-height: inherit; padding: 6px 6px 6px 20px; border-top: 1px solid var(--line); vertical-align: top; }
tbody tr { transition: background-color var(--t); }
.scroll tbody tr:has(button) { cursor: pointer; }
.scroll tbody tr:has(button):hover { background: var(--row-over); }
.date { white-space: nowrap; } .date button { border-radius: 4px; }
.guess { background: var(--second); font-style: italic; }
.needs { background: var(--warn); } .needs th { box-shadow: inset 4px 0 var(--bad); }
.table .scroll tbody tr.chosen { background: var(--chosen); }
.future { color: var(--soft); }
.marks { min-width: 104px; } .marks .mark { display: flex; width: max-content; }
.heat { font-weight: 500; }
tfoot td { border-top: 1px solid var(--line); vertical-align: bottom; } tfoot tr:first-child td, tfoot tr:first-child th { border-top: 2px solid var(--line-over); }
tfoot span.small { display: block; font-weight: 400; } tfoot b { display: block; }
.settle { background: var(--second); }
@media (max-width: 1220px) {
  table { font-size: 14px; } td, th { padding-left: 3px; padding-right: 3px; } th, th.n, tfoot span.small { font-size: 12px; } th.n b { font-size: 14px; }
  th:first-child, td:first-child { padding-left: 16px; } th:last-child, td:last-child { padding-right: 16px; }
  tbody th, tfoot th { font-size: 14px; padding-left: 16px; padding-right: 3px; } .marks { min-width: 92px; } .narrow .marks { min-width: 84px; }
}
</style>
