---
name: nl-tax-annual-return
description: "Prepares or checks a full-year resident's Dutch annual income tax return (aangifte inkomstenbelasting, belastingaangifte), including residents with foreign income: full preparation for 2025 and 2026. Covers the vooringevulde aangifte (VIA), jaaropgaaf, own home, Box 1–3, partner splits, and ZZP or individual VOF, maatschap and man-vrouwfirma partners' own returns with an established profit share. Use to prepare, fill in or check a return; part-year or nonresident returns go to nl-tax-international-return, and standalone rule questions go to nl-tax-knowledge."
compatibility: "Requires nl-tax-shared-resources as a sibling folder. Install all six skills together."
argument-hint: "[2025|2026] [prepare|check|estimate]"
allowed-tools: Read Glob Grep
---

# Resident annual income tax return

Read [boundaries](../nl-tax-shared-resources/boundaries.md) first. Only the taxpayer or an authorized human operates
Mijn Belastingdienst. If shared notes are missing, recommend installing the complete plugin and give no tax
figures from memory. Use the [knowledge index](../nl-tax-shared-resources/knowledge-index.md) for the active year's topics and
[evidence rules](../nl-tax-shared-resources/reference/evidence.md) for typed figures, documents, discrepancies and required
decisions. Open only the notes needed for the question at hand.

## Choose the scope

Establish the year, whose return this is and Dutch residence for that year. For a deceased taxpayer (F-biljet), stop in
chat: no workpack or file. Answer the heirs' rule questions from
[return after a death](../nl-tax-shared-resources/knowledge/procedures/return-after-death.md) and refer them to the
Belastingdienst, an adviser or notaris for the return. For
part-year residence (M) or nonresidence (C) in 2025 or 2026, continue in
[international return](../nl-tax-international-return/SKILL.md) with its own forms and deadlines. For resident treaty
disputes over nationality, residence tie-breakers, income allocation or foreign pension overrides, stop resident
preparation and refer the specific issue to an international tax specialist. Nationality alone doesn't decide residence.

Personal migration, IB entrepreneurship and VAT establishment are separate questions. Route btw, ICP, OSS and corrections
to [VAT](../nl-tax-vat/SKILL.md), a voorlopige aanslag to
[provisional assessment](../nl-tax-provisional-assessment/SKILL.md) and standalone rule questions to
[knowledge](../nl-tax-knowledge/SKILL.md). Only 2025 and 2026 have annual workflows.
For a future year, distinguish planning from completing the return after year-end with actual figures.
A forecast can support a provisional assessment. It cannot replace the
[jaaropgaaf](../nl-tax-shared-resources/knowledge/other-taxes/loonheffing-werknemers.md).

For someone acting for the taxpayer
include the [authorization check](../nl-tax-shared-resources/knowledge/security/machtigen.md).

- **Full return** — cover the applicable topics below in any useful order. For 2025 use the
  [evidence checklist](../nl-tax-shared-resources/knowledge/years/2025/annual/evidence-checklist.md) to identify uncovered
  sources. Check foreign tax statements and pre-2001 capital insurance when relevant.
- **VIA check** — compare the taxpayer's Vooringevulde Aangifte figures with statements, showing differences and omissions
  per payer, account or home. Look beyond prefill for foreign items, crypto, actual return, business profit, deductions and
  partner choices.
- **Focused check** — answer just the requested section in chat with sources. For deductions alone, ask for drempelinkomen
  and partnership facts as needed, skipping unrelated Box 3 collection. A Box 3 check needs no full intake.
- **2026** — prepare it in full with the same method and the changes under *2026 return* below.

## Household and reporting scope

For each person establish fiscal partnership dates, children and relevant age bands. Record
[AOW status](../nl-tax-shared-resources/knowledge/aow/aow-leeftijd.md) as below all year, reached during the year
**with transition month**, or AOW all year. Use the applicable birth cohort where needed. Keep registration periods and
home aliases instead of raw birth dates or addresses. For anyone below AOW age, screen early for Wajong receipt, entitlement
or work support. Ask explicitly if unanswered and reuse an explicit negative answer.

