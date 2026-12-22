---
name: nl-tax-international-return
description: "Helps identify and prepare a Dutch migration return (moved to or from the Netherlands during the year; immigratie, emigratie, M-biljet, M-aangifte) or nonresident return (lived abroad all year with Dutch income or assets; buitenlandse belastingplicht, grensarbeider, C-biljet). Maps 2025 figures to official paper-form questions; collects evidence only for 2026. Full-year Dutch residents with foreign income use nl-tax-annual-return; standalone cross-border rule questions go to nl-tax-knowledge."
compatibility: "Requires nl-tax-shared-resources as a sibling folder. Install all six skills together."
argument-hint: "[M|C] [2025|2026 evidence]"
allowed-tools: Read Glob Grep
---

# NL Tax International Return

Prepare the Dutch side of one migration (M) or nonresident (C) income tax return. Apply
[boundaries](../nl-tax-shared-resources/boundaries.md) first. If unavailable, explain how to install
the complete plugin and give no tax figures from memory. Use the
[knowledge index](../nl-tax-shared-resources/knowledge-index.md) for rule questions during
preparation.

## Choose the year and form

- **Deceased taxpayer (F-biljet)** ends preparation: no workpack or file. Answer the heirs' rule
  questions from [return after a death](../nl-tax-shared-resources/knowledge/procedures/return-after-death.md)
  and refer them to the Belastingdienst, an adviser or a notaris for the return.
- A [full-year resident](../nl-tax-annual-return/SKILL.md) stays on the resident route even with
  foreign income. A provisional assessment for migration or nonresidence is outside scope and an
  M/C return cannot change or stop it. For someone abroad all year, link that year's form for people
  living abroad from the [year table](../nl-tax-shared-resources/reference/provisional-tax-years.md).
  After a mid-year move, or to stop it, refer to the BelastingTelefoon Buitenland or an adviser. Handle
  [VAT](../nl-tax-vat/SKILL.md) separately.
- **M** (`migration`) covers immigration or emigration during the year. **C** (`nonresident`) covers
  residence abroad all year with relevant Dutch income or assets. Confirm the basis before choosing. A
  visit, nationality, BRP entry, foreign employer or Dutch account alone cannot establish it.
- **2025** supports preparation through `review_ready` against published paper questions. Use
  [scope and forms](../nl-tax-shared-resources/knowledge/international/scope-and-forms-2025.md) for
  filing, dates, currency, expat choice and conserved income.
- **2026** supports
  [evidence precollection](../nl-tax-shared-resources/knowledge/international/precollection-2026.md)
  only. Keep the blocker `International 2026 form not published` even after year-end. Other years have
  no M/C preparation here.

Apply the [evidence rules](../nl-tax-shared-resources/reference/evidence.md) to all sources.
For a representative, include the
[authorization check](../nl-tax-shared-resources/knowledge/security/machtigen.md) before they act and
in any manual steps.

## Residence and filing basis

Record the reason for filing, any return already filed for this year, invitation or other official
basis, actual filing status, deadline and written extension. The invitation and extension govern
invited returns. Never substitute a resident deadline or voluntary claim window. Flag lost letters,
missing dates or elapsed deadlines for human follow-up. For a self-requested C 2025 return, give both
conflicting dates in the scope note, recommend filing well before the earlier one and flag the
deadline for confirmation. Keep the C interest warning specific to C. Never invent penalties or
calculate or promise interest.

Cover the year with exact country intervals and migration dates. State inclusive/exclusive boundaries,
reconcile gaps and overlaps and record actual residence, domestic-law tax residence and treaty
residence separately, each with its basis. Keep physical presence, home and family ties and
registration evidence distinct from a legal determination.

Name disputed dates, overlapping homes, dual residence or treaty tie-breakers, government postings,
special pensions and exit-tax issues as specific blockers for authority/adviser review. Check whether
a posting changes the form. Continue unaffected work. An assumption cannot establish legal treatment.

## Country and period evidence

Keep worldwide evidence distinct from Dutch-reportable items and from income actually taxed in the
Netherlands. Preserve each group in the single table with any supporting detail in keyed notes.

- Record category, source and residence countries, physical work location, exact period, currency, gross
  amount, separate Dutch and foreign withholding, taxable amount, deductions, relief, treatment and
  provenance.
- Cover wages by where duties were performed (payer country alone is insufficient), pensions, benefits,
  business profit, other work and substantial interests. Obtain actual period figures. Never prorate
  annual pay by days of residence.
- Track assets and linked debts by category, location, ownership share, valuation dates and values,
  acquisition and disposal dates.

For a resident period check the 30%-beschikking, use before 2024, applicable wage periods and end
date, partner treatment and the taxpayer's transitional choice of *partiële buitenlandse
belastingplicht*. Apply the scope note only for the covered period. While unresolved, keep foreign
Box 2 and Box 3 items in worldwide evidence only. For 2026 record the intended choice for review.

Screen **both fictitious and actual Box 3 return evidence** for applicable 2025 M and C periods. Use
only the exact form and explanation for asset scope, valuation, partner conditions and calculations.
Never import resident formulas or generic day or month fractions. Apply full per-person heffingsvrij
vermogen in each applicable computation and scale only where the specific rekenhulp prescribes it.
Keep full-month counts separate from residence dates. Use partner exemptions only when eligible.

### Conversion and reconciliation

For each conversion show original amount and currency, rate and direction, rate date, source,
applicable rule and EUR derivation. Use these rules for 2025 only.

