<script setup lang="ts">
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { notices } from '../state'
import Icon from './Icon.vue'
const props = defineProps<{ title: string; action: string; busy?: boolean; cancel?: string }>()
const emit = defineEmits<{ close: []; go: [] }>()
const box = ref<HTMLElement>()
const id = 'd' + Math.random().toString(36).slice(2)
let before: Element | null = null
const inside = () => [...box.value!.querySelectorAll<HTMLElement>('button:not(:disabled),input,textarea,a')]
function key(e: KeyboardEvent) {
  if (e.key === 'Escape' && !props.busy) emit('close')
  if (e.key !== 'Tab') return
  const all = inside(), on = document.activeElement
  if (e.shiftKey && on === all[0]) { e.preventDefault(); all.at(-1)!.focus() }
  else if (!e.shiftKey && on === all.at(-1)) { e.preventDefault(); all[0].focus() }
}
onMounted(async () => { notices.splice(0); before = document.activeElement; await nextTick(); (box.value!.querySelector<HTMLElement>('input,textarea') ?? box.value!.querySelector<HTMLElement>('.first'))?.focus() })
onBeforeUnmount(() => (before as HTMLElement | null)?.focus?.({ preventScroll: true }))
</script>
<template>
  <div class="veil" @mousedown.self="!busy && emit('close')" @keydown.stop="key">
    <div ref="box" class="dialog" role="dialog" aria-modal="true" :aria-labelledby="id">
      <header><h2 :id="id">{{ title }}</h2><button class="btn round" type="button" aria-label="Закрыть" :disabled="busy" @click="emit('close')"><Icon name="cross" :size="20" /></button></header>
      <form novalidate @submit.prevent="!busy && emit('go')">
        <slot />
        <div class="foot"><button class="btn big" type="button" :disabled="busy" @click="emit('close')">{{ cancel ?? 'Отмена' }}</button><button class="btn big first" :disabled="busy">{{ busy ? 'Сохраняем…' : action }}</button></div>
      </form>
    </div>
  </div>
</template>
