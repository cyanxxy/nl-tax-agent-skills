# Mapping Principles — Workpack Data to Form Fields

source_ids: bd_annual_data_checklist_2025, bd_provisional_request_2026, bd_box3_2025_calc, bd_box3_2026_provisional
workflow: all
tax_year: all
status: active
last_reviewed: "2026-05-10"
review_status: reviewed

This reference defines how workpack findings are mapped to submission form fields. These principles apply to both annual and provisional field maps.

The rule data behind this policy -- prohibitions, special identifiers, and
readiness disqualifiers -- is canonical in
[`field-map-rules.yaml`](field-map-rules.yaml). The agent applies that file
directly through the checklist below.

The workflow skill that owns the workpack builds and updates the field map
with `mapper-flow.md` ("the mapper" below means that step). The map is composed and checked in the conversation, where only its
`## Field map summary` table is shown, never the YAML. While save consent is
active in this conversation, its canonical copy is the YAML block in
`## Appendix B — Field map` of that workflow's workpack, with the human-readable
`## Field map summary` table beside it. The most recently validated map is
authoritative for manual entry. Never create a separate or duplicate field-map
file, and preserve valid sourced entries unless the current workpack/reference
makes them obsolete.

---

## Contents

- Mapping cardinality
- Confidence scoring
- Source tracking
- Missing fields
- Fields the mapper omits
- Review flagging rules
- Workflow-specific rules
- Manual validation checklist

## Mapping cardinality

### One workpack finding to multiple form fields

A single piece of evidence may provide data for multiple fields. Examples:

- A **jaaropgaaf** provides `box1.loon` from the amount labelled `loon` or
  `fiscaal loon`, copied exactly, and `box1.loonheffing`. Never reconstruct
  `box1.loon` by subtracting employee-insurance premiums or other lines. A
  displayed arbeidskorting is an informational payroll check, not the wage
  basis and not a standalone mapper field unless the live portal exposes an
  exact corresponding field.
- A **hypotheek_jaaroverzicht** provides: `eigenwoning.hypotheekrente` and `eigenwoning.eigenwoningschuld`
- A **jaaroverzicht_bank** provides: `box3.banktegoeden` and (for werkelijk rendement) `box3.werkelijk_rendement_rente`

When this happens, each field entry references the same `evidence_id` (one `ev_NNN` row in `## Documents and sources`) but captures a different extracted value.

### Multiple evidence items to one form field

A single form field may require data from multiple sources. Examples:

- `box3.banktegoeden` requires balances from ALL bank accounts on the peildatum -- each from a separate `bankafschrift` or `jaaroverzicht_bank`
- `box1.loon` may combine salary from multiple employers, each with its own `jaaropgaaf`

When this happens, the field entry lists all contributing `evidence_id` values and notes how they were combined (typically summed).

---

## Confidence scoring

Every mapped field receives a confidence score from 0.0 to 1.0 as a compact
traceability signal, not as a decision engine. The agent judges the score from
the source's strength and period, mapping clarity, assumptions, and conflicts,
and explains material uncertainty in `notes`.

- A score near 1 suits a direct, current-period value with an unambiguous field
  match.
- A middle score suits a value that needs interpretation, extrapolation, or a
  supported estimate.
- A score near 0 suits weak, speculative, or materially conflicting support.

When the source row is still marked `needs review` in `## Documents and
sources`, normally keep the mapped field's score below that of a reviewed
source unless `notes` explain why that judgment is appropriate. Never use a
confidence cutoff by itself to decide readiness or manual review.

---

## Source tracking

Every field must trace back to a source. Valid source types:

### `evidence`

The value comes from a document the taxpayer shared.

- `evidence_id`: required -- references an `ev_NNN` row in the workpack's `## Documents and sources`
- The row must exist and name its document type
- The mapper does not reclassify documents -- it uses the row's type as-is

### `user_chat`

The taxpayer supplied the value directly in the conversation. This is valid
provenance, not a missing-data state.

- `quote`: required -- short verbatim text supporting the value
- `stated_at`: required -- date of the statement
- Add the field to `user_chat_values_index` for spot-checking before entry
- Do not lower confidence merely because the source is chat; distinguish an
  exact answer from a rough estimate. Flag manual review only when the answer
  is rough, ambiguous, conflicting, or otherwise needs verification.

### `estimate`

The value is an estimate provided by the taxpayer or derived from available information.

- `evidence_id`: null
- `profile_path`: optional -- the `Key` of the row in `## Taxpayer profile summary` where the estimate's context was recorded
- All provisional field values default to this source type unless backed by a baseline

### `baseline`

The value comes from an existing voorlopige aanslag or prior-year filing.

- `evidence_id`: optional -- references the beschikking's row in `## Documents and sources`
- Used primarily in the provisional change subflow
- Represents the "before" value in a delta comparison

### `calculated`

The value was computed from other field values using tax rules.

