---
schema_version: "1.1"
name: cowork-27-tax-calendar
description: "Give a short date-ordered list: refunds on 15 January, 15 February, 15 March and 15 April; Q4 2026 VAT by 31 January 2027; Q1 2027 VAT by 30 April 2027. Make clear the January VAT return is about 2026. Leave out dates that do not fit this person."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Give a short date-ordered list: refunds on 15 January, 15 February, 15 March and 15 April; Q4 2026 VAT by 31 January 2027; Q1 2027 VAT by 30 April 2027. Make clear the January VAT return is about 2026. Leave out dates that do not fit this person."
---
I file quarterly VAT and get a monthly refund on my 2027 voorlopige aanslag. Which tax dates matter to me until the end of April?
