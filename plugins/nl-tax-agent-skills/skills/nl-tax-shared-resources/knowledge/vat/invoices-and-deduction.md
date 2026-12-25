# Rule note: VAT evidence, accounting basis, and deduction

source_ids: bd_vat_invoice_basis, bd_vat_cash_basis, bd_vat_cash_basis_eligibility, bd_vat_input_conditions, bd_vat_invoice_requirements, bd_vat_non_deductible, bd_vat_eu_supply_timing, bd_vat_icp, bd_vat_return_explanation, law_wet_ob_1968, eu_vat_regulation_282_2011
workflow: all
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so.

## Evidence and period

Inspect each sales/purchase invoice for its required identifier and party details, invoice and supply dates, country, taxable base, VAT amount/rate, business purpose, and any reverse-charge or credit-note treatment. Use a local evidence ID as the working reference; retain country and relevant tax facts, but do not transcribe full invoice identifiers, names, addresses, VAT numbers, or other identifying numbers into conversation ledgers or saved workpacks. Check duplicate invoices at the source and record the result without copying their full identifiers. Separate VAT from profit or bank receipts. A bank debit alone does not prove deductible VAT.

Under the ordinary invoice basis, output VAT follows the invoice date. An invoice generally must be issued by the fifteenth day after the supply month; a late issue cannot defer VAT beyond the period in which it should have been issued. Advances, non-invoiced consumer supplies, continuous supplies, and private use can have different timing: resolve before assigning a period.

The cash basis applies only where applicable to the taxpayer's activities or otherwise authorized. Output VAT then follows actual receipts; using a bank export does not itself establish permission to use this basis. Some listed sectors use it by default and may document their choice to use the invoice basis. Resolve eligibility instead of choosing whichever produces less VAT.

Input VAT under both ordinary invoice and cash bases uses received purchase invoices and their invoice dates. The invoice must have been received before deduction. Do not wait for payment merely because output VAT uses the cash basis.

For purchases from other EU countries (acquirer side, bd_vat_eu_supply_timing): intracommunautaire services received use the period in which the service was supplied to the taxpayer; do not blindly apply a domestic invoice-date rule. EU goods acquisitions use invoice dates, limited by the fifteenth day after the supply month. Continuous reverse-charged services longer than a year need an annual timing check.

For the taxpayer's own supplies to EU business customers (supplier side), the authority is bd_vat_icp, not the acquisitions page: intra-Community supplies of goods are reported in the period of the invoice date, intra-Community services in the period in which the taxpayer supplied the service, and the transfer of call-off stock (voorraad op afroep) in the period in which transport of the goods began. The same timing applies to rubric 3b and the opgaaf ICP, which the separate ICP workflow prepares.

## Deductible input VAT

Confirm actual delivery to the entrepreneur, business use for taxable activities, and an invoice satisfying the applicable requirements. Ordinary invoices identify supplier and customer, addresses, invoice date/unique number, supplier VAT identifier, description/scope and supply date, taxable bases, rates, and VAT. The invoice-requirements page (bd_vat_invoice_requirements) also lists the supplier's KVK number where the supplier is registered with KVK, while Wet OB article 35a, paragraph 1 (law_wet_ob_1968), does not name a KVK number among the mandatory invoice details: when a purchase invoice lacks only the KVK number, keep the effect on deduction as a manual review item naming both sources instead of rejecting or approving it. Simplified invoices and cross-border invoices have distinct requirements; do not reject or approve them using the ordinary checklist alone.

Input VAT attributable to private, exempt, or non-taxable activities is not ordinary deductible VAT. Taxable zero-rated and supplier reverse-charged sales can support deduction. Split evidenced mixed business/private or taxable/exempt use; unresolved allocations require review. Foreign VAT is not Dutch 5b input VAT merely because the cost is business-related: 5b takes Dutch VAT only, and VAT paid in another EU country may not be deducted in the Dutch return but is reclaimed through the separate EU refund route (bd_vat_return_explanation).

Restaurant food/drink VAT for final consumption is generally not deductible, including business meals. Gifts and staff benefits can need a separate annual limitation review. Reverse-charged VAT appears in the payable rubric first; include it in 5b only to the extent deduction conditions are independently satisfied (bd_vat_return_explanation). A KOR participant normally cannot claim it.

Never reconstruct VAT by dividing every business expense by 1.21. Confirm the actual invoice/rate, supplier treatment, and entitlement. VAT deductibility and income-tax cost deductibility are separate judgments.

## Private purchase on the business name or btw-id

For a purchase used only privately. No Belastingdienst page was found for this case
(2026-12-25); the points below follow the law text, so say that once.

- **No deduction**, whatever the invoice says (bd_vat_non_deductible). If the
  invoice charges VAT, nothing goes in the return.
- **Invoice without VAT ("btw verlegd" or 0%):** the purchase is really a consumer
  sale. A service used only privately counts as bought by a non-entrepreneur
  (eu_vat_regulation_282_2011, article 19), and an EU goods acquisition is taxed
  only for an entrepreneur acting as such (Wet OB article 1(b)). First step: the
  taxpayer asks the seller to correct the invoice to a private sale with the VAT
  due. Then nothing goes in rubric 4.
- **Online service or subscription, not corrected:** Dutch VAT is normally due where
  the customer lives (article 6h), except from an EU seller under the EUR 10,000
  threshold (article 6k). Article 12, paragraph 3 levies it from a recipient who is
  an entrepreneur in the Netherlands: base and VAT in 4b (EU seller) or 4a (non-EU
  seller), nothing in 5b. Example: EUR 100 at 21% is EUR 21 to pay.
- **Goods from another EU country, not corrected:** no source read here makes the
  buyer owe Dutch VAT. Do not present 4b as due; if the seller refuses, the taxpayer
  asks the Belastingdienst.
- **Already filed:** VAT deducted in 5b, or VAT due but not reported, is corrected
  through [VAT corrections](corrections.md).
- Partly business use: [private use](../vat-adjustments/private-use.md). In the KOR,
  VAT that is due goes through the one-off return in [KOR](kor-and-special-cases.md).

## Official sources

- bd_vat_invoice_basis: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/bereken_het_bedrag/hoe_berekent_u_het_btw_bedrag/factuurstelsel
- bd_vat_cash_basis: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/bereken_het_bedrag/hoe_berekent_u_het_btw_bedrag/kasstelsel/
- bd_vat_cash_basis_eligibility: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/bereken_het_bedrag/hoe_berekent_u_het_btw_bedrag/kasstelsel/voor_wie_geldt_het_kasstelsel
- bd_vat_input_conditions: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/welke_btw_is_aftrekbaar/welke_btw_mag_u_aftrekken
- bd_vat_invoice_requirements: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/administratie_bijhouden/facturen_maken/factuureisen/factuureisen
- bd_vat_non_deductible: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/welke_btw_is_aftrekbaar/welke_btw_mag_u_niet_aftrekken
- bd_vat_eu_supply_timing: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_afnemen_uit_andere_eu_landen/aangifte_doen/factuurdatum_of_leverdatum/aangifte_doen_factuurdatum_of_leverdatum
- bd_vat_icp: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp (rolling page — checked 2026-12-17)
- bd_vat_return_explanation: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/brochures_en_publicaties/toelichting_bij_de_digitale_aangifte_omzetbelasting (rolling page — checked 2026-12-17)
- law_wet_ob_1968: https://wetten.overheid.nl/BWBR0002629/2026-01-01
- eu_vat_regulation_282_2011: https://eur-lex.europa.eu/eli/reg_impl/2011/282/oj/eng
