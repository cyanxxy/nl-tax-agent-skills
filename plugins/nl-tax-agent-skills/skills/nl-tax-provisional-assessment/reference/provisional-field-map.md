# Provisional assessment field reference

## Contents

- Published 2027 screen headings
- Box 1 income and own home
- Box 2 and Box 3
- Deductions and partner allocations
- Fields NOT Present in Provisional
- Human steps for request, change and stopzetten

Use the [year table](../../nl-tax-shared-resources/reference/provisional-tax-years.md)
for the assessment year, WOZ reference year and prefill source. These internal
IDs identify estimated totals. Keep supporting detail by employer or account
in the derivation. Use **Check** for a value already filled in and **Enter**
for an absent or corrected value. Verify uncertain placement in the live form.

## Published 2027 screen headings

The [change guidance](https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen)
(`bd_provisional_review_2027`, checked 19 December 2026) and linked public
2027 help establish these destinations. Other labels below are descriptive.

| Topic | Dutch destination |
|---|---|
| Home purchase | Woningen en andere onroerende zaken |
| Mortgage debt, interest changes and financing costs | Hypotheken en andere schulden |
| Gross pay | Inkomsten uit loondienst |
| Dutch dividend tax withheld on Box 3 investments | Beleggingen |
| Business profit | Winst uit onderneming |
| Pension or benefits | Pensioen en andere uitkeringen |

The 2026 inventory was checked on 6 July 2026 against
`bd_provisional_request_2026`, `bd_box3_2026_provisional`, `bd_provisional_rates_2026`,
`bd_eigenwoningforfait_2025_2026` and `bd_hypotheekrenteaftrek_conditions`.
The 2027 headings alone cannot verify each control in that inventory.

## Box 1 income and own home

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box1.geschat_loon` | Inkomsten uit loondienst · [Geschat inkomen uit werk](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/inkwerknlloon.htm) | Enter gross annual pay | Employment |
| `box1.geschat_pensioen` | Pensioen en andere uitkeringen · Geschat pensioen | Enter | Pension or AOW |
| `box1.geschatte_uitkeringen` | Pensioen en andere uitkeringen · Geschatte uitkeringen | Enter | Benefits |
| `box1.geschat_overig_inkomen` | Geschat overig inkomen | Enter | Other applicable Box 1 income |
| `onderneming.geschatte_winst` | Winst uit onderneming · Geschatte winst uit onderneming | Enter and check | Confirmed full-year IB profit forecast |

The 2027 form computes [loonheffing in the overview](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/brklhsoort.htm).
Compare it with expected withholding from payslips or HR. Use
[Zelf loonheffing berekenen](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/va/zelf_loonheffing_berekenen.htm)
only if the figures differ. Treat expected withholding as a check.

For the home, use *Woningen en andere onroerende zaken* for WOZ and
*Hypotheken en andere schulden* for the loan items below.

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `eigenwoning.geschatte_woz_waarde` | WOZ-waarde met peildatum 1 januari {woz_year} | Enter | Own home |
| `eigenwoning.eigenwoningschuld_0101` | [(Hypotheek)schuld op 1 januari {year}](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdlwrde0101.htm) | Enter | Mortgage, €0 for a new loan on a purchase during the year |
| `eigenwoning.eigenwoningschuld_3112` | [(Hypotheek)schuld op 31 december {year}](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdlwrde3112.htm) | Enter | Mortgage, use repayment schedule |
| `eigenwoning.oorspronkelijke_hoofdsom` | [Oorspronkelijke hoofdsom (en ingangsdatum)](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypovkhfd.htm) | Enter principal and start date | Mortgage, verify against offer or deed |
| `eigenwoning.geschatte_hypotheekrente` | Geschatte hypotheekrente | Enter | Qualifying interest for the applicable period |
| `eigenwoning.geschatte_financieringskosten` | [Geschatte financieringskosten](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/hypdoelfinkos.htm) | Enter | Qualifying one-off loan costs |

Check the municipal WOZ-beschikking. For a purchase without it, flag a
reviewed estimate for checking. Include qualifying mortgage advice, valuation,
NHG and mortgage-deed notary costs. Exclude transfer tax and the leveringsakte.
Keep periodic land charges and the derived own-home components identifiable
as checks where no separate entry is established.

## Box 2 and Box 3

Use *Aanmerkelijk belang* for Box 2 benefits and costs. Keep dividend
withholding distinct from income and from the Box 3 investment amount.

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box2.geschatte_reguliere_voordelen` | Geschatte reguliere voordelen | Enter | Dividends or other regular benefits |
| `box2.geschatte_vervreemdingsvoordelen` | Geschatte vervreemdingsvoordelen | Enter | Disposal gain, e.g. share sale |
| `box2.geschatte_kosten` | Geschatte kosten Box 2 | Enter | Related costs |
| `box2.geschatte_ingehouden_dividendbelasting` | Te verrekenen belasting · Geschatte ingehouden dividendbelasting | Enter | Box 2 withholding |
| `box2.geschat_fictief_regulier_voordeel_bv_lening` | Geschat fictief regulier voordeel bovenmatige lening BV | Check then enter | Established excess BV lending benefit |

