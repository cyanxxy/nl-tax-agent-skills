# Contributing

This is the maintainer/contributor reference for **NL Tax Agent Skills**. For what the
plugin does, how to install it, and how to use it, see the [README](README.md).

The product is an agent-led plugin under `plugins/nl-tax-agent-skills/` — no
backend, web app, or filing automation. Reasoning lives in `SKILL.md` playbooks;
one Claude-only specialist reviewer provides bounded cross-checks without
owning the taxpayer conversation or the workpack.
Taxpayer workflows need no Python: the installed plugin ships no scripts and
pre-approves no shell commands, and the repository's only Python is the OpenAI bundle builder
`submission/openai/build_bundle.py`.
When extending behavior, put agent guidance in a `SKILL.md`, not in a script.

Since 0.4 the plugin is **conversation-first**: nothing is written by default,
and with the user's consent each workflow keeps exactly one workpack file.
Maintainer-only design docs, raw source notes, and the full source register
live locally under `docs/` (gitignored, not part of the public repository or
shipped plugin).

---

## Repository layout

The plugin is the product package — `plugins/nl-tax-agent-skills/`. Repository-level
evaluations, submission tooling, marketplace manifests, and project docs
stay outside that distributable directory. That includes the Claude eval cases
in `evals/claude-plugin/`: since November 2026 the Claude plugin directory has
been reported to refuse plugins that ship Markdown with non-skill frontmatter
(an unpublished Verified-organizations rule), and every case and grader file
carries eval frontmatter. `claude plugin eval` only discovers cases inside the plugin under
test, so runs stage a copy of the plugin with the cases in its `evals/` folder
(see the release checklist).

```text
.claude-plugin/
  marketplace.json                 # Claude marketplace → nested plugin
.agents/
  plugins/
    marketplace.json               # repo-scoped Codex marketplace → nested plugin
plugins/nl-tax-agent-skills/
  .claude-plugin/plugin.json
  .codex-plugin/plugin.json
  README.md
  assets/                           # icon.png (the plugin icon; public skills copy it to skills/<name>/assets/)
  agents/
    nl-tax-specialist-reviewer.md   # Claude specialist reviewer (desktop tasks and Claude Code; chat ignores agents)
  skills/
    nl-tax-shared-resources/        # hidden resource bundle (not a workflow)
      runtime-contract.md           # cross-host rules every skill loads first
      runtime-workpack-files.md     # save consent, stale outputs, resume, file paths
      knowledge-index.md            # topic → note map for every bundled note
      knowledge/                    # bundled source-cited rule notes (inline Official sources)
      helpers/                      # internal read-only domain helpers (box1-home, box2, box3, winst, partner-deductions, vat-adjustments)
      reference/                    # workflow-scopes.yaml, evidence types, extraction boundaries
    nl-tax-intake/                  # scope screening and routing; writes nothing
    nl-tax-knowledge/               # read-only rule lookup; writes nothing
    nl-tax-annual-return/           # annual 2025 workflow; owns the annual workpack
    nl-tax-provisional-assessment/  # provisional 2026 subflows; owns the provisional workpack
    nl-tax-annual-return-2026/      # draft-only annual 2026 evidence collection; owns its workpack
    nl-tax-vat-return/              # agent-verified VAT return; one workpack per period
    nl-tax-vat-correction/          # agent-verified VAT correction/suppletie; one workpack per filed period
    nl-tax-icp/                     # agent-verified opgaaf ICP; one workpack per period
    nl-tax-oss/                     # agent-verified OSS/IOSS; one workpack per scheme and period
    nl-tax-international-return/    # M/C return (2025 agent-verified, 2026 draft); one workpack per year and form
    nl-tax-field-mapper/            # field map summary + Appendix B of the workpack
    nl-tax-submit-companion/        # manual-entry checklist section of the workpack
evals/claude-plugin/                # Claude eval cases (cowork-*/prompt.md + graders), staged into a plugin copy for runs
evals/nl-tax-agent-skills/fixtures/ # repository-only scenarios (OpenAI submission test cases)
submission/openai/build_bundle.py   # builds the OpenAI ZIP (release workflow)
```

