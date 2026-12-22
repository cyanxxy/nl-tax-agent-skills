<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="" width="96" />

# NL Tax Agent Skills

**Prepare your Dutch taxes with Claude, ChatGPT or Codex.**<br />
Ask a tax question, or prepare your return, *voorlopige aanslag* or *btw-aangifte*.<br />
Free, open source, and works with other agents too.

[![Latest release](https://img.shields.io/github/v/release/cyanxxy/nl-tax-agent-skills?label=release&color=21468b)](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest)
[![CI](https://img.shields.io/github/actions/workflow/status/cyanxxy/nl-tax-agent-skills/ci.yml?branch=main&label=CI)](https://github.com/cyanxxy/nl-tax-agent-skills/actions/workflows/ci.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-f68b1f)](LICENSE)

[What it covers](#what-it-covers) · [Install](#install) · [Try it](#try-it) · [How it works](#how-it-works) · [Limits](#limits)

</div>

<br />

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset=".github/assets/claude-phone-dark.png" />
    <source media="(max-width: 600px)" srcset=".github/assets/claude-phone-light.png" />
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/claude-dark.png" />
    <img src=".github/assets/claude-light.png" alt="A conversation in Claude. The user asks it to check a pre-filled 2025 tax return. Claude answers that three of the four figures need correcting, with a table showing the pre-filled figure, the user's figure and what to do for wages, wage tax, WOZ value and mortgage interest." width="820" />
  </picture>
  <br />
  <sub>A real answer from Claude using this plugin, with made-up figures, shown in a recreated app window.</sub>
</p>

You get sourced figures, step-by-step calculations and a list of what is still missing, backed by more than 90 notes linked to official sources. You check the figures and file yourself.

Works in English and Dutch. *Je kunt alles gewoon in het Nederlands vragen.*

## What it covers

| What | Years | You get |
|---|:---:|---|
| **Question about a rule, letter or deadline**, also on *toeslagen*, paying a tax debt, payslips and buying a home | 2025–2027 | An answer with links to official sources |
| **Income tax return** for full-year residents, including ZZP | 2025 | A check of your pre-filled return, calculations and a list of figures to enter |
| **Income tax return** for full-year residents | 2026 | A list of missing documents and an early estimate; the official form is not out yet |
| ***Voorlopige aanslag*** for full-year residents | 2026–2027 | A review, or a complete entry list for a request or change, plus guidance on stopping an eligible monthly refund |
| ***Btw-aangifte*, *suppletie*, *opgaaf ICP*** for sole traders established in the Netherlands | 2025–2026 | Reconciled amounts per section of the form |
| **OSS / IOSS**, also for eligible non-EU suppliers registered through the Netherlands | 2025–2026 | Figures by country and VAT rate |
| **M-biljet / C-biljet** (moving or living abroad) | 2025–2026 | 2025 figures matched to the paper form; 2026 document collection only |

Partners in a *vof*, *maatschap* or *man-vrouwfirma* can prepare their own income tax return once their profit share and any investment deduction split are established.

**Not covered:** corporate tax for a BV, dividing partnership profit, VAT returns for a *vof*, *cv* shares, closing a business, returns for someone who has died, and foreign returns. Gift tax, inheritance tax, transfer tax, *toeslagen*, payroll tax for employees, the *werkkostenregeling* and rules for a return after a death are question-only.

## Install

### Claude app

1. Open [Plugins](https://claude.ai/customize/plugins) and choose **Add**, then **Add marketplace**.
2. Paste `cyanxxy/nl-tax-agent-skills` and confirm.
3. Select **NL Tax Agent Skills** and choose **Add**.

Marketplace blocked? Download the [Claude ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-claude.zip) and choose **Add**, then **Upload plugin**.

### Claude Code

```text
/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
```

### ChatGPT

1. Download the [ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip). Do not unzip it.
2. Open [Plugins](https://chatgpt.com/plugins) on the web and choose **Add ZIP file**.

Availability depends on your plan and workspace.

### Codex

```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```

### Antigravity

```bash
agy plugin install https://github.com/cyanxxy/nl-tax-agent-skills
```

### Cursor, GitHub Copilot, OpenCode and others

Needs Node.js 22.20+. Install all skills together, as they share the tax notes.

```bash
npx skills add cyanxxy/nl-tax-agent-skills --skill '*' -g
```

Omit `-g` to install only in the current project.

<details>
<summary><b>Updating, older versions and organizations</b></summary>

<br />

| Where | How to update |
|---|---|
| Claude app | Turn on **Sync automatically** for the marketplace, or choose **Check for updates** |
| Claude Code | `claude plugin update nl-tax-agent-skills@nl-tax-agent-skills-marketplace`, then restart Claude Code |
| ChatGPT | Upload the newest ZIP |
| Codex | `codex plugin marketplace upgrade nl-tax-agent-skills-local`, then run the `codex plugin add` command again |
| Antigravity | Run `agy plugin install https://github.com/cyanxxy/nl-tax-agent-skills` again |
| `skills` CLI | `npx skills update -g`, then start a new session |

**Older Claude Code** without `--marketplace`:

```text
/plugin marketplace add cyanxxy/nl-tax-agent-skills
/plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
```

**Work accounts** may need an admin to add the plugin.

- Claude Team or Enterprise: mirror this repository to a private one, then sync under **Organization settings → Plugins & skills → Marketplaces**.
- ChatGPT workspace: an admin uploads the ZIP or imports this repository under **Admin console → Plugins**.

</details>

## Try it

Start a new conversation and test your install:

> What changes for my Dutch income tax in 2027? I have a job and I own my home.

A working install returns a 2026 and 2027 comparison with links to official sources. If yours does not, [choose the skill yourself](#how-it-works) under *The five skills*.

More prompts to ask in your own words:

> My 2027 voorlopige aanslag still uses my old salary. Is it still right?

> Check my pre-filled 2025 return with me. Start with my home.

> Help me prepare my Dutch VAT return for Q4 2026.

> I moved to Rotterdam in September 2025. Which return do I need?

> Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?

### An example in Codex

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset=".github/assets/codex-phone.png" />
    <img src=".github/assets/codex.png" alt="Codex answers a box 3 question about €150,000 in savings and €900 interest in 2025. Box 3 tax is €324 on the actual return, compared with €455 under the standard method, a saving of €131." width="720" />
  </picture>
  <br />
  <sub>A real Codex session with this plugin's skills and made-up figures. Official sources: <a href="https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2025">box 3 calculation 2025</a> and <a href="https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/werkelijk-rendement-belastingaangifte">actual return</a>.</sub>
</p>

## How it works

1. **Ask or share.** Type your amounts or add documents, with personal identifiers such as your BSN removed. The agent picks the right skill and opens only the notes it needs.
2. **Work it out together.** It asks for what is missing, shows its calculations and compares options, such as splitting deductions with your partner.
3. **Check and file.** You get one table to work from, and you enter the figures yourself. The agent never logs in or submits for you.

Want to continue later? Ask for a *workpack*, one Markdown file with figures, sources and open questions. With your permission, the agent saves it or offers a download; if the app supports neither, you get the result in chat.

<details>
<summary><b>The five skills</b></summary>

<br />

Your agent picks one from your question. To choose one yourself:

| Where | Type |
|---|---|
| Claude Code | `/nl-tax-vat`, or `/nl-tax-agent-skills:nl-tax-vat` if another command has that name |
| Codex | `$` or `/skills` and pick it from the list, or `$nl-tax-agent-skills:nl-tax-vat` in full |
| ChatGPT | `@` and pick it from the list |
| Antigravity | `/nl-tax-vat` |

You can add details after the name, such as `/nl-tax-vat Q4 2026 icp`. With the `skills` CLI, the Codex name is just `$nl-tax-vat`.

Claude Code may ask again to read the plugin's tax notes after your first message. You can approve this: the notes are plain text.

| Skill | What it does |
|---|---|
| [`nl-tax-knowledge`](plugins/nl-tax-agent-skills/skills/nl-tax-knowledge/SKILL.md) | Answers questions about rules, rates, dates and letters |
| [`nl-tax-annual-return`](plugins/nl-tax-agent-skills/skills/nl-tax-annual-return/SKILL.md) | Resident income tax return |
| [`nl-tax-provisional-assessment`](plugins/nl-tax-agent-skills/skills/nl-tax-provisional-assessment/SKILL.md) | *Voorlopige aanslag* |
| [`nl-tax-international-return`](plugins/nl-tax-agent-skills/skills/nl-tax-international-return/SKILL.md) | M-biljet and C-biljet |
| [`nl-tax-vat`](plugins/nl-tax-agent-skills/skills/nl-tax-vat/SKILL.md) | Btw, corrections, ICP and OSS/IOSS |

The skills and tax notes are plain text, and the plugin runs no code of its own. Browse the [tax notes](plugins/nl-tax-agent-skills/skills/nl-tax-shared-resources/knowledge-index.md) to see what your agent reads.

</details>

## Limits

This is not tax advice. The rules come from official pages and were checked mostly by AI, not by a tax professional. Check every figure before you file, and ask a *belastingadviseur* when the case is complex or a lot of money is involved.

Your AI provider processes what you share under its own terms; see [PRIVACY.md](PRIVACY.md).

## Help improve it

Found a wrong figure or a confusing answer? [Report it](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose), without personal details. To contribute, start with [CONTRIBUTING.md](CONTRIBUTING.md).

<div align="center">
<br />

[Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [License](LICENSE)

<sub>Not affiliated with the Belastingdienst.</sub>

</div>
