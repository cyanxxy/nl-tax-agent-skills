# Rule note: BUA gifts and staff facilities

source_ids: bd_vat_bua_scope, bd_vat_bua_threshold, bd_vat_bua_exceptions, bd_vat_bua_contribution_policy, bd_vat_year_end_adjustments
workflow: all
tax_year: 2025, 2026
status: active
last_verified: "2026-12-17"
last_agent_verified: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official sources below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.

BUA can exclude deduction for staff facilities, gifts and relationship gifts.
For a gift/relationship benefit, determine whether the beneficiary would have
less than 30% VAT deduction if buying it themselves; that condition and the
recipient's annual threshold matter. Do not automatically deny every business
gift above a spending amount. Staff car private use follows car rules, not
an additional BUA correction. Food/canteen, bicycles, outplacement, necessary
relocation, and food donations have distinct rules; classify them before using
the ordinary-benefit formula.

For ordinary covered benefits, aggregate eligible costs excluding VAT per
anonymous beneficiary per bookyear. Direct costs go to that person; group costs
are divided by the number of people who use or can use the facility. For a
facility that is depreciated, use a reasonable evidenced annual depreciation,
calculated the same way as for income or corporate tax (bd_vat_bua_threshold).
Count only costs on which VAT was paid; cash benefits such as a thirteenth
month or profit share do not count. At totals
no higher than EUR 227 excluding VAT, the BUA threshold does not exclude
deduction; normal taxable-use requirements still apply. Above it, the affected
deducted VAT is excluded, not merely VAT on the excess over the threshold.

For 2025 and 2026, employee/relationship contributions do not reduce costs for
the EUR 227 test. The removal of that reduction applies from 2024. VAT must be
accounted for on contributions. Where the threshold is exceeded, VAT already
paid on the related contribution reduces the VAT to repay on those benefits.
Supported ordinary arithmetic is repayment = affected VAT actually deducted −
contribution VAT already accounted for, bounded to the same benefit/recipient
pool; the source example is EUR 63 − EUR 21 = EUR 42 (bd_vat_bua_threshold).
The cited pages do not say what happens when the contribution VAT is higher
than the affected deducted VAT: never report a negative repayment, and return
that case as a manual review item. Record contribution VAT separately; do not
credit it twice or subtract unrelated output VAT. If input VAT was excluded
initially, do not repay it again. The owner corrects input VAT for the
established BUA adjustment in the last return of the year
(bd_vat_year_end_adjustments) and preserves contribution output VAT separately.

Manual review item, bookyear that is not the calendar year: bd_vat_bua_threshold
sets the threshold "per ontvanger per boekjaar", while
bd_vat_year_end_adjustments describes the last-return settlements as covering
"het afgelopen kalenderjaar" and bd_vat_bua_scope says only "per begunstigde
per jaar". For a taxpayer whose bookyear differs from the calendar year, do not
choose the aggregation period or the correcting return; return it as a question
naming both sources.

Return incomplete beneficiary coverage and special-benefit classification as
explicit questions. Do not infer a complete annual threshold from one quarter
or one gift invoice.

## Canonical repository parity data

```yaml
vat_adjustment_policy:
  bua_threshold_ex_vat: '227'
  gift_recipient_deduction_boundary: '0.30'
```

## Official sources

- bd_vat_bua_scope: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/personeelsvoorzieningen_en_relatiegeschenken/
- bd_vat_bua_threshold: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/personeelsvoorzieningen_en_relatiegeschenken/drempelbedrag_personeelsvoorzieningen_giften_en_relatiegeschenken
- bd_vat_bua_exceptions: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/personeelsvoorzieningen_en_relatiegeschenken/toegestane_aftrek_personeelsvoorzieningen
- bd_vat_bua_contribution_policy: https://zoek.officielebekendmakingen.nl/stcrt-2023-28124.html
- bd_vat_year_end_adjustments: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar
