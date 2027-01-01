# How the frontend is built

Summary: where a piece of the interface belongs, the four kinds of state and where each lives, how pages read and change data, which states a page and a form go through, and how to add a page.
Read this when: you build a page or a part of one, decide where to keep a value, or handle loading, saving and failure.

What a page must achieve is in [Working pages](../pages/working-pages.md) and the document of its topic; which pages exist, in [Journeys and pages](../pages/journeys-and-pages.md#all-pages-behind-the-sign-in); how it looks, in [the design](../../design/README.md). The short form for daily work, with the rules of style, is `.claude/rules/frontend.md`. The [public pages](../../adr/0011-public-pages-as-finished-html.md#decision) share only `shared/` with what stands here.

Here stands what two sessions would otherwise solve in two ways. All of it is our choice unless a source is named. Names of files, keys and pauses between two attempts are settled with the code.

## The parts

```mermaid
flowchart LR
  subgraph B[Browser]
    R[Address and router] --> P[Page]
    P --> W[Widgets, features, entities]
    W --> S[shared/ui: our components]
    W --> Q[TanStack Query: what the server said]
    Q --> C[shared/api/client.ts]
  end
  C -- "/api/v1/…" --> G[server]
  G -- "answer, checked by its schema" --> C
```

Data comes down, what the person does goes up: a component shows what it is given and reports what was pressed. It never changes what it was given. [React](../../research/spec-method.md#how-they-describe-the-interface) and Android teach the same, and [Vue](https://vuejs.org/guide/components/props.html#one-way-data-flow) works the same way.

### Where a piece belongs

| It is | It goes to | Example |
| --- | --- | --- |
| used by one page only | `pages/<page>/` | the groups of the month |
| a large block on several pages | `widgets/` | the frame with menu, search and messages |
| something the person does, on several pages | `features/` | uploading files, marking a journal as sent |
| a thing of the business: its requests, and how it is shown small | `entities/` | a period with its state, a building |
| without any meaning for the business | `shared/` | a button, a dialog, a number as text |

It begins in the page and moves down when a second page needs it. A component does one thing; if describing it takes an "and", it is two.

## Where state lives

Every value has one home. A copy is wrong some day, and nobody sees which of the two.

| Kind | Home | Example | Lost when |
| --- | --- | --- | --- |
| **What the server said** | TanStack Query, and nowhere else | days, sums, groups, roles | the page fetches it again |
| **Where one is** | the [address](../pages/working-pages.md#addresses) | month, open day, tab, filter | never: a link brings it back |
| **What was typed and isn't saved** | the component of the form (`PAGE-22`) | six values of a day | saved, or given up by the person |
| **What belongs to this visit** | Pinia, if several pages need it; else the component | files being sent, changes waiting for a connection; what is ticked | the window is closed |

- **What can be computed from these is not kept.** Whether a button is active, how many rows are ticked, whether a field was changed: worked out each time. What is a reported figure comes [from the server](../pages/working-pages.md#figures-and-dates) even then.
- **The browser's own storage** holds only how somebody likes the view, such as the theme or a folded chart, and the id of the organisation used last. Nothing of an organisation's data, for the computer may be shared.
- On another organisation its data leave the memory; on signing out, everything does (`SIGN-06`).

## Reading data

- Every key in the query store begins with the organisation, so that two windows or a quick change never mix two of them. This is the same rule as on the server ([I-01](../invariants.md#invariants)).
- **What was fetched is shown at once and fetched again** when its page opens, when the window comes to the front, and when the connection is back. So a page is quick, and right a moment later.
- **For another building, month or organisation the old figures go first** (`PAGE-03`). Only the same thing may show what it had while the new answer is on its way.
- After a change, all data of this organisation count as old, and what is on the page is fetched again. One rule instead of a list for each action: a typed day changes the period, the month, the messages and the history.
- **Work on the server is followed by its record** ([rule](api.md#what-all-requests-share)): the page asks until the file, the journal or the payment has reached an end, and goes on doing so when one comes back to it (`PAGE-21`).
- A read that gets no answer is tried again by itself. An answer with a reason is not: it would be the same.
- An answer that doesn't fit its schema is a fault of ours and is shown as one. It is never shown in part, because a missing figure would look like none.

## Changing data

A change is shown as done only after the server has said so (`PAGE-16`). There is no exception for "nearly always works".

```mermaid
sequenceDiagram
  actor K as Keeper
  participant F as Form
  participant C as client.ts
  participant S as Server
  K->>F: types, presses Сохранить
  F->>C: values, the state the keeper saw, an id
  C->>S: request
  alt saved
    S-->>F: what holds now
    F->>K: Сохранено, and the page fetches anew
  else refused, or a check asks
    S-->>F: code, field
    F->>K: what is the matter, everything typed is still there
  else somebody else changed it
    S-->>F: conflict, with the new state
    F->>K: both values side by side
  else no answer
    C-->>F: unknown
    F->>K: what follows depends on the kind of change
  end
```

**When no answer comes,** the kind of change decides. Each change says in the code which of the two it is:

| Kind | Such as | What the page does |
| --- | --- | --- |
| it saves what was typed | a day, a contract number, a note, a file | keeps it, says so, and sends it again by itself with the same id (`PAGE-18`) |
| it does something that counts | closing, marking as sent, paying, inviting, removing | never sends it again by itself. Looks what is true, and shows that (`PAGE-19`) |

The id of what a form makes is chosen when the form opens, and is the same in every attempt. So a repeat makes [no second one](../invariants.md#a-repeat).

## The states of a page

```mermaid
stateDiagram-v2
  [*] --> loading
  loading --> shown: the answer is there
  loading --> empty: there is nothing yet
  loading --> failed: no answer
  loading --> not_found: unknown, or not theirs
  failed --> loading: tried again
  empty --> shown
  shown --> empty
  shown --> stale: fetching again failed
  stale --> shown
```

| State | The person sees | Rule |
| --- | --- | --- |
| `loading` | the outline of the page, never a 0 or an empty table. If the answer comes at once, no outline at all: a flash looks like a fault | `PAGE-02` |
| `empty` | whether that is good, and what to do | `PAGE-05` |
| `failed`, also by a fault of ours | what is the matter and a way to try again, in the place of the part that failed; the rest works | `PAGE-07` |
| `not_found` | one page, whether it doesn't exist or isn't theirs | `PAGE-06` |
| `stale` | the figures, and that they may be old | `PAGE-02`, `PAGE-27` |

Every list, panel and block with a request of its own has these states, not only the page. [Pictures](../../design/screens/frame/README.md).

## The states of a component

- **One value says in which state something is**, such as `status: typing | asking | saving | saved`. Not several yes-or-no values: with `isSaving` and `hasError` apart, both can be true, and the screen shows something nobody drew.
- Before building, list every state one can see and what leads from one to the next. For the difficult ones this is done in [How the difficult components behave](../../design/behaviour.md).
- Each state has a [story](../development/testing.md#how-a-session-proves-that-a-screen-works). A state without one was forgotten, or can't happen.

## Forms

- The form is checked with the schema that the server's description gives, and the server checks again. What only the server can know comes back with the name of its field and stands there, like the others.
- A field is checked when one leaves it, not at every key, and the whole form when it is sent. After an error the focus goes to the first field that has one.
- The button that saves is inactive only while nothing has been changed. If something is missing, it can be pressed and says what. While the request is on its way it takes no second click.
- Leaving with something unsaved asks (`PAGE-17`). That question stands in one place, for links, the arrow back, Esc and another day alike.

## When something outside the page changes

| What | What the interface does | Rule |
| --- | --- | --- |
| the session ended | a dialog over the page to sign in; the same person goes on, with everything typed; for another one the page begins anew | `PAGE-20` |
| a right was taken away, nobody paid, the organisation was closed | the refused request is the news: the page fetches roles and subscription again, and its buttons follow | `ACC-09` |
| a new version of the product | a strip offers it; it never loads itself over something unsaved | `PAGE-29` |
| a file of an old version is gone from the server | the same strip, not a white page | `INST-21` |
| a part of a page breaks by a fault in our code | the part says so, the frame and the rest go on; we are told the kind and place, never the text | [what is logged](../operations/installation.md#what-is-logged) |

## Figures, days and words

- A figure is a text from the server to the screen. It never becomes a JavaScript number, which would turn some of them by a hundredth; one function makes the text one reads from it.
- A day is a text too, and never a `Date`, which would move it by a time zone (`PAGE-10`). Only a moment is one.
- Every word stands in the translation file of its module. Plurals have [three forms](../pages/working-pages.md#wording).

## Weight

- Each page is a part of its own and is loaded when it is opened. Nobody but us loads the pages of platform administration.
- Nothing comes from another site: fonts, icons and scripts are ours ([headers](../operations/installation.md#headers-of-every-answer)).
- A new package needs a reason in the pull request: what it weighs, and why the browser or Vue can't do it. The limits are in [Technical targets](targets.md#size).

## Adding a page

1. Its row in [Journeys and pages](../pages/journeys-and-pages.md#all-pages-behind-the-sign-in): name, address, question. If the address begins with a word of its own, the proxy has to know it, and a [test](../../adr/0011-public-pages-as-finished-html.md#consequences) compares.
2. `pages/<page>/` with its route; nothing else has to be edited to make it known.
3. Its requests in `entities/`, with the organisation in every key.
4. All [states](#the-states-of-a-page), then the content.
5. What it must show in the first window of 1100 by 530 (`PAGE-01`), then 320 pixels and the keyboard.
6. Stories, and the journey it belongs to.
