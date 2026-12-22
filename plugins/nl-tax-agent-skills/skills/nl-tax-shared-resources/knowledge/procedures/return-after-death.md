# Rule note: Income-tax return after a death (F-aangifte, F-biljet), 2025 and 2026

source_ids: bd_overlijden_melden, bd_nabestaanden_contactpersoon, bd_overledene_aangifteplicht, bd_overledene_wie_doet_aangifte, bd_overledene_hoe_aangifte, bd_nabestaandenmachtiging, bd_nabestaandenmachtiging_wie, bd_nabestaandenmachtiging_aanvragen, bd_overledene_aangiftetermijn, bd_overledene_uitstel, bd_overledene_bericht, bd_odb_f_biljet_2025, bd_odb_f_biljet_2026, bd_odb_f_biljet_woz, bd_fiscal_partner_death_return, bd_fisin_2025_fiscaal_partnerschap, bd_fisin_2026_fiscaal_partnerschap, bd_postuum_loon, bd_ondernemer_overlijdt, bd_kg_202_2025_11, bd_erfenis_eigen_aangifte, bd_overledene_voorlopige_aanslag, bd_overledene_teruggaaf, bd_erfgenaam_belastingschuld
workflow: knowledge_only
tax_year: 2025, 2026
status: active
last_checked: "2026-12-22"
review_status: reviewed
review_basis: agent_verified

The official pages and the F forms for 2025 and 2026 below were read on
22 December 2026. No human or tax-professional review has taken place.

## Contents

- Scope of this note
- Dates by year of death
- Who files, and the nabestaandenmachtiging
- Which form
- Fiscal partnership in the year of death
- Income and deductions that count
- Box 3 in the year of death
- Voorlopige aanslag, refund and debts
- Other returns
- Developer instruction
- Common failure
- Official sources

## Scope of this note

This note answers rule questions only. The plugin prepares no F return, no
workpack and no field list for someone who has died. Valuing an estate, the
profit at death (overlijdenswinst) and accepting or rejecting an inheritance go
to a notary or belastingadviseur.

## Dates by year of death

| | Death in 2025 | Death in 2026 |
|---|---|---|
| Prefilled online return available | From 1 March 2026 | From 1 March 2027 |
| Return received | Before 1 May 2026 | Before 1 May 2027 |
| With extension | 4 months longer | 4 months longer |

- The date in the aangiftebrief decides. The municipality reports the death. For
  someone who lived abroad, the heirs report it by letter with the death
  certificate.
- Within 4 weeks after the death a letter goes to the address of the deceased,
  with a form to name a contact person. That person then gets all the post.
- The letter about the return usually comes within 5 months. No letter by then,
  but a refund or payment expected: file anyway.
- **Extension** is requested before 1 May: online with a nabestaandenmachtiging,
  with the extension form, or by phone. A surviving partner asks separately for
  the deceased and for themselves. Belastingrente still runs from 1 July when an
  assessment with tax to pay follows after that date; see
  [late-filing.md](../years/2025/annual/late-filing.md).
- **Assessment:** within 6 months for a form sent in the year of death; before
  1 July for a return sent before 1 April, and if possible for one sent before
  1 May; usually within 3 months for one sent
  on or after 1 May.

## Who files, and the nabestaandenmachtiging

- The heirs choose one representative, who files and signs: an heir, the
  executor or, for example, a notary. The fiscal partner always signs as well.
- **Online** needs a nabestaandenmachtiging, linked to the representative's own
  login. The DigiD of the deceased may not be used. A representative who is not
  the fiscal partner also needs a DigiD authorisation from that partner.
- Request it online or at a tax office, from one week after the death. It takes
  up to 15 working days, longer between 1 March and 1 May.
- **With a will:** a notary's verklaring van erfrecht or verklaring van executele
  is required. The Centraal Testamentenregister tells free of charge whether
  there is a will.
- **Without a will:** usually no verklaring is needed, but an existing one must
  be sent along. One person applies, in a fixed order that starts with the
  spouse or registered partner and the children (not stepchildren).
- It also gives access to earlier income-tax returns, VAT returns, objections and
  payments of the deceased. It cannot be used to pass on the account number for
  a refund or to see an aangifte erfbelasting.

## Which form

- **Online** in Mijn Belastingdienst, from 1 March after the year of death.
- **Paper form F** of the year of death, from the BelastingTelefoon voor
  nabestaanden, 0800-235 83 54. For an entrepreneur the jaarstukken forms are
  added.
- Filing before 1 March, also in the year of death itself, is possible only on
  paper or with commercial software. The actual return on a home in box 3 cannot
  be claimed then, because the next year's WOZ value is missing; it can follow
  as an addition or a request for ambtshalve vermindering.
- **Earlier years** still open: online with the machtiging, or paper form P.
- **Nonresident:** the form named in the letter.

## Fiscal partnership in the year of death

The partners are fiscal partners until the date of death. The heirs and the
surviving partner can together choose the whole year; it is chosen in the return
and affects both returns.