Before collecting Box 2 or 3 ask whether the 30%-regeling applied to wages before 2024 and still ran in 2025 or 2026 as
applicable. For 2025 cite the agent-verified
[international scope note](../nl-tax-shared-resources/knowledge/international/scope-and-forms-2025.md). For 2026 use the
annual note below. If applicable, record the ruling end date, covered period, partner treatment and explicit transitional
*partiële buitenlandse belastingplicht* choice for that year. Keep eligibility and choice under manual review in the
resident return. While unresolved, isolate foreign Box 2 and 3 items as evidence linked to the question, outside Dutch
totals. Never default to the election.

## Filing status and settlement for 2025

For the full return record the facts behind one
[filing route](../nl-tax-shared-resources/knowledge/years/2025/annual/filing-flow.md).

- `invited` — use the aangiftebrief deadline or actual granted uitsteldatum. Distinguish requesting from receiving uitstel.
  Check the online request window and any alternative letter deadline for the official form route against today.
- Without a letter, extension is unavailable. Ask what the completed, unsubmitted official return shows and check
  entitlement to an income-dependent scheme **and** relevant assets including partner and minor children.
  `no_letter_but_mandatory` covers the payable threshold or the separate scheme/assets test. Only this no-letter route
  requires filing before 14 July 2026.
- With neither obligation, distinguish `refund_claim_only` at the refund threshold from `no_letter_below_thresholds`
  (submission optional). Use `filing_obligation_unresolved` for missing decisive facts. No assumed deadline or late status
  on these three routes.

Substantiate “on time” against the operative deadline using the actual filing date. If unfiled, compare today and the
planned filing date with that deadline. Timely filing avoids late-filing penalties but interest may still apply. An expired
extension with no filing is late. Open [late filing](../nl-tax-shared-resources/knowledge/years/2025/annual/late-filing.md) only for late
filing or outstanding granted extensions. Surface urgency and possible exposure up front. For invited late cases check
herinnering, aanmaning and expiry of its own term. For mandatory no-letter cases check whether and when a return was
requested, the request period and grace. Give the relevant conditional amounts, interest start and rate, prompt filing and
payment guidance from the note. Leave final boete and rente to the Belastingdienst.

Reconcile the 2025 annual result with all withholding and
**2025 voorlopige aanslag payments and refunds already received**. Establish amounts in each direction or confirmed none.
Reconcile IB and Zvw separately. Withholding alone cannot predict a refund.

## Box 1 for 2025

Use [Box 1 rates](../nl-tax-shared-resources/knowledge/years/2025/annual/box1-rates.md) and
[credits](../nl-tax-shared-resources/knowledge/years/2025/annual/credits.md).

- Compare VIA `loon` and `loonheffing` with each jaaropgaaf. Copy fiscaal loon exactly without subtracting premiums. Check
  multiple employers and retain each *verrekende arbeidskorting* to compare with the table and caps in the credits note.
  Show both for review if payroll is higher.
- Separate payment-year pension (never UPO), SVB AOW, Anw and UWV benefits with gross amounts and withholding per payer.
  AKW is household context only. Follow the credits note for arbeidsinkomen. Check employment at receipt for ordinary ZW
  and for employer supplements to WAZO. Include voluntary ZW and statutory WAZO, counted once. Review disputes.
- Check evidence for at most 500 private km in a company car, first admission, regime, emissions, fuel and catalogue value
  before quoting any bijtelling. Reconcile with payroll. For options check tradability as default tax point and review
  immediate tradability or exercise elections against employer evidence. For RSUs and other awards collect instrument, grant, vesting, delivery, exercise
  and sale events, employer statement, payslip and jaaropgaaf treatment. Never assume vesting alone. Refer unclear
  instruments, foreign payroll or cross-border service periods for review.
- Manually review received partneralimentatie as Box 1 income and substantiate any other income before inclusion. Keep
  unresolved amounts outside totals.

### Freelance work and business

For any freelance, side or business income open [business 2025](reference/business-2025.md) before collecting figures. Settle
per activity whether it is a source of income and whether it is loon, IB entrepreneurship or resultaat uit overige
werkzaamheden (ROW). KvK or VAT status alone is insufficient. The net result enters Box 1 once and Zvw stays a separate
assessment.

### Own home and Box 2

