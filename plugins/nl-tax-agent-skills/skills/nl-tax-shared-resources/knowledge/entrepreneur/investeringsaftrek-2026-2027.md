# Rule note: Investeringsaftrek 2026 and 2027 (KIA, EIA, MIA)

source_ids: rijk_2027_changes_list, bd_kia_2026, bd_fisin2026_h8, bd_fisin2027_h8, stcrt_2024_40369_milieulijst, stcrt_2025_40676_milieulijst, rvo_eia_aanvragen
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: 2026, 2027
status: active
last_checked: "2026-12-25"
review_status: reviewed
review_basis: agent_verified

Figures for 2026 and 2027. The method (when an amount counts as invested,
payment and first use, excluded assets, a vof or maatschap, events counted as
a disposal) is in
[investeringsaftrek 2025](../years/2025/entrepreneur/investeringsaftrek.md):
take the method from there and every amount from here.

## Kleinschaligheidsinvesteringsaftrek (KIA)

Total qualifying investment in the calendar year:

| | 2026 | 2027 |
|---|---|---|
| No KIA | EUR 2,900 or less | up to EUR 3,000 |
| 28% of the investment | EUR 2,901 to 71,683 | above EUR 3,000 to 72,797 |
| Fixed maximum | EUR 20,072, up to EUR 132,746 | EUR 20,384, up to EUR 134,810 |
| Maximum minus 7.56% of the part above | EUR 132,746, up to EUR 398,236 | EUR 134,810, up to EUR 404,428 |
| No KIA | above EUR 398,236 | above EUR 404,428 |

- Each asset must cost at least EUR 450.
- The printed maximum is rounded: 28% of EUR 72,797 is EUR 20,383, the table
  says EUR 20,384. Use the table.
- For 2027 the source is the ministry's parameter table, which gives the band
  edges but no wording for exactly EUR 3,000; it follows the 2026 pattern here.
- A passenger car not intended for professional transport of persons gets no
  KIA or EIA.

**Example:** EUR 10,000 of qualifying equipment in 2027 gives a KIA of
EUR 2,800, which lowers the profit.

## Desinvesteringsbijtelling

Selling or giving away assets within 5 years from the start of the investment
year can add part of the deduction back. Nothing is added when the disposals
are not above EUR 2,900 (2026) or EUR 3,000 (2027).

## EIA and MIA

| | 2026 | 2027 |
|---|---:|---:|
| EIA | 40% | 45.5% |
| Maximum energy investments for EIA | EUR 153,000,000 | EUR 155,000,000 |
| MIA, by Milieulijst category | 45%, 36% or 27% | 45%, 36% or 27% |
| Minimum per asset, EIA and MIA | EUR 2,500 | EUR 2,500 |

- Report the investment to RVO within 3 months. For EIA the 3 months start on
  the day of the order or purchase agreement, not the quote, delivery, invoice
  or payment. For something the business makes itself they start at the end of
  the quarter in which the costs were made, or on the day it is taken into use
  if that is earlier.
- EIA and MIA cannot both be used for the same asset.
- **MIA maximum 2026:** EUR 25,000,000 per taxpayer per year and per asset
  (Milieulijst regulation), lower for some codes. The Fiscale informatie
  chapters print EUR 153,000,000 (2026) and EUR 155,000,000 (2027) under MIA,
  which are the EIA amounts: do not use them as the MIA maximum. The 2027
  Milieulijst regulation was not found on 22 December 2026, so state no
  confirmed 2027 MIA maximum.

## Official sources

- `rijk_2027_changes_list` — Ministerie van Financiën, Overzicht belastingwijzigingen per 1 januari 2027 (tables 22 and 24, section 2.2.4): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
- `bd_kia_2026` — Kleinschaligheidsinvesteringsaftrek 2026: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/veranderingen-inkomstenbelasting-2026/investeringsaftrek-2026/kleinschaligheidsinvesteringsaftrek-2026
- `bd_fisin2026_h8` — Fiscale informatie 2026, hoofdstuk 8 - Ondernemersaftrek en investeringsaftrek: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/ondernemersaftrek_en_investeringsaftrek
- `bd_fisin2027_h8` — Fiscale informatie 2027, hoofdstuk 8 -- Ondernemersaftrek en investeringsaftrek: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/ondernemersaftrek_en_investeringsaftrek
- `stcrt_2024_40369_milieulijst` — Wijziging Aanwijzingsregeling milieu-investeringen, Milieulijst 2025 (article 3, maximum EUR 25 million): https://zoek.officielebekendmakingen.nl/stcrt-2024-40369.html
- `stcrt_2025_40676_milieulijst` — Wijziging Aanwijzingsregeling milieu-investeringen, Milieulijst 2026: https://zoek.officielebekendmakingen.nl/stcrt-2025-40676.html
- `rvo_eia_aanvragen` — RVO, EIA aanvragen (start of the 3-month period): https://www.rvo.nl/subsidies-financiering/eia/ondernemers/aanvragen
