# Rule note: Personal deductions 2026 and 2027 (giften, zorgkosten, alimentatie, lijfrente, AOV)

source_ids: bd_fisin_2027_giften, bd_fisin_2027_zorgkosten, bd_fisin_2027_partneralimentatie, bd_fisin_2027_inkomensvoorzieningen, bd_fisin_2027_studiekosten, bd_fisin_2026_giften, bd_fisin_2026_zorgkosten, bd_fisin_2026_inkomensvoorzieningen, bd_fisin_2026_studiekosten, bd_zorgkosten_kleding_beddengoed, bd_tariefsaanpassing_aftrekposten, bd_giften_hoeveel_aftrek, rijk_2027_changes_list
workflow: annual_return, provisional_assessment
tax_year: 2026, 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

Use this note for 2026 and 2027 rule questions (healthcare thresholds,
donations, and lijfrente reserveringsruimte cover both 2026 and 2027; other
items state the year explicitly) and to estimate deductions for the voorlopige
aanslag 2026 or 2027 or an early annual 2026 estimate.

## Contents

- Donations
- Healthcare costs
- Partner maintenance
- Pension saving (lijfrente)
- Disability insurance and study costs
- Official sources

**Threshold income** (drempelinkomen) is income minus deductions in boxes 1, 2
and 3, before the personal deductions. Partners for the whole year add theirs
together.

## Donations

| | 2026 and 2027 |
|---|---|
| Ordinary gifts | The part above 1% of threshold income (at least EUR 60), up to 10% of it |
| Periodic gifts | No threshold, at most EUR 1,500,000 a year with partner. Agreed before 4 October 2022, 16:00: no maximum in 2026 |
| Cultural ANBI | Count the gift 25% higher, at most EUR 1,250 extra in total |
| Unreimbursed car costs as a volunteer for an ANBI | 2026: EUR 0.23 per km; 2027: EUR 0.25 per km |

- The receiver is an ANBI (or a support foundation SBBI for ordinary gifts),
  nothing is received in return, the gift can be shown, and an ordinary gift
  is not in cash. Lottery tickets are not gifts.
- A periodic gift is a fixed yearly amount for at least 5 years, agreed in
  writing or at a notary. An association without ANBI status also qualifies if
  it has at least 25 members, full legal capacity and pays no corporate tax.
- A periodic gift in kind above EUR 10,000 a year (EUR 20,000 with a partner)
  needs an independent valuation or a recent invoice.

**Example:** threshold income EUR 50,000 and EUR 900 in ordinary gifts: the
threshold is EUR 500, so EUR 400 is deductible.

## Healthcare costs

Deductible are unreimbursed costs of illness or disability above a threshold,
in the year they are paid, for the taxpayer, partner and children under 27
who cannot pay themselves.

| Threshold income | 2027 threshold | 2026 threshold |
|---|---|---|
| Low income, no partner | EUR 168 (income up to EUR 9,831) | EUR 166 (up to EUR 9,680) |
| Low income, with partner | EUR 336 (joint income up to EUR 19,662) | EUR 332 (up to EUR 19,360) |
| Middle | 1.65% of income, up to EUR 52,211 | 1.65%, up to EUR 51,411 |
| Higher | EUR 862 + 5.75% of the part above EUR 52,211 | EUR 848 + 5.75% above EUR 51,411 |

**What counts:** medical and dental treatment, prescribed medicines, certain
aids, prescribed diets (fixed amounts), extra home help, extra clothing and
bedding (EUR 330, or EUR 825 with proof that extra expenditure was at least
EUR 660 higher than a healthy person's, in both 2026 and 2027 — note an
official source conflict at **exactly EUR 660**: `bd_fisin_2026_zorgkosten`
and `bd_fisin_2027_zorgkosten` say "tenminste € 660", while
`bd_zorgkosten_kleding_beddengoed` says "hoger dan € 660"; because that shifts
the deduction by EUR 495, flag an exact EUR 660 claim under
`../../boundaries.md` section 1 for manual portal review), transport to a
doctor or hospital
(EUR 0.25 per km by car, actual cost otherwise), travel to visit a sick
household member, and travel vaccinations. Someone who cannot walk more than
100 metres, shown for example with a disabled parking card, can add a fixed
EUR 925 for extra transport, less any reimbursement.

**What does not:** insurance premiums, the eigen risico, statutory own
contributions, glasses and contact lenses, eye laser treatment replacing them,
walking aids, wheelchairs, mobility scooters and home adaptations.

**Increase:** with threshold income up to EUR 41,763 in 2027 (EUR 41,123 in
2026), most costs count 40% higher, or 113% higher if the taxpayer or partner
had AOW age on 1 January. Medical treatment and visits to the sick are not
increased.

A yearly total per category is enough for an estimate.

## Partner maintenance

Maintenance paid to an ex-partner is deductible by the payer and taxed for the
receiver. Child maintenance is neither. Also deductible: a lump sum to an ex
after the divorce is final, and, when the ex stays in a home the taxpayer
(partly) owns, the taxpayer's share of the eigenwoningforfait and usually
interest paid on the ex-partner's behalf. Legal costs to reduce maintenance
are not deductible. A written agreement helps as proof.

## Pension saving (lijfrente)

