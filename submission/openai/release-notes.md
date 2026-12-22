# OpenAI Plugin Directory release 0.9.3

NL Tax Agent Skills is a skills-only plugin with five public skills
(`nl-tax-knowledge`, `nl-tax-annual-return`, `nl-tax-provisional-assessment`,
`nl-tax-international-return`, and `nl-tax-vat`) backed by an internal
`nl-tax-shared-resources` bundle. It prepares source-traceable Dutch tax
workpacks for manual Mijn Belastingdienst and Mijn Belastingdienst Zakelijk
entry, covering the annual returns 2025 and 2026, provisional 2026 and 2027 requests, changes, reviews and eligible
refund stops, and sourced rule questions.

Version 0.9.3 prepares the resident annual return 2026, the 2026 M- and
C-biljet and 2027 VAT periods in full, with entry lists. It adds the one-stop-shop rules
that change on 1 January 2027, and sourced 2026 and 2027 notes on business
investments and company cars. It also completes the overview of 2027 changes
and names all conditions for the research and development deduction. VAT
rules for 2025 and 2026 periods are unchanged.

It also prepares VAT returns (`btw-aangifte`), corrections (`suppletie`),
`opgaaf ICP`, `OSS`/`IOSS` returns, and the 2025 and 2026 M- and C-biljet. The rules
come from official Belastingdienst pages checked mostly by AI, not by a tax
professional, and each workflow and saved workpack says so once. Skills
pre-approve only read tools; whether the host asks before a consented save
depends on its own permission settings. Preparation remains conversation-first:
nothing is written by default, reading a saved workpack is kept separate from
consent to keep updating it, and each owning skill keeps its own workpack,
with manual steps added on request.

Provisional
review and refund stopping produce their own outputs without an entry table.
Submitted documents should be redacted. Typed amounts are also accepted.
A changed fact invalidates earlier outputs until they are regenerated.
The source checks in the notes are separate from directory approval.

The package still ships Markdown and YAML only: no scripts, hooks, MCP servers,
or package installs, and no shell or Python is needed. The plugin has no
connected apps, external authentication, portal automation, filing, signing,
or submission capability. That boundary applies even when Chrome, computer
use, connectors, credentials, or user permission are available: the taxpayer
or an authorized human performs every authenticated portal action.

## Forms that are not final yet

The online annual return 2026, the final 2026 M and C forms and the 2027 VAT
explanations are not out yet, and the 2026 Box 3 percentages for savings and
debts are provisional. The plugin prepares these on the latest official version
and says once what can still change.

Each workflow keeps its own workpack file per period, scheme, or form, saved
only with the user's consent. VAT, ICP, and OSS filings are made by the
taxpayer or an authorized human, never by the plugin.
