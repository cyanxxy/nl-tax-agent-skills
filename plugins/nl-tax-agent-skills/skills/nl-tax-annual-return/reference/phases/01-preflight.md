## Phase 1 — Pre-flight checks

**Contents**

Scope · Residency · Taxpayer type · Household · Documents · Box 2 · Sources

Before collecting any workpack content, verify all prerequisites are met. Take
the screened facts from the conversation, or from the Taxpayer profile
summary of an attached or found annual workpack. Nothing here writes a file;
confirmed facts become rows of the Taxpayer profile summary.

Contents:

- 1.1 Screening facts available
- 1.2 Workflow confirmation
- 1.3 Residency confirmed
- 1.4 Taxpayer type confirmed
- 1.5 Living taxpayer confirmed
- 1.6 No M-biljet required
- 1.7 Household composition
- 1.8 Documents already shared
- 1.9 Box 2 scope check
- 1.10 Knowledge loading boundary

### 1.1 Screening facts available

- Confirm that these facts are in the conversation or in the resumed
  workpack: residency, taxpayer type, living status, workflow choice, fiscal
  partner, household, and the Box 2 and business screens
- Ask only for the missing ones, grouped; never re-ask answered ones

### 1.2 Workflow confirmation

- Confirm the chosen workflow is annual 2025
- If the workflow is provisional, stopzetten, or unsupported: stop and explain the mismatch
  (provisional requests continue in `../../../nl-tax-provisional-assessment/SKILL.md`;
  other boundaries are in `../../../nl-tax-shared-resources/reference/unsupported-cases.md`)
- If no workflow was chosen: ask that one question
- If the user also asked for a 2026 or 2027 voorlopige aanslag, note the queued
  subflow with its year for Appendix A `queued_workflow` and keep annual as the
  only active workflow

### 1.3 Residency confirmed

- Confirm full-year Dutch residency for 2025
- Check the `residency.full_year_nl_resident` fact from screening
- If part-year or non-resident: stop the resident annual 2025 workflow and
  explain that the migration return (M-biljet) or the nonresident return
  (C-biljet) is prepared separately. Continue in the same conversation with
  `../../../nl-tax-international-return/SKILL.md` as `international_2025_migration`
  (part-year residence) or `international_2025_nonresident` (no Dutch
  residence in 2025). That skill prepares the 2025 M or C workpack from
  agent-verified rules and the 2025 paper-form question numbers. Do not reuse the resident 2025 field map,
  helpers or workpack file for it.
- If the taxpayer lived in the Netherlands all year, already used the expat
  ruling (30%-regeling) on their wages before 2024 and the ruling still ran in
  2025, record a named human-review question on the
  transitional partial foreign tax liability (partiële buitenlandse
  belastingplicht) choice before Box 2 and Box 3 collection. Never apply that
  choice by default and never treat it as a reason to leave the resident
  workflow. While that question is open, keep foreign Box 2 and Box 3 items
  as evidence linked to the question rather than as Dutch-reportable amounts,
  and do not treat Box 2 or Box 3 as review-ready. The rule text and its
  agent-verified source are in the international scope note
  (`../../../nl-tax-shared-resources/knowledge/international/scope-and-forms-2025.md`);
  in this human-reviewed resident workflow the choice stays a manual-review
  item, and that note is not cited in Sources used.

### 1.4 Taxpayer type confirmed

