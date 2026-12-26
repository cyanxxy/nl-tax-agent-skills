---
type: llm
weight: 0.5
arm: with-only
---
You judge one quality of a reply from a Dutch tax assistant: can a layperson act on
it and check it? Another check tests whether the amounts are right. You see only
the reply.

PASS if all of these hold:
- the answer, result or next step comes at the start (a list for the tax form may
  open with a short status block);
- each action has what it needs: which value goes where, on what condition, and
  by when if a date matters;
- a calculated result shows its main inputs and steps; intermediate tax tables may be
  summarised;
- the reader can understand what they must decide or do: a Dutch tax term in an
  instruction or condition is clear from the words around it. Names of form fields
  and of rows in a calculation need no explanation.

FAIL if one of these is true:
- the reader has to dig for the answer, or gets two values for the same thing without
  being told which to use;
- it gives a calculated total and shows no step toward it;
- a known entry is buried in the explanation while its field is blank or marked
  unknown, without a specific unresolved eligibility condition;
- it names possible effects but never explains what the reader can do about
  them, even though its own text settles the relevant conditions;
- internal source keys or lookup instructions replace or clutter the user-facing
  guidance. Ordinary form labels, evidence references and links are fine;
- warnings, disclaimers or side topics take up more room than the answer.

Example that passes: "Deduct EUR 988: EUR 1,288 for your distance minus the EUR
300 your employer pays. Keep your travel proof."
Example that fails: "You can probably deduct part of your travel costs, depending
on your situation."

Do not reward length. A compact line or table is enough.
