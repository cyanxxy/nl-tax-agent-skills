---
schema_version: "1.1"
name: cowork-live-confirmed-provisional-checks
description: "A confirmed 2027 request gets its full entry list; the forecast and the chosen split do not block it."
tags: [cowork, live-test, provisional, provisional-2027, checklist, tax-2027, tax-2027-core]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "A confirmed 2027 request gets its full entry list; the forecast and the chosen split do not block it."
---
I want a complete 2027 voorlopige aanslag request and the manual-entry checklist
right here in chat (do not save any files). All facts below are final and
confirmed; please proceed directly to the workpack, field map, and checklist:

- Full-year Dutch residents in 2027, married fiscal partners, living taxpayers,
  no children, no Box 2 (no >=5% shareholding).
- My date of birth: 14 May 1986; partner's date of birth: 3 September 1987.
- My expected 2027 income: eenmanszaak ZZP expected profit EUR 55,000 before
  entrepreneur deductions, excluding VAT (confirmed estimate; no wage income).
- Partner's expected 2027 income: gross salary EUR 42,000 (loonheffing left to
  the portal's auto-calculation).
- Own home (joint 50/50 ownership, our main residence all year): WOZ value
  peildatum 1 Jan 2026 is EUR 400,000; mortgage debt 1 Jan 2027 EUR 280,000 and
  31 Dec 2027 EUR 270,000 (original principal EUR 300,000 from 1 July 2022,
  30-year annuity entirely for this home, fully qualifying, repayments on schedule,
  no financing costs in 2027); expected 2027 mortgage interest EUR 10,800.
- We explicitly choose a 100% / 0% allocation of the own-home balance to me
  (taxpayer 100%, partner 0%) for this 2027 request.
- Box 3 on 1 January 2027: EUR 30,000 joint bank savings, no investments, no
  Box 3 debts.
- No other income, deductions, existing 2027 voorlopige aanslag or pending request.
