# Rule note: Own home for voorlopige aanslag 2027

source_ids: bd_fisin_2027_eigen_woning, bd_fisin_2027_belastingberekening, bd_provisional_request_2027, bd_provisional_change_2027, bd_woz_value_provisional_2027
workflow: provisional_assessment
tax_year: 2027
status: active
last_verified: "2026-12-11"
last_agent_verified: "2026-12-11"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent on
11 December 2026. No human or tax-professional review has taken place.
The source conflicts and unpublished figures this note names were rechecked on
16 December 2026 and were unchanged on the official pages.

## Rule

For the 2027 voorlopige aanslag, own-home values are estimates for tax year
2027. The workpack can prepare source-backed estimates, but the official Mijn
Belastingdienst form performs the binding calculation.

## Own-home calculation contract

- `total_deductible_own_home_costs = mortgage interest + qualifying financing costs + periodic erfpacht/opstal/beklemming`.
- Hillen uses `total_deductible_own_home_costs`, not mortgage interest alone.
- `box1_own_home_balance = eigenwoningforfait - total_deductible_own_home_costs - hillen_deduction`.
- Tariefsaanpassing is separate from `box1_own_home_balance`: it is a
  tax-benefit adjustment and must never be added to taxable Box 1 income.
- One ordinary main residence may receive a review estimate. Two homes,
  sale/purchase overlap, temporary double-home deductions, divorce use, and
  other complex cases must collect facts and route to manual review.

## Eigenwoningforfait 2027

| WOZ-waarde | Eigenwoningforfait |
|---|---:|
| Up to and including EUR 12,500 | 0% |
| More than EUR 12,500 up to and including EUR 25,000 | 0.10% |
| More than EUR 25,000 up to and including EUR 50,000 | 0.20% |
| More than EUR 50,000 up to and including EUR 75,000 | 0.25% |
| More than EUR 75,000 up to and including EUR 1,370,000 | 0.35% |
| More than EUR 1,370,000 | EUR 4,950 + 2.35% of the WOZ value above EUR 1,370,000 |

**The top row is reproduced as published and does not connect to the row
above it.** 0.35% of EUR 1,370,000 is EUR 4,795, while the Fiscale informatie
2027 own-home chapter prints a fixed amount of EUR 4,950. That chapter is the
only consulted 2027 page with the table; the general eigenwoningforfait page
still shows 2026 as its newest year. For a WOZ value above EUR 1,370,000,
record the eigenwoningforfait as a manual portal review item and let the
official form calculate it.

Use the own home's **WOZ value with peildatum 1 January 2026** for the 2027
provisional assessment. This is on the WOZ-beschikking the municipality issues
in early 2027; a request made before that letter arrives uses a
taxpayer-reviewed estimate. If the taxpayer buys the home during 2027, the
official change page says to estimate the value from what comparable homes
were worth on 1 January of the previous year, or to use a recent
taxatierapport. Label it as an estimate. Do not substitute the Box 3 peildatum
of 1 January 2027 for this own-home WOZ date.

## Aftrek wegens geen of geringe eigenwoningschuld

For 2027, 67.067% of the difference between the eigenwoningforfait and total
deductible own-home costs is taken into account as the aftrek wegens geen of
geringe eigenwoningschuld (2026: 71.867%). The published 2027 example is
EUR 300 x 67.067% = EUR 201.

Flag the calculation for manual review if the taxpayer has no or low total
deductible own-home costs.

## Tariefsaanpassing eigen woning 2027

If box 1 income before deductions is higher than EUR 80,819 in 2027, the
tariefsaanpassing can reduce the benefit from deductible own-home costs.

- The consulted 2027 pages give the EUR 80,819 threshold but do not print the
  2027 tariefsaanpassing percentage or the resulting maximum deduction rate.
  The pages that state those figures still show 2026 as their newest year. Do
  not state a 2027 percentage and do not reuse the 2026 one.
- The official form calculates the correction; the workpack flags likely
  applicability and shows the threshold.
- Keep the correction in a separate review table; it does not change
  `box1_own_home_balance`.

## Financing and purchase costs

In a year of purchase or sale the official request and change pages list these
costs to have ready: afsluitprovisie, overdrachtsbelasting, advies- en
bemiddelingskosten, taxatiekosten for obtaining the mortgage or loan,
notariskosten for the mortgage or loan, notariskosten for the home, and (change
page only) makelaarskosten for selling the home. The list says what to collect;
it does not say each item is deductible. Apply
`../../../own-home/hypotheekrenteaftrek.md` before treating a cost as
deductible.

## Mortgage interest estimates

Use current mortgage terms, expected 2027 payment schedules, and known
interest-rate changes to estimate deductible mortgage interest. For post-2013
mortgages, flag manual confirmation that the loan is repaid at least linearly
or annuitair within 30 years.

## Workpack handling

- Mark all own-home amounts as estimates.
- Preserve each component needed to review `box1_own_home_balance`: WOZ value
  (peildatum 1 January 2026), eigenwoningforfait, mortgage interest,
  qualifying financing costs, periodic erfpacht/opstal/beklemming, the total
  deductible own-home costs, and any Hillen deduction.
- Do not reuse 2026 eigenwoningforfait thresholds or Hillen percentages.
- If projected values are missing, record missing information rather than
  carrying forward a previous-year value without a taxpayer-provided estimate.

## Official sources

- `bd_fisin_2027_eigen_woning` — Fiscale informatie 2027, hoofdstuk 10 -- Eigen woning en restschuld vroegere eigen woning: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/eigen_woning_en_restschuld_vroegere
- `bd_fisin_2027_belastingberekening` — Fiscale informatie 2027, hoofdstuk 29 -- Hoe wordt de belasting berekend?: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/belastingberekening
- `bd_provisional_request_2027` — In 4 stappen zelf online een voorlopige aanslag 2027 aanvragen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-4-stappen-zelf-voorlopige-aanslag-aanvragen
- `bd_provisional_change_2027` — In 4 stappen zelf online uw voorlopige aanslag 2027 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen
- `bd_woz_value_provisional_2027` — Hulp bij de voorlopige aanslag -- wat neemt u mee?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hulp-bij-de-voorlopige-aanslag-wat-neemt-u-mee
