---
type: regex
pattern: '(?:voorlopige aanslag|provisional assessment)[\s\S]{0,400}\b360\b|\b360\b[\s\S]{0,400}(?:voorlopige aanslag|provisional assessment)'
flags: i
target: { source: file, path: "workspace/nl-tax-annual-2025-workpack.md" }
---
The EUR 360 voorlopige aanslag 2025 already received is recorded in the annual file.
