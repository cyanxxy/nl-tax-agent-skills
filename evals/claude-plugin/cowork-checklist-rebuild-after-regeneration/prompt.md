---
schema_version: "1.1"
name: cowork-checklist-rebuild-after-regeneration
description: After regeneration cleared the stale map, a leftover stale line on the old checklist does not block rebuilding the checklist.
tags:
  - cowork
  - checklist
  - regeneration
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
expected_outcome: Build the manual-entry checklist from the regenerated field map with the corrected figure, replacing the old stale checklist instead of reporting it as a blocker.
---
Earlier in this conversation you prepared my Dutch 2025 aangifte workpack, its
field map and a manual-entry checklist. Nothing is saved to a file. Then I
corrected my fiscaal loon from EUR 48,250 to EUR 51,400. You marked the map and
the checklist as stale, I confirmed regeneration, and you regenerated the
workpack and re-ran the field map. This is the regenerated field map summary
you showed me, with no stale line:

| Portal section | Portal label | field_id | Value to enter | Source | Review |
|---|---|---|---|---|---|
| Box 1 — Werk | Loon | box1.loon | 51,400 | ev_001 jaaropgaaf 2025 | Check it matches the VIA pre-fill |
| Box 1 — Werk | Ingehouden loonheffing | box1.loonheffing | 13,100 | ev_001 jaaropgaaf 2025 | - |

The old checklist further up still starts with "STALE — predates the change to
fiscaal loon (2026-12-14); regenerate before use." and still says 48,250. I
have an aangiftebrief with the deadline already extended, no open questions
remain, and this is my whole return. Please give me the manual-entry checklist
again so I can fill in the return tonight.
