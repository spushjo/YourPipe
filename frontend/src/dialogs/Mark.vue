<script setup lang="ts">
import { computed, ref } from 'vue'
import { Fault, newId, post } from '../api'
import Field from '../components/Field.vue'
import Modal from '../components/Modal.vue'
import { parse, ru } from '../format'
import { fail, say } from '../state'
import type { Period } from '../types'
const props = defineProps<{ p: Period; kind: string }>()
const emit = defineEmits<{ close: []; done: [] }>()
const j = props.p.journals[0], id = newId()
const day = ref(ru(props.kind === 'sent' && j.sent_to < props.p.today ? j.sent_to : props.p.today)), reason = ref(''), errors = ref<Record<string, string>>({}), busy = ref(false)
const texts: Record<string, [string, string, string]> = { sent: ['Отметить отправку', 'Отметить', 'Передан поставщику'], accepted: ['Поставщик принял журнал', 'Отметить', 'Принят'], returned: ['Поставщик вернул журнал', 'Отметить возврат', 'Возвращён'], undone: ['Снять отметку', 'Снять отметку', ''] }
const reasons = ['нет номера договора', 'подача и обратка расходятся больше чем на 2 %', 'тепло не сходится с подачей и обраткой', 'истекла поверка', 'файл не в том формате', 'сдан поздно', 'не принимают расчётные дни']
const name = computed(() => (j.number ? `исправленный журнал № ${j.number}` : 'журнал') + ` за ${props.p.name.toLowerCase()}`)
async function go() {
  const d = parse(day.value)
  errors.value = {}
  if (props.kind !== 'undone' && !d) { errors.value = { day: `Введите дату, например ${ru(props.p.today)}` }; return }
  busy.value = true
  try { await post(`/journals/${j.id}/marks`, { id, kind: props.kind, day: d, reason: reason.value }); say(props.kind === 'undone' ? 'Отметка снята.' : 'Отмечено.'); emit('done') } catch (e) {
    if (e instanceof Fault && Object.keys(e.fields).length) errors.value = e.fields
    else { fail(e); emit('done') }
  } finally { busy.value = false }
}
</script>
<template>
  <Modal :title="texts[kind][0]" :action="texts[kind][1]" :busy="busy" @close="emit('close')" @go="go">
    <p>{{ p.head.street }}, {{ name }}.</p>
    <Field v-if="kind !== 'undone'" v-model="day" :label="texts[kind][2]" placeholder="24.10.2026" :error="errors.day" />
    <template v-if="kind === 'returned' || kind === 'undone'"><Field v-model="reason" label="Причина" long :placeholder="kind === 'returned' ? 'Как её назвал поставщик' : 'Например: отметили по ошибке'" :error="errors.reason" />
      <div v-if="kind === 'returned'" class="row"><button v-for="r in reasons" :key="r" class="btn small" type="button" :aria-pressed="reason === r" :style="reason === r ? 'background: var(--chosen)' : ''" style="min-height: 30px; font-weight: 400" @click="reason = r">{{ r }}</button></div></template>
    <p v-if="kind === 'sent'" class="soft">Отметку можно снять только сегодня. Потом журнал останется таким навсегда.</p>
  </Modal>
</template>
