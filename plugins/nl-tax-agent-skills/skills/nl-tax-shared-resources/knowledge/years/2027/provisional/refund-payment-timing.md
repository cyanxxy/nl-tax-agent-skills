# Rule note: Voorlopige aanslag 2027 — refund and payment timing

source_ids: bd_provisional_refund_timing_2027, bd_provisional_unsolicited_2027, bd_provisional_requested_payment, bd_va_refund_dates_2027, bd_va_january_payment_2027
workflow: provisional_assessment
tax_year: 2027
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent on
11 December 2026. No human or tax-professional review has taken place.

## Rule

When a 2027 voorlopige aanslag results in a refund (teruggaaf), the
Belastingdienst pays it out automatically across the year. These are reference
notes for workpack preparation — not a payment guarantee; the Belastingdienst
controls the actual payment runs.

## Refund payment schedule (teruggaaf)

- The amount on the voorlopige aanslag is a **yearly amount**, paid in **equal
  monthly termijnen**, automatically.
- The **first payment** arrives about **8 weeks** after the request.
- **Subsequent payments** usually fall on the **15th of the month**. If the
  15th is a weekend or public holiday, payment moves to the next working day.
- Months that passed before the request are included in the monthly payments
  that remain.
- The refund is paid in one amount only when the termijn amount is less than
  EUR 50, when fewer than 2 termijnen remain in the year, or when the
  assessment is received after the year has ended. This happens automatically;
  the taxpayer cannot arrange it. The money then arrives within about 1 week
  of the date on the voorlopige aanslag.
- If the refund is set off (verrekend) against an outstanding amount, payout
  can take longer.

### Worked example

The official page gives: a request on 1 May showing a EUR 7,000 refund leads
to a first payment around the end of June, with the yearly amount spread over
7 termijnen (June to December) of EUR 1,000 each and the last payment around
15 December.

## Payment dates in 2027

Refunds are paid on 15 January, 15 February, 15 March, 15 April, 17 May,
15 June, 15 July, 16 August, 15 September, 15 October, 15 November and
15 December 2027 (`bd_va_refund_dates_2027`).

## Paying a voorlopige aanslag 2027

Pay an assessment dated January 2027 after 11 January. An earlier payment may
be sent back (`bd_va_january_payment_2027`).

For a voorlopige aanslag 2027 the taxpayer **did not request** (unsolicited
assessment sent in December 2026), it can be paid in at most 11 instalments,
with the first received **before 1 March 2027**, or in one payment
(`bd_provisional_unsolicited_2027`). For a **requested** voorlopige aanslag
2027 to pay, that 1 March rule does not automatically apply: the general rule
is payment within one month after the assessment date (or in monthly
instalments per the schedule printed on the assessment;
`bd_provisional_requested_payment`). Always let the dates and amounts printed
on the *beschikking* govern; do not invent an instalment schedule in the
workpack.

## Changing a voorlopige aanslag mid-year

If the user changes the voorlopige aanslag during the year, the cited pages do
not describe how the new amount is spread. The portal preview is an estimate;
the new beschikking controls the actual amount and timing. Prepare and verify the complete dataset; the change
form requires all applicable categories, not only the changed item.

## Developer instruction

Use this only to set expectations in the provisional workpack. Do not present
exact dates or amounts as guaranteed, and do not convert a workpack estimate
into a payment promise.

## Common failure

Do not promise a lump-sum refund for a mid-year request — a refund is paid in
monthly termijnen across the remaining year unless one of the three published
one-payment situations applies.

## Official sources

- `bd_provisional_refund_timing_2027` — Ik heb een voorlopige aanslag 2027 aangevraagd en ik krijg geld terug - hoe gaat dit?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-aangevraagd-hoe-en-wanneer-krijg-ik-mijn-geld (rolling page — checked 2026-12-20)
- `bd_provisional_unsolicited_2027` — Waarom krijg ik een voorlopige aanslag 2027, terwijl ik er geen heb aangevraagd?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/waarom-ongevraagd-een-voorlopige-aanslag (rolling page — checked 2026-12-20)
- `bd_provisional_requested_payment` — Ik heb een voorlopige aanslag aangevraagd en ik moet betalen - hoe gaat dit?: https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-aangevraagd-hoe-gaat-het-met-betalen (rolling page — checked 2026-12-20)
- `bd_va_refund_dates_2027` — Betaaldatums voorlopige aanslag: https://www.belastingdienst.nl/wps/wcm/connect/nl/home/content/betaaldatums-voorlopige-aanslag (rolling page — checked 2026-12-20)
- `bd_va_january_payment_2027` — Betaal voorlopige aanslagen van januari pas na 11 januari: https://fiscaaldienstverleners.belastingdienst.nl/betaal-voorlopige-aanslagen-van-januari-pas-na-11-januari/
