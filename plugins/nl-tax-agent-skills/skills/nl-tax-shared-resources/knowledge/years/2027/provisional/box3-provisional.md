# Rule note: Box 3 for the voorlopige aanslag 2027 -- fictitious return only

source_ids: bd_box3_2027_provisional, bd_provisional_rates_2027, bd_fisin_box3_assets_debts_2027, bd_fisin_2027_belastingberekening
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Allowance conflict, thresholds, two-decimal share and worked examples.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.
The source conflicts this note names were rechecked on 17 December 2026 and
were unchanged on the official pages.

## Contents

- Rule
- Actual-return boundary
- Reference date (peildatum)
- Heffingsvrij vermogen (tax-free allowance) 2027
- Drempel schulden
- Asset categories and fictitious return percentages
- Box 3 tax rate 2027
- Calculation method for provisional assessment
- Partner allocation
- Developer instruction
- Common failure
- Official sources

## Rule

For the 2027 voorlopige aanslag, box 3 is calculated using ONLY the fictitious
return method (forfaitair rendement). The official page states that the
voorlopige aanslag cannot use werkelijk rendement because it is only known
after the year ends.

Use only this explanatory note: "Werkelijk rendement is not part of provisional 2027."

## Actual-return boundary

Reject any field, input prompt, calculation, or method-choice wording that tries
to use werkelijk rendement in this provisional workflow. If the user asks, say:
"Werkelijk rendement may become relevant when filing the annual 2027 return in
2028."

## Reference date (peildatum)

The peildatum for the 2027 provisional assessment is **1 January 2027**. Value
assets and candidate debts at this date, then apply the debt
inclusion/exclusion screen before any debt enters the Box 3 total. A request
made before 1 January 2027 uses the taxpayer's estimate of those values.

## Heffingsvrij vermogen (tax-free allowance) 2027

- Single taxpayer: EUR 60,280
- Fiscal partners (combined): EUR 120,560

**One official page disagrees.** The voorlopige-aanslag rates page
(`bd_provisional_rates_2027`), the box 3 voorlopige aanslag 2027 page
(`bd_box3_2027_provisional`) and the Fiscale informatie 2027 calculation
chapter all use EUR 60,280. The Fiscale informatie 2027 box 3 chapter
(`bd_fisin_box3_assets_debts_2027`) prints EUR 60,098 and EUR 120,196. This
note uses EUR 60,280 because it is the figure on the pages that describe how
the voorlopige aanslag 2027 is calculated. The difference is EUR 182 of
exempt capital per person. When the difference affects the taxpayer's box 3
result, name both pages and figures, make it a manual portal review item, and
let the live portal calculation control.

The heffingsvrij vermogen is deducted from the rendementsgrondslag to determine
the grondslag sparen en beleggen.

## Drempel schulden

- Single taxpayer: EUR 3,900
- Fiscal partners (combined): EUR 7,800

Only the amount of accepted qualifying Box 3 debts above this threshold is
treated as aftrekbare schulden.

## Asset categories and fictitious return percentages

### Categorie I -- Banktegoeden (savings and bank deposits)

- Includes: savings accounts, current accounts, deposits and term deposits, in
  the Netherlands and abroad; premiedepots; the share in the reserves of a
  vereniging van eigenaren (VvE); money held in the third-party account of a
  notary or gerechtsdeurwaarder; and the taxable part of green savings.
- Includes contant geld only for the amount above the cash exemption
  (EUR 683 per person, EUR 1,366 for fiscal partners). Minor children have
  their own EUR 683.
- Fictitious return percentage for 2027 provisional: **1.27%** (provisional).

### Categorie II -- Overige bezittingen (other assets)

- Includes: investments, listed and unlisted securities, crypto-assets, real
  estate (not being own home), receivables, rights to periodic payments, other
  assets.
- Green investments: the Fiscale informatie 2027 box 3 chapter states a 2027
  exemption of at most EUR 200 (EUR 400 with a fiscal partner for the whole
  year), and worked example 5 on the box 3 voorlopige aanslag 2027 page uses
  EUR 200 per person and EUR 400 for fiscal partners. Only the value above the
  exemption counts as a box 3 asset.
- Fictitious return percentage for 2027 provisional: **6.38%** (already fixed).

**Funeral insurance (2027):** a capital insurance that pays only on death,
such as an uitvaartverzekering, of the person, partner or a relative is not
reported when the maximum insured capital is at most EUR 9,043 per insured. A
policy above that counts, unless all such policies together are worth at most
EUR 9,043.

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
- Fictitious return percentage for 2027 provisional: **2.85%** (provisional).

## Box 3 tax rate 2027

- Box 3 tax rate: **36%**, applied to the calculated fictitious return.

The percentages for banktegoeden and schulden are provisional and are set
definitively in early 2028 for the 2027 annual assessment. The percentage for
overige bezittingen is already fixed.

## Calculation method for provisional assessment

1. **Bereken het belastbaar rendement**
   - Banktegoeden * 1.27%
   - Overige bezittingen * 6.38%
   - Aftrekbare schulden * 2.85%, subtracted from the asset returns
   - Aftrekbare schulden = max(0, total accepted qualifying Box 3 debts minus the debt threshold)
   - If the resulting belastbaar rendement is negative, set it to EUR 0 (art. 5.2 lid 2 Wet IB 2001 / Overbruggingswet box 3): fictitious Box 3 income and tax are EUR 0 and cannot be negative
