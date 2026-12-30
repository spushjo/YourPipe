<script setup lang="ts">
import { computed, ref } from 'vue'
import Icon from '../components/Icon.vue'
import { num, ru, short } from '../format'
import type { Period } from '../types'
const props = defineProps<{ p: Period }>()
const open = ref(false), at = ref<number>()
const W = 1000, H = 190
const list = computed(() => props.p.statement.days.map((d, i) => ({ d, i, v: d.heat == null ? null : +d.heat })))
const top = computed(() => Math.ceil(Math.max(1, ...list.value.map((x) => x.v ?? 0)) * 1.05))
const x = (i: number) => 44 + (i * (W - 60)) / Math.max(1, list.value.length - 1)
const y = (v: number) => 12 + (H - 42) * (1 - v / top.value)
const lines = computed(() => list.value.slice(1).flatMap((b, i) => { const a = list.value[i]; return a.v == null || b.v == null ? [] : [{ x1: x(a.i), y1: y(a.v), x2: x(b.i), y2: y(b.v), guess: a.d.source === 'estimate' || b.d.source === 'estimate' }] }))
const seen = computed(() => (at.value === undefined ? undefined : list.value[at.value]))
function move(e: PointerEvent) { const r = (e.currentTarget as Element).getBoundingClientRect(); const i = Math.round((((e.clientX - r.left) / r.width) * W - 44) / ((W - 60) / Math.max(1, list.value.length - 1))); at.value = Math.min(list.value.length - 1, Math.max(0, i)) }
</script>
<template>
  <section class="card">
    <button class="strip" type="button" style="width: 100%" :aria-expanded="open" @click="open = !open"><h2>График тепла</h2><Icon name="down" :size="18" class="turn" :class="{ open }" />
      <span v-if="open && seen" class="end">{{ ru(seen.d.day) }}: {{ seen.v == null ? 'нет данных' : num(seen.d.heat) + ' Гкал' }}{{ seen.d.source === 'estimate' ? ', расчёт' : '' }}</span></button>
    <div class="fold" :class="{ open }"><div>
      <svg :viewBox="`0 0 ${W} ${H}`" role="img" aria-label="Тепло по дням, Гкал. Те же числа стоят в таблице ниже." @pointermove="move" @pointerleave="at = undefined">
        <template v-for="v in [0, top / 2, top]" :key="v"><path :d="`M44 ${y(v)}H${W - 16}`" stroke="var(--line)" /><text x="36" :y="y(v) + 4" text-anchor="end">{{ num(v.toFixed(1)).replace(/0$/, '') }}</text></template>
        <template v-for="e in list" :key="e.i"><text v-if="e.i % 3 === 0" :x="x(e.i)" :y="H - 6" text-anchor="middle">{{ short(e.d.day) }}</text></template>
        <path v-if="seen" :d="`M${x(seen.i)} 12V${H - 30}`" stroke="var(--soft)" />
        <line v-for="(l, i) in lines" :key="i" v-bind="l" stroke="var(--accent)" stroke-width="2" :stroke-dasharray="l.guess ? '4 4' : undefined" />
        <template v-for="e in list" :key="e.i"><circle v-if="e.v != null" :cx="x(e.i)" :cy="y(e.v)" r="3.5" :fill="e.d.source === 'estimate' ? 'var(--surface)' : 'var(--accent)'" stroke="var(--accent)" stroke-width="2" /></template>
      </svg>
      <p class="small soft" style="padding: 0 20px 16px">Гкал за день. Пунктир и пустые точки: расчёт вместо показаний.</p>
    </div></div>
  </section>
</template>
<style scoped>svg { width: 100%; display: block; } .strip svg { width: 18px; } text { fill: var(--soft); font-size: 12px; }</style>
