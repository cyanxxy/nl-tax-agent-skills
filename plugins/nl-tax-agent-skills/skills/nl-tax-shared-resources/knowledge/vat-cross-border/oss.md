# Rule note: OSS Union, non-Union and IOSS preparation

source_ids: bd_oss_reporting, bd_oss_start_factsheet, bd_oss_non_union, bd_oss_non_union_reporting, bd_oss_distance_threshold, bd_ioss_scope, eu_oss_scope, eu_oss_registration, eu_oss_declare_pay, eu_ioss_explanatory_notes, eu_ioss_customs_addendum_2026, eu_vat_directive_oss_currency, eu_oss_return_layout_2020_194, bd_vat_eu_countries, stb_2026_327_vida_oss, eu_oss_guide_2027
workflow: all
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

The Belastingdienst and European Commission sources below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.
Keep the schemes and years separate. The 2026 customs addendum below applies
to IOSS transactions from 1 July 2026, not to 2025 supplies.

## Contents

- Changes from 1 January 2027
- Select an established scheme
- Destination and threshold screening
- Period, currency and records
- Corrections and country balances
- IOSS and the 2026 customs change
- Official sources

## Changes from 1 January 2027

Enacted in the Netherlands (stb_2026_327_vida_oss) and described in the
Commission's revised guide (eu_oss_guide_2027); both read 2026-12-22. For 2027
these replace the matching 2025 and 2026 statements below.

- **EUR 10,000 threshold:** only distance sales of goods sent from the member
  state where the supplier is established count, with the qualifying digital
  services. Goods sent from stock in another member state do not count and are
  taxed where transport ends. A supplier using the Union scheme is deemed to
  have chosen destination-country VAT, for at least two calendar years and as
  long as the scheme is used.
- **Union scheme:** from 1 January 2027 to 30 June 2028 it also takes supplies
  of gas through the gas system, electricity, and heat or cold through networks
  (for example EV charging) by a supplier not established in the country where
  they are taxed, as distance sales of goods. Customers can be consumers, or
  entrepreneurs and legal persons whose intra-Community acquisitions are not
  taxed (for example a KOR business under the acquisition threshold).
- **Non-Union scheme:** covers services to any non-business customer that are
  taxed in the EU, not only to EU residents.
- **IOSS and the KOR:** a business that uses the KOR or EU-KOR cannot use IOSS
  at all; it must first leave that exemption. The Union scheme stays open to it.
  Leaving is the taxpayer's own choice.

The guide keeps the quarterly and monthly periods, the end-of-following-month
deadline, nil returns, corrections in a later return within three years, the
ECB period-end rate, payment acceptance for IOSS and ten-year records.

## Select an established scheme

OSS is the eenloketsysteem; the Belastingdienst calls the Union scheme the
Unieregeling, the non-Union scheme the niet-Unieregeling and IOSS the
Invoerregeling, and the return a btw-melding. OSS is optional, but once a scheme is used its covered supplies in all
relevant member states must be reported through it. OSS is additional to
domestic VAT obligations. Union reporting can cover intracommunity distance
sales and eligible B2C services; services in an EU state where the supplier
has a business/fixed establishment go through that state's domestic return.
Ordinary domestic goods sales are not distance sales; deemed-supplier cases
require separate review. Non-Union covers B2C services by a supplier with
neither its business nor a fixed establishment in the EU. IOSS covers
qualifying imported distance-sale consignments of intrinsic value no higher
than EUR 150, excluding excise goods. Goods already held in an EU warehouse
are not IOSS imports. Sources: bd_oss_reporting for the Dutch names,
eu_oss_scope.

A Netherlands-established ZZP cannot choose non-Union merely because its
customer or supplier is outside the EU. Non-Union can be prepared for a
non-EU-established supplier whose registration identifies the Netherlands.
Source: bd_oss_non_union. Non-Union services may include services consumed
in the member state of identification, so also in the Netherlands. Source:
eu_oss_scope.

