# Rule note: Uitvoeringsbesluit inkomstenbelasting 2001 -- structural reference

source_ids: law_uitvoeringsbesluit_ib_2001
workflow: all
tax_year: all
status: active
last_reviewed: "2026-07-11"
review_status: reviewed
review_basis: agent_verified
last_agent_verified: "2026-12-11"

## Rule

The Uitvoeringsbesluit inkomstenbelasting 2001 is the government decree (Algemene Maatregel van Bestuur) implementing the Wet IB 2001. It sits between the law and the ministerial regulation in the legal hierarchy and contains rules that require government-level approval.

## Scope of the decree

The Uitvoeringsbesluit holds implementing rules on a limited set of topics.
Among them:

- rules for kiezende and kwalificerende buitenlandse belastingplichtigen;
- implementing rules for lijfrenten and other income provisions;
- the correction of the WOZ value for an investment in a let home (art. 17a);
- when expenses count as "drukkende" uitgaven for the persoonsgebonden aftrek
  (art. 19a);
- who counts as ernstig gehandicapt for the weekenduitgaven deduction
  (art. 20).

This list is orientation only and is not complete.

## What the decree does NOT contain

- **Box 3 categories.** The split into banktegoeden, overige bezittingen and
  schulden, and the fictitious return on each, are in chapter 5 of the Wet
  IB 2001, not in this decree.
- **Deduction thresholds.** The drempel for specifieke zorgkosten is in
  art. 6.20 Wet IB 2001 and the drempel and maximum for giften in art. 6.39
  Wet IB 2001.

## Developer instruction

1. Attribute the eigenwoningforfait and its table to article 3.112 Wet IB 2001,
   then use year-specific knowledge files for the applicable year.
2. Do not cite this decree for box 3 categories or for the zorgkosten or giften
   thresholds; cite the Wet IB 2001 articles above and take the amounts from
   the year-specific knowledge files.
3. When a classification is ambiguous (e.g., crypto-assets, rights to periodic
   payments), flag for human review.

## Common failure

Do not look up specific rates or thresholds in this file. This is a structural reference that explains what the Uitvoeringsbesluit covers. Specific rates and thresholds are in year-specific knowledge files under `nl-tax-shared-resources/knowledge/years/`.

## Official sources

- `law_uitvoeringsbesluit_ib_2001` — Uitvoeringsbesluit inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0012066/
