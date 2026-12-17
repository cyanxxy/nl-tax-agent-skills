<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="NL Tax Agent Skills" width="88" />

# NL Tax Agent Skills

**Source-cited Dutch tax answers and reviewable workpacks for manual entry in Mijn Belastingdienst.**

For employees, homeowners, ZZP'ers, and freelancers.

[![Release](https://img.shields.io/github/v/release/cyanxxy/nl-tax-agent-skills?style=flat-square&label=release&color=21468B)](https://github.com/cyanxxy/nl-tax-agent-skills/releases)
[![License](https://img.shields.io/badge/license-Apache--2.0-21468B?style=flat-square)](LICENSE)

</div>

> [!IMPORTANT]
> **Preparation aid, not tax advice.** The assistant organizes your facts, cites official Belastingdienst and Wet IB 2001 rules, and maps values to Mijn Belastingdienst fields. **You** verify, enter, sign, and submit everything yourself — the plugin never logs in, operates a browser, or files on your behalf.

## What it does

- **Answer Dutch tax questions** — Read-only lookup from bundled official notes with inline source links. Names the tax year, compares years side by side, lists key year-end dates, and says when a rule was checked by the agent rather than reviewed by a tax professional.
- **Prepare a return with you** — Reads documents you attach (*jaaropgaaf*, mortgage, bank, investment, ZZP, or VAT statements) and asks only for what is missing, never assuming zero. For the 2025 annual return, choose the depth you need: a **full workpack**, a check of your pre-filled **VIA** (*vooringevulde aangifte*), or a **single section** (such as Box 3 or *eigen woning*).
- **Transparent math and stale protection** — Prints intermediate lines and reconciliation checks (Box 3, *eigen woning* with Hillen, ZZP profit chain, partner splits, VAT rubrics). Correct a figure after generation and the field map and checklist are immediately marked **STALE** until regenerated.

## What's covered

### Reviewed

Sources reviewed. Produces a source-traced workpack, a Mijn Belastingdienst field map, and an optional manual-entry checklist.

| Workflow | Year | Covers |
|---|:---:|---|
| **Annual income tax** (*aangifte IB*) | `2025` | Box 1 (wages, *eigen woning*), Box 2, Box 3 (*forfaitair* vs. *werkelijk rendement*), deductions, credits, fiscal-partner allocation |
| **Winst uit onderneming** (*eenmanszaak* / ZZP) | `2025` | Ondernemer test, *urencriterium*, KIA, *zelfstandigen-* and *startersaftrek*, *MKB-winstvrijstelling*, Zvw reminder; *resultaat uit overige werkzaamheden* for non-ondernemer freelancers |
| **Voorlopige aanslag** | `2026` | Request, change (full dataset re-entry), review, and expected ZZP profit (*stopzetten* for 2026 closed on 1 October 2026) |
| **Tax rule questions** | `2025` · `2026` | Sourced answers with official links (also covers the agent-verified and draft topics below, each flagged) |

### Agent-verified

Rules read from the official Belastingdienst (and, for OSS, European Commission) sources and checked by the agent; **not reviewed by a tax professional**. The assistant says so once, and the workpack and checklist carry the same line. Produces the same workpack, field map, and optional manual-entry checklist with amounts as the reviewed workflows. Where two official pages disagree, the conflict becomes a manual review item.

| Workflow | Year | Covers |
|---|:---:|---|
| **Voorlopige aanslag 2027** | `2027` | Request, change, review, or *stopzetten* (refunds only, until 1 October 2027), including checking an automatically extended assessment and expected ZZP profit |
| **Btw-aangifte & suppletie** | `2025` · `2026` | Sales/purchase reconciliation, reverse charge, KOR screening, bounded VAT adjustments (private use, car, pro-rata, *herziening*, property, BUA, margin), and single-period corrections |
| **Opgaaf ICP & OSS / IOSS** | `2025` · `2026` | One workpack per period and scheme (Union/non-Union quarterly, IOSS monthly); customer VAT IDs kept as aliases you enter yourself |
| **M-biljet & C-biljet** | `2025` | Migration year (emigration/immigration) and nonresident returns, mapped to the question numbers of the published 2025 paper forms |
| **Rule answers only** *(no workpack)* | `2025`–`2027` | Year-end 2026 deadlines, room rental (*kamerverhuurvrijstelling*), home care for a disabled relative, and 2025–2026 basics of *erfbelasting*, *schenkbelasting*, and *werkkostenregeling* (WKR) |

### Draft (form not published yet)

Evidence collection only, until the Belastingdienst publishes the final 2026 forms. Never labeled filing-ready; a requested manual-entry checklist lists blockers only (no filing amounts).

| Workflow | Year | Covers |
|---|:---:|---|
| **Annual return 2026** | `2026` | Actual year-to-date evidence collection, separate from 2026 provisional forecasts |
| **M-biljet & C-biljet** | `2026` | Evidence collection for a 2026 migration or nonresident year |

**Scope notes:**
- **Box 3 & fiscal partners:** Annual 2025 compares *forfaitair* and *werkelijk rendement* side by side for review (the Belastingdienst runs the binding comparison). The 2026 and 2027 *voorlopige aanslag* use *forfaitair* only. Partner allocation splits are always presented neutrally — you and your partner choose.
- **Out of scope** (routed to manual review or blocked): VOF, *maatschap*, CV profit shares, BV/DGA profit, *staking*, reserves (*herinvesteringsreserve*, *oudedagsreserve*), *agrarisch*, *zeevarenden*, deceased returns (*F-biljet*), corporate/foreign tax, and tax year 2027 outside the *voorlopige aanslag*.

## Install

The plugin ships **pure Markdown and YAML** (no scripts, servers, or runtime dependencies). Always install all **13 skills** together — every workflow reads shared tax notes and internal calculation helpers from `nl-tax-shared-resources`.

**Claude (Desktop & claude.ai)**  
Open **Plugins** *(older apps: Customize → Plugins)* → **Add** → **Add marketplace** → **Add from a repository**, enter `cyanxxy/nl-tax-agent-skills`, and click **Install**. Syncs to your account (including Claude Code); the Desktop app adds local-folder support and an optional read-only specialist reviewer.

**Claude Code**
```text
/plugin marketplace add cyanxxy/nl-tax-agent-skills
/plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
```
*(Claude Code 2.1.275+ also supports `/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills`.)*

**Codex CLI**
```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills --ref main
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```
Start a new session after installing.

**Antigravity, Cursor, GitHub Copilot, OpenCode, and other agents** (via the [`skills` CLI](https://github.com/vercel-labs/skills), Node.js 22.20+)
```bash
npx skills add cyanxxy/nl-tax-agent-skills --skill '*'
```

<details>
<summary><b>ChatGPT, organizations, or manual ZIP upload</b></summary>

- **ChatGPT:** Workspace admins can import this repository under **Admin → Plugins → Add → Import marketplace**. (Public ChatGPT Plugins Directory listing is pending.)
- **Claude organization:** Mirror this repo privately, then go to **Organization settings → Plugins & skills → Add → Sync from GitHub**, install the Claude GitHub App on the mirror, and keep **Sync automatically** enabled.
- **Manual ZIP upload (Claude):** Build a clean archive of tracked plugin files and upload under **Plugins → Add → Upload plugin**:

  ```bash
  git archive --format=zip -o nl-tax-agent-skills.plugin.zip HEAD:plugins/nl-tax-agent-skills
  ```

</details>

## Examples

Write in plain Dutch or English and attach your documents whenever you are ready.

| Goal | Example prompt |
|---|---|
| **Compare tax years** | `How did the Box 3 heffingsvrij vermogen and banktegoeden rate change between 2025 and the 2026 voorlopige aanslag?` |
| **Verify one VIA section** | `I have my pre-filled 2025 VIA open in Mijn Belastingdienst. Help me verify just my eigen woning (WOZ, mortgage interest, erfpacht) and check if tariefsaanpassing applies.` |
| **Full 2025 annual return** | `Help me prepare my 2025 Dutch income-tax workpack. I have my jaaropgaaf, mortgage statement, and bank overview attached.` |
| **Voorlopige aanslag** | `I just received my voorlopige aanslag 2027. Help me check it against what I expect for 2027.` *(or ask to change your 2026 assessment)* |
| **Two workflows together** | `Prepare my 2025 annual return and then help me request a 2026 voorlopige aanslag.` *(runs sequentially; 2025 and 2026 facts stay separate)* |
| **ZZP VAT return** | `Prepare my btw-aangifte for Q3 2026 from my sales and purchase ledgers.` |

<details>
<summary><b>Direct skill invocation (optional)</b></summary>

Plain language works on every host. To target a skill directly, use `/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex, or `@` in ChatGPT.

| Skill | Optional arguments | Purpose |
|---|---|---|
| `nl-tax-intake` | `annual`, `international`, `request`, `change`, `review`, `stopzetten`, `vat`, `vat-correction`, `icp`, `oss` | Scope screening and routing |
| `nl-tax-knowledge` | your question | Read-only rule lookup |
| `nl-tax-annual-return` | `2025`, `confirm` | Annual return 2025 (full, VIA check, or single section) |
| `nl-tax-provisional-assessment` | `2026` or `2027`, `request`, `change`, `review`, `stopzetten`, `confirm` | Voorlopige aanslag 2026 or 2027 |
| `nl-tax-annual-return-2026` | `2026` | Annual return 2026 evidence collection *(draft)* |
| `nl-tax-international-return` | `M` or `C`, `2025` or `2026` | M-biljet or C-biljet *(agent-verified 2025; 2026 draft)* |
| `nl-tax-vat-return` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Btw-aangifte *(agent-verified)* |
| `nl-tax-vat-correction` | year, original period | Suppletie or VAT correction *(agent-verified)* |
| `nl-tax-icp` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Opgaaf ICP *(agent-verified)* |
| `nl-tax-oss` | `union`, `non-union`, or `ioss`, year, period | OSS or IOSS return *(agent-verified)* |
| `nl-tax-field-mapper` | workflow, year, period or form | Field map for a confirmed workpack |
| `nl-tax-submit-companion` | workflow, year, identity | Human-only manual-entry checklist |

`nl-tax-shared-resources` is an internal resource bundle (knowledge notes, helpers, runtime contracts) loaded by the skills above — not a standalone workflow.

</details>

## Saving & privacy

- **Nothing written by default.** Everything stays in the conversation until you consent. The assistant offers to save at your first progress checkpoint, at a pause, or after generation, or whenever you say *"save my workpack"*.
- **One file per workflow.** With consent, it maintains one readable Markdown workpack in `workspace/` per workflow (and per period, scheme, or form for VAT, ICP, OSS, and M/C returns) so you can resume in a later session — or hands it over as a download when there is no persistent folder. Say *"stop saving"* anytime; it never moves, edits, or deletes your own files.
- **Data minimization.** No backend, no telemetry, and no credentials. Never asks for or stores a BSN, IBAN, DigiD, policy or *aanslag* number, or customer VAT ID (ICP/OSS use aliases).
- **Host data terms.** Your AI host processes the conversation and attached documents under its own privacy terms.

See [PRIVACY.md](PRIVACY.md), [TERMS.md](TERMS.md), and [SECURITY.md](SECURITY.md) for full details.

## Contributing

Spotted a wrong rate, rule, or outdated source? [Open an issue](https://github.com/cyanxxy/nl-tax-agent-skills/issues).

Architecture, validation, evals, and release steps live in [CONTRIBUTING.md](CONTRIBUTING.md), and release notes in [CHANGELOG.md](CHANGELOG.md). To test a local checkout in Claude Code:

```bash
claude --plugin-dir ./plugins/nl-tax-agent-skills
```
