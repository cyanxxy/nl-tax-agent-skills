# Rule note: Property VAT classification and bounded adjustment support

source_ids: bd_vat_property_delivery, bd_vat_property_delivery_option, bd_vat_property_rent, bd_vat_property_rent_option, bd_vat_property_rent_always_taxable, bd_vat_property_private_use, bd_vat_deduction_policy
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

## Sales and rental classification

Property supplies are normally exempt, with mandatory taxable delivery of a
building before/on/within two years of first use, building land and new-building
completion. Confirm first-use dates and legal new-building/building-land status;
ordinary expenditure value alone proves neither. Business-transfer and limited-
rights cases require their own classification.

For an otherwise exempt sale, an option for taxable delivery is joint and must
be documented before delivery. The purchaser generally needs at least 90%
deductible use, or 70% for the specified sectors in the cited option source.
KOR by either side prevents that option. Use for other than business purposes,
such as private use, does not count toward the percentage; the test can be met
for an independent part of the property. The purchaser must meet the test from
the year of purchase and, within 4 weeks after the end of the purchaser's
bookyear following the bookyear of purchase, tell the seller in a statement
whether it was met, with a copy to the purchaser's own tax office; on an
earlier resale the statement is due within 4 weeks after that delivery. A test
that turns out not to be met affects the VAT both parties deducted
(bd_vat_property_delivery_option). A qualifying use percentage is not
proof of an option. Do not choose it, prepare an election, or assume a building
included in a business transfer can use the ordinary option.

Rental of property is usually exempt (bd_vat_property_rent) and requires its
own exemption/exception classification. A taxable rental option needs a
VAT-business tenant, documented election and
qualifying deductible use: at least 90%, or 70% for employers' organisations,
property agents, travel agencies, occupational-health services, postal
businesses and public radio/television organisations. Residential-use space
cannot use the option; KOR of the landlord or the tenant prevents it. Check
each independent portion and the written tenant declaration, which belongs in
the lease or in the request to the Belastingdienst. The option cannot start
before the date the written lease with the option was signed or the option
request was filed, apart from the earlier start the cited source refers to in
paragraph 5.8.2 of the Besluit onroerende zaken omzetbelasting. The cited
option source says "ten minste 90%" for the test but "meer dan 90% (of 70%)"
for a rented part of a property; when a tenant's use sits exactly on the
boundary, return that wording difference as a manual review item instead of
deciding it. Short-stay letting by a hotel, pension, camping or holiday
business, letting of permanently installed equipment and machinery, letting of
parking space and of berths and storage places for vessels (houseboat moorings
stay exempt), and letting of safe-deposit lockers are always taxable
(bd_vat_property_rent_always_taxable); congress, meeting and exhibition space
has a deviating rule (bd_vat_property_rent_option). These need the relevant
separate treatment, not the option. A fact change may invalidate an earlier
option and cause invoice/deduction corrections.

## Private use and revision

For property delivered to the entrepreneur from 1 January 2011 and outside the
transitional rule (bd_vat_deduction_policy paragraphs 4.3.1 and 4.3.4), do not
deduct VAT for private use simply because the whole property is VAT business
property. Use the evidenced taxable
business-use allocation on acquisition and ongoing costs. A wholly VAT-business-
allocated property's later private-use change can revise acquisition deduction
over its ten-year window. A private allocation initially excluded from VAT
business property does not later create extra acquisition deduction merely
because business use grows. More private use of the business-allocated part in
a later year still requires revision of the deducted VAT
(bd_vat_property_private_use). Historical pre-2011 treatment needs specialist
classification.

After treatment is established, calculate invoice VAT × accepted deductible-use
fraction and full initial entitlement reconciliation; use `revision.md` for
later years/disposal. Keep property VAT, investment-service VAT, rent/output
VAT, and any transfer-tax question separate. Missing election or property
classification blocks that position, not unrelated confirmed calculations.

## Official sources

- bd_vat_property_delivery: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/onroerende_zaken/levering_onroerende_zaak/levering_van_een_onroerende_zaak
- bd_vat_property_delivery_option: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/onroerende_zaken/levering_onroerende_zaak/belaste_levering/voorwaarde_voor_belaste_levering
- bd_vat_property_rent: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/onroerende_zaken/verhuur_onroerende_zaak/verhuur_van_een_onroerende_zaak
- bd_vat_property_rent_option: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/onroerende_zaken/verhuur_onroerende_zaak/belaste_verhuur/voorwaarden_belaste_verhuur/
- bd_vat_property_rent_always_taxable: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/onroerende_zaken/verhuur_onroerende_zaak/verhuur_die_altijd_belast_is_met_btw
- bd_vat_property_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/onroerende-zaken
- bd_vat_deduction_policy: https://zoek.officielebekendmakingen.nl/stcrt-2020-63000.html
