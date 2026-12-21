# Rule note: KOR and VAT review boundaries

source_ids: bd_vat_kor, bd_vat_kor_effects, bd_vat_kor_conditions, bd_vat_kor_withdrawal, bd_vat_kor_revision, bd_vat_incidental_return, bd_vat_return_obligation, bd_vat_icp, bd_vat_private_use, bd_vat_logies_2026, law_wet_ob_1968, law_wet_ob_1968_2024
workflow: all
tax_year: 2025, 2026
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.

## KOR screening

The Dutch KOR (kleineondernemersregeling) is a VAT exemption available subject to conditions. The business must be established in the Netherlands, the goods or services it supplies must be taxed with VAT, and its turnover in the Netherlands (jaaromzet in Nederland) must be no more than EUR 20,000 both in the calendar year concerned and in the preceding calendar year (bd_vat_kor_conditions: the maximum applies to the calendar year of registration and to the calendar year before it). Turnover for this test is defined by Wet OB article 25 (law_wet_ob_1968) and the KOR conditions page, not by total business revenue: it counts supplies taxed with Dutch VAT (including the 0% rate, and domestic supplies the taxpayer makes that are reverse-charged to another Dutch entrepreneur; domestic purchases reverse-charged to the taxpayer as customer do not count) and certain exempt turnover named on that page, and it leaves out, among other items, private-use VAT, sales of capital goods (investeringsgoederen) used in the business, supplies taxed in another country and intra-Community acquisitions. Apply that definition from the source page rather than a paraphrase, and keep an unclear item as a human-review question. Turnover of all subnumbers of the same entrepreneur is added together.

Turnover below that ceiling does not mean the taxpayer automatically participates. Request the actual participation confirmation and effective dates, and ask for the prior calendar year's turnover in the Netherlands as well as the current year's. Never apply KOR retroactively from turnover alone or make an election for the user.

During participation the entrepreneur normally charges no VAT, makes no regular returns, and deducts no input VAT. Incidental returns (*incidentele btw-aangifte*) can nevertheless be required, often when buying or selling goods or services within the EU (`bd_vat_kor`), including foreign services or software where Dutch reverse charge applies (confirm first that the service and supplier actually trigger Dutch reverse charge). To file an incidental VAT return, the entrepreneur must **request it in writing from their own belastingkantoor after the calendar quarter in which the supply or service took place has ended** (`bd_vat_incidental_return`) — do not tell the taxpayer to request it before the quarter ends, and note that input VAT remains non-deductible under KOR. A return already issued must still be filed (`bd_vat_return_obligation`). Multiple activities/subnumbers of the same entrepreneur do not provide separate KOR turnover allowances.

Exceeding EUR 20,000 ends the exemption immediately: the entrepreneur must deregister at that moment, and the supply that causes the excess is itself already taxed with VAT (bd_vat_kor_withdrawal). After a threshold breach the entrepreneur is excluded from the KOR for the rest of that calendar year and for the following calendar year (Wet OB article 25a, paragraph 9; law_wet_ob_1968). Voluntary withdrawal (afmelden) is possible while turnover stays within the ceiling. The official descriptions of its effective date differ. The withdrawal page (bd_vat_kor_withdrawal) says it takes effect only from the first day of a filing period (aangiftetijdvak) and must be notified at least four weeks before the chosen date; the KOR effects page (bd_vat_kor_effects) says the withdrawal takes effect on the first day of the next quarter, without naming a notice period; Wet OB article 25a, paragraph 7 (law_wet_ob_1968), words the effective date as the first day of the next calendar quarter that starts at least four weeks after the notice is received. When those descriptions could give different dates, for example for a monthly filer, keep the effective date as a manual review item naming these three sources and use the final end date in the Belastingdienst confirmation letter, which the withdrawal page says follows within eight weeks after the deregistration is processed. After a voluntary withdrawal, re-entry is barred for the rest of that calendar year and the following calendar year. Current Wet OB article 25a (law_wet_ob_1968), in force in this wording from 1 January 2025, contains no minimum participation period, and the effects page says the participant may deregister at any moment, so the former three-year minimum (Wet OB article 25, paragraph 7, in the version in force until 31 December 2024; law_wet_ob_1968_2024) no longer applies; do not apply it. Joining or leaving the KOR may trigger revision of previous deductions (bd_vat_kor_revision); for a revision during participation the entrepreneur requests a VAT return in writing from the tax office, and that page names a EUR 500 per-financial-year floor below which a KOR-caused revision for investment goods taken into use in earlier years does not take place. These transitions require specialist review; do not produce a complete ordinary-return map from incomplete participation facts.

EU-KOR exists from 1 January 2025 and is a separate scheme. Do not confuse Dutch KOR, EU-KOR, a sector exemption, the 0% rate, and reverse charge.

## Special cases and separate filings

EU business customer supplies may require opgaaf ICP in addition to VAT returns. The ICP totals reconcile to the relevant VAT 3b amount for the same period; goods and services can have different reporting periods. The VAT return does not fulfil ICP. Detect export, installation/distance supplies, EU consumer services, foreign establishment, OSS/IOSS, and special place-of-supply cases before routing.

Private use, gifts/staff benefits, investments and deduction revisions, vehicles, real estate, margin schemes, and cessation can require adjustments or separate rules. Use `../calculations/vat-adjustments.md` with the relevant sourced note and complete inputs; otherwise obtain confirmed adviser figures and keep the affected classification open. Property elections and disputed facts are never chosen for the taxpayer. An unresolved adjustment prevents a ready label for the affected period, particularly the last return of the calendar year.

Confirm the actual activity's rate for each relevant year. For example, ordinary short-stay accommodation changed to 21% on 1 January 2026, including special advance-payment treatment; a prior-year lower-rate categorization must not be carried forward without review. Unfamiliar rate categories or combined supplies require review.

## Official sources

- bd_vat_kor: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/kleineondernemersregeling
- bd_vat_kor_effects: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling
- bd_vat_kor_conditions: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kor-voorwaarden
- bd_vat_kor_withdrawal: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/afmelden-kor
- bd_vat_kor_revision: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling/moet-ik-mijn-btw-aftrek-herzien-vanwege-de-kleineondernemersregeling (rolling page — checked 2026-12-20)
- bd_vat_incidental_return: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/incidentele-btw-aangifte
- bd_vat_return_obligation: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/moet-ik-altijd-btw-aangifte-doen (rolling page — checked 2026-12-20)
- bd_vat_icp: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp (rolling page — checked 2026-12-20)
- bd_vat_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/ (rolling page — checked 2026-12-20)
- bd_vat_logies_2026: https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies
- law_wet_ob_1968: https://wetten.overheid.nl/BWBR0002629/2026-01-01
- law_wet_ob_1968_2024: https://wetten.overheid.nl/BWBR0002629/2024-01-01
