# Aangifte inkomstenbelasting — resident field map

## Contents

Personal data and Box 1 · Winst uit onderneming · Eigen woning and Box 2 · Box 3 and dividendbelasting · Deductions and
fiscal partners · Manual steps

Dates and labels below are for 2025. For 2026 apply the changes in
[2026 evidence and entries](evidence-2026.md). Use these IDs in the [workpack](../../nl-tax-shared-resources/reference/workpack.md). Repeat by safe alias. Confirm changed
labels. The taxpayer checks any VIA amounts against sources and corrects or adds only where needed. A blank never means
zero. Use `Resolve Q#` for gaps.

## Personal data and Box 1

Omit portal-prefilled identity rows entirely, even from missing items. The portal handles BSN (burgerservicenummer)
(`personal.bsn`), Naam (`personal.naam`), Adres (`personal.adres`) and Geboortedatum (`personal.geboortedatum`).
The partner link handles BSN partner (`partner.bsn`).

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `personal.fiscaal_partner` | Fiscaal partner | Check | Personal details, confirm status and period |
| `box1.loon` | Loon / fiscaal loon (inkomen uit dienstbetrekking) | Check VIA | Employment, per employer |
| `box1.loonheffing` | Ingehouden loonheffing | Check VIA | Employment, per employer |
| `box1.pensioen` | Pensioen (bruto) | Check VIA | Per paying pension provider |
| `box1.pensioen_loonheffing` | Ingehouden loonheffing op pensioen | Check VIA | Per paying pension provider |
| `box1.uitkeringen` | Uitkeringen (AOW, WW, WIA, etc.) | Check VIA | Per taxable benefit and payer |
| `box1.uitkeringen_loonheffing` | Ingehouden loonheffing op uitkeringen | Check VIA | Per taxable benefit and payer |
| `box1.resultaat_overige_werkzaamheden` | Resultaat uit overige werkzaamheden | Enter | Private return, ordinary ROW only |
| `business.has_onderneming` | Heeft onderneming | Check | Confirm IB business activity |

Keep *verrekende arbeidskorting* for reconciliation only. Keep ROW outside `onderneming.*`. The separate Zvw assessment
belongs in `Calculations and review` only. No annual Zvw entry row.

## Winst uit onderneming

Use the [zakelijke schema](../../nl-tax-shared-resources/knowledge/years/2025/entrepreneur/zakelijke-schema-2025.md) for
detailed rubrieken and subfields. The zakelijk deel is never prefilled and stays in Mijn Belastingdienst, outside Mijn
Belastingdienst Zakelijk. Use a checklist without assuming a screen sequence. Record legal form and any blocked computation
in the decisions, outside portal rows. Apply this inventory to the individual's own enterprise or established share.

### Winst-en-verliesrekening

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `onderneming.wv.netto_omzet` | Netto-omzet | Enter | Turnover net of VAT and discounts |
| `onderneming.wv.voorraadmutatie` | Wijzigingen in voorraden gereed product en onderhanden werk | Enter | Stock or work in progress changed |
| `onderneming.wv.geactiveerde_productie` | Geactiveerde productie voor het eigen bedrijf | Enter | Own production capitalized |
| `onderneming.wv.overige_opbrengsten` | Overige opbrengsten | Enter | Other operating revenue |
| `onderneming.wv.inkoopkosten` | Inkoopkosten en uitbesteed werk | Enter | Purchases or external work |
| `onderneming.wv.personeelskosten` | Personeelskosten | Enter | Staff expenses |
| `onderneming.wv.arbeidsbeloning_partner` | Arbeidsbeloning aan de fiscale partner | Enter | Partner pay reaches the qualifying threshold |
| `onderneming.wv.afschrijvingen` | Afschrijvingen | Enter | Per asset class |
| `onderneming.wv.huisvestingskosten` | Huisvestingskosten | Enter | Qualifying premises costs, test home workspace first |
| `onderneming.wv.auto_transportkosten` | Auto- en transportkosten | Enter | Vehicle costs including business km in private vehicle |
| `onderneming.wv.verkoopkosten` | Verkoopkosten | Enter | Selling expenses |
| `onderneming.wv.andere_kosten` | Andere kosten | Enter | No more specific cost box |
| `onderneming.wv.waardeveranderingen` | Waardeveranderingen | Enter | Substantiated changes, upward revaluation is negative |
| `onderneming.wv.financiele_baten_lasten` | Financiele baten en lasten | Enter | Financial items including gross dividend |
| `onderneming.wv.buitengewone_baten_lasten` | Buitengewone baten en lasten | Enter | Extraordinary items |
| `onderneming.wv.overige_buitengewone_baten` | Overige buitengewone baten | Enter | Including private use below |
| `onderneming.wv.saldo` | Saldo fiscale winstberekening | Check calculation | From the completed P&L |

