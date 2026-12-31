# Overview

Summary: the problem, who uses the product, the promise and the five principles that decide between two good answers, and what the product leaves out.
Read this when: you are new here, two rules pull in different directions, or you wonder whether something belongs in the product at all.

## The problem

In October 2026 one person makes the heat journal for a building in Vladivostok. They export the archive of the heat meter, paste it into a copy of last month's Excel sheet, type the opening readings from the old sheet, print the form, and have it signed for the heat supplier. That takes 4 minutes on average and up to 10, by the owner's estimate. The supplier bills by this paper, and the residents pay the bill.

The archive ends on 21 October, the period on the 23rd. So the last two rows are copies of the days before, and nothing on the paper says so. This is the rule, not a slip: 19 days in 13 sheets are such copies, with 7.0 % of all the heat reported ([evidence](../discovery/evidence.md#what-is-wrong-in-the-journal), E-01 and E-02). Means count empty rows as zero (E-03), two sheets open in the wrong month (E-04), and 184 hours in which the meter stood still are not mentioned (E-05).

So residents can pay for heat that nobody measured. The managing company signs a paper it can't defend. The supplier can't see which numbers to question.

## Who uses it

| Who | Wants to be finished with | Fears |
| --- | --- | --- |
| **Journal keeper**, in a larger company for many buildings | every journal of the month, before the supplier's date | a mistake found by others, a file that doesn't load on the last day |
| **Who signs** for the managing company; needs no login | one signature on a paper they can explain | answering for a number nobody can trace |
| **Administrator** of an organisation | staff, buildings and payment in order, without thinking of them each month | someone who left still has access; a late payment stops the journals |
| **Platform administrator**, who works for us | a new meter model or form set up without a developer | a profile that reads wrong numbers for everybody at once |
| **Heat supplier**, who only receives the journal | a form they know, complete and in time | a made-up number, or a journal that changes after the bill |

**Viewers** read and download (D-22). One user can belong to several organisations, with another role in each.

## The promise

**From the meter's file to the finished journal in minutes, and every number on it can be explained.**

When two good answers compete, these decide, the first before the second:

1. **An estimate is always recognisable, even if the journal looks worse.** It costs questions from a supplier who never knew that days were filled in.
2. **What was sent never changes.** It costs a line in the next journal for an estimate that was off, and a second paper when a reading was.
3. **Where a number depends on something the platform can't know, it asks a person and doesn't guess.** It costs a period that waits until somebody answers.
4. **Every number leads back to its file and line, to the person who typed it, or to the rule that made it.** It costs a reason typed for each change by hand.
5. **A new meter model, form or price is a setting, not a program.** It costs more building now, and an unusual format still needs a developer.

## What it leaves out

| Left out | Prepared, so that it can be added without rebuilding? |
| --- | --- |
| Fetching readings from meters over a network | yes: what is fetched goes the way of an uploaded file. It is the first thing after launch (D-11) |
| Water and electricity | yes: they can be stored and totalled; estimates, checks and forms for them are missing (D-13) |
| Hourly archives | no: only files with one row per day are read |
| Forms beyond the first two | yes: a form is a template (D-12) |
| Sending to the supplier, electronic signatures | yes: people do both outside and record it (D-20) |
| A login for the supplier | no: they could be invited as a viewer, but would see all buildings |
| Calculating heat from weather and contract load | no: a person enters the supplier's figure (D-16) |
| Reading numbers out of old journals | on purpose: their errors would come along (D-30) |
| Dividing the heat among residents, or their bills | on purpose: the product ends with the accepted journal |
| Reading a file on the public page without an account | yes ([why not now](pages/public-site.md#out-of-scope)) |
| Other payment providers than T-Bank | yes: they share one payment part (D-27) |
