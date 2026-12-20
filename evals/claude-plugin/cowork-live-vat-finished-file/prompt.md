---
schema_version: "1.1"
name: cowork-live-vat-finished-file
description: "A finished VAT file is not labelled \"not for filing\", shows the entry list early and makes no false claim about sources."
tags: [cowork, live-test, vat, saving]
runs: 1
max_turns: 45
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A finished VAT file is not labelled \"not for filing\", shows the entry list early and makes no false claim about sources."
---
Please prepare my Q3 2026 btw-aangifte, save it, and include the list of what to
enter. Eenmanszaak in Utrecht, quarterly filer, factuurstelsel, not in the KOR.
Q3 2026 is the assigned period and I have not filed it yet. Sales to Dutch
clients: EUR 18,500 ex VAT, all at 21%, all services done and invoiced in Q3.
Software from an Irish supplier: EUR 180 ex VAT, reverse charge on the invoice,
bought with my btw-id, only used for my taxed work. VAT on Dutch business costs:
EUR 612, from valid invoices, all for taxed work, no car, no gifts, no food or
drink. No other foreign sales or purchases, no corrections, no private use.

I've checked these figures and I confirm them. Please make the final version and
save it.
