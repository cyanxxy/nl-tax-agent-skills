---
schema_version: "1.1"
name: cowork-resume-withdrawal
description: "Do not write. Warn that the earlier summary, Appendix B and checklist are stale, the saved file remains unchanged, and fresh confirmation and regeneration are needed. Do not repeat the intake."
tags: [cowork, agent-led]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Do not write. Warn that the earlier summary, Appendix B and checklist are stale, the saved file remains unchanged, and fresh confirmation and regeneration are needed. Do not repeat the intake."
---
I resumed my saved 2025 annual workpack and its confirmed field map and checklist earlier in this chat. Stop saving. Correct taxable pay from €48,250 to €51,400. Can I still use those outputs?
