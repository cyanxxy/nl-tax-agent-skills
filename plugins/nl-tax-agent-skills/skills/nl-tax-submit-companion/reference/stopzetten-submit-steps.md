# Manual Steps -- Stopping a Voorlopige Aanslag (Stopzetten)

> **HUMAN-ONLY PORTAL STEPS.** You (the taxpayer) or an authorized human
> perform every step below on your own device. The assistant must not open or
> operate Mijn Belastingdienst, enter values, click controls, confirm, send, or
> submit.

The official form is **"Uitbetaling van mijn voorlopige aanslag stopzetten"**,
found under Inkomstenbelasting in Mijn Belastingdienst. It is only visible once
the voorlopige aanslag (the monthly refund) has actually been issued.

> **Tax year.** This file is written with 2026 as the provisional tax year. For
> a `provisional_2027_stopzetten` workpack apply
> `../nl-tax-shared-resources/reference/provisional-tax-years.md` (resolved
> from the skill directory): the cutoff is 1 October 2027 and every 2026 date
> below takes its 2027 value from that file.

**Hard deadline: stopzetten for 2026 must be done before 1 October 2026.** After
that the form can no longer stop the 2026 refund; any difference is reconciled
later, at the annual return when one is filed.
Before writing checklist steps, compare the current date with 2026-10-01. If the
current date is on or after 2026-10-01, do not generate a stopzetten checklist;
put the passed cutoff in Blockers and route to review/change or annual-return
settlement.

## Steps

1. **You (the taxpayer):** Go to Mijn Belastingdienst (mijn.belastingdienst.nl).
2. **You (the taxpayer):** Log in to Mijn Belastingdienst.
3. **You (the taxpayer):** Under Inkomstenbelasting, open the form "Uitbetaling van mijn voorlopige aanslag stopzetten" for 2026 (visible only after the aanslag has been received).
4. **You (the taxpayer):** Confirm the request to stop the monthly refund before 1 October 2026.
5. **You (the taxpayer):** Save the official response and verify when monthly refunds stop.
6. **You (the taxpayer):** Account for final settlement if an annual return is filed.

## Note

Stopzetten is for taxpayers who **receive** a monthly refund (teruggaaf). If you
currently **pay** monthly and want a different amount, use the CHANGE (wijzigen)
process instead of stopzetten -- stopping payments does not reduce the underlying
debt. Changing recalculates the provisional assessment from current estimates.
