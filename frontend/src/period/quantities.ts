import type { Quantity, Sums } from '../types'

export const quantities: { key: Quantity; sign: string; word: string; unit: string; sum?: keyof Sums; mean?: 'flow_difference' | 'supply_temperature' | 'return_temperature' | 'temperature_difference'; narrow?: boolean }[] = [
  { key: 'hours_worked', sign: 'Тш', word: 'работал', unit: 'ч', sum: 'hours_worked', narrow: true },
  { key: 'hours_lost', sign: 'Тн', word: 'потеря', unit: 'ч', narrow: true },
  { key: 'supply_volume', sign: 'V1', word: 'подача', unit: 'м³', sum: 'supply_volume', narrow: true },
  { key: 'return_volume', sign: 'V2', word: 'обратка', unit: 'м³', sum: 'return_volume' },
  { key: 'supply_mass', sign: 'М1', word: 'подача', unit: 'т', sum: 'supply_mass' },
  { key: 'return_mass', sign: 'М2', word: 'обратка', unit: 'т', sum: 'return_mass' },
  { key: 'flow_difference', sign: 'V1−V2', word: 'разность', unit: 'м³', mean: 'flow_difference' },
  { key: 'supply_temperature', sign: 't1', word: 'подача', unit: '°C', mean: 'supply_temperature' },
  { key: 'return_temperature', sign: 't2', word: 'обратка', unit: '°C', mean: 'return_temperature' },
  { key: 'temperature_difference', sign: 'dt', word: 'разность', unit: '°C', mean: 'temperature_difference', narrow: true },
  { key: 'heat', sign: 'Q', word: 'тепло', unit: 'Гкал', sum: 'heat', narrow: true },
]