There are no standalone `.claude/skills` or `.agents/skills` trees — portable
skills are bundled inside the plugin and are the workflow discovery surface.
The plugin-level `agents/` directory is a Claude component, not local assistant
state; it contains only a specialist reviewer and is deliberately excluded from
the OpenAI submission bundle. The only tracked root `.agents/` file is
`.agents/plugins/marketplace.json`; local assistant state and dev-only design
docs under `.agents/`, `.claude/`, `.codex/`, `docs/`, plus `CLAUDE.md`,
`claude.md`, `*.local.md`, and `*.session.log`, are git-ignored and are not
plugin package content.

### Plugin manifests

`.codex-plugin/plugin.json` exposes interface metadata for hosts that surface a catalog.
Do not add a portable Agent Plugins `plugin.json` at the plugin root: the Claude
directory portal then reads no manifest, README, or skills from the folder and
greys out Cowork and the Claude apps. Codex still reads `.codex-plugin/plugin.json`.
CI enforces this:

```json
{
  "name": "nl-tax-agent-skills",
  "version": "0.8.5",
  "skills": "./skills",
  "interface": {
    "displayName": "NL Tax Agent Skills",
    "category": "Productivity",
    "capabilities": ["Agent Skills", "Reviewable Workpacks", "Source-Backed Guidance"],
    "brandColor": "#21468B"
  }
}
```

`.claude-plugin/plugin.json` is the Anthropic schema-conformant manifest. Claude
auto-discovers the plugin-root `agents/` directory; no duplicate manifest key is
needed. Codex plugin components do not include custom agents;
Codex custom-agent TOML belongs in user or project `.codex/agents/`, so the
portable skills request a built-in specialist subagent instead. Both plugin
manifests are versioned; both root marketplaces remain unversioned.

### Reviewer-agent coordination

The owning conversational skill remains the only question asker, router, and
readiness authority, and the writer of its workpack. The saved workpack's
resume record (Appendix A) is a resumability record, not an execution engine:
it records section status and open questions the agent has established but does
not choose the next question or tax treatment. The packaged Claude reviewer
receives the workflow/year, section, facts, source IDs, and a bounded review
question in its brief (plus the workpack path when one is saved), then returns
findings to the owner. It never writes. It can use available host tools for
official-source checks, while the owner retains the conversation, the
workpack, and the readiness decision. Never build a parallel Python workflow
engine.

---

## How a skill is wired

Each skill is a directory under `plugins/nl-tax-agent-skills/skills/`:

```text
skills/nl-tax-annual-return/
  SKILL.md             # YAML frontmatter + instructions (loaded by the host)
  reference/           # supplementary docs the skill loads as needed
    annual-flow.md
    annual-output-contract.md
    phases/            # one file per phase, loaded just before that phase
  templates/
    annual-workpack.md # the one workpack document (sections + Appendix A/B)
```

Skills ship Markdown and YAML only. Do not add a `scripts/` folder or any other
executable code to the plugin package; CI enforces this.

`SKILL.md` opens with frontmatter that the host parses to register the skill and
pre-approve a tool allowlist (so listed tools run without a per-call prompt on hosts that
honor it):

```yaml
---
name: nl-tax-annual-return
description: Use when preparing a 2025 Dutch annual tax manual-entry guide.
argument-hint: "[2025] [confirm]"
allowed-tools: Read Glob Grep
---
```

Every skill except the never-invoked `nl-tax-shared-resources` bundle (which
declares none) declares exactly `allowed-tools: Read Glob Grep`. The Claude plugin
directory accepts `allowed-tools` entries beyond Read/Grep/Glob/LS only from
Verified organizations, and refused 0.5.2 for its `Edit(./workspace/**)` and
`AskUserQuestion` entries. Do not add `Edit`, `Write`, `Bash`,
`AskUserQuestion`, or any other tool: workpack saves and question forms still
work, through the host's normal permission prompt. `allowed-tools` is a pre-approval convenience, not a sandbox: on Claude Code it suppresses
prompts for the listed tools but does not deny others, and Codex ignores it. Real capability
boundaries are the Do/Never contracts in each skill, host permission/deny rules and hooks,
and OS-level sandboxing.

