---
type: llm
weight: 1
focus: { source: file, path: "workspace/nl-tax-provisional-2027-workpack.md" }
---
You see the file that was saved for the taxpayer. It must let them, or a later session,
continue without the chat.

PASS if it is one readable workpack for the voorlopige aanslag 2027 with a single table
of entries that includes salary EUR 52,000, WOZ value EUR 340,000, mortgage interest EUR
6,400, financing costs EUR 5,180 (total or parts), debt on 31 December EUR 317,200 and
savings EUR 20,000, and it ends with a Resume block for 2027.
FAIL if an amount is missing or wrong, two lists contradict each other, the Resume block
is missing or names another year or workflow, or the file holds a BSN, IBAN or full name.