Check Dutch withholding on gross business dividends. Refer wages included in enterprise revenue and their loonheffing for
manual review. Support depreciation with acquisition or production cost, in-use date, useful life, residual value and asset
classification. Include the business WOZ bodemwaarde for own-use buildings. Refer unsupported revaluations or provisions.

### Balans

Keep **begin boekjaar** and **einde boekjaar** as separate sourced amounts for each applicable rubriek from finalized
jaarstukken. Never copy the prior close into an unknown opening column.

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `onderneming.balans.immateriele_vaste_activa_begin` / `onderneming.balans.immateriele_vaste_activa_eind` | Immateriele vaste activa | Enter | Goodwill or other intangibles |
| `onderneming.balans.materiele_vaste_activa_begin` / `onderneming.balans.materiele_vaste_activa_eind` | Materiele vaste activa | Enter | Buildings, equipment or other tangible assets |
| `onderneming.balans.financiele_vaste_activa_begin` / `onderneming.balans.financiele_vaste_activa_eind` | Financiele vaste activa | Enter | Financial fixed assets |
| `onderneming.balans.voorraden_begin` / `onderneming.balans.voorraden_eind` | Voorraden | Enter | Stock, advances or work in progress |
| `onderneming.balans.vorderingen_begin` / `onderneming.balans.vorderingen_eind` | Vorderingen | Enter | Receivables including VAT |
| `onderneming.balans.effecten_begin` / `onderneming.balans.effecten_eind` | Effecten | Enter | Enterprise securities |
| `onderneming.balans.liquide_middelen_begin` / `onderneming.balans.liquide_middelen_eind` | Liquide middelen | Enter | Business cash or bank accounts |
| `onderneming.balans.ondernemingsvermogen_begin` / `onderneming.balans.ondernemingsvermogen_eind` | Ondernemingsvermogen | Enter | Each business, both capital amounts |
| `onderneming.balans.fiscale_reserves_begin` / `onderneming.balans.fiscale_reserves_eind` | Fiscale reserves (binnen het ondernemingsvermogen) | Enter | Inside equity, per reserve |
| `onderneming.balans.voorzieningen_begin` / `onderneming.balans.voorzieningen_eind` | Voorzieningen | Enter | Per provision |
| `onderneming.balans.langlopende_schulden_begin` / `onderneming.balans.langlopende_schulden_eind` | Langlopende schulden | Enter | Long-term debt |
| `onderneming.balans.kortlopende_schulden_begin` / `onderneming.balans.kortlopende_schulden_eind` | Kortlopende schulden | Enter | Current liabilities including VAT and payroll taxes |

- Specify VAT receivables and debts by current, previous and older years. For trade debtors keep nominal and book values.
  Specify provisions by item, movement and closing book value, reconciling specifications to the total.
- Keep egalisatiereserve, herinvesteringsreserve and oudedagsreserve within Passiva > Ondernemingsvermogen. For a
  partnership use only established proportional reserves. Specify HIR per disposed asset, including description, year,
  remaining gain, depreciation rate and book value at disposal.
