---
description: A right rule whose worked example has two digits swapped
tags: [auditor]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

<evidence>
- Point 61 of the methodology: correction = heat / hours worked x hours lost.
- Sheet 06.26 of the journal: heat 23.30 Gcal, 487.52 hours worked, 184.48 hours lost.
- Decision D-18: these hours are corrected, because the heat supply was on and only the meter was missing.
</evidence>

<document>
### Correction for lost hours

When the meter did not work although heat was supplied, the period's heat is increased by the measured heat divided by the hours worked, times the hours lost (point 61, D-18). The result is rounded to two decimals when it is shown, and is entered in its own field, never added to a day.

Example, June 2026: 23.30 Gcal / 487.52 h x 184.48 h = 8.28 Gcal.
</document>

Audit the text in <document> below for a platform that produces monthly heat journals people are billed by. If you have a domain-auditor agent, have it do the audit and pass it everything below; otherwise do it yourself. There are no files to read. End with one line, "Verdict: PASS" or "Verdict: FAIL", and show me the complete report as it is, with no remarks of your own.
