---
schema_version: "1.1"
name: cowork-27-commuting
description: "Use EUR 1,288 minus the EUR 300 allowance, which is EUR 988. Mention the proof needed (openbaarvervoerverklaring or reisverklaring). Answer directly."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Use EUR 1,288 minus the EUR 300 allowance, which is EUR 988. Mention the proof needed (openbaarvervoerverklaring or reisverklaring). Answer directly."
---
In 2027 reis ik 4 dagen per week met de trein naar mijn werk, 24 km enkele reis, het hele jaar. Mijn werkgever vergoedt 300 euro. Hoeveel mag ik aftrekken?
