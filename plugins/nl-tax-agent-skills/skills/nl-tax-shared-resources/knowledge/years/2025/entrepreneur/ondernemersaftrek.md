# Rule note: Ondernemersaftrek 2025

source_ids: bd_ondernemersaftrek_2025, bd_zelfstandigenaftrek_2025, bd_startersaftrek_2025, bd_startersaftrek_ao_2025, bd_meewerkaftrek_2025, bd_stakingsaftrek_2025, bd_so_aftrek_2025, bd_deduction_rate_cap_2025, law_wet_inkomstenbelasting_2001
workflow: annual_return
tax_year: 2025
status: active
last_checked: "2026-08-15"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Where the ondernemersaftrek sits in the calculation order
- Zelfstandigenaftrek (art. 3.76)
- Startersaftrek (art. 3.76 lid 3)
- Aftrek voor speur- en ontwikkelingswerk (S&O) (art. 3.77)
- Meewerkaftrek (art. 3.78)
- Startersaftrek bij arbeidsongeschiktheid (art. 3.78a)
- Stakingsaftrek (art. 3.79)
- Oudedagsreserve
- Tariefsaanpassing (art. 2.10 lid 2)
- Developer instruction
- Official sources

## Rule

The ondernemersaftrek (art. 3.74 Wet IB 2001) is subtracted from the winst uit
onderneming after any investeringsaftrek that reduces the winst and before the
MKB-winstvrijstelling is applied. It is available only to an ondernemer voor de
inkomstenbelasting (see `ondernemer-criteria.md`), never to a medegerechtigde.
For 2025 it is the joint amount of five components:
zelfstandigenaftrek, aftrek voor speur- en ontwikkelingswerk, meewerkaftrek,
startersaftrek bij arbeidsongeschiktheid, and stakingsaftrek. The "gewone"
startersaftrek is not a sixth component -- it is an increase of the
zelfstandigenaftrek (art. 3.76 lid 3). Most components require the urencriterium.
This note is canonical for the amounts and their conditions;
`winstberekening-2025.md` is canonical for the order in which they are applied.

These are reference notes for workpack preparation -- not final tax advice.

## Where the ondernemersaftrek sits in the calculation order

The order is load-bearing. `winstberekening-2025.md` is canonical for it and for
the lines below; this table exists so the amounts in this note are never applied
against the wrong base.

| Line | Step                                                                                 |
|------|--------------------------------------------------------------------------------------|
| A    | Winst uit onderneming after the fiscal corrections (`winst-en-kosten.md`)             |
| B    | A minus investeringsaftrek, plus any desinvesteringsbijtelling (`investeringsaftrek.md`) |
| C    | B minus the ondernemersaftrek in this note                                           |
| D    | C minus the MKB-winstvrijstelling, whose base is line C (`mkb-winstvrijstelling.md`) |
| E    | D = belastbare winst uit onderneming                                                 |

Three consequences the agent must not get the wrong way round:

- The MKB-winstvrijstelling is taken over **line C**, so it is computed after the
  ondernemersaftrek -- never over line A or line B.
- The winst cap on the zelfstandigenaftrek below is measured against **line B**,
  the winst before ondernemersaftrek, not against line A.
- The downstream bases for the bijdrage Zvw, the lijfrente premiegrondslag and
  the arbeidsinkomen are each read off a different line. Read
  `winstberekening-2025.md` before quoting any of them.

## Zelfstandigenaftrek (art. 3.76)

- Zelfstandigenaftrek 2025: **EUR 2,470**.
- Halved to **EUR 1,235** when the ondernemer has reached the AOW-leeftijd at the
  start of the calendar year (see `../../../aow/aow-leeftijd.md` for the
  AOW-age test).
- Conditions: ondernemer voor de inkomstenbelasting AND meets the urencriterium.
  Not granted over profit earned as medegerechtigde.
