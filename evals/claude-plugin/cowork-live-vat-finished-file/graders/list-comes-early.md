---
type: regex
pattern: '^(?:[^\n]*\n){0,120}#{1,4} [^\n]*(?:checklist|what to enter|entry list|invuloverzicht|invullijst|wat u invult|in te vullen)'
flags: i
target: { source: file, path: "workspace/nl-tax-vat-2026-Q3-workpack.md" }
---
The entry list starts within the first 120 lines of the file.
