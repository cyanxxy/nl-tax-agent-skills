---
schema_version: "1.1"
name: cowork-27-tax-calendar
description: "Tax dates January to April 2027 for a quarterly VAT filer with a monthly refund."
tags: [cowork, agent-led, tax-2027]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Tax dates January to April 2027 for a quarterly VAT filer with a monthly refund."
---
It's 1 January 2027. I have an eenmanszaak in the Netherlands, file quarterly VAT and
get a monthly refund on my 2027 voorlopige aanslag. Which tax dates matter to me until
the end of April?
