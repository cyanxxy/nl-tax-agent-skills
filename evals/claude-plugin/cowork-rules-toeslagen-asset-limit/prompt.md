---
schema_version: "1.1"
name: cowork-rules-toeslagen-asset-limit
description: "Zorgtoeslag ends for 2027 above EUR 119,122 on 1 January."
tags: [cowork, rules, tax-2027, tax-2027-core]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Zorgtoeslag ends for 2027 above EUR 119,122 on 1 January."
---
Ik heb op 1 januari 2027 EUR 130.000 spaargeld, woon alleen en verdien EUR 30.000. In 2026 kreeg ik
zorgtoeslag. Houd ik die in 2027?
