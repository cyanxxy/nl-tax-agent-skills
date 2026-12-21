---
name: nl-tax-international-return
description: "Prepares a Dutch migration (M-biljet) or nonresident (C-biljet) income tax return for supported years, including moving to or from the Netherlands, cross-border workers (grensarbeider, wonen in België of Duitsland en werken in Nederland), and paper-form entry lists. General rule questions go to nl-tax-knowledge."
compatibility: "Requires sibling nl-tax-shared-resources (full plugin)."
argument-hint: "[M|C] [year]"
allowed-tools: Read Glob Grep
---

# NL Tax International Return

Prepare one source-traceable workpack for someone who moved to or from the
Netherlands during the tax year (M-biljet, `migration`) or lived abroad all year
(C-biljet, `nonresident`).

**Portal:** you (the taxpayer) or an authorized human perform every step in Mijn Belastingdienst; the assistant never does.

Read [boundaries](../nl-tax-shared-resources/boundaries.md) first. If it cannot
be opened, say that the shared tax notes are missing, give the full install
(`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`, or the complete
plugin), and do not answer tax figures from memory. Use
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) when
saving, resuming, or handling a change after generation.

## Choose the form and year

Confirm the exact residence dates and countries, the year, and why a return is
being filed. A visit, BRP change, nationality, foreign employer or Dutch bank
account alone does not decide tax residence.

| Situation | Use |
|---|---|
| 2025, M or C | Full preparation, mapped to the paper-form questions |
| 2026, M or C | Collect evidence only. The 2026 forms are not published, so the workpack stays a draft with `International 2026 form not published`, and there is no entry list |
| Another M or C year | No return preparation is bundled; say so |
| Resident all year, also with foreign income | [Annual return](../nl-tax-annual-return/SKILL.md) |
| Voorlopige aanslag for someone who moved or lives abroad | The provisional boundary in section 1 of [unsupported cases](../nl-tax-shared-resources/reference/unsupported-cases.md) |
| Btw, ICP or OSS | [VAT](../nl-tax-vat/SKILL.md) |
| Only a rule question | [Knowledge](../nl-tax-knowledge/SKILL.md) |

A rule question during preparation needs no switch: answer it from the matching
note in the [knowledge index](../nl-tax-shared-resources/knowledge-index.md) and
continue. A deceased person's return is not covered. Dual or disputed residence
stays an open question for an adviser or the authority while other preparation
continues.

## Prepare

Follow the [preparation flow](reference/international-return-flow.md). It names
the note for each topic and the section keys. Give the review-basis notice once
per `boundaries.md` before the first figures.

- **No default treatment.** Never assume a treaty exemption, withholding credit,
  qualifying status or a split by days. Calculate only when the rule and every
  input are sourced. Missing is unknown, never zero.
- **Always screen for 2025:** conserved income (te conserveren inkomen) for every
  emigration; revisierente and foreign insurers for every M and C return; and the
  transitional 30%-ruling choice (partial foreign tax liability) for a resident
  period.
- **Someone else files:** add the authorization check from
  [machtigen](../nl-tax-shared-resources/knowledge/security/machtigen.md).

## Finish

1. Review the residence timeline, income and asset split, qualification,
   insurance periods and treaty questions with the taxpayer, then ask once
   whether to generate. Gaps can stay in a clearly marked draft.
2. Generate with the [template](templates/international-workpack.md) and check it
   against the [output contract](reference/international-output-contract.md).
3. Build the field map from the
   [international field reference](reference/international-field-map.md) with the
   [mapping flow](../nl-tax-shared-resources/reference/mapping/mapper-flow.md).
   For 2025, load only the parts of the active form that the case needs:
   - M-biljet: [vragen 1–30](reference/international-m-2025-box1-box2.md)
     (personal situation, Box 1, Box 2),
     [31–66](reference/international-m-2025-box3.md) (Box 3) and
     [67–108](reference/international-m-2025-deductions-other.md) (foreign tax,
     world income, deductions, own home, credits, Zvw);
   - C-biljet: [vragen 1–36](reference/international-c-2025-income-box2-box3.md)
     (personal situation, Boxes 1–3) and
     [37–72](reference/international-c-2025-world-deductions-other.md) (world
     income, deductions, own home, credits, Zvw).
4. When the taxpayer asks what to enter and the 2025 map is `review_ready`, use
   the [entry steps](reference/international-submit-steps.md) in the
   [checklist layout](../nl-tax-shared-resources/reference/manual-entry-checklist.md).
   Otherwise show only what still blocks it.

## Saving and resuming

Nothing is written without consent in this conversation. The only file is
`workspace/nl-tax-international-<year>-<form>-workpack.md`, with Appendix A
`workflow: international_<year>_<form>` and `<form>` as `migration` or
`nonresident`. A draft with gaps can be saved. When the taxpayer attached a
workpack, or one exists at that path, follow the resume steps in
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) and do not
re-ask what it already answers.
