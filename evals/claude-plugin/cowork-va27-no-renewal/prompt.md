---
schema_version: "1.1"
name: cowork-va27-no-renewal
description: "A non-renewal letter means a new 2027 request, not a change."
tags: [cowork, agent-led, provisional-2027, tax-2027]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A non-renewal letter means a new 2027 request, not a change."
---
Ik kreeg in 2026 maandelijks geld terug. Volgens de brief krijg ik voor 2027 geen voorlopige aanslag. Ik wil er nu een aanvragen. Niets opslaan.
