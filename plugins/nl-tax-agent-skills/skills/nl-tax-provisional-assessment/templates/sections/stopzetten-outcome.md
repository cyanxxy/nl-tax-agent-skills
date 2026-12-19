## Stopzetten outcome

[For stopzetten, and for a change reached through the stopzetten payment-case
redirect. For request/review and any other change, replace this section's body
with "N/A — not applicable for this subflow"; do not omit the heading.]

If the taxpayer is **moving abroad**, record: "Residency review required; moving abroad is **not a categorical stopzetten reason**." The provisional {year} migration boundary applies and is terminal for this provisional workflow: do not emit a refund-stop checklist solely because of the move, and tell the taxpayer to adjust or stop the voorlopige aanslag personally or with an adviser. An annual M or C precollection draft is a separate workflow and does not change or stop the voorlopige aanslag.

### Current-date cutoff gate

| Item | Value | Src |
|------|-------|-----|
| Current date used for cutoff | [YYYY-MM-DD] | [system/user] |
| Stopzetten cutoff | {year}-10-01 | C:bd_provisional_stopzetten_{year} |
| Cutoff result | [before cutoff / cutoff passed] | C:date_compare |

If the current date is on or after {year}-10-01, do not generate a stopzetten checklist. State that the {year} stopzetten cutoff has passed and route the user to review/change or to a separate filing-status review and, when a return will be filed, annual settlement.

### Cash-flow direction and route

| Item | Value | Src |
|------|-------|-----|
| Current monthly direction | [refund / payment / unknown] | [F/U/?] |
| Route chosen | [stop refund / change VA (payment case) / no action] | C:decision |
| Reason | [short reason] | [F/U/C] |
| Refund component | [deductions / IACK / algemene heffingskorting / unknown] | [F/U/?] |
| Effective date | [date per component or unresolved] | [F/U/C/?] |
| Amount already received in {year} | EUR [amount / unknown] | [F/U/?] |
| Separate repayment notice | [expected for paid deductions/IACK / not applicable / unresolved] | C:review |
| {year} annual filing status | [required / not required / unresolved / plans to file] | [F/U/?] |

### Refund-stop checklist

[Include only for an issued monthly refund before the cutoff.]

> **HUMAN-ONLY PORTAL STEPS.** The taxpayer or an authorized human performs any
> authenticated portal action below personally. The assistant must not open or
> operate the portal, click controls, confirm, send, or submit.

- [ ] I confirmed the current VA pays a monthly refund
- [ ] I confirmed the current date is before {year}-10-01
- [ ] I identified whether the selected refund concerns deductions, IACK, or the algemene heffingskorting
- [ ] I checked the effective date for my component and any separate repayment notice
- [ ] For algemene heffingskorting: I confirmed the selected first day of a month and prospective payment effect from that selected/next payment month
- [ ] I checked the {year} annual filing obligation separately; stopzetten itself does not make filing universally required
- [ ] I used the official Mijn Belastingdienst stopzetten form personally for my {year} monthly refund
- [ ] I kept the confirmation for my records

### Payment-case redirect

[Include only when the taxpayer pays monthly and the amount is wrong.]

Stopping payments does not reduce the tax obligation, and simply ceasing
payments can create arrears under the current beschikking. Route to the change
subflow and carry the payment baseline forward there; do not include the
refund-stop checklist.
