# Rule note: Own home for voorlopige aanslag 2026

source_ids: bd_fisin_2026_eigen_woning, bd_eigenwoningforfait_2025_2026, bd_eigenwoningforfait_multiple_homes, bd_own_home_deduction_cap_2026, bd_tariefsaanpassing_aftrekposten, bd_woz_value_provisional_2026, bd_provisional_change_2026, bd_hypotheekrenteaftrek_conditions, bd_own_home_deductible_costs, bd_temporary_two_homes_interest, rijk_2027_changes_list
workflow: annual_return, provisional_assessment
tax_year: 2026
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Own-home calculation contract
- Eigenwoningforfait 2026
- Aftrek wegens geen of geringe eigenwoningschuld
- Tariefsaanpassing eigen woning 2026
- Kapitaalverzekering eigen woning
- Mortgage interest estimates
- Workpack handling
- Official sources

## Rule

For the 2026 voorlopige aanslag, own-home values are estimates for tax year 2026. The workpack can prepare source-backed estimates, but the official Mijn Belastingdienst form performs the binding calculation.

The 2026 eigenwoningforfait table, the 71.867% percentage and the
tariefsaanpassing below are statutory, so they also apply to annual 2026
questions and early annual 2026 estimates.

## Own-home calculation contract

- `total_deductible_own_home_costs = mortgage interest + qualifying financing costs + periodic erfpacht/opstal/beklemming`.
- Total deductible own-home costs include mortgage interest, qualifying financing costs, and periodic erfpacht, opstal, or beklemming.
- Hillen uses `total_deductible_own_home_costs`, not mortgage interest alone.
- `box1_own_home_balance = eigenwoningforfait - total_deductible_own_home_costs - hillen_deduction`.
- Tariefsaanpassing is separate from box1_own_home_balance: it is a tax-benefit adjustment and must never be added to taxable Box 1 income.
- Calculated amounts are review inputs. The agent verifies them against the 2026 estimate evidence and preserves missing or uncertain facts as manual review.
- One ordinary main residence may receive a review estimate. Two homes, sale/purchase overlap, temporary double-home deductions, divorce use, and other complex cases must collect facts and route to manual review.

## Eigenwoningforfait 2026

Use the 2026 eigenwoningforfait table from `../../../own-home/eigenwoningforfait.md`.

| WOZ-waarde | Eigenwoningforfait |
|---|---:|
| Up to and including EUR 12,500 | 0% |
| More than EUR 12,500 up to and including EUR 25,000 | 0.10% |
| More than EUR 25,000 up to and including EUR 50,000 | 0.20% |
| More than EUR 50,000 up to and including EUR 75,000 | 0.25% |
| More than EUR 75,000 up to and including EUR 1,350,000 | 0.35% |
| More than EUR 1,350,000 | EUR 4,725 + 2.35% of the WOZ value above EUR 1,350,000 |

Use the own home's **WOZ value with peildatum 1 January 2025** for the 2026
provisional assessment. The voorlopige-aanslag help page now describes 2027
only; the live source for this 2026 date is the Fiscale informatie 2026
own-home chapter (`bd_fisin_2026_eigen_woning`). This is normally on the
WOZ-beschikking issued by the municipality in early 2026. For a new-build home,
building plot or home under construction without a WOZ-beschikking, FISIN 2026
says to estimate the value the home would have had on 1 January 2025 from
comparable homes. For another 2026 purchase where that value is unavailable,
collect a user-reviewed estimate on the same basis and label it as an estimate.
The change page (`bd_provisional_change_2026`) now describes 2027 only; it also
mentions a recent appraisal, but no live page states that for 2026, so an
appraisal-based value is a manual-review item. Leave complex cases for manual
portal review. Do not substitute the Box 3 peildatum of 1 January 2026 for this
own-home WOZ date.

## Aftrek wegens geen of geringe eigenwoningschuld

For 2026, 71.867% of the difference between the eigenwoningforfait and total deductible own-home costs is taken into account as the aftrek wegens geen of geringe eigenwoningschuld. Total costs include mortgage interest, qualifying financing costs, and periodic erfpacht, opstal, or beklemming.

FISIN 2026 says the aftrek is phased out in equal steps; the eigenwoningforfait page gives 67.067% for 2027, 4.8 percentage points below the 2026 figure. Use the published percentage for each year and do not extrapolate from an older schedule.

Flag the calculation for manual review if the taxpayer has no or low total deductible own-home costs.

## Tariefsaanpassing eigen woning 2026

