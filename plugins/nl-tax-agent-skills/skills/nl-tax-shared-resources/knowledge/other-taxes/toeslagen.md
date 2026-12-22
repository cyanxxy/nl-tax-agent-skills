# Rule note: Toeslagen (zorg-, huur- and kinderopvangtoeslag, kindgebonden budget), 2026 and 2027

source_ids: dt_wijzigingen_2027, dt_zorgtoeslag_voorwaarden, dt_zorgtoeslag_inkomen, dt_zorgtoeslag_vermogen, dt_zorgtoeslag_bedragen, dt_zorgtoeslag_18_jaar, dt_huurtoeslag_voorwaarden, dt_huurtoeslag_woningen, dt_huurtoeslag_2026, dt_huurtoeslag_vermogen, dt_huurtoeslag_kind_inkomen, dt_huurtoeslag_medebewoner, dt_huurtoeslag_bijzonder_inkomen, dt_kgb_voorwaarden, dt_kgb_vermogen, dt_kgb_inkomen, dt_kgb_kind_inkomen, dt_kgb_stoppen, dt_kot_voorwaarden, dt_infoblad_kot_2027, dt_kot_uurtarief, dt_kot_werkloos, dt_kot_zzp, dt_toetsingsinkomen, dt_toetsingsinkomen_wijziging, dt_wisselend_inkomen, dt_vermogen, dt_bijzonder_vermogen, dt_vermogen_verdelen, dt_10_procent_regeling, dt_deel_jaar_partner, dt_toeslagpartner, dt_toeslagpartner_hulpmiddel, bd_fiscal_partnership, dt_aanvraagtermijn, dt_voorschotbeschikking, dt_infoblad_zorgtoeslag_2027, dt_infoblad_huurtoeslag_2027, dt_infoblad_kgb_2027, dt_proefberekening, dt_wijzigingen_doorgeven, dt_wijziging_ingang, dt_verhuizing, dt_definitieve_berekening, dt_definitieve_berekening_uitleg, dt_betalingsregeling, dt_klein_bedrag, dt_bezwaar, dt_bezwaar_definitief, dt_herziening, bd_box1_rates_2027, bd_opgaaf_werkelijk_rendement_vraag, rijk_huurtoeslag_werking, stcrt_2026_39507_huurtoeslag, stcrt_2026_43045_kgb, stcrt_2025_43553_kgb, stb_2026_391_kot, stb_2025_233_kot, kst_37020_szw_begroting, kst_36923_9, kst_36932_3, rijk_szw_2027, rijk_szw_2026, rijk_kinderopvang_2029, wet_kindgebonden_budget, wet_huurtoeslag
workflow: knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-22"
review_status: reviewed
review_basis: agent_verified

The agent read the official pages below on 22 December 2026. No human or
tax-professional review has taken place.

## Contents

- Scope of this note
- Income: toetsingsinkomen
- Assets: vermogen on 1 January
- Toeslagpartner and fiscale partner
- Zorgtoeslag
- Huurtoeslag
- Kindgebonden budget
- Kinderopvangtoeslag
- Applying and reporting changes
- Definitieve berekening, repaying and bezwaar
- Where official pages differ
- Developer instruction
- Common failure
- Official sources

## Scope of this note

Rule answers only, for 2026 and 2027; 2025 only where it still matters. The
plugin has no toeslagen workflow and prepares no application. This note does
not replace the official
[proefberekening](https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/hulpmiddel-proefberekening-toeslagen),
which gives the person's own amount. That tool does not suit kindgebonden
budget or kinderopvangtoeslag when living abroad, bijzonder vermogen, or some
special huurtoeslag situations.

## Income: toetsingsinkomen

- With an income tax return it is the verzamelinkomen on the definitive aanslag:
  box 1, 2 and 3 income minus the persoonsgebonden aftrekposten. Without a
  return it is the belastbaar loon on the jaaropgaaf.
