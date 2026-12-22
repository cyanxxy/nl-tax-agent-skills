# Workpack contract (v3.0)

Every preparation workflow (`nl-tax-annual-return`,
`nl-tax-provisional-assessment`, `nl-tax-international-return`, `nl-tax-vat`)
uses this single-table Markdown layout together with `../boundaries.md` and
`../runtime-workpack-files.md`. There is no separate Appendix B YAML map, no
separate checklist file, and no empty boilerplate sections: include only the
sections that apply to the taxpayer's case.

## Contents

- Lifecycle states and status labels
- Single-table Markdown layout
- Provenance codes
- Blockers, warnings and review basis
- Confirmation, manual steps and resume block

## Lifecycle states and status labels

| State | `generation_confirmed` | `readiness` | Primary table heading | Status line and entry guidance |
|---|---|---|---|---|
| **Unfinished checkpoint** (saved mid-collection) | `false` | `draft` | `## Evidence and checks` | `Draft — in progress — not for filing`. Keeps all sourced facts and calculations for resume; no `## Manual steps` and no actionable entry rows. |
| **Confirmed draft** | `true` | `draft` | **Annual 2025 & provisional request/change:** `## What to enter and check`<br>**Draft VAT / correction / ICP / OSS / international 2025 & annual/international 2026:** `## Evidence and checks` | `Draft — <N> open item(s) — not for filing`. Annual 2025 and provisional request/change may show known manual steps alongside prominent **Blockers**. Draft VAT/ICP/OSS/international keep full evidence, groupings and calculations for resume, but withhold actionable entry amounts and list **only** blockers in place of manual steps when asked for them; totals labelled as draft may still be shown. Annual 2026, international 2026 and VAT 2027 never produce manual steps. |
| **Confirmed ready** | `true` | `review_ready` | **Entry workflows:** `## What to enter and check`<br>**Non-entry outcomes** (provisional `review` / `stopzetten`, VAT correction `letter` route): `## Review summary` or `## Outcome` | **Entry workflows:** `Ready for your check and manual entry` (manual steps allowed on request, including in the same turn if explicitly requested together).<br>**Non-entry outcomes:** `Ready for your review` (never claim portal entry when there is no entry table). |
| **Stale after material change** | `false` (`stale:` set) | `draft` | Existing table frozen with top `STALE` line | `STALE — predates the change to <fact> (<YYYY-MM-DD>); regenerate before use.` Entry guidance suspended until fresh confirmation and regeneration (see `../runtime-workpack-files.md`). |

## Single-table Markdown layout

Illustrative **confirmed draft** example (in chat, omit `## Resume` and any
empty sections; place the primary table near the top so entry items appear
immediately):

````markdown
# Dutch tax workpack — Annual return 2025

**Status:** Draft — 1 open item — not for filing
**Blockers:** Q1 — qualifying 2025 mortgage interest still missing.
**Warnings:** Verify the employer statement against the prefilled return.

The rules come from official Belastingdienst pages checked mostly by AI, not by
a tax professional; you check the figures and file.

## What to enter and check

| Portal section / label | Value | Action | Source or calculation | Field / ref |
|---|---:|---|---|---|
| Employment · Employer A · Fiscaal loon | €48,250 | Check VIA | F1 (jaaropgaaf 2025) | `box1.loon` |
| Employment · Employer A · Loonheffing | €12,400 | Check VIA | F1 | `box1.loonheffing` |
| Own home · WOZ-waarde (1 Jan 2024) | €320,000 | Check | U ("WOZ 320,000", 2026-12-21) | `eigenwoning.woz_waarde` |
| Own home · Mortgage interest | ? | Resolve Q1 | Mortgage annual statement | `eigenwoning.hypotheekrente` |
| Box 1 · Taxable income before own home | €48,250 | Check calculation | C (employment total) | — |

## Decisions and open questions

- **Box 3 actual return:** Declined by taxpayer in chat (`U`, 2026-12-21) — fictitious method only.
- **Q1 (blocking):** What qualifying mortgage interest and financing costs were paid in 2025?
- **A1 (accepted assumption):** [Include only when explicitly accepted by the taxpayer, with `U` quote, date, and impact.]

## Calculations and review

Step-by-step derivations (Box 1 / own home, winst chain, Box 2, Box 3, partner
split comparisons, VAT reconciliation, provisional delta) referencing table items
above without repeating the full dataset.

## Manual steps

Included when requested and permitted by the workflow state. Every portal
action carries an explicit human subject (`You (the taxpayer): ...`) and
references the table above, followed by authorization, final check and
post-filing receipt reminders.

## Sources

