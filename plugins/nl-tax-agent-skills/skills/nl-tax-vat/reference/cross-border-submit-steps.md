# ICP and OSS/IOSS manual-entry steps

**Contents**

Blockers · Opgaaf ICP steps · OSS / IOSS steps

Use this for ICP and OSS/IOSS only. Take the exact year, period, scheme and
file path from `../../nl-tax-shared-resources/reference/workflow-scopes.yaml`,
and check the workpack against `icp-output-contract.md` or
`oss-output-contract.md`. Domestic VAT steps are in `vat-submit-steps.md`.
Never invent a portal label.

## Blockers before any output steps

Check the workpack's generation confirmation, identity, source list, the
`review_status` in the header of every note it uses, map readiness, open facts
and stale markers.

While the map is `draft`, stale or unconfirmed, a note it uses has
`review_status: needs_review`, or a treatment, reconciliation or
identity-verification gap is open, show only **Blockers**: name each missing
note or fact, without entry amounts or filing steps, and write no checklist.
Then return to preparation. Taxpayer acceptance, browser research and
arithmetic checks in the conversation cannot change a note's review status.

A material official-page discrepancy per
`../../nl-tax-shared-resources/boundaries.md` (more than about €50, or changing
a route or deadline) does not trigger this gate. On a `review_ready` map, list
it under **Warnings** with the instruction to compare the portal's figure with
both pages, keep its row marked for manual review, and still produce the rest
of the checklist.

The taxpayer supplies ICP customer IDs and OSS/IOSS registration and payment
identifiers separately. Never request or store them. An ICP checklist needs a
dated fact that the taxpayer verified each customer ID; an alias-only dataset
is not a complete filing dataset.

## Checklist once the map is `review_ready`

Build the checklist on request, from a confirmed current workpack and a map
that matches its year, period and scheme. Use only the map's `manual_entry`
rows; `internal_routing` records and calculated totals are check amounts,
never entries.

Open with one line: the rules were read from the official sources and checked
by the agent, not reviewed by a tax professional.

**Opgaaf ICP** (Mijn Belastingdienst Zakelijk, same year and period as the map):

1. **You (the taxpayer):** open the opgaaf ICP for the confirmed period and
   answer rubric 1 (fiscale eenheid) from your own situation.
2. **You (the taxpayer):** for each customer alias in the table, enter the
   real VAT ID from your administration (checked in VIES), the country code and
   the period total in the right rubric: ordinary goods and services in ICP
   rubric 3a (a separate line for each kind) and only simplified ABC
   triangulation supplies, with you as intermediary B, in ICP rubric 3b. One
   line per customer per kind and rubric; at most 100 lines per rubric.
3. **You (the taxpayer):** enter corrections for earlier periods line by line
   with their original period and a signed amount (wrong VAT ID: minus under the
   wrong ID, plus under the right one).
4. **You (the taxpayer):** compare the ICP rubric 3 total (3a plus 3b) with
   btw-aangifte rubric 3b using the workpack's coverage bridge and named
   differences (new means of transport, recorded cents rounding, differing
   filing frequencies), then review, sign and send personally.

| Step | Portal label | Value to enter | Source | field_id |
|---|---|---|---|---|

**OSS / IOSS return** (the confirmed scheme, year and period):

1. **You (the taxpayer):** open the return for the confirmed scheme and period
   (Union and non-Union quarterly, IOSS monthly), and keep your registration
   identifier at hand; the plugin never records it.
2. **You (the taxpayer):** per consumption country, enter the taxable amount
   and VAT for each rate type (standard or reduced) and origin block (Union
   scheme only) exactly as the table shows, in euros converted at the ECB rate
   the workpack names.
3. **You (the taxpayer):** enter corrections per consumption country and
   original period (VAT only).
4. **You (the taxpayer):** compare the portal's per-country balances and the
   amount payable with the workpack's check amounts; a negative country balance
   is refunded by that country and never offsets another. Input VAT is never
   reclaimed through OSS. Review, sign, send and pay personally using the
   payment details the portal shows.

| Step | Portal label | Value to enter | Source | field_id |
|---|---|---|---|---|

One filing's totals never substitute for another's figures. Where the public
sources do not show the portal's own screen labels, say so and name the rubric
or country row instead of a screen label.

With save consent in this conversation, write the checklist only to that
workpack's `## Manual-entry checklist` section, never to a separate file.