- Use the bank rate on the income or expense date (C uses middenkoers).
- For M Box 3 use the ECB rate on each valuation date (including applicable migration boundaries),
  purchase, sale, payment or dividend receipt date. Use monthly rates only where permitted. For C use
  ECB daily or monthly rates only for foreign-currency loan interest at questions 31–32.
- For the own-home loan specification (M80, C46–47) use the loan start date rate or the permitted DNB
  average per the scope note.

Sum complete sourced components and non-overlapping periods. Reconcile recorded total minus component
sum. Flag unresolved conversions, timing gaps and unexplained differences. Preserve adviser results with
derivation provenance. Never estimate final liability or fill gaps with unsupported relief.

## Conserved income and revisierente in 2025

Screen explicitly and record a sourced answer for **each** applicable event, including exclusions. No
blanket N/A. An unanswered item blocks readiness.

- **Every M, including immigration, and every C** — check pension or lijfrente capital moved to a
  foreign insurer (M95c/e/f in either period), a lijfrente continued with a non-admitted foreign
  insurer after immigration, and any buy-out or breach of conditions. Record claimed revisierente
  exceptions for review using the scope note.
- **Emigration M** — always address M95. At departure check Dutch-accrued pension and lijfrente
  rights, kapitaalverzekering, spaarrekening or beleggingsrecht eigen woning and substantial
  interests. Record type and provider category. Check mergers, splits, company management moves and
  nonresident acquisitions under the scope note.
- **Every C** — also check onward emigration, a substantial interest acquired while nonresident and
  conserved cessation profit. Refer C60 cases to the BelastingTelefoon Buitenland.

Only accept sourced taxpayer/adviser amounts for M94a, M95a–h, C59a and C60a. Never calculate
conserved income, revisierente or the conserverende aanslag. Keep unresolved valuation, treaty basis
and deferral outcomes for review.

## Qualification, deductions and partners

Use [2025 qualification](../nl-tax-shared-resources/knowledge/international/qualification-2025.md) for
qualifying-country intervals and both Dutch-taxed and worldwide measures. Establish every Box 1–3
component, zero, exclusion and treaty treatment under Dutch rules. Use the note's two columns,
adjustments, nonpositive branches, rounding and cap. Show components, unrounded ratio where defined
and displayed percentage. Salary alone is insufficient. The inclusive 90% test establishes only one
condition. The Belastingdienst decides eligibility.

Check pension/low-income exceptions, partner aggregation, UK transition and Belgium, Suriname or Aruba
exceptions separately. Record the inkomensverklaring stage (requested, awaiting foreign certification,
received, sent or unknown), any prior provision, uninterrupted eligibility and renewed authority
request. The human obtains certification and sends required proof under verified instructions. Missing
required proof stays open.

Check own home, pension contributions, personal deductions and credits by residence, qualification and
insurance periods, including equivalent benefits available or claimed in the residence country. Never
grant or deny everything from the percentage. Separate partner eligibility, joint facts and the
taxpayer's explicit allocation (`U`) where allowed.

## Insurance and treaty treatment

Follow [insurance and treaty review](../nl-tax-shared-resources/knowledge/international/insurance-and-treaty-review.md).
Record exact mandatory AOW/Anw/Wlz and voluntary coverage intervals separately, work and foreign
coverage countries and dates, posting, A1 and SVB evidence. Track Dutch Zvw status and the CAK
overseas healthcare contribution separately by period. Residence, withholding, qualification and tax
treaties cannot establish coverage. Flag disputed schemes and mixed-country work for review.

Per group record the asserted taxing right, treaty article and version or other official basis, relief
method and authority or adviser evidence. Leave disputed classification, permanent establishment and
unresolved exemption or credit calculations as named blockers. Never assume a day-count exemption or
credit foreign withholding automatically.

## Deliver the workpack

Open these when saving, resuming or preparing the workpack: the
[workpack contract](../nl-tax-shared-resources/reference/workpack.md),
[workflow scopes](../nl-tax-shared-resources/reference/workflow-scopes.yaml) for
`international_<year>_<form>` with matching `return_form` and file, and
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) for consent, delivery, stale
outputs and resume. Review period coverage,
groups, reconciliations, treatments and proof with the taxpayer before asking them to confirm generation. A missing or
unreviewed required note is an `International source-content review` blocker. Tell the taxpayer which
topic it affects. Research or acceptance cannot change its status.

For **2026** separate dated actuals, estimates and pending statements. Limit arithmetic to evidence
totals and reconciliation. Record pension, lijfrente, home capital insurance and substantial interests
at emigration. Check statement availability and name both sources of the 2026 proof conflict.
Keep proof and deductions open. Never import 2025 formulas,
proof requirements, question numbers or labels, or infer filing availability from a provisional form.

**Drafts** use `## Evidence and checks` with sourced groups and calculations. Withhold entry amounts
and steps. For a steps request on a draft, stale or unconfirmed workpack, list only blockers. No 2026
entry list.

For **2025** use the [field reference and human steps](reference/international-field-map.md) and only
applicable parts of the chosen form.

- M [1–30](reference/international-m-2025-box1-box2.md),
  [31–66](reference/international-m-2025-box3.md),
  [67–108](reference/international-m-2025-deductions-other.md)
- C [1–36](reference/international-c-2025-income-box2-box3.md),
  [37–72](reference/international-c-2025-world-deductions-other.md)

Only a confirmed, current `review_ready` 2025 workpack supports entry steps. Deliver both in one turn
when explicitly requested together after review.
