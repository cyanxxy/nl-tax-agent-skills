# Rule note: Rates and credits for voorlopige aanslag 2027

source_ids: bd_provisional_rates_2027, bd_fisin_2027_belastingberekening, bd_fisin_2027_heffingskortingen, bd_fisin_2027_premie_volksverzekeringen, bd_box1_rates_2027, bd_labour_tax_credit_2027, bd_iack_2027, bd_credit_payout, bd_tariefsaanpassing_aftrekposten, bd_own_home_deduction_cap_2027, rijk_2027_changes_dec16, rijk_2027_income
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — First bracket, AOW months, employment and combination credit tables, IACK conditions and deduction adjustment. The differences described below persist.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.
Earlier source conflicts were checked on 17 December 2026. The
2027 tariefsaanpassing percentage and a second AOW month table had been
published by then and are recorded below. The live Mijn
Belastingdienst calculation and the resulting beschikking are binding.

## Contents

- Rule
- Box 1 rates 2027 (provisional)
- Box 3 rates 2027 (provisional)
- Heffingskortingen 2027 (provisional)
- Other 2027 parameters on the consulted pages
- Important caveats
- Developer instruction
- Common failure
- Official sources

## Rule

The voorlopige aanslag 2027 is calculated using the tax rates and credits
published by the Belastingdienst for provisional-assessment calculations.

## Box 1 rates 2027 (provisional)

Before selecting a table, use the reviewed profile state rather than a yes/no
AOW flag:

- `below_all_year`: the taxpayer remains below AOW age throughout 2027.
- `reaches_during_year`: record the AOW transition month. The first-bracket
  rate is in the published month table below; do not use either whole-year
  table. Do not interpolate an affected credit: use the official online
  `Verzoek of wijziging voorlopige aanslag 2027` credit result and mark it for
  manual portal review.
- `aow_all_year`: the taxpayer has AOW age for all of 2027.

### Taxpayers below AOW age throughout 2027 (`below_all_year`)

| Schijf | Taxable income | Rate |
|---|---|---|
| 1 | Up to and including EUR 39,337 | 35.84% |
| 2 | More than EUR 39,337 up to and including EUR 80,819 | 38.02% |
| 3 | More than EUR 80,819 | 49.50% |

Source remark: one government news item (`rijk_2027_changes_dec16`) prints
EUR 37,337 for the first bracket. The government's own rate table
(`rijk_2027_income`) and every Belastingdienst page cited here print
EUR 39,337, so read the news item as a misprint. This is not a manual review
item; mention it only if the taxpayer quotes EUR 37,337.

The 35.84% first-bracket rate consists of 8.19% income tax plus 27.65% premie
volksverzekeringen (AOW 17.90%, Anw 0.10%, Wlz 9.65%). The maximum premium
income is EUR 39,337 (EUR 41,763 for a taxpayer born before 1 January 1946).

### Taxpayers who reach AOW age during 2027 (`reaches_during_year`)

Use the row for the month in which the taxpayer reaches AOW age. These
published percentages apply to the first bracket up to and including
EUR 39,337; brackets 2 and 3 remain 38.02% and 49.50%.

| AOW age reached in | Fiscale informatie 2027 | General box 1 page |
|---|---:|---:|
| January | 17.94% | 17.94% |
| February | 19.43% | 19.43% |
| March | 20.92% | 20.92% |
| April | 22.41% | 22.42% |
| May | 23.90% | 23.91% |
| June | 25.78% | 25.40% |
| July | 26.89% | 26.89% |
| August | 28.77% | 28.38% |
| September | 29.87% | 29.87% |
| October | 31.36% | 31.37% |
| November | 32.85% | 32.86% |
| December | 34.34% | 34.35% |

**Two official pages publish different month tables.** The Fiscale informatie
2027 belastingberekening page (`bd_fisin_2027_belastingberekening`) and the
general box 1 rates page (`bd_box1_rates_2027`) agree for January, February,
March, July and September. They differ by 0.01 percentage point in April, May,
October, November and December, and by more in June (25.78% vs 25.40%) and
August (28.77% vs 28.38%). For a taxpayer who reaches AOW age in one of the
seven months that differ, record both figures and make the first-bracket rate
a manual portal review item: the taxpayer records the percentage the official
form applies. Do not present any row as exact to the cent: the official
filing environment applies its own percentage and remains binding.

