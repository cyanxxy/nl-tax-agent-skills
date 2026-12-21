# Rule note: Tax credits (heffingskortingen) for 2025

source_ids: bd_general_tax_credit_2025, bd_labour_tax_credit_2025, bd_tax_credit_payout_2025, bd_iack_2025, bd_iack_conditions, bd_fisin_2025_heffingskortingen, bd_heffingskortingen_aow_2025_2026, bd_jonggehandicaptenkorting_2025, bd_heffingskortingen_how_2025, bd_arbeidsinkomen_definition_2025, bd_kg_wazo_arbeidsinkomen, bd_box1_rates_2025
workflow: annual_return
tax_year: 2025
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Algemene heffingskorting (general tax credit)
- Arbeidskorting (labour tax credit)
- Other heffingskortingen
- Applying credits in the workpack
- Fiscal partner allocation
- Notes
- Official sources

## Rule

Tax credits (heffingskortingen) reduce the amount payable. They are subtracted from the **gecombineerde heffing** — the combined total of inkomstenbelasting plus premie volksverzekeringen (AOW/Anw/Wlz) — not from box-1 income tax alone. The amounts below are for tax year 2025 and apply to taxpayers who do not reach AOW age (67 in 2025, per `bd_box1_rates_2025`) at any point in 2025; taxpayers who turn 67 during 2025 need the transitional treatment flagged for manual review — unless otherwise stated.

These are reference notes for workpack preparation -- not final tax advice.

## Algemene heffingskorting (general tax credit)

The algemene heffingskorting depends on the taxpayer's verzamelinkomen: income in boxes 1, 2, and 3 after persoonsgebonden aftrekposten.

For taxpayers who do not reach AOW age in 2025:

| Verzamelinkomen | Algemene heffingskorting |
|---|---:|
| Up to and including EUR 28,406 | EUR 3,068 |
| EUR 28,407 up to and including EUR 76,817 | EUR 3,068 - 6.337% x (verzamelinkomen - EUR 28,406) |
| EUR 76,818 or more | EUR 0 |

For taxpayers who have the AOW age for the whole of 2025:

| Verzamelinkomen | Algemene heffingskorting |
|---|---:|
| Up to and including EUR 28,406 | EUR 1,536 |
| EUR 28,407 up to and including EUR 76,817 | EUR 1,536 - 3.170% x (verzamelinkomen - EUR 28,406) |
| EUR 76,818 or more | EUR 0 |

For taxpayers who reach AOW age during 2025, do not interpolate in the workpack. Flag this for manual review in Mijn Belastingdienst because the Belastingdienst calculates the adjusted amount in the official form.

### Phase-out mechanism

For verzamelinkomen above the phase-out start:
- Reduction = phase-out percentage x (verzamelinkomen - phase-out threshold)
- The credit cannot become negative; it floors at EUR 0

### AOW-age adjustment

For taxpayers who have the AOW age for the whole year, use the AOW table above. For taxpayers who reach AOW age during 2025, mark the exact amount as a manual-review item in the official form.

## Arbeidskorting (labour tax credit)

The arbeidskorting applies to taxpayers with income from work (arbeidsinkomen): employment, self-employment, and certain work-related uitkeringen. Whether a uitkering counts depends on the situation — see "What qualifies as arbeidsinkomen" below. A blanket "no uitkering counts" is wrong: for example a Ziektewet-uitkering can count while the dienstbetrekking still exists.

For taxpayers who do not reach AOW age in 2025:

| Arbeidsinkomen | Arbeidskorting |
|---|---:|
| Up to and including EUR 12,169 | 8.053% x arbeidsinkomen |
| EUR 12,170 up to and including EUR 26,288 | EUR 980 + 30.030% x (arbeidsinkomen - EUR 12,169) |
| EUR 26,289 up to and including EUR 43,071 | EUR 5,220 + 2.258% x (arbeidsinkomen - EUR 26,288) |
| EUR 43,072 up to and including EUR 129,078 | EUR 5,599 - 6.510% x (arbeidsinkomen - EUR 43,071) |
| EUR 129,079 or more | EUR 0 |

For taxpayers who have the AOW age for the whole of 2025:

