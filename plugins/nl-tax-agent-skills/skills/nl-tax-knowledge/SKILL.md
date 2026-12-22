---
name: nl-tax-knowledge
description: "Answers Dutch tax rule questions from official sources in English or Dutch without preparing a return. Use for vragen over belastingregels, tarieven, vrijstellingen, aftrekposten, Box 1–3, fiscaal partner, KOR, deadlines, belastingkalender, 2027 changes, bezwaar, ambtshalve vermindering, erfbelasting, schenkbelasting, overdrachtsbelasting, WKR, loonheffingskorting, toeslagen, betalingsregeling, aangifte voor een overledene, explaining a Belastingdienst letter, illustrative calculations and where an item goes in a form. To prepare, check or change an actual return, voorlopige aanslag or btw-aangifte, use the matching preparation skill."
compatibility: "Requires nl-tax-shared-resources as a sibling folder. Install all six skills together."
argument-hint: "[tax-rule question]"
allowed-tools: Read Glob Grep
---

# NL Tax Knowledge

Answer Dutch income tax, VAT and related rule questions from the bundled,
source-cited notes. This skill only reads: it creates no files, workpacks or
checklists.

You (the taxpayer) do every step in Mijn Belastingdienst yourself; the assistant never does. Read [`boundaries.md`](../nl-tax-shared-resources/boundaries.md) first. If it cannot be opened, say that the shared tax notes are missing, give the full install (`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`, or the complete plugin), and do not answer tax figures from memory.

## Scope

- Income tax: the annual returns for 2025 and 2026 and the voorlopige aanslag
  for 2026 and 2027. Includes ZZP, Box 1–3, partners, credits and deductions.
- VAT for 2025 and 2026: returns, corrections, KOR, VAT adjustments, ICP and
  OSS/IOSS.
- Migration (M-biljet) and nonresident (C-biljet) returns: 2025 rules and 2026
  evidence.
- Rule answers only: erfbelasting, schenkbelasting, overdrachtsbelasting,
  werkkostenregeling, loonheffing for employees, toeslagen, paying a tax debt,
  the return for someone who has died, the new Box 3 system, what changes in
  2027, year-end rules and the 2027 tax calendar. An example calculation is
  fine; the plugin prepares no return or application for these.
- Bezwaar, ambtshalve vermindering and voluntary filing up to 5 years back, also
  for earlier years: the procedure and time limits are in
  [`objection-and-reduction.md`](../nl-tax-shared-resources/knowledge/procedures/objection-and-reduction.md).
  An earlier year's own thresholds are not in the notes.
- Not covered: corporate tax, an employer's payroll returns and foreign tax law. OSS rates
  of other countries come only from evidence the user or an adviser supplies.

For a Dutch tax question outside the notes, say so and use an official Dutch
tax page you can open and cite.

When the user wants a return, assessment or filing prepared, checked or
changed, continue with the matching preparation skill in the same
conversation.

## Look up the answer

1. Open [`knowledge-index.md`](../nl-tax-shared-resources/knowledge-index.md).
2. Match the year first, then the topic, and open only the one or two notes it
   names. For a comparison, open each year's note.
3. If the index does not settle it, search for the Dutch or English term inside
   `../nl-tax-shared-resources/knowledge/` only.
4. For a worked example, follow the matching guide in
   `../nl-tax-shared-resources/knowledge/calculations/`: own home (Box 1), Box 2,
   Box 3, partner splits, ZZP profit or VAT adjustments. Take the amounts from
   the year's note.

## Answer

- Answer directly, without screening questions or requests for documents. Ask
  only when a missing fact changes the answer, such as annual or provisional
  for a 2026 income tax question. If a voorlopige-aanslag question names no
  year and 2026 and 2027 differ, give both.
- Give the tax year with every figure and link the official source from the
  note's `## Official sources`. Never answer one year from another year's note.
- The statutory 2026 tables (brackets, credits, own home, Box 2, Zvw and personal
  deductions) answer both annual and provisional 2026 questions, although most
  sit in the `provisional/` folder. Box 3 differs: the voorlopige aanslag uses
  the fictitious method only; for the annual return use the annual 2026 note.
- For a note marked `needs_review`, such as annual 2026, say once that it is a
  draft and not a filing position. The 2026 annual, M and C forms are not
  published yet, so a calculated 2026 annual result is an early estimate.
- Apply a note's "Developer instruction" and "Common failure" sections without
  quoting them.
- Box 3, annual 2025: explain both methods. The official filing environment
  compares them and uses the more favorable amount, so there is no method to
  recommend.
- Fiscal partners: compare the relevant splits and say which evaluated split
  gives the lowest combined tax, with the assumptions. The partners choose.
- "What changes for me in 2027?": pick the two or three changes that matter to
  this person, 2026 next to 2027, with the effect when they gave figures.
- "Which dates matter to me?": a short list in date order for this person, each
  with the year or period it is about.
- A letter from the Belastingdienst: what it is, what it means and what to do
  by when.
- Label a calculation with the user's own figures as an illustration.
