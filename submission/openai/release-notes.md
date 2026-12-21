# OpenAI Plugin Directory release 0.8.8

NL Tax Agent Skills is a skills-only plugin with five public skills
(`nl-tax-knowledge`, `nl-tax-annual-return`, `nl-tax-provisional-assessment`,
`nl-tax-international-return`, and `nl-tax-vat`) backed by an internal
`nl-tax-shared-resources` bundle. It prepares source-traceable Dutch tax
workpacks for manual Mijn Belastingdienst and Mijn Belastingdienst Zakelijk
entry, covering annual 2025 preparation, annual 2026 evidence checks and early
estimates, provisional 2026 and 2027 requests, changes, reviews and eligible
refund stops, and sourced rule questions.

Version 0.8.8 replaces the legacy internal `helpers/` YAML-packet files with
six dual-use calculation guides under `knowledge/calculations/` shared by both
read-only rule questions and preparation workflows, adds a dedicated objection
and late-reduction guide (`bezwaar` and `ambtshalve vermindering`), fixes
several tax-calculation edge cases against live official sources, standardizes
all 95 knowledge notes on uniform `last_checked` / `review_status` /
`review_basis` headers with 1:1 `source_id` → URL uniqueness and tables of
contents on long notes, slims `knowledge-index.md` to 139 lines, and splits the
2025 M- and C-biljet field tables losslessly into topic-sized files.

It also prepares VAT returns (`btw-aangifte`), corrections (`suppletie`),
`opgaaf ICP`, `OSS`/`IOSS` returns, and the 2025 M- and C-biljet. The rules
come from official Belastingdienst pages checked mostly by AI, not by a tax
professional, and each workflow and saved workpack says so once. Skills
pre-approve only read tools; whether the host asks before a consented save
depends on its own permission settings. Preparation remains conversation-first:
nothing is written by default, reading a saved workpack is kept separate from
consent to keep updating it, and each owning skill writes its own workpack
sections, field summary and requested manual-entry checklist in place.

Annual 2026 and 2026 M/C workpacks collect evidence only. Provisional
review and refund stopping produce their own outputs without a field map.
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
