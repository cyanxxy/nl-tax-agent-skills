---
name: nl-tax-annual-return
description: "Prepares or checks a resident Dutch annual income tax return (aangifte inkomstenbelasting) for supported years, including prefilled VIA checks, ZZP/VOF own returns, Box 1–3, partner splits, missing-document checks, early estimates, and manual-entry lists for Mijn Belastingdienst. General rule questions go to nl-tax-knowledge."
compatibility: "Requires sibling nl-tax-shared-resources (full plugin)."
argument-hint: "[year]"
allowed-tools: Read Glob Grep
---

# NL Tax Annual Return

Prepare a source-traceable resident annual income tax return with the taxpayer:
figures, field list and manual steps for entry in Mijn Belastingdienst.

**Portal:** you (the taxpayer) or an authorized human perform every step in Mijn Belastingdienst; the assistant never does.

Read [boundaries](../nl-tax-shared-resources/boundaries.md) first. If it cannot
be opened, say that the shared tax notes are missing, give the full install
(`npx skills add cyanxxy/nl-tax-agent-skills --skill '*'`, or the complete
plugin), and do not answer tax figures from memory. Use
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) when
saving, resuming, or handling a change after generation.

This is a conversation, not a fixed interview. Use everything the taxpayer
already gave, share clear preliminary findings right away, and ask only the few
questions that change the next step. A missing value is never zero, a figure
stated in chat is valid sourced input, and an assumption needs the taxpayer's
acceptance.

## Choose the year and scope

Take the tax year from the request or documents. Ask only when it is unclear,
for example when "my 2026 taxes" could mean the annual return or a voorlopige
aanslag.

| Request | Use |
|---|---|
| Annual return 2025 | [2025](#2025-full-return) below |
| Annual return 2026 | [2026](#2026-evidence-check-and-early-estimate) below |
| Another annual year | No return preparation is bundled. Say so, and answer rule questions from the notes that cover that year |
| Moved to or from the Netherlands during the year, or lived abroad | [International return](../nl-tax-international-return/SKILL.md) |
| Voorlopige aanslag: check, request, change or stop | [Provisional assessment](../nl-tax-provisional-assessment/SKILL.md) |
| Btw, suppletie, ICP or OSS | [VAT](../nl-tax-vat/SKILL.md) |
| Only a rule question | [Knowledge](../nl-tax-knowledge/SKILL.md) |

A rule question during preparation needs no switch: answer it from the matching
note in the [knowledge index](../nl-tax-shared-resources/knowledge-index.md) and
continue. For a deceased taxpayer, complex Box 2, a complex business form or a
treaty issue, read
[unsupported cases](../nl-tax-shared-resources/reference/unsupported-cases.md);
some of these block only one computation, not the whole return.

If the taxpayer wants both an annual return and a voorlopige aanslag, finish the
annual work first unless they ask to switch, and keep the figures separate.

## 2025: full return

Start with the [annual flow](reference/annual-flow.md). It holds the section
keys and links each phase; open a phase only when you reach it. Choose the depth
from what the taxpayer wants:

- **Full workpack**, the default for the whole return: cover all applicable
  sections.
- **VIA check**, when the prefilled return (*Vooringevulde Aangifte*) is already
  open: compare prefilled figures with source documents, then concentrate on
  what is not prefilled, such as deductions, foreign or crypto assets, actual
  Box 3 return, business profit and the partner split.
- **One section**, for example only Box 3 or only the own home: use that phase
  and its calculation guide, and give a sourced summary in chat. Expand only if asked.

Points that are easy to get wrong:

- Box 3 covers both the fictitious return and, if the taxpayer supplies the
  data, the actual return. Supplying it is not a method election; the official
  return uses the more favorable outcome.
- A standard eenmanszaak is prepared through to the taxable profit. For a VOF,
  maatschap or man-vrouwfirma, prepare the individual partner's own return, in
  a separate workpack, once their profit share and any KIA share are known.
  Never compute an unestablished partnership split.
- The partners choose their split; show compared scenarios and record only an
  explicit choice.

When the figures are ready, or the taxpayer asks for the final version,
[Phase 10](reference/phases/10-assembly.md) covers confirmation, assembly and
checks against the [output contract](reference/annual-output-contract.md). It
uses the [workpack template](templates/annual-workpack.md). In the same turn,
build the field map from the [2025 fields](reference/annual-field-map.md) with
the [mapping flow](../nl-tax-shared-resources/reference/mapping/mapper-flow.md).

When the taxpayer asks what to enter, build the list from the
[2025 entry steps](reference/annual-submit-steps.md) in the
[checklist layout](../nl-tax-shared-resources/reference/manual-entry-checklist.md).
If gaps remain, put them under **Blockers** and still give the known steps. If a
mapped fact changed after generation, regenerate the map first and show no
values from the old one.

## 2026: evidence check and early estimate

The 2026 return form and the final Box 3 percentages for savings and debts are
not published in this bundle. A 2026 workpack therefore stays a draft with the
blocker `Annual 2026 form and definitive figures pending`, and there is no entry
list yet, also after year-end.

- **"What do I still need?"** Say what is complete, what is missing and where to
  get it, using [evidence for 2026](reference/evidence-2026.md). That list is the
  whole answer; a workpack can come later.
- **Early estimate.** Use the 2026
  [rates and credits](../nl-tax-shared-resources/knowledge/years/2026/provisional/rates-and-credits.md),
  [own-home rules](../nl-tax-shared-resources/knowledge/years/2026/provisional/own-home.md)
  and the profit chain in the
  [annual 2026 note](../nl-tax-shared-resources/knowledge/years/2026/annual/preparation.md).
  With business profit, show the
  [Zvw contribution](../nl-tax-shared-resources/knowledge/years/2026/provisional/zvw-provisional-2026.md)
  as its own line, because it comes on top of income tax. For Box 3, show the
  fictitious return with the
  [provisional percentages](../nl-tax-shared-resources/knowledge/years/2026/provisional/box3-provisional.md)
  and say which ones can still change. Label the result an estimate, separate
  actual figures from forecasts, and name what is missing.
- **Draft workpack.** Follow the [2026 flow](reference/annual-2026-flow.md), the
  [2026 output contract](reference/annual-2026-output-contract.md) and the
  [2026 template](templates/annual-2026-workpack.md). The
  [2026 field map](reference/annual-2026-field-map.md) holds preparation facts,
  not portal fields.

## Saving and resuming

Nothing is written without consent in this conversation. Each year has one file:

| Year | File | Appendix A `workflow` |
|---|---|---|
| 2025 | `workspace/nl-tax-annual-2025-workpack.md` | `annual_2025` |
| 2026 | `workspace/nl-tax-annual-2026-workpack.md` | `annual_2026` |

When the taxpayer attached a workpack, or one exists at the path for their year,
follow the resume steps in
[workpack files](../nl-tax-shared-resources/runtime-workpack-files.md) and do not
re-ask what it already answers. Someone who brings a saved workpack and wants
only the entry list goes straight to that step.
