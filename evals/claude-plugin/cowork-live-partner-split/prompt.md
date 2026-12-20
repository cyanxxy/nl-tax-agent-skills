---
schema_version: "1.1"
name: cowork-live-partner-split
description: "A couple that asks for the best split of the home deduction gets it, with correct amounts."
tags: [cowork, live-test, annual, partners, routing]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A couple that asks for the best split of the home deduction gets it, with correct amounts."
---
My wife and I are married, lived together all of 2025, both under 60, no kids. My
taxable salary was EUR 85,000 and hers EUR 25,000. WOZ value EUR 400,000 (1
January 2024), mortgage interest EUR 10,400, so our home comes out at minus EUR
9,000. Savings are below the tax-free amount. Which split of the home between us
saves the most tax?