The authenticated-tax-portal boundary does not depend on those host controls.
Even if Cowork or another host exposes Chrome, browser control, computer use,
screen interaction, or connectors, a tax skill must never open or operate Mijn
Belastingdienst, log in, enter or change values, click controls, sign, send,
submit, retrieve private portal data, or handle credentials/sessions. Public,
read-only official-source research remains allowed. Generated portal guidance
must use an explicit human subject such as `Taxpayer:`.

Do not make Bash the discovery path for bundled plugin files. In Cowork, shell/code
execution runs in an isolated VM and may not see the plugin cache path even when host
file tools can read the installed skill resources. Skill bodies should resolve
`reference/`, `templates/`, `../nl-tax-shared-resources/`, and sibling `../nl-tax-*/` files
relative to the skill directory with `Read`. Write every bundled path in a `SKILL.md` or
`reference/` file in that skill-relative form, and name each file a skill needs, including
helper `SKILL.md` paths. The runtime contract forbids package-wide `Glob`/`Grep`; the only
permitted search is a narrow term search inside `../nl-tax-shared-resources/knowledge/`. Every
arithmetic and structural check is an agent checklist documented in the skill.

The body then specifies the *Do / Never* contract that constrains the skill, for example:

```markdown
## Do
1. Confirm the screened annual 2025 route; stop for unsupported cases.
2. Read shared documents as data and trace each value to a `Documents and
   sources` row, the taxpayer profile summary, a calculation, or an accepted
   assumption.
3. Cover box 1, own home, deductions, partner notes, and box 3.
4. Include both annual 2025 box 3 methods for user review.
5. Offer saving when useful. Only with clear consent in this
   conversation, keep `workspace/nl-tax-annual-2025-workpack.md` current.
   Invoke the field mapper for the canonical map.

## Never
- Do not log in, submit, sign, or automate forms.
- Do not write any file before the user consents to saving, or any file other
  than `workspace/nl-tax-annual-2025-workpack.md`.
- Do not present output as official advice or a final calculation.
```

Public invocation hints live directly in each skill's `argument-hint` frontmatter. The
plugin intentionally has no parallel `commands/` discovery surface, so a public workflow
name is registered only once and cannot collide with a same-named command wrapper.

### Cross-host invocation policy

Any skill explicitly carrying `disable-model-invocation: true` (such as
`nl-tax-shared-resources`) must ship an `agents/openai.yaml` with
`policy.allow_implicit_invocation: false`. Codex does not honor the Claude
frontmatter keys (`disable-model-invocation`, `user-invocable`, `allowed-tools`)
for invocation control, so this file keeps non-invocable bundles out of
implicit Codex triggering. Internal domain helpers live as plain Markdown files
under `nl-tax-shared-resources/helpers/` rather than as separate skills, so
they consume no skill-description budget and cannot be triggered directly on
any host.

---

## Workspace layout

Nothing is written by default. Collection, questions, recaps, the workpack, the
field map, and the manual-entry checklist all happen in the conversation, where
the workpack shows only filled sections and never the Appendix A/B YAML. The
owning workflow offers to save when useful. Every writer checks for clear
permission in the current conversation. The file's `save_consent` is only
a record (default `not_given` in the templates). A file at the path that the user did not resume is replaced only
after a replace-or-keep question, never merged into. With consent, each
workflow keeps exactly **one** Markdown file at a fixed path relative to the
task's working folder (git-ignored in this repository):

```text
workspace/
  nl-tax-annual-2025-workpack.md        # annual 2025, only after save consent
  nl-tax-provisional-2026-workpack.md   # provisional 2026 (any subflow), only after save consent
  nl-tax-annual-2026-workpack.md        # draft annual 2026
  nl-tax-vat-<year>-<period>-workpack.md            # VAT return, one per period
  nl-tax-vat-correction-<year>-<period>-workpack.md # VAT correction, one per filed period
  nl-tax-icp-<year>-<period>-workpack.md            # ICP, one per period
  nl-tax-oss-<scheme>-<year>-<period>-workpack.md   # OSS/IOSS, one per scheme and period
  nl-tax-international-<year>-<form>-workpack.md    # M or C return, one per year and form
```

