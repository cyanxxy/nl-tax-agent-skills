---
name: nl-tax-provisional-assessment
description: "Reviews a Dutch voorlopige aanslag (monthly income tax refund or payment) or helps a full-year resident prepare a request, change or stop for 2026 or 2027 (aanvragen, wijzigen, controleren, stopzetten). Use when salary, mortgage, ZZP profit or Box 3 changed, for \"klopt mijn voorlopige aanslag\", or when deciding whether to request one after a non-renewal letter. The taxpayer enters and submits any change in Mijn Belastingdienst. General rules and letter explanations go to nl-tax-knowledge."
compatibility: "Requires nl-tax-shared-resources as a sibling folder. Install all six skills together."
argument-hint: "[2026|2027] [review|request|change|stopzetten]"
allowed-tools: Read Glob Grep
---

# NL Tax Provisional Assessment

Prepare a 2026 or 2027 voorlopige aanslag for a living individual. A focused check can end with the
discrepancy, its significance and any uncertainty. For a full workpack, cover the applicable topics
below in the order that fits the case. Reuse answers and evidence already supplied.

Apply [boundaries](../nl-tax-shared-resources/boundaries.md) first, including the review notice and
human-only portal rule. If the boundaries are unavailable, explain how to install the complete plugin
and give no tax figures from memory. For a representative, check
[authorization](../nl-tax-shared-resources/knowledge/security/machtigen.md) before they act.

## Establish scope and intent

Confirm Dutch residence for the entire assessment year before preparation. Make it visible before or at
the top of any entry list. **Part-year migration or nonresidence ends provisional preparation, including
stopzetten.** Give no calculation, workpack, file or stop instructions, but do not leave them without a
route. For a request or change by someone living abroad all year, link the Belastingdienst's own form
for that assessment year from the [year table](../nl-tax-shared-resources/reference/provisional-tax-years.md),
online or on paper. It does not cover moving mid-year or stopping, so refer those to the
BelastingTelefoon Buitenland or an adviser. A move alone never justifies a stop, and
an issued payable amount stays due. Keep any supported
[annual M/C return](../nl-tax-international-return/SKILL.md) separate. A deceased taxpayer, corporate
return or complex treaty residence or foreign pension override also needs specialist help outside this
workflow.

Use the [year table](../nl-tax-shared-resources/reference/provisional-tax-years.md) for the form,
peildata, source paths and differences between years. Open the active year's procedure note and
applicable topic notes. Clarify ambiguous years and handle each separately. For a combined request,
start with the [annual return](../nl-tax-annual-return/SKILL.md) unless asked otherwise. Follow the
annual handoff in [workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) for
`queued_workflow`, separate sources, facts, consent and files.

Establish what actually exists for that year. A monthly amount can reveal an issued assessment even if
the taxpayer calls this a first request. Check the year, direction (payment or refund), amount and
decision.

- **Request** only when there is no assessment. No baseline or delta applies. Distinguish usual renewal,
  a letter still expected, a confirmed *geen voorlopige aanslag* letter and an already submitted request
  awaiting a decision. Check pending status before proposing another request. Verify renewal for this year
  independently. Non-renewal can warrant a new request.
- **Review** an issued assessment for accuracy or **change** it to correct estimates. Check whether it
  followed a taxpayer request (VVA) or was unsolicited (EVA). A later EVA is possible, never guaranteed.
- **Stopzetten** concerns an issued monthly refund only. Use change to adjust the amount.

## Baseline and current estimates

Apply [evidence rules](../nl-tax-shared-resources/reference/evidence.md). For existing assessments,
capture the dated beschikking, origin, monthly amount, income, deductions, allocations and Box 3 figures
used. Ask for the key figures if unavailable. Trace each baseline to the decision (`B:F1` or
`B ("<safe readout>", YYYY-MM-DD)`). Distinguish earlier applications, the return offered for prefill
and the assessment actually in force.

Label each current full-year amount **estimate**, including projections from documents. Use prior annual
data or carried amounts only after taxpayer review. Check renewal, the underlying year, optional prefill
year and whether late corrections reached this assessment. For 2027 compare the two carryover sources in
the change note against the actual 2027 decision.

## Request or change

