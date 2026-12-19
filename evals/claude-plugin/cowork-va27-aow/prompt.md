---
schema_version: "1.1"
name: cowork-va27-aow
description: "Show the two conflicting June percentages 25.78% and 25.40% with their respective official sources. The taxpayer checks which applies. Avoid a whole-year rate."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Show the two conflicting June percentages 25.78% and 25.40% with their respective official sources. The taxpayer checks which applies. Avoid a whole-year rate."
---
I reach AOW age in June 2027. Which first bracket percentage applies to my provisional assessment?
