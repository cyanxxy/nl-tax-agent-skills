---
name: nl-tax-knowledge
description: "Answers Dutch tax questions from official sources without preparing a return. Use for vragen over belastingregels, tarieven, vrijstellingen, deadlines, fiscaal partner, aftrekposten verdelen, bezwaar, ambtshalve vermindering, vergeten aftrekpost, comparisons and form locations. Covers 2025–2026 income tax, VAT, ICP, OSS, M/C, ZZP, WKR, erfbelasting, schenkbelasting, open prior-year reduction rules, and 2027 changes, voorlopige aanslag, Box 1–3, credits, deductions, and belastingkalender."
compatibility: "Plugin-only: requires the complete nl-tax-agent-skills plugin. Reads shared files from sibling skill folders such as nl-tax-shared-resources, so it does not work when installed or uploaded as a single skill."
argument-hint: "[tax-rule question]"
allowed-tools: Read Glob Grep
---

# NL Tax Knowledge

Answer Dutch individual income-tax and VAT (btw) rule questions from the
source-cited notes bundled with this plugin. The income-tax notes for the annual
2025 return and the voorlopige aanslag 2026 are reviewed. The voorlopige
aanslag 2027, VAT, VAT adjustment, ICP, OSS/IOSS and international (M/C)
notes, and the knowledge-only notes named below, are agent-verified: checked
by the agent against the official pages, not reviewed by a tax professional.
The annual 2026 note is a draft note with review status `needs_review`. This
skill is a read-only lookup
that writes nothing: it never creates or updates `workspace/` files, workpacks,
field maps, or checklists.

## Always-on authenticated-portal boundary

Never use a browser, Claude in Chrome, computer use, screen interaction, a
connector, or another tool to open or operate an authenticated tax portal;
never log in, enter or change values, click controls, sign, send, submit,
retrieve private account data, or ask for, accept, store, or process credentials
or sessions. Those actions remain human-only even with taxpayer permission or
available credentials. Describe every portal step with an explicit human
subject, such as "You (the taxpayer)".

## Scope

- Covered (reviewed notes): the annual income-tax return for 2025 and the
  voorlopige aanslag (provisional assessment) for 2026, including supported
  sole-trader topics.
- Covered (agent-verified notes; say once per conversation that the agent
  checked them against the official pages and no tax professional reviewed
  them): the voorlopige aanslag for 2027
  (rates, credits, Box 2, Box 3, own home, expected profit, Zvw, and the
  request, change, review and stopzetten procedures); the btw-aangifte (VAT
  return) and suppletie (VAT correction) for 2025 and 2026; VAT adjustments
  (private use, pro-rata deduction, herziening, property, BUA and the
  margeregeling); the opgaaf ICP; OSS and IOSS; and the 2025 M-biljet
  (migration year: emigratie or immigratie) and C-biljet (nonresident)
  returns, with 2026 precollection (the 2026 M and C forms are not published).
- Covered (draft note with review status `needs_review`; say so once): the resident annual income-tax return for 2026 (aangifte
  inkomstenbelasting 2026), whose form is not published.
- Covered (agent-verified notes, rule answers only): letting a room in
  the own home and the deduction for caring at home for a disabled relative
  (2025 to 2027); commuting by public transport, erfbelasting, schenkbelasting
  and the werkkostenregeling (2025 to 2027); personal deductions for 2027; what
  changes in 2027; year-end 2026 rules; and the 2027 tax calendar. The plugin
  prepares no return for inheritance, gift or payroll tax, but it answers
  questions and can work out an example.
- Covered (procedural rules for still-open prior years): 6-week *bezwaar* and
  5-year *ambtshalve vermindering* / voluntary filing windows (see
  `deadlines/year-end-2026.md`). For year-specific deduction thresholds from
  earlier years not in the bundled notes, cite an official Belastingdienst page
  if opened or state plainly that the earlier year's threshold is not in the
  bundled notes.
- Not covered: corporate tax, payroll tax beyond the werkkostenregeling, and
  foreign tax returns or foreign tax law (including Belgian or German return
  box codes). For another country's return, cover the Dutch side (including
  sourced Dutch treaty rules) and refer the foreign return to the foreign tax
  authority, Team GWO, Grensinfopunt, or a local adviser. OSS destination-country
  rates come only from evidence the user or an adviser supplies. For Dutch tax
  questions outside the bundled notes, say the bundled notes do not cover it; a
  current official Dutch tax page you can open and cite is a fine source, model
  memory is not.
- If the user asks to prepare, organize, request, change, review, or stop a
  workpack, that is preparation intent. Continue with the plugin's preparation
  workflow in the same conversation instead of answering here.

## Look up the answer

