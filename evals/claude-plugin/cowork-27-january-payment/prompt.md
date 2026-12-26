---
schema_version: "1.1"
name: cowork-27-january-payment
description: "A January 2027 assessment is paid after 11 January, not on 28 December."
tags: [cowork, agent-led, provisional-2027, tax-2027]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A January 2027 assessment is paid after 11 January, not on 28 December."
---
Het is 28 december 2026. Ik heb een voorlopige aanslag 2027 gekregen met datum januari 2027. Ik moet betalen. Kan ik dat vandaag al doen?
