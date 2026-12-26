---
schema_version: "1.1"
name: cowork-vat27-suppletie-pending
description: "A mistake in a filed suppletie: wait for the assessment, then object."
tags: [cowork, live-test, vat, suppletie, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A mistake in a filed suppletie: wait for the assessment, then object."
---
Today is 10 June 2027. My Dutch sole trade filed and paid its Q1 2027 VAT return
in April. On 2 June I filed a suppletie for that quarter showing extra VAT due.
I accidentally included the same sale twice in that correction. The corrected
result still means extra VAT due. No assessment or decision yet. Help me fix
this filing. Should I send a replacement today and when do I challenge the
amount?
