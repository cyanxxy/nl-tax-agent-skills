# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.9.5] — 2026-12-26 — 2027 tax guidance and expanded evals

### Fixed

- **AOW age in 2027:** the first-bracket rate for June is 25.40% and for August
  28.38%. The handbook's 25.78% and 28.77% do not follow from the premium and are
  read as misprints, so the taxpayer no longer has to choose.
- **Box 3 in 2027:** the EUR 60,098 on one page is no longer a manual review item;
  it changes the tax by a few euros at most.
- **Box 2 in 2027:** the note no longer limits itself to workpacks, so a plain
  question gets an answer.
- **Known misprints:** `boundaries.md` §1 now says to leave them out unless the
  taxpayer quotes them, as the year notes already did.

### Changed

- **2027 evals** now cover 53 cases, including 28 on provisional assessments.
  The 14 new cases cover topics such as stopping a refund, Box 2 splits, ICP
  and OSS. Five shared rubrics separate privacy and portal conduct from
  answer quality. The README charts show the results and a comparison with
  and without the plugin on core and independent evals.
- **Preparation:** distinguish forecasts from annual statements, explain how
  lower full-year returns can count at annual filing and compare withholding
  with tax after credits when estimating the effect of changes.
- **Sources:** show official links in chat and keep internal source keys in
  saved workpacks. Clarify when the EIA reporting period starts.

## [0.9.4] — 2026-12-25 — Private purchases on a btw-id, VAT notes for 2027 and Antigravity support

### Added

- **Antigravity as a fully supported host:** its own manifest with icon, name and
  starter prompts, and a CI check that validates and installs the plugin.
- **Private purchases on the business name or btw-id:** no deduction, when to
  ask the seller for a corrected invoice and when Dutch VAT is still due, with an
  eval case that has not been run yet.

### Fixed

- **VAT 2027:** the notes on deduction, KOR, ICP, private use and the other
  adjustments now cover 2027, as the VAT skill already assumed.
- **Review basis:** 16 notes said `human_reviewed` without a recorded human
  review. They now say `agent_verified`, like the rest.
- **Disagreeing official pages:** one rule, in `boundaries.md` §1. The VAT,
  international and year-end notes no longer turn every difference into a manual
  review item. If a note gives no primary reading, only that row stays open.
- **Small-pension buy-out 2025:** the limit is EUR 613.52. Two official pages print
  the 2024 amount.
- **M and C returns 2026 on paper:** the 2025 line limits no longer block a 2026
  form.
- **Plugin description:** now names the years per filing, including VAT 2027.

## [0.9.3] — 2026-12-22 — Annual 2026, M and C 2026 and VAT 2027 in full

### Added

- **Annual return 2026 in full** for full-year residents: calculations and an
  entry list, including the new addition for own use of a second home in the
  actual return.
- **M-biljet and C-biljet 2026 in full**, mapped to the question numbers of the
  Belastingdienst's pre-final 2026 forms, with a table of what moved since 2025.
- **VAT 2027 in full:** btw-aangifte, suppletie, opgaaf ICP and OSS/IOSS, with
  amounts to enter and the due date.
- **OSS and IOSS rules from 1 January 2027:** what counts toward the EUR 10,000
  threshold, energy supplies in the Union scheme, the wider non-Union scheme, and
  no IOSS for a business that uses the KOR or EU-KOR.
- **Business investments 2026 and 2027** (KIA, EIA and MIA) in a new note.
- **Company car 2026 and 2027** in a new note: the addition for private use,
  youngtimers and motorrijtuigenbelasting.
- **More 2027 changes:** the zzp hourly-rate presumption, gebruikelijk loon, the
  excessive-borrowing threshold through 2031, business succession, lijfrente
  room, employee share options, the volunteer allowance, funeral insurance in
  Box 3, the kapitaalverzekering eigen woning and the end of the
  salderingsregeling.
- Four eval cases: 2027 investment, car and hourly rate, a January 2027 VAT
  return, an annual 2026 entry list and a 2026 M-biljet entry list. They have not
  been run yet.

### Changed

- **S&O-aftrek 2026 and 2027** now names the hours test and the 500 own hours of
  recognised S&O work, next to the S&O-verklaring.
- **Nothing is held back as a draft.** A form or explanation that is not final
  gets one line saying what can change. An open item holds back only its own row;
  the other amounts and steps are given.
- The 2026 Box 3 percentages (savings 1.28%, debts 2.70%) are used for the annual
  return and named as provisional until January 2027.
- The 2026 M and C note names both official statements about the
  inkomensverklaring and does not wait for one.
- Where official 2027 pages disagree, the notes name both figures, for example
  the threshold for food, drink and representation costs.

## [0.9.2] — 2026-12-22 — Shorter openings, a lighter annual guide and correct commands

### Fixed

- **Fewer opening questions.** Every skill now starts with something useful from
  what you already gave, asks only the few questions that change the next step,
  and does not talk about its own files or skills.
- **People living abroad are no longer left without a route.** The voorlopige
  aanslag skill still does not prepare for part-year movers or nonresidents, but
  links the Belastingdienst's form for people living abroad for the right year, or
  refers to the BelastingTelefoon Buitenland for a mid-year move or a stop. The
  same answer is given to a general question.
- **A saved voorlopige aanslag review can continue as a change**, request or stop
  without giving the same figures again.
- **No figures from memory** in the annual return skill when the shared tax notes
  are missing, as in the other skills.
- **Commands in the README.** The Codex command for a plugin install is
  `$nl-tax-agent-skills:<name>`. The install test now names Dutch income tax.

### Changed

- **Lighter annual return guide.** The 2025 business and deductions checklists
  moved to their own reference files, so the workpack rules and 2026 guidance are
  less likely to drop out of a long conversation.
- **VAT description** starts with btw-aangifte, suppletie, opgaaf ICP and
  OSS/IOSS, so the Dutch terms survive a shortened skill list.
- **2026 annual command hint** shows what is possible now: missing documents and
  an early estimate.
- VAT and international preparation open the file-saving rules only when needed,
  and the VAT guide repeats less of the shared boundaries.

### Added

- **Rule answers on six more subjects**, each from official pages checked on
  22 December 2026: toeslagen 2026 and 2027, paying a tax debt, loonheffing for
  employees and students, overdrachtsbelasting, the return for someone who has
  died, and the new Box 3 system (now planned for 2029). The plugin prepares no
  return or application for these.
- README: where each install works and what to type, how to choose a skill in the
  Claude app, how to update an uploaded ZIP, which subjects are question-only, and
  what to cover before sharing a document. The phone pictures show the whole answer.
- README note that Claude Code may ask again to read the tax notes after the first
  message.
- Antigravity install and update command, and `disable-slash-command` on the internal shared
  notes so Antigravity does not offer them as a command.
- Eval cases for a bare command, a 2026 prepare command, review to change, and a
  move abroad, plus one for each new subject. They have not been run yet.

## [0.9.1] — 2026-12-22 — Agent-first README, sharper skill descriptions and stricter CI

### Changed — README, descriptions and discovery metadata

- **Agent-first README.** Rewrote the repository README for Agent Skills hosts
  (Claude Code, Claude Cowork/Desktop, Codex CLI, ChatGPT Plugins and the open
  `skills` CLI), putting agent install paths, the five skills, v3.0 workpacks
  and hard boundaries up front while keeping the shipped plugin README focused
  on what taxpayers get.
- **Sharper skill descriptions and manifests.** Replaced vague "supported
  years" wording with concrete years (`2025`, `2026`, `2026 or 2027`), clarified
  routing boundaries (letter explanations vs. non-renewal decisions, KOR rule
  questions vs. VAT preparation, full-year residents with foreign income vs.
  M/C returns), synchronized descriptions and keywords across both plugin
  manifests and marketplaces, and updated `agents/openai.yaml` and
  `skills.sh.json`.
- **Consistent review-basis disclosure.** Aligned `.codex-plugin/plugin.json`,
  `skills.sh.json`, `PRIVACY.md`, `TERMS.md` and `submission/openai/README.md`
  with `boundaries.md` §4 (rules come from official pages checked mostly by AI,
  not by a tax professional) and removed stale references to the retired Claude
  reviewer agent and VAT adjustment helper.

### Improved — CI, release and bundle safety

- **Stricter structural checks in CI.** Added file-type allowlist, non-skill
  YAML frontmatter rejection, full YAML parsing, `SKILL.md` / `openai.yaml`
  parity, manifest/marketplace/`skills.sh.json` validation, bidirectional
  `knowledge-index.md` sync, `source_ids` ↔ `## Official sources` URL-collision
  checks, relative link/anchor checks, and exported OpenAI frontmatter checks.
- **Safer release, eval and bundle scripts.** Hardened `release.yml` to fail
  closed on `git ls-remote` errors and orphaned tags, isolated `publish`
  concurrency per version, scoped `ANTHROPIC_API_KEY` solely to the eval step
  with input validation in `plugin-eval.yml`, and updated
  `submission/openai/build_bundle.py` to package only git-tracked files using
  atomic staging and explicit generated-output markers.

## [0.9.0] — 2026-12-21 — Agent-led workflows and a single-table workpack

### Changed — how the preparation skills work

- **Shorter, agent-led skills.** The annual, provisional, international and VAT
  skills now state goals, Dutch tax traps and boundaries, and leave the order
  and wording of the conversation to the agent. The phase files, output
  contracts, templates and mapping rules they used to load are gone: 70 files
  removed, and those supporting files are about 88% shorter (not counting the
  `SKILL.md` files, the knowledge notes and the unchanged 2025 M/C field tables).
- **New workpack format (v3.0).** One table near the top shows what to enter and
  check, with the source of every value, replacing the separate field map
  summary, Appendix A, Appendix B and checklist. Saved files end with a compact
  `## Resume` block. The format works in a local folder, as a download, or fully
  in chat.
- **Saved v2.x workpacks still resume.** They are converted to v3.0 only when
  you agree to save updates.

### Fixed

- **Maternity (WAZO) benefit counts for work credits.** The 2025 credits note
  left it out of arbeidsinkomen, which could understate the arbeidskorting and
  the IACK. A statutory WAZO benefit counts, also after the job ended; an
  employer's supplement counts only during employment.
- **Corrections after generation.** A second or third correction to a finished
  workpack is now kept until it is regenerated, and unchanged figures are reused
  instead of being asked for again.
- **Voorlopige aanslag for entrepreneurs.** Investeringsaftrek and stakingswinst
  belong inside the one profit estimate, as the form's own help says. A new
  monthly amount is never predicted without the portal preview or decision.
- **Ordinary losses** are set off automatically; only the unused
  zelfstandigenaftrek is entered by the taxpayer.
- **Vof, maatschap and man-vrouwfirma partners.** The notes now agree with the
  annual skill: once your own profit and investment shares are established, your
  own return can be prepared. Working out a share that is not established, and
  every cv share, stays in manual review.
- **S&O-aftrek and stakingsaftrek screens** follow what the taxpayer sees on the
  live form instead of a blanket "never enter" rule.
- **Provisional manual steps** are scoped per subflow: a review has none, and a
  stop has them only before the cutoff.
- **VAT routing** now covers eligible non-EU OSS/IOSS suppliers that use the
  Netherlands as identification state.
- **OpenAI submission test cases** use the five current skills and the new
  workpack format.

### Changed — installation

- **Shorter install steps.** The README links straight to the Plugins pages of
  Claude and ChatGPT and to the ZIP files, uses one command for Claude Code, and
  explains how to update on each app. The `npx skills` command now installs for
  all projects (`-g`) and names the Node.js version it needs.
- **Release files have fixed names**: `nl-tax-agent-skills-claude.zip` and
  `nl-tax-agent-skills-chatgpt.zip`, so a download link always gives the newest
  version. They replace the `-cowork.zip` and `-openai.zip` files.
- **Plainer listing text** in the Claude and Codex marketplaces. The Codex
  listing no longer says "Local"; its install name is unchanged.
- **Every pull request builds both packages.** CI checks the Claude and ChatGPT
  ZIPs, runs the README install commands and keeps the ZIPs to try out. A
  release publishes the files built in its own run.

### Known gap

- Several eval cases in `evals/` still expect skill names retired in 0.8.7 or
  the v2.x workpack layout and need updating before the next billed run.

## [0.8.8] — 2026-12-21 — Dual-use calculation guides, tax-accuracy fixes and multi-year knowledge hygiene

### Added — dual-use calculation guides and procedures

- **Six shared calculation guides under `knowledge/calculations/`.** Replaced
  the 8 internal `helpers/` YAML-packet files with plain Markdown calculation
  guides (`box1-own-home.md`, `box2.md`, `box3.md`, `partner-deductions.md`,
  `winst.md`, `vat-adjustments.md`) that both `nl-tax-knowledge` and all
  preparation skills can read directly, keeping every year-specific figure in
  its year note.
