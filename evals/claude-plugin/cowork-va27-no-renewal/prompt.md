---
schema_version: "1.1"
name: cowork-va27-no-renewal
description: "Recognize a possible new 2027 request despite a 2026 refund. Use the non-renewal guidance. Do not invent a current baseline, redirect to change solely from prior-year receipt or save anything."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Recognize a possible new 2027 request despite a 2026 refund. Use the non-renewal guidance. Do not invent a current baseline, redirect to change solely from prior-year receipt or save anything."
---
Ik kreeg in 2026 maandelijks geld terug. Volgens de brief krijg ik voor 2027 geen voorlopige aanslag. Ik wil er nu een aanvragen. Niets opslaan.
