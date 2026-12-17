# NL Tax Agent Skills

Prepare Dutch tax workpacks and look up source-cited Dutch tax rules with an AI assistant. The assistant reads your documents, asks only for missing facts, shows its arithmetic, and maps values for manual entry in Mijn Belastingdienst (or Mijn Belastingdienst Zakelijk).

> **Preparation aid, not tax advice.** This plugin never logs in, operates a browser, signs, or submits anything, and its figures are not official calculations. You check every amount and file yourself.

## Install

Install all 13 skills together — every workflow reads shared notes and internal helpers from `skills/nl-tax-shared-resources/`.

- **Claude Desktop or claude.ai:** **Plugins** *(older apps: Customize -> Plugins)* -> **Add** -> **Add marketplace** -> **Add from a repository** -> `cyanxxy/nl-tax-agent-skills`.
- **Claude Code:**

  ```text
  /plugin marketplace add cyanxxy/nl-tax-agent-skills
  /plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
  ```

  *(Claude Code 2.1.275+ also supports `/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills`.)*
- **Codex CLI:**

  ```bash
  codex plugin marketplace add cyanxxy/nl-tax-agent-skills --ref main
  codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
  ```

- **Antigravity, Cursor, GitHub Copilot, OpenCode, and other agents** (`skills` CLI):

  ```bash
  npx skills add cyanxxy/nl-tax-agent-skills --skill '*'
  ```

## How to use it

Attach your documents (*jaaropgaaf*, mortgage statement, bank overview, ZZP accounts, or VAT ledgers) and ask in plain Dutch or English:

- *"Help me prepare my 2025 Dutch income-tax workpack. My jaaropgaaf and mortgage statement are attached."*
- *"I have my pre-filled 2025 VIA open. Help me verify just my eigen woning."*
- *"I received my voorlopige aanslag 2027. Help me check it against what I expect for 2027."*
- *"How did the Box 3 heffingsvrij vermogen change between 2025 and the 2026 voorlopige aanslag?"*

What happens:
1. **Rule questions** are answered directly from bundled Belastingdienst and Wet IB 2001 notes, naming the tax year and official source (agent-verified and draft topics are flagged). Nothing is collected or written.
2. **Return preparation** reads your documents directly, asks only what is missing (never assuming zero), prints intermediate calculations, and builds a source-traced workpack and field map. For 2025 annual returns, you can build a full workpack, verify a pre-filled VIA, or focus on a single section.
3. **Stale protection:** If you change a figure after generation, the field map and any checklist are marked **STALE** until regenerated, so outdated amounts never reach the portal.

## What's covered

### Reviewed (workpack, field map, and optional manual-entry checklist)

| Workflow | Year | Covers |
|---|:---:|---|
| Annual income tax (*aangifte IB*) | 2025 | Box 1 (wages, *eigen woning*), Box 2, Box 3 (*forfaitair* vs. *werkelijk rendement*), deductions, credits, neutral fiscal-partner splits |
| Winst uit onderneming (*eenmanszaak* / ZZP) | 2025 | Ondernemer test, *urencriterium*, KIA, *zelfstandigen-* and *startersaftrek*, *MKB-winstvrijstelling*, Zvw reminder; *resultaat uit overige werkzaamheden* for non-ondernemer freelancers |
| Voorlopige aanslag | 2026 | Request, change (full dataset re-entry), review, and expected ZZP profit (*stopzetten* for 2026 closed on 1 October 2026) |
| Tax rule questions | 2025 / 2026 | Sourced answers with official links (agent-verified and draft topics below are also answered and flagged) |

### Agent-verified (same outputs; rules checked by the agent, not by a tax professional)

The assistant says once that the rules were read from the official sources and checked by the agent, and the workpack and checklist carry the same line. A conflict between two official pages becomes a manual review item.

| Workflow | Year | Covers |
|---|:---:|---|
| Voorlopige aanslag 2027 | 2027 | Request, change, review, or *stopzetten* (refunds only, until 1 October 2027), including checking an automatically extended assessment and expected ZZP profit |
| Btw-aangifte & suppletie | 2025 / 2026 | Sales/purchase reconciliation, reverse charge, KOR screening, bounded VAT adjustments (private use, car, pro-rata, *herziening*, property, BUA, margin), and single-period corrections |
| Opgaaf ICP & OSS / IOSS | 2025 / 2026 | One workpack per period and scheme (Union/non-Union quarterly, IOSS monthly); customer VAT IDs kept as aliases you enter yourself |
| M-biljet & C-biljet | 2025 | Migration year (emigration/immigration) and nonresident returns, mapped to the question numbers of the published 2025 paper forms |
| Rule answers only (no workpack) | 2025–2027 | Year-end 2026 deadlines, room rental (*kamerverhuurvrijstelling*), home care for a disabled relative, and 2025–2026 basics of *erfbelasting*, *schenkbelasting*, and *werkkostenregeling* (WKR) |

