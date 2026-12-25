# Rule note: VAT return preparation and rubric mapping

source_ids: bd_vat_return_walkthrough, bd_vat_rubric_structure, bd_vat_return_obligation, bd_vat_return_deadlines, bd_vat_rounding, bd_vat_domestic_reverse_charge, bd_vat_eu_acquisitions, bd_vat_non_eu_services, bd_vat_icp, bd_vat_eu_b2c_goods, bd_zakelijk_login_machtigen, bd_vat_return_explanation, bd_vat_private_only_use, law_awr, rijk_2027_changes_list
workflow: all
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so.
These notes support bounded preparation of a btw-aangifte (VAT return for omzetbelasting) for an entrepreneur established in the Netherlands; they do not establish final tax liability or authorize filing.

## Contents

- 2027
- Period, obligation, and deadline
- Supported entries
- Rounding and handoff
- Authorization for someone helping with business tax (machtigen)
- Official sources
- Extended preparation links

## 2027

- **No 2027 explanation yet:** the newest "Toelichting bij de btw-aangifte" is
  the 2026 edition (`bd_vat_return_explanation`, read 2026-12-22). The rubrics
  below are the 2026 basis for a 2027 period, not a confirmed 2027 form.
- **Deadlines** for every 2027 period are published (next section).
- **Unchanged figures:** `rijk_2027_changes_list` (tabel 34) gives for 2027 VAT
  rates of 21% and 9%, a KOR turnover limit of EUR 20,000 and a registration
  threshold for small businesses of EUR 2,200. It names no VAT rule change for
  2027, but it lists main changes only, so that does not prove nothing changes.
- **Other VAT notes** (deduction, KOR, ICP, private use and other adjustments)
  apply to 2027 as they stand: the official Wet OB 1968 file had no version later
  than 1 January 2026 when checked on 2026-12-25.
- **Changed from 1 January 2027:** the one-stop shop and the EUR 10,000
  threshold for sales to EU consumers, see
  [the OSS note](../vat-cross-border/oss.md).

## Period, obligation, and deadline

Establish VAT registration, the actual assigned period, and any invitation or portal notice. A ready or received return must be submitted even where no tax is payable. A true nil return requires no reportable turnover, input VAT, reverse charge, acquisitions, or adjustments; a zero net result alone is insufficient. KOR and exclusively exempt activities need separate screening.

For Dutch resident entrepreneurs, the public deadline table (bd_vat_return_deadlines, page version of 15 December 2026) gives these return and payment deadlines: Q4 2026, 31 January 2027; November 2026, 31 December 2026; December 2026, 31 January 2027; annual 2026, 31 March 2027. Its 2027 rows follow the same pattern: a monthly or quarterly deadline is the last day of the month after the period (January 2027: 28 February 2027; Q1 2027: 30 April 2027; read 2026-12-22), and the annual 2027 deadline is 31 March 2028. Verify the user's assigned period and official deadline. Foreign-established entrepreneur deadlines are different.

The public table lists only periods whose deadline has not yet passed: in that
version it starts at November 2026, Q4 2026 and annual 2026. Earlier periods
are no longer shown, so these dates recorded from earlier versions of the
table can no longer be read from it: Q4 2025, 31 January 2026; Q1 2026,
30 April 2026; Q2 2026, 31 July 2026; Q3 2026, 31 October 2026; annual 2025,
31 March 2026. The monthly and quarterly ones match the statutory rule that
tax due on a return is paid within one month after the end of the period, a
term to which the Algemene termijnenwet does not apply (AWR article 19,
paragraphs 1 and 5; law_awr); the annual 2025 date has no source that can
still be read. For any period no longer in the table, obtain the assigned
deadline from the taxpayer's aangiftebrief, Mijn Belastingdienst Zakelijk or
filing record instead of treating the current table as evidence.

## Supported entries

The Belastingdienst explanation of the btw-aangifte for entrepreneurs in the Netherlands (bd_vat_return_explanation; the 2026 edition dated October 2026 and the 2025 edition dated May 2026 were read) is the primary source for the rubric assignments below. The official Stichting en Vereniging Loket corroborates the common rubric structure and ordinary 1a/1b/1e labels. Use that source for form structure only; its sector-specific conditions, such as a sports-canteen rate in 1c, do not establish a ZZP taxpayer's eligibility.

