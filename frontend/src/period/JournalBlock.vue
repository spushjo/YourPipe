<script setup lang="ts">
import { computed, ref } from 'vue'
import Icon from '../components/Icon.vue'
import { num, ru } from '../format'
import { app } from '../state'
import type { Journal, Period } from '../types'

const props = defineProps<{ p: Period; busy: boolean }>()
const emit = defineEmits<{ mark: [kind: string]; remake: []; contract: [] }>()
const j = computed(() => props.p.journals[0])
const old = computed(() => props.p.journals.slice(1))
const stale = computed(() => props.p.state === 'stale')
const notes = ref(false)
const last = (x: Journal) => x.marks?.at(-1)
const sent = (x: Journal) => x.marks?.find((m) => m.kind === 'sent')
const states: Record<string, [string, string]> = { making: ['clock', 'готовится'], ready: ['sent', 'готов, не передан'], failed: ['warn', 'не получился'], sent: ['sent', 'передан'], accepted: ['check', 'принят'], returned: ['warn', 'возвращён'] }
const word = (x: Journal) => states[x.state][1] + (['sent', 'accepted', 'returned'].includes(x.state) ? ' ' + ru(last(x)!.day) : '') + (x.state === 'returned' ? ': ' + last(x)!.reason : '')
const name = (x: Journal) => (x.number ? `Исправленный № ${x.number} от ${ru(x.made_on)}` : `От ${ru(x.made_on)}`)
const file = (x: Journal, kind: string) => `/api/journals/${x.id}/${kind}`
const next = computed(() => (j.value && ['sent', 'accepted'].includes(j.value.state) && !stale.value ? props.p.next : undefined))
</script>
<template>
  <section v-if="j" class="card">
    <div class="strip"><h2>{{ j.number ? `Исправленный журнал № ${j.number}` : 'Журнал' }}</h2><span class="end state" :class="{ no: j.state === 'failed' || j.state === 'returned', yes: j.state === 'accepted', waiting: j.state === 'making' }" role="status"><Icon :name="states[j.state][0] as any" />{{ word(j) }}</span></div>
    <div class="body">
      <p v-if="j.number">Заменяет журнал, переданный {{ ru(j.replaces_sent_on) }}.</p>
      <p v-if="stale && j.state === 'ready'">Он устарел: показания изменились после закрытия. Если его всё же успели передать раньше, отметьте отправку.</p>
      <p v-else-if="stale">Он устарел: показания изменились после закрытия.</p>
      <p v-else-if="j.state === 'making'">Это займёт несколько секунд. Страницу можно закрыть.</p>
      <p v-else-if="j.state === 'failed'">Ошибка на нашей стороне. Цифры периода сохранены, сделайте журнал ещё раз.</p>
      <p v-else-if="j.state === 'ready'">Скачайте и распечатайте журнал, подпишите и передайте поставщику<template v-if="p.today <= p.due"> до {{ ru(p.due) }}</template>. Потом отметьте здесь день передачи.</p>
      <p v-else-if="j.state === 'sent'">Когда поставщик ответит, отметьте, принят журнал или возвращён.</p>
      <p v-else-if="j.state === 'returned'">Исправьте причину и сделайте журнал заново. Переданный останется, новый будет исправленным.</p>
      <p v-if="j.missing.length && ['ready', 'returned'].includes(j.state) && !stale" class="soft">В нём пусто: {{ j.missing.join(', ') }}. <button class="link" type="button" @click="emit('contract')">Заполнить</button></p>
      <div v-if="j.state !== 'making'" class="row">
        <button v-if="(j.state === 'failed' || j.state === 'returned') && !stale" class="btn first" type="button" :disabled="busy" @click="emit('remake')">Сделать журнал заново</button>
        <a v-if="j.state !== 'failed'" class="btn" :href="file(j, 'pdf')" download><Icon name="download" :size="18" />Скачать PDF</a>
        <a v-if="j.state !== 'failed'" class="btn" :href="file(j, 'xlsx')" download><Icon name="download" :size="18" />Скачать Excel</a>
        <button v-if="j.state === 'ready' && j.sent_from <= j.sent_to" class="btn" :class="{ first: !stale }" type="button" @click="emit('mark', 'sent')">Отметить отправку</button>
        <button v-if="j.state === 'sent'" class="btn" type="button" @click="emit('mark', 'accepted')">Принят</button>
        <button v-if="j.state === 'sent'" class="btn" type="button" @click="emit('mark', 'returned')">Возвращён</button>
        <button v-if="j.can_undo" class="link" type="button" @click="emit('mark', 'undone')">Снять отметку</button>
        <button v-if="j.state === 'ready' && !stale" class="link" type="button" :disabled="busy" @click="emit('remake')">Сделать заново</button>
      </div>
      <p v-if="next">Дальше: <RouterLink class="link" :to="'/periods/' + next">{{ app?.months.find((m) => m.month === next)?.name.toLowerCase() }}</RouterLink></p>
      <template v-if="j.notes?.length">
        <button class="link arrow-row" type="button" :aria-expanded="notes" @click="notes = !notes">Что написано поставщику на втором листе<Icon name="down" :size="16" class="turn" :class="{ open: notes }" /></button>
        <div class="fold" :class="{ open: notes }"><div><ul class="notes"><li v-for="n in j.notes" :key="n">{{ n }}</li></ul></div></div>
      </template>
      <template v-if="old.length">
        <h3>Прежние журналы</h3>
        <div v-for="x in old" :key="x.id" class="old"><span>{{ name(x) }}, {{ num(x.heat) }} Гкал</span><span class="state small"><Icon :name="states[x.state][0] as any" />{{ x.state === 'returned' ? `передан ${ru(sent(x)!.day)}, ` : '' }}{{ word(x) }}</span><span class="row"><a class="link" :href="file(x, 'pdf')" download>PDF</a><a class="link" :href="file(x, 'xlsx')" download>Excel</a></span></div>
      </template>
    </div>
  </section>
</template>
<style scoped>
.body { display: grid; gap: 10px; justify-items: start; } .fold { width: 100%; margin-top: -10px; } .notes { display: grid; gap: 4px; padding: 12px 16px; margin-top: 10px; border-radius: 16px; background: var(--second); list-style: none; }
.old { display: flex; flex-wrap: wrap; gap: 4px 20px; width: 100%; align-items: center; } .old .row { margin-left: auto; gap: 14px; }
</style>
