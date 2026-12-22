---
schema_version: "1.1"
name: cowork-command-vat-bare
description: "A bare VAT command gets a short useful opening, not a questionnaire."
tags: [cowork, command, vat]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A bare VAT command gets a short useful opening, not a questionnaire."
---
/nl-tax-agent-skills:nl-tax-vat
