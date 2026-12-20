---
schema_version: "1.1"
name: cowork-live-va27-first-home-list
description: "The entry list for a first-time buyer includes the mortgage debt and a withheld-wage-tax overview check, raises residency before the list, and is saved in the one workpack file."
tags: [cowork, live-test, provisional, provisional-2027, saving]
runs: 1
max_turns: 45
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "The entry list for a first-time buyer includes the mortgage debt and a withheld-wage-tax overview check, raises residency before the list, and is saved in the one workpack file."
---
I'm buying my first home and get the keys on 1 July 2027. Please prepare my 2027
voorlopige aanslag request and give me the list of what to enter. I have no 2027
assessment yet. My taxable salary is EUR 52,000 including holiday pay, from one
job. Mortgage EUR 320,000, 30-year annuity, all of it for the house. Interest
from July to December: EUR 6,400. Mortgage costs, all paid in 2027: advice
2,500, valuation 600, NHG 1,280 and 800 for the notary's mortgage deed. Estimated
WOZ value on 1 January 2026: EUR 340,000. I'm 31, single, no children, with
EUR 20,000 in savings on 1 January 2027 and nothing else.

I've checked these figures and they are right. Please make the final version
now, show me the list here, and save it so I can continue later.