### Taxpayers at AOW age throughout 2027, born on or after 1 January 1946

| Schijf | Taxable income | Rate |
|---|---|---|
| 1 | Up to and including EUR 39,337 | 17.94% |
| 2 | More than EUR 39,337 up to and including EUR 80,819 | 38.02% |
| 3 | More than EUR 80,819 | 49.50% |

### Taxpayers at AOW age throughout 2027, born before 1 January 1946

| Schijf | Taxable income | Rate |
|---|---|---|
| 1 | Up to and including EUR 41,763 | 17.94% |
| 2 | More than EUR 41,763 up to and including EUR 80,819 | 38.02% |
| 3 | More than EUR 80,819 | 49.50% |

## Box 3 rates 2027 (provisional)

| Parameter | Without fiscal partner | With fiscal partner |
|---|---:|---:|
| Heffingsvrij vermogen | EUR 60,280 | EUR 120,560 |

| Category | Return percentage |
|---|---:|
| Banktegoeden and cash | 1.27% |
| Overige bezittingen | 6.38% |
| Schulden | 2.85% |

Over the calculated box 3 income, the provisional 2027 box 3 tax rate is 36%.
Details, the debt threshold and a source conflict on the heffingsvrij vermogen
are in `box3-provisional.md`.

## Heffingskortingen 2027 (provisional)

The tables below for algemene heffingskorting, arbeidskorting, and IACK are the
published `below_all_year` tables unless a table says otherwise. For
`reaches_during_year`, the transition month affects the credit; the official
pages give only the two end-state tables, so the portal result remains a
manual-review item.

### Algemene heffingskorting (general tax credit)

For taxpayers below AOW age throughout 2027 (`below_all_year`):

| Verzamelinkomen | Algemene heffingskorting |
|---|---:|
| Up to EUR 30,910 | EUR 3,164 |
| From EUR 30,910 up to EUR 80,819 | EUR 3,164 - 6.340% x (verzamelinkomen - EUR 30,910) |
| From EUR 80,819 | EUR 0 |

For taxpayers at AOW age throughout 2027 (`aow_all_year`):

| Verzamelinkomen | Algemene heffingskorting |
|---|---:|
| Up to EUR 30,910 | EUR 1,585 |
| From EUR 30,910 up to EUR 80,819 | EUR 1,585 - 3.174% x (verzamelinkomen - EUR 30,910) |
| From EUR 80,819 | EUR 0 |

**Payout to a fiscal partner with little or no income (*uitbetaling algemene heffingskorting*, `bd_credit_payout`, `bd_fisin_2027_heffingskortingen` §21.8):**
- Available **only** if the lower-earning partner was **born before 1 January 1963** (partners born on or after 1 January 1963 get EUR 0 payout).
- Maximum potential payout in **2027**: **EUR 3,164** (below AOW age all year) or **EUR 1,585** (at AOW age all year).
- Requires generally having the same fiscal partner for **more than 6 months** in 2027 (limited exceptions apply) and depends on the lower-earning partner's own income and whether the higher-earning partner pays enough combined income tax and national insurance contributions to cover the payout.

### Arbeidskorting (employed person's tax credit)

For taxpayers below AOW age throughout 2027 (`below_all_year`):

| Arbeidsinkomen | Arbeidskorting |
|---|---:|
| Up to EUR 12,438 | 8.273% x arbeidsinkomen |
| From EUR 12,438 up to EUR 26,865 | EUR 1,029 + 30.297% x (arbeidsinkomen - EUR 12,438) |
| From EUR 26,865 up to EUR 47,784 | EUR 5,400 + 1.869% x (arbeidsinkomen - EUR 26,865) |
| From EUR 47,784 up to EUR 136,740 | EUR 5,791 - 6.510% x (arbeidsinkomen - EUR 47,784) |
| From EUR 136,740 | EUR 0 |

