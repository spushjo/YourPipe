<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { get, post } from '../api'
import Icon from '../components/Icon.vue'
import { add, count, days, diff, finding, list, moment, num, ru, runs, short, span, stateWord, weekday } from '../format'
import { choose, fail, loadState } from '../state'
import type { FileView } from '../types'
import { badWhy, needs, waits } from './file'

const id = useRoute().params.id as string
const f = ref<FileView>(), missing = ref(false), busy = ref(false)
async function load() { try { f.value = await get<FileView>('/files/' + id); document.title = f.value.name } catch (e) { if ((e as { status?: number }).status === 404) missing.value = true; else fail(e) } }
onMounted(load)
const over = computed(() => f.value!.missing.filter((m) => m.over)), later = computed(() => f.value!.missing.filter((m) => !m.over))
/** If a month is about to be closed anew, its days will stand in it, not in a line of the next one. */
const settled = computed(() => f.value!.settled.filter((x) => !f.value!.stale.some((s) => s.name.toLowerCase() === x.month)))
async function act(action: string, order = '') { busy.value = true; try { await post(`/files/${id}/${action}`, { order }); await load(); await loadState() } catch (e) { fail(e) } finally { busy.value = false } }
/** The missing days at the period's very end: only those come with a newer archive for sure. */
function tail(m: FileView['missing'][number]) { let i = m.days.length; while (i > 0 && m.days[i - 1] === add(m.new_day, i - m.days.length - 1)) i--; return m.days.slice(i) }
const orders = computed(() => (f.value?.result.choices ?? []).map((d, i) => ({ d, order: i === 0 ? 'day_first' : 'month_first' })))
const same = computed(() => !f.value!.result.new && !f.value!.result.changed)
</script>
<template>
  <main v-if="missing"><section class="card pad"><h1>Такого файла нет</h1><p style="margin-top: 8px"><RouterLink class="link" to="/files">Ко всем файлам</RouterLink></p></section></main>
  <main v-else-if="f">
    <section class="card pad" style="display: grid; gap: 6px">
      <div class="row"><h1>{{ f.name }}</h1><span class="state" :class="f.state === 'waiting' ? 'no' : f.state === 'accepted' ? 'yes' : ''"><Icon :name="f.state === 'waiting' ? 'warn' : f.state === 'accepted' ? 'check' : 'cross'" />{{ f.state === 'waiting' ? 'ждёт решения, ничего не взято' : f.state === 'accepted' ? 'принят' : 'не нужен' }}</span>
        <a class="btn round" style="margin-left: auto" :href="`/api/files/${f.id}/body`" download aria-label="Скачать исходный файл" title="Скачать исходный файл"><Icon name="download" :size="18" /></a></div>
      <p v-if="f.state === 'accepted'"><b>{{ f.address }}, {{ f.device }} № {{ f.result.serial }}.</b> <template v-if="f.first">{{ span(f.first, f.last!) }}, {{ days(f.days) }}.</template></p>
      <p class="soft">Загружен {{ moment(f.at) }}, {{ f.person }}.</p>
    </section>

    <template v-if="f.state !== 'accepted'">
      <section class="card">
        <div class="strip"><span class="sign" :class="f.state === 'waiting' ? 'no' : 'info'"><Icon name="warn" :size="16" /></span><h2>{{ waits(f).title }}</h2></div>
        <div class="body" style="display: grid; gap: 12px"><p>{{ waits(f).text }}</p>
          <div v-if="f.waits === 'date_order' && orders.length" class="row"><button v-for="o in orders" :key="o.d" class="btn" type="button" :disabled="busy" @click="act('read', o.order)">Это {{ ru(o.d) }}, {{ weekday(o.d) }}</button></div>
          <div class="row"><button v-if="f.waits !== 'date_order' && f.waits !== 'unknown_meter'" class="btn first" type="button" @click="choose">Загрузить другой файл</button><button v-if="f.state === 'waiting'" class="btn" type="button" :disabled="busy" @click="act('unwanted')">Файл не нужен</button><button v-else class="btn" type="button" :disabled="busy" @click="act('read')">Прочитать снова</button></div></div>
      </section>
      <section v-if="f.result.head?.length" class="card"><div class="strip"><h2>Первые строки файла</h2></div><div class="body scroll raw"><table><tbody><tr v-for="(r, i) in f.result.head.slice(0, 6)" :key="i"><td class="soft">{{ i + 1 }}</td><td v-for="(c, k) in r" :key="k" class="nowrap">{{ c }}</td></tr></tbody></table></div></section>
    </template>

    <template v-else>
      <section v-for="x in f.stale" :key="x.month" class="card"><div class="strip"><span class="sign no"><Icon name="warn" :size="16" /></span><h2>{{ x.name }} закрыт, а показания изменились</h2><div class="end"><RouterLink class="btn first" :to="'/periods/' + x.month">Посмотреть и закрыть заново</RouterLink></div></div>
        <p class="body">В файле другие значения за {{ list(x.days) }}. Тепло за период: {{ num(x.was) }} → <b>{{ num(x.now) }} Гкал</b> ({{ diff(x.was, x.now) }}). {{ x.sent_on ? `Журнал уже передан ${ru(x.sent_on)}, поставщику нужен исправленный, № ${x.number}.` : 'Журнал ещё не передан, новый займёт его место.' }}</p></section>
      <section v-if="f.bad.length" class="card"><div class="strip"><span class="sign no"><Icon name="cross" :size="16" /></span><h2>{{ count(f.bad.length, 'строка не принята', 'строки не приняты', 'строк не принято') }}</h2><div class="end"><button class="btn" type="button" @click="choose">Загрузить исправленный файл</button></div></div>
        <div class="body" style="padding: 12px 0"><p style="padding: 0 20px 8px">Остальные строки взяты. Дни без показаний введите вручную или загрузите исправленный файл, иначе в журнале будет расчёт.</p>
          <div class="scroll"><table><thead><tr><th>Строка</th><th>День</th><th>Причина</th><th>Текст строки</th><th /></tr></thead><tbody><tr v-for="b in f.bad" :key="b.line">
            <td>{{ b.line }}</td><td class="nowrap">{{ b.day ? short(b.day) : '' }} <span v-if="b.day" class="small soft">{{ weekday(b.day) }}</span></td><td>{{ badWhy(b) }}</td>
            <td class="small soft line"><span v-for="(c, i) in b.cells ?? []" v-show="c || i === b.column" :key="i" :class="{ at: i === b.column }">{{ c || 'пусто' }}</span></td>
            <td class="n"><RouterLink v-if="b.month && !b.has" class="link" :to="`/periods/${b.month}?day=${b.day}`">Ввести вручную</RouterLink><span v-else-if="b.has" class="small soft">{{ b.has === 'typed' ? 'введено вручную' : 'есть в другом файле' }}</span></td></tr></tbody></table></div></div></section>
      <section v-if="f.choose.length" class="card"><div class="strip"><span class="sign no"><Icon name="choose" :size="16" /></span><h2>{{ days(f.choose.length) }}: файл не сходится с введённым вручную</h2></div>
        <div class="body rows"><p v-for="d in f.choose" :key="d"><b>{{ short(d) }}</b> {{ weekday(d) }}. Пока считается введённое. <RouterLink class="link" :to="`/periods/${f.months.find((m) => d >= m.first && d <= m.last)?.month}?day=${d}`">Выбрать, что верно</RouterLink></p></div></section>
      <section v-if="f.check.length" class="card"><div class="strip"><span class="sign no"><Icon name="ask" :size="16" /></span><h2>{{ days(f.check.length) }} проверить</h2></div>
        <div class="body rows"><p v-for="c in f.check" :key="c.day"><b>{{ short(c.day) }}</b> {{ weekday(c.day) }}. {{ c.asks.map(finding).join(' ') }} <RouterLink class="link" :to="`/periods/${c.month}?day=${c.day}`">Проверить</RouterLink></p></div></section>
      <section v-for="m in over" :key="m.month" class="card"><div class="strip"><span class="sign no"><Icon name="warn" :size="16" /></span><h2>{{ m.name }}: не хватает {{ runs(m.days) }}</h2><div class="end"><RouterLink class="btn first" :to="'/periods/' + m.month">Открыть период</RouterLink></div></div>
        <p class="body">Сейчас вместо показаний стоит расчёт<template v-if="+m.heat">, {{ num(m.heat) }} Гкал</template>. <template v-if="tail(m).length">Архив, снятый с {{ ru(m.new_day) }} или позже, уже содержит {{ m.days.length === 1 ? 'этот день' : runs(tail(m)) }}. </template><template v-if="tail(m).length < m.days.length">{{ tail(m).length ? 'Остальные дни' : 'Эти дни' }} введите вручную или загрузите архив, где они есть. </template>Можно закрыть и с расчётом.</p></section>
      <section v-if="!needs(f).length" class="card"><div class="strip"><span class="sign yes"><Icon name="check" :size="16" /></span><h2>{{ same ? 'Новых показаний в файле нет' : 'Все дни взяты, от вас ничего не нужно' }}</h2><div v-if="f.months.length" class="end"><RouterLink class="btn first" :to="'/periods/' + f.months.at(-1)!.month">Открыть период</RouterLink></div></div>
        <p v-if="later.length" class="body soft">{{ later[0].name }} ещё идёт: остальные дни придут со следующим архивом.</p></section>
      <section class="card"><div class="strip"><h2>Куда попали дни</h2></div><div class="body" style="padding: 8px 0 12px">
        <div class="scroll"><table><thead><tr><th>Период</th><th>Состояние</th><th class="n">Новых</th><th class="n">Без изменений</th><th class="n">Другое значение</th></tr></thead><tbody><tr v-for="m in f.months" :key="m.month"><td><RouterLink class="link" :to="'/periods/' + m.month">{{ m.name }}</RouterLink> <span class="small soft">{{ span(m.first, m.last) }}</span></td><td>{{ stateWord[m.state] }}</td><td class="n">{{ m.new }}</td><td class="n">{{ m.same }}</td><td class="n">{{ m.changed }}</td></tr></tbody></table></div>
        <div class="rows" style="padding: 10px 20px 0">
          <p v-for="x in settled" :key="x.month"><b>Перерасчёт за {{ x.month }}.</b> {{ runs(x.days) }} в том журнале стоял расчёт, теперь есть показания. Разница {{ num(x.heat, true) }} Гкал {{ x.closed ? 'вошла' : 'войдёт' }} в журнал за {{ x.into }}. Делать ничего не нужно.</p>
          <p v-if="f.result.before" class="soft">{{ count(f.result.before, 'более ранний день не взят', 'более ранних дня не взяты', 'более ранних дней не взято') }}: платформа считает с {{ ru(f.counting) }}, до этого вы вели журнал в Excel.</p>
          <p class="soft">Даты: «{{ f.result.example }}» прочитано {{ f.result.order === 'month_first' ? 'как месяц/день/год' : 'как день, месяц, год' }}. Прибор найден по номеру в первой строке.</p></div></div></section>
    </template>
  </main>
  <main v-else aria-busy="true"><section class="card waiting" style="height: 150px" /></main>
</template>
<style scoped>
.rows { display: grid; gap: 8px; } .line span { margin-right: 10px; } .line .at { color: var(--text); font-weight: 500; box-shadow: 0 2px var(--bad); }
.raw td { font-size: 13px; line-height: 18px; }
</style>
