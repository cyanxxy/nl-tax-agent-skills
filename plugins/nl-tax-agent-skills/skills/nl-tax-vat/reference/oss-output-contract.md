# OSS output contract

Use `../templates/oss-workpack.md` for one confirmed scheme/year/period. Save all
`##` headings in template order; unopened collection sections hold Not yet
reviewed. Chat shows only filled Markdown and no Appendix A/B YAML. Every
rate, destination, amount, scheme fact, correction and zero/n/a answer carries
F/U/A/C provenance; missing is ? with Q/M rows. Assumptions cannot establish
legal eligibility, registration or destination rates.

Field map summary and Appendix B start as `not yet mapped` and change only
through a mapping run; Manual-entry checklist starts as `not requested` and
changes only on request. A draft workpack or map prevents a manual-entry
checklist. After a changed fact, add only the shared STALE line to those
sections until they are rebuilt.

Appendix A is exactly one YAML block, nl-tax-workpack version 2.0 and template
keys: workflow oss_<scheme>_<year>_<period>, tax_year 2025/2026, scheme
union/non_union/ioss, period Q1..Q4 for Union/non-Union or M01..M12 for IOSS,
queued_workflow null and sections oss_scope, oss_transactions, oss_corrections,
oss_reconciliation, confirm. Sources used equals sources_loaded; include only
consulted applicable source IDs, no 2026 customs source in a 2025 workpack.
File, profile and map share scheme/year/period. Appendix B is not yet mapped
or exactly one current-schema oss_return map with matching
scheme/year/period. Internal totals are calculations, never invented entry boxes.

Use `STATUS: DRAFT — N deferred section(s) — not for filing` for any source,
form, registration, rate, incomplete-period, treatment or reconciliation blocker;
name blockers even when N is zero. Use `STATUS: READY FOR YOUR CHECK AND MANUAL
ENTRY` (without "not for filing") and `readiness: review_ready` only when every
section is complete/chat_only, no blocker remains and the map checks pass. When official pages disagree materially (more than about €50, or changing a
route or deadline) per `../../nl-tax-shared-resources/boundaries.md`, use the
note's primary figure. That discrepancy is not a draft blocker by itself; it
marks the affected field `manual_review_required` and the checklist lists it
under **Warnings**. All status surfaces agree.
The human always supplies genuine registration identifiers
and payment instructions separately.

## Agent checks

Check structure/provenance on partial consented saves and completeness/
calculation at generation. The map records checked_by_agent; research or
checks never change a note's review status or promote readiness.

- Scheme is confirmed, Netherlands identification established, dates/period
  match registration and filename, and non_union eligibility is actually met.
  Incomplete calendar periods stay draft; annual IOSS or monthly Union is rejected.
- Current row country/category/rate/origin and VAT treatment have dated
  evidence; rates do not come from memory. IOSS uses payment timing and
  eligibility/customs-base screens for its year; KOR conflicts remain open.
- Original-currency totals, ECB rate/date/direction and EUR conversion reconcile;
  the rate is the ECB rate for the period's last day or, when none was
  published that day, the next ECB publication day, with the date recorded;
  source VAT and formula checks are distinct and form precision is confirmed.
- Prior corrections reconcile original figures, already reported deltas and
  target totals; later credit notes never appear in both grids. The three-year
  window is measured from the original period's due date, never from its
  actual filing date; out-of-window and terminated-registration routing is
  visible and the scheme is unchanged.
- Country current VAT and corrections equal that country's own rows, and
  country balances include only that country's deltas; payable sums positive
  balances and each negative balance is separate refund-review material.
  Input VAT and a different country's negative balance never reduce payable.
- All ev/A/Q/M references resolve; Sources used equals sources_loaded without
  duplicates. A required note marked `review_status: needs_review`, or
  missing form coverage, blocks readiness; a note marked `reviewed` passes,
  including one whose header says `review_basis: agent_verified`.
- The workpack's How to use this file states that the OSS rules were checked
  by the agent against the official sources and not reviewed by a tax
  professional, and the same notice was given once in chat.
- Map/readiness/confirmation agree and no stale value is used. A checklist
  needs an explicit, permitted request.
- No full identifiers, names/addresses, copied evidence, hashes or payment
  references are stored. Every account/portal action names the human, and the
  standalone Not submission advice names human-only Mijn Belastingdienst Zakelijk
  entry, signing and submission.

The OSS scope's ceiling in
`../../nl-tax-shared-resources/reference/workflow-scopes.yaml` is `review_ready`. A
`review_ready` map supports a manual-entry checklist with amounts on request;
any open blocker keeps the map draft and the checklist to Blockers only.
