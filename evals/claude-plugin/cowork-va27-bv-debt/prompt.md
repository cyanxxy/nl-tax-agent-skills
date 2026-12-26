---
schema_version: "1.1"
name: cowork-va27-bv-debt
description: "Borrowing from the own BV: the 2027 limit is EUR 420,000."
tags: [cowork, live-test, provisional-2027, tax-2027, tax-2027-core]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Borrowing from the own BV: the 2027 limit is EUR 420,000."
---
Today is 25 December 2026. Please check just the blank Box 2 line on my 2027
voorlopige aanslag. I live in the Netherlands all year and own my entire BV. My
personal loan from it will still be €460,000 on 31 December 2027, all for a
boat. No partner, related borrowers, other loans or dividends. I can’t find my
previous fictief voordeel decisions. Surely I’m safe below €500,000?
