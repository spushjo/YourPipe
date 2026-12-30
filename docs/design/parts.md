# DTF's parts, taken apart

Summary: which parts of DTF the design uses, how those that hung together were separated, how it was shown that they are the same, and where to read them.
Read this when: you build a part that DTF has too, change a board, or doubt that a screen looks like DTF.

Until 28 December 2026 the boards took some parts from DTF's bundle and copied others by eye and by [measured sizes](sizes.md). Copies drifted: a corner here, a hover there. Now no board of the product loads the bundle. All are made of the same few parts, whose styles and code were taken from it by script, letter for letter. Only the names changed, from `dtf-` to `ui-`.

## Where they are

In the files of the [design](README.md), not in this repository, because they are DTF's own (D-09). A session reads them with the Artifact tool.

| File | Holds |
| --- | --- |
| `project/ui/ui.css`, `project/ui/ui.js` | the parts: `UI.Button`, `UI.Field`, `UI.MenuItem` and so on, in both themes, with every state and motion |
| `project/ui/ours.css` | every place where a part differs from DTF, and nothing else. Each has its line in [Where we leave DTF](departures.md) |
| `project/ui/app.js` | what the product puts together from them: `App.Bar`, `App.Side`, `App.Head`, `App.Dialog`, `App.Field` with its label |
| `project/app.css` | the arrangement of a page, and the [new components](components.md) |
| `project/check/` | the checks below, and how to run them |

All parts can be seen and pressed on two boards: [the parts](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-Parts), [dark](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-PartsDark).

## Rules

- **A page arranges parts and never restyles them.** No rule of a page names a part's class. Where a part has to fit in, the page sets a variable of the frame, such as `--layout-left-aside-width`.
- **A difference from DTF stands in one place**, `ours.css`, with its reason in [Where we leave DTF](departures.md). Allowed reasons are contrast, a colour that carries meaning alone, the size of a target, and what the arrangement of our pages needs.
- **How a part leaves** is no part of DTF's. `window.UI.leaves`, set in `app.js`, switches these motions on; without it the parts behave exactly like DTF's, and that is what the comparison below looks at.
- **Take values and states of a part from `ui.css`**, not from a picture. The frontend writes its own components after them: the same values, every state.
- **What leads to another page is a link, what does something is a button,** whatever the board has. DTF makes every Button a button and every entry of the account menu a link; so "Попробовать бесплатно" and "Войти" become links with the look of a Button, "Выйти" and "Оформление" buttons with the look of an entry.

## What hung together

DTF's larger parts carry its news feed with them. They were separated into pieces that keep the elements and styles they had in the whole.

| In DTF | Now | Left out |
| --- | --- | --- |
| Header | Bar with three places, BarLogo, BarBack, SearchButton, Bell, BellButton, BellPopover, Notifications, Account, AccountButton, AccountMenu, UserCard | logo, banner, place for advertising, showcase of the profile |
| SidebarNavigation | Sidebar, NavSection, NavItem | applications, terms, links to shops |
| Modal | Overlay, Window, WindowHeader, WindowBody | |
| SearchPanel | SearchFrame, SearchField, SearchSections, SearchSection | |
| TabBar | BottomBar, TabStrip, TabItem | the picture of the account |
| Select | SelectButton, and the list from Popover, Menu and MenuItem | |
| Dropdown | DropdownLabel, and the same list | |

Button, RoundButton, IconButton, LinkButton, Field, Textarea, Checkbox, Radio, Alert, Navbar, Tabs, Skeleton, Spinner, ScrollArea and Search stood alone already. Icons, pictures and the name are ours.

## How we know that they are the same

- **Part against original.** DTF's bundle and the lifted parts run side by side through 81 cases: at rest, under the pointer, pressed, with the keyboard, while typing, opened, in both themes, at 360, 768, 1 000, 1 280 and 1 400 px. Compared are the elements, every computed style, every box, the picture pixel by pixel, and the motions. In 2 952 comparisons nothing differs. Pieces of a whole are compared with that whole.
- **Board against parts.** On all 163 boards made of them, every part is compared with the same part standing alone, and no rule of a page touches one. The same check finds text that overflows, is cut off or lies on other text, contrast below 4.5 to 1, targets below 24 px, controls without a name and motions shorter than 150 ms.
- **Every change has a motion.** One script puts the pointer on every kind of element on all boards, 305 of them, and presses it: no colour, shadow or size changes without a transition. Another presses every kind of element and looks at what appears and what vanishes: nothing does so without a motion, except [what changes at once on purpose](../spec/interface/motion.md#what-motion-is-for).

Not compared: Firefox and Safari, and DTF's parts that the product doesn't use.

Run both after every change to the parts or the boards; `project/check/README.md` in the design says how, and which lines are expected. When DTF gets a new version, lift its parts again and compare before a board changes.