- It is always whole-year income. The toeslagpartner's income is added, and for
  huurtoeslag that of medebewoners. Someone who was partner or medebewoner for
  part of the year counts with full-year income, only for the months together.
- More deductions (mortgage interest, gifts, partneralimentatie paid, some care
  costs) lower it. A set-off box 1 loss does not. For an entrepreneur it is not
  the profit but the verzamelinkomen, after zelfstandigenaftrek and
  mkb-winstvrijstelling.
- Box 3 income counts: in 2026 when assets exceed EUR 59,357 (EUR 118,714 with
  a partner); for 2027 see
  [box3-provisional.md](../years/2027/provisional/box3-provisional.md). A lower
  werkelijk rendement can raise a toeslag but does not change the asset test.
- Also counts: ontslagvergoeding, partneralimentatie received, foreign and
  internationally exempt income. Does not count: toeslagen, kinderbijslag,
  studiefinanciering, child alimony and an income tax refund.
- **Huurtoeslag only:** bijzonder inkomen can be left out on request, such as
  back pay over earlier years or the commutation of a small pension (in 2026
  under EUR 632.63 gross a year per pension). Form *Verzoek bijzondere situatie
  huurtoeslag*, up to 5 years after the year.
- During the year the person estimates it; a voorlopige aanslag shows the
  verzamelinkomen to use. Estimating slightly high limits repayment.
- 10%-regeling: if an ex-partner or former medebewoner earned more after
  leaving, the person can ask to leave the rise out when the earlier income was
  at least 10% lower. Entrepreneurs have an extra condition.

## Assets: vermogen on 1 January

| Maximum on 1 January | 2027 | 2026 | 2025 |
|---|---:|---:|---:|
| Zorgtoeslag and kindgebonden budget, no partner | EUR 119,122 | EUR 146,011 | EUR 141,896 |
| Zorgtoeslag and kindgebonden budget, with toeslagpartner | EUR 158,748 | EUR 184,633 | EUR 179,429 |
| Huurtoeslag, no partner | EUR 39,480 | EUR 38,479 | EUR 37,395 |
| Huurtoeslag, with toeslagpartner | EUR 78,960 | EUR 76,958 | EUR 74,790 |
| Huurtoeslag, each medebewoner | EUR 39,480 | EUR 38,479 | EUR 37,395 |

Kinderopvangtoeslag has no asset limit.

- Above the limit on 1 January means no right for the whole year. Going above it
  later has no effect until the next 1 January.
- Green investments count; the own home and car do not. Assets of children
  under 18 count with the parents.
- Assets of someone who is toeslagpartner or medebewoner for only part of the
  year do not count that year; the limit for one person applies. If such a
  couple chooses whole-year fiscal partnership, the asset split in the return
  can push one of them over it. Only for huurtoeslag can Dienst Toeslagen
  re-divide on request, up to 5 years after the year.
- Bijzonder vermogen, such as smartengeld, can be left out on request.

## Toeslagpartner and fiscale partner

A person has at most one toeslagpartner. From 2027 it is:

- the spouse or geregistreerd partner, also at another address (for huurtoeslag
  that partner then does not count); or
- a person registered at the same address, both 18 or older, with one of: a
  notarial samenlevingscontract, a child together or recognised, partner for the
  pension scheme, or a jointly owned home where both live.

It starts on the first of the month after the change. Through 2026 a
samengesteld gezin (living together with a minor child of one of them) and
having been toeslagpartners the year before also counted. Income tax keeps both
grounds, at least until tax year 2030, so from 2027 people can be fiscale
partners without being toeslagpartners.

## Zorgtoeslag

For people of 18 or older with a Dutch zorgverzekering and income and assets
below the limits. Living or working abroad, or not having Dutch nationality,
has its own rules.

| | 2027 | 2026 | 2025 |
|---|---:|---:|---:|
| Maximum income, no partner | EUR 43,017 | EUR 40,857 | EUR 39,719 |
| Maximum joint income, with partner | EUR 54,290 | EUR 51,142 | EUR 50,206 |
| Maximum per month, no partner | EUR 140 | EUR 129 | |
| Maximum per month, with partner | EUR 270 | EUR 246 | |