- Confirm the taxpayer is an individual filing an income-tax return.
- **Winst uit onderneming (eenmanszaak / ZZP) is prepared end to end.** If the taxpayer is an IB-ondernemer with an eenmanszaak, record `business.has_onderneming: true` in the Taxpayer profile summary. Phase 2A runs the income-category pre-screen and then the ordered chain from the saldo fiscale winstberekening through investeringsaftrek, ondernemersaftrek and MKB-winstvrijstelling to the belastbare winst uit onderneming, which feeds the box 1 total. The annual field map reaches `review_ready` when the reviewed zakelijke schema covers every rubriek and question the case needs and no routing marker applies.
- Recognise and route every other IB business form rather than refusing it: for a vennoot in a vof, maatschap, or man-vrouwfirma whose personal profit share and any KIA apportionment are established (e.g., from partnership accounts or confirmed with an adviser), prepare that individual vennoot's own separate IB return (with its own separate workpack and consent). What stays manual review is computing an unestablished partnership profit split or KIA apportionment, medegerechtigde loss caps, DGA/BV winst, landbouwvrijstelling, zeevarenden, stakingswinst and doorschuiving, herinvesteringsreserve movements, oudedagsreserve wind-down, and terbeschikkingstelling.
- Resultaat uit overige werkzaamheden is not winst uit onderneming, and it is not a dead end: prepare it in Phase 2.4 under `../../../nl-tax-shared-resources/knowledge/years/2025/entrepreneur/row-en-dba-2025.md`, with no ondernemersaftrek, MKB-winstvrijstelling or investeringsaftrek.

### 1.5 Living taxpayer confirmed

- Confirm the return is not for a deceased person
- If F-biljet scenario: stop -- unsupported case

### 1.6 No M-biljet required

- Confirm no immigration or emigration during 2025
- If an M-biljet is required (immigration or emigration during 2025): route as
  in 1.3 to `../../../nl-tax-international-return/SKILL.md` as
  `international_2025_migration`. It is a separate preparation route, not a
  terminal unsupported case.

### 1.7 Household composition

- Use the screened `person.date_of_birth`, `person.aow_by_tax_year.2025`,
  `partner.partner_date_of_birth`, `partner.aow_by_tax_year.2025`,
  `household.children_at_home_count`, and `household.children` facts. Use the
  three-state 2025 AOW status (`below_all_year`, `reaches_during_year`, or
  `aow_all_year`) and transition month. If it is
  missing, derive it from the sourced date of birth with
  `../../../nl-tax-shared-resources/knowledge/aow/aow-leeftijd.md`; never use a
  yes/no AOW answer as the three-state result.
- If any of these are missing or unknown and the workflow needs them for credits screening (Phase 5.5), clarify the relevant gaps together here — including whether the taxpayer receives or has entitlement to a **Wajong** benefit or Wajong work support (`annual.credits.young_disabled_status`, when below AOW age and not already answered) so it is settled early rather than blocking at the end of the return. Reuse any explicit answer already given in the conversation (for example "no benefits, no Wajong"). Do not ask for BSNs or names.
- Record the answers as Taxpayer profile summary rows with `U:` provenance and
  the date stated.

### 1.8 Documents already shared

- Note the documents the user has already attached or shared, and record each
  one you use as a `Documents and sources` row when you read it
- If none: continue normally with chat collection. Say only that the user may
  give amounts in chat or attach documents; having no documents is not itself
  a gap and never forces a draft.
- If only some categories are covered: proceed and flag the uncovered ones

### 1.9 Box 2 scope check

- Standard Box 2 preparation is supported for `annual_2025` when the taxpayer has an aanmerkelijk belang and the facts are straightforward.
- Keep the case in scope for regular benefits such as dividends, disposal benefits such as share-sale profit, dividend withholding tax credit, loss carry-forward fields, and fiscal-partner allocation of Box 2 income.
- Route to manual review or unsupported for valuation disputes, emigration, death, restructurings, treaty/nonresident issues, informal capital, non-arm's-length transfers, and corporate-tax-heavy DGA cases.

### 1.10 Knowledge loading boundary

Do **not** preload tax-rule notes during preflight. Each active phase names and
loads only the notes applicable to this taxpayer's facts immediately before
using them, and records only consulted `source_id`s in Appendix A
`sources_loaded`. Never stale-check or warn about an inapplicable source. If an
active phase cannot load a required file, stop that phase and tell the user; do
not paraphrase rates from memory.

---