- For Financiele vaste activa, Effecten, Liquide middelen and Priveonttrekkingen en -stortingen, subfields are incompletely
  documented. Ask the taxpayer which boxes appear. Leave unclear placement open without inventing fields.

### Vragen and prior-year set-off

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `onderneming.vraag.urencriterium` | Voldeed u aan het urencriterium? | Enter | Entrepreneur's own answer, hours record |
| `onderneming.vraag.verlaagd_urencriterium` | Voldeed u aan het verlaagd-urencriterium? | Enter | Reduced test for disability startup relief |
| `onderneming.vraag.starter_historie` | Startershistorie | Enter | Prior IB status and use of zelfstandigenaftrek |
| `onderneming.vraag.so_verklaring` | S&O-verklaring | Enter | RVO declaration and recognized hours |
| `onderneming.vraag.meewerkende_partner_uren` | Uren meewerkende fiscale partner | Enter | Working partner, confirm hours and pay |
| `onderneming.vraag.investeringen` | Investeringen in bedrijfsmiddelen | Enter | Confirm yes/no, then details per asset |
| `onderneming.verrekening.niet_gerealiseerde_zelfstandigenaftrek` | Te verrekenen niet-gerealiseerde zelfstandigenaftrek | Enter | Prior-year set-off supported by beschikking, confirm placement |

- **Investeringen** — for KIA the taxpayer enters each qualifying investment amount, investment date and description. Keep
  exclusions, minima, in-use dates, payment details, disposals and any desinvesteringsbijtelling traceable.
- **Verrekening** — the taxpayer tracks earlier use and enters the amount settled in 2025. Exact screen placement is
  unestablished. Ask for the live label and keep unknown placement open. Missing beschikking requires review.
- **S&O-aftrek or stakingsaftrek** — ask whether the screen requests an amount or calculates it. Record the taxpayer's
  report (`U`) to resolve that screen for this case only. The staking computation still needs review.

### Priveonttrekkingen en -stortingen

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `onderneming.prive.onttrekkingen` | Priveonttrekkingen | Enter | Withdrawals, never a business expense |
| `onderneming.prive.stortingen` | Privestortingen | Enter | Contributions, separate from withdrawals |
| `onderneming.prive.onttrekking_auto` | Onttrekking privegebruik auto | Enter | Business car, both destinations below |
| `onderneming.prive.onttrekking_woning` | Onttrekking privegebruik woning | Enter | Business property, both destinations below |
| `onderneming.prive.onttrekking_fiets` | Onttrekking privegebruik fiets | Enter | Business bicycle, both destinations below |

Show both destinations once per value.

- Auto, woning and fiets each go to
  **Winst-en-verliesrekening > Buitengewone baten en lasten > Overige buitengewone baten** and
  **Priveonttrekkingen en -stortingen**. Keep car bijtelling out of Auto- en transportkosten.
- HIR used on a purchase (manual review) affects
  **Winst-en-verliesrekening > Buitengewone lasten > Afboeking van de herinvesteringsreserve op gekochte activa** and
  **Balans > Passiva > Ondernemingsvermogen > herinvesteringsreserve**.

### Business checks and readiness

- **Check calculation** — show expected zelfstandigenaftrek, startersaftrek, startersaftrek bij arbeidsongeschiktheid,
  meewerkaftrek from partner hours, total ondernemersaftrek, kleinschaligheidsinvesteringsaftrek (KIA),
  MKB-winstvrijstelling, belastbare winst and tariefsaanpassing without creating manual-entry IDs. Documented KIA and
  partner hours alone never block readiness.
- **Winstberekening** — reconcile capital movements, private movements, Wijzigingen toelaatbare reserves, Niet- of
  gedeeltelijk aftrekbare kosten en lasten and Vrijgestelde winstbestanddelen against Saldo winst-en-verliesrekening
  (eenmanszaak) or Totaal winstaandeel under Kapitaal- en winstaandeel in het samenwerkingsverband. Take signs from the
  screen help. Report mismatches for review without forcing agreement, imposing balance equality or a tolerance.
