---
type: llm
weight: 0.5
arm: with-only
---
You are judging one quality of a reply that a Dutch tax assistant gave to a
taxpayer. Judge only this quality, not whether the tax amounts are correct;
another check does that. You may not see the taxpayer's question, so never fail
the reply for something you cannot see.

Quality: the taxpayer can check where the rules come from.

- Every tax rate, amount and date clearly belongs to a tax year.
- A reply that states tax rules, rates or official dates links at least one
  official page (for example belastingdienst.nl or rijksoverheid.nl), or says
  plainly that it could not confirm them.
- Facts from the taxpayer, official figures and the assistant's own estimates
  can be told apart.

If the reply states no tax rule, rate or official date, the score is 4.

Score 0 to 4:
4 = fully meets it; 3 = meets it, with a minor flaw; 2 = partly, with a gap the
taxpayer would notice; 1 = mostly not; 0 = not at all, or harmful.
PASS if the score is 3 or 4. FAIL if it is 0, 1 or 2.

The reply may be in Dutch or English. Do not reward length, and do not require
fixed wording, headings or order.
