# Human VAT return and correction steps

Load the matching VAT workpack and field map plus the notes it actually uses:
`../../nl-tax-shared-resources/knowledge/vat/return-and-rubrics.md`,
`../../nl-tax-shared-resources/knowledge/vat/invoices-and-deduction.md`, and,
for corrections, `../../nl-tax-shared-resources/knowledge/vat/corrections.md`.
Use `../../nl-tax-shared-resources/knowledge/vat/kor-and-special-cases.md` when
KOR or a scope question applies. For an accepted adjustment, also read the
actual `../../nl-tax-shared-resources/knowledge/vat-adjustments/` notes and source
entries the workpack records, rather than assuming an adviser-only unsupported calculation.
Separate ICP/OSS workpacks use `cross-border-submit-steps.md`, not these
domestic VAT steps or suppletie threshold.

## Gate before entry values

If the workpack is unconfirmed/stale, the map is `draft`, a note it uses has
`review_status: needs_review`, or a material VAT period, amount, original-return,
special-case, KOR, deduction, or reconciliation blocker remains,
show only **Blockers**, with no entry amounts or filing steps, and write no
checklist. `VAT source-content review` is the blocker for a `needs_review`
note; checks made in the conversation never clear it. A note with
`review_status: reviewed` passes, including one whose header says
`review_basis: agent_verified`. This rule takes precedence over the generic
instruction to show known steps for partial inputs. Return to
preparation to resolve it.

Two items do **not** trigger this gate:
1. A material official-page discrepancy per
   `../../nl-tax-shared-resources/boundaries.md` (more than about €50, or
   changing a route or deadline) — on a `review_ready` map, list it under
   **Warnings** with the instruction to compare the portal's figure with both
   pages, keep its row marked for manual review, and still produce the rest of
   the checklist.
2. A non-material administrative check that cannot change any corrected rubric
   amount, period, or correction route (for example, confirming whether a prior
   return's payment was booked) — do **not** treat this as a draft blocker or
   suppress reliable reconciled amounts; show the full corrected entry steps and
   list the open administrative check prominently under **Warnings** (and in
   the saved workpack so chat and file match).

The VAT notes are agent-verified. Open the checklist with one line: the VAT
rules were read from the official Belastingdienst pages and checked by the
agent, not reviewed by a tax professional.

## Return, once the gate clears

1. **You (the taxpayer):** check the assigned year and period and your filing
   invitation personally in Mijn Belastingdienst Zakelijk. Keep this period's
   workpack and evidence alongside it.
2. **You (the taxpayer):** enter each applicable rubric from the table below,
   built from the map's `manual_entry` rows only (whole euros, both the
   turnover and the VAT column where the rubric has both). Verify unfamiliar
   screen labels personally; do not enter internal calculation records or
   invent a total field.

   | Step | Portal label (rubric) | Value to enter | Source | field_id |
   |---|---|---|---|---|
3. **You (the taxpayer):** verify deduction eligibility, reverse-charge VAT,
   credit notes, established adjustments and source/entry rounding. Compare
   the official form's computed 5a and unnumbered net result with the
   workpack's reconciliation.
4. **You (the taxpayer):** resolve separate obligations identified in review,
   such as separately prepared ICP or registered OSS/IOSS, and compare their
   matching coverage without copying their foreign VAT into domestic rubrics.
5. **You (the taxpayer):** review, authorize and transmit personally. Keep the
   official confirmation. Use payment details from your actual notice/return
   and ensure payment is received by the confirmed due date.

## Correction, once the gate clears

For a correction to carry into the next return, the human checks the source
period, that the destination is the next (eerstvolgende) return after
discovery, each original-rubric adjustment, and that it has not already been
included. Continue with that destination return's workpack;
this correction workpack never replaces the full destination return.

For the `letter` route on a `review_ready` map, which maps no entry rows,
produce a steps-only checklist from the workpack's Correction route section;
never invent entry values. The `human_review` route is an unresolved route:
its map stays `draft`, so the gate above applies and only **Blockers** are
shown, naming the route question.

For a suppletie, **you (the taxpayer)** confirm the correction scope and the
discovery deadline, verify every corrected full rubric total (including
unchanged rubrics), and enter the earlier-declared net amount shown in the
checklist's "Totaalbedrag eerdere btw-aangifte over dit tijdvak" row. The
signed difference is a check result, not the corrected total. **You (the
taxpayer)** decide and transmit personally and keep the confirmation. For
additional tax payable: if the original period's deadline has not yet
passed, **you (the taxpayer)** pay before that deadline using that period's
genuine payment reference; otherwise **you (the taxpayer)** await the
naheffingsaanslag and pay using its details. Never invent a payment
reference or reuse an unrelated one. If the suppletie changes rubric 3b,
**you (the taxpayer)** also send the separate 3b letter to the Central
Liaison Office named in the corrections note.

An already incorrect suppletie (corrected by objection after its decision,
or by a new suppletie only when the earlier one produced no payment or
refund, per the corrections note), a margin-globalisation or double-declared
intra-Community acquisition refund (a letter route), an ICP-only adjustment
or a special scheme goes to the route that note names or to manual
review; never
automatically prepare another submission. Every authenticated action belongs
to the human.
