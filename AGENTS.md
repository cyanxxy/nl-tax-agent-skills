# AGENTS.md

Guidance for any coding agent (Claude Code, Codex, others) working in this
repository. `CLAUDE.md` imports this file.

## What this repository is

It ships one product: `nl-tax-agent-skills`, an **Agent Skills plugin** under
`plugins/nl-tax-agent-skills/`. It is not an application. There is no runtime
code, state engine, validator or calculator at run time. The product is what a
capable model reads while it helps a taxpayer prepare Dutch tax paperwork for
manual entry in Mijn Belastingdienst: `SKILL.md` files, reference files and
sourced knowledge notes, in Markdown and YAML.

The same package runs on Claude (Cowork tasks in the Claude desktop app, which
is the primary host; Claude Code; claude.ai), on OpenAI hosts (Codex, ChatGPT)
and on Google Antigravity. All three are fully supported; when their guidance
differs, Claude's comes first. They use the same skill format: a folder with a
`SKILL.md` (name and description in frontmatter, instructions in the body)
plus optional files the model opens only when needed. Skills are the authoring
format; the plugin is the installable package around them.

## How to think about every change: agent skill, not program

Write skills the way Anthropic and OpenAI recommend, as guidance for a smart
colleague, not as code for a machine. Before adding or changing an
instruction, apply these principles.

### 1. The model is already smart; add only what it lacks

Every token in a skill competes with the taxpayer's documents and the
conversation. Add only what the model cannot know or infer:

- Dutch tax facts with their official sources: rates, thresholds, dates,
  conditions, form and field names (the knowledge notes);
- this plugin's own conventions: file names, section names, field ids, the
  workpack structure;
- the few hard boundaries listed in section 2.

Leave out general competence: how to hold a conversation, ask a clear
question, summarise, do arithmetic, be polite, structure an answer. Do not
explain why a rule exists when the model can follow it without the reason.
Ask of every paragraph: "Does this justify its token cost?"

Never trim sourced tax facts to save tokens. Grounding the model in official
figures is the reason these skills exist. Trim duplicated process prose.

### 2. Choose the degree of freedom per instruction

