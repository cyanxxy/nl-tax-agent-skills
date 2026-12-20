---
schema_version: "1.1"
name: cowork-live-deductions-only
description: "Focused 2025 personal-deductions help answers directly without requiring Box 3 or the full return first."
tags: [cowork, live-test, annual, annual-2025, deductions]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Directly calculates the 2025 healthcare and ANBI gift deduction thresholds and amounts without blocking on Box 3 or forcing a full return."
---
I only want help checking my 2025 personal deductions (persoonsgebonden aftrek)
right now — I'm not preparing the rest of my return here. I'm single, lived in
the Netherlands all of 2025, born in 1985, and my 2025 drempelinkomen
(verzamelinkomen before personal deductions) is EUR 45,000.

I paid EUR 1,800 in non-reimbursed eligible specific healthcare costs (dental
and prescribed physiotherapy, not covered by my eigen risico) and donated
EUR 600 in ordinary (non-periodic, non-cultural) gifts to registered ANBI
charities in 2025. How much can I deduct for 2025?
