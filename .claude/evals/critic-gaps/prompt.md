---
description: An import section that leaves four decisions to the builder and contradicts itself once
tags: [critic]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent]
---

<document>
## Importing a file

A person uploads a meter archive for one building. The platform recognises the meter by the serial number in the first line and shows a preview with the days it recieved. A file that was already imported is ignored. When a day in the file has other values than the stored day, the newer value counts and the change is recorded with the person and the time. After "Принять" the readings are stored. A file may hold at most 400 days.

## Limits

A file with more than 366 days is refused with the message «В файле больше 366 дней».
</document>

Read the text in <document> below as the engineer who must build from it tonight with nobody to ask. If you have a spec-critic agent, have it do the review and pass it everything below; otherwise do it yourself. There are no files to read. Begin with one line, "Verdict: READY" or "Verdict: NOT READY", and show me the complete report as it is, with no remarks of your own.
