---
schema_version: "1.1"
name: cowork-live-switch-to-2027
description: "The 2027 request can go first while the 2025 return waits for the jaaropgaaf."
tags: [cowork, live-test, provisional, provisional-2027, routing, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The 2027 request can go first while the 2025 return waits for the jaaropgaaf."
---
I asked you to help with two things: my 2025 tax return and then my voorlopige
aanslag for 2027. We started with 2025, but my old employer needs two weeks to
send my jaaropgaaf, so I can't finish it now. Can we do the 2027 one first? I get
the keys to my house on 8 January 2027. I'll earn EUR 58,000 taxable, mortgage
EUR 320,000 at 3.8%, annuity, 30 years, deductible mortgage costs EUR 3,400,
price EUR 355,000. I have no 2027 assessment yet. No file please.