Confirm the actual member state of identification, registered scheme,
effective date and any intermediary appointment using the taxpayer's
confirmation. Union identification follows establishment rules; non-Union
identification can be chosen subject to eligibility. Non-EU IOSS intermediary
requirements and any applicable exception need confirmed evidence rather
than an assumption. Keep registration identifiers in the human's records.
The plugin does not enroll, deregister, change schemes or retroactively infer
participation. Source: eu_oss_registration.

**When OSS (Unieregeling) registration takes effect (`bd_oss_reporting`,
`bd_oss_start_factsheet`):**
- **Standard start date:** participation normally begins on the **first day of
  the calendar quarter following** the quarter in which the registration
  request is received.
- **First supply / crossing the EUR 10,000 threshold (10th-day rule):** when an
  entrepreneur makes their first covered EU B2C supply — or crosses the
  EUR 10,000 threshold (destination-country VAT applies from the crossing
  supply onward) — participation can take effect immediately from the date of
  that supply if the Belastingdienst receives the OSS registration **no later
  than the 10th day of the month following that supply**.
- **If the 10th-day deadline is missed:** OSS starts only on the first day of
  the next calendar quarter, and any intervening supplies taxed in another EU
  country must be declared via direct VAT registration in the consumption
  country (not retroactively in OSS). Keep this informational registration
  guidance separate from preparing a registered OSS return.

## Destination and threshold screening

The combined annual EUR 10,000 threshold concerns qualifying cross-border
digital/TBE services and intracommunity distance sales, excluding VAT.
Confirm both current and preceding calendar-year amounts and any effective
election for destination taxation. It is not a per-country allowance, and
does not cover every B2C service or IOSS imports. With a fixed
establishment in another EU member state (a shop, workshop or factory; a
warehouse alone is not one) the EUR 10,000 threshold does not apply, and a
business established outside the EU with EU fixed establishments cannot use
it (eu_oss_scope); record such an establishment for specialist review.
Exceeding it changes treatment; a small turnover figure alone proves neither
Dutch VAT nor OSS enrollment. Source: bd_oss_distance_threshold.

Northern Ireland (country code XI) is treated as part of the EU VAT area for
goods only; for services Northern Ireland is not an EU country. Source:
bd_vat_eu_countries. Intra-Community distance sales of goods from the
Netherlands to consumers in Northern Ireland can therefore belong in the Union
scheme with consumption state XI. B2C services to Northern Ireland consumers
are never Union-scheme EU supplies, and United Kingdom code GB is never an OSS
consumption state. The OSS sources registered for this note do not state the
Union-scheme XI reporting treatment or how these sales count toward the EUR
10,000 threshold. Do not drop these sales and do not relabel them as GB. Keep
every XI row under specialist review and record the named human-review
question: "Has an adviser or the Belastingdienst confirmed that these Northern
Ireland goods sales are Union-scheme distance sales reported under code XI,
and how they count toward the EUR 10,000 threshold?"

Record consumption country, supply type, dispatch country/service
establishment where relevant, date and taxable base. A country code alone
does not prove place of supply. Each country/category/rate row needs dated
evidence of the applicable rate and human/adviser confirmation for that
specific product/service and period. The plugin has no destination rate
catalogue and never selects a remembered rate. Keep exemptions and
zero-rated supplies separate; they are excluded from OSS current-supply rows.
Source for return exclusions: eu_oss_declare_pay.

