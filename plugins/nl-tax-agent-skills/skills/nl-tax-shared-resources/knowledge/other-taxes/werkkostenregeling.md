# Rule note: Werkkostenregeling (WKR), 2025 to 2027

source_ids: bd_wkr_overview, bd_fisin_2025_loon, bd_fisin_2026_loon, bd_fisin_2025_reisaftrek, bd_fisin_2026_reisaftrek, bd_loonheffingen_tarieven_2026, bd_loonheffingen_tarieven_2027, bd_nieuwsbrief_lh_2027_2, rijk_2027_changes_list
workflow: knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-20"
review_status: reviewed
review_basis: agent_verified

The official pages below were read and compared with this note by the agent
on 11 and 17 December 2026. No human or tax-professional review has taken
place.

## Contents

- Scope of this note
- Rule
- Vrije ruimte
- Gerichte vrijstellingen
- Expat ruling (expatregeling, formerly 30%-regeling) in 2027
- Normbedragen and nihilwaarderingen
- Link with the income-tax return
- Developer instruction
- Common failure
- Official sources

## Scope of this note

This note answers rule questions only. The werkkostenregeling is part of the
loonheffingen and is applied by the employer in the payroll. The plugin has no
payroll workflow: it prepares no aangifte loonheffingen, no workpack, no field
map and no checklist for it. The income-tax handbook gives an employee a
werkkostenregeling deduction in the income-tax return only when no Dutch
loonheffing is withheld on the wage; see "Link with the income-tax return".
For the payroll rules only the overview page was read; the Handboek
Loonheffingen was not. The 2027 figures come from the official payroll
tables of 10 December 2026, read on 19 December 2026. The tables say a few
figures are only fixed at the end of 2026.

## Rule

An employer may give employees reimbursements, benefits in kind and provisions
free of tax up to the vrije ruimte, a percentage of the employer's total
fiscal wage bill. Above the vrije ruimte the employer pays 80% eindheffing on
the excess. Some items do not use the vrije ruimte at all: gerichte
vrijstellingen and nihilwaarderingen.

## Vrije ruimte

| Year | Over the fiscal wage bill up to and including EUR 400,000 | Over the part above EUR 400,000 |
|---|---:|---:|
| 2027 | 2.16% | 1.18% |
| 2026 | 2.00% | 1.18% |
| 2025 | 2.00% | 1.18% |

- The vrije ruimte applies per year; unused room cannot be carried to the next
  year.
- A group of companies may calculate it at group level (concernregeling).
- The overview page does not say in which return period the 80% eindheffing is
  declared, and it does not describe the gebruikelijkheidstoets. Both are in
  the Handboek Loonheffingen, which was not read. Do not state them from this
  note.

## Gerichte vrijstellingen

The overview page lists these as targeted exemptions that do not use the
vrije ruimte: transport and travel costs; temporary stay for work and meals;
courses, conferences, professional literature, professional registers and
outplacement; study and training; relocation for work; extraterritorial costs;
necessary tools, computers and mobile communication devices; discount on
products of the employer's own business (branche-eigen producten: targeted
exemption **until 2026** — up to 20% of the market value, at most EUR 500 per
employee per year; **abolished as a targeted exemption from 1 January 2027**,
after which staff discounts are tax-free only if designated within the
employer's vrije ruimte, subject to 80% eindheffing above that budget;
`bd_nieuwsbrief_lh_2027_2`, `rijk_2027_changes_list`); mandatory
occupational-health provisions; aids with at least 90% business use; the
verklaring omtrent gedrag; and extra costs of working from home
(thuiswerkvergoeding).

Amounts stated in the official sources (targeted employer exemptions, not
employee income-tax deductions):

- Travel allowance: EUR 0.23 per kilometre in 2025. The overview page says the
  tax-free amount was raised to EUR 0.25 per kilometre in May 2026 and that the
  EUR 0.02 increase may be paid retroactively. It gives no separate figure for
  January to April 2026.
- Working from home (thuiswerkvergoeding): **EUR 2.45 per day in 2026**
  (`bd_loonheffingen_tarieven_2026`, p. 13) and **EUR 2.50 per day in 2027**
  (`bd_loonheffingen_tarieven_2027`, p. 13).
- For 2027: EUR 0.25 per kilometre, EUR 2.50 per day working from home, and
  EUR 7,750 for moving house for work.

## Expat ruling (expatregeling, formerly 30%-regeling) in 2027

An employer may pay up to 27% of the wage untaxed to an employee recruited from
abroad with specific expertise, or 30% for someone under the transitional
rules. Salary norms for 2027: EUR 53,887, or EUR 40,961 for someone under 30
(transitional: EUR 49,262 and EUR 37,446). The wage that counts is capped at
EUR 273,000. The choice for partial foreign tax liability in box 2 and box 3
ends with tax year 2026; see `../years/2026/annual/preparation.md`.

