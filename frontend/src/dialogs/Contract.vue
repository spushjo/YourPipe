<script setup lang="ts">
import { reactive, ref } from 'vue'
import { api } from '../api'
import Field from '../components/Field.vue'
import Modal from '../components/Modal.vue'
import { fail, say } from '../state'
import type { Period } from '../types'
const props = defineProps<{ p: Period }>()
const emit = defineEmits<{ close: []; done: [] }>()
const h = props.p.head, busy = ref(false)
const f = reactive({ contract: h.contract, responsible: h.responsible, identifier: h.identifier, phone: h.phone })
async function go() {
  busy.value = true
  try { await api('PUT', '/contract', f); say('Данные сохранены.'); emit('done') } catch (e) { fail(e) } finally { busy.value = false }
}
</script>
<template>
  <Modal title="Данные для журнала" action="Сохранить" :busy="busy" @close="emit('close')" @go="go">
    <p>{{ h.street }}, {{ h.model }} № {{ h.serial }}. Эти данные печатаются в шапке журнала.</p>
    <Field v-model="f.contract" label="Номер договора" /><Field v-model="f.responsible" label="Ответственное лицо" /><Field v-model="f.identifier" label="Идентификатор" /><Field v-model="f.phone" label="Телефон" />
    <p v-if="p.journals.length" class="soft">Уже сделанный журнал от этого не меняется. Нужен новый: «Сделать заново».</p>
  </Modal>
</template>