- `evidence_id`: null
- The calculation logic must be noted (e.g., "eigenwoningforfait = WOZ-waarde * 0.35%")
- The input fields used in the calculation must be listed in `source.calculated_from`

### `assumption`

The value uses a user-confirmed default that is not fully determined by sourced
facts. It requires `assumption_id` (an A-ID in the workpack's `## Assumptions`)
and remains a human-review item. Do not label
rule-derived values, such as an AOW-age screen from sourced DOB plus tax
year and a reviewed rule, as assumptions; use `calculated`.

---

## Missing fields

Fields that are needed for the return/assessment but have no available data are listed in the `missing_fields` section of the field map. Each missing field includes:

| Attribute | Description |
|---|---|
| `field_id` | The field identifier from the field reference |
| `label` | Dutch label of the missing field |
| `reason` | Why the data is not available (e.g., "no jaaropgaaf shared", "user did not provide estimate") |
| `blocking` | Boolean -- true if the return cannot be filed without this data |
| `open_question_id` | The Q-ID (`Q001` format) of the matching entry in the workpack's `## Open questions`, added during mapping when a gap is found |

### Blocking vs non-blocking

- **Blocking:** the field is required and the return/assessment will be incomplete or rejected without it. Example: `box1.loon` when the taxpayer has employment income but no jaaropgaaf.
- **Non-blocking:** the field is optional or the taxpayer's situation may not require it. Example: `aftrek.giften_anbi` when no gift receipts were shared but the taxpayer may not have made donations.

Do not use `missing_fields` to satisfy reference coverage for portal-prefilled
personal/identifier rows such as BSN, name, address, date of birth, or IBAN.
Those rows are documented in the field reference for portal awareness, but the
field map omits them because the taxpayer confirms them in the portal rather
than entering sourced values from the workpack.

---

## Fields the mapper omits

The tool never logs in, signs, or submits, and the portal pre-fills identity
rows, so the mapper NEVER creates entries (in `fields` or `missing_fields`) for:

- **Portal credentials** -- username, password, SMS verification codes, or app authentication
- **Bank login credentials** -- these are for evidence collection, not form submission
- **Passwords or tokens** of any kind
- **Session identifiers** or portal navigation state
- **Portal-prefilled personal/identifier rows** -- BSN, IBAN, name, address, and date of birth
- **Bijdrage Zvw rows in `annual_return` and `provisional_assessment` maps**
  -- the Zvw is a separate aanslag computed from the same return, with no
  entry screen and no box to type into. Keep it in the workpack narrative
  (rule `zvw_entry_row` in `field-map-rules.yaml`, which applies only to
  those two workflows). The 2025 paper M-biljet (question 108) and C-biljet
  (question 72) do print Zvw boxes; an `international_return` 2025 map maps
  them from its field table like any other question.

This is the human-only authenticated-portal boundary in
`../../boundaries.md`, regardless of host permissions. The
`FM-STRUCTURE` check flags browser,
computer-use, login/session, form-filling, clicking, signing, sending, or
submission actions if they appear in either `fields` or
`missing_fields`, because the mapper is preparation-only.

### Prefilled personal/identifier fields: omit, never value

BSN, IBAN, name, address, and date of birth are not data-entry fields for this
mapper. The portal pre-fills or confirms them, so the mapper does not create
`fields` rows or `missing_fields` placeholders for them. `FM-REFERENCE-COVERAGE`
exempts required portal-prefilled reference rows so they do not count as
unpopulated.

---

## Review flagging rules

A field is flagged as `manual_review_required: true` when the agent judges that
taxpayer verification is materially useful before entry. Relevant signals
include:

- meaningful uncertainty, estimation, extrapolation, or assumptions;
- conflicting evidence or a `Documents and sources` row marked `needs review`;
- a significant change from a baseline whose source or explanation needs
  confirmation;
- a taxpayer decision or portal-dependent review (e.g.,
   whether to supply werkelijk-rendement data, or a partner allocation
   percentage). Supplying actual-return data is not a tax-method election: the
   2025 portal compares both calculations and uses the favorable amount; or
- a section the taxpayer did not explicitly confirm.

There is no universal euro amount, percentage change, or confidence cutoff.
Judge materiality in the context of the taxpayer's case and explain the reason
in `notes`.

---

## Workflow-specific rules

### Annual return 2025 fields (`annual_return`, `tax_year: 2025`)

An `annual_return` map with `tax_year: 2026` follows only
`../../../nl-tax-annual-return/reference/annual-2026-field-map.md` (conceptual `annual2026.*`
internal_routing rows; Box 3 opening assets at 1 January 2026); none of the
bullets below apply to it.

- Use evidence-based values wherever possible
- Include werkelijk rendement fields if data is available
- Apply peildatum 1 January 2025 for box 3
- Map all detail fields (per-employer, per-account)
- For a business case, map the rubrieken, both balans columns, the entrepreneur
  questions and the priveonttrekkingen from `../../../nl-tax-annual-return/reference/annual-field-map.md`. Keep every
  `onderneming.*` row conditional or optional, never required, and create no id
  for a figure the aangifte computes itself -- those belong in the workpack
  narrative as expectations the taxpayer checks on screen.

### Provisional assessment 2026 and 2027 fields

- All values are estimates by definition
- NEVER include werkelijk rendement fields
- Apply peildatum 1 January of the active provisional year (1 January 2026 for
  2026; 1 January 2027 for 2027) for box 3
- Map summary fields only (totals, not per-employer breakdowns)
- Map exactly one business figure, `onderneming.geschatte_winst`, with the
  semantic documented in `../../../nl-tax-provisional-assessment/reference/provisional-field-map.md`. Never add another
  `onderneming.*` field and never carry an annual business deduction into a
  provisional map.
- Compare estimates with any available baseline and flag material,
  insufficiently explained differences for review using the case-sensitive
  rules above.

## Manual validation checklist

This checklist is the check: the agent completes it for every map, reading
the rule data from `field-map-rules.yaml`, and records
`check_performed_by: checked_by_agent` in the map. The IDs are stable so the
conversation and evals can reference individual checks.
The checklist validates the map mechanically; the owning workflow's section
rollup remains the sole readiness authority.

- [ ] `FM-METADATA` — required metadata and the check trail are present and valid.
- [ ] `FM-WORKFLOW-YEAR` — workflow and tax year are one supported pair: `annual_return` with 2025 (resident 2025 schema) or with 2026 (annual 2026 draft, `annual2026.*` internal_routing rows only); `provisional_assessment` with 2026, or with 2027 (agent-verified notes, same readiness rules); `vat_return`, `vat_correction` or `icp_declaration` with 2025 or 2026 and the owner's exact confirmed `period` (agent-verified notes); `oss_return` with 2025 or 2026, a `scheme`, and a scheme-correct `period` (`Q1`–`Q4` for `union` and `non_union`, `M01`–`M12` for `ioss`); or `international_return` with 2025 or 2026 and a `return_form`. Every identity key equals Appendix A and the workpack filename.
- [ ] `FM-STRUCTURE` — root, fields, and missing fields have the correct shape; field IDs are unique; no portal-automation fields exist, and an `annual_return` or `provisional_assessment` map has no Zvw entry rows (the 2025 M/C Zvw questions are mapped); an annual `business.has_onderneming` value is the YAML boolean `true` or `false`, never a string such as `"nee"` (the summary table may still display `nee`).
- [ ] `FM-SOURCE` — every populated row has a valid source type and its required provenance fields.
- [ ] `FM-CONFIDENCE-FINITE` — confidence is numeric within 0–1 and numeric values are finite.
- [ ] `FM-REFERENCE-COVERAGE` — every required non-prefilled reference field appears in fields or missing fields.
- [ ] `FM-MISSING-STRUCTURE` — every unknown row also appears in `missing_fields`; required rows are represented; structural blockers are reported without changing the agent-declared readiness.
- [ ] `FM-PROVISIONAL-METHOD` — a provisional map contains no werkelijk-rendement field and uses only the allowed expected-profit treatment.
- [ ] For VAT only, perform `FM-VAT-PERIOD`, `FM-VAT-RUBRICS`,
  `FM-VAT-RECONCILIATION`, `FM-VAT-DEDUCTION`, and `FM-VAT-REVIEW` from
  `../../../nl-tax-vat/reference/vat-field-map.md`. A note marked `needs_review` cannot support
  `review_ready` or a manual-entry checklist.
- [ ] For ICP, OSS/IOSS, international and annual 2026 maps, apply the rules in
  the matching extended reference (`../../../nl-tax-vat/reference/cross-border-field-map.md`,
  `../../../nl-tax-international-return/reference/international-field-map.md` or
  `../../../nl-tax-annual-return/reference/annual-2026-field-map.md`). Readiness never exceeds the ceiling
  that `../workflow-scopes.yaml` gives the
  map's tax year: `review_ready` for ICP, OSS/IOSS and the 2025 M- and
  C-biljet, `draft` for annual 2026 and the 2026 M- and C-biljet, for which no
  manual-entry checklist is offered. For `international_return`, read the
  per-year keys (`maximum_readiness` and `checklist_allowed` are keyed by
  tax year): only a year in `review_ready_tax_years` (2025) may be `review_ready`, only a year in
  `checklist_tax_years` (2025) gets a checklist, and a year in
  `draft_tax_years` (2026) stays `draft` with the `draft_tax_year_blocker`.
- [ ] A material official-page discrepancy per `../../boundaries.md` (more than
  about €50, or changing a route or deadline) marks the affected row
  `manual_review_required: true`; it does not by itself make the map `draft`.
