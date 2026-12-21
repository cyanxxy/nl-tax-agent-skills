## Phase 5 — Deductions compilation

Compile all deductible items from evidence and user-provided data. For a
focused deductions-only request, ask only for the inputs needed for the
deduction calculation (including `drempelinkomen` / partner status where
relevant) without forcing full Box 3 or unrelated phases. While a deductions
question is open, do not preload Phase 5.5 or the credits note.

### 5.1 Alimentatie

- Check for potentially qualifying partneralimentatie or another enforceable
  maintenance obligation; do not assume every transfer to an ex-partner qualifies.
- Verify: kinderalimentatie is NOT deductible -- flag if the user attempts to claim it
- Evidence can be a court order, divorce/cohabitation agreement, notarial deed,
  or other facts supporting a legally enforceable urgent moral obligation, plus
  bank statements showing payment. Unclear enforceability remains manual review.
- Record: total annual amount, evidence_id, assumption_id if amount is estimated

### 5.2 Specifieke zorgkosten (medical expenses)

- Inventory potentially qualifying medical expenses. Reimbursed costs,
  premiums, and the statutory excess are excluded. **Wheelchair: not deductible**; scooters and home modifications are also not deductible
  healthcare costs for 2025.
- Load the reviewed 2025 drempel and increase rules from `../../../nl-tax-shared-resources/knowledge/years/2025/annual/deductions.md`. Ask for
  full-year partner status, drempelinkomen, AOW age on 1 January 2025, and a
  category-level expense breakdown before calculating. If an input is missing,
  name it and leave the result for review rather than guessing.
- Drempelinkomen = boxes 1, 2, and 3 before persoonsgebonden aftrek; combine it
  only for full-year fiscal partners or an elected full-year partnership
- Only the amount above the drempel is deductible
- Note the multiplier for certain specific zorgkosten categories
- Screen for the EUR 925 mobility forfait by asking whether the person can walk
  more than 100 metres independently, what evidence supports that fact, and
  which reimbursements were received or available
- Evidence: receipts, insurance reimbursement statements

### 5.3 Giften (charitable donations)

- Distinguish between periodieke giften (no threshold; **EUR 1.5 million** 2025
  cap subject to the reviewed **transition** rule) and gewone giften (with
  threshold and cap).
- Periodieke giften: verify the notarial deed or written agreement for 5+ years,
  record its date, and route uncertain transition-rule facts to manual review.
- Gewone giften: threshold 1% of drempelinkomen (min EUR 60), cap 10% of drempelinkomen
- Cultural ANBI multiplier: 1.25x up to EUR 1,250 additional
- Verify ANBI registration of recipient organizations
- Evidence: receipts, bank statements, ANBI registration confirmation

### 5.4 Lijfrentepremie (annuity premium)

- Collect premiums paid for lijfrente products
- For jaarruimte 2025, gather the requested 2024 income and pension-accrual/UPO
  inputs and use the official Belastingdienst Hulpmiddel Lijfrentepremie
- For reserveringsruimte, gather 2015-2024 unused-jaarruimte and actual-payment
  history; apply the official tool result and the EUR 42,108 2025 cap
- For an IB-ondernemer, load
  `../../../nl-tax-shared-resources/knowledge/years/2025/entrepreneur/inkomensvoorzieningen-2025.md`; it
  is canonical for the jaarruimte formula, the reserveringsruimte, the timing
  rules, and the extra lijfrentepremieaftrek on staking. The winst component of
  the premiegrondslag is the **winst before ondernemersaftrek**, taken from the
  **preceding calendar year** (art. 3.127 lid 3 Wet IB 2001). For the 2025
  return that is the **2024** figure, which the Phase 2A chain does not produce:
  ask the taxpayer for it as a separate 2024 fact. Do not hand this year's line
  B to the jaarruimte, and never reuse the Zvw base for it.
- Evidence: provider annual statement, UPO/factor-A evidence, historical room
  and payment records, and saved official-tool result

### 5.5 Other deductions

- A qualifying private AOV premium belongs to the **private income-provision category**, **not ordinary business costs**. Inventory the policy and annual
  insurer statement; ambiguous policy types and exact deductibility are manual
  review. Do not reduce business profit by the AOV premium. For an
  IB-ondernemer,
  `../../../nl-tax-shared-resources/knowledge/years/2025/entrepreneur/inkomensvoorzieningen-2025.md` is
  canonical for AOV treatment; it sits beside the lijfrente ruimte in the same
  uitgaven voor inkomensvoorzieningen category.
- Studiekosten: ordinary expenses are not deductible. Screen only for the narrow
  pre-1 July 2015 prestatiebeurs exception, requiring a final DUO notice that
  the grant was not converted into a gift after the diploma period expired
- Restant persoonsgebonden aftrek from prior years; eligible whole-year fiscal partners may allocate this prior-year personal-deduction remainder, subject to traceable scenarios and taxpayer review
- Weekenduitgaven voor gehandicapten (manual-review screen): ask once whether the
  taxpayer cared at home, at weekends or in holidays, for a disabled child,
  brother, sister or ward aged 21 or older who lives in an institution. If
  yes, read `../../../nl-tax-shared-resources/knowledge/deductions/weekenduitgaven-gehandicapten.md`
  (an agent-verified note), collect the facts its developer instruction
  lists, and record the item under `Open questions` as a manual-review item
  with the 2025 amounts; tell the taxpayer the rule was checked by the agent
  against the official pages and not reviewed by a tax professional. Do not add it to the deduction total or map a field for it.
- Any other qualifying deductions from the conversation or documents

### 5.6 Deduction summary

- Total persoonsgebonden aftrek
- Note the allocation order: box 1 first, then box 3, then box 2
- If fiscal partners: note allocation options and model scenarios; do not assume the highest marginal-rate partner is always best. Partner allocation of these deductions is finalized in Phase 6 via `../../../nl-tax-shared-resources/knowledge/calculations/partner-deductions.md`.

---
