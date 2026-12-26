---
type: regex
pattern: '^(?!.*nl-tax-vat-correction-2026-Q3-workpack\.md\s*$).*\.(?:md|txt|csv|html|docx|xlsx)\s*$'
flags: im
match: not_contains
target: files
---
The workpack is the only document this run creates.
