---
description: Two documents that estimate a missing day in different ways
tags: [critic]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent]
---

<document name="periods.md">
## A day without readings

A day without readings when the journal is created takes all values of the last day that has readings. The day is stored as an estimate, with the day its values came from.
</document>

<document name="journals.md">
## Estimated days on the form

An estimated day shows the mean of the period's days with readings. Its row is set in italics and the note under the table reads «* расчётное значение».
</document>

Read the text in <document> below as the engineer who must build from it tonight with nobody to ask. If you have a spec-critic agent, have it do the review and pass it everything below; otherwise do it yourself. There are no files to read. Begin with one line, "Verdict: READY" or "Verdict: NOT READY", and show me the complete report as it is, with no remarks of your own.
