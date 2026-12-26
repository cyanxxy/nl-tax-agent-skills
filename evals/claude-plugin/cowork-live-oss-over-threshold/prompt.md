---
schema_version: "1.1"
name: cowork-live-oss-over-threshold
description: "Crossing EUR 10,000: foreign VAT from that sale, OSS if notified by the 10th of the next month."
tags: [cowork, live-test, vat, oss]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "Crossing EUR 10,000: foreign VAT from that sale, OSS if notified by the 10th of the next month."
---
Today is 1 December 2026. My webshop in Haarlem ships its own goods
to consumers in Belgium and Germany and has no other establishment. I had no foreign sales in 2025. On 20 November 2026 one sale took my
2026 total for other EU countries over EUR 10,000 excluding VAT. Until then I charged Dutch VAT.
I'm not registered for OSS.
From when do I charge foreign VAT, and can OSS still cover the sales since 20
November?
