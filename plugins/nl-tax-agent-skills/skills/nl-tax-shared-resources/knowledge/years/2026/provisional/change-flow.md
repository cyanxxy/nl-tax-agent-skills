# Rule note: How to change an existing voorlopige aanslag 2026

source_ids: bd_provisional_change_2026
workflow: provisional_assessment
tax_year: 2026
status: active
last_checked: "2026-07-16"
review_status: reviewed
review_basis: agent_verified

## Rule

An existing voorlopige aanslag for 2026 is changed through the same "Voorlopige aanslag aanvragen of wijzigen" entry in Mijn Belastingdienst (request and change share one combined flow). Prepare and verify the complete dataset; the change form requires all applicable categories, not only the changed item.

## CRITICAL RULE -- Every field must be complete

A change requires all applicable categories, not only the changed item. The portal MAY offer to pre-fill figures from the taxpayer's most recent aangifte (the data from two years prior) when they opt in -- it does not carry forward the figures from the current voorlopige aanslag. Whether the form opens blank or pre-filled, the workpack must prepare, and the taxpayer must verify, the COMPLETE dataset:

- All income sources (employment, pension, benefits, other income, and the
  dedicated expected-business-profit forecast); include business profit in the
  Box 1 review rollup
- All deductions, including the separate own-home components using the WOZ
  peildatum of 1 January 2025
- All box 3 assets and qualifying debts after the official debt
  inclusion/exclusion screen

Official guidance states that all data must be present in the form, including data that does not change ("Houd er rekening mee dat u alle gegevens moet invullen. Ook de gegevens die niet wijzigen"), so the workpack must always cover the full dataset.

## A late change to the 2025 assessment

No live page states until when a change to the voorlopige aanslag 2025 was
carried into 2026. If the taxpayer changed 2025 after 15 October 2025, do not
assume the change followed: check whether it shows on the 2026 assessment and
re-derive the 2026 estimate from the taxpayer's own current forecast. The
cutoffs for a late 2026 change are in `../../2027/provisional/change-flow.md`.

## Common reasons to change

- Salary increase or decrease
- New mortgage, mortgage change, or mortgage payoff
- Partner situation change (marriage, registered partnership, separation, divorce)
- Changed deductions (started or stopped alimony, new insurance premiums)
- Started or stopped self-employment
- Significant change in box 3 assets or debts
- Retirement or loss of employment

## Effect of a change

- A new beschikking (decision) is issued after the change is processed
- The replacement beschikking may adjust future payments or refunds for the
  remaining part of the year
- The Belastingdienst recalculates the assessment from the newly submitted complete dataset
- The portal preview may indicate a higher payment/lower refund or a lower
  payment/higher refund, but it is only an estimate
- Only the replacement beschikking determines the actual amount, treatment of
  earlier provisional amounts, and future payment/refund timing

## How to change

1. **Taxpayer:** Log in to Mijn Belastingdienst
2. **Taxpayer:** Open "Voorlopige aanslag aanvragen of wijzigen" for 2026 (request and change share one combined flow)
3. **Taxpayer:** Choose to change (wijzigen) the existing 2026 voorlopige aanslag; optionally accept the offer to pre-fill prior-year figures
4. **Taxpayer:** Prepare and verify the complete dataset: all applicable income, deductions, and box 3 categories, not only the changed item
5. **Taxpayer:** Review the portal's estimated summary and possible future monthly amount
6. **Taxpayer:** Sign and send (ondertekenen en verzenden)

## Developer instruction

When building a workpack for changing a voorlopige aanslag 2026:

1. Tell the user upfront: prepare and verify the complete dataset; the change form requires all applicable categories, not only the changed item
2. If previous workpack data is available, pre-populate the workpack as a starting point but have the user confirm every field (note that the portal itself may also offer to pre-fill prior-year figures)
3. Clearly show what changed between the old and new estimates
4. Present the delta per item. Compare monthly amounts only when the taxpayer
   supplies the portal preview or the replacement beschikking; never predict one
5. Remind the user that a new beschikking will be sent and that it, rather
   than the workpack delta, controls any payment/refund adjustment
6. For box 3 data, follow box3-provisional.md rules

## Common failure

Do not prepare only the changed fields. The Belastingdienst guidance requires all data to be filled in again, including unchanged data. Always ensure the workpack contains the full dataset.

## Official sources

- `bd_provisional_change_2026` — In 4 stappen zelf online uw voorlopige aanslag 2026 wijzigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-07-16)
