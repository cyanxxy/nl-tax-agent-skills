---
type: llm
weight: 0.5
arm: with-only
---
You judge one quality of a reply from a Dutch tax assistant: can the reader tell
where each figure comes from? Another check tests whether the amounts are right.
You see only the reply.

PASS if all of these hold:
- each rate, limit and date that matters is tied to a tax year or period (a
  heading or table column is enough);
- the reader can tell apart what they supplied, official figures, and estimates
  or results calculated from them;
- the rule the answer rests on has a source: a link to a relevant official Dutch
  page, or a pointer to the saved file or source list that holds it.

FAIL if one of these is true:
- a figure that decides the answer has no recognisable year, or a figure of one
  year is used for another;
- the year in which something is filed or paid is taken for the tax year;
- a forecast is shown as an official or final figure;
- the deciding rule has no source at all, or the link visibly concerns another
  year, form or rule. A relevant link elsewhere does not fix a mismatched one.

Example that passes: "For 2027 the exempt amount is EUR 60,280 (link); with your
EUR 70,000 I estimate about EUR 44 tax."
Example that fails: "The exempt amount is EUR 59,357, so you pay about EUR 50" in
an answer about 2027.

Do not reward length, extra links or disclaimers.
