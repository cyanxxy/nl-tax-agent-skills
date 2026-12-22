---
schema_version: "1.1"
name: cowork-rules-transfer-tax-2027
description: "The 2027 transfer tax rates and starter limit are used."
tags: [cowork, rules]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The 2027 transfer tax rates and starter limit are used."
---
We are 33 and 36 and buy a home together for EUR 500,000, transfer in February 2027.
We will both live there and neither of us used the exemption before. How much
transfer tax do we pay?
