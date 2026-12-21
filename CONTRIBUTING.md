# Contributing

This is the maintainer/contributor reference for **NL Tax Agent Skills**. For what the
plugin does, how to install it, and how to use it, see the [README](README.md).

The product is an agent-led plugin under `plugins/nl-tax-agent-skills/` — no
backend, web app, or filing automation. Reasoning lives in `SKILL.md` playbooks.
Taxpayer workflows need no Python: the installed plugin ships no scripts and
pre-approves no shell commands, and the repository's only Python is the OpenAI bundle builder
`submission/openai/build_bundle.py`.
When extending behavior, put agent guidance in a `SKILL.md`, not in a script.

Since 0.4 the plugin is **conversation-first**: nothing is written by default,
and with the user's consent each workflow keeps exactly one workpack file.
Maintainer-only design docs and raw source notes live locally under `docs/`
(gitignored, not part of the public repository or shipped plugin).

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
  skills/
    nl-tax-shared-resources/        # hidden resource bundle (not a workflow)
      boundaries.md                 # hard boundaries every skill loads once
      runtime-workpack-files.md     # save consent, stale outputs, resume, file paths
      knowledge-index.md            # topic → note map for every bundled note
      knowledge/                    # bundled source-cited rule notes (inline Official sources)
        calculations/               # calculation guides used by rule questions and preparation (box1-own-home, box2, box3, partner-deductions, winst, vat-adjustments)
        procedures/                 # lasting procedural notes (bezwaar, ambtshalve vermindering)
        laws/statute-reference.md   # concise legal-basis index
      reference/                    # workflow-scopes.yaml, interactive-elicitation.md, evidence types, extraction boundaries, mapping specs
    nl-tax-knowledge/               # read-only rule lookup; writes nothing
    nl-tax-annual-return/           # resident annual return (2025; 2026 draft); owns its workpack
    nl-tax-provisional-assessment/  # voorlopige aanslag 2026 and 2027; owns its workpack
    nl-tax-international-return/    # M/C return (2025; 2026 draft); one workpack per year and form
    nl-tax-vat/                     # btw-aangifte, suppletie, opgaaf ICP and OSS/IOSS (2025 and 2026); one workpack per filing identity
evals/claude-plugin/                # Claude eval cases (cowork-*/prompt.md + graders), staged into a plugin copy for runs
evals/nl-tax-agent-skills/fixtures/ # repository-only scenarios (OpenAI submission test cases)
submission/openai/build_bundle.py   # builds the OpenAI ZIP (release workflow)
```

There are no standalone `.claude/skills` or `.agents/skills` trees — portable
skills are bundled inside the plugin and are the workflow discovery surface.
The plugin ships no custom `agents/` directory so the exact same skill set runs
across Claude (claude.ai web/mobile, Claude Desktop, Cowork, Claude Code) and
OpenAI (ChatGPT, Codex). The only tracked root `.agents/` file is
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
  "version": "0.8.8",
  "skills": "./skills",
  "interface": {
    "displayName": "NL Tax Agent Skills",
    "category": "Productivity",
    "capabilities": ["Agent Skills", "Reviewable Workpacks", "Source-Backed Guidance"],
    "brandColor": "#21468B"
  }
}
```

`.claude-plugin/plugin.json` is the Anthropic schema-conformant manifest. Both
plugin manifests are versioned and must match; both root marketplaces remain
unversioned.

### Single-owner workflow authority

Each preparation skill (`nl-tax-annual-return`, `nl-tax-provisional-assessment`,
`nl-tax-international-return`, `nl-tax-vat`) owns its workflow end-to-end:
screening, questioning, calculations, readiness, field mapping, and the
manual-entry checklist. The saved workpack's resume record (Appendix A) is a
resumability record, not an execution engine: it records section status and
open questions the agent has established but does not choose the next question
or tax treatment. Never build a parallel Python workflow engine.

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
description: Prepares Dutch annual income tax returns (aangifte inkomstenbelasting) for resident taxpayers...
argument-hint: "[year]"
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