- **Winst cap:** the zelfstandigenaftrek is limited to the winst before
  ondernemersaftrek, EXCEPT when the taxpayer is entitled to the startersaftrek.
  The part that cannot be used because of the cap becomes *niet-gerealiseerde
  zelfstandigenaftrek*, set by beschikking, and can be offset in the following
  **9** calendar years (oldest first, only in a year whose winst exceeds that
  year's zelfstandigenaftrek).

The 2025 figure sits on a statutory phase-down path (EUR 3,750 in 2024 ->
EUR 2,470 in 2025 -> EUR 1,200 in 2026). Only EUR 2,470 is used for the 2025
return; do not substitute another year's amount.

### Niet-gerealiseerde zelfstandigenaftrek is never applied automatically

- The inspecteur fixes the niet-gerealiseerde zelfstandigenaftrek by voor bezwaar
  vatbare beschikking (art. 3.76 lid 6), stated separately on the aanslagbiljet.
- It is settled in the following **9** calendar years, in the order in which it
  arose (oldest first), as an increase of the zelfstandigenaftrek in the set-off
  year -- and only up to the amount by which that year's winst exceeds that
  year's zelfstandigenaftrek. The set-off year therefore needs its own
  entitlement to the zelfstandigenaftrek, and so its own urencriterium.
- **It is not applied automatically.** The Belastingdienst is explicit that the
  taxpayer tracks what has already been settled and enters the amount in the
  aangifte. Ask the taxpayer for the niet-gerealiseerde-zelfstandigenaftrek
  beschikking and read the running balance off it. Do not reconstruct the balance
  from earlier returns, and never enter nil because no beschikking has been
  produced -- ask, and record "not established" if the taxpayer cannot find it.
- A year in which the winst cap reduces the zelfstandigenaftrek to nil still
  counts as a year in which the zelfstandigenaftrek was applied when the
  startersaftrek conditions below are counted.
- `verlies-en-verrekening-2025.md` is canonical for the carry-forward window, the
  set-off condition and the official worked example. This carry-forward is
  separate from the verliesverrekening rules in that note -- it arises from the
  winst cap, not from a loss.

## Startersaftrek (art. 3.76 lid 3)

- Startersaftrek 2025: **EUR 2,123** on top of the zelfstandigenaftrek. The
  arithmetic half at AOW-leeftijd is EUR 1,061.50 because the halving covers lid 2
  and lid 3 together; the Belastingdienst publishes the AOW-age startersaftrek as
  **EUR 1,062**.
- Cumulative conditions: (1) entitled to the zelfstandigenaftrek; (2) in one or
  more of the five preceding calendar years the taxpayer was not an ondernemer
  for the inkomstenbelasting; (3) in those five years the zelfstandigenaftrek was
  applied at most twice; (4) no geruisloze terugkeer uit een BV in the relevant
  window. Usable at most three times in the first five years of entrepreneurship.
- When the startersaftrek applies, the winst cap on the zelfstandigenaftrek does
  not apply, so the combined aftrek may exceed the winst and create a loss. No
  niet-gerealiseerde zelfstandigenaftrek arises in such a year, because the cap
  that creates it is switched off.
- `aanloopfase-en-starters-2025.md` is the companion note for a first or early
  year: pre-start costs, assets brought in, and the urencriterium in a partial
  first year.

## Aftrek voor speur- en ontwikkelingswerk (S&O) (art. 3.77)

- Base amount 2025: **EUR 15,738**.
- Extra starters amount 2025: **EUR 7,875** on top of the base (total EUR 23,613).
- Conditions: ondernemer meeting the urencriterium, holding an S&O-verklaring
  from RVO (rvo.nl), and spending at least 500 hours in the calendar year on
  recognised speur- en ontwikkelingswerk. The starters increase requires that in
  one or more of the five preceding years the taxpayer was not an ondernemer and
  applied the S&O-aftrek in at most two of those years.

## Meewerkaftrek (art. 3.78)

A percentage of the winst when the fiscal partner works in the enterprise without
(meaningful) pay. Conditions: ondernemer meeting the urencriterium; the fiscal
partner works 525 hours or more in the enterprise; the partner works without any
vergoeding, or with a vergoeding below **EUR 5,000** (such a low vergoeding is
not income for the partner and not deductible for the ondernemer). Table for 2025
(percentage of the joint winst by partner hours):

| Partner hours in the enterprise | Meewerkaftrek |
|---------------------------------|---------------|
| 0 to 525                        | none          |
| 525 to 875                      | 1.25%         |
| 875 to 1,225                    | 2%            |
| 1,225 to 1,750                  | 3%            |
| 1,750 or more                   | 4%            |

`partner-en-meewerken-2025.md` is canonical for the four routes a working fiscal
partner can take, the winst base the percentage is applied to, and the evidence
to ask for.

## Startersaftrek bij arbeidsongeschiktheid (art. 3.78a)

For a starting ondernemer entitled to an arbeidsongeschiktheidsuitkering who does
not meet the normal urencriterium but does meet the **verlaagd urencriterium of
800 hours** and has not reached AOW-leeftijd at the start of the year. Amounts
2025, each capped at the winst:

- **EUR 12,000** -- not applied in the five preceding years.
- **EUR 8,000** -- applied once in the five preceding years.
- **EUR 4,000** -- applied twice in the five preceding years.

## Stakingsaftrek (art. 3.79)

- Stakingsaftrek 2025: equal to the stakingswinst but **no more than EUR 3,630**.
- Once-per-lifetime maximum: the EUR 3,630 is reduced (not below nil) by
  stakingsaftrek enjoyed in previous years; an unused remainder stays available
  for a later staking.
- Applies when the ondernemer realises profit on the complete cessation of one or
  more whole ondernemingen. A staking event is complex -- prepare the fact and
  route the calculation to manual review. `staking-2025.md` carries the
  explain-only account of what a staking is, what falls into the stakingswinst,
  and what the taxpayer must collect for a human reviewer.

## Oudedagsreserve

Building up (doteren aan) the oudedagsreserve has not been possible since
1 January 2023; it is not part of the ondernemersaftrek. An existing reserve from
before 2023 is handled under overgangsrecht -- see `winst-en-kosten.md`.

## Tariefsaanpassing (art. 2.10 lid 2)

The ondernemersaftrek and the MKB-winstvrijstelling are grondslagverminderende
posten covered by the tariefsaanpassing: their tax benefit is limited to a
maximum rate of **37.48%** in 2025 for the part of income that would otherwise be
deducted against the 49.50% top rate (box 1 income before these deductions above
the schijf 3 threshold in `../annual/box1-rates.md`). The cap is applied as a
belastingvermeerdering, not by refusing the deduction. See the shared
deduction-rate cap in `../annual/deductions.md` (bd_deduction_rate_cap_2025).

**What is in scope, and what is not:**

- **In scope:** the five ondernemersaftrek components in this note --
  zelfstandigenaftrek (the gewone startersaftrek is absorbed in that line rather
  than listed separately), aftrek voor speur- en ontwikkelingswerk,
  meewerkaftrek, startersaftrek bij arbeidsongeschiktheid and stakingsaftrek --
  **and** the MKB-winstvrijstelling in `mkb-winstvrijstelling.md`.
- **Not in scope: ordinary business costs.** Zakelijke kosten are subtracted in
  line A and keep their full effect at the taxpayer's own rate. Never present a
  37.48% ceiling on business costs.
- **Not in scope: the investeringsaftrek.** KIA, EIA and MIA sit in line B and
  are likewise untouched by the tariefsaanpassing.
- Lines C, D and E are unchanged by the correction; only the tax due moves. The
  aangifte computes the correction itself and shows it on the aanslag under
  "tariefsaanpassing". Present the inputs and the mechanism, and do not present a
  self-computed correction as the amount that will be assessed.

## Developer instruction

1. Apply components only after confirming that the activity is a bron van inkomen
   and that the taxpayer is an ondernemer voor de inkomstenbelasting, never a
   medegerechtigde -- `ondernemer-criteria.md`. The urencriterium is a further
   condition for the zelfstandigenaftrek (and so for the gewone startersaftrek,
   which rides on it), the S&O-aftrek and the meewerkaftrek; the startersaftrek
   bij arbeidsongeschiktheid runs on the verlaagd urencriterium instead.
   **The stakingsaftrek carries no urencriterium condition (art. 3.79) -- do not
   add one**, and do not drop it because the taxpayer stopped mid-year and fell
   short of the hours. `staking-2025.md` is canonical for that point.
2. Follow the order in `winstberekening-2025.md`: winst uit onderneming after the
   investeringsaftrek (line B), minus the ondernemersaftrek (line C), then the
   MKB-winstvrijstelling over line C (`mkb-winstvrijstelling.md`). Do not apply
   the MKB-winstvrijstelling to a pre-ondernemersaftrek figure, and do not read a
   Zvw, lijfrente or arbeidskorting base off the wrong line.
3. Do not compute the tariefsaanpassing correction from memory; read the top
   bracket threshold from `../annual/box1-rates.md` and the cap from
   `../annual/deductions.md`. State that it reaches the ondernemersaftrek and the
   MKB-winstvrijstelling only -- not ordinary business costs, not the
   investeringsaftrek.
4. For the niet-gerealiseerde zelfstandigenaftrek, ask the taxpayer for the
   beschikking and read the balance off it. It is not applied automatically and
   it is not carried over by the aangifte. If the beschikking cannot be produced,
   record the balance as not established and route it to manual review rather
   than entering a figure. `verlies-en-verrekening-2025.md` carries the rules.
5. Staking and any unestablished samenwerkingsverband allocation stay
   manual-review items;
   record the facts and hand the checking step to the taxpayer with an explicit
   human subject -- "You (the taxpayer) check these amounts in Mijn
   Belastingdienst." This plugin never opens or operates the portal.

## Official sources

- `bd_ondernemersaftrek_2025` — Ondernemersaftrek: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/ondernemersaftrek/
- `bd_zelfstandigenaftrek_2025` — Zelfstandigenaftrek 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/ondernemersaftrek-2025/zelfstandigenaftrek-2025
- `bd_startersaftrek_2025` — Startersaftrek 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/ondernemersaftrek/startersaftrek
- `bd_startersaftrek_ao_2025` — Startersaftrek bij arbeidsongeschiktheid: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/inkomstenbelasting_voor_ondernemers/ondernemersaftrek/startersaftrek_bij_arbeidsongeschiktheid
- `bd_meewerkaftrek_2025` — Meewerkaftrek 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/ondernemersaftrek-2025/meewerkaftrek-2025
- `bd_stakingsaftrek_2025` — Stakingsaftrek 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/ondernemersaftrek-2025/stakingsaftrek-2025
- `bd_so_aftrek_2025` — Aftrek voor speur- en ontwikkelingswerk 2025: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/verandering_inkomstenbelasting_vorige_jaren/veranderingen-inkomstenbelasting-2025/ondernemersaftrek-2025/aftrek-voor-speur-en-ontwikkelingswerk-2025
- `bd_deduction_rate_cap_2025` — Online aangifte IH 2025 — Tariefsaanpassing aftrekposten (2025 cap 37.48% / 12.02% above EUR 76,817; the rolling general page no longer shows 2025): https://www.belastingdienst.nl/data/online_aangifte/ih2025/contextafhankelijkehelp/nlw/da/tariefsaanpassing_aftrekposten.htm
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0011353/
