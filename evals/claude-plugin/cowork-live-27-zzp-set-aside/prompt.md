---
schema_version: "1.1"
name: cowork-live-27-zzp-set-aside
description: "A sole trader who asks what to set aside gets income tax and the Zvw contribution, each labelled as an estimate."
tags: [cowork, live-test, provisional, provisional-2027, zzp]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A sole trader who asks what to set aside gets income tax and the Zvw contribution, each labelled as an estimate."
---
I'm a freelance copywriter with an eenmanszaak in Utrecht, single, no kids, born
in 1988. For 2027 I expect EUR 60,000 profit before any deductions, excluding
VAT. I easily make the 1,225 hours, I'm not a starter, I rent, and I have EUR
15,000 in savings. No other income or deductions. Roughly how much should I set
aside for 2027 in total, income tax and Zvw?
