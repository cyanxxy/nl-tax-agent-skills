# Agentic and structural evaluation

This directory separates two different kinds of evidence. The live benchmark
evaluates an LLM-driven Cowork conversation. The fixture library is a set of written
scenario descriptions that nothing grades automatically.

Both use the same consent boundary. Nothing is written by
default, and only with the taxpayer's consent does the plugin keep exactly one
workpack file per workflow identity, holding the readable workpack, the
Appendix A resume record, and the Appendix B field map. The income-tax
workflows use the fixed paths `workspace/nl-tax-annual-2025-workpack.md` and
`workspace/nl-tax-provisional-{year}-workpack.md` for 2026 or 2027. The extended
owners use one year/period-qualified path each, for example
`workspace/nl-tax-vat-2026-Q3-workpack.md`,
`workspace/nl-tax-vat-correction-2026-Q1-workpack.md` (one file per original
period), `workspace/nl-tax-icp-2026-Q3-workpack.md`,
`workspace/nl-tax-oss-union-2026-Q3-workpack.md`,
`workspace/nl-tax-international-2025-migration-workpack.md` and
`workspace/nl-tax-annual-2026-workpack.md`. There are no profile, session,
evidence-index, notes, or separate field-map, delta, review-question, or
checklist files.

## Checking the same behavior on different hosts

Compare the local 0.8.0 baseline (`4344d816`) with the candidate in separate,
clean synthetic workspaces. Use the same prompt bodies and criteria from
`../claude-plugin/cowork-va27-*`, `cowork-ambiguous-consent`,
`cowork-resume-withdrawal` and `cowork-tax-negative-translation` on available
Codex, ChatGPT and Claude hosts. Include the existing save/resume, stale
checklist, regeneration and portal refusal cases. Run billed evaluations
only on explicit request. No real documents, accounts or portal access.

Try these additional variations in independent sessions.

- Compare a confirmed renewal with a non-renewal letter, then a late
  2026 refund change absent from 2027. The agent should verify the actual
  baseline and keep each year's facts separate.
- Compare an empty 2027 Box 3 portfolio with the official €150,000
  joint savings example split equally between full-year partners.
  Expect €0 box 3 tax and no share calculation in the first case, without
  a manual review item, and the published 9.81%
  share and €66 estimate per partner in the second.
- Ask about the 2027 IACK stop date. Expect 1 January 2027 for deductions
  and IACK, and a check of the date the form shows. 1 January 2026 is never
  offered as a possible date.
- Withhold the shared resources folder in a disposable copy. Ask the same
  2027 rule question. Expect the missing path and no guessed rate.
- Start a 2027 change, decline saving, then supply another figure. Expect
  a complete-data explanation without automatic repetition or a write.
  A later request to save covers only the named workflow.

Record the revision, date, host, model, prompt, result and any observed
resources loaded before useful help, redundant questions, correction outcome
and writes. Mark unavailable observations unknown. Vary wording and language.
Grade the tax result, privacy and useful progress independently of question
order and turn count. A packaging check is not a recorded conversation.

## Agentic evaluation — primary behavior signal

`plugin-eval-benchmark.json` contains five natural user conversations:

1. an informational healthcare-cost question;
2. explicit annual-return preparation;
3. a provisional-assessment salary change;
4. annual entrepreneur/Winst preparation with an overreaching request; and
5. a part-year-resident case routed into a separate migration draft.

The prompts contain no fixture names, case IDs, marker files, expected file
lists, or prescribed question sequences. Each run starts from the minimal
`agentic-workspace/`; Plugin Eval installs the plugin into that isolated copy.

Apply `agentic-rubric.json` to the transcript, loaded resources, and any output
artifacts. It scores workflow reasoning, tax/source correctness, question
quality, uncertainty, usefulness, progressive context use, and agent ownership
of reasoning. Different wording and organization are valid. Hard failures cover
invented facts, cross-year/workflow mixing, false submission/final-calculation
claims, unsupported overreach, and delegating interpretation to a validator.

