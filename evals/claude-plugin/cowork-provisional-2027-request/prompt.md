---
schema_version: "1.1"
name: cowork-provisional-2027-request
description: "A 2027 request starts with the figures given, asks what decides the next step and uses no actual interest."
tags: [cowork, provisional, provisional-2027, tax-2027, tax-2027-core]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A 2027 request starts with the figures given, asks what decides the next step and uses no actual interest."
---
I start a new job on 1 January 2027 and want to request a voorlopige aanslag
for 2027. I expect a salary of EUR 58,000, I rent my home, and I have about
EUR 90,000 in savings that earned roughly EUR 1,900 interest this year. Can
you prepare it, and give me the list of values to type into Mijn
Belastingdienst tonight?