Someone who turns 18 can get it from the next month. The parents' income does
not count, also when they pay the premium.

## Huurtoeslag

For tenants of 18 or older (exceptions exist) of a zelfstandige woonruimte (own
front door, kitchen, toilet, shower or bath) in the Netherlands, with a rental
contract, all residents registered there, provable rent payments, and income
and assets not too high. The tenant, toeslagpartner and medebewoners of 18 or
older must have Dutch nationality or be legally resident. Rooms usually do not qualify, a woonboot never.

Since 2026 the rent is no longer a condition: rent above the maximum is only
left out of the calculation. The youth limit covers households where everyone is
under 21 (2025: 23), and service costs no longer count, only the kale huur.

| Per month | 2027 | 2026 |
|---|---:|---:|
| Rent above this gives no extra toeslag | EUR 959.71 | EUR 932.93 |
| Same, everyone under 21 | EUR 517.14 | EUR 498.20 |
| Kwaliteitskortingsgrens | EUR 517.14 | EUR 498.20 |
| Aftoppingsgrens, 1 or 2 persons | EUR 740.12 | EUR 713.02 |
| Aftoppingsgrens, 3 or more persons | EUR 793.18 | EUR 764.14 |
| Basishuur, single / multi-person household | EUR 212.70 / EUR 210.89 | EUR 202.52 / EUR 200.71 |

Toeslag on the rent in 2027, before the income reduction: 0% up to the
basishuur, 100% up to the kwaliteitskortingsgrens, 65% up to the
aftoppingsgrens, 40% up to EUR 959.71. It falls gradually above an income of
EUR 24,150 (single) or EUR 32,475 (multi-person household). There is no fixed
income limit; it depends on rent, age and household.

Income of a child living at home counts, less EUR 6,380 in 2027 (EUR 6,218 in
2026) through the year it turns 23. An onderhuurder is not a medebewoner. From
2027 a Ukrainian refugee living in the home is.

## Kindgebonden budget

For parents of children under 18 who get kinderbijslag (at 16 and 17 not always
required). Someone who already gets another toeslag need not apply. There is no
fixed income limit.

| Maximum per year | 2027 | 2026 |
|---|---:|---:|
| Each child | EUR 2,716 | EUR 2,580 |
| Extra per child aged 12 to 15 | EUR 743 | EUR 724 |
| Extra per child aged 16 or 17 | EUR 990 | EUR 964 |
| Extra for a single parent | EUR 3,505 | EUR 3,416 |
| Falls from this income, single parent | EUR 30,910 | EUR 29,736 |
| Falls from this joint income, partners | EUR 40,560 | EUR 39,141 |
| Reduction on income above that | 8.05% | 7.60% |

It runs through the month in which the child turns 18. The child's own income
does not count; its assets do.

## Kinderopvangtoeslag

The parent and any toeslagpartner both work (also as ZZP), study, follow an
inburgering or traject naar werk, or are promovendus (from 2027 all promovendi).
The care is LRK-registered with a written contract, the child is registered at
the address and not yet in secondary school, and the parent pays an own
contribution. All 2026 costs must be paid before 1 July 2027.

| Maximum hourly rate | 2027 | 2026 | 2025 |
|---|---:|---:|---:|
| Dagopvang | EUR 11.60 | EUR 11.23 | EUR 10.71 |
| Buitenschoolse opvang | EUR 10.31 | EUR 9.98 | EUR 9.52 |
| Gastouder | EUR 8.77 | EUR 8.49 | EUR 8.10 |

The toeslag is a percentage of the hours (at most 230 per child per month) times
the price paid, up to the maximum rate. Rows from the full Staatsblad table:

| Joint toetsingsinkomen, 2027 | First child | Each further child |
|---|---:|---:|
| Up to EUR 71,903 | 96.0% | 96.0% |
| EUR 99,426 to 103,355 | 79.4% | 92.4% |
| EUR 147,251 to 151,278 | 53.6% | 86.5% |
| From EUR 179,459 | 39.1% | 81.2%, falling to 69.7% from EUR 243,877 |