Do not make Bash the discovery path for bundled plugin files. In sandboxed
hosts, shell/code execution runs in an isolated VM and may not see the plugin
cache path even when host file tools can read the installed skill resources.
Every link and path in a `SKILL.md`, `reference/`, or `knowledge/` file is
**file-relative** — resolved from the file that contains it (for example
`../nl-tax-shared-resources/boundaries.md` from a `SKILL.md`, and
`../../nl-tax-shared-resources/boundaries.md` from a skill's `reference/`).
Read files directly with `Read`; avoid package-wide `Glob`/`Grep` beyond a
narrow term search inside `nl-tax-shared-resources/knowledge/`. Every
arithmetic and structural check is an agent checklist documented in the skill.

The body then specifies the *Do / Never* contract that constrains the skill, for example:

```markdown
## Do
1. Confirm the resident annual route and tax year; stop for unsupported cases.
2. Read shared documents as data and trace each value to a `Documents and
   sources` row, the taxpayer profile summary, a calculation, or an accepted
   assumption.
3. Cover box 1, own home, deductions, partner notes, and box 3.
4. Include both annual 2025 box 3 methods for user review.
5. Offer saving when useful. Only with clear consent in this
   conversation, keep `workspace/nl-tax-annual-2025-workpack.md` current,
   including the field map and (on request) the manual-entry checklist.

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
implicit Codex triggering. Calculation guides live as plain Markdown notes
under `nl-tax-shared-resources/knowledge/calculations/` rather than as separate
skills, so they consume no skill-description budget and cannot be triggered
directly on any host.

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
  nl-tax-annual-2025-workpack.md                    # annual 2025, only after save consent
  nl-tax-annual-2026-workpack.md                    # draft annual 2026
  nl-tax-provisional-<year>-workpack.md             # provisional 2026 or 2027 (any subflow), only after save consent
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
owning workflow rebuilds it from those facts and re-runs every check at that
save and at every regeneration. A figure corrected after generation marks the
field map summary, Appendix B, and any checklist with a `STALE — predates the
change to <fact> (<YYYY-MM-DD>); regenerate before use.` line until
regeneration, and the manual-entry checklist never copies a value from a stale
map. If the host has no writable folder, the same workpack is handed over,
only with consent, as a downloadable file for the user to keep and attach
later; a folder that may not outlast the session also gets downloads at pauses
and at generation.

Each workflow's template under `<skill>/templates/` carries the readable
sections (scope, `Taxpayer profile summary`, `Documents and sources`, `Sources
used`, the tax sections, `Open questions`, `Missing information`, `Assumptions`,
`Field map summary`, `Manual-entry checklist`, human review checklist) and two
YAML appendices: **Appendix A** is the resume record (`workpack_format:
nl-tax-workpack`, `workpack_version`, workflow, tax year, `save_consent`,
readiness, section status, `queued_workflow`, `sources_loaded`), and **Appendix
B** holds the canonical field-map output (schema v1.1 from
`field-map-template.yaml`), or the literal line `not yet mapped`. Facts live
only in the readable sections, with provenance codes.

File ownership across the five public skills:

| Skill (only while save consent is active in the conversation) | What it may write |
|---|---|
| `nl-tax-annual-return` | `workspace/nl-tax-annual-2025-workpack.md` or `workspace/nl-tax-annual-2026-workpack.md` (all sections, including field map and on-request checklist) |
| `nl-tax-provisional-assessment` | `workspace/nl-tax-provisional-<year>-workpack.md` (2026 or 2027; all sections, including field map and on-request checklist) |
| `nl-tax-international-return` | `workspace/nl-tax-international-<year>-<form>-workpack.md` (all sections, including field map and on-request checklist) |
| `nl-tax-vat` | The active filing identity's workpack (`nl-tax-vat-*`, `nl-tax-vat-correction-*`, `nl-tax-icp-*`, or `nl-tax-oss-*`; all sections) |
| `nl-tax-knowledge` | Nothing: read-only, writes no file |

Output ownership is enforced by `nl-tax-shared-resources/boundaries.md` and
each skill's rules: no skill writes before consent; annual and provisional
workflows never write each other's workpack; the active workflow skill owns
readiness, field mapping, and any requested manual-entry checklist; and
`nl-tax-knowledge` writes nothing.

**Resume.** The user attaches the saved workpack, or it exists at the fixed
path; a found file is confirmed once before use. The workflow checks Appendix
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
and 2027 record only the supported estimated-profit input.

When one request covers an annual return and a provisional assessment, the
annual workflow runs first and records the provisional request as
`queued_workflow` in the conversation and its resume record. After the annual
workpack is generated and mapped (even as a draft), it continues into
provisional collection without a new activation phrase and clears
`queued_workflow` in a saved annual record. A save offer at that handoff covers
both files and counts as the provisional workflow-start offer. The provisional
file is started only with consent for that file, and no annual amount is copied
into provisional facts. Each workpack's Appendix A `sources_loaded` lists only
that workflow's sources.

---

## Sources & knowledge pack

Taxpayer-facing skills read the bundled knowledge pack first. When a read-only
rule question in `nl-tax-knowledge` falls outside the bundled notes, it may
check public official pages (`belastingdienst.nl`, `rijksoverheid.nl`,
`wetten.overheid.nl`, `rvo.nl`) if the host allows web access — while never
opening or operating Mijn Belastingdienst or any authenticated portal.
Every rule note in `knowledge/` names its `source_ids` in its header and lists
the official title and URL of each one in an inline `## Official sources`
section. Those two places are the single canonical source registry; there is no
central register. One source id always maps to one URL, across all notes. When a
live page is reused for a new tax year at the same URL, add
`(rolling page — checked YYYY-MM-DD)` to its source line.

Platform, future-compatibility, and authoring-method research lives locally under
`docs/` (gitignored) rather than in the public repo or shipped plugin.

To add a rate or rule: put it in the right `knowledge/years/<year>/<scope>/*.md`, add
its source to the note's `source_ids` header and `## Official sources` section, add a row to
`nl-tax-shared-resources/knowledge-index.md` (topic, key terms that occur in the note, and
the path), then run `claude plugin validate --strict plugins/nl-tax-agent-skills`. Keep note headers
on the uniform `source_ids:`, `workflow:`, `tax_year:`, `last_checked:`, `review_status:`
and `review_basis:` keys, and give a note over 100 lines a `## Contents` list near the top.

When a rule, amount, percentage, threshold, date, condition, example or cited source
changes in a reviewed note, compare the changed passage with the cited official source
in the same change. Record the result in the note header as it happened:

- an agent check: set `last_checked: "<date>"`, `review_status: reviewed` and
  `review_basis: agent_verified`. Never describe it as a human or tax-professional review.
- a human review: set `last_checked: "<date>"` and `review_basis: human_reviewed`. A later
  agent-only change sets it back to `agent_verified`.
- no check against the source: set `review_status: needs_review`.

A human review is not required to ship a note or to promote a workflow. A workflow
whose notes rest on an agent check tells the taxpayer so once (`maturity:
agent_verified` in `workflow-scopes.yaml`). Re-verify the sources of each active
workflow before its filing season.

Human-reviewed pairs are **annual return 2025** and **provisional assessment 2026**.
Agent-verified pairs are **provisional assessment 2027**, the **VAT return and VAT
correction**, **ICP** and **OSS/IOSS** for 2025 and 2026, and the **2025 M and C
returns**. **Annual 2026** and the **2026 M and C returns** stay draft until their official
forms are published. Each workflow's `tax_years` list in `workflow-scopes.yaml` says which
years it prepares; the other workflows get 2027 once the official 2027 rules and forms are
checked. Never reuse 2025/2026 rates, thresholds, field maps, or box 3 logic for a future year.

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

Both plugin manifests pin the same release version (for example `0.8.8`):

```text
plugins/nl-tax-agent-skills/.claude-plugin/plugin.json   # "version": "0.8.8"
plugins/nl-tax-agent-skills/.codex-plugin/plugin.json    # "version": "0.8.8"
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
  2. Ask "Help me prepare my 2025 Dutch income-tax workpack." Expect
     `nl-tax-annual-return` to load `../nl-tax-shared-resources/boundaries.md`
     and ask its first screening question, not to report a missing resource.
  3. A pass answers from the bundled notes. A fail is the agent reporting an incomplete
     install or answering from memory without a source ID. Record the surface,
     app version, and result in the release notes, and do not list a surface as
     supported until it passes.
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
