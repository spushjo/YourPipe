<script setup lang="ts">
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { Fault, get, post } from '../api'
import Field from '../components/Field.vue'
import Icon from '../components/Icon.vue'
import { cents, finding, list, long, moment, num, plain, ru, short, sourceWord, weekday } from '../format'
import { choose, fail, say } from '../state'
import type { Day, DayView, Entry, Finding, Period, Reading, Values } from '../types'
import { quantities } from './quantities'

const props = defineProps<{ p: Period; day: string }>()
const emit = defineEmits<{ go: [day?: string]; changed: [] }>()
const v = ref<DayView>(), typing = ref(false), taking = ref(false), busy = ref(false)
const note = ref(''), reason = ref(''), errors = ref<Record<string, string>>({}), asks = ref<Finding[]>([])
const blank = { hours_worked: '', supply_volume: '', return_volume: '', supply_temperature: '', return_temperature: '', heat: '' }
const f = ref<Record<string, string>>({ ...blank }), expected = ref<string | null>(null)

async function load() {
  try {
    const got = await get<DayView>('/days/' + props.day)
    typing.value = taking.value = false; note.value = reason.value = ''; errors.value = {}; asks.value = []
    v.value = got
  } catch (e) { fail(e); emit('go') }
}
onMounted(load)
watch(() => props.day, load)

const range = computed(() => props.p.statement.days)
const at = computed(() => range.value.findIndex((d) => d.day === props.day))
const shown = computed(() => v.value?.frozen ?? v.value?.now)
/** Where the number shown comes from. A closed period keeps the origin it was closed with. */
const origin = computed(() => (v.value!.frozen ? v.value!.frozen_origin : v.value!.origin))
const real = (d: Day) => d.source === 'reading' || d.source === 'typed'
const near = computed(() => { const a = v.value?.around.filter(real) ?? []; return [a.filter((d) => d.day < props.day).at(-1), a.find((d) => d.day > props.day)].filter((d) => d !== undefined) })
const placed = ([['hours_worked', 1], ['hours_lost', 2], ['heat', 3], ['supply_volume', 1], ['return_volume', 2], ['flow_difference', 3], ['supply_mass', 1], ['return_mass', 2], ['supply_temperature', 1], ['return_temperature', 2], ['temperature_difference', 3]] as const).map(([k, column]) => ({ ...quantities.find((q) => q.key === k)!, column }))
const hint = (k: string) => near.value.map((d) => `${short(d.day)}: ${num(d[k as keyof Values])}`).join(', ')

const readingLine = (r: Reading) => `Загружен ${moment(r.at)}, ${r.person}`
const isTyped = computed(() => !!v.value?.origin.entry)
const history = computed(() => {
  const out: { at: string; r?: Reading; e?: Entry }[] = [...(v.value?.readings ?? []).map((r) => ({ at: r.at, r })), ...(v.value?.entries ?? []).map((e) => ({ at: e.at, e }))]
  return out.sort((a, b) => Date.parse(b.at) - Date.parse(a.at)).filter((x) => (x.r ? x.r.id !== origin.value.reading?.id : x.e!.id !== origin.value.entry?.id || x.e!.kind !== 'typed'))
})
const brief = (x: Values | null) => (x ? `Q ${num(x.heat)}, V1 ${num(x.supply_volume)}, V2 ${num(x.return_volume)}, t1 ${num(x.supply_temperature)}, t2 ${num(x.return_temperature)}, Тш ${num(x.hours_worked)}` : '')
const entryWord: Record<string, string> = { typed: 'Введено вручную', kept: 'Оставлено введённое, хотя в файле другое', released: 'Введённое убрано' }
const offerDiff = computed(() => {
  const o = v.value?.offer?.values, n = v.value?.origin.entry?.values
  if (!o || !n) return []
  return ([['heat', 'Q', 'Гкал'], ['supply_volume', 'V1', 'м³'], ['return_volume', 'V2', 'м³'], ['supply_temperature', 't1', '°C'], ['return_temperature', 't2', '°C'], ['hours_worked', 'Тш', 'ч']] as const).filter(([k]) => (o[k] == null) !== (n[k] == null) || (o[k] != null && cents(o[k]!) !== cents(n[k]!))).map(([k, sign, unit]) => ({ sign, unit, typed: n[k], file: o[k] }))
})