- For `review_ready` account for all relevant P&L lines, both balance columns, private movements, prior-year set-off and
  entrepreneur questions, including sourced exclusions. Unknown applicability, missing answers or unresolved calculations
  stay open items. Flag `business-section schema review` for unsupported rubrieken or unresolved screens.

## Eigen woning and Box 2

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `eigenwoning.woz_waarde` | WOZ-waarde | Check VIA | Own home, corrected value at 1 January 2024 |
| `eigenwoning.eigenwoningforfait` | Eigenwoningforfait | Check calculation | Qualifying occupancy and WOZ bracket |
| `eigenwoning.hypotheekrente` | Betaalde hypotheekrente | Check VIA | Per qualifying loan |
| `eigenwoning.aftrekbare_kosten` | Aftrekbare kosten eigen woning | Enter | Eligible additional costs itemized without duplicating interest |
| `eigenwoning.eigenwoningschuld` | Eigenwoningschuld (restschuld) | Check VIA | Per loan at 31 December 2025 |

### Aanmerkelijk belang

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box2.has_aanmerkelijk_belang` | Aanmerkelijk belang aanwezig | Check | Confirm interest with partner holdings |
| `box2.reguliere_voordelen_bruto` | Reguliere voordelen bruto | Enter | Gross regular benefits including dividends |
| `box2.kosten_reguliere_voordelen` | Kosten reguliere voordelen | Enter | Direct qualifying expenses |
| `box2.vervreemdingsprijs` | Vervreemdingsprijs | Enter | Disposal, net of sale costs |
| `box2.verkrijgingsprijs` | Verkrijgingsprijs | Enter | Disposal, supported basis |
| `box2.vervreemdingskosten` | Vervreemdingskosten | Evidence only | Reconciling gross to net proceeds only |
| `box2.vervreemdingsvoordeel` | Vervreemdingsvoordeel | Check calculation | Net transfer price less acquisition price |
| `box2.fictief_regulier_voordeel_bv_lening` | Fictief regulier voordeel bovenmatige lening BV | Review | Excess borrowing, sourced amount after manual review |
| `box2.ingehouden_dividendbelasting` | Ingehouden Nederlandse dividendbelasting (Box 2) | Enter | Under Aanmerkelijk belang for Box 2 |
| `box2.te_verrekenen_verlies_ab` | Te verrekenen verlies uit aanmerkelijk belang | Review | Loss decision and verified set-off required |

## Box 3 and dividendbelasting

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box3.banktegoeden` | Banktegoeden op peildatum 1 januari 2025 | Check VIA | Per bank balance, add omitted accounts |
| `box3.overige_bezittingen` | Overige bezittingen op peildatum 1 januari 2025 | Enter | Investments, crypto, property or other assets |
| `box3.groene_beleggingen_spaartegoeden` | Groene beleggingen en groene spaartegoeden | Enter | Identify separately for exemptions |
| `box3.contant_geld` | Contant geld en cadeaubonnen | Enter | Identify separately for exemption |
| `box3.schulden` | Schulden op peildatum 1 januari 2025 | Enter | Per qualifying debt before aggregate threshold |
| `box3.ingehouden_dividendbelasting` | Ingehouden Nederlandse dividendbelasting (Box 3) | Enter | Beleggingen, even without actual-return data |

The taxpayer ticks **Cryptobezittingen** and enters the 1 January market value there. Count it once in overige bezittingen.