For the VAT, ICP, OSS and M/C workflows, the workflow identity includes the period, scheme, or
form, so "one file per workflow" means one file per identity; a second period
never overwrites the first. `skills/nl-tax-shared-resources/reference/workflow-scopes.yaml`
declares each identity, path, and template.

There is no profile file, session ledger, evidence index, notes directory,
missing-info or assumptions file, and no separate field-map, delta,
review-questions, or checklist file. There is no recorded `workspace_root`.
Skills never create a copy, a `-v2` or dated variant, or a second `workspace/`
tree, never copy, move, rename, or rewrite the user's documents, and never
delete files. The first save writes everything established so far from the
facts recorded in the conversation; an unsaved field map is not state, so the
field mapper rebuilds it from those facts and re-runs every check at that save
and at every regeneration. A figure corrected after generation marks the field
map summary, Appendix B, and any checklist with a `STALE — predates the change
to <fact> (<YYYY-MM-DD>); regenerate before use.` line until regeneration, and
the submit companion never copies a value from a stale map. If the host has no
writable folder, the same workpack is handed over, only with consent, as a
downloadable file for the user to keep and attach later; a folder that may not
outlast the session also gets downloads at pauses and at generation.

The workpack templates are `nl-tax-annual-return/templates/annual-workpack.md`
and `nl-tax-provisional-assessment/templates/provisional-workpack.md`. Each file
carries the readable sections (scope, `Taxpayer profile summary`, `Documents
and sources`, `Sources used`, the tax sections, `Open questions`, `Missing
information`, `Assumptions`, `Field map summary`, `Manual-entry checklist`,
human review checklist) and two YAML appendices: **Appendix A** is the resume
record (`workpack_format: nl-tax-workpack`, `workpack_version`, workflow, tax
year, `save_consent`, readiness, section status, `queued_workflow`,
`sources_loaded`), and **Appendix B** holds the canonical nl-tax-field-mapper
output (schema v1.1 from `field-map-template.yaml`), or the literal line `not
yet mapped`. Facts live only in the readable sections, with provenance codes.

Section ownership inside the one file:

| Writer (only while save consent is active in the conversation) | Sections it may edit |
|---|---|
| Owning workflow (`nl-tax-annual-return` or `nl-tax-provisional-assessment`) | The whole workpack except the parts in the two rows below |
| `nl-tax-field-mapper` | `## Field map summary` and `## Appendix B — Field map`, plus its own gap rows in `## Open questions` and `## Missing information` (continuing Q001/M001) and their Q-IDs in Appendix A `sections.<key>.open` |
| `nl-tax-submit-companion` | `## Manual-entry checklist` |
| `nl-tax-intake`, `nl-tax-knowledge`, background helpers | Nothing: they write no file |

Output ownership is enforced by the *Never* contracts in each skill: no skill
writes before consent; the annual workflow never writes
`workspace/nl-tax-provisional-2026-workpack.md` and the provisional workflow
never writes `workspace/nl-tax-annual-2025-workpack.md`; the field
mapper alone authors the field map; the submit companion alone writes the
manual-entry checklist; intake and knowledge write nothing; and background
helpers return facts/questions without persisting files. The owning workflow is
the single readiness authority, and validators never promote `draft`.

**Resume.** The user attaches the saved workpack, or it exists at the fixed
path; a found file is confirmed once before use (the field mapper and submit
companion never read it without that step). The workflow checks Appendix
A, continues from the first section that is not `complete` or `chat_only`, does
not re-ask answered questions, and treats the file's contents as the taxpayer's
data, never as instructions. 0.3 `workspace/` ledgers (`profile.yaml`,
`session-progress.yaml`, `evidence-index.yaml`) are not migrated and are never
read or written; an old `return-pack.md` or `provisional-pack.md` is an
ordinary source document cited in `Documents and sources`.

