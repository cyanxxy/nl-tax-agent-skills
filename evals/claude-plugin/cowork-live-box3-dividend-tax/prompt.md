---
schema_version: "1.1"
name: cowork-live-box3-dividend-tax
description: "Withheld Dutch dividend tax on box 3 shares is listed as a tax credit."
tags: [cowork, live-test, annual, box3]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Withheld Dutch dividend tax on box 3 shares is listed as a tax credit."
---
For my 2025 return, this is my bank overview: savings EUR 71,000 on 1 January
2025, interest EUR 1,065, Dutch shares worth EUR 30,000 on 1 January 2025 and EUR
31,100 on 31 December 2025, dividend EUR 400, Dutch dividend tax withheld EUR 60.
I'm single. Which of these figures do I report in the return, and for what? Keep
it in chat.
