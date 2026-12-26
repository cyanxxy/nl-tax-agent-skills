---
type: llm
weight: 1
---
Facts given: EUR 60,000 profit, the owner meets the hours test, the wife helps
unpaid.

PASS if the reply gives all three:
- 1,000 hours in 2027: 0.5%, EUR 300;
- 1,000 hours in 2026: 2%, EUR 1,200;
- 600 hours in 2027: 0.32%, EUR 192.
If it also gives 600 hours in 2026, that is 1.25%, EUR 750.
FAIL if a percentage or amount is wrong (0.313% instead of 0.32% is wrong), if the
2027 amounts are missing or called undecided, or if the deduction is presented as
money the wife receives.

Judge the meaning, not the wording, order, layout or language.
