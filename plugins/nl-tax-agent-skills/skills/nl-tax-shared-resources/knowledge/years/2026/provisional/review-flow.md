# Rule note: When to review and check your voorlopige aanslag 2026

source_ids: bd_provisional_review_2026
workflow: provisional_assessment
tax_year: 2026
status: active
last_checked: "2026-07-16"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Situations that warrant a conversation review
- How to check
- If amounts are wrong
- Risk of incorrect voorlopige aanslag
- Developer instruction
- Common failure
- Official sources

## Rule

A voorlopige aanslag should be reviewed whenever the taxpayer's financial
situation changes significantly during the year. An inaccurate estimate can
lead to a replacement notice, repayment, or a different annual assessment when
a return is filed.

## Situations that warrant a conversation review

The following situations mean the voorlopige aanslag should be checked and potentially changed:

### Income changes

- Started a new job or changed employer
- Received a salary increase or decrease
- Lost employment (ontslag, einde contract)
- Retired or started receiving pension/AOW
- Started or stopped receiving benefits (WW, WIA, bijstand)
- Started or stopped self-employment, or expected business profit changed

### Housing changes

- Bought a new home (new mortgage interest deduction)
- Sold a home (mortgage deduction may no longer apply)
- Moved to a different home
- Refinanced or changed mortgage terms
- Paid off mortgage or made extra mortgage repayments

### Partner situation changes

- Marriage or registered partnership (geregistreerd partnerschap)
- Separation or divorce
- Partner started or stopped working
- Death of a partner

### Deduction changes

- Started or stopped paying alimony (alimentatie)
- Changed insurance premiums (lijfrente, arbeidsongeschiktheid)
- Significant change in deductible care costs or gifts
- Changed charitable giving patterns

### Prior-year based assessment

- Received an automatically generated voorlopige aanslag based on prior-year data that no longer reflects the current situation
- The Belastingdienst may issue a later **unsolicited** EVA (Eerste Voorlopige Aanslag) from earlier data; it **may be issued**, but it is **not guaranteed**. If one arrives and the situation has changed, it must be reviewed.

## How to check

1. Obtain the beschikking (decision letter) for the current voorlopige aanslag
2. Compare the amounts listed on the beschikking with the taxpayer's reviewed
   full-year 2026 estimates and fixed peildatum facts
3. Check each category: income (including expected business profit), separate
   own-home components, deductions, and Box 3 assets/qualifying debts
4. If material differences remain, discuss the change route; the taxpayer
   decides after reviewing the complete estimate and portal preview

## If amounts are wrong

- Follow the change procedure described in change-flow.md
- Prepare and verify the complete dataset; the change form requires all applicable categories, not only the changed item.

## Risk of incorrect voorlopige aanslag

- If a refund estimate is too high, later correction or annual reconciliation
  may require repayment
- If a payment estimate is too low or high, a replacement or later assessment
  may change what is due or refundable
- These are risk directions only; the workpack does not predict the actual
  cash flow or establish that annual filing is mandatory

## Developer instruction

When helping a user review their voorlopige aanslag:

1. Ask about life events and changes since the voorlopige aanslag was issued or last changed
2. Walk through each category (income, deductions, box 3) and compare to the amounts on the beschikking
3. If discrepancies are found, recommend changing the voorlopige aanslag and guide to change-flow.md
4. If the user receives a monthly refund that may be too high, warn about repayment risk
5. If the assessment was issued without a taxpayer request (EVA), explicitly ask whether the earlier-data basis still applies

## Common failure

Do not assume that an existing voorlopige aanslag is correct just because the Belastingdienst issued it. An EVA issued without a taxpayer request can use earlier data that may be outdated. Always prompt the user to compare it with their current situation.

## Official sources

- `bd_provisional_review_2026` — Hoe controleer ik mijn voorlopige aanslag en in welke situaties moet ik hem wijzigen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/in-welke-situaties-moet-ik-mijn-voorlopige-aanslag-wijzigen (rolling page — checked 2026-07-16)
