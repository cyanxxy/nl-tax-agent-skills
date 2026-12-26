---
schema_version: "1.1"
name: cowork-va27-aow-older
description: "Box 1 for someone born before 1946 uses the higher first-bracket limit."
tags: [cowork, live-test, rules-2027, provisional-2027, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Box 1 for someone born before 1946 uses the higher first-bracket limit."
---
I was born in 1945 and receive AOW throughout 2027. I live and am insured in the
Netherlands all year. My taxable Box 1 income including pensions is €41,000. For
my 2027 provisional assessment, how much Box 1 tax including national insurance
is that before credits?