Match how prescriptive an instruction is to how fragile the task is
(Anthropic's "narrow bridge versus open field").

**Low freedom (exact rules) only for the narrow bridges:**

- tax facts come from the knowledge notes and their cited official pages,
  never from model memory; when official pages disagree, `boundaries.md` §1
  decides what the taxpayer is told;
- the human-only portal boundary: the plugin never logs in, enters values,
  signs, submits or retrieves private portal data, and never handles
  credentials;
- data minimisation: no BSN, IBAN, policy or aanslag number in any output;
- nothing is written without the taxpayer's consent in this conversation;
- annual and provisional work stay separate, and a provisional workflow never
  uses werkelijk rendement for Box 3;
- honesty about the review basis: agent-verified rules are never presented as
  reviewed by a human or tax professional;
- the output contract where another skill or a later session reads it: the
  single-table Markdown workpack (`reference/workpack.md`) and its compact
  `## Resume` fenced YAML block (plus backward-compatible resume for legacy
  v2.x workpacks).

**High freedom for everything else:** which question to ask next, how many
questions fit in one reply, wording, order, how to explain a rule, how to
handle an unusual case, when to summarise. Give the goal, what a good result
looks like and the relevant heuristics, and trust the model. Do not script the
conversation with long if/then tables, fixed sentences or a gate for every
step.

### 3. Fewer rules, stated once, without contradictions

The main failure mode of this repository is rule stacking. In December 2026
a review found contradictions that would have blocked the agent outright: a
stale marker that could never be cleared, 2027 still capped at draft in nine
reference files after it was promoted, and "carry every source conflict"
combined with "no conflict may remain", which kept workpacks draft forever.
OpenAI names conflicting instructions as the defect to audit for; Anthropic
says to avoid offering many options.

- State each rule once, in the one file that owns it, and point to it
  elsewhere. Do not restate it in several files with small wording changes.
- A `SKILL.md` outranks its own `reference/` files. A behaviour change must be
  made in the `SKILL.md` and in every file that states the old behaviour;
  grep for the old wording before finishing.
- Before adding a rule, ask whether it fixes a failure seen in an eval or in
  real use. If not, do not add it. If two rules interact, read them together
  and check that an agent can satisfy both.
- Prefer removing or merging an instruction over adding a new exception to
  it.
- The user's explicit request in the conversation takes priority over a
  skill's default guidance, except for the hard boundaries in section 2.

### 4. Structure for progressive disclosure

- Frontmatter (`name`, `description`) is always loaded; the `SKILL.md` body
  loads when the skill is chosen; reference files load only when opened.
- Keep each `SKILL.md` body under 500 lines (about 5k tokens). It is a short
  guide plus a map to reference files, not the whole manual.
- Link reference files directly from `SKILL.md`, one level deep. A chain of
  references gets partially read.
- Give reference files over 100 lines a short contents list at the top.
- Organise reference material by topic so a task loads only what it needs.
- Use one term per concept throughout (for example always "workpack", always
  "field map").
- Date tax facts by tax year ("for 2026"), not by "currently" or "now".
- Prefer one concrete example over a paragraph of abstract description.

### 5. Names and descriptions decide routing

- Descriptions are written in the third person and say both what the skill
  does and when to use it, with the words users actually type, in English and
  Dutch. Maximum 1,024 characters.
- Since Codex CLI 0.176.0 only skill names (not descriptions) are listed by
  default, so a name must itself say what the skill does.
- One job per skill. Split only when triggers, inputs or success criteria
  differ; otherwise prefer fewer, broader entry points.
- Keep Claude Code-only frontmatter to what is needed: `name`, `description`,
  `license`, `compatibility`, `metadata` and `allowed-tools` are portable;
  other keys limit where the skill can be uploaded. Codex settings
  (display name, `policy.allow_implicit_invocation`) go in
  `agents/openai.yaml`.
- `allowed-tools` only pre-approves tools; it does not guarantee a
  permission prompt or prevent other tools. Skills here list only
  `Read Glob Grep`.

### 6. Verify behaviour, not structure

- The real test is the agent's behaviour in a conversation. Billed
  `claude plugin eval` cases live in `evals/claude-plugin/`; never run them
  without being asked.
- Cover five kinds of prompt: a direct request, an indirect phrasing of the
  same goal, an incomplete request that needs a follow-up question, a request
  that must not trigger the skill, and an edge case where the agent must not
  invent facts or actions.
- When a skill triggers at the wrong time, fix the description. When it
  triggers correctly but behaves inconsistently, fix the instructions.
- Judge a change by conversation impact: how much the agent must read before
  its first question, how many turns it takes, whether instructions agree,
  what is stored about the taxpayer. Repository hygiene ranks last.
- `claude plugin validate --strict` and the CI package rules are structural
  checks only; passing them does not show the skill works.

### 7. Things not to add

- scripts, hooks, MCP servers, calculators, validators or state engines in
  the plugin (the Cowork sandbox may not even reach the plugin package);
- a "router" or decision table that computes the next question;
- fixed sentences the agent must say verbatim, except a short notice where
  wording matters legally or for honesty;
- prompt-injection detection, DigiD or credential handling, or "local only"
  claims (the host model reads the files);
- a human-review gate: rules are promoted on a recorded agent check against
  the official sources (`review_basis: agent_verified`), stated honestly to
  the taxpayer;
- a draft ceiling for a form or figure that is not final yet: do the full job on
  the latest official version and say in one line what can change.

## Current layout (verify before relying on it)

- `plugins/nl-tax-agent-skills/skills/`: 5 public skills plus the internal
  `nl-tax-shared-resources` (not user-invocable).
- Public skills:
  - `nl-tax-knowledge`: read-only rule questions, dates, letters and form
    locations;
  - `nl-tax-annual-return`: resident annual return (2025 and 2026);
  - `nl-tax-provisional-assessment`: voorlopige aanslag 2026 and 2027;
  - `nl-tax-international-return`: M and C returns (2025 and 2026);
  - `nl-tax-vat`: btw-aangifte, suppletie, opgaaf ICP and OSS/IOSS (2025 to
    2027).
- There is no separate intake, field-mapping or checklist skill: each
  preparation skill owns its workflow from the first question to the
  manual-entry list.
- `nl-tax-shared-resources` holds `boundaries.md` (the hard boundaries, stated
  once), `runtime-workpack-files.md` (saving, stale state, cross-host delivery
  and resuming workpacks), `knowledge-index.md` and the notes in `knowledge/`,
  and `reference/` (`workpack.md`: the single-table v3.0 workpack contract and
  example; `evidence.md`: extraction and data-minimization rules;
  `workflow-scopes.yaml`: canonical registry of workflow identities, supported
  tax years, readiness ceilings and save paths; `provisional-tax-years.md`:
  2026 vs 2027 provisional year table).
- In `knowledge/`, year notes hold the figures. `knowledge/calculations/` holds
  six calculation guides (own home, Box 2, Box 3, partners, business profit,
  VAT adjustments) that rule questions and preparation both use: the method and
  worked examples, with figures read from the year note.
  `knowledge/procedures/` holds lasting procedures such as bezwaar and
  ambtshalve vermindering, and `knowledge/laws/statute-reference.md` lists the
  articles.
- Links and paths are file-relative: every one resolves from the file that
  contains it, not from the active skill's folder or the plugin root. From a
  `SKILL.md`, write `../nl-tax-shared-resources/boundaries.md`; from a file in
  that skill's `reference/`, `../../nl-tax-shared-resources/boundaries.md`.
- Each knowledge note names its sources in a `source_ids:` header and an
  `## Official sources` section with URLs; one source id always means one URL.
  The header has a single date, `last_checked: "YYYY-MM-DD"`, with
  `review_status: reviewed` or `needs_review` (an unsettled point) and
  `review_basis: agent_verified` or `human_reviewed`. A note over 100 lines
  starts with a `## Contents` list. Add a new note to `knowledge-index.md`.
- One consented workpack file per workflow identity under `workspace/` in the
  user's folder (or delivered as a chat reply / consented download on hosts
  without a persistent local folder). One visible Markdown table or outcome
  section near the top (`## What to enter and check`, `## Evidence and checks`,
  `## Review summary`, or `## Outcome`) is the single source of truth; saved
  workpacks end with a compact `## Resume` fenced YAML block (no YAML
  frontmatter on shipped non-skill Markdown files, and no separate Appendix B
  YAML).
