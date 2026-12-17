# Provisional tax years: 2026 and 2027

The voorlopige-aanslag workflow covers two tax years. Each is a separate
workflow identity with its own knowledge notes and its own workpack file. This
file is the single place that says what differs between them. It records scope
and facts; it never chooses a question or a tax treatment.

## Which year

The taxpayer names the tax year of the voorlopige aanslag. If a
voorlopige-aanslag request does not name one, ask once: "Is this about your
voorlopige aanslag for 2026 or for 2027?" Never infer the year from the current
date. A taxpayer can have both: a late change to 2026 and a check of 2027 are
two workflows and two files, handled one at a time.

## Year table

| | 2026 | 2027 |
|---|---|---|
| Workflow identity | `provisional_2026_<subflow>` | `provisional_2027_<subflow>` |
| `tax_year` | `2026` | `2027` |
| The only file the workflow may write | `workspace/nl-tax-provisional-2026-workpack.md` | `workspace/nl-tax-provisional-2027-workpack.md` |
| Knowledge directory | `knowledge/years/2026/provisional/` | `knowledge/years/2027/provisional/` |
| Maturity | reviewed | agent-verified: sources read and checked by the agent on 11 December 2026, rechecked on 17 December 2026; no human or tax-professional review |
| Maximum readiness | `review_ready` | `review_ready` |
| Manual-entry checklist | allowed | allowed, opening with the agent-verified notice |
| Online form | `Verzoek of wijziging voorlopige aanslag 2026` | `Verzoek of wijziging voorlopige aanslag 2027`, available from 1 December 2026 |
| Box 3 peildatum | 1 January 2026 | 1 January 2027 |
| Own-home WOZ peildatum | 1 January 2025 | 1 January 2026 |
| Return the portal offers to pre-fill from | per the 2026 notes | the return over 2025 |
| Stopzetten possible until | 1 October 2026 | 1 October 2027 |
| Retroactive stop date for deductions and IACK | 1 January 2026 | 1 January 2027 |
| In-workpack Box 3 line | "Werkelijk rendement is not part of provisional 2026." | "Werkelijk rendement is not part of provisional 2027." |
| Box 3 redirect when asked | "Werkelijk rendement may become relevant when filing the annual 2026 return in 2027." | "Werkelijk rendement may become relevant when filing the annual 2027 return in 2028." |
| Prior-year annual documents that may be cited as sources | 2025 | 2025 and 2026 |

## Knowledge notes per year

| Topic | 2026 note | 2027 note |
|---|---|---|
| Request procedure | `years/2026/provisional/request-flow.md` | `years/2027/provisional/request-flow.md` |
| Change procedure | `years/2026/provisional/change-flow.md` | `years/2027/provisional/change-flow.md` |
| Review procedure | `years/2026/provisional/review-flow.md` | `years/2027/provisional/review-flow.md` |
| Stopzetten procedure | `years/2026/provisional/stopzetten-flow.md` | `years/2027/provisional/stopzetten-flow.md` |
| Rates and credits | `years/2026/provisional/rates-and-credits.md` | `years/2027/provisional/rates-and-credits.md` |
| Box 2 | `years/2026/provisional/box2.md` and `fisin-aanmerkelijk-belang.md` | `years/2027/provisional/box2.md` (covers both) |
| Box 3 | `years/2026/provisional/box3-provisional.md` | `years/2027/provisional/box3-provisional.md` |
| Own home | `years/2026/provisional/own-home.md` | `years/2027/provisional/own-home.md` |
| Refund and payment timing | `years/2026/provisional/refund-payment-timing.md` | `years/2027/provisional/refund-payment-timing.md` |
| Expected business profit | `years/2026/provisional/winst-provisional-2026.md` | `years/2027/provisional/winst-provisional-2027.md` |
| Zvw companion | `years/2026/provisional/zvw-provisional-2026.md` | `years/2027/provisional/zvw-provisional-2027.md` |
| Baseline and delta (VVA/EVA) | `years/2026/provisional/vva-eva-baseline-delta.md` | the same note: it describes the mechanism and carries no year-specific amount |

