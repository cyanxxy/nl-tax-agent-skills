<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="NL Tax Agent Skills" width="84" />

# NL Tax Agent Skills

**Free, open-source Agent Skills plugin for Dutch tax preparation and sourced answers (2025–2026 returns and the 2027 *voorlopige aanslag*).**<br />
Zero runtime code · Source-cited Markdown notes · Human-only filing.

**[Install](#install)** · **[Skills](#skills)** · **[Coverage](#coverage)** · **[How it works](#how-it-works)** · **[Boundaries & privacy](#boundaries-and-privacy)**

</div>

## Why this exists

Without grounded rules, AI agents can mix up 2025, 2026 and 2027 thresholds, fill a gap with a guess, or miss Dutch edge cases such as Box 3 *werkelijk rendement* vs. fictitious return, gross-cost *tariefsaanpassing* on mortgage interest, or separate Zvw assessments for sole traders.

`nl-tax-agent-skills` gives your AI agent **five task-focused skills** backed by **over 90 source-cited Markdown notes** (including six reusable calculation guides) referencing official Belastingdienst, `wetten.overheid.nl`, `rijksoverheid.nl`, `officielebekendmakingen.nl` and EU VAT/OSS guidance.

- **Agent-native, zero runtime code.** The shipped plugin contains only static files (Markdown, YAML, plugin manifests, icons and `LICENSE`) — no MCP server, scripts, hooks or backend.
- **Progressive disclosure.** Each skill loads [boundaries.md](plugins/nl-tax-agent-skills/skills/nl-tax-shared-resources/boundaries.md), looks up tax year and topic in [knowledge-index.md](plugins/nl-tax-agent-skills/skills/nl-tax-shared-resources/knowledge-index.md), and opens only the notes the question or return needs.
- **Single-table workpacks (v3.0).** Work from typed figures or redacted local documents, trace every figure to its source, flag stale outputs after edits, and optionally persist one resumable Markdown workpack per workflow identity under `workspace/`.
- **English and Dutch.** Ask and work in either language (*je kunt alles gewoon in het Nederlands vragen*).

## Install

Install all skills together — every public skill reads shared tax notes from the sibling `nl-tax-shared-resources` bundle.

### Claude Code

```text
/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
```

On older Claude Code versions without `--marketplace`:

```text
/plugin marketplace add cyanxxy/nl-tax-agent-skills
/plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
```

Update from your terminal: `claude plugin update nl-tax-agent-skills@nl-tax-agent-skills-marketplace`.

*Permissions:* Skills pre-approve only `Read`, `Glob` and `Grep`, and only for the turn in which a skill is invoked; later turns may prompt before reading additional plugin reference files unless you approve reads for the session or add a read allow rule. Pre-approval is not an isolation sandbox — your host's own permission rules still govern file writes and other tools.

### Claude (Cowork, Desktop, web and mobile)

1. Open **[Plugins](https://claude.ai/customize/plugins)** in Claude.
2. Choose **Add**, then **Add marketplace**.
3. Paste `cyanxxy/nl-tax-agent-skills` and confirm.
4. Select **NL Tax Agent Skills** and choose **Add**.

Turn on **Sync automatically** for the marketplace (or choose **Check for updates**) to stay current. If adding a marketplace is blocked, download the [Claude ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-claude.zip) and choose **Add** → **Upload plugin**. With a work account, you may need to ask your admin.

### Codex CLI

```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```

Update: `codex plugin marketplace upgrade`, then run the second command again.

### ChatGPT (web Plugins)

1. **[Download the ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip)** (do not unzip).
2. Open **[Plugins](https://chatgpt.com/plugins)** in ChatGPT on the web and choose **Add ZIP file**.
3. Select the downloaded file.

Availability depends on your plan and workspace; with a work account, ask your admin. To update later, upload the newest release ZIP.

### Other agents via the `skills` CLI

Install through the open `skills` CLI (requires Node.js 22.20 or newer) for compatible Agent Skills hosts such as Cursor, Antigravity, OpenCode and GitHub Copilot:

```bash
npx skills add cyanxxy/nl-tax-agent-skills --skill '*' -g
```

Omit `-g` to install only in the current project. Update with `npx skills update -g`, then start a new session.

<details>
<summary><b>Organization deployment (Claude Team/Enterprise &amp; ChatGPT workspace)</b></summary>

- **Claude Team or Enterprise:** Mirror this repository to a private repo, then sync under **Organization settings → Plugins & skills → Marketplaces**.
- **ChatGPT workspace:** An admin can upload the release ZIP or import this repository under **Admin console → Plugins**.

</details>

### Smoke test

Start a new session and prompt:

```text
What changes for me in 2027? I have a job and I own my home.
```

You should get a 2026 vs. 2027 comparison with cited official source URLs.

## Skills

Agents route automatically from natural-language prompts, or you can invoke a skill directly (`/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex, `@` in ChatGPT).

| Skill | Role | Writes files? |
|---|---|---|
| `nl-tax-knowledge` | Read-only rule lookups, rates, dates, letters, procedures (*bezwaar*, *ambtshalve vermindering*) and form locations | Never |
| `nl-tax-annual-return` | Resident annual income tax return (full, VIA check, focused section, 2026 draft prep) | Only with consent |
| `nl-tax-provisional-assessment` | *Voorlopige aanslag* review, request, change and *stopzetten* | Only with consent |
| `nl-tax-international-return` | Migration (M-biljet) and nonresident / cross-border (C-biljet) returns | Only with consent |
| `nl-tax-vat` | Domestic VAT, corrections (*suppletie*), EU sales lists (*opgaaf ICP*) and OSS/IOSS | Only with consent |

All five skills read from the internal **`nl-tax-shared-resources`** bundle (boundaries, knowledge index, sourced tax notes, calculation guides and the v3.0 workpack contract). It is not meant to be invoked directly.

## Coverage

| Workflow | Years | Deliverable & filing target |
|---|:---:|---|
| **Resident income tax return** (employees, homeowners, savers, investors, ZZP/sole traders, and individual VOF/maatschap/man-vrouwfirma partners with an established profit share) | 2025 | Sourced figures, calculations and manual-entry table for **Mijn Belastingdienst** |
| **2026 resident return prep (draft)** | 2026 | Missing documents, reconciliations and early estimate; manual-entry steps follow once official 2026 forms are out |
| ***Voorlopige aanslag*** (review, request, change or stop) | 2026, 2027 | Review summary, stop outcome, or full re-entry table for **Mijn Belastingdienst** |
| **VAT** (*btw-aangifte*, *suppletie* and *opgaaf ICP* for NL sole traders; OSS/IOSS including eligible non-EU suppliers using NL as identification state) | 2025, 2026 | Reconciled figures per rubric/country and manual-entry table for **Mijn Belastingdienst Zakelijk** (or letter outcome where required) |
| **Moving or living abroad** (M-biljet and C-biljet, incl. cross-border workers) | 2025 / 2026 | **2025:** figures mapped per question of the official paper form (M1–108, C1–72)<br>**2026 (draft):** evidence precollection only |
| **Rule questions, letters and tax calendar** (incl. gift/inheritance tax and WKR rule answers) | 2025–2027 | Direct sourced answers with official links (no returns prepared for gift/inheritance tax or WKR) |

**Partnerships (VOF, maatschap, man-vrouwfirma):** once your personal profit share and any investment-deduction split are confirmed through partnership accounts or a tax adviser, `nl-tax-annual-return` can prepare each partner's own separate income tax return.

**Out of scope:** company (BV) corporate tax, partnership profit-split accounting or VOF VAT returns, CV shares, closing down a business (*staking*), returns for a deceased taxpayer (F-biljet), and foreign tax returns.

## How it works

1. **Conversation-first, optional persistence.** Nothing is written by default. With explicit consent in the current session, the agent maintains one readable Markdown workpack per workflow identity under `workspace/` (for example `workspace/nl-tax-annual-2025-workpack.md`, `workspace/nl-tax-provisional-2027-workpack.md`, or `workspace/nl-tax-vat-2026-Q4-workpack.md`). On hosts without a persistent local folder, it delivers a consented download or full chat reply.
2. **One table as single source of truth.** Confirmed workpacks place a single Markdown table near the top (`## What to enter and check`, `## Evidence and checks`, `## Review summary` or `## Outcome`) with explicit provenance on every row: document (`F#`), user statement (`U`), calculated (`C`), baseline (`B`), accepted assumption (`A#`), or blocking question (`?` / `Q#`).
3. **Resumable and stale-aware.** Saved workpacks end with a compact `## Resume` YAML block (legacy v2.x files also resume cleanly). If you change a material figure after generation, the agent freezes the table and any `## Manual steps` under a `STALE` banner until you confirm regeneration.
4. **Transparent math.** Multi-step calculations print intermediate lines using the note's rounding or truncation rule and cite the official source.

### Example

> **Prompt:** I had €150,000 in savings on 1 January 2025 and got €900 interest that year. No partner, no debts. What do I pay in box 3?
>
> **Agent:** About **€324** if you report your actual return (*werkelijk rendement*). Under the standard fictitious calculation, it is about **€455**.
>
> | | Fictitious method | Actual return |
> |---|---:|---:|
> | Taxable return | €1,264 | €900 |
> | Tax at 36% | €455 | **€324** |
>
> Under the 2025 fictitious rules, savings use 1.37% above the €57,684 tax-free allowance (`aandeel` truncated to 61.54% → €1,264). Because your actual interest was lower, reporting it saves about **€131**; the Belastingdienst compares both and applies the lower amount. You will need your bank's 2025 annual overview.

*Shortened illustration based on the bundled 2025 Box 3 notes.*

### Example prompts

| Scenario | Prompt |
|---|---|
| **Check a 2027 provisional assessment** | *My 2027 voorlopige aanslag still uses my old salary. Is it still right?* |
| **Non-renewal letter** | *Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?* |
| **Prepare a 2025 return from local files** | *Help me prepare my 2025 Dutch income tax return using the redacted statements in `./uploads/`.* |
| **Verify a pre-filled return (VIA)** | *Check my pre-filled 2025 return with me. Start with my home.* |
| **2026 prep & missing docs** | *I changed jobs and sold some shares. What do I still need for my 2026 return?* |
| **Quarterly VAT** | *Help me prepare my Dutch VAT return for Q4 2026.* |
| **Migration / cross-border** | *I moved to Rotterdam in September 2025. Which return do I need?* |
| **Deadlines** | *Which tax dates matter to me until April? I file VAT every quarter.* |
| **Quick rule question** | *How much can I give my daughter tax-free in 2027?* |

## Boundaries and privacy

Every skill loads [boundaries.md](plugins/nl-tax-agent-skills/skills/nl-tax-shared-resources/boundaries.md) first:

- **Sourced Dutch tax facts only.** Every rate, threshold, date and form rule comes from a bundled note or an official Dutch tax page opened and cited in the session — never from model memory. (Other EU countries' OSS VAT rates come only from evidence you or an adviser supply.) Material official-page discrepancies (>~€50 or route/deadline) are flagged explicitly.
- **Human-only authenticated portals.** Even if your agent has browser, computer-use or connector tools, the skills forbid logging in, entering values, clicking controls, signing, submitting or retrieving private data on Mijn Belastingdienst or Mijn Belastingdienst Zakelijk, and forbid requesting or handling DigiD or credentials.
- **No executable code, no backend, no tracking.** The plugin ships static files only and pre-approves only `Read Glob Grep` (subject to your host's permission settings). The plugin authors receive none of your data.
- **Data minimization & web-research privacy.** Type amounts or redact BSN, IBAN, policy/assessment numbers and customer VAT IDs before pointing an agent at local files; none are written into workpacks, and taxpayer facts are never put into web searches. Your AI host still processes what you share under its own privacy terms — this plugin is not an offline or local-only guarantee.
- **Explicit, session-scoped consent.** Permission to read a saved workpack is separate from permission to update it. Say `"stop saving"` at any time; the agent never modifies or deletes your source documents.
- **Year and workflow isolation.** Annual, provisional, international and VAT work stay separate. Provisional assessments never use Box 3 *werkelijk rendement*.
- **Honest review basis (not tax advice).** The rules come from official pages checked mostly by AI, not by a tax professional, and the annual 2026 note is still a draft while the official form is pending. AI can make mistakes; verify every figure and official link before filing, and consult a *belastingadviseur* for complex or high-stakes cases.

## Links

[Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Report an error](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose) · [Apache 2.0 License](LICENSE)

Not affiliated with the Belastingdienst.
