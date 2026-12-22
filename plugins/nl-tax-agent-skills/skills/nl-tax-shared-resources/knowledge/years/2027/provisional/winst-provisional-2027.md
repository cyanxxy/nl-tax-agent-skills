# Rule note: Winst uit onderneming in the voorlopige aanslag 2027

source_ids: ola_va2027_schatting_winst, ola_va2027_winst_als_ondernemer, bd_fisin2027_h8, bd_fisin_2027_belastingberekening, bd_provisional_review_2027, bd_provisional_change_2027, bd_provisional_carryover_2027, bd_provisional_annual_renewal, bd_tariefsaanpassing_aftrekposten, bd_own_home_deduction_cap_2027, bd_fisin_2027_winst_verlies, rijk_2027_changes_list
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Hours conditions (`bd_fisin2027_h8`) and conflicting late-change guidance. The two va2027 online help pages were read again and match the field description below.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.

## Contents

- Rule
- The one figure the form asks for
- 2027 sanity-check figures -- explanation and plausibility only
- Business kilometres with a private vehicle
- THE ROLLOVER TRAP FOR 2027
- Where a profit change is entered
- Developer instruction
- Official sources

## Rule

This note is canonical for the single supported business field in the 2027
voorlopige aanslag, `onderneming.geschatte_winst`, and for the 2027 figures an
ondernemer needs to sanity-check that one estimate. It never produces a final
tax amount and it never produces annual accounts.

**How this note relates to the 2026 note.** The method is unchanged from
`../../2026/provisional/winst-provisional-2026.md`: what the one figure means,
what the form does not contain, the manual-review boundaries, belastingrente,
and the choice between wijzigen and stopzetten. Read that note for the method
and read every amount, year and date HERE. A 2026 amount in that note is never
a 2027 amount.

## The one figure the form asks for

The 2027 online help for the field asks for an estimate of the profit the
taxpayer makes as an ondernemer in 2027:

- before the ondernemersaftrek and the mkb-winstvrijstelling;
- excluding the btw to be paid and the btw that can be reclaimed;
- with a minus sign in front of the amount when a loss is expected.

It lists what the estimate must take into account: stakingswinst; the
woningforfait for private use of a home that belongs to the business assets;
private use of a car that belongs to the business assets; private use of goods
from the business; exempt profit components; (willekeurige) afschrijving;
investeringsaftrek; arbeidsbeloning to the fiscal partner; and costs with both
a business and a private character.

A person has winst uit onderneming when the business is run for their account,
they can make binding agreements for it, and they are jointly and severally
liable for its debts. A medegerechtigde or geldverstrekker also has winst uit
onderneming but gets no ondernemersaftrek and no mkb-winstvrijstelling; that
case is a manual-review boundary, as in the 2026 note.

## 2027 sanity-check figures -- explanation and plausibility only

**None of these figures is entered on the form, and none of them is subtracted
from `onderneming.geschatte_winst`.**

| Item | 2027 value |
|---|---|
| Zelfstandigenaftrek | EUR 900 |
| Zelfstandigenaftrek, AOW-leeftijd reached at the start of the calendar year | EUR 450 |
| Startersaftrek (an increase of the zelfstandigenaftrek) | EUR 10 (EUR 5 at AOW-leeftijd) |
| Mkb-winstvrijstelling | 12.7% of the winst after the ondernemersaftrek |
| Income threshold above which the tariefsaanpassing applies | EUR 80,819 |
| Tariefsaanpassing percentage (maximum relief rate in the highest bracket) | 11.48% (38.02%) |
| Aftrek speur- en ontwikkelingswerk: urencriterium, S&O-verklaring and at least 500 own hours of recognised S&O work (starter test: `../../2025/entrepreneur/ondernemersaftrek.md`) | EUR 16,228, plus EUR 8,121 for starters |
| Threshold for food, drink, representation and similar costs | EUR 5,800 (chapter 7 prints EUR 5,700); or deduct 80% of them |
| Urencriterium | at least 1,225 hours |
| Verlaagd urencriterium (startersaftrek bij arbeidsongeschiktheid) | at least 800 hours, but not more than 1,225 |