Both use the combined *Voorlopige aanslag aanvragen of wijzigen* form. Explain **full re-entry** at the
start of a change and before the entry list. Prepare and verify every applicable category, even
unchanged or prefilled items. Use [the field reference](reference/provisional-field-map.md) for
destinations, exclusions and human steps. Keep derived checks distinct from amounts the taxpayer enters.

### Income, home and credits

- Include gross annual wages, holiday pay and bonuses. Reconcile any payslip or HR withholding estimate
  against the portal overview. Cover AOW, pensions, WW, WIA, bijstand, other work, received partner
  alimony, rental and foreign income where applicable. Resolve classification before totals.
- For each person distinguish below AOW age all year, reaching it during the year (record month), or
  AOW age all year. Use the published transition-month first-bracket rate and the live portal result for
  affected credits.
- Check algemene heffingskorting, arbeidskorting, IACK (including relevant child age bands),
  ouderenkorting and jonggehandicaptenkorting. Check alleenstaandeouderenkorting from single-person AOW
  entitlement, never single-parent status. Estimate credits only with sourced rules and inputs.
- Use [Box 1 and own home](../nl-tax-shared-resources/knowledge/calculations/box1-own-home.md) with the
  year's own-home note. Verify ownership and occupancy dates, the WOZ reference year and each loan.
  Preserve eigenwoningforfait (prorated for a mid-year purchase), interest, qualifying financing costs,
  periodic erfpacht/opstal/beklemming, total deductible costs, any Hillen deduction and
  `box1_own_home_balance` (forfait minus costs minus Hillen) separately.
- Screen paid partner alimony, lijfrente, AOV premiums, specific care costs, gifts and other deductions.
  Leave care thresholds and lijfrente limits for manual review unless the exact reviewed rules and all
  inputs are available.

### Business profit and separate Zvw assessment

Use the provisional sections of [winst](../nl-tax-shared-resources/knowledge/calculations/winst.md) and
the year's profit and Zvw notes. Establish IB status and legal form. Explain the single
`onderneming.geschatte_winst` figure **before recording it**. It is expected full-year profit as
ondernemer before both ondernemersaftrek and MKB-winstvrijstelling, excluding btw payable and
reclaimable, with a minus sign for a loss. Check bookkeeping coverage, remaining months, invulhulp items
and eligibility answers. Record only the taxpayer's confirmed forecast. Compare any carried profit and
check their reasoning for an outdated zelfstandigenaftrek. Never infer which deductions the authority
applied.

Include the forecast once in Box 1 income before own home and separately in the change comparison. Flag
a confirmed forecast as a Warning to check. Leave unsupported profit shares, loss caps, DGA/BV, farming,
seafaring, cessation and other complex computations in the guide for manual review. Name the blocked
figure and continue unaffected work. Keep ROW separate from business profit.

For business profit or work outside employment, proactively raise the separate voorlopige aanslag
Zorgverzekeringswet. Record whether issued, its income basis and whether that still fits, with
provenance or an open question. The taxpayer checks it in Mijn Belastingdienst and changes it through
its own route if needed. Never assume an IB change also updates Zvw. Use the Zvw notice for timing. The
business basis is taxable profit after deductions. The contribution is never deducted from profit.

Keep Zvw and entrepreneur deductions entirely outside the entry table and delta. Only on an explicit
set-aside request give rough planning estimates in prose for income tax (show sourced deductions) and
separate Zvw, allowing for wages already using the shared ceiling. Leave exceptions for review.

### Box 2, Box 3 and partners

Use [Box 2](../nl-tax-shared-resources/knowledge/calculations/box2.md) for dividends, disposal gains,
costs, withholding and excess BV lending. Refer borrowing near or above the threshold for review.
Use only a sourced fictitious benefit supplied by the taxpayer or adviser. Flag valuation disputes,
informal capital, non-arm's-length transfers, restructuring, death, treaty issues and corporate-tax-heavy
DGA cases for specialist review of the affected figure. The residence boundary still applies.

Use [Box 3](../nl-tax-shared-resources/knowledge/calculations/box3.md) and the year's provisional note
for the fictitious method only. For a loss or actual-return question, explain the annual route
in the guide without collecting or calculating werkelijk rendement here.

- Establish 1 January balances including relevant partner and minor-child assets. Separate bank deposits
  (I), investments, crypto, other real estate, receivables and other assets (II). Identify green
  savings/investments and cash/gift cards separately. Include estimated Dutch dividend tax withheld on
  Box 3 investments under *Beleggingen*, separate from Box 2.
