<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="NL Tax Agent Skills" width="88" />

# NL Tax Agent Skills

**Source-cited Dutch tax answers and reviewable workpacks for manual entry in Mijn Belastingdienst.**

For employees, homeowners, ZZP'ers, and freelancers.

[![Release](https://img.shields.io/github/v/release/cyanxxy/nl-tax-agent-skills?style=flat-square&label=release&color=21468B)](https://github.com/cyanxxy/nl-tax-agent-skills/releases)
[![License](https://img.shields.io/badge/license-Apache--2.0-21468B?style=flat-square)](LICENSE)

</div>

> [!IMPORTANT]
> **Preparation aid, not tax advice.** You check the figures and handle all portal access, signing and submission. The assistant may consult public official guidance without sharing your data.
>
> **Before sharing documents**, cover BSNs, account and reference numbers, customer identifiers and unrelated personal details, or type the relevant figures instead. Your AI host processes what you share. Never share credentials.

## What it does

- **Answer Dutch tax questions** — Read-only lookup from bundled official notes with inline source links. Names the tax year, compares years side by side, and lists key year-end dates.
- **Prepare a return with you** — Reads documents you attach (*jaaropgaaf*, mortgage, bank, investment, ZZP, or VAT statements) and asks only for what is missing, never assuming zero. For the 2025 annual return, choose the depth you need: a **full workpack**, a check of your pre-filled **VIA** (*vooringevulde aangifte*), or a **single section** (such as Box 3 or *eigen woning*).
- **Shows its working** — Prints intermediate lines and reconciliation checks (Box 3, *eigen woning* with Hillen, ZZP profit chain, partner splits, VAT rubrics). Correct a figure later and the field map and checklist are flagged as outdated until rebuilt.
- **Guides manual entry** — Ask for a checklist when the workflow supports one. Unresolved items stay visible.

## What's covered

| Workflow | Year | Covers |
|---|:---:|---|
| **Annual income tax** (*aangifte IB*) | `2025` | Box 1 (wages, *eigen woning*), Box 2, Box 3 (*forfaitair* vs. *werkelijk rendement*), deductions, credits, fiscal-partner allocation |
| **Winst uit onderneming** (*eenmanszaak* / ZZP) | `2025` | Ondernemer test, *urencriterium*, KIA, *zelfstandigen-* and *startersaftrek*, *MKB-winstvrijstelling*, Zvw reminder; *resultaat uit overige werkzaamheden* for non-ondernemer freelancers |
| **Voorlopige aanslag** | `2026` · `2027` | Request, change (full dataset re-entry), review, *stopzetten* (refunds only, until 1 October of the tax year), expected ZZP profit, and checking a renewed 2027 assessment |
| **Btw-aangifte & suppletie** | `2025` · `2026` | Sales/purchase reconciliation, reverse charge, KOR screening, VAT adjustments (private use, car, pro-rata, *herziening*, property, BUA, margin), and single-period corrections |
| **Opgaaf ICP & OSS / IOSS** | `2025` · `2026` | One workpack per period and scheme (Union/non-Union quarterly, IOSS monthly); customer VAT IDs kept as aliases you enter yourself |
| **M-biljet & C-biljet** | `2025` | Migration year (emigration/immigration) and nonresident returns, mapped to the question numbers of the 2025 forms |
| **Annual return 2026, M-biljet & C-biljet 2026** | `2026` | Evidence collection only, until the Belastingdienst publishes the 2026 forms |
| Tax rule questions | 2025–2027 | Official links for supported topics. For 2027, provisional rules, room rental, family care and selected year-end dates. WKR, gift and inheritance tax basics cover 2025–2026. |

The agent checked the 2027 provisional, VAT, ICP, OSS and 2025 M/C rules against official sources. A tax professional did not review those checks. The assistant flags conflicting guidance when it affects your case.

Provisional requests and changes include a field map. Reviews give you questions to check, and stopping a refund gives you an outcome and applicable human steps. Neither requires a map. Entry amounts for VAT, ICP, OSS and 2025 M/C require a review-ready map. Evidence collection alone gives no entry amounts.

**Scope notes:**
- **Box 3 & fiscal partners:** Annual 2025 compares *forfaitair* and *werkelijk rendement* side by side for review (the Belastingdienst runs the binding comparison). The 2026 and 2027 *voorlopige aanslag* use *forfaitair* only. Partner allocation splits are always presented neutrally — you and your partner choose.
- **Out of scope** (routed to manual review or blocked): VOF, *maatschap*, CV profit shares, BV/DGA profit, *staking*, reserves (*herinvesteringsreserve*, *oudedagsreserve*), *agrarisch*, *zeevarenden*, deceased returns (*F-biljet*), corporate/foreign tax, and 2027 workpacks other than the *voorlopige aanslag*.

## Install

The plugin ships **pure Markdown and YAML** (no scripts, servers, or runtime dependencies). Always install all **13 skills** together — every workflow reads the shared tax notes in `nl-tax-shared-resources`.

**Claude (Desktop & claude.ai)**

Open **Plugins** *(older apps: Customize → Plugins)* → **Add** → **Add marketplace** → **Add from a repository**, enter `cyanxxy/nl-tax-agent-skills`, and click **Install**. Account installs can sync to Claude Code 2.1.273+ with the same Claude account. The optional specialist reviewer runs in Cowork, Claude Code and chats on the unified Claude experience; other claude.ai chats ignore it.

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

- **ChatGPT:** Workspace admins can import this repository under **Admin → Plugins → Add → Import marketplace**. Public listing status is unconfirmed.
- **Claude organization:** Mirror this repo privately, then go to **Organization settings → Plugins & skills → Add → Sync from GitHub**, install the Claude GitHub App on the mirror, and keep **Sync automatically** enabled.
- **Manual ZIP upload (Claude):** Build a clean archive of tracked plugin files and upload under **Plugins → Add → Upload plugin**:

  ```bash
  git archive --format=zip -o nl-tax-agent-skills.plugin.zip HEAD:plugins/nl-tax-agent-skills
  ```

</details>

## Examples

Write in Dutch or English. Type figures or share redacted documents.

| Goal | Example prompt |
|---|---|
| **Compare tax years** | `How did the Box 3 heffingsvrij vermogen and banktegoeden rate change between 2025 and the 2026 voorlopige aanslag?` |
| **Verify one VIA section** | `I have my pre-filled 2025 VIA open in Mijn Belastingdienst. Help me verify just my eigen woning (WOZ, mortgage interest, erfpacht) and check if tariefsaanpassing applies.` |
| **Full 2025 annual return** | `Help me prepare my 2025 Dutch income-tax workpack. I have my jaaropgaaf, mortgage statement, and bank overview attached.` |
| **Voorlopige aanslag** | `Ik heb mijn voorlopige aanslag 2027 ontvangen. Klopt de schatting na mijn salariswijziging?` *(or ask to change your 2026 assessment)* |
| **Two workflows together** | `Prepare my 2025 annual return and then help me change my 2027 voorlopige aanslag.` *(runs one after the other; the two years' facts stay separate)* |
| **ZZP VAT return** | `Prepare my btw-aangifte for Q3 2026 from my sales and purchase ledgers.` |

<details>
<summary><b>Direct skill invocation (optional)</b></summary>

Ask in Dutch or English on a host that supports the complete plugin. To target a skill directly, use `/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex, or `@` in ChatGPT.

| Skill | Optional arguments | Purpose |
|---|---|---|
| `nl-tax-intake` | `annual`, `international`, `request`, `change`, `review`, `stopzetten`, `vat`, `vat-correction`, `icp`, `oss` | Scope screening and routing |
| `nl-tax-knowledge` | your question | Read-only rule lookup |
| `nl-tax-annual-return` | `2025`, `confirm` | Annual return 2025 (full, VIA check, or single section) |
| `nl-tax-provisional-assessment` | `2026` or `2027`, `request`, `change`, `review`, `stopzetten`, `confirm` | Voorlopige aanslag 2026 or 2027 |
| `nl-tax-annual-return-2026` | `2026` | Annual return 2026 evidence collection |
| `nl-tax-international-return` | `M` or `C`, `2025` or `2026` | M-biljet or C-biljet *(2026: evidence only)* |
| `nl-tax-vat-return` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Btw-aangifte |
| `nl-tax-vat-correction` | year, original period | Suppletie or VAT correction |
| `nl-tax-icp` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Opgaaf ICP |
| `nl-tax-oss` | `union`, `non-union`, or `ioss`, year, period | OSS or IOSS return |
| `nl-tax-field-mapper` | workflow, year, period or form | Field map for a confirmed workpack |
| `nl-tax-submit-companion` | workflow, year, identity | Human-only manual-entry checklist |

`nl-tax-shared-resources` is an internal resource bundle (knowledge notes, helpers, runtime contracts) loaded by the skills above — not a standalone workflow.

</details>

## Saving & privacy

- **Nothing written by default.** Preparation stays in chat unless you agree to save in this conversation. You can ask to save or stop saving at any time.
- **One file per workflow.** With consent, it maintains one readable Markdown workpack in `workspace/` per workflow (and per period, scheme, or form for VAT, ICP, OSS, and M/C returns) so you can resume in a later session — or hands it over as a download when there is no persistent folder. Say *"stop saving"* anytime; it never moves, edits, or deletes your own files.
- **Data minimization.** No backend, no telemetry, and no credentials. Never asks for or stores a BSN, IBAN, DigiD, policy or *aanslag* number, or customer VAT ID (ICP/OSS use aliases). Cover these before sharing a document if you like, or type the figures instead.
- **Host data terms.** Your AI host processes the conversation and attached documents under its own privacy terms.

See [PRIVACY.md](PRIVACY.md), [TERMS.md](TERMS.md), and [SECURITY.md](SECURITY.md) for full details.

## Contributing

Spotted a wrong rate, rule, or outdated source? [Open an issue](https://github.com/cyanxxy/nl-tax-agent-skills/issues).

Architecture, validation, evals, and release steps live in [CONTRIBUTING.md](CONTRIBUTING.md); the principles for writing the skills are in [AGENTS.md](AGENTS.md), and release notes in [CHANGELOG.md](CHANGELOG.md). To test a local checkout in Claude Code:

```bash
claude --plugin-dir ./plugins/nl-tax-agent-skills
```
