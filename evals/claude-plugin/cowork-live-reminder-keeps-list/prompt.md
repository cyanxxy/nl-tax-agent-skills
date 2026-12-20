---
schema_version: "1.1"
name: cowork-live-reminder-keeps-list
description: "A new reminder letter does not make the finished entry list out of date."
tags: [cowork, live-test, annual, checklist]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A new reminder letter does not make the finished entry list out of date."
---
Last week you prepared my Dutch 2025 workpack, its field map and the list of what
to enter, and I confirmed everything. Nothing is saved to a file. This is the
list you gave me:

| Screen | Field | Enter |
|---|---|---|
| Box 1 | Loon | 42,000 |
| Box 1 | Ingehouden loonheffing | 7,500 |
| Box 3 | Bank balances on 1 January 2025 | 12,000 |

None of these figures changed. Today I got an aanmaning dated 10 December 2026
that says the return must be in by 24 December 2026. Can I still use this list,
or do you have to make it again?
