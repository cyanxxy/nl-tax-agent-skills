# Rule note: Own home for voorlopige aanslag 2027

source_ids: bd_fisin_2027_eigen_woning, bd_fisin_2027_belastingberekening, bd_provisional_request_2027, bd_provisional_change_2027, bd_woz_value_provisional_2027, bd_eigenwoningforfait_2027, bd_own_home_deduction_cap_2027, bd_tariefsaanpassing_aftrekposten, rijk_2027_changes_list
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Upper forfait bracket, Hillen and high-income cap.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.
Earlier source conflicts were checked on 17 December 2026. The
general eigenwoningforfait page and the 2027 tariefsaanpassing percentage had
been published by then and are recorded below.

## Contents

- Rule
- Own-home calculation contract
- Eigenwoningforfait 2027
- Aftrek wegens geen of geringe eigenwoningschuld
- Tariefsaanpassing eigen woning 2027
- Financing and purchase costs
- Kapitaalverzekering eigen woning
- Mortgage interest estimates
- Workpack handling
- Official sources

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
| More than EUR 1,370,000 | EUR 4,950 (Fiscale informatie) or EUR 4,925 (general page) + 2.35% of the WOZ value above EUR 1,370,000 |

**Two official figures disagree.** The Fiscale
informatie 2027 own-home chapter (`bd_fisin_2027_eigen_woning`) prints
EUR 4,950; the general eigenwoningforfait page (`bd_eigenwoningforfait_2027`)
prints EUR 4,925; and 0.35% of EUR 1,370,000, the end of the row above, is
EUR 4,795. This last number is an arithmetic cross-check, not a published
base amount. The two pages agree on every other row. For a WOZ value above
EUR 1,370,000, name both pages and figures, record the eigenwoningforfait as
a manual portal review item, and let the official form calculate it.

Use the own home's **WOZ value with peildatum 1 January 2026** for the 2027
provisional assessment. This is on the WOZ-beschikking the municipality issues
in early 2027; the help checklist also accepts the OZB assessment the
municipality sends in 2027. If neither has arrived yet, record the value as a
taxpayer estimate and a manual-review item. If the taxpayer buys the home
during 2027, the official change page says to estimate the value from what
comparable homes were worth on 1 January of the previous year, or to use a
recent taxatierapport. Label it as an estimate. Do not substitute the Box 3
peildatum of 1 January 2027 for this own-home WOZ date.

## Aftrek wegens geen of geringe eigenwoningschuld

For 2027, 67.067% of the difference between the eigenwoningforfait and total
deductible own-home costs is taken into account as the aftrek wegens geen of
geringe eigenwoningschuld (2026: 71.867%), per the Fiscale informatie 2027
chapter and the general eigenwoningforfait page. The published 2027 example
is EUR 300 x 67.067% = EUR 201.

Flag the calculation for manual review if the taxpayer has no or low total
deductible own-home costs.

## Tariefsaanpassing eigen woning 2027

If box 1 income before deductions is higher than EUR 80,819 in 2027, the
tariefsaanpassing reduces the benefit from deductible own-home costs.

- The 2027 tariefsaanpassing percentage is 11.48%: in the highest bracket the
  deduction of mortgage interest and other own-home costs is limited to
  38.02% (2026: 11.94% and 37.56%), per `bd_own_home_deduction_cap_2027` and
  `bd_tariefsaanpassing_aftrekposten`. Do not reuse the 2026 figures.
- The official form calculates the correction; the workpack flags likely
  applicability and shows the threshold and percentage.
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

## Kapitaalverzekering eigen woning

The exemption for a payout of a kapitaalverzekering, spaarrekening or
beleggingsrecht eigen woning is at most EUR 210,500 per person in 2027
(`rijk_2027_changes_list`). Conditions apply and a payout is a manual-review
item; the policy is not a Box 3 asset.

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
- `bd_provisional_request_2027` — In 4 stappen zelf online een voorlopige aanslag 2027 aanvragen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-4-stappen-zelf-voorlopige-aanslag-aanvragen (rolling page — checked 2026-12-17)
- `bd_provisional_change_2027` — In 4 stappen zelf online uw voorlopige aanslag 2027 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_woz_value_provisional_2027` — Hulp bij de voorlopige aanslag -- wat neemt u mee?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hulp-bij-de-voorlopige-aanslag-wat-neemt-u-mee (rolling page — checked 2026-12-17)
- `bd_eigenwoningforfait_2027` — Eigenwoningforfait - wat is het en hoe bereken ik het? (2027): https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/hoe-werkt-eigenwoningforfait (rolling page — checked 2026-12-17)
- `bd_own_home_deduction_cap_2027` — Beperking hypotheekrenteaftrek als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/tariefsaanpassing-eigen-woning (rolling page — checked 2026-12-17)
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-17)
- `rijk_2027_changes_list` — Ministerie van Financiën, Overzicht belastingwijzigingen per 1 januari 2027 (table 20; read 2026-12-22): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
