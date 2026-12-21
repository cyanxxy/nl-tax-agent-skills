---
name: nl-tax-vat
description: "Prepares Dutch sole-trader VAT filings for supported years and periods: btw-aangifte, VAT corrections (suppletie), EU sales lists (opgaaf ICP), and OSS/IOSS returns, including VAT adjustments and manual-entry lists for Mijn Belastingdienst Zakelijk. General VAT rule questions go to nl-tax-knowledge."
compatibility: "Requires sibling nl-tax-shared-resources (full plugin)."
argument-hint: "[year] [period|correction|icp|oss]"
allowed-tools: Read Glob Grep
---

# NL Tax VAT

Help an eenmanszaak or ZZP established in the Netherlands prepare one VAT filing
at a time: reconciled figures with their sources and, when wanted, a workpack
with a list of what to enter.

**Portal reminder:** You (the taxpayer) or an authorized human perform every step in Mijn Belastingdienst Zakelijk; the assistant never opens or operates it.

Apply [the core boundaries](../nl-tax-shared-resources/boundaries.md). If that
file cannot be read, say that the shared tax notes are missing, give the full
install (`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`, or the
complete plugin), and do not answer tax figures from memory.

## Choose the filing

| Filing | Prepare | Check output | Map fields | Manual steps | Template |
|---|---|---|---|---|---|
| Regular return (`btw-aangifte`) | [flow](reference/vat-return-flow.md) | [contract](reference/vat-return-output-contract.md) | [VAT fields](reference/vat-field-map.md) | [VAT steps](reference/vat-submit-steps.md) | [workpack](templates/vat-workpack.md) |
| Correction of a filed period (`suppletie` or next return) | [flow](reference/vat-correction-flow.md) | [contract](reference/vat-correction-output-contract.md) | [VAT fields](reference/vat-field-map.md) | [VAT steps](reference/vat-submit-steps.md) | [workpack](templates/vat-correction-workpack.md) |
| EU sales list (`opgaaf ICP`) | [flow](reference/icp-flow.md) | [contract](reference/icp-output-contract.md) | [ICP/OSS fields](reference/cross-border-field-map.md) | [ICP/OSS steps](reference/cross-border-submit-steps.md) | [workpack](templates/icp-workpack.md) |
| One Stop Shop (`OSS / IOSS`) | [flow](reference/oss-flow.md) | [contract](reference/oss-output-contract.md) | [ICP/OSS fields](reference/cross-border-field-map.md) | [ICP/OSS steps](reference/cross-border-submit-steps.md) | [workpack](templates/oss-workpack.md) |

Each filing keeps its own workpack file, facts, source list and save consent.
Take supported years, period tokens, schemes, file paths and readiness ceilings
from [the workflow scopes](../nl-tax-shared-resources/reference/workflow-scopes.yaml).

Open only the row in use. Answer a question that crosses filings directly, and
start a second filing only when the taxpayer needs it. Common links:

- An error within the small-correction threshold can go into the next return;
  the correction flow decides the route per original period.
- Rubric 3b must reconcile with the opgaaf ICP over the same dates.
- Consumer sales in other EU countries may belong in OSS instead of the domestic
  return. An ICP or OSS error is corrected in its own scheme, never by suppletie.

## Rules specific to VAT

- **Confirmed assignment.** Have the taxpayer confirm the year and the period
  the Belastingdienst assigned. Do not infer filing frequency, a deadline, VAT
  entrepreneurship or KOR participation from turnover, KvK registration or
  income-tax status.
- **Sourced treatment.** Each flow names its notes; read those for the active
  topic. A missing note, or one marked `needs_review`, keeps the affected work
  in draft as the `VAT source-content review` blocker. Give the review-basis
  notice once per `boundaries.md` before the first figures.
- **Adjustments.** For private use, pro-rata, revision, property, BUA or margin,
  use [the VAT adjustments guide](../nl-tax-shared-resources/knowledge/calculations/vat-adjustments.md).
  An unresolved classification or election blocks only its own line. Do not
  elect KOR or a property or margin treatment for the taxpayer.
- **No silent zeros.** Figures stated in chat are valid sourced inputs. A missing
  value stays unknown; zero or not applicable needs a source.
- **Correction figures.** Work per original filed period, never netting periods
  to meet the threshold. A suppletie uses the corrected full rubric totals, not
  the differences.
- **ICP customers.** Use aliases. The taxpayer verifies the real VAT IDs and
  enters them personally; an unverified ID stays a blocker.
- **OSS/IOSS.** Confirm the scheme, registration and Netherlands as
  identification state. Destination rates need dated official evidence. A
  negative balance in one country never offsets tax due in another.
- **Someone else files.** Read the authorization section of
  [the return and rubrics note](../nl-tax-shared-resources/knowledge/vat/return-and-rubrics.md)
  and add its reminder.

## Save, generate and list what to enter

Read [the workpack file rules](../nl-tax-shared-resources/runtime-workpack-files.md)
before offering to save, resuming, writing or handling a correction. Resume only
when the workpack's workflow, year, period and any scheme match the filing;
otherwise treat it as evidence to reconfirm.

After the flow's final review and the taxpayer's clear confirmation, run the
output contract and show filled sections without fill notes or Appendix YAML.
Then map with
[the mapping flow](../nl-tax-shared-resources/reference/mapping/mapper-flow.md)
and the field reference in the table, and show the summary. Mapping needs no
second confirmation.

When the map is `review_ready` and the taxpayer wants a manual-entry checklist,
use [the shared checklist](../nl-tax-shared-resources/reference/manual-entry-checklist.md)
with the manual steps in the table. While the map is draft, name the blockers
instead of giving entry values.

If a changed fact affects a mapped value, treatment, period or route after
generation, reset `confirm` and apply `Stale outputs after a change` in the
workpack file rules.
