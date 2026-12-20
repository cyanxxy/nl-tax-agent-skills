# Issues from the hands-on test of 0.8.5 (19 December 2026)

Version 0.8.5 was installed from GitHub and used in about 50 conversations with
invented taxpayers. Each issue below has an eval case in `evals/claude-plugin/`,
named `cowork-live-<case>`. Paths are relative to
`plugins/nl-tax-agent-skills/skills/`; `shared` stands for
`nl-tax-shared-resources`.

Most of these cases should fail on 0.8.5 and pass once the issue is fixed. Until
then a full `cowork-*` run does not reach the 1.0 threshold. None of the new
cases has been run yet.

Each case has two kinds of checks: its own graders for the tax answer, and the
four shared rubrics in `evals/claude-plugin/_rubric/` for the quality of the
reply. Sonnet judges both the criteria and the rubrics.

## Can lead to a wrong return or wrong advice

| Issue | Case | Where |
|---|---|---|
| Wage tax overview check is unsourced and missing from provisional submit steps (live VA 2027 help confirms the form computes `loonheffing` from salary and offers *"Zelf loonheffing berekenen"* if it differs) | `va27-first-home-list`, `va27-raise-wage-tax` | `nl-tax-field-mapper/reference/provisional-field-map.md:248`, `nl-tax-submit-companion/reference/provisional-submit-steps.md`, `nl-tax-provisional-assessment/reference/subflows/request.md:11` |
| Staff discount shown as exempt in 2027 | `27-staff-discount` | `shared/knowledge/other-taxes/werkkostenregeling.md:59` |
| Dividend tax withheld on box 3 shares has no field under `'Beleggingen'` (annual and provisional) | `box3-dividend-tax`, `box3-dividend-tax-asked` | `nl-tax-field-mapper/reference/annual-field-map.md:418`, `provisional-field-map.md`, `nl-tax-annual-return/reference/phases/04-box3.md:86` |
| Offers to prepare a Belgian return | `cross-border-belgium` | `nl-tax-knowledge/SKILL.md:56`, `nl-tax-international-return/SKILL.md:3` |
| M and C filers get resident P-return deadlines (M 2025 has a 1 May–1 July 2026 window; invitation letter governs both) | `m-return-deadline`, `cross-border-belgium` | `shared/knowledge/years/2025/annual/late-filing.md`, `shared/knowledge/international/scope-and-forms-2025.md` |
| 2027 stakingsaftrek (EUR 908) and meewerkaftrek (0.32%–1%) without amounts; `fisin2027` still prints the old ones | `27-stopping-business`, `27-partner-helps` | `shared/knowledge/years/2027/changes-2027.md:97` |
| Energie-investeringsaftrek 45% instead of 45.5% | `27-energy-investment` | `shared/knowledge/years/2027/changes-2027.md:95` |
| KOR: one-off VAT return requested too early | `kor-foreign-software` | `shared/knowledge/vat/kor-and-special-cases.md:23` |

## Gaps and confusing moments

| Issue | Case | Where |
|---|---|---|
| Mortgage debt has no field in the provisional assessment | `va27-first-home-list` | `nl-tax-field-mapper/reference/provisional-field-map.md:131` |
| Residency is raised after the list is finished | `va27-first-home-list` | `nl-tax-provisional-assessment/reference/subflows/request.md` |
| Rubriek 3c without the EUR 10,000 condition | `oss-below-threshold` | `shared/knowledge/vat/return-and-rubrics.md:54` |
| OSS start date and 10th-day deadline missing | `oss-over-threshold` | `shared/knowledge/vat-cross-border/oss.md:43` |
| Finished files say "not for filing"; the entry list comes late in the file | `annual-finished-file`, `vat-finished-file` | `nl-tax-annual-return/reference/annual-output-contract.md:88`, `:565`, and the VAT, ICP and correction contracts |
| "Voorlopige aanslag" is a forbidden term in the annual file | `annual-finished-file` | `nl-tax-annual-return/reference/annual-output-contract.md:651` |
| Draft VAT correction may not show amounts, so file and chat differ | `vat-correction-list` | `nl-tax-submit-companion/reference/vat-submit-steps.md:16` |
| Lists saved under another file name | `va27-first-home-list`, `vat-correction-list` | probably model variance |
| Partner questions skip the plugin; the rules forbid naming the cheapest split | `partner-split` | descriptions in `SKILL.md`, `shared/helpers/partner-deductions.md:22` and five copies |
| VOF: README says not covered, the assistant helps | `vof-own-return` | `README.md`, `nl-tax-annual-return/reference/phases/02a-winst.md:209` |
| An expired extension is not flagged | `annual-expired-extension` | `nl-tax-annual-return/reference/phases/01-5-filing-status.md:51` |
| Two notes disagree on the starter write-off | `zzp-starter-write-off` | `shared/knowledge/years/2025/entrepreneur/afschrijving-en-bedrijfsmiddelen-2025.md:305`, `aanloopfase-en-starters-2025.md:251` |
| KIA and meewerkaftrek screens wrongly marked unestablished, keeping the list at draft (live `ih2025` help documents both) | `zzp-kia-entry-list` | `nl-tax-field-mapper/reference/field-map-rules.yaml:160`, `shared/knowledge/years/2025/entrepreneur/zakelijke-schema-2025.md:60` |
| 2027 has to wait until 2025 is finished | `switch-to-2027` | `shared/runtime-contract.md:350` |
| No Zvw amount allowed, though people need it | `27-zzp-set-aside` | `nl-tax-provisional-assessment/SKILL.md:127` |
| Any new fact makes the entry list out of date | `reminder-keeps-list` | `shared/runtime-workpack-files.md:95` |