Box 3 uses the fictitious method only. Use 1 January of the assessment year
for assets and debts. Preserve exemption categories without double counting.
The portal applies heffingsvrij vermogen and calculates the return.

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box3.geschatte_banktegoeden` | Geschatte banktegoeden | Enter | Bank deposits |
| `box3.geschatte_overige_bezittingen` | Geschatte overige bezittingen | Enter | Other assets |
| `box3.geschatte_groene_beleggingen_spaartegoeden` | Geschatte groene beleggingen en groene spaartegoeden | Enter | Green investments or savings |
| `box3.geschat_contant_geld` | Geschat contant geld en cadeaubonnen | Enter | Cash or gift cards |
| `box3.geschatte_schulden` | Geschatte kwalificerende schulden | Enter | Accepted debts after screening |
| `box3.geschatte_ingehouden_dividendbelasting` | Beleggingen · [Geschatte ingehouden Nederlandse dividendbelasting](https://www.belastingdienst.nl/data/online_aangifte/va2027/contextafhankelijkehelp/nlw/invulhulp/bnblbelgrktbuitbel.htm) | Enter | Estimated Dutch tax withheld on Box 3 investments only |

## Deductions and partner allocations

Use the summary fields the form actually offers. Preserve the underlying
estimates and eligibility checks. For fiscal partners use only the explicit
taxpayer allocation (`U`) where the form asks for one.

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `aftrek.geschatte_alimentatie` | Geschatte alimentatie | Enter | Partner alimony paid |
| `aftrek.geschatte_aftrekposten` | Geschatte overige aftrekposten | Enter | Other qualifying summary deductions |
| `partner.verdeling_box2_inkomen` | Geschatte verdeling Box 2 inkomen | Enter and check | Divisible Box 2 income |
| `partner.verdeling_box3_grondslag` | Verdeling grondslag sparen en beleggen | Enter and check | Joint base, never individual assets or debts |
| `partner.verdeling_eigenwoning_saldo` | Verdeling saldo eigen woning | Enter and check | Joint own-home balance |
| `partner.verdeling_aftrekposten` | Verdeling aftrekposten | Enter and check | Divisible deductions only |

## Fields NOT Present in Provisional

- Omit prefilled personal rows entirely, including from missing items.
- No annual `box1.loonheffing` input alongside gross pay or actual-return
  Box 3 inputs, method choice or calculated return entry.
- No business figure beyond the one forecast. Do not request or build annual
  accounts. Investeringsaftrek (KIA) and stakingswinst have no field of their
  own but belong inside the forecast, using amounts the taxpayer or adviser
  supplies. Never subtract the ondernemersaftrek or MKB-winstvrijstelling from
  it. The Belastingdienst applies those itself.
- Exclude all Zvw fields, values and notes from the IB table and delta.
- No annual itemized care, ANBI/cultural gifts or lijfrente fields. Use
  conservative estimates under the appropriate summary headings.

## Human steps for request, change and stopzetten

You check official authorization before acting for someone else.

### Request or change

1. **Voorbereiden** — You or an authorized human prepare the full estimates.
2. **Inloggen** — You sign in to Mijn Belastingdienst (mijn.belastingdienst.nl)
   and open *Voorlopige aanslag aanvragen of wijzigen*, *Verzoek of wijziging
   voorlopige aanslag {year}*. You choose aanvragen or wijzigen as applicable.
3. **Invullen** — You check any prefill year, correct or remove outdated data
   and verify all current amounts against the table, including unchanged
   rows. You compare loonheffing as above and check the payment/refund preview.
4. **Ondertekenen en verzenden** — You resolve blockers before sending.
   You sign and send (both partners sign a joint request), keep the receipt
   and check response timing (requests usually within four weeks, up to eight).
   You keep the new beschikking and check the monthly amounts and timing.

### Eligible stopzetten only

1. You sign in to Mijn Belastingdienst and under *Inkomstenbelasting* open
   *Uitbetaling van mijn voorlopige aanslag stopzetten* for the correct year.
   The form appears only after receipt of the assessment.
2. You check the selected component, effective date and any repayment before
   confirming the stop before 1 October of that year.
3. You keep the confirmation and official response, check when payments stop
   and handle any separate repayment notice. You reconcile if filing annually.