For one ordinary main home use [Box 1 and own home](../nl-tax-shared-resources/knowledge/calculations/box1-own-home.md).
Check occupancy and registration dates, corrected WOZ after bezwaar (valuation 1 January 2024), mortgage purpose, repayment
terms, transitional loans and 31 December 2025 debt. Itemize interest, financing costs and periodic erfpacht, opstal and
beklemming. Use all qualifying costs for Hillen. Only the net balance enters Box 1. Apply tariefsaanpassing once across
gross listed deductions as a separate tax adjustment. For overlapping homes, sale, vacancy or divorce use, collect dates,
listings, occupancy plans and both sets of evidence for review. Ask about
[room or temporary letting](../nl-tax-shared-resources/knowledge/own-home/kamerverhuurvrijstelling.md). Record the note's
facts and maximum for review without changing the balance, moving assets or debt to Box 3 or inventing a field.

Use [Box 2](../nl-tax-shared-resources/knowledge/calculations/box2.md) for aanmerkelijk belang including partner holdings,
gross benefits, direct costs, Dutch withholding and disposals. Deduct sale costs once to reach net proceeds. Apply the
guide's manual-review list to affected figures only, including uncertain ownership or valuation, related-party transfers,
restructuring, informal capital, inheritance, treaties, corporate DGA cases, excess BV borrowing and losses. Keep supported
lines available.

## Box 3 for 2025

Use [Box 3](../nl-tax-shared-resources/knowledge/calculations/box3.md) for the 1 January fictitious calculation. Screen
domestic, foreign and minor children's accounts, green savings and investments, cash, VvE reserves, premiedepots and
third-party balances, portfolios, crypto, property, receivables and qualifying debts individually. Keep disputed categories
outside totals. Flag the dedicated `Cryptobezittingen` checkbox.
**Always ask about Dutch dividend tax withheld under Beleggingen, even if actual return is declined.** Keep Box 2 and foreign
withholding separate.

Explain that supplying *werkelijk rendement* data is optional and does not elect a tax method. An explicit decline
completes the choice with the fictitious result alone. Supplying data lets the portal use the more favourable result.
Compare both when complete, even from typed figures. If requested, collect full-year interest, gross dividends, bare rent, other
receipts, qualifying debt interest and WOZ corrections. For assets whose value change counts, reconcile opening or
acquisition value to closing value or sale proceeds with dates and capital flows. No blanket 31 December bank or debt
balances. Do not deduct ordinary fees or heffingsvrij vermogen from actual return. Keep missing inputs for a requested
comparison open.

## Deductions, credits and partners for 2025

Use [deductions and credits](reference/deductions-credits-2025.md) for lijfrente and AOV premiums, partner maintenance, care
costs, gifts, study remainders, weekend care, travel and every heffingskorting. Show each candidate, exclusion or open
condition with its basis.

Follow [partner allocation](../nl-tax-shared-resources/knowledge/calculations/partner-deductions.md). Check status and
full-year eligibility, reviewing separation, part-year elections and multiple partners. Ask about joint online or separate
filing independently of the allocation choice. Only the partners choose their split.
Compare at least two relevant splits with individual and combined tax, gross-cost adjustment, phase-out of the
algemene heffingskorting and assumptions. Name the lowest evaluated combined tax and split. Other splits or the portal may differ. Require explicit
taxpayer choices (`U`) totalling exactly 100% per divisible item. Leave unchosen splits open. Preserve unchanged choices on
resume while the underlying facts stand. Apply the same ratio to the entire joint Box 3 base and actual return.

## 2026 return

Prepare the whole return, now or after year-end. Follow the topic sections above with 2026 dates and take every figure,
condition and filing fact from the [annual 2026 note](../nl-tax-shared-resources/knowledge/years/2026/annual/preparation.md)
and the 2026 notes it lists, never from a 2025 note. [2026 evidence and entries](reference/evidence-2026.md) says what to
gather and how the field map changes. Apply the expat screen above through the ruling end date in this final transitional
year.

Year-end figures that don't exist yet are ordinary open items: estimate them when asked, labelled as estimates, and replace
them later. Tell the taxpayer once that the 2026 online form isn't open yet, so screen labels can still change, and that the
Box 3 savings and debt percentages are provisional until January 2027. Neither holds up the work.

## Workpack and handoff

Follow [workpack](../nl-tax-shared-resources/reference/workpack.md) for confirmation, the single table and blockers,
[workflow scopes](../nl-tax-shared-resources/reference/workflow-scopes.yaml) for `annual_2025` or `annual_2026` and
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) for consent, delivery, changes and resume. Use the
[field map](reference/annual-field-map.md) for coverage and requested manual steps, with open items first. For a combined request finish annual first
unless asked to switch early, and follow the annual-to-provisional handoff in the workpack files.
