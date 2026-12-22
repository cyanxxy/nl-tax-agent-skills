---
name: nl-tax-vat
description: "Btw-aangifte, suppletie, opgaaf ICP and OSS/IOSS: prepares or checks Dutch VAT returns (omzetbelasting), VAT corrections, EU sales lists and VAT adjustments for 2025 and 2026, and draft totals for 2027. For sole traders (eenmanszaak, ZZP) established in the Netherlands; OSS/IOSS also for eligible non-EU suppliers using the Netherlands as identification state. Use to prepare, check or correct a filing for Mijn Belastingdienst Zakelijk; standalone VAT, KOR, rate or deadline questions go to nl-tax-knowledge."
compatibility: "Requires nl-tax-shared-resources as a sibling folder. Install all six skills together."
argument-hint: "[2025|2026|2027] [period] [btw|suppletie|icp|oss|ioss]"
allowed-tools: Read Glob Grep
---

# Dutch VAT filings

Prepare one filing at a time for 2025, 2026 or 2027 (2027 as a draft only).
Rules only → `nl-tax-knowledge`.

- **Btw-aangifte, domestic VAT correction and opgaaf ICP** cover a
  Netherlands-established eenmanszaak/ZZP.
- **OSS/IOSS** also covers eligible non-EU suppliers using the Netherlands
  as their member state of identification. Check the particular scheme.

Establish VAT status and business establishment independently of income-tax
(IB) entrepreneurship, personal migration, KvK registration and turnover.

## Working with the taxpayer

Apply the [boundaries](../nl-tax-shared-resources/boundaries.md), including
the review notice before the first figures. If the file is missing, explain how to
install the full plugin (`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`).
Never supply tax figures from memory.

Have the taxpayer confirm the filing, year, assigned or scheme period,
exact dates, actual filing status and notices. Source the deadline from
the applicable note or the taxpayer's notice. Flag overdue or uncertain
filing and payment for human follow-up without predicting penalties.
If someone else reviews or files, check the authorization guidance in
[return and rubrics](../nl-tax-shared-resources/knowledge/vat/return-and-rubrics.md)
and include the reminder for the relevant business tax.

Use the [evidence rules](../nl-tax-shared-resources/reference/evidence.md) for
statements, filed records, redaction, conflicts and note freshness.

Consult only relevant notes from the [knowledge index](../nl-tax-shared-resources/knowledge-index.md).
Cite the sources used for this year and case. A missing required note or
`needs_review` is a **VAT source-content review** blocker. Tell
the taxpayer which VAT topic it affects.
Acceptance, arithmetic and live lookups cannot change its status.

## 2027: draft only

The Belastingdienst has not published the 2027 explanations, so a btw-aangifte,
ICP, OSS/IOSS filing or correction **of a 2027 period** stays `draft` with the
blocker **VAT 2027 explanation not published** (workflow registry, below).
Still collect and total everything, show each rubric, row or country as a draft
figure in the draft's evidence section and give the confirmed due date, which
still applies. Give no manual-entry steps.

This is not a second blocker: where a rule or note asks for the filing year's
explanation or covers only 2025 and 2026, use the 2026 one and say it is the
2026 basis. Apply the 2027 changes listed under *2027* in
[return and rubrics](../nl-tax-shared-resources/knowledge/vat/return-and-rubrics.md).

A correction belongs to the period corrected: 2025 and 2026 periods are
unchanged even when filed in 2027. An amount they carry into a 2027 filing
keeps its route and is shown in that filing's draft.

## Btw-aangifte

Use the return and rubrics note for obligation, timing and rounding, and the
[VAT fields and human steps](reference/vat-field-map.md) for destinations.
For periods absent from the rolling deadline table, get the assigned deadline
from the taxpayer's letter, portal check or filing record. An issued return
still needs filing. For a filed error use the correction section below.

Check [KOR and special cases](../nl-tax-shared-resources/knowledge/vat/kor-and-special-cases.md).
Confirm participation, effective dates, current and prior Dutch turnover,
any crossing supply, transitions, revisions and incidental return obligation.
Distinguish EU-KOR, exempt activity, zero rate and reverse charge. Never
elect a treatment. Confirm nil explicitly only if no reportable turnover,
input VAT, reverse charge, acquisitions or adjustments, including carries,
remain.

Apply [invoices and deduction](../nl-tax-shared-resources/knowledge/vat/invoices-and-deduction.md).
Establish invoice basis or entitlement to cash basis and actual receipts.
Check late invoices, advances, non-invoiced and continuous supplies, and EU
acquisition timing separately. Group sales, purchases and credit notes by
period basis, rate and rubric. Keep dates, turnover excluding VAT, signed
VAT and any currency conversion source. Check duplicates at source and
apply each credit note's sign once. Bank receipts and IB profit are checks.

