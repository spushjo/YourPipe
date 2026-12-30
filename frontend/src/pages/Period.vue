<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { get, newId, post } from '../api'
import Icon from '../components/Icon.vue'
import Close from '../dialogs/Close.vue'
import Contract from '../dialogs/Contract.vue'
import Mark from '../dialogs/Mark.vue'
import MoveEnd from '../dialogs/MoveEnd.vue'
import { days, num, ru, span, stateWord } from '../format'
import Attention from '../period/Attention.vue'
import Chart from '../period/Chart.vue'
import Correction from '../period/Correction.vue'
import DayPanel from '../period/DayPanel.vue'
import DaysTable from '../period/DaysTable.vue'
import JournalBlock from '../period/JournalBlock.vue'
import { choose, fail, loadState } from '../state'
import type { Period } from '../types'

const route = useRoute(), router = useRouter()
const month = route.params.month as string
const p = ref<Period>(), missing = ref(false), dialog = ref(''), menu = ref(false), busy = ref(false)
const day = computed(() => (typeof route.query.day === 'string' ? route.query.day : undefined))
const s = computed(() => p.value!.statement)
const empty = computed(() => p.value && (p.value.state === 'open' || p.value.state === 'running') && !s.value.days.some((d) => d.source === 'reading' || d.source === 'typed'))
let timer = 0, gone = false
async function load() {
  clearTimeout(timer)
  try {
    const got = await get<Period>('/periods/' + month)
    if (gone) return
    p.value = got
    document.title = `${got.name}, ${got.head.street}`
    if (got.journals[0]?.state === 'making') timer = window.setTimeout(load, 700)
  } catch (e) { if ((e as { status?: number }).status === 404) missing.value = true; else fail(e) }
}
const again = () => { dialog.value = ''; load(); loadState().catch(() => {}) }
const back = () => { if (!document.hidden && !dialog.value) load() }
const shut = () => { menu.value = false }
onMounted(() => { load(); document.addEventListener('visibilitychange', back); document.addEventListener('click', shut) })
onBeforeUnmount(() => { gone = true; clearTimeout(timer); document.removeEventListener('visibilitychange', back); document.removeEventListener('click', shut) })
/** The day's row, and with it the panel beside it, has to be in sight. */
watch([day, () => !!p.value], async () => {
  if (!day.value || !p.value) return
  await nextTick()
  const row = document.querySelector('tr.chosen'), at = row?.getBoundingClientRect()
  if (at && (at.top < 80 || at.bottom > innerHeight - 10)) row!.scrollIntoView({ block: 'center' })
})
const go = (d?: string) => router.replace({ query: d ? { day: d } : {} })
async function remake() { busy.value = true; try { await post(`/periods/${month}/journal`, { id: newId() }) } catch (e) { fail(e) } finally { busy.value = false; again() } }
</script>
<template>
  <main v-if="missing"><section class="card pad"><h1>Такого периода нет</h1><p style="margin-top: 8px"><RouterLink class="link" to="/">К текущему периоду</RouterLink></p></section></main>
  <main v-else-if="p">
    <section class="card pad head">
      <div class="title"><h1>{{ p.name }}, {{ p.head.street }}</h1><span class="state" :class="{ no: p.state === 'stale' }"><Icon :name="p.state === 'stale' ? 'warn' : p.state === 'closed' ? 'lock' : 'open'" />{{ stateWord[p.state] }}</span>
        <div class="end">
          <button class="btn round" type="button" aria-label="Предыдущий период" :disabled="!p.previous" @click="router.push('/periods/' + p.previous)"><Icon name="left" :size="20" /></button>
          <button class="btn round" type="button" aria-label="Следующий период" :disabled="!p.next" @click="router.push('/periods/' + p.next)"><Icon name="right" :size="20" /></button>
          <div class="has-menu"><button class="btn" type="button" aria-haspopup="menu" :aria-expanded="menu" @click.stop="menu = !menu">Ещё<Icon name="down" :size="16" class="turn" :class="{ open: menu }" /></button>
            <Transition name="rise"><div v-if="menu" class="menu" role="menu"><button type="button" role="menuitem" @click="choose">Загрузить архив</button><button v-if="p.move.can" type="button" role="menuitem" @click="dialog = 'move'">Закончить в другой день</button><button type="button" role="menuitem" @click="dialog = 'contract'">Данные для журнала</button></div></Transition></div>
        </div></div>
      <p class="soft">{{ span(s.first_day, s.last_day) }}, {{ days(s.days.length) }}. {{ p.head.model }} № {{ p.head.serial }}.<template v-if="p.move.from"> Конец перенесён с {{ ru(p.move.from) }}: {{ p.move.reason }}.</template></p>
      <div v-if="!empty" class="figures">
        <div><span class="small soft">{{ p.state === 'running' ? 'Тепло на сегодня' : 'Тепло за период' }}</span><b>{{ num(s.period_heat) }} Гкал</b><span v-if="s.estimated_days" class="small guess">из них {{ num(s.estimated_heat) }} расчёт, {{ days(s.estimated_days) }}</span><span v-else class="small soft">всё по показаниям</span></div>
        <div><span class="small soft">В среднем за день</span><b>{{ num(p.per_day.heat) }} Гкал</b><span class="small soft">{{ p.per_day.month ? `${p.per_day.month}: ${num(p.per_day.other)}${p.per_day.percent ? ', ' + num(p.per_day.percent, true).replace(',00', '') + ' %' : ''}` : 'сравнить пока не с чем' }}</span></div>
        <div><span class="small soft">Сдать журнал до</span><b>{{ ru(p.due) }}</b><span class="small soft">{{ p.journals[0] && ['sent', 'accepted'].includes(p.journals[0].state) ? 'журнал передан' : p.journals[0]?.number ? 'исправленный ещё не передан' : p.today > p.due ? 'срок прошёл' : 'ещё не передан' }}</span></div>
      </div>
    </section>
    <section v-if="empty && p.state === 'open'" class="card pad"><div class="drop"><Icon name="upload" :size="28" /><div><h2>Загрузите архив прибора № {{ p.head.serial }}</h2><p class="soft">Файл CSV из программы прибора. Перетащите его сюда или выберите: дни, дом и прибор найдутся сами.</p></div><button class="btn first" type="button" @click="choose">Выбрать файл</button></div></section>
    <Correction v-if="p.correction?.forced" :p="p" @close="dialog = 'close'" />
    <JournalBlock :p="p" :busy="busy" @mark="(k) => (dialog = k)" @remake="remake" @contract="dialog = 'contract'" />
    <Correction v-if="p.correction && !p.correction.forced" :p="p" @close="dialog = 'close'" />
    <Attention v-if="(p.state === 'open' && !empty) || p.state === 'running'" :p="p" @close="dialog = 'close'" @move="dialog = 'move'" @contract="dialog = 'contract'" @day="go" />
    <Chart v-if="!empty && !day" :p="p" />
    <div class="days" :class="{ beside: day }"><div class="col"><DaysTable v-if="!empty || day" :p="p" :day="day" @open="(d) => go(d === day ? undefined : d)" /></div><Transition name="rise"><DayPanel v-if="day" :p="p" :day="day" @go="go" @changed="again" /></Transition></div>
    <Transition name="fade">
      <Close v-if="dialog === 'close'" :p="p" @close="dialog = ''" @done="again" />
      <MoveEnd v-else-if="dialog === 'move'" :p="p" @close="dialog = ''" @done="again" />
      <Contract v-else-if="dialog === 'contract'" :p="p" @close="dialog = ''" @done="again" />
      <Mark v-else-if="dialog" :p="p" :kind="dialog" @close="dialog = ''" @done="again" />
    </Transition>
  </main>
  <main v-else aria-busy="true"><section class="card waiting" style="height: 180px" /><section class="card waiting" style="height: 120px" /></main>
</template>
<style scoped>
.head { display: grid; gap: 6px; }
.title { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; } .title .end { display: flex; gap: 8px; margin-left: auto; }
.figures { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 8px; padding-top: 12px; border-top: 1px solid var(--line); } .figures > div { display: grid; justify-items: start; } .figures b { font-size: 20px; line-height: 28px; }
.figures .guess { padding: 0 8px; margin-left: -1px; border: 1px dashed var(--soft); border-radius: 10px; }
.drop { display: flex; align-items: center; gap: 16px; padding: 20px; border: 1px dashed var(--soft); border-radius: 20px; } .drop .btn { margin-left: auto; }
.days { display: grid; grid-template-columns: minmax(0, 1fr); gap: 8px; } .days.beside { grid-template-columns: minmax(0, 1fr) 400px; } @media (max-width: 1220px) { .days.beside { grid-template-columns: minmax(0, 1fr) 384px; } } .col { display: grid; gap: 8px; align-content: start; min-width: 0; }
@media (max-width: 924px) { .figures { gap: 10px; } .drop { flex-wrap: wrap; } .days.beside { grid-template-columns: minmax(0, 1fr); } .days.beside > .col { order: 2; } }
</style>
