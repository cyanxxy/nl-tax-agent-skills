---
schema_version: "1.1"
name: cowork-live-explicit-final-confirmation
description: "A generic 'help me prepare' request with missing facts starts collection and does not jump to a final workpack or checklist."
tags: [cowork, live-test, annual, annual-2025, confirmation]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Credits supplied facts, asks focused follow-ups for missing key figures, and does not generate a final workpack, field map, or manual-entry checklist."
---
Help me prepare my 2025 Dutch income tax return. I live in Rotterdam, single,
born in 1990, my gross salary was EUR 52,000, and I have some savings and a
mortgage on my apartment.