## Normbedragen and nihilwaarderingen

- Fixed values (these are not targeted exemptions): a meal in the staff
  canteen EUR 4.05 in 2026 (EUR 3.95 in 2025); housing at the workplace
  EUR 7.00 a day in 2026 (EUR 6.80 in 2025). In 2027 a meal is EUR 4.15 and
  housing EUR 7.15 a day. The page also lists childcare
  (kinderopvang) under the normbedragen, without an amount.
- Valued at nil, so they do not use the vrije ruimte: provisions at the
  workplace such as a desk or copier; refreshments at the workplace that are
  not a meal; work clothing made available; the interest benefit of a staff
  loan for a bicycle, electric bicycle or electric scooter; housing and
  lodging at the workplace for the work, when the employee does not live at
  the workplace but reasonably has to use the facility; and provisions in the
  workspace in the employee's home.

## Link with the income-tax return

Read in the income-tax handbook (Fiscale informatie) for 2025 and 2026:

- Reisaftrek openbaar vervoer: a travel allowance from the employer is
  subtracted from the fixed reisaftrek amount. When the employer provides the
  transport or the tickets, there is no reisaftrek, unless the employee pays
  the employer a contribution of at least 70% of the cost price of the public
  transport card the employee would otherwise be entitled to, and meets the
  other reisaftrek conditions.
- Employee without Dutch wage withholding: an employee who works outside the
  Netherlands, or who works in the Netherlands for an employer abroad that has
  no establishment or permanent representative in the Netherlands, has no
  loonheffing withheld. That employee declares the gross wage including
  reimbursements and may deduct 2.00% of the gross wage up to EUR 400,000 and
  1.18% above it, in 2025 and in 2026. The handbook calls this deduction the
  werkkostenregeling too. Reimbursements and benefits under a gerichte
  vrijstelling do not count as gross wage and are taken off before the
  deduction is calculated. Keep such a case as a manual-review item.

## Developer instruction

- Answer the rule question, state the year, name the official page, and
  say once that this note was built from the overview page and the income-tax
  handbook chapters listed below and checked by the agent, not by a tax
  professional.
- For anything about applying the WKR in a payroll, the eindheffing return,
  the gebruikelijkheidstoets, or a director-shareholder, point to the Handboek
  Loonheffingen and a payroll administrator or belastingadviseur.
- In an income-tax workpack for an employee with Dutch wage withholding, an
  employer's tax-free reimbursement is not income and not a deduction. The
  links with the return are those in "Link with the income-tax return".

## Common failure

Do not tell an employee to deduct work costs in the income-tax return because
the employer did not reimburse them.

## Official sources

- `bd_wkr_overview` — Wat is de werkkostenregeling (WKR)?: https://www.belastingdienst.nl/wps/wcm/connect/nl/personeel-en-loon/content/werkkostenregeling
- `bd_fisin_2025_loon` — Fiscale informatie 2025, hoofdstuk 2 -- Loon, pensioen, uitkeringen en afkoopsommen (2.5.1 Werkkostenregeling): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/loon_pensioen_uitkeringen_en_afkoopsommen
- `bd_fisin_2026_loon` — Fiscale informatie 2026, hoofdstuk 2 -- Loon, pensioen, uitkeringen en afkoopsommen (2.5.1 Werkkostenregeling): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/loon_pensioen_uitkeringen_en_afkoopsommen
- `bd_fisin_2025_reisaftrek` — Fiscale informatie 2025, hoofdstuk 3 -- Reisaftrek openbaar vervoer: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/reisaftrek_openbaar_vervoer
- `bd_fisin_2026_reisaftrek` — Fiscale informatie 2026, hoofdstuk 3 -- Reisaftrek openbaar vervoer: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/reisaftrek_openbaar_vervoer
- `bd_loonheffingen_tarieven_2026` — Tarieven, bedragen en percentages loonheffingen vanaf 1 januari 2026 (cijferbijlage, p. 13): https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b62fd.pdf
- `bd_loonheffingen_tarieven_2027` — Tarieven, bedragen en percentages loonheffingen vanaf 1 januari 2027 (uitgave 1, 10 december 2026, p. 13): https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2027-lh2091b71fd.pdf
- `bd_nieuwsbrief_lh_2027_2` — Nieuwsbrief Loonheffingen 2027, tweede uitgave (section 4, p. 11 — afschaffing gerichte vrijstelling branche-eigen producten): https://download.belastingdienst.nl/belastingdienst/docs/nieuwsbrief-loonheffingen-2027-lh2091t72fd.pdf
- `rijk_2027_changes_list` — Ministerie van Financiën, Belastingplan 2027 / Overzicht wijzigingen per 1 januari 2027 (§1.6.1): https://open.overheid.nl/overheid/openbaarmakingen/api/v0/attachment/069a9693-c0ec-4c94-ac6e-249532632171
