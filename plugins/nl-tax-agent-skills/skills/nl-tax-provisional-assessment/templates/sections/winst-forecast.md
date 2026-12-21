## Winst uit onderneming forecast

[Repeat or reference the sourced `onderneming.geschatte_winst` forecast above.
If not applicable, state that explicitly. Preserve manual review and do not
include annual deduction or final-tax calculations.]

Definition confirmed with the taxpayer before the amount was recorded: the winst
expected as ondernemer in {year}, **before** the ondernemersaftrek and **before**
the MKB-winstvrijstelling, excluding the btw payable and the btw reclaimable,
with a minus sign for an expected loss. It is the only business figure the {year}
form asks for; the Belastingdienst applies the ondernemersaftrek and the
MKB-winstvrijstelling itself. Every {year} business figure is read from
`../../../nl-tax-shared-resources/knowledge/years/{year}/provisional/winst-provisional-{year}.md`.

### Rollover check

| Item | Value | Src |
|------|-------|-----|
| {year} voorlopige aanslag extended automatically or opened pre-filled | [yes / no / unknown] | [F/U/?] |
| Year whose figures the current {year} voorlopige aanslag rests on | [year / unknown] | [F/U/?] |
| Profit estimate the current {year} voorlopige aanslag uses | EUR [amount / unknown] (from-baseline) | [F/U/B/?] |
| Still the taxpayer's own best estimate for {year} | [yes / no / unknown] | [F/U/?] |
| Reasoning still uses an earlier year's zelfstandigenaftrek | [yes / no / unknown] | [F/U/?] |
| Finding | [carried-over zelfstandigenaftrek above the {year} amount in the {year} profit note / no rollover issue found / unresolved] | C:review |

[Use the applicable profit and change notes. Flag outdated assumptions in
the taxpayer's estimate and verify any late change against the actual baseline.
Keep unknowns open. Avoid inferring which deduction the authority applied.]

### Zvw companion -- separate voorlopige aanslag Zorgverzekeringswet

[Required whenever there is winst uit onderneming or income from work performed
outside employment. Otherwise state "N/A -- no winst uit onderneming or income
from work outside employment reported."]

| Item | Value | Src |
|------|-------|-----|
| Voorlopige aanslag Zorgverzekeringswet {year} received | [yes / no / unknown] | [F/U/?] |
| Income estimate that voorlopige aanslag Zvw uses | EUR [amount / unknown] (from-baseline) | [F/U/B/?] |
| Still matches the taxpayer's own {year} expectation | [yes / no / unknown] | [F/U/?] |
| Handling | separate aanslag, separate change route -- manual review | C:review |

You (the taxpayer) receive two aanslagen: one for the inkomstenbelasting/premie
volksverzekeringen and a separate one for the bijdrage Zorgverzekeringswet. At
this stage there can be two voorlopige aanslagen, with separate change routes.
Whether a change to the income-tax voorlopige aanslag is coupled to the Zvw
assessment is not established in the reviewed sources. You therefore check the
Zvw assessment separately, and this workpack records what you find.

- [ ] You (the taxpayer) also check your voorlopige aanslag Zorgverzekeringswet
  {year} in Mijn Belastingdienst and change it through its own route if its
  estimate is no longer right.

The Zvw base is the belastbare winst -- a different figure from
`onderneming.geschatte_winst`, which is taken before the ondernemersaftrek and
the MKB-winstvrijstelling. The bijdrage is not deductible and is never
subtracted from the profit estimate. This section reports the Zvw alongside the
income-tax dataset and never inside it: no bijdrage amount, no Zvw row in the
income-tax form, and no Zvw instalment, deadline, payment, or refund timing.
Percentages and the maximumbijdrage-inkomen are read from
`../../../nl-tax-shared-resources/knowledge/years/{year}/provisional/zvw-provisional-{year}.md`; the
Belastingdienst calculates the bijdrage.

The income-tax field map contains no Zvw field or value: no Zvw `field_id`,
label, note, amount, baseline, estimate, or manual-entry row.

### Estimated tax credits

| Credit area                           | Handling | Src |
|---------------------------------------|----------|-----|
| Algemene heffingskorting              | [portal estimate / source-backed estimate / manual review] | [C/F/U/A/?] |
| Arbeidskorting                        | [portal estimate / source-backed estimate / manual review] | [C/F/U/A/?] |
| IACK                                  | [manual review unless exact reviewed sources and required facts are present] | [F/U/A/?] |
| Ouderenkorting                        | [manual review unless exact reviewed sources and required facts are present] | [F/U/A/?] |
| Alleenstaandeouderenkorting           | [manual review of entitlement to an AOW pension for a single person; never infer from single-parent status or children] | [F/U/A/?] |
| Jonggehandicaptenkorting              | [manual review unless exact reviewed sources and required facts are present] | [F/U/A/?] |

Do not show calculated credit amounts unless exact reviewed sources are registered and all required taxpayer facts are available.
