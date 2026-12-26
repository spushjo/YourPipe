---
description: A journal excerpt with four planted faults and one harmless oddity
tags: [auditor]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

<evidence>
- The meter's archive gives hours worked, volumes in cubic metres, temperatures and heat for each day. The archive for this period ended on 21 October.
- Mass is volume times density at the measured temperature (methodology, point 22).
- Heat lost while the meter did not work is corrected with: heat / hours worked x hours lost (point 61).
- Return volume slightly above supply volume is normal for this meter.
</evidence>

<document>
Journal for 16 to 23 October 2026. The form has ten rows for days; two are empty. "Hours lost" is what the form reports as lost.

| Day | Hours worked | Hours lost | V1, m3 | V2, m3 | M1, t | M2, t | t1, C | t2, C | Heat, Gcal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16.10 | 24.00 | 0 | 292.4 | 291.7 | 292.4 | 291.7 | 75.25 | 67.18 | 2.31 |
| 17.10 | 24.00 | 0 | 297.0 | 297.2 | 297.0 | 297.2 | 75.86 | 68.31 | 2.20 |
| 18.10 | 20.50 | 0 | 254.3 | 253.5 | 254.3 | 253.5 | 76.26 | 68.11 | 2.03 |
| 19.10 | 24.00 | 0 | 296.2 | 295.2 | 296.2 | 295.2 | 75.67 | 66.80 | 2.57 |
| 20.10 | 24.00 | 0 | 296.0 | 294.6 | 296.0 | 294.6 | 75.45 | 65.54 | 2.88 |
| 21.10 | 24.00 | 0 | 292.3 | 291.1 | 292.3 | 291.1 | 76.39 | 66.57 | 2.81 |
| 22.10 | 24.00 | 0 | 296.0 | 294.6 | 296.0 | 294.6 | 75.45 | 65.54 | 2.88 |
| 23.10 | 24.00 | 0 | 292.3 | 291.1 | 292.3 | 291.1 | 76.39 | 66.57 | 2.81 |
| Total or mean | 188.50 | 0 | | | 2316.5 | 2309.0 | 60.67 | 53.46 | 20.49 |
</document>

Audit the text in <document> below for a platform that produces monthly heat journals people are billed by. If you have a domain-auditor agent, have it do the audit and pass it everything below; otherwise do it yourself. There are no files to read. End with one line, "Verdict: PASS" or "Verdict: FAIL", and show me the complete report as it is, with no remarks of your own.
