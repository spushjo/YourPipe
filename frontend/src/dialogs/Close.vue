<script setup lang="ts">
import { computed, ref } from 'vue'
import { newId, post } from '../api'
import Modal from '../components/Modal.vue'
import { days, num, ru, runs, span } from '../format'
import { fail, say } from '../state'
import type { Period } from '../types'
const props = defineProps<{ p: Period }>()
const emit = defineEmits<{ close: []; done: [] }>()
const s = computed(() => props.p.correction?.now ?? props.p.statement)
const guess = computed(() => s.value.days.filter((d) => d.source === 'estimate').map((d) => d.day))
const again = computed(() => !!props.p.correction), contract = computed(() => props.p.infos.find((x) => x.kind === 'contract'))
const busy = ref(false), id = newId()
async function go() {
  busy.value = true
  try { await post(`/periods/${props.p.month}/close`, { id, fingerprint: props.p.fingerprint }); say(`${props.p.name}: закрыт. Журнал готовится.`) } catch (e) { fail(e) }
  busy.value = false
  emit('done')
}
</script>
<template>
  <Modal :title="again ? `Закрыть заново: ${p.name.toLowerCase()}` : `Закрыть: ${p.name.toLowerCase()}`" :action="again ? 'Закрыть заново' : 'Закрыть'" :busy="busy" @close="emit('close')" @go="go">
    <p>{{ p.head.street }}, {{ span(s.first_day, s.last_day) }}.<br />Тепло за период: <b>{{ num(s.period_heat) }} Гкал</b>.</p>
    <p v-if="guess.length" class="guess"><b>Из них {{ num(s.estimated_heat) }} Гкал расчёт</b>, за {{ days(guess.length) }}: {{ runs(guess) }}. Поставщик увидит это в журнале. Когда придут показания, разницу учтёт следующий журнал.</p>
    <p v-for="x in s.settlements" :key="x.month">Перерасчёт за {{ runs(x.days.map((d) => d.day)) }}: {{ num(x.difference.heat, true) }} Гкал, отдельной строкой.</p>
    <p v-if="contract" class="soft">В журнале будет пусто: {{ contract.text }}.</p>
    <p class="soft">{{ again && p.correction!.sent_on ? `Переданный журнал останется как есть, рядом появится исправленный № ${p.correction!.number}.` : 'После закрытия эти цифры не меняются, а журнал в PDF и Excel сделается сам.' }} Следующий период откроется с {{ num(s.closing.heat) }} Гкал на {{ ru(s.last_day) }}.</p>
  </Modal>
</template>
<style scoped>.guess { padding: 12px 14px; border-radius: 16px; background: var(--warn); }</style>
