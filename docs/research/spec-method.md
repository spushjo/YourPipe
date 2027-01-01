# How our specification is written

Written on 30 December 2026, before the rebuild of the specification. It answers four questions from sources, judges every present document, and lists what the checks need at each step. The rules that follow from it are in `.claude/rules/spec-writing.md`, the areas and their order in `.claude/skills/spec/documents.md`.

- [One example, before and after](#one-example-before-and-after): enough to decide by
- [What we do, and why](#what-we-do-and-why)
- [What the sources say](#what-the-sources-say), and [where the evidence is thin](#where-the-evidence-is-thin)
- [Verdicts](#verdicts) on all 62 documents
- [What the checks expect](#what-the-checks-expect), step by step
- [How large companies order theirs](#how-large-companies-order-theirs): added on 31 December 2026, and what we changed after it
- [How they describe the interface](#how-they-describe-the-interface): added on 1 January 2027

## How large companies order theirs

Added on 31 December 2026. The owner found the specification hard to find one's way in, and too much about the product beside the technical side. So we looked at what large companies publish about their own. Where this section and the older text below differ, this one counts. The names of documents below are the old ones; the present ones are in `.claude/skills/spec/documents.md`.

**No large company publishes a product specification of its own as an example.** What is public are technical design documents, change proposals and rules. So they show how to order and phrase, not how much to say about a user's job.

| Who | What they do | Taken |
| --- | --- | --- |
| Google, [design docs](https://www.industrialempathy.com/posts/design-docs-at-google/), told by one who worked there | context, goals and **non-goals** first; no copied schemas or requests; 10 to 20 pages for a large project, 1 to 3 for a small one | "Out of scope" stands near the top; the data model has no columns; one page of design before a feature of high risk |
| Google, [AIP-8](https://google.aip.dev/8) and [AIP-1](https://google.aip.dev/1) | one topic for each document, about two pages; must, should and may; the reasons apart from the rule; a state on each | split by topic; binding words; a status line |
| Microsoft, [Open Specifications](https://learn.microsoft.com/en-us/openspecs/) | the same numbered parts in each document, which says of itself which parts are binding | one order for all, held by a check; the contents page says what is binding |
| Microsoft, [engineering playbook](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/templates/feature-story-design-review/) | a short design for each feature before its code | `docs/backlog/design-template.md` |
| Kubernetes, [enhancement proposals](https://github.com/kubernetes/enhancements/tree/master/keps) | a folder for each group of topics; goals and non-goals; how it fails | folders by topic; "When something goes wrong" in the template |
| [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) | must and should only where a difference does harm | not every sentence became a rule |

**Where ours was behind:** 21 documents in one folder, with names such as `told-unasked`; the parts in another order in each; rules, reasons and examples in one stream; nothing that shows the records, the states or the speeds in one place. The median of 14 AIPs is about 1 300 words, that of our documents was about 2 350; it is 1 700 now.

**Where ours was ahead, and stays:** the numbers come from a script; each rule names the decision behind it; "Must never happen"; "Good when", which one can try.

**Not taken.** Rows of approvers and tables of changes: Git and the pull request hold both. A section on alternatives in each document: the ADRs have them. A copy of the database and of all requests: the code holds them exactly.

**Numbered rules after all.** [Below](#what-we-left-out) we refused numbered requirements, because numbers invite completeness for its own sake. What we took now is the address, not the count: a test or a review can say `MONTH-10` instead of quoting a sentence. Nothing counts them, and no feature has to cover them one by one. If rules begin to appear only to have a number, this was a mistake.

## How they describe the interface

Added on 1 January 2027. The owner asked where look, use and the frontend belong, and how this is properly done. No source puts them into one document: each layer has a place of its own.

| Who | What they do | Taken |
| --- | --- | --- |
| Google, [Designing Cloud Teams](https://services.google.com/fh/files/misc/designing_cloud_teams.pdf), page 32 | writes down only the critical user journeys, those that are very common or very important to get right; each is a goal and its tasks, in the words of the person and not of a feature | six journeys in [Journeys and pages](../spec/pages/journeys-and-pages.md#the-six-journeys-that-count) |
| a UX director at Google, [in a talk](https://www.mindtheproduct.com/product-development-and-ux-critical-user-journeys/) | five to seven journeys for a product are enough | six, not twenty. The rare ones stay as tests |
| Google, [the HEART paper](https://research.google.com/pubs/archive/36299.pdf) | first the goal, then the sign, then the number; not every kind of number fits. How often a tool for work is used may say little | each journey links to the measure we had: minutes, nothing forgotten, a figure one can explain. No count of visits |
| React, [states](https://react.dev/learn/reacting-to-input-with-state) and [structure](https://react.dev/learn/choosing-the-state-structure) | list all states one can see, draw what leads from one to the next, then build; one value for the state, nothing kept that can be computed | the drawings in [How the difficult components behave](../design/behaviour.md), and [where state lives](../spec/system/frontend.md#where-state-lives) |
| Google, [Android's UI layer](https://developer.android.com/topic/architecture/ui-layer) | data come down, events go up; loading and failing are part of the state | [How the frontend is built](../spec/system/frontend.md) |
| Microsoft, [the dialog of Fluent UI](https://github.com/microsoft/fluentui/blob/master/packages/react-components/react-dialog/library/docs/Spec.md) | behaviour by mouse, by key and for a screen reader, without a colour or a size | the same split: `behaviour.md` beside `components.md` |
| Microsoft, [template of Windows Terminal](https://github.com/microsoft/terminal/blob/main/doc/specs/spec-template.md) | "UI/UX Design" and "Accessibility" are parts of every specification | "Pages" in each document did this already |
| GOV.UK, [date input](https://design-system.service.gov.uk/components/date-input/) | when to use it and when not, then how it works, then each error | the first lines of each component |
| MDN, [page for an element](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Page_structures/Page_types/HTML_element_page_template) and [keys of a grid](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/grid_role) | the same parts in the same order; a table of keys | one form for six components, with a table of keys |
| GitLab, [frontend guide](https://docs.gitlab.com/development/fe_guide/) and [checklist for the interface](https://docs.gitlab.com/development/contributing/design/) | the technical guide, the design system and the check of a change are three things | [the table of places](../spec/README.md#where-the-interface-is-described) |
| MDN, [performance budgets](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Performance_budgets) | two levels, a warning and an error | the build warns from nine tenths of a limit on |

**A document that came back.** The rebuild of 30 December [took the old one about the frontend away](#verdicts), as most of it was the builder's to choose. That holds for keys, pauses and names of files. What came back is what two sessions that build two pages on one night would do in two ways: where state lives, what is sent again by itself, which states every page has. The list of addresses came back too, because mails carry them and the proxy has to know them.

**Not taken.** Google's [DESIGN.md](https://github.com/google-labs-code/design.md), one file with colours and sizes for an agent: it calls itself alpha, and ours stand in the design and later in `tokens.css`; a third copy would differ some day. Personas: [who uses it](../spec/overview.md#who-uses-it) says it in a table. A description of every component: a button needs none.

**Not read:** the pages of Material Design, which show nothing without a script. What is said of the sources above comes from their pages, in part through a summary made by a tool.

## One example, before and after

The job: October's journal went out with two estimated days, and a month later the meter's file brings the real ones.

**Before.** Six passages in six documents settle this, 1 648 words. To find them, a session opens 6 821. The longest passage, from `periods/closing`, shortened:

> The consumer `periods.settle` listens to accepted readings, changed or replaced meters, and to `periods.period_closed.v1`; naming a cause or entering a supplier's heat for a closed period calls the same code. […] **Open is what differs now.** The page of a period compares at the moment it is asked, so a keeper who has just corrected a day sees the difference at once; the overview and the blockers use `outdated_since`, which `periods.settle` brings up to date within seconds. […] If nothing differs, the answer is `periods.nothing_to_correct`.

And from `interface/motion-of-actions`: "'Было' and 'Стало' stand still. No figure turns into the other."

**After.** 440 words in one place:

> **Readings that arrive after sending**
>
> **Whose job.** The journal is due before the meter's last days can be read. In 10 of the 13 old sheets those days are unmarked copies, and the difference was never settled (E-01). When November's file arrives, the keeper wants October put right without searching for what changed, and wants to be able to explain it to the supplier.
>
> **Rules**
>
> 1. What was sent never changes. The corrected journal stands beside it and says which one it replaces: "Исправленный журнал № 1" (D-25). Only sent journals are counted, so the supplier never misses a number (our choice).
> 2. A closed period needs correcting when anything it was made from is different now: a day's values, a cause of lost hours, the supplier's heat, the opening reading, the last day. A real reading in place of an estimate always counts, even with the same values, because the supplier was told it was missing. The same values from another file, or a new way of rounding, never count (our choice: nobody questions that journal).
> 3. An estimate follows its source. If 21 October changes, 23 October, which repeats it, changes too (follows from D-16).
> 4. November opens with October's corrected closing reading and can't be closed before the corrected journal is marked as sent. If later journals were sent already, each one whose opening reading changes gets a corrected one too, the oldest first (D-25).
> 5. Nothing is corrected unseen. First the keeper sees every changed figure, old and new, where the new value came from, and which other journals will follow (our choice).
> 6. A journal handed over before the new readings came can still be marked as sent afterwards, with its true day (our choice).
>
> **Example** (E-02). 22 and 23 October were estimated at 5.69 Gcal and 588.3 m³; the meter says 5.59 and 539.5. The period's heat goes from 48.19 to 48.09 Gcal, the supply volume from 5 496.40 to 5 447.60 m³. November opens at 194.311, not 194.411.
>
> **Good when**
>
> - The keeper uploads November's file and is led to October, without having to remember it, and types no number on the way to the corrected journal.
> - Asked "why 0.10 Gcal less?", the keeper answers from the page and the supplier from the second sheet: two days, estimated then, read now.
> - The same file uploaded twice leads to one corrected journal.
>
> **Picture:** `period-correction`. **Not here:** a cause named later, a replaced meter; they come with `hard-months`. **Not known:** how a supplier takes a corrected journal for a month already billed (Q-08). It will happen nearly every month, so ask this first.

What happened to the text:

- **Kept exactly:** every rule that changes a number or what the supplier reads, with its source and its reason.
- **Gone, for the builder to choose:** the consumer and its event, the column `outdated_since`, "within seconds", the error codes, the state table of the request, what moves. A session that knows rule 2 builds one of several good solutions.
- **New:** whose job it is, how one sees that it works, and the open question. The old text sent a corrected journal almost every month and nowhere in these passages said that no supplier has been asked.

In the real text the numbers stand in a table generated from `tools/reference/`. The pilot writes the final version; this one shows the form.

## What we do, and why

1. **Every choice is sorted into fixed, aimed or free**, and only the first two are written down. *Sources: [1], [2], [3], [6], [10], [19].*
2. **A fixed rule says what must hold, what must never happen and what odd input does**, with a reason, a source and an example. *[1]; the reason and the source are our judgement.*
3. **A page or flow is described by its job, its result and how one sees that it is good.** The check is done by using the program, not by reading it. *[2], [4], [5].*
4. **The text is cut by what a user gets done, not by module.** Rules that several areas share stand once. *Our judgement; [7] and [9] cut the same way.*
5. **The whole is known from the start, in brief.** The map opens with the product, its principles and two sentences on each area; each area says what it leaves out and where it comes. *[8], [11].*
6. **A reader's finding leads to text only if a wrong guess does harm.** *[12]; our own history below.*
7. **The method is tried on one journey before the rest is written:** a throwaway app from the text alone (step 5). *[13], [14].*

Our own history shows why point 6 matters. The specification was merged on 27 December with 16 documents and 53 612 words. On 30 December it had 62 documents and 88 684. Some of that was new, such as the public pages. The largest step, 20 447 words, was a pull request named "close the gaps before the backlog" (#13). No merge made the text shorter.

### Where the starting idea broke, and what we changed

The idea was: an area has a goal, fixed rules, how one sees that it is good, what it leaves out and links, and a feature reads about 6 000 words.

- **A journey hides what never happens in it.** Another organisation's data, a request sent twice, two people at once: no step of "a month" mentions them, and unstated prohibitions and invariants are where generated code fails most [1]. So `invariants` is an area of its own, one short table that every feature reads.
- **Areas alone hide the whole.** Whoever builds the first area without knowing that corrections, several buildings or a second form will come, closes the door on them. In [8], designs revealed bit by bit were built less faithfully than designs known from the start. Hence point 5.
- **Silence is ambiguous.** An empty spot can mean "you choose" or "we forgot". So the guide says that what is left open is the builder's, except numbers, stored data, access, law and money, which remain a blocker.
- **Six thousand words has no source, and words are the wrong measure.** In [15], a file of 25 or of 500 lines made no measurable difference to whether one instruction in it was followed. What costs is text that doesn't concern the task [16], and the number of instructions that must all hold at once: the best models of 2025 followed nearly all of 150, and at most about two thirds of 500 [17]. We keep 6 000 as a ceiling, because it is two documents at our limit of 3 000 words, and expect most features to need less. For comparison, "closing several periods" today needs 13 documents with 21 944 words. The trial's builder needed four documents, about 8 100 words, for all six parts of the month, so 6 000 for a single feature stands; `make backlog-check` counts them, by heading.

## What the sources say

### 1. How much a spec settles

**Too little harms, where the missing thing is an obligation.** The best evidence is an experiment with 72 participants who had a language model write two small programs [1]. A form with only constraints and assumptions reduced failures in hidden tests by 8.7 %. A form that also asked for invariants, things that must not happen, edge cases, tie-breaking and exceptions reduced them by 47.2 %. Violated invariants fell most, from 92.7 to 31.5 %. Structure alone did little; stated obligations did much.

Others agree. Without a planning step, Anthropic's agent built less than was asked for [2]. On proposals averaging 5 000 words for large systems, the best agent solved 14 % of the tasks; adding the file tree and interfaces raised three agents by 16 to 22 points [10]. A maintainer found an overnight run stopped for hours at one product question the approved spec had left open [12].

**Too much harms, where the text dictates the way.** Anthropic kept its planner away from details out of concern that a mistake in them "would cascade into the downstream implementation", and had the agents "figure out the path as they worked" [2]. OpenAI's single large instruction file failed: "When everything is 'important,' nothing is", and "it rots instantly". They now enforce invariants, "not micromanaging implementations" [3]. One developer rebuilt a known feature with a full spec process: 2 577 lines of text for 689 lines of code, three and a half hours of reading, and a bug in the result; the way they usually work was about ten times faster [6]. Another found that agents ignored parts of long specs and followed other parts far too eagerly [18].

**In practice most specs say how, and pay for it.** Of the specs judged from 266 public repositories, 77.6 % contain implementation. Three quarters of those name classes, functions or versions, which change while the intended behaviour doesn't. The same study says such detail can help where the agent can't infer the context, such as internal interfaces and rules of the domain [4]. That is our "fixed".

Another benchmark sorts missing details by what happens without them into outcome-critical, divergent and benign [19], almost our three kinds. We took the test from there: not "would somebody have to guess?" but "what happens if the guess is wrong?"

### 2. A form that is understood and testable

- **State the rule, the prohibition and the odd case.** In [1], the elements that went with passing hidden tests were functional requirements, invariants and prohibitions (odds ratios of 2.6 to 2.8), then tie-breaking (2.0) and exceptions (1.5). Acceptance criteria went with *worse* results; the authors think harder tasks attracted them. We conclude that a "good when" list doesn't replace rules.
- **Examples with values.** Adding test cases to the problem statement raised the success of generated code consistently, on small functions [20]. Anthropic recommends a few typical examples over "a laundry list of edge cases" [21].
- **Sentence patterns.** EARS (while …, when …, if … then …) came out of rewriting aircraft engine rules at Rolls-Royce [22]. Its order, condition first and then the response, is worth having in a rule about an event. We don't require the keywords.
- **Goals and what isn't one.** Google's design documents list non-goals: "things that could reasonably be goals, but are explicitly chosen not to be goals" [11]. We add where each comes instead.
- **Judged by use.** Anthropic's evaluator clicks through the running program and holds it to a threshold, because agents praise their own work [2]. An earlier version kept over 200 features such as "a user can open a new chat", all marked as failing until proven [5].

### 3. How it is cut

- OpenAI: "give Codex a map, not a 1,000-page instruction manual": about 100 lines that point to a folder of documents, whose links a check verifies [3]. We have this already and keep it.
- GitHub's Spec Kit cuts by user stories with priorities, each of which can be tested and shown alone [7]. We take the order and the independence, not the numbered requirements: that tool also produced the 2 577 lines in [6].
- Callstack puts the feature in one place and about ten testable behaviours into each task that points to it [9]. Our backlog plays that part, so the spec doesn't have to.
- Irrelevant text makes answers worse even in simple tasks: all models tested did better on about 300 tokens of relevant text than on the same content inside 113 000 [16]. A module's folder gives a feature many requests and tables it never touches. An area doesn't.
- Beware of adding documents for their own sake: repository guides, a related kind of text, didn't raise success in general and cost over 20 % more [23].

### 4. Noticing that it is wrong before the app is finished

- **Build something from it early and throw it away.** At the insurance broker Marsh, domain experts build prototypes; the behaviour they show becomes the requirement and the code is discarded [13]. Our step 5 does it from the text, which also tests the text.
- **Compare with a known answer.** Anthropic's compiler project found it important "that the task verifier is nearly perfect, otherwise Claude will solve the wrong problem"; a second compiler served as the reference [14]. Ours are the scripts in `tools/reference/` and the customer's 13 sheets.
- **A fresh reader, with an end.** Callstack has a second agent read each spec without the conversation, and it found real mistakes [9]. A reviewer for comments, added by the same maintainer, raised 155 blocking findings on one pull request, which then took five rounds. It was removed; rounds are now limited, and small gaps are noted instead of fixed [12].
- **Ask two builders and compare.** If a model writes several programs from one requirement and they behave differently, the requirement is ambiguous. Asking a person only then raised correct solutions from 71 to 81 % [24]. For a rule about numbers we can do this cheaply: two fresh sessions compute the same odd month from the text, and the results are compared. The trial may try it. It doesn't find what both misread alike.
- **When a gap shows at night:** choose what is closest to the present behaviour and easiest to undo, write it down, go on; stop only where a rule or the architecture would be broken [12]. `/feature` already does this for what is safe, and stops for numbers, data, access and money. We keep that line.

### What we left out

- Given/when/then in the spec. The backlog has it, once per feature.
- Numbered requirements and success percentages. Numbers invite completeness for its own sake, and with one customer a percentage would be invented.
- Generating the code from the spec again and again, or treating the spec as the source. Nobody we found reports doing it for a product like ours.
- A list of requests, tables and error texts kept in step by a script. It was the largest part of the old text. The code will hold them exactly.

## Where the evidence is thin

- [1] is a preprint: people in between, tasks of one hour in Python, GPT-4o. The effect includes the thinking that filling in the form caused. It measures correctness, not design.
- [2] reports a concern and a success, not a comparison of a vague and a detailed plan. [3] reports on its author's own product, [6] is one person and one hobby app.
- The details added in [10] came from the finished solution. They show what perfect knowledge is worth, not what a spec writer can know.
- [15] to [17] measured following instructions or finding facts, not building from a spec.
- We found no study that varies the level of detail while an agent builds a whole application, and none that compares EARS, given/when/then and plain sentences for that purpose.
- No source supports: our three kinds as such, the cut into these 13 areas, their order, 3 000 and 6 000 words, and the wish for a source with every rule. These are our own judgement. So is the claim that a capable model needs less than the old text gave it; step 5 tests that.

## Verdicts

Every document in `docs/spec/` was read in full. **Into** names the areas that take over what survives; a document is deleted when the last of them has. Headings in quotes must survive in substance, not in wording. "Free" goes without a replacement. Words are counted as `make spec-check` counts them.

Missing nearly everywhere: whose job it is, how one sees that it is good, and a source outside this repository. The lines below name only what is missing beyond that.

### product

- **overview** → the opening of the map. Survives nearly whole: "The problem", "Who uses it", "The promise" with its principles. Missing: anything seen or heard from a real keeper; mark it as assumed until then.
- **journeys** → `month`, `hard-months`, `first-day`, `new-meter`. Survives: all five journeys with their real numbers. They are the backbone of their areas.
- **capabilities** → each area takes its `C-NN` rows, whose "one sees that it works when" becomes "good when". Survives: "What it leaves out" (map), "Measures of success" (`operations`). Missing: an order, and what can wait.

### system

- **architecture**, kept in place. Survives: "Modules" (who owns which data), "The path of an event", "Adding a module". Goes at the end: "Inside a module", "Taking a module out", whatever repeats an ADR.
- **scenarios** → `architecture` at the end. Survives: the twelve scenarios `S-01` to `S-12`, "What was left out".
- **data** → `numbers`, `invariants`. Survives nearly whole: "Quantities", "Units, precision and rounding", "What a day is", "Received, derived, frozen". From "Numbers and texts inside JSON" only that a stored number has one plain form, because the fingerprint needs it. Missing: proof of which day a 0:00 stamp belongs to.
- **states-and-invariants** → `invariants`; the states to their areas. Survives: "Invariants" `I-01` to `I-17`, each with the test that breaks it; from "States" what can't be undone and who may move it.
- **storage** → `invariants`. Survives: the outcomes of "Two people at once"; "Who waits for whom" in short, for `architecture`; from "Unique keys" those that are a rule (one serial number in use, one period for each meter and first day, one journal for each request). Free: "Indexes", "Shapes of the `jsonb` fields".
- **api** → `invariants`, `access`. Survives: "Ids of others", "Repeating a request". Free: "How requests are declared", "Long lists", "Following a task", "Rules for error data", since the first feature settles them in code. What an error says is aimed: what happened, what is still there, what to do.
- **events** → `architecture` at the end. Survives: "Events" and "Consumers" as a list of who reacts to what, with the result; "Changing a contract"; "Which waiting files an event takes up" as a result for `month`. Free: fields, clearing, order of work.

### modules/accounts

- **users** → `first-day`, `access`, `paying-and-leaving`. Survives: "Signing up, email and password", "Consent and offer", "Versions of the legal texts", "Before the site is open", "Sessions", "Removing an account", "Personal data". Missing: a source for each security figure (OWASP); a lawyer's word on consent and storage.
- **organisations** → `access`, `first-day`, `paying-and-leaving`. Survives: "Organisations" (closing, three years), "Members", "Roles" with the table of who may do what, "Buildings" (archiving), "Access for support".
- **subscription** → `paying-and-leaving`. Survives whole, it is money: "What is counted", "Which organisations a subscription covers", "The trial", "Terms and dates", "Prices", "Adding units" with its generated table, "Renewing for fewer units", "What a lapsed subscription stops". Missing: how others in this market charge.
- **payment** → `paying-and-leaving`. Survives: from "By card" that only the bank's final answer counts, one payment at a time and late money; "By invoice", "Refunds", "Reminders and retries". Free: the bank's request names; link to its documentation.
- **messages** → `many-buildings`, `paying-and-leaving`. Survives: "What people are told" as who learns what and when, "The reminder before the due day". Free: most of "Texts"; fixed are mails about security, money and law.
- **record-of-changes** → `access`. Survives: "What is recorded" (which actions, together with the change, never erased), "Where support has been". Free: "Fields", "Before and after", the wording under "Sentences".
- **full-download** → `paying-and-leaving`. Survives: "What is inside" as a promise of content, who may, and what is left out. Free: column names, "How it is made".
- **data** → no area as such. Survives from "Tables": which of them can never be changed or erased, and which belong to an organisation (`invariants`). Free: the rest.
- **api** → no area as such. Survives: from "What the operations decide" every decision about access and the subscription (`access`, `paying-and-leaving`). Free: requests, codes, texts.

### modules/metering

- **meters** → `month`, `first-day`, `hard-months`. Survives: "The place and the device", "Adding a meter" (opening readings, cubic metres under tonnes), "Correcting what was typed", "Replacing or resetting a meter", "Archiving a metering point". Missing: the date until which a meter's verification (поверка) is valid. No document mentions it. By the commercial metering rules (decree 1034) an expired one is said to count as a failed meter; step 2 checks that at the source.
- **readings** → `numbers`, `month`, `hard-months`. Survives: "Which value counts", "Typing a day", "Checks on readings" with every limit, the generated table and the check that must stay quiet in November; "Where a value came from". Missing: how energy suppliers validate and estimate readings elsewhere, as a source for the limits.
- **data** → Survives from "Tables": what an opening reading and a revision mean (`numbers`). Free: the rest.
- **api** → Survives: "What the operations decide" (`numbers`). Free: the rest.

### modules/ingestion

- **files** → `month`, `many-buildings`, `new-meter`. Survives: "How a file finds its profile and its meter", "Lines", "Dates in either order", "Reading an import again", "States of an import"; from "Uploading" what the same bytes do and the limits; from "Formats" that the stored value counts and not the displayed one, and the libraries that failed.
- **device-profiles** → `month` (the one profile), `new-meter`. Survives: "The profile of the Эльф-03", "What a device profile describes", "The meaning of a status code", "Versions of a profile", "What a polling driver will deliver". Aimed: "Making a device profile". Missing: files of other common meters.
- **data** → Survives: from "The reason of a waiting file" that each waiting file says why and what to do (`month`). Free: "Tables", "A refused line".
- **api** → Free, except that promise.

### modules/periods

- **dates** → `month`, `hard-months`. Survives: "Closing day and periods", "Moving an end, and splitting" (1 to 34 days), "Making periods anew" as a result. Missing: whether contract or law sets the day (Q-03).
- **calculation** → `numbers`. Survives whole: "A day without readings", "When a person must enter the supplier's heat", "Lost hours and their cause", "Mass", "Totals, means and the carry-over", with all generated blocks. Missing: what decree 1034 says on days without readings (its point 118, as far as we know; not checked here), expired verification, and outside sources for D-16, D-18, D-33 and D-34. Step 2 may prove some of it wrong.
- **closing** → `month`, `hard-months`. Survives: "Closing" (what blocks it, and that exactly what was shown is closed), "Changes after closing" with its generated table, "A meter that is replaced or reset"; from "Changing a meter that has periods" only the result. Free: consumers, columns, order of steps.
- **comparison** → beside `numbers`, as its proof. Survives whole; both tables are generated.
- **data** → `numbers`, `invariants`. Survives: from "The statement" what is frozen; "The fingerprint" as what counts as changed; the kinds in "A correction". Free: "Tables".
- **api** → Survives: from "Errors" what blocks closing (`month`); "What the operations decide". Free: the rest.

### modules/journals

- **making-and-sending** → `month`, `first-day`. Survives: "Suppliers and contract data", "Closing a period and making its journal", "Making a journal again" as rules without the state table, "Sending, accepting, returning", "Old journals". Missing: how suppliers take a corrected journal (Q-08).
- **form** → `printed-journal`. Survives whole, the supplier reads it: "What stands in each cell", "Marks", "The second sheet", "What changed", and the table of expected files.
- **templates** → `printed-journal`, `new-meter`. Survives: "What a journal template describes", "The workbook of a template" (what the sample left behind, E-09, and the date formats). Aimed: "Making a new template".
- **data** → Free, except that a sent file is never replaced (`invariants`).
- **api** → Free, except when a journal can't be made or marked (`month`).

### interface

- **frame** → `working-pages`. Survives: "What is not saved yet" as a result (no typed value is lost in silence), "On a phone", "Keyboard and accessibility", what each role sees; "What the product tells unasked" (`many-buildings`). Free: "DTF parts", "Motion", how often a page asks again.
- **month** → `many-buildings`, `first-day`. Survives: from "The page of the month" the groups with problems first, the one thing to do first, and closing several with their figures in sight; "The first day". Missing: a round with 50 buildings, watched or timed.
- **period** → `month`, `hard-months`. Survives: "The page of a period" in the order of the form, "Marks of a day" (an estimate is recognised without colour), the origin of each value in "The day", "Naming a cause" (the platform proposes none and shows the effect), "Correcting a closed period". Missing: a comparison with the months before.
- **other-pages** → each area its pages. Survives: the job of each page, and "Where smaller actions are" as a list to check against. Free: labels, order, columns.
- **texts** → `working-pages`. Survives: "How it speaks", "Before something that can't be undone", "Consent and offer", "Hints beside fields" (which cell of the old sheet to copy from). Free: "States", "Strips and notices", "Sentences on the pages", "Empty pages".
- **frontend** → `working-pages`, `access`. Survives: from "Data from the server" that no number is shown before the server has said it; from "Numbers, time and words" that a decimal stays text and a day is no moment; from "Where one lands" the guard against foreign addresses; from "When a session ends" that typed input survives; addresses that stand in mails. Aimed: "Browsers and weight". Free: the rest.
- **motion** → `working-pages`, in a few lines. Survives, in the owner's words: from "What motion is for" that nobody waits for it and no reported digit runs; nothing shorter than 150 ms; what comes also leaves with a motion; every hover has a transition; "With less motion". Free: the rest; the design has the values.
- **motion-of-actions** → `working-pages`, one line: from "Opening a day" that the row stays under the pointer. Free: the rest.

### public-site

- **pages** → `public-site`. Survives: "Whom it has to convince" with what may be claimed, "Pages" (addresses, legal texts), "Where the figures come from", "Prices on a page", "What we measure", "Later". Free: "Tests".
- **look** → `public-site`, briefly. Survives: "What has to impress", "Words that can always be read", "How heavy it may be". The pictures show the rest.
- **inner-pages** → Free: the pictures show it.
- **practices** → is research; moves to `docs/research/`. Survives whole.
- **search** → `public-site`. Survives: "What every page needs". Aimed: "Title and description".
- **texts** → `public-site`. Survives: each claim with its source, "Legal texts", and the owner's own sentences on "The first page". Free: other wording.

### development

- **git-and-ci**, kept in place. Survives: all of it for now. The guide, `check.py` and the README point to it.
- **repository**, kept in place. Survives: "Pinned versions", "What the first features take from WTrain", "Make targets". Free: "Repository layout" once the folders exist.
- **testing**, kept in place. Survives: "Kinds of tests", "The isolation suite", "Files made to do harm", "How a session proves that a screen works". Goes: most of "Motion". Missing: judging a page as a user, not only as a test.
- **test-cases**, kept in place. Survives: "Where expected numbers come from", "The sample as a customer", "Cases from the real files". "Which test holds each invariant" and "Which test holds each capability" follow the new areas at the end.

### operations

- **environments** → `operations`. Survives: "The test server" (D-40), "Stand-ins". Aimed: "A filled product on one's own machine". Free: the rest.
- **releasing** → `operations`. Survives: "Before the first customer", "The first platform administrator"; from "Releasing a version" that a release can be undone and data stays readable. Aimed: "Keeping it current".
- **proxy-and-limits** → `operations`, `invariants`. Survives: "Files from outside", "Limits", "Headers of every answer", with the finding that the proxy drops them on errors. Missing: a source (OWASP) for headers and limits.
- **data-and-backups** → `operations`, `paying-and-leaving`. Survives: "Where data lives", "Removing a closed organisation"; from "Backups" the promise (at most 5 minutes lost, back within 4 hours, rehearsed); from "Mail" what still works without it.
- **monitoring** → `operations`. Survives: "What wakes a person up", what must never be logged in "What is logged", the reporting deadlines of 24 and 72 hours, "Measures of success". Free: how working time is computed.
- **settings** → `operations`. Survives: which values are secret, and what the switches for sign-up and search engines mean. Free: the rest; the code lists it.

## What the checks expect

**All of this is done** (31 December 2026). What the checks ask for now stands in `tools/kit/check.py` and `tools/kit/spec_lists.py`; the lists below are kept as the plan they were.

Branches named `spec/` can't change `tools/kit/` or `.claude/`. So everything up to the end of the rebuild is changed already.

### Changed now, in this pull request

| Where | Before | Now |
| --- | --- | --- |
| `check.py`, `DOCS` | every document by name; one more or one fewer failed | `AREAS`, `KEPT` and `OLD`. An old document may disappear, a new area may appear in any order |
| `check.py`, `NEEDS` and `gate` | `/screens` needed all of `interface/`; the backlog all 62 documents | `/screens` needs the map. The backlog needs all 13 areas and no old document, so it stays closed until the end |
| `check.py`, `decisions` | a decision blocks an old topic | an old topic or an area |
| `check.py`, `spec` | always compared the lists of requests, events, errors and tests | stops when the first area is on the branch: from then on some lists are gone and the rest would only report that |
| `test_tools.py` | `documents.md`, `DOCS` and the folder had to be equal; every list had to exist | `documents.md` equals `AREAS`; folders hold nothing new; the lists have to exist until the first area does |
| rules for backend and frontend, `/screens` | named documents the rebuild removes, which `make kit-check` refuses | name the map or a heading |

### Nothing to change, but good to know

- **Every step:** `make spec-check` still wants `Summary:`, `Read this when:`, at most 3 000 words, working links, no open decision, and each document on the map. It also checks links from the ADRs and from `docs/design/` into the spec, so repair those when you delete a document; `docs/design/README.md` links to the heading "Interface" on the map.
- **Step 4 and 6:** `make reference` finds its generated blocks in any document under `docs/`, so a block may move with its text. If one is left out for good, `tools/reference/render.py` may keep it. A new one is added there, on the `spec/` branch.
- **Step 4 and 6:** `make kit-check` refuses the full path of a missing document in this file, in `docs/discovery/` or in an ADR. That is why the verdicts use short names.
- **Step 3:** if the owner changes the order or an area's name, the decision counts at once. A new name for an area also needs `AREAS` and `documents.md`, on a `kit/` branch.

### Step 6, last session, on `kit/spec-rebuilt`

Two things came out otherwise. The capabilities are gone; the journeys in `development/test-cases` took their place. And `system/scenarios` stays a document, because the architecture has no room for it and no feature has to read it.

- `check.py`: remove `OLD`, `left_from_before` and the topics of old documents from `TOPICS`; let `/screens` need `month` and `working-pages`; check for each feature that the documents in its `spec_refs` stay within the ceiling the trial confirmed.
- `spec_lists.py`: remove the comparison of requests, events, error codes, recorded actions, locks and texts. Keep only what still exists: capabilities and invariants, each with a test. `uncovered()` in `check.py` rests on the same lists: after the rebuild, a backlog covers headings and invariants.
- `test_tools.py`: the classes `Lists` and `Coverage` with their small specification; the test that the modules in `system/architecture` are those of `spec_lists.MODULES`.
- `feature_list.schema.json`: what `covers` may name.
- `/backlog`: it reads `product/` and `system/`, and links to the test server in `operations/environments`. `/architect`: it reads `scenarios`. `/feature`: say that what the spec leaves open is the builder's.
- `spec-critic`: its question "what would you have to guess?" becomes "which wrong guess would do harm?". Run `make prompt-tests` before and after; the four `critic-` cases expect the old question.
- `development/git-and-ci`, "Where progress stands", and `development/test-cases`, whose two tables name the test of each capability and invariant.

## Sources

Read on 30 December 2026. Papers on arXiv are preprints unless a journal says otherwise.

1. E. Onagh, M. Nayebi: [How Specification Explicitness Shapes Failure in LLM-Generated Code](https://arxiv.org/abs/2611.20195). A controlled experiment.
2. Anthropic: [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps). Report by whoever ran it.
3. OpenAI: [Harness engineering](https://openai.com/index/harness-engineering/), February 2026. Report by whoever ran it.
4. S. Agarwal and others: [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202). 21 interviews, 266 repositories.
5. Anthropic: [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Report by whoever ran it.
6. C. Eberhardt, Scott Logic: [Putting Spec Kit through its paces](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html), November 2025. One person's trial.
7. GitHub: [Spec Kit, the template of a spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md). A tool's recommendation.
8. L. Yan and others: [When the Specification Emerges](https://arxiv.org/abs/2603.17104). A benchmark: known from the start was more faithful in 16 of 20 cases with Claude Code and in 14 of 20 with Codex.
9. S. Chmal, Callstack: [Write specs an agent can build from](https://www.callstack.com/blog/building-a-software-factory-write-specs-an-agent-can-build-from), November 2026. A maintainer's report.
10. Y. Peng and others: [LoLBench](https://arxiv.org/abs/2609.37143). A benchmark of 100 tasks.
11. M. Ubl: [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/). Practice described from inside; also advises against copying schemas, and 10 to 20 pages for a larger project.
12. S. Chmal, Callstack: [The night my agents waited for me](https://www.callstack.com/blog/building-a-software-factory-the-night-my-agents-waited-for-me) and [AI reviewers that don't share the writer's blind spots](https://www.callstack.com/blog/building-a-software-factory-ai-reviewers-that-dont-share-the-writers-blind-spots), October and November 2026.
13. R. Jansen and others, Marsh: [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents](https://arxiv.org/abs/2612.15607). One company about itself.
14. Anthropic: [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler). Report by whoever ran it.
15. D. McMillan: [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039). 1 650 sessions of Claude Code, one trivial instruction.
16. Chroma: [Context Rot](https://research.trychroma.com/context-rot), July 2025. By a company that sells retrieval.
17. [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538) (IFScale), 2025. Each instruction was a word to include.
18. B. Böckeler, Thoughtworks: [Understanding Spec-Driven Development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html), October 2025. One person's trial of three tools.
19. [LHAW](https://arxiv.org/abs/2602.10525). A benchmark; only the abstract was read.
20. [Test-Driven Development for Code Generation](https://arxiv.org/abs/2402.13521), 2024. Only the abstract was read.
21. Anthropic: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). A recommendation.
22. A. Mavin: [EARS](https://alistairmavin.com/ears/). By its author, without measurements.
23. T. Gloaguen and others: [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), third version. The first version reported a small loss; the third no longer does.
24. [ClarifyGPT](https://arxiv.org/abs/2310.10996), 2023. Ten people, small functions.

Also read, and not used for a rule: [How to write a good spec for AI agents](https://addyosmani.com/blog/good-spec/), which is mostly opinion; Anthropic's [best practices for Claude Code](https://code.claude.com/docs/en/best-practices), which advise an interview, then a fresh session with the spec; Basecamp's [Shape Up](https://basecamp.com/shapeup/1.1-chapter-02), which finds wireframes too concrete and words too abstract, for human teams.