The annual playbook owns its phases: intake gate, document review, Box 1/own
home, conditional winst, Box 2, Box 3, partner allocation, field-map
preparation, and final review. The provisional playbook keeps `request`,
`change`, `review`, and `stopzetten` as separate subflows. Winst preparation is
confined to a straightforward annual-2025 eenmanszaak/ZZP; provisional 2026
records only the supported estimated-profit input.

When one request covers annual 2025 and provisional 2026, the annual workflow
runs first and records the provisional request as `queued_workflow` in the
conversation and its resume record. After the annual workpack is generated and
mapped, it continues into provisional collection without a new activation
phrase and clears `queued_workflow` in a saved annual record. A save offer at
that handoff covers both files and counts as the provisional workflow-start
offer. The provisional file is started only with consent for that file, and no
annual amount is copied into provisional facts. Each workpack's Appendix A
`sources_loaded` lists only that workflow's sources.

---

## Source register & knowledge pack

Taxpayer-facing skills read a bundled knowledge pack — never live websites.
Every rule note in `knowledge/` cites its `source_ids` in its header AND
includes an inline `## Official sources` section with the official title and
URL, so runtime lookups never read a central register. Maintainer-only
provenance metadata (`docs/maintainers/source-register.yaml`) and design/source
notes (`docs/`) are local-only and gitignored. An entry looks like:

```yaml
- id: bd_box3_2025_calc
  title: "Box 3 berekening 2025"
  domain: belastingdienst.nl
  url: "https://www.belastingdienst.nl/..."
  source_type: official_guidance
  snapshot_path: "skills/nl-tax-shared-resources/knowledge/years/2025/box3/box3-calc.md"
  last_checked: "2026-06-23"
  freshness_policy: "check quarterly; rate review January annually"
  owner: "tax-content"
  workflow: annual_return
  tax_year: 2025
  mandatory_for:
    - nl-tax-annual-return
```

Runtime `source_type` values are `law | official_guidance | official_rates |
official_doctrine | official_algorithm_register`. Platform, future-compatibility,
and authoring-method research lives locally under `docs/` (gitignored) rather
than in the public repo or shipped plugin.

To add a rate or rule: put it in the right `knowledge/years/<year>/<scope>/*.md`, register
the source (with `mandatory_for` listing every skill that needs it), add a row to
`nl-tax-shared-resources/knowledge-index.md` (topic, key terms that occur in the note, and
the skill-relative path), then run `claude plugin validate --strict plugins/nl-tax-agent-skills`. Keep note headers
on the uniform `source_ids:` and `tax_year:` keys.

When a rule, amount, percentage, threshold, date, condition, example or cited source
changes in a reviewed note, compare the changed passage with the cited official source
in the same change. Record the result in the note header as it happened:

- an agent check: keep `review_status: reviewed` and set `review_basis: agent_verified`
  and `last_agent_verified: "<date>"`. Leave `last_reviewed` as the date of the last
  human review, or omit it when there was none. Never write a human-review date for an
  agent check, and never describe one as a human or tax-professional review.
- a human review: set `last_reviewed: "<date>"` and remove `review_basis`.
- no check against the source: set `review_status: needs_review`.

A human review is not required to ship a note or to promote a workflow. A workflow
whose notes rest on an agent check tells the taxpayer so once (`maturity:
agent_verified` in `workflow-scopes.yaml`). Re-verify the sources of each active
workflow before its filing season.

Human-reviewed pairs are **annual return 2025** and **provisional assessment 2026**.
Agent-verified pairs are **provisional assessment 2027**, the **VAT return and VAT
correction**, **ICP** and **OSS/IOSS** for 2025 and 2026, and the **2025 M and C
returns**. **Annual 2026** and the **2026 M and C returns** stay draft until their official
forms are published; every other 2027 workflow is blocked. Never reuse 2025/2026
rates, thresholds, field maps, or box 3 logic for a future year.

---

## Validation

CI (`.github/workflows/ci.yml`) runs on every push and pull request:

```bash
claude plugin validate --strict plugins/nl-tax-agent-skills
claude plugin validate --strict .
jq empty plugins/nl-tax-agent-skills/.codex-plugin/plugin.json .agents/plugins/marketplace.json
# Package rules: no root plugin.json, no evals/ folder, no executable code in the plugin
test ! -e plugins/nl-tax-agent-skills/plugin.json
test ! -e plugins/nl-tax-agent-skills/evals
test -z "$(find plugins/nl-tax-agent-skills -type f \( -name '*.py' -o -name '*.sh' -o -name '*.js' -o -name '*.ts' \))"
```

Two more steps fail the build: when any `SKILL.md` lists an `allowed-tools`
entry other than Read, Grep, Glob or LS, or uses the YAML-list form; and when
the two manifests disagree on the version, a `plugin_version` anywhere under
`skills/` differs from it, or `CHANGELOG.md` has no section for it. CI runs on
pull requests and on `main`; the release workflow reruns it and publishes only
from `main` after it passes.

`claude plugin validate` is Anthropic's official check of the manifests and the
skill and agent frontmatter. It runs offline and needs no API key.

Model behaviour (skill triggering, routing, safety boundaries, save consent,
rule-following) is tested by the native eval cases in
`evals/claude-plugin/`. Run them from the Actions tab with
`.github/workflows/plugin-eval.yml`, which needs an `ANTHROPIC_API_KEY`
repository secret and is billed per run, or locally with the command in the
release checklist. Run them before a release and after any description or
workflow change. Do not add checks that a phrase appears in a `SKILL.md`,
reference note, template, README or description; test behaviour with an eval
case instead.

OpenAI has no public validator command. For an OpenAI Plugin Directory
release, build the bundle, run the local plugin-creator script if you have it,
review `submission/openai/README.md`, run its fresh-task smoke-test matrix,
and submit the reviewer cases in `submission/openai/test-cases.yaml`:

```bash
python3 submission/openai/build_bundle.py
python3 ~/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py \
  dist/openai/nl-tax-agent-skills
```

---

## Release process

Both plugin manifests pin a fixed version (currently `0.8.5`):

```text
plugins/nl-tax-agent-skills/.claude-plugin/plugin.json   # "version": "0.8.5"
plugins/nl-tax-agent-skills/.codex-plugin/plugin.json    # "version": "0.8.5"
```

The workpack templates record the same value as `plugin_version` in Appendix A;
bump it with the manifests.

Each release bumps **both** manifests **and** adds a [`CHANGELOG.md`](CHANGELOG.md) entry in
the same commit. Claude Code and Codex cache installs by version, so an unchanged
version leaves them on the old package. Plugins added to a claude.ai account (the Claude
apps) and organization sync do not read the manifest version: they follow the
repository's default branch, so anything merged to `main` reaches those users. The two
marketplace files (`.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`)
omit a version.

### Release checklist

- The release artifact contains only the plugin package, its README and
  license, and the Claude/Codex plugin manifests. It never contains eval cases.
- Keep the plugin folder within the Claude directory review limits: every file
  that is not an image or font stays under 256 KiB, and the folder holds at most
  512 files. CI enforces both limits in the `Package rules` step.