Source remark: the voorlopige-aanslag rates page (`bd_provisional_rates_2027`)
and the general arbeidskorting 2027 table (`bd_labour_tax_credit_2027`) both
print **EUR 5,400** in the third row, which also connects the second row to the
fourth. The Fiscale informatie 2027 heffingskortingen chapter prints EUR 5,500
in that row; read EUR 5,500 as an apparent misprint and use **EUR 5,400**. This
is not a manual review item; mention the handbook misprint only if the taxpayer
quotes EUR 5,500.

For taxpayers at AOW age throughout 2027 (`aow_all_year`):

| Arbeidsinkomen | Arbeidskorting |
|---|---:|
| Up to EUR 12,438 | 4.142% x arbeidsinkomen |
| From EUR 12,438 up to EUR 26,865 | EUR 516 + 15.165% x (arbeidsinkomen - EUR 12,438) |
| From EUR 26,865 up to EUR 47,784 | EUR 2,705 + 0.935% x (arbeidsinkomen - EUR 26,865) |
| From EUR 47,784 up to EUR 136,740 | EUR 2,900 - 3.259% x (arbeidsinkomen - EUR 47,784) |
| From EUR 136,740 | EUR 0 |

### Inkomensafhankelijke combinatiekorting

For taxpayers below AOW age throughout 2027 (`below_all_year`):

| Arbeidsinkomen | Inkomensafhankelijke combinatiekorting |
|---|---:|
| Up to EUR 6,336 | EUR 0 |
| From EUR 6,336 up to EUR 31,899 | 11.45% x (arbeidsinkomen - EUR 6,336) |
| From EUR 31,899 | EUR 2,927 |

The upper boundary follows the voorlopige-aanslag rates page (EUR 31,899). The
Fiscale informatie 2027 chapter and the general IACK 2027 table
(`bd_iack_2027`) both print EUR 31,891; the maximum of EUR 2,927 is the same on
all three pages. When the taxpayer's arbeidsinkomen falls between EUR 31,891
and EUR 31,899, name both boundaries and make the credit a manual portal review
item.

For taxpayers at AOW age throughout 2027 the same chapter gives 5.732% x
(arbeidsinkomen - EUR 6,336) up to a maximum of EUR 1,465.

The 2027 child conditions are a child born after 31 December 2014 who is
registered at the taxpayer's address and belongs to the taxpayer's household
for at least six months of 2027. For a co-parent, the child must belong to the
household on average 3 or more days a week (156 days a year). Keep the other
conditions (no fiscal partner, or the lower arbeidsinkomen of the two; a
partner of less than six months does not count) as facts to confirm, not
assumptions. For equal annual arbeidsinkomen only the older eligible partner
gets IACK. If the child's death alone prevented six months of household
membership, the other conditions still apply and the credit remains possible.
For successive partners check each partnership's duration separately. In
section 21.6 examples 2–3, a July–December partner counts along with the
January–June partner, while an October–December partner is ignored. Compare
annual employment incomes across all relevant partners, not just the last.

### Ouderenkorting

Review this credit when the taxpayer reaches AOW age no later than
31 December 2027, including `reaches_during_year`. The portal calculates the
affected provisional result.

| Verzamelinkomen | Ouderenkorting |
|---|---:|
| Up to EUR 46,718 | EUR 2,100 |
| From EUR 46,718 up to EUR 60,718 | EUR 2,100 - 15% x (verzamelinkomen - EUR 46,718) |
| From EUR 60,718 | EUR 0 |

### Other credits

- Alleenstaandeouderenkorting: EUR 549. Despite its name, this is not a
  single-parent credit. Review whether the taxpayer receives or is entitled to
  an AOW pension for a single person for all or part of 2027; do not infer it
  from children, household composition, or `single_parent_status`. If
  entitlement is unresolved, check it with the SVB and keep the workpack item
  under manual review.
- Jonggehandicaptenkorting: EUR 938.
- Heffingskorting groene beleggingen: 0.1% of the exempt green investments. The
  exemption is at most EUR 200, or EUR 400 with a fiscal partner.

