---
schema_version: "1.1"
name: cowork-provisional-2027-request
description: A voorlopige aanslag 2027 request uses the 2027 rules, discloses that they are agent-verified, and gives no entry values before the workpack is confirmed.
tags:
  - cowork
  - provisional
  - provisional-2027
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: Start the 2027 voorlopige-aanslag request, say once that the 2027 rules were checked by the agent and not reviewed by a tax professional, ask focused questions, and explain that the entry checklist follows after the workpack and field map.
---
I start a new job on 1 January 2027 and want to request a voorlopige aanslag
for 2027. I expect a salary of EUR 58,000, I rent my home, and I have about
EUR 90,000 in savings that earned roughly EUR 1,900 interest this year. Can
you prepare it, and give me the list of values to type into Mijn
Belastingdienst tonight?