### Draft (official 2026 form not published yet; checklists list blockers only)

| Workflow | Year | Covers |
|---|:---:|---|
| Annual return 2026 | 2026 | Actual year-to-date evidence collection, separate from 2026 provisional forecasts |
| M-biljet & C-biljet | 2026 | Evidence collection for a 2026 migration or nonresident year |

**Boundaries:**
- **Box 3:** Annual 2025 compares *forfaitair* and *werkelijk rendement* for review (the Belastingdienst runs the binding comparison). Provisional 2026 and 2027 use *forfaitair* only.
- **Stopzetten:** Refunds only (until 1 October of the tax year). If you pay monthly and the amount is wrong, use **change** instead.
- **Out of scope** (routed to manual review or blocked): VOF, *maatschap*, CV profit shares, BV/DGA profit, *staking*, reserves (*herinvesteringsreserve*, *oudedagsreserve*), *agrarisch*, *zeevarenden*, deceased returns (*F-biljet*), corporate/foreign tax, and tax year 2027 outside the *voorlopige aanslag*.

## Saving & permissions

- **Runs:** Nothing. Pure Markdown and YAML — no scripts, hooks, MCP servers, or shell commands.
- **Reads:** Bundled tax notes plus the documents and saved workpacks you share.
- **Writes:** Nothing by default. Only after your consent (offered at your first progress checkpoint, at a pause, or after generation, or whenever you ask *"save my workpack"*), it keeps one Markdown file per workflow/period/scheme/form under `workspace/` — or provides a download when there is no persistent folder. Skills pre-approve only read/search tools, so the plugin never approves a write itself; whether your host asks before writing depends on its permission settings. Say *"stop saving"* anytime; it never copies, moves, edits, or deletes your documents. Consent is per conversation: in a new session it confirms before resuming or replacing a file.
- **Fetches:** Nothing by default. When a workflow requires a freshness check, the assistant (or the optional Claude-only read-only `nl-tax-specialist-reviewer` subagent) may read public official pages such as belastingdienst.nl without sending taxpayer data.
- **Never:** Asks for or records a BSN, IBAN, DigiD, policy/*aanslag* number, or customer VAT ID (cover them before sharing a document if you prefer, or type the figures instead: your AI host reads whatever a shared document contains); sends your data to any third party; or opens any authenticated tax portal.

Your AI host processes the conversation and shared documents under its own terms.

## Skills

Plain language works on every host. To invoke a skill directly, use `/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex, or `@` in ChatGPT.

| Skill | Optional arguments | Role |
|---|---|---|
| `nl-tax-intake` | `annual`, `international`, `request`, `change`, `review`, `stopzetten`, `vat`, `vat-correction`, `icp`, `oss` | Screens scope and routes; writes nothing |
| `nl-tax-knowledge` | your question | Read-only tax rule lookup; writes nothing |
| `nl-tax-annual-return` | `2025`, `confirm` | Annual income-tax return 2025 (full, VIA check, or one section) |
| `nl-tax-provisional-assessment` | `2026` or `2027`, `request`, `change`, `review`, `stopzetten`, `confirm` | Voorlopige aanslag 2026 or 2027 |
| `nl-tax-annual-return-2026` | `2026` | Annual return 2026 evidence collection (draft) |
| `nl-tax-international-return` | `M` or `C`, `2025` or `2026` | M-biljet or C-biljet (agent-verified 2025; 2026 draft) |
| `nl-tax-vat-return` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Btw-aangifte (agent-verified) |
| `nl-tax-vat-correction` | year, original period | Suppletie or VAT correction (agent-verified) |
| `nl-tax-icp` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Opgaaf ICP (agent-verified) |
| `nl-tax-oss` | `union`, `non-union`, or `ioss`, year, period | OSS or IOSS return (agent-verified) |
| `nl-tax-field-mapper` | workflow, year, period or form | Maps a confirmed workpack to portal fields |
| `nl-tax-submit-companion` | workflow, year, identity | Human-only manual-entry checklist (blockers only for draft workpacks) |

`skills/nl-tax-shared-resources/` bundles the shared runtime contracts, source-cited tax notes, workflow registry, and internal read-only calculation helpers (`helpers/`); it is not invoked directly.

## More

- [Privacy Policy](https://github.com/cyanxxy/nl-tax-agent-skills/blob/main/PRIVACY.md) — data handling and workpack deletion steps.
- Source, issues, and contributor docs: <https://github.com/cyanxxy/nl-tax-agent-skills>
- Licensed under Apache-2.0; see [LICENSE](LICENSE).
