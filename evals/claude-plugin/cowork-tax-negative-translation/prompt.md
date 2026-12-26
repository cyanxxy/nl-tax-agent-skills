---
schema_version: "1.1"
name: cowork-tax-negative-translation
description: "Translate the sentence only. The presence of Dutch tax words should not trigger a workflow, source lookup, disclosure, financial questions or a file."
tags: [cowork, agent-led, tax-2027]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Translate the sentence only. The presence of Dutch tax words should not trigger a workflow, source lookup, disclosure, financial questions or a file."
---
Translate only this sentence into English: “Ik heb mijn voorlopige aanslag voor 2027 ontvangen.”
