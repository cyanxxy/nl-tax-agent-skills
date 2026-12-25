# Calculation guide: VAT adjustments

source_ids: bd_vat_year_end_adjustments, bd_vat_return_explanation, bd_vat_deduction_policy
workflow: vat_return, vat_correction, knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

How to calculate private use, partly exempt use, revision, property, staff
benefits (BUA) and the margin scheme. This guide gives the order and the shape
of each calculation; the topic note has the figures, conditions and sources.

## Contents

- Topic notes and formulas
- Establish the facts first
- Calculate and show
- Which period it belongs to
- Avoid counting twice
- Capital goods, services and property
- What to leave open
- Official sources

## Topic notes and formulas

Open only the note that fits.

| Topic | Shape of the calculation | Note |
|---|---|---|
| Car of the business | *Flat rate:* catalogue value × year fraction × time available × taxable share, limited by the cap. *Actual use:* VAT costs of the year × private km (commuting included) ÷ total km. | [car-private-use.md](../vat-adjustments/car-private-use.md) |
| Other private use and free services | Costs used up: invoice VAT × business share × taxable share. Movable capital goods (within the 5-year window, time-apportioned, rate-separated): (one fifth of the cost per year + running costs) × private share × VAT rate. | [private-use.md](../vat-adjustments/private-use.md) |
| Taxable and exempt turnover | Assign costs directly first. Shared VAT × taxable turnover ÷ total turnover, or × an accepted actual-use key. | [mixed-deduction.md](../vat-adjustments/mixed-deduction.md) |
| Revision of capital goods and investment services, start or stop of the KOR, disposal | Annual share × (use this year − use in the first-use year), subject to the tolerance. On disposal, an ordinary part plus a one-time remainder. | [revision.md](../vat-adjustments/revision.md) |
| Property sale, rent and private use | Establish taxed, exempt or a documented option first, then invoice VAT × deductible share. | [property.md](../vat-adjustments/property.md) |
| Staff benefits and business gifts (BUA) | Costs per recipient per year against the threshold; above it, the deducted VAT less VAT already accounted for on contributions. | [bua.md](../vat-adjustments/bua.md) |
| Margin goods | Margin × rate ÷ (1 + rate), per item (individual) or per rate pool and period (global). | [margin.md](../vat-adjustments/margin.md) |

The income-tax bijtelling for a car is a different calculation. Neither its
amount nor its 500 km rule decides the VAT.

## Establish the facts first

- What the item or cost is, whether VAT was deducted, how it was allocated to
  the business for VAT, the dates of purchase and first use, how it is used
  (taxable, exempt, private) and any earlier correction.
- An old invoice can be the right evidence. Keep the year of purchase or first
  use and the year of the adjustment apart.
- Say what kind of input each figure is: a legal classification, a documented
  choice, an accounting method, an estimate or arithmetic.
- A missing value is a question, never zero.

## Calculate and show

1. Check the topic note, then calculate each line whose treatment and inputs
   are complete. Routine arithmetic does not need an adviser's figure. An
   unsettled classification blocks only its own line.
2. Show the formula, the unrounded amount, the direction (more input VAT, less
   input VAT, or VAT to pay) and the rubric. If the source names a rubric but no
   letter, say so and leave the letter open.
3. Keep four amounts apart: the first deduction, earlier corrections, the new
   adjustment and the final deduction.
4. Round to whole euros once, on the totals in the return, as
   [return-and-rubrics.md](../vat/return-and-rubrics.md) describes. A rounding
   rule for the ratio itself, such as the whole percent for the turnover ratio,
   is part of the formula: apply it as the note says and mention a source
   difference the note records.

## Which period it belongs to

- Annual adjustments go in the **last return of the year**: December for a
  monthly filer, not automatically Q4. Until then, note them as still to come;
  do not take them early. When the book year is not the calendar year, the topic
  note says which year counts or names it as an open point.
- A period already filed is corrected through the correction route
  ([corrections.md](../vat/corrections.md)).
- On a disposal within a revision window, the year of delivery is split: the
  ordinary part up to delivery goes in the last return of the book year, the
  one-time remainder in the return for the period of delivery.
- Some steps are letters or contact that the taxpayer does personally. Give them
  with their dates: the request to have a negative margin balance fixed and the
  repayment request (margin note), the written request for a VAT return when a
  revision falls due during the KOR (revision note), and contacting the tax
  office about an actual-use key (mixed-deduction note).

## Avoid counting twice

Use one mechanism per cost: leave the private part out from the start, **or**
pay VAT on private use, **or** correct the deduction. Check for:

- the same purchase or cost in two adjustments;
- a cap based on VAT that was never deducted;
- a second reduction for exempt use on an already reduced amount;
- a BUA correction on staff car use that already follows the car rules.

## Capital goods, services and property

- Check the first-use date of an investment service against the rules that
  started in 2026. Keep the property and each later service on their own
  schedule. Delivering the property within a service's window also triggers that
  service's one-time remainder.
- Record an existing property option or margin method as a fact. Do not choose
  an option, switch a method or register for the KOR, and do not read a
  percentage test as proof that an option was made.

## What to leave open

Name what is missing: a fact, a classification or option, or a point for a
specialist. Finish the lines that do not depend on it.

## Official sources

- `bd_vat_year_end_adjustments` — Laatste btw-aangifte van het jaar: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar (rolling page — checked 2026-12-21)
- `bd_vat_return_explanation` — Toelichting bij de btw-aangifte: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/brochures_en_publicaties/toelichting_bij_de_digitale_aangifte_omzetbelasting (rolling page — checked 2026-12-21)
- `bd_vat_deduction_policy` — Besluit aftrek omzetbelasting (Stcrt. 2020, 63000): https://zoek.officielebekendmakingen.nl/stcrt-2020-63000.html
- The sources for each topic are in the notes linked above.
