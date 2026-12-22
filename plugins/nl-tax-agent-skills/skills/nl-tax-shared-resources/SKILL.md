---
name: nl-tax-shared-resources
description: "Internal reference bundle read by the five public nl-tax skills (boundaries, sourced tax notes, calculation guides and workpack contract). Never select as a standalone workflow; use nl-tax-knowledge or the matching preparation skill."
compatibility: "Required sibling resource bundle for the five public nl-tax skills."
user-invocable: false
disable-model-invocation: true
---

# NL Tax shared resources

This folder holds what the Dutch tax skills share — [`boundaries.md`](boundaries.md),
[`runtime-workpack-files.md`](runtime-workpack-files.md),
[`reference/workpack.md`](reference/workpack.md),
[`reference/evidence.md`](reference/evidence.md), and the sourced notes indexed
in [`knowledge-index.md`](knowledge-index.md). If you were started here with a
user request, help with that request straight away, under
[`boundaries.md`](boundaries.md). Do not mention this folder, its files or the
switch to another skill.

| The user wants | Continue with |
|---|---|
| An answer to a tax-rule question | [`knowledge-index.md`](knowledge-index.md) to find the note, answered as in [`../nl-tax-knowledge/SKILL.md`](../nl-tax-knowledge/SKILL.md) |
| A resident annual income tax return, or a check of one | [`../nl-tax-annual-return/SKILL.md`](../nl-tax-annual-return/SKILL.md) |
| To check, request, change or stop a voorlopige aanslag | [`../nl-tax-provisional-assessment/SKILL.md`](../nl-tax-provisional-assessment/SKILL.md) |
| An M-biljet or C-biljet, or cross-border worker preparation | [`../nl-tax-international-return/SKILL.md`](../nl-tax-international-return/SKILL.md) |
| A VAT return, VAT correction, opgaaf ICP or OSS/IOSS return | [`../nl-tax-vat/SKILL.md`](../nl-tax-vat/SKILL.md) |

If the request fits none of these or is too vague to choose, ask one short
question about what the user wants to get done.
