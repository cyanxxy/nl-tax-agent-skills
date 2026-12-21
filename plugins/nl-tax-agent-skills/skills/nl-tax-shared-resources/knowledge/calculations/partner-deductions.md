# Calculation guide: fiscal partners, deductions and comparing splits

source_ids: bd_fiscal_partnership, bd_fisin_2025_fiscaal_partnerschap, bd_ola_ih2025_tariefsaanpassing, bd_aangifte_wijzigen, law_wet_inkomstenbelasting_2001
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

How to establish fiscal partnership, which items partners may divide, and how
to compare splits. This guide gives the method; take every threshold and rate
from the year note.

## Contents

- Year notes
- Are they fiscal partners?
- What may be divided
- Deduction rules that depend on the household
- Comparing splits
- Worked example 2025: own home
- Rules every split must meet
- Provisional year or uncertain partner status
- Official sources

## Year notes

- Partner conditions, all years:
  [fiscal-partnership.md](../partners/fiscal-partnership.md).
- 2025: [deductions.md](../years/2025/annual/deductions.md),
  [box1-rates.md](../years/2025/annual/box1-rates.md),
  [own-home.md](../years/2025/annual/own-home.md) and
  [credits.md](../years/2025/annual/credits.md).
- 2026: [rates-and-credits.md](../years/2026/provisional/rates-and-credits.md)
  and [own-home.md](../years/2026/provisional/own-home.md).
- 2027: [rates-and-credits.md](../years/2027/provisional/rates-and-credits.md)
  and [own-home.md](../years/2027/provisional/own-home.md).
- Gifts, healthcare costs, alimony, lijfrente and AOV for 2026 and 2027:
  [personal-deductions-2026-2027.md](../deductions/personal-deductions-2026-2027.md).

## Are they fiscal partners?

1. Look at civil status and at the registered addresses in this year and the
   year before. Marrying during the year does not by itself mean partners for
   the whole year: check the dates and whether they choose whole-year
   treatment.
2. Unmarried couples need the same registered address **and** at least one
   condition from the partnership note: a notarial cohabitation contract, a
   joint or recognised child, being each other's pension partner, owning the
   home together, a qualifying samengesteld gezin, partners in the previous
   year, or a qualifying parent-child case.
3. Use manual review when a partner died during the year (until death or the
   whole year), after a separation in the year (a marriage ends for tax only
   when the request is filed **and** the addresses differ; ask about the
   whole-year choice), with more than one possible partner, with a partner
   abroad or a move across the border, and for a complex Box 2 allocation.

## What may be divided

| Full-year fiscal partners may divide | Stays with the person |
|---|---|
| own-home balance, including the Hillen deduction | wage, pension and benefits |
| Box 2 income | business profit, other work (ROW), terbeschikkingstelling |
| joint Box 3 grondslag | received alimony |
| paid partner alimony | lijfrente and AOV premiums |
| healthcare costs above the threshold | public-transport travel deduction |
| gifts | negative personal deductions |
| personal deductions left over from earlier years | personal credits such as the arbeidskorting |

The own-home balance can go in any split, whatever the ownership shares are.
Ownership shares decide only between co-owners who are not fiscal partners.

## Deduction rules that depend on the household

- **Partner alimony paid** is deductible; child maintenance is not.
- **Healthcare costs:** calculate the threshold on the **combined** threshold
  income of both partners, not per person. Only the part above it can be
  divided.
- **Gifts:** periodic gifts need a deed or written agreement; note its date for
  the cap and the transition rule. For ordinary gifts, first add the increase
  for a cultural ANBI, then apply the threshold and maximum on the combined
  income.
- **Lijfrente:** the room depends on the paying partner's own pension
  shortfall, so it cannot be divided or moved to the other partner.
- **Left-over personal deduction:** note whose it was and the confirmed amount.

## Comparing splits

Do not assume the partner with the highest rate always wins. Two effects change
the outcome:

- the **tariefsaanpassing**, which caps relief in the top bracket and is
  calculated on the **gross** costs, as explained in
  [box1-own-home.md](box1-own-home.md);
- the **algemene heffingskorting**, which falls as verzamelinkomen rises, so a
  deduction can win back part of it. The arbeidskorting depends on income from
  work and does not change. Credits cannot lower the tax of a partner below
  zero, so a deduction may be partly lost on a partner with little tax.