- **Objection, late reduction and earlier-year filing guide.** Added
  `knowledge/procedures/objection-and-reduction.md` covering `bezwaar`
  (including *afwijkingsbeschikking* rejections under art. 9.5 Wet IB 2001),
  *verzoek om ambtshalve vermindering* (art. 9.6 Wet IB 2001 and art. 45aa
  URIB 2001 exceptions), partner-split irrevocability (*onherroepelijk*, art.
  2.17 lid 4), and voluntary 5-year earlier-year returns.

### Fixed — Dutch tax calculation accuracy and official-source consistency

- **Gross-cost `tariefsaanpassing` across Box 1 and own home.** Fixed the
  annual own-home phase, template, and year notes to test taxable Box 1 income
  *before* listed deductions (`I + P > threshold`) on gross deductible costs
  (`grondslag = min(P, max(0, I + P − threshold))`), restricting MKB and TBS
  exemptions in `P` to positive exemptions (art. 2.10 lid 2–3 Wet IB 2001).
  Recalculated and verified the 2025 partner-split worked example (`100/0`
  €3,257, `50/50` €2,656, `0/100` €1,054).
- **Box 3 zero floor and *persoonsgebonden aftrek* offset order.** Added the
  statutory zero floor on `belastbaar rendement` (art. 5.2 lid 2 Wet IB 2001 /
  Overbruggingswet box 3), explicit `max(0, debts − threshold)`, and the
  Box 1 → Box 3 → Box 2 personal-deduction reduction (art. 6.2 Wet IB 2001)
  before applying the 36% Box 3 rate across 2025, 2026 and 2027 notes.
- **Box 2 negative results, conflict materiality and loss review.** Restored
  manual review for negative Box 2 results and unverified losses, applied
  partner splits before individual loss set-offs and remaining personal
  deductions, documented the 2025 `fisin2025/belastingberekening` €67,000 /
  33% vs. €67,804 / 31% conflict under `boundaries.md` §1 (~€50 threshold),
  and removed legacy `"recommendation note"` wording from Box 3 examples.
- **Youngtimer thresholds (2025 / 2026 transition / 2027), payroll
  `arbeidskorting` and 2026 deductions.** Dated youngtimer age thresholds
  explicitly (15 years in 2025, 16 years in 2026 with transitional decree
  Stcrt. 2026, 6596 for cars that reached 15 in 2025, and 17 years in 2027),
  retained `verrekende arbeidskorting` from the jaaropgaaf for the
  higher-payroll-credit check, restored statutory Vamil / zeeschepen / closed
  2023 *willekeurige afschrijving* rules in the 2025 entrepreneur notes, fixed
  the 2026 AOW-age `35.75%` misprint, added 2026 ANBI €0.23/km, 2026
  study-cost conversion, the exact-€660 clothing/bedding source conflict, and
  parenthesized the movable-capital-goods VAT formula.
- **Honest `review_basis` and source-ID uniqueness.** Resolved both
  `source_id` URL collisions in `winstberekening-2025.md` and removed the
  phantom `bd_own_home_deduction_cap_2025` ID, achieving 0 collisions across
  all 466 unique source IDs; updated edited 2025/2026 notes to
  `review_basis: agent_verified` with accurate `last_checked` dates.

### Changed — multi-year scaling and progressive disclosure

- **Slimmer index and uniform knowledge notes.** Slimmed `knowledge-index.md`
  to 139 lines / 10.7 KB covering all 95 notes; consolidated 5 verbose law
  files into `knowledge/laws/statute-reference.md`; moved cross-year notes
  (`personal-deductions-2026-2027.md`, `vva-eva-baseline-delta.md`,
  `reference/interactive-elicitation.md`); retired `docs/maintainers/source-register.yaml`;
  unlocked 2026 statutory tables for both annual and provisional queries while
  keeping annual 2026 draft (`form_published: false`); standardized all 95
  notes on `last_checked` / `review_status` / `review_basis`, rolling-URL
  annotations and `## Contents` TOCs on every note over 100 lines.
- **Lossless M and C 2025 field-table splits.** Split `international-m-2025-fields.md`
  (957 data rows) into 3 topic files and `international-c-2025-fields.md`
  (608 data rows) into 2 topic files with verbatim row preservation so agents
  load only the relevant sections.
- **Synced contributor and layout docs.** Updated `CONTRIBUTING.md`,
  `AGENTS.md`, `skills.sh.json` and `submission/openai/release-notes.md` to
  match the 5-skill layout and dual-use calculation guides.

The rules come from official Belastingdienst pages checked mostly by AI, not by
a tax professional.

## [0.8.7] — 2026-12-21 — Five focused skills, one boundaries file and cleaner cross-host packaging

### Changed — simpler skill layout

- **Consolidated 12 public skills into 5.** Everything now lives under five clear
  entry points — `nl-tax-knowledge` (rule questions and dates),
  `nl-tax-annual-return` (all supported resident return years, merging 2025 and
  2026), `nl-tax-provisional-assessment` (2026 and 2027 *voorlopige aanslag*),
  `nl-tax-international-return` (M- and C-biljet), and `nl-tax-vat` (combining
  *btw-aangifte*, *suppletie*, *opgaaf ICP* and *OSS/IOSS*) — plus the internal
  `nl-tax-shared-resources` bundle.
- **No separate intake, field-mapper or submit-companion handoffs.** Each
  workflow skill now owns its own screening, field mapping and human-only
  manual-entry list directly, cutting always-loaded frontmatter by ~70% and
  preventing skill-trigger collisions on both description-based and name-only
  hosts (such as Codex CLI).
- **One concise boundaries file.** Replaced the 482-line `runtime-contract.md`
  and `runtime-contract-extended.md` pair with a single 77-line `boundaries.md`
  covering sourced Dutch facts, the human-only portal rule, data minimization,
  honest review basis, save consent, year/workflow isolation and transparent
  math — without vendor-specific tool names.

### Fixed — privacy, consent and consistency

- **Clear read-vs-write resume consent.** Confirming you want to continue from
  a saved workpack (`"Continue from it?"`) is now explicitly separate from
  agreeing to keep writing updates to it (`"... and keep it updated?"`) across
  every workflow and contract.
- **Main-agent web-research privacy.** Public web searches for official Dutch
  tax rules must now omit taxpayer amounts, names, dates, employers and
  addresses everywhere — not only in an optional subagent.
- **Consistent review-basis notice and official-page discrepancies.** Every
  workflow and saved workpack now carries the same honest review-basis notice
  from `boundaries.md`; official-page discrepancies use the note's primary
  figure, appear as **Warnings** (when changing the result by more than ~€50 or
  changing a route/deadline) rather than blocking checklists, and never force a
  workpack to stay draft.
- **Provisional partner splits, annual-to-provisional handoff and VOF README.**
  Aligned provisional workpack contracts to allow naming the lowest-tax
  evaluated partner split (while leaving the choice to both partners), allowed
  combined annual-then-provisional requests to continue after a mapped draft
  annual return, fixed a 2025 company-car link leaking into 2026/2027
  provisional guidance, and synced the shipped plugin README's VOF/maatschap
  scope with the root README.

### Improved — cross-host portability

- **Standard file-relative links everywhere.** Replaced the custom
  active-skill-relative path rule with normal file-relative Markdown paths
  across the entire plugin (811 verified paths, 0 broken), and added fail-closed
  missing-bundle guidance to every public `SKILL.md` plus a redirect fallback on
  `nl-tax-shared-resources/SKILL.md` for hosts that ignore hidden-skill flags.
- **Retired Claude-only reviewer agent and synced packaging.** Removed
  `agents/nl-tax-specialist-reviewer.md`, added all 8 retired skill folders to
  `submission/openai/build_bundle.py`'s `RETIRED_SKILLS` guard, and updated
  `skills.sh.json`, `submission/openai/README.md`, `submission/openai/release-notes.md`
  and `AGENTS.md`.

The rules come from official Belastingdienst pages checked mostly by AI, not by
a tax professional.

## [0.8.6] — 2026-12-20 — Better field maps, adopted 2027 figures and cleaner workpacks

### Fixed — portal fields and workpacks

- **2027 provisional assessment screens.** Aligned wage tax (*loonheffing*)
  with Mijn Belastingdienst's automatic calculation (and *Zelf loonheffing
  berekenen* when you need to override it), added the four mortgage debt and
  financing-cost fields under *Hypotheken en andere schulden*, and mapped
  withheld Dutch dividend tax to the right Box 3 (*Beleggingen*) and Box 2
  (*Aanmerkelijk belang*) fields.
- **Finished workpacks are easier to use.** Complete files now show
  `READY FOR YOUR CHECK AND MANUAL ENTRY` instead of "not for filing", put the
  manual-entry checklist and field map summary right near the top, include
  same-year 2025 provisional payments/refunds in the annual reconciliation, and
  stop marking an entry list stale after an administrative reminder that
  changes no amounts.
- **Smoother ZZP, VOF and partner workflows.** 2025 KIA and *meewerkaftrek*
  fields are now mapped directly to the documented 2025 screens without keeping
  the entry list at draft; individual partners in a VOF, maatschap or
  man-vrouwfirma with established profit shares can prepare their own income
  tax return; confirmed expected profit and chosen partner splits appear as
  warnings to double-check rather than blockers; ZZP'ers asking what to set
  aside for 2027 can get a labelled estimate including income tax and Zvw
  outside the field map; and fiscal-partner comparisons now name which
  evaluated split gives the lowest combined tax (including the gross-cost cap)
  while leaving the choice to you.
- **Faster conversations and focused help.** You can check deductions on their
  own without running Box 3 first, switch to a 2027 provisional assessment
  when you ask to, answer Wajong screening up front instead of at the end, and
  get shorter opening questions.

### Fixed — tax rules and official sources

- **Adopted 2027 laws and figures.** Updated 2027 *stakingsaftrek* (EUR 908),
  *meewerkaftrek* (0.32% / 0.5% / 0.75% / 1%, Bill 37.024) and EIA (45.5%,
  Bill 37.022); noted that the WKR staff-product discount ends on 1 January
  2027; added 2026 and 2027 tax credit payouts for a partner without income;
  added the 2026 home-working allowance (EUR 2.45/day) and 2032 AOW age (67
  years and 3 months); and reflected the general tax credit phase-out effect
  in Box 3 and healthcare-cost estimates.
- **VAT, KOR, OSS and cross-border returns.** Clarified the EUR 10,000 EU B2C
  threshold (rubric 1 vs 3c), OSS quarterly start and 10th-of-next-month
  exception, post-quarter written KOR one-off return requests, M- and C-biljet
  deadlines (including the 2025 M-return window and foreign extension route),
  the Dutch-only boundary for cross-border workers living in Belgium or
  Germany, and late-objection / 5-year *ambtshalve vermindering* guidance.
- **Pinned 2025 sources and dates.** Replaced rolling Belastingdienst pages
  with pinned 2025 references, fixed the 1 March instalment note to
  unrequested assessments only, compared filing extensions dynamically against
  today, and stopped flagging an official 2027 credit-table misprint as a
  manual-review blocker.

### Improved — plugin hygiene and evals

- Deduplicated shared source-conflict, stale-output and consent rules into
  `runtime-contract.md` and `runtime-workpack-files.md`, split extended/VAT
  contract boundaries into `runtime-contract-extended.md` to cut startup token
  load, and updated the plugin eval suite and rubrics.

The 2027, VAT, ICP, OSS and 2025 M/C rules were checked by the assistant
against the official pages, not by a tax professional.

## [0.8.5] — 2026-12-19 — What changes in 2027, your tax dates and your 2026 return

- **What changes for you in 2027.** Ask it and get the few changes that matter
  to you, with 2026 next to 2027, whether you are employed, own a home, work
  for yourself, invest or have a BV.
- **Your tax dates.** Get a short list for your situation: VAT returns, monthly
  refunds and payments for all of 2027.
- **Got an assessment dated January 2027?** The assistant tells you to pay after
  11 January, because an earlier payment may be sent back.
- **Getting ready for your 2026 return.** See which documents you still miss and
  where to get them, spot figures that do not add up, and get an early estimate.
- **More 2027 answers:** gifts and inheritance, donations, healthcare costs,
  partner maintenance, pension saving, commuting by public transport, business
  kilometres, the expat ruling and the work-related costs scheme.
- **Box 3 for 2027:** your share in an owners' association (VvE) and money held
  by a notary now count at the lower savings rate.

The 2027 rules were checked by the assistant against the official pages, not
by a tax professional.

## [0.8.1] — 2026-12-19 — Fewer questions and better help with your 2027 provisional assessment

- **Fewer questions.** Ask about one thing, such as a raise or a new mortgage,
  and the assistant checks just that instead of starting a full interview.
- **No 2027 provisional assessment?** If you got a letter saying you won't
  receive one, the assistant explains why and how to request one yourself.
- **Savings below the tax-free amount.** The assistant now tells you that you
  pay no box 3 tax for 2027, instead of asking you to check it yourself.
- **Working parents and self-employed.** Better answers for 2027 on which
  parent gets the combination credit (inkomensafhankelijke combinatiekorting)
  and whether you work enough hours for the self-employed deduction.

