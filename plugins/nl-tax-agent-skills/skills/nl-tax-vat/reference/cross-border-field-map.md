# Opgaaf ICP and OSS/IOSS for 2025 to 2027

## Contents

- ICP amounts and corrections
- Reconciliation with the btw-aangifte
- OSS/IOSS amounts and corrections
- Human steps in Mijn Belastingdienst Zakelijk

Use these destinations in the single table. The human checks the portal
wording, line arrangement and precision, comparing any flagged official
discrepancy with both sources.

## ICP amounts and corrections

Follow the [ICP explanation for the filing year](../../nl-tax-shared-resources/knowledge/vat-cross-border/icp.md)
(2027: see *2027: draft only* in [SKILL.md](../SKILL.md)).
Keep a stable customer alias (`customer_01`), official two-letter VAT country
code (`EL` Greece, `XI` Northern Ireland goods only), kind, rubric, period,
net amount excluding VAT and source. For corrections add original period
(`YYYY_Qn`, `YYYY_Mnn` or `YYYY_Y`), reason and signed difference.

| Kind | Current period | Earlier error | Field / ref |
|---|---|---|---|
| Goods, including ordinary ABC | 3a | 2a | `icp.row.<alias>.goods_amount` |
| Qualifying services | 3a | 2a | `icp.row.<alias>.services_amount` |
| Confirmed simplified ABC with taxpayer as intermediary B | 3b | 2b | `icp.row.<alias>.triangulation_amount` |

Keep the dated human VIES result and business-status evidence with each
customer alias. Check details where available, including the note's German
exception. State beside the table that the human supplies real IDs from
their own records. A distinct row alias never creates a new customer.

Sum invoices and current credits once per customer, kind and rubric,
separating original periods for errors. Keep raw cents and any confirmed
form rounding. No VAT due column. Count lines per rubric. More than 100
is **ICP rubric line limit**, requiring software or a tax service provider.
Keep goods and services separate in the workpack even if the form combines
them on one line. Rubric 1 is a status check, never an amount.

- Current cancellations and price reductions can make rubric 3 negative.
  For previously reported goods refused by the customer, a credit invoice
  reduces ICP 3a and VAT 3b in its issue period. Without a credit invoice
  use negative 2a and keep **returned goods without credit invoice** open
  for review of the separate VAT letter to the Central Liaison Office.
  Undeclared refused goods have no reported sale to reverse.
- For an earlier error retain filed amount, corrected target and signed
  corrections already reported. Only the remaining difference goes in
  the next ICP. Historical evidence can concern any earlier ICP period.
- For a wrong ID use two rows for the same period and kind, negative under
  the old alias and positive under the verified new one. Check they cancel.
  Show any separate amount error once.

## Reconciliation with the btw-aangifte

Current ICP 3a + 3b must equal VAT 3b for the same dates. Include own-goods
transfers in both. Exclude ICP 2 corrections and call-off stock rubrics 4/5.
Check errors against the original period and correct VAT separately.

Show goods and services coverage separately when frequencies differ.
For monthly ICP against quarterly VAT, show all three sourced monthly
totals against the quarter. Treat other periods as comparison evidence
without merging workpacks. Explain cents or entry-rounding differences.

For new means of transport sold to a non-taxable EU customer the human
sends the invoice copy and covering letter to Belastingdienst/Central
Liaison Office outside ICP. Keep **new means of transport rubric review**
and any related difference open for a specialist. Any unexplained remainder
also blocks readiness.

## OSS/IOSS amounts and corrections

Use [Annex III in the OSS note](../../nl-tax-shared-resources/knowledge/vat-cross-border/oss.md).
The human checks registration, tax period and currency in Part 1.

| Destination | Dimensions and amount | Field / ref |
|---|---|---|
| Part 2 current | Alias, scheme, consumption state, rate type and percentage, kind, origin, exclusive base | `oss.row.<alias>.taxable_base` |
| Part 2 current | Same alias and dimensions, actual VAT | `oss.row.<alias>.vat_amount` |
| Part 3 correction | Separate alias, scheme, consumption state and original period, signed VAT only | `oss.row.<alias>.vat_amount` |
| Part 4 check | Per state, current VAT + that state's corrections | `oss.total.<country>.balance` |
| Part 5 check | Sum of positive balances | `oss.total.payable` |

Use nonnegative current pairs, one per group and standard or reduced rate
(percentage above 0 through 100). Keep tax point, original currency,
conversion and dated rate evidence with the group. For Union goods only,
retain XI under specialist review of reporting and threshold treatment.
Never use GB. Non-Union covers services and IOSS qualifying imported goods.

| Union Part 2 | Origin |
|---|---|
| 2a | Services from NL or fixed establishments outside the EU |
| 2b | Goods dispatched from NL |
| 2c | Services from fixed establishments in other EU states |
| 2d | Goods dispatched from other EU states |

For 2c/2d require specialist review. The human supplies the other state's
identifier separately. Keep reason, date and historic rates as evidence only.
Use corrected target VAT − originally filed VAT − prior signed corrections,
without base, rate or kind split. Keep scheme and consumption state fixed.
Earliest original periods are `2021 Q3` for Union/non-Union and `2021 M07`
for IOSS. These are correction facts only.

Record original and current due dates (last day of the following month).
Record the window end (original due date + three years) and check actual
or planned submission against it. Original filing date is irrelevant.
After expiry or ended registration, block inclusion and use the consumption
state's procedure, including the note's Heerlen exception where applicable.

Show `oss.total.<country>.current_vat` (lowercase country code) and sibling
`.corrections`, `.balance`, `.payable` and `.refund` as checks. Keep each
negative balance separate for that state's refund review and show total
refunds as `oss.total.refund` without reducing Part 5.

## Human steps in Mijn Belastingdienst Zakelijk

You check any representative's authorization and the exact filing period.

**Opgaaf ICP**

1. You open the opgaaf ICP. Outside a fiscal unit you answer *Nee* if
   rubric 1 asks about a *fiscale eenheid*, otherwise you leave it empty.
2. You match each alias to the real ID in your records and enter the ID,
   country and current amounts in the indicated rubrics. You check the
   actual columns and enter corrections with original periods and signs.
3. You compare rubric 3 with VAT 3b over matching dates, review, sign and
   send the declaration and keep the confirmation.

**OSS / IOSS**

1. You open the scheme’s *btw-melding* and check origin and euro precision.
2. You enter current euro base/VAT pairs by state and rate, then signed
   VAT corrections by state and original period. You verify each country
   balance and the amount payable against the table.
3. You review, sign and send, retain the receipt and pay by the confirmed
   deadline using the payment details from that declaration.
