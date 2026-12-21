# Rule note: VAT business/private use beyond cars

source_ids: bd_vat_private_use, bd_vat_mixed_investment_allocation, bd_vat_movable_private_use, bd_vat_computer_private_use, bd_vat_free_services, bd_vat_mixed_other_goods_services, bd_vat_computer_partial_allocation, bd_vat_private_only_use, bd_vat_year_end_adjustments, bd_vat_return_explanation
workflow: all
tax_year: 2025, 2026
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official sources below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.

## Contents

- Cost/asset treatment
- Official sources

## Cost/asset treatment

Determine VAT allocation independently of IB allocation. Record an existing
documented allocation; never make the taxpayer's election. Distinguish ordinary
consumed purchases, movable capital goods, property, cars, withdrawals of stock,
and free services. Deduction for taxable business use is not a general permission
to deduct private or exempt expenditure.

For ordinary mixed business/private services and consumed goods, accept an
evidenced business/private split and deductible-VAT classification. Supported
arithmetic is eligible invoice VAT × business-use fraction × taxable fraction
of that business use. Keep both fractions' denominators explicit. If the
taxable fraction already describes all use, do not multiply the business share
again. Reconcile any earlier deduction against this final eligible amount.
For goods and services that are not capital goods, the private share is not
deducted at all, and the deduction is assessed at three moments: at purchase
(an estimate, when first use falls in a later period), at first use (actual
use in that period), and at the end of the year of first use (private use over
that year's whole period of use, corrected up or down in the last return of
the year). That year-end figure is final: a change of use in a later year does
not correct the deduction (bd_vat_mixed_other_goods_services).

For a movable capital good wholly allocated to the VAT business with purchase
VAT deducted, annual private-use cost base includes one fifth of acquisition
cost excluding VAT in first-use year and four following years. Time-apportion
that component for first-year/last-year availability (bd_vat_movable_private_use:
"tijdsevenredig"); add relevant annual use,
repair and maintenance costs excluding VAT on which VAT was deducted. Multiply
each rate-separated component by evidenced private-use fraction and its VAT
rate; determine that fraction anew each year (bd_vat_computer_private_use).
After the window, only relevant ongoing costs remain. If purchase VAT
on the private part was excluded initially, do not add an acquisition private-
use charge on that excluded part; the private share of use, maintenance and
repair costs on which VAT was deducted still carries the charge
(bd_vat_movable_private_use). For a good only partly allocated to the business,
a rise in private use within the revision period of five bookyears means more
VAT to pay on that year's one fifth of the acquisition VAT, and a fall gives no
extra acquisition deduction (bd_vat_computer_partial_allocation); return a
changed private share on a partly allocated good as a question with both
years' percentages. Report the resulting private-use VAT in rubriek 1d
'Privégebruik' (bd_vat_computer_private_use) of the last return of the year
(bd_vat_year_end_adjustments; bd_vat_computer_partial_allocation). Cars and
property follow their separate notes.

Before applying that ordinary purchase basis, ask whether financial lease or
huurkoop applies and compare documented acquisition/production cost with the
taxable acquisition/manufacturing base. If the cost is lower, the cited source
requires that taxable base instead. An unestablished lease classification or
taxable base blocks that component; do not automatically reuse purchase cost.

For confirmed taxable free services to the proprietor/family, the cost base can
include materials, staff labour and other costs without previously deducted
VAT. Do not use only claimed input VAT as the free-service output-tax base.
The cited page says such free services count as turnover in the return ("gelden
dan gewoon als omzet") and that the related input VAT is deductible, but names
no rubric; the explanation of the btw-aangifte (bd_vat_return_explanation)
places such fictitious services (fictieve diensten) in rubriek 1d.
For a confirmed withdrawal of business goods to private-only use where
purchase VAT was deducted, VAT is due in rubriek 1 'Prestaties binnenland'
(bd_vat_private_only_use), and bd_vat_return_explanation names rubriek 1d for
this fictitious supply (fictieve levering). Manual review item, timing:
bd_vat_private_only_use says to declare the VAT in the period in which the
private use starts, while bd_vat_return_explanation says to fill 1d only in
the last return of the year (except goods kept after the business ends, which
go in the return for the period they pass to private assets). When this
affects the taxpayer's case, name both pages and both periods; do not choose
one. The base
excluding VAT is: the original purchase price for unused goods withdrawn
within a year of purchase; the current purchase price of comparable goods for
unused goods withdrawn later; the current price of a comparable good in the
same condition for used goods, or, when that price cannot be established and
use lowered the value, the original purchase price less depreciation as usual
for income or corporate tax. Self-made goods use the purchase price of
comparable goods, or production costs (less depreciation when used) when that
price cannot be established. Uncertain valuation/classification stays a
specific question. Staff/relationship gifts require BUA screening instead of
automatically stacking a private-use charge.

`../calculations/vat-adjustments.md` gives an evidenced split or cost-based draft calculation;
missing allocation, cost base, rate, use evidence, or prior deduction blocks
only that affected line. Preserve unrounded components and distinct input/
output effects for the owner and field map.

## Official sources

- bd_vat_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/ (rolling page — checked 2026-12-17)
- bd_vat_mixed_investment_allocation: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/investeringsgoederen
- bd_vat_movable_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/roerende_investeringsgoederen/
- bd_vat_computer_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/roerende_investeringsgoederen/voorbeeld_computer_geheel_bedrijfsvermogen (rolling page — checked 2026-12-17)
- bd_vat_free_services: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_berekenen_aan_uw_klanten/waarover_btw_berekenen/diensten/btw_betalen_over_gratis_diensten
- bd_vat_mixed_other_goods_services: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/overige_roerende_goederen_en_diensten/overige_roerende_goederen_en_diensten
- bd_vat_computer_partial_allocation: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/roerende_investeringsgoederen/voorbeeld_computer_gedeeltelijk_bedrijfsvermogen
- bd_vat_private_only_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/uitsluitend_privegebruik (rolling page — checked 2026-12-17)
- bd_vat_year_end_adjustments: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar (rolling page — checked 2026-12-17)
- bd_vat_return_explanation (Toelichting bij de btw-aangifte, 2025 and 2026 editions): https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/brochures_en_publicaties/toelichting_bij_de_digitale_aangifte_omzetbelasting (rolling page — checked 2026-12-17)
