# Provisional assessment field reference

## Contents

- Published 2027 screen headings
- Key Differences from Annual Return
- Personal Data (Persoonsgegevens)
- Income Estimates (Geschat inkomen) — Box 1
- Own Home Estimates (Geschatte eigen woning)
- Box 2 Estimates (Geschat aanmerkelijk belang)
- Box 3 Estimates (Geschat vermogen) — Fictitious Return ONLY
- Partner Allocation Estimates
- Deduction Estimates (Geschatte aftrekposten)
- Fields NOT Present in Provisional

Use the active column of `../../nl-tax-shared-resources/reference/provisional-tax-years.md`.
The field IDs below are internal. Dutch labels and placements in the inventory
are descriptive unless supported by the year's guidance. Omit prefilled
personal rows. Flag uncertain placement for the taxpayer to verify. Never
invent a portal field or an amount for an unsupported component.

The 2026 inventory was reviewed on 6 July 2026 using
`bd_provisional_request_2026`, `bd_box3_2026_provisional`, `bd_provisional_rates_2026`,
`bd_eigenwoningforfait_2025_2026` and `bd_hypotheekrenteaftrek_conditions`.

## Published 2027 screen headings

Agent check on 19 December 2026 against
[Belastingdienst change guidance](https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen)
(`bd_provisional_review_2027` in
`../../nl-tax-shared-resources/knowledge/years/2027/provisional/review-flow.md`).
These headings establish destinations only. They do not verify individual
control labels or every row of the 2026 inventory.

| Topic | Published Dutch destination |
|---|---|
| Home purchase | Woningen en andere onroerende zaken |
| Mortgage debt (1 Jan, 31 Dec, original principal) and financing costs | Hypotheken en andere schulden (`hypdlwrde0101.htm`, `hypdlwrde3112.htm`, `hypovkhfd.htm`, `hypdoelfinkos.htm`) |
| Mortgage interest changes | Hypotheken en andere schulden |
| Salary (gross pay; portal computes loonheffing; override via *Zelf loonheffing berekenen* if needed) | Inkomsten uit loondienst (`inkwerknlloon.htm`, `zelf_loonheffing_berekenen.htm`, `brklhsoort.htm`) |
| Box 3 Dutch dividend tax withheld | Beleggingen (`bnblbelgrktbuitbel.htm`) |
| Business profit | Winst uit onderneming |
| Pension or benefits | Pensioen en andere uitkeringen |

---

## Key Differences from Annual Return

1. **Amounts are estimates or explicit baselines** -- evidence can support a
   projection, but every current amount remains a taxpayer-reviewed {year}
   estimate; a carried beschikking amount stays labeled `from-baseline`.
2. **Fewer detail fields** -- the provisional form asks for totals, not breakdowns per employer or per account.
3. **Box 3 explanatory note only** -- use this note and no input fields: "Werkelijk rendement is not part of provisional {year}."
4. **Dates differ by section** -- Box 3 assets and qualifying debts use
   peildatum 1 January {year}; the own-home WOZ value uses peildatum
   **1 January {woz_year}**.
5. **Prior-year facts are only baselines** -- evidence may support a
   forward-looking estimate, but do not copy a prior-year amount as if it were
   a {year} actual or unchanged forecast without taxpayer review.

---

## Personal Data (Persoonsgegevens)

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `personal.bsn` | BSN (burgerservicenummer) | Citizen service number | Persoonsgegevens | required | Pre-filled by the portal; NOT manually entered; do NOT store |
| `personal.adres` | Adres | Address | Persoonsgegevens | required | Pre-filled after login |

### Notes on personal data
- BSN is not a field the taxpayer enters. Omit it from the map entirely — it is not a data-entry field.
- Address is pre-filled after login. Omit it from both `fields` and `missing_fields`; `FM-REFERENCE-COVERAGE` treats it as coverage-exempt.
- The provisional form has minimal personal data fields compared to the annual return.

---

## Income Estimates (Geschat inkomen) — Box 1

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `box1.geschat_loon` | Geschat inkomen uit werk | Estimated employment income | Box 1 — Inkomen | conditional | Estimate based on current salary / `jaaropgaaf` prior year |
| `box1.geschat_pensioen` | Geschat pensioen | Estimated pension income | Box 1 — Inkomen | conditional | Estimate based on pension statements |
| `box1.geschatte_uitkeringen` | Geschatte uitkeringen | Estimated benefits | Box 1 — Inkomen | conditional | Estimate based on current benefit level |
| `box1.geschat_overig_inkomen` | Geschat overig inkomen | Estimated other income | Box 1 — Inkomen | conditional | Estimate / user-provided |
| `onderneming.geschatte_winst` | Geschatte winst uit onderneming | Expected profit from enterprise | Winst uit onderneming | conditional | Sourced, user-reviewed estimate / baseline; manual review required |