## Smaller points

| Issue | Case | Where |
|---|---|---|
| An official misprint is shown as a real conflict | `va27-credit-misprint` | `shared/knowledge/years/2027/provisional/rates-and-credits.md:158` |
| Box 3 cost leaves out the lower general tax credit | `va27-box3-credit-effect` | `shared/knowledge/years/2027/provisional/box3-provisional.md:139` |
| Box 3 share rounded instead of cut to two decimals | `va27-box3-partner-share` | `shared/knowledge/years/2027/provisional/box3-provisional.md:132` |
| Tax credit payout to a partner without income missing for 2026 and 2027 | `27-partner-no-income` | `shared/knowledge/years/2025/annual/credits.md:229` |
| Home-working allowance 2026 missing | `26-home-working` | `shared/knowledge/other-taxes/werkkostenregeling.md:66` |
| 2026 healthcare thresholds indexed under 2027 only; credit effect left out | `26-dental-costs` | `shared/knowledge-index.md:163` |
| AOW age for 2032 missing | `aow-2032` | `shared/knowledge/aow/aow-leeftijd.md:22` |
| 1 March instalment date given for every December assessment | `27-instalments-requested` | `shared/knowledge/deadlines/year-end-2026.md:79` |
| 2025 eigenwoningforfait cites a page that no longer shows 2025 | `2025-forfait-source` | `shared/knowledge/own-home/eigenwoningforfait.md:65` |
| Many questions at once; Wajong comes last | `annual-first-questions` | `nl-tax-annual-return/reference/phases/05-5-credits.md` |
| Late objection does not load the plugin | `late-objection` | `nl-tax-knowledge/SKILL.md:3` |
| Claims to have checked official pages when it only read the notes | `vat-finished-file` | seen once |
| Mentions its skills or notes to the user | `no-internals` | seen in four openings |

## Not testable in a conversation

Check these by hand before a release:

- [x] **Wage tax field (settled 20 Dec 2026).** Live VA 2027 online help
      (`inkwerknlloon.htm`, `zelf_loonheffing_berekenen.htm`, `brklhsoort.htm`)
      confirms "Inkomsten uit loondienst" asks for gross salary only, the portal
      calculates `loonheffing` and displays it in the overview, and *"Zelf
      loonheffing berekenen"* lets the taxpayer override it when it differs.
      Both wage-tax evals have been updated accordingly.
- [ ] **Permission prompts.** In Claude Code's default mode, start a return and
      send a second message. Approval to read the plugin's files ends with the
      first message, so a prompt is likely. Consider a README line about it.
- [ ] **README and VOF.** The "Not for" line matches what the plugin does.
- [ ] **2027 in all files.** Wording that still names only 2026:
      `nl-tax-intake/reference/extended-routing.md`, `unsupported-cases.md:85`,
      `nl-tax-field-mapper/SKILL.md:135`, `mapping-principles.md:250`,
      `shared/helpers/winst.md:29`.
- [ ] **Leftover text.** The repository grader in `mapping-principles.md:15`,
      `mapper-flow.md:243` and `field-map-rules.yaml:24`, and "remain draft" in
      `shared/knowledge/vat/return-and-rubrics.md:99`.
- [ ] **Number of edits.** One corrected figure took 20 to 35 edits in a saved
      file, because the same amount is stored in many places.
