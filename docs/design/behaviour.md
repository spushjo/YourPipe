# How the difficult components behave

Summary: for six components, when to use them and when not, every state and what leads from one to the next, each key, and what a screen reader says.
Read this when: you build, change or test one of them, or need something similar.

How they look is in [New components](components.md), [parts](parts.md) and the pictures; how they move, in [Motion](motion.md). Here is only what they do. The form of a description is taken from [Microsoft, GOV.UK and MDN](../research/spec-method.md#how-they-describe-the-interface). Rules with a number stand in the specification, and it counts if something here differs. What has no number is our choice.

A component gets a place here if somebody could build it from its picture and still get it wrong. A button, a tab or a menu behaves [as in our parts](parts.md) and needs none.

| Component | For |
| --- | --- |
| [Table of days](#table-of-days) | reading and checking a month |
| [Panel of a day](#panel-of-a-day) | where a figure comes from, typing and correcting it |
| [Field for a figure or a date](#field-for-a-figure-or-a-date) | everything one types from paper |
| [Rows one can tick](#rows-one-can-tick) | doing one thing to many buildings |
| [Question before closing](#question-before-closing) | what can't be taken back |
| [Dropping files](#dropping-files) | bringing in archives |

## Table of days

The days of one period as on the printed form, one row for each, with the sums below.

- **Use it** for the days of a period. **Not** for a list of buildings or files: there each row leads to another page, and plain links do that better.
- **States of a row:** read; estimated; typed by hand; missing; needs somebody (check, choose, name a cause); open beside the table. More than one can be true, and each has its word. Missing has no figure, never 0 (`PAGE-02`).
- **States of the table:** loading, failed with a button to load the days again, shown, closed. Closed looks the same and opens the same panel, without the ways to change something.

| Key or mouse | Does |
| --- | --- |
| click on a row, Enter | opens the day beside the table; the row stays under the pointer (`PAGE-38`) |
| Tab | into the table, to the row that had the focus last or the first that needs somebody; once more, out of it (`PAGE-31`) |
| ↓ ↑ | the next row, the one before. The line for the month before is a row too, the sums are none |
| Home, End | the first day, the last day |
| Page Down, Page Up | seven days on, seven back |
| → ← | scrolls sideways where the table is wider than its frame; the date stays in view |

- The head stays below the top bar while one scrolls. The focus is always visible, and the head never covers it.
- **A screen reader says** of a row: the day, its marks in words, the heat with its unit; and the name of the column for each further figure. The table's own name has building and month.

## Panel of a day

Says where the figures of one day come from, and is the place to type or correct them.

- **Use it** for everything about one day. **Not** for something that concerns several, such as a cause for eight days: that is a dialog with its own list. On a phone the panel is a dialog from the lower edge.

```mermaid
stateDiagram-v2
  [*] --> reading: a day is opened
  reading --> typing: Исправить, or a missing day
  typing --> asked_to_leave: leaves
  asked_to_leave --> typing
  asked_to_leave --> [*]: gives it up
  typing --> saving: Сохранить
  saving --> typing: refused
  saving --> check_asks: looks odd
  check_asks --> typing: Исправить
  check_asks --> saving
  saving --> conflict: changed by another
  conflict --> saving
  saving --> unsent: offline
  unsent --> saving
  saving --> reading: saved
  reading --> [*]: closed
```

- Leaving is Esc, the cross, another day or any link; whoever gives it up gets to where they wanted. Nothing typed means nothing to ask about: then it closes at once.
- After `refused` the reason stands at the field. From `check_asks` "Значения верные", with a note, saves after all. In `conflict` both values stand side by side, and the one chosen is saved.
- `unsent` keeps every value in its field, says that they aren't saved yet, and sends them by itself once there is a connection (`PAGE-17`, `PAGE-18`). The session may end in any state; after signing in again it goes on where it was (`PAGE-20`).
- All six values and a reason are needed (`NUM-10`). The day before and the day after stand beside the fields, and below them what volume and temperatures give as heat, as soon as they are all there.
- In a closed period there is no `typing` of the closed value: it stays, and what is known now stands beside it.

| Key or mouse | Does |
| --- | --- |
| the arrows in its head; ↓ ↑ while no field has the focus | the day after, the day before, without waiting for the motion to end (`PAGE-35`) |
| Enter in a field | the next field; from the last one to the reason, then to "Сохранить". It never saves half a day (`PAGE-30`) |
| Enter on "Сохранить" | saves. If a check asks, the focus goes to its text and not to a button, so that the same Enter can't answer it (`PAGE-26`) |
| after saving | the focus is on the way to the next day that needs something, or back in the table if none does |
| Esc, the cross | closes, or asks first; the focus returns to the row |

- **The focus** goes into the panel when a day opens: to its title, and to the first empty field if the day is missing.
- **A screen reader says** the day as title, each field with its name and unit ("V1, подача, кубические метры"), the text of a check when it appears, and "Сохранено" after the server has said so.

## Field for a figure or a date

A field for text that reads what was typed and shows how it understood it.

- **Use it** for readings, totals, sums and days. **Not** the browser's own field for numbers: it changes a value when the wheel turns over it, and doesn't say what is wrong ([why](../research/working-pages.md#typing-without-losing-it)). A calendar stands beside a date and never replaces typing it.

| State | One sees |
| --- | --- |
| empty | nothing, or an example in grey; never a 0 |
| typing | exactly the keys one has pressed; nothing jumps or is filled in |
| understood, after leaving it | the value as the product writes it: `30087.5` becomes `30 087,50` |
| asks | what one typed, untouched, and below it the two things it could be, as for `1,292` |
| refused | the same, with the limit it breaks |
| not to be changed now | the value as text, and beside it why (`PAGE-06`) |

- What it takes is in [the table of cases](../spec/pages/working-pages.md#figures-and-dates) (`PAGE-11` to `PAGE-13`). It never drops a digit and never rounds one.
- The unit stands beside the field and isn't typed. A value pasted with its unit is understood if the unit is the right one.
- On a phone it opens the keys for numbers, with the comma.
- **A screen reader says** name and unit, and with an error its text at once; the field is marked as wrong, not only coloured.

## Rows one can tick

A list in which one picks several rows, and a bar at the bottom that says how many and does one thing with them.

- **Use it** where the same step is due for many: closing, printing, marking as sent. **Not** where each needs a look of its own, such as a journal that was returned (`MANY-21`, `MANY-30`).

```mermaid
stateDiagram-v2
  [*] --> none: nothing is ticked, no bar
  none --> some: a row is ticked
  some --> none: Снять все
  some --> question: the button of the bar
  question --> some: Отмена
  question --> running: confirmed
  running --> result: the last one is done, or it was stopped
  result --> none: seen
```

- The box in the head ticks all rows of the group **as they are filtered now**, also those not loaded yet, and the bar says so: "Отмечен 31 из 31". If only some are ticked, it shows a line instead of a tick.
- A group is chosen in the list beside the rows; the address in the browser changes with it, and it is a link that can be sent. On a phone it is a Select: Enter, Space or a tap opens it, Esc closes it.
- What is ticked is always in sight: another group, filter or search takes the ticks away, and the bar says so before (`PAGE-04`).
- Rows that can't be ticked have no box, and the reason is in the row.
- `running` belongs to the server. One may leave, and finds the bar or the result on return (`PAGE-21`).

| Key or mouse | Does |
| --- | --- |
| click on the box, Space | ticks or unticks the row; it doesn't open it |
| Shift with a click | all rows from the last one ticked to this |
| click on the address | opens the building's period; the arrow back brings the same group and place, but no ticks |
| Tab | the box, the links of the row, then the next row; the bar comes after the list |

- **A screen reader says** for each box the address, and after every change how many are ticked.

## Question before closing

A dialog that names what will happen and waits for a yes.

- **Use it** before what can't be taken back: closing, paying, closing an organisation, removing somebody. **Not** for what can be undone where it was done, and never to say that something worked (`PAGE-24`).
- **It names** the thing, its figures, what follows and what stays, the unusual first (`PAGE-25`). The button says what it does, "Закрыть период", never "ОК" or "Да".

```mermaid
stateDiagram-v2
  [*] --> asking
  asking --> [*]: Отмена, Esc, a click beside it
  asking --> working: the button, once
  working --> done: the server has said yes
  working --> changed: a figure is different now
  changed --> asking: with the new figures
  working --> refused: with the reason
  refused --> [*]
  working --> unknown: no answer
  unknown --> [*]: the page has looked and says what is true
  done --> [*]
```

- In `unknown` the dialog gives way to the page, which says that it is looking, then [what is true](screens/frame/period-answered.png). If nothing has happened, the button is there again and the person decides; nothing is sent by itself (`PAGE-19`).
- While `working`, the dialog can't be closed by accident: Esc and a click beside it do nothing, and the button shows that it waits.

| Key or mouse | Does |
| --- | --- |
| when it opens | the focus is on the title, never on the button that says yes (`PAGE-26`) |
| Tab | stays inside the dialog |
| Enter | presses what has the focus, nothing else |
| Esc | as "Отмена"; the focus returns to what opened the dialog |

- **A screen reader says** the title and the text with the figures when it opens, and that it is a dialog.

## Dropping files

Takes archives of any number, from a folder too, and says what became of each.

- **Use it** on the page of the month, that of the files, and in the first steps. **Not** for a single paper that belongs to something, such as an act or a photo: there a button in its form is enough.
- **There is always a button as well.** Dragging can't be done by keyboard, and hardly on a phone.

```mermaid
stateDiagram-v2
  [*] --> chosen: dropped, or by the button
  chosen --> refused_here: empty, or above 20 MB
  chosen --> sending
  sending --> reading: the server has it
  reading --> read: taken
  reading --> waiting: something is missing
  waiting --> read: it is there now
```

- Each file has a state of its own; a bad one holds up no other (`MANY-14`). If the connection breaks while `sending`, it is sent again by itself. `waiting` says what is missing. Only in `chosen` and `sending` does the page have to stay open, and it says so (`PAGE-21`).
- The same file again is named once and changes nothing (`MONTH-06`).
- While something is dragged over it, the whole page shows that it takes files, not only a small field. Whoever may not upload sees nothing of this.
- When all are through, one answer counts them in buildings (`MANY-16`).
- **A screen reader says** how many files were taken, and once at the end what became of them; not each step of each file.
