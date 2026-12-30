<script setup lang="ts">
import Icon from './Icon.vue'
defineProps<{ label: string; unit?: string; error?: string; hint?: string; placeholder?: string; long?: boolean; mode?: 'decimal' | 'text' }>()
const value = defineModel<string>({ required: true })
const id = 'f' + Math.random().toString(36).slice(2)
</script>
<template>
  <div class="field" :class="{ wrong: error }">
    <label :for="id">{{ label }}</label>
    <div class="box">
      <textarea v-if="long" :id="id" v-model="value" rows="1" :placeholder="placeholder" :aria-invalid="!!error" :aria-describedby="id + 'x'" @keydown.enter.exact.prevent="($event.target as HTMLTextAreaElement).form?.requestSubmit()" />
      <input v-else :id="id" v-model="value" :inputmode="mode ?? 'text'" autocomplete="off" :placeholder="placeholder" :aria-invalid="!!error" :aria-describedby="id + 'x'" />
      <span v-if="unit" class="soft">{{ unit }}</span>
    </div>
    <div :id="id + 'x'"><p v-if="error" class="err"><Icon name="warn" :size="16" />{{ error }}</p><p v-if="hint" class="hint">{{ hint }}</p><slot /></div>
  </div>
</template>
