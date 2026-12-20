---
schema_version: "1.1"
name: cowork-live-oss-below-threshold
description: "Sales to EU consumers below EUR 10,000 go in rubriek 1a, stated as the rule."
tags: [cowork, live-test, vat, oss]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Sales to EU consumers below EUR 10,000 go in rubriek 1a, stated as the rule."
---
I run a small webshop from Haarlem. In Q4 2026 I sold EUR 3,000 to consumers in
Belgium and EUR 2,000 to consumers in France, ex VAT. Earlier in 2026 I sold EUR
2,500 to consumers in other EU countries, and nothing abroad in 2025. I charged
21% Dutch VAT on everything, I'm not registered for OSS and not in the KOR. In
which box of my Dutch VAT return do these sales go: 1a or 3c?
