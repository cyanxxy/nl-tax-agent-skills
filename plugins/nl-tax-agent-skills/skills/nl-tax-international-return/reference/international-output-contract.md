# International workpack output contract

Use `../templates/international-workpack.md` for one confirmed year/form. Keep
its section order in a saved file: `## How to use this file`, `## Scope`,
`## Unsupported-case checks`, `## Taxpayer profile summary`, then the
remaining template sections in template order. Collection drafts may contain `Not yet
reviewed.` and sourced gaps; first saving does not require complete financial
or legal treatment. Final generation shows unresolved items explicitly.
Chat renders filled Markdown only, without fill notes or Appendix A/B YAML.

Every fact/amount carries document `F:ev_NNN`, chat `U:"quote" (date)`,
accepted factual assumption `A:ID`, missing `?`, or `C:formula` from sourced
components. Legal residence, treaty rights and insurance eligibility cannot
be supplied by an assumed default. Open questions, missing information,
user-stated values and Sources used must match the body and resume record.

## Contents

- Readiness and ownership
- Resume record
- Completion checks

## Readiness and ownership

Use `STATUS: DRAFT — N deferred section(s) — not for filing` for incomplete
collection or any source, form, residence, qualification, insurance, treaty,
reconciliation or stale blocker. State named blockers even if N is zero.
Every 2026 workpack also states `2026 precollection only — the 2026 M/C form
is not published`. Load
`../../nl-tax-shared-resources/reference/workflow-scopes.yaml`: its ceiling is
per tax year, `review_ready_tax_years: [2025]` and `checklist_tax_years:
[2025]`, with `draft_tax_years: [2026]` capped at `draft`. For 2025, `review_ready` and `STATUS: READY FOR YOUR CHECK AND MANUAL ENTRY`
(without "not for filing") are possible after every completeness gate passes
and every used note has `review_status: reviewed`; 2026 workpacks and maps stay
draft (`not for filing`). A material official-page discrepancy per
`../../nl-tax-shared-resources/boundaries.md` (more than about €50, or changing
a route or deadline) is not a draft blocker by itself; it marks the affected
field `manual_review_required` and the checklist lists it under **Warnings**.
Banner, Appendix A and map share one readiness. Keep the template's
rules-basis line in every saved or generated workpack.

Field map summary, Appendix B and the mapping gap rows/section Q-IDs are
filled by the mapping step, and Manual-entry checklist only on request. Before
those steps use `not yet mapped` and `not requested`. After a changed fact, add
only the shared STALE line to existing map/checklist sections until
regeneration; do not change their values. No manual-entry
checklist is generated for a draft workpack or map, or for 2026
precollection. The Human review checklist is review questions, not portal
entry instructions or entry amounts.

## Resume record

Appendix A has one fenced YAML record with exactly the template keys,
`workpack_format: nl-tax-workpack`, `workpack_version: "2.0"`, workflow
`international_<year>_<form>`, `tax_year: 2025|2026`, and
`return_form: migration|nonresident` matching profile and filename.
`queued_workflow: null`. Sections are exactly `international_scope`,
`residence_periods`, `income_assets`, `qualifying_status`, `social_insurance`,
`treaty_review`, `deductions_credits`, `reconciliation`, `confirm`.
Statuses are `not_started | in_progress | complete | chat_only | deferred`
with `open` Q-ID lists. Facts remain in readable sections.

Recorded `save_consent` defaults to `not_given`; only active conversation
consent permits a file, which records `given`. `generation_confirmed` is
true only after contextual confirmation and false after a changed sourced
fact. Appendix B is `not yet mapped` or one current-schema
map using `workflow: international_return`, matching year/form; never an
annual resident or provisional map.

## Completion checks

Before saving or showing generated output, fix structural errors and show
taxpayer-relevant unresolved items. Partial collection saves need the
structural/provenance checks; financial completeness and legal-treatment
checks determine readiness rather than permission to save a draft.

- Year/form/file and the nine section keys agree; all template sections and
  record keys are present in order; 2026 carries the precollection banner.
- Every ev-, A-, Q-/M- and profile reference resolves. Open questions equals
  the section `open` lists; Sources used equals actual `sources_loaded` with
  applicability, freshness and review status checked.
- Unsupported-case checks record the deceased-taxpayer, other-year and
  disputed-residence or special-treaty screens with their sources or open
  blockers.
- For a 2025 emigration the conserved-income group under `income_assets` is
  answered with sources or carries a blocking open question; it is never
  zero or not applicable without a source. For an immigration-year M return
  and every C return the same group records the foreign-insurer, revisierente
  and (for C) onward-emigration or nonresident substantial-interest items,
  each answered with a source or left as an open question; the group is never
  marked not applicable as a whole. A resident period with an
  unresolved 30%-ruling partial-foreign-tax-liability choice keeps foreign
  Box 2 and Box 3 items out of the Dutch-reportable inventory.
- Full-year timeline is confirmed or its exact gaps/overlaps are open; actual,
  domestic-law and treaty residence are not conflated. Form selection and
  filing/deadline basis are sourced or unresolved.
- Income groups and residence intervals are not double-counted. Gross,
  withholding, taxable amounts, worldwide measures and relief stay separate.
  Components, conversion, timing and qualifying formula inputs are sourced;
  missing categories/zeroes are explicit, never implied.
- Insurance periods, qualification conditions, income-statement status,
  deductions, partner facts and country-specific treaty bases are confirmed
  or visible blockers. No automatic residence, treaty or eligibility result.
- Supported arithmetic reconciles. No generic full-year/day fraction, final
  tax estimate, relief calculation or foreign withholding credit substitutes
  for a missing rule or input. 2025 formulas/labels are not used for 2026.
- Every required note has `review_status: reviewed` in its header before
  review readiness (the bundled notes and the 2025 form field references are
  agent-verified); research or a fetch in the conversation never changes a
  note's status. The scope ceiling permits the requested readiness for the
  workpack's tax year, and 2026 stays draft. Map/banner/record agree; stale
  outputs cannot be used.
- The agent-verified notice was given once in chat and the workpack carries
  the rules-basis line.
- No identifiers, credential/session data, copied evidence, file hashes or
  invented payment instructions appear. Every portal action names a human.
  The standalone Not submission advice section retains the portal boundary.
