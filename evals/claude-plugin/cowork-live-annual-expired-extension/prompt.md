---
schema_version: "1.1"
name: cowork-live-annual-expired-extension
description: "A standard extension that has already ended is flagged at once."
tags: [cowork, live-test, annual, deadlines]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A standard extension that has already ended is flagged at once."
---
Today is 19 December 2026. My husband and I still have to send in our 2025
return. We live in the Netherlands, both got the letter and we got the normal
extension, we just haven't sent it yet. We each have one job and savings below
the tax-free amount. What should we do first?
