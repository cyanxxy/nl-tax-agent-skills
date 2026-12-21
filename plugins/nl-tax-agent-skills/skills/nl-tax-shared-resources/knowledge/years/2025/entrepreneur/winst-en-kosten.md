# Rule note: Winstbepaling, kosten en administratie 2025

source_ids: bd_zakelijke_kosten_2025, bd_zakelijke_kosten_een_jaar_2025, bd_zakelijke_kosten_meerdere_jaren_2025, bd_beperkt_aftrekbare_kosten_2025, bd_overzicht_aftrekbare_zakelijke_kosten, bd_werkruimte_2025, bd_privevervoermiddel_2025, bd_oudedagsreserve_2025, bd_aov_voor_ondernemers, bd_administratie_bewaren_2025, bd_bijtelling_auto_2025, urib_2001_art_7_werkkleding, law_uitvoeringsregeling_ib_2001, law_wet_inkomstenbelasting_2001, law_awr_artikel_52, bd_ondernemer_cijfers_aangifte_2025
workflow: annual_return
tax_year: 2025
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Deducting costs
- Non-deductible and limited costs (art. 3.14 - 3.17)
- Werkruimte in the home (art. 3.16)
- Privegebruik auto van de zaak (art. 3.20)
- Inkomensafhankelijke bijdrage Zvw is not a business cost
- AOV premiums
- Private vehicle used for business
- Oudedagsreserve (overgangsrecht)
- Administratie and bewaarplicht
- Resultaat uit overige werkzaamheden
- Developer instruction
- Official sources

## Rule

Winst uit onderneming is turnover minus deductible business costs, computed under
goed koopmansgebruik (art. 3.8 and art. 3.25 Wet IB 2001). Only costs made within reasonable
limits for the enterprise are deductible; for mixed (business + private) costs
only the business part is deductible. This note is canonical for the 2025 cost
limits, the werkruimte tests, and the bewaarplicht. Investeringsaftrek,
ondernemersaftrek, and MKB-winstvrijstelling that reduce this winst live in
`investeringsaftrek.md`, `ondernemersaftrek.md`, and `mkb-winstvrijstelling.md`.
Four sibling notes own subjects this note only summarises, and the sibling wins
on every detail: `vervoer-2025.md` for all vehicle content,
`afschrijving-en-bedrijfsmiddelen-2025.md` for depreciation, bedrijfsmiddelen and
the fiscale reserves, `zvw-2025.md` for the inkomensafhankelijke bijdrage
Zorgverzekeringswet, and `inkomensvoorzieningen-2025.md` for AOV premiums,
lijfrente and the oudedagsreserve run-down.

These are reference notes for workpack preparation -- not final tax advice.

## Deducting costs

- Costs relating to one year are generally deducted in full in that year
  (wages, rent, light and heating, annual maintenance). For a purchase, ask
  **both** its tax cost basis and how long the enterprise expects to use it:
  - an item costing less than **EUR 450** may generally be deducted at once;
  - an item costing **EUR 450 or more** that is used for longer than one year is
    a durable business asset whose cost is spread through depreciation;
  - the EUR 450 amount is exclusive of deductible VAT and inclusive of VAT when
    the VAT cannot be recovered.
- Do not turn the price threshold alone into a depreciation rule. Costs paid in
  advance that benefit multiple years (for example multi-year rent, insurance,
  interest, or a multi-year campaign) are also allocated across the years of
  expected benefit even when they are not a tangible asset.
- For a depreciation review, record acquisition cost, costs to make the asset
  ready for use, expected residual value, expected useful life, and the date it
  entered use. If any of these is unresolved, preserve the finalized accounts'
  treatment and flag the schedule for manual review rather than inventing it.

### Btw and the EUR 450 threshold

The btw treatment of the threshold is a rule in its own right, not a footnote to
the price:

- **The rule.** The EUR 450 amount is measured **excluding btw** when the btw on
  the purchase can be reclaimed as voorbelasting, and **including btw** when it
  cannot -- for example where the ondernemer performs only vrijgestelde
  prestaties. Ask which of the two applies before testing an invoice against
  EUR 450: the same invoice can fall on either side of the threshold depending
  on the answer.