2. **Bereken de rendementsgrondslag**
   - Rendementsgrondslag = banktegoeden + overige bezittingen - aftrekbare schulden
3. **Bereken de grondslag sparen en beleggen**
   - Grondslag sparen en beleggen = rendementsgrondslag - heffingsvrij vermogen
   - If the result is negative or zero, use EUR 0 and no box 3 tax is due:
     the box 3 chapter (`bd_fisin_box3_assets_debts_2027`) says tax is paid
     only on the part above the heffingsvrij vermogen. Stop here; there is no
     share to calculate. Only when the two published allowances above give
     different outcomes does the allowance conflict apply.
4. **Bereken het aandeel in de rendementsgrondslag**
   - Aandeel = taxpayer's share of the grondslag sparen en beleggen divided by
     the rendementsgrondslag, times 100.
   - **Prose vs worked-example convention:** The 2027 Belastingdienst page prose
     says to round to 2 decimals (*"Rond af op 2 decimalen"*), while its worked
     examples **truncate (cut)** to 2 decimals (for example `106,120 ÷ 332,800 ×
     100 = 31.887%` is shown as **31.88%**). Follow the worked-example
     truncation to 2 decimals for review estimates so results match the official
     examples; note that the live Mijn Belastingdienst calculation and resulting
     beschikking remain authoritative.
5. **Bereken het voordeel uit sparen en beleggen**
   - Voordeel uit sparen en beleggen = belastbaar rendement × (truncated percentage / 100)
6. **Bereken het belastbaar inkomen uit sparen en beleggen en de belasting**
   - Subtract any remaining persoonsgebonden aftrek not absorbed in Box 1 (statutory order Box 1 → Box 3 → Box 2, art. 6.2 Wet IB 2001) once, floored at EUR 0: `belastbaar inkomen uit sparen en beleggen = max(0, voordeel uit sparen en beleggen − remaining persoonsgebonden aftrek)`. Any still-unused remainder passes to Box 2.
   - Direct Box 3 tax = belastbaar inkomen uit sparen en beleggen * 36%
   - **Downstream effect on `algemene heffingskorting`:** Box 3 income raises
     `verzamelinkomen`. When `verzamelinkomen` falls in the 2027 AHK phase-out
     range (**EUR 30,910 to EUR 80,819**), each euro of Box 3 income also
     reduces the general tax credit by **6.340%** (below AOW age; **3.174%** at
     AOW age; see `rates-and-credits.md`). When answering how much Box 3 costs
     in total, show both the 36% direct Box 3 tax and the lower general tax
     credit.

### Published check values

The box 3 voorlopige aanslag 2027 page gives these outcomes, usable to check
arithmetic: EUR 150,000 savings without a partner gives EUR 1,905 return, a
59.81% share, EUR 1,139 box 3 income and EUR 410 tax. EUR 150,000 savings,
EUR 275,000 other assets and a EUR 100,000 debt without a partner gives
EUR 16,711 return, an 81.67% share, EUR 13,647 box 3 income and EUR 4,913 tax.
With a fiscal partner, EUR 150,000 savings gives a EUR 29,440 grondslag sparen
en beleggen (EUR 14,720 each), a 9.81% share, EUR 186 box 3 income and EUR 66
tax per partner.

## Partner allocation

When taxpayers qualify as fiscal partners:

- The joint grondslag sparen en beleggen can be freely allocated between
  partners; any split is permitted as long as it totals 100%.
- The allocation applies to the joint box 3 base, not per individual asset or
  debt.

## Developer instruction

When building the workpack for box 3 in the voorlopige aanslag 2027:

1. Collect the value of all assets and candidate debts per category on
   peildatum 1 January 2027; accept a debt into Box 3 totals only after the
   official inclusion/exclusion screen, and keep unresolved debts under manual
   review.
2. Use ONLY the fictitious return method.
3. Separately identify green investments and cash amounts because exemptions
   can change what is included.
4. Present the full breakdown using the official step names above.
5. Mark the output as a provisional-assessment estimate; the live portal and
   resulting beschikking control.

## Common failure

Do not use the 2026 percentages, heffingsvrij vermogen or debt threshold for
2027. Do not treat every non-own-home debt as a Box 3 debt. Do not apply the
heffingsvrij vermogen before calculating the belastbaar rendement. Reject
werkelijk-rendement inputs, fields, calculations, and method choices in the
provisional flow. Do not allocate individual assets or debts between fiscal
partners for the fictitious calculation.

## Official sources

- `bd_box3_2027_provisional` — Hoe is het box 3-inkomen op mijn voorlopige aanslag 2027 berekend?: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2027
- `bd_provisional_rates_2027` — Voorlopige aanslag 2027: gebruikte tarieven en heffingskortingen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen (rolling page — checked 2026-12-17)
- `bd_fisin_box3_assets_debts_2027` — Fiscale informatie 2027, hoofdstuk 13 -- Bezittingen en schulden (box 3): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/bezittingen_en_schulden_box_3_
- `bd_fisin_2027_belastingberekening` — Fiscale informatie 2027, hoofdstuk 29 -- Hoe wordt de belasting berekend?: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/belastingberekening