| | Until the death | Whole year |
|---|---|---|
| Joint income and deductions | Not divided; each reports their own | Freely divided, also those from after the death |
| When to file | F can be filed earlier | After the end of the year, when both incomes are known |
| Online return of the survivor | No machtiging needed | Nabestaandenmachtiging needed; both can be filed together |
| On paper | F for the deceased | F for the deceased and P for the survivor |

- The survivor's own return always waits until the year is over, from 1 March.
- With a whole-year choice, allocate the persoonsgebonden aftrek to the deceased
  only up to their verzamelinkomen. Any remainder with the deceased is lost.
- One official page (`bd_erfenis_eigen_aangifte`) says dividing cannot be done
  online. The F explanations for 2025 and 2026 and the partner page say it can,
  with a nabestaandenmachtiging; follow those.
- General rules: [fiscal-partnership.md](../partners/fiscal-partnership.md).

## Income and deductions that count

- Income and expenses from 1 January up to the death.
- Final wages or holiday pay paid after the death (postuum loon) go in the F
  return when they are on the jaaropgaaf of the deceased. Heirs may instead each
  report their own share in their own return.
- Own home: the eigenwoningforfait is counted by days up to the death. Mortgage
  interest that heirs other than the fiscal partner pay afterwards is not
  deductible in the F return.
- **Entrepreneur:** profit up to the day of death plus the overlijdenswinst. When
  heirs continue the business, settling can sometimes be deferred
  (doorschuiven). The heirs also take over the VAT duties.

## Box 3 in the year of death

- The assets and debts on 1 January count, with the fictitious return for the
  **whole** year. There is no time proportion for a death, unlike emigration.
- **Heffingsvrij vermogen:** 2025 EUR 57,684, or EUR 115,368 when partners for the
  whole year; 2026 EUR 59,357, or EUR 118,714.
- **Actual return (werkelijk rendement)** without a whole-year partnership
  covers the deceased and minor children from 1 January up to and including the
  date of death, with the value on that date as the end value. With the
  whole-year choice, the F explanation allows the partner's amounts to be
  included too, with the value on 31 December.
- **Heirs** report their share of the estate from the next 1 January, also when
  it is not divided yet. Inherited real estate is entered in the year of
  inheritance, usually without tax. Unpaid erfbelasting on 1 January is a debt
  and may be estimated. An heir who claims the actual return must include the
  return on inherited assets after the death.
- Method and year notes: [box3.md](../calculations/box3.md).

## Voorlopige aanslag, refund and debts

- A monthly refund of the deceased is stopped automatically. A voorlopige aanslag
  to pay is not: the heirs change it with the form from the helpline or online
  with the machtiging. The survivor updates their own.
- **Refund:** the contact person gets the assessment and then a form for the
  account number. Payment follows within 8 weeks after that form; proof of who
  the heirs are can be asked.
- **Debts:** heirs have 3 months to decide; the Belastingdienst does not collect
  from the estate in that time. *Zuiver* accepting makes an heir liable with
  their own money, *beneficiair* accepting in principle does not, and rejecting
  gives neither estate nor debts. Exception after beneficiair accepting: someone
  who got a gift from the deceased in the 180 days before the death is liable up
  to that gift for naheffings- and navorderingsaanslagen set after the death. After zuiver accepting, naheffings- and
  navorderingsaanslagen set after the death are limited to what the heir
  received, including gifts in the 180 days before.
- Payment, plans and remission: [paying-a-tax-debt.md](paying-a-tax-debt.md). Each
  heir asks for their own share. For a surviving spouse or registered partner who
  is an heir, their own finances count; for other heirs, including an unmarried
  partner, mainly whether the estate can pay.

## Other returns

The aangifte erfbelasting is a separate return with its own term and exemptions:
[erf-en-schenkbelasting.md](../other-taxes/erf-en-schenkbelasting.md).

## Developer instruction

- Ask the date of death, whether there was a fiscal partner, whether there is a
  will, and whether the aangiftebrief or the machtiging has arrived.
- Offer the calculation of one point, such as box 3, as an estimate. The
  survivor's own resident return belongs to the annual-return skill, where the
  partner split in the year of death stays a manual-review item.

## Common failure

Do not reduce box 3 to the months lived. Do not call the return due before the
year of death is over. Do not combine its deadline with that of the aangifte
erfbelasting. Do not suggest logging in with the DigiD of the deceased.

## Official sources