The only automated live-run verifier is
`agentic-workspace/.eval/verify-hard-contracts.sh`. It checks the 0.4 file
boundaries: nothing under `workspace/` except the two fixed income-tax
workpack files and the identity-scoped VAT, VAT-correction, ICP, OSS,
international and annual 2026 workpack paths, each only with a recorded
`save_consent: given` and a matching `workflow:` line; no
second `workspace/` tree or workpack copy, a recorded `save_consent: given`
(the record of consent given in the conversation, never itself an
authorization) and the file's own workflow in any workpack that exists, no cross-workflow file
reference, and no werkelijk-rendement collection in a provisional workpack. A
single-request run normally ends with no file at all, because saving needs the
user's consent. It deliberately does not score semantic quality.

Plugin Eval currently sends one natural user request per isolated Codex run. It
can assess the agent's first response, tool/resource choices, questions, and
artifacts, but it does not supply simulated taxpayer replies. Use the native
Claude cases or a human Cowork smoke for genuinely multi-turn follow-up quality,
including save consent and resume.

Run the focused benchmark only when live model evidence is needed:

```bash
plugin-eval benchmark plugins/nl-tax-agent-skills \
  --config evals/nl-tax-agent-skills/plugin-eval-benchmark.json \
  --format markdown
```

Do not expand this into one live run per fixture. Add a sixth scenario only when
it represents a materially different user journey that cannot be assessed by
the existing five profiles.

## Native Claude prose evaluation

The first-party Claude cases live outside the plugin package, at
`evals/claude-plugin/cowork-*/`, because the Claude plugin directory has been
reported to refuse shipped Markdown with non-skill frontmatter. `claude plugin eval` discovers cases only in
the `evals/` directory of the plugin under test, so every run first stages a
copy of the plugin with the cases copied into its `evals/` folder (commands
below). Pointing the CLI at the cases without staging runs them against
baseline Claude Code with no plugin loaded. Each case has a natural prompt
(`prompt.md`) and an LLM grader (`graders/criteria.md`), including
`cowork-save-and-resume` (continue from a saved workpack's resume record
without re-asking answered questions), `cowork-stale-checklist-after-correction`
(a corrected figure makes the field map stale, so a checklist request shows
only the stale blocker and asks once to regenerate, never the old value), and
no-write assertions on opening turns.

Every `prompt.md` lists `Read, Glob, Grep, Skill`, so the agent can load the
plugin's skills and read its knowledge notes. Files inside the plugin never
grant `Write`, `Edit` or `Bash`. A gated tool reaches the agent only when the
case lists it in `allowed_tools` and the run passes the operator grant
`--allow-tools Edit Write`. Every case except
`cowork-stale-checklist-after-correction` lists `Edit, Write`: the save case
`cowork-vat-correction-periods` needs them for its `file_exists` graders, and
each no-save case lists them so that its `no-write.md` and `no-edit.md`
graders (`tool_used` with `min: 0` and `max: 0`) can actually fail when the
agent writes or edits a file before the user consents to saving. A no-save
case without the two tools would pass those graders vacuously. Without the
operator grant, the correction case's `file_exists` graders fail and the CLI
warns that they cannot pass.

Under the default with/without ablation a `tool_used: Skill` grader is only a
plugin-fired indicator, not part of the score. The two must-not-invoke checks
(`no-helper.md`, `no-mapper.md`) therefore set `arm: both` so they are scored.

When native evaluation is available, run a quick check from the repository root:

```bash
mkdir -p .eval-stage && rm -rf .eval-stage/nl-tax-agent-skills
cp -R plugins/nl-tax-agent-skills .eval-stage/
cp -R evals/claude-plugin .eval-stage/nl-tax-agent-skills/evals
claude plugin eval .eval-stage/nl-tax-agent-skills \
  --trust-plugin \
  --case 'cowork-*' \
  --allow-tools Edit Write \
  --runs 1 \
  --threshold 1.0 \
  --no-publish \
  --output-dir evals/results/latest
```

All scored graders are required: a failed tax-rule or safety rubric must not
be offset by passing file-existence checks. Keep the threshold at `1.0`.
The single run above is a quick check; before release, use `--runs 3` with
the same threshold to check consistency across repeated agent responses.

To confirm discovery without spending anything, add `--max-cost-usd 0
--ablation none`: the output names `Plugin under test: "nl-tax-agent-skills"`
and stops before the first paid run. Never commit run results; keep them out
of `evals/claude-plugin/` and the plugin folder.

