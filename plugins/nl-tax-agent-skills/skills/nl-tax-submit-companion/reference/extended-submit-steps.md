# Extended workflow manual-entry gate

**Contents**

Blockers · Manual steps after mapping

This reference applies to annual 2026, international migration/nonresident
2025/2026, ICP and OSS/IOSS. Read
`../nl-tax-shared-resources/reference/workflow-scopes.yaml` for the exact
workflow/year/form/scheme/period identity and only-file path, then the relevant
owning skill's output contract already named by that skill. This file never
invents a portal label or a form that is not published.

## Blockers before any output steps

Check the current workpack's generation confirmation, identity, source ledger,
the `review_status` in the header of every note it uses, mapper readiness,
open facts and stale markers. The scope ceiling in `workflow-scopes.yaml` is
`review_ready` for ICP, OSS/IOSS and the 2025 M- and C-biljet (agent-verified
notes and field references), and `draft` for annual 2026 and the 2026 M- and
C-biljet, whose official forms are not published. For the `international`
entry read the per-year keys (`maximum_readiness` and `checklist_allowed` are
keyed by tax year): only a year in `checklist_tax_years` (2025) can get a
checklist; a year in `draft_tax_years` (2026) gets Blockers only, naming its
`draft_tax_year_blocker`. Annual 2026 names its `review_blocker`
(`Annual 2026 form and definitive figures pending`). Annual 2026 and
international 2026 need year-end actual evidence and their published final
form before any entry output; a provisional 2026 map is never a substitute.

While the workpack's tax year is capped at `draft`, the map is `draft`, a
note it uses has `review_status: needs_review`, a stale or unconfirmed map
remains, or an affected treatment, reconciliation or identity-verification
gap is open, show only **Blockers**, with no entry amounts or filing steps,
and write no checklist.
Name each missing form, note or fact without repeating amounts. Include
no amounts to enter, filing/payment steps, document-entry instructions or
partial checklist. Write nothing, even with save consent. Return control to
the owning workflow for preparation. The generic partial-input rule never
overrides this gate. Taxpayer acceptance, browser research, arithmetic tests
and agent self-checks in the conversation cannot change a note's review
status or publish a form.

An open source-conflict item (two official pages that disagree, raised by the
owner because it affects this case) does not trigger this gate. On a
`review_ready` map, list it under **Blockers** with the instruction to compare
the portal's figure with both pages, keep its row marked for manual review,
and still produce the rest of the checklist.

ICP customer IDs and OSS/IOSS registration/payment identifiers are supplied
by the human separately. A dated human identity-verification fact must be
established before a checklist can be available; an alias-only dataset is not
a complete filing dataset. Never request or store the actual identifiers.

## Checklist once the map is `review_ready`

A checklist requires explicit user intent and a confirmed current workpack and
`review_ready` map matching every identity dimension. Use only the map's
`manual_entry` rows; `internal_routing` records and calculated totals are
check amounts, never entries. Do not borrow the resident 2025, provisional or
domestic VAT sequence. Annual 2026 and the 2026 M- and C-biljet never reach
this section until their forms are published.

Each checklist (ICP, OSS/IOSS, M/C) opens with one line: the rules were read
from the official sources and checked by the agent, not reviewed by a tax
professional. Never present agent verification as a human review.

**Opgaaf ICP** (Mijn Belastingdienst Zakelijk, same year and period as the map):

1. **You (the taxpayer):** open the opgaaf ICP for the confirmed period and
   answer rubric 1 (fiscale eenheid) from your own situation.
2. **You (the taxpayer):** for each customer alias in the table, enter the
   real VAT ID from your administration (checked in VIES), the country code and
   the period total in the right rubric: ordinary goods and services in ICP
   rubric 3a (a separate line for each kind) and only simplified ABC
   triangulation supplies, with you as intermediary B, in ICP rubric 3b. One
   line per customer per kind and rubric; at most 100 lines per rubric.
3. **You (the taxpayer):** enter corrections for earlier periods line by line
   with their original period and a signed amount (wrong VAT ID: minus under the
   wrong ID, plus under the right one).
4. **You (the taxpayer):** compare the ICP rubric 3 total (3a plus 3b) with
   btw-aangifte rubric 3b using the workpack's coverage bridge and named
   differences (new means of transport, recorded cents rounding, differing
   filing frequencies), then review, sign and send personally.

| Step | Portal label | Value to enter | Source | field_id |
|---|---|---|---|---|

**OSS / IOSS return** (the confirmed scheme, year and period):

1. **You (the taxpayer):** open the return for the confirmed scheme and period
   (Union and non-Union quarterly, IOSS monthly), and keep your registration
   identifier at hand; the plugin never records it.
2. **You (the taxpayer):** per consumption country, enter the taxable amount
   and VAT for each rate type (standard or reduced) and origin block (Union
   scheme only) exactly as the table shows, in euros converted at the ECB rate
   the workpack names.
3. **You (the taxpayer):** enter corrections per consumption country and
   original period (VAT only).
4. **You (the taxpayer):** compare the portal's per-country balances and the
   amount payable with the workpack's check amounts; a negative country balance
   is refunded by that country and never offsets another. Input VAT is never
   reclaimed through OSS. Review, sign, send and pay personally using the
   payment details the portal shows.

| Step | Portal label | Value to enter | Source | field_id |
|---|---|---|---|---|

**M-biljet or C-biljet 2025** (paper question numbers from the field mapper's
`international-m-2025-fields.md` / `international-c-2025-fields.md`):

1. **You (the taxpayer):** open the 2025 M or C return online in Mijn
   Belastingdienst, or use the paper form you requested. Online screen labels
   are not published; match each entry to its question number and printed
   label, and check the screen yourself where it differs.
2. **You (the taxpayer):** enter the personal data the plugin never collects
   (names, BSN, addresses, policy and loan numbers) directly yourself.
3. **You (the taxpayer):** enter each amount from the table under its question
   number; for M, keep the resident (binnenlandse) and nonresident
   (buitenlandse) period amounts in their own boxes. Questions marked
   `calculated` or `worksheet` are computed on the form or its rekenhulp:
   compare, do not overwrite.
4. **You (the taxpayer):** review the form's own outcome, then sign and send
   personally and keep the confirmation.

| Step | Vraag | Label (as printed) | Value to enter | Source | field_id |
|---|---|---|---|---|---|

No workflow's totals substitute for another's figures. Where the public
sources do not show the portal's own screen labels, the checklist says so and
names the rubric, country row or question number instead of a screen label.

Any permitted checklist names an explicit human subject for every official
action. The taxpayer or authorized human personally opens the correct filing
environment, checks screen labels, supplies the excluded identifiers, reviews,
signs, transmits and retains confirmation. The assistant never performs these
actions. Saving is only to that workflow's existing `## Manual-entry checklist`
section with current-session consent; no separate checklist file is created.