| Rubric | Prepared amount and condition |
| --- | --- |
| 1a | Domestic net sales and output VAT at an already confirmed 21% rate. |
| 1b | Domestic net sales and output VAT at an already confirmed 9% rate. The plugin does not decide an unfamiliar activity's rate. |
| 1d | An evidenced private-use adjustment from the VAT-adjustments calculation guide or confirmed adviser amount; unresolved classification/inputs stay blocked. Fill 1d only in the last return of the year (bd_vat_return_explanation: "Vul deze vraag alleen in de laatste aangifte van het jaar in"); exception: goods kept for private use after the business ends are reported in the return for the period in which they pass to private assets. Manual review item, timing: for goods withdrawn wholly to private use while the business continues, bd_vat_private_only_use says the VAT is declared in rubriek 1 in the period in which the private use starts, not in the last return; when this affects the taxpayer's case, name both pages and both periods and do not choose one. |
| 1e | 'Leveringen/diensten belast met 0% of niet bij u belast': confirmed domestic supplies and services taxed at 0% or not taxed with the supplier, including domestic reverse charge to a Dutch business customer; net amount only. Exports (3a), supplies to or services in other EU member states (3b) and exempt supplies never go here. |
| 2a | Confirmed domestic purchases subject to reverse charge: taxable base and Dutch VAT payable by the recipient. |
| 3b | 'Leveringen naar/diensten in landen binnen de EU': net amount of confirmed intra-Community supplies of goods and services to business customers in other EU member states, the amount that the opgaaf ICP specifies (bd_vat_icp); a single amount, no VAT column. The explanation lists services that may not be included in the return or the opgaaf ICP, among them services that are exempt or taxed at 0% in the customer's country (bd_vat_return_explanation, bd_vat_icp); check that list before including a service. Reconcile it with the separate ICP workflow; never place it in 1e. |
| 4a | Confirmed ordinary services from a non-EU supplier where Dutch reverse charge applies: base and self-assessed VAT. |
| 4b | Confirmed ordinary services from an EU supplier where Dutch reverse charge applies: base and self-assessed VAT. Reverse-charged services from an EU supplier that relate to real estate go in 2a, not 4b (bd_vat_return_explanation). The form also places intra-Community acquisitions of goods in 4b, but EU goods acquisitions require separate review. |
| 5a | Output/self-assessed VAT from rubrics 1–4; the online form calculates this. |
| 5b | Evidenced deductible input VAT, including deductible VAT self-assessed in 2a/4a/4b. Deduction is conditional, never automatic. |

Rubrics 1c, 3a and 3c are outside this table. The explanation describes 1c as only for a sports canteen that chooses the 13% flat rate, 3a as goods exported to countries outside the EU, and 3c as installation or assembly of goods in another EU country and EU distance sales taxed in the destination country and reported via direct foreign VAT registration (not via OSS).

**EUR 10,000 threshold for EU consumer (B2C) distance sales and digital/TBE services (`bd_vat_eu_b2c_goods`, `bd_vat_return_explanation`):** For an entrepreneur established in **only one EU member state** (the Netherlands, with no fixed establishment in another EU member state), if total combined EU B2C distance sales of goods plus qualifying digital/TBE services (excluding VAT) did **not exceed EUR 10,000 in the previous calendar year and do not exceed EUR 10,000 in the current calendar year** — and the entrepreneur has not opted into destination-country VAT — Dutch VAT applies and the sales go in **rubriek 1 (1a/1b)** of the Dutch VAT return (they do **not** go in rubriek 3c and do **not** block return readiness). Once the EUR 10,000 threshold is exceeded (or the entrepreneur opts in, or has a fixed establishment in another EU country), destination-country VAT applies from the crossing supply onward and is reported either via OSS (not in rubriek 3c) or via direct foreign VAT registration (reported in rubriek 3c). For 2027 the OSS note changes what counts toward the threshold. Installation/assembly supplies in another EU country are never covered by the EUR 10,000 threshold and always stay separate. For an applicable 1c, 3a or 3c item, the plugin does not prepare the figure: it stays a named blocker unless the taxpayer or adviser supplies it with provenance.

Keep the calculated payable/refundable result separate from entered fields: 5a minus 5b. The explanation says the return program calculates the amount to pay or reclaim automatically ("Totaal te betalen of terug te vragen"); neither it nor the current public resident walkthrough establishes a universal 5c or 5g identifier for that result. Match the actual form's displayed total label; do not fabricate a numbered total field or reuse a historical form layout.

Detect outgoing cross-border supplies, export, EU customer transactions/ICP, foreign registration, OSS/IOSS, unusual rates, and import goods. Explain the missing review and retain evidence; do not mark the complete return ready until unresolved cross-border classifications or separate obligations are settled (EU B2C sales confirmed at or below the EUR 10,000 threshold with Dutch VAT in rubriek 1 do not block readiness). Do not treat all overseas services as automatically subject to Dutch reverse charge.

