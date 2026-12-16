# Rule note: Evidence checklist for annual return 2025

source_ids: bd_annual_data_checklist_2025, bd_jaaropgaaf_fields_2025, bd_woz_value_annual_2025, bd_joint_filing_2025
workflow: annual_return
tax_year: 2025
status: active
last_reviewed: "2026-07-16"
review_status: reviewed
review_basis: agent_verified
last_agent_verified: "2026-12-11"

## Rule

Before preparing a workpack for the 2025 annual return (aangifte inkomstenbelasting), confirm that the taxpayer has considered all relevant evidence categories. This is a **completeness checklist, not an upload list**. A `required` heading means the facts must be accounted for when that section applies; it does not mean every document must be uploaded to the agent or attached to the return. The taxpayer may provide a value in chat, verify a VIA pre-fill, or keep a document locally for portal review. Items marked as conditional apply only when the taxpayer's situation includes that category.

These are reference notes for workpack preparation -- not final tax advice.

## Personal details (persoonsgegevens) -- required

- BSN (burgerservicenummer): do NOT collect the BSN itself; only confirm the taxpayer has it available for the official portal. The BSN is entered directly into Mijn Belastingdienst, never stored in a workpack.
- Date of birth (geboortedatum): needed to determine AOW-age status, which affects tax rates and credits.
- Fiscal partner status (fiscaal partnerschap): confirm whether the taxpayer had a fiscal partner on 31 December 2025 or qualifies as fiscal partner for part of the year. This affects allocation of income, deductions, and box 3 assets.
- Address and residence history: confirm Dutch tax residency for the full year 2025, or note partial residency dates.

## Income from employment and benefits (inkomen uit werk en uitkeringen) -- required

- Jaaropgaaf (annual salary statement) from each employer: copy the amount
  labelled **loon** or **fiscaal loon** exactly and collect the loonheffing.
  Never subtract employee-insurance premiums or other year-statement lines.
  Any arbeidskorting shown is not the taxable-loon basis or a separate
  workpack field, but record it: `credits.md` explains when the Belastingdienst
  takes over a higher arbeidskorting applied by the employer.
- For pension received in 2025, request the **payment-year pension statement**
  (pensioenuitkering jaaroverzicht) showing gross taxable pension and tax
  withheld. A UPO is **accrual or projection context only**; it is not evidence
  of pension payments or withholding for the return year.
- Benefit statements from UWV: for WW (unemployment), WIA/WAO (disability), ZW (sickness). The UWV jaaropgaaf shows amounts and withholdings.
- Benefit statements from SVB: for AOW (state pension) and Anw (survivor
  pension), use the payment-year statement. AKW (child benefit) is **not taxable box 1 income**; collect it only when useful for household context, not as a
  taxable-income statement.
- Freelance / self-employment income records (winst uit onderneming): profit and loss statement, balance sheet, hours administration for zelfstandigenaftrek (requires 1,225+ hours). Relevant for IB-ondernemers.
- Income from other activities (resultaat uit overige werkzaamheden): e.g., freelance work not qualifying as onderneming, board member fees.

## Own home (eigen woning) -- conditional

- WOZ-beschikking (WOZ value notice): for the 2025 return, use the
  municipality's WOZ value with **waardepeildatum 1 January 2024** and compare it
  with the VIA pre-fill.
- Mortgage annual statement (jaaroverzicht hypotheek): from the mortgage lender, showing total interest paid, principal repaid, and outstanding balance as of 31 December 2025.
- Mortgage interest paid (hypotheekrente betaald): total deductible interest for the year. Verify the mortgage qualifies for deduction (annuitair or lineair for post-2013 mortgages).
- Eigenwoningforfait: calculated as a percentage of WOZ-waarde. See own-home.md for the applicable percentages.
- Details of any second home or rental property (these go to box 3, not box 1).

## Savings and investments (sparen en beleggen / box 3) -- conditional

- Bank statements or annual overviews showing the balance on 1 January 2025
  for the fictitious Box 3 method and actual interest received during 2025 if
  the taxpayer supplies actual-return data. Do not require a 31 December bank
  balance for an ordinary savings/current/deposit account merely for the
  actual-return comparison.
