<script setup lang="ts">
import { computed } from 'vue'
import Icon from '../components/Icon.vue'
import { add, days, num, ru, runs, short } from '../format'
import { choose } from '../state'
import type { Period } from '../types'

const props = defineProps<{ p: Period }>()
const emit = defineEmits<{ close: []; move: []; contract: []; day: [day: string] }>()
const s = computed(() => props.p.statement)
const info = (kind: string) => props.p.infos.find((x) => x.kind === kind)
const running = computed(() => props.p.state === 'running')
const known = computed(() => s.value.days.some((d) => d.source === 'reading' || d.source === 'typed'))
const guess = computed(() => (running.value && !known.value ? undefined : info('estimate'))), contract = computed(() => info('contract')), note = computed(() => info('note'))
const blockers = computed(() => props.p.blockers.filter((b) => b.kind !== 'not_over'))
/** Nothing but the run of days before the period's end is missing: then a newer file or an earlier end helps. */
const atEnd = computed(() => { const d = guess.value?.days ?? []; return d.length > 0 && d.at(-1) === s.value.last_day && d.every((x, i) => i === 0 || x === add(d[i - 1], 1)) })
const icons: Record<string, [string, string]> = { previous: ['lock', 'сначала'], choose: ['choose', 'выбрать'], check: ['ask', 'проверить'], too_many: ['warn', 'нет данных'], missing: ['warn', 'нет данных'], cause: ['warn', 'нужна причина'] }
</script>
<template>
  <section class="card">
    <div class="strip">
      <span class="sign" :class="blockers.length ? 'no' : running ? 'info' : 'yes'"><Icon :name="blockers.length ? 'warn' : running ? 'clock' : 'check'" :size="16" /></span>
      <h2>{{ blockers.length ? 'Что мешает закрыть' : running ? `Период идёт до ${ru(s.last_day)}` : guess ? 'Можно закрыть с расчётом' : 'Всё готово к закрытию' }}</h2>
      <div v-if="!running" class="end"><button class="btn first" type="button" :disabled="!!p.blockers.length" @click="emit('close')">Закрыть период</button></div>
    </div>
    <div v-if="blockers.length || p.infos.length || running" class="body list">
      <div v-for="(b, i) in blockers" :key="i" class="line">
        <span class="mark no"><Icon :name="(icons[b.kind]?.[0] ?? 'warn') as any" />{{ icons[b.kind]?.[1] }}</span>
        <p>{{ b.text }}<span v-if="b.days?.length" class="small soft">{{ runs(b.days) }}</span></p>
        <div class="acts">
          <RouterLink v-if="b.kind === 'previous'" class="btn" :to="'/periods/' + b.month">Открыть</RouterLink>
          <template v-else-if="b.kind === 'choose' || b.kind === 'check'">
            <button v-if="b.month === p.month" class="btn" type="button" @click="emit('day', b.days![0])">{{ b.kind === 'choose' ? 'Выбрать' : 'Проверить' }}</button>
            <RouterLink v-else class="btn" :to="`/periods/${b.month}?day=${b.days![0]}`">Открыть</RouterLink>
          </template>
          <template v-else-if="b.kind === 'missing' || b.kind === 'too_many'"><button class="btn" type="button" @click="choose">Загрузить архив</button><button class="btn" type="button" @click="emit('day', b.days![0])">Ввести вручную</button></template>
        </div>
      </div>
      <div v-if="guess" class="line">
        <span class="mark guess"><Icon name="guess" />расчёт</span>
        <p><b>Нет показаний: {{ runs(guess.days!) }}.</b> <template v-if="running">Сейчас здесь расчёт. Показания займут его место, когда вы загрузите следующий архив.</template>
          <template v-else>В журнале стоит расчёт, {{ num(s.estimated_heat) }} Гкал: среднее за {{ guess.text }}.</template>
          <span v-if="!running && atEnd" class="small soft">Архив, снятый с {{ ru(add(s.last_day, 1)) }} или позже, уже содержит {{ guess.days!.length > 1 ? 'эти дни' : 'этот день' }}. Если его не взять, закрывайте с расчётом: следующий журнал сам учтёт разницу.</span></p>
        <div v-if="!running" class="acts"><button class="btn" type="button" @click="choose">Загрузить архив</button><button v-if="atEnd && p.move.can && add(s.last_day, 0) >= p.move.min" class="btn" type="button" @click="emit('move')">Закончить раньше</button></div>
      </div>
      <div v-for="x in s.settlements" :key="x.month" class="line">
        <span class="mark soft"><Icon name="swap" />перерасчёт</span>
        <p>За {{ runs(x.days.map((d) => d.day)) }} пришли показания вместо расчёта. Разница <b class="nowrap">{{ num(x.difference.heat, true) }} Гкал</b> войдёт в этот журнал отдельной строкой. Делать ничего не нужно.</p>
      </div>
      <div v-if="contract && !running" class="line">
        <span class="mark soft"><Icon name="note" />журнал</span>
        <p>Останутся пустыми: {{ contract.text }}. Закрытию не мешает.</p>
        <div class="acts"><button class="btn" type="button" @click="emit('contract')">Заполнить</button></div>
      </div>
      <div v-if="note" class="line">
        <span class="mark soft"><Icon name="note" />расход</span>
        <p>{{ note.text }}<span class="small soft">{{ runs(note.days!) }}</span></p>
        <div class="acts"><button class="btn" type="button" @click="emit('day', note!.days![0])">Посмотреть</button></div>
      </div>
      <p v-if="running && !guess && !blockers.length" class="soft">Закрыть его можно с {{ short(s.last_day) }}. Архив можно загрузить и раньше: дни встанут на свои места ({{ days(s.days.length) }}).</p>
    </div>
  </section>
</template>
<style scoped>
.list { display: grid; gap: 14px; padding-top: 14px; }
.line { display: grid; grid-template-columns: 116px minmax(0, 1fr) auto; gap: 4px 12px; align-items: start; }
.line > .mark { justify-self: start; margin-top: 3px; white-space: normal; } .line p > .small { display: block; margin-top: 2px; }
.acts { display: flex; gap: 8px; margin: -4px 0; }
@media (max-width: 760px) { .line { grid-template-columns: 1fr; } .acts { margin: 0; flex-wrap: wrap; } }
</style>
