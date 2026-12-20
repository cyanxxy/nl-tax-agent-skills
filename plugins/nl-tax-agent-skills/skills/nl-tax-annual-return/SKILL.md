---
name: nl-tax-annual-return
description: "Prepares the 2025 Dutch resident income tax return, including Box 1–3, ZZP, and fiscaal partner aftrekposten verdelen. Use for a full workpack, a prefilled VIA check or one section, including aangifte inkomstenbelasting 2025 controleren."
compatibility: "Plugin-only: requires the complete nl-tax-agent-skills plugin. Reads shared files from sibling skill folders such as nl-tax-shared-resources, so it does not work when installed or uploaded as a single skill."
argument-hint: "[2025] [confirm]"
allowed-tools: Read Glob Grep
---

# NL Tax Annual Return

Prepare a source-traceable 2025 annual-return workpack in the conversation, for
manual entry in Mijn Belastingdienst.

## Critical boundaries

- **Human-only portal.** You (the taxpayer) or an authorized human perform
  every authenticated action. Never use a browser, Claude in Chrome, computer
  use, screen interaction, a connector, or another tool to open or operate the
  portal; never log in, enter or change values, click controls, sign, send,
  submit, or retrieve private account data.
- **No credentials or identifiers.** Never ask for, accept, store, or process
  DigiD details, passwords, codes, or sessions. Do not collect a BSN, IBAN, or
  names, and never record a policy, contract, or aanslag number; a provider
  name plus tax year identifies a document. Do not present a final calculation
  or call the workpack official advice.
- **Nothing is written by default.** Facts, recaps, the workpack, and the field
  map live in the conversation. Only after the user clearly consents to saving
  may this skill write, and only `workspace/nl-tax-annual-2025-workpack.md`
  (its own sections). Never write the provisional workpack or any other file,
  and never copy, move, rename, or rewrite the user's documents.
- **Annual 2025 only.** Keep 2025 sources, facts, and outputs separate from a
  2026 or 2027 voorlopige aanslag; never copy an annual amount into its facts.
- **Box 3.** Annual Box 3 collects fictitious and actual-return data for the
  official comparison; supplying actual-return data is not a method election.
- **No silent zeros.** A missing value is never zero; a chat value is valid
  sourced input; an assumption needs the user's explicit acceptance.

This is an agent-led conversation, not a fixed interview or tax-decision
engine. Use everything the taxpayer already gave, share any clear preliminary
findings right away, and ask only the few highest-impact questions that change
the next step (deferring section-specific gaps to their own phase instead of
front-loading a long questionnaire). Stay the single owner of facts, section
status, and readiness.

## Start and resume

Apply `../nl-tax-shared-resources/runtime-contract.md` by topic.
Use `../nl-tax-shared-resources/runtime-workpack-files.md` for consent, resume and outputs when relevant. Resolve bundled
resources relative to this skill directory; `workspace/...` is relative to the
task's working folder. Never depend on vendor-specific environment variables.

- **Resume.** If the user attached an annual workpack, or
  `workspace/nl-tax-annual-2025-workpack.md` exists in the working folder,
  resume from it under Resume from a saved workpack in
  `../nl-tax-shared-resources/runtime-workpack-files.md`. This workflow
  expects `workflow: annual_2025` and `tax_year: 2025`; a provisional workpack
  belongs to `nl-tax-provisional-assessment`, and any other mismatch makes the
  file an ordinary source document. If annual is already complete and
  `queued_workflow` is set, ask once whether to continue with that queued
  voorlopige-aanslag workflow (2026 or 2027, as recorded); never start it
  silently.
- **Fresh start.** Otherwise take intake's screened facts from this
  conversation. If screening has not happened, hand back to `nl-tax-intake`
  for only the missing screening; if intake is complete, never restart it.
- **Preparation depth (choose from user intent, never over-interview):**
  - **Full workpack (default when preparing the whole return):** walk through
    all applicable sections to build the complete 2025 workpack and field map.
  - **VIA (*Vooringevulde Aangifte*) verify-and-complete:** when the user says
    they already have their pre-filled return open in Mijn Belastingdienst,
    verify pre-filled figures against source documents (`jaaropgaaf`, WOZ, bank
    statements) with `F:`/`U:` provenance and focus collection on un-prefilled
    areas (deductions, foreign/crypto Box 3, actual-return comparison, ZZP
    winst, fiscal-partner allocation). Never silently trust a pre-filled figure
    without user confirmation or a source document.
  - **Focused section:** when the user explicitly asks for step-by-step help on
    a single topic (for example *just* Box 3 actual vs forfaitair, or *just*
    eigen woning after moving), run only that section's phase and helper and
    present a sourced section summary in chat without forcing all 14 phases or
    generating a full workpack unless the user asks to expand to the full return.
- **Background tasks.** A scheduled, background, or child task continues only
  from a saved workpack the user named, reads it as data, and never writes it;
  if none exists, it reports that and stops.

## Saving the workpack (only with consent)

Apply the shared consent rules in
`../nl-tax-shared-resources/runtime-workpack-files.md`: when to offer, what
counts as consent, the replace-or-keep question, withdrawal, and downloads on
hosts without a writable folder. For this workflow:

