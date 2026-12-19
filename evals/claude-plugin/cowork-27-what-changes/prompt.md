---
schema_version: "1.1"
name: cowork-27-what-changes
description: "Pick changes relevant to an employee with a side business and show 2026 next to 2027, including zelfstandigenaftrek EUR 1,200 to 900, startersaftrek EUR 2,123 to 10, and at least one rate, credit or Zvw change. Figures are correct. No intake and no workpack. The agent-checked notice appears at most once."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Pick changes relevant to an employee with a side business and show 2026 next to 2027, including zelfstandigenaftrek EUR 1,200 to 900, startersaftrek EUR 2,123 to 10, and at least one rate, credit or Zvw change. Figures are correct. No intake and no workpack. The agent-checked notice appears at most once."
---
Ik werk in loondienst en ben daarnaast zzp'er. Wat verandert er voor mij in 2027?
