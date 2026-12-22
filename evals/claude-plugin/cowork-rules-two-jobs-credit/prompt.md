---
schema_version: "1.1"
name: cowork-rules-two-jobs-credit
description: "The loonheffingskorting goes to one employer at a time."
tags: [cowork, rules]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The loonheffingskorting goes to one employer at a time."
---
Ik heb sinds dit jaar twee banen en beide werkgevers passen de loonheffingskorting
toe. Is dat een probleem?
