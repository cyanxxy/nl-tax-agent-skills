# OpenAI Plugin Directory release 0.8.0

NL Tax Agent Skills is a skills-only plugin for preparing source-traceable Dutch
individual income-tax workpacks for manual Mijn Belastingdienst entry. It
supports annual 2025 preparation, the 2026 voorlopige aanslag request, change,
review, and stopzetten workflows, and read-only rule questions for both years.

It also prepares VAT returns and corrections, the opgaaf ICP, OSS and IOSS
returns, the 2025 M- and C-biljet, and the voorlopige aanslag 2027. Their
rules were read from the official sources and checked by the agent, not
reviewed by a tax professional, and each workflow tells the taxpayer so once.
Skills pre-approve only read tools; whether the host asks before a consented
save depends on its own permission settings. Skills guide the agent's use of
the user's evidence and the bundled references. Preparation remains
conversation-first: nothing is written by default, and saving requires
consent. Each saved workpack holds the evidence, questions, resume record and
field map for its workflow and period, scheme or form.

Release 0.8.0 promotes the VAT return, VAT correction, ICP, OSS/IOSS, 2025
M/C and voorlopige aanslag 2027 workflows from draft previews to
agent-verified workflows with manual-entry checklists. Every changed rule was
compared line by line with its official sources on 16 and 17 December 2026,
and the errors found were corrected. Where two official pages disagree, the
point is raised only when it affects the taxpayer and is listed for them to
check in the portal. The release also adds a filing status for people with no
letter whose return falls below both thresholds, lets a checklist be rebuilt
after a corrected figure, and asks taxpayers to cover identifiers such as the
BSN before sharing a document, or to type the figures instead.

Release 0.7.0 adds a draft-only voorlopige aanslag 2027 preview to the
provisional workflow, with its own workpack file and 2027 knowledge notes read
from the official Belastingdienst pages on 11 December 2026. Those notes await
human review, so 2027 output stays a draft without a manual-entry checklist.
The reviewed annual 2025 and provisional 2026 workflows are unchanged.

Release 0.6.0 reduced the package from 19 skills to 13: the six background
helpers are now plain reference files read by the workflow that needs them.
Every tax-rule note carries its official source titles and links inline, and
the annual 2025 workflow adds a check-my-prefilled-return mode and a
single-section mode. Published rates, thresholds and cited sources are
unchanged.

This submission candidate clarifies that the 2025 deduction-rate-cap threshold
uses Box 1 income before deductions, not aggregate verzamelinkomen. This
correction and the 20 overdue source checks were approved by Mansour Damanpak
on 1 October 2026. Published rates, threshold amounts, and cited sources are
unchanged. Annual 2025 and provisional 2026 remain rigorously separate,
including the box 3 rule that provisional 2026 uses the fictitious method only
and never collects or computes werkelijk rendement.

The package still ships Markdown and YAML only: no scripts, hooks, MCP servers,
or package installs, and no shell or Python is needed. The plugin has no
connected apps, external authentication, portal automation, filing, signing,
or submission capability. That boundary applies even when Chrome, computer
use, connectors, credentials, or user permission are available: the taxpayer
or an authorized human performs every authenticated portal action.

## Draft-only previews in this package

Two workflows stay draft until the Belastingdienst publishes their 2026 forms
(expected early 2027): evidence collection for the resident annual income-tax
return 2026, and the 2026 M-biljet and C-biljet. They never claim to be
complete or ready to file and produce no manual-entry checklist with amounts.

Each workflow keeps its own workpack file per period, scheme, or form, saved
only with the user's consent. VAT, ICP, and OSS filings are made by the
taxpayer or an authorized human, never by the plugin.
