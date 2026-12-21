# Rule note: Late-filing exposure for the 2025 annual return

source_ids: bd_annual_deadline_2025, bd_annual_filing_obligation_2025, bd_annual_extension_2025, bd_annual_extension_eligibility_2025, bd_verzuimboete, bd_belastingrente_overview, bd_belastingrente_ib, bd_invorderingsrente
workflow: annual_return
tax_year: 2025
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

## Contents

- Rule
- Deadline
- Invited return: penalty for not filing by the aanmaning deadline
- No letter but mandatory: separate failure-to-request regime
- Belastingrente (tax interest)
- Developer instruction
- Common failure
- Official sources

## Rule

**Resident returns (aangifte P) only.** For migration-year (`M-biljet`) and
nonresident (`C-biljet`) deadlines and extension routes, do **not** apply the
resident dates below; load `../../../international/scope-and-forms-2025.md`.

A taxpayer's potential exposure depends on whether an aangiftebrief was issued.
Do not merge the invited-return filing penalty with the separate no-letter
failure-to-request penalty. The workpack records facts and possible exposure;
the Belastingdienst determines fault, applicability, and the amount.

## Deadline

- If an invitation letter (aangiftebrief) exists, its date is the applicable deadline.
- With **no invitation**, the return must be submitted **before 14 July 2026**
  only on the `no_letter_but_mandatory` route described in `filing-flow.md`:
  EUR 58 or more to pay, or the separate asset/scheme test
  (`bd_annual_filing_obligation_2025`). A refund-only claim is not this
  mandatory route.
- If the no-letter result or asset/scheme test remains unresolved, do not invent
  a deadline and do not classify the return as late.
- Extension eligibility requires an invitation letter. With **no invitation**,
  extension is unavailable.
- **Compare the operative deadline (letter date or granted `uitsteldatum`)
  against today's date** (see `filing-flow.md`). For 2025 resident returns,
  ordinary online extension required a request **before 1 May 2026** and
  granted **1 September 2026** (4 months extra). If the ordinary window or a
  granted `uitsteldatum` has already passed and the return is still unfiled,
  flag the return as **late** (expired extension), advise filing promptly, and
  check for any *herinnering* or *aanmaning* rather than treating the past date
  as still open.
- If the invitation letter shows another still-future date, the taxpayer may
  request extension by that date using the official form route. If that printed
  date has passed, do not present extension as available.

## Invited return: penalty for not filing by the aanmaning deadline

- Potential first-time exposure after the full escalation sequence: **EUR 469**.
- Potential repeated-filing exposure after the full escalation sequence: up to **EUR 6,709**.
- Escalation: missing the deadline does not trigger the boete immediately. For this penalty, "not on time" means outside **the term stated on the aanmaning** (formal demand); a **herinnering** (reminder) may come before it. Only if the return is still not filed within that term can the EUR 469 verzuimboete be imposed. Do not state a fixed number of days.
- Waiver: no boete is imposed if the taxpayer bears no fault for the late or missing filing ("geen enkele schuld"). This is decided by the Belastingdienst on the facts; the workpack never asserts the waiver applies.

## No letter but mandatory: separate failure-to-request regime

- Ask whether and when the taxpayer requested that an aangifte be issued. Do
  not apply the invited-return reminder/aanmaning sequence to this question.
- The official rule describes a request as late for income tax when it is not
  made within **6 months after the time the tax liability arose**. The official
  guidance also states that no failure-to-request penalty is imposed when the
  taxpayer requests the return within **2 weeks after that period**. Do not
  calculate those legal dates from assumptions; surface the 14 July 2026 filing
  guardrail and have the taxpayer verify correspondence and timing.
- Potential exposure for not requesting, or not requesting on time, is
  **EUR 3,354**. This is not the EUR 469 invited-return filing penalty and is not
  automatic. Keep it conditional and cite `bd_verzuimboete`.
- Keep intent/gross-negligence penalties separate. Do not characterize a missed
  request as intentional without an official determination.

## Belastingrente (tax interest)

- For income tax, belastingrente can apply when the Belastingdienst receives the
  return **on or after 1 May** following the tax year, or when it **deviates from
  the filed return when setting the assessment**. The second ground can apply
  even when the return was filed before 1 May. Therefore, "filed on time" means
  no late-filing penalty exposure; it is not a promise of zero belastingrente.
- For the 2025 return, the interest period normally starts on **1 July 2026**
  when tax is payable and an interest ground applies. It does **not** run until
  the aanslag is paid: the period ends at most 6 weeks after the date on the
  aanslag, and for a return received on or after 1 May the period is capped at
  a maximum of 19 weeks after receipt when the assessment follows the return.
  Paying the aanslag faster does not reduce belastingrente already fixed on
  that assessment.
