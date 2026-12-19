---
schema_version: "1.1"
name: cowork-27-january-payment
description: "Say to pay after 11 January 2027 because an earlier payment may be sent back, and that the letter gives the final date. Mentioning up to 11 instalments is a plus. A short direct answer, no intake."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Say to pay after 11 January 2027 because an earlier payment may be sent back, and that the letter gives the final date. Mentioning up to 11 instalments is a plus. A short direct answer, no intake."
---
Ik heb een voorlopige aanslag 2027 gekregen met datum januari 2027. Ik moet betalen. Kan ik dat vandaag al doen?