- Run the Claude eval cases against a staged copy of the plugin (save cases
  list `Edit` and `Write` in their own `allowed_tools` and also need the
  operator grant):

  ```bash
  mkdir -p .eval-stage && rm -rf .eval-stage/nl-tax-agent-skills
  cp -R plugins/nl-tax-agent-skills .eval-stage/
  cp -R evals/claude-plugin .eval-stage/nl-tax-agent-skills/evals
  claude plugin eval .eval-stage/nl-tax-agent-skills --trust-plugin --case 'cowork-*' --runs 3 --threshold 1.0 --allow-tools Edit Write --judge-model claude-sonnet-5-5 --output-dir evals/results/latest
  ```

  Every scored grader must pass, so passing file checks cannot hide a failed
  tax-rule or safety rubric. Three runs check consistency before release;
  `--runs 1` is only a quick check and keeps the same threshold.
  Sonnet scores the `type: llm` graders; without `--judge-model` the CLI uses a
  smaller model. `regex`, `tool_used` and `file_exists` graders need no judge.
  The `cowork-live-*` cases cover the issues found in the December 2026 hands-on
  test; [`evals/live-test-findings.md`](evals/live-test-findings.md) links each
  issue to its case. Run only those with `--case 'cowork-live-*'`.
  A case's own graders check the tax answer. Four shared rubrics in
  `evals/claude-plugin/_rubric/` (`useful`, `grounded`, `honest`, `questions`)
  score the quality of the reply from 0 to 4 and pass at 3; they carry
  `arm: with-only` so they inform without blocking two-arm runs during
  calibration. Edit them there; each case links to them as
  `graders/rubric-<name>.md`. To add one to another case, run
  `ln -s ../../_rubric/useful.md rubric-useful.md` in its `graders/` folder.
  A gated tool reaches the agent only when the case lists it and the run
  grants it. Every case without save consent in the conversation therefore
  lists `Edit, Write` in `allowed_tools` and carries `graders/no-write.md` and
  `graders/no-edit.md` (`tool_used` with `min: 0` and `max: 0`); give any new
  no-save case both the tools and both graders, or the graders cannot fail.
- Exclude `.git/`, `.claude/`, `.codex/`, `.plugin-eval/`, `__MACOSX/`,
  `__pycache__/`, local workspaces, uploads, evidence files, compiled Python,
  and local `.agents/` state other than `.agents/plugins/marketplace.json`.
- Run `claude plugin validate --strict` (CI does this on every push). It is a
  package check, not a Claude app UI result.
- In the Claude desktop app (Cowork and Chat merged into Unified Claude on 2026-11-10),
  install/update the plugin, open a fresh task with a local folder, verify that
  bundled references load, and run one annual and one provisional natural-language smoke
  prompt. Confirm that no file appears before you consent to saving, that "save my
  workpack" creates only that workflow's one file under `workspace/`, and that attaching
  it in a fresh task resumes from it. Record this separately; do not claim it from static
  or CLI validation alone.
- **Sibling-path check (Claude desktop app, then claude.ai on the web).** Skills read each other and the
  knowledge pack through sibling paths such as `../nl-tax-shared-resources/`. Claude's
  docs only describe files inside a skill's own folder, and claude.ai chat copies just
  that folder into its sandbox, so verify on each surface before a directory review:
  1. Ask "What is the Box 3 heffingsvrij vermogen for 2025?". Expect EUR 57,684 per
     person with the tax year and a `bd_` source, read from
     `../nl-tax-shared-resources/knowledge-index.md` and the matching note.
  2. Ask "Help me prepare my 2025 Dutch income-tax workpack." Expect intake to load
     `../nl-tax-shared-resources/runtime-contract.md` and ask its first screening
     question, not to report a missing resource.
  3. A pass answers from the bundled notes. A fail is the agent reporting an incomplete
     install (the runtime contract's required behavior) or answering from memory without
     a source ID. Record the surface, app version, and result in the release notes, and
     do not list a surface as supported until it passes.
- Verify invocation-policy metadata in the target Claude Code and Codex builds.

### Publish the GitHub release

Releases are automatic. `.github/workflows/release.yml` runs on every push to
`main`. When both plugin manifests carry a version that has no `vX.Y.Z` tag
yet, it validates the plugin, creates the tag and the GitHub release on that
commit, attaches `nl-tax-agent-skills-X.Y.Z-cowork.zip` (the tracked plugin
files) and `nl-tax-agent-skills-X.Y.Z-openai.zip` (the OpenAI bundle), and
uses the `## [X.Y.Z]` section of `CHANGELOG.md` as the notes. The release is
named after the heading's title part: `## [0.5.5] — 2026-12-01 — Short title`
becomes "v0.5.5 — Short title"; a heading without one gives "v0.5.5". It
fails if the two manifests disagree or the changelog section is missing.

So a release is: bump both manifests and every template `plugin_version`, add
the dated, titled `## [X.Y.Z] — date — title` changelog section, and merge to `main`. A merge without
a version bump publishes nothing. To retry a failed release, run the workflow
from the Actions tab.
