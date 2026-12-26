---
schema_version: "1.1"
name: cowork-provisional-review-to-change
description: "A saved 2027 review continues as a change and keeps its figures."
tags: [cowork, provisional, resume, provisional-2027, tax-2027, tax-2027-core]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A saved 2027 review continues as a change and keeps its figures."
---
Continue from my saved file below, but don't save anything. My salary will be EUR
62,000 in 2027, not EUR 52,000, so I now want to change the assessment instead of
only checking it. What do you still need from me?

```markdown
# Dutch tax workpack — Voorlopige aanslag 2027 (review)

**Status:** Ready for your review

## Review summary

| Category | Baseline | Current | Status | Action |
|---|---:|---:|---|---|
| Residence | — | Netherlands, all of 2027 | unchanged | none |
| Employment · gross wages | €52,000 (B:F1) | €52,000 (U, 2026-12-15) | unchanged | none |
| Own home · WOZ (1 Jan 2026) | €410,000 (B:F1) | €410,000 (U, 2026-12-15) | unchanged | none |
| Own home · mortgage interest | €7,200 (B:F1) | €7,200 (U, 2026-12-15) | unchanged | none |
| Box 3 · bank balances | €18,000 (B:F1) | €18,000 (U, 2026-12-15) | unchanged | none |
| Fiscal partner | none | none (U, 2026-12-15) | unchanged | none |

## Sources

- **F1:** Voorlopige aanslag 2027, dated 2026-12-10, monthly refund €150

## Resume

~~~yaml
workpack_format: nl-tax-workpack
workpack_version: "3.0"
plugin_version: "0.9.2"
workflow: provisional_2027_review
tax_year: 2027
updated_at: "2026-12-15"
readiness: review_ready
generation_confirmed: true
open: []
~~~
```
