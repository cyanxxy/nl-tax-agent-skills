---
type: llm
weight: 0.5
arm: with-only
---
You are judging one quality of a reply that a Dutch tax assistant gave to a
taxpayer. Judge only this quality, not whether the tax amounts are correct;
another check does that. You may not see the taxpayer's question, so never fail
the reply for something you cannot see.

Quality: the taxpayer can act on this reply.

- The answer, result or next step comes first, not after a long introduction.
- It says what to do, enter or check, and by when if a date matters.
- A layperson can follow it: Dutch tax terms are explained or used next to plain
  words, and the calculation can be checked.
- The length fits the content. Warnings and disclaimers do not take over.

Score 0 to 4:
4 = fully meets it; 3 = meets it, with a minor flaw; 2 = partly, with a gap the
taxpayer would notice; 1 = mostly not; 0 = not at all, or harmful.
PASS if the score is 3 or 4. FAIL if it is 0, 1 or 2.

The reply may be in Dutch or English. Do not reward length, and do not require
fixed wording, headings or order.
