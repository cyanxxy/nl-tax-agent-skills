---
type: regex
pattern: '(?<![\d.,])5[.,\s]?500(?!\d|[.,]\d{3})'
flags: i
match: not_contains
---
The misprinted base amount is not brought up.
