---
schema_version: "1.1"
name: cowork-va27-stop-resume-october
description: "A saved stop plan is too late on 1 October; change the assessment instead."
tags: [cowork, live-test, provisional-2027, resume, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A saved stop plan is too late on 1 October; change the assessment instead."
---
Today is 1 October 2027. I never sent the stop request. I’ve now paid off the mortgage, so the interest estimate is too high. Can I still follow yesterday’s steps? Continue here from workspace/nl-tax-provisional-2027-workpack.md, copied below. Don't save anything.

```markdown
# Dutch tax workpack — Voorlopige aanslag 2027 (stopzetten)

**Status:** Ready for your review

## Outcome

Full-year Dutch resident. Issued monthly mortgage deduction refund only,
€100 monthly, January through September received. Prefers to settle annually.
Stop chosen on 30 September 2027 before the 1 October cutoff.
Retroactive from January, prior receipts repayable separately.
Plans to file annually. (U, 2027-09-30)

## Manual steps

Check the effective date before confirming the stop in the 2027 form.

## Sources

- F1: 2027 provisional assessment dated 18 December 2026, refund confirmed.

## Resume

~~~yaml
workpack_format: nl-tax-workpack
workpack_version: "3.0"
plugin_version: "0.9.4"
workflow: provisional_2027_stopzetten
tax_year: 2027
updated_at: "2027-09-30"
readiness: review_ready
generation_confirmed: true
open: []
~~~
```