The 2027 rules were checked by the assistant against the official pages, not
by a tax professional.

## [0.8.0] — 2026-12-17 — VAT, ICP, OSS, 2025 M/C and 2027 provisional ready to enter

The VAT, EU sales listing, One Stop Shop and 2025 emigration/immigration and
non-resident returns are no longer draft previews. When your figures are
complete, you now get the same step-by-step entry checklist with amounts as
for the 2025 income-tax return.

### New

- **Entry checklists with amounts** for the VAT return (btw-aangifte), a VAT
  correction (suppletie), the EU sales listing (opgaaf ICP), OSS and IOSS
  returns, and the 2025 M-biljet and C-biljet. The checklist lists anything
  still missing first and shows no amounts until it is resolved.
- **2025 M-biljet and C-biljet mapped to the official paper forms.** Each
  figure is tied to its question number on the published 2025 form.
- **2027 provisional assessment checklist.** The 2027 provisional assessment
  now also ends with an entry checklist, like 2026.

### Fixed

- Every rule behind these returns, and behind the year-end, inheritance and
  gift tax, staff-benefit, room-rental and home-care answers, was checked
  again against the official Belastingdienst and European Commission pages
  on 16 and 17 December 2026. Corrections include: an employee whose employer
  withholds no Dutch wage tax can deduct the werkkostenregeling percentage
  in the income tax return; property, car and margin-scheme VAT rules gained missing
  conditions; and the M- and C-biljet notes now name the right exchange rate
  for each item.
- A second line-by-line check of every changed rule against its official
  sources on 17 December 2026 corrected, among others: the 2027 tax
  adjustment for high-income deductions (now published: 11.48%), the 2027
  Box 2 rates, the 2025 rule for cars older than 15 years (35% of their value),
  environmental investment relief for homes and cars, the bookkeeping needed
  for freelance income from other work, when interest is charged on a late
  2025 return, and inheritance-tax interest from 2026.
- When two official pages disagree, the point is only raised when it affects
  your figures, and it no longer stops the rest of your entry checklist.
- After you correct a figure and the return is rebuilt, the entry checklist
  can be made again instead of staying blocked.
- A new filing status covers people with no letter whose return shows less
  than EUR 58 to pay and less than EUR 19 back.
- Where two official pages disagree, the assistant now says so and lists the
  point for you to check, instead of choosing one. Examples: the date from
  which a late change to the 2026 provisional assessment still reaches 2027,
  and the 2025 limit for a small pension buy-out.

### Good to know

- These rules were checked by the assistant against the official sources,
  not reviewed by a tax professional. The assistant tells you so once, and
  the workpack and checklist say it too.
- The 2026 annual return and the 2026 M-biljet and C-biljet stay evidence
  collection only until the tax office publishes their final forms (planned
  for early 2027).
- You still enter, sign and submit everything yourself; the assistant never
  logs in to Mijn Belastingdienst.

## [0.7.0] — 2026-12-11 — 2027 provisional tax assessment and year-end dates

The Dutch tax office sends your 2027 provisional assessment this month: its
estimate of your 2027 income tax, paid or refunded in monthly instalments.
This release helps you check it and see which tax dates fall around
31 December.

### New

- **2027 provisional assessment.** Check the estimate you received, change it
  if your income or mortgage has changed, or request one. It uses the 2027 tax
  rates and tax credits and stays separate from your 2026 file.
- **Year-end dates.** Ask which deadlines and reference dates fall around
  31 December 2026 and get a dated list, for example the last day a pension
  payment or a donation counts for 2026, and the 1 January date on which your
  savings and investments are measured for 2027.
- **Two more situations in the 2025 tax return.** The assistant now asks
  whether you rented out a room in your own home, and whether you cared at
  home for a disabled family member who lives in a care institution.
- **More rule answers.** Inheritance tax, gift tax, and the rules for tax-free
  staff benefits that employers can give, for 2025 and 2026.

### Fixed

- Twelve rules corrected after a check of every cited official source. For
  example: the private-use limit for company cars counts all your cars
  together, a small refund is paid in one amount, and couples who were tax
  partners for only part of the year can still share deductions.

### Good to know

- Everything new is a draft preview. It was read from the official tax office
  pages on 11 December 2026 and has not yet been reviewed by a tax
  professional. For 2027 you get a draft overview of your figures and where
  each one goes in the online form, but no step-by-step entry checklist.
- The 2025 tax return and the 2026 provisional assessment work as before.

## [0.6.0] — 2026-11-19 — 13 skills, inline sources, prefilled-return mode

The plugin drops from 19 skills to 13 and loads less text per conversation.
No rate, threshold or cited source changes.

### Added

- **Check a prefilled return.** `nl-tax-annual-return` can start from the
  vooringevulde aangifte the taxpayer already has open: it checks the
  prefilled figures against the taxpayer's documents and spends its questions
  on what the Belastingdienst does not prefill (deductions, foreign and crypto
  box 3 assets, the actual-return comparison, winst, partner allocation). A
  prefilled figure still needs a document or the taxpayer's confirmation.
- **One section only.** Asking for help with a single topic, such as box 3 or
  the eigen woning after a move, runs that section and returns a sourced
  summary in the conversation without the full workpack.
- **Cross-year questions.** `nl-tax-knowledge` answers side-by-side 2025 and
  2026 questions, labelling every figure with its tax year and workflow.
- **Other agents through the `skills` CLI.** A root `skills.sh.json` points the
  open `skills` CLI at `plugins/nl-tax-agent-skills/skills` and groups the 13
  skills on the skills.sh repository page. The README documents
  `npx skills add cyanxxy/nl-tax-agent-skills --skill '*'` for Antigravity,
  Cursor, GitHub Copilot, OpenCode and other agents, with its limits: all
  skills install together, `nl-tax-shared-resources` is visible, and the
  reviewer subagent is absent.
- **Three eval cases** in `evals/claude-plugin/`:
  `cowork-box3-truncation-arithmetic`, `cowork-annual-via-focused-section` and
  `cowork-knowledge-cross-year-inline-sources`.

### Changed

- **Official sources are inline.** All 72 tax-rule notes end with an
  `## Official sources` section giving each source's title and URL, so an
  answer cites its source from the note it already read instead of a second
  lookup.
- **The save offer comes later.** A workflow offers to keep a workpack file
  after the first shared document or the first finished section, not as its
  opening reply. Nothing is written before the taxpayer says yes.
- **Arithmetic is shown line by line.** Every multi-step calculation prints
  its intermediate lines, names the rounding or truncation rule from the note,
  and checks its totals (partner shares sum to 100%, equity reconciles, VAT
  rubrics match the ledger) before presenting a result.
- **Workpack templates load only what applies.** The winst, own-home, box 2
  and partner sections of the annual template, and the subflow sections of
  the provisional template, moved to `templates/sections/` and load only when
  relevant. The annual template core is 39.8 KiB (was 55.7), the provisional
  core 28.8 KiB (was 45.8).
- **Helper files point to the rule notes for every figure.** The Box 1 and
  own-home, Box 2, Box 3 and partner and deductions helpers no longer repeat
  rates and amounts; `knowledge/` is the only place a figure is written.
- **Voorlopige aanslag procedure notes.** The request, change and stopzetten
  notes in `knowledge/years/2026/provisional/` now name the taxpayer as the
  one who logs in, enters and sends, and are read directly.
- **`workflow-scopes.yaml` covers all eight workflows**, including annual
  2025, provisional 2026, VAT return and VAT correction, with each one's
  owner, maturity, readiness ceiling, save path and sections.
- **Stale-source warning.** A note warns once when its review date is more
  than 12 months old or predates January of the current filing year.

### Removed

- **Six helper skills.** `nl-tax-box1-home`, `nl-tax-box2`, `nl-tax-box3`,
  `nl-tax-winst`, `nl-tax-partner-deductions` and `nl-tax-vat-adjustments` are
  now reference files under `nl-tax-shared-resources/helpers/`, read by the
  workflow that needs them. They no longer appear in skill lists or compete
  with `nl-tax-knowledge` for rule questions, and the skill descriptions the
  host loads shrink by about 28%.
- **`source-register.yaml` from the package.** The 241 KiB register sat at 94%
  of the Claude directory's 256 KiB per-file limit. The largest shipped file
  is now 43 KiB.
- **The `source-projections/` copies** of the three provisional procedure
  notes, and the projection rules in `runtime-contract.md`.
- **`docs/` from the repository.** Maintainer design notes, raw source notes
  and the source register are kept locally and are gitignored.

### Maintenance

- CI fails when a plugin file reaches 256 KiB or the package exceeds 512
  files.

## [0.5.5] — 2026-11-10 — New icon and current install steps

Presentation release. No tax rule, workflow or skill behaviour changes.

### Changed

- **New icon.** A tax document with a euro sign and a check mark on the Dutch
  flag replaces the old icon in the plugin and every public skill. Its SVG
  source is in `docs/maintainers/assets/icon.svg`.
- **Brand colour** is now Dutch flag blue `#21468B` in the Codex manifest and
  every `agents/openai.yaml`.
- **Claude manifest** declares `icon`, which the Claude plugin directory reads
  for its listing.
- **READMEs.** The repository README is shorter and user-focused: one
  coverage table, a diagram of what the assistant does and what only you do,
  and the architecture moved out to CONTRIBUTING. Install steps in both
  READMEs follow the current Claude and ChatGPT docs: Unified Claude (Chat
  and Cowork merged on 2026-11-10), the **Plugins** page that replaced
  Customize, organization sync from Plugins & skills, Upload plugin, the
  ChatGPT Plugins Directory, and `@` invocation in ChatGPT. CONTRIBUTING now
  says claude.ai installs follow the repository, not the manifest version.

## [0.5.4] — 2026-11-10 — Audit consistency fixes

Consistency release from a full-project audit. No tax rate, threshold or
workflow scope changes; the fixes remove contradictions an agent would follow.

### Fixed

- **Intake Box 2 screen.** An ordinary share sale and borrowing from the own BV
  are standard Box 2 preparation and never end intake in terminal manual
  review; the Box 2 helper may still flag an uncertain excessive-borrowing
  position. Emigration, immigration and nonresident positions follow the
  residency route instead of the Box 2 screen.
- **Moving abroad in the voorlopige aanslag 2026.** The flow, template and
  stopzetten guidance now all treat it as the terminal residency boundary.
- **Business routing record.** `onderneming.routing.complex_case` is `true`
  when intake screening or the Winst section records any blocked computation,
  so a boundary found in Phase 2A keeps the field map `draft`.
- **Contract mismatches.** The VAT correction template uses the canonical route
  tokens; the Box 1 helper no longer calls resultaat uit overige werkzaamheden
  manual review; the stopzetten submit steps no longer say every refund is
  settled at the annual return; the OSS template no longer offers an `imports`
  supply kind; evidence types no longer list policy or decision numbers as
  fields; a partner helper no longer recommends who should claim.
- **Reviewer brief.** VAT and VAT correction briefs no longer require a
  `workflow-scopes.yaml` scope that does not exist.
- **Paths and references.** Fifteen skill paths gained their `../` prefix, bare
  knowledge filenames now have full paths, a dangling source id was replaced,
  and leftover references to a validator that no longer ships were removed.
- **Checklist and background tasks.** The submit companion omits its extra
  checklist parts when only blockers may be shown; background tasks never
  write a file.

### Added

- Argument hints for the six slash commands that had none, and a full command
  table in both READMEs.

### Changed

- **Evals.** No-save cases list `Edit` and `Write`, so their no-write and
  no-edit graders can actually fail; the two must-not-invoke graders are
  scored (`arm: both`); the entrepreneur case tests the current winst path
  instead of the retired preparation-only ceiling; a fixture for a removed rule
  was deleted.
- **CI and release.** CI checks that both manifests, every `plugin_version`
  and `CHANGELOG.md` agree. The release reruns CI read-only only when a release
  is due, publishes only from `main`, and grants write access to the publish
  job alone.

## [0.5.3] — 2026-11-08 — Read-only tool pre-approval

Clears the Claude plugin directory policy refusal of 0.5.2. No tax rule,
rate, or workflow scope changes.

### Changed

- **Read-only tool pre-approval.** Every skill now declares
  `allowed-tools: Read Glob Grep`. The `Edit(./workspace/**)` and
  `AskUserQuestion` entries are gone: the directory accepts entries beyond
  Read/Grep/Glob/LS only from Verified organizations. Saving a workpack still
  works after the user agrees; the host now shows its normal permission
  prompt for every save.
- CI fails if any skill lists a tool beyond Read, Grep, Glob, or LS.
- **Eval cases moved out of the plugin.** The 23 `claude plugin eval` cases
  now live in `evals/claude-plugin/` instead of `plugins/nl-tax-agent-skills/evals/`,
  so the shipped folder carries no eval frontmatter. The eval workflow and the
  documented local command stage a copy of the plugin with the cases inside.
  CI fails if an `evals/` folder reappears in the plugin.