## Rounding and handoff

Keep administration and reconciliation totals in cents and aggregate each rubric before rounding. Invoice VAT uses ordinary cent rounding with a consistent method. The explanation of the btw-aangifte (bd_vat_return_explanation) and the common-rubric guide (bd_vat_rubric_structure) require all return amounts, including bases, in whole euros, permit rounding in the taxpayer's favour, and put a minus sign before negative amounts. The separate VAT rounding page (bd_vat_rounding) confirms whole-euro rounding in the taxpayer's favour for VAT amounts.

The sources allow every amount to be rounded to whole euros, also in the taxpayer's favour, but do not prescribe a separate floor/ceiling algorithm for every base or negative adjustment. Show the cents totals and whole-euro entry amounts; ask the taxpayer once which whole-euro rounding they use for bases and negative adjustments (the sources allow rounding in their favour) and record the answer with its provenance; do not block the entry for it or invent a universal floor/ceiling method. Sum actual VAT independently from the administration; never recompute VAT from the rounded entry bases. Preserve minus signs for negative entries.

Preparation ends with an evidence-linked field map and a review of its
blockers. A manual-entry checklist with amounts is available only for a
confirmed workpack whose field map is `review_ready`. The taxpayer controls login,
verification, transmission, payment, and saving the official confirmation.
Payment details must come from the actual return/notice rather than a
remembered bank account.

## Authorization for someone helping with business tax (machtigen)

A ZZP'er or eenmanszaak logs in to Mijn Belastingdienst Zakelijk with DigiD or eHerkenning (the login page lists European login only for an eenmanszaak or zzp'er established abroad) and can authorize a helper through DigiD Machtigen, stating clearly which business-tax matters the authorization covers. An intermediary such as a bookkeeper or adviser logs in with eHerkenning, which for an eenmanszaak needs a DigiD machtiging and for another business needs a ketenmachtiging (bd_zakelijk_login_machtigen). An authorization covers only the matters it names, so a machtiging for income tax alone does not cover the VAT return. When someone other than the taxpayer will review or file, the plugin only reminds the human to check that the right authorization exists; it never arranges an authorization and never asks for, accepts, stores or processes credentials.

## Official sources

- bd_vat_return_walkthrough: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/ik-moet-btw-aangifte-doen-hoe-vul-ik-die-in
- bd_vat_rubric_structure: https://stichtingenvereniging.belastingdienst.nl/aangifte/aangifte-omzetbelasting/invullen-rubrieken/
- bd_vat_return_obligation: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/moet-ik-altijd-btw-aangifte-doen (rolling page — checked 2026-12-20)
- bd_vat_return_deadlines: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums (rolling page — checked 2026-12-20)
- bd_vat_rounding: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/administratie_bijhouden/facturen_maken/btw-bedrag_afronden
- bd_vat_domestic_reverse_charge: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/welke_btw_is_aftrekbaar/verlegde_btw_aftrekken
- bd_vat_eu_acquisitions: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_afnemen_uit_andere_eu_landen/aangifte_doen/aangifte-doen-van-goederen-en-diensten-uit-andere-eu-landen
- bd_vat_non_eu_services: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/zakendoen_buiten_de_eu/aangifte_doen_als_u_zakendoet_buiten_de_eu/aangifte_doen_als_u_diensten_afneemt_van_leveranciers_uit_niet_eu_landen
- bd_vat_icp: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp (rolling page — checked 2026-12-20)
- bd_vat_eu_b2c_goods: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-goederen-eu-particulieren
- bd_zakelijk_login_machtigen: https://www.belastingdienst.nl/wps/wcm/connect/nl/home/content/hulp-inloggen-belastingdienst-zakelijk
- bd_vat_return_explanation: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/brochures_en_publicaties/toelichting_bij_de_digitale_aangifte_omzetbelasting (rolling page — checked 2026-12-20)
- bd_vat_private_only_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/uitsluitend_privegebruik (rolling page — checked 2026-12-20)
- law_awr: https://wetten.overheid.nl/BWBR0002320/2026-10-01
- rijk_2027_changes_list: https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171

## Extended preparation links

For private-use/pro-rata/revision/BUA/margin arithmetic use
`../calculations/vat-adjustments.md` and the relevant separately sourced note in
`../vat-adjustments/`. The guide calculates a bounded line after classification
and inputs are confirmed; this general rubric note does not supply those
formulas. ICP and OSS use separate source notes and workpacks; see
`../../reference/workflow-scopes.yaml` for their current
maturity and readiness ceilings.
