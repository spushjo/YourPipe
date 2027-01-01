---
paths:
  - "frontend/**"
---

# Frontend rules

What a page has to achieve is in the specification (its map is `docs/spec/README.md`), the approved look in `docs/design/` (its `README.md` is the map; `behaviour.md` there has the states and keys of the difficult components), where state lives and how a page reads, saves and fails in `docs/spec/system/frontend.md`, versions and folders in `docs/spec/development/repository.md`. These rules come from WTrain; `docs/adr/0006-what-comes-from-wtrain.md` says what changed and why.

## What this is

Vue 3.5, TypeScript 6.0 (strict) and Vite 8: one single-page app, built to files that the proxy serves. The public pages in `src/site/` are a second entry that imports only `shared` and is built to finished HTML (ADR-0011). In the app: TanStack Query for server state, Pinia only for client state, Reka UI for accessible primitives, vue-i18n for every text. `@` stands for `src/`. People work with it at a desk, in long tables. The first screen must hold what counts in the owner's window of 1100 by 530 px (`PAGE-01`), everything can be used from 320 px on, and the specification names what is laid out for a phone.

## Layers (Feature-Sliced Design)

`app` → `pages` → `widgets` → `features` → `entities` → `shared`. A file imports only from layers below its own.

- `app/`: start, providers, global styles, and the router, which collects the routes of the pages.
- `pages/<slice>/`: one per screen. `route.ts` declares its route, `ui/<Name>Page.vue` is the component. What only this page uses lives here.
- `widgets/`, `features/`, `entities/`: large blocks, user actions and business nouns used by more than one page. An entity's queries, writes and query keys are in its `api/`.
- `shared/`: no business meaning. `api/client.ts`, `api/generated/<module>/` (never edit), `lib/`, `ui/` (the kit, `tokens.css`, `tailwind.css`), `i18n/ru/<module>.json` and `common.json`.
- Segments are named `ui`, `model`, `api`, `lib`, `config`. Never `components`, `hooks`, `utils`, `helpers` or `types`.

No file is edited by every feature: routes, query keys and texts live with their owner and are collected with `import.meta.glob`. In WTrain, 25 of 48 features edited the one translation file.

## Rules

- Never import upward or between two slices of one layer. Import another slice only through its `index.ts`; the router's glob over `pages/*/route.ts` is the one exception. Inside a slice, use relative imports.
- Pages first. Move code down a layer when a second page needs it, in a commit of its own.
- A component holds its markup, logic and one `<style scoped>` block in plain CSS, which begins with `@reference "@/shared/ui/tailwind.css";` and uses tokens through `@apply`. No other CSS files besides those in `shared/ui/` and `app/styles/`.
- BEM in each component: the root's class is the block, every selector starts with it, modifiers are switched with object syntax. No utility classes in templates, no class names built from strings, no `style=` except custom properties that carry data.
- No `:deep()`, `:global()` or unscoped styles. A parent only places a child: margin, grid or flex placement, width, alignment. Anything else goes through the child's props.
- The look comes from our own design. Take a part's values and every state from `ui.css` and `ours.css` in the design's files, which `docs/design/parts.md` explains and the artifact tools read, and a component of ours from `components.md` there; not from a picture, DTF's site or the component copied from WTrain. In the code they become tokens in `tokens.css`; no arbitrary values. A part that neither has is put together from those that exist and recorded in `components.md`. DTF's name, logo, illustrations, fonts and icon paths stay out. Use what is Baseline "widely available", or what the page is complete without (`PAGE-42`).
- Icons come from the sprite through `AppIcon`, never as paths in a template.
- Server data only through TanStack Query, each key beginning with the organisation; after a write, invalidate every key of it, because one change reaches several modules. Never copy it into Pinia.
- One value says in which state a component is, never several booleans. A change that counts, such as closing or paying, is never sent again by itself.
- Every response is parsed with its generated Zod schema in `client.ts`; a mismatch is a bug. Forms validate with the same schemas and show the server's field errors at the fields.
- Quantities arrive as strings and stay strings until they are formatted. The interface never adds, averages or rounds a reported number: if a screen needs a total, the API returns it.
- Every text is a key in the Russian file of its module, `{name}` for values, `|` for plurals with all three Russian forms. An error is shown by the text for its `code`.
- Numbers and dates go through `shared/lib/format.ts`: decimal comma, no-break space (U+00A0) between thousands, `20.10.2026`, and the unit always beside the number.
- An estimated, corrected or problem day is marked by text or shape as well as colour, on every screen that shows it.
- A long task (import, export) shows the state of its record and goes on when the page is left. Requests that change something send an id made here, so that a repeat does no harm.
- "Not found" and "no access" look the same.

## Tables

- The month has up to 32 days by 18 columns. The head and the first column stay in view, numbers are right-aligned with equal digits, and the table scrolls inside its frame, never the page.
- It works with the keyboard, and a screen reader hears row and column headers.

## Accessibility is part of done

One `h1` per page, labelled controls, focus moved to the `h1` on navigation, visible focus, status never by colour alone. Prefer Reka UI for dialogs, menus and comboboxes.

## Tests

- No committed unit tests beside the code; scratch tests are `*.scratch.test.ts`. Journeys in `tests/e2e/` prove behaviour; every component has stories for each state (default, loading, empty, error, each modifier) in both themes, run with axe.
- Query by role and accessible name. Expected numbers come from `tools/reference/expected/`.
- A change to the look is compared with its approved screen, picture beside picture, before the pull request.
- `make gen` rewrites `shared/api/generated/`; a type error there is fixed in Go.
- TypeScript strict; `any` is a lint error. Comments say why, in two lines at most.