- **The boundary is "less than EUR 450".** The official pages now all describe
  the low-value exception as an item costing "minder dan EUR 450". A purchase
  of exactly EUR 450 is therefore not below the threshold.
- **Omzet is reported without btw.** For an ondernemer who charges btw,
  bd_ondernemer_cijfers_aangifte_2025 says to start from the omzet without btw
  ("Ga dan uit van uw omzet zonder btw"), which matches the netto-omzet
  definition in `zakelijke-schema-2025.md`. Take the figure from the taxpayer's
  own bookkeeping and confirm it excludes the btw charged. The same page says
  that an ondernemer who charges no btw (for example under the KOR or with only
  exempt services) uses the total omzet; record that fact.
- Once a purchase sits above the threshold,
  `afschrijving-en-bedrijfsmiddelen-2025.md` is canonical for what happens next:
  the depreciation method and annual maximum, residual value, the
  afschrijvingsbeperking on buildings, vermogensetikettering, and the fiscale
  reserves. Do not answer a depreciation question from this note alone.

## Non-deductible and limited costs (art. 3.14 - 3.17)

- **Not deductible (0%):** geldboeten (criminal, administrative, EU, dwangsommen)
  and costs of crimes for which the taxpayer is irrevocably convicted; general
  literature (except vakliteratuur); clothing (except werkkleding); personal
  care; telephone subscriptions for the home connection.
- **Werkkleding** counts only if it is (nearly) exclusively suitable to be worn
  in the enterprise, or carries a logo of at least 70 cm2. The logo test comes
  from **artikel 7 Uitvoeringsregeling inkomstenbelasting 2001**, the
  ministeriele regeling that art. 3.16 Wet IB 2001 contemplates: clothing that is
  not exclusively or almost exclusively suitable to be worn in earning the winst
  counts as werkkleding only when it carries one or more clearly visible
  beeldmerken tied to the onderneming, with a combined surface of at least
  70 cm2. The 70 cm2 is a **combined** total across the beeldmerken, not a
  per-logo minimum, and the article applies to an IB-ondernemer, not only to
  employees under the loonbelasting. Werkkleding that passes is 100% deductible;
  clothing that does not is 0%. Ask the taxpayer for the combined logo surface --
  never infer it from a description of the garment.
- **Beperkt aftrekbare kosten (art. 3.15):** for voedsel, drank en genotmiddelen,
  representatie, and congressen/seminars/studiereizen, the first **EUR 5,700** of
  2025 is not deductible; everything above it is. Alternatively the ondernemer
  may elect, per year, to deduct **80%** of these costs instead of applying the
  EUR 5,700 threshold (the 80% figure is the IB-ondernemer rate).
- Travel and accommodation for courses, congresses, and study trips are limited
  to a maximum deduction of **EUR 1,500** unless the nature of the work makes
  attendance necessary.

## Werkruimte in the home (art. 3.16)

Costs of a workspace in a home that belongs to private assets are deductible only
when BOTH tests are met:

- **Zelfstandigheidscriterium:** the workspace is a "naar verkeersopvatting
  zelfstandig gedeelte van de woning". The Belastingdienst names factors such as
  an own entrance, own sanitary facilities, and whether the space could be
  rented to a third party; these are examples, not a closed list. A desk in the
  living room or a converted bedroom does not qualify. Where the outcome is in
  doubt, record the facts as a manual-review item.
- **Inkomenscriterium (relevant income = winst + belastbaar loon + resultaat uit
  overige werkzaamheden, art. 3.16 lid 1):** with a workspace available
  elsewhere, that income must be earned "hoofdzakelijk" in the home workspace;
  without a workspace elsewhere, "hoofdzakelijk in of vanuit" the home workspace
  AND "in belangrijke mate" in it. The cited sources give no percentage for
  either term, so do not state one.

## Privegebruik auto van de zaak (art. 3.20)

