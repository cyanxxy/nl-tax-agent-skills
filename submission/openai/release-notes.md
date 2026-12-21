# OpenAI Plugin Directory release 0.9.0

NL Tax Agent Skills is a skills-only plugin with five public skills
(`nl-tax-knowledge`, `nl-tax-annual-return`, `nl-tax-provisional-assessment`,
`nl-tax-international-return`, and `nl-tax-vat`) backed by an internal
`nl-tax-shared-resources` bundle. It prepares source-traceable Dutch tax
workpacks for manual Mijn Belastingdienst and Mijn Belastingdienst Zakelijk
entry, covering annual 2025 preparation, annual 2026 evidence checks and early
estimates, provisional 2026 and 2027 requests, changes, reviews and eligible
refund stops, and sourced rule questions.

Version 0.9.0 replaces the scripted phase files, templates and mapping rules of
the preparation skills with short, agent-led skills, and replaces the separate
field map, appendices and checklist with one workpack table that shows each
value, what to do with it and where it comes from. Workpacks saved by earlier
2.x-format versions can still be resumed. It also aligns the notes on vof,
maatschap and man-vrouwfirma partners, keeps every correction made after a
workpack is finished, and routes eligible non-EU OSS/IOSS suppliers to the VAT
skill.

It also prepares VAT returns (`btw-aangifte`), corrections (`suppletie`),
`opgaaf ICP`, `OSS`/`IOSS` returns, and the 2025 M- and C-biljet. The rules
come from official Belastingdienst pages checked mostly by AI, not by a tax
professional, and each workflow and saved workpack says so once. Skills
pre-approve only read tools; whether the host asks before a consented save
depends on its own permission settings. Preparation remains conversation-first:
nothing is written by default, reading a saved workpack is kept separate from
consent to keep updating it, and each owning skill keeps its own workpack,
with manual steps added on request.

Annual 2026 workpacks collect evidence and can show a labelled early estimate;
2026 M/C workpacks collect evidence only. Provisional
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

## Draft-only previews in this package

Two workflows stay draft until the Belastingdienst publishes their 2026 forms
for the resident annual income-tax
return 2026, and the 2026 M-biljet and C-biljet. They never claim to be
complete or ready to file and produce no manual-entry checklist with amounts.

Each workflow keeps its own workpack file per period, scheme, or form, saved
only with the user's consent. VAT, ICP, and OSS filings are made by the
taxpayer or an authorized human, never by the plugin.
