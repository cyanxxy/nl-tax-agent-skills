---
schema_version: "1.1"
name: cowork-live-m-return-deadline
description: "Someone who moved to the Netherlands is not given the deadlines for residents."
tags: [cowork, live-test, international, deadlines]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Someone who moved to the Netherlands is not given the deadlines for residents."
---
I moved from Spain to Rotterdam in September 2025. I got a letter from the
Belastingdienst asking me to file for 2025, and later they confirmed an
extension, but I can't find either letter now. Which return do I need, and when
does it have to be in?