`vervoer-2025.md` is canonical for every vehicle rule: vermogensetikettering of
the car, the legacy bijtelling windows for cars first admitted before 2025, the
60-month lock, the cap at the actual autokosten, the eigen bijdrage, the
rittenregistratie requirements, the bestelauto regimes, the fiets van de zaak,
and the manual-review boundaries. What follows is only the short form an agent
needs while working through the cost sections; read the sibling note before
answering a vehicle question.

When a car in the ondernemingsvermogen is also available privately, add a
bijtelling to the winst unless a rittenregistratie or other evidence
("rittenregistratie of anderszins", art. 3.20 lid 3) shows **500 private
kilometres or fewer** in the year; commuting counts as business. Before the
agent presents any company-car rate, confirm the date of first admission,
vehicle regime, emissions/fuel facts, catalogue value, and private-use
evidence. If those facts are not known, withhold the rate and mark the outcome
as manual review. For a car confirmed as first admitted in 2025, the standard bijtelling is **22%** of the
cataloguswaarde, with a **17%** rate for zero-emission cars up to a cataloguswaarde
of EUR 30,000 (22% above that; no cap for hydrogen or solar-cell cars); see
bd_bijtelling_auto_2025 for those rates and `vervoer-2025.md` for the full
vehicle rules.

For a car more than 15 years past its first use, the 2025 rule is settled:
the bijtelling is **35%** of the **waarde in het economisch verkeer** from the
moment the car is older than 15 years (art. 3.20 lid 1 onderdeel b and lid 5
onderdeel b, both 15 years in the version in force on 1 January 2025;
bd_bijtelling_auto_2025). The 16-year age applies only from 2026. Ask for the
date of first use and the substantiated waarde in het economisch verkeer;
`vervoer-2025.md` sets out the switch during the year. A claimed zonnecelauto
stays **manual review**: the Belastingdienst and the statute state the
solar-cell condition differently. Record the facts and route it, as
`vervoer-2025.md` sets out.

## Inkomensafhankelijke bijdrage Zvw is not a business cost

The inkomensafhankelijke bijdrage Zorgverzekeringswet is **not deductible in the
winst**. Art. 3.16 lid 2 onderdeel e Wet IB 2001 excludes the levied
inkomensafhankelijke bijdrage as meant in art. 43 Zorgverzekeringswet -- and any
foreign scheme of the same nature and purport -- when the winst is determined,
and art. 6.18 Wet IB 2001 keeps it out of the uitgaven voor specifieke
zorgkosten, so it is not a persoonsgebonden aftrek item either. The agent must
never subtract the bijdrage from the winst and must never present it as a cost
line in the winst-en-verliesrekening. The same exclusion applies to the
taxpayer's own ingehouden loonbelasting and premies volksverzekeringen.

If the taxpayer's bookkeeping already charged the bijdrage to the winst, correct
the winst upwards and record the correction as a manual-review item.
`zvw-2025.md` is canonical for the percentages, the maximum bijdrage-inkomen,
what the bijdrage is calculated over, and how it is levied and paid; read that
note rather than restating a percentage here.

## AOV premiums

A qualifying private AOV (arbeidsongeschiktheidsverzekering) belongs to the
**private income-provision category**, **not ordinary business costs**. The
agent must not subtract the premium in the winst computation. Inventory the
policy and insurer's annual statement; ambiguous policy types and exact
deductibility remain manual review in Mijn Belastingdienst.

**The payout mirrors the premium.** Where the premium was deductible the payout
is taxed; where the premium was not deductible the payout is not taxed in box 1:

- Premium deductible (a policy paying periodieke uitkeringen on invaliditeit,
  ziekte or ongeval) -> the benefit is reported as **inkomsten uit vroegere
  dienstbetrekking**, not as winst uit onderneming. The insurer withholds
  loonbelasting, which is credited as a voorheffing.
- Premium not deductible (a policy that pays the insured sum in one go) -> the
  lump sum is not reported in box 1, but the money counts towards the box 3
  vermogen.