- Investment portfolio year-end statements (eindejaarsoverzicht beleggingen): showing market value of stocks, bonds, mutual funds as of 1 January and 31 December 2025.
- Crypto holdings: market value of cryptocurrency holdings as of 1 January and 31 December 2025. The Belastingdienst treats crypto as overige bezittingen in box 3.
- Other assets: second homes, loans to others (vorderingen), participations not qualifying for box 2.
- Debts (schulden): qualifying outstanding debts as of 1 January 2025 for the
  fictitious method and interest paid during 2025 if actual-return data is
  supplied. Note the threshold (drempel) below which debts are not deductible.

## Deductions (aftrekposten) -- conditional

- Healthcare costs (specifieke zorgkosten): receipts and summaries for
  potentially qualifying costs not reimbursed by insurance. Wheelchair: not
  deductible; scooters and home modifications are also excluded. Inventory the
  evidence without calculating the threshold or multiplier unless a complete
  reviewed table and all inputs are present.
- Gifts (giften): receipts or bank statements for donations to ANBI-registered institutions (Algemeen Nut Beogende Instelling). Distinguish between periodic gifts (periodieke giften via notarial deed or written agreement) and incidental gifts (with threshold).
- Study costs (studiekosten / scholingsuitgaven): ordinary costs paid in 2025
  are not deductible. Screen only the narrow exception for a **pre-1 July 2015
  DUO prestatiebeurs** whose diploma period expired and which DUO definitively
  did not convert into a gift. If raised, collect the DUO decision, covered
  study periods, education level, and prestatiebeurs amount for manual review.
- Alimentatie (maintenance payments): collect payment proof and the facts or
  instrument supporting the obligation. Qualifying partner maintenance can
  arise from a court order, agreement, deed, or an urgent moral obligation that
  can be enforced in court. Kinderalimentatie is not deductible; unresolved
  enforceability remains manual review.
- Alimentatie received: jaaropgaaf of alimentatie received (this is taxable income in box 1).
- Lijfrentepremie (annuity premium): annual statement from the insurer or bank showing premiums paid. Needed for jaarruimte/reserveringsruimte calculation.

## Other situations -- conditional

- Foreign income declarations: income earned outside the Netherlands. Needed to determine whether double-taxation relief (voorkoming dubbele belasting) applies. Collect foreign tax statements.
- Capital insurance policies (kapitaalverzekeringen): policies taken before 2001 may have transitional rules (overgangsrecht). Collect policy details and current value.
- Box 2 income: dividends or capital gains from substantial holdings (aanmerkelijk belang, ownership >= 5% in a BV). Collect dividend statements and transaction records.
- Green investments (groene beleggingen): qualifying green investment certificates for potential vrijstelling in box 3.

## Notes

- The VIA (vooringevulde aangifte) will pre-fill many of these items, but the taxpayer must verify all pre-filled data against source documents. VIA data can be incomplete or delayed.
- For fiscal partners, account for relevant evidence for both partners. Filing
  together online is optional; partners can file separately. If separate, each
  signs the own return and, where allocation is legally available, shared
  entries must remain consistent across both returns and total no more than
  100%. Keep part-year/separation eligibility as a manual review question.

## Official sources

- `bd_annual_data_checklist_2025` — Deze gegevens hebt u nodig bij het invullen van uw belastingaangifte: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/welke_gegevens_heb_ik_nodig_voor_mijn_belastingaangifte
- `bd_jaaropgaaf_fields_2025` — Wat staat er in een jaaropgaaf?: https://www.belastingdienst.nl/wps/wcm/connect/nl/jongeren/content/wat-staat-er-in-een-jaaropgaaf
- `bd_woz_value_annual_2025` — Fiscale informatie 2025 — Eigen woning en restschuld vroegere eigen woning: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/eigen_woning_en_restschuld_vroegere
- `bd_joint_filing_2025` — Hoe kan ik samen met mijn partner aangifte doen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/samen-met-mijn-partner-aangifte-doen
