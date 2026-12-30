import { reactive, ref } from 'vue'
import { api, Fault, get, newId } from './api'
import { router } from './router'
import type { AppState } from './types'

export const app = ref<AppState>()
export const loadState = async () => { app.value = await get<AppState>('/state') }

export const notices = reactive<{ id: string; text: string; bad: boolean }[]>([])
export const drop = (id: string) => { const i = notices.findIndex((n) => n.id === id); if (i >= 0) notices.splice(i, 1) }
export function say(text: string, bad = false) {
  const id = newId()
  notices.splice(0, notices.length, { id, text, bad })
  if (!bad) setTimeout(() => drop(id), 7000)
}
export const fail = (e: unknown) => say(e instanceof Fault ? e.message : 'Что-то пошло не так. Обновите страницу.', true)

export const uploading = ref('')
/** Takes files whole, one after another, and leads to what the last one has done. */
export async function upload(files: Iterable<File> | null | undefined) {
  const all = [...(files ?? [])]
  if (!all.length || uploading.value) return
  try {
    let got = { id: '', repeat: false }
    for (const f of all) {
      uploading.value = f.name
      got = await api('POST', `/files?id=${newId()}&name=${encodeURIComponent(f.name)}`, f)
    }
    if (got.repeat) say('Этот файл уже загружали. Ничего не изменилось, вот что он сделал.')
    await loadState()
    await router.push({ path: `/files/${got.id}`, query: { t: Date.now().toString(36) } })
  } catch (e) { fail(e) } finally { uploading.value = '' }
}
/** The one file input of the page stands in App.vue. */
export const choose = () => document.getElementById('archive')!.click()
