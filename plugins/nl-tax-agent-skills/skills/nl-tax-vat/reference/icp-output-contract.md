# ICP output contract

Use `../templates/icp-workpack.md` for exactly one year/period. Save every `##`
heading in template order. During collection unopened sections can read
`Not yet reviewed.`; chat shows only filled Markdown sections and never
Appendix A/B YAML. Every amount, classification and verified-zero answer has
F:ev_NNN, U:short quote/date, accepted A:ID or C:sourced formula provenance.
Unknown facts remain ? with linked Q/M rows. Accepted assumptions cannot
establish an actual-ID verification, filing assignment or special treatment.

Field map summary and Appendix B start as `not yet mapped` and change only
through a mapping run; Manual-entry checklist starts as `not requested` and
changes only on request. A draft workpack or map prevents a manual-entry
checklist. After a changed fact, add only the shared STALE line to those
sections until they are rebuilt.

Appendix A is one YAML block using nl-tax-workpack version 2.0, with exactly
the template keys. Set workflow `icp_<year>_<period>`, tax_year 2025 or 2026,
period Q1..Q4/M01..M12/Y, queued_workflow null and the five section keys
icp_scope, icp_transactions, icp_corrections, icp_reconciliation, confirm.
Sources used equals sources_loaded, without duplicates or other-year sources.
Filename, profile, map and record must agree. Appendix B is not yet mapped
or exactly one current-schema `icp_declaration` YAML block for
the same year/period.

Use `STATUS: DRAFT — N deferred section(s) — not for filing` for missing
facts, unverified actual IDs, unexplained reconciliation, a `needs_review`
note or a named special-case review. Name each review blocker even when N is
zero. Use `STATUS: READY FOR YOUR CHECK AND MANUAL ENTRY` (without "not for
filing") and `readiness: review_ready` only when every section is
complete/chat_only, no blocker remains and the map checks pass. When official pages disagree materially (more than about €50, or changing a
route or deadline) per `../../nl-tax-shared-resources/boundaries.md`, use the
note's primary figure. That discrepancy is not a draft blocker by itself; it
marks the affected field `manual_review_required` and the checklist lists it
under **Warnings**.
Every status surface agrees. Explicitly state that
actual customer IDs must be supplied by the human from their administration;
the file never becomes a self-contained filing dataset.

## Agent checks

At consented partial saves check structure/provenance and retain uncollected
facts as gaps. At generation also check completeness/calculations. Record
check_performed_by checked_by_agent in the map, never a human
review or a check that promotes readiness.

- Scope/year/coverage/frequency are sourced and consistent; annual ICP has
  permit evidence; goods lookback and two-month transition were checked.
- Actual-ID verification has dated human provenance per alias; its absence is
  blocking. No actual identifiers, evidence copies or file hashes are stored.
- Goods/services/credit notes are allocated by the correct basis and counted
  once; specials have their classification and form-coverage review or remain
  deferred. No invoice summary, profit or bank balance substitutes for rows.
- Earlier errors use signed deltas net of already reported corrections;
  wrong-ID reversal/restoration use the original period and separate aliases.
  Error rows and current credit notes are not duplicated.
- Current ICP rubric 3 totals (ICP 3a plus ICP 3b) equal btw-aangifte rubric
  3b over identical dates; monthly/quarterly differences use a coverage
  bridge, not a balancing plug. A sourced new-means-of-transport supply is
  reported by letter, not on the ICP; its btw-aangifte rubric and any
  difference it causes stay a named specialist-review item. Apart from that
  item and an explained, recorded cents or entry-rounding difference, any
  remaining difference stays an open blocker. Raw cents and confirmed form
  rounding remain distinct.
- All ev/A/Q/M references resolve; Open questions equals section open IDs;
  consulted applicable Sources used equals sources_loaded. A required note
  marked `review_status: needs_review` blocks readiness; a note marked
  `reviewed` passes, including one whose header says
  `review_basis: agent_verified`, and a successful fetch in the conversation
  never changes a note's status.
- The workpack's How to use this file states that the ICP rules were checked
  by the agent against the official sources and not reviewed by a tax
  professional, and the same notice was given once in chat.
- Generation confirmation, readiness and map agree; stale values are never
  used. A checklist exists only when explicitly requested
  and permitted.
- Every portal action has a human subject and the standalone Not submission
  advice section names Mijn Belastingdienst Zakelijk and human-only entry,
  signing and submission.

The ICP scope's ceiling in
`../../nl-tax-shared-resources/reference/workflow-scopes.yaml` is `review_ready`. A
`review_ready` map supports a manual-entry checklist with amounts on request;
any open blocker keeps the map draft and the checklist to Blockers only.