- `bd_overlijden_melden` — Moet ik een overlijden doorgeven aan de Belastingdienst?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/moet-ik-een-overlijden-doorgeven-aan-de-belastingdienst (rolling page — checked 2026-12-22)
- `bd_nabestaanden_contactpersoon` — Na een overlijden: gegevens van een contactpersoon doorgeven: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/hoe-geef-ik-de-contactpersoon-namens-de-nabestaanden-door (rolling page — checked 2026-12-22)
- `bd_overledene_aangifteplicht` — Moet ik aangifte inkomstenbelasting doen voor de overledene?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-moet-ik-aangifte-doen-voor-overledene (rolling page — checked 2026-12-22)
- `bd_overledene_wie_doet_aangifte` — Wie doet de aangifte inkomstenbelasting voor een overledene?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-wie-doet-de-aangifte-na-overlijden (rolling page — checked 2026-12-22)
- `bd_overledene_hoe_aangifte` — Hoe doe ik aangifte inkomstenbelasting voor een overledene?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-hoe-aangifte-doen-voor-overledene (rolling page — checked 2026-12-22)
- `bd_nabestaandenmachtiging` — Wat kan ik met een nabestaandenmachtiging?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/wat-is-een-nabestaandenmachtiging (rolling page — checked 2026-12-22)
- `bd_nabestaandenmachtiging_wie` — Kan ik een nabestaandenmachtiging krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/nabestaandenmachtiging-belastingdienst-voor-wie (rolling page — checked 2026-12-22)
- `bd_nabestaandenmachtiging_aanvragen` — Hoe vraag ik een nabestaandenmachtiging aan?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/nabestaandenmachtiging-regelen-in-3-stappen (rolling page — checked 2026-12-22)
- `bd_overledene_aangiftetermijn` — Wanneer moet de aangifte inkomstenbelasting van de overledene binnen zijn?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-wanneer-moet-de-aangifte-voor-overledene-binnen-zijn (rolling page — checked 2026-12-22)
- `bd_overledene_uitstel` — Aangifte voor de overledene - kan ik uitstel krijgen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-uitstel-vragen-voor-aangifte-overledene (rolling page — checked 2026-12-22)
- `bd_overledene_bericht` — Aangifte gedaan voor een overledene - wanneer krijg ik bericht?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/aangifte-inkomstenbelasting-gedaan-voor-overledene-wanneer-bericht (rolling page — checked 2026-12-22)
- `bd_odb_f_biljet_2025` — IHZ VPB Aangifte Biljetten 2025 v07 (zip with F-biljet 2025 and Toelichting): https://odb.belastingdienst.nl/documentatie/ihz-vpb-aangifte-biljetten-2025-v07/
- `bd_odb_f_biljet_2026` — IHZ Aangifte Biljetten 2026 v03 (zip with F-biljet 2026 and Toelichting): https://odb.belastingdienst.nl/documentatie/ihz-aangifte-biljetten-2026-v03/
- `bd_odb_f_biljet_woz` — Verwerking van de WOZ-waarde in het F-biljet (10 November 2026): https://odb.belastingdienst.nl/verwerking-van-de-woz-waarde-in-het-f-biljet/
- `bd_fiscal_partner_death_return` — Ik ben fiscale partner van de overledene - hoe doe ik aangifte inkomstenbelasting voor mijzelf?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-fiscale-partner-hoe-aangifte-doen-na-overlijden (rolling page — checked 2026-12-22)
- `bd_fisin_2025_fiscaal_partnerschap` — Fiscale informatie 2025 — Fiscaal partnerschap (1.6): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/fiscaal_partnerschap
- `bd_fisin_2026_fiscaal_partnerschap` — Fiscale informatie 2026 — Fiscaal partnerschap (1.6): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/fiscaal_partnerschap
- `bd_postuum_loon` — De werkgever van een overledene doet aan mij een uitbetaling - hoe is dat belast?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/belasting-betalen-over-postuum-loon-of-uitkering-na-overlijden (rolling page — checked 2026-12-22)
- `bd_ondernemer_overlijdt` — Onderneming wijzigen of beëindigen bij een overlijden: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/ondernemen/onderneming_wijzigen_of_beeindigen/u_overlijdt/u_overlijdt (rolling page — checked 2026-12-22)
- `bd_kg_202_2025_11` — Kennisgroep KG:202:2025:11 Werkelijk rendement en overlijden (updated 15 January 2026): https://kennisgroepen.belastingdienst.nl/publicaties/kg202202511-werkelijk-rendement-en-overlijden/
- `bd_erfenis_eigen_aangifte` — Ik krijg een erfenis - moet ik dat opgeven in de aangifte inkomstenbelasting?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/inkomstenbelasting-waar-aan-denken-als-ik-mijn-belastingaangifte-doe-na-een-erfenis (rolling page — checked 2026-12-22)
- `bd_overledene_voorlopige_aanslag` — Een voorlopige aanslag - wat moet ik doen als nabestaande?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/een-voorlopige-aanslag-stoppen-of-wijzigen-bij-een-overlijden (rolling page — checked 2026-12-22)
- `bd_overledene_teruggaaf` — Ik verwacht een teruggave voor de overledene - hoe krijg ik het geld terug?: https://www.belastingdienst.nl/wps/wcm/connect/nl/na-een-overlijden/content/teruggave-voor-overledene-geld-terugkrijgen (rolling page — checked 2026-12-22)
- `bd_erfgenaam_belastingschuld` — Ik ben erfgenaam van iemand met een belastingschuld - wat kan ik doen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/betalenenontvangen/content/ik-ben-erfgenaam-van-iemand-met-een-belastingschuld-wat-kan-ik-doen (rolling page — checked 2026-12-22)