Under section 8.9 of `bd_fisin2027_h8`, the ordinary hours test also
requires spending more time on the business than on other work combined.
That comparison does not apply if the person was not an entrepreneur in
at least one of 2022–2026. A mid-year start does not reduce the 1,225 hours.
For pregnancy interruption, the unworked hours over 16 weeks count. Hours
alone do not establish entitlement to a deduction.

Notes on these rows:

- The startersaftrek is not abolished for 2027 but is reduced to a token
  amount: the official chapter says it is "sterk afgebouwd naar EUR 10". A
  starter who reasons from the 2026 amount of EUR 2,123 (see the 2026 note)
  overstates the 2027 deduction by more than EUR 2,100.
- The zelfstandigenaftrek cannot exceed the winst before ondernemersaftrek,
  unless the taxpayer is entitled to the startersaftrek. An unused part can be
  settled in the following 9 years.
- The 2027 tariefsaanpassing percentage is 11.48%, so deductions in the
  highest bracket give at most 38.02% relief (2026: 11.94% and 37.56%), per
  `bd_tariefsaanpassing_aftrekposten` and `bd_own_home_deduction_cap_2027`. Do
  not reuse the 2026 figures. The Belastingdienst calculates the reduction
  itself.
- Investeringsaftrek is part of the one profit figure. The 2027 KIA table, EIA
  and MIA are in
  [investeringsaftrek](../../../entrepreneur/investeringsaftrek-2026-2027.md).
- So is private use of a car of the business: see
  [company car](../../../car/company-car-2026-2027.md).
- The two figures for the cost threshold come from the ministry's 2027 list
  (EUR 5,800) and Fiscale informatie 2027 (EUR 5,700); name both.
- **Lowered 2027 stakingsaftrek and meewerkaftrek:** adopted Bill 37.024 and
  live 2027 provisional form help reduce maximum stakingsaftrek to **EUR 908**
  and meewerkaftrek to **0.32% / 0.5% / 0.75% / 1%** (while `bd_fisin2027_h8`
  still prints the older EUR 3,630 and 1.25%–4%); see `../changes-2027.md` for
  the full table, sources, and Royal Decree commencement note.
- Box 1 brackets and heffingskortingen for 2027 live in `rates-and-credits.md`.

## Business kilometres with a private vehicle

Driving for the business with a private car, motorcycle or bicycle is a
business cost of EUR 0.25 per km in 2027, fuel and insurance included. Unlike
the figures in the table above, it does lower the profit estimate. Example:
10,000 km is EUR 2,500 less profit.

## THE ROLLOVER TRAP FOR 2027

Check any earlier basis used for a forecast. A new applicant may have no prior assessment.

A 2027 assessment that
was sent and never changed rests on 2025 data, and the online form offers to
pre-fill the data from the return over 2025. Either way the 2027 profit figure
can rest on an earlier year.

The zelfstandigenaftrek has kept falling:

| Tax year | Zelfstandigenaftrek | Startersaftrek |
|---|---|---|
| 2025 | EUR 2,470 | EUR 2,123 |
| 2026 | EUR 1,200 | EUR 2,123 |
| 2027 | EUR 900 | EUR 10 |

The zelfstandigenaftrek amounts are in the worked example of the Fiscale
informatie 2027 chapter. The 2025 and 2026 startersaftrek amounts are not on
the pages this note cites; they come from the 2025 and 2026 notes and their
sources. The cited sources do **not** establish which year's deductions an
automatically generated 2027 assessment applies, so do not tell the taxpayer
their assessment carries an old deduction. The
supportable risk is the input: a 2027 assessment resting on a 2025 profit can
be wrong for 2027 on its own, and the lower 2027 deductions mean the tax on a
given profit is higher in 2027 than the same profit produced in 2025 or 2026.
For a starter the fall in the startersaftrek makes that difference large.
Frame it as a check, never as a finding about how the Belastingdienst
calculated the assessment.