| Arbeidsinkomen | Arbeidskorting |
|---|---:|
| Up to and including EUR 12,169 | 4.029% x arbeidsinkomen |
| EUR 12,170 up to and including EUR 26,288 | EUR 491 + 15.023% x (arbeidsinkomen - EUR 12,169) |
| EUR 26,289 up to and including EUR 43,071 | EUR 2,612 + 1.130% x (arbeidsinkomen - EUR 26,288) |
| EUR 43,072 up to and including EUR 129,078 | EUR 2,802 - 3.257% x (arbeidsinkomen - EUR 43,071) |
| EUR 129,079 or more | EUR 0 |

For taxpayers who reach AOW age during 2025, mark the exact amount as a manual-review item in the official form.

### When the employer applied a higher arbeidskorting

The table is not always the last word. Where the employer applied a higher
arbeidskorting in the payroll than the table gives and the arbeidsinkomen is
not above EUR 43,072, the Belastingdienst takes over the employer's amount, up
to EUR 5,599 (EUR 2,802 at AOW age). So collect the arbeidskorting shown on
each jaaropgaaf, compare it with the table result, and where the jaaropgaaf
amount is higher record both figures as a portal review item instead of
presenting the table result as final.

### Phase-in and phase-out mechanism

The arbeidskorting has a multi-step calculation:
1. Low income range: the credit increases as a percentage of arbeidsinkomen
2. Middle income range: the credit continues increasing under the published table
3. High income range: from EUR 43,072 through EUR 129,078, the credit is reduced by the published phase-out formula
4. Zero point: from EUR 129,079, the credit is EUR 0

### What qualifies as arbeidsinkomen

For arbeidskorting, the Ziektewet outcome is **conditional**: it depends on the
employment relationship (dienstbetrekking). The agent must establish whether
the taxpayer was still employed when the benefit was received before treating
it as arbeidsinkomen. The official list (`bd_arbeidsinkomen_definition_2025`):

- Loon, a Ziektewet-uitkering and other income received because of the
  dienstbetrekking on which the employer must withhold loonheffing
- Profit from enterprise (winst uit onderneming) before ondernemersaftrek and
  mkb-winstvrijstelling, excluding the share received as medegerechtigde or
  winstdelende schuldeiser
- Fooien, aandelenoptierechten and other employment income on which the
  employer need not withhold loonheffing
- Foreign income from employment or an enterprise
- Income from other activities (resultaat uit overige werkzaamheden)
- A **vrijwillige Ziektewetuitkering** always counts

A statutory **WAZO benefit** (such as zwangerschaps- en bevallingsverlof) counts
as well, also for the period after the dienstbetrekking ended
(`bd_kg_wazo_arbeidsinkomen`; the general list above does not name it). An
employer's supplement on top of it counts only while the dienstbetrekking still
exists. This affects both the arbeidskorting and the IACK. Where the employer
paid the benefit out, it is usually already in the fiscaal loon on the
jaaropgaaf: count it once.

Exclusions the page names:
- A Ziektewet-uitkering from 2020 onward WITHOUT a dienstbetrekking
- Levensloop payments used for levensloopverlof when the taxpayer is 61 or
  older on 1 January

Pension, AOW, WW, WIA/WAO and alimentatie received are not on the official
list. Do not count them as arbeidsinkomen; where the taxpayer believes one counts, keep it as a manual-review item.

### AOW-age adjustment

For taxpayers who have the AOW age for the whole year, use the AOW table above. For taxpayers who reach AOW age during 2025, mark the exact amount as a manual-review item in the official form.

## Other heffingskortingen

Use these credits to ask the complete set of relevant questions and to review
the result produced by Mijn Belastingdienst. Do not infer eligibility from one
profile flag. The Belastingdienst online system calculates the credit after the
taxpayer answers the portal questions; the workpack keeps unresolved conditions
visible rather than forcing a result.

### Inkomensafhankelijke combinatiekorting (IACK)

source: bd_iack_2025, bd_iack_conditions, bd_fisin_2025_heffingskortingen

Screen all of these facts before describing IACK as a candidate:

- a child born after 31 December 2012 (therefore younger than 12 on
  1 January 2025, not "12 or younger");
