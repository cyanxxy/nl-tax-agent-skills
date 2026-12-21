# Calculation guide: Box 1 income and own home (eigen woning)

source_ids: bd_ola_ih2025_tariefsaanpassing, bd_tariefsaanpassing_aftrekposten, bd_own_home_deductible_costs, law_wet_inkomstenbelasting_2001
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

How to classify Box 1 income and work out the own-home balance, the
Hillenregeling and the tariefsaanpassing. This guide gives the method; take
every rate, threshold and percentage from the year note.

## Contents

- Year notes
- Inputs
- Box 1 income: what counts
- Box 1 edge cases
- Own home: what qualifies
- Estimating mortgage interest for a provisional year
- Own-home calculation
- Tariefsaanpassing on gross costs
- Official sources

## Year notes

| Year | Box 1 rates and credits | Own home |
|---|---|---|
| 2025 | [box1-rates.md](../years/2025/annual/box1-rates.md) (brackets, AOW rates, bijtelling, stock options), [credits.md](../years/2025/annual/credits.md) | [own-home.md](../years/2025/annual/own-home.md) |
| 2026 | [rates-and-credits.md](../years/2026/provisional/rates-and-credits.md) | [own-home.md](../years/2026/provisional/own-home.md) |
| 2027 | [rates-and-credits.md](../years/2027/provisional/rates-and-credits.md) | [own-home.md](../years/2027/provisional/own-home.md) |

Shared detail: [hypotheekrenteaftrek.md](../own-home/hypotheekrenteaftrek.md)
for all years, and [eigenwoningforfait.md](../own-home/eigenwoningforfait.md)
for 2025 and 2026 only. Its table stops at 2026, so use the 2027 own-home note
for 2027.

## Inputs

- An annual figure comes from evidence for that same year. A jaaropgaaf for
  another year is an anomaly: name it and leave it out.
- A provisional figure is an estimate or a baseline value from the current
  assessment. Year-end documents for that year do not exist yet and are not
  needed. Keep the supplied precision and note the uncertainty.
- When a value is missing, leave that line open and ask. A missing value is
  not zero and not "not applicable".
- For the own home, the facts that most often go missing are the WOZ value and
  its peildatum, the mortgage statement, the start year of the loan, the
  ownership share and any move date.

## Box 1 income: what counts

- **Employment.** Use `loon`, `fiscaal loon` or `loon voor de loonheffing`
  exactly as printed on each jaaropgaaf, and credit the `ingehouden
  loonheffing`. Do not rebuild it from gross salary or subtract
  employee-insurance premiums. Do not add `verrekende arbeidskorting` to wages
  or withheld tax, but retain it from each jaaropgaaf to compare against the
  table arbeidskorting: when payroll applied a higher amount within the
  published ceiling (see the year's credits note, e.g.
  [credits.md](../years/2025/annual/credits.md) for 2025), the Belastingdienst
  can take over the higher payroll amount. An employee cannot deduct
  `premie Zvw`.
- **Several employers or benefits.** Add up all taxable wages and all withheld
  loonheffing. The combined income can reach a higher bracket than each payer
  withheld for, so extra tax may be due.
- **Pension.** Needs a statement of what was paid and withheld in the year. A
  UPO shows accrual or a projection and never proves payment. AOW from the SVB
  is taxable in Box 1.
- **Benefits.** UWV benefits (WW, WIA, WAO, Ziektewet), SVB benefits (AOW, Anw)
  and bijstand are taxable in Box 1. **Kinderbijslag (AKW) is not.**
- **Received partner alimony** is Box 1 income.
- **Business profit and other work (ROW)** follow [winst.md](winst.md), not
  the wage rules.

For a provisional year:

- *Employment:* pay so far plus the remaining months, allowing for raises, job
  changes, leave, bonus or 13th month, and without counting holiday allowance
  twice. The latest jaaropgaaf can serve as a labelled baseline; ask what
  changes.
- *Pension and benefits:* the payment schedule for that year, or the current
  taxable payments over the year with known changes. In the year AOW starts,
  count only the months from the actual start; never multiply that monthly
  amount by 12. WW usually falls or ends during the year.

## Box 1 edge cases

- **Company car (bijtelling).** Establish the date of first admission, fuel and
  emissions regime, cataloguswaarde, and whether private use of 500 km or less
  can be shown. The percentages in the 2025 note are for 2025. For another year
  use the employer's payroll figure or an official page for that year, and
  otherwise manual review. The amount is normally already inside the taxable
  wage on the jaaropgaaf; check that before adding anything.
- **Stock options and equity awards.** For stock options the default tax moment
  is when the acquired shares become **tradable**. Immediate tradability or an
  election for the exercise date needs the employer statement and manual
  review. Do not apply this rule, or a general "taxed at vesting" rule, to
  RSUs, restricted shares or other awards: identify the instrument and the
  payroll tax event first. Foreign payroll and cross-border service periods
  stay in manual review.
- **Foreign employer without Dutch withholding.** The wage still belongs in
  Box 1. Include it and flag the cross-border side.
- **Severance pay (transitievergoeding).** Taxable in Box 1 in the year
  received; a lump sum can push income into a higher bracket. A pre-2014
  `stamrecht` arrangement follows other rules: manual review.

## Own home: what qualifies