All paths are under `nl-tax-shared-resources/knowledge/`.

## How to read the workflow files for 2027

The provisional skill's flow, subflow, delta, stopzetten, resume and output
files, its templates, the provisional field-map reference, and the helper
modules were written with 2026 as the provisional tax year. For a
`provisional_2027_<subflow>` workflow, apply them unchanged except that:

1. Every provisional tax-year reference to 2026 means 2027: the workflow
   identity, `tax_year`, the workpack title and path, section headings, the
   Box 3 peildatum key and "estimates for 2026".
2. Every date, form name, sentence and prior-year reference listed in the year
   table takes its 2027 value from that table, not 2026 plus one by guesswork.
3. Every rate, amount, percentage and threshold comes from the 2027 knowledge
   notes. A figure printed in a 2026 note or a 2026-worded example is never a
   2027 figure. Where a 2027 note says a figure is not published or is a manual
   portal review item, record it that way; never fall back to the 2026 figure.
4. Do not load `knowledge/own-home/eigenwoningforfait.md` for 2027: it holds
   the 2025 and 2026 tables only. The 2027 eigenwoningforfait table and Hillen
   percentage are in the 2027 `own-home.md`.
5. The template snippets under `templates/sections/` carry 2026 dates and
   source IDs, including the stopzetten cutoff `2026-10-01` and
   `bd_provisional_stopzetten_2026`. For 2027 write `2027-10-01`, the 2027
   source IDs and 2027 in every tax-year reference.
6. When annual 2025 and a voorlopige aanslag are requested together, the queued
   workflow recorded in the annual workpack is `provisional_2026_<subflow>` or
   `provisional_2027_<subflow>`, matching the year the taxpayer named.
7. The 2027 notes for expected business profit and Zvw state that their method
   is in the matching 2026 note. Reading that 2026 note for the method is
   allowed; taking an amount from it is not.

Never mix the two years in one workpack, one field map or one calculation.

## Agent-verified status of 2027

`provisional_2027` is an agent-verified workflow in
`reference/workflow-scopes.yaml`: the agent read every cited official page and
checked the notes against it. No human or tax professional reviewed them, and
nothing may say or imply that one did. The owner:

- tells the taxpayer once, at the start: "The 2027 rules I use were read from
  the official Belastingdienst pages and checked by the agent on 11 and 17
  December 2026. They have not been reviewed by a tax professional. Where two official
  pages disagree I will say so."
- collects facts, prepares the workpack and, for request or change, a field
  map, under the same readiness rules as 2026;
- applies the source-conflict rule in
  `../nl-tax-shared-resources/runtime-contract.md` (section "Agent-verified workflows") to every
  conflict a 2027 note names, for example an AOW transition in a month where
  the two official month tables differ, a WOZ value above the top eigenwoningforfait threshold, or excessive
  borrowing in Box 2. A conflict becomes a manual review item only when it
  affects this taxpayer's case; while it is open the affected field is
  `manual_review_required`, it does not by itself keep the workpack or map at
  `draft`, and any figure computed with one page's value names that page and
  is marked as an estimate. The conflicts the 2027 notes name were rechecked
  on the official pages on 17 December 2026.

The workpack carries the one-line notice "The 2027 rules were read from the
official Belastingdienst pages and checked by the agent, not reviewed by a tax
professional." The submit companion builds the manual-entry checklist for a
2027 provisional workpack as it does for 2026, using the 2027 form name, dates
and file from the year table. The checklist opens with the same line, and
every open source-conflict item is listed under **Blockers** with the
instruction to compare the portal's figure with both pages; the rest of the
checklist is still produced.

## Carry-over between the years

- A taxpayer who had a voorlopige aanslag for 2026 gets one for 2027
  automatically; the 2027 route is then review or change, not request.
- A change to the 2026 assessment made after 15 October 2026 (amount to pay)
  or after 20 November 2026 (amount to receive) is not carried into 2027.
- A saved 2026 provisional workpack may be cited as a source document for a
  2027 workflow. Its amounts become 2027 facts only when the taxpayer reviews
  or states the 2027 estimate; nothing is copied across automatically.
