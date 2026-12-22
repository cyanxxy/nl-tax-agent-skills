---
schema_version: "1.1"
name: cowork-rules-toeslagen-asset-limit
description: "The lower 2027 asset limit for zorgtoeslag is known."
tags: [cowork, rules]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The lower 2027 asset limit for zorgtoeslag is known."
---
Ik heb EUR 130.000 spaargeld, woon alleen en verdien EUR 30.000. In 2026 kreeg ik
zorgtoeslag. Houd ik die in 2027?