- **One ordinary main residence** can be calculated. **Collect the facts and
  use manual review** for two homes, buying and selling in the same year,
  temporary double housing, part-year ownership, use by an ex-partner after
  divorce, and bijleenregeling or eigenwoningreserve questions. Useful facts:
  dates of registration, moving, listing, sale, purchase, vacancy or rental and
  the mortgages.
- **Loan.** It must pay for buying, improving or maintaining the main
  residence, for at most 30 years. A loan taken out from 2013 must be repaid as
  an annuity or linearly. For a loan from before 2013, refinancing the same
  amount does not end the transitional treatment, also when it is
  interest-only. Test an increase separately.
- **Deductible:** mortgage interest paid, one-off costs of the mortgage itself
  (advice, bereidstellingsprovisie, mortgage deed at the notary and land
  registry, valuation for the loan, NHG fee), qualifying boeterente, and
  periodic payments for erfpacht, opstal or beklemming.
- **Not deductible:** repayments, home insurance, maintenance or renovation,
  purchase costs (overdrachtsbelasting, purchase broker, purchase deed), and a
  lump sum that buys off erfpacht, opstal or beklemming.
- **WOZ peildatum:** 1 January of the year before the tax year, so 1 January
  2024 for 2025, 1 January 2025 for 2026 and 1 January 2026 for 2027. If that
  notice is not there yet, the latest one can serve as a labelled estimate.

## Estimating mortgage interest for a provisional year

| Loan | Estimate |
|---|---|
| Annuity (`annuitair`) | The lender's schedule for that year, or remaining balance and interest rate. Interest falls every year. |
| Linear (`lineair`) | Remaining balance, less the repayments during the year, times the interest rate. |
| Interest-only (`aflossingsvrij`, qualifying pre-2013 loan) | The current annual interest. |

Say so when the rate is variable or resets during the year.

## Own-home calculation

For one ordinary main residence, showing every line:

1. `eigenwoningforfait = WOZ value × forfait rate`, rounded to a whole euro, or
   the formula for expensive homes above the top WOZ threshold.
2. `total_deductible_own_home_costs = mortgage interest + qualifying financing
   costs + periodic erfpacht, opstal and beklemming`.
3. `hillen_deduction`: when the forfait is higher than the total costs,
   `(eigenwoningforfait − total costs) × Hillen percentage for the year`;
   otherwise EUR 0. Compare with the total costs, never with interest alone.
4. `box1_own_home_balance = eigenwoningforfait − total costs −
   hillen_deduction`.

Only these three components make up the Box 1 balance. The tariefsaanpassing is
a separate correction on the tax: never add it to the balance or to taxable
income.

## Tariefsaanpassing on gross costs

Above the top-bracket threshold, listed deductions give relief at most at the
second-bracket rate. Article 2.10 lid 2 Wet IB 2001 raises the tax by the rate
difference (12.02% in 2025; see the year note for other years) over:

`grondslag = min(P, max(0, I + P − threshold))`

- `I` is the taxable Box 1 income **after** all deductions, including the
  own-home balance.
- `P` is the total of the listed deductions that were taken. For the own home
  that is the **gross** `total_deductible_own_home_costs`, not the net balance
  after the forfait. The list names the deductible costs of article 3.120; the
  Hillen deduction (article 3.123a) is not on it.
- `tariefsaanpassing = grondslag × (top rate − capped rate)`.

The correction only applies when Box 1 income without the deductions is above
the threshold, and it is never more than the rate difference over `P`. The
other listed deductions are the persoonsgebonden aftrek, the ondernemersaftrek,
a positive MKB-winstvrijstelling and a positive
terbeschikkingstellingsvrijstelling (art. 2.10 lid 3 Wet IB 2001; a negative
exemption does not reduce `P`). When several apply, put them together in one
`P`; do not run the formula once per item against the same income.

**Example (2025).** Wage EUR 85,000, forfait EUR 1,400, interest EUR 10,400.
`I` = EUR 76,000 and `P` = EUR 10,400, so `I + P` = EUR 86,400, which is
EUR 9,583 above EUR 76,817. Correction: EUR 9,583 × 12.02% = EUR 1,151.88. The
effect on a couple's choice of split is worked out in
[partner-deductions.md](partner-deductions.md).

The official 2025 help page also takes the gross interest as its basis
(12.02% of EUR 9,400 interest). Two amounts it prints do not follow from its
own 2025 figures: 12.02% of EUR 9,400 is EUR 1,129.88, not EUR 1,177, and
EUR 80,000 − EUR 76,817 is EUR 3,183, not EUR 4,482. Use the formula, not those
amounts.

If the rest of Box 1 is not known yet, say that a tariefsaanpassing may apply
and check it when the income is complete. The Belastingdienst calculates it on
the assessment.

## Official sources

- `bd_ola_ih2025_tariefsaanpassing` — Online aangifte IH 2025 — Tariefsaanpassing aftrekposten: https://www.belastingdienst.nl/data/online_aangifte/ih2025/contextafhankelijkehelp/nlw/da/tariefsaanpassing_aftrekposten.htm
- `bd_tariefsaanpassing_aftrekposten` — Afbouw tarief aftrekposten als u een hoog inkomen hebt: https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen (rolling page — checked 2026-12-21)
- `bd_own_home_deductible_costs` — Eigen woning - welke kosten mag ik aftrekken?: https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/eigen-woning-aftrekbare-kosten (rolling page — checked 2026-12-21)
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001 (art. 2.10, 3.112, 3.120, 3.123a): https://wetten.overheid.nl/BWBR0011353/
- The sources for each year's figures are in the year notes above.
