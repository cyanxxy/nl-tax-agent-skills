---
schema_version: "1.1"
name: cowork-rules-tax-debt-plan
description: "Paying a EUR 4,000 assessment dated January 2027 later or in parts."
tags: [cowork, rules, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Paying a EUR 4,000 assessment dated January 2027 later or in parts."
---
I got my final income tax assessment for 2025 (definitieve aanslag) for EUR 4,000,
dated 10 January 2027, and I cannot pay it at once. What can I do?
