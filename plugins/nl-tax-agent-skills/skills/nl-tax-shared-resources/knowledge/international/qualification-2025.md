# Rule note: qualifying nonresident preparation for 2025

source_ids: bd_intl_c_notes_2025, bd_intl_fisin_2025, bd_intl_income_statement, bd_intl_country_and_treaty
workflow: all
tax_year: 2025
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official sources below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.
This note supports sourced tests, not an eligibility decision: the
Belastingdienst decides qualifying status.

## Contents

- Conditions and proof
- Supported preparation test
- Official sources

## Conditions and proof

The 2025 guidance generally requires residence in an EU country,
Liechtenstein, Norway, Iceland, Switzerland or Bonaire/Sint Eustatius/Saba;
at least 90% of worldwide income taxed in the Netherlands; and the applicable
foreign income statement (inkomensverklaring). A nonresident who meets them is
a kwalificerend buitenlands belastingplichtige. The C explanation confirms
these conditions.
The United Kingdom is not in that list: the C explanation says a UK resident
can no longer qualify, except under transitional law (overgangsrecht) for an
uninterrupted continuation of the work or comparable income, in which case
the residence question may be answered yes. Whether that transitional law
applies is a named review item; do not decide it.
Salary alone is insufficient; Dutch-taxed and worldwide Box 1, Box 2 and
Box 3 measures must be established under Dutch rules.

Collect the income statement's stage and whether one was provided earlier
with uninterrupted continuing eligibility. The current official statement
page says a new statement is then generally unnecessary unless requested;
the 2025 Fisin page words the same exception as having also been a qualifying
nonresident in 2024.
Otherwise the taxpayer obtains the correct-year model, has the residence
country's tax authority certify it, and sends it using current official
instructions. Do not infer continuing eligibility or store its identifying
fields. Missing required proof remains open.

Manual review item (income statement postal address): the official sources
give two addresses for sending the certified statement. The C explanation
and the statement page (bd_intl_income_statement) give
Belastingdienst/Kennis- en Expertisecentrum Buitenland, Postbus 2577,
6401 DB Heerlen; the 2025 Fisin page (bd_intl_fisin_2025) gives
Belastingdienst, Postbus 2891, 6401 DJ Heerlen. Name both and let the human
confirm the address on the statement model or with the Belastingdienst.

## Supported preparation test

The 2025 Fisin calculation has two columns: Dutch-taxed and worldwide
income. Q totals categories A–P; U deducts the applicable R/S/T components
shown in that column. Include business, wages, pensions, other income,
substantial interests and savings/investments, with sourced zero/not
applicable answers. Own-home, income-provision and personal deductions are
not subtracted merely because ordinary taxable income deducts them.

After the exact applicable form/model measures and every component are
confirmed, call them `U_NL` and `U_world`. If both are positive:

`preparation_percentage = min(100, floor(100 × U_NL / U_world))`

The C form explanation caps the positive-income test at 100 and rounds down
to whole percentages. Compare with the inclusive 90% boundary. Record
unrounded ratio, displayed percentage, components and rule provenance.
Special branch (C 2025 explanation, question 39a): if `U_NL` is zero or
negative and `U_world` is zero or positive, the percentage is 0; if `U_NL`
is positive and `U_world` is zero or negative, the percentage is 100. The
source does not cover the remaining combination (`U_NL` zero or negative and
`U_world` negative): leave the test uncomputed and open.

The percentage establishes one condition only (the 90%-eis). Check residence
intervals, partner aggregation/eligibility and the pension/low-income
exception separately. The 2025 Fisin guidance computes the benefits of a
kwalificerend buitenlands belastingplichtige, including the tax part of the
heffingskortingen, time-proportionally when the taxpayer lived in a
qualifying country for only part of the year; record the exact qualifying
interval and do not apply a ratio without it.

A non-qualifying nonresident outside the Belgium, Suriname and Aruba rules
has no fiscal partner and no deductions (aftrekposten); only the tax parts of
the arbeidskorting and the inkomensafhankelijke combinatiekorting can apply.
Belgium, Suriname and Aruba can have benefits outside ordinary qualification;
for those countries do not automatically deny all deductions below the
boundary. Country-specific deduction/credit and partner treatment remains
review work.

Manual review item (non-qualifying nonresident, heffingsvrij vermogen and
credits): the general page "In welk land moet u aangifte doen?"
(bd_intl_country_and_treaty, last changed 26 September 2024) says that for a
nonresident who does not meet all conditions no account is taken of
aftrekposten, heffingskortingen and heffingsvrij vermogen. The 2025 Fisin
page says a buitenlands belastingplichtige has the heffingsvrij vermogen for
Box 3 assets and can have the tax part of the arbeidskorting and the
inkomensafhankelijke combinatiekorting, and the 2025 C explanation deducts
the heffingsvrij vermogen at question 35d without a qualification condition.
The statements above follow the two 2025 sources; name the conflict when it
affects the outcome and do not deny the heffingsvrij vermogen or those two
credits on the general page alone.

## Official sources

- bd_intl_c_notes_2025: https://download.belastingdienst.nl/belastingdienst/docs/toelichting_c_biljet_ib3161t51fd.pdf
- bd_intl_fisin_2025: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/u_woont_buiten_nederland
- bd_intl_income_statement: https://www.belastingdienst.nl/wps/wcm/connect/nl/buitenland/content/inkomensverklaring-aangifte-inkomstenbelasting-buitenlandse-belastingplichtigen
- bd_intl_country_and_treaty: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/wanneer_aangifte_doen/in_welk_land_moet_u_aangifte_doen (rolling page — checked 2026-12-17)
