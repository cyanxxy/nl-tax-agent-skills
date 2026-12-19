## Stopzetten subflow

Check whether the person actually receives a monthly refund and has the
assessment. A payer correcting an amount needs a change. For refunds, compare
the effects of changing and stopping the relevant component using the year's
stopzetten note.

### Data collection steps

1. **Current voorlopige aanslag type** — receiving refund or making payments
2. **Current monthly amount** — how much per month
3. **Reason for wanting to stop** — to determine correct routing
4. **Refund component and prior payments** — deductions, IACK, or algemene
   heffingskorting; record the amount already received without netting it into
   a future-payment guess
5. **Annual filing status** — required / not required / unresolved / plans to
   file; never infer a universal filing duty from stopzetten
6. **If redirecting to change:** collect all estimates as per the change subflow

### Output generation

1. At the generation gate, produce the workpack from `templates/provisional-workpack.md` with stopzetten context, including the `Existing baseline, if any` section and the structured `Stopzetten outcome` section; stopzetten produces no field map
2. Record under `Assumptions` only assumptions the user explicitly accepted
3. If stopzetten is appropriate: include manual checklist for the Mijn Belastingdienst stopzetten process
   and explain the selected component's retroactive or prospective effect;
   show any repayment of prior {year} deductions/IACK payments as a separate
   notice item
4. If redirecting a payment case to change, record the redirect before the next question: the subflow becomes change in the conversation (and, when saved, in the `Subflow` heading and Appendix A `workflow: provisional_{year}_change`); record the known monthly amount and any stated beschikking details with provenance in `Existing baseline, if any` and mark `baseline` `in_progress`; mark `stopzetten_direction` `complete` with the route `change VA (payment case)` in `Stopzetten outcome`; set `confirm` to `not_started` and `generation_confirmed` to `false`; then stop using this file and load only `reference/subflows/change.md`, starting with the full re-entry notice.
5. Do NOT calculate final tax consequences unless all assumptions are explicit and confirmed

---