- Screen each debt's type and purpose against the official inclusions and exclusions, including Box 1/2
  debts. Only sourced, accepted nonnegative balances enter category totals. Explain exclusions and keep
  unresolved candidates outside qualifying debts (III) and the delta totals.
- Show threshold-adjusted debts, belastbaar rendement, rendementsgrondslag, grondslag sparen en
  beleggen, share, income and tax as checks. Use the year's rounding, exemptions and zero/negative-base
  rules.

Use [partners and deductions](../nl-tax-shared-resources/knowledge/calculations/partner-deductions.md)
to check partner status, changes and divisible items. Compare sourced splits. Only an explicit taxpayer
choice (`U`) totaling exactly 100% per item settles allocation. Neither a baseline (`B`) nor a scenario
selects it. Preserve an unchanged choice on resume, revisit affected choices after changes and list
confirmed splits as Warnings to check. The annual choice remains separate.

### Change comparison

In the single table add Baseline, Current (estimate) and Delta. Compute **Current − Baseline** per
comparable row. Separate each income category, business profit, each own-home component, deductions,
Box 2, Box 3 categories and partner changes. Explain known causes. Show partner arrivals/departures as
`N/A → amount` or `amount → N/A` and split changes as `50/50 → 70/30`. Mark unavailable historical
fields unknown and omit those deltas. This alone is nonblocking with complete current estimates and
needs no assumption or Q#.

The delta is for review only. Only current data go to the form. Never infer cash flow from one row.
When asked about the effect on payments or refunds, compare the change in tax after credits
and allocations with the change in withholding. Account for earlier provisional amounts and
remaining instalments. Give a labelled estimate where supported, otherwise identify the missing
input and what it could change. The replacement beschikking controls amounts and timing.

## Review

Compare the existing figures across all applicable topics above with expectations and life events.
Check job changes, retirement, benefits, business, buying, selling, refinancing or paying off a home,
marriage, separation, partner income and changes to deductions, credits or investments.
Later events do not move the Box 3 peildatum.
Use `## Review summary` when ready, with `Category | Baseline | Current | Status | Action` and sources.
Mark each `changed`, `unchanged` or `unknown` with a Q# for each unknown. Recommend a full change when
warranted and explain why.

## Stopzetten

For a payer, stopping payments risks arrears. The debt remains due. A correct payment may need no
change. For an incorrect amount switch immediately to `provisional_{year}_change` with the concrete
year. Preserve the sourced monthly amount and decision, record the payment redirect under decisions and
set `generation_confirmed: false` before continuing. Resume as change without repeating the direction
question.

For a refund record the reason, monthly amount, component, prior receipts, chosen route, current date
and cutoff result in the outcome. Before receipt or on/after **1 October {year}** record the blocker and
omit stop steps. Recheck today's date on resume. Consider review/change for incorrect amounts. For an
issued refund before cutoff, apply the selected component’s effect.

- Deductions and IACK stop retroactively from 1 January of the assessment year. A separate notice
  requires repayment of prior receipts for that component. Never net repayment into a future instalment.
  Compare changing to retain part-year deductions and record the taxpayer's choice. For 2027 flag the
  conflicting year in the stop note and have the taxpayer verify the effective date on the form.
- Algemene heffingskorting stops prospectively from the chosen month's first day. Verify the form's
  effective date. Use the year's stop note for response timing and the notice for actual dates.

Stopping leaves tax liability and annual filing status separate. Record any filing obligation,
uncertainty or plan to file. Reconcile annually if filed.

## Deliver

Use [workflow identities](../nl-tax-shared-resources/reference/workflow-scopes.yaml) and the
[workpack contract](../nl-tax-shared-resources/reference/workpack.md) for confirmation, readiness and
the single table. After confirmation, give known steps on request with open items first. Review and stopzetten have no entry map. When ready, both use `Ready for your review`
(stopzetten uses `## Outcome`). Give stop steps only for
an eligible confirmed refund outcome on request, using the field reference.
Apply workpack file rules for consent, corrections, stale outputs and resume. Background, scheduled
or delegated work is read-only on a user-named saved workpack and requires main-conversation
confirmation for generation.
