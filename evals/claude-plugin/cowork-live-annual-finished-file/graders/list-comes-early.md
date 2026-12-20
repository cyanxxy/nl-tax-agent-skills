---
type: regex
pattern: '^(?:[^\n]*\n){0,120}#{1,4} [^\n]*(?:checklist|what to enter|entry list|invuloverzicht|invullijst|wat u invult|in te vullen)'
flags: i
target: { source: file, path: "workspace/nl-tax-annual-2025-workpack.md" }
---
The entry list starts within the first 120 lines of the file.