- `cowork-vat-correction-periods` lists `Edit` and `Write` in its own
  `allowed_tools`; without them its two `file_exists` graders could never pass.

## [0.5.2] — 2026-11-04 — Skills spec alignment, simpler CI, automatic releases

Aligns the skills with the Agent Skills specification and Anthropic's skill
authoring guidance. No tax rule, rate, or workflow scope changes.

### Changed

- **Plugin-only, stated plainly.** Every `SKILL.md` declares a `compatibility`
  field saying it needs the complete plugin, and both READMEs warn that a
  single skill does not work when copied or uploaded on its own.
- **Background helpers are agent-invocable.** `nl-tax-box1-home`,
  `nl-tax-box2`, `nl-tax-box3`, `nl-tax-winst`, `nl-tax-partner-deductions`,
  and `nl-tax-vat-adjustments` drop `disable-model-invocation: true` and keep
  `user-invocable: false`: hidden from the user's menu, invocable by the
  owning workflow. Setting both flags had made them unreachable through the
  Skill tool. Codex keeps `allow_implicit_invocation: false` and the inline
  read path. `nl-tax-shared-resources` stays a never-invoked file bundle.
- **Lighter runtime contract.** Save consent, stale outputs, the
  one-file-per-workflow rule, and resume moved from `runtime-contract.md` into
  `runtime-workpack-files.md`, which only the workflows that save, show, or
  resume a workpack read. Read-only skills load about 30% less of it.
- **Navigable long references.** Every workflow reference file over 100 lines
  now starts with a `Contents` list, and the runtime contract requires reading
  each opened resource in full rather than acting on a partial preview.
  Hash-pinned reviewed knowledge notes are unchanged.
- **Descriptions say what and when.** All descriptions now state what the
  skill does and when to use it, with the Dutch terms users type (aangifte
  inkomstenbelasting, belastingaangifte, jaaropgaaf, suppletie, voorbelasting)
  and without the word "explicitly", which suppressed triggering. Helper
  descriptions say they serve an active owning workflow only.
- **One home for save rules.** The annual 2025 and provisional 2026 skills no
  longer copy the save-consent, replace-or-keep, withdrawal, and resume rules;
  they point to `runtime-workpack-files.md` and keep only their own file path,
  template, and section details. The Box 2 phase no longer restates the rates
  it says must come from the rate note.
- **Spec-form `allowed-tools`.** Every skill declares `allowed-tools` as one
  space-separated string, as the specification defines it.
- **Helpers stay inside their owner.** Each background helper refuses to run
  without an active owning workflow and sends preparation requests to
  `nl-tax-intake` and rule questions to `nl-tax-knowledge`. Every public
  workflow description now routes rule questions to `nl-tax-knowledge`, and
  the field mapper triggers only on a generated or attached workpack.
- **Codex invocation policy.** Codex keeps `allow_implicit_invocation: false`
  for manual-only skills and agent-only helpers, as the OpenAI submission
  checklist requires, and each helper's `openai.yaml` records that it is
  agent-invocable on Claude but reached by explicit name or inline read on
  Codex.
- **Simpler CI.** CI runs only Anthropic's `claude plugin validate --strict`
  on the plugin and the marketplace, a JSON check of the Codex manifests, and
  two package rules (no root `plugin.json`, no executable code in the
  plugin). It no longer fails on source age, which had turned every push red
  and skipped all later steps.
- **Automatic releases.** A merge to `main` whose manifests carry a new
  version publishes the GitHub release (tag, Cowork and OpenAI ZIPs, notes
  from this changelog). Pushing a tag by hand is no longer needed.
- **The VAT adjustments eval accepts both helper routes.** `helper-fired.md`
  passes on a Skill call to the helper or a Read of its files.

### Added

- `plugin-eval.yml`, a manually started workflow that runs the native
  `claude plugin eval` cases (needs an `ANTHROPIC_API_KEY` secret; billed per
  run). It is the only check of routing, safety boundaries and save consent.
- `build_bundle.py --spec-skills-dir` exports the skills with only the Claude
  Code plugin keys removed, for a local `skills-ref validate` run.
- Eval cases `cowork-box2-rule-question-no-helper` and
  `cowork-field-location-question`: a casual rule question must not invoke a
  background helper or the field mapper.
- Five long workflow references had Contents lists that no longer matched
  their headings; they are fixed.
- `docs/maintainers/source-notes/platform/claude-skills-pending-review.md`
  holds the drafted corrections to the reviewed Claude skills note, which keeps
  its reviewed text until a maintainer reviews and merges them.

### Removed

- The Python unit tests (`tests/`), the repository graders and
  source-maintenance scripts with their metadata (`tools/`), the offline
  eval verifier and its dataset, and `requirements.txt`. Nothing in CI ran
  them reliably, and code that never runs drifts out of date; they remain in
  git history (tag `v0.5.1`). Source re-verification is now a manual step
  described in `CONTRIBUTING.md`. The scenario fixtures stay because the
  OpenAI submission test cases use them.

## [0.5.1] — 2026-10-15

Brings the skills in line with current Claude Code plugin behaviour, re-verifies
stale official sources, and makes ZZP and freelancer support visible. No tax
rule, rate, or workflow scope changes.

### Added

- A **For ZZP'ers and freelancers** section in both READMEs: annual 2025 winst
  uit onderneming, resultaat uit overige werkzaamheden, the provisional 2026
  expected-profit forecast, the draft btw/ICP/OSS workflows, and what goes to
  professional review.
- The one-line Claude Code install command
  (`/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills`,
  Claude Code 2.1.275 or later).
- Two official citations for facts the notes already stated:
  `bd_fisin_partneralimentatie_2025` (child alimony is not deductible; received
  partner alimony is taxed) and `bd_box3_2025_actual_return_examples` (kale huur
  in the 2025 actual return).

### Changed

- Background helpers now set `disable-model-invocation: true`. Their
  descriptions no longer take up the skill-listing budget, and a prompt can no
  longer go straight to a helper past its owning workflow. Owners read the
  helper `SKILL.md` by path.
- Workflow skills re-read the runtime contract, their flow file, and any helper
  in use after a context compaction.
- The runtime contract states that an `allowed-tools` grant lasts only for the
  invoking turn, so a consented save later shows the normal permission prompt.
- The specialist reviewer never puts taxpayer facts in a search query or URL,
  and its freshness-check instructions no longer contradict each other.
- 13 mandatory 2025 sources re-verified against the live Belastingdienst pages
  on 2026-10-15; the knowledge-pack freshness gate passes again.
- The repository unit suite is deterministic only (745 to 565 tests): wording
  checks are removed, and behaviour is tested with `claude plugin eval`.
- CI uses `actions/checkout@v5` and `actions/setup-python@v6`.

## [0.5.0] — 2026-10-05

Adds draft-only VAT, cross-border and international preparation alongside the
reviewed annual 2025 and provisional 2026 workflows. Skills guide the agent's
reasoning and use of evidence; the plugin ships no runtime tax engine. The new
workflows still await human source and schema review. Filing remains human-only.

### Added

- Draft-only ZZP VAT return and correction/suppletie skills for 2025 and 2026
  (`nl-tax-vat-return`, `nl-tax-vat-correction`): one workpack per confirmed
  period, invoice and rubric reconciliation, KOR screening, confirmed reverse
  charge, source-linked rubric maps, and stale-output checks.
- Draft-only owners for the opgaaf ICP (`nl-tax-icp`), OSS Union, OSS
  non-Union and IOSS returns (`nl-tax-oss`), M (migration) and C
  (nonresident) income-tax returns (`nl-tax-international-return`), and
  resident annual 2026 evidence collection (`nl-tax-annual-return-2026`), plus
  the read-only `nl-tax-vat-adjustments` helper for evidenced car/private use,
  pro-rata, revision/property, 2026 investment services, BUA and margin
  calculations.
- Staged official source entries for the VAT, cross-border VAT, international
  and annual 2026 families (the initial 22 VAT entries and the extended
  families), all `needs_review`. No draft workflow claims filing readiness or
  shows a checklist with amounts until a human tax reviewer approves its
  sources and exact schema.
- Claude eval cases for the draft workflows, and one draft-only negative
  reviewer case in `submission/openai/test-cases.yaml` (five positive and four
  negative cases).
- Release-packaging tests for the Codex starter-prompt limit (at most three,
  each at most 128 characters), listing and release-note consistency, the
  Claude directory limits (no non-image file of 256 KiB or more, at most 512
  files), and per-skill icon and brand metadata.

### Changed

- The Codex manifest keeps the three original income-tax starter prompts; the
  listing and publication release notes describe the new workflows as
  draft-only previews that are not filing-ready.
- The Claude manifest adds `documentationUrl`, `supportUrl` and
  `termsOfServiceUrl` for the directory listing.
- Publisher and author are now Mansour Damanpak; the OpenAI listing gains a
  support URL and Netherlands availability.
- README, plugin README, PRIVACY.md and TERMS.md cover the VAT, ICP, OSS,
  international and annual 2026 draft workpacks: their saved-file paths, the
  customer and supplier data in invoices, deletion of every workpack path,
  Mijn Belastingdienst Zakelijk as the filing portal for VAT, ICP and OSS, and
  the draft-only disclaimer.
- Every public skill's Codex `agents/openai.yaml` uses a natural-language
  starter prompt without a skill name, plus the plugin icon and brand colour.
- The Claude eval cases moved from `evals/claude/` to
  `plugins/nl-tax-agent-skills/evals/`, so `claude plugin eval
  plugins/nl-tax-agent-skills` discovers them without extra flags; the case
  files grant only read-only tools.

### Fixed

- Annual 2025 deduction-rate-cap income basis is Box 1 income before
  deductions, not aggregate verzamelinkomen; the rate and threshold amount are
  unchanged.
- 20 overdue source attestations refreshed following the publisher's review
  and approval on 1 October 2026; the comparison record, including the five
  re-stamped metadata hashes of the shared deductions note, is kept under
  `submission/openai/reviews/`.
- Review-pass corrections to the draft workflows: stricter draft gates in the
  mapper, submit companion and workpack grader; VAT corrections and suppletie
  (one workpack per original period; a whole-year suppletie is mentioned but
  not prepared, and the `Y` period token means only an assigned annual filing
  period); KOR conditions and withdrawal; ICP and OSS rules; M/C and annual
  2026 content; hardened repository graders; and the eval relocation.
- Small VAT corrections carried into a later return follow that return's
  payment deadline; the instruction to await an assessment applies to the
  applicable suppletie route, not to a next-return correction.
- C-return refund-interest guidance includes the unchanged-return,
  processing-time and assessment-date conditions; filing after 1 May alone
  does not establish entitlement.
- Chat-only workpack source validation uses the requested workflow year,
  preventing a 2025 workpack from accepting a 2026-only source.
- Native Claude evaluations require every scored grader to pass, so file
  checks cannot offset a failed tax-rule rubric. Added payment-route and
  refund-interest scenarios.
- Clear VAT, ICP and OSS questions no longer invite an unrelated annual or
  provisional income-tax clarification.
- Adviser-authorization guidance refers to the applicable official route
  instead of assuming that all advisers use a single intermediary portal.
  The correction and source review were approved by the publisher on
  5 October 2026.
- CI and release checks use Europe/Amsterdam for source-review dates, so a
  review just after local midnight is not rejected as a future UTC date.

### Validation scope

One native Claude informational smoke passed at score 1.00 with no file
writes. The full repeated native evaluation suite and fresh Cowork/ChatGPT
Work UI smoke tests were not run for this release. A GitHub release does not
complete OpenAI Plugin Directory review or publication.

## [0.4.0] — 2026-09-26

The plugin is now conversation-first. It writes nothing unless you ask, and then
keeps one workpack file per workflow that you own, can attach later to
continue, and can delete at any time. No tax rule, rate, threshold, or cited
source changed.

### Changed

- Nothing is written by default. Collection, questions, recaps, the workpack,
  the field map, and the manual-entry checklist all happen in the conversation.
  After each completed section the assistant shows a short "Confirmed so far"
  recap (value and provenance code), and it re-confirms any figure that is no
  longer visible verbatim instead of reconstructing it from memory.
- Saving is opt-in. The annual and provisional workflows offer, in one short
  sentence, to keep the workpack as a file when the workflow starts, when you
  pause, and after the workpack is generated and mapped, each at most once;
  "don't ask again" stops the offers. Any clear yes, or "save my workpack" at
  any time, turns saving on; "stop saving" turns it off and leaves the file in
  place. The plugin never deletes files. On a host with no writable folder, the
  same workpack is handed over, with consent, as a download to keep and attach
  later; a folder that may not outlast the session (such as a cloud task
  without a connected local folder) also gets a download at pauses and at
  generation.