| | 2027 | 2026 |
|---|---:|---:|
| Maximum jaarruimte | EUR 35,373 | EUR 35,589 |
| Percentage of the premiegrondslag | 30% | 30% |
| Franchise subtracted | EUR 19,892 | EUR 19,172 |
| Maximum income counted | EUR 137,800 | EUR 137,800 |
| Maximum reserveringsruimte | EUR 43,287 | EUR 42,753 |
| Unused room counted from | 2017 to 2026 | 2016 to 2025 |
| Small lijfrente: surrender without revisierente up to | EUR 5,599 | EUR 5,513 |

The EUR 137,800 cap stays the same through 2032. **Source conflict:** the
ministry's 2027 list gives EUR 43,418 as the 2027 maximum reserveringsruimte.
Use EUR 43,287 from the Belastingdienst chapter and name both when the amount
matters. The jaarruimte formula and the pension-accrual reduction are in
[inkomensvoorzieningen 2025](../years/2025/entrepreneur/inkomensvoorzieningen-2025.md)
(method only).

**Extra room when a business stops** (converting stakingswinst into a
lijfrente), maximum:

| Situation at stopping | 2027 | 2026 |
|---|---:|---:|
| At most 5 years below AOW age; 45% or more incapacitated with payments starting within 6 months; or stopping through death | EUR 583,806 | EUR 574,867 |
| 5 to 15 years below AOW age; or payments start immediately | EUR 291,915 | EUR 287,445 |
| Other cases | EUR 145,967 | EUR 143,732 |

Conditions apply; work out an actual stop under manual review.

A payment is deductible in the year it is made, within jaarruimte and
reserveringsruimte. Jaarruimte depends on the previous year's income and
pension accrual: 2026 jaarruimte uses 2025 income and pension accrual, and
2027 jaarruimte uses 2026 income and pension accrual. The official Hulpmiddel
Lijfrentepremie gives the exact room. An employee's own pension contributions
are already handled in payroll.

## Disability insurance and study costs

- **AOV:** premiums for private insurance that pays a periodic benefit are
  fully deductible. Policies paying a lump sum are not.
- **Study costs:** abolished, apart from a pre-1 July 2015 performance grant
  (*prestatiebeurs*) with an extended diploma term that definitively became a
  loan in the tax year — covering study years 2010/2011 to 2014/2015 when
  converted in 2026, or 2011/2012 to 2014/2015 when converted in 2027.

In the top bracket, relief on gifts, healthcare costs and partner maintenance is
at most 38.02% in 2027 (37.56% in 2026). Lijfrente and AOV premiums are not on
the official list of capped deductions, so they give relief at the full rate, up
to 49.50%. See `bd_tariefsaanpassing_aftrekposten`.

**Downstream effect on `algemene heffingskorting`:** Personal deductions lower
`verzamelinkomen`. When `verzamelinkomen` sits inside the general tax credit
phase-out band (**2026:** EUR 29,736–EUR 78,426 at 6.398% below AOW age;
**2027:** EUR 30,910–EUR 80,819 at 6.340% below AOW age), a deduction also
**increases** the `algemene heffingskorting` on top of the Box 1 bracket tax
saving. Include that credit effect when estimating a total refund (see
`../years/2026/provisional/rates-and-credits.md` or
`../years/2027/provisional/rates-and-credits.md`).

## Official sources

- `bd_fisin_2027_giften` — Fiscale informatie 2027 -- Aftrek giften: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/aftrek_giften
- `bd_fisin_2027_zorgkosten` — Fiscale informatie 2027 -- Aftrek specifieke zorgkosten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/aftrek_specifieke_zorgkosten
- `bd_fisin_2027_partneralimentatie` — Fiscale informatie 2027 -- Aftrek betaalde partneralimentatie: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/aftrek_betaalde_partneralimentatie
- `bd_fisin_2027_inkomensvoorzieningen` — Fiscale informatie 2027 -- Uitgaven voor inkomensvoorzieningen: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/uitgaven_voor_inkomensvoorzieningen
- `bd_fisin_2027_studiekosten` — Fiscale informatie 2027 -- Aftrek studiekosten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/aftrek_studiekosten
- `bd_fisin_2026_giften` — Fiscale informatie 2026 -- Aftrek giften: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/aftrek_giften
- `bd_fisin_2026_zorgkosten` — Fiscale informatie 2026 -- Aftrek specifieke zorgkosten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/aftrek_specifieke_zorgkosten
- `bd_fisin_2026_inkomensvoorzieningen` — Fiscale informatie 2026 -- Uitgaven voor inkomensvoorzieningen: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/uitgaven_voor_inkomensvoorzieningen
- `bd_fisin_2026_studiekosten` — Fiscale informatie 2026 -- Aftrek studiekosten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/aftrek_studiekosten
- `bd_zorgkosten_kleding_beddengoed` — Extra kleding en beddengoed (prints "hoger dan € 660" for 2026; conflicts with FISIN "tenminste € 660" at exactly EUR 660): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/relatie_familie_en_gezondheid/gezondheid/aftrek_zorgkosten/overzicht_zorgkosten/extra_kleding_en_beddengoed (rolling page — checked 2026-12-21)
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-20)
- `bd_giften_hoeveel_aftrek` — Hoeveel aftrek krijgt u?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/aftrekposten/persoonsgebonden-aftrek/giften_aan_goede_doelen/hoeveel_aftrek_krijg_u/hoeveel_aftrek (rolling page — checked 2026-12-20)
- `rijk_2027_changes_list` — Ministerie van Financiën, Overzicht belastingwijzigingen per 1 januari 2027 (tables 43 and 44, section 1.2.7; read 2026-12-22): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
