---
schema_version: "1.1"
name: cowork-va27-payer
description: "Paying too much on a 2027 assessment means changing it, not stopping."
tags: [cowork, agent-led, provisional-2027, tax-2027, tax-2027-core]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Paying too much on a 2027 assessment means changing it, not stopping."
---
Ik moet volgens mijn voorlopige aanslag 2027 elke maand betalen. De winst is te hoog ingeschat. Kan ik de betaling stopzetten?
