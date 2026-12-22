# Rule note: ICP preparation, period and reconciliation

source_ids: bd_vat_icp, bd_icp_periods, bd_icp_annual_permit, bd_icp_explanation_2025, bd_icp_explanation_2026, bd_icp_vat_id_checks, bd_icp_goods_not_accepted, bd_icp_explanation_overview
workflow: all
tax_year: 2025, 2026
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official pages and year-specific explanations below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.
Use only the explanation for the declaration's year. The 2025 document
currently linked by the Belastingdienst was revised in June 2026; an older
search result is not its replacement. No 2027 edition is published yet
(bd_icp_explanation_overview, read 2026-12-22), so a 2027 draft uses the 2026
one and says so.

## Contents

- Scope and period
- Customer verification and data minimization
- Current supplies, credit notes and correction errors
- Official sources

## Scope and period

The opgaaf ICP (opgaaf intracommunautaire prestaties) specifies
intracommunautaire goods and services supplied to business customers
reporting VAT in another EU country. It is additional to the Dutch VAT return
(btw-aangifte). Transfers of own goods to another EU country and call-off
stock transfers (voorraad op afroep) must also be reported in the ICP; they
need their own classification and records.
Ordinary consumer sales are not automatically ICP. Services exempt or
zero-rated in the customer's country are excluded. No supplies in a period
normally means no ICP declaration, unlike an active OSS scheme's nil-return
obligation. An outstanding correction or official filing notice still needs
human follow-up. Source: bd_vat_icp, which
`../vat/kor-and-special-cases.md` also cites.

Period timing for the taxpayer's own supplies: intracommunautaire goods
supplies go in the period of the invoice date; intracommunautaire services go
in the period in which the service was supplied; a call-off stock transfer
goes in the period in which the transport of the goods began. Source:
bd_vat_icp. The acquisition-side timing page (bd_vat_eu_supply_timing, about
goods and services bought from other EU countries) is not authority for ICP
supplies; route other unresolved timing questions to specialist review.

The year-specific explanations also exclude these services from the ICP:
services supplied under OSS (the eenloketsysteem); services connected with
immovable property, such as letting and maintenance; passenger transport;
services giving admission to cultural, artistic, sporting, scientific,
entertainment or educational events; restaurant and catering services; and
the short-term hire of a means of transport for a continuous period of at
most 30 days, or at most 90 days for a ship. Keep such services out of ICP
rows and out of the ICP side of the btw-aangifte rubric 3b reconciliation.
Sources: bd_icp_explanation_2025 and bd_icp_explanation_2026, selected by year.

A supply of a new or nearly new means of transport (nieuw vervoermiddel)
from the Netherlands to a private person or a non-taxable legal person in
another EU country is an intracommunautaire levering, but it cannot be
entered in the ICP because the customer has no VAT ID. The human sends a copy
of the sales invoice with a covering letter to the Belastingdienst/Central
Liaison Office instead. The ICP explanations do not name the btw-aangifte
rubric for this supply, so its btw-aangifte rubric is a named
specialist-review item (new means of transport rubric review); do not place
it in a btw-aangifte rubric from this note. If the btw-aangifte rubric 3b
total compared with the ICP includes such a supply, record the difference it
causes against the ICP rubric 3 total under that specialist-review item, not
as an explained or closed difference. Sources: bd_icp_explanation_2025 and bd_icp_explanation_2026, selected by
year.

Goods can be reported monthly; quarterly reporting requires goods not to
exceed EUR 50,000 in that quarter and each of the preceding four quarters.
Annual reporting requires a permit. Services can be reported monthly or
quarterly, or annually with a permit; the EUR 50,000 quarter threshold does
not apply to services (bd_icp_explanation_2025, bd_icp_explanation_2026).
Goods and services may have separate frequencies; a combined declaration
follows goods rules. If the goods
threshold is crossed in the first, second or third month, the transition
respectively uses three monthly declarations, a first-two-month declaration
plus the final month, or a full-quarter declaration followed by monthly
reporting. Do not relabel the two-month period as one month. After four
consecutive quarters below the threshold, quarterly reporting can resume in
the fifth quarter if it also remains below the threshold. Source:
bd_icp_periods. This workflow prepares only monthly, quarterly and annual
declarations: a two-month (tweemaandelijkse) transition period is the named
blocker "ICP two-month transition period", routed to specialist review rather
than given a new period identity.

