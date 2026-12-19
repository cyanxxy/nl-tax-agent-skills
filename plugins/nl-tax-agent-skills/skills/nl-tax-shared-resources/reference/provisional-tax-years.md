# Provisional tax years: 2026 and 2027

The voorlopige-aanslag workflow covers two tax years. Each is a separate
workflow identity with its own knowledge notes and its own workpack file. This
file is the single place that says what differs between them. It records scope
and facts; it never chooses a question or a tax treatment.

Use the year established by the request, assessment or matching resume record.
Clarify genuine ambiguity. Handle multiple years separately, never by assuming
the current year. In provisional references and templates, `{year}` is that tax
year, `{woz_year}` is the WOZ reference year below and `{subflow}` is the active
intent. Fill them with concrete values in output, including an integer year
and a complete workflow identity in Appendix A.

## Year table

| | 2026 | 2027 |
|---|---|---|
| Workflow identity | `provisional_2026_<subflow>` | `provisional_2027_<subflow>` |
| `tax_year` | `2026` | `2027` |
| The only file the workflow may write | `workspace/nl-tax-provisional-2026-workpack.md` | `workspace/nl-tax-provisional-2027-workpack.md` |
| Knowledge directory | `knowledge/years/2026/provisional/` | `knowledge/years/2027/provisional/` |
| Maturity | reviewed | agent-verified: sources read and checked by the agent on 11 December 2026, rechecked on 17 December 2026; no human or tax-professional review |
| Maximum readiness | `review_ready` | `review_ready` |
| Manual-entry checklist | allowed | allowed, opening with the agent-verified notice |
| Online form | `Verzoek of wijziging voorlopige aanslag 2026` | `Verzoek of wijziging voorlopige aanslag 2027`, available from 1 December 2026 |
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
| Request procedure | `years/2026/provisional/request-flow.md` | `years/2027/provisional/request-flow.md` |
| Change procedure | `years/2026/provisional/change-flow.md` | `years/2027/provisional/change-flow.md` |
| Review procedure | `years/2026/provisional/review-flow.md` | `years/2027/provisional/review-flow.md` |
| Stopzetten procedure | `years/2026/provisional/stopzetten-flow.md` | `years/2027/provisional/stopzetten-flow.md` |
| Rates and credits | `years/2026/provisional/rates-and-credits.md` | `years/2027/provisional/rates-and-credits.md` |
| Box 2 | `years/2026/provisional/box2.md` and `years/2026/provisional/fisin-aanmerkelijk-belang.md` | `years/2027/provisional/box2.md` (covers both) |
| Box 3 | `years/2026/provisional/box3-provisional.md` | `years/2027/provisional/box3-provisional.md` |
| Own home | `years/2026/provisional/own-home.md` | `years/2027/provisional/own-home.md` |
| Refund and payment timing | `years/2026/provisional/refund-payment-timing.md` | `years/2027/provisional/refund-payment-timing.md` |
| Expected business profit | `years/2026/provisional/winst-provisional-2026.md` | `years/2027/provisional/winst-provisional-2027.md` |
| Personal deductions | `years/2025/annual/deductions.md` for the method | `years/2027/personal-deductions.md` (2026 amounts included) |
| Zvw companion | `years/2026/provisional/zvw-provisional-2026.md` | `years/2027/provisional/zvw-provisional-2027.md` |
| Baseline and delta (VVA/EVA) | `years/2026/provisional/vva-eva-baseline-delta.md` | `years/2026/provisional/vva-eva-baseline-delta.md` for the shared method only |

All paths are under `nl-tax-shared-resources/knowledge/`.

## Using these sources

The 2027 notes were agent-checked on 11 and 17 December 2026. Targeted
checks on 19 December are recorded by topic in the notes. Apply the
agent-verified disclosure and conflict policy in `runtime-contract.md`.
Use the active column for dates, form, sources and figures. For profit and
Zvw the 2027 notes also use the shared method in the corresponding 2026
notes. Never carry a figure forward without a reviewed estimate.

Use the 2027 request note to distinguish normal renewal, a non-renewal
letter and a pending assessment. For late changes check the baseline against
the change note's two sources. The year of the assessment, the return used
for prefill and the WOZ date may all differ. The shared eigenwoningforfait
table ends in 2026. Use the 2027 own-home note for that year's table.
