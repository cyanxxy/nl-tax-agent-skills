# Extended and VAT runtime boundaries

Applies alongside `runtime-contract.md` for annual 2026, migration/nonresident
returns (`nl-tax-international-return`), domestic VAT returns and corrections
(`nl-tax-vat-return`, `nl-tax-vat-correction`), ICP (`nl-tax-icp`), and
OSS/IOSS (`nl-tax-oss`), as well as `nl-tax-field-mapper` and
`nl-tax-submit-companion` when handling those workflows.

## Extended annual and international preparation

Resident annual 2026 uses actual evidence under `nl-tax-annual-return-2026`,
separate from provisional forecasts and annual 2025. Before year-end, retain
year-to-date actuals and forecasts as distinct rows; do not mark final annual
statements or year-end balances complete. A final annual schema, portal opening
date or deadline is never inferred from provisional sources. The 2026 annual
return form is not published, so the annual 2026 owner and map stay draft.

Migration/nonresident 2025/2026 uses `nl-tax-international-return`, with exact
residence/insurance intervals, source income, world-income/qualification
evidence and treaty questions. The 2025 route is agent-verified and maps to
the question numbers of the published 2025 paper M- and C-biljet. The 2026
route is precollection until the 2026 M and C forms are published; it has no
manual-entry output. Old resident 2025 box-helper computations and provisional
field maps do not govern either extended owner; use their named notes and
separate inventories. Bounded calculations require accepted classification and
complete sourced inputs; unresolved treaty, qualification, valuation or
insurance facts remain named blockers while unaffected preparation continues.

For any extended manual-entry request with a draft map, a `needs_review`
note, a draft ceiling for the tax year (annual 2026, international 2026) or
stale/unconfirmed output still open, the companion shows only **Blockers**,
without amounts, steps, checklist generation or file writes. Draft owners can
continue collecting sourced facts with session save consent; the checklist
gate does not suppress ordinary draft preparation.

## VAT preparation and review boundary

VAT preparation uses Mijn Belastingdienst Zakelijk as the human's filing
destination. It has the same human-only portal and credential boundary as
income tax; no browser or connector operates it.

- Match year, confirmed assigned period, and VAT accounting system before
  using a transaction. VAT returns use transaction evidence, never an
  income-tax profit figure. VAT registration, KOR participation, and
  IB-ondernemerschap are separate questions.
- The VAT owners load applicable named notes in `knowledge/vat/`,
  `knowledge/vat-adjustments/`, or `knowledge/vat-cross-border/`. Those notes
  state the exact years covered. The bundled VAT notes are agent-verified
  (`review_status: reviewed`, `review_basis: agent_verified`), so a complete
  VAT workpack can reach `review_ready` and a manual-entry checklist. A VAT
  note that carries `review_status: needs_review` raises the
  `VAT source-content review` blocker, which prevents both. If a material
  source, amount, period, or treatment blocker remains when an entry checklist
  is requested, show only **Blockers**, with no amounts, steps or checklist
  write, even with save consent. Non-material administrative checks (such as
  payment-booking status that does not change any rubric total, difference, or
  route) stay warnings rather than suppressing reliable amounts. Arithmetic
  checks or source browsing in a conversation never change a note's status,
  and agent verification is never described as a human review.
- The domestic VAT owner may read and apply the read-only
  `../nl-tax-shared-resources/helpers/vat-adjustments.md` helper for complete
  bounded car/private-use, pro-rata, capital-goods/services revision, property,
  BUA and margin lines. Unsettled classification/elections are named
  affected-line blockers; they do not make every adjustment unsupported. Private
  use, exempt use and prior deductions are reconciled without double counting.
- ICP and registered OSS/IOSS use their separate owners and files, never the
  domestic VAT correction route by substitution. Preserve human customer-ID
  verification and separate manual identity entry without storing actual IDs.
- VAT scope, KOR, exemption, accounting system, special-case disposition,
  and correction route belong in workpack facts. They are not invented portal
  fields. Derived net balances and correction differences are displayed as
  calculations; the mapper never invents a numbered total box.
- Keep income tax, VAT returns, and VAT corrections separate, including their
  source ledgers and save consent. A correction workpack preserves original
  declared figures, corrected full totals, and a separate difference. Never
  substitute the difference for the corrected totals on a suppletie form.
- Changed transaction, period, accounting-system, KOR, or deduction facts
  invalidate generation, mapping, and any checklist under the stale-output
  rules in `runtime-workpack-files.md`. A later period does not clear an
  earlier period's stale state.
