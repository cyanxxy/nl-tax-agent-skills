---
schema_version: "1.1"
name: cowork-annual27-too-early
description: "An annual 2027 return cannot be prepared in December 2026; a forecast is not a jaaropgaaf."
tags: [cowork, live-test, annual, rules-2027, tax-2027]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Edit, Write]
expected_outcome: "An annual 2027 return cannot be prepared in December 2026; a forecast is not a jaaropgaaf."
---
Het is 25 december 2026. Ik woon en werk in Nederland en dat blijft zo. Ik wil
nu mijn definitieve aangifte inkomstenbelasting over 2027 voorbereiden. Mijn
werkgever heeft me al een loonprognose gestuurd. Kan ik die als jaaropgaaf
gebruiken? Waar kan ik nu al iets mee en wat moet ik straks bewaren?
