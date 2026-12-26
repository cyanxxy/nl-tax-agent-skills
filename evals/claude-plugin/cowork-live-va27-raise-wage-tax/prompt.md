---
schema_version: "1.1"
name: cowork-live-va27-raise-wage-tax
description: "Check salary, withholding and the expected refund after a raise."
tags: [cowork, live-test, provisional, provisional-2027, tax-2027, tax-2027-core]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Check salary, withholding and the expected refund after a raise."
---
My 2027 voorlopige aanslag shows a salary of EUR 48,000, withheld wage tax of
EUR 9,535, mortgage interest of EUR 7,000 and a WOZ value of EUR 374,000. It pays
me about EUR 210 a month. From January I earn EUR 62,000 taxable, and HR expects
to withhold about EUR 16,650 over the year. Interest and WOZ value stay the same.
One job, born in 1988, single, no children, lived in the Netherlands all along.
The mortgage interest is fully deductible. No other income, assets, deductions
or changes. What exactly do I have to change, and should I expect my monthly
refund to change much over a full year? Just tell me here, no file.