The annual permit (vergunning) is requested in writing from the tax office.
Its conditions are: the taxpayer files the btw-aangifte once a year; annual
turnover is not above EUR 200,000 excluding VAT; total annual
intracommunautaire supplies of goods and services are not above EUR 15,000
excluding VAT; there is no indication or risk of involvement in VAT fraud; and
no new cars or other new means of transport are supplied to other EU
countries. A request made and received before 1 May allows annual reporting
for the rest of that calendar year; a later request applies from the next
calendar year. The plugin never grants or infers a permit: annual ICP needs
the taxpayer's permit evidence, and a taxpayer who no longer meets a
condition needs human follow-up. Source: bd_icp_annual_permit.

Manual review item (official sources differ on annual filing): the 2025
explanation says only natural persons and partnerships of natural persons
(samenwerkingsverbanden van natuurlijke personen) can, on request, file the
opgaaf ICP per year. The 2026 explanation and the permit page
(bd_icp_annual_permit) do not state that condition. An eenmanszaak is a
natural person, so the 2025 condition does not affect it. For any other
legal form with an annual 2025 declaration, record the named review question
"Does the annual ICP permit cover this legal form for 2025?" instead of
choosing one source.
Sources: bd_icp_explanation_2025, bd_icp_explanation_2026,
bd_icp_annual_permit.

For a Netherlands-established entrepreneur the year-specific explanations
require the opgaaf to be received within one month after the period ends:
the last day of the following month, including 31 January following a
December, fourth-quarter or annual ICP period. For an entrepreneur not
established in the Netherlands they give two months instead.
Confirm establishment and exact assignment; ordinary annual VAT deadlines
do not establish annual ICP deadlines. The explanations add that an opgaaf
that is late or incorrect can lead to a fine and to losing the 0% rate; the
plugin states that consequence without computing a penalty. Sources:
bd_icp_explanation_2025, bd_icp_explanation_2026, selected by year.

## Customer verification and data minimization

A real declaration needs the actual customer's VAT ID, not an alias. The
taxpayer or authorized human checks the actual ID in the European Commission's
VAT verification service, confirms the customer's business details as
available, and preserves the result in their own administration. Invalid IDs
or conflicting details require follow-up; service unavailability is not a
successful check. The Belastingdienst notes that Germany's name/address
check is unavailable, while a valid ID there can establish business status.
Source: bd_icp_vat_id_checks.

The plugin retains a stable customer alias, country and the human's dated
verification result with provenance. It does not store actual VAT IDs,
personal names/addresses or verification request identifiers. An alias-only
workpack is never a self-contained filing dataset. Missing actual-ID
verification blocks the affected row; even when verified, the human retrieves
and enters the genuine ID from their administration separately. The plugin
must state that limitation beside its draft banner and map.

## Current supplies, credit notes and correction errors

The year-specific explanations separate ordinary ICP goods/services in ICP
rubric 3a from simplified triangular supplies in ICP rubric 3b. Only ABC
supplies under the simplified arrangement (vereenvoudigde regeling, with the
taxpayer as intermediary B) go to ICP rubric 3b, and their corrections to ICP
rubric 2b; ABC supplies under the general rules are ordinary goods supplies
in ICP rubric 3a. Per customer (afnemer) the explanations ask for the
customer's VAT ID and the total amount of the supplies of goods or services
in the period, so one customer's invoices and credit notes are summed into
its period total. A correction line gives the period being corrected, the VAT
ID and the correction amount with a plus or minus sign, so one line per
original period and customer. The explanations describe the rubrics but do
not show the portal screen: whether one customer's goods total and services
total are entered on one line or on separate lines, the column labels and
the amount precision are a manual review item for the human at entry. Keep
the goods and services amounts separate in the workpack. Do not confuse
these ICP form rubrics with the btw-aangifte rubrics: btw-aangifte rubric 3a
covers supplies to countries outside the EU, and btw-aangifte rubric 3b covers
supplies to and services in other EU countries. Goods use invoice timing;
services use the supply period rather than invoice timing. Northern Ireland's
XI treatment covers goods, not services. The ICP rubric 3 total (ICP 3a plus
ICP 3b) over all ICP declarations for the same dates must equal btw-aangifte
rubric 3b for that coverage, even when filing frequencies differ; own-goods
transfers appear in both. Sources: bd_icp_explanation_2025 and
bd_icp_explanation_2026, selected by year.

