# Rule note: Box 3 for the voorlopige aanslag 2026 -- fictitious return only

source_ids: bd_box3_2026_provisional, bd_fisin_box3_assets_debts_2026
workflow: provisional_assessment
tax_year: 2026
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Actual-return boundary
- Reference date (peildatum)
- Heffingsvrij vermogen (tax-free allowance) 2026
- Drempel schulden
- Asset categories and fictitious return percentages
- Box 3 tax rate 2026
- Calculation method for provisional assessment
- Partner allocation
- Developer instruction
- Common failure
- Official sources

## Rule

For the 2026 voorlopige aanslag, box 3 is calculated using ONLY the fictitious return method (forfaitair rendement).

Use only this explanatory note: "Werkelijk rendement is not part of provisional 2026."

## Actual-return boundary

Reject any field, input prompt, calculation, or method-choice wording that tries
to use werkelijk rendement in this provisional workflow.

## Reference date (peildatum)

The peildatum for the 2026 provisional assessment is **1 January 2026**. Value
assets and candidate debts at this date, then apply the debt
inclusion/exclusion screen before any debt enters the Box 3 total.

## Heffingsvrij vermogen (tax-free allowance) 2026

- Single taxpayer: EUR 59,357
- Fiscal partners (combined): EUR 118,714

The heffingsvrij vermogen is deducted from the rendementsgrondslag to determine the grondslag sparen en beleggen.

## Drempel schulden

- Single taxpayer: EUR 3,800
- Fiscal partners (combined): EUR 7,600

Only the amount of accepted qualifying Box 3 debts above this threshold is
treated as aftrekbare schulden.

## Asset categories and fictitious return percentages

Three categories determine the belastbaar rendement for the provisional assessment:

### Categorie I -- Banktegoeden (savings and bank deposits)

- Includes: savings accounts, current accounts, deposits, term deposits
- Includes contant geld only for the amount above the cash exemption, and includes the non-exempt part of green savings.
- Fictitious return percentage for 2026 provisional: **1.28%**

### Categorie II -- Overige bezittingen (other assets)

- Includes: investments, listed and unlisted securities, crypto-assets, real estate (not being own home), receivables (vorderingen), rights to periodic payments, other assets
- Includes only the non-exempt part of green investments. The 2026 green-investment exemption shown in the official box 3 example is EUR 26,715 per person / EUR 53,430 for fiscal partners.
- Fictitious return percentage for 2026 provisional: **6.00%**

**Funeral insurance (2026):** a capital insurance that pays only on death,
such as an uitvaartverzekering, of the person, partner or a relative is not
reported when the maximum insured capital is at most EUR 8,904 per insured. A
policy above that counts, unless all such policies together are worth at most
EUR 8,904.

### Categorie III -- Schulden (debts)

- Include only debts that pass the official Box 3 debt screen. Examples may
  include consumer debt, a negative bank balance, financing for investments or
  a second home, and a mortgage debt that is not deductible in Box 1.
- Exclude debts that belong in Box 1 or Box 2 and other published exclusions,
  including most Dutch tax debts. Inheritance-tax debt is a published example
  that can belong in Box 3, so a generic `tax debt` label is not enough.
- Do not infer qualification merely because a debt is not an own-home
  mortgage. Record the debt type and purpose, check it against the official
  list, and keep an unresolved row out of accepted totals as `manual_review`.
- Fictitious return percentage for 2026 provisional: **2.70%**

## Box 3 tax rate 2026

- Box 3 tax rate: **36%**
- Applied to the calculated fictitious return (forfaitair rendement)

The percentages for banktegoeden and schulden are provisional for the 2026 provisional assessment and are expected to be finalized for the definitive 2026 annual assessment. The percentage for overige bezittingen is fixed for this provisional calculation.

## Calculation method for provisional assessment

1. **Bereken het belastbaar rendement**
   - Banktegoeden * 1.28%
   - Overige bezittingen * 6.00%
   - Aftrekbare schulden * 2.70%, subtracted from the asset returns
   - Aftrekbare schulden = max(0, total accepted qualifying Box 3 debts minus the debt threshold)
   - If the resulting belastbaar rendement is negative, set it to EUR 0 (art. 5.2 lid 2 Wet IB 2001 / Overbruggingswet box 3): fictitious Box 3 income and tax are EUR 0 and cannot be negative
2. **Bereken de rendementsgrondslag**
   - Rendementsgrondslag = banktegoeden + overige bezittingen - aftrekbare schulden
3. **Bereken de grondslag sparen en beleggen**
   - Grondslag sparen en beleggen = rendementsgrondslag - heffingsvrij vermogen
   - If the result is negative or zero, use EUR 0 and no box 3 tax is due
