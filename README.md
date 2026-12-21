<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="" width="84" />

# Get your Dutch taxes done with Claude or ChatGPT

This free plugin teaches your AI assistant the Dutch tax rules.<br />
It tells you **what to fill in**, **where each figure comes from** and **what you are still missing**.<br />
You check it and file it yourself.

**[Install](#install)** · **[What you can ask](#what-you-can-ask)** · **[Your data](#your-data)** · **[Questions](#questions)**

</div>

## Why use it

Filling in the form is the easy part. Finding out what applies to you takes the time:

- You get a letter about a *voorlopige aanslag* and don't know if you have to do something.
- Your return is already filled in, and you can't tell whether anything is missing.
- The amounts change every year, and it is easy to read about the wrong one.
- You have three questions, and hiring an adviser for them feels like too much.

You can ask an AI. But on its own it can mix up tax years, or fill a gap with a figure you never gave.

With this plugin, your assistant works from the official rules for each tax year:

- **The right year.** Rules and amounts for 2025, 2026 and 2027 are kept apart.
- **Questions, not guesses.** If a figure is missing, it tells you which document has it.
- **Answers you can check.** You see the calculation and a link to the official page.
- **A clear finish.** For most returns you get a list of what to enter in Mijn Belastingdienst.

## What it looks like

> **You:** I had €150,000 in savings on 1 January 2025 and got €900 interest that year. No partner, no debts. What do I pay in box 3?
>
> **Assistant:** About **€324**, if you report your actual return. If you don't, it is about €455.
>
> | | Standard calculation | Your actual return |
> |---|---:|---:|
> | Return that counts | €1,264 | €900 |
> | Tax at 36% | €455 | **€324** |
>
> The standard calculation assumes your savings earned 1.37%, and leaves the first €57,684 tax-free. You really earned less, so filling in your actual interest saves you about **€131**. The Belastingdienst compares both and uses the lower one.
>
> You need your bank's 2025 year overview. Shall we go through the rest of your 2025 return?

*Shortened example. The figures follow the official 2025 rules.*

## Install

Pick the app you already use. It takes about a minute and you don't need any technical knowledge.

### Claude (app or website)

1. Open **[Plugins](https://claude.ai/customize/plugins)** in Claude.
2. Choose **Add**, then **Add marketplace**.
3. Paste `cyanxxy/nl-tax-agent-skills` and confirm.
4. Select **NL Tax Agent Skills** and choose **Add**.

It then also works in the desktop app, on your phone and in Claude Code with the same account. To always have the newest rules, turn on **Sync automatically** for the marketplace, or choose **Check for updates** now and then.

Is adding a marketplace blocked? Download the [Claude ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-claude.zip) and choose **Add**, then **Upload plugin**. With a work account, you may need to ask your admin.

### ChatGPT (website)

1. **[Download the ChatGPT ZIP](https://github.com/cyanxxy/nl-tax-agent-skills/releases/latest/download/nl-tax-agent-skills-chatgpt.zip)**. Don't unzip it.
2. Open **[Plugins](https://chatgpt.com/plugins)** in ChatGPT on the web and choose **Add ZIP file**.
3. Select the file you downloaded.

Don't see that option? It depends on your plan and workspace. With a work account, ask your admin. To update later, download and upload the newest ZIP.

### Check that it works

Start a new chat and ask:

```text
What changes for me in 2027? I have a job and I own my home.
```

You should see 2026 next to 2027, with links to official pages.

<details>
<summary><b>Claude Code, Codex, Cursor and other developer tools</b></summary>

**Claude Code**

```text
/plugin install nl-tax-agent-skills --marketplace cyanxxy/nl-tax-agent-skills
```

If your version doesn't know `--marketplace`, update Claude Code, or run these two instead:

```text
/plugin marketplace add cyanxxy/nl-tax-agent-skills
/plugin install nl-tax-agent-skills@nl-tax-agent-skills-marketplace
```

To update: `claude plugin update nl-tax-agent-skills@nl-tax-agent-skills-marketplace` in your terminal.

**Codex CLI**

```bash
codex plugin marketplace add cyanxxy/nl-tax-agent-skills
codex plugin add nl-tax-agent-skills@nl-tax-agent-skills-local
```

To update: `codex plugin marketplace upgrade`, then run the second command again.

**Cursor, GitHub Copilot, OpenCode, Antigravity and others** (needs Node.js 22.20 or newer)

```bash
npx skills add cyanxxy/nl-tax-agent-skills --skill '*' -g
```

`-g` installs for all your projects; leave it out to install only in the current folder. To update: `npx skills update -g`.

Install all skills together, because they share the same tax notes. Start a new session afterwards.

</details>

<details>
<summary><b>For a whole organization</b></summary>

- **Claude Team or Enterprise:** copy this repository to a private one, then sync it under **Organization settings → Plugins & skills → Marketplaces**.
- **ChatGPT workspace:** an admin can upload the release ZIP, or import this repository, under **Admin console → Plugins**.

</details>

## What you can ask

Just write what's on your mind, in English or Dutch. *Je kunt alles gewoon in het Nederlands vragen.*

| Your situation | Try this |
|---|---|
| **I got a letter** | *Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?* |
| **I have a new job or a raise** | *My 2027 voorlopige aanslag still uses my old salary. Is it still right?* |
| **I need to do my 2025 return** | *Help me with my 2025 tax return. I have my jaaropgaaf and mortgage statement.* |
| **My return is already filled in** | *Check my pre-filled 2025 return with me. Start with my home.* |
| **I want to be ready for 2026** | *I changed jobs and sold some shares. What do I still need for my 2026 return?* |
| **I work for myself** | *Help me prepare my VAT return for Q4 2026.* |
| **I'm moving to or from the Netherlands** | *I moved to Rotterdam in September 2025. Which return do I need?* |
| **I keep missing deadlines** | *Which tax dates matter to me until April? I file VAT every quarter.* |
| **I just have a question** | *How much can I give my daughter tax-free in 2027?* |

## What it can do for you

| | Years | You end up with |
|---|:---:|---|
| **Income tax return** for employees, homeowners, savers, investors and sole traders | 2025 | All your figures, plus a list of what to enter |
| **Getting ready for your next return** | 2026 | What you have, what is missing and an early estimate. The full return follows when the official forms are out |
| **Voorlopige aanslag** (monthly tax refund or payment): check, request, change or stop | 2026, 2027 | What is right or wrong, and what to enter if you change it |
| **VAT**: returns, corrections, EU sales lists (ICP) and One Stop Shop | 2025, 2026 | Your figures per box, plus a list of what to enter |
| **Moving or living abroad** (M and C returns) | 2025 | Your figures per question of the official form |
| **Questions and dates** | 2025 to 2027 | A direct answer with the official source |

**Partnerships (VOF, maatschap, man-vrouwfirma):** it can help prepare each partner's own separate income-tax return once your personal profit share is established (confirm the partnership profit split and any investment-deduction split via your partnership accounts or a tax adviser; partnership VAT returns are not covered).

**Not for:** company (BV) corporate tax, partnership profit-split accounting or VOF VAT returns, closing down a business, returns for someone who has died, and foreign tax returns. It will tell you when you need a tax adviser.

## How it works

1. **Tell it what you need.** Type your figures, or share a document such as your *jaaropgaaf*.
2. **It asks only what is missing.** Not sure about something? Skip it and come back later.
3. **You get your figures**, each with its source and calculation. Want to continue another day? Ask it to save your work.
4. **You enter them yourself** in Mijn Belastingdienst, using the list it gives you. If you change a figure later, it tells you the old list is out of date.

## Your data

- **It never logs in and never files.** You never need to share your DigiD.
- **Cover your BSN and account numbers** before you share a document, or just type the amounts.
- **We receive nothing.** The plugin is a set of text files. It has no server, no account and no tracking.
- **Your AI app does read what you share**, under its own privacy terms.
- **Nothing is saved unless you say yes.** Then it is one readable file that you keep and can delete.

Read the full [privacy policy](PRIVACY.md).

## Questions

**Can I trust the figures?**
The rules come from official pages and were checked against them, mostly by AI and not by a tax professional. You always see the source and the calculation, so you can check each figure yourself. Do that before you file, because AI can make mistakes.

**Is this tax advice?**
No. It helps you prepare. You decide and you are responsible for your return. For a complicated or high-stakes situation, see a tax adviser. Your prepared figures will save them time too.

**What does it cost?**
The plugin is free and open source. You only need an account with Claude, ChatGPT or another supported app.

**Can it fill in Mijn Belastingdienst for me?**
No, on purpose. You log in, enter the figures and press send, so you always see what you are signing.

**Using Claude Code?**
Skills pre-approve `Read`, `Glob`, and `Grep` only for the turn in which a skill is invoked; later turns may ask permission before reading additional plugin reference files unless you approve reads for the session or add a read allow rule.

**It got something wrong. What now?**
Please [tell us](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose). A link to the official page helps. Leave out personal details.

## More

[What's new](CHANGELOG.md) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Apache 2.0 license](LICENSE)

Not affiliated with the Belastingdienst.