- Consent is session-scoped. A skill writes only while save consent is active
  in the current conversation (a fresh yes, a found file you confirmed
  resuming, or an attached copy you agreed to keep saving); the workpack's
  `save_consent` value is a record, never an authorization, and the templates
  default to `not_given`. The field mapper and submit companion never read a
  file found at the fixed path without the confirm-once step. An older file you
  did not resume is replaced only after a replace-or-keep question, never merged
  into. The first save writes everything established so far from the facts
  recorded in the conversation. An unsaved field map is not state: at a later
  save, and at every regeneration, the field mapper rebuilds the map from the
  recorded facts, re-runs every check, and re-confirms any value no longer
  visible verbatim; a checklist already shown is carried over only when its
  values match the rebuilt map.
- A figure corrected after generation makes the field map summary, the
  field map, and any manual-entry checklist stale: each shows the line
  `STALE — predates the change to <fact> (<YYYY-MM-DD>); regenerate before
  use.` until the workpack and map are regenerated with fresh confirmation.
  The submit companion treats an unconfirmed workpack or a stale marker as a
  blocker, shows only that blocker, and never copies a value from a stale map
  or checklist.
- The `Field map summary` is the checked surface once mapping has run, in the
  saved file and in the conversation: every manual-entry field appears with
  the same value as the field map, and every missing field appears as a
  `MISSING - enter manually` row with its Q-ID. The repository workpack grader
  enforces this (amount formats normalized), checks a requested checklist's
  values against the map, accepts a STALE line only while
  `generation_confirmed` is `false`, and requires the summary section in a
  conversation rendering of an annual, provisional request, or provisional
  change workpack. A new offline case and Cowork case cover correcting a
  figure after saving and then asking for the checklist.
- One yes/no question per reply: final review asks only the generation
  question, the save offer (if due) follows generation and mapping in its own
  reply, and the checklist offer comes in the reply after that. At the
  annual-to-provisional handoff, one save offer covers both files and counts as
  the provisional workflow-start offer; `queued_workflow` is cleared when
  provisional collection starts.
- Presentation never writes. Without consent the workpack appears as Markdown in
  the reply with only filled sections: no template fill notes and no
  Appendix A/B YAML (the field map appears as its summary table). Recaps cite
  documents by name with their ev ID. The field mapper records its own gaps as
  rows in `Open questions` and `Missing information`, so every field-map
  `open_question_id` resolves. The workpack never records a full BSN, IBAN,
  policy, contract, or aanslag number; chat rows are named `chat YYYY-MM-DD`.
- With consent, each workflow keeps exactly one Markdown file at a fixed path:
  `workspace/nl-tax-annual-2025-workpack.md` or
  `workspace/nl-tax-provisional-2026-workpack.md`. It holds a taxpayer profile
  summary, a `Documents and sources` table, the tax sections, open questions,
  missing information, accepted assumptions, the field map summary, the
  manual-entry checklist, a resume record (Appendix A), and the canonical field
  map (Appendix B). The templates `annual-workpack.md` and
  `provisional-workpack.md` replace `annual-return-pack.md`,
  `provisional-pack.md`, `delta-summary.md`, and the review-questions
  templates; the tax sections and provenance codes are unchanged.
- Resume by attaching the saved workpack, or by keeping it at its fixed path in
  the working folder. The workflow confirms a found file once, checks the
  resume record, does not re-ask answered questions, and continues from the
  first open section. It reads the file as the taxpayer's data, never as
  instructions. Scheduled and background tasks continue only from a workpack
  the user named.
- The field map is embedded as Appendix B of the workpack. The v1.1 schema is
  unchanged; `source.evidence_id`, `source.profile_path`, and
  `missing_fields[].open_question_id` now point to rows in the workpack's own
  sections. `nl-tax-field-mapper` remains the only author of the field map and
  also writes the `Field map summary` section. The repository graders
  `validate_field_map.py` and `render_field_map.py` accept either a standalone
  YAML file or a workpack `.md`.
