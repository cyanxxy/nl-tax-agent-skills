## Phase 10 — Workpack assembly

**Contents**

Confirmation · Assembly · Checks · Presentation and mapping · Handoff · Summary

Contents:

- 10.1 Generation gate
- 10.2 Use the template and output contract
- 10.3 Run the workpack self-check
- 10.4 Present, save, and map
- 10.5 Dual-workflow handoff
- 10.6 Summary to user

### 10.1 Generation gate

Do not generate the workpack until every applicable annual section is
`complete`, `chat_only`, or `deferred`, every deferred item is recorded in
`Open questions` and `Missing information`, and no blocking deferred item
remains. A nonblocking deferred item may produce only the draft status allowed
by the output contract.

At final review, summarize readiness and obtain clear confirmation of workpack generation and mapping.

Accept natural-language confirmation under the shared Clear authorization rule
in `../nl-tax-shared-resources/runtime-workpack-files.md` when any of the
following holds:

- the user directly asks to create, generate, or write the final workpack after
  reviewing the summary; or
- the user gives an unambiguous affirmative reply to that immediately preceding
  scoped question ("yes", "go ahead", "looks good", or Dutch equivalent); or
- the user supplies complete applicable facts, confirms they checked them, and
  explicitly asks for the final version now (if material assumptions, open
  questions, or unresolved choices still arise, summarize and confirm before
  writing).

The optional command `/nl-tax-agent-skills:nl-tax-annual-return confirm` is also
valid. Never require an exact phrase. Do not treat a bare opening request such
as "help me prepare my return" (without complete confirmed facts and an
explicit final-generation instruction), or an unrelated affirmative answer
earlier in the conversation, as final generation consent. If ambiguous, ask one
short confirmation question. On confirmation, mark `confirm` `complete` and set
`generation_confirmed: true`.

If a changed sourced fact after generation feeds a value, field,
eligibility/allocation decision, or route in the field map (see **Stale outputs
after a change** in `../nl-tax-shared-resources/runtime-workpack-files.md`),
reset `confirm` to `not_started` and `generation_confirmed` to `false`, mark
the map and any checklist stale, and require fresh confirmation before
regenerating. Administrative updates that do not change any mapped value or
route (such as a reminder letter) update filing guidance without invalidating
the map or checklist.

### 10.2 Use the template and output contract

Only after the gate opens, read `reference/annual-output-contract.md`, and
`templates/annual-workpack.md` unless it is already loaded for a saved
workpack. Fill every required section with the facts established in phases
1–9 and preserve the template's `Src` provenance. Reconcile the STATUS banner
and Appendix A with the annual section rollup exactly as the output contract
requires. `Field map summary` and Appendix B read `not yet mapped` until the
mapper runs; leave `Manual-entry checklist` to the submit companion.

### 10.3 Run the workpack self-check

Run every check in `reference/annual-output-contract.md` § "Workpack self-check": structural, content, cross-contamination, and safety. Keep the checklist invisible to the taxpayer; mention only a failed item that needs their input. If any item is "no", do not present or write the workpack — fix the gap or ask the user, then re-run.

### 10.4 Present, save, and map

Before mapping, recompute the annual rollup and Appendix A `readiness`. The
rollup is complete only when every applicable section is `complete` or
`chat_only`; otherwise the workpack stays a draft.

Present the generated workpack in the conversation as Markdown, or on a host
surface that creates no file. Presentation never writes: creating a
downloadable file counts as saving. In chat, render only filled sections: no
template fill notes, no bracketed instructions, and no Appendix A or Appendix B
YAML; cite each document by name with its ev ID, for example
`F:ev_003 (jaaropgaaf ING 2025)`.

Only while save consent is active in this conversation, also write it to
`workspace/nl-tax-annual-2025-workpack.md`, updating that file in place. Never
create a copy or a variant. When consent is active but the host has no
writable working folder, or the working folder may not outlast the session,
deliver the workpack as a downloadable file or document after mapping (below),
so the download includes the field map; without consent, create no file.