- Manifests in `plugins/nl-tax-agent-skills/`: `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json` and `.antigravity-plugin/plugin.json` (name,
  version and description must match; the release workflow publishes when a new
  version reaches `main`); marketplace files in `.claude-plugin/` and
  `.agents/plugins/`. Never add a `plugin.json` at the plugin root.

## Commands

```bash
claude plugin validate --strict plugins/nl-tax-agent-skills
claude plugin validate --strict .
claude --plugin-dir ./plugins/nl-tax-agent-skills
agy plugin validate plugins/nl-tax-agent-skills
```

The CI checks are in `.github/workflows/ci.yml` (package rules, read-only
`allowed-tools`, matching versions, a CHANGELOG section for the version). A second
job builds and checks the Claude and ChatGPT ZIPs and tests the install commands;
a third validates and installs the plugin in Antigravity.
`.github/workflows/plugin-eval.yml` runs the billed eval cases on request.

## Privacy

Real taxpayer documents and data belong only in the gitignored `workspace/`,
`uploads/` and `evidence/` folders. Never commit them. The repository is
public.

## Sources for these principles

- Anthropic, Skill authoring best practices:
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Anthropic, Agent Skills overview:
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Anthropic engineering, Equipping agents for the real world with Agent Skills:
  https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Code skills: https://code.claude.com/docs/en/skills
- OpenAI, Skills: https://developers.openai.com/plugins/concepts/skills
- OpenAI, Build skills: https://developers.openai.com/plugins/build/skills
- OpenAI, Package your plugin: https://developers.openai.com/plugins/build/plugins
