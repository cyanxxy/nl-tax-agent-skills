# Calculation guide: Box 2 substantial interest (aanmerkelijk belang)

source_ids: bd_box2_rates_2025_2026, law_wet_inkomstenbelasting_2001
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

How to work out Box 2 income and tax for a standard case. This guide gives the
method; take every rate and threshold from the year note.

## Contents

- Year notes
- When a standard calculation fits
- Calculation
- Fiscal partners: one lower bracket per return
- Losses
- Expected sale in a provisional year
- Manual review
- Official sources

## Year notes

| Year | Rates and bracket | Income, costs and borrowing |
|---|---|---|
| 2025 | [box2-rates.md](../years/2025/box2/box2-rates.md) | [box2-income-guidance.md](../years/2025/box2/box2-income-guidance.md), [fisin-aanmerkelijk-belang.md](../years/2025/box2/fisin-aanmerkelijk-belang.md) |
| 2026 | [box2.md](../years/2026/provisional/box2.md) | [fisin-aanmerkelijk-belang.md](../years/2026/provisional/fisin-aanmerkelijk-belang.md) |
| 2027 | [box2.md](../years/2027/provisional/box2.md) | the same note, including the source conflict on the borrowing threshold |

## When a standard calculation fits

- The interest is generally 5% or more, held directly or indirectly, alone or
  with the fiscal partner. Shares, winstbewijzen, options and similar rights
  count.
- The person lives in the Netherlands all year and none of the manual-review
  points below applies.
- Regular benefits, any disposal benefit and any loss to set off are each
  known from a source. An amount nobody mentioned is a question, not zero.

## Calculation

Show every line, and call the result indicative (an estimate in a provisional
year):

1. `disposal_benefit = net transfer price − acquisition price`. Starting from
   gross proceeds, subtract the selling costs **once** to get the net transfer
   price.
2. `box2_net = regular benefits − deductible direct costs + disposal_benefit`.
   If `box2_net` is negative, it is a **Box 2 loss** (subject to statutory loss
   set-off rules, never negative bracket tax): flag it for manual review.
3. For full-year fiscal partners, apply the chosen partner allocation to
   positive `box2_net` **before** applying each partner's individual loss
   set-off or any remaining persoonsgebonden aftrek.
4. `box2_taxable = max(0, partner's share of box2_net − confirmed loss set-off
   − applicable remaining persoonsgebonden aftrek)` (personal deductions reduce
   Box 1 first, then Box 3, then Box 2 under art. 6.2 Wet IB 2001).
5. Tax: on positive `box2_taxable`, apply the lower rate up to the year's
   threshold and the higher rate above it.
6. Subtract Dutch dividend tax withheld in the same year from the gross Box 2
   tax. When the credit is higher than the tax, the difference counts towards a
   refund.

## Fiscal partners: one lower bracket per return

Full-year fiscal partners may divide Box 2 income in any split that totals
100%. Each partner's **return** has its own lower bracket (24.5% in 2025 and
2026), so together they can use twice the threshold, but only when the income
is actually split over both returns. Giving 100% to one partner does not double
that partner's bracket.

Show the income and tax for each partner in the splits you compare, and name
the split with the lowest combined tax. The partners choose; see
[partner-deductions.md](partner-deductions.md).

## Losses

A negative Box 2 result, or a loss carried from another year, is a
**manual-review** item and needs its source, for example the assessment that
fixed the loss. Never compute negative Box 2 bracket tax and never apply an
unverified loss set-off: leave any unconfirmed loss or carry-back /
carry-forward claim open for manual review while calculating the other lines.

## Expected sale in a provisional year

Include a disposal benefit only when the person expects to sell or transfer
shares or rights in that year. Use an estimated net transfer price only for an
expected arm's-length sale. If that price or the acquisition price is
uncertain, use manual review.

## Manual review

Collect the facts and stop the standard calculation for:

- an unclear percentage, share class, options or ownership chain between
  partners;
- a valuation dispute, a price that is not arm's length, or related parties;
- emigration, immigration, treaty questions, nonresidence or residence for part
  of the year;
- death during the year;
- a restructuring, merger, demerger, share exchange, conversion or informal
  capital, and DGA cases that depend on corporate tax;
- an inherited or gifted interest, an uncertain old acquisition price, or a
  fictitious disposal;
- legal, advisory or financing costs with a mixed or unclear purpose;
- a negative Box 2 result, unverified prior-year Box 2 losses, or loss
  carry-back / carry-forward elections;
- **borrowing from the own BV (excessief lenen)** above or near the year's
  threshold. Earlier fictitious benefits, repayments and the exception for
  own-home loans change the usable amount. Do not calculate a fictitious
  benefit without an amount and a source from the person or their adviser.

## Official sources

- `bd_box2_rates_2025_2026` — Box 2: uitleg en tarieven: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_2/box_2 (rolling page — checked 2026-12-21)
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001 (art. 2.12, 2.17, 4.6, 4.12 to 4.14b, 6.2): https://wetten.overheid.nl/BWBR0011353/
- The sources for each year's figures are in the year notes above.
