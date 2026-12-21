# Rule note: Voorlopige aanslag 2026 — refund payment timing

source_ids: bd_provisional_refund_timing_2026
workflow: provisional_assessment
tax_year: 2026
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

## Rule

When a 2026 voorlopige aanslag results in a refund (teruggaaf), the Belastingdienst pays it out automatically across the year. These are reference notes for workpack preparation — not a payment guarantee; the Belastingdienst controls the actual payment runs.

## Refund payment schedule (teruggaaf)

- The amount on the voorlopige aanslag is a **yearly amount**, paid in **equal monthly termijnen**, automatically — the taxpayer does not need to do anything.
- The **first payment** arrives about **8 weeks** after the request.
- **Subsequent payments** usually fall on the **15th of each month**. If the 15th is a weekend or public holiday, payment moves to the next working day.
- The refund is paid **in one amount** only when the termijn amount is less than **EUR 50**, when **fewer than 2 termijnen** remain in the calendar year, or when the assessment is received after the year has ended. This happens automatically and the taxpayer cannot arrange it; the money then arrives within about **1 week** of the date stated on the voorlopige aanslag.
- If the refund must be set off (verrekend) against an outstanding amount, payout can take longer.
- Make sure the Belastingdienst has the taxpayer's correct rekeningnummer. The
  cited page, as read on 17 December 2026, no longer describes what happens
  when it is missing, so do not promise a delay or timeframe for that case.

### Worked example

Request on 1 May 2026 showing a EUR 7,000 refund: the first payment arrives around end of June, and the year amount is spread over 7 termijnen (June–December) = EUR 1,000 per month, with the last payment around 15 December.

## Changing a voorlopige aanslag mid-year

If the user changes the voorlopige aanslag during the year, treat the portal
preview as an estimate; the amounts and dates on the new voorlopige aanslag
govern. The cited page says only that, for a request, the months already passed
are taken into account in the monthly payments. The change subflow's rule still applies: prepare and verify the complete dataset; the change form requires all applicable categories, not only the changed item.

## Developer instruction

Use this only to set expectations in the provisional workpack (roughly when the
user may receive money). Do not present exact dates or amounts as guaranteed,
and do not convert a workpack estimate into a payment promise.

## Common failure

Do not promise a lump-sum refund for a mid-year request — a refund is paid in monthly termijnen across the remaining year unless one of the three published one-payment situations applies (termijn under EUR 50, fewer than 2 termijnen left, or an assessment received after year-end).

## Official sources

- `bd_provisional_refund_timing_2026` — Voorlopige aanslag aangevraagd en ik krijg geld terug — hoe en wanneer? (now titled for 2027; as read on 17 December 2026 the payment rules on it name no year-specific figure): https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-aangevraagd-hoe-en-wanneer-krijg-ik-mijn-geld (rolling page — checked 2026-12-17)