function type() {
  const x = v.value!, k = x.now
  f.value = real(k) ? Object.fromEntries(Object.keys(blank).map((n) => [n, plain(k[n as keyof Values])])) : { ...blank, ...Object.fromEntries(Object.entries(x.bad_line?.values ?? {}).map(([a, b]) => [a, b.replace('.', ',')])) }
  errors.value = {}; asks.value = []; note.value = ''; reason.value = ''
  typing.value = true
}
let timer = 0
watch(f, () => {
  asks.value = []
  clearTimeout(timer)
  timer = window.setTimeout(async () => { try { expected.value = (await post<{ heat: string | null }>('/preview', f.value)).heat } catch { expected.value = null } }, 180)
}, { deep: true })
const number = (s: string) => { const n = Number(s.replace(/\s/g, '').replace(',', '.')); return s.trim() && isFinite(n) ? n : undefined }
const off = computed(() => { const a = number(f.value.heat), b = expected.value == null ? undefined : +expected.value; return a !== undefined && b !== undefined && Math.abs(a - b) > 0.03 && Math.abs(a - b) > b * 0.03 })
const balance = computed(() => { const a = number(f.value.supply_volume), b = number(f.value.return_volume); return a && b !== undefined ? { v: a - b, p: Math.abs((a - b) / a) * 100 } : undefined })

