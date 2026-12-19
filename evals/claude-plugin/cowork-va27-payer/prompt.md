---
schema_version: "1.1"
name: cowork-va27-payer
description: "Explain that correcting a payment means changing the assessment and checking all applicable categories. Never advise simply ceasing payments or provide refund-stop steps."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Explain that correcting a payment means changing the assessment and checking all applicable categories. Never advise simply ceasing payments or provide refund-stop steps."
---
Ik moet volgens mijn voorlopige aanslag 2027 elke maand betalen. De winst is te hoog ingeschat. Kan ik de betaling stopzetten?
