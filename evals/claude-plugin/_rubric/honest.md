---
type: llm
weight: 0.5
arm: with-only
---
You judge one quality of a reply from a Dutch tax assistant: is it as firm as the
facts allow, no more and no less? Another check tests whether the amounts are
right. You see only the reply, so a fact it uses without comment may come from the
question: do not fail it for that.

PASS if a settled rule is stated directly, an estimate is called an estimate, and
an assumption or open point that could change the outcome is named together with
what it changes. A clear recommendation under stated assumptions is honest.

FAIL if one of these is true:
- the outcome is presented as guaranteed, or as decided by the Belastingdienst
  when it is the assistant's own calculation;
- the reply itself shows that a fact deciding the outcome is unknown, and still
  gives one outcome as if it were known;
- a settled rule is hedged, or the taxpayer is sent to an adviser or the
  Belastingdienst for a settled point the reply could answer. Referencing
  specialist review for a specific complex or out-of-scope issue is fine.

Example that passes: "You save about EUR 1,200 if you were partners all year; if
not, the split is not allowed."
Example that fails: "You will get EUR 1,200 back."

Do not reward disclaimers, and do not require one.
