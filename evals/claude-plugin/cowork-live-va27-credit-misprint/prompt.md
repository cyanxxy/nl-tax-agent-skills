---
schema_version: "1.1"
name: cowork-live-va27-credit-misprint
description: "The EUR 5,500 misprint in the arbeidskorting table is not shown to the taxpayer as a real conflict."
tags: [cowork, live-test, provisional, provisional-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The EUR 5,500 misprint in the arbeidskorting table is not shown to the taxpayer as a real conflict."
---
Hoeveel arbeidskorting krijg ik ongeveer in 2027 als ik 42.000 euro per jaar
verdien in loondienst? Ik ben 35.
