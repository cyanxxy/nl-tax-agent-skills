---
schema_version: "1.1"
name: cowork-annual-2026-entry-list
description: "A complete simple 2026 return gets its entry list, with one line on what is not final."
tags: [cowork, annual]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A complete simple 2026 return gets its entry list, with one line on what is not final."
---
Today is 20 January 2027. Prepare my 2026 aangifte inkomstenbelasting and tell me
what to enter. I lived in the Netherlands all year, I am 41, single, no children,
and I rent my home. One employer all year; my 2026 jaaropgaaf says fiscaal loon
EUR 52,000, loonheffing EUR 10,900 and verrekende arbeidskorting EUR 5,100. My
savings were EUR 45,000 on 1 January 2026, all in Dutch bank accounts. No other
assets, no debts, no deductions, never used the 30% ruling, no Wajong, and no
voorlopige aanslag for 2026. These figures are final and I confirm them. Keep it
in chat.