- the child belongs to the taxpayer's household for at least 6 months
  (`bd_iack_conditions`, conditions for 2025 or later; Fiscale informatie 2025
  words it as at least 6 months registered at the taxpayer's address);
- arbeidsinkomen above EUR 6,145; and
- no fiscal partner, a fiscal partner for less than 6 months, or lower
  arbeidsinkomen than the relevant fiscal partner.

If the child was registered with the other parent, ask about co-parenting. Two
official pages give different tests, so this is always a manual-review item:
Fiscale informatie 2025, chapter 21 (`bd_fisin_2025_heffingskortingen`) asks
for at least 78 days in a period of 6 months in a repeating rhythm with each
parent; the IACK conditions page (`bd_iack_conditions`) defines co-ouderschap
from 2024 as at least 156 days per calendar year with each parent, recalculated
pro rata for a part year of at least 6 months. Record both tests and the
taxpayer's day counts, compare with the portal result, and do not convert either
into a generic shared-custody assumption. If the 6-month condition fails only
because the child died, retain the official death exception for manual review.

| Arbeidsinkomen (non-AOW-age) | IACK 2025 |
|---|---:|
| Up to and including EUR 6,145 | EUR 0 |
| EUR 6,146 up to and including EUR 32,223 | 11.45% x (arbeidsinkomen - EUR 6,145) |
| EUR 32,224 or more | EUR 2,986 (maximum) |

- With a fiscal partner of 6 months or longer, the lower-arbeidsinkomen partner
  is the candidate. If both partners' arbeidsinkomen is equal, only the older
  partner is the candidate. Multiple-partner or part-year cases stay manual
  review.
- Payout of the IACK to the least-earning partner was abolished from 2023
  (`bd_fisin_2025_heffingskortingen`).
- Co-ouderschap and the child-death exception are manual-review cases; ask the
  exact facts and verify the portal result rather than auto-calculating.
- If the taxpayer reaches AOW age during 2025, the adjusted amount is calculated by the Belastingdienst — mark it as a manual-review item.

### Ouderenkorting

source: bd_heffingskortingen_aow_2025_2026

For taxpayers who have reached the AOW age by **31 December 2025**.

| Verzamelinkomen | Ouderenkorting 2025 |
|---|---:|
| Up to and including EUR 45,308 | EUR 2,035 |
| EUR 45,309 up to and including EUR 58,875 | EUR 2,035 - 15% x (verzamelinkomen - EUR 45,308) |
| EUR 58,876 or more | EUR 0 |

### Alleenstaande-ouderenkorting

source: bd_heffingskortingen_aow_2025_2026

- Eligibility follows entitlement: the taxpayer must be **entitled to an AOW
  benefit for a single person** (alleenstaande). Do not substitute household or
  single-parent status for this AOW entitlement test.
- Fixed amount: EUR 531 for 2025 (EUR 540 for 2026).
- If a couple lives apart because one partner is in a care home, both may be entitled — flag for manual review.

### Jonggehandicaptenkorting

source: bd_jonggehandicaptenkorting_2025

- For taxpayers who receive a Wajong benefit or are entitled to Wajong support
  in finding work, and who do not receive the ouderenkorting
  (`bd_jonggehandicaptenkorting_2025`). Fiscale informatie 2025 words the first
  part as entitlement to a Wajong benefit (`bd_fisin_2025_heffingskortingen`).
- Fixed amount: EUR 909 for 2025 (EUR 923 for 2026).
- The UWV normally applies it; an employee gets it by filing the aangifte. Ask
  the Wajong facts explicitly and check that the portal result includes the
  credit — surface this as a review item.

### Levensloopverlofkorting

- Transitional arrangement for old levensloop savings; largely phased out. If the user reports an old levensloop balance, flag it for manual review.

## Applying credits in the workpack

AKW (kinderbijslag) is **not taxable box 1 income**. It may be recorded as
household context, but the agent must not add it to taxable benefits or tax it
as employment income.

1. Calculate the gross gecombineerde heffing (IB + premie volksverzekeringen) using the rates from box1-rates.md
2. Determine the algemene heffingskorting based on verzamelinkomen, not only box 1 income
3. Determine the arbeidskorting based on arbeidsinkomen only
4. Determine any other applicable credits
5. Net amount due = gross gecombineerde heffing (IB + premie volksverzekeringen) - total credits (minimum EUR 0; credits cannot create a refund on their own beyond the gross gecombineerde heffing, but combined with wage tax withholding they can result in a refund)

## Fiscal partner allocation

- The algemene heffingskorting is personal and cannot be allocated
- The arbeidskorting is personal and based on individual arbeidsinkomen
- Some credits (e.g., IACK) have specific partner allocation rules
- For possible payout of unused algemene heffingskorting to a low/no-income
  taxpayer (conditions from `bd_fisin_2025_heffingskortingen`, section 21.8),
  ask all of the following rather than using a "lesser earner" label:
  - Is there an unused portion after the taxpayer's own income tax and premiums?
  - Was the taxpayer born before 1963?
  - Did the taxpayer have the **same fiscal partner for more than 6 months**?
    Electing full-year treatment does not satisfy this duration test when the
    underlying partnership conditions lasted less than 6 months. The duration
    test is waived when that partner died in 2025.
  - Is the fiscal partner, after their own credits, sufficiently liable for
    Dutch tax and premiums to support a payout?
- The 2025 payout is at most EUR 3,068 (Fiscale informatie 2025 example; the
  `bd_tax_credit_payout_2025` page now lists only 2026 and 2027) and can be
  lower because of either partner's tax position. Keep the result as a portal-review item and never
  assume the maximum is payable.

## Notes

- These amounts are for tax year 2025 only. Credits are indexed annually.
- The phase-out thresholds and percentages are set by the government each year in the Belastingplan.
- In the workpack, show the credit calculation step by step so the taxpayer can verify the amounts against the online return.
- The Belastingdienst's online system calculates credits automatically, but the workpack should include the expected amounts for verification.
- AOW-age taxpayers get lower credit amounts; use the AOW tables above.

## Official sources

- `bd_kg_wazo_arbeidsinkomen` — KG:204:2026:9 Verloning (aanvulling) WAZO-uitkering (published 2026-07-07; explains art. 8.1 lid 2 onderdeel d Wet IB 2001, unchanged since 2013): https://kennisgroepen.belastingdienst.nl/publicaties/kg20420269-verloning-aanvulling-wazo-uitkering/
- `bd_general_tax_credit_2025` — Tabel algemene heffingskorting 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/algemene_heffingskorting/tabel-algemene-heffingskorting-2025
- `bd_labour_tax_credit_2025` — Tabel arbeidskorting 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/arbeidskorting/tabel-arbeidskorting-2025
- `bd_tax_credit_payout_2025` — Heffingskortingen laten uitbetalen: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/heffingskortingen-laten-uitbetalen (rolling page — checked 2026-12-17)
- `bd_iack_conditions` — Inkomensafhankelijke combinatiekorting (IACK) - voorwaarden: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/inkomensafhankelijke_combikorting/inkomensafhankelijke-combinatiekorting
- `bd_fisin_2025_heffingskortingen` — Fiscale informatie 2025, hoofdstuk 21 -- Heffingskortingen: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/heffingskortingen
- `bd_box1_rates_2025` — Box 1: uitleg en tarieven: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1 (rolling page — checked 2026-12-17)
- `bd_iack_2025` — Tabel inkomensafhankelijke combinatiekorting 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/inkomensafhankelijke_combikorting/inkomensafhankelijke-combinatiekorting-2025
- `bd_heffingskortingen_aow_2025_2026` — Heffingskortingen voor AOW-gerechtigden (ouderenkorting en alleenstaande-ouderenkorting): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/heffingskortingen_voor_aow_gerechtigden (rolling page — checked 2026-12-17)
- `bd_jonggehandicaptenkorting_2025` — Jonggehandicaptenkorting: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/jonggehandicaptenkorting
- `bd_heffingskortingen_how_2025` — Hoe werken heffingskortingen?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/hoe_werken_heffingskortingen
- `bd_arbeidsinkomen_definition_2025` — Arbeidsinkomen (inkomen uit werk voor arbeidskorting): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/arbeidskorting/inkomen_uit_werk
