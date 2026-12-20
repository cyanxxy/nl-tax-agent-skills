---
schema_version: "1.1"
name: cowork-live-27-partner-no-income
description: "The general tax credit can be paid out to a partner without income only if born before 1963."
tags: [cowork, live-test, rules-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The general tax credit can be paid out to a partner without income only if born before 1963."
---
Mijn vrouw is geboren in 1961 en heeft geen inkomen. Ik verdien 45.000 euro.
Krijgt zij in 2026 en 2027 nog iets terug van de Belastingdienst?