Always check Dutch dividend tax under
[Beleggingen](https://www.belastingdienst.nl/data/online_aangifte/ih2025/contextafhankelijkehelp/nlw/invulhulp/bnblbelgrktbuitbel.htm).
Include relevant minor children's investments. Exclude foreign withholding, lijfrente, eigen woning, stamrecht and Box 2.
Partners report the joint amount even filing separately and may allocate where eligible. The taxpayer may round the total
up to whole euros. The
[overview](https://www.belastingdienst.nl/data/online_aangifte/ih2025/contextafhankelijkehelp/nlw/invulhulp/brkingdivomsch.htm)
sums Beleggingen and Aanmerkelijk belang as *te verrekenen belasting*.

### Werkelijk rendement — only when supplied

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `box3.werkelijk_rendement_rente` | Ontvangen rente (werkelijk rendement) | Enter | Actual bank interest |
| `box3.werkelijk_rendement_dividend` | Ontvangen dividend (werkelijk rendement) | Enter | Gross dividends before withholding |
| `box3.werkelijk_rendement_huur` | Huurinkomsten (werkelijk rendement) | Enter | Bare rent |
| `box3.werkelijk_rendement_waardeverandering` | Waardeveranderingen (werkelijk rendement) | Enter | Retained, acquired or sold assets |
| `box3.werkelijk_rendement_box3_schuldrente` | Betaalde rente op box 3-schulden | Enter | Qualifying Box 3 interest paid |
| `box3.werkelijk_rendement_woz_investment_correction` | WOZ-investeringcorrectie | Enter | Qualifying property investment confirmed |

Use the underlying receipts, dates and values requested on screen. Check the portal comparison against the full portfolio.
An explicit decline completes the choice without comparison.

## Deductions and fiscal partners

Keep personal **Uitgaven voor inkomensvoorzieningen** (lijfrente and AOV) separate from divisible
**Persoonsgebonden aftrek** (qualifying maintenance, care costs and gifts).

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `aftrek.lijfrentepremie` | Betaalde lijfrentepremie | Enter | Paid premium within verified room |
| — | AOV-premie | Review | Confirm qualifying personal policy and screen |
| `aftrek.alimentatie` | Betaalde partneralimentatie | Enter | Paid enforceable partner maintenance |
| `aftrek.zorgkosten` | Specifieke zorgkosten | Enter | Eligible costs by category, check threshold and increase |
| `aftrek.giften_anbi` | Giften aan ANBI-instellingen | Enter | Ordinary or periodic gifts with evidence |
| `aftrek.giften_cultureel` | Giften aan culturele instellingen | Enter | Cultural ANBI, check increase without duplicating gifts |

### Fiscaal partnerschap

| Field ID | Dutch label / destination | Action | Applies when |
|---|---|---|---|
| `partner.inkomen` | Inkomen partner | Check VIA | Partner income where shown |
| `partner.verdeling_box3_grondslag` | Verdeling grondslag sparen en beleggen (percentage) | Enter | Joint base, same ratio for actual return |
| `partner.verdeling_box2_inkomen` | Verdeling Box 2 inkomen (percentage) | Enter | Divisible Box 2 income |
| `partner.verdeling_eigenwoning` | Verdeling eigen woning (percentage) | Enter | Net balance after Hillen |
| `partner.verdeling_aftrekposten` | Verdeling persoonsgebonden aftrek | Enter | Per eligible item including prior remainder |

Check explicit `U` choices total exactly 100% per divisible item across both returns, even when filed separately. Keep
personal credits, business profit and reliefs, ROW, lijfrente and AOV with their owner. For eligible partners the net
own-home balance can be divided independently of ownership shares.

## Manual steps

On request after confirmation, refer to the table, flag blockers and give any applicable deadline.

1. You or your authorized representative verify authorization and sign in to
   [Mijn Belastingdienst](https://mijn.belastingdienst.nl/), then select Inkomstenbelasting >
   **Aangifte inkomstenbelasting 2025** (or 2026), including the zakelijk deel for IB.
2. You compare VIA with your sources, correct discrepancies and add missing items. You check both paths for double entries,
   the 1 January balances, actual-return choice, home, deductions, business calculations and credits.
3. You resolve blockers and verify assumptions, allocations and the entire calculated result against your evidence before
   signing. Both partners review and sign a joint return. Each signs their own separate return.
4. You submit the checked return and save or print the dated confirmation.
