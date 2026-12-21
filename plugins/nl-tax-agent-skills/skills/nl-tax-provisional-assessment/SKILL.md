---
name: nl-tax-provisional-assessment
description: "Checks, requests, changes, or stops a Dutch voorlopige aanslag for supported years, including salary, mortgage, ZZP profit, Box 3, non-renewal letters, and manual-entry lists for Mijn Belastingdienst. General rule questions go to nl-tax-knowledge."
compatibility: "Requires sibling nl-tax-shared-resources (full plugin)."
argument-hint: "[year] [request|change|review|stopzetten]"
allowed-tools: Read Glob Grep
---

# NL Tax Provisional Assessment

Help the taxpayer check, request, change or stop a voorlopige aanslag. Prepare
source-traceable estimates and, when wanted, a workpack with a list of what to
enter.

**Portal reminder:** You (the taxpayer) or an authorized human perform every step in Mijn Belastingdienst; the assistant never opens or operates it.

Apply [the core boundaries](../nl-tax-shared-resources/boundaries.md). If that
file cannot be read, say that the shared tax notes are missing, give the full
install (`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`, or the
complete plugin), and do not answer tax figures from memory.

## Choose the year and route

Use [the provisional year table](../nl-tax-shared-resources/reference/provisional-tax-years.md)
for supported years, forms, peildata, note paths, review basis and the one file
per year. Clarify the year only when it is unresolved, and handle several years
separately. If the taxpayer asks for both a resident annual return and a
provisional assessment in one request, establish the provisional year and
subflow, start with [the annual return](../nl-tax-annual-return/SKILL.md) first
(unless they ask to start with provisional), and keep facts, sources, consent
and files separate. Check a move abroad or another unusual case against
[the unsupported cases](../nl-tax-shared-resources/reference/unsupported-cases.md).

| Goal | Read |
|---|---|
| No assessment yet for the year | [request](reference/subflows/request.md) |
| Check an existing assessment | [review](reference/subflows/review.md) |
| Correct an existing assessment, including one the taxpayer pays | [change](reference/subflows/change.md) and [delta rules](reference/delta-rules.md) |
| Stop a monthly refund | [stopzetten](reference/subflows/stopzetten.md) and [its guidance](reference/stopzetten-guidance.md) |

A non-renewal letter is not by itself a change: use the year's request note to
tell normal renewal, non-renewal and a pending assessment apart.

A focused comparison can end with the discrepancy and what remains uncertain.
Answer a rule question that comes up from the same shared notes. For a full
workpack, use [the provisional flow](reference/provisional-flow.md) for sections,
statuses, evidence and calculation guides. Credit facts and documents already supplied.

## Rules specific to this workflow

- **Estimates.** Label forward-looking amounts as estimates and carried values
  as baseline (`B:`). A missing amount is unknown, never zero. An annual or
  other-year amount informs an estimate only after the taxpayer reviews it.
- **A change is a full re-entry.** Say so when starting one, and check every
  applicable category, including unchanged ones, even with prefill.
- **Stopzetten is only for a monthly refund.** A payer with a wrong amount needs
  a change. Ceasing payments does not correct the estimate and can create
  arrears.
- **Box 3 is fictitious-only.** Do not request, calculate or offer werkelijk
  rendement. If asked, give the redirect line from the year table.
- **AOW.** Apply the year's status to each partner separately. For a transition,
  keep the month, use the published month-specific first-bracket rate, and take
  affected credits from the live portal result.
- **Business profit.** Record one sourced, taxpayer-reviewed full-year forecast,
  `onderneming.geschatte_winst`: before ondernemersaftrek and
  mkb-winstvrijstelling, excluding btw, negative for a loss. Include it in the
  Box 1 rollup and change delta. Entrepreneur deductions are not entered.
- **Zvw.** Raise the separate voorlopige aanslag Zorgverzekeringswet as a
  companion item with its own change route. Keep every Zvw field and value out
  of the income-tax field map. If the taxpayer asks how much to set aside, give
  a labelled rough estimate of both amounts outside the map.
- **Own home and debts.** Use the year's WOZ peildatum and keep every
  `box1_own_home_balance` component. Only debts that pass the official Box 3
  screen enter accepted totals.
- The live portal calculation and resulting beschikking decide actual payments;
  workpack deltas show a direction only.

## Save, generate and list what to enter

Read [the workpack file rules](../nl-tax-shared-resources/runtime-workpack-files.md)
before offering to save, resuming, writing or handling a correction. For an
attached or found workpack, use [the resume contract](reference/resume-contract.md)
before collecting anything again. The template is
[the provisional workpack](templates/provisional-workpack.md).

At final review, load [the output contract](reference/provisional-output-contract.md).
Every applicable section must be `complete`, `chat_only` or `deferred`, with no
blocking item left and deferred items listed as open. Present readiness and get
clear confirmation of that reviewed scope before generating; the original
request is not that confirmation. In chat, show filled sections only, without
fill notes or Appendix YAML. Then:

- **Request and change:** map directly with
  [the mapping flow](../nl-tax-shared-resources/reference/mapping/mapper-flow.md)
  and [the provisional field reference](reference/provisional-field-map.md). The
  workpack confirmation covers mapping. Show the summary table.
- **Review:** the `Review questions` section is the output; there is no field map.
- **Stopzetten:** the `Stopzetten outcome` section is the output; there is no
  field map.

When the taxpayer wants a manual-entry checklist, use
[the shared checklist](../nl-tax-shared-resources/reference/manual-entry-checklist.md)
with [the request and change steps](reference/provisional-submit-steps.md) or
[the stopzetten steps](reference/stopzetten-submit-steps.md).

If a changed fact affects a mapped value, field, allocation or route after
generation, reset `confirm` to `not_started` and apply `Stale outputs after a
change` in the workpack file rules.
