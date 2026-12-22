---
schema_version: "1.1"
name: cowork-command-annual-2026-prepare
description: "A 2026 prepare command says early what is possible now and starts on it."
tags: [cowork, command, annual, draft]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A 2026 prepare command says early what is possible now and starts on it."
---
/nl-tax-agent-skills:nl-tax-annual-return 2026 prepare