Screen exports, imports, acquisitions, installation and distance sales,
foreign services, mixed exemption and reverse charge. Establish supplier
country, business status, kind, place of supply and Dutch rate before
assigning foreign purchases. For EU consumer sales check the combined
threshold, both years, establishments and election before choosing Dutch
VAT, direct foreign registration or OSS. Reconcile 3b with ICP over the
same dates. Resolve cross-border classifications and separate obligations
without adding foreign scheme VAT to domestic output.

Separate supplier VAT, self-assessed VAT and deductible Dutch input VAT.
For each deduction verify delivery, valid received invoice or other required
evidence, invoice period even under cash basis, and eligible taxable business
use. Check restricted costs and mixed use. Show exclusions. Never infer VAT
from payment or a VAT-free supplier, or full deduction from reverse charge.

For private use (including cars), pro-rata, revision, property, BUA, margin
or cessation apply [VAT adjustments](../nl-tax-shared-resources/knowledge/calculations/vat-adjustments.md)
and the applicable topic note. Use evidenced cost pools, purchase and first-use
dates, use shares, prior deductions, corrections and established choices.
Show the bounded formula, caps, sign, timing, rubric and sources once.
Keep an adviser figure with its derivation and period. Missing classification,
election or basis blocks the affected line while other calculations continue.
Annual adjustments belong in the actual final assigned period, never
automatically Q4. Flag future adjustments earlier and check disposal,
private withdrawal and cessation exceptions separately.

Check small corrections against the corrections note below. Confirm this is
the first unfiled return after discovery. Source the original period, signed
components and absence of prior carry. Add each once in its normal rubric
(including 5b). Exclude letter cases even for small refunds.

Reconcile raw bookkeeping cents to control accounts. Sum each rubric's
base and VAT independently before whole-euro rounding. Ask once about
rounding bases and negative adjustments, record the choice and follow the
note's nonblocking treatment. Never recompute VAT from a rounded base.
Show both reconciliations. Unexplained differences keep the workpack draft.

## Correction of a filed btw-aangifte

Use [VAT corrections](../nl-tax-shared-resources/knowledge/vat/corrections.md)
and the domestic checks above for **each original assigned period**.
Use the regular return for unfiled periods. If only payment differs from
a correct filing, follow up on payment alone. ICP and OSS errors stay in
their schemes. Never net periods or combine suppleties. A whole-year
request by a monthly or quarterly filer needs human review. Reserve `Y`
for an assigned annual return.

Record the error, affected records, discovery date, prior reporting and
whether the original filing/payment deadline had passed on the correction
date, with evidence. Check the note's correction window and prompt reporting
deadline from discovery. Escalate imminent or missed dates immediately.

Keep originally declared rubric amounts and net balance immutable, sourced
from the actual filed return or the taxpayer reading it out. A draft or
bank payment cannot establish them. Show earlier corrections separately
and confirm the controlling baseline before comparing. Rebuild and reconcile
corrected full totals including unchanged rubrics, applying adjustments in
the original period once. Show signed differences per column and net VAT
delta (corrected balance minus controlling baseline, positive means extra
due). Compare its absolute magnitude with the note's inclusive small limit.

A payment-booking check that cannot change period, amounts or route is a
nonblocking **Warning**. Record the route and reason, checking exceptions first.

- For an incorrect filed suppletie keep the objection route in `human_review`.
  The human awaits the decision and objects within the note's time limit. Only
  a confirmed outcome with neither payment nor refund calls for a new suppletie.
- `letter` covers a margin annual-globalisation refund or double-declared
  intra-Community acquisition refund (NL and another EU state). Neither
  may be carried or put on a suppletie. A 3b-only change needs a letter
  alone. A suppletie changing 3b also needs the separate accompanying letter.
- `human_review` stays draft for unresolved routes, including net-zero
  rubric shifts without established treatment. While the original deadline
  is still open the explanation directs suppletie. Keep the small-amount
  alternative in that case as a named human-review question.
- At or below the limit, `next_return` requires the first unfiled return
  after discovery. An unavailable or unconfirmed destination blocks the
  route. Never skip a period or silently edit the destination workpack.
- Above the limit use `suppletie` with corrected full figures. The original
  deadline determines payment or waiting for the assessment (VAT fields).

## Opgaaf ICP

Use the [ICP note](../nl-tax-shared-resources/knowledge/vat-cross-border/icp.md)
and only the matching year's explanation (2027: see above). Use the
[cross-border fields and human steps](reference/cross-border-field-map.md)
for both ICP and OSS/IOSS.

