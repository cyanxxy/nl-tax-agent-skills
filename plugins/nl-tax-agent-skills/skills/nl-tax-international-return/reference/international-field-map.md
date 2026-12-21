# Migration and nonresident field reference

## 2025 paper forms

Use the applicable parts below. Each header identifies the official paper
form, check date and suffix conventions. Printed constants identify labels.
Use the year's notes and official form for rates, eligibility and calculations.
Online screen labels, order and prefill need human verification.

| Form | Vragen | Part and coverage |
|---|---|---|
| M | Voorblad, 1–30 | [Personal situation, Box 1 and Box 2](international-m-2025-box1-box2.md) |
| M | 31–66 | [Box 3 by period, allocation and foreign accounts](international-m-2025-box3.md) |
| M | 67–108 | [Double taxation, world income, deductions, home, conserved income, credits and Zvw](international-m-2025-deductions-other.md) |
| C | Voorblad, 1–36 | [Personal situation, Boxes 1–3 and untaxed or reduced-rate Dutch income](international-c-2025-income-box2-box3.md) |
| C | 37–72 | [World income, deductions, home, conserved income, credits and Zvw](international-c-2025-world-deductions-other.md) |

Most returns need the first and last parts. Open M 31–66 for Box 3 assets or
debts, including foreign bank accounts. Follow cross-references into other
parts where needed. A paper M entrepreneur also needs the separate M
jaarstukkenbladen, outside these tables.

## Reading the tables

Use the exact `field_id`, Vraag number including letter, printed Dutch label,
line and suffix. Keep country, period, owner alias, value, action and source
or calculation together. Never invent a question, suffix or portal label.

- M (`return_form: migration`) uses only `international.m2025.*`. Separate
  `.bp` (binnenlandse periode) and `.bup` (buitenlandse periode) amounts.
- C (`return_form: nonresident`) uses only `international.c2025.*`. Keep
  `.nl` (taxed in the Netherlands) and `.wereld` (worldwide) distinct.
  Preserve these columns wherever also printed on M.
- M108 and C72 are explicit Zvw questions. Include applicable rows from
  those parts even though resident and provisional IB omit Zvw entries.

| Kind | Treatment in a ready workpack |
|---|---|
| `amount`, `date`, `count`, `percentage`, `code`, `tick` | Enter in the printed format where the taxpayer supplies the answer. Preserve signs and units. |
| `text` | Enter only the specified short description, e.g. income type or share class. |
| `calculated`, `worksheet` | Check the form or rekenhulp result. Use Enter only where the question explicitly requires the taxpayer to copy that result into a box. |
| `personal` | Omit entirely, including from missing items. The taxpayer supplies these details privately. |

**Supplied amounts only.** For M94a and C59a (revisierente), M95a–h and C60a
(te conserveren inkomen), require a traceable taxpayer or adviser figure,
such as a decision or adviser computation. An applicable missing amount
blocks entry. Never compute these figures or a conserverende aanslag.

**Printed errors.** For each applicable `Review:` annotation, follow the
row's label and guidance. Flag the incorrect printed cross-reference or
wording as a Warning. For material official discrepancies, have the taxpayer
compare the form with both sources. A discrepancy alone does not block entry.

**Capacity.** Check the paper-form limits at the end of each relevant part,
including employer lines, loans, homes and properties. Name any overflow as
a blocker and refer the taxpayer to the online return. Never drop, combine
or invent lines to make the data fit.

## Human steps for a ready 2025 return

1. You check official authorization before acting for someone else. You
   open the matching 2025 migration (M) or nonresident (C) return in Mijn
   Belastingdienst or use your requested paper form.
2. You supply private details such as names, BSN, addresses, birth dates,
   policy and loan numbers directly on the form.
3. You match each entry to its Vraag and printed label, checking any
   differences online yourself. You keep M periods and Dutch/worldwide
   columns separate and check withholding independently of gross income.
4. You compare calculated and worksheet results and copy only where the form
   directs. You check warnings, any required statements and the form's own
   result before signing and sending. You retain the confirmation.

## 2026 evidence only

Keep `International 2026 form not published` as a draft blocker. Use
conceptual `international.<fact>` references and safe local aliases for
repeated groups. Retain dates, countries, treatment and proof status with
each fact. Separate actuals, estimates and pending year-end records. Use no
2025 field IDs, inferred 2026 questions, screen labels or entry steps.