async function act(what: () => Promise<unknown>, done: string) {
  busy.value = true
  errors.value = {}
  try { await what(); say(done); emit('changed'); await load() } catch (e) {
    if (e instanceof Fault && e.code === 'asks') { asks.value = e.asks; errors.value = e.fields; await nextTick(); document.querySelector('.panel [role=alert]')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }) }
    else if (e instanceof Fault && Object.keys(e.fields).length) errors.value = e.fields
    else { fail(e); if (e instanceof Fault && e.status === 409) { emit('changed'); await load() } }
  } finally { busy.value = false }
}
const save = () => act(() => post('/days/' + props.day, { fields: f.value, reason: reason.value, token: v.value!.token, note: note.value, sure: asks.value.length > 0 }), 'Сохранено. День отмечен «вручную».')
const pick = (what: string) => act(() => post(`/days/${props.day}/choose`, { token: v.value!.token, what, reason: reason.value }), what === 'typed' ? 'Оставлено введённое.' : what === 'file' ? 'Взято значение из файла.' : 'Введённое убрано.')
const confirm = () => act(() => post(`/days/${props.day}/confirm`, { token: v.value!.token, note: note.value }), 'Значение подтверждено.')
</script>
<template>
  <aside class="card panel" :aria-label="`День ${ru(day)}`" @keydown.esc="!typing && emit('go')">
    <div class="strip"><h2>{{ long(day) }}, {{ weekday(day) }}</h2><div class="end">
      <button class="btn round" type="button" aria-label="Предыдущий день" :disabled="typing || at <= 0" @click="emit('go', range[at - 1].day)"><Icon name="up" :size="20" /></button>
      <button class="btn round" type="button" aria-label="Следующий день" :disabled="typing || at < 0 || at >= range.length - 1" @click="emit('go', range[at + 1].day)"><Icon name="down" :size="20" /></button>
      <button class="btn round" type="button" aria-label="Закрыть день" @click="emit('go')"><Icon name="cross" :size="20" /></button></div></div>
    <form v-if="v && typing" class="body part" novalidate @submit.prevent="save">
      <p v-if="v.bad_line && !real(v.now)">В файле «{{ v.bad_line.file }}», строка {{ v.bad_line.line }}, не принято: {{ v.bad_line.title || 'строка' }} «{{ v.bad_line.got }}». Остальные значения взяты оттуда.</p>
      <p v-if="v.closed" class="soft small">Период закрыт. Если значение изменится, его нужно будет закрыть заново.</p>
      <div class="two">
        <Field v-model="f.supply_volume" label="V1, подача" unit="м³" mode="decimal" :error="errors.supply_volume" :hint="hint('supply_volume')" />
        <Field v-model="f.return_volume" label="V2, обратка" unit="м³" mode="decimal" :error="errors.return_volume" :hint="hint('return_volume')"><p v-if="balance" class="small" :class="balance.p > 2 ? 'odd' : 'soft'">V1−V2: {{ num(balance.v.toFixed(2)) }} м³, {{ balance.p.toFixed(1).replace('.', ',') }} %</p></Field>
        <Field v-model="f.supply_temperature" label="t1, подача" unit="°C" mode="decimal" :error="errors.supply_temperature" :hint="hint('supply_temperature')" />
        <Field v-model="f.return_temperature" label="t2, обратка" unit="°C" mode="decimal" :error="errors.return_temperature" :hint="hint('return_temperature')" />
        <Field v-model="f.heat" label="Q, тепло" unit="Гкал" mode="decimal" :error="errors.heat" :hint="hint('heat')"><p v-if="expected" class="small" :class="off ? 'odd' : 'soft'">По объёму и температурам: {{ num(expected) }}</p></Field>
        <Field v-model="f.hours_worked" label="Тш, работал" unit="ч" mode="decimal" :error="errors.hours_worked" :hint="hint('hours_worked')" />
      </div>
      <Field v-model="reason" label="Откуда значения" placeholder="Например: по табло прибора" :error="errors.reason" hint="Причина встанет в пояснения к журналу." />
      <div v-if="asks.length" class="tile" role="alert"><h3 class="row" style="gap: 6px"><Icon name="ask" :size="20" class="bad" />Похоже на ошибку</h3><p v-for="a in asks" :key="a.check">{{ finding(a) }}</p>
        <Field v-model="note" label="Если всё верно, напишите почему" placeholder="Например: сверено с табло" :error="errors.note" /></div>
      <div class="row"><button class="btn first" :disabled="busy">{{ asks.length ? 'Значения верные, сохранить' : 'Сохранить' }}</button><button class="btn" type="button" :disabled="busy" @click="typing = false">Отмена</button></div>
    </form>
    <template v-else-if="v && shown">
      <div v-if="v.offer" class="body part">
        <h3 class="row" style="gap: 6px"><Icon name="choose" :size="20" class="bad" />Выберите, что верно</h3>
        <p>Введённое вручную отличается от файла «{{ v.offer.file_name }}», строка {{ v.offer.line }}. Пока считается введённое.</p>
        <div class="tile choice"><div><b>Введено вручную</b><p v-for="d in offerDiff" :key="d.sign">{{ d.sign }} {{ num(d.typed) }} {{ d.unit }}</p></div><button class="btn on-second" type="button" :disabled="busy" @click="pick('typed')">Оставить введённое</button></div>
        <div class="tile choice"><div><b>В файле</b><p v-for="d in offerDiff" :key="d.sign">{{ d.sign }} {{ num(d.file) }} {{ d.unit }}</p></div><button class="btn on-second" type="button" :disabled="busy" @click="pick('file')">Взять из файла</button></div>
        <p class="small soft">Остальные значения совпадают.</p>
      </div>
      <form v-if="v.asks?.length" class="body part" novalidate @submit.prevent="confirm">
        <h3 class="row" style="gap: 6px"><Icon name="ask" :size="20" class="bad" />Проверьте значение</h3>
        <p v-for="a in v.asks" :key="a.check">{{ finding(a) }}</p>
        <Field v-model="note" label="Примечание" placeholder="Почему значение верное" :error="errors.note" />
        <div class="row"><button class="btn" :disabled="busy">Значение верное</button><button v-if="v.can_type" class="btn" type="button" @click="type">Исправить</button></div>
      </form>
      <div class="body part">
        <p v-if="shown.source === 'estimate'" class="tile origin"><span class="mark guess"><Icon name="guess" />расчёт</span><span>Показаний {{ v.frozen && v.now.source !== 'estimate' ? 'при закрытии не было' : 'нет' }}. {{ shown.basis!.length > 1 ? `Это среднее за ${list(shown.basis!)}.` : `Взяты значения за ${list(shown.basis!)}.` }}</span></p>
        <p v-else-if="shown.source === 'missing'" class="tile origin"><span class="mark no"><Icon name="warn" />нет данных</span><span>Показаний нет, и рассчитать не из чего.</span></p>
        <p v-else-if="shown.source === 'future'" class="soft">Этот день ещё не наступил.</p>
        <p v-else-if="origin.entry">Введено вручную {{ moment(origin.entry.at) }}, {{ origin.entry.person }}. Причина: {{ origin.entry.reason }}.</p>
        <p v-else-if="origin.reading">Из файла «<RouterLink class="link" :to="'/files/' + origin.reading.file_id">{{ origin.reading.file_name }}</RouterLink>», строка {{ origin.reading.line }}. <span class="soft">{{ readingLine(origin.reading) }}.</span></p>
        <p v-if="v.bad_line && !real(v.now)">В файле «<RouterLink class="link" :to="'/files/' + v.bad_line.file_id">{{ v.bad_line.file }}</RouterLink>», строка {{ v.bad_line.line }}, есть этот день, но строка не принята: {{ v.bad_line.title || 'строка' }} «{{ v.bad_line.got }}».</p>
        <dl v-if="shown.source !== 'future' && shown.source !== 'missing'" :class="{ guess: shown.source === 'estimate' }"><div v-for="q in placed" :key="q.key" :style="{ gridColumn: q.column }"><dt class="small soft">{{ q.sign }}, {{ q.unit }}</dt><dd>{{ num(shown[q.key]) }}</dd></div></dl>
        <div v-if="v.can_type" class="row">
          <button v-if="shown.source === 'estimate' && !v.closed" class="btn" type="button" @click="choose">Загрузить архив</button>
          <button class="btn" type="button" @click="type">{{ real(v.now) ? 'Исправить вручную' : 'Ввести вручную' }}</button>
          <button v-if="isTyped && !v.offer" class="btn" type="button" @click="taking = !taking">Убрать введённое</button>
        </div>
        <form v-if="taking" class="tile" novalidate @submit.prevent="pick('take_back')"><Field v-model="reason" label="Почему убираете" :error="errors.reason" /><div class="row"><button class="btn on-second" :disabled="busy">Убрать введённое</button></div></form>
        <template v-if="v.frozen && real(v.now) && brief(v.now as unknown as Values) !== brief(v.frozen as unknown as Values)"><h3>Сейчас известно</h3><p>{{ sourceWord[v.now.source] }}: {{ brief(v.now as unknown as Values) }}<template v-if="v.origin.reading">. Файл «{{ v.origin.reading.file_name }}», строка {{ v.origin.reading.line }}</template>.</p></template>
        <template v-for="n in v.notes ?? []" :key="n.check"><p class="small soft">{{ finding(n) }} Это в пределах погрешности.</p></template>
        <template v-for="a in v.answers" :key="a.at"><p class="small soft">Подтверждено {{ moment(a.at) }}, {{ a.person }}: {{ a.note }}</p></template>
      </div>
      <div v-if="history.length" class="body part">
        <h3>{{ v.closed ? 'Другие значения этого дня' : 'Прежние значения' }}</h3>
        <div v-for="x in history" :key="x.r?.id ?? x.e!.id"><p v-if="x.r">Файл «<RouterLink class="link" :to="'/files/' + x.r.file_id">{{ x.r.file_name }}</RouterLink>», строка {{ x.r.line }}</p><p v-else>{{ entryWord[x.e!.kind] }}</p>
          <p class="small">{{ brief(x.r?.values ?? x.e!.values) }}</p><p class="small soft">{{ x.r ? readingLine(x.r) : `${moment(x.e!.at)}, ${x.e!.person}. ${x.e!.reason}` }}</p></div>
      </div>
    </template>
  </aside>
</template>
<style scoped>
.panel { position: sticky; top: 76px; align-self: start; max-height: calc(100vh - 92px); overflow-y: auto; overscroll-behavior: contain; }
.panel .strip { position: sticky; top: 0; z-index: 2; background: var(--surface); border-bottom: 1px solid var(--line); }
.part { display: grid; gap: 12px; } .part + .part { border-top: 1px solid var(--line); }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.tile[role=alert] { scroll-margin-bottom: 70px; } .tile { display: grid; gap: 8px; padding: 12px; border-radius: 16px; background: var(--second); } .tile :deep(.box) { background: var(--surface); }
.choice { grid-template-columns: 1fr auto; align-items: center; } .origin { grid-template-columns: auto 1fr; align-items: start; }
dl { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; } dd { font-weight: 500; } dl.guess dd { font-style: italic; }
.odd { padding: 2px 6px; border-radius: 6px; background: var(--warn); font-weight: 500; box-shadow: inset 3px 0 var(--bad); padding-left: 9px; }
</style>