### Notes on income estimates
- These are the taxpayer's best estimates for the full year {year}. They may be based on current employment contracts, recent jaaropgaven, or known upcoming changes.
- The portal asks for total amounts, not per-employer breakdowns.
- **Business profit forecast:** use only `onderneming.geschatte_winst` for a
  sourced, user-reviewed full-year forecast in the `Winst uit onderneming`
  section. Set `manual_review_required: true`. Never substitute a generic
  other-income field and never add annual deductions, Zvw, cessation
  profit, or final tax. Preserve it in the workpack's Box 1 rollup and change
  delta even though the field map keeps it as its own portal section.
- **What that one figure means.** The form asks for the profit the taxpayer
  expects to earn as ondernemer in {year}, taken **before** the ondernemersaftrek
  and **before** the mkb-winstvrijstelling, **excluding** the btw payable and
  the btw reclaimable, and entered with a **minus sign** when a loss is
  expected. `../../nl-tax-shared-resources/knowledge/years/{year}/provisional/winst-provisional-{year}.md`
  is canonical for this semantic; never restate it from memory. An estimate that
  has already been reduced by an ondernemersfaciliteit is too low, because the
  portal applies those itself. There is exactly one business figure on the form:
  do not widen the field, do not split it per onderneming, and do not emit any
  other `onderneming.*` field. Ask for the figure rather than deriving it, and
  record a missing forecast as an open question instead of entering a zero.
- **A separate voorlopige aanslag Zvw exists.** An ondernemer normally receives
  two assessments: one for the inkomstenbelasting and premie
  volksverzekeringen, and another for the inkomensafhankelijke bijdrage
  Zorgverzekeringswet. They are separate documents with separate change routes.
  No reviewed source establishes whether a change to the income-tax voorlopige
  aanslag is coupled to the Zvw assessment, so raise this and require the
  taxpayer to check the Zvw assessment separately. Carry any resulting change as
  its own human-only action in the workpack: **you (the taxpayer) or an authorized
  human** change that assessment through its own route. It is never mapped: the
  income-tax field map MUST contain no Zvw field or value, including no Zvw
  `field_id`, label, note, amount, baseline, estimate, or manual-entry row.
  `../../nl-tax-shared-resources/knowledge/years/{year}/provisional/zvw-provisional-{year}.md` is
  canonical; its payment terms and timing are not established there, so route a
  timing question to manual review rather than reusing the income-tax dates.
- If the taxpayer reaches AOW age during {year}, preserve the reviewed transition
  month in the workpack and use the live portal result for affected rates and
  credits. Do not select a whole-year table from a legacy yes/no AOW flag.
- Alleenstaandeouderenkorting concerns entitlement to an AOW pension for a
  single person; never infer it from children or single-parent status.

---

## Own Home Estimates (Geschatte eigen woning)

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `eigenwoning.geschatte_woz_waarde` | WOZ-waarde met peildatum 1 januari {woz_year} | Own-home WOZ value with reference date 1 Jan {woz_year} | Woningen en andere onroerende zaken | conditional | {year} `woz_beschikking` or reviewed estimate for a {year} purchase |
| `eigenwoning.eigenwoningschuld_0101` | (Hypotheek)schuld op 1 januari {year} | Mortgage debt on 1 January {year} | Hypotheken en andere schulden | conditional | Mortgage statement / loan contract (`hypdlwrde0101.htm`; EUR 0 if bought during {year}) |
| `eigenwoning.eigenwoningschuld_3112` | (Hypotheek)schuld op 31 december {year} | Mortgage debt on 31 December {year} | Hypotheken en andere schulden | conditional | Mortgage contract / repayment schedule (`hypdlwrde3112.htm`) |
| `eigenwoning.oorspronkelijke_hoofdsom` | Oorspronkelijke hoofdsom (en ingangsdatum) | Original loan principal (and start date) | Hypotheken en andere schulden | conditional | Mortgage offer / deed (`hypovkhfd.htm`) |
| `eigenwoning.geschatte_hypotheekrente` | Geschatte hypotheekrente | Estimated mortgage interest | Hypotheken en andere schulden | conditional | Current mortgage terms / `hypotheek_jaaroverzicht` |
| `eigenwoning.geschatte_financieringskosten` | Geschatte financieringskosten | Estimated deductible financing costs (advice, valuation, NHG, mortgage deed notary) | Hypotheken en andere schulden | conditional | Mortgage quote / notary estimate (`hypdoelfinkos.htm`) |