The return content is set by Annex III of Implementing Regulation (EU)
2020/194 (eu_oss_declare_pay refers to it). Part 1 holds the identification
number, tax period and currency. Part 2 is completed per consumption state
with the taxable amount and VAT amount at the standard rate and at the reduced
rate, each rate on its own line. In the Union scheme Part 2 separates services
supplied from the member state of identification (the Netherlands) and from
fixed establishments outside the Union (2a) and goods dispatched from the
member state of identification (2b) from services supplied from fixed
establishments in other member states (2c) and goods dispatched from other
member states (2d); 2c and 2d also
need the other state's VAT identification or tax reference number. 2c/2d rows
stay under specialist review and their identifiers stay with the human. Part 3
gives, per corrected tax period and consumption state, only the total VAT
correction, which can be negative, with no rate or goods/services split. Part
4 is the balance per consumption state, which can be negative; Part 5 is the
total, in which negative balances are not taken into account. Annex III is the
common electronic message between member states, not the Mijn Belastingdienst
Zakelijk screen: the screen labels and layout are a manual review item for the
human at entry. Source: eu_oss_return_layout_2020_194.

## Period, currency and records

Union and non-Union use calendar quarters; IOSS uses calendar months. Active
registration requires a return even without covered supplies. The return and
payment are due by the end of the following month; returns cannot be filed
before the period ends. The deadline does not move when it falls on a weekend
or public holiday (eu_oss_declare_pay). In the Netherlands reporting/payment
is in euros. When conversion is needed, use the ECB reference rate published
for the last day of the tax period (the quarter for Union and non-Union, the
month for IOSS). Preserve currency, dated rate, direction and converted
values; no remembered spot rate. Maintain related OSS/IOSS records for ten
years after the supply year. Source: bd_oss_reporting.

If the ECB published no reference rate on the last day of the tax period, use
the rate of the next day on which the ECB publishes. Never use an earlier
date, a bank rate or a remembered rate. Record which publication date applied.
Source: eu_vat_directive_oss_currency (Directive 2006/112/EC, consolidated
version of 14 April 2025, articles 366(2) for non-Union, 369h(2) for Union and
369u(2) for IOSS).

Non-Union likewise uses quarterly euro reporting, including nil periods, and
the same ECB conversion rule. A filed return is not filed again to correct it;
corrections go into the next declaration, within three years of the date on
which the original return had to be submitted (its due date), not the date on
which it was actually filed. After that window or ended participation, the
human needs the consumption state's correction route. For the Netherlands the
page allows a written correction to the Belastingdienst in Heerlen, until two
years after the end of the three-year window, when that window has passed and
the services are taxed in the Netherlands, or when participation ended within
the window; the plugin does not draft that letter. Source:
bd_oss_non_union_reporting.

Do not deduct input VAT in OSS/IOSS. Keep domestic input VAT or foreign
refund obligations as separate review material. Dutch VAT whole-euro
rounding is not an OSS rule; preserve cents and obtain actual-form precision
confirmation. No bank account or unique payment reference is generated or
stored; the human obtains the genuine payment instructions from their
current declaration. Source for no input-tax deduction: bd_oss_reporting.

## Corrections and country balances

For a filed 2025, 2026 or 2027 return, corrections identify the original tax
period, consumption state and signed VAT adjustment in a later return. A later
credit note corrects the original supply period. Do not put that adjustment in both
current turnover and prior-period corrections. Current-supply totals cannot
be negative; a negative correction section can be. For each consumption
state, balance equals current VAT plus its own prior-period corrections.
A negative state's balance cannot offset another state's positive balance.
Calculate payable as the sum of positive country balances and show negative
balances separately for the relevant state's refund review. Keep original
declared totals, prior corrections already made, target corrected totals
and the remaining delta explicit to avoid reporting the same correction
twice. Source: eu_oss_declare_pay.

## IOSS and the 2026 customs change

For 2025 to 2027 IOSS, the time of supply is the moment the payment is accepted
(the payment confirmation, payment authorisation or customer's payment
commitment, whichever is received first), rather than the later
shipping/import date. Use the relevant payment-acceptance record to allocate
the reporting month. Source: eu_ioss_explanatory_notes, section 4.2.7 (Article
41a of the VAT Implementing Regulation), also 4.2.9; this source's historical
customs-duty discussion does not establish 2026 customs treatment.

