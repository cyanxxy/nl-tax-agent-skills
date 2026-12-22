# Provisional tax years: 2026 and 2027

The voorlopige-aanslag workflow covers two tax years. Each is a separate
workflow identity with its own knowledge notes and its own workpack file. This
file is the single place that says what differs between them. It records scope
and facts; it never chooses a question or a tax treatment.

Use the year established by the request, assessment or matching resume block.
Clarify genuine ambiguity. Handle multiple years separately, never by assuming
the current year. In provisional references, `{year}` is that tax year,
`{woz_year}` is the WOZ reference year below and `{subflow}` is the active
intent. Fill them with concrete values in output, including an integer year
and a complete workflow identity in `## Resume`.

## Year table

| | 2026 | 2027 |
|---|---|---|
| Workflow identity | `provisional_2026_<subflow>` | `provisional_2027_<subflow>` |
| `tax_year` | `2026` | `2027` |
| The only file the workflow may write | `workspace/nl-tax-provisional-2026-workpack.md` | `workspace/nl-tax-provisional-2027-workpack.md` |
| Knowledge directory | `../knowledge/years/2026/provisional/` | `../knowledge/years/2027/provisional/` |
| Maturity label (internal) | `reviewed` | `agent_verified`: checked on 11 December 2026, rechecked on 17 December 2026 |
| Maximum readiness | `review_ready` | `review_ready` |
| Manual steps | request, change, and a refund stop before the cutoff; none for a review | same |
| Online form | `Verzoek of wijziging voorlopige aanslag 2026` | `Verzoek of wijziging voorlopige aanslag 2027`, available from 1 December 2026 |
| Form for people living abroad (request or change; referral only) | [2026 form](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/programmas_en_formulieren/formulier-aanvraag-of-wijziging-voorlopige-aanslag-2026-voor-buitenlandse-belastingplichtigen) | [2027 form](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/themaoverstijgend/programmas_en_formulieren/formulier-aanvraag-of-wijziging-voorlopige-aanslag-2027-voor-buitenlandse-belastingplichtigen) |
| Box 3 peildatum | 1 January 2026 | 1 January 2027 |
| Own-home WOZ peildatum | 1 January 2025 | 1 January 2026 |
| Return the portal offers to pre-fill from | 2024 for changes per the 2026 change note | the return over 2025 |
| Stopzetten possible until | 1 October 2026 | 1 October 2027 |
| Deductions / IACK stop | Both from 1 January 2026 | Both from 1 January 2027 |
| In-workpack Box 3 line | "Werkelijk rendement is not part of provisional 2026." | "Werkelijk rendement is not part of provisional 2027." |
| Box 3 redirect when asked | "Werkelijk rendement may become relevant when filing the annual 2026 return in 2027." | "Werkelijk rendement may become relevant when filing the annual 2027 return in 2028." |
| Prior-year annual documents that may be cited as sources | 2025 | 2025 and 2026 |

## Knowledge notes per year

| Topic | 2026 note | 2027 note |
|---|---|---|
| Request procedure | `../knowledge/years/2026/provisional/request-flow.md` | `../knowledge/years/2027/provisional/request-flow.md` |
| Change procedure | `../knowledge/years/2026/provisional/change-flow.md` | `../knowledge/years/2027/provisional/change-flow.md` |
| Review procedure | `../knowledge/years/2026/provisional/review-flow.md` | `../knowledge/years/2027/provisional/review-flow.md` |
| Stopzetten procedure | `../knowledge/years/2026/provisional/stopzetten-flow.md` | `../knowledge/years/2027/provisional/stopzetten-flow.md` |
| Rates and credits | `../knowledge/years/2026/provisional/rates-and-credits.md` | `../knowledge/years/2027/provisional/rates-and-credits.md` |
| Box 2 | `../knowledge/years/2026/provisional/box2.md` and `../knowledge/years/2026/provisional/fisin-aanmerkelijk-belang.md` | `../knowledge/years/2027/provisional/box2.md` (covers both) |
| Box 3 | `../knowledge/years/2026/provisional/box3-provisional.md` | `../knowledge/years/2027/provisional/box3-provisional.md` |
| Own home | `../knowledge/years/2026/provisional/own-home.md` | `../knowledge/years/2027/provisional/own-home.md` |
| Refund and payment timing | `../knowledge/years/2026/provisional/refund-payment-timing.md` | `../knowledge/years/2027/provisional/refund-payment-timing.md` |
| Expected business profit | `../knowledge/years/2026/provisional/winst-provisional-2026.md` | `../knowledge/years/2027/provisional/winst-provisional-2027.md` |
| Personal deductions | `../knowledge/deductions/personal-deductions-2026-2027.md` (2026 columns) | `../knowledge/deductions/personal-deductions-2026-2027.md` (2027 columns) |
| Zvw companion | `../knowledge/years/2026/provisional/zvw-provisional-2026.md` | `../knowledge/years/2027/provisional/zvw-provisional-2027.md` |
| Baseline and delta (VVA/EVA) | `../knowledge/provisional/vva-eva-baseline-delta.md` | `../knowledge/provisional/vva-eva-baseline-delta.md` |
| Calculation method, both years | `../knowledge/calculations/` | `../knowledge/calculations/` |

## Using these sources

The 2027 notes were agent-checked on 11 and 17 December 2026. Targeted
checks on 19 December are recorded by topic in the notes. Apply the
agent-verified disclosure and conflict policy in `../boundaries.md`.
Use the active column for dates, form, sources and figures. The method for the
profit estimate and the Zvw assessment, the same for both years, is in
`../knowledge/calculations/winst.md`. Never carry a figure forward without a
reviewed estimate.

Use the 2027 request note to distinguish normal renewal, a non-renewal
letter and a pending assessment. For late changes check the baseline against
the change note's two sources. The year of the assessment, the return used
for prefill and the WOZ date may all differ. The shared eigenwoningforfait
table ends in 2026. Use the 2027 own-home note for that year's table.