If Box 1 taxable income before the listed deductions (`I + P`) exceeds EUR 78,426 in 2026, the tariefsaanpassing reduces the tax benefit of gross deductible own-home costs (follow the gross-cost formula in `../../../calculations/box1-own-home.md`).

- The 2026 tariefsaanpassing percentage is 11.94% (`bd_tariefsaanpassing_aftrekposten`; the `bd_own_home_deduction_cap_2026` page now gives only the 2027 percentage).
- In the highest bracket, deductible own-home costs are effectively capped at 37.56%.
- The official form calculates the final correction; the workpack should flag likely applicability and show the source-backed parameters.
- Keep the correction in a separate review table; it does not change `box1_own_home_balance`.

## Kapitaalverzekering eigen woning

The exemption for a payout of a kapitaalverzekering, spaarrekening or
beleggingsrecht eigen woning is at most EUR 207,500 per person in 2026
(`rijk_2027_changes_list`). Conditions apply and a payout is a manual-review
item; the policy is not a Box 3 asset.

## Mortgage interest estimates

For `provisional_assessment`, use current mortgage terms, expected 2026 payment schedules, and known interest-rate changes to estimate deductible mortgage interest. For `annual_return` 2026 early preparation, record actual 2026 statements as actuals where available and label only projected figures as estimates. For post-2013 mortgages, flag manual confirmation that the loan is repaid at least linearly or annuitair within 30 years.

Also inventory expected or paid qualifying financing costs and periodic erfpacht/opstal/beklemming payments before deriving `total_deductible_own_home_costs`.

## Workpack handling

- In `provisional_assessment` workpacks, mark all own-home amounts as estimates. In `annual_return` 2026 early workpacks, keep documented 2026 figures labelled as actuals, label only projected amounts as estimates, and follow `../../../../../nl-tax-annual-return/SKILL.md` for draft-only handling.
- Preserve each component needed to review `box1_own_home_balance`: WOZ value
  (peildatum 1 January 2025), eigenwoningforfait, mortgage interest,
  qualifying financing costs, periodic erfpacht/opstal/beklemming, the total
  deductible own-home costs, and any Hillen deduction. Do not reduce the
  workpack to a mortgage-interest-only amount.
- For two homes or any other complex own-home situation, collect the relevant dates, addresses, occupancy/use, listing/rental, mortgage, and divorce facts and route the calculation to manual review.
- Do not reuse 2025 eigenwoningforfait thresholds or Hillen percentages.
- If values are missing, record missing information rather than carrying forward a previous-year value without a taxpayer-provided figure or estimate.

## Official sources

- `bd_fisin_2026_eigen_woning` — Fiscale informatie 2026, hoofdstuk 10 -- Eigen woning en restschuld vroegere eigen woning: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/eigen_woning_en_restschuld_vroegere
- `bd_eigenwoningforfait_2025_2026` — Eigenwoningforfait - wat is het en hoe bereken ik het?: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/hoe-werkt-eigenwoningforfait (rolling page — checked 2026-12-17)
- `bd_eigenwoningforfait_multiple_homes` — Verschillende woningen in het jaar: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/woning/eigenwoningforfait/verschillende_woningen_in_het_jaar/ (rolling page — checked 2026-12-17)
- `bd_own_home_deduction_cap_2026` — Beperking hypotheekrenteaftrek als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/tariefsaanpassing-eigen-woning (rolling page — checked 2026-12-17)
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt (tariefsaanpassing): https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-17)
- `bd_woz_value_provisional_2026` — Hulp bij de voorlopige aanslag — wat neemt u mee?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hulp-bij-de-voorlopige-aanslag-wat-neemt-u-mee (rolling page — checked 2026-12-17)
- `bd_provisional_change_2026` — In 4 stappen zelf online uw voorlopige aanslag wijzigen (now describes 2027): https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_hypotheekrenteaftrek_conditions` — Mag ik mijn hypotheekrente altijd aftrekken?: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/hypotheekrente-aftrekken (rolling page — checked 2026-12-17)
- `bd_own_home_deductible_costs` — Eigen woning - welke kosten mag ik aftrekken?: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/eigen-woning-aftrekbare-kosten (rolling page — checked 2026-12-17)
- `bd_temporary_two_homes_interest` — Ik heb tijdelijk 2 woningen - hoe zit het dan met de hypotheekrenteaftrek?: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/tijdelijk-2-woningen-renteaftrek (rolling page — checked 2026-12-17)
- `rijk_2027_changes_list` — Ministerie van Financiën, Overzicht belastingwijzigingen per 1 januari 2027 (table 20; read 2026-12-22): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
