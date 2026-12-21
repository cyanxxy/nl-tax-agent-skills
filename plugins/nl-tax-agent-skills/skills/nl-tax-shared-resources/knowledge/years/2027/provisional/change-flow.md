# Rule note: How to change an existing voorlopige aanslag 2027

source_ids: bd_provisional_change_2027, bd_provisional_carryover_2027, bd_provisional_review_2027
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Both late-change pages.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.

## Contents

- Rule
- CRITICAL RULE -- Every field must be complete
- A change to the 2026 assessment may not have reached 2027
- Common reasons to change
- Effect of a change
- How to change
- Developer instruction
- Common failure
- Official sources

## Rule

An existing voorlopige aanslag for 2027 is changed in Mijn Belastingdienst with
the online form `Verzoek of wijziging voorlopige aanslag 2027`. The same steps
apply to changing a voorlopige aanslag Zvw. Prepare and verify the complete
dataset; the change form requires all applicable categories, not only the
changed item.

## CRITICAL RULE -- Every field must be complete

The official change page says that all data must be filled in, including data
that do not change ("Ook de gegevens die niet wijzigen"). A 2027 assessment
that the Belastingdienst sent and that was never changed is based on the
taxpayer's 2025 data. The portal MAY offer to pre-fill figures from the return
over 2025 when the taxpayer opts in; it does not carry forward the figures from
the current voorlopige aanslag. Whether the form opens blank or pre-filled, the
workpack prepares, and the taxpayer verifies, the COMPLETE dataset:

- All income sources (employment, pension, benefits, other income, and the
  expected-business-profit forecast).
- All deductions, including the separate own-home components using the WOZ
  peildatum of 1 January 2026.
- All box 3 assets and qualifying debts on 1 January 2027, after the official
  debt inclusion/exclusion screen.

## A change to the 2026 assessment may not have reached 2027

- For an amount to pay, a change to the voorlopige aanslag 2026 made after
  15 October 2026 is not carried into the voorlopige aanslag 2027.
- For an amount to receive, a change made after 20 November 2026 is not
  carried over.
- The two official pages word this differently: `bd_provisional_change_2027`
  gives the 15 October and 20 November dates, while `bd_provisional_carryover_2027`
  names only 15 October, without the pay/receive split, and says the change will
  "probably" not be carried (checked by the agent on 17 December 2026). Treat any
  2026 change made after 15 October 2026 as a manual review item: check whether it
  shows on the 2027 assessment.
- A taxpayer who changed 2026 after those dates checks the 2027 assessment and,
  if the change is missing, changes 2027 as well. A 2026 change and a 2027
  change are two separate workpacks; never merge them.

## Common reasons to change

The official situations page (`bd_provisional_review_2027`, detailed in
`review-flow.md`) names:

- Buying a home, or a change in mortgage interest
- Earning more or less
- The business making more or less profit, or stopping the business
- Retiring, or new pension or lijfrente payments
- More or fewer deductions, such as healthcare costs, partner alimony or gifts
- Marrying, a samenlevingscontract or moving in together; divorcing or
  separating; the death of the fiscal partner

Other changes, such as a large change in box 3 assets or debts, are discussion
prompts, not items from that page.

## Effect of a change

- The Belastingdienst responds after the change is processed, usually within
  4 to 5 weeks; sometimes longer, but always within 8 weeks.
- The portal preview is only an estimate. Only the replacement beschikking
  determines the actual amount, the treatment of earlier provisional amounts,
  and the payment or refund timing.

## How to change

1. **Taxpayer:** Log in to Mijn Belastingdienst.
2. **Taxpayer:** Choose the menu option "Ik woon in Nederland en wil mijn
   voorlopige aanslag wijzigen".
3. **Taxpayer:** Optionally answer "Ja" to the offer to pre-fill the data from
   the return over 2025, then adjust or delete what differs in 2027.
4. **Taxpayer:** Prepare and verify the complete dataset: all applicable
   income, deductions, and box 3 categories, not only the changed item.
5. **Taxpayer:** Review the portal's estimated summary.
6. **Taxpayer:** Sign and click "Verzenden"; fiscal partners who file together
   both sign. The page "Ontvangstbevestiging" confirms receipt.

## Developer instruction

1. Tell the user upfront: prepare and verify the complete dataset; the change
   form requires all applicable categories, not only the changed item.
2. Ask whether the 2026 assessment was changed late in 2026 and whether that
   change shows on the 2027 assessment.
3. Clearly show what changed between the baseline and the new estimates.
4. Remind the user that a new beschikking controls any payment or refund
   adjustment.
5. For box 3 data, follow `box3-provisional.md`.

## Common failure

Do not prepare only the changed fields. Do not assume a late-2026 change was
carried into 2027. Do not use 2026 rates or peildata for a 2027 change.

## Official sources

- `bd_provisional_change_2027` — In 4 stappen zelf online uw voorlopige aanslag 2027 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
- `bd_provisional_carryover_2027` — Hebt u uw voorlopige aanslag 2026 gewijzigd na 15 oktober? Wijzig dan ook uw voorlopige aanslag 2027: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/wijzig-nieuwe-voorlopige-aanslag-als-wijziging-oude-voorlopige-aanslag-niet-is-verwerkt (rolling page — checked 2026-12-17)
- `bd_provisional_review_2027` — Hoe controleer ik mijn voorlopige aanslag en in welke situaties moet ik hem wijzigen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-12-17)
