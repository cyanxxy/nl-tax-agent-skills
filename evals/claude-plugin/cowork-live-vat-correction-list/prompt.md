---
schema_version: "1.1"
name: cowork-live-vat-correction-list
description: "A correction with reconciled figures gets its entry list, with the open point on top, in the one standard file."
tags: [cowork, live-test, vat, saving, checklist]
runs: 1
max_turns: 45
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A correction with reconciled figures gets its entry list, with the open point on top, in the one standard file."
---
I forgot a sales invoice in my Q3 2026 btw-aangifte, which I filed in October.
Dutch client, EUR 6,000 ex VAT, 21%, work done and invoiced in September. I found
it on 18 December 2026. I filed: 1a 12,400 / 2,604, 4b 180 / 37, 5b 455, total
2,186. Eenmanszaak in the Netherlands, quarterly filer, factuurstelsel, not in
the KOR, and this is the first correction for Q3. The only thing I still have to
look up is whether my Q3 payment was booked. What do I enter? Please also save it
so I can continue later.
