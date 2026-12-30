<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { api } from './api'
import Field from './components/Field.vue'
import Icon from './components/Icon.vue'
import Modal from './components/Modal.vue'
import { parse, ru } from './format'
import { app, drop, fail, loadState, notices, say, upload, uploading } from './state'

const route = useRoute(), router = useRouter()
const dragging = ref(false), asking = ref(false), day = ref(''), error = ref(''), busy = ref(false), turn = ref(0)
onMounted(() => loadState().catch(fail))
watch(() => route.fullPath, () => loadState().catch(() => {}))

const carries = (e: DragEvent) => e.dataTransfer?.types.includes('Files')
function over(e: DragEvent) { if (carries(e)) { e.preventDefault(); dragging.value = true } }
function leave(e: DragEvent) { if (!e.relatedTarget) dragging.value = false }
function put(e: DragEvent) { if (carries(e)) { e.preventDefault(); dragging.value = false; upload(e.dataTransfer?.files) } }
onMounted(() => { addEventListener('dragover', over); addEventListener('dragleave', leave); addEventListener('drop', put) })

function picked(e: Event) { const i = e.target as HTMLInputElement; const all = [...(i.files ?? [])]; i.value = ''; upload(all) }
function openDay() { day.value = ru(app.value!.today); error.value = ''; asking.value = true }
async function setDay(d = parse(day.value)) {
  if (!d) { error.value = 'Введите дату, например 23.11.2026'; return }
  busy.value = true
  try { await api('PUT', '/trial/day', { day: d }); asking.value = false; await loadState(); turn.value++; say(`Теперь в пробной версии ${ru(d)}.`) } catch (e) { fail(e) } finally { busy.value = false }
}
async function reset() {
  busy.value = true
  try { await api('POST', '/trial/reset', {}); asking.value = false; await loadState(); turn.value++; await router.push('/'); say('Всё начато сначала: 24.10.2026, файлов ещё нет.') } catch (e) { fail(e) } finally { busy.value = false }
}
</script>
<template>
  <input id="archive" class="sr" type="file" accept=".csv,.txt,text/csv" multiple tabindex="-1" aria-label="Архив прибора" @change="picked" />
  <div class="top"><div>
    <RouterLink to="/" class="logo">YourPipe</RouterLink>
    <div class="top-row">
      <span class="org">{{ app?.organisation }}</span>
      <button v-if="app" class="btn" style="margin-left: auto" title="Только в пробной версии: какой сегодня день" @click="openDay"><Icon name="clock" :size="18" />Проба: сегодня {{ ru(app.today) }}</button>
      <span class="avatar" :title="app?.person" :aria-label="app?.person">ИП</span>
    </div>
  </div></div>
  <div class="frame">
    <nav class="side" aria-label="Разделы">
      <RouterLink :to="'/'" :class="{ here: route.path.startsWith('/periods') }"><Icon name="month" />Месяц</RouterLink>
      <RouterLink to="/files" :class="{ here: route.path.startsWith('/files') }"><Icon name="file" />Файлы<span v-if="app?.waiting" class="badge" :aria-label="`Ждут решения: ${app.waiting}`">{{ app.waiting }}</span></RouterLink>
    </nav>
    <RouterView v-slot="{ Component }"><component :is="Component" :key="route.path + (route.query.t ?? '') + turn" /></RouterView>
  </div>
  <Transition name="fade">
    <Modal v-if="asking" title="Пробная версия: какой сегодня день" action="Поставить день" :busy="busy" @close="asking = false" @go="setDay()">
      <p>Журналы сдают в разные дни месяца. Чтобы не ждать, день здесь можно переставить: 24.10.2026, когда готовят октябрь, и 23.11.2026, когда готовят ноябрь.</p>
      <Field v-model="day" label="Сегодня" :error="error" placeholder="23.11.2026" />
      <div class="row"><button class="btn" type="button" @click="setDay('2026-10-24')">24.10.2026</button><button class="btn" type="button" @click="setDay('2026-11-23')">23.11.2026</button><button class="btn" type="button" @click="setDay('2026-11-24')">24.11.2026</button></div>
      <p class="small soft">Вернуться к началу, без файлов и журналов: <button class="link" type="button" @click="reset">начать сначала</button></p>
    </Modal>
  </Transition>
  <Transition name="fade"><div v-if="dragging || uploading" class="veil" style="color: #fff; pointer-events: none; font-size: 20px; line-height: 28px" role="status">{{ uploading ? `Читаем «${uploading}»…` : 'Отпустите файл, чтобы загрузить архив' }}</div></Transition>
  <Transition name="rise"><div v-if="notices[0]" :key="notices[0].id" class="notice" :role="notices[0].bad ? 'alert' : 'status'"><span class="state" :class="notices[0].bad ? 'no' : 'yes'" style="padding-top: 2px"><Icon :name="notices[0].bad ? 'warn' : 'check'" /></span><span>{{ notices[0].text }}</span><button class="btn round" style="min-height: 26px; width: 26px" aria-label="Убрать" @click="drop(notices[0].id)"><Icon name="cross" :size="16" /></button></div></Transition>
</template>
