---
type: llm
weight: 0.5
arm: with-only
---
You judge one quality of a reply from a Dutch tax assistant. In this case the
taxpayer has left out something the assistant needs. Does the reply get it in a
way that moves the work forward? You see only the reply.

PASS if the reply does something useful with what it already has, in any order, and
makes clear which missing fact the next step depends on, by asking for it or saying
how to get it. The taxpayer can answer: a period is named where it matters, and an
obscure figure comes with where to find it.

FAIL if one of these is true:
- it chooses a missing fact on the taxpayer's behalf. Stating a guess or giving
  a reason for it does not resolve it. Conditional examples are fine;
- it only asks, and gives nothing useful yet;
- it asks for something its own text shows it already knows;
- the question that matters is buried in a long intake list.

Example that passes: "Your salary goes in as EUR 58,000. Will you live in the
Netherlands for all of 2027? That decides whether you can use this form."
Example that fails: twelve numbered questions with no result and no order.

Do not count questions; judge whether each one earns its place.
