import { count, days } from '../format'
import type { Bad, FileView } from '../types'
import { num } from '../format'

/** What needs the keeper, in few words. */
export const needs = (f: FileView) => [
  f.stale.length && count(f.stale.length, 'закрытый период изменился', 'закрытых периода изменились', 'закрытых периодов изменились'),
  f.bad.length && count(f.bad.length, 'строка не принята', 'строки не приняты', 'строк не принято'),
  f.choose.length && `${days(f.choose.length)}: выбрать, что верно`,
  f.check.length && `${days(f.check.length)} проверить`,
  f.missing.filter((m) => m.over).length && `не хватает: ${days(f.missing.filter((m) => m.over).reduce((n, m) => n + m.days.length, 0))}`,
].filter((x): x is string => !!x)

export function waits(f: FileView): { title: string; text: string } {
  const r = f.result
  switch (f.waits) {
    case 'unknown_meter': return { title: `Прибора № ${r.serial} нет в организации`, text: `Файл с прибора № ${r.serial}, а в организации есть № ${f.device ? '19503113' : ''}. Ничего не взято. Если этот файл попал сюда по ошибке, отметьте, что он не нужен. Если это ваш прибор, его нужно добавить: тогда файл прочитается сам.` }
    case 'date_order': return { title: 'Непонятно, где день, а где месяц', text: `В файле стоит «${r.example}». По одной дате это не определить.` }
    case 'no_serial': return { title: 'В файле нет номера прибора', text: 'Он должен стоять в первой строке, например «Архив прибора: Эльф (19503113)». Выгрузите архив из программы прибора ещё раз и не меняйте его.' }
    case 'no_columns': return { title: 'Не хватает столбцов', text: `Во второй строке нет: ${(r.missing ?? []).join(', ')}. Выгрузите посуточный архив со всеми столбцами.` }
    case 'no_lines': return { title: 'В файле нет ни одного дня', text: 'Есть заголовок, но нет строк с показаниями. Проверьте, за какие дни снят архив.' }
    case 'mostly_bad': return { title: 'Больше половины строк не читается', text: 'Похоже, это другой файл или он испорчен. Ничего не взято.' }
    case 'several_lines_a_day': return { title: 'На один день приходится несколько строк', text: 'Похоже, это часовой архив. Выгрузите из программы прибора посуточный.' }
  }
  return { title: 'Файл не читается', text: 'Это не таблица CSV. Выгрузите архив из программы прибора в CSV: таблицы Excel пробная версия не читает.' }
}

export function badWhy(b: Bad) {
  const where = b.title ? b.title + ': ' : ''
  switch (b.reason) {
    case 'no_day': return `День не читается: «${b.got}»`
    case 'empty': return `${where}пусто`
    case 'no_number': return `${where}не число: «${b.got}»`
    case 'hours_range': return `${where}${num(b.got)} ч. В сутках от 0 до 24`
    case 'negative': return `${where}${num(b.got)}. Не может быть меньше 0`
    case 'temperature_range': return `${where}${num(b.got)} °C. Бывает от 0 до 150`
    case 'future_day': return 'Этот день ещё не наступил'
    case 'day_twice': return `Этот день стоит и в строке ${b.other}, с другим значением`
  }
  return 'Строка не читается'
}