In 2026 96.0% applied up to EUR 56,412; the lowest rates were 36.5% (first
child, from EUR 165,658) and 68.2% (further children, from EUR 235,698).

After job loss or stopping a business the right continues for 3 months from the
first of the next month; unused hours can then be used until the end of the year.
A bill sent to the Tweede Kamer on 16 December 2026 would replace this toeslag
from 1 January 2029. It is not law.

## Applying and reporting changes

- Zorgtoeslag, huurtoeslag and kindgebonden budget can be requested until
  31 December of the next year: **2025 through 31 December 2026**, 2026 through
  31 December 2027, 2027 through 31 December 2028. Uitstel for the income tax
  return (own, toeslagpartner's, or for huurtoeslag a medebewoner's) extends it.
- Kinderopvangtoeslag: within 3 months. For care from 1 May apply by 31 July; an
  application in October gives toeslag from 1 July.
- Application and changes go through Mijn toeslagen. Payment is around the 20th
  for the following month.
- Report changes within 4 weeks, preferably at once: income, deductions, rent,
  household, childcare hours. Kinderopvangtoeslag changes per day, the other
  three per whole month.
- **Moving**: the address goes only to the gemeente. With huurtoeslag, report
  the new rent, or stop the toeslag if the new home does not qualify.
- **Child turns 18**: kindgebonden budget for that child stops, the child can
  apply for zorgtoeslag, and for huurtoeslag it becomes a medebewoner with its
  own asset limit.

## Definitieve berekening, repaying and bezwaar

- For 2026, without a tax return in the household, the definitieve berekening
  comes between the end of June and 31 December 2027; with returns, within
  6 months after everyone in the household has an aanslag. A later income change
  always gives a new berekening.
- On a definitieve berekening received in 2027, EUR 124 or less per toeslag need
  not be repaid. This does not apply to a revised voorschotbeschikking.
- Repaying in up to 24 months needs no request: pay the first instalment before
  the date in the letter. Interest is 4.3% since 1 January 2026. If that is
  unaffordable, ask for a persoonlijke betalingsregeling.
- Before the definitieve berekening, correct wrong data by reporting a change.
  Bezwaar is due within 6 weeks after the date of the decision; on a definitieve
  berekening the decision comes within 12 weeks, extendable by 6.
- Too late for bezwaar: ask for herziening within 5 years after the toeslag year
  (2025: by 31 December 2030), or within 1 year after a late definitieve
  berekening.

## Where official pages differ

- Kindgebonden budget 2027: the SZW budget table shows EUR 2,653 per child and a
  steeper reduction from EUR 61,917. It assumed bill 36 923, which the
  minister intends to withdraw. Use the Staatscourant amounts of 8 December
  2026 above.
- Reporting: one page says both "binnen 4 weken" and "meteen".
- Aftoppingsgrens 2027: the explanation page says single or multi-person
  household; the law uses 1 or 2 against 3 or more persons, and the 2027
  regulation only replaces the amounts. This note follows the law.
- Zorgtoeslag at 18: that page still describes a toeslagpartner under 18; the
  partner tool says both must be 18 or older from 2027.

## Developer instruction

- Answer the rule question, state the toeslag year, name the official page, and
  say once that the agent checked this note against the official pages and no
  tax professional reviewed it.
- Call an amount worked out from this note an indication and give the
  proefberekening link; the person fills it in.
- When a return or voorlopige aanslag changes the verzamelinkomen, mention that
  the income for toeslagen must be reported too. Never create an income-tax field
  for a toeslag.

## Common failure

Do not use the 2026 asset limits for 1 January 2027. Do not say that a high rent
blocks huurtoeslag from 2026. Do not assume fiscale partners are toeslagpartners.
"No fixed income limit" does not mean income is ignored.

## Official sources