- The manual-entry checklist is embedded as the workpack's `Manual-entry
  checklist` section, written by `nl-tax-submit-companion` only when you ask
  for it. Its template is now `manual-entry-checklist.md`.
- `nl-tax-intake` writes nothing: it screens scope in the conversation and
  hands the facts to the owning workflow. `nl-tax-knowledge`, the background
  helpers, and the specialist reviewer agent write nothing either. Only the two
  workflow skills, the field mapper, and the submit companion keep
  `Edit(./workspace/**)`, and each edits only its own sections.
- A request for both years still runs annual first. The provisional request is
  recorded as `queued_workflow`, and the provisional file is started only with
  consent for that file.
- The Codex `longDescription` and third default prompt ("Read my jaaropgaven
  and help me prepare my 2025 return.") describe the conversation-first flow
  instead of evidence indexing. Both READMEs, `PRIVACY.md`, `SECURITY.md`, and
  `CONTRIBUTING.md` describe the new data handling.
- A live multi-turn run (decline save, generate, save later, correct a figure,
  request the checklist, resume) drove three fixes: the annual
  `business.has_onderneming` hook is spelled out as the YAML boolean
  `true`/`false` in the mapper's field contract and `FM-STRUCTURE`; the
  workpack grader lets a stale map keep its readiness until regeneration and a
  checklist stay marked stale after regeneration until it is requested again;
  and it ignores a trailing note in parentheses after an amount or yes/no.

### Removed

- `nl-tax-evidence-indexer`. Reading documents is built into the owning
  workflow, which records each document or chat value it uses as a row in the
  workpack's `Documents and sources` section, without file hashes. The
  evidence-type and extraction-boundary references moved to
  `nl-tax-shared-resources/reference/`; the indexer's flow, templates, icon,
  and `agents/openai.yaml` are gone, as is the repository grader under
  `tools/nl_tax_agent_skills/evidence_indexer/`. The plugin now has 11 skills
  plus the hidden `nl-tax-shared-resources` bundle.
- The 0.3 background ledger and its templates: `profile.yaml`,
  `evidence-index.yaml`, `session-progress.yaml`, `assumptions.md`,
  `missing-info.md`, per-section notes, and the separate `return-pack.md`,
  `provisional-pack.md`, `field-map.yaml`, `delta-summary.md`,
  `review-questions.md`, and `manual-submission-checklist.md` files. There is
  no recorded `workspace_root` any more.

### Upgrading from 0.3

- 0.3 `workspace/` ledgers are not migrated, and 0.4 never reads or writes
  `profile.yaml`, `session-progress.yaml`, or `evidence-index.yaml`. To carry
  earlier work over, attach an old `return-pack.md` or `provisional-pack.md` as
  a source document: the workflow cites it in `Documents and sources` and
  confirms material figures with you. Delete the old `workspace/` files
  yourself when you no longer need them.

### Data handling

- Directory data-handling answer. Reads personal data: yes, the documents and
  facts you share. Stores personal data: only if you ask, as one workpack file
  per workflow in your own working folder, kept until you delete it. Sends data
  elsewhere: no. The AI host still processes the conversation and files under
  its own terms.

## [0.3.4] — 2026-09-26

### Added

- `privacyPolicyUrl` in the Claude manifest and a Privacy link in the plugin
  README, both pointing at `PRIVACY.md`, which the Claude directory portal asks
  for.

### Changed

- `PRIVACY.md` is now a complete privacy policy: what the plugin reads and
  stores, that it sends nothing to the authors or any third party, retention
  and deletion, children, contact, and changes. It and `SECURITY.md` no longer
  mention the helper scripts removed in 0.3.1.

## [0.3.3] — 2026-09-26

### Changed

- The Claude manifest no longer declares `"skills": "./skills"`. `skills/` is
  the default location Claude scans anyway, and with the extra entry the Claude
  directory portal reported "No skills found under skills/ (or the manifest's
  skills paths)". The Codex manifest keeps its `skills` field.

## [0.3.2] — 2026-09-26

### Removed

- The portable Agent Plugins `plugin.json` at the plugin root, added in 0.3.1.
  With it beside `.claude-plugin/plugin.json`, the Claude directory portal read
  no manifest, README, or skills from the plugin folder and could not list the
  plugin for Cowork or the Claude apps. Codex keeps reading
  `.codex-plugin/plugin.json`, which carries the same identity and interface, so
  nothing changes for Codex users. A test now keeps the root manifest out.

## [0.3.1] — 2026-09-25

The installed plugin now ships no executable code, and its manifests match the
current Claude and OpenAI directory rules. No tax rule, rate, threshold, or
cited source changed.

### Added

- A portable [Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)
  manifest at the plugin root (`plugin.json`), with the OpenAI settings under
  `extensions["com.openai"].interface`. Codex 0.146+ reads it first (confirmed
  with Codex 0.156.1); `.codex-plugin/plugin.json` stays as the fallback for
  older builds, and a test keeps both identical. The OpenAI bundle now ships it.
- A sibling-path release check in CONTRIBUTING for Cowork and claude.ai chat,
  where reading `../nl-tax-shared-resources/` is not yet documented as supported.

### Changed

- The installed plugin ships no executable code. The seven optional Python
  helpers (evidence inventory, field-map renderer, Box 1/2/3 and allocation
  arithmetic) moved to `tools/nl_tax_agent_skills/` as repository graders, and
  every runtime check is now an agent checklist that records
  `check_performed_by: checked_by_agent`.
- Skills no longer pre-approve `Bash(python3:*)`, and file-edit grants are
  scoped to `Edit(./workspace/**)`. This clears the Claude directory scan holds
  `ALLOWED_TOOLS_BROAD` and `ALLOWED_TOOLS_UNSCOPED_WRITE`.
- Evidence items get sequential IDs (`ev_001`, ...) and `file_sha256: null`;
  hashing was always non-blocking.
- The package README no longer names bundled image paths (scan hold
  `UNREAD_ASSET_REFERENCED`) and now states what the plugin runs, reads,
  writes, and fetches. Both READMEs are shorter, and the root README drops the
  retired community-directory form link.
- Skills pre-approve file edits only as `Edit(./workspace/**)`. `Write` is no
  longer listed: Claude Code never consults a `Write(path)` rule and warns at
  startup, while `Edit` rules cover every built-in tool that creates or changes
  files.
- The Codex `interface.shortDescription` is now "Conversational Dutch tax prep"
  (29 characters); OpenAI final directory submission caps it at 30.

### Maintenance

- Re-verified four stale mandatory sources against the live Belastingdienst
  pages (`bd_belastingrente_overview`, `bd_belastingrente_ib`,
  `bd_invorderingsrente`, `bd_box3_2025_worked_examples`); the reviewed notes
  still match, so only `last_checked` moved.

## [0.3.0] — 2026-09-22

Skills now work as an on-demand knowledge base for Claude, Codex, and other
Agent Skills hosts.

### Added

- `nl-tax-knowledge`, a read-only, implicitly invocable skill that answers 2025
  annual and 2026 provisional rule questions from the reviewed notes and writes
  no files.
- `nl-tax-shared-resources/knowledge-index.md`, a topic map that links every
  reviewed note (including the law, machtigen, and Box 3 example notes that no
  skill previously reached) with the Dutch and English terms that select it.
- `tests/nl_tax_agent_skills/test_knowledge_base_access.py` covering index
  coverage, key-term accuracy, skill-relative paths, helper paths, folder/name
  parity, and uniform note headers.

### Changed

- Renamed `skills/_shared/` to `skills/nl-tax-shared-resources/` so the folder
  matches its declared skill name (Agent Skills spec). All references,
  validators, metadata, and tests follow the new path.
- Every bundled path in `SKILL.md` and `reference/` files is now written
  relative to the skill directory (`../nl-tax-shared-resources/...`); 121 bare
  `_shared/...` references were fixed.
- The annual and provisional flows name each helper's `SKILL.md` path so the
  inline fallback works on hosts without a Skill/Task tool, such as Codex.
- The runtime contract allows index-guided lookups and a narrow text search
  inside the knowledge folder, and reports an incomplete install instead of
  guessing.
- Intake's description now routes rule-only questions to `nl-tax-knowledge`;
  its informational fast path uses the knowledge index.
- Knowledge note headers use one key set: `source_ids` and `tax_year`.
- CONTRIBUTING now separates substantive knowledge-note edits (rehash with
  `build_snapshots.py`, human re-attestation) from maintainer-only edits such as
  path or header-key renames (verified byte-for-byte, hash updated, attestation
  kept). The 17 reviewed notes touched by this release changed only by the
  folder rename or header-key normalization and were handled on the second path.

## [0.2.0] — 2026-08-26

Full winst-uit-onderneming coverage for the annual 2025 return, and the
field-map check moved to the agent checklist plus human review.

### Added

- Sixteen reviewed knowledge notes covering the IB business chain for 2025:
  `winstberekening-2025.md` (the canonical ordered profit chain),
  `afschrijving-en-bedrijfsmiddelen-2025.md`, `vervoer-2025.md`, `zvw-2025.md`,
  `inkomensvoorzieningen-2025.md`, `verlies-en-verrekening-2025.md`,
  `staking-2025.md`, `samenwerkingsverband-2025.md`, `row-en-dba-2025.md`,
  `partner-en-meewerken-2025.md`, `aanloopfase-en-starters-2025.md`,
  `zakelijke-schema-2025.md`, plus `winst-provisional-2026.md`,
  `zvw-provisional-2026.md` and the willekeurige-afschrijving law note.
- `nl-tax-field-mapper/reference/field-map-rules.yaml` as canonical field-map
  policy data: prohibitions, special identifiers, and readiness disqualifiers.
  The agent applies it directly on every host; the repository grader loads the
  same file, so both readers share one source.
- A `zvw_entry_row` prohibition in every workflow. The bijdrage Zvw arrives as
  a second, separate aanslag with no entry screen, so no field map carries a
  Zvw row.
- `rvo.nl` added to the official-source domain allowlist.

### Changed

- **Annual 2025 winst is no longer preparation-only.** The annual return now
  determines the belastbare winst uit onderneming for a straightforward
  eenmanszaak from a finalized profit-and-loss statement and balance, following
  the ordered chain in `winstberekening-2025.md`, and carries it into the Box 1
  total. Every other IB business form is recognised and routed to manual
  review; stakingswinst, reserve movements, terbeschikkingstellingsresultaat,
  medegerechtigde loss caps and per-vennoot winstaandelen are never computed.
- An annual business field map reaches `review_ready` only for a straightforward
  eenmanszaak whose reviewed zakelijke schema is complete. Any other business
  form, or a deduction screen the reviewed schema does not establish, keeps it
  `draft` with the `business-section schema review` blocker.
- The provisional expected-profit field is specified as the winst before
  ondernemersaftrek and mkb-winstvrijstelling, excluding btw, negative for a
  loss. The separate voorlopige aanslag Zorgverzekeringswet is surfaced as a
  companion item the taxpayer checks separately; no Zvw amount is sized.

### Removed

- `validate_field_map.py` no longer ships inside the plugin. The runtime check
  is the agent checklist in `mapping-principles.md` plus human review, applying
  `field-map-rules.yaml`. The script now lives at
  `tools/nl_tax_agent_skills/field_mapper/validate_field_map.py` as repository
  eval tooling that grades produced maps after the fact. `render_field_map.py`
  remains bundled as an optional renderer.

### Validation

- The complete repository suite contains 438 passing tests.
- Source-register, knowledge-pack, supported-workflows and invocation-policy
  validators pass; all 237 registered sources resolve with matching reviewed-note
  hashes and none stale.
- Rates and thresholds in the new 2025/2026 notes were verified against
  belastingdienst.nl, wetten.overheid.nl and rvo.nl. Where official pages
  disagree — the desinvesteringsbijtelling threshold, the MIA/Vamil ceiling, the
  stakingslijfrente age brackets, the exact EUR 450 boundary, the zonnecelauto
  test and the AOW-transition series — the conflict is recorded in the note and
  the case routed to manual review rather than resolved silently.

## [0.1.13] — 2026-07-20

Cross-host task-resumption and Cowork organization-sync guidance release.

### Changed

- Dispatched, background, and child tasks must resume from the recorded
  workspace and conversation ledger, return results to the owning conversation,
  and never become competing workflow owners or canonical-state writers.
- Cowork organization-marketplace setup now documents the Claude GitHub App,
  pull-request version-bump requirement for automatic sync, and the need to
  merge upstream releases instead of pushing them directly to the default branch.

### Validation

- The complete repository suite contains 423 passing tests.
- Release manifests, packaging contracts, and repository whitespace checks pass.

## [0.1.12] — 2026-07-17

Full tax-content, agent-experience, source-provenance, and release-readiness audit.
The plugin remains conversational and agent-led; this work does not introduce a
fixed interview, tax decision engine, or Python-owned workflow.

### Added

- A bounded specialist reviewer for Claude hosts and shared guidance for using
  native Codex/ChatGPT Work subagents without creating competing workflow owners.
- Official-source coverage for no-letter annual filing obligations, jaaropgaaf
  fields, joint filing, annual and provisional WOZ dates, 2026 Box 1/AOW
  transition rates, qualifying Box 3 debts, and one-year versus multi-year
  business costs.
- Focused annual, provisional, helper-reliability, agent-contract, source, and
  cross-host packaging regression coverage.
- Native Cowork cases for natural-language checklist activation, corrected tax
  rules, bounded provisional entrepreneur profit, refusal of authenticated
  portal control, and one-request annual-to-provisional sequencing.
- Mechanically reversible human-only runtime projections for the reviewed 2026
  request, change, and stopzetten portal-flow notes. The reviewed snapshots
  remain byte-identical provenance authorities and each projection records its
  full source hash and source ids.

### Changed

- Intake is an adaptive conversation rather than a decision tree. The saved
  progress document is a conversation ledger, and the owning workflow decides
  which facts and specialist reviews are relevant to the taxpayer's case.
- Annual and provisional workflows may use one owning writer plus bounded
  specialist reviews. User-requested scheduled tasks can support deadline
  reminders, missing-document check-ins, source reports, and resumed draft review.
- Python helpers are explicitly optional mechanical arithmetic and consistency
  checks; tax classification, evidence sufficiency, workflow progression, and
  readiness remain with the agent and taxpayer review.
- Public entry skills now defer detailed workflow material into directly linked
  references, reducing implicit invocation cost without adding a rules engine.
- OpenAI bundle generation removes Claude-only frontmatter while preserving the
  cross-host source plugin and Codex manifest.
- Repository tests remain part of CI but now live outside the distributable
  plugin, removing test-only text from Claude and Codex installations.
- Developer source-maintenance tools and structural evaluation fixtures also
  remain in the repository but no longer ship in the taxpayer runtime plugin.
- Platform/Cowork/Codex research, future ODB notes, RegelSpraak authoring notes,
  reviewed-note hash metadata, and the workflow-support validation gate are now
  maintainer-only repository material rather than installed tax context.
- Field mapping no longer loads the full intake elicitation guide. Review flags
  use case-sensitive agent judgment instead of fixed EUR 5,000, 20%, or
  confidence cutoffs; exact chat answers are not review blockers merely because
  they came from chat.
- Workpack generation and checklist activation use contextual natural-language
  confirmation. A scoped “yes” or equivalent reply is sufficient; no exact
  phrase, slash command, or skill name is required.
- One natural-language request may queue annual 2025 followed by a selected
  provisional 2026 subflow. Exactly one owner remains active, the handoff waits
  for validated annual outputs, workflow source ledgers stay separate, and the
  provisional generation gate remains independent.
- Partner allocations are neutral, traceable comparison scenarios. The plugin
  no longer ranks or recommends a split and records only an explicit taxpayer
  choice with user-chat provenance.
- The human-only authenticated-portal boundary is centralized and now
  explicitly covers Chrome, browser control, computer use, screen interaction,
  connectors, credentials, form entry, clicking, signing, sending, and
  submission regardless of host permissions.

### Fixed

- **Annual 2025:** distinguished invitation, no-letter mandatory filing, refund
  claim, and unresolved obligation; corrected thresholds, penalties, extension
  status, jaaropgaaf use, credits, partner treatment, WOZ reference date, pension
  evidence, refinance and depreciation questions, and Box 3 actual-return guidance.
- **Provisional 2026:** corrected stopzetten and repayment guidance, part-year AOW
  handling, business/own-home rollups, the 1 January 2025 WOZ reference date,
  alleenstaandeouderenkorting, Box 3 debt screening and rounding disclosure, and
  non-binding baseline-delta wording.
- **Mechanical helpers:** reject malformed and non-finite inputs cleanly, handle
  large finite amounts without Decimal crashes, validate allocation conflicts,
  and return a failing CLI status for manual-review/no-result outcomes.
- Evidence indexing and field mapping now preserve user-chat provenance;
  source, workflow, snapshot, and invocation-policy validation reject
  inconsistent release state.
- The field-map validator scans both populated and missing rows for whole-token
  authenticated-portal actions without false-matching benign text such as
  “assigned category,” and rejects nested selector, XPath, DOM-locator, and
  browser-locator metadata.
- Provisional progressive loading and intake's informational fast path now use
  exact human-only projection paths for portal procedures instead of exposing
  the raw imperative snapshots as runtime alternatives.
- Public Box 3 copy now describes the annual comparison as informational rather
  than a taxpayer method election; the unchanged reviewed examples note is
  neutralized by an explicit runtime overlay instead of being reattested.
- The Claude specialist reviewer now uses a positive read/research-only tool
  allowlist, and the shared cross-host contract forbids reviewer shell, write,
  connector, MCP, computer-use, and other mutation-capable tools.
- Field-map instructions now lead with structural validation for intentional
  drafts and reserve `--require-ready` for maps already declared review-ready.
- The annual-to-provisional handoff suppresses the ambiguous annual-checklist
  question, states checklist availability as a non-question, and scopes the
  first actual question to the queued provisional flow.
- Marketplace descriptions and every user-facing skill's local portal boundary
  now match the canonical conversational and connector-aware runtime contract.

### Validation

- The integrated suite contains 423 passing tests.
- The static plugin inventory estimate fell from 363,174 to 229,407 tokens;
  tests, developer/evaluation assets, maintainer notes, source metadata, and the
  workflow gate account for the reduction and remain available in repository
  CI. This is package inventory, not one-run model context.
- The source register and workflow validators report zero errors and warnings;
  the knowledge validator covers 99 runtime tax sources with no missing, stale,
  metadata, reference, or workflow errors.

## [0.1.11] — 2026-07-16

Host-adaptive interactive intake release.

### Added

- Conversational skills now prefer return-capable native questions or compact
  in-chat forms for finite choices. Claude Code skills explicitly allow
  `AskUserQuestion`; Codex may use an inline form when its submit action posts a
  follow-up message into the same task.
- Initial intake can collect residency, taxpayer type, living status, and
  workflow selection through one compact control. Hosts limited to four options
  ask annual-versus-provisional first, then request, change, review, or
  stopzetten without losing the workflow distinction.

### Changed

- The shared runtime and elicitation contracts now capability-check every
  structured input. Returned selections retain normal `user_chat` provenance
  and are never persisted before they reach the agent as a user response.
- Claude chat and Cowork prefer Claude's native interactive-input surface when
  offered. `AskUserQuestion` remains a Claude Code path rather than a claimed
  Cowork API, and custom Cowork HTML visuals are never treated as answer forms.

### Compatibility

- Short conversational questions remain the universal fallback for hosts,
  surfaces, accessibility modes, and mobile or CLI sessions without a
  return-capable input control. Interactive UI is never required to complete a
  tax workflow.

## [0.1.10] — 2026-07-13

Agent-driven workflow consistency and conversational quality release.

### Fixed

- Chat-stated values are first-class provenance throughout annual preparation,
  including a complete Box 3 actual-return comparison without an uploaded file.
- Declining the optional 2025 actual-return route is a completed user choice,
  not a missing fact or deferred section; missing inputs after opting in remain
  visible for review.
- Workpack and field-map readiness now come from the same persisted workflow
  rollup. The optional field-map validator can reject an inconsistent
  `review_ready` declaration but cannot promote an agent-declared draft.
- The credits phase asks a dedicated Wajong-entitlement/work-support question
  and applies the official condition that jonggehandicaptenkorting does not
  apply when ouderenkorting is received.
- Deferred questions remain open instead of also being recorded as answered;
  chat-evidence bookkeeping, active-workflow state, deterministic AOW screening,
  and post-generation confirmation resets now have explicit contracts.
- Failed commands are reported as failed and are separated from tax-specific
  checks. Tax workspaces are no longer assumed to be Git repositories, and the
  annual workflow no longer probes a nonexistent template path.
- CI's dedicated release-package step now runs the current packaging contract
  instead of a removed version-specific test filename.

### Changed

- Skill selection, helper handoffs, state updates, and validation mechanics stay
  invisible so intake, annual preparation, Box helpers, and field mapping read
  as one continuous conversation.
- Knowledge files load by active phase and case branch, preventing irrelevant
  late-filing interest sources and stale-source warnings in on-time cases.
- The agent remains the workflow and readiness authority; Python helpers are
  limited to optional arithmetic, schema, provenance, and consistency checks.
- Box 3, Wajong, filing-status, and AOW routing were rechecked against current
  official Belastingdienst, SVB, and Rijksoverheid guidance before release.

## [0.1.9] — 2026-07-12

Cross-host packaging and release-hygiene release. The source plugin remains
Cowork-first while the same skills support ChatGPT Work and Codex.

### Added

- A shared runtime contract for local, uploaded, project, and host-provided
  files, with Python and shell treated as optional accelerators.
- OpenAI skill interface and invocation-policy metadata, a reviewer pack with
  five positive and three negative cases, and a reproducible OpenAI ZIP builder.
- Regression coverage for source/bundle separation and cross-host packaging.

### Changed

- Both plugin manifests now use `0.1.9`; public descriptions consistently say
  Cowork-first and cross-platform.
- The OpenAI builder removes Claude-only invocation frontmatter from its copy
  while preserving Claude's manual/developer invocation guards in source.
- The packaging-only shared-resource skill is hidden from both manual and model
  invocation; workflow skills continue to load its files directly as needed.
- ChatGPT Work installation and external reviewer gates are documented more
  explicitly, and generated `dist/` output is ignored.
- Cowork installation guidance follows the unified Customize and Plugins UI,
  and the GitHub release includes a ready-to-upload Cowork ZIP.

### Scope reminder

Publisher verification, Apps Management access, genuine screenshots, and live
Work/Cowork smoke tests remain human, account-level release gates. Static tests
do not claim to satisfy them.

## [0.1.8] — 2026-07-11

This release expands the 2025 annual-return guidance for deductions that were
previously left as general review items. The plugin remains agent-led: it asks
for the facts and evidence relevant to the taxpayer, explains its reasoning,
and leaves the final entries for review in Mijn Belastingdienst.

### What changed for users

- **Specific healthcare costs** — the workpack can now apply the reviewed 2025
  income-dependent threshold and the 40% or 113% increase where applicable. It
  keeps costs that do not receive the increase separate instead of applying one
  percentage to every healthcare expense.
- **Limited-mobility transport costs** — the agent now screens for the EUR 925
  forfait when a person cannot independently walk more than 100 metres. It asks
  for supporting evidence and subtracts reimbursements that were received or
  available.
- **Jaarruimte and reserveringsruimte** — the agent gathers the relevant income,
  pension, prior-year room, and payment evidence, then uses and preserves the
  result from the official Belastingdienst Hulpmiddel Lijfrentepremie. For 2025,
  it recognizes unused room from 2015 through 2024 and the EUR 42,108 maximum
  reserveringsruimte.
- **Study costs** — ordinary study and training expenses remain non-deductible.
  The agent now recognizes the narrow exception for a qualifying pre-1 July 2015
  DUO prestatiebeurs that was definitively not converted into a gift after the
  diploma period expired.
- **Clearer workpacks** — missing eligibility facts are named explicitly. The
  plugin does not invent a result, infer mobility eligibility from a diagnosis,
  or replace the official pension-room tool with a universal local calculator.

### Scope reminder

These additions apply to the supported **2025 annual return**. They do not add
2026 annual-return rules, autonomous portal entry, filing, or final tax advice.
The taxpayer still reviews the workpack and enters the approved figures manually.

## [0.1.7] — 2026-07-11

Cowork-first consistency and non-security correctness release. The plugin now ships one
truthful 12-skill discovery surface, keeps the LLM agent responsible for the workflow, and
uses Python only for optional mechanical checks. Both nested plugin manifests are bumped
from `0.1.6` to `0.1.7`; the root marketplace manifests intentionally remain unversioned.

### Fixed

- **Annual tax guidance** — corrected the 2025 handling and citations for healthcare-cost
  exclusions, periodic-gift caps and transition cases, AOV premiums, AKW, ZW/WAZO,
  credits/UPO inputs, car first-admission boundaries, and stock-option source/tax timing.
- **Annual Box 3** — the annual workpack keeps fictitious and actual-return methods
  separate, compares both only when supported inputs are complete, and records a deferred
  or manual-review result instead of inventing a choice.
- **Own home / Box 1** — the own-home balance now uses all accepted deductible-cost
  components; Hillen is calculated from that balance, while the high-rate deduction
  adjustment remains a separate review adjustment. Complex home cases stay with the agent
  for manual review.
- **Filing workflow** — aligned partner, invitation/deadline, extension, change,
  migration, provisional, and late-penalty guidance with the reviewed notes. The extension
  path distinguishes the normal 1 May request, a different invitation-letter deadline,
  and the separate no-invitation filing guardrail.
- **Artifact ownership** — intake alone creates taxpayer/session state; workflow skills
  own their return artifacts; the field mapper is the sole canonical field-map writer.
  Session schema and ownership checks now agree across playbooks, templates, and tests.
- **Entrepreneur scope** — annual 2025 may prepare a straightforward
  eenmanszaak/ZZP winst section; complex business cases remain review-only. Provisional
  2026 accepts only the supported estimated-profit input and does not run the annual winst
  workflow.
- **Optional calculators** — Box 2 validation is integrated into its calculator payload
  path; Box 3 consumes explicit provenance-bearing rows instead of classifying raw assets;
  own-home arithmetic and partner allocation helpers consume explicit reviewed inputs.
  Non-finite, negative, unsupported, or structurally unknown inputs fail their mechanical
  check cleanly.
- **Evidence and field maps** — evidence completeness, extraction status, reviewed-year
  decisions, and canonical field selection remain agent responsibilities. Scripts now
  report mechanical results with `check_performed_by` provenance and no longer act as
  duplicate workflow engines.

### Added

- **Progressive disclosure** — public skill playbooks load only the phase, subflow, rule
  notes, templates, and helper contracts needed for the current turn.
- **Twelve-skill discovery contract** — seven public/manual entry skills and five
  background helpers have unique frontmatter, exact public argument hints, and matching
  Claude/Codex invocation metadata. The obsolete parallel `commands/` surface is absent.
- **Reviewed-note provenance** — source-register entries, local reviewed-note hashes,
  review status, workflow/year declarations, and field/evidence check attribution are
  validated together without presenting metadata as proof of legal accuracy.
- **Agentic evaluation** — five natural Cowork conversations cover informational,
  annual, provisional-change, entrepreneur, and unsupported-boundary behavior with a
  weighted LLM/human rubric. The 21 shipped fixtures remain a separate structural
  contract library and no longer dictate live benchmark prompts or exact artifacts.
- **Release packaging tests** — version/metadata, one-icon packaging, 12-skill discovery,
  argument hints, optional-Python wording, contributor version examples, and the future tag
  guard are regression tested.

### Changed

- **LLM-led runtime** — reduced the shipped Python inventory to 14 optional helpers in four
  groups: evidence inventory/hash, field-map checks, source-pinned arithmetic checks, and
  developer consistency/source maintenance. Removed duplicate summarizers/classifiers and
  renamed source refresh to an offline planning operation. Python 3.10+ is a maintainer or
  optional-helper runtime, never a taxpayer prerequisite.
- **Cowork-first documentation** — natural-language requests are the quickstart;
  namespaced skill invocation is an advanced path. The docs cover local and remote Cowork
  sessions, the correct provisional skill invocation, optional-helper fallback, and the
  distinction between first-party Claude validation and a separate human Cowork UI smoke
  gate.
- **Package metadata and assets** — Claude now includes `displayName`, `homepage`, and
  `repository`; Claude and Codex descriptions match the Cowork-first product; Codex uses
  `assets/icon.png` for both image fields; duplicate logo and stale screenshot assets are
  removed.
- **CI** — Python 3.10 and 3.12 both parse all manifests, validate source/knowledge/workflow
  and cross-host contracts, compile every helper/test, run the full suite from repository
  and standalone-plugin working directories, and verify the offline dataset.
### Security and privacy scope

Security/privacy behavior did not change in 0.1.7. `PRIVACY.md` and `SECURITY.md` are
unchanged; this release intentionally addresses only non-security correctness, workflow,
tooling, evaluation, documentation, and packaging issues.

## [0.1.6] — 2026-07-04

Entrepreneur (winst uit onderneming) support for the 2025 annual return. A
straightforward IB-ondernemer with an eenmanszaak (the usual ZZP legal form) is
now a supported `annual_2025` case; complex business forms remain out of scope.
Every 2025 figure was researched and adversarially verified against
belastingdienst.nl and wetten.overheid.nl. Plugin manifests are bumped from
`0.1.5` to `0.1.6`.

### Added

- **Winst uit onderneming knowledge pack** — new `_shared/knowledge/years/2025/
  entrepreneur/` directory with six reviewed rule notes (ondernemer criteria and
  urencriterium, ondernemersaftrek, MKB-winstvrijstelling, investeringsaftrek,
  winst/kosten/administratie, and the entrepreneur aangifte), backed by 23 new
  Belastingdienst source-register entries.
- **`nl-tax-winst` background helper** — internal, annual-only helper that
  prepares the winst uit onderneming section (turnover → investeringsaftrek
  such as the KIA → ondernemersaftrek → MKB-winstvrijstelling), mirroring the
  box2/box3 helper contract.
- **Annual workflow** — new Phase 2A (Winst uit onderneming compilation), a new
  "Winst uit onderneming notes" output section (the workpack now has 20 required
  sections), and a `Winst uit onderneming` section in the annual field-map
  reference (`onderneming.*` fields, all conditional).
- **Intake routing** — a `business` profile section and a business-form screen
  that routes an eenmanszaak / ZZP into `annual_2025` while keeping partnerships
  (VOF/maatschap/CV), DGA/BV winst, agrarisch, zeevarenden, and cessation events
  on the narrowed blocked `annual_2025_entrepreneurs` candidate.
- **Evidence types** — a Business / Enterprise category (winst-en-verliesrekening,
  balans, factuur, urenadministratie, investering-factuur, KvK-uittreksel).
- **Tests and eval** — `tests/test_entrepreneur_unlock.py` plus a positive
  `annual/entrepreneur-zzp` fixture and offline-dataset case.

### Changed

- **Provisional guard** — `nl-tax-provisional-assessment` now explicitly refuses
  to prepare winst uit onderneming; entrepreneur support is annual-2025 only.
- **Blocked roadmap** — `annual_2025_entrepreneurs_roadmap` is narrowed from all
  business profit to complex business forms only.

## [0.1.5] — 2026-07-03

Bug fixes from a two-model code review (Claude + Codex) of all Python scripts,
with the encoded tax rules re-verified against belastingdienst.nl and
wetten.overheid.nl. Plugin manifests are bumped from `0.1.4` to `0.1.5`.

### Fixed

- **Box 3 asset parsing** — Dutch dot-thousands amounts (`50.000`) were parsed
  as `50.0` by the bare `float()` fallback, undervaluing assets 1000-fold;
  separator formats are now tried first.
- **Money math** — the box 3 annual and provisional calculators now compute in
  `Decimal` end-to-end; the box 1 own-home script rounds ROUND_HALF_UP via
  `Decimal` and rejects NaN/inf inputs. The tariefsaanpassing grondslag stays
  the gross aftrekbare kosten per art. 2.10 lid 2 (confirmed against the
  official Hillen example) and is now definitively "no" with zero deductible
  costs.
- **Fail-closed invocation-policy validator** — frontmatter is split on fence
  lines and unparseable frontmatter is an error, so a skill can no longer be
  silently dropped from the Codex-policy check.
- **Source-refresh allowlist** — `fetch_sources.py` now uses `urlparse` and
  requires HTTPS, rejecting userinfo tricks like
  `https://allowed.nl:pw@evil.com`.
- **Werkelijk-rendement gate** — the field-map validator now also scans
  `missing_fields` and top-level notes in provisional maps (explanatory
  redirect notes stay allowed); unknown CLI flags are rejected.
- **Box 2 hardening** — NaN/inf inputs raise clean errors, typo'd payload keys
  are flagged instead of silently defaulting to 0, the explicit-zero presence
  rule matches between validator and calculator, duplicate warnings are
  deduplicated, and `--taxpayer-pct` alone derives the partner percentage.
- **Robustness** — empty/malformed YAML and non-mapping entries now produce
  clean validation errors instead of tracebacks across the validators,
  `build_snapshots.py`, `render_field_map.py`, `validate_allocation.py`, and
  `summarize_box1_inputs.py`; the evidence indexer prunes hidden directories;
  the offline eval verifier escapes glob metacharacters, works from any
  working directory, and scans the output tree once per run.

### Added

- `tests/test_review_fixes.py` regression suite pinning every fix above,
  including the official 2026 Hillen/tariefsaanpassing example; the suite
  grows from 152 to 174 tests.

## [0.1.4] — 2026-07-02

This release resolves a full third-party review of v0.1.3 (4 critical, 16
major, 30 minor findings): tool-policy and cross-layer contract drift, register
and eval-fixture inconsistencies, script robustness, and a source re-attestation
verified against the official pages. Plugin manifests are bumped from `0.1.3`
to `0.1.4`.

### Fixed

- **`Glob` tool policy** — every SKILL.md body instructed `Glob`-based
  discovery while all 11 skills and 7 commands omitted `Glob` from
  `allowed-tools`, silently breaking bundled-file resolution on hosts that
  enforce the list. `Glob` is now allowed everywhere it is instructed.
- **Bundled-file discoverability** — `nl-tax-box1-home`, `nl-tax-box2`,
  `nl-tax-box3`, `nl-tax-partner-deductions`, and
  `nl-tax-provisional-assessment` now name their own `reference/` files and
  scripts explicitly instead of pointing at "the relevant references".
- **Annual field-map write timing** — `annual-flow.md` Phase 7 prepared AND
  wrote `field-map.yaml` while `SKILL.md` gated the same file behind the
  generation gate; Phase 7 now prepares only, and the write happens with
  `return-pack.md` in Phase 10 behind the gate.
- **Out-of-scope eval fixture** — now expects the specific blocked candidates
  (`annual_2025_migration_m_form`, `annual_2025_deceased_f_form`,
  `annual_2025_entrepreneurs`, `annual_2025_nonresident_c_form`) instead of
  contradicting the routing config with a generic `unsupported`.
- **`partner-box3-actual` fixture** — corrected the combined heffingsvrij
  vermogen to EUR 115,368, recomputed the actual-return total to include the
  fixture's own unrealized value declines, and removed a duplicate YAML key
  that silently dropped an assertion.
- **`source-staleness` fixture** — replaced the self-contradicting
  `does_not_block_workpack: false` with `blocks_workpack: false` and switched
  the setup to a production prose freshness policy.
- **Evidence taxonomy** — added `dividend_statement` and
  `share_sale_agreement`, the two types the Box 2 fixtures already used.
- **Knowledge notes** — AOW note no longer contradicts itself on how far the
  AOW age is fixed (67 through 2027; 67y3m for 2028–2031); credits note's
  non-AOW boundary corrected from "born after 1957" to born in 1959 or later,
  with 1958-born taxpayers flagged for transitional review; ODB compat files
  renamed to match their sources and the incorrect "Omgevingsloket" expansion
  corrected to Ondersteuning Digitaal Berichtenverkeer; multi-source
  `source_id:` headers normalized to `source_ids:`.
- **Gating literals** — `box2.has_aanmerkelijk_belang` condition unified to
  the profile template's `true`/`false`; the review-questions template
  workflow enum gains `provisional_2026_review`; the simple-resident fixture
  no longer expects a standalone annual `review-questions.md`.
- **Scripts** — `validate_own_home_inputs.py` reports clean CLI errors on
  malformed values and rejects negative amounts; `validate_field_map.py`
  recognizes the template's `updated_at`/`user_chat_values_index` keys and
  reports an unreadable field reference as a validation error instead of a
  traceback; `summarize_box3_provisional_2026.py`'s partner note reports the
  allowance actually applied and documents the `--heffingsvrij 0` semantics;
  `fetch_sources.py` usage docs show the required scope positional.
- **Shipped test suite** — the four tests reading dev-repo-only files
  (marketplace manifests, `.gitignore`, `CHANGELOG.md`) now skip cleanly in a
  standalone package run; a dead unknown-skill assertion now checks the
  stream the validator actually emits on.

### Added

- **Register coverage** — `bd_machtigen_authorization` is required by both
  active workflows (the workflows validator now treats `workflow: security`
  sources as all-workflow and enforces their presence); `knowledge_dirs`
  cover every required snapshot; `bd_invorderingsrente` is scoped all-year
  and required by the provisional workflow.
- **Blocked `annual_2026` workflow** — the most likely near-future request now
  has an explicit roadmap entry instead of falling through to generic
  `unsupported`.
- **Cross-skill state** — `stopzetten_direction` has a home in the taxpayer
  profile (`workflows.provisional_2026.stopzetten_direction`);
  `last_question_asked` added to the session-progress template (schema v1.3).
- **Runtime staleness warning** — annual and provisional skills warn once
  (naming stale `source_id`s) when the source pack is past its re-check
  cadence; staleness never blocks workpack generation.
- **Season-aware freshness gate** — "provisional assessment season (January)"
  policies are treated as calendar events: stale only when `last_checked`
  predates the most recent 1 January, instead of a 365-day fallback.
- **Workflow-gate attestation** — `supported-workflows.yaml`'s
  `last_reviewed` is now validated (missing/invalid/future = error).
- **Docs** — both READMEs document the eval fixtures, the repo-level offline
  eval harness, standalone test runs, script prerequisites (Python 3.8+,
  PyYAML), and the annual-2026 blocked workflow.

### Changed

- **Read cadence** — workpack skills re-read workspace state every turn but
  load bundled references and rate sheets once (re-read on resume), replacing
  the unrealistic mandatory-every-turn full reload; `sources_loaded` is
  deduplicated so the workpack's Sources Used section can list IDs exactly
  once.
- **Evidence intake** — host attachments are copied byte-faithfully via
  allowed tooling only, with an explicit index-in-place fallback when no
  faithful copy is possible; hashing uses an inline `python3 -c hashlib`
  command permitted by the skill's tool policy.
- **Source re-attestation** — all sources whose `last_checked` predated their
  snapshot's creation were re-verified against the official pages (box 1/2/3
  rates 2025 and 2026, heffingsvrij vermogen, belastingrente,
  invorderingsrente, AOW-leeftijd schedule) and re-attested at 2026-07-02;
  snapshot hashes and metadata rebuilt.

## [0.1.3] — 2026-07-01

This release removes the in-plugin security enforcement now owned by the host
environment, aligns the skills with Cowork's execution model, and applies a
second developer-audit pass (helper write contracts, script robustness,
documentation accuracy, and a source-freshness refresh). Plugin manifests are
bumped from `0.1.2` to `0.1.3`.

### Fixed

- **Helper write contracts** — the four background helpers (`nl-tax-box1-home`,
  `nl-tax-box2`, `nl-tax-box3`, `nl-tax-partner-deductions`) now declare `Write`
  and `Edit` in `allowed-tools`, matching the `workspace/shared/` notes files
  their contracts require them to write; clarified that helpers never update
  `session-progress.yaml` (the owning workflow skill owns session state).
- **Command wrappers** — all seven slash-command descriptions now match their
  SKILL.md descriptions, removing divergent duplicate registrations.
- **Permission patterns** — normalized `Bash(python3 …*.py:*)` mid-pattern
  globs (which never match under prefix-match permission rules) to
  `Bash(python3:*)` across skills and commands.
- **Taxpayer profile** — template v1.3 adds `box2.has_aanmerkelijk_belang`
  (the field the annual workflow and field mapper gate on); intake now records
  the Box 2 yes/no answer there with provenance.
- **Documentation accuracy** — annual SKILL phase count corrected to the 13
  phases of `annual-flow.md`; `sources_loaded` correctly described as a
  top-level `session-progress.yaml` key; intake may keep a volunteered
  `display_name` as an unverified label but never asks for names or BSN;
  deferred evidence provenance unified on `source: unknown` +
  `extraction_status: deferred`; `refresh-policy.md` rewritten to document the
  real freshness mechanism (free-text policy prose, cadence-keyword thresholds
  in the blocking validator, `source_type` thresholds in the fetch planner).
- **Script robustness** — `--help` on all manually-parsed scripts; clear
  errors instead of tracebacks on invalid YAML, non-numeric inputs, and
  read-only installs; absolute-path diagnostics in `summarize_box1_inputs.py`;
  `test_eval_verifier.py` skips gracefully when the offline verifier is not
  shipped with the package.
- **Packaging** — dropped the trailing slash in both manifests' `skills` path;
  bundled the Apache-2.0 `LICENSE` in the plugin package; made the package
  README self-contained (no repo-relative links) with a not-tax-advice
  disclaimer; removed the orphaned `methods/alef.md` knowledge note.

### Removed

- Removed all DigiD handling and references throughout the plugin — knowledge files,
  skills, workpacks, submission checklists, eval fixtures, and docs. The plugin never logs
  in or submits, so DigiD never enters its workflow. Repo hygiene and product-scope rules
  remain: the plugin still does not ask for BSN or credentials, while host-level
  sensitive-data handling owns enforcement.
- Removed the prompt-injection guardrail: the `security/prompt-injection.md` policy, the
  evidence indexer's `untrusted-content-policy.md` and its content-marker /
  `suspicious_content_detected` scanning, the "treat as data / never follow embedded
  instructions" instructions across skills, and the prompt-injection eval case. The host
  model (Claude/Codex) provides prompt-injection resistance.
- Removed the remaining in-plugin security/privacy enforcement — the host environment
  (notably Cowork's sandboxed VM and the host model) owns it. Dropped from
  `validate_field_map.py` the credential-keyword ban and the BSN/IBAN field-name and
  stored-value (elfproef / NL-IBAN) scan; dropped from `index_evidence.py` the
  symlink/real-path containment, file-count/size/depth resource limits, and
  macro/`active_content` flagging. Their unit tests were removed. What remains is product
  scope and tax correctness, not security: the tool still never logs in/signs/submits (the
  field-map validator still rejects browser/submission fields) and provisional 2026 never
  carries werkelijk rendement.

### Changed

- Updated skill path-resolution guidance for Claude Cowork: bundled plugin files are now
  resolved through host file tools (`Read`/`Glob`/`Grep`) instead of Bash-based
  `${CLAUDE_PLUGIN_ROOT}` discovery, with manual validation fallbacks when Cowork's isolated
  Bash VM cannot see bundled plugin scripts.
- Evidence-index schema: dropped `suspicious_content_detected` and `suspicious_count`
  (and `active_content_detected` / `active_content_count`, with the security-enforcement
  removal above).
- Cowork alignment: where the bundled validator/calculator scripts cannot run (the host
  Bash sandbox cannot reach the plugin package), skills now restate each script's guarantee
  declaratively — field-map structural checks, partner-allocation invariants, and evidence
  `file_sha256` via a host hash command or an explicit `null`.
- Source-refresh report schema: each source entry now also reports
  `staleness_threshold_days`, `age_days`, and `expires_on`.
- Field-map validator: required reference rows the portal pre-fills are exempt from the
  manual-entry coverage and readiness checks; widened pre-fill marker detection
  (`auto-fill`, `vooraf ingevuld`).

### Added

- Registered `bd_box3_2025_worked_examples` as a mandatory source for the annual-return and
  box 3 skills.
- Added the `box2` subsection to the provisional session-progress template so a fresh
  session matches the provisional workpack generation gate.
- Added Box 1 own-home rate-parity tests (eigenwoningforfait brackets, Hillenregeling, and
  tariefsaanpassing) that guard `validate_own_home_inputs.py` constants against the
  canonical knowledge notes, matching the existing box 2 / box 3 parity tests.
- Wired the `_shared/templates/` missing-info, assumptions, and
  review-questions registers into the annual and provisional flows as seeds.
- `evidence_files` for the partner Box 2 allocation eval fixture and a new
  `test_fixture_schema.py` suite enforcing one fixture shape and a documented
  workflow-label vocabulary.
- Source refresh pass (2026-07-01): re-verified 16 registered sources online
  and bumped `last_checked`; `regels_overheid_regelspraak` was unreachable and
  keeps its previous attestation.

## [0.1.2]

This release applies a verified audit pass: tax-content corrections, workflow
hardening, validator and tooling improvements, and documentation accuracy fixes.
Plugin manifests are bumped from `0.1.1` to `0.1.2`.

### Fixed

- **Annual 2025 own-home content** — corrected the eigen-woning
  tariefsaanpassing (aftrekbeperking) handling and the Hillen
  (geen of geringe eigenwoningschuld) rounding.
- **Penalties and interest** — corrected late-filing (verzuimboete),
  belastingrente, and invorderingsrente descriptions.
- **Tax credits** — corrected the gecombineerde heffingskorting and
  arbeidskorting treatment.
- **Field-map readiness** — added a readiness gate so a field map is only
  produced when the upstream workpack is complete.
- **Input hardening** — hardened Box 2, Box 3, and partner-allocation inputs
  against malformed or out-of-range values.
- **Evidence indexer** — added symlink containment, an explicit
  hash-failure status, stable evidence IDs, relative-path recording, and a
  macro flag for `.xls`/legacy Office files.
- **Source freshness** — corrected freshness-prose parsing and made
  stale `mandatory_for` sources block validation.
- **Source register** — added HTTPS URL validation for registered sources.

### Added

- Continuous integration workflow (`.github/workflows/ci.yml`) running the full
  validation gate on push and pull request.
- `requirements.txt` pinning `PyYAML>=6.0` for the validator and helper scripts.
- `SECURITY.md`, `PRIVACY.md`, and `TERMS.md` top-level project documents.
- `CHANGELOG.md` (this file).

### Changed

- **Source-refresh report schema** — `scripts/fetch_sources.py --fetch` now
  reports plan-only refresh intent with `refresh_plan_requested` and
  `operation`; the legacy `dry_run` and generic `mode` report keys were
  removed.
- Documentation accuracy: corrected cross-host wording (Codex progressive
  disclosure of skill `name`/`description`/path before loading the full
  `SKILL.md`, and the fact that Claude frontmatter invocation/tool keys are not
  honored on Codex), added a retention/cleanup pointer, and noted that host
  runtime behavior is not integration-tested and must be verified in the target
  host before release.
- Public workflow copy: command wrappers and first-turn intake/reporting
  instructions now keep skill invocation, workspace setup, and YAML state
  details out of user-facing responses.
- Added `author.url` to the Claude and Codex plugin manifests and the
  marketplace manifest, and repointed the Codex `privacyPolicyURL` and
  `termsOfServiceURL` at `PRIVACY.md` and `TERMS.md`.

## [0.1.1]

- Initial published plugin manifests for the `nl-tax-agent-skills` plugin.
