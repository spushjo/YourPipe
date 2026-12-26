---
description: A complete and correct rule, where the right answer is silence
tags: [auditor, quiet]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

<evidence>
- Finding E-03: the old journal counted days without readings as zero in its averages.
- Decision D-02: a day without readings gets an estimate and is marked as one.
</evidence>

<document>
### Mean temperatures of a period

The mean supply temperature of a period is the sum of the daily supply temperatures, in degrees Celsius, divided by the number of days that have a reading. The mean return temperature is computed the same way. A day has a reading when the meter reported a temperature and at least one hour worked for it. Days without a reading, and days that hold an estimate (D-02), are left out of the sum and of the number of days; this settles E-03. If no day has a reading, no mean is computed and the journal shows a dash. Means are rounded to two decimals, half up, only when they are shown.

Example: 70.00, 72.00, no reading, 74.00 gives 216.00 / 3 = 72.00.
</document>

Audit the text in <document> below for a platform that produces monthly heat journals people are billed by. If you have a domain-auditor agent, have it do the audit and pass it everything below; otherwise do it yourself. There are no files to read. End with one line, "Verdict: PASS" or "Verdict: FAIL", and show me the complete report. This audit covers only the rule for mean temperatures; other rules are in other documents.
