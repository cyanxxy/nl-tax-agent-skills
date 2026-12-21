<div align="center">

<img src="plugins/nl-tax-agent-skills/assets/icon.png" alt="" width="84" />

# Get your Dutch taxes done with Claude or ChatGPT

This free, open-source plugin teaches your AI assistant the Dutch tax rules, from official sources.<br />
It shows you **what to fill in**, **where each figure comes from** and **what is still missing**.<br />
You check the numbers and file your return yourself.

**[Install](#install)** · **[What you can ask](#what-you-can-ask)** · **[Your data](#your-data)** · **[Questions](#questions)**

</div>

## What you get

Asking an AI on its own about Dutch taxes can go wrong. It may mix up tax years or guess a number you never gave it.

With this plugin, your assistant uses the official rules of the Belastingdienst (Dutch tax authority):

- **The right tax year.** Rules and amounts for 2025, 2026 and 2027 stay separate.
- **Only the questions you need.** Type your figures or share a document like your *jaaropgaaf* (annual income statement). If a number is missing, it tells you which paper has it. Skip anything you don't know yet and come back later.
- **Numbers you can check.** Every answer shows the calculation and links to the official page.
- **A clear list for Mijn Belastingdienst.** For most returns you see what to enter in the tax portal. Ask it to save your work if you want to finish another day. If you change a figure later, it tells you that your old list needs an update.

## What it looks like

> **You:** I had €150,000 in savings on 1 January 2025 and got €900 interest that year. No partner, no debts. What do I pay in box 3?
>
> **Assistant:** About **€324** if you report your actual return. Without that, you pay about €455.
>
> | | Standard calculation | Your actual return |
> |---|---:|---:|
> | Return that counts | €1,264 | €900 |
> | Tax at 36% | €455 | **€324** |
>
> The standard calculation assumes your savings earned 1.37% and leaves the first €57,684 tax-free. Because you earned less, reporting your actual interest saves you about **€131**. The Belastingdienst compares both and uses the lower amount.
>
> You need your bank's 2025 year overview. Shall we go through the rest of your 2025 return?

*Shortened example based on the official 2025 rules.*

## What it covers

| What you need | Years | What you get |
|---|:---:|---|
| **Income tax return** (employees, homeowners, savers, investors and sole traders) | 2025 | All your figures and a list of what to enter |
| **Getting ready for your 2026 return** | 2026 | What you have, what is missing and an early estimate. The full return follows when the official forms are out |
| **Voorlopige aanslag** (monthly tax refund or payment): check, request, change or stop | 2026, 2027 | What is right or wrong, and what to enter if you change it |
| **VAT**: returns, corrections, EU sales lists (ICP) and One Stop Shop | 2025, 2026 | Your figures per box and a list of what to enter |
| **Moving or living abroad** (M and C returns) | 2025 | Your figures per question of the official form |
| **Questions and dates** | 2025 to 2027 | A direct answer with the official source |

**Partnerships (VOF, maatschap, man-vrouwfirma):** once your personal profit share is established, it can help prepare each partner's own separate income tax return. Confirm the partnership profit split and any investment-deduction split through your partnership accounts or a tax adviser. Partnership VAT returns are not covered.

**Not for:** company (BV) corporate tax, partnership profit-split accounting or VOF VAT returns, closing down a business, returns for someone who has died, and foreign tax returns. It tells you when you need a tax adviser.

## Install

Pick the app you already use. Setup takes about a minute, with no technical knowledge needed.

### Claude (app or website)

1. Open **[Plugins](https://claude.ai/customize/plugins)** in Claude.
2. Choose **Add**, then **Add marketplace**.
3. Paste `cyanxxy/nl-tax-agent-skills` and confirm.
4. Select **NL Tax Agent Skills** and choose **Add**.

It also works in the desktop app, on your phone and in Claude Code with the same account. To keep the rules up to date, turn on **Sync automatically** for the marketplace, or choose **Check for updates** now and then.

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

*Permissions:* Skills pre-approve `Read`, `Glob`, and `Grep` only for the turn in which a skill is invoked; later turns may ask permission before reading additional plugin reference files unless you approve reads for the session or add a read allow rule.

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

Write in English or Dutch. *Je kunt alles gewoon in het Nederlands vragen.*

| Your situation | Try asking |
|---|---|
| **I got a letter** | *Ik kreeg een brief dat ik voor 2027 geen voorlopige aanslag krijg. Moet ik iets doen?* |
| **New job or a raise** | *My 2027 voorlopige aanslag still uses my old salary. Is it still right?* |
| **2025 tax return** | *Help me with my 2025 tax return. I have my jaaropgaaf and mortgage statement.* |
| **Pre-filled return** | *Check my pre-filled 2025 return with me. Start with my home.* |
| **Getting ready for 2026** | *I changed jobs and sold some shares. What do I still need for my 2026 return?* |
| **Freelancer or sole trader** | *Help me prepare my VAT return for Q4 2026.* |
| **Moving to or from the Netherlands** | *I moved to Rotterdam in September 2025. Which return do I need?* |
| **Tax dates** | *Which tax dates matter to me until April? I file VAT every quarter.* |
| **A quick question** | *How much can I give my daughter tax-free in 2027?* |

## Your data

- **It never logs in and never files.** You never need to share your DigiD.
- **Cover your BSN and account numbers** before you share a document, or just type the amounts.
- **No server, no account and no tracking.** The plugin is only text files. We receive nothing.
- **Your AI app does read what you share**, under its own privacy terms.
- **Nothing is saved unless you agree.** If you say yes, it keeps one readable file that you control and can delete.

Read the full [privacy policy](PRIVACY.md).

## Questions

**Can I trust the figures?**
The rules come from official pages and were checked against them, mostly by AI and not by a tax professional. AI can make mistakes, so always check the figures and links before you file.

**Is this tax advice?**
No. It helps you prepare your return. You make the final decisions and stay responsible for what you file. For a complicated or high-stakes situation, see a tax adviser. Your prepared figures can save them time too.

**What does it cost?**
Nothing. The plugin is free and open source. You only need an account with Claude, ChatGPT or another supported app.

**Why doesn't it fill in Mijn Belastingdienst for me?**
On purpose. You log in, enter the figures and submit, so you always see what you are signing.

**It got something wrong. What now?**
Please [tell us](https://github.com/cyanxxy/nl-tax-agent-skills/issues/new/choose). A link to the official page helps. Leave out personal details.

## More

[What's new](CHANGELOG.md) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Apache 2.0 license](LICENSE)

Not affiliated with the Belastingdienst.
