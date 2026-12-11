<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="NL Tax Agent Skills" width="104" />

# NL Tax Agent Skills

**Source-cited Dutch tax answers and step-by-step workpacks<br />for manual entry in Mijn Belastingdienst.**

For employees, homeowners, ZZP'ers and freelancers.

[![Release](https://img.shields.io/github/v/release/cyanxxy/nl-tax-agent-skills?style=flat-square&label=release&color=21468B)](https://github.com/cyanxxy/nl-tax-agent-skills/releases)
[![License](https://img.shields.io/badge/license-Apache--2.0-21468B?style=flat-square)](LICENSE)
[![Tax years](https://img.shields.io/badge/tax_years-2025_·_2026_·_2027-AE1C28?style=flat-square)](#whats-covered)
[![Runtime](https://img.shields.io/badge/runtime-Markdown_%26_YAML_only-2e7d32?style=flat-square)](#saving--privacy)
[![Filing](https://img.shields.io/badge/filing-always_done_by_you-555?style=flat-square)](#saving--privacy)

[What it does](#what-it-does) &nbsp;·&nbsp; [What's covered](#whats-covered) &nbsp;·&nbsp; [Install](#install) &nbsp;·&nbsp; [Try it](#try-it) &nbsp;·&nbsp; [Saving & privacy](#saving--privacy)

<br />

<table>
<tr>
<td align="center" width="25%"><b>13 skills</b><br /><sub>installed as one plugin</sub></td>
<td align="center" width="25%"><b>Fully sourced</b><br /><sub>every figure traced to its origin</sub></td>
<td align="center" width="25%"><b>Consent first</b><br /><sub>nothing saved until you say yes</sub></td>
<td align="center" width="25%"><b>You file</b><br /><sub>the plugin never logs in</sub></td>
</tr>
</table>

Works in **Claude**, **Claude Code**, **Codex**, **ChatGPT**, **Antigravity** and other agents through the `skills` CLI.

</div>

<br />

> [!IMPORTANT]
> **Preparation aid, not tax advice.** The assistant organizes your facts, cites official Dutch rules, and maps values to Mijn Belastingdienst fields. **You** review, enter, sign and submit everything yourself. The plugin never logs in, operates a browser, or files on your behalf.

## What it does

<table>
<tr>
<td width="50%" valign="top">

### Answer Dutch tax questions

*Read-only, nothing collected, nothing written.*

- Answers rule questions for **2025** and **2026**, and for the **2027 voorlopige aanslag**, from bundled Belastingdienst and Wet IB 2001 notes.
- Names the tax year and links the **official source** for every figure.
- Compares years side by side, and lists the dates that matter around year-end.

</td>
<td width="50%" valign="top">

### Prepare a return with you

*Guided, at the depth you want.*

- **Full workpack.** Reads your *jaaropgaaf*, mortgage, bank or ZZP statements and builds a source-traced workpack, a field map and an optional manual-entry checklist.
- **Check a prefilled return.** Verifies your *vooringevulde aangifte* against your documents and focuses on what is not prefilled.
- **One section only.** Walks through a single topic, such as Box 3 or the eigen woning.

</td>
</tr>
</table>

### How it works

<table>
<tr>
<td align="center" width="20%" valign="top"><b>1 · Share</b><br /><sub>Ask a question or attach your documents</sub></td>
<td align="center" width="20%" valign="top"><b>2 · Prepare</b><br /><sub>The assistant reads them and asks only what is missing</sub></td>
<td align="center" width="20%" valign="top"><b>3 · Review</b><br /><sub>A workpack with every value traced to its source</sub></td>
<td align="center" width="20%" valign="top"><b>4 · Map</b><br /><sub>A field map and an optional manual-entry checklist</sub></td>
<td align="center" width="20%" valign="top"><b>5 · File</b><br /><sub>You enter, sign and submit in Mijn Belastingdienst</sub></td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><b>Asks only what is missing</b><br />Credits everything already in your message or documents, and never assumes zero for a missing figure.</td>
<td width="50%" valign="top"><b>Shows its arithmetic</b><br />Box 3, eigen woning with Hillen, the ZZP profit chain and partner splits print their intermediate lines and reconciliation checks.</td>
</tr>
<tr>
<td width="50%" valign="top"><b>Guards against stale numbers</b><br />Correct a figure after generation and the field map and checklist are marked <b>STALE</b> until regenerated.</td>
<td width="50%" valign="top"><b>Writes nothing by default</b><br />Everything stays in the conversation unless you choose to keep one readable Markdown workpack per workflow.</td>
</tr>
</table>

## What's covered

### Ready to use

Sources reviewed. You get a workpack, a field map and an optional manual-entry checklist.

| Workflow | Tax year |
|---|:---:|
| **Annual income-tax return** (*aangifte inkomstenbelasting*)<br /><sub>Box 1 (wages, eigen woning), Box 2, Box 3, deductions, credits, fiscal-partner allocation</sub> | `2025` |
| **Winst uit onderneming** (*eenmanszaak / ZZP*)<br /><sub>Ondernemer test, urencriterium, KIA, zelfstandigen- and startersaftrek, MKB-winstvrijstelling, Zvw reminder, resultaat uit overige werkzaamheden</sub> | `2025` |
| **Voorlopige aanslag**<br /><sub>Request, change (full re-entry) or review, including expected ZZP profit. Stopzetten for 2026 closed on 1 October 2026</sub> | `2026` |
| **Dutch tax rule questions**<br /><sub>Sourced answers with official links; draft topics are flagged as awaiting review</sub> | `2025` · `2026`<br /><sub>and the 2027 voorlopige aanslag</sub> |

### Draft previews

Sources still await human tax review. These are never labeled filing-ready, and a requested checklist lists blockers only.

| Workflow | Tax year | Output |
|---|:---:|---|
| **Voorlopige aanslag 2027**<br /><sub>Request, change, review, or stopzetten (refunds only, until 1 October 2027) with the 2027 rates, credits, Box 2, Box 3, own-home and Zvw figures; checks an automatically extended assessment</sub> | `2027` | Draft workpack and field map |
| **Btw-aangifte and suppletie**<br /><sub>Sales and purchase reconciliation, reverse charge, KOR screening, private use, pro-rata, herziening, BUA, margin</sub> | `2025` · `2026` | Draft workpack and field map |
| **Opgaaf ICP and OSS / IOSS**<br /><sub>Separate drafts per period and scheme; customer VAT IDs kept as aliases</sub> | `2025` · `2026` | Draft workpack and field map |
| **M-biljet and C-biljet**<br /><sub>Migration year (emigration or immigration) and nonresident returns</sub> | `2025`<br /><sub>2026: evidence only</sub> | Draft workpack |
| **Annual return 2026, pre-collection**<br /><sub>Gathers actual year-to-date evidence, separate from provisional forecasts</sub> | `2026` | Draft workpack |

### Not covered

VOF, maatschap and CV profit shares, BV and DGA profit, staking, agrarisch, zeevarenden, returns for a deceased person (*F-biljet*), and tax year 2027 for anything other than the voorlopige aanslag. These are routed to manual review or blocked.

> [!NOTE]
> **Voorlopige aanslag 2027.** The Belastingdienst opened the 2027 form on 1 December 2026 and extends an existing 2026 assessment automatically, so most people start by *checking* the 2027 assessment they received. The assistant keeps 2026 and 2027 in separate workpacks and asks which year you mean when you do not say. The 2027 rules were read from the official Belastingdienst pages on 11 December 2026 and have not yet been reviewed by a tax professional. Where two official pages disagree, the workpack says so and marks the item for you to check in the portal.

> [!NOTE]
> **Box 3 and fiscal partners.** For the 2025 annual return, the workpack can compare *forfaitair* and *werkelijk rendement* side by side for your review; the Belastingdienst runs the binding comparison itself. The 2026 and 2027 *voorlopige aanslag* use the *forfaitair* method only. Partner allocation splits are always shown neutrally: you and your partner choose.

## Install

> [!TIP]
> **Install the complete plugin, all 13 skills together.** Every workflow reads shared tax notes and internal helpers from `nl-tax-shared-resources`, so a single skill folder copied on its own will not work. Nothing else is needed at runtime: no Python, Node, shell commands or external servers.

<table>
<tr>
<th width="26%" align="left">Host</th>
<th align="left">Install steps</th>
</tr>
<tr>
<td valign="top"><b>Claude</b><br /><sub>desktop app recommended</sub></td>
<td>

In the Claude app or on claude.ai: **Plugins** *(older apps: Customize → Plugins)* **→ Add → Add marketplace → Add from a repository**, enter `cyanxxy/nl-tax-agent-skills`, and click **Install**.

The plugin syncs to your account, including Claude Code. Use the **desktop app** when you want Claude to work in a local folder and run the read-only specialist reviewer.

</td>
</tr>
<tr>
<td valign="top"><b>Claude Code</b></td>
<td>

```text
/plugin marketplace add cyanxxy/nl-tax-agent-skills
/plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
```

</td>
</tr>
<tr>
<td valign="top"><b>Codex CLI</b></td>
<td>

```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills --ref main
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```

Then start a new session.

</td>
</tr>
<tr>
<td valign="top"><b>ChatGPT</b></td>
<td>

Coming to the ChatGPT Plugins Directory. Once listed, open **Plugins**, install **NL Tax Agent Skills**, and start a new chat (Chat or Work).

</td>
</tr>
<tr>
<td valign="top"><b>Antigravity and other agents</b><br /><sub>Cursor, GitHub Copilot, OpenCode and more</sub></td>
<td>

Install every skill together with the open [`skills` CLI](https://github.com/vercel-labs/skills) (Node.js 22.20+):

```bash
npx skills add cyanxxy/nl-tax-agent-skills --skill '*'
```

Start in plain language or with `nl-tax-intake` or `nl-tax-knowledge`. These hosts also list the internal `nl-tax-shared-resources` bundle in the skill picker and omit the Claude-only specialist reviewer; every workflow runs inline without it.

</td>
</tr>
</table>

<details>
<summary><b>Organizations, workspaces, or manual ZIP upload</b></summary>

<br />

- **Claude organization:** Mirror this repo privately, then go to **Organization settings → Plugins & skills → Add → Sync from GitHub**, install the Claude GitHub App on the mirror, and keep **Sync automatically** enabled. Pull upstream releases in through reviewed PRs.
- **ChatGPT workspace:** Admins can import this repository under **Admin → Plugins → Add → Import marketplace**.
- **ZIP upload (Claude):** Build a clean archive of tracked plugin files and upload it under **Plugins → Add → Upload plugin**:

  ```bash
  git archive --format=zip -o nl-tax-agent-skills.plugin.zip HEAD:plugins/nl-tax-agent-skills
  ```

</details>

## Try it

Ask in plain Dutch or English, and attach your documents whenever you are ready.

| Goal | Example prompt |
|---|---|
| **Rule question** | `How did the Box 3 heffingsvrij vermogen and banktegoeden rate change between 2025 and the 2026 voorlopige aanslag?` |
| **Year-end** | `Which tax deadlines and reference dates fall around 31 December 2026?` |
| **Prefilled return, one section** | `I have my pre-filled 2025 VIA open in Mijn Belastingdienst. Help me verify just my eigen woning (WOZ, mortgage interest, erfpacht) and check if tariefsaanpassing applies.` |
| **Full 2025 annual return** | `Help me prepare my 2025 Dutch income-tax workpack. I have my jaaropgaaf, mortgage statement, and bank overview attached.` |
| **Voorlopige aanslag 2026** | `Help me change my 2026 voorlopige aanslag after a salary raise. Ask me for the full dataset estimates you need.` |
| **Voorlopige aanslag 2027** *(draft)* | `I just received my voorlopige aanslag 2027. Help me check it against what I expect for 2027.` |
| **2027 rule question** | `What changes for a ZZP'er between the 2026 and 2027 voorlopige aanslag?` |
| **Two workflows together** | `Prepare my 2025 annual return and then help me request a 2026 voorlopige aanslag.`<br /><sub>The annual return finishes first; 2025 and 2026 facts stay strictly separate.</sub> |
| **ZZP VAT draft** | `Prepare a draft btw-aangifte for Q3 2026 from my sales and purchase ledgers.` |

<details>
<summary><b>Explicit slash commands (optional)</b></summary>

<br />

Plain language works on every host. To target a skill directly, use `/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex, or `@` in ChatGPT.

| Skill | Arguments (optional) | Purpose |
|---|---|---|
| `nl-tax-intake` | `annual`, `international`, `request`, `change`, `review`, `stopzetten`, `vat`, `vat-correction`, `icp`, `oss` | Scope screening and routing |
| `nl-tax-knowledge` | your question | Read-only rule lookup; writes nothing |
| `nl-tax-annual-return` | `2025`, `confirm` | Annual return 2025: full, prefilled check, or one section |
| `nl-tax-provisional-assessment` | `2026` or `2027`, `request`, `change`, `review`, `stopzetten`, `confirm` | Voorlopige aanslag 2026, or 2027 *(draft)* |
| `nl-tax-annual-return-2026` | `2026` | Annual return 2026 evidence collection *(draft)* |
| `nl-tax-international-return` | `M` or `C`, `2025` or `2026` | M-biljet or C-biljet *(draft)* |
| `nl-tax-vat-return` | year, period (`Q1`–`Q4`, `M01`–`M12`, `Y`) | Btw-aangifte *(draft)* |
| `nl-tax-vat-correction` | year, original period | Suppletie or VAT correction *(draft)* |
| `nl-tax-icp` | year, period | Opgaaf ICP *(draft)* |
| `nl-tax-oss` | `union`, `non-union` or `ioss`, year, period | OSS or IOSS return *(draft)* |
| `nl-tax-field-mapper` | workflow, year, period or form | Field map for a confirmed workpack |
| `nl-tax-submit-companion` | workflow, year, identity | Human-only manual-entry checklist |

</details>

## Saving & privacy

<table>
<tr>
<td width="33%" valign="top"><b>No writes by default</b><br />Nothing is written to disk until you consent. The assistant offers at your first progress checkpoint, at a pause, or after generation, and you can say <i>"save my workpack"</i> at any time.</td>
<td width="33%" valign="top"><b>One readable file per workflow</b><br />With consent, it keeps a single Markdown workpack in <code>workspace/</code> so you can resume in a new session. Say <i>"stop saving"</i> at any time. It never deletes, moves or changes your own documents.</td>
<td width="33%" valign="top"><b>Strict boundaries</b><br />No backend, no telemetry, no credentials. It never asks for or stores a BSN, IBAN, DigiD, policy or aanslag number, or customer VAT ID, and never opens Mijn Belastingdienst.</td>
</tr>
</table>

Your AI host processes the conversation and the documents you share under its own data terms.

<details>
<summary><b>Saved workpack file paths (created only after consent)</b></summary>

<br />

| Workflow | Path in `workspace/` |
|---|---|
| Annual return 2025 | `nl-tax-annual-2025-workpack.md` |
| Voorlopige aanslag 2026 | `nl-tax-provisional-2026-workpack.md` |
| Voorlopige aanslag 2027 *(draft)* | `nl-tax-provisional-2027-workpack.md` |
| Annual return 2026 *(draft)* | `nl-tax-annual-2026-workpack.md` |
| VAT return *(draft)* | `nl-tax-vat-<year>-<period>-workpack.md` |
| VAT correction *(draft)* | `nl-tax-vat-correction-<year>-<period>-workpack.md` |
| ICP declaration *(draft)* | `nl-tax-icp-<year>-<period>-workpack.md` |
| OSS / IOSS *(draft)* | `nl-tax-oss-<scheme>-<year>-<period>-workpack.md` |
| M- or C-biljet *(draft)* | `nl-tax-international-<year>-<form>-workpack.md` |

`<period>` is your Belastingdienst-assigned period (`Q1`–`Q4`, `M01`–`M12`, or `Y` for VAT and ICP only); `<scheme>` is `union`, `non_union`, or `ioss`; `<form>` is `migration` or `nonresident`.

</details>

See [PRIVACY.md](PRIVACY.md), [TERMS.md](TERMS.md) and [SECURITY.md](SECURITY.md) for the full details.

## Contributing

Spotted a wrong rate, rule or outdated source? [Open an issue](https://github.com/cyanxxy/nl-tax-agent-skills/issues).

Architecture, validation, evals and release steps are in [CONTRIBUTING.md](CONTRIBUTING.md), and changes per release in [CHANGELOG.md](CHANGELOG.md). To test a local checkout in Claude Code:

```bash
claude --plugin-dir ./plugins/nl-tax-agent-skills
```

---

<div align="center">
<sub><a href="LICENSE">Apache-2.0</a> &nbsp;·&nbsp; Pure Markdown and YAML &nbsp;·&nbsp; Filing is always done by you, in Mijn Belastingdienst</sub>
</div>
