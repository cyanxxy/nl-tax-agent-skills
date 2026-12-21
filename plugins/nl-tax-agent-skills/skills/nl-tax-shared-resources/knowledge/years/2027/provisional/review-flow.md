# Rule note: When to review and check your voorlopige aanslag 2027

source_ids: bd_provisional_review_2027, bd_provisional_carryover_2027, bd_provisional_unsolicited_2027, bd_provisional_change_2027
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Published screen headings and both late-change pages.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.

## Contents

- Rule
- Situations the official page names
- Carry-over from 2026
- Unsolicited assessment
- How to check
- If amounts are wrong
- Risk of an incorrect voorlopige aanslag
- Common failure
- Official sources

## Rule

The Belastingdienst advises always checking a voorlopige aanslag 2027 after
receiving it. It is an estimate built from data the Belastingdienst already
had, such as an earlier return; the change page (`bd_provisional_change_2027`)
says a 2027 assessment that was sent and never changed rests on 2025 data.
Changing it is not mandatory, but the amounts paid or received through it are
settled with the 2027 return, so an inaccurate estimate can lead to a later
payment or repayment.

## Situations the official page names

For each, the official page names the form screen where the change is entered:

| Situation | Screen in the form |
|---|---|
| Buying a home | `Woningen en andere onroerende zaken`; purchase costs under `Hypotheken en andere schulden`, heading `Geschatte financieringskosten` |
| Mortgage interest changes (repayment, new mortgage, refinancing costs) | `Hypotheken en andere schulden` |
| Earning more or less from employment | `Inkomsten uit loondienst` |
| The business makes more or less profit | `Winst uit onderneming` |
| Stopping the business (possible stakingswinst) | `Winst uit onderneming` |
| Retiring, or new pension or lijfrente payments | `Pensioen en andere uitkeringen` |

The page also names: more or fewer deductions such as healthcare costs or
partner alimony; giving more or less to charity; marrying, signing a
samenlevingscontract or moving in together; divorcing or separating; and the
death of the fiscal partner.

Stopping the business with stakingswinst stays outside the provisional
business forecast this plugin prepares; record it as a manual-review item.

## Carry-over from 2026

A change to the voorlopige aanslag 2026 made after 15 October 2026 (amount to
pay) or after 20 November 2026 (amount to receive) is not carried into the 2027
assessment. Ask whether such a late change was made and whether it shows on the
2027 assessment. The two official pages word this differently: the change page
(`bd_provisional_change_2027`) gives the 15 October and 20 November dates,
while `bd_provisional_carryover_2027` names only 15 October, without the
pay/receive split, and says the change will
"probably" not be carried (checked by the agent on 17 December 2026). Treat any
2026 change made after 15 October 2026 as a manual review item: check whether it
shows on the 2027 assessment.

## Unsolicited assessment

The Belastingdienst may send a voorlopige aanslag 2027 that was not requested
when it expects, from the 2025 return, that tax will be due. It must be paid
(at most 11 instalments, the first received before 1 March 2027, or one
payment). If its data are wrong, the route is a change.

## How to check

1. Obtain the voorlopige aanslag 2027 (the beschikking).
2. Compare its amounts with the taxpayer's reviewed full-year 2027 estimates
   and the fixed peildatum facts (Box 3 on 1 January 2027, WOZ peildatum
   1 January 2026).
3. Check each category: income (including expected business profit), separate
   own-home components, deductions, and Box 3 assets and qualifying debts.
4. If material differences remain, discuss the change route; the taxpayer
   decides after reviewing the complete estimate and the portal preview.

## If amounts are wrong

- Follow the change procedure in `change-flow.md`.
- Prepare and verify the complete dataset; the change form requires all
  applicable categories, not only the changed item.

## Risk of an incorrect voorlopige aanslag

- If a refund estimate is too high, later correction or annual reconciliation
  may require repayment.
- If a payment estimate is too low or too high, a replacement or later
  assessment may change what is due or refundable.
- These are risk directions only; the workpack does not predict the actual
  cash flow or establish that annual filing is mandatory.

## Common failure

Do not assume an automatically extended voorlopige aanslag 2027 is correct
because the Belastingdienst issued it: it can rest on 2025 data and can miss a
late-2026 change. Do not compare a 2027 assessment against 2026 rates.

## Official sources

- `bd_provisional_review_2027` — Hoe controleer ik mijn voorlopige aanslag en in welke situaties moet ik hem wijzigen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_provisional_carryover_2027` — Hebt u uw voorlopige aanslag 2026 gewijzigd na 15 oktober? Wijzig dan ook uw voorlopige aanslag 2027: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/wijzig-nieuwe-voorlopige-aanslag-als-wijziging-oude-voorlopige-aanslag-niet-is-verwerkt (rolling page — checked 2026-12-17)
- `bd_provisional_unsolicited_2027` — Waarom krijg ik een voorlopige aanslag 2027, terwijl ik er geen heb aangevraagd?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/waarom-ongevraagd-een-voorlopige-aanslag (rolling page — checked 2026-12-17)
- `bd_provisional_change_2027` — In 4 stappen zelf online uw voorlopige aanslag 2027 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
