# ADR-008: Library choices (Vue ecosystem)

Status: accepted. Context: C1 Vue 3 + Tailwind; additional libs need ADR; prefer headless.
Options per concern (≥3 incl. no-library where sensible):
- Grid viewer: (1) custom canvas renderer (accepted, ADR-006); (2) Handsontable — rejected (editing, weight); (3) AG Grid — rejected (weight, licence).
- Table/grid (data entry): (1) custom table with keyboard nav (accepted for ≤34 rows); (2) TanStack Table headless (accepted as primitive if needed); (3) PrimeVue DataTable — rejected (non-headless).
- Headless primitives: (1) Reka UI (Radix port for Vue, accepted); (2) Radix Vue (same family); (3) custom — rejected (a11y burden).
- i18n: (1) vue-i18n (accepted, key-based JSON matching 3x-ui pattern); (2) custom — rejected.
- Form validation: (1) vee-validate + zod (accepted); (2) custom — rejected.
- State: (1) Pinia (accepted); (2) plain reactive — rejected for app state.
- Go: Gin + GORM (3x-ui pattern, accepted); xlsx via OOXML patching (ADR-001); no Python sidecar.
Decision: as above. Reversal cost: low–medium. Re-open only with new evidence (e.g. Reka maintenance halt).
Evidence: stack-constraints.md; versions verified at build time.