- **F1:** Employer A — jaaropgaaf 2025 (`jaaropgaaf`, 2025, taxpayer, wage & withholding; `extracted`)
- **U:** Taxpayer statements in chat (2026-12-21)
- **Official rules used:** `source_id` — Official title & URL (only notes actually consulted for this workflow)

## Resume

```yaml
workpack_format: nl-tax-workpack
workpack_version: "3.0"
plugin_version: "0.9.3"
workflow: annual_2025
tax_year: 2025
updated_at: "2026-12-22"
readiness: draft
generation_confirmed: true
open: [Q1]
```
````

### Table conventions

- **Adapt columns to the workflow:** Provisional `change` and `vat_correction`
  add `Baseline` / `Current` / `Delta` (or `Original` / `Corrected` / `Delta`);
  `icp` and `oss` keep their grouping columns (customer alias, country code,
  rate, kind, origin, original period); `international` keeps `Vraag`, period
  (`.bp`/`.bup` or `.nl`/`.wereld`), and country; provisional `review` uses
  `Category | Baseline | Current | Status | Action`.
- **Plain-language actions:** Use readable cues (`Enter`, `Check VIA`, `Check
  calculation`, `Evidence only`, `Resolve Q#`, `Not applicable`).
- **Repeatable & double-entry items:** Use safe contextual aliases (`Employer
  A`, `Account A`, `Customer A`) alongside stable `Field / ref` lookup IDs.
  Show a double-entry fact once with both screen destinations named.
- **Omissions:** Omit portal-prefilled identity rows (BSN, full name, address,
  raw date of birth) completely — never list them as missing. Annual and
  provisional IB never carry a Zvw entry row (`M108` and `C72` on the 2025 M/C
  paper forms are explicit exceptions).

## Provenance codes

Every numeric or screening fact carries a traceable source:

- **`F1`, `F2`, …** (or legacy `F:ev_001`): document row in `## Sources` with
  status `extracted` or `needs review`.
- **`U ("<short quote>", YYYY-MM-DD)`**: taxpayer statement in chat — valid
  sourced input that supports `review_ready` when no documentary prerequisite
  applies (see `evidence.md`).
- **`C (<formula>)`**: calculated from sourced inputs and a reviewed rule (not
  an assumption).
- **`A1`, `A2`, …**: assumption explicitly accepted by the taxpayer, recorded
  under `## Decisions and open questions` with `U` quote, date and impact.
- **`B:F1` or `B ("<quote>", YYYY-MM-DD)`**: traceable baseline figure from an
  existing *voorlopige aanslag* or originally filed VAT return.
- **`?`**: required but missing, linked to a stable `Q#`. Never infer zero or
  not applicable from silence. Keep active `F#`, `Q#` and `A#` IDs stable when
  updating a workpack.

## Blockers, warnings and review basis

- **`readiness: review_ready`** only when all applicable facts and treatments
  are settled, every consulted note has `review_status: reviewed`, no blocking
  `Q#` remains, and no workflow ceiling or manual-review blocker forces `draft`.
- **Blockers:** missing required facts (`?` / blocking `Q#`), unresolved tax
  treatment, classification or allocation, missing or `needs_review` notes,
  unpublished forms or explanations (`Annual 2026 form and definitive figures
  pending`, `International 2026 form not published`, `VAT 2027 explanation not
  published`), stale outputs, or a passed `stopzetten` cutoff.
- **Warnings:** confirmed items to double-check in the portal (confirmed
  business profit forecast, confirmed partner split, accepted assumption `A#`),
  nonmaterial payment-booking checks, material official-page discrepancies
  (>~€50 or route/deadline per `../boundaries.md` §1), and >12-month-old
  `last_checked` notes.
- **Review-basis notice:** Include the one-line notice from `../boundaries.md`
  §4 once per conversation and once near the top of a saved workpack. Do not
  repeat it inside `## Manual steps`.

## Confirmation, manual steps and resume block

- **Final confirmation:** Before producing a final workpack (`generation_confirmed:
  true`), summarize what is ready and what remains open, and get clear
  contextual confirmation (a direct request after review or an unambiguous yes
  to that scoped question — never an opening preparation request). Confirming a
  draft is valid when gaps remain clearly flagged.
- **Manual steps:** Deliver `## Manual steps` when the taxpayer asks what to
  enter (including in the same turn when explicitly requested together with the
  final workpack and permitted by readiness). Every portal step uses an
  explicit human subject (`You (the taxpayer): ...`).
- **Resume block:** Included as one fenced `yaml` block at the bottom of saved
  or downloaded workpacks; omitted in chat replies. Use the exact workflow
  identity from `workflow-scopes.yaml`. Add optional keys (`period`, `scheme`,
  `return_form`, `queued_workflow`, `stale`) only when applicable. Never store
  `save_consent` in the file — write permission lives only in the current
  conversation.