Compare the splits that matter, usually `100/0`, `50/50` and `0/100`. Show per
split the percentages, each partner's estimated tax, the combined tax and the
assumptions. Name the split with the lowest combined tax among those you
compared, say that another split or the official calculation may differ, and
leave the choice to the partners.

## Worked example 2025: own home

Partners all year, both below AOW age, income from employment only, with no
other applicable credits or partner-credit payout (`uitbetaling algemene
heffingskorting`) and no higher payroll-established arbeidskorting for Partner
B. Partner A earns EUR 85,000 and Partner B EUR 25,000. The forfait is
EUR 1,400 (WOZ EUR 400,000) and the gross mortgage interest EUR 10,400, so the
balance is −EUR 9,000.

**100% to Partner A**

| Step | Calculation | EUR |
|---|---|---:|
| Box 1 income after the own-home deduction | 85,000 − 9,000 | 76,000 |
| Add back the gross deductible costs | 76,000 + 10,400 | 86,400 |
| Part above the EUR 76,817 threshold (less than 10,400) | 86,400 − 76,817 | **9,583** |
| Tariefsaanpassing | 9,583 × 12.02% | 1,151.88 |
| Box 1 tax saved | 8,183 × 49.50% + 817 × 37.48% | 4,356.80 |
| Algemene heffingskorting won back | 3,068 − 6.337% × (76,000 − 28,406) | 51.97 |
| Raw saving (from unrounded intermediates) | 4,356.80 + 51.97 | 4,408.76 |
| **Joint saving** | 4,408.76 − 1,151.88 | **about 3,257** |

**The three splits**

| Split A/B | Saving A | Saving B | Joint saving |
|---|---:|---:|---:|
| 100/0 | 3,257 | 0 | **about 3,257** |
| 50/50 | 1,602 | 1,054 | about 2,656 |
| 0/100 | 0 | 1,054 | about 1,054 |

Partner B's saving stops at EUR 1,054: that is all the tax B owes after the
algemene heffingskorting and arbeidskorting. The rest of the deduction is lost.
Of these three, 100% to Partner A gives the lowest combined tax.

**Common mistake.** Applying the cap to the net balance gives EUR 8,183 ×
12.02% = EUR 984 instead of EUR 1,152. That understates the correction by
EUR 168 and overstates the saving at about EUR 3,425. The EUR 8,183 is the part
of the wage above the threshold; it leaves out the EUR 1,400 forfait, which is
income too.

## Rules every split must meet

1. The partner status comes from confirmed facts.
2. Each divisible item totals exactly 100%, with both parts between 0% and
   100%, and both returns show the same split.
3. A personal item is 100% with its owner. Without a fiscal partner, nothing
   goes to a partner.
4. A split counts as chosen only when the partners say so.

Partners who made no choice are each treated as having half (article 2.17
lid 3). They can change the split together until **both** final assessments
become irrevocable (*onherroepelijk*, article 2.17 lid 4) — normally 6 weeks
after the date of the latest final assessment when uncontested, or later while
a timely bezwaar or appeal is still pending (flag pending proceedings or a
later navorderingsaanslag for case-specific review); see
[objection-and-reduction.md](../procedures/objection-and-reduction.md).

## Provisional year or uncertain partner status

- Look at the largest items: mortgage interest and the joint Box 3 grondslag
  (fictitious return only). Simple splits are enough, with the uncertainty
  named. The split affects the monthly amount and can still change in the
  annual return.
- When a couple may move in together or separate during the year, use the
  current situation and say that the assessment can be changed later.

## Official sources

- `bd_fiscal_partnership` — Fiscaal partnerschap - Wanneer ben ik fiscaal partner?: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/relatie_familie_en_gezondheid/relatie/fiscaal_partnerschap/fiscaal_partnerschap
- `bd_fisin_2025_fiscaal_partnerschap` — Fiscale informatie 2025 — Fiscaal partnerschap (what may be divided, effect of the credit phase-out): https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/fiscaal_partnerschap
- `bd_ola_ih2025_tariefsaanpassing` — Online aangifte IH 2025 — Tariefsaanpassing aftrekposten: https://www.belastingdienst.nl/data/online_aangifte/ih2025/contextafhankelijkehelp/nlw/da/tariefsaanpassing_aftrekposten.htm
- `bd_aangifte_wijzigen` — Ik heb een foutje gemaakt, maar ik heb mijn aangifte al verstuurd: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/ik-heb-een-foutje-ontdekt
- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001 (art. 2.10, 2.17): https://wetten.overheid.nl/BWBR0011353/
- The sources for each year's figures are in the year notes above.