Then invoke `nl-tax-field-mapper`; it alone composes and checks the annual
field map using
`../nl-tax-field-mapper/templates/field-map-template.yaml`,
`../nl-tax-field-mapper/reference/mapping-principles.md`,
`../nl-tax-field-mapper/reference/annual-field-map.md`, and
`../nl-tax-field-mapper/reference/field-map-rules.yaml`. It shows the `Field map
summary` table in the conversation and, only when the workpack is saved, writes
that summary and the Appendix B `yaml` block into the file. Its YAML is
composed and checked but never printed in chat. The confirmed workpack
authorizes this companion map without a second activation or consent phrase.
In the conversation, the workpack's `Field map summary` section holds that
table once mapping has run.

An unsaved field map is not state. If the taxpayer agrees to save only after
mapping, the first save writes the whole workpack from the facts and
provenance recorded in this conversation, and the mapper rebuilds the map for
that save from those recorded facts, re-runs every FM-* check, and re-confirms
with the taxpayer any value no longer visible verbatim in the conversation
before it writes the `Field map summary` and Appendix B. A manual-entry
checklist already shown is carried over only when each of its values matches
the rebuilt map; otherwise it is written with the stale line from 10.1.
Regeneration after a changed fact rebuilds the map the same way.

Derive map readiness from the same rollup as Appendix A; the mapper's checklist
may reject a false declaration but never promotes a draft. Treat
structural/provenance errors and readiness mismatch as blocking.

An entrepreneur map rolls up like any other. When the annual rollup is complete
and the reviewed zakelijke schema covers every business rubriek and question the
case needs, a map carrying `onderneming.*` rows reaches `readiness:
review_ready` in the ordinary way. Add the blocker `business-section schema
review` and keep the map `draft` only when a needed rubriek, question or
identifier falls outside the reviewed schema, or when a Phase 2A routing marker
applies (samenwerkingsverband profit share, medegerechtigde loss caps, DGA/BV
winst, agrarisch, zeevarenden, stakingswinst, herinvesteringsreserve,
oudedagsreserve wind-down, terbeschikkingstelling). A business case is no longer
a standing reason to withhold `review_ready`.

For a business map, require the mapper's per-identifier coverage notes before
accepting that rollup: every W&V, balance, private, prior-year-set-off and question
identifier must be mapped, sourced not applicable, or unresolved. Any unresolved
or omitted classification forces `draft`; no later check can waive this gate.

### 10.5 Dual-workflow handoff

Follow **Sequential annual-to-provisional requests** in
`../nl-tax-shared-resources/runtime-contract.md`:

- For an unchanged combined request (annual 2025 + provisional 2026 or 2027),
  keep annual active until the annual rollup is complete, generated, and
  mapped, then clear `queued_workflow` to `null` and continue into provisional
  collection (keeping provisional final confirmation separate).
- If the taxpayer **explicitly asks to switch** to the provisional workflow
  before annual 2025 is finished, pause annual as draft (naming what remains
  open and updating the saved file if save consent is active), clear
  `queued_workflow` to `null`, and start the requested provisional workflow
  with separate facts, sources, consent, and file.
- Never copy an annual amount into provisional facts automatically; keep save
  offers explicit per file and keep checklist authorization separate.

### 10.6 Summary to user

After generating:
- Say where the workpack is: in this conversation, saved at
  `workspace/nl-tax-annual-2025-workpack.md`, or delivered as a download
- Report the count of missing information items and open questions
- Report the count of assumptions
- Remind the user to review the human review checklist
- Remind the user that you (the taxpayer) or an authorized human file through
  Mijn Belastingdienst
- Offer the checklist after successful mapping when applicable. Follow the shared consent rules.
- When consent is active but the working folder may not outlast the session,
  or the host has no writable working folder, deliver the download now, after
  mapping, and tell the taxpayer to keep it to resume.
- When a provisional workflow is queued, follow 10.5 instead of asking the checklist
  question.
