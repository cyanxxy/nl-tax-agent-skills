# NL Tax Agent Skills

Free, open-source Agent Skills plugin that helps your AI agent prepare Dutch tax paperwork (2025–2026 returns and the 2026–2027 *voorlopige aanslag*) and answer rule questions from official sources. It shows what to enter, where each figure comes from and what is missing. You check the numbers and file yourself.

## Quick start

Prompt your agent in English or Dutch:

- *"My 2027 voorlopige aanslag still uses my old salary. Is it still right?"*
- *"Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?"*
- *"Check my pre-filled 2025 return with me. Start with my home."*
- *"What do I still need for my 2026 return?"*
- *"Help me prepare my Dutch VAT return for Q4 2026."*
- *"Which tax dates matter to me until April?"*

## Install

Install all skills together — they share the tax notes in `nl-tax-shared-resources`.

- **Claude Code:**

  ```text
  /plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
  ```

- **Claude (Cowork, Desktop, web and mobile):** [Plugins](https://claude.ai/customize/plugins) → Add → Add marketplace → `cyanxxy/nl-tax-agent-skills`, then select **NL Tax Agent Skills** → **Add** (or upload the [Claude ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-claude.zip)). With a work account, you may need to ask your admin.
- **Codex CLI:**

  ```bash
  codex plugin marketplace add cyanxxy/nl-tax-agent-skills
  codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
  ```

- **ChatGPT (web):** Download the [ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip) (do not unzip), then [Plugins](https://chatgpt.com/plugins) → Add ZIP file, where your plan offers it.
- **Antigravity:**

  ```bash
  agy plugin install https://github.com/cyanxxy/nl-tax-agent-skills
  ```

- **Other agents via the `skills` CLI** (Node.js 22.20+, e.g. Cursor, OpenCode, GitHub Copilot):

  ```bash
  npx skills add cyanxxy/nl-tax-agent-skills --skill '*' -g
  ```

## Skills

Agents route automatically from natural-language prompts. To invoke one directly, type `/` in the Claude app and pick it from the list, `/<name>` in Claude Code (or `/nl-tax-agent-skills:<name>` if another command has that name) and Antigravity, `$nl-tax-agent-skills:<name>` in Codex, or `@` in ChatGPT.

| Skill | Role |
|---|---|
| `nl-tax-knowledge` | Read-only answers on rules, rates, dates, 2027 changes, letters, *bezwaar*/*ambtshalve vermindering* and form locations; also company cars, business investments, *toeslagen*, tax debts, payroll tax for employees, gift, inheritance and transfer tax, and the return after a death |
| `nl-tax-annual-return` | Resident annual return (2025 full/VIA/focused preparation; 2026 evidence and early estimate) |
| `nl-tax-provisional-assessment` | *Voorlopige aanslag* 2026 and 2027 (review, request, change or *stopzetten*) |
| `nl-tax-international-return` | M-biljet and C-biljet returns (2025 paper-form mapping; 2026 evidence precollection) |
| `nl-tax-vat` | 2025–2026 (2027 as draft totals) *btw-aangifte*, *suppletie*, *opgaaf ICP* (NL sole traders) and OSS/IOSS (incl. eligible non-EU suppliers using NL as identification state) |

Each preparation skill owns its workflow end-to-end, including the single-table workpack and manual-entry list. `nl-tax-shared-resources` holds the shared boundaries, over 90 source-cited Markdown notes and calculation guides, and the v3.0 workpack contract.

## Coverage

| Workflow | Years | Deliverable & filing target |
|---|:---:|---|
| Resident income tax return (employees, homeowners, savers, investors, sole traders, and individual VOF/maatschap/man-vrouwfirma partners with an established profit share) | 2025 | Sourced figures and entry table for **Mijn Belastingdienst** |
| Getting ready for 2026 return (draft) | 2026 | Missing documents, evidence and early estimate; entry steps follow once official 2026 forms are out |
| *Voorlopige aanslag*: review, request, change or stop | 2026, 2027 | Review summary, stop outcome, or full re-entry table for **Mijn Belastingdienst** |
| VAT returns, corrections, ICP (NL sole traders) and OSS/IOSS (incl. eligible non-EU suppliers using NL as identification state) | 2025, 2026; 2027 (draft) | Reconciled figures per rubric/country and entry table for **Mijn Belastingdienst Zakelijk** (or letter outcome where required); **2027 (draft):** totals and due date, no entry steps until the official explanation is out |
| Moving or living abroad (M and C returns) | 2025 / 2026 | **2025:** figures mapped per question of the official paper form (M1–108, C1–72); **2026 (draft):** evidence only |
| Rule questions, letters and dates | 2025–2027 | Direct answers with official source URLs |

**Out of scope:** company (BV) corporate tax, partnership profit-split accounting or VOF VAT returns, CV shares, closing down a business, returns for someone who has died (F-biljet), and foreign tax returns.

## Boundaries, files and privacy

- **Runs nothing.** Static files only (Markdown, YAML, manifests, icons): no scripts, hooks or MCP servers. Every public skill pre-approves only `Read Glob Grep` (subject to your host's permission settings).
- **Human-only portals.** Never logs in, enters values, signs or submits on Mijn Belastingdienst or Mijn Belastingdienst Zakelijk, even if browser or computer-use tools are available. Never asks for DigiD, BSN or IBAN.
- **Reads:** its own bundled tax notes and the typed figures, redacted documents or saved workpacks you share. May look up public official Dutch tax pages (such as `belastingdienst.nl`) without sending any taxpayer data.
- **Writes:** nothing by default. With explicit consent in the current session, keeps one resumable Markdown workpack per return, application or period under `workspace/` (or delivers a download / chat reply). Say `"stop saving"` at any time; never modifies or deletes your source documents.
- **Honest review basis (not tax advice).** Rules come from official pages checked mostly by AI, not by a tax professional, and annual 2026 and VAT 2027 stay draft until the official form or explanation is out. Verify every figure and link before filing. Your AI host processes what you share under its own privacy terms; the plugin has no server, account or tracking.

[Source](https://github.com/cyanxxy/nl-tax-agent-skills) · [Privacy](https://github.com/cyanxxy/nl-tax-agent-skills/blob/main/PRIVACY.md) · [Terms](https://github.com/cyanxxy/nl-tax-agent-skills/blob/main/TERMS.md) · [Report a mistake](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose) · Apache-2.0 · Not affiliated with the Belastingdienst.
