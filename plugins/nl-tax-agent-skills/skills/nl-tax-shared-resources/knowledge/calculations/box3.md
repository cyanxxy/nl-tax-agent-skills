# Calculation guide: Box 3 savings and investments

source_ids: bd_box3_2025_calc, bd_box3_2025_actual_return, bd_box3_2026_provisional, bd_box3_2027_provisional, law_wet_inkomstenbelasting_2001
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-26"
review_status: reviewed
review_basis: agent_verified

How to classify assets and debts and work out the fictitious return, and how
the actual return is compared with it in the annual return. This guide gives
the method; take every percentage, allowance and threshold from the year note.

## Contents

- Year notes
- Which method applies
- Classify assets and debts
- Fictitious return in 6 steps
- Actual return (annual return only)
- Fiscal partners
- Official sources

## Year notes

| Year | Peildatum | Note |
|---|---|---|
| Annual 2025 | 1 January 2025 | [fictitious.md](../years/2025/box3/fictitious.md), [actual-return.md](../years/2025/box3/actual-return.md), worked cases in [examples.md](../years/2025/box3/examples.md) |
| Provisional 2026 | 1 January 2026 | [box3-provisional.md](../years/2026/provisional/box3-provisional.md) |
| Provisional 2027 | 1 January 2027 | [box3-provisional.md](../years/2027/provisional/box3-provisional.md) |

For the annual return over 2026, see
[preparation.md](../years/2026/annual/preparation.md).

## Which method applies

- **Annual return:** the fictitious return is always calculated. The person may
  also supply their actual return (werkelijk rendement). The Belastingdienst
  then compares both and uses the lower amount. Supplying the data is not
  choosing a method, so there is no method to recommend.
- **Voorlopige aanslag:** fictitious return only. Do not collect or use an
  actual return. For 2026 and 2027, if the actual Box 3 return for the whole
  year is lower than the fictitious return, the taxpayer can report it in
  the annual return for that year after year-end. A loss partway through
  the year does not establish that result (bd_box3_2026_provisional,
  bd_box3_2027_provisional).

## Classify assets and debts

Put every item in `banktegoeden`, `overige bezittingen` or `schulden` from its
facts, not from its name, and add up only items whose category and value are
settled. List the others separately with the reason; do not drop them or count
them as zero.

- **Loans.** First establish whether the person lent or borrowed. "Loan to a
  friend" can be an asset; "loan" alone says nothing.
- **Debts.** "All debts except the own-home mortgage" is wrong. Check each debt
  against the year note:
  - *in Box 3, for example:* consumer loans, negative bank balances, qualifying
    study finance, loans for Box 3 assets, repayable benefits, inheritance tax;
  - *not in Box 3, for example:* own-home debt, business debts, most Dutch tax
    debts, short current liabilities, deductible maintenance, a non-callable
    inheritance debt of a surviving partner, debts linked to Box 2 or other
    work, and debts to a fiscal partner or minor child.
- **Exemptions.** Take off the cash exemption and the green savings and
  investments exemption before adding up, and leave out receivables that do
  not count (fiscal partner, minor child, non-callable inheritance).

## Fictitious return in 6 steps

Double the heffingsvrij vermogen and the debt threshold only for full-year
fiscal partners. If that status is not confirmed, ask.

1. `deductible debts = max(0, qualifying debts − debt threshold)`. Apply the
   threshold to the total, not per debt.
2. `return = max(0, banktegoeden × bank % + overige bezittingen × other % −
   deductible debts × debt %)`. If the raw result is negative, the statutory
   floor sets `belastbaar rendement` to EUR 0 (art. 5.2 lid 2 Wet IB 2001 /
   Overbruggingswet box 3), so fictitious Box 3 income and tax are EUR 0 and
   never negative. Do not take off the heffingsvrij vermogen here.
3. `rendementsgrondslag = banktegoeden + overige bezittingen − deductible
   debts`.
4. `grondslag sparen en beleggen = max(0, rendementsgrondslag − heffingsvrij
   vermogen)`. **When this is zero, no Box 3 tax is due on the fictitious
   return: stop here.** Steps 5 and 6 are not needed.
5. `share = the person's part of the grondslag ÷ rendementsgrondslag × 100`,
   **cut off (truncated toward zero) at 2 decimals**: 82.456% becomes 82.45%.
6. `voordeel uit sparen en beleggen = return × share ÷ 100`.
   Subtract any remaining **persoonsgebonden aftrek** not absorbed in Box 1
   (statutory order Box 1 → Box 3 → Box 2, art. 6.2 Wet IB 2001) once:
   `belastbaar inkomen uit sparen en beleggen = max(0, voordeel uit sparen en
   beleggen − remaining persoonsgebonden aftrek)`, passing any still-unused
   remainder to Box 2. Then `box3_tax = belastbaar inkomen uit sparen en
   beleggen × Box 3 rate`.

**Why cut off instead of round.** The official pages say to round to 2 decimals
(one step on the 2026 page says 3), but their worked examples cut off: on the
2025 page EUR 271,116 ÷ EUR 328,800 is 82.456% and is shown as 82.45%. Follow
the examples so results match, and say that the official calculation decides.

A higher Box 3 income also raises the verzamelinkomen and can lower the
algemene heffingskorting. Mention that when someone asks what Box 3 costs in
total.

## Actual return (annual return only)

- **What to ask.** For savings, current and deposit accounts: the balance on
  1 January and the interest received in the year. A 31 December balance is not
  needed for these. Year-end, purchase and sale values are needed only for
  assets whose change in value counts, such as investments, crypto and second
  homes.
- **Not included:** the value change of the own home, exempt pension and Box 1
  annuity rights, and exempt life insurance, including a qualifying
  kapitaalverzekering eigen woning. Non-exempt periodic rights, net annuities
  and net pensions may belong in Box 3 (manual review), and so can non-exempt
  capital insurance.
- **No heffingsvrij vermogen** comes off the actual return.
- **No costs** come off it (custody, management, transactions, maintenance,
  bank, adviser), except interest paid on Box 3 debts. A qualifying investment
  in a property can correct its WOZ value under the conditions in the year
  note.
- **A negative total counts as EUR 0** and does not carry to another year.

Show both `voordeel uit sparen en beleggen` outcomes next to each other and
say which is lower. Any remaining persoonsgebonden aftrek from Box 1 is then
deducted **once** from that lower Box 3 benefit (floored at EUR 0, with any
unused remainder passing to Box 2) before multiplying by the 36% Box 3 rate.
When someone prefers not to supply the data, that part is finished, not
missing.

## Fiscal partners

Partners divide only the joint `grondslag sparen en beleggen`, in any split
that totals 100%. They never divide single accounts or debts. The same split
applies to the actual return in the comparison. Compare splits as in
[partner-deductions.md](partner-deductions.md).

## Official sources

- `bd_box3_2025_calc` — Hoe wordt mijn box 3-inkomen over 2025 berekend?: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2025
- `bd_box3_2025_actual_return` — Werkelijk rendement in belastingaangifte 2025: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/werkelijk-rendement-belastingaangifte
- `bd_box3_2026_provisional` — Hoe is het box 3-inkomen op mijn voorlopige aanslag 2026 berekend?: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2026
- `bd_box3_2027_provisional` — Hoe is het box 3-inkomen op mijn voorlopige aanslag 2027 berekend?: https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2027
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001 (chapter 5, art. 6.2): https://wetten.overheid.nl/BWBR0011353/