4. **Bereken het aandeel in de rendementsgrondslag**
   - Aandeel = taxpayer's share of the grondslag sparen en beleggen divided by
     the rendementsgrondslag, times 100.
   - **Prose vs worked-example convention:** The published 2026 page is
     internally inconsistent: the general step says to round to 3 decimals,
     while its worked examples say *"Rond af op 2 decimalen"* and **truncate
     (cut)** to 2 decimals (e.g. `90,643 ÷ 150,000 × 100 = 60.428%` is shown as
     **60.42%**, alongside **10.42%** and **81.94%**). Follow the worked-example
     truncation to 2 decimals for review estimates (recording the convention
     used), and note that the live Mijn Belastingdienst calculation and
     resulting beschikking remain authoritative.
5. **Bereken het voordeel uit sparen en beleggen**
   - Voordeel uit sparen en beleggen = belastbaar rendement * (truncated percentage / 100)
6. **Bereken het belastbaar inkomen uit sparen en beleggen en de belasting**
   - Subtract any remaining persoonsgebonden aftrek not absorbed in Box 1 (statutory order Box 1 → Box 3 → Box 2, art. 6.2 Wet IB 2001) once, floored at EUR 0: `belastbaar inkomen uit sparen en beleggen = max(0, voordeel uit sparen en beleggen - remaining persoonsgebonden aftrek)`. Any still-unused remainder passes to Box 2.
   - Direct Box 3 tax = belastbaar inkomen uit sparen en beleggen * 36%
   - **Downstream effect on `algemene heffingskorting`:** Box 3 income raises
     `verzamelinkomen`. When `verzamelinkomen` falls in the 2026 AHK phase-out
     range (**EUR 29,736 to EUR 78,426**), each euro of Box 3 income also
     reduces the general tax credit by **6.398%** (below AOW age; see
     `rates-and-credits.md`). When answering how much Box 3 costs in total, show
     both the 36% direct Box 3 tax and the lower general tax credit.

## Partner allocation

When taxpayers qualify as fiscal partners:

- The joint grondslag sparen en beleggen can be freely allocated between partners
- Any split from 0% to 100% is permitted, as long as the allocation of the joint grondslag totals 100%
- Partners should review allocation scenarios for the lowest combined result after all tax and credit effects
- The allocation applies to the joint box 3 base, not per individual asset or debt
- Both partners must use the same allocation ratio

## Developer instruction

When building the workpack for box 3 in the voorlopige aanslag 2026:

1. Collect the value of all assets and candidate debts per category on
   peildatum 1 January 2026; accept a debt into Box 3 totals only after the
   official inclusion/exclusion screen, and keep unresolved debts under manual
   review
2. Use ONLY the fictitious return method
3. If the user asks about actual return (werkelijk rendement), respond with the canonical redirect: "Werkelijk rendement is not part of the 2026 voorlopige aanslag. It may become relevant when filing the annual 2026 return in 2027." (The shorter in-workpack note — "Werkelijk rendement is not part of provisional 2026." — stays as the explanatory line written into the workpack; see line 14 above.)
4. Separately identify green investments/savings and cash amounts because exemptions can change what is included in banktegoeden or overige bezittingen
5. Calculate aftrekbare schulden after the debt threshold using accepted
   qualifying Box 3 debts only
6. Calculate belastbaar rendement, rendementsgrondslag, grondslag sparen en beleggen, aandeel in de rendementsgrondslag, box 3 income, and tax
7. If fiscal partners are present, compute allocation scenarios for the joint grondslag sparen en beleggen
8. Present the full breakdown using the official step names above
9. Mark the output as a provisional-assessment estimate; where the internal
   rounding inconsistency could change the display, state that the live portal
   and resulting beschikking control

## Common failure

Do not treat every non-own-home debt as a Box 3 debt. Apply the official
inclusion/exclusion screen first; unresolved debts stay out of accepted totals
and require manual review. Then subtract the debt threshold and use only
aftrekbare schulden in the return and rendementsgrondslag calculations.

Do not apply the heffingsvrij vermogen before calculating the belastbaar rendement. The heffingsvrij vermogen is only deducted to determine the grondslag sparen en beleggen.

Reject werkelijk-rendement inputs, fields, calculations, and method choices in the provisional flow.

Do not canonize 3-decimal or 2-decimal display rounding from the internally
inconsistent publication. Use estimates for review and defer to the live portal
and beschikking.

Do not allocate individual assets or debts between fiscal partners for the fictitious calculation. Allocate the joint grondslag sparen en beleggen.

## Official sources

- `bd_box3_2026_provisional` — Hoe is het box 3-inkomen op mijn voorlopige aanslag 2026 berekend?: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2026
- `bd_fisin_box3_assets_debts_2026` — Fiscale Informatie 2026 — Bezittingen en schulden box 3: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/bezittingen_en_schulden_box_3_
