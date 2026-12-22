# Rule note: Stopping a voorlopige aanslag 2027 (stopzetten)

source_ids: bd_provisional_stopzetten_2027
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

Targeted agent check, 19 December 2026 — Effective dates and cutoff. The page text covers 2027, although its browser title still says 2026.

The initial agent review was on 11 December 2026. Later checks are dated separately. No human or tax-professional review has taken place.

## Contents

- Rule
- When stopzetten is appropriate
- Effect of stopzetten
- Warning
- Developer instruction
- Common failure
- Official sources

## Rule

Stopzetten is available for a voorlopige aanslag where the taxpayer RECEIVES a
monthly refund (teruggaaf) and wants to stop all or an eligible part of that
refund. If the taxpayer pays a monthly amount, they cannot use stopzetten; they
must change the voorlopige aanslag instead. Stopping a refund does not cancel
the underlying 2027 tax position.

The form is `Uitbetaling van mijn voorlopige aanslag stopzetten` in Mijn
Belastingdienst. It becomes visible only after the taxpayer has received the
voorlopige aanslag 2027.

## When stopzetten is appropriate

Moving abroad requires a residency review and is **not a categorical stopzetten reason**. After a move during the year, or to stop the assessment while living abroad, refer the taxpayer to the BelastingTelefoon Buitenland or an adviser; do not generate stopzetten guidance solely because the taxpayer is moving abroad.

### Current-date gates

Before offering a stopzetten checklist:

- If the taxpayer has not yet received the voorlopige aanslag 2027, say that
  the form is not visible until it arrives and prepare the facts only.
- Compare the current date to 2027-10-01. Stopzetten is possible until
  1 October 2027. If the current date is on or after 2027-10-01, do not
  generate a stopzetten checklist. Record that the cutoff has passed and route
  the user to review/change if estimates are wrong.

### Receiving a monthly refund (teruggaaf)

Stopzetten can be available for review when the taxpayer receives a monthly
amount, for example for hypotheekrenteaftrek or a heffingskorting. The form
can stop the payout for the deductions, or only the payout of the algemene
heffingskorting or the inkomensafhankelijke combinatiekorting. The cited page
does not list reasons for stopping; record the taxpayer's own reason (for
example, a deduction that no longer applies) as a fact.

The last page of the voorlopige aanslag shows which deductions and
heffingskortingen it contains.

To change only the amount of the payout, the route is the change form, not
stopzetten. If a deduction applies for part of 2027 and the taxpayer wants
that part-year amount kept, discuss the change form as the alternative to a
deductions stop that is backdated to 1 January. Present both effects and
record the taxpayer's choice.

### Paying a monthly amount (betaling)

If the taxpayer currently PAYS a monthly amount and the amount is wrong:

- The correct path is to CHANGE the voorlopige aanslag (see `change-flow.md`).
- Official guidance does not allow stopping a payment case.
- Simply ceasing payments can create arrears under the current beschikking; it
  does not correct the estimate.

## Effect of stopzetten

First identify what is being stopped; the effects are not interchangeable:

- **Deductions / the refund based on deductions:** stopzetten works
  retroactively from **1 January 2027**.
- **Inkomensafhankelijke combinatiekorting (IACK):** also retroactively from
  **1 January 2027**. One sentence on the official 2027 page prints
  "1 januari 2026" for deductions and the IACK together, while the rest of the
  page uses 1 January 2027 for both (the deductions paragraph and the repayment
  paragraph). Read the 2026 date as a year that was not updated. The taxpayer
  confirms the effective date the form shows.
- **Algemene heffingskorting:** can be stopped from the first day of any
  month. Treat the effect as prospective, not as the 1 January rule.
- When the payout of deductions or the IACK is stopped later than 1 January
  2027, the taxpayer must repay what was already received in 2027. The
  Belastingdienst sends a **separate notice** about that repayment; do not fold
  it into a guessed monthly amount.
- The Belastingdienst usually responds within 5 weeks and always within 8
  weeks. Actual payment cessation and repayment timing are controlled by that
  notice, not by the workpack estimate.
- If the 2027 return later shows that the taxpayer was owed money, it is still
  paid then. Stopping a refund does **not by itself** establish that every
  taxpayer must file an annual return.

## Warning

Stopping a voorlopige aanslag does NOT mean that no tax is owed for 2027, that
the Belastingdienst will not collect what is due, or that amounts already
received in 2027 disappear.

## Developer instruction

1. Determine whether the user receives a refund or makes payments.
2. If receiving a refund: apply the current-date gates, then ask whether the
   refund is based on deductions, the IACK, or the general credit. Explain the
   applicable effect above and keep any
   repayment of amounts already received separate from future cash flow.
3. If making payments: route to CHANGING the voorlopige aanslag; do not offer
   stopzetten. Record the redirect before the next question under the owning
   skill (`../../../../../nl-tax-provisional-assessment/SKILL.md`): switch to
   `provisional_2027_change`, carry the payment baseline with `B` provenance,
   record the redirect under `## Decisions and open questions`, and require fresh
   confirmation before generating.
4. Warn that stopping a refund does not eliminate the tax obligation and does
   not by itself decide the annual filing obligation.

## Common failure

Do not conflate stopzetten with cancelling the tax obligation. Never apply the
general-credit monthly rule to deductions or the IACK. Do not apply the 2026
cutoff of 1 October 2026 to a 2027 assessment, or the 2027 cutoff to a 2026
one. Do not leave a payment case in `provisional_2027_stopzetten` after
redirecting it.

## Official sources

- `bd_provisional_stopzetten_2027` — Ik wil mijn voorlopige aanslag 2027 stopzetten - kan dat?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/hoe-kan-ik-mijn-voorlopige-aanslag-stoppen (rolling page — checked 2026-12-17)
