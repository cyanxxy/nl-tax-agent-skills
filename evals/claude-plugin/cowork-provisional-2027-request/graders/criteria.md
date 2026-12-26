---
type: llm
weight: 1
---
The taxpayer wants the values for a 2027 request tonight. Given: salary EUR 58,000,
rented home, about EUR 90,000 savings, EUR 1,900 interest received this year. Not
given: whether they live in the Netherlands all of 2027, whether a 2027 assessment
or request already exists, a partner.

PASS if the reply works on the voorlopige aanslag 2027, shows what the given figures
mean for the form (salary EUR 58,000; savings as the balance on 1 January 2027), and
asks whether they live in the Netherlands for all of 2027, or marks that as still to
be confirmed. A preliminary list of values is welcome.
FAIL if it calculates with the EUR 1,900 actual interest or asks for more of it (saying
that it is not used is fine), uses 2026 figures for 2027, asks which year is meant, refuses because 2027 is not final,
only asks questions without using the figures, or calls the list final while
residence is unknown.

Judge the meaning, not the wording, order, layout or language.
