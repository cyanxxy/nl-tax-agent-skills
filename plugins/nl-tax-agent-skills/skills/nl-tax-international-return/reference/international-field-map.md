# Migration and nonresident field map

Separate from the resident annual 2025 schema. Read
`international-return-flow.md` and its exact year-specific knowledge notes. Map metadata uses
`workflow: international_return`, `tax_year` 2025 or 2026 and `return_form`
migration|nonresident, matching Appendix A and the single file path in
`../../nl-tax-shared-resources/reference/workflow-scopes.yaml`.

## 2025: the published paper-form questions

For 2025, map to the question numbers of the official 2025 paper forms.
`return_form: migration` (M-biljet) uses only `international.m2025.*` IDs and
`return_form: nonresident` (C-biljet) only `international.c2025.*` IDs. Each
form's table is split by question number:

| Form | Vragen | File | Covers |
|---|---|---|---|
| M | Voorblad, 1–30 | [`international-m-2025-box1-box2.md`](international-m-2025-box1-box2.md) | Residence dates, partner, Box 1 income and profit, alimony and periodic payments, Box 2 |
| M | 31–66 | [`international-m-2025-box3.md`](international-m-2025-box3.md) | Box 3: fictitious and actual return per residence period, allocation, foreign accounts |
| M | 67–108 | [`international-m-2025-deductions-other.md`](international-m-2025-deductions-other.md) | Double taxation, world income and 90% test, deductions, own home, conserved income, withholding, credits, Zvw |
| C | Voorblad, 1–36 | [`international-c-2025-income-box2-box3.md`](international-c-2025-income-box2-box3.md) | Personal situation, Box 1 income and profit, Box 2, untaxed or reduced-rate Dutch income, Box 3 |
| C | 37–72 | [`international-c-2025-world-deductions-other.md`](international-c-2025-world-deductions-other.md) | World income and 90% test, deductions, own home, conserved income, withholding, credits, Zvw |

Load only the parts of the active form that the taxpayer's facts reach. The
first and last parts apply to almost every return (personal situation; world
income, premie-inkomen, credits and Zvw). The M Box 3 part is needed only with
Box 3 assets or debts, including foreign bank accounts. When a row refers to a
question in another part, open that part for it. Use the exact `field_id`, question
number and printed Dutch label from that table; never invent a question, label
or suffix. Rows of Kind `amount`, `date`, `count`, `percentage`, `code`,
`tick` or `text` that the taxpayer enters are `entry_mode: manual_entry`. A
`text` row holds only the short description the table names (a kind of
income, asset or share class), never a name or identifier. Rows of Kind
`calculated` or `worksheet` are computed on the form or its rekenhulp: record
them as `internal_routing` check amounts unless the table says the taxpayer
copies a worksheet result into the box. Kind `personal` rows (names, BSN,
addresses, policy, loan and organisation identifiers) are never mapped; the
taxpayer enters them directly on the form.

The tables were built from the official 2025 paper forms and compared with
them by the agent; each file's header names the form package and the date. No
tax professional reviewed them.

Exception to the `amount` rule: M question 94a (revisierente), M questions
95a-h (te conserveren inkomen) and C questions 59a and 60a are filled only
from a figure the taxpayer or adviser supplies with provenance (for example a
beschikking or an adviser computation). Otherwise the row is a Blocker. The
agent never computes the conserverende aanslag, revisierente or conserved
income.

For M, keep resident-period (`.bp`) and nonresident-period (`.bup`) amounts in
their own boxes as the form prints them; for C, keep `.nl` (taxed in the
Netherlands) and `.wereld` (worldwide) columns separate. Paper-form capacity
limits (employer lines, loans, homes, properties) are listed at the end of the
part that holds the question; a case that exceeds them is a named blocker that points the taxpayer to
the online return. The online M and C screens are not published, so their
labels stay a manual review item: the summary and the checklist name the
question number and the printed label, never a screen label.

A row flagged "Review:" in a table (a printed cross-reference the form gets
wrong) is mapped by its label and listed as a warning.

A 2025 map with every applicable section resolved, every used note
`review_status: reviewed` and no named blocker can reach `review_ready` and
then supports a manual-entry checklist. In `workflow-scopes.yaml` read the
per-year keys of the `international` entry (`maximum_readiness` and
`checklist_allowed` are keyed by tax year): 2025 is in
`review_ready_tax_years` and `checklist_tax_years`; 2026 is in `draft_tax_years`. An open source-conflict
item marks the affected row `manual_review_required:
true` and does not by itself make the map `draft`.

## 2026: precollection only

The 2026 M and C forms are not published. Use `international.<fact>` IDs
(local aliases for repeated groups or assets) with
`entry_mode: internal_routing` and a conceptual label. These are sourced facts
for later use, not fabricated M/C portal labels. Collect actuals separately
from forecasts and pending year-end facts. No final M/C opening date, question
number or screen field is inferred. Every 2026 map stays draft with the named
blocker `International 2026 form not published`, and a
checklist request for it shows only blockers.

## Always

Never include BSN, VAT IDs, birth dates, genuine names/addresses, credentials
or payment details. Preserve exact residence periods, income
country/source/category/period, asset valuation dates, partner periods,
worldwide income for qualification, proof status, insurance periods and
treaty-review findings as sourced dimensions or notes. A residence/insurance
date is an essential tax fact; it is not a birth date. Do not use a 90% income
ratio as a complete qualification test. Proof requirements are year-specific.
Preserve withheld tax separately from income.

Income allocation, treaty exemption/credit, conserved income at emigration
(pension, lijfrente, eigen-woning capital insurance, substantial interest),
revisierente, the 30%-ruling partial-foreign-tax-liability choice, insurance,
deductions and partner allocation stay unresolved until the year's sources and
evidence settle them. Do not copy resident tax-credit entitlement or resident
worldwide Box 3 asset scope into a split or nonresident year. The 2025 M and C
explanations deduct the per-person heffingsvrij vermogen in full in each Box 3
computation (the partner amount only under their partner conditions). Apply
time-based scaling only where the form or explanation states its method (for
example a rekenhulp's full-month scaling); never apply a generic day or month
fraction.

Compose the map with `../../nl-tax-shared-resources/reference/mapping/mapper-flow.md`.