### Notes on own-home estimates
- Live 2027 provisional form help confirms the mortgage-debt and financing-cost
  fields under **Hypotheken en andere schulden**: debt on 1 January
  (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdlwrde0101.htm`),
  debt on 31 December
  (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdlwrde3112.htm`),
  original loan principal
  (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypovkhfd.htm`),
  and qualifying financing costs
  (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdoelfinkos.htm`).
- Use the WOZ value with peildatum 1 January {woz_year}, normally shown on the
  municipal WOZ-beschikking issued in early {year}. For a {year} purchase without
  that value, retain a reviewed estimate and manual-review note; do not carry
  the Box 3 peildatum into the own-home section.
- Mortgage interest estimate is typically the annual interest based on current mortgage terms (for a mid-year purchase, interest for the months owned in {year}).
- The workpack must preserve eigenwoningforfait (pro-rated for a mid-year purchase), qualifying financing costs,
  periodic erfpacht/opstal/beklemming, total deductible own-home costs, any
  Hillen deduction, and `box1_own_home_balance` separately. Exclude non-deductible purchase costs (such as transfer tax or the deed of transfer / *leveringsakte*).

---

## Box 2 Estimates (Geschat aanmerkelijk belang)

All Box 2 values in a provisional {year} field map are estimates or from-baseline values. Do not present them as annual actuals.

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `box2.geschatte_reguliere_voordelen` | Geschatte reguliere voordelen | Estimated regular benefits | Box 2 — Aanmerkelijk belang | conditional | Estimate / prior-year dividend / baseline |
| `box2.geschatte_vervreemdingsvoordelen` | Geschatte vervreemdingsvoordelen | Estimated disposal benefits | Box 2 — Aanmerkelijk belang | conditional | Estimate / planned share sale / baseline |
| `box2.geschatte_kosten` | Geschatte kosten Box 2 | Estimated Box 2 costs | Box 2 — Aanmerkelijk belang | optional | Estimate / baseline |
| `box2.geschatte_ingehouden_dividendbelasting` | Geschatte ingehouden dividendbelasting | Estimated dividend withholding tax | Box 2 — Te verrekenen belasting | conditional | Estimate / dividend statement / baseline |
| `box2.geschat_fictief_regulier_voordeel_bv_lening` | Geschat fictief regulier voordeel bovenmatige lening BV | Estimated fictitious regular benefit for BV lending | Box 2 — Aanmerkelijk belang | conditional | Estimate / loan statement / manual review |

### Notes on box 2 estimates
- Regular benefits include dividends.
- Disposal benefits include estimated share-sale profit.
- Route valuation disputes, informal capital, non-arm's-length transfers, restructurings, treaty/nonresident issues, emigration, death, and corporate-tax-heavy DGA cases to manual review or unsupported.
- Fiscal-partner allocation uses `partner.verdeling_box2_inkomen` and should total 100% when applicable.

---

## Box 3 Estimates (Geschat vermogen) — Fictitious Return ONLY

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `box3.geschatte_banktegoeden` | Geschatte banktegoeden op 1 januari {year} | Estimated bank balances on 1 Jan {year} | Box 3 — Bezittingen | conditional | Recent bank statements / estimate |
| `box3.geschatte_overige_bezittingen` | Geschatte overige bezittingen op 1 januari {year} | Estimated other assets on 1 Jan {year} | Box 3 — Bezittingen | conditional | Recent portfolio / estimate |
| `box3.geschatte_groene_beleggingen_spaartegoeden` | Geschatte groene beleggingen en groene spaartegoeden | Estimated green investments and green savings | Box 3 — Vrijstellingen | optional | Recent green fund / bank statements |
| `box3.geschat_contant_geld` | Geschat contant geld en cadeaubonnen | Estimated cash and gift cards | Box 3 — Bezittingen | optional | User estimate |
| `box3.geschatte_schulden` | Geschatte kwalificerende schulden op 1 januari {year} | Estimated qualifying Box 3 debts on 1 Jan {year} | Box 3 — Schulden | conditional | Accepted rows after official debt inclusion/exclusion screen; unresolved rows require manual review |
| `box3.geschatte_ingehouden_dividendbelasting` | Geschatte ingehouden Nederlandse dividendbelasting (Box 3) | Estimated Dutch dividend tax withheld on Box 3 investments | Beleggingen | conditional | Dividend statement / broker estimate (`va2027/invulhulp/bnblbelgrktbuitbel.htm`; Dutch dividend tax only, separate from Box 2 *Aanmerkelijk belang*) |

### Box 3 note

Use only this explanatory note: "Werkelijk rendement is not part of provisional {year}."

Never add provisional field IDs or labels for werkelijk-rendement inputs, calculations, or method choices.

