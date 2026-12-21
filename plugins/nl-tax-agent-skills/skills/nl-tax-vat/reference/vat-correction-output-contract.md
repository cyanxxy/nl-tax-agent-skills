# VAT correction output contract

Use `../templates/vat-correction-workpack.md` for one original filed period.
A whole-year suppletie by a monthly or quarterly filer is a human-review
route that this contract never prepares; `Y` is only an annual assigned period.
Preserve its saved-file section order. Collection sections not reached may
hold `Not yet reviewed.`; generated output contains no fill instructions.
Chat shows filled Markdown only, never Appendix A/B YAML. Every amount/fact
has document `F:ev_NNN`, chat `U:"quote" (date)`, accepted `A:ID`, missing
`?`, or sourced `C:formula` provenance. Index user values, assumptions and
gaps; never use a missing baseline as zero.

## Readiness, map and resume record

An incomplete, unsupported, `needs_review`-note or material route/amount/period
blocker means `draft` with `STATUS: DRAFT — N deferred section(s) — not for
filing`; identify source blockers even if N is zero. `review_ready` and
`STATUS: READY FOR YOUR CHECK AND MANUAL ENTRY` (without "not for filing")
require every applicable section complete/chat_only, every used note
`review_status: reviewed`, and no material blocker. A non-material
administrative check that cannot change any corrected amount, period, or route
(such as confirming whether an earlier payment was booked) is not a draft
blocker — keep it visible as a point to settle alongside the reliable corrected
amounts. When official pages disagree materially (more than about €50, or changing a
route or deadline) per `../../nl-tax-shared-resources/boundaries.md`, use the
note's primary figure. That discrepancy is not a draft blocker by itself; it
marks the affected field `manual_review_required` and the checklist lists it
under **Warnings**.
Banner, Appendix A and map use the same owner rollup. Agent checks
never promote draft. A draft workpack or map prevents any manual-entry
checklist. Keep the template's rules-basis line in every saved or generated
workpack.

Appendix A is one fenced YAML `nl-tax-workpack` record version `2.0` with
exactly the template keys, workflow `vat_correction_<year>_<period>`, explicit
`tax_year: 2025|2026`, and `period: Q1..Q4|M01..M12|Y` matching the original
period's profile and filename. `queued_workflow: null`. Sections are exactly
`vat_scope`, `vat_original`, `vat_reconciliation`, `vat_correction_route`,
and `confirm`. Facts belong in the body. `save_consent` defaults to
`not_given`; the written record uses `given` only after session consent.

Field map summary and Appendix B change only through a mapping run, which also
adds its gap rows and their section Q-IDs. Appendix B is `not yet mapped` or its one current-schema
YAML map with `workflow: vat_correction`, original year and period. Fill
Manual-entry checklist only after a permitted explicit request; otherwise it
reads `not requested`. After a changed fact, add only the shared STALE line to
existing map/checklist sections until they are rebuilt.

## Agent self-check

Check before presenting generation or writing. Fix structural errors and
report only taxpayer-relevant unresolved items:

For collection saves, check structure/provenance for established facts and
preserve uncollected original/corrected figures as open gaps or `Not yet
reviewed.` Full-figure, reconciliation and route checks gate review readiness.
Contextual final confirmation gates generated presentation; it does not
delay a consented partial draft save. Confirm the filename's original year and assigned period before
first writing; never invent facts to pass a check.

- Year/original period/assigned dates and actual submitted status are
  confirmed; every template section and record key is present in order.
- All ev-, A-, Q- and profile references resolve. Open questions matches
  section `open` lists; Sources used equals consulted `sources_loaded` with
  year/applicability and review status checked.
- Every VAT note used has `review_status: reviewed` in its header before
  `review_ready` (the bundled notes are agent-verified); `needs_review` or
  missing notes remain draft blockers, even after fetching URLs or testing
  arithmetic in the conversation.
- Original declarations are sourced and unchanged; corrected **full**
  applicable rubric totals include unchanged rubrics. Prior corrections have
  a confirmed baseline. Credit notes, output VAT, assessed foreign VAT and
  eligible input VAT are counted once under confirmed period/treatment.
- Original net balance, corrected net balance and signed VAT delta are
  separately sourced/derived, with raw vs official rounded figures clear.
  Control-account differences remain open rather than plugged.
- The sourced threshold measure applies to the original period's VAT
  correction magnitude, never turnover or a net of different periods; the
  inclusive small boundary and discovery timeline match
  `../../nl-tax-shared-resources/knowledge/vat/corrections.md`.
- Whether the original period's deadline had passed on the correction date
  is recorded with provenance, and the payment line matches that branch.
  Letter-route items (margin globalisation, double-declared intra-Community
  acquisition) and any rubric 3b letter are named for human handling.
- The map declares the chosen route in exactly one Appendix B notes line,
  `vat_correction_route: suppletie`, `next_return`, `letter` or
  `human_review`, matching the Correction route section. Only the
  `suppletie` route maps `vat.correction.previous_balance`.
- The small-route target period (the next return after discovery) and the
  carry-once components are distinct from corrected original full totals;
  no target return file is changed silently.
  Suppletie rows use revised full figures, never differences as totals.
  Zero-delta reporting treatment is confirmed rather than assumed.
- Bounded supported adjustments carry accepted treatment, helper formula,
  period and source IDs. Unsettled classification/elections remain blocked;
  adviser figures have year/period/rubric/sign/amount/derivation provenance.
  Separate ICP/OSS corrections never use this domestic correction threshold.
- Map and workpack readiness agree; the previous balance is a suppletie
  entry row ("Totaalbedrag eerdere btw-aangifte over dit tijdvak"), while
  the corrected balance and the delta stay internal. No stale
  map/checklist is used; changed facts reset confirmation and require rebuild.
- No identifiers, file hashes, credential/session data, copied evidence or
  invented payment reference/instructions appear. Every portal action has an
  explicit human subject. Not submission advice names human-only review,
  entry, signing and submission in Mijn Belastingdienst Zakelijk.
