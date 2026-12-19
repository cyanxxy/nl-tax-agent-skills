# OpenAI Plugin Directory release 0.8.5

NL Tax Agent Skills is a skills-only plugin for preparing source-traceable Dutch
individual income-tax workpacks for manual Mijn Belastingdienst entry. It
supports annual 2025 preparation, provisional 2026 and 2027 requests,
changes, reviews and eligible refund stops, and sourced rule questions.

It also prepares VAT returns and corrections, the opgaaf ICP, OSS and IOSS
returns and the 2025 M- and C-biljet. Their rules and the provisional 2027
rules were read from the official sources and checked by the agent, not
reviewed by a tax professional, and each workflow tells the taxpayer so once.
Skills pre-approve only read tools; whether the host asks before a consented
save depends on its own permission settings. Skills guide the agent's use of
the user's evidence and the bundled references. Preparation remains
conversation-first: nothing is written by default, and saving requires
consent. Each saved workpack holds the evidence, questions, resume record and
applicable field map for its workflow and period, scheme or form.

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
