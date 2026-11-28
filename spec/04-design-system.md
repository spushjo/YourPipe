# 04 — Design system

Purpose: tokens, components with all states, formatting, i18n conventions. Audience: frontend implementers. Status: drafted. Dependencies: `03-ux-spec`.
Inputs to read: `03-ux-spec.md`.

## 1. Tokens (CSS variables → Tailwind theme)

Tailwind v4 (verify at build; A15). Tokens: `--color-bg`, `--color-surface`, `--color-text`, `--color-text-muted`, `--color-border`, `--color-primary`, `--color-danger`, `--color-warning`, `--color-success`, `--radius-sm/md/lg`, `--space-1..8`, `--font-sans` (Cyrillic-capable: system + "Inter" fallback), `--font-mono` (tabular figures). Light/dark via `[data-theme]`; contrast computed ≥4.5:1 for text (checked in Storybook a11y addon).

REQ-DS-001 When theme is dark, the system shall meet 4.5:1 text contrast. Example: body text #111 on #fff (light) / #eee on #111 (dark) both ≥4.5:1.

## 2. Type scale (Cyrillic, tabular figures)

Base 16px; scale 12/14/16/20/24/32. Numbers use `font-variant-numeric: tabular-nums`. Dates `dd.mm.yyyy`; decimals comma in RU locale.

## 3. Component inventory (all states)

App shell; data table (sticky header, inline edit, keyboard nav, row status); import wizard; validation list; period picker; badges; toasts with undo; dialogs; form controls; file drop zone; print preview; grid viewer (read-only faithful render, selection, range highlight, binding badges by kind + icon/text cues); binding inspector; binding health panel; test-fill diff viewer; version history.

REQ-DS-002 When a binding badge is shown, the system shall pair colour with an icon + label. Example: table binding → blue badge with "Таблица" text + table icon.

## 4. Motion

Transitions ≤200ms; `prefers-reduced-motion` disables animation.

## 5. i18n key conventions

`area.screen.element` (e.g. `f2.generate`); RU text written out in spec; EN second. Example: `f2.generate`: RU «Сформировать», EN «Generate».
