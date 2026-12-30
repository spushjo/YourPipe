<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { get } from '../api'
import Icon from '../components/Icon.vue'
import { count, days, moment, span } from '../format'
import { choose, fail } from '../state'
import type { FileView } from '../types'
import { needs, waits } from './file'
const list = ref<FileView[]>()
onMounted(async () => { document.title = 'Файлы'; try { list.value = await get<FileView[]>('/files') } catch (e) { fail(e) } })
</script>
<template>
  <main>
    <section class="card strip"><h1 style="font-size: 18px">Файлы</h1><div class="end"><button class="btn first" type="button" @click="choose">Загрузить архив</button></div></section>
    <section v-if="list?.length" class="card" style="padding: 8px 0 12px"><div class="scroll"><table>
      <thead><tr><th scope="col">Файл</th><th scope="col">Загружен</th><th scope="col">Дни</th><th scope="col">Состояние</th><th scope="col">Результат</th></tr></thead>
      <tbody><tr v-for="f in list" :key="f.id">
        <td><RouterLink class="link" :to="'/files/' + f.id"><b>{{ f.name }}</b></RouterLink><p class="small soft">{{ f.meter ? `${f.address}, ${f.device} № ${f.result.serial}` : f.result.serial ? `прибор № ${f.result.serial}` : '' }}</p></td>
        <td class="nowrap">{{ moment(f.at) }}<p class="small soft">{{ f.person }}</p></td>
        <td class="nowrap"><template v-if="f.first">{{ span(f.first, f.last!) }}<p class="small soft">{{ days(f.days) }}</p></template></td>
        <td><span class="state" :class="f.state === 'waiting' ? 'no' : f.state === 'accepted' ? 'yes' : ''"><Icon :name="f.state === 'waiting' ? 'warn' : f.state === 'accepted' ? 'check' : 'cross'" />{{ f.state === 'waiting' ? 'ждёт решения' : f.state === 'accepted' ? 'принят' : 'не нужен' }}</span></td>
        <td><template v-if="f.state !== 'accepted'">{{ waits(f).title }}</template><template v-else><p v-for="n in needs(f)" :key="n" class="mark no" style="display: flex"><Icon name="alarm" />{{ n }}</p><span class="soft">{{ [f.result.new && count(f.result.new, 'новый день', 'новых дня', 'новых дней'), f.result.same && `${f.result.same} без изменений`, f.result.changed && `${f.result.changed} с другим значением`].filter(Boolean).join(', ') || 'дней для журналов нет' }}</span></template></td>
      </tr></tbody></table></div></section>
    <section v-if="list" class="card pad"><button type="button" class="put" @click="choose"><Icon name="upload" :size="28" /><span><b>{{ list.length ? 'Перетащите архив сюда или выберите его' : 'Файлов ещё нет. Перетащите архив сюда или выберите его' }}</b><br /><span class="soft">CSV из программы прибора, до 20 МБ. Дом и прибор найдутся по номеру внутри файла.</span></span></button></section>
  </main>
</template>
<style scoped>.put { display: flex; align-items: center; gap: 16px; width: 100%; padding: 20px; border: 1px dashed var(--soft); border-radius: 20px; text-align: left; transition: background-color var(--t), border-color var(--t); } .put:hover { background: var(--row-over); border-color: var(--accent); }</style>
