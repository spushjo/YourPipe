import type { Finding } from './types'

export class Fault extends Error {
  constructor(public status: number, public code: string, text: string, public fields: Record<string, string> = {}, public asks: Finding[] = []) { super(text) }
}

export async function api<T = unknown>(method: string, path: string, body?: unknown): Promise<T> {
  let r: Response
  try {
    r = await fetch('/api' + path, { method, body: body instanceof Blob ? body : body === undefined ? undefined : JSON.stringify(body) })
  } catch {
    throw new Fault(0, 'offline', 'Нет связи с сервером. Введённое осталось на месте: попробуйте ещё раз.')
  }
  const out = await r.json().catch(() => ({}))
  if (!r.ok) throw new Fault(r.status, out.code ?? 'internal', out.text ?? 'Ошибка на нашей стороне. Попробуйте ещё раз.', out.fields, out.asks)
  return out as T
}
export const get = <T>(path: string) => api<T>('GET', path)
export const post = <T = unknown>(path: string, body: unknown = {}) => api<T>('POST', path, body)
export const newId = () => crypto.randomUUID()