### Notes on box 3 estimates
- Peildatum for the provisional {year} is 1 January {year}.
- Only the fictitious return method (forfaitair rendement) applies. The portal computes the fictitious return from the asset estimates.
- The heffingsvrij vermogen is applied automatically by the portal.
- Green investments/savings and cash must be identifiable separately because exemptions can change the amount included in banktegoeden or overige bezittingen.
- A debt does not qualify merely because it is not an own-home mortgage. Record
  type and purpose, exclude Box 1/2 debts and published exclusions, and do not
  map unresolved debt into the accepted total.
- Calculation checks use the active year's Box 3 note. Keep calculated
  returns and review-only estimates out of entry amounts.

---

## Partner Allocation Estimates

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `partner.verdeling_box2_inkomen` | Geschatte verdeling Box 2 inkomen | Estimated Box 2 income allocation | Partner | conditional | Explicit taxpayer choice (`user_chat`) |
| `partner.verdeling_box3_grondslag` | Verdeling grondslag sparen en beleggen | Box 3 base allocation | Partner | conditional | Explicit taxpayer choice (`user_chat`) |
| `partner.verdeling_eigenwoning_saldo` | Verdeling saldo eigen woning | Own-home balance allocation | Partner | conditional | Explicit taxpayer choice (`user_chat`) |
| `partner.verdeling_aftrekposten` | Verdeling aftrekposten | Deduction allocation | Partner | conditional | Explicit taxpayer choice (`user_chat`) |

### Notes on partner allocation estimates
- If there is a fiscal partner and the provisional form asks for allocation, map the allocation of the joint grondslag sparen en beleggen, not individual assets or debts.
- Only map an allocation after the taxpayer explicitly confirms that choice in
  the current conversation. Record it with `source.type: user_chat`, the
  taxpayer's quote, `stated_at`, and `manual_review_required: true`. A baseline,
  calculated scenario, or assistant-generated comparison cannot select it; keep
  the field unresolved otherwise.
- Confirmed allocation values are provisional cash-flow inputs. The taxpayer
  chooses the final allocation again in the annual {year} return.
- Confirmed Box 2 allocation values must total 100% when shown for fiscal partners.

---

## Deduction Estimates (Geschatte aftrekposten)

| field_id | Label (NL) | Label (EN) | Section | Required | Evidence Type |
|---|---|---|---|---|---|
| `aftrek.geschatte_alimentatie` | Geschatte alimentatie | Estimated alimony paid | Aftrekposten | conditional | Current alimony arrangement / estimate |
| `aftrek.geschatte_aftrekposten` | Geschatte overige aftrekposten | Estimated other deductions | Aftrekposten | conditional | Estimate based on prior year / current situation |

### Notes on deduction estimates
- The provisional form has fewer deduction fields than the annual return.
- Detailed breakdowns (zorgkosten, giften, lijfrentepremie) are typically combined into a single estimated deductions field or a small number of summary fields.
- Zorgkosten thresholds and lijfrente limits require manual review unless exact reviewed sources and all required inputs are available.
- The taxpayer should estimate conservatively to avoid underpayment.

---

## Fields NOT Present in Provisional

The following annual return fields have no equivalent in the provisional assessment:

| Annual field_id | Reason not in provisional |
|---|---|
| `box3.werkelijk_rendement_*` | Werkelijk rendement is not part of provisional {year} |
| `onderneming.*` other than `onderneming.geschatte_winst` | Only the dedicated expected-profit forecast is supported in provisional {year} |
| `onderneming.zelfstandigenaftrek` / `onderneming.startersaftrek` / `onderneming.ondernemersaftrek_totaal` / `onderneming.mkb_winstvrijstelling` / `onderneming.kleinschaligheidsinvesteringsaftrek` | Entrepreneur deductions are never entered or computed in a provisional workpack; the Belastingdienst applies them itself |
| `aftrek.zorgkosten` | Rolled into general estimated deductions |
| `aftrek.giften_anbi` | Rolled into general estimated deductions |
| `aftrek.giften_cultureel` | Rolled into general estimated deductions |
| `aftrek.lijfrentepremie` | Rolled into general estimated deductions |
| `box1.loonheffing` | Not a standard input field next to salary: *"Inkomsten uit loondienst"* asks for gross pay only (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/inkwerknlloon.htm`). The portal computes `loonheffing` from entered income and shows it in the overview (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/brklhsoort.htm`). Instruct the taxpayer to compare the overview's `loonheffing` against their payslip/HR estimate and use **"Zelf loonheffing berekenen"** (`https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/va/zelf_loonheffing_berekenen.htm`) only if it differs. |