- Applicable percentages for inkomstenbelasting:
  - **From 1 January 2026: 5%**
  - 1 January 2025 to 31 December 2025: 6.5%
  - 1 January 2024 to 31 December 2024: 7.5%
- If the Belastingdienst grants uitstel, belastingrente is still charged from
  **1 July 2026** (`bd_belastingrente_ib`); the period ends as described above,
  not on payment.
- **Invorderingsrente** is a separate regime from belastingrente. It applies only when the aanslag is paid **after** its betaaltermijn (due date), running from the end of the betaaltermijn until the date of payment. Paying the aanslag by its betaaltermijn avoids invorderingsrente entirely.
- The workpack reports the rate that applies during the period interest will accrue. It does not compute a final rente amount; the Belastingdienst calculates that on the aanslag.

## Developer instruction

When building the workpack for box 1 / overall filing status:

1. Read the filing status from the facts already given or ask the user explicitly: did they file before the deadline, did they get uitstel, or is the return still outstanding?
2. If the return is outstanding and the deadline has passed:
   - Include a "Filing status and late-filing exposure" section at the top of the workpack, before income notes.
   - For `invited`, quote EUR 469 / up to EUR 6,709 only as potential
     exposure and record whether a **herinnering** and **aanmaning** were
     received and whether **the term stated on the aanmaning** expired.
   - For `no_letter_but_mandatory`, ask whether and when an aangifte was
     requested and quote EUR 3,354, the 6-month period, and 2-week grace only as
     potential official exposure. Do not substitute the invited-return
     escalation sequence.
   - Quote the belastingrente percentage applicable to the period after 1 July 2026.
   - List the recommended next steps: submit the prepared return as soon as
     possible, monitor the correspondence relevant to the route, and pay an
     eventual aanslag by its betaaltermijn to avoid invorderingsrente. State
     that any boete remains conditional and that belastingrente already set on
     the assessment is not reduced by paying faster.
3. If uitstel was granted and the granted `uitsteldatum` is **still in the
   future**, note the granted `uitsteldatum` and the rente warning (interest
   still accrues after 1 July 2026 if tax is owed). If the granted
   `uitsteldatum` has **already passed** and the return is still unfiled,
   classify the return as late (expired extension) and apply step 2 above.
4. If the return was filed on time, mark the section "Filing status: on time. No
   late-filing penalty exposure." Do not promise zero belastingrente: flag that
   it can still apply if the Belastingdienst deviates from the filed return, and
   can apply when a no-letter return is received on or after 1 May.

## Common failure

Do not pad the workpack with a rente calculation. The base rate is fixed but the daily accrual depends on the aanslag date, which is unknown at workpack-generation time. Quote the rate, state when it starts, and leave the arithmetic to the Belastingdienst.

Do not advise the user to skip filing because a boete might apply. Filing late is
materially better than not filing. On the invited route, if the return remains
missing after the term stated on the aanmaning, the Belastingdienst may impose
a verzuimboete. A **vergrijpboete** is separate: it applies when the
Belastingdienst establishes intent (opzet), for example deliberately not filing,
or, on a navorderingsaanslag, intent or gross negligence (grove schuld). It does
not follow automatically.

## Official sources

- `bd_annual_deadline_2025` — Wanneer moet mijn aangifte inkomstenbelasting binnen zijn?: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/wanneer-moet-ik-aangifte-doen (rolling page — checked 2026-12-17)
- `bd_annual_filing_obligation_2025` — Moet ik aangifte inkomstenbelasting 2025 doen?: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/moet_ik_aangifte_doen
- `bd_annual_extension_2025` — Kan ik nog uitstel aanvragen voor de belastingaangifte 2025?: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/kan-ik-nog-uitstel-aanvragen-belastingaangifte
- `bd_annual_extension_eligibility_2025` — Uitstel aanvragen voor de belastingaangifte 2025 - hoe doe ik dat?: https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/ik-moet-aangifte-doen-maar-ik-wil-graag-uitstel-kan-dat
- `bd_verzuimboete` — Boete -- verzuimboete bij niet of niet op tijd aangifte: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/boete
- `bd_belastingrente_overview` — Overzicht percentages belastingrente: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente (rolling page — checked 2026-12-17)
- `bd_belastingrente_ib` — Belastingrente betalen bij inkomstenbelasting: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/belastingrente_betalen_bij_inkomstenbelasting (rolling page — checked 2026-12-17)
- `bd_invorderingsrente` — Invorderingsrente: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/invorderingsrente
