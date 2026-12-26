<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="" width="96" />

# NL Tax Agent Skills

**Prepare your Dutch taxes with Claude, ChatGPT, Codex or Antigravity.**<br />
Ask a tax question, or prepare your tax return, *voorlopige aanslag* (your monthly refund or payment) or VAT return.<br />
Free, open source, and works with other agents too.

[![Latest release](https://img.shields.io/github/v/release/cyanxxy/nl-tax-agent-skills?label=release&color=21468b)](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest)
[![CI](https://img.shields.io/github/actions/workflow/status/cyanxxy/nl-tax-agent-skills/ci.yml?branch=main&label=CI)](https://github.com/cyanxxy/nl-tax-agent-skills/actions/workflows/ci.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-f68b1f)](LICENSE)

[What it covers](#what-it-covers) · [Install](#install) · [Try it](#try-it) · [How it works](#how-it-works) · [Evals](#evals) · [Limits](#limits)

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

The plugin is free; you use it with your own AI account. Works in English and Dutch. *Je kunt alles gewoon in het Nederlands vragen.*

## What it covers

| What | Years | You get |
|---|:---:|---|
| **Question about a rule, letter or deadline**, also on objections (*bezwaar*), deductions you missed up to 5 years back, *toeslagen*, gift and inheritance tax, paying a tax debt, payslips, company cars, business investments and buying a home | 2025–2027 | An answer with links to official sources |
| **Income tax return** for full-year residents, including ZZP | 2025–2026 | A check of your pre-filled return, calculations and a list of figures to enter |
| ***Voorlopige aanslag*** for full-year residents | 2026–2027 | A review, or a complete entry list for a request or change, plus guidance on stopping an eligible monthly refund |
| ***Btw-aangifte*, *suppletie*, *opgaaf ICP*** for sole traders established in the Netherlands | 2025–2027 | Reconciled amounts per section of the form |
| **OSS / IOSS**, also for eligible non-EU suppliers registered through the Netherlands | 2025–2027 | Figures by country and VAT rate |
| **M-biljet / C-biljet** (moving or living abroad) | 2025–2026 | Figures matched to the questions of the official form |

Some 2026 and 2027 forms and explanations are not final yet. You still get the full preparation, with a short note on what can change.

Partners in a *vof*, *maatschap* or *man-vrouwfirma* can prepare their own income tax return once their profit share and any investment deduction split are established.

**Questions only** (no return or application is prepared): gift, inheritance and transfer tax, *toeslagen*, payroll tax for employees, the *werkkostenregeling*, and the return for someone who has died.

**Not covered:** corporate tax for a BV, dividing partnership profit, VAT returns for a *vof*, *cv* shares, closing a business, and tax returns for other countries.

## Install

### Claude app

Works on claude.ai, in the desktop app (including Cowork) and on your phone.

1. Open [Plugins](https://claude.ai/customize/plugins) and choose **Add**, then **Add marketplace**.
2. Paste `cyanxxy/nl-tax-agent-skills` and confirm.
3. Select **NL Tax Agent Skills** and choose **Add**.

Marketplace blocked? Download the [Claude ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-claude.zip) and choose **Add**, then **Upload plugin**.

### Claude Code

Already added it in the Claude app with the same account? Then you have it here too. Otherwise, type this in a Claude Code session:

```text
/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
```

Claude Code may ask to read the plugin's tax notes, also after your first message. You can approve this: the notes are plain text.

### ChatGPT

1. Download the [ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip). Do not unzip it.
2. Open [Plugins](https://chatgpt.com/plugins) on the web and choose **Add ZIP file**.

Availability depends on your plan and workspace.

### Codex

Run this in a terminal:

```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```

### Antigravity

Run this in a terminal:

```bash
agy plugin install https://github.com/cyanxxy/nl-tax-agent-skills
```

The Antigravity app on the same computer uses the same plugin folder.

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
| Claude app | Turn on **Sync automatically** for the marketplace, or choose **Check for updates**. Uploaded the ZIP? Upload the newest one |
| Claude Code | `claude plugin update nl-tax-agent-skills@nl-tax-agent-skills-marketplace`, then restart Claude Code |
| ChatGPT | Open the plugin's details, choose **Upload new version** and select the newest ZIP |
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

Before you share a document, cover your BSN, account and reference numbers, and any customer details.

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

1. **Ask or share.** Type your amounts or add documents. The agent picks the right skill and opens only the notes it needs.
2. **Work it out together.** It asks for what is missing, shows its calculations and compares options, such as splitting deductions with your partner.
3. **Check and file.** You get one table to work from, and you enter the figures yourself. The agent never logs in or submits for you.

Want to continue later? Ask for a *workpack*, one Markdown file with figures, sources and open questions. With your permission, the agent saves it or offers a download; if the app supports neither, you get the result in chat. To pick up again, attach that file or open the same folder.

<details>
<summary><b>The five skills</b></summary>

<br />

Your agent picks one from your question. To choose one yourself:

| Where | Type |
|---|---|
| Claude app | `/`, then `nl-tax`, and pick it from the list |
| Claude Code | `/nl-tax-vat`, or `/nl-tax-agent-skills:nl-tax-vat` if another command has that name |
| Codex | `$` or `/skills` and pick it from the list, or `$nl-tax-agent-skills:nl-tax-vat` in full |
| ChatGPT | `@` and pick it from the list |
| Antigravity | `/nl-tax-vat` |

You can add details after the name, such as `/nl-tax-vat Q4 2026 icp`. With the `skills` CLI, the Codex name is just `$nl-tax-vat`.

| Skill | What it does |
|---|---|
| [`nl-tax-knowledge`](plugins/nl-tax-agent-skills/skills/nl-tax-knowledge/SKILL.md) | Answers questions about rules, rates, dates and letters |
| [`nl-tax-annual-return`](plugins/nl-tax-agent-skills/skills/nl-tax-annual-return/SKILL.md) | Resident income tax return |
| [`nl-tax-provisional-assessment`](plugins/nl-tax-agent-skills/skills/nl-tax-provisional-assessment/SKILL.md) | *Voorlopige aanslag* |
| [`nl-tax-international-return`](plugins/nl-tax-agent-skills/skills/nl-tax-international-return/SKILL.md) | M-biljet and C-biljet |
| [`nl-tax-vat`](plugins/nl-tax-agent-skills/skills/nl-tax-vat/SKILL.md) | Btw, corrections, ICP and OSS/IOSS |

The skills and tax notes are plain text, and the plugin runs no code of its own. Browse the [tax notes](plugins/nl-tax-agent-skills/skills/nl-tax-shared-resources/knowledge-index.md) to see what your agent reads.

</details>

## Evals

### 2027 evaluation results

On 26 December 2026, GPT-6.3 Astra Medium answered 53 synthetic taxpayer
questions using the plugin. A separate Astra judge scored the replies.
**49 of 53 passed every scored check.** Four missed a clarity or sourcing
check. The provisional assessment and core evals overlap.

![2027 evals passing every scored check. All 49 of 53, provisional assessment 28 of 28, core 18 of 19.](.github/assets/eval-2027.svg)

### With vs without the plugin

For this comparison, judges scored **answer content alone**. That explains
why the core score with the plugin is 19 of 19 here and 18 of 19 above.
On 12 independent evals written after the plugin and graders were frozen,
Astra answered every prompt correctly by the stated criteria in both runs.

![Core evals passed 19 of 19 with the plugin and 4 of 19 without. Independent evals passed 12 of 12 in both groups.](.github/assets/eval-comparison.svg)

These single runs used no live web lookup. They do not establish accuracy
on real returns. [Read the eval report, including the four misses and excluded checks](evals/2026-12-26.md).

## Limits

This is not tax advice. The rules come from official pages and were checked mostly by AI, not by a tax professional. Check every figure before you file, and ask a *belastingadviseur* when the case is complex or a lot of money is involved.

The plugin has no server, account or tracking, saves nothing unless you agree, and never asks for your DigiD, BSN or IBAN. Your AI provider does process what you share, under its own terms; see [PRIVACY.md](PRIVACY.md).

## Help improve it

Found a wrong figure or a confusing answer? [Report it](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose), without personal details. To contribute, start with [CONTRIBUTING.md](CONTRIBUTING.md).

<div align="center">
<br />

[Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [License](LICENSE)

<sub>Not affiliated with the Belastingdienst.</sub>

</div>