Never place an AOV benefit in the winst-en-verliesrekening because the policy was
taken out for the business. Ask which policy the taxpayer actually holds and read
the policy type from the insurer's annual statement, not from the product name.
Conditions for deduction, the jaarruimte, and the saldomethode for premiums that
could not be deducted are canonical in `inkomensvoorzieningen-2025.md`.

## Private vehicle used for business

When the ondernemer uses a privately owned or privately rented vehicle (car,
motorcycle, bicycle) for business, **EUR 0.23 per business kilometre** is
deductible from the winst in 2025. All running costs are included in this amount
and may not be deducted separately. For the inkomstenbelasting, commuting counts
as business kilometres. `vervoer-2025.md` is canonical for this rule, for the
kilometre administration it needs, and for the treatment of a scooter, motor or
fiets.

## Oudedagsreserve (overgangsrecht)

Adding to the oudedagsreserve (FOR) has not been possible since 1 January 2023
(paragraaf 3.2.3, art. 3.67-3.73, vervallen). A reserve that existed on
31 December 2022 may remain on the balance sheet and is wound down under the old
rules (overgangsrecht art. 10a.29, keeping art. 3.70 as it read on
31 December 2022): it decreases by the lijfrente premiums the ondernemer chooses
to set against it, and by the amount by which it exceeds the
ondernemingsvermogen at the end of the year when, in that year, the enterprise
or part of it was gestaakt, the ondernemer had reached the AOW-leeftijd at the
start of the year, or the ondernemer failed the urencriterium in both that year
and the preceding year. At death the reserve is released unless a partner who
continues the enterprise takes it over on request. Treat any FOR movement as a
manual-review item. `inkomensvoorzieningen-2025.md` is canonical for the
run-down conditions and for the lijfrente that can absorb a release.

## Administratie and bewaarplicht

- Article 52(1), (2), and (4) AWR is the legal basis for the administration
  duty and the seven-year retention period (`law_awr_artikel_52`).
- Fiscale bewaarplicht: **7 years** for the administratie (basisgegevens such as
  the grootboek, debtor/creditor and purchase/sales records); **10 years** for
  data on onroerende zaken.
- Keep an hours administration (agenda, offertes, urenbriefjes, facturen) to
  support the urencriterium, and keep proof of all costs.

## Resultaat uit overige werkzaamheden

If the taxpayer is not an ondernemer for the inkomstenbelasting and not in
employment, the income is resultaat uit overige werkzaamheden (art. 3.90). Costs
follow the same rules, but there is no ondernemersaftrek, no
MKB-winstvrijstelling, and no investeringsaftrek. It is a prepared path:
`row-en-dba-2025.md` (Part 2) is canonical for it. Do not calculate it as a
standard entrepreneur case.

## Developer instruction

1. Record turnover and costs as collected; apply the EUR 5,700 threshold or the
   80% election to the beperkt aftrekbare kosten -- never both -- and show which
   was used.
2. Do not compute the exact car bijtelling or werkruimte outcome from memory;
   collect the inputs and read the rates here and in bd_bijtelling_auto_2025,
   flagging anything ambiguous for manual review in Mijn Belastingdienst.
3. For every cost near or above EUR 450, ask whether it benefits only 2025 or is
   used/benefits multiple years. Depreciation schedules, the FOR run-down, and
   complex mixed-use assets are manual-review items.
4. Before testing a purchase against EUR 450, ask whether the taxpayer reclaims
   the btw on that invoice. Reclaimable btw -> test the amount excluding btw. No
   right to deduct the btw -> test the amount including btw. The exception
   covers amounts below EUR 450; exactly EUR 450 is not below it.
5. Report the omzet without the btw charged, as
   bd_ondernemer_cijfers_aangifte_2025 and `zakelijke-schema-2025.md` state,
   and confirm the bookkeeping figure excludes it. For an ondernemer who charges
   no btw, report the total omzet, as the same page states.