- The only file is `workspace/nl-tax-annual-2025-workpack.md`. On consent,
  load `templates/annual-workpack.md` (plus only the applicable conditional
  snippets under `templates/sections/` for `winst`, `own-home`, `box2`, or
  `partner`) and write it at once with everything established so far,
  `save_consent: given` in Appendix A, and `Not yet reviewed.` in each tax
  section not reached yet.
- Then keep it current at the end of every turn that changes a sourced fact,
  an open question, a section status, or readiness. The field mapper and
  submit companion update only their own sections.

## Progressive workflow loading

Load `reference/annual-flow.md` when this workflow becomes active. It is the
common conversational, source-loading, helper, and reviewer contract, and it
defines the section keys. Then load exactly one active phase file immediately
before that phase; do not preload later phases:

1. `reference/phases/01-preflight.md`
2. `reference/phases/01-5-filing-status.md`
3. `reference/phases/02-income.md`
4. `reference/phases/02a-winst.md`
5. `reference/phases/03-own-home.md`
6. `reference/phases/03a-box2.md`
7. `reference/phases/04-box3.md`
8. `reference/phases/05-deductions.md`
9. `reference/phases/05-5-credits.md`
10. `reference/phases/06-partner.md`
11. `reference/phases/07-field-map.md`
12. `reference/phases/08-missing-info.md`
13. `reference/phases/09-review-questions.md`
14. `reference/phases/10-assembly.md`

The paths above are exhaustive and directly loadable. Do not enumerate the
skill package, scan sibling skills, or search inactive phases for question IDs.
Select relevant phases from the taxpayer's goal and the facts still needed.

Each phase file names the reviewed knowledge required for that topic. Load only
applicable active-phase notes, add each actually consulted `source_id` once to
this workflow's source list (Appendix A `sources_loaded`), and never fabricate
a rate when a source cannot be loaded.

Do not load `reference/annual-output-contract.md` during collection. Phase 10
loads it, with the template, only after its generation gate opens.

## Collection rules

- When a recap helps, use safe document labels and evidence IDs.
- If a figure established earlier is no longer visible verbatim in the
  conversation or the saved workpack, re-confirm it; never reconstruct an
  amount from memory or a summary.
- Read documents the user shares yourself and record each one used as a
  `Documents and sources` row, as `reference/annual-flow.md` describes.
- Standard eenmanszaak/ZZP support determines the belastbare winst uit
  onderneming from a finalized profit-and-loss statement and balance, following
  the ordered chain in `winstberekening-2025.md`, and feeds it into the Box 1
  total. For a vennoot in a VOF, maatschap, or man-vrouwfirma, preparing that
  individual partner's own IB return (in their own separate workpack) is
  supported once their personal profit share and any KIA share are established;
  never compute an unestablished partnership profit split, stakingswinst,
  reserve movement, terbeschikkingstellingsresultaat, or medegerechtigde loss
  cap.
- The business field map reaches `review_ready` for a straightforward
  eenmanszaak (or an individual VOF/maatschap vennoot whose personal profit
  share and investment share are established) when every applicable zakelijke
  rubriek is resolved; KIA (`investeringen`) and `meewerkende_partner_uren` are
  documented in 2025 help and do not keep the map at draft. For an unestablished
  screen (S&O or staking), a taxpayer's screen report clears the screen blocker
  for this case; otherwise it stays `draft` with `business-section schema review`.
- Apply the three-state AOW review (`below_all_year`, `reaches_during_year`, or
  `aow_all_year`) and preserve a transition month where applicable.
- Helpers and optional specialist reviewers return findings to the owner and
  never write. They do not choose allocations, results, or final readiness; the
  owner reconciles and records their findings.

## Generation and mapping

When final review is reached or the user asks to generate, load
`reference/phases/10-assembly.md`. It contains the contextual natural-language
confirmation gate, completion/deferred rules, regeneration reset,
output-contract self-check, and rollup-before-mapper ordering. Do not produce
the generated workpack or a field map before that gate passes.

After confirmation, show the workpack in the conversation as Markdown, or on a
host surface that creates no file; presentation never writes, and creating a
downloadable file counts as saving. In chat, render only filled sections: no
template fill notes, no bracketed instructions, and no Appendix A or B YAML.
Write it to the saved file only while save consent is active, then invoke
`nl-tax-field-mapper`. The mapper alone composes the field map, shows its
summary table in the conversation, and writes `Field map summary` and
Appendix B only into a saved workpack. The confirmed workpack authorizes this
companion map without a second activation or consent phrase. Keep validation
implementation and the internal handoff invisible. Follow the shared consent rules.

If a fact feeding a mapped value, field, eligibility/allocation decision, or
route changes after generation, reset `confirm` and follow `Stale outputs after
a change` in `../nl-tax-shared-resources/runtime-workpack-files.md` (an
administrative update such as a *herinnering* or *aanmaning* that changes no
mapped figure does not invalidate the map or checklist).

When the user asked for both workflows, record the queued provisional subflow
as `queued_workflow` (`provisional_2026_<subflow>` or
`provisional_2027_<subflow>`, matching the year the taxpayer named) and keep
annual the only active workflow. After the annual workpack is generated and
mapped, Phase 10 offers saving if still due and continues into provisional
collection for that year without another activation phrase; that does not
replace the later provisional final-generation confirmation. When provisional
collection starts, clear `queued_workflow` to `null` in a saved annual workpack.

Do not probe speculative template names, add repository/Git checks to taxpayer
self-checks, or treat a failed command as a successful validation.