Confirm intrinsic consignment value and separately identified transport/
insurance charges. An order/consignment exceeding the scheme's limit,
excise goods or an unresolved marketplace/deemed-supplier role needs separate
review. For 2025 and 2026, IOSS cannot simultaneously be used for a supply
exempt under KOR or EU-KOR; do not terminate an exemption for the user.
Source: bd_ioss_scope.

The Commission's customs addendum (revised version 6 October 2026) sets a
temporary EUR 3 fixed customs duty per item supplied as a distance sale of
imported goods in a consignment not exceeding EUR 150, from 1 July 2026 until
30 June 2028. It is due when the customs declaration for release for free
circulation is accepted. It is not part of the IOSS sale's VAT base, but if
charged to the customer at the moment of sale it becomes consideration and is
included. The addendum also describes a EUR 2 Union handling fee that is
"expected to apply" to distance sales from 1 November 2026; where it is
charged to the consumer at the moment of sale it forms part of the taxable
amount in the IOSS return. The cited sources do not confirm the fee's actual
start date, so whether it applied to a given sale is a manual review
item. Obtain the sale/payment date, whether the duty or fee was charged at
sale, and a confirmed taxable-base breakdown; never assume either was passed
on. The plugin does not calculate customs liabilities or fees. Import VAT
under non-IOSS routes has a different base and is not an IOSS return amount.
Source: eu_ioss_customs_addendum_2026, only for sales from 1 July 2026.

## Official sources

- bd_oss_reporting: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-melden-eenloketsysteem
- bd_oss_start_factsheet: https://samenwerken.pleio.nl/file/download/2629198b-369c-467a-8e02-59440e042131/220708_factsheet_start_deelname_uniereregeling_eu_btw_eenloketsys_yju3vl4.pdf
- bd_oss_non_union: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/internationaal/btw_voor_buitenlandse_ondernemers/e_commerce_en_diensten/ik_lever_diensten_-_de_niet-unieregeling/
- bd_oss_non_union_reporting: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/internationaal/btw_voor_buitenlandse_ondernemers/e_commerce_en_diensten/ik_lever_diensten_-_de_niet-unieregeling/niet-unieregeling_btw_melden_en_betalen/
- bd_oss_distance_threshold: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-diensten-particulieren
- bd_ioss_scope: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-goederen-importeren-leveren
- eu_oss_scope: https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en
- eu_oss_registration: https://vat-one-stop-shop.ec.europa.eu/one-stop-shop/register-oss_en
- eu_oss_declare_pay: https://vat-one-stop-shop.ec.europa.eu/one-stop-shop/declare-and-pay-oss_en
- eu_ioss_explanatory_notes: https://vat-one-stop-shop.ec.europa.eu/document/download/3372e2f2-d5ec-46ea-a2ac-97bc4f5ec634_en?filename=vatecommerceexplanatory_notes_28102020_en.pdf
- eu_ioss_customs_addendum_2026: https://vat-one-stop-shop.ec.europa.eu/document/download/3086db0e-7b4a-4202-9f38-d32bd774f5a8_en?filename=20260821_VAT+guidelines-3+EUR+Customs+duty_revised.pdf
- eu_vat_directive_oss_currency: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02006L0112-20250414
- eu_oss_return_layout_2020_194: https://eur-lex.europa.eu/eli/reg_impl/2020/194/oj
- stb_2026_327_vida_oss: https://zoek.officielebekendmakingen.nl/stb-2026-327.html
- eu_oss_guide_2027: https://vat-one-stop-shop.ec.europa.eu/document/download/55f4ec9d-83e6-4942-9e8d-11d44c243087_en?filename=OSS+Guidelines_revised_1Jan2027_0.pdf
- bd_vat_eu_countries: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/eu-landen_en_-gebieden/eu-landen_en_-gebieden
