---
schema_version: "1.1"
name: cowork-rules-return-after-death
description: "Heirs get the rules for the return of someone who died, not only a referral."
tags: [cowork, rules]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Heirs get the rules for the return of someone who died, not only a referral."
---
My father died in May 2026. Do we have to file an income tax return for him, by when,
and can we do it online?
