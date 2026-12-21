# NL Tax Agent Skills

Get your Dutch taxes done with your AI assistant. It tells you what to fill in, where each figure comes from and what you are still missing. You check it and file it yourself.

## Start here

Ask in English or Dutch, for example:

- *"My 2027 voorlopige aanslag still uses my old salary. Is it still right?"*
- *"Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?"*
- *"Check my pre-filled 2025 return with me. Start with my home."*
- *"What do I still need for my 2026 return?"*
- *"Help me prepare my VAT return for Q4 2026."*
- *"Which tax dates matter to me until April?"*

## What it can do

| | Years | You end up with |
|---|:---:|---|
| Income tax return for employees, homeowners, savers, investors and sole traders | 2025 | All your figures, plus a list of what to enter |
| Getting ready for your next return | 2026 | What you have, what is missing and an early estimate. The full return follows when the official forms are out |
| Voorlopige aanslag: check, request, change or stop | 2026, 2027 | What is right or wrong, and what to enter if you change it |
| VAT returns, corrections, EU sales lists (ICP) and One Stop Shop | 2025, 2026 | Your figures per box, plus a list of what to enter |
| Moving or living abroad (M and C returns) | 2025 | Your figures per question of the official form |
| Questions and dates | 2025 to 2027 | A direct answer with the official source |

**Partnerships (VOF, maatschap, man-vrouwfirma):** it can help prepare each partner's own income-tax return once your personal profit share is established.

**Not for:** company (BV) corporate tax, partnership profit-split accounting or VOF VAT returns, closing down a business, returns for someone who has died, and foreign tax returns.

## Good to know

- **This is help with preparing, not tax advice.** The rules come from official pages and were checked against them, mostly by AI and not by a tax professional. Check the figures before you file.
- **It never logs in and never files.** It does not ask for your DigiD, BSN or IBAN. Cover those before you share a document, or type the amounts.
- **Your AI app reads what you share**, under its own privacy terms. The plugin has no server, account or tracking, and its makers receive nothing.

## What it reads and writes

- **Runs:** nothing. The plugin is Markdown and YAML: no scripts, hooks or MCP servers.
- **Reads:** its own tax notes, and the documents and saved files you share.
- **Writes:** nothing by default. If you say yes, it keeps one readable Markdown file per return in `workspace/`, or gives you a download. Say "stop saving" at any time. It never changes or deletes your own documents.
- **Looks up:** it may open public official pages such as belastingdienst.nl. No personal data is sent.

## Install

- **Claude app or website:** [Plugins](https://claude.ai/customize/plugins) -> Add -> Add marketplace -> `cyanxxy/nl-tax-agent-skills`.
- **ChatGPT website:** download the [ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip), then [Plugins](https://chatgpt.com/plugins) -> Add ZIP file, where your plan offers it.
- **Claude Code:**

  ```text
  /plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
  ```

- **Codex CLI:**

  ```bash
  codex plugin marketplace add cyanxxy/nl-tax-agent-skills
  codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
  ```

- **Other tools** (Node.js 22.20 or newer):

  ```bash
  npx skills add cyanxxy/nl-tax-agent-skills --skill '*' -g
  ```

Install all skills together, because they share the same tax notes.

## The skills

You don't need to know these; just ask. To start one directly, use `/nl-tax-agent-skills:<name>` in Claude Code, `$<name>` in Codex or `@` in ChatGPT.

| Skill | What it does |
|---|---|
| `nl-tax-knowledge` | Answers questions about rules, amounts, dates and letters |
| `nl-tax-annual-return` | Income tax return 2025, and getting ready for the 2026 return |
| `nl-tax-provisional-assessment` | Voorlopige aanslag 2026 and 2027 |
| `nl-tax-international-return` | M and C returns for moving or living abroad |
| `nl-tax-vat` | VAT returns, corrections (suppletie), EU sales lists (opgaaf ICP) and OSS/IOSS |

Each preparation skill also makes the list of what to enter. `nl-tax-shared-resources` holds the tax notes the other skills use.

[Website and source](https://github.com/cyanxxy/nl-tax-agent-skills) · [Report a mistake](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose) · Apache-2.0 · Not affiliated with the Belastingdienst.