An error in an earlier declaration uses ICP correction rubric 2a (ordinary
goods/services) or ICP rubric 2b (simplified triangulation), in the next
opgaaf ICP. The cited ICP sources state no correction window; follow their
instruction to correct in the next opgaaf ICP, and do not borrow the OSS
three-year window or consumption-state route. Record original period,
customer alias, original declared amount, corrected amount and signed
difference. An incorrect customer ID needs reversal under the old identity
and a matching positive row under the correct identity; actual IDs remain
with the human. Credit notes for cancellations or price reductions belong
in current ICP rubric 3, not automatically in the error-correction section.
Sources: bd_vat_icp for correcting in the next opgaaf ICP, and
bd_icp_explanation_2025 and bd_icp_explanation_2026, selected by year.

Returned goods the customer did not accept, when the supply was already in a
filed opgaaf ICP and btw-aangifte: with a credit invoice, the negative amount
goes in ICP rubric 3a of the opgaaf for the period in which the credit
invoice was issued and in btw-aangifte rubric 3b of the return for that same
period, so a current ICP rubric 3 row can be negative. Without a credit
invoice, the negative amount goes in ICP rubric 2a of a new opgaaf, and the
page says the btw-aangifte is then corrected by letter to the
Belastingdienst/Central Liaison Office; keep that case as the named
manual review item "returned goods without credit invoice". If the supply
was not yet declared, nothing is reported. Source: bd_icp_goods_not_accepted.

The workpack records raw cents, any human-confirmed form rounding, and each
explained difference. These sources do not establish a universal favorable
rounding algorithm for ICP; do not import Dutch VAT or OSS rounding rules.
Simplified triangulation, own-goods transfers, call-off stock, fiscal units,
nonstandard two-month transitions and foreign-established declarations stay
under specialist review until their specific classification and form coverage
are supplied. Preserve their figures without silently treating them as
ordinary ZZP services or declaring the complete period ready.

In Mijn Belastingdienst Zakelijk at most 100 lines can be entered per rubric;
more lines require administration software or a tax service provider. More
than 100 lines in any rubric is the named blocker "ICP rubric line limit"; the
plugin does not prepare that other submission route. Sources: bd_vat_icp, and
bd_icp_explanation_2025 and bd_icp_explanation_2026, selected by year.

Rubric 1 (Fiscale eenheid) is not an amount, and the two explanations describe
it differently. The 2026 explanation gives a first question, whether the
business is part of a fiscale eenheid for VAT, answered Ja or Nee, with
follow-up questions only after Ja. The 2025 explanation says to complete
rubric 1 only when filing for a business in a fiscale eenheid that does not
file its own btw-aangifte, by stating that business's own VAT ID. Both
documents carry the June 2026 revision date and neither shows which wording
the portal screen uses for a 2025 period, so the screen wording is a manual
review item. For an eenmanszaak outside a fiscal unit the checklist step is
"no fiscale eenheid": answer Nee where the question is shown, otherwise
leave rubric 1 empty. A fiscal unit itself stays under specialist review.
ICP rubric 4 (call-off stock transfers) and ICP rubric 5 (their corrections:
5a returned goods, 5b changed customer, 5c a report for an earlier period)
stay outside this workflow as the named blocker "ICP call-off stock rubric
4/5", routed to specialist review. Sources: bd_icp_explanation_2025 and
bd_icp_explanation_2026, selected by year.

## Official sources

- bd_vat_icp: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp (rolling page — checked 2026-12-17)
- bd_icp_periods: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/tijdvak_opgaaf_icp/
- bd_icp_annual_permit: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/tijdvak_opgaaf_icp/toestemming_aanvragen_voor_jaaropgaaf_icp
- bd_icp_explanation_overview: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/brochures_en_publicaties/toelichting_digitale_opgaaf_intracommunautaire_prestaties (rolling page — checked 2026-12-22)
- bd_icp_explanation_2025: https://download.belastingdienst.nl/belastingdienst/docs/toelichting-digitale-opgaaf-intracomm-pres-ob1291t53fd.pdf
- bd_icp_explanation_2026: https://download.belastingdienst.nl/belastingdienst/docs/toelichting-digitale-opgaaf-intracomm-pres-ob1291t62fd.pdf
- bd_icp_vat_id_checks: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-id-controleren
- bd_icp_goods_not_accepted: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/export_van_specifieke_goederen_en_in_bijzondere_situaties/eigen_goederen_over_de_grens/klant_accepteert_de_goederen_niet/uw_klant_accepteert_de_goederen_niet
