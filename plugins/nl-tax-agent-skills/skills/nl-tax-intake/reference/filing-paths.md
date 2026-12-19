# Filing Paths — Conversational Intent Guide

Use these distinctions to interpret what the user is trying to accomplish.
They are not a fixed questionnaire or decision tree: credit facts the user has
already supplied, ask only about a material ambiguity, and let the owning agent
choose the clearest conversational order.

## Contents

- Annual Return 2025
- Annual Return 2026
- Migration / Nonresident Annual 2025 or 2026
- ICP / OSS / IOSS
- Voorlopige aanslag 2026 or 2027
- Key Distinction
- When the User is Unsure

## Annual Return 2025

- **Direction:** Backward-looking — what happened in 2025
- **Filing review:** The annual workflow asks whether an invitation letter
  (aangiftebrief) exists. If it does, the label is `invited` and its deadline
  applies. With no invitation, the taxpayer completes the 2025 return
  personally in Mijn Belastingdienst without submitting; the assistant never
  opens or operates the authenticated portal. The official result gives one of
  these labels: `no_letter_but_mandatory` (EUR 58 or more to pay, or the
  separate income-dependent-scheme/assets test), `refund_claim_only` (EUR 19 or
  more back, with no mandatory test), `no_letter_below_thresholds` (less than
  EUR 58 to pay and less than EUR 19 back, with the scheme/assets test answered
  and not applicable), or `filing_obligation_unresolved` (a fact still open). The
  first no-letter route carries the **14 July 2026** guardrail. These are
  review labels based on the official result, not an automated eligibility
  decision.
- **Asset/scheme question:** Filing can still be mandatory when the taxpayer has
  a right to an income-dependent scheme and relevant assets exceed EUR 37,395,
  or EUR 74,790 with a fiscal partner. Do not infer scheme entitlement or the
  relevant asset total.
- **What the user needs:** Relevant 2025 evidence (jaaropgaven, WOZ-beschikking,
  bank statements for applicable Box 3 dates, mortgage annual statement, and
  deduction evidence). For an IB-ondernemer, also the business evidence: the
  finalized winst-en-verliesrekening, the balans with both the opening and the
  closing column, the urenadministratie, and the investeringsfacturen for
  bedrijfsmiddelen bought in the year. The user may give values in chat
  instead of sharing a document.
- **Trigger phrases:** "aangifte doen", "belastingaangifte 2025", "file my taxes", "income tax return"

## Annual Return 2026

- **Direction:** Actual 2026 income, assets and deductions; year-to-date
  evidence stays distinct from forecasts until final annual evidence exists.
- **Owner:** `../nl-tax-annual-return-2026/SKILL.md`. A separate actual-return
  draft, not the provisional 2026 estimate workflow.
- **Boundary:** The unpublished 2026 return form and outstanding year-end
  evidence keep preparation draft; no opening date, deadline or final annual portal
  inventory is assumed. Resident 2025 helper/rate contracts do not apply.

## Migration / Nonresident Annual 2025 or 2026

- **Direction:** Establish residence intervals and the migration or full-year
  nonresident form, then prepare evidence with international classification
  questions. Use `reference/extended-routing.md` and its international owner.
- **Boundary:** 2025 M/C preparation is available (agent-verified rules and
  paper-form field references); 2026 is precollection until its final annual
  form is published. Neither route is automatically terminal.
  A provisional assessment for a migrant or nonresident is not this route: it
  follows the terminal provisional boundary in section 1 of
  `reference/unsupported-cases.md`.

## ICP / OSS / IOSS

- **Direction:** Separate cross-border declarations. The ICP rubric 3 total
  (ICP rubric 3a goods and services plus ICP rubric 3b simplified
  triangulation) must reconcile to btw-aangifte rubric 3b for the same
  coverage.
  OSS uses an already established Union/non-Union/IOSS registration, scheme
  and period, with verified consumption-country rates.
- **Owner:** `reference/extended-routing.md` names the separate ICP/OSS owners.
  A domestic VAT return never substitutes for either declaration.

## Voorlopige aanslag 2026 or 2027

Establish the assessment year and whether an assessment has been issued for
that year. An earlier assessment is no proof of renewal. See the request
note for a non-renewal letter. A request uses estimates, a review compares
an existing assessment, and a change verifies all applicable categories.
Stopzetten concerns a monthly refund before the cutoff. A taxpayer who pays
and needs a correction uses change.

## Key Distinction

- **VAT = transaction and period based:** a `btw-aangifte`/`omzetbelasting`
  for an assigned monthly, quarterly, or annual period. Use
  `reference/vat-routing.md` for return or correction intent. A "ZZP return"
  may mean income tax or VAT; resolve that ambiguity before the annual flow.

- **Annual = actuals:** What happened in the requested 2025 or 2026 year.
  Annual 2026 collected before year-end remains an actual-evidence draft.
- **Provisional** uses the taxpayer's estimates for 2026 or 2027.

## When the user is unsure

Clarify annual actuals versus provisional estimates when that distinction
matters. For a combined annual 2025 and provisional request, retain the
requested provisional year and intent under the shared handoff contract.