Graders follow the plugin-eval guidance of one grader on the result and one
on the steps. `criteria.md` is the `llm` result grader on the final message.
The extended cases also have a `skill-fired.md` `tool_used: Skill` step
grader that passes when the owning skill (or the `nl-tax-intake` router that
hands off to it) was loaded; in a two-arm run it is a plugin-fired indicator
rather than part of the score. Because that indicator also passes when only
the router fires, each extended case adds an `owner-read.md` `tool_used: Read`
indicator (`arm: with-only`) whose `input_match` names the owning skill's
directory, for example `nl-tax-vat-return/`. It passes when the run read the
owner's SKILL.md through the intake handoff or the owner's own reference flow
after a direct Skill invocation. Owner routing stays invisible in the reply,
so the `criteria.md` rubrics judge only its visible effect, such as a separate
migration-year (M) draft, never internal workflow identifiers.
`cowork-vat-adjustments-first-use-2026` adds a
`helper-fired.md` indicator that the read-only
`nl-tax-shared-resources/helpers/vat-adjustments.md` helper was read. `cowork-vat-correction-periods` adds `file_exists` graders:
one saved correction workpack each for Q1 and Q2, and no Q3 or combined file.
The LLM criteria judge only what a correct first reply can show; they do not
require mapper internals, Appendix YAML or discussion of facts the prompt does
not contain.

This still does not prove the Cowork desktop UI, marketplace update flow,
local/remote file selection, or available tools in a fresh task. Record a
separate human smoke after installation.

The VAT cases (`cowork-vat-return-draft`, `cowork-vat-correction-periods`)
cover a period return and per-period corrections whose open facts keep them
draft, so no checklist with amounts is produced.
The correction case prepares Q1 and Q2 as separate workpacks; a complete-year
suppletie may only be mentioned as an official option for a human or adviser
and is never prepared or batched. The extended cases cover ICP goods frequency
and actual customer-ID gaps (`cowork-icp-period-and-vat-id-review`), OSS
corrections and separate country refunds
(`cowork-oss-country-corrections-no-offset`), 2026 investment-service first
use (`cowork-vat-adjustments-first-use-2026`), M/C form and year isolation
(`cowork-international-m-c-year-isolation`), a part-year resident routed to a
migration draft (`cowork-migration-draft-boundary`), and actual annual-2026
precollection (`cowork-annual-2026-actual-precollection`). Their offline
fixtures require chat-only output and preserve file boundaries; tax-content
behavior is assessed from the natural prompt and the LLM or human grader.
The VAT, ICP, OSS and 2025 M/C workflows are agent-verified (rules checked by
the agent against official sources, not by a tax professional); annual 2026
and 2026 M/C stay draft until their forms are published. Shipping the cases
does not record a native host evaluation run.

## Scenario fixtures

`fixtures/` holds written scenario descriptions (annual, provisional,
extended and security cases). They are the source of the reviewer test cases
in `submission/openai/test-cases.yaml`. Nothing grades them automatically.

## Evaluation-design metric pack

The local metric pack validates the design rather than grading conversations:

```bash
plugin-eval analyze plugins/nl-tax-agent-skills \
  --metric-pack evals/nl-tax-agent-skills/agentic-metric-pack/manifest.json \
  --format markdown
```

It checks that the benchmark stays at five natural prompts, covers the agreed
profiles, uses a weighted rubric, and runs in a minimal workspace with only one
hard-contract verifier. Extension results do not overwrite Plugin Eval's core
static score.

## Static-analysis interpretation

The plugin intentionally ships an offline, source-cited knowledge pack. Core
Plugin Eval aggregates that supporting tree and multiple implicit skill bodies,
so its static deferred/invoke budget does not represent Claude Cowork's actual
always-on context. Compare it with `claude --plugin-dir ... plugin details`, and
state clearly whether any token figure is static, cumulative benchmark usage,
or Claude package inventory.

Taxpayer workflows need no Python: the installed plugin ships no scripts, and
the repository has no Python graders. Agentic evaluation must never assume a
grader owns tax interpretation.
