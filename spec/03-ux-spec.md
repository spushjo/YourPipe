# 03 — UX spec

Purpose: navigation, screens, flows with all states + keyboard path + RU string keys. Audience: frontend implementers. Status: drafted. Dependencies: `01-product-brief`, `02-domain-model`.
Inputs to read: `01-product-brief.md`, `02-domain-model.md`.

## 1. Navigation + screen inventory

Shell: sidebar (Объекты, Периоды, Шаблоны, Пользователи, Настройки) + topbar (object switcher, theme, user). Screens: Object list/detail, Device passport, Period list/detail, Import wizard, Validation review, Print preview, Report detail, Template builder (grid + inspector + health), Test-fill diff, Admin (users/roles/tokens/backup).

## 2. Flows

### F1 Setup (object, device passport, signatories, period rule)
Steps: create object → add device → set signatories → set period start day → save. States: empty (no objects → CTA), loading, error (validation), success (toast). Keyboard: Tab through form, Enter saves. Keys: `f1.title` «Настройка объекта», `f1.save` «Сохранить».

### F2 Monthly report (object+period+template → import → map → validate → preview → generate → download → submit)
Steps: pick object/period/template → import (upload/paste/manual) → auto-detect + map → validation review (blocking vs warning, inline fix + audit) → faithful print preview → generate → download → mark submitted. States: each step has loading/error/empty/partial. Blocking errors disable Generate with link to fix. Keyboard: full path without mouse (Tab, arrows in table, Enter to fix). Keys: `f2.import` «Импорт данных», `f2.validate` «Проверка», `f2.generate` «Сформировать», `f2.download` «Скачать», `f2.submit` «Отправить на подпись».

### F3 Events (reset, split, gap, re-issue)
Steps: open period → New event → type (reset/split/gap) → fill → save → chain updates. States: no events (empty), conflict (overlap → error). Keys: `f3.new_event` «Новое событие».

### F4 History backfill (legacy workbook)
Steps: upload workbook → layout detect → period map → chain review (resets/splits/gaps proposed) → validation → confirm. States: parse error, partial (some sheets failed → list). Keys: `f4.upload` «Загрузить архив».

### F5 Template builder (import → lint → bind → health → test fill → publish → assign)
Steps: import .xlsx → inspection report (lint) → define bindings (grid + inspector) → live health panel → test fill (before/after diff + coverage) → publish → assign to object. Variants: re-import edited file (migration diff), clone/retire, upgrade period to new version. States: lint errors (block), suggestions (propose only), health warnings. Keyboard: arrows move selection, Enter opens inspector, Esc closes. Keys: `f5.import` «Импорт шаблона», `f5.publish` «Опубликовать», `f5.test_fill` «Тестовое заполнение».

### F6 Admin (users, roles, tokens, backup/restore)
Steps: manage users → roles → API tokens (scoped) → backup (download) / restore (upload). States: empty (no users), error (restore failed). Keys: `f6.users` «Пользователи», `f6.backup` «Резервная копия».

## 3. ASCII wireframes (one per screen, abbreviated)

```
F2 import: [Upload|Paste|Manual] → [Map table] → [Preview rows] → [Fix errors] → [Confirm]
F2 review: [Error summary] → [Validation list: BLOCK/WARN + row link] → [Preview] → [Generate]
F5 builder: [Grid (selection, badges)] | [Inspector: kind/field/format] | [Health panel] → [Test fill diff]
```

## 4. Accessibility

WCAG 2.2 AA; keyboard-complete data entry; focus visible; non-colour cues (icons + text) for status; reduced-motion respected.

REQ-UX-001 When a validation BLOCK exists, the system shall disable Generate and link to the first blocking item. Example: VR-001 → Generate disabled, "Исправить" focuses the row.