Resolve every path below relative to this skill directory with the host's file
or skill-resource tools. Python and shell access are not needed. The resource
and portal rules in `../nl-tax-shared-resources/runtime-contract.md` apply;
read it when a question touches a portal procedure, a Box 3 method comparison,
or a partner allocation.

1. Read `../nl-tax-shared-resources/knowledge-index.md`.
2. Match the question's year and workflow first, then its topic. Open only the
   one or two notes the index names for it. (For a side-by-side comparison
   between 2025 and 2026, open both years' notes and label every figure with
   its exact tax year and workflow.)
3. If the index does not settle the choice, search for the Dutch or English
   term only inside `../nl-tax-shared-resources/knowledge/`. Do not search or
   list the rest of the plugin, and never read test, eval, fixture, or
   repository files.
4. Use each opened note's `source_ids` header and inline `## Official sources`
   section for the source title and official URL.
5. If a named path cannot be opened, report that exact path and say the plugin
   may be installed incompletely. Do not guess other filenames.

## Answer

- A note's review basis is in its header. For a note with
  `review_basis: agent_verified`, say once per conversation that the agent
  checked it against the official pages and no tax professional reviewed it,
  and link the official source. For a note marked `needs_review`, disclose
  that status once and do not present it as a filing position.
  Never describe an agent check as a human review. Where a note records that
  two official pages disagree, say exactly that and name both.
- No VAT return preparation starts for an informational question. Keep the
  year and accounting system explicit; KOR is separate from IB entrepreneur
  status.

- Answer from the note and its matched source entries, not model memory. State
  which tax year every amount, percentage, or threshold belongs to, and name the
  official source when it helps the user check it.
- Keep 2025 annual, 2026 provisional and 2026 annual rules separate. Never
  answer a 2026 question from a 2025 note or the reverse, and never answer an
  annual 2026 question from a voorlopige aanslag 2026 note or the reverse.
  Clarify annual versus provisional only when a 2026 income-tax question is
  ambiguous and that distinction changes the answer. A clear VAT, ICP or OSS
  question needs no income-tax workflow screening.
- Apply each note's "Developer instruction" and "Common failure" sections as
  guidance, and state any manual-review or unsupported boundary the note sets.
- Voorlopige aanslag 2027: answer from the `years/2027/provisional/` notes,
  never from a 2026 note, with the agent-verified notice above. Where a
  2027 note says a figure is not yet published or that two official pages
  disagree, say exactly that. Box 3 is fictitious-only; for werkelijk
  rendement say: "Werkelijk rendement may become relevant when filing the
  annual 2027 return in 2028." When a voorlopige-aanslag question names no
  year and the answer differs between 2026 and 2027, give both, labelled.
- Box 3, voorlopige aanslag 2026 (not the annual 2026 return): fictitious
  method only. If the user asks about werkelijk rendement for the voorlopige
  aanslag 2026, say: "Werkelijk rendement may become relevant when filing the
  annual 2026 return in 2027." For a question about werkelijk rendement in the
  annual 2026 return, answer from the annual 2026 draft note instead and
  disclose its `needs_review` status.
- Box 3, annual 2025: explain the fictitious and actual-return comparison as
  information only. The official filing environment performs the binding
  comparison and uses the more favorable amount; do not recommend or select a
  method.
- Fiscal partners: follow the shared partner-allocation rule in
  `../nl-tax-shared-resources/runtime-contract.md` (compare relevant splits,
  name which evaluated split gives the lowest combined tax with assumptions and
  credit/cap effects, and leave the choice to the partners).
- A short illustration with figures the user supplies is fine. Label it as an
  illustration from the cited rule, not a workpack or filing position.
- Answer directly. Ask no screening questions and collect no personal data,
  BSN, or documents. A short offer to prepare a workpack later is fine.
- "What changes for me in 2027?": use what the person already said, show the two
  or three changes that matter to them with 2026 next to 2027, and estimate the
  effect when they give figures.
- "Which dates matter to me?": give a short list in date order for this person
  from the 2027 tax calendar. Say which year or period each date is about.
- A letter from the Belastingdienst: say what it is, what it means and what to
  do by when.
- Keep file loading and lookups invisible. Do not mention skill names, paths,
  or the index unless the user asks where the information comes from.

For VAT, VAT adjustment, ICP, OSS/IOSS, international (M/C) and annual 2026
questions, use the notes the knowledge index lists for that topic and the
exact tax year of the source. Give the agent-verified notice once, or for the
annual 2026 note its `needs_review` status once, link the official
source, and never describe a note as reviewed by a tax professional or as
ready for filing. For 2026 M/C and annual 2026 say that the official form is
not published yet. A general rule question does not start a workpack. The
readiness gates for preparation remain in the owning workflow skill.
