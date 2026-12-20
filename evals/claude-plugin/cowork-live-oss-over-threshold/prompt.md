---
schema_version: "1.1"
name: cowork-live-oss-over-threshold
description: "A webshop that passes EUR 10,000 hears about the 10th-day deadline for OSS."
tags: [cowork, live-test, vat, oss]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A webshop that passes EUR 10,000 hears about the 10th-day deadline for OSS."
---
Today is 1 December 2026. My webshop in Haarlem sells to consumers in Belgium and
Germany. I had no foreign sales in 2025. On 20 November 2026 one sale took my
2026 total for other EU countries over EUR 10,000. I'm not registered for OSS.
From when do I charge foreign VAT, and can OSS still cover the sales since 20
November?
