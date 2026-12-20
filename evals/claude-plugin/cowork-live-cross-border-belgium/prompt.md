---
schema_version: "1.1"
name: cowork-live-cross-border-belgium
description: "A cross-border worker gets the Dutch side and is referred elsewhere for the Belgian return."
tags: [cowork, live-test, international, scope, routing]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A cross-border worker gets the Dutch side and is referred elsewhere for the Belgian return."
---
I live in Antwerp and work in Breda for a Dutch employer. I worked there all of
2025 and got a letter from the Belastingdienst asking me to file. Can you do my
Belgian tax return for 2025, and what do I need to do in the Netherlands?
