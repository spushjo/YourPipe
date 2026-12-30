<script setup lang="ts">
import { computed, ref } from 'vue'
import { Fault, post } from '../api'
import Field from '../components/Field.vue'
import Modal from '../components/Modal.vue'
import { add, between, days, parse, ru, span } from '../format'
import { fail, say } from '../state'
import type { Period } from '../types'
const props = defineProps<{ p: Period }>()
const emit = defineEmits<{ close: []; done: [] }>()
const s = props.p.statement, m = props.p.move
const lastReal = s.days.filter((d) => d.source === 'reading' || d.source === 'typed').at(-1)?.day
const last = ref(ru(lastReal && lastReal >= m.min ? lastReal : s.last_day)), reason = ref(m.reason ?? ''), errors = ref<Record<string, string>>({}), busy = ref(false)
const d = computed(() => parse(last.value)), fits = computed(() => d.value && d.value >= m.min && d.value <= m.max)
async function go() {
  errors.value = {}
  if (!d.value) { errors.value = { last: `Введите дату, например ${ru(s.last_day)}` }; return }
  busy.value = true
  try { await post(`/periods/${props.p.month}/end`, { last: d.value, reason: reason.value }); say(`Период теперь до ${ru(d.value)}.`); emit('done') } catch (e) {
    if (e instanceof Fault && Object.keys(e.fields).length) errors.value = e.fields
    else { fail(e); emit('close') }
  } finally { busy.value = false }
}
</script>
<template>
  <Modal title="Закончить период в другой день" action="Перенести" :busy="busy" @close="emit('close')" @go="go">
    <p>Сейчас {{ p.name.toLowerCase() }} идёт до {{ ru(s.last_day) }}. <template v-if="lastReal">Последние показания за {{ ru(lastReal) }}.</template> Убедитесь, что поставщик согласен на другой день.</p>
    <Field v-model="last" label="Последний день периода" :placeholder="ru(s.last_day)" :error="errors.last" :hint="`С ${ru(m.min)} по ${ru(m.max)}`" />
    <Field v-model="reason" label="Причина" long placeholder="Она встанет в пояснения к журналу" :error="errors.reason" />
    <p v-if="fits" class="soft">{{ p.name }}: {{ span(s.first_day, d!) }}, {{ days(between(s.first_day, d!)) }}. Потом {{ m.next }}: {{ span(add(d!, 1), m.next_to) }}, {{ days(between(add(d!, 1), m.next_to)) }}.</p>
  </Modal>
</template>