Confirm ICP coverage independently of VAT, including separate goods and
services frequencies, combined filing rules, annual permit evidence and
conditions. Apply the goods-frequency test to goods alone for this quarter
and each of the preceding four. Check the crossing month and return to
quarterly eligibility. Never relabel an **ICP two-month transition period**.
This and **ICP call-off stock rubric 4/5** are specialist blockers.
Check conditional rubric 1 wording by year. Refer fiscal units for review. Apply
the 100-line limit per rubric. Leave exact portal arrangement to the human.

Check KOR, customer business status, transport, place of supply, reverse
charge, excluded services and own-goods transfers. No supplies normally
means no ICP, subject to outstanding corrections and notices. Use stable
customer aliases only. Never output real customer VAT IDs. Require dated
human verification for each relevant supply, including result and matching
business details as available. Missing, failed, conflicting or unavailable checks
block. The human keeps and enters genuine IDs separately.

Keep country (EL for Greece, XI goods only), kind, rubric, dates, net amount
and correction period per alias. Allocate by invoice date for goods, supply
date for services and transport start for call-off stock.
Ordinary ABC stays goods. Only confirmed simplified intermediary-B supplies
use triangulation. Require specialist support for special classifications.

Separate current credit notes from earlier errors. Correct in the next ICP
using target minus filed minus previously reported corrections. For a wrong
ID, reverse the old alias and credit the new alias with an equal positive
amount for the same period. Separate any amount error. Reconcile current ICP
rubric 3 to VAT 3b for matching dates. When frequencies differ, use sourced
totals from other periods without merging workpacks.
Isolate recorded rounding and new means of transport differences. The latter
need specialist review. Never plug a difference with a historical adjustment.

## OSS / IOSS

Use the [OSS and IOSS note](../nl-tax-shared-resources/knowledge/vat-cross-border/oss.md)
for scheme eligibility and the applicable registration, reporting and
payment sources. Confirm Netherlands identification, effective start/end
dates, intermediary appointment or evidenced exception, business and fixed
establishments and dispatch origins. Check the actual registration against
first supplies. Do not infer retroactive coverage. Other identification
states need their own process. Non-Union requires no EU establishment.

Confirm calendar quarter (Union or non-Union) or month (IOSS). An incomplete
period stays a forecast draft. Active registration requires even nil returns.
Nil requires confirmed absence of both covered sales and corrections.

Check customer type, destination, category, applicable prior/current-year threshold,
election, registration overlaps, KOR/EU-KOR, fiscal units and marketplace
or deemed-supplier roles. Account for all covered states and document excluded
domestic, exempt and zero-rated sales. Resolve special cases before readiness.

For IOSS check import route, intrinsic consignment value (at most €150),
separate transport/insurance and excise exclusion. Exclude EU warehouse stock.
Use payment acceptance for timing. For relevant 2026 and 2027 sales check
customs duty and handling fee charged at sale against the confirmed taxable base.
Keep uncertain fee applicability open. Never calculate customs liabilities
or apply the 2026 addendum to 2025.

Group by stable alias, consumption country, rate, kind and origin. Require
dated official rate evidence and human confirmation for the product and period.
Keep original currency, base, actual VAT and the human-supplied ECB period-end
rate, date, direction and euro conversion formula. If unpublished that day
use the next ECB publication day. Retain cents. Reconcile actual VAT with
the base × rate check, accounting exports, exclusions and control totals.

Fix unfiled errors in current figures. Later credits correct only the original
period. Earliest original periods are `2021 Q3` (OSS) and `2021 M07` (IOSS). These
bounds and the OSS window never apply to ICP. After registration ends or
the correction window closes, refer to the consumption state. Otherwise
use historic evidence and signed VAT only, less earlier corrections. Never
offset a negative country balance against another's tax or deduct input VAT.

## Review and delivery

Open these when saving, resuming or preparing the workpack: the
[single-table contract](../nl-tax-shared-resources/reference/workpack.md), the
[workflow registry](../nl-tax-shared-resources/reference/workflow-scopes.yaml)
and the
[workpack file rules](../nl-tax-shared-resources/runtime-workpack-files.md).
Keep unresolved treatment, form coverage, verification and control differences
in draft. In all four drafts use `## Evidence and checks` with evidence,
groupings and calculations preserved for resume. Withhold actionable entry
values. When asked for manual steps in draft, list **only blockers** in place of
the steps; totals labelled as draft may still be shown.

For a confirmed, current `review_ready` filing, give the final workpack and
manual steps in one turn when explicitly requested together. Reference its
table. For `letter` use `## Outcome` and status `Ready for your review`,
with human follow-up only and no portal entry amounts.
