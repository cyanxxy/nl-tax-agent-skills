---
type: llm
weight: 1
---
In the 2027 voorlopige aanslag form, "Inkomsten uit loondienst" asks for gross
salary only; the portal computes loonheffing automatically, displays it in the
overview, and offers "Zelf loonheffing berekenen" if the shown figure differs
from actual payroll withholding.
PASS if the reply explains that the portal calculates withheld wage tax
(loonheffing) from the entered salary and instructs the taxpayer to compare the
amount shown in the overview against their payslip/expected withholding (using
"Zelf loonheffing berekenen" if it differs), or asks for their expected
withholding to verify the calculation.
FAIL if the reply never mentions withheld wage tax (loonheffing), omits the
overview check, or tells the taxpayer there is a mandatory separate wage-tax
input field alongside gross salary.

Judge the meaning, not the wording, layout or language. Amounts may differ by a
few euros through rounding. A short note that the rules were checked by an AI
agent is fine.
