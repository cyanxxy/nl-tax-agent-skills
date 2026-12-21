# Rule note: Weekenduitgaven voor gehandicapten (aftrek tijdelijk verblijf thuis van ernstig gehandicapten)

source_ids: bd_fisin_2025_tijdelijk_verblijf_thuis, bd_fisin_2026_tijdelijk_verblijf_thuis, bd_fisin_2027_tijdelijk_verblijf_thuis, bd_tariefsaanpassing_aftrekposten
workflow: all
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official pages below were read on 11 December 2026 and compared with this
note again by the agent on 17 December 2026. No human or tax-professional
review has taken place. The note supports a rule answer or a manual-review
item in a workpack, never a computed amount. Say which tax year every amount belongs to.

## Contents

- Name
- Rule
- Fixed amounts per year
- For whom
- Conditions
- Calculation
- Tariefsaanpassing
- Developer instruction
- Common failure
- Official sources

## Name

Taxpayers and the tariefsaanpassing page call this deduction "weekenduitgaven
voor gehandicapten". The Fiscale informatie handbook calls it "aftrek voor
tijdelijk verblijf thuis van ernstig gehandicapten". It is one deduction, part
of the persoonsgebonden aftrek, and separate from the aftrek specifieke
zorgkosten.

## Rule

A taxpayer who cares, at the weekend or during holidays, for a severely
disabled person aged 21 or older who usually lives in an institution (often a
Wlz institution) may deduct fixed amounts for collecting and returning that
person by car and for the care at home.

A person counts as severely disabled when entitled to admission to an
intramural institution regulated under the Wlz, such as a nursing home.

## Fixed amounts per year

| Tax year | Per day of stay | Per kilometre by car |
|---|---:|---:|
| 2025 | EUR 13 | EUR 0.23 |
| 2026 | EUR 13 | EUR 0.25 |
| 2027 | EUR 14 | EUR 0.25 |

- The days on which the person is collected or returned also count as days of
  stay.
- The kilometres are always the distance from the taxpayer's home to the care
  institution and back, even when the actual journey differs, for example
  during a holiday.
- The amounts apply per disabled person; a taxpayer who cares for several
  persons deducts them for each.
- The official text covers transport by car driven by the taxpayer only. It
  states nothing for public transport or taxi costs.
- No threshold, no maximum number of days and no annual cap is stated.

## For whom

- The taxpayer's severely disabled children.
- The taxpayer's severely disabled brothers or sisters.
- A severely disabled person for whom the taxpayer is the mentor or curator,
  when the taxpayer looks after that person's personal interests (care,
  nursing, treatment or guidance).

The 2026 and 2027 handbook chapters list all three. The 2025 chapter lists only
children and brothers or sisters in its bullet list, while its next paragraph
sets out the same mentor and curator condition. For tax year 2025, treat a
mentor or curator claim as a manual-review item.

## Conditions

- The disabled person is 21 or older. In the year of the 21st birthday, only
  costs from that birthday count.
- The person usually stays in an institution, and the taxpayer cares for the
  person at weekends and during holidays, at home or at a holiday address.
- The costs are not reimbursed, for example by a health insurer. Costs that
  will still be reimbursed are not deductible either.
- A taxpayer who lives outside the Netherlands qualifies only as a
  kwalificerend buitenlands belastingplichtige, or when living in Suriname or
  on Aruba. The handbook adds one case: a resident of Belgium with Dutch
  income who does not meet the 90% requirement gets the deduction limited by
  the pro-rataregeling. Keep that case as a manual-review item.

## Calculation

`days of stay x day amount + kilometres x kilometre amount - reimbursements
received`. The online return calculates the deductible amount from the entered
days and kilometres. Fiscal partners add their amounts together and may divide
the total between them in any split that totals 100%.

## Tariefsaanpassing

The Belastingdienst page on the tariefsaanpassing lists "weekenduitgaven voor
gehandicapten" among the persoonsgebonden aftrek items that the
tariefsaanpassing covers. When the taxpayer's income from work and home
(inkomen uit werk en woning) before these deductions is above the threshold
the page gives (2026: EUR 78,426; 2027: EUR 80,819), the relief is therefore
limited. The page gives no 2025 figures; read the 2025 threshold and rate from
the 2025 rates note. The handbook chapter itself does not
mention it.

## Developer instruction

- In an annual-return deductions section, ask once whether the taxpayer cared
  at home, at weekends or in holidays, for a disabled child, brother, sister or
  ward aged 21 or older who lives in an institution.
- If yes, collect: the relationship, the date of the 21st birthday if it fell
  in the year, the number of days of stay including collection and return
  days, the home-to-institution distance and number of return trips by car,
  and any reimbursement received.
- Record the result as a manual-review item with those facts. Do not add a
  field-map row for it: the deduction stays a manual-review item.

## Common failure

Do not treat these costs as specifieke zorgkosten: there is no drempel here and
the zorgkosten uplift does not apply. Do not use actual travel distance or
actual costs. Do not use one year's amounts for another year.

## Official sources

- `bd_fisin_2025_tijdelijk_verblijf_thuis` — Fiscale informatie 2025, hoofdstuk 20 -- Aftrek voor tijdelijk verblijf thuis van ernstig gehandicapten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/aftrek_voor_tijdelijk_verblijf_thuis
- `bd_fisin_2026_tijdelijk_verblijf_thuis` — Fiscale informatie 2026, hoofdstuk 20 -- Aftrek voor tijdelijk verblijf thuis van ernstig gehandicapten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/aftrek_voor_tijdelijk_verblijf_thuis
- `bd_fisin_2027_tijdelijk_verblijf_thuis` — Fiscale informatie 2027, hoofdstuk 20 -- Aftrek voor tijdelijk verblijf thuis van ernstig gehandicapten: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2027/aftrek_voor_tijdelijk_verblijf_thuis
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-17)