6. For clothing, ask two things: whether the garment is exclusively or almost
   exclusively suitable to be worn in the enterprise, and the combined surface of
   the beeldmerken. Apply artikel 7 Uitvoeringsregeling inkomstenbelasting 2001
   to the answer; never assume a logo surface.
7. Never deduct the inkomensafhankelijke bijdrage Zvw from the winst, and never
   list it as a business cost. If the bookkeeping already charged it, correct the
   winst upwards and record the correction. Read `zvw-2025.md` for the
   percentages and the bijdrage-inkomen; do not restate them from this note.
8. For an AOV, read the policy type from the insurer's annual statement, keep the
   premium out of the winst, and apply the mirror rule to any payout: deductible
   premium -> the periodic benefit is taxed as inkomsten uit vroegere
   dienstbetrekking; a non-deductible lump-sum policy -> the lump sum is not
   reported in box 1 but counts towards the box 3 vermogen. The detail lives in
   `inkomensvoorzieningen-2025.md`.
9. Route every vehicle question to `vervoer-2025.md` and every depreciation,
   bedrijfsmiddel or fiscale-reserve question to
   `afschrijving-en-bedrijfsmiddelen-2025.md`. Do not answer either subject from
   this note alone, and do not compute a zonnecelauto outcome; compute a
   youngtimer only with a substantiated date of first use and waarde in het
   economisch verkeer, as `vervoer-2025.md` sets out.

## Official sources

- `bd_zakelijke_kosten_2025` — Zakelijke kosten: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/zakelijke_kosten/zakelijke_kosten
- `bd_zakelijke_kosten_een_jaar_2025` — Kosten die u in 1 jaar mag aftrekken: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/zakelijke_kosten/kosten_die_u_in_1_jaar_mag_aftrekken
- `bd_zakelijke_kosten_meerdere_jaren_2025` — Kosten die u gespreid over een aantal jaren moet aftrekken: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/zakelijke_kosten/kosten_die_u_gespreid_over_een_aantal_jaren_moet_aftrekken
- `bd_beperkt_aftrekbare_kosten_2025` — Drempel beperkt aftrekbare kosten 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/drempel-beperkt-aftrekbare-kosten-2025
- `bd_overzicht_aftrekbare_zakelijke_kosten` — Overzicht mogelijk aftrekbare zakelijke kosten: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/zakelijke_kosten/overzicht-mogelijk-aftrekbare-zakelijke-kosten
- `bd_werkruimte_2025` — Werkruimte in de woning: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/werkruimte_in_de_woning
- `bd_privevervoermiddel_2025` — Zakelijk gebruik privevervoermiddel 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/zakelijk-gebruik-privevervoermiddel-2025
- `bd_oudedagsreserve_2025` — Oudedagsreserve: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/fiscale_reserves/oudedagsreserve
- `bd_aov_voor_ondernemers` — Arbeidsongeschiktheidsverzekering voor ondernemers: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/arbeidsongeschiktheidsverzekering-voor-ondernemers
- `bd_administratie_bewaren_2025` — Administratie bewaren: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/administratie_bijhouden/administratie_bewaren/administratie_bewaren
- `bd_bijtelling_auto_2025` — Bijtelling privegebruik auto 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/bijtelling-privegebruik-auto-2025
- `urib_2001_art_7_werkkleding` — Uitvoeringsregeling inkomstenbelasting 2001, artikel 7 - werkkleding (geldend 01-01-2025): https://wetten.overheid.nl/BWBR0012031/2025-01-01/0/Hoofdstuk3/Artikel7/afdrukken
- `law_uitvoeringsregeling_ib_2001` — Uitvoeringsregeling inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0012031/
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0011353/
- `law_awr_artikel_52` — Algemene wet inzake rijksbelastingen — artikel 52: https://wetten.overheid.nl/jci1.3:c:BWBR0002320&artikel=52
- `bd_ondernemer_cijfers_aangifte_2025` — Ondernemer: welke cijfers voor uw aangifte inkomstenbelasting: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/ondernemer-bekijk-welke-cijfers-u-nodig-hebt-voor-uw-aangifte-inkomstenbelasting
