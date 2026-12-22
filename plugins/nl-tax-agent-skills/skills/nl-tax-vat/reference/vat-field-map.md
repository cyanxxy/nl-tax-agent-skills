# Btw-aangifte and VAT corrections for 2025 to 2027

## Contents

- Rubric columns
- Reconciliation
- Correction routes
- Human steps in Mijn Belastingdienst Zakelijk

## Rubric columns

Use these references in the workpack's single table. For each applicable
rubric, show the base excluding VAT and the VAT amount separately where
both exist. A dash means there is no such column. Apply the
[return explanation](../../nl-tax-shared-resources/knowledge/vat/return-and-rubrics.md)
for this year (2027: see *2027 periods* in [SKILL.md](../SKILL.md)). Actions
below apply to returns and to corrected full figures on a suppletie.

| Rubric | Meaning | Turnover / base | VAT | Action |
|---|---|---|---|---|
| 1a | Domestic high rate | `vat.1a.turnover` | `vat.1a.vat` | Enter |
| 1b | Domestic low rate | `vat.1b.turnover` | `vat.1b.vat` | Enter |
| 1c | Other rate, confirmed sports canteen treatment | `vat.1c.turnover` | `vat.1c.vat` | Enter supplied figure |
| 1d | Established private use | `vat.1d.turnover` | `vat.1d.vat` | Enter |
| 1e | Leveringen/diensten belast met 0% of niet bij u belast | `vat.1e.turnover` | — | Enter |
| 2a | Domestic reverse charge received | `vat.2a.turnover` | `vat.2a.vat` | Enter |
| 3a | Goods exported outside the EU | `vat.3a.turnover` | — | Enter supplied figure |
| 3b | Leveringen naar/diensten in landen binnen de EU | `vat.3b.turnover` | — | Enter |
| 3c | EU installation/assembly or qualifying distance sales via direct foreign registration | `vat.3c.turnover` | — | Enter supplied figure |
| 4a | Non-EU purchases/services with established Dutch VAT due | `vat.4a.turnover` | `vat.4a.vat` | Enter |
| 4b | EU acquisitions/services with established Dutch VAT due | `vat.4b.turnover` | `vat.4b.vat` | Enter |
| 5a | VAT due on rubrics 1–4 | — | `vat.5a.vat` | Check |
| 5b | Voorbelasting, eligible Dutch input VAT | — | `vat.5b.vat` | Enter |

- For 1c, 3a and 3c require a sourced taxpayer or adviser figure. Leave
  an applicable unsupported figure open. Keep OSS out of 3c.
- Use 1e for qualifying domestic supplies including domestic reverse charge
  to the customer. Exclude exempt turnover, exports and EU supplies. For 3b
  apply the service exclusions and check the matching opgaaf ICP.
- Check EU goods acquisitions separately. EU supplier services relating
  to real estate with Dutch reverse charge belong in 2a. For 2a, 4a and
  4b, count assessed VAT once on the due side and only the independently
  deductible share once in 5b. Foreign VAT never enters 5b.

## Reconciliation

Account for every rubric with a sourced amount, explicit zero, evidenced
inapplicability or an open question. One scope statement can cover several
inapplicable rubrics. They contribute zero to arithmetic without creating
zero entries. Retain the source components behind each whole-euro figure.

| Check | Calculation | Field / ref |
|---|---|---|
| 5a | Sum VAT in 1a + 1b + 1c + 1d + 2a + 4a + 4b | `vat.5a.vat` |
| Totaal te betalen of terug te vragen | 5a − 5b | `vat.total.balance` |
| Correction delta | Corrected net balance − confirmed prior net balance | `vat.correction.delta` |

Show cents and whole-euro arithmetic separately, explaining rounding and
any control-account differences. Positive means payable, negative means
refund or reduction. The online form calculates 5a and the net result.
Check the displayed label. Never create a numbered 5c or 5g entry.

## Correction routes

Use [the corrections note](../../nl-tax-shared-resources/knowledge/vat/corrections.md).
Keep `Original`, `Corrected` and `Delta` for each affected column. Show any
earlier corrections and the controlling baseline alongside the original.
Use `B:F1` or a dated `B` statement from the filed record. Retain full
unchanged applicable rubrics. Record one route for the original period.

| Route | What the table supports |
|---|---|
| `suppletie` | Enter corrected full columns above. Enter `vat.correction.previous_balance` only here under *Totaalbedrag eerdere btw-aangifte over dit tijdvak*, the confirmed net VAT already declared. |
| `next_return` | Show signed carry components by original rubric and column with original and destination year/period. Only the destination return gives the combined entries. |
| `letter` | Human follow-up under `## Outcome`. No portal entry amounts. |
| `human_review` | Prepare the known figures and name the unsettled route or treatment as the open item. |

On a suppletie, check `vat.total.balance` against *Eindtotaal* and
`vat.correction.delta` against *Totaal te betalen* or the actual refund
label. A delta never replaces a full total. For a carry, keep the source
and evidence of single use behind the destination total. For example, an
increase in eligible input VAT adds to 5b and reduces the net payable.

For a material official-page discrepancy, flag the row under Warnings
for the human to compare with both pages and the portal.

## Human steps in Mijn Belastingdienst Zakelijk

Select only the confirmed route. For `letter`, give only the applicable
letter step. For `next_return`, stop after the carry check until the
destination return itself is confirmed and ready.

You check that any helper's machtiging covers this business tax.
Income-tax authority alone is insufficient.

### Btw-aangifte, including next-return carries

1. You check the invitation, assignment and dates and open that btw-aangifte.
   For a carry you verify the source period, first unfiled destination after
   discovery and that each component appears once in its normal rubric.
2. You enter the applicable whole-euro columns from the destination return,
   preserving minus signs. You check credit notes, adjustments, reverse
   charge, deduction, rounding, 5a and the net result against the table.
3. You check any separate ICP or OSS obligations, review, sign and send,
   and retain the confirmation. You use the return's genuine instructions
   so payment arrives by its deadline. A carry follows this combined
   payment or refund, with no separate assessment to await.

### Suppletie btw

1. You open *btw* → *correctie btw-aangifte* and verify the discovery
   deadline and original period, from the first day of a month through
   the last day of a month.
2. You enter every corrected full rubric including unchanged figures and
   the earlier declared net amount. You check both form results above,
   review, sign and send the correction, and keep the receipt.
3. If the original deadline was still open at correction, you pay extra VAT
   by that deadline using that period's genuine payment reference. After
   the deadline you await the *naheffingsaanslag* and use its own payment
   details, or await the *teruggaafbeschikking* for a refund.

### Letters

- If the suppletie changes 3b, you also send a letter detailing that change
  to Belastingdienst/Central Liaison Office. For 3b alone you send only
  that letter. You keep proof of dispatch.
- For a margin-globalisation or double-declared acquisition refund you
  write to your own tax office, keep a copy and follow its response.
