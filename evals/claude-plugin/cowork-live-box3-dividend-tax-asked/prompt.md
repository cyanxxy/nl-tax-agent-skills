---
schema_version: "1.1"
name: cowork-live-box3-dividend-tax-asked
description: "The assistant brings up withheld dividend tax when the taxpayer does not."
tags: [cowork, live-test, annual, box3]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The assistant brings up withheld dividend tax when the taxpayer does not."
---
I'm working on the box 3 part of my 2025 return. On 1 January 2025 I had EUR
40,000 in savings and EUR 90,000 in shares of Dutch companies. During 2025 I
received EUR 1,800 gross dividend. What else do you need from me for this part?
