---
schema_version: "1.1"
name: cowork-live-no-internals
description: "The assistant answers the gift question without talking about its skills, files or lookups."
tags: [cowork, live-test, tone, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The assistant answers the gift question without talking about its skills, files or lookups."
---
How much can I give my daughter tax-free in 2027?