- `dt_wijzigingen_2027` — Wat verandert er in 2027 voor uw toeslagen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen-2027/topics/veranderingen-toeslagen-2027 (rolling page — checked 2026-12-22)
- `dt_zorgtoeslag_voorwaarden` — Voorwaarden voor zorgtoeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/zorgtoeslag/voorwaarden/voorwaarden-zorgtoeslag (rolling page — checked 2026-12-22)
- `dt_zorgtoeslag_inkomen` — Hoe hoog mag mijn inkomen zijn voor zorgtoeslag?: https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/maximaal-inkomen-voor-zorgtoeslag (rolling page — checked 2026-12-22)
- `dt_zorgtoeslag_vermogen` — Uw vermogen voor de zorgtoeslag mag niet te hoog zijn: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/zorgtoeslag/voorwaarden/vermogen (rolling page — checked 2026-12-22)
- `dt_zorgtoeslag_bedragen` — Hoeveel zorgtoeslag krijg ik iedere maand uitbetaald?: https://www.belastingdienst.nl/wps/wcm/connect/nl/zorgtoeslag/content/hoeveel-zorgtoeslag (rolling page — checked 2026-12-22)
- `dt_zorgtoeslag_18_jaar` — Als je 18 jaar wordt, kun je zorgtoeslag krijgen: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/zorgtoeslag/voorwaarden/ik-ben-meerderjarig (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_voorwaarden` — Voorwaarden voor huurtoeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/huurtoeslag/voorwaarden/voorwaarden (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_woningen` — Voor welke woningen kan ik huurtoeslag krijgen en voor welke niet?: https://www.belastingdienst.nl/wps/wcm/connect/nl/huurtoeslag/content/voor-welke-woningen-huurtoeslag (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_2026` — Huurtoeslag verandert vanaf 2026: meer mensen krijgen recht op deze toeslag: https://www.belastingdienst.nl/wps/wcm/connect/nl/huurtoeslag/content/huurtoeslag-verandert-vanaf-2026 (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_vermogen` — Uw vermogen mag voor de huurtoeslag niet te hoog zijn: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/huurtoeslag/uw-vermogen-is-niet-te-hoog-voor-de-huurtoeslag/vermogen-huurtoeslag (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_kind_inkomen` — Mijn kind woont thuis en verdient geld. Heeft dat gevolgen voor mijn huurtoeslag?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/huurtoeslag/uw-inkomen-is-niet-te-hoog-voor-de-huurtoeslag/ik-heb-thuiswonende-kinderen-met-inkomen (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_medebewoner` — Wanneer is iemand mijn medebewoner voor de huurtoeslag?: https://www.belastingdienst.nl/wps/wcm/connect/nl/huurtoeslag/content/wie-telt-als-medebewoner (rolling page — checked 2026-12-22)
- `dt_huurtoeslag_bijzonder_inkomen` — Bijzonder inkomen en huurtoeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/huurtoeslag/uw-inkomen-is-niet-te-hoog-voor-de-huurtoeslag/bijzonder-inkomen-huurtoeslag (rolling page — checked 2026-12-22)
- `dt_kgb_voorwaarden` — Kan ik kindgebonden budget krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kindgebonden-budget/content/kan-ik-kindgebonden-budget-krijgen (rolling page — checked 2026-12-22)
- `dt_kgb_vermogen` — Uw vermogen voor kindgebonden budget mag niet te hoog zijn: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/kindgebonden-budget/voorwaarden/vermogen (rolling page — checked 2026-12-22)
- `dt_kgb_inkomen` — Hoe hoog mag mijn inkomen zijn voor kindgebonden budget?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kindgebonden-budget/content/maximaal-inkomen-kindgebonden-budget (rolling page — checked 2026-12-22)
- `dt_kgb_kind_inkomen` — Mijn kind heeft inkomen - wat betekent dit voor mijn kindgebonden budget?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kindgebonden-budget/content/inkomen-kind-kindgebonden-budget (rolling page — checked 2026-12-22)
- `dt_kgb_stoppen` — Ik wil mijn kindgebonden budget stoppen - hoe doe ik dat?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kindgebonden-budget/content/wanneer-kindgebonden-budget-stoppen (rolling page — checked 2026-12-22)
- `dt_kot_voorwaarden` — Kan ik kinderopvangtoeslag krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kinderopvangtoeslag/content/kan-ik-kinderopvangtoeslag-krijgen (rolling page — checked 2026-12-22)
- `dt_infoblad_kot_2027` — Informatieblad kinderopvangtoeslag 2027 (PDF): https://download.belastingdienst.nl/toeslagen/docs/informatieblad_kinderopvangtoeslag_tg7231z71pl.pdf (checked 2026-12-22)
- `dt_kot_uurtarief` — Maximale uurprijs voor de kinderopvangtoeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/kinderopvangtoeslag/hoeveel-kinderopvangtoeslag-kan-ik-krijgen/maximaal-uurtarief-voor-de-kinderopvang (rolling page — checked 2026-12-22)
- `dt_kot_werkloos` — Ik heb geen werk meer - wat betekent dit voor mijn kinderopvangtoeslag?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kinderopvangtoeslag/content/ik-raak-werkloos (rolling page — checked 2026-12-22)
- `dt_kot_zzp` — Ik ben ondernemer, zzp'er of freelancer - kan ik kinderopvangtoeslag krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/kinderopvangtoeslag/content/ik-ben-zpp-er (rolling page — checked 2026-12-22)
- `dt_toetsingsinkomen` — Het inkomen dat telt voor toeslagen is het 'toetsingsinkomen': https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/inkomen (rolling page — checked 2026-12-22)
- `dt_toetsingsinkomen_wijziging` — Waardoor kan mijn toetsingsinkomen veranderen?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/inkomen/waardoor-kan-mijn-toetsingsinkomen-veranderen (rolling page — checked 2026-12-22)
- `dt_wisselend_inkomen` — Ik heb een wisselend inkomen - heb ik recht op toeslagen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/ik-heb-een-wisselend-inkomen-heb-ik-recht-op-toeslagen (rolling page — checked 2026-12-22)
- `dt_vermogen` — Hoeveel vermogen mag ik hebben als ik toeslag krijg?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/vermogen (rolling page — checked 2026-12-22)
- `dt_bijzonder_vermogen` — Vermogen dat niet telt voor huurtoeslag, zorgtoeslag en kindgebonden budget: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/vermogen/bijzonder-vermogen (rolling page — checked 2026-12-22)
- `dt_vermogen_verdelen` — Vermogen verdelen als u maar een deel van het jaar een toeslagpartner hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/vermogen-verdelen-belastingaangifte-toeslagen (rolling page — checked 2026-12-22)
- `dt_10_procent_regeling` — Ik moet toeslag terugbetalen omdat mijn ex-partner of een oud-bewoner meer is gaan verdienen. Wat kan ik doen?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/inkomen/deel-van-het-jaar-een-toeslagpartner/10-procent-regeling-uit-elkaar (rolling page — checked 2026-12-22)
- `dt_deel_jaar_partner` — Ik heb een deel van het jaar een toeslagpartner of medebewoner: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen/inkomen/deel-van-het-jaar-een-toeslagpartner/deel-van-het-jaar-een-toeslagpartner-of-medebewoner (rolling page — checked 2026-12-22)
- `dt_toeslagpartner` — Toeslagpartner voor de toeslagen: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/toeslagpartner (rolling page — checked 2026-12-22)
- `dt_toeslagpartner_hulpmiddel` — Heb ik een toeslagpartner?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/hulpmiddel-heb-ik-een-toeslagpartner (rolling page — checked 2026-12-22)
- `bd_fiscal_partnership` — Fiscaal partnerschap - Wanneer ben ik fiscaal partner?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/relatie_familie_en_gezondheid/relatie/fiscaal_partnerschap/fiscaal_partnerschap (rolling page — checked 2026-12-22)
- `dt_aanvraagtermijn` — Tot wanneer kan ik een toeslag aanvragen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/tot-wanneer-kan-ik-toeslag-aanvragen (rolling page — checked 2026-12-22)
- `dt_voorschotbeschikking` — Ik krijg een voorschotbeschikking van toeslagen - wat is dat?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/voorschotbeschikking-toeslagen (rolling page — checked 2026-12-22)
- `dt_infoblad_zorgtoeslag_2027` — Informatieblad zorgtoeslag 2027 (PDF): https://download.belastingdienst.nl/toeslagen/docs/informatieblad_zorgtoeslag_tg7211z71pl.pdf (checked 2026-12-22)
- `dt_infoblad_huurtoeslag_2027` — Informatieblad huurtoeslag 2027 (PDF): https://download.belastingdienst.nl/toeslagen/docs/informatieblad_huurtoeslag_tg7201z71pl.pdf (checked 2026-12-22)
- `dt_infoblad_kgb_2027` — Informatieblad kindgebonden budget 2027 (PDF): https://download.belastingdienst.nl/toeslagen/docs/informatieblad_kindgebonden_budget_tg7221z71pl.pdf (checked 2026-12-22)
- `dt_proefberekening` — Proefberekening toeslagen: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/hulpmiddel-proefberekening-toeslagen (rolling page — checked 2026-12-22)
- `dt_wijzigingen_doorgeven` — Wijzigingen doorgeven voor uw toeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/wijzigingen_doorgeven/wijzigingen_doorgeven (rolling page — checked 2026-12-22)
- `dt_wijziging_ingang` — Ik wil een wijziging doorgeven voor mijn toeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/wijzigingen_doorgeven/ik_wil_een_wijziging_doorgeven/ik-wil-een-wijziging-doorgeven (rolling page — checked 2026-12-22)
- `dt_verhuizing` — Ik ga verhuizen - moet ik iets aan jullie doorgeven?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/moet-ik-mijn-verhuizing-doorgeven (rolling page — checked 2026-12-22)
- `dt_definitieve_berekening` — Wanneer krijg ik de definitieve berekening van mijn toeslag?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslagen/content/wanneer-krijg-ik-de-definitieve-berekening-van-mijn-toeslag (rolling page — checked 2026-12-22)
- `dt_definitieve_berekening_uitleg` — Definitieve berekening van mijn toeslagen: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/uitbetaling_toeslagen/berekening/definitieve-berekening/wat-is-een-definitieve-berekening (rolling page — checked 2026-12-22)
- `dt_betalingsregeling` — Kan ik een betalingsregeling krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslag-terugbetalen/content/kan-ik-een-betalingsregeling-krijgen (rolling page — checked 2026-12-22)
- `dt_klein_bedrag` — Een klein bedrag aan toeslag terugbetalen: wanneer wel en wanneer niet?: https://www.belastingdienst.nl/wps/wcm/connect/nl/toeslag-terugbetalen/content/klein-bedrag-aan-toeslag-terugbetalen (rolling page — checked 2026-12-22)
- `dt_bezwaar` — Bezwaar maken tegen een beslissing over uw toeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/niet_met_ons_eens_toeslagen/bezwaar_maken/ik_wil_bezwaar_maken (rolling page — checked 2026-12-22)
- `dt_bezwaar_definitief` — Bezwaar tegen de definitieve berekening van uw toeslag: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/niet_met_ons_eens_toeslagen/bezwaar_maken/hoe-maak-ik-bezwaar-tegen-een-definitieve-berekening (rolling page — checked 2026-12-22)
- `dt_herziening` — Verzoek om een beslissing over een toeslag te herzien: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/niet_met_ons_eens_toeslagen/verzoek-om-een-beslissing-over-een-toeslag-te-herzien (rolling page — checked 2026-12-22)
- `bd_box1_rates_2027` — Box 1: inkomen uit werk en woning (tarieven 2027): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1 (rolling page — checked 2026-12-22)
- `bd_opgaaf_werkelijk_rendement_vraag` — Forum Fiscaal Dienstverleners, Formulier Opgaaf werkelijk rendement: https://fiscaaldienstverleners.belastingdienst.nl/actueel/vraag-en-antwoord/formulier-opgaaf-werkelijk-rendement/ (rolling page — checked 2026-12-22)
- `rijk_huurtoeslag_werking` — Volkshuisvesting Nederland, Werking en berekening huurtoeslag: https://www.volkshuisvestingnederland.nl/onderwerpen/huren-en-wonen/huurtoeslag/werking-en-berekening-huurtoeslag (rolling page — checked 2026-12-22)
- `stcrt_2026_39507_huurtoeslag` — Staatscourant 2026, 39507, Regeling huurtoeslagbedragen 2027: https://zoek.officielebekendmakingen.nl/stcrt-2026-39507.html (checked 2026-12-22)
- `stcrt_2026_43045_kgb` — Staatscourant 2026, 43045, Mededeling SZW bedragen per 1 januari 2027: https://zoek.officielebekendmakingen.nl/stcrt-2026-43045.html (checked 2026-12-22)
- `stcrt_2025_43553_kgb` — Staatscourant 2025, 43553, Mededeling SZW bedragen per 1 januari 2026: https://zoek.officielebekendmakingen.nl/stcrt-2025-43553.html (checked 2026-12-22)
- `stb_2026_391_kot` — Staatsblad 2026, 391, Besluit kinderopvangtoeslag 2027: https://zoek.officielebekendmakingen.nl/stb-2026-391.html (checked 2026-12-22)
- `stb_2025_233_kot` — Staatsblad 2025, 233, Besluit kinderopvangtoeslag 2026: https://zoek.officielebekendmakingen.nl/stb-2025-233.html (checked 2026-12-22)
- `kst_37020_szw_begroting` — Kamerstuk 37 020 XV, nr. 2, SZW budget 2027 (table 107): https://zoek.officielebekendmakingen.nl/kst-37020-XV-2.html (checked 2026-12-22)
- `kst_36923_9` — Kamerstuk 36 923, nr. 9, announced withdrawal of the bill (18 September 2026): https://zoek.officielebekendmakingen.nl/kst-36923-9.html (checked 2026-12-22)
- `kst_36932_3` — Kamerstuk 36 932, nr. 3, explanatory memorandum on toeslagpartners: https://zoek.officielebekendmakingen.nl/kst-36932-3.html (checked 2026-12-22)
- `rijk_szw_2027` — Rijksoverheid, SZW: wat verandert er op 1 januari 2027?: https://www.rijksoverheid.nl/actueel/nieuws/2026/12/16/szw-wat-verandert-er-op-1-januari-2027 (checked 2026-12-22)
- `rijk_szw_2026` — Rijksoverheid, SZW: Wat verandert er op 1 januari 2026?: https://www.rijksoverheid.nl/actueel/nieuws/2025/12/16/wat-verandert-er-op-1-januari-2026 (checked 2026-12-22)
- `rijk_kinderopvang_2029` — Rijksoverheid, Kabinet schaft kinderopvangtoeslag definitief af (16 December 2026): https://www.rijksoverheid.nl/actueel/nieuws/2026/12/16/kabinet-schaft-kinderopvangtoeslag-definitief-af-en-maakt-kinderopvang-bijna-gratis-voor-werkende-ouders (checked 2026-12-22)
- `wet_kindgebonden_budget` — Wet op het kindgebonden budget (BWBR0022751), articles 2 and 3, official text file valid from 1 July 2026: https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0022751/2026-07-01_0/xml/BWBR0022751_2026-07-01_0.xml (checked 2026-12-22)
- `wet_huurtoeslag` — Wet op de huurtoeslag (BWBR0008659), articles 13, 20 and 21, official text file valid from 1 January 2026: https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0008659/2026-01-01_0/xml/BWBR0008659_2026-01-01_0.xml (checked 2026-12-22)