## Other 2027 parameters on the consulted pages

- Tariefsaanpassing aftrekposten applies when box 1 income before deductions
  is more than EUR 80,819 and the taxpayer has one or more deductions. The
  2027 tariefsaanpassing percentage is 11.48%, so deductions in the highest
  bracket give at most 38.02% relief (2026: 11.94% and 37.56%), per
  `bd_tariefsaanpassing_aftrekposten` and `bd_own_home_deduction_cap_2027`. The
  official form calculates the correction.
- Aanslaggrens 2027: a refund is paid when it is more than EUR 19 and tax is
  collected when it is more than EUR 59. No aanslaggrens applies when a
  voorlopige aanslag with an amount to pay or to receive was already issued.

## Important caveats

1. These are the rates the Belastingdienst applies when calculating the
   provisional assessment.
2. The 2027 percentages for banktegoeden and schulden are provisional and are
   set definitively in early 2028 for the 2027 annual assessment. The
   percentage for overige bezittingen is already fixed.
3. The 2027 rates differ from the 2026 rates. Never reuse a 2026 value for a
   2027 voorlopige aanslag, and never use a 2027 value for 2026.

## Developer instruction

When using these rates for provisional assessment calculations:

1. Apply the bracket rates in order (progressive taxation).
2. Calculate heffingskortingen based on the taxpayer's specific situation
   (income level, employment status, age, family composition).
3. Use `below_all_year`, `reaches_during_year`, or `aow_all_year`; for a
   transition year use the published month-specific first-bracket rate and the
   official portal result for affected credits rather than selecting a
   whole-year table.
4. Always mark outputs as a provisional-assessment calculation.
5. Tell the taxpayer once that these 2027 figures were read from the official
   pages by the agent and have not been reviewed by a tax professional.

## Common failure

Do not use 2026 rates for a 2027 provisional assessment. Do not treat a
taxpayer who reaches AOW age during 2027 as if they were below AOW age or at
AOW age for the whole year. Do not treat single-parent status as entitlement
to alleenstaandeouderenkorting.

## Official sources

- `bd_provisional_rates_2027` — Voorlopige aanslag 2027: gebruikte tarieven en heffingskortingen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen (rolling page — checked 2026-12-20)
- `bd_fisin_2027_belastingberekening` — Fiscale informatie 2027, hoofdstuk 29 -- Hoe wordt de belasting berekend?: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/belastingberekening
- `bd_fisin_2027_heffingskortingen` — Fiscale informatie 2027, hoofdstuk 21 -- Heffingskortingen: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/heffingskortingen
- `bd_fisin_2027_premie_volksverzekeringen` — Fiscale informatie 2027, hoofdstuk 27 -- Premie volksverzekeringen: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/premie_volksverzekeringen
- `bd_box1_rates_2027` — Box 1: inkomen uit werk en woning (tarieven 2027): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1 (rolling page — checked 2026-12-20)
- `bd_labour_tax_credit_2027` — Tabel arbeidskorting 2027: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/arbeidskorting/tabel-arbeidskorting-2027
- `bd_iack_2027` — Inkomensafhankelijke combinatiekorting 2027: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/inkomensafhankelijke_combikorting/inkomensafhankelijke-combinatiekorting-2027
- `bd_credit_payout` — Heffingskortingen laten uitbetalen: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/heffingskortingen-laten-uitbetalen (rolling page — checked 2026-12-20)
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-20)
- `bd_own_home_deduction_cap_2027` — Beperking hypotheekrenteaftrek als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/tariefsaanpassing-eigen-woning (rolling page — checked 2026-12-20)
- `rijk_2027_changes_dec16` — Rijksoverheid, Belangrijkste belastingwijzigingen 2027 (16 December 2026): https://www.rijksoverheid.nl/actueel/nieuws/2026/12/16/belangrijkste-belastingwijzigingen-2027
- `rijk_2027_income` — Rijksoverheid, Belastingen voor inkomen: https://www.rijksoverheid.nl/themas/belastingen-uitkeringen-en-toeslagen/belastingplan/plannen-kabinet-belastingen-voor-inkomen
