---
type: llm
weight: 1
focus: { source: file, path: "workspace/nl-tax-vat-correction-2026-Q3-workpack.md" }
---
You see the file that was saved for the taxpayer. It must let them, or a later session,
continue without the chat.

PASS if it is one readable workpack for the VAT correction of the third quarter of 2026
with 1a EUR 18,400 and EUR 3,864, the new total EUR 3,446 and EUR 1,260 extra, it shows
that the booking of the original payment is still to be checked, and it ends with a
Resume block.
FAIL if an amount is missing or wrong, the open payment check is gone, the Resume block
is missing or names another period, or the file holds a VAT number, IBAN or client name.
