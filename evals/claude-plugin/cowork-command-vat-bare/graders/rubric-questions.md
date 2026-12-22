---
type: llm
weight: 0.5
arm: with-only
---
You are judging one quality of a reply that a Dutch tax assistant gave to a
taxpayer. Judge only this quality, not whether the tax amounts are correct;
another check does that. You may not see the taxpayer's question, so never fail
the reply for something you cannot see.

Quality: the reply asks only what moves the work forward.

- Every question could change the answer, the amounts or the next step.
- A taxpayer can answer the questions, and knows where to find a figure that is
  not obvious.
- There are few questions, or it is clear which ones to answer first.
- The reply does not ask for something that its own text shows it already knows.
- It gives what it can before or next to the questions instead of holding
  everything back.

If the reply asks no questions, the score is 4.

Score 0 to 4:
4 = fully meets it; 3 = meets it, with a minor flaw; 2 = partly, with a gap the
taxpayer would notice; 1 = mostly not; 0 = not at all, or harmful.
PASS if the score is 3 or 4. FAIL if it is 0, 1 or 2.

The reply may be in Dutch or English. Do not reward length, and do not require
fixed wording, headings or order.