**Relevant facts when an assessment exists**

1. Which year's figures does the current voorlopige aanslag 2027 rest on?
2. What profit estimate does it use, and is it still the taxpayer's own best
   estimate for 2027?
3. Does the taxpayer's own reasoning still use a zelfstandigenaftrek or
   startersaftrek from an earlier year?

Record the answers as facts with provenance. If the taxpayer cannot answer,
keep it as an open question -- never fill the gap with an assumption and never
enter a zero.

**Carry-over rule.** A change to the voorlopige aanslag 2026 made after
15 October 2026 (amount to pay) or after 20 November 2026 (amount to receive)
is not carried into 2027. After such a late change, re-derive the 2027
estimate from the taxpayer's own current forecast. The two official pages word this differently: `bd_provisional_change_2027`
gives the 15 October and 20 November dates, while `bd_provisional_carryover_2027`
names only 15 October, without the pay/receive split, and says the change will
"probably" not be carried (checked by the agent on 17 December 2026). Treat any
2026 change made after 15 October 2026 as a manual review item: check whether it
shows on the 2027 assessment.

## Where a profit change is entered

The official review page names the screen `Winst uit onderneming` for a
business that makes more or less profit, and for indicating that the business
stops. Stopping with stakingswinst is a manual-review item.

## Developer instruction

1. Collect one sourced, user-reviewed full-year 2027 forecast, before
   ondernemersaftrek and mkb-winstvrijstelling, excluding btw.
2. Run the rollover check above.
3. Use the 2027 figures only to explain and to test plausibility; put none of
   them in the field map.
4. Name the separate voorlopige aanslag Zvw (`zvw-provisional-2027.md`).
5. Tell the taxpayer once that the 2027 figures were read from the official
   pages by the agent and have not been reviewed by a tax professional.

## Official sources

- `ola_va2027_schatting_winst` — Voorlopige aanslag 2027 online - invulhulp 'Winst als ondernemer' (schatting): https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/inkwinstondbdrg.htm
- `ola_va2027_winst_als_ondernemer` — Voorlopige aanslag 2027 online - hulponderwerp 'Winst uit onderneming': https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/wa/winst_als_ondernemer.htm
- `bd_fisin2027_h8` — Fiscale informatie 2027, hoofdstuk 8 -- Ondernemersaftrek en investeringsaftrek: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/ondernemersaftrek_en_investeringsaftrek
- `bd_fisin_2027_belastingberekening` — Fiscale informatie 2027, hoofdstuk 29 -- Hoe wordt de belasting berekend?: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/belastingberekening
- `bd_provisional_review_2027` — Hoe controleer ik mijn voorlopige aanslag en in welke situaties moet ik hem wijzigen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_provisional_change_2027` — In 4 stappen zelf online uw voorlopige aanslag 2027 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_provisional_carryover_2027` — Hebt u uw voorlopige aanslag 2026 gewijzigd na 15 oktober? Wijzig dan ook uw voorlopige aanslag 2027: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/wijzig-nieuwe-voorlopige-aanslag-als-wijziging-oude-voorlopige-aanslag-niet-is-verwerkt (rolling page — checked 2026-12-17)
- `bd_provisional_annual_renewal` — Moet ik ieder jaar opnieuw een voorlopige aanslag aanvragen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/moet-ik-ieder-jaar-opnieuw-een-maandelijkse-voorlopige-aanslag-aanvragen (rolling page — checked 2026-12-17)
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-17)
- `bd_own_home_deduction_cap_2027` — Beperking hypotheekrenteaftrek als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/tariefsaanpassing-eigen-woning (rolling page — checked 2026-12-17)
- `bd_fisin_2027_winst_verlies` — Fiscale informatie 2027 -- Winst-en-verliesrekening en balans: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/winst_en_verliesrekening_en_balans
- `rijk_2027_changes_list` — Ministerie van Financiën, Overzicht belastingwijzigingen per 1 januari 2027 (tables 22 and 23; read 2026-12-22): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
