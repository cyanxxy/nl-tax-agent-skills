# M-biljet 2025 — paper-form field reference

**Contents**

Voorblad and residence periods · Boxes 1–3 · Deductions and credits · Insurance · Paper-form limits

Source: the official paper form *Aangifte Inkomstenbelasting, Premie
volksverzekeringen, Inkomensafhankelijke bijdrage Zvw 2025* — **M-biljet**
(form code printed on the last page: `IB 326 - 2Z51PL`; 76 PDF pages: cover,
instructions, voorblad and aangiftebladen 1–36). It is the file
`Servicedocumenten/M-biljet 2025.pdf` in the Belastingdienst ODB package
"IHZ VPB Aangifte Biljetten 2025", version v07 (dated 01-05-2026; still the
newest 2025 version on odb.belastingdienst.nl on 16 December 2026):
<https://odb.belastingdienst.nl/wp-content/uploads/2026/05/IHZ-VPB-Biljetten-2025-v07.zip>.
The separate jaarstukkenbladen booklet for ondernemers
(`M-biljet 2025 Jaarstukken.pdf`) is not covered here.

Verification basis: this table was built from that official paper form in
October 2026 and re-checked against it by the agent on 16 and 17 December
2026: every row's printed label was compared with the text of the PDF, every
question and lettered sub-question printed on the form was matched to a row
(and every row to a printed question), each row's Kind was compared with the
box printed beside it, and the line counts under Paper-form limits were
counted on the form, using a rendered page where boxes carry no printed text.
No human or tax professional reviewed it.

Question numbers and labels follow the paper form exactly. Printed constants
(fixed amounts, percentages, thresholds) are form label text for matching
only; the knowledge notes and the official form control any rate or threshold.
The online M screens are not public, so every online label, screen order and
pre-fill is a **manual review item**: never present a paper label below as a
portal label.

Field IDs are `international.m2025.q<number><letter>` (lowercase, e.g.
`international.m2025.q5b`). Column suffixes: `.loonheffing`, `.loon`, `.bp`
(binnenlandse periode), `.bup` (buitenlandse periode), `.nl`, `.wereld`,
`.begin`, `.eind`, and `.line1`..`.lineN` for repeated lines (e.g.
`international.m2025.q5a.line1.loon`). Where the form prints a column or box
those suffixes do not name, this file uses these additional segments (all match
`[a-z][a-z0-9_]*`): `.uitkering`, `.afkoopsom`, `.landcode`, `.periode`,
`.waarde`, `.saldo`, `.rente`, `.omschrijving`, `.soort`, `.tarief`,
`.inkomsten`, `.bronbelasting`, `.aantal`, `.ewp`, `.bedrag`,
`.waarde_bezittingen`, `.rendement_bezittingen`, `.waarde_schulden`,
`.rendement_schulden`; `.stap1`..`.stapN` for the tick boxes of a printed
decision schema (in printed order); `.a`..`.s` for lettered rubrieken (A–S)
inside one question; `.box1`, `.box2_voordeel`, `.box2_waarde`, `.box3_waarde`
for 91e; `q70.s` / `q72.s` for the unlettered carry-over box S at the top of
the vervolgblad; `q95.totaal_box1` / `q95.totaal_box2` for the two unnumbered
95 total lines; `voorblad.landcode_woonland` for the one non-personal voorblad
box.

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". "[…]" describes a box that has no printed label of its own
(e.g. an unlabelled total line). A label part in parentheses such as
"(regel 1)", "(linkerkolom)" or "(Op aankoopdatum)" names the printed line,
column or sub-heading the box stands under. In the two-column worksheets (70a,
72a) the first row carries the printed column headers; the rows after it repeat
them as the short tags "— belast in Nederland" and "— wereldinkomen". "(±)"
means the form says *Zet een minteken voor het bedrag als dit negatief is* (or
similar). Kind is one of `amount`, `date`, `count`, `percentage`, `code`,
`tick`, `text`, `calculated`, `worksheet` or `personal`; `text` is a short
write-in description box (a kind of income, asset or share, never a name).
Kind `personal` rows carry field_id "—": they are entered by the taxpayer
directly and never collected or mapped. "Review:" marks a printed
cross-reference or label that looks wrong; map by label.

## Voorblad

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| — | Voorblad | Voorletter(s) en naam | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Straat en huisnummer | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Burgerservicenummer | Entered by the taxpayer directly; never collected | personal |
| international.m2025.voorblad.landcode_woonland | Voorblad | Landcode van uw woonland | 3-letter landcode of the current country of residence | code |
| — | Voorblad | Geboortedatum | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Telefoonnummer | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Ondertekening — Datum / Uw handtekening | Taxpayer dates and signs; never collected (human-only signing) | personal |
| — | Voorblad | Ondertekening fiscale partner — Handtekening fiscale partner | Partner signs; never collected | personal |
| — | Voorblad | Beconnummer belastingconsulent | Entered by the adviser directly; never collected | personal |
| — | Elk aangifteblad | Burgerservicenummer en naam (kopregel van elk losgescheurd formulierblad) | Entered by the taxpayer directly; never collected | personal |

## Persoonlijke situatie (vragen 1–4)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q1a | 1a | Emigratiedatum | Emigration date in 2025 (a residence fact, not a birth date) | date |
| international.m2025.q1b | 1b | Immigratiedatum | Immigration date in 2025 | date |
| international.m2025.q1c.line1.landcode | 1c | In welk(e) land(en) buiten Nederland woonde u in 2025? Vermeld de landcode en periode. — Landcode | Landcode, regel 1 | code |
| international.m2025.q1c.line1.periode | 1c | Periode | dd-mm-2025 t/m dd-mm-2025, regel 1 | date |
| international.m2025.q1c.line2.landcode | 1c | Landcode | Landcode, regel 2 | code |
| international.m2025.q1c.line2.periode | 1c | Periode | Period, regel 2 | date |
| international.m2025.q1d | 1d | Wat is uw nationaliteit? Vermeld de landcode. | Landcode nationaliteit | code |
| international.m2025.q1e.stap1 | 1e | Was u in 2025 in Nederland verplicht verzekerd voor de volksverzekeringen (AOW, Anw en Wlz) en de Zorgverzekeringswet? | Tick Ja or Nee (Nee → 1j) | tick |
| international.m2025.q1e.stap2 | 1e | Geldt uw verzekeringsplicht voor heel 2025 voor alle volksverzekeringen (AOW, Anw en Wlz) en de Zorgverzekeringswet? | Tick Ja (→ 1j) or Nee (→ 1f) | tick |
| international.m2025.q1f | 1f | Was u heel 2025 niet in Nederland verzekerd voor de AOW en de Anw? Kruis dan het hokje aan. | Tick if applicable | tick |
| international.m2025.q1g | 1g | Vul de periode in waarin u verplicht verzekerd was voor de AOW en de Anw. | Insurance period | date |
| international.m2025.q1h | 1h | Was u heel 2025 niet in Nederland verzekerd voor de Wlz en de Zorgverzekeringswet? Kruis dan het hokje aan. | Tick if applicable | tick |
| international.m2025.q1i | 1i | Vul de periode in waarin u verplicht verzekerd was voor de Wlz en de Zorgverzekeringswet | Insurance period | date |
| international.m2025.q1j.stap1 | 1j | Had u in 2025 in de de buitenlandse periode inkomsten uit Nederland of bezittingen in Nederland? | Tick Ja or Nee | tick |
| international.m2025.q1j.stap2 | 1j | Woonde u in 2025 in de Europese Unie (EU), IJsland, Liechtenstein of Noorwegen of in Zwitserland? Of op Bonaire, Saba of Sint Eustatius? | Tick Ja or Nee | tick |
| international.m2025.q1j.stap3 | 1j | Voldeed u in 2025 aan de voorwaarden om kwalificerend buitenlands belastingplichtige te zijn? | Tick Ja or Nee | tick |
| international.m2025.q1j.stap4 | 1j | Woonde u in 2025 in Suriname of op Aruba? | Tick Ja or Nee | tick |
| international.m2025.q1j.stap5 | 1j | Woonde u in 2025 in België en had u in Nederland belast inkomen? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap1 | 2a | Had u in 2025 een echtgenoot of huisgenoot? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap2 | 2a | Waren u en uw echtgenoot of huisgenoot in 2025 beiden kwalificerend buitenlands belastingplichtige? Of … Of woonde uw echtgenoot heel 2025 in Nederland en voldoet u zelf aan 1 van de hiervoor gestelde vragen? | Tick Ja or Nee (Nee → 2c) | tick |
| international.m2025.q2a.stap3 | 2a | Was u heel 2025 getrouwd? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap4 | 2a | Was u een deel van 2025 getrouwd? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap5 | 2a | Stond u heel 2025 samen op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap6 | 2a | Voldeed u in 2025 samen met een huisgenoot aan 1 of meer van de volgende voorwaarden? … | Tick Ja or Nee | tick |
| international.m2025.q2a.stap7 | 2a | Stond u heel 2025 met deze persoon op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.m2025.q2a.stap8 | 2a | Stond u een deel van 2025 met deze persoon op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.m2025.q2b | 2b | Kiest u er samen voor om heel 2025 elkaars fiscale partners te zijn? | Tick Ja or Nee | tick |
| international.m2025.q2c.stap1 | 2c | Was u in 2025 in de binnenlandse periode getrouwd? | Tick Ja or Nee | tick |
| international.m2025.q2c.stap2 | 2c | Woonde u samen met een ongetrouwd persoon en voldeed u in 2025 in de binnenlandse periode aan 1 of meer van de volgende voorwaarden? … | Tick Ja or Nee | tick |
| international.m2025.q2c.stap3 | 2c | U had in 2025 in de binnenlandse periode een fiscale partner. Begon en eindigde voor u beiden de periode van binnenlandse belastingplicht gelijktijdig? | Tick Ja or Nee | tick |
| international.m2025.q2c.stap4 | 2c | Stond u in 2025 in de binnenlandse periode met deze persoon op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| — | 3a | Voorletter(s) en naam fiscale partner | Entered by the taxpayer directly; never collected | personal |
| — | 3b | Geboortedatum fiscale partner | Entered by the taxpayer directly; never collected | personal |
| — | 3b | Burgerservicenummer fiscale partner | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q3c | 3c | Woonde uw fiscale partner in 2025 in een ander land dan u? Vermeld dan de code van het woonland. | Partner's landcode if different | code |
| international.m2025.q3d | 3d | Is er een verzoek tot echtscheiding of scheiding van tafel en bed ingediend? Vul dan hier de datum in waarop dit verzoek is ingediend. | Filing date | date |
| international.m2025.q4a | 4a | Binnenlandse periode in 2025 | dd-mm-2025 t/m dd-mm-2025 per toelichting bij vraag 4a | date |
| international.m2025.q4b.bp | 4b | Aantal (volle) maanden in 2025, op basis van uw emigratie- of immigratiedatum — Binnenlandse periode in 2025 | Full months | count |
| international.m2025.q4b.bup | 4b | Aantal (volle) maanden … — Buitenlandse periode in 2025 | Full months; 0 if 1j stap1 was Nee | count |

## Box 1 — Loon, uitkeringen, reisaftrek en overig werk (vragen 5–13)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| — | 5a | Naam van uw werkgever(s) | Entered by the taxpayer directly; never collected (workpack uses neutral labels such as "werkgever 1") | personal |
| international.m2025.q5a.line1.loonheffing | 5a | Ingehouden loonheffing (regel 1) | Employer 1 | amount |
| international.m2025.q5a.line1.loon | 5a | Loon (regel 1) | Employer 1 | amount |
| international.m2025.q5a.line2.loonheffing | 5a | Ingehouden loonheffing (regel 2) | Employer 2 | amount |
| international.m2025.q5a.line2.loon | 5a | Loon (regel 2) | Employer 2 | amount |
| international.m2025.q5a.line3.loonheffing | 5a | Ingehouden loonheffing (regel 3) | Employer 3 | amount |
| international.m2025.q5a.line3.loon | 5a | Loon (regel 3) | Employer 3 | amount |
| international.m2025.q5a.line4.loonheffing | 5a | Ingehouden loonheffing (regel 4) | Employer 4 | amount |
| international.m2025.q5a.line4.loon | 5a | Loon (regel 4) | Employer 4 | amount |
| international.m2025.q5a.line5.loonheffing | 5a | Ingehouden loonheffing (regel 5) | Employer 5 | amount |
| international.m2025.q5a.line5.loon | 5a | Loon (regel 5) | Employer 5 | amount |
| international.m2025.q5a.loonheffing | 5a | [totaalregel Ingehouden loonheffing] | Sum of lines 1–5 | calculated |
| international.m2025.q5a.loon | 5a | 5a — Loon, ziektewetuitkeringen en andere inkomsten uit loondienst die onder de loonheffing vielen. | Sum of lines 1–5 | calculated |
| international.m2025.q5b | 5b | Loon over de binnenlandse periode | Split of 5a | amount |
| international.m2025.q5c | 5c | Loon over de buitenlandse periode | Split of 5a | amount |
| international.m2025.q5d | 5d | Fooien en andere inkomsten uit loondienst die niet onder de loonheffing vielen. | Amount (overig werk goes to vraag 11) | amount |
| international.m2025.q5e | 5e | Fooien en andere inkomsten over de binnenlandse periode | Split of 5d | amount |
| international.m2025.q5f | 5f | Fooien en andere inkomsten over de buitenlandse periode | Split of 5d | amount |
| — | 6a | Naam van de uitkeringsinstantie(s) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q6a.line1.loonheffing | 6a | Ingehouden loonheffing (regel 1) | Instantie 1 | amount |
| international.m2025.q6a.line1.uitkering | 6a | Pensioen of uitkering (regel 1) | Instantie 1 | amount |
| international.m2025.q6a.line2.loonheffing | 6a | Ingehouden loonheffing (regel 2) | Instantie 2 | amount |
| international.m2025.q6a.line2.uitkering | 6a | Pensioen of uitkering (regel 2) | Instantie 2 | amount |
| international.m2025.q6a.line3.loonheffing | 6a | Ingehouden loonheffing (regel 3) | Instantie 3 | amount |
| international.m2025.q6a.line3.uitkering | 6a | Pensioen of uitkering (regel 3) | Instantie 3 | amount |
| international.m2025.q6a.line4.loonheffing | 6a | Ingehouden loonheffing (regel 4) | Instantie 4 | amount |
| international.m2025.q6a.line4.uitkering | 6a | Pensioen of uitkering (regel 4) | Instantie 4 | amount |
| international.m2025.q6a.line5.loonheffing | 6a | Ingehouden loonheffing (regel 5) | Instantie 5 | amount |
| international.m2025.q6a.line5.uitkering | 6a | Pensioen of uitkering (regel 5) | Instantie 5 | amount |
| international.m2025.q6a.loonheffing | 6a | [totaalregel Ingehouden loonheffing] | Sum of lines 1–5 | calculated |
| international.m2025.q6a.uitkering | 6a | 6a — AOW, pensioen, lijfrente en andere uitkeringen en afkoopsommen die onder de loonheffing vielen | Sum of lines 1–5 | calculated |
| international.m2025.q6b | 6b | Pensioen en uitkeringen over de binnenlandse periode | Split of 6a | amount |
| international.m2025.q6c | 6c | Pensioen en uitkeringen over de buitenlandse periode | Split of 6a | amount |
| — | 6d | Naam van de uitkeringsinstantie(s)/ verzekeraar lijfrente | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q6d.line1.loonheffing | 6d | Ingehouden loonheffing (regel 1) | Line 1 | amount |
| international.m2025.q6d.line1.afkoopsom | 6d | Afkoopsommen lijfrente (regel 1) | Line 1; also vraag 94 | amount |
| international.m2025.q6d.line2.loonheffing | 6d | Ingehouden loonheffing (regel 2) | Line 2 | amount |
| international.m2025.q6d.line2.afkoopsom | 6d | Afkoopsommen lijfrente (regel 2) | Line 2 | amount |
| international.m2025.q6d.loonheffing | 6d | [totaalregel Ingehouden loonheffing] | Sum of lines 1–2 | calculated |
| international.m2025.q6d.afkoopsom | 6d | 6d — Afkoopsommen lijfrente waarover u revisierente moet betalen. | Sum of lines 1–2 | calculated |
| international.m2025.q6e | 6e | Afkoopsommen lijfrente over de binnenlandse periode | Split of 6d | amount |
| international.m2025.q6f | 6f | Afkoopsommen lijfrente over de buitenlandse periode | Split of 6d | amount |
| — | 7a | Naam van de organisatie | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q7a | 7a | Vrijgestelde inkomsten uit loondienst als werknemer bij een internationale organisatie — Vrijgesteld loon | Amount; maybe also vraag 100c | amount |
| — | 7b | Naam van de organisatie | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q7b | 7b | Vrijgesteld pensioen van de Europese Unie — Vrijgesteld pensioen | Amount | amount |
| — | 8a | Naam en adres van uw werkgever(s) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q8a.line1.loon | 8a | Loon (regel 1) | Binnenlandse periode only | amount |
| international.m2025.q8a.line2.loon | 8a | Loon (regel 2) | Binnenlandse periode only | amount |
| international.m2025.q8a | 8a | 8a — Inkomsten uit loondienst buiten Nederland. | Sum of lines 1–2 | calculated |
| — | 9a | Naam en adres van de uitkeringsinstantie(s) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q9a.line1.uitkering | 9a | Pensioen of uitkering (regel 1) | Binnenlandse periode only | amount |
| international.m2025.q9a.line2.uitkering | 9a | Pensioen of uitkering (regel 2) | Binnenlandse periode only | amount |
| international.m2025.q9a | 9a | 9a — Uitkeringen buiten Nederland, zoals pensioen, invaliditeitsuitkeringen, werkloosheidsuitkeringen of overheidsuitkeringen | Sum of lines 1–2 | calculated |
| international.m2025.q10a | 10a | Reisaftrek openbaar vervoer. Neem over uit de rekenhulp in de toelichting bij vraag 10. | From rekenhulp 10 | worksheet |
| international.m2025.q10b | 10b | Vergoedingen van uw werkgever voor het openbaar vervoer. Neem over uit de rekenhulp in de toelichting bij vraag 10. | From rekenhulp 10 | worksheet |
| international.m2025.q10c | 10c | Trek af: 10a min 10b. Totaal reisaftrek openbaar vervoer. Vul 0 in als de uitkomst negatief is. | As printed; minimum 0 | calculated |
| international.m2025.q10d | 10d | Reisaftrek over de binnenlandse periode | Split of 10c | amount |
| international.m2025.q10e | 10e | Reisaftrek over de buitenlandse periode | Split of 10c | amount |
| international.m2025.q11a | 11a | Opbrengsten uit overig werk | Amount | amount |
| international.m2025.q11b | 11b | Aftrekbare kosten en lasten | Amount | amount |
| international.m2025.q11c | 11c | Trek af: 11a min 11b. Resultaat uit overig werk. | As printed (±) | calculated |
| international.m2025.q11d | 11d | Resultaat uit overig werk over de binnenlandse periode | Split of 11c (±) | amount |
| international.m2025.q11e | 11e | Resultaat uit overig werk over de buitenlandse periode | Split of 11c (±) | amount |
| international.m2025.q11f | 11f | Nederlandse loonheffing die is ingehouden op de bij vraag 11a vermelde opbrengsten die onder de artiesten- of beroepssportersregeling vielen | Amount | amount |
| international.m2025.q12a | 12a | Opbrengsten uit het beschikbaar stellen van bezittingen | Amount | amount |
| international.m2025.q12b | 12b | Aftrekbare kosten en lasten | Amount | amount |
| international.m2025.q12c | 12c | Vrijstelling | Amount | amount |
| international.m2025.q12d | 12d | Trek af: 12a min 12b min 12c. Resultaat uit het beschikbaar stellen van bezittingen. | As printed (±) | calculated |
| international.m2025.q12e | 12e | Resultaat uit het beschikbaar stellen van bezittingen over de binnenlandse periode | Split of 12d (±) | amount |
| international.m2025.q12f | 12f | Resultaat uit het beschikbaar stellen van bezittingen over de buitenlandse periode | Split of 12d (±) | amount |
| international.m2025.q13a.begin | 13a | Totale waarde onroerende zaken — Boekwaarde op 1 januari 2025 of waarde op de startdatum in 2025 | Not the eigen woning (hoofdverblijf) | amount |
| international.m2025.q13a.eind | 13a | Totale waarde onroerende zaken — Boekwaarde op 31 december 2025 of waarde op de stakingsdatum in 2025 | End value | amount |
| international.m2025.q13b.begin | 13b | Totale waarde overige bezittingen — begin (Alleen invullen als de totale waarde minimaal € 2.500 was.) | Begin value | amount |
| international.m2025.q13b.eind | 13b | Totale waarde overige bezittingen — eind | End value | amount |
| international.m2025.q13c.begin | 13c | Totale waarde schulden — begin (Alleen invullen als de totale waarde minimaal € 2.500 was.) | Begin value | amount |
| international.m2025.q13c.eind | 13c | Totale waarde schulden — eind | End value | amount |
| international.m2025.q13d | 13d | Hebt u de activiteiten, zoals freelancewerkzaamheden, in 2025 in de binnenlandse periode doorgeschoven of (gedeeltelijk) gestaakt? Kruis dan het hokje aan. | Tick | tick |
| international.m2025.q13e | 13e | Hebt u de activiteiten, zoals freelancewerkzaamheden, in 2025 in de buitenlandse periode doorgeschoven of (gedeeltelijk) gestaakt? Kruis dan het hokje aan. | Tick | tick |

## Box 1 — Winst uit onderneming (vragen 14–23)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q14a | 14a | Bosbouwvrijstelling en landbouwvrijstelling | Binnenlandse periode: winst in en buiten NL; buitenlandse periode: winst in of vanuit NL | amount |
| international.m2025.q14b | 14b | Kwijtscheldingswinstvrijstelling | Amount | amount |
| international.m2025.q14c | 14c | Overige vrijgestelde winstbestanddelen | Amount | amount |
| international.m2025.q14d | 14d | Tel op: 14a t/m 14c. Saldo vrijgestelde winstbestanddelen | As printed | calculated |
| international.m2025.q15a | 15a | Kosten en lasten die niet of gedeeltelijk niet aftrekbaar zijn. Licht toe in de jaarstukken. | Amount | amount |
| international.m2025.q16a | 16a | Winst uit zeescheepvaart jaarrekening | Amount | amount |
| international.m2025.q16b | 16b | Winst uit zeescheepvaart volgens de tonnageregeling. Licht toe in de jaarstukken. | Amount | amount |
| international.m2025.q16c | 16c | Trek af: 16a min 16b. Verschil winst uit zeescheepvaart en winst naar tonnage | As printed (±) | calculated |
| international.m2025.q17a | 17a | Investeringsaftrek Nederland, Aruba, Curaçao of Sint Maarten | Amount | amount |
| international.m2025.q17b | 17b | Desinvesteringsbijtelling | Amount | amount |
| international.m2025.q17c | 17c | Bereken: 17a min 17b. Totaal investeringsregelingen. | As printed (±) | calculated |
| international.m2025.q18a | 18a | Afname egalisatiereserve | Amount | amount |
| international.m2025.q18b | 18b | Afname herinvesteringsreserve | Amount | amount |
| international.m2025.q18c | 18c | Afname oudedagsreserve | Amount | amount |
| international.m2025.q18d | 18d | Tel op: 18a t/m 18c. Totaal afnames | As printed | calculated |
| international.m2025.q18e | 18e | Toevoeging egalisatiereserve | Amount | amount |
| international.m2025.q18f | 18f | Toevoeging herinvesteringsreserve | Amount | amount |
| international.m2025.q18g | 18g | Tel op: 18e plus 18f. Totaal toevoegingen | As printed | calculated |
| international.m2025.q18h | 18h | Trek af: 18d min 18g. Saldo wijzigingen toelaatbare reserves. | As printed (±) | calculated |
| international.m2025.q19a | 19a | Ondernemingsvermogen op het einde van het boekjaar. Neem over uit de jaarstukken. | From the jaarstukken (±) | amount |
| international.m2025.q19b | 19b | Privéonttrekkingen. Licht toe in de jaarstukken. | Amount (±) | amount |
| international.m2025.q19c | 19c | Tel op: 19a plus 19b. | As printed | calculated |
| international.m2025.q19d | 19d | Ondernemingsvermogen aan het begin van het boekjaar. | Amount (±); explain any difference in the jaarstukken | amount |
| international.m2025.q19e | 19e | Privéstortingen | Amount (±) | amount |
| international.m2025.q19f | 19f | Tel op: 19d plus 19e. | As printed | calculated |
| international.m2025.q19g | 19g | Trek af: 19c min 19f. Saldo fiscale winstberekening | As printed (±) | calculated |
| international.m2025.q20a | 20a | Winst uit medegerechtigdheid. | Amount (±) | amount |
| international.m2025.q20b | 20b | Bijtelling maximumverliesbepaling dit jaar. Neem over uit de jaarstukken. | From the jaarstukken | amount |
| international.m2025.q20c | 20c | Bijtelling maximumverliesbepaling vorig jaar | Amount | amount |
| international.m2025.q21a | 21a | Bereken: 19g-14d+15a-16c-17c+18h-20a+20b-20c. Winst voor ondernemersaftrek. | As printed (±) | calculated |
| international.m2025.q22a | 22a | Zelfstandigenaftrek | Amount per knowledge pack conditions | amount |
| international.m2025.q22b | 22b | Startersaftrek | Amount | amount |
| international.m2025.q22c | 22c | Niet-gerealiseerde zelfstandigenaftrek over 2025 | Amount | amount |
| international.m2025.q22d | 22d | In aanmerking te nemen niet-gerealiseerde zelfstandigenaftrek over vorige jaren | Amount | amount |
| international.m2025.q22e | 22e | Bereken: 22a plus 22b min 22c plus 22d. Gerealiseerde zelfstandigenaftrek | As printed | calculated |
| international.m2025.q22f | 22f | Aftrek speur- en ontwikkelingswerk | Amount | amount |
| international.m2025.q22g | 22g | Meewerkaftrek | Amount | amount |
| international.m2025.q22h | 22h | Startersaftrek bij arbeidsongeschiktheid | Amount | amount |
| international.m2025.q22i | 22i | Stakingsaftrek | Amount | amount |
| international.m2025.q22j | 22j | Tel op: 22e t/m 22i. Totaal ondernemersaftrek | As printed | calculated |
| international.m2025.q23a | 23a | Bereken: 12,70% van (21a min 22j). Mkb-winstvrijstelling | As printed | calculated |
| international.m2025.q23b | 23b | Bereken: 20a plus 21a min 22j min 23a. Belastbare winst uit onderneming | As printed | calculated |
| international.m2025.q23c | 23c | Belastbare winst binnenlandse periode | Split of 23b | amount |
| international.m2025.q23d | 23d | Belastbare winst buitenlandse periode | Split of 23b | amount |
| international.m2025.q23e | 23e | Ingehouden loonheffing voor in de winst begrepen loon | Amount (verrekende arbeidskorting goes to 101a) | amount |

## Box 1 — Alimentatie, periodieke uitkeringen en negatieve aftrekposten (vragen 24–28)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q24a | 24a | Ontvangen partneralimentatie en afkoopsommen daarvan | Binnenlandse periode only, uit NL en buiten NL | amount |
| international.m2025.q24b | 24b | Aftrekbare kosten | Amount | amount |
| international.m2025.q24c | 24c | Trek af: 24a min 24b. Ontvangen partneralimentatie en afkoopsommen daarvan | As printed (±) | calculated |
| international.m2025.q25a | 25a | Periodieke overheidsbijdragen voor een woning waarvan u eigenaar was | Amount | amount |
| international.m2025.q25b | 25b | Overige periodieke uitkeringen en verstrekkingen waarop geen loonheffing is ingehouden zoals studietoelagen en uitkeringen in verband met invaliditeit, ziekte of een ongeval, afkoopsommen daarvan en lijfrente-uitkeringen | Amount | amount |
| international.m2025.q25c | 25c | Tel op: 25a plus 25b. Totaal periodieke uitkeringen | As printed | calculated |
| international.m2025.q25d | 25d | Aftrekbare kosten. | Per toelichting bij vraag 25d | amount |
| international.m2025.q25e | 25e | Trek af: 25c min 25d. Periodieke uitkeringen en afkoopsommen daarvan | As printed (±) | calculated |
| international.m2025.q25f | 25f | Periodieke uitkeringen en afkoopsommen daarvan over de binnenlandse periode | Split of 25e | amount |
| international.m2025.q25g | 25g | Periodieke uitkeringen en afkoopsommen daarvan over de buitenlandse periode | Split of 25e | amount |
| international.m2025.q26a | 26a | Het belastbaar deel van een uitkering uit een bredeherwaarderingskapitaalverzekering | Binnenlandse periode | amount |
| international.m2025.q26b | 26b | Verzoekt u om de helft van een uitkering uit uw kapitaalverzekering over te dragen aan uw fiscale partner? Kruis dan het hokje aan. | Tick if requested | tick |
| international.m2025.q26c | 26c | Verzoekt uw fiscale partner om de helft van een uitkering uit zijn kapitaalverzekering aan u over te dragen? Kruis dan het hokje aan. | Tick if requested | tick |
| international.m2025.q26d | 26d | Maakte u bij vraag 26a gebruik van een vrijstelling voor een uitkering uit een bredeherwaarderingskapitaalverzekering? Vul dan de in 2025 gebruikte vrijstelling in, ook als de uitkering geheel was vrijgesteld. | Exemption used | amount |
| international.m2025.q27a | 27a | Terugontvangen bedrag of vergoeding voor een bedrag dat eerder is afgetrokken | Whole 2025, in en buiten NL | amount |
| international.m2025.q27b | 27b | Negatieve persoonsgebonden aftrek over de binnenlandse periode | Split of 27a | amount |
| international.m2025.q27c | 27c | Negatieve persoonsgebonden aftrek over de buitenlandse periode | Split of 27a | amount |
| international.m2025.q28a | 28a | Afkoopsommen van lijfrenten die niet onder de loonheffing vielen en andere negatieve uitgaven voor inkomensvoorzieningen. | Amount; probably also vraag 94 | amount |
| international.m2025.q28b | 28b | Teruggekregen premies voor een lijfrente of een arbeidsongeschiktheidsverzekering die eerder zijn afgetrokken | Amount | amount |
| international.m2025.q28c | 28c | Tel op: 28a plus 28b. Negatieve uitgaven voor inkomensvoorzieningen | As printed | calculated |
| international.m2025.q28d | 28d | Afkoopsommen lijfrente die niet onder de loonheffing vielen en terugontvangen premies en dergelijke over de binnenlandse periode | Split of 28c | amount |
| international.m2025.q28e | 28e | Afkoopsommen lijfrente die niet onder de loonheffing vielen en terugontvangen premies en dergelijke over de buitenlandse periode | Split of 28c | amount |

## Box 2 — Aanmerkelijk belang (vragen 29–30)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q29a.line1.omschrijving | 29a | Omschrijving soort aandelen en dergelijke die in 2025 tot het aanmerkelijk belang behoorden van u of uw fiscale partner (regel 1) | Soort aandeel (e.g. 'preferent') only; the vennootschap name is entered by the taxpayer directly; never collected | text |
| international.m2025.q29a.line1.aantal | 29a | Aantal aandelen (regel 1) | Number | count |
| international.m2025.q29a.line2.omschrijving | 29a | Omschrijving soort aandelen … (regel 2) | As line 1 | text |
| international.m2025.q29a.line2.aantal | 29a | Aantal aandelen (regel 2) | Number | count |
| international.m2025.q29a.line3.omschrijving | 29a | Omschrijving soort aandelen … (regel 3) | As line 1 | text |
| international.m2025.q29a.line3.aantal | 29a | Aantal aandelen (regel 3) | Number | count |
| international.m2025.q29b | 29b | Uw schulden bij vennootschappen waarin u of uw fiscale partner een AB had | Only if > € 500.000 gate is Ja | amount |
| international.m2025.q29c | 29c | Schulden van uw fiscale partner bij vennootsschappen waarin u of uw fiscale partner een AB had | Amount | amount |
| international.m2025.q29d | 29d | Totaal eigenwoningschuld bij vennootschappen waarin u of uw fiscale partner een AB had. | Amount | amount |
| international.m2025.q29e | 29e | Schulden verbonden personen bij vennootschappen waarin u of uw fiscale partner een AB had. | Amount | amount |
| international.m2025.q29f | 29f | Eigenwoningschulden verbonden personen bij vennootschappen waarin u of uw fiscale partner een AB had | Amount | amount |
| international.m2025.q29g | 29g | Toegerekende schulden aan uzelf. | Per toelichting bij vraag 29g | amount |
| international.m2025.q29h | 29h | Bereken: 29b plus 29c min 29d plus 29g. Totaal schulden bij vennootschappen waarin u of uw fiscale partner een AB had | As printed | calculated |
| international.m2025.q29i | 29i | Eerder in Nederlandse heffing betrokken schuld bij AB vennootschappen. | Amount | amount |
| international.m2025.q29j | 29j | Eerder in Nederlandse heffing betrokken fictief regulier voordeel bij partner | Amount | amount |
| international.m2025.q29k | 29k | Toedeling fictief regulier voordeel bij einde partnerschap | Amount | amount |
| international.m2025.q29l | 29l | Schulden bij vennootschappen waarin u een AB had toen u in Nederland ging wonen. | Amount | amount |
| international.m2025.q29m | 29m | Maximumbedrag toegestane schulden. | Per toelichting bij vraag 29m | amount |
| international.m2025.q29n | 29n | Trek af: 29h min 29m. Fictief regulier voordeel | As printed | calculated |
| international.m2025.q29o | 29o | Toedeling cumulatief saldo fictief regulier voordeel bij einde partnerschap | Amount | amount |
| international.m2025.q29p | 29p | Cumulatief saldo fictief regulier voordeel AB eindstand. Neem over uit de rekenhulp bij vraag 29p. | From rekenhulp 29p | worksheet |
| international.m2025.q29q | 29q | Reguliere voordelen uit het AB | Amount | amount |
| international.m2025.q29r | 29r | Aftrekbare kosten | Amount | amount |
| international.m2025.q29s | 29s | Bereken: 29n plus 29q min 29r. | As printed (±) | calculated |
| international.m2025.q29t | 29t | Neem over van vraag 29s | Copy of 29s | calculated |
| international.m2025.q29u | 29u | Overdrachtsprijs bij verkoop en dergelijke van het AB | Amount | amount |
| international.m2025.q29v | 29v | Verkrijgingsprijs. Alleen invullen als vraag 29u ingevuld is. | Amount | amount |
| international.m2025.q29w | 29w | Trek af: 29u min 29v. Vervreemdingsvoordeel | As printed (±) | calculated |
| international.m2025.q29x | 29x | Tel op: 29t plus 29w. Voordeel uit aanmerkelijk belang. | As printed (±) | calculated |
| international.m2025.q29y | 29y | Het voordeel uit aanmerkelijk belang dat u zelf aangeeft. Dit is het bedrag van 29x, een deel ervan of 0. | Own share (±) | amount |
| international.m2025.q29z | 29z | Voordeel uit aanmerkelijk belang over de binnenlandse periode | Split of 29y (±) | amount |
| international.m2025.q29ab | 29ab | Voordeel uit aanmerkelijk belang over de buitenlandse periode | Split of 29y (±); the form has no 29aa | amount |
| international.m2025.q30a | 30a | Overdracht door een schenking | Tick | tick |
| international.m2025.q30b | 30b | Overgang door een erfenis | Tick | tick |
| international.m2025.q30c | 30c | Verdeling nalatenschap | Tick | tick |
| international.m2025.q30d | 30d | Overgang door het huwelijksvermogensrecht en verdeling huwelijksgemeenschap | Tick | tick |
| international.m2025.q30e | 30e | Geruisloze terugkeer | Tick | tick |
| international.m2025.q30f | 30f | Bij niet meer aanwezig zijn AB, bij doorschuiving verkrijgingsprijs | Tick | tick |
| international.m2025.q30g | 30g | Door aandelenfusie | Tick | tick |
| international.m2025.q30h | 30h | Door een juridische fusie of splitsing | Tick | tick |
| international.m2025.q30i | 30i | Vallen alle aandelen van dit AB onder deze doorschuifmogelijkheid? | Tick Ja or Nee | tick |
| international.m2025.q30j | 30j | Moet of wilt u over de resterende aandelen van dit AB afrekenen? | Tick Ja or Nee | tick |

## Box 3 — Fictief rendement (vragen 31–37)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q31a | 31a | Totaal groene spaartegoeden | Value 1-1-2025 | amount |
| international.m2025.q31b | 31b | Totaal groene beleggingen | Value 1-1-2025 | amount |
| international.m2025.q31c | 31c | Tel op: 31a plus 31b. Totaal groene spaartegoeden en beleggingen | As printed | calculated |
| international.m2025.q31d | 31d | Totale vrijstelling groene spaartegoeden en beleggingen | Per toelichting bij vraag 31d | amount |
| international.m2025.q31e | 31e | Vrijstelling groene beleggingen. Neem het laagste bedrag over van vraag 31b of vraag 31d. | Lower of 31b and 31d | calculated |
| international.m2025.q31f | 31f | Trek af: 31d min 31e. Vrijstelling groene spaartegoeden | As printed | calculated |
| international.m2025.q31g | 31g | Bank- en spaartegoeden en premiedepots in Nederland zonder groene spaartegoeden | Value 1-1-2025 | amount |
| international.m2025.q31h | 31h | Aandelen, obligaties en dergelijke zonder groene beleggingen | Value 1-1-2025 | amount |
| international.m2025.q32a | 32a | Bank- en spaartegoeden en premiedepots in Nederland, inclusief niet-vrijgesteld deel groene spaartegoeden. | Value 1-1-2025 | amount |
| international.m2025.q32b | 32b | Bank- en spaartegoeden en premiedepots buiten Nederland. Let op! U moet ook vraag 66 invullen. | Value 1-1-2025 | amount |
| international.m2025.q32c | 32c | Contant geld | Value 1-1-2025 | amount |
| international.m2025.q32d | 32d | Aandelen, obligaties en dergelijke, inclusief niet-vrijgesteld deel groene beleggingen. | Value 1-1-2025 | amount |
| international.m2025.q32e | 32e | Cryptovaluta | Value 1-1-2025 | amount |
| international.m2025.q32f | 32f | Overige vorderingen | Value 1-1-2025 | amount |
| international.m2025.q32g | 32g | Onroerende zaken in Nederland, zoals een tweede woning, vakantiewoning, of rechten op deze onroerende zaken. | Value 1-1-2025 | amount |
| international.m2025.q32h | 32h | Onroerende zaken buiten Nederland, zoals een tweede woning, vakantiewoning, of rechten op deze onroerende zaken. | Value 1-1-2025 | amount |
| international.m2025.q32i | 32i | Niet-vrijgesteld deel kapitaalverzekeringen | Value 1-1-2025 | amount |
| international.m2025.q32j | 32j | Rechten op periodieke uitkeringen | Value 1-1-2025 | amount |
| international.m2025.q32k | 32k | Overige bezittingen | Value 1-1-2025 | amount |
| international.m2025.q32l | 32l | Sanctie nettolijfrente of nettopensioen bij een niet-toegestane handeling | Amount | amount |
| international.m2025.q32m | 32m | Tel op: 32a t/m 32l. | As printed | calculated |
| international.m2025.q33a | 33a | Schulden voor onroerende zaken in Nederland | Value 1-1-2025 | amount |
| international.m2025.q33b | 33b | Schulden voor onroerende zaken buiten Nederland | Value 1-1-2025 | amount |
| international.m2025.q33c | 33c | Schulden voor overige bezittingen | Value 1-1-2025 | amount |
| international.m2025.q33d | 33d | Andere schulden | Value 1-1-2025 | amount |
| international.m2025.q33e | 33e | Tel op: 33a t/m 33d. Totale waarde van de schulden op 1 januari 2025 | As printed | calculated |
| international.m2025.q33f | 33f | Drempel. | Rule amount per toelichting bij vraag 33f; not a raw fact | calculated |
| international.m2025.q33g | 33g | Aftrekbare schulden. Trek af: 33e min 33f. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q33h | 33h | Fictief rendement aftrekbare schulden. Neem over uit de rekenhulp bij vraag 33h in de toelichting. | From rekenhulp 33h | worksheet |
| international.m2025.q34a | 34a | Waarde van de bezittingen. Neem over van 32m. | Copy of 32m | calculated |
| international.m2025.q34b | 34b | Waarde van de aftrekbare schulden. Neem over van 33g. Als u daar niets hebt ingevuld, vul hier dan 0 in. | Copy of 33g or 0 | calculated |
| international.m2025.q34c | 34c | Trek af: 34a min 34b. Rendementsgrondslag. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q34d | 34d | Heffingsvrij vermogen van u en uw eventuele fiscale partner samen | Rule amount from the knowledge pack; not a raw fact | calculated |
| international.m2025.q34e | 34e | Trek af: 34c min 34d. Grondslag sparen en beleggen. | As printed; negative → 0 | calculated |
| international.m2025.q34f | 34f | Had u heel 2025 een fiscale partner? Vermeld dan het deel van de grondslag sparen en beleggen dat u zelf aangeeft. Dit is het bedrag van 34e, een deel ervan of 0. | Own share | amount |
| international.m2025.q35a | 35a | Onroerende zaken in Nederland, bijvoorbeeld een tweede woning of een vakantiewoning. Het kan ook gaan om rechten op deze onroerende zaken | Waarde op 1 januari 2025 | amount |
| international.m2025.q35b | 35b | Winstrechten uit Nederland. | Waarde op 1 januari 2025 | amount |
| international.m2025.q35c | 35c | Tel op: 35a plus 35b. | As printed | calculated |
| international.m2025.q36a | 36a | Schulden voor onroerende zaken in Nederland | Value 1-1-2025. Review: the 36 intro says "bezittingen die u bij vraag 34 hebt ingevuld"; the buitenlandse-periode bezittingen are in vraag 35 | amount |
| international.m2025.q36b | 36b | Schulden voor winstrechten uit Nederland | Value 1-1-2025 | amount |
| international.m2025.q36c | 36c | Tel op: 36a plus 36b. Totale waarde van de schulden | As printed | calculated |
| international.m2025.q36d | 36d | Drempel. Let op! Vul deze vraag alleen in als u een kwalificerend buitenlands belastingplichtige was. | Rule amount per toelichting; only for kwalificerend buitenlands belastingplichtige | calculated |
| international.m2025.q36e | 36e | Aftrekbare schulden. Trek af: 36c min 36d. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q36f | 36f | Fictief rendement aftrekbare schulden. Neem over uit de rekenhulp bij vraag 36f in de toelichting. | From rekenhulp 36f | worksheet |
| international.m2025.q37a | 37a | Waarde van de bezittingen. Neem over van 35c. | Copy of 35c | calculated |
| international.m2025.q37b | 37b | Waarde van de aftrekbare schulden. Neem over van 36e. Als u daar niets hebt ingevuld, vul hier dan 0 in. | Copy of 36e or 0 | calculated |
| international.m2025.q37c | 37c | Trek af: 37a min 37b. Rendementsgrondslag. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q37d | 37d | Heffingsvrij vermogen van u en uw eventuele fiscale partner samen | Rule amount from the knowledge pack; not a raw fact | calculated |
| international.m2025.q37e | 37e | Trek af: 37c min 37d. Grondslag sparen en beleggen. | As printed; negative → 0 | calculated |
| international.m2025.q37f | 37f | Had u heel 2025 een fiscale partner? Vermeld dan het deel van de grondslag sparen en beleggen dat u zelf aangeeft. Dit is het bedrag van 37e, een deel ervan of 0. | Own share | amount |

## Box 3 — Werkelijk rendement, binnenlandse periode (vragen 38–55)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q38a | 38a | Wilt u of willen u en uw fiscale partner gebruikmaken van het opgeven van het werkelijk rendement? Kruis dan het hokje aan. | Tick to opt for werkelijk rendement (annual 2025 only) | tick |
| international.m2025.q38b | 38b | Berekend aantal maanden binnenlandse belastingplicht. | Months per toelichting bij vraag 38b | count |
| international.m2025.q38c | 38c | Berekend aantal maanden buitenlandse belastingplicht. | Months per toelichting bij vraag 38c | count |
| international.m2025.q39a | 39a | Ontvangen rente. | Amount (±) | amount |
| international.m2025.q39b | 39b | Koerswinst of koersverlies. | Minus sign for koersverlies | amount |
| international.m2025.q39c | 39c | Ontvangen rente | Groene spaartegoeden | amount |
| international.m2025.q39d | 39d | Koerswinst of koersverlies. | Minus sign for koersverlies | amount |
| international.m2025.q39e | 39e | Werkelijk rendement groene spaartegoeden. Tel op: 39c plus 39d. | As printed (±) | calculated |
| international.m2025.q39f | 39f | Werkelijk rendement groene spaartegoeden na toepassen vrijstelling | Per toelichting bij vraag 39f | worksheet |
| international.m2025.q39g | 39g | Werkelijk rendement bank- en spaarrekeningen en groene spaartegoeden in Nederland. Tel op: 39a plus 39b plus 39f. | As printed (±) | calculated |
| international.m2025.q40a | 40a | Ontvangen rente. | Amount (±) | amount |
| international.m2025.q40b | 40b | Koerswinst of koersverlies. | Minus sign for koersverlies | amount |
| international.m2025.q40c | 40c | Werkelijk rendement op bank- en spaarrekeningen buiten Nederland. Tel op: 40a plus 40b. | As printed (±) | calculated |
| international.m2025.q41a | 41a | Totaal ontvangen dividend aandelen, obligaties en dergelijke | Amount | amount |
| international.m2025.q41b | 41b | Waarde op einddatum | Amount | amount |
| international.m2025.q41c | 41c | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q41d | 41d | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q41e | 41e | Waarde stortingen, verkrijging of aankoop | Amount | amount |
| international.m2025.q41f | 41f | Waarde onttrekkingen, vervreemding of verkoop | Amount | amount |
| international.m2025.q41g | 41g | Totaal waardemutaties aandelen, obligaties en dergelijke. Bereken: 41b min 41c min 41d min 41e plus 41f. | As printed (±) | calculated |
| international.m2025.q41h | 41h | Totaal ontvangen dividend groene beleggingen | Amount | amount |
| international.m2025.q41i | 41i | Waarde op einddatum | Groene beleggingen | amount |
| international.m2025.q41j | 41j | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q41k | 41k | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q41l | 41l | Waarde stortingen, verkrijging of aankoop | Amount | amount |
| international.m2025.q41m | 41m | Waarde onttrekkingen, vervreemding of verkoop | Amount | amount |
| international.m2025.q41n | 41n | Totaal waardemutaties groene beleggingen. Bereken: 41i min 41j min 41k min 41l plus 41m. | As printed (±) | calculated |
| international.m2025.q41o | 41o | Werkelijk rendement groene beleggingen voor toepassing vrijstelling. Tel op 41h plus 41n. | As printed | calculated |
| international.m2025.q41p | 41p | Werkelijk rendement groene beleggingen na toepassen vrijstelling | Per toelichting bij vraag 41p | worksheet |
| international.m2025.q41q | 41q | Werkelijk rendement aandelen, obligaties en dergelijke en groene beleggingen. Neem over uit de rekenhulp bij vraag 41q in de toelichting. | From rekenhulp 41q (±) | worksheet |
| international.m2025.q42a | 42a | Koerswinst of koersverlies. | Contant geld in vreemde valuta; minus sign for koersverlies | amount |
| international.m2025.q43a | 43a | Waarde op einddatum | Cryptovaluta | amount |
| international.m2025.q43b | 43b | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q43c | 43c | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q43d | 43d | Waarde aankopen | Amount | amount |
| international.m2025.q43e | 43e | Waarde verkopen | Amount | amount |
| international.m2025.q43f | 43f | Werkelijk rendement cryptovaluta. Bereken: 43a min 43b min 43c min 43d plus 43e. | As printed (±) | calculated |
| international.m2025.q44a | 44a | Totaal ontvangen rente | Uitgeleend geld en andere vorderingen | amount |
| international.m2025.q44b | 44b | Waarde op einddatum | Amount | amount |
| international.m2025.q44c | 44c | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q44d | 44d | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q44e | 44e | Waarde verstrekte leningen | Amount | amount |
| international.m2025.q44f | 44f | Waarde aflossingen | Amount | amount |
| international.m2025.q44g | 44g | Totaal waardemutaties uitgeleend geld en andere vorderingen. Bereken: 44b min 44c min 44d min 44e plus 44f. | As printed (±) | calculated |
| international.m2025.q44h | 44h | Werkelijk rendement uitgeleend geld en andere vorderingen. Tel op: 44a plus 44g. | As printed (±) | calculated |
| international.m2025.q45a | 45a | WOZ-waarde van de tweede woning in het belastingjaar | Amount | amount |
| international.m2025.q45b | 45b | WOZ-waarde van de tweede woning in het jaar na het belastingjaar | Amount | amount |
| international.m2025.q45c | 45c | Aankoopdatum van de tweede woning | Date | date |
| international.m2025.q45d | 45d | Verkoopdatum van de tweede woning | Date | date |
| international.m2025.q45e | 45e | Herleide WOZ-waarde (Op 1 januari of latere immigratiedatum) | Amount | amount |
| international.m2025.q45f | 45f | Berekende jaarhuur (Op 1 januari of latere immigratiedatum) | Amount | amount |
| international.m2025.q45g | 45g | Leegwaarderatio (Op 1 januari of latere immigratiedatum) | Percentage | percentage |
| international.m2025.q45h | 45h | Waarde onroerende zaak (Op 1 januari of latere immigratiedatum) | Amount | amount |
| international.m2025.q45i | 45i | Herleide WOZ-waarde (Op aankoopdatum) | Amount | amount |
| international.m2025.q45j | 45j | Berekende jaarhuur (Op aankoopdatum) | Amount | amount |
| international.m2025.q45k | 45k | Leegwaarderatio (Op aankoopdatum) | Percentage | percentage |
| international.m2025.q45l | 45l | Waarde onroerende zaak (Op aankoopdatum) | Amount | amount |
| international.m2025.q45m | 45m | Totaalbedrag van de investeringen | Amount. Review: the 45 investment gate says "Vul vraag 41m in en vraag 41n of vraag 41o"; it means 45m and 45n or 45o | amount |
| international.m2025.q45n | 45n | Bedrag van de investering die heeft geleid tot een stijging van de WOZ-waarde | Amount | amount |
| international.m2025.q45o | 45o | Bedrag van de investering die heeft geleid tot een stijging van de waarde in het economisch verkeer | Amount | amount |
| international.m2025.q45p | 45p | Herleide WOZ-waarde (Op verkoopdatum) | Amount | amount |
| international.m2025.q45q | 45q | Berekende jaarhuur (Op verkoopdatum) | Amount | amount |
| international.m2025.q45r | 45r | Leegwaarderatio (Op verkoopdatum) | Percentage | percentage |
| international.m2025.q45s | 45s | Waarde onroerende zaak (Op verkoopdatum) | Amount | amount |
| international.m2025.q45t | 45t | Herleide WOZ-waarde (Op 31 december of eerdere emigratiedatum) | Amount | amount |
| international.m2025.q45u | 45u | Berekende jaarhuur (Op 31 december of eerdere emigratiedatum) | Amount | amount |
| international.m2025.q45v | 45v | Leegwaarderatio (Op 31 december of eerdere emigratiedatum) | Percentage | percentage |
| international.m2025.q45w | 45w | Waarde onroerende zaak (Op 31 december of eerdere emigratiedatum) | Amount | amount |
| international.m2025.q45x | 45x | Ontvangen huur- of pachtopbrengsten | Only if let | amount |
| international.m2025.q45y | 45y | Totaal waardemutaties onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 45y in de toelichting. | From rekenhulp 45y (±) | worksheet |
| international.m2025.q45z | 45z | Werkelijk rendement onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 45z in de toelichting. | From rekenhulp 45z (±) | worksheet |
| international.m2025.q46a | 46a | Waarde op einddatum | Onroerende zaak buiten Nederland | amount |
| international.m2025.q46b | 46b | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q46c | 46c | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q46d | 46d | Waarde op aankoopdatum | Amount | amount |
| international.m2025.q46e | 46e | Waarde op verkoopdatum | Amount | amount |
| international.m2025.q46f | 46f | Ontvangen huur- of pachtopbrengsten | Only if let | amount |
| international.m2025.q46g | 46g | Totaalbedrag van de investeringen | Amount | amount |
| international.m2025.q46h | 46h | Bedrag van de investering die heeft geleid tot een stijging van de waarde in het economisch verkeer | Amount | amount |
| international.m2025.q46i | 46i | Totaal waardemutaties onroerende zaken buiten Nederland. Neem over uit de rekenhulp bij vraag 46i in de toelichting. | From rekenhulp 46i (±) | worksheet |
| international.m2025.q46j | 46j | Werkelijk rendement onroerende zaken buiten Nederland. Neem over uit de rekenhulp bij vraag 46j in de toelichting. | From rekenhulp 46j (±) | worksheet |
| international.m2025.q47a | 47a | Waarde op einddatum | Niet-vrijgesteld deel kapitaalverzekeringen | amount |
| international.m2025.q47b | 47b | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q47c | 47c | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q47d | 47d | Betaalde premies | Amount | amount |
| international.m2025.q47e | 47e | Waarde uitkeringen | Amount | amount |
| international.m2025.q47f | 47f | Werkelijk rendement niet-vrijgesteld deel kapitaalverzekeringen. Bereken: 47a min 47b min 47c min 47d plus 47e. | As printed (±) | calculated |
| international.m2025.q48a | 48a | Waarde op einddatum | Rechten op periodieke uitkeringen | amount |
| international.m2025.q48b | 48b | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q48c | 48c | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q48d | 48d | Waarde aankopen van rechten op periodieke uitkeringen | Amount | amount |
| international.m2025.q48e | 48e | Waarde uitkeringen | Amount | amount |
| international.m2025.q48f | 48f | Werkelijk rendement periodieke uitkeringen. Bereken: 48a min 48b min 48c min 48d plus 48e. | As printed (±) | calculated |
| international.m2025.q49a | 49a | Ontvangen rente | Overige bezittingen. Review: the 49 gate says "Lees de toelichting bij vraag 48"; the matching explanation is the one bij vraag 49 | amount |
| international.m2025.q49b | 49b | Waarde op einddatum | Amount | amount |
| international.m2025.q49c | 49c | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q49d | 49d | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q49e | 49e | Waarde stortingen, verkrijging of aankoop | Amount | amount |
| international.m2025.q49f | 49f | Waarde onttrekkingen, vervreemding of verkoop | Amount | amount |
| international.m2025.q49g | 49g | Totaal waardemutaties overige bezittingen. Bereken: 49b min 49c min 49d min 49e plus 49f. | As printed (±) | calculated |
| international.m2025.q49h | 49h | Werkelijk rendement overige bezittingen. Tel op: 49a plus 49g. | As printed (±) | calculated |
| international.m2025.q50a | 50a | Werkelijk rendement nettolijfrente of nettopensioen. Neem over uit de rekenhulp bij vraag 50a in de toelichting. | From rekenhulp 50a | worksheet |
| international.m2025.q51a | 51a | Betaalde rente | Schuld onroerende zaak in NL (vraag 45) | amount |
| international.m2025.q51b | 51b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q51c | 51c | Werkelijk rendement schulden onroerende zaken in Nederland. Trek af: 51a min 51b. | As printed (±) | calculated |
| international.m2025.q52a | 52a | Betaalde rente | Schuld onroerende zaak buiten NL (vraag 46) | amount |
| international.m2025.q52b | 52b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q52c | 52c | Werkelijk rendement schulden onroerende zaken niet in Nederland gelegen. Trek af: 52a min 52b. | As printed (±) | calculated |
| international.m2025.q53a | 53a | Betaalde rente | Schuld overige bezittingen (vraag 49) | amount |
| international.m2025.q53b | 53b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q53c | 53c | Werkelijk rendement schulden overige bezittingen. Trek af: 53a min 53b. | As printed (±) | calculated |
| international.m2025.q54a | 54a | Betaalde rente | Andere schulden | amount |
| international.m2025.q54b | 54b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q54c | 54c | Werkelijk rendement andere schulden. Trek af: 54a min 54b. | As printed (±) | calculated |
| international.m2025.q55a | 55a | Totaal werkelijk rendement bezittingen. Neem over uit de rekenhulp bij vraag 55a in de toelichting. | From rekenhulp 55a (±) | worksheet |
| international.m2025.q55b | 55b | Totaal werkelijk rendement schulden. Neem over uit de rekenhulp bij vraag 55b in de toelichting. | From rekenhulp 55b | worksheet |
| international.m2025.q55c | 55c | Totaal werkelijk rendement. Trek af: 55a min 55b. Vul 0 in als de uitkomst negatief is | As printed; minimum 0 | calculated |

## Box 3 — Werkelijk rendement, buitenlandse periode (vragen 56–60)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q56a | 56a | WOZ-waarde van de tweede woning in het belastingjaar | Onroerende zaak in NL, buitenlandse periode | amount |
| international.m2025.q56b | 56b | WOZ-waarde van de tweede woning in het jaar na het belastingjaar | Amount | amount |
| international.m2025.q56c | 56c | Aankoopdatum van de tweede woning | Date | date |
| international.m2025.q56d | 56d | Verkoopdatum van de tweede woning | Date | date |
| international.m2025.q56e | 56e | Herleide WOZ-waarde (Op 1 januari of latere emigratiedatum) | Amount | amount |
| international.m2025.q56f | 56f | Berekende jaarhuur (Op 1 januari of latere emigratiedatum) | Amount | amount |
| international.m2025.q56g | 56g | Leegwaarderatio (Op 1 januari of latere emigratiedatum) | Percentage | percentage |
| international.m2025.q56h | 56h | Waarde onroerende zaak (Op 1 januari of latere emigratiedatum) | Amount | amount |
| international.m2025.q56i | 56i | Herleide WOZ-waarde (Op aankoopdatum) | Amount | amount |
| international.m2025.q56j | 56j | Berekende jaarhuur (Op aankoopdatum) | Amount | amount |
| international.m2025.q56k | 56k | Leegwaarderatio (Op aankoopdatum) | Percentage | percentage |
| international.m2025.q56l | 56l | Waarde onroerende zaak (Op aankoopdatum) | Amount | amount |
| international.m2025.q56m | 56m | Totaalbedrag van de investeringen | Amount | amount |
| international.m2025.q56n | 56n | Bedrag van de investering die heeft geleid tot een stijging van de WOZ-waarde | Amount (±) | amount |
| international.m2025.q56o | 56o | Bedrag van de investering die heeft geleid tot een stijging van de WEV | Amount (±) | amount |
| international.m2025.q56p | 56p | Herleide WOZ-waarde (Op verkoopdatum) | Amount | amount |
| international.m2025.q56q | 56q | Berekende jaarhuur (Op verkoopdatum) | Amount | amount |
| international.m2025.q56r | 56r | Leegwaarderatio (Op verkoopdatum) | Percentage | percentage |
| international.m2025.q56s | 56s | Waarde onroerende zaak (Op verkoopdatum) | Amount | amount |
| international.m2025.q56t | 56t | Herleide WOZ-waarde (Op 31 december of eerdere immigratiedatum) | Amount | amount |
| international.m2025.q56u | 56u | Berekende jaarhuur (Op 31 december of eerdere immigratiedatum) | Amount | amount |
| international.m2025.q56v | 56v | Leegwaarderatio (Op 31 december of eerdere immigratiedatum) | Percentage | percentage |
| international.m2025.q56w | 56w | Waarde onroerende zaak (Op 31 december of eerdere immigratiedatum) | Amount | amount |
| international.m2025.q56x | 56x | Ontvangen huur- of pachtopbrengsten | Only if let | amount |
| international.m2025.q56y | 56y | Totaal waardemutaties onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 56y in de toelichting. | From rekenhulp 56y | worksheet |
| international.m2025.q56z | 56z | Werkelijk rendement onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 56z in de toelichting. | From rekenhulp 56z | worksheet |
| international.m2025.q57a | 57a | Ontvangen inkomsten | Overige bezittingen, e.g. winstrechten op Nederlandse ondernemingen | amount |
| international.m2025.q57b | 57b | Waarde op einddatum | Amount | amount |
| international.m2025.q57c | 57c | Waarde op begindatum. Vul deze vraag alleen in als u in 2025 bent geëmigreerd. | Amount | amount |
| international.m2025.q57d | 57d | Waarde op immigratiedatum. Vul deze vraag alleen in als u in 2025 bent geïmmigreerd. | Amount | amount |
| international.m2025.q57e | 57e | Waarde stortingen, verkrijging of aankoop | Amount | amount |
| international.m2025.q57f | 57f | Waarde onttrekkingen, vervreemding of verkoop | Amount | amount |
| international.m2025.q57g | 57g | Totaal waardemutaties overige bezittingen. Bereken: 57b min 57c min 57d min 57e plus 57f. | As printed (±) | calculated |
| international.m2025.q57h | 57h | Werkelijk rendement overige bezittingen. Tel op 57a plus 57g. | As printed (±) | calculated |
| international.m2025.q58a | 58a | Betaalde rente | Schuld onroerende zaak in NL (vraag 56) | amount |
| international.m2025.q58b | 58b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q58c | 58c | Werkelijk rendement schulden onroerende zaken. Trek af: 58a min 58b. | As printed (±) | calculated |
| international.m2025.q59a | 59a | Betaalde rente | Schuld overige bezittingen (vraag 57) | amount |
| international.m2025.q59b | 59b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.m2025.q59c | 59c | Werkelijk rendement schulden overige bezittingen. Trek af: 59a min 59b. | As printed (±) | calculated |
| international.m2025.q60a | 60a | Totaal werkelijk rendement bezittingen. Neem over uit de rekenhulp bij vraag 60a uit de toelichting. | From rekenhulp 60a (±) | worksheet |
| international.m2025.q60b | 60b | Totaal werkelijk rendement schulden. Neem over uit de de rekenhulp bij vraag 60b uit de toelichting. | From rekenhulp 60b (±) | worksheet |
| international.m2025.q60c | 60c | Saldo werkelijk rendement. Trek af: 60a min 60b. Vul 0 in als de uitkomst negatief is | As printed; minimum 0 | calculated |

## Box 3 — Voordeel, verdeling, peildatumarbitrage en buitenlandse rekeningen (vragen 61–66)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q61a | 61a | Belastbaar rendement | From rekenhulp bij vraag 61a | worksheet |
| international.m2025.q61b | 61b | Verhouding van uw aandeel in de grondslag en de rendementsgrondslag | From rekenhulp bij vraag 61a, NN,NN % | worksheet |
| international.m2025.q61c | 61c | Uw voordeel uit sparen en beleggen over de binnenlandse periode. Vermenigvuldig 61a met 61b. | As printed | calculated |
| international.m2025.q61d | 61d | Herrekening naar binnenlandse periode. Neem over uit de rekenhulp bij vraag 61d in de toelichting. | From rekenhulp 61d | worksheet |
| international.m2025.q61e | 61e | Saldo fictief rendement elders belast. Neem over uit de rekenhulp bij vraag 61e in de toelichting. | From rekenhulp 61e | worksheet |
| international.m2025.q61f | 61f | Aftrek elders belast. Neem over uit de rekenhulp bij vraag 61f in de toelichting. | From rekenhulp 61f | worksheet |
| international.m2025.q61g | 61g | Saldo fictief rendement na aftrek elders belast. Trek af: 61d min 61f. | As printed | calculated |
| international.m2025.q61h | 61h | Saldo werkelijk rendement. Neem over van vraag 55c. | Copy of 55c; 0 → ga verder met 62 | calculated |
| international.m2025.q61i | 61i | Verhouding van uw grondslag in de totale grondslag. Neem over uit de rekenhulp bij vraag 61i in de toelichting. | From rekenhulp 61i, NN,NN % | worksheet |
| international.m2025.q61j | 61j | Voordeel uit sparen en beleggen werkelijk rendement. Neem over uit de rekenhulp bij vraag 61i in de toelichting. | From rekenhulp 61i | worksheet |
| international.m2025.q61k | 61k | Saldo werkelijk rendement elders belast. Neem over uit de rekenhulp bij vraag 61k in de toelichting. | From rekenhulp 61k | worksheet |
| international.m2025.q61l | 61l | Saldo werkelijk rendement na aftrek elders belast. Trek af: 61j min 61k. | As printed | calculated |
| international.m2025.q62a | 62a | Waarde bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 62a | amount |
| international.m2025.q62b | 62b | Berekend rendement over uw bezittingen voor tijdsgelange berekening | Per toelichting | worksheet |
| international.m2025.q62c | 62c | Waarde schulden over uw bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 62c | amount |
| international.m2025.q62d | 62d | Berekend rendement over uw schulden voor tijdsgelange berekening | Per toelichting | worksheet |
| international.m2025.q62e | 62e | Belastbaar rendement | From rekenhulp bij vraag 62e | worksheet |
| international.m2025.q62f | 62f | Verhouding van uw aandeel in de grondslag en de rendementsgrondslag | From rekenhulp bij vraag 62e, NN,NN % | worksheet |
| international.m2025.q62g | 62g | Uw voordeel uit sparen en beleggen over de buitenlandse periode. Vermenigvuldig 62e met 62f. | As printed | calculated |
| international.m2025.q62h | 62h | Vermindering voordeel uit sparen en beleggen vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 62h in de toelichting. | From rekenhulp 62h | worksheet |
| international.m2025.q62i | 62i | Trek af: 62g min 62h. Uw voordeel uit sparen en beleggen na tijdsgelange berekening | As printed | calculated |
| international.m2025.q62j | 62j | Uw voordeel uit sparen en beleggen na tijdsgelange berekening buitenlandse periode. Neem over uit de rekenhulp bij vraag 62j in de toelichting. | From rekenhulp 62j | worksheet |
| international.m2025.q62k | 62k | Saldo werkelijk rendement. Neem over van vraag 60c. | Copy of 60c; 0 → ga verder met 63 | calculated |
| international.m2025.q62l | 62l | Verhouding van uw grondslag in de totale grondslag. Neem over uit de rekenhulp bij vraag 62l in de toelichting. | From rekenhulp 62l, NN,NN % | worksheet |
| international.m2025.q62m | 62m | Voordeel uit sparen en beleggen werkelijk rendement. Neem over uit de rekenhulp bij vraag 62l in de toelichting. | From rekenhulp 62l | worksheet |
| international.m2025.q62n | 62n | Uw voordeel uit sparen en beleggen na tijdsgelange berekening buitenlandse periode. Neem over uit de rekenhulp bij vraag 62l in de toelichting. | From rekenhulp 62l | worksheet |
| international.m2025.q63a | 63a | Toegepast stelsel rendement | One letter: B (fictief rendement) or C (werkelijk rendement) per toelichting bij vraag 63a | code |
| international.m2025.q63b | 63b | Uw aangeversdeel in het belastbaar rendement over de binnenlandse periode. | Binnenlandse-periode column; per toelichting bij vraag 63b | worksheet |
| international.m2025.q63c | 63c | Uw aangeversdeel in het belastbaar rendement over de buitenlandse periode. | Buitenlandse-periode column; per toelichting bij vraag 63c | worksheet |
| international.m2025.q63d | 63d | Vermindering voordeel uit sparen en beleggen wegens tijdsgelange berekening. | Buitenlandse-periode column; per toelichting bij vraag 63d | worksheet |
| international.m2025.q63e | 63e | Uw voordeel uit sparen en beleggen. Trek af: 63c min 63d. | As printed | calculated |
| international.m2025.q63f | 63f | Voordeel uit sparen en beleggen herleid over de binnenlandse periode | Binnenlandse-periode column; per toelichting bij vraag 63f | worksheet |
| international.m2025.q63g | 63g | Voordeel uit sparen en beleggen herleid over de buitenlandse periode | Per toelichting bij vraag 63g | worksheet |
| international.m2025.q63h | 63h | Uw voordeel uit sparen en beleggen. Neem over uit de rekenhulp bij vraag 63h in de toelichting. | From rekenhulp 63h | worksheet |
| international.m2025.q64a | 64a | Verdeling rendementsgrondslag | Own share: 34c, part of it or € 0. Review: the 64 gate tests "het bedrag van vraag 36c" (schulden buitenlandse periode) while the instruction refers to 34c (rendementsgrondslag) — map by label | amount |
| international.m2025.q65a | 65a | Hebt u in een periode van 3 maanden, waarin de peildatum 1 januari 2025 ligt, bezittingen verkocht en deze vervolgens (gedeeltelijk) weer aangekocht? | Tick Ja or Nee | tick |
| international.m2025.q65b | 65b | Als u vraag 65a met Ja hebt beantwoord. Voor welk bedrag? | Amount | amount |
| — | 66a | Naam bank | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q66a.line1.landcode | 66a | Landcode (regel 1) | Country of the account | code |
| international.m2025.q66a.line1.saldo | 66a | Bank-, spaartegoeden, premiedepots op 1 januari 2025 buiten Nederland (regel 1) | Balance 1-1-2025 | amount |
| international.m2025.q66a.line2.landcode | 66a | Landcode (regel 2) | Country | code |
| international.m2025.q66a.line2.saldo | 66a | Bank-, spaartegoeden, premiedepots op 1 januari 2025 buiten Nederland (regel 2) | Balance | amount |
| international.m2025.q66a.line3.landcode | 66a | Landcode (regel 3) | Country | code |
| international.m2025.q66a.line3.saldo | 66a | Bank-, spaartegoeden, premiedepots op 1 januari 2025 buiten Nederland (regel 3) | Balance | amount |

## Dubbele belasting en verlaagd tarief (vragen 67–68)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q67a | 67a | Ontving u 90% of meer van uw verzamelinkomen uit een ander land dan Nederland? Kruis dan het hokje aan. | Tick if applicable | tick |
| international.m2025.q67b | 67b | Kreeg u in een ander land dan Nederland belastingaftrek voor persoonsgebonden aftrek of uitgaven voor inkomensvoorzieningen? Kruis dan het hokje aan. | Tick; only if 67a not ticked | tick |
| international.m2025.q67c.landcode | 67c | Loon, pensioen en uitkeringen — Landcode | Source country | code |
| international.m2025.q67c.bronbelasting | 67c | Loon, pensioen en uitkeringen — Verrekenbare bronbelasting | Creditable foreign tax per toelichting | amount |
| international.m2025.q67c.inkomsten | 67c | Loon, pensioen en uitkeringen — Inkomsten | Foreign-taxed income | amount |
| international.m2025.q67d.landcode | 67d | Opbrengsten als artiest of beroepssporter — Landcode | Source country | code |
| international.m2025.q67d.bronbelasting | 67d | Opbrengsten als artiest of beroepssporter — Verrekenbare bronbelasting | Amount | amount |
| international.m2025.q67d.inkomsten | 67d | Opbrengsten als artiest of beroepssporter — Inkomsten | Amount | amount |
| international.m2025.q67e.landcode | 67e | Dividend, royalty’s en rente box 1 — Landcode | Source country | code |
| international.m2025.q67e.bronbelasting | 67e | Dividend, royalty’s en rente box 1 — Verrekenbare bronbelasting | Amount | amount |
| international.m2025.q67e.inkomsten | 67e | Dividend, royalty’s en rente box 1 — Inkomsten | Amount | amount |
| international.m2025.q67f.landcode | 67f | Overige inkomsten waarvoor de vrijstellingsmethode geldt — Landcode | Source country | code |
| international.m2025.q67f.inkomsten | 67f | Overige inkomsten waarvoor de vrijstellingsmethode geldt — Inkomsten | Amount | amount |
| international.m2025.q67g.omschrijving | 67g | Omschrijving inkomsten box 2 | Description (no company name) | text |
| international.m2025.q67g.landcode | 67g | Landcode | Source country | code |
| international.m2025.q67g.bronbelasting | 67g | Verrekenbare bronbelasting | Amount | amount |
| international.m2025.q67g.inkomsten | 67g | Inkomsten | Amount | amount |
| international.m2025.q67h.soort | 67h | Soort bezittingen box 3, zoals aandelen of spaartegoeden | Asset type | text |
| international.m2025.q67h.landcode | 67h | Landcode | Source country | code |
| international.m2025.q67h.bronbelasting | 67h | Verrekenbare bronbelasting | Amount | amount |
| international.m2025.q67h.inkomsten | 67h | Inkomsten | Amount | amount |
| international.m2025.q67i.soort | 67i | Waarde bezittingen box 3 in 2025, zoals (rechten op) onroerende zaken in het buitenland. — Soort bezittingen box 3 | Asset type | text |
| international.m2025.q67i.landcode | 67i | Landcode | Country | code |
| international.m2025.q67i.waarde_bezittingen | 67i | Waarde bezittingen op 1 januari 2025 | Amount | amount |
| international.m2025.q67i.rendement_bezittingen | 67i | Werkelijk rendement bezittingen | Amount | amount |
| international.m2025.q67i.waarde_schulden | 67i | Waarde schulden op 1 januari 2025 | Amount | amount |
| international.m2025.q67i.rendement_schulden | 67i | Werkelijk rendement schulden | Amount | amount |
| international.m2025.q67j | 67j | Hebt u een ‘Doorschuifbeschikking’ over 2024 gekregen? Vul dan het bedrag aan doorgeschoven vrij te stellen buitenlands inkomen in dat op de beschikking staat. | Amount from the beschikking | amount |
| international.m2025.q68a.line1.omschrijving | 68a | Omschrijving inkomsten box 1 (regel 1) | Buitenlandse periode; description | text |
| international.m2025.q68a.line1.inkomsten | 68a | Inkomsten (regel 1) | Amount (±) | amount |
| international.m2025.q68a.line2.omschrijving | 68a | Omschrijving inkomsten box 1 (regel 2) | Description | text |
| international.m2025.q68a.line2.inkomsten | 68a | Inkomsten (regel 2) | Amount (±) | amount |
| international.m2025.q68a | 68a | 68a [totaalregel] | Sum of lines 1–2 | calculated |
| international.m2025.q68b.line1.omschrijving | 68b | Omschrijving inkomsten box 2 (regel 1) | Description | text |
| international.m2025.q68b.line1.inkomsten | 68b | Inkomsten (regel 1) | Amount (±) | amount |
| international.m2025.q68b.line2.omschrijving | 68b | Omschrijving inkomsten box 2 (regel 2) | Description | text |
| international.m2025.q68b.line2.inkomsten | 68b | Inkomsten (regel 2) | Amount (±) | amount |
| international.m2025.q68b | 68b | 68b [totaalregel] | Sum of lines 1–2 | calculated |
| international.m2025.q68c.line1.omschrijving | 68c | Omschrijving inkomsten (regel 1) | Income with a reduced treaty/BRK rate | text |
| international.m2025.q68c.line1.tarief | 68c | Verlaagd tarief (regel 1) | NN,NN % | percentage |
| international.m2025.q68c.line1.landcode | 68c | Landcode (regel 1) | Treaty country | code |
| international.m2025.q68c.line1.inkomsten | 68c | Inkomsten (regel 1) | Amount | amount |
| international.m2025.q68c.line2.omschrijving | 68c | Omschrijving inkomsten (regel 2) | Description | text |
| international.m2025.q68c.line2.tarief | 68c | Verlaagd tarief (regel 2) | Percentage | percentage |
| international.m2025.q68c.line2.landcode | 68c | Landcode (regel 2) | Treaty country | code |
| international.m2025.q68c.line2.inkomsten | 68c | Inkomsten (regel 2) | Amount | amount |

## Wereldinkomen en 90%-eis (vragen 69–73)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q69a.a | 69a A | Banktegoeden, contant geld en niet-vrijgesteld deel groene spaartegoeden | Worldwide value, by eigendomsverhouding | amount |
| international.m2025.q69a.b | 69a B | Andere bezittingen zoals beleggingen en onroerende zaken | Worldwide value | amount |
| international.m2025.q69a.c | 69a C | Schulden | Worldwide value | amount |
| international.m2025.q69a.d | 69a D | Schuldendrempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.m2025.q69a.e | 69a E | Aftrekbare schulden. Trek af: C min D. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q69a.f | 69a F | Bereken: A plus B min E. Rendementsgrondslag | As printed | calculated |
| international.m2025.q69a.g | 69a G | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.m2025.q69a.h | 69a H | Trek af: F min G. Grondslag sparen en beleggen | As printed | calculated |
| international.m2025.q69a.i | 69a I | Rendement banktegoeden etc. Neem over uit de rekenhulp bij vraag 69a in de toelichting. | From rekenhulp 69a | worksheet |
| international.m2025.q69a.j | 69a J | Rendement andere bezittingen. Neem over uit de rekenhulp bij vraag 69a in de toelichting. | From rekenhulp 69a | worksheet |
| international.m2025.q69a.k | 69a K | Rendement schulden. Neem over uit de rekenhulp bij vraag 69a in de toelichting. | From rekenhulp 69a. Review: the 69 gate says "Vul vraag 69a letter A t/m vraag 69a letter L in"; 69a prints only A–K, so K is its last box | worksheet |
| international.m2025.q69b.a | 69b A | Voordeel uit sparen en beleggen over de binnenlandse periode. Neem over uit de rekenhulp bij vraag 69a in de toelichting. | From rekenhulp 69a | worksheet |
| international.m2025.q69b.b | 69b B | Waarde bezittingen buiten Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 69b | amount |
| international.m2025.q69b.c | 69b C | Berekend rendement over uw bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69b in de toelichting. | From rekenhulp 69b | worksheet |
| international.m2025.q69b.d | 69b D | Waarde schulden over uw bezittingen buiten Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 69b | amount |
| international.m2025.q69b.e | 69b E | Berekend rendement over uw schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69b in de toelichting. | From rekenhulp 69b | worksheet |
| international.m2025.q69b.f | 69b F | Vermindering vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69b in de toelichting. | From rekenhulp 69b | worksheet |
| international.m2025.q69c.a | 69c A | Waarde van uw bezittingen in box 3 | Buitenlandse periode value | amount |
| international.m2025.q69c.b | 69c B | Waarde van uw schulden in box 3 | Buitenlandse periode value | amount |
| international.m2025.q69c.c | 69c C | Drempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.m2025.q69c.d | 69c D | Aftrekbare schulden. Trek af: B min C. Vul € 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q69c.e | 69c E | Trek af: A min D. Rendementsgrondslag | As printed | calculated |
| international.m2025.q69c.f | 69c F | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.m2025.q69c.g | 69c G | Trek af: E min F. Grondslag sparen en beleggen. | As printed; negative → 0 and go to 70 | calculated |
| international.m2025.q69c.h | 69c H | Voordeel uit sparen en beleggen. Neem over uit de rekenhulp bij vraag 69c in de toelichting. | From rekenhulp 69c | worksheet |
| international.m2025.q69c.i | 69c I | Waarde bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 69c | amount |
| international.m2025.q69c.j | 69c J | Berekend rendement over uw bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69c in de toelichting. | From rekenhulp 69c | worksheet |
| international.m2025.q69c.k | 69c K | Waarde schulden over uw bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 69c | amount |
| international.m2025.q69c.l | 69c L | Berekend rendement over uw schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69c in de toelichting. | From rekenhulp 69c | worksheet |
| international.m2025.q69c.m | 69c M | Vermindering vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 69c in de toelichting. | From rekenhulp 69c | worksheet |
| international.m2025.q69c.n | 69c N | Voordeel uit sparen en beleggen over de buitenlandse periode. Neem over uit de rekenhulp bij vraag 69c in de toelichting. | From rekenhulp 69c | worksheet |
| international.m2025.q70a.a.nl | 70a A | Belastbare winst uit onderneming — Uw inkomsten belast in Nederland (23b) | Copy of 23b | calculated |
| international.m2025.q70a.a.wereld | 70a A | Belastbare winst uit onderneming — Uw inkomsten belast in Nederland en buiten Nederland samen (wereldinkomen) | Worldwide amount | amount |
| international.m2025.q70a.b.nl | 70a B | Loon en ziektewetuitkeringen uit Nederland (5a) | Copy of 5a | calculated |
| international.m2025.q70a.b.wereld | 70a B | Loon en ziektewetuitkeringen uit Nederland — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.c.nl | 70a C | Fooien en andere inkomsten (5d) | Copy of 5d | calculated |
| international.m2025.q70a.c.wereld | 70a C | Fooien en andere inkomsten — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.d.nl | 70a D | AOW, pensioen en andere uitkeringen uit Nederland (6a) | Copy of 6a | calculated |
| international.m2025.q70a.d.wereld | 70a D | AOW, pensioen en andere uitkeringen uit Nederland — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.e.nl | 70a E | Afkoopsommen lijfrente (6d) | Copy of 6d | calculated |
| international.m2025.q70a.e.wereld | 70a E | Afkoopsommen lijfrente — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.f.nl | 70a F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie (7a) | Copy of 7a | calculated |
| international.m2025.q70a.f.wereld | 70a F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.g.nl | 70a G | Vrijgesteld pensioen van de EU (7b) | Copy of 7b | calculated |
| international.m2025.q70a.g.wereld | 70a G | Vrijgesteld pensioen van de EU — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.h.nl | 70a H | Loon buiten Nederland (8a) | Copy of 8a | calculated |
| international.m2025.q70a.h.wereld | 70a H | Loon buiten Nederland — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.i.nl | 70a I | Pensioen en uitkeringen buiten Nederland (9a) | Copy of 9a | calculated |
| international.m2025.q70a.i.wereld | 70a I | Pensioen en uitkeringen buiten Nederland — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.j.nl | 70a J | Resultaat uit overig werk (11c) | Copy of 11c | calculated |
| international.m2025.q70a.j.wereld | 70a J | Resultaat uit overig werk — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.k.nl | 70a K | Resultaat uit het beschikbaar stellen van bezittingen (12d) | Copy of 12d | calculated |
| international.m2025.q70a.k.wereld | 70a K | Resultaat uit het beschikbaar stellen van bezittingen — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.l.nl | 70a L | Partneralimentatie en afkoopsommen daarvan (24c) | Copy of 24c | calculated |
| international.m2025.q70a.l.wereld | 70a L | Partneralimentatie en afkoopsommen daarvan — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.m.nl | 70a M | Periodieke uitkeringen en afkoopsommen daarvan (25e) | Copy of 25e | calculated |
| international.m2025.q70a.m.wereld | 70a M | Periodieke uitkeringen en afkoopsommen daarvan — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.n.nl | 70a N | Uitkering bredeherwaarderingskapitaalverzekering (26a) | Copy of 26a | calculated |
| international.m2025.q70a.n.wereld | 70a N | Uitkering bredeherwaarderingskapitaalverzekering — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.o.nl | 70a O | Voordeel uit aanmerkelijk belang (29y) | Copy of 29y | calculated |
| international.m2025.q70a.o.wereld | 70a O | Voordeel uit aanmerkelijk belang — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.p.nl | 70a P | Uw voordeel uit sparen en beleggen — belast in Nederland | From Rekenhulp bij vraag 70a letter P (binnenlandse + buitenlandse periode) | worksheet |
| international.m2025.q70a.p.wereld | 70a P | Uw voordeel uit sparen en beleggen — wereldinkomen | Per toelichting: copy of 69b A | calculated |
| international.m2025.q70a.q.nl | 70a Q | Tel op: A t/m P. (linkerkolom) | As printed | calculated |
| international.m2025.q70a.q.wereld | 70a Q | Tel op: A t/m P. (rechterkolom) | As printed | calculated |
| international.m2025.q70a.r.nl | 70a R | Reisaftrek openbaar vervoer (10c) | Copy of 10c | calculated |
| international.m2025.q70a.r.wereld | 70a R | Reisaftrek openbaar vervoer — wereldinkomen | Worldwide amount | amount |
| international.m2025.q70a.s.nl | 70a S | Trek af: Q min R. (linkerkolom) | As printed | calculated |
| international.m2025.q70a.s.wereld | 70a S | Trek af: Q min R. (rechterkolom) | As printed | calculated |
| international.m2025.q70.s | 70 (vervolg) | S — Neem over van S uit de linkerkolom op de vorige bladzijde. | Copy of 70a S linkerkolom | calculated |
| international.m2025.q70b.a | 70b A | Loon en pensioen en uitkeringen. Neem de inkomsten over van vraag 67c. | Copy of 67c inkomsten | calculated |
| international.m2025.q70b.b | 70b B | Opbrengsten als artiest of beroepssporter. Neem de inkomsten over van vraag 67d. | Copy of 67d inkomsten | calculated |
| international.m2025.q70b.c | 70b C | Dividend, royalty’s en rente box 1. Neem de inkomsten over van vraag 67e. | Copy of 67e inkomsten | calculated |
| international.m2025.q70b.d | 70b D | Overige inkomsten. Neem over van vraag 67f. | Copy of 67f inkomsten | calculated |
| international.m2025.q70b.e | 70b E | Overig elders belast box 1. Neem over van vraag 68a. | Copy of 68a | calculated |
| international.m2025.q70b.f | 70b F | Inkomsten box 2. Neem de inkomsten over van vraag 67g. | Copy of 67g inkomsten | calculated |
| international.m2025.q70b.g | 70b G | Overig elders belast box 2. Neem over van vraag 68b. | Copy of 68b | calculated |
| international.m2025.q70b.h | 70b H | Tel op: A t/m G. | As printed | calculated |
| international.m2025.q70c | 70c | Trek af: S min H. | As printed | calculated |
| international.m2025.q71a.a | 71a A | Banktegoeden, contant geld en niet-vrijgesteld deel groene spaartegoeden | Partner's worldwide value | amount |
| international.m2025.q71a.b | 71a B | Andere bezittingen zoals beleggingen en onroerende zaken | Partner value | amount |
| international.m2025.q71a.c | 71a C | Schulden | Partner value | amount |
| international.m2025.q71a.d | 71a D | Schuldendrempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.m2025.q71a.e | 71a E | Aftrekbare schulden. Trek af: C min D. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q71a.f | 71a F | Bereken: A plus B min E. Rendementsgrondslag | As printed | calculated |
| international.m2025.q71a.g | 71a G | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.m2025.q71a.h | 71a H | Trek af: F min G. Grondslag sparen en beleggen | As printed | calculated |
| international.m2025.q71a.i | 71a I | Rendement banktegoeden etc. Neem over uit de rekenhulp bij vraag 71a in de toelichting. | From rekenhulp 71a | worksheet |
| international.m2025.q71a.j | 71a J | Rendement andere bezittingen. Neem over uit de rekenhulp bij vraag 71a in de toelichting. | From rekenhulp 71a | worksheet |
| international.m2025.q71a.k | 71a K | Rendement schulden. Neem over uit de rekenhulp bij vraag 71a in de toelichting. | From rekenhulp 71a | worksheet |
| international.m2025.q71b.a | 71b A | Voordeel uit sparen en beleggen over de binnenlandse periode. Neem over uit de rekenhulp bij vraag 71a in de toelichting. | From rekenhulp 71a | worksheet |
| international.m2025.q71b.b | 71b B | Waarde bezittingen buiten Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 71b | amount |
| international.m2025.q71b.c | 71b C | Berekend rendement over uw bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71b in de toelichting. | From rekenhulp 71b | worksheet |
| international.m2025.q71b.d | 71b D | Waarde schulden over uw bezittingen buiten Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 71b | amount |
| international.m2025.q71b.e | 71b E | Berekend rendement over uw schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71b in de toelichting. | From rekenhulp 71b | worksheet |
| international.m2025.q71b.f | 71b F | Vermindering vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71b in de toelichting. | From rekenhulp 71b | worksheet |
| international.m2025.q71c.a | 71c A | Waarde van zijn bezittingen in box 3 | Partner, buitenlandse periode | amount |
| international.m2025.q71c.b | 71c B | Waarde van zijn schulden in box 3 | Partner value | amount |
| international.m2025.q71c.c | 71c C | Drempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.m2025.q71c.d | 71c D | Aftrekbare schulden. Trek af: B min C. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.m2025.q71c.e | 71c E | Trek af: A min D. Rendementsgrondslag | As printed | calculated |
| international.m2025.q71c.f | 71c F | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.m2025.q71c.g | 71c G | Trek af: E min F. Grondslag sparen en beleggen. | As printed; negative → 0 and go to 72 | calculated |
| international.m2025.q71c.h | 71c H | Voordeel uit sparen en beleggen. Neem over uit de rekenhulp bij vraag 71c in de toelichting. | From rekenhulp (bij 69c en 71c) | worksheet |
| international.m2025.q71c.i | 71c I | Waarde bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 71c | amount |
| international.m2025.q71c.j | 71c J | Berekend rendement over uw bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71c in de toelichting. | From rekenhulp 71c | worksheet |
| international.m2025.q71c.k | 71c K | Waarde schulden over uw bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 71c | amount |
| international.m2025.q71c.l | 71c L | Berekend rendement over uw schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71c in de toelichting. | From rekenhulp 71c | worksheet |
| international.m2025.q71c.m | 71c M | Vermindering vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 71c in de toelichting. | From rekenhulp 71c | worksheet |
| international.m2025.q71c.n | 71c N | Voordeel uit sparen en beleggen over de buitenlandse periode. Neem over uit de rekenhulp bij vraag 71c in de toelichting. | From rekenhulp 71c | worksheet |
| international.m2025.q72a.a.nl | 72a A | Belastbare winst uit onderneming — Inkomsten van uw partner belast in Nederland | Partner amount | amount |
| international.m2025.q72a.a.wereld | 72a A | Belastbare winst uit onderneming — Inkomsten van uw partner uit Nederland en buiten Nederland samen (wereldinkomen) | Partner amount | amount |
| international.m2025.q72a.b.nl | 72a B | Loon en ziektewetuitkeringen uit Nederland — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.b.wereld | 72a B | Loon en ziektewetuitkeringen uit Nederland — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.c.nl | 72a C | Fooien en andere inkomsten — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.c.wereld | 72a C | Fooien en andere inkomsten — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.d.nl | 72a D | AOW, pensioen en andere uitkeringen uit Nederland — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.d.wereld | 72a D | AOW, pensioen en andere uitkeringen uit Nederland — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.e.nl | 72a E | Afkoopsommen lijfrente — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.e.wereld | 72a E | Afkoopsommen lijfrente — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.f.nl | 72a F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.f.wereld | 72a F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.g.nl | 72a G | Vrijgesteld pensioen van de EU — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.g.wereld | 72a G | Vrijgesteld pensioen van de EU — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.h.nl | 72a H | Loon buiten Nederland — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.h.wereld | 72a H | Loon buiten Nederland — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.i.nl | 72a I | Pensioen en uitkeringen buiten Nederland — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.i.wereld | 72a I | Pensioen en uitkeringen buiten Nederland — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.j.nl | 72a J | Resultaat uit overig werk — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.j.wereld | 72a J | Resultaat uit overig werk — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.k.nl | 72a K | Resultaat uit het beschikbaar stellen van bezittingen — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.k.wereld | 72a K | Resultaat uit het beschikbaar stellen van bezittingen — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.l.nl | 72a L | Partneralimentatie en afkoopsommen daarvan — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.l.wereld | 72a L | Partneralimentatie en afkoopsommen daarvan — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.m.nl | 72a M | Periodieke uitkeringen en afkoopsommen daarvan — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.m.wereld | 72a M | Periodieke uitkeringen en afkoopsommen daarvan — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.n.nl | 72a N | Uitkering bredeherwaarderingskapitaalverzekering — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.n.wereld | 72a N | Uitkering bredeherwaarderingskapitaalverzekering — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.o.nl | 72a O | Voordeel uit aanmerkelijk belang — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.o.wereld | 72a O | Voordeel uit aanmerkelijk belang — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.p.nl | 72a P | Zijn voordeel uit sparen en beleggen — belast in Nederland | From Rekenhulp bij vraag 72a letter P | worksheet |
| international.m2025.q72a.p.wereld | 72a P | Zijn voordeel uit sparen en beleggen — wereldinkomen | Per toelichting: copy of 71b A | calculated |
| international.m2025.q72a.q.nl | 72a Q | Tel op: A t/m P. (linkerkolom) | As printed | calculated |
| international.m2025.q72a.q.wereld | 72a Q | Tel op: A t/m P. (rechterkolom) | As printed | calculated |
| international.m2025.q72a.r.nl | 72a R | Reisaftrek openbaar vervoer — belast in Nederland | Partner amount | amount |
| international.m2025.q72a.r.wereld | 72a R | Reisaftrek openbaar vervoer — wereldinkomen | Partner amount | amount |
| international.m2025.q72a.s.nl | 72a S | Trek af: Q min R. (linkerkolom) | As printed | calculated |
| international.m2025.q72a.s.wereld | 72a S | Trek af: Q min R. (rechterkolom) | As printed | calculated |
| international.m2025.q72.s | 72 (vervolg) | S — Neem over van S uit de linkerkolom op de vorige bladzijde. | Copy of 72a S linkerkolom | calculated |
| international.m2025.q72b.a | 72b A | Loon, pensioen en uitkeringen (Binnenlandse periode) | Partner's elders belaste amount | amount |
| international.m2025.q72b.b | 72b B | Opbrengsten als artiest of beroepssporter (Binnenlandse periode) | Partner amount | amount |
| international.m2025.q72b.c | 72b C | Dividend, royalty’s en rente box 1 (Binnenlandse periode) | Partner amount | amount |
| international.m2025.q72b.d | 72b D | Overige inkomsten (Binnenlandse periode) | Partner amount | amount |
| international.m2025.q72b.e | 72b E | Inkomsten box 2 (Binnenlandse periode) | Partner amount | amount |
| international.m2025.q72b.f | 72b F | Elders belast box 1 (Buitenlandse periode) | Partner amount | amount |
| international.m2025.q72b.g | 72b G | Elders belast box 2 (Buitenlandse periode) | Partner amount | amount |
| international.m2025.q72b.h | 72b H | Tel op: A t/m G. | As printed | calculated |
| international.m2025.q72c | 72c | Trek af: S min H. | As printed | calculated |
| international.m2025.q73a | 73a | Hebt u vraag 70c ingevuld? Neem de uitkomst van de berekening over uit de rekenhulp bij vraag 73a in de toelichting. | Whole percent from rekenhulp 73a | worksheet |
| international.m2025.q73b | 73b | Hebt u vraag 72c ingevuld? Neem de uitkomst van de berekening over uit de rekenhulp bij vraag 73b in de toelichting. | Whole percent from rekenhulp 73b | worksheet |
| international.m2025.q73c | 73c | Is de uitkomst van vraag 73a of 73b minder dan 90%? Neem dan de uitkomst over van de berekening uit de rekenhulp bij vraag 73c in de toelichting. | Whole percent; only if 73a or 73b < 90% | worksheet |
| international.m2025.q73d | 73d | Is het antwoord van vraag 73a en 73c minder dan 90%? En bestond uw Nederlandse inkomen uit pensioen, lijfrente of een soortgelijke uitkering? En bent u in uw woonland wegens een laag inkomen geen inkomstenbelasting verschuldigd? Kruis dan het hokje aan. | Tick if all conditions hold | tick |
| international.m2025.q73e | 73e | Is het antwoord van vraag 73b en 73c minder dan 90%? En bestond het Nederlandse inkomen van uw partner uit pensioen, lijfrente of een soortgelijke uitkering? En is hij in zijn woonland wegens een laag inkomen geen inkomstenbelasting verschuldigd? Kruis dan het hokje aan. | Tick if all conditions hold for the partner | tick |

## Aftrekposten — inkomensvoorzieningen en eigen woning (vragen 74–81)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q74a | 74a | Bedrag voor een lijfrente bij gebruik van de jaarruimte | Amount | amount |
| international.m2025.q74b | 74b | Bedrag voor een lijfrente bij gebruik van de reserveringsruimte | Amount | amount |
| international.m2025.q74c | 74c | Bedrag in verband met afname oudedagsreserve niet bij staking | Amount | amount |
| international.m2025.q74d | 74d | Bedrag in verband met afname oudedagsreserve bij staking | Amount | amount |
| international.m2025.q74e | 74e | Bedrag in verband met afwikkeling stakingswinst (geen afname oudedagsreserve). | Amount | amount |
| international.m2025.q74f | 74f | Premies voor lijfrenten voor een meerderjarig invalide kind of kleinkind | Amount | amount |
| international.m2025.q74g | 74g | Premies voor arbeidsongeschiktheidsverzekeringen (niet de premies voor de Zorgverzekeringswet). | Amount | amount |
| international.m2025.q74h | 74h | Tel op: 74a t/m 74g. Uitgaven voor inkomensverzekeringen | As printed. Review: the total is printed as "inkomensverzekeringen"; the question and 74i/74j say "inkomensvoorzieningen" | calculated |
| international.m2025.q74i | 74i | Uitgaven voor inkomensvoorzieningen over de binnenlandse periode | Split of 74h | amount |
| international.m2025.q74j | 74j | Uitgaven voor inkomensvoorzieningen over de buitenlandse periode | Split of 74h | amount |
| international.m2025.q74k | 74k | Hebt u bij vraag 74c, 74d of 74e bedragen ingevuld die u betaalde na 31 december 2025 maar vóór 1 juli 2026? En wilt u die bedragen in 2025 aftrekken? Vermeld dan het totaal van die bedragen. | Total paid 1-1-2026 to 30-6-2026 | amount |
| international.m2025.q74l | 74l | Hebt u bij vraag 74c, 74d of 74e bedragen ingevuld die u betaalde na emigratie in 2025 maar vóór 1 juli 2026? En wilt u die bedragen in 2025 aftrekken in de periode dat u in 2025 in Nederland woonde? Kruis dan het hokje aan. | Tick if applicable | tick |
| international.m2025.q75a | 75a | Verkoopprijs van de verkochte woning min de verkoopkosten | Amount | amount |
| international.m2025.q75b | 75b | Eigenwoningschuld van de verkochte woning | Amount | amount |
| international.m2025.q75c | 75c | Trek af: 75a min 75b. Overwaarde van de verkochte woning. | As printed (±) | calculated |
| international.m2025.q75d | 75d | Aankoopprijs van de gekochte woning, inclusief de aankoopkosten | Amount | amount |
| international.m2025.q75e | 75e | Kosten voor onderhoud of verbouwing van uw eigen woning | Amount | amount |
| international.m2025.q76a | 76a | Waarde van schuld 1 op 31 december 2025 | Eigenwoningschuld 1 | amount |
| — | 76a–76d | Nummer hypotheek of lening | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q76a.rente | 76a | Aftrekbare (hypotheek)rente van deze schuld | Schuld 1 | amount |
| international.m2025.q76b | 76b | Waarde van schuld 2 op 31 december 2025 | Eigenwoningschuld 2 | amount |
| international.m2025.q76b.rente | 76b | Aftrekbare (hypotheek)rente van deze schuld | Schuld 2 | amount |
| international.m2025.q76c | 76c | Waarde van schuld 3 op 31 december 2025 | Eigenwoningschuld 3 | amount |
| international.m2025.q76c.rente | 76c | Aftrekbare (hypotheek)rente van deze schuld | Schuld 3 | amount |
| international.m2025.q76d | 76d | Waarde van schuld 4 op 31 december 2025 | Eigenwoningschuld 4 | amount |
| international.m2025.q76d.rente | 76d | Aftrekbare (hypotheek)rente van deze schuld | Schuld 4 | amount |
| international.m2025.q76e | 76e | Waarde van schuld 1 op 31 december 2025. Let op! U moet ook vraag 80 invullen. | Loan after 31-12-2012 from e.g. family, foreign bank or own bv | amount |
| international.m2025.q76e.omschrijving | 76e | Omschrijving van deze schuld | Neutral description (no lender name) | text |
| international.m2025.q76e.rente | 76e | Aftrekbare rente van deze schuld | Amount | amount |
| international.m2025.q76f | 76f | Waarde van schuld 2 op 31 december 2025. Let op! U moet ook vraag 81 invullen. | Second such loan | amount |
| international.m2025.q76f.omschrijving | 76f | Omschrijving van deze schuld | Neutral description | text |
| international.m2025.q76f.rente | 76f | Aftrekbare rente van deze schuld | Amount | amount |
| international.m2025.q76g | 76g | Tel op: 76a t/m 76f. Totaal van de eigenwoningschuld op 31 december 2025 | As printed | calculated |
| international.m2025.q76h | 76h | Restschuld vroegere eigen woning op 31 december 2025 | Per toelichting bij vraag 76h | amount |
| — | 77a | Adres van de eigen woning — Straat en huisnummer, Postcode, Plaats (woning 1 en 2) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q77a.line1.landcode | 77a | Landcode (woning 1) | Country of eigen woning 1 | code |
| international.m2025.q77a.line2.landcode | 77a | Landcode (woning 2) | Country of eigen woning 2 | code |
| international.m2025.q77b.line1.waarde | 77b | WOZ-waarde van de eigen woning (regel 1) | WOZ value woning 1 | amount |
| international.m2025.q77b.line1.periode | 77b | Periode (regel 1) | dd-mm-2025 t/m dd-mm-2025 | date |
| international.m2025.q77b.line2.waarde | 77b | WOZ-waarde van de eigen woning (regel 2) | WOZ value woning 2 | amount |
| international.m2025.q77b.line2.periode | 77b | Periode (regel 2) | Period | date |
| international.m2025.q77c | 77c | Eigenwoningforfait. | Per toelichting bij vraag 77c | worksheet |
| international.m2025.q77d | 77d | Verzoekt u om de helft van een uitkering uit een kapitaalverzekering eigen woning of spaarrekening eigen woning over te dragen aan uw fiscale partner? Kruis dan het hokje aan. | Tick if requested | tick |
| international.m2025.q77e | 77e | Verzoekt u om de helft van een uitkering uit een kapitaalverzekering eigen woning of spaarrekening eigen woning van uw fiscale partner over te dragen aan uzelf? Kruis dan het hokje aan. | Tick if requested | tick |
| international.m2025.q77f | 77f | Belastbaar deel van een uitkering uit een kapitaalverzekering eigen woning of een spaarrekening eigen woning | Amount | amount |
| international.m2025.q77g | 77g | Totale huuropbrengst tijdelijke verhuur eigen woning | Amount | amount |
| international.m2025.q77h | 77h | Totale kosten tijdelijke verhuur eigen woning | Amount | amount |
| international.m2025.q77i | 77i | Trek af: 77g min 77h. Voordelen tijdelijke verhuur | As printed | calculated |
| international.m2025.q77j | 77j | Bereken: 70% van 77i. Inkomsten uit tijdelijke verhuur | As printed | calculated |
| international.m2025.q77k | 77k | Tel op: 77c plus 77f plus 77j. Totaal inkomsten uit de eigen woning | As printed | calculated |
| international.m2025.q77l | 77l | Maakt u bij vraag 77f gebruik van een vrijstelling voor een uitkering uit een kapitaalverzekering eigen woning of een spaarrekening eigen woning? Vul dan de in 2025 gebruikte vrijstelling in, ook als de uitkering helemaal was vrijgesteld. | Exemption used | amount |
| international.m2025.q77m | 77m | Maakt uw fiscale partner bij vraag 77f gebruik van een vrijstelling … Vul dan de in 2025 gebruikte vrijstelling in, ook als de uitkering helemaal was vrijgesteld. | Partner's exemption used | amount |
| international.m2025.q78a | 78a | Totaal inkomsten uit de eigen woning. Neem over van vraag 77k. | Copy of 77k | calculated |
| international.m2025.q78b | 78b | Aftrekbare rente eigenwoningschuld. | Per toelichting | amount |
| international.m2025.q78c | 78c | Aftrekbare financieringskosten eigen woning | Amount | amount |
| international.m2025.q78d | 78d | Aftrekbare periodieke betalingen voor erfpacht, opstal of beklemming eigen woning | Amount | amount |
| international.m2025.q78e | 78e | Aftrekbare rente restschuld vroegere eigen woning. | Per toelichting bij vraag 78e | amount |
| international.m2025.q78f | 78f | Tel op: 78b t/m 78e. Tussensaldo aftrekposten eigen woning | As printed | calculated |
| international.m2025.q78g | 78g | Restant terugontvangen (boete)rente eigenwoningschuld. | Per toelichting | amount |
| international.m2025.q78h | 78h | Trek af: 78f min 78g. Saldo aftrekposten eigen woning | As printed (±) | calculated |
| international.m2025.q78i | 78i | Trek af: 78a min 78h. Saldo inkomsten en aftrekposten eigen woning. | As printed (±) | calculated |
| international.m2025.q78j | 78j | Uw aandeel in de inkomsten uit eigen woning. | Own allocated share per toelichting | amount |
| international.m2025.q78k | 78k | Uw aandeel in de aftrekposten eigen woning. | Own allocated share per toelichting | amount |
| international.m2025.q78l | 78l | Trek af: 78j min 78k. Het saldo van de inkomsten en aftrekposten eigen woning dat u aangeeft. | As printed (±) | calculated |
| international.m2025.q78m | 78m | Saldo inkomsten en aftrekposten eigen woning over de binnenlandse periode | Split of 78l (±) | amount |
| international.m2025.q78n | 78n | Saldo inkomsten en aftrekposten eigen woning over de buitenlandse periode | Split of 78l (±) | amount |
| international.m2025.q79a | 79a | Saldo omdat u geen of een kleine woningschuld had. Neem over uit de rekenhulp bij vraag 79a in de toelichting. | From rekenhulp 79a | worksheet |
| international.m2025.q79b | 79b | Aftrek omdat u geen of een kleine woningschuld had. Neem over uit de rekenhulp bij vraag 79a in de toelichting. | From rekenhulp 79a | worksheet |
| international.m2025.q79c | 79c | Aftrek omdat u geen of een kleine woningschuld had over de binnenlandse periode | Split of 79b | amount |
| international.m2025.q79d | 79d | Aftrek omdat u geen of een kleine woningschuld had over de buitenlandse periode | Split of 79b | amount |
| — | 80a | Naam leningverstrekker | Entered by the taxpayer directly; never collected | personal |
| — | 80b | Voorletters en tussenvoegsel (optioneel) | Entered by the taxpayer directly; never collected | personal |
| — | 80c | Burgerservicenummer (bsn) of RSIN | Entered by the taxpayer directly; never collected | personal |
| — | 80d | Buitenlands fiscaal identificatienummer (TIN) | Entered by the taxpayer directly; never collected | personal |
| — | 80e | Straatnaam | Entered by the taxpayer directly; never collected | personal |
| — | 80f | Huisnummer en toevoeging | Entered by the taxpayer directly; never collected | personal |
| — | 80g | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | 80h | Landcode. | Part of the lender's identifying data; entered by the taxpayer directly; never collected | personal |
| international.m2025.q80i | 80i | Omschrijving van deze schuld. Neem over van vraag 76e. | Same neutral description as 76e | text |
| — | 80j | Leningnummer (optioneel) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q80k | 80k | Valuta. | 3-letter valutacode (foreign-currency loan only) | code |
| international.m2025.q80l | 80l | Bedrag van de lening op de ingangsdatum in buitenlandse valuta | Amount in the foreign currency (not euro) | amount |
| international.m2025.q80m | 80m | Totale waarde van de lening op de ingangsdatum | Euro value per toelichting bij vraag 80m | amount |
| international.m2025.q80n | 80n | Ingangsdatum lening | Date | date |
| international.m2025.q80p | 80p | Einddatum lening | Date (the form has no 80o) | date |
| international.m2025.q80q | 80q | Rentepercentage. | NN,NN % per toelichting | percentage |
| international.m2025.q80r | 80r | Geef aan op welke wijze de lening werd afgelost | Tick one: Annuïtair / Lineair / Overig | tick |
| international.m2025.q80s | 80s | Totale waarde van de lening op 31 december 2025 in buitenlandse valuta. | Foreign-currency amount | amount |
| international.m2025.q80t | 80t | Totale waarde van de lening op 31 december 2025. | Euro value per toelichting bij vraag 80t | amount |
| international.m2025.q80u | 80u | Uw deel van de totale waarde van de lening op 31 december 2025. | Euro value per toelichting bij vraag 80u | amount |
| international.m2025.q80v | 80v | Waarde van de eigenwoningschuld op 31 december 2025. Neem over van vraag 76e. | Copy of 76e | calculated |
| international.m2025.q80w | 80w | Aftrekbare rente in 2025 voor dit deel van deze eigenwoningschuld. Neem over van vraag 76e. | Copy of the 76e rente box | calculated |
| — | 81a | Naam leningverstrekker | Entered by the taxpayer directly; never collected | personal |
| — | 81b | Voorletters en tussenvoegsel (optioneel) | Entered by the taxpayer directly; never collected | personal |
| — | 81c | Burgerservicenummer (bsn) of RSIN | Entered by the taxpayer directly; never collected | personal |
| — | 81d | Buitenlands fiscaal identificatienummer (TIN) | Entered by the taxpayer directly; never collected | personal |
| — | 81e | Straatnaam | Entered by the taxpayer directly; never collected | personal |
| — | 81f | Huisnummer en toevoeging | Entered by the taxpayer directly; never collected | personal |
| — | 81g | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | 81h | Landcode. | Part of the lender's identifying data; entered by the taxpayer directly; never collected | personal |
| international.m2025.q81i | 81i | Omschrijving van deze schuld. Neem over van vraag 76f. | Same neutral description as 76f | text |
| — | 81j | Leningnummer (optioneel) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q81k | 81k | Valuta. | 3-letter valutacode | code |
| international.m2025.q81l | 81l | Bedrag van de lening op de ingangsdatum in buitenlandse valuta | Foreign-currency amount | amount |
| international.m2025.q81m | 81m | Totale waarde van de lening op de ingangsdatum | Euro value | amount |
| international.m2025.q81n | 81n | Ingangsdatum lening | Date | date |
| international.m2025.q81p | 81p | Einddatum lening | Date (the form has no 81o) | date |
| international.m2025.q81q | 81q | Rentepercentage. | NN,NN % | percentage |
| international.m2025.q81r | 81r | Geef aan op welke wijze de lening werd afgelost | Tick one: Annuïtair / Lineair / Overig | tick |
| international.m2025.q81s | 81s | Totale waarde van de lening op 31 december 2025 in buitenlandse valuta. | Foreign-currency amount | amount |
| international.m2025.q81t | 81t | Totale waarde van de lening op 31 december 2025. | Euro value | amount |
| international.m2025.q81u | 81u | Uw deel van de totale waarde van de lening op 31 december 2025. | Euro value | amount |
| international.m2025.q81v | 81v | Waarde van de eigenwoningschuld op 31 december 2025. Neem over van vraag 76f. | Copy of 76f | calculated |
| international.m2025.q81w | 81w | Aftrekbare rente in 2025 voor dit deel van deze eigenwoningschuld. Neem over van vraag 76f. | Copy of the 76f rente box | calculated |

## Drempelinkomen (vragen 82–83)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q82a | 82a | Uitgaven inkomensvoorzieningen in Nederland en buiten Nederland samen (wereldinkomen). | Buitenlandse periode, worldwide | amount |
| international.m2025.q82b | 82b | Saldo inkomsten en aftrekposten eigen woning buiten Nederland | Amount | amount |
| international.m2025.q82c | 82c | Aftrek vanwege geen of een kleine eigenwoningschuld buiten Nederland | Amount | amount |
| international.m2025.q82d | 82d | Drempelinkomen. Neem over uit de rekenhulp bij vraag 82 in de toelichting. | From rekenhulp 82 | worksheet |
| international.m2025.q83a | 83a | Neem over: S uit de rechterkolom van vraag 72b. | Review: the rechterkolom S is printed under 72a (the 72b page carries only the linkerkolom S) — take 72a S rechterkolom | calculated |
| international.m2025.q83b | 83b | Negatieve persoonsgebonden aftrek. | Partner amount | amount |
| international.m2025.q83c | 83c | Afkoop lijfrente of andere negatieve inkomensvoorzieningen. | Partner amount | amount |
| international.m2025.q83d | 83d | Het saldo inkomsten en aftrekposten eigen woning dat uw fiscale partner aangeeft. | Partner amount (±) | amount |
| international.m2025.q83e | 83e | Tel op: 83a t/m 83d. | As printed | calculated |
| international.m2025.q83f | 83f | Aftrek vanwege geen of een kleine eigenwoningschuld. | Partner amount | amount |
| international.m2025.q83g | 83g | Uitgaven voor inkomensvoorzieningen | Partner amount | amount |
| international.m2025.q83h | 83h | Tel op: 83f plus 83g. | As printed | calculated |
| international.m2025.q83i | 83i | Trek af: 83e min 83h. Drempelinkomen van uw fiscale partner | As printed | calculated |

## Persoonsgebonden aftrek en wereldinkomen (vragen 84–90)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q84a | 84a | Aftrek betaalde partneralimentatie en andere onderhoudsverplichtingen | Amount (Belgian residents: pro-rata) | amount |
| international.m2025.q84b | 84b | Betaalde partneralimentatie of andere onderhoudsverplichtingen over de binnenlandse periode | Split of 84a | amount |
| international.m2025.q84c | 84c | Betaalde partneralimentatie of andere onderhoudsverplichtingen over de buitenlandse periode | Split of 84a | amount |
| — | 84d | Gegevens van de persoon aan wie u of uw fiscale partner in 2025 partneralimentatie of andere onderhoudsverplichtingen heeft betaald — Voorletter(s) en naam, Straat en huisnummer, Postcode en plaats, Landcode, Geboortedatum, Burgerservicenummer | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q85a | 85a | Aftrek uitgaven voor tijdelijk verblijf thuis van ernstig gehandicapten van 21 jaar of ouder. Neem over uit de rekenhulp bij vraag 85 in de toelichting. | From rekenhulp 85 | worksheet |
| international.m2025.q85b | 85b | Uitgaven voor tijdelijk verblijf thuis van ernstig gehandicapten over de binnenlandse periode | Split of 85a | amount |
| international.m2025.q85c | 85c | Uitgaven voor tijdelijk verblijf thuis van ernstig gehandicapten over de buitenlandse periode | Split of 85a | amount |
| international.m2025.q86a | 86a | Uitgaven specifieke zorgkosten. Neem over uit de rekenhulp bij vraag 86 in de toelichting. | From rekenhulp 86 | worksheet |
| international.m2025.q86b | 86b | Uitgaven voor specifieke zorgkosten over de binnenlandse periode | Split of 86a | amount |
| international.m2025.q86c | 86c | Uitgaven voor specifieke zorgkosten over de buitenlandse periode | Split of 86a | amount |
| international.m2025.q87a | 87a | Aftrek studiekosten en andere scholingsuitgaven | Amount | amount |
| international.m2025.q87b | 87b | Studiekosten en andere scholingsuitgaven over de binnenlandse periode | Split of 87a | amount |
| international.m2025.q87c | 87c | Studiekosten en andere scholingsuitgaven over de buitenlandse periode | Split of 87a | amount |
| international.m2025.q88a | 88a | Aftrek giften. Neem over uit de rekenhulp bij vraag 88 in de toelichting. | From rekenhulp 88 | worksheet |
| international.m2025.q88b | 88b | Giften over de binnenlandse periode | Split of 88a | amount |
| international.m2025.q88c | 88c | Giften over de buitenlandse periode | Split of 88a | amount |
| international.m2025.q89a | 89a | Restant persoonsgebonden aftrek over vorige jaren | Amount | amount |
| international.m2025.q90a.a | 90a A | Uitgaven voor specifieke zorgkosten. | Buitenlandse periode, per toelichting bij vraag 86 en 90a | amount |
| international.m2025.q90a.b | 90a B | Studiekosten en andere scholingsuitgaven. | Per toelichting bij vraag 87 en 90a | amount |
| international.m2025.q90a.c | 90a C | Giften. | Per toelichting bij vraag 88 en 90a | amount |
| international.m2025.q90a.d | 90a D | Betaalde partneralimentatie (pro-rata deel België). | Per toelichting bij vraag 90a | amount |
| international.m2025.q90a.e | 90a E | Uitgaven voor tijdelijk verblijf thuis ernstig gehandicapten (pro-rata deel België) | Per toelichting bij vraag 90a | amount |
| international.m2025.q90a.f | 90a F | Tel op: A t/m E. (90a) | As printed | calculated |
| international.m2025.q90b.a | 90b A | Neem over: 82d. Uw drempelinkomen | Copy of 82d | calculated |
| international.m2025.q90b.b | 90b B | Tel op: vraag 84 t/m 89. Persoonsgebonden aftrek | As printed | calculated |
| international.m2025.q90b.c | 90b C | Neem over van vraag 90a letter F. Is deze vraag niet ingevuld, dan vult u hier niets in. | Copy of 90a F | calculated |
| international.m2025.q90b.d | 90b D | Tel op: B plus C. | As printed | calculated |
| international.m2025.q90b.e | 90b E | Trek af: A min D. Uw wereldinkomen (90b) | As printed | calculated |

## Bijzondere situaties en te verrekenen voorheffingen (vragen 91–96)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q91a | 91a | Hadden u, uw fiscale partner of uw minderjarige kinderen in 2025 vermogen ondergebracht in een afgezonderd particulier vermogen (APV)? … Kruis dan het hokje aan en vul hieronder de gegevens in. | Tick if any APV situation applies | tick |
| — | 91a | De volledige naam van het APV | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q91a.landcode | 91a | Landcode | Country of the APV | code |
| international.m2025.q91b | 91b | Was het APV een onderneming? Kruis dan het hokje aan … | Tick if the APV was an onderneming | tick |
| international.m2025.q91c | 91c | Moest deze onderneming winstbelasting betalen? Kruis dan het hokje aan … | Tick if subject to winstbelasting | tick |
| international.m2025.q91d | 91d | Omschrijf de activiteiten van de onderneming | Short description of activities | text |
| international.m2025.q91e.box1 | 91e | Box 1: inkomen uit werk en woning | APV amount; also report in box 1 | amount |
| international.m2025.q91e.box2_voordeel | 91e | Box 2: voordeel uit aanmerkelijk belang | APV amount; also report in box 2 | amount |
| international.m2025.q91e.box2_waarde | 91e | Box 2: waarde op 1 januari 2025 | APV value | amount |
| international.m2025.q91e.box3_waarde | 91e | Box 3: waarde op 1 januari 2025 | APV value; also report in box 3 | amount |
| international.m2025.q92a | 92a | Alleen over de binnenlandse periode — Nederlandse dividendbelasting die in 2025 is ingehouden op dividend van u, uw fiscale partner en uw minderjarige kinderen. En te verrekenen Nederlandse kansspelbelasting over de binnenlandse periode van uzelf | Withheld Dutch tax to be credited | amount |
| international.m2025.q92b | 92b | Alleen over de buitenlandse periode — Nederlandse dividendbelasting die in 2025 is ingehouden op dividend op aandelen die tot uw onderneming of aanmerkelijk belang behoorden. Of Nederlandse kansspelbelasting die is ingehouden op opbrengsten die belast zijn voor de inkomstenbelasting | Withheld Dutch tax to be credited | amount |
| international.m2025.q93a | 93a | Kiest u voor toepassing van de compensatieregeling in het verdrag met Duitsland? Kruis dan het hokje aan. | Tick if chosen | tick |
| international.m2025.q93b | 93b | Hebt u vraag 93a aangekruist? Geef dan de Lohnsteuer aan die in Duitsland op uw loon is ingehouden. | Withheld German Lohnsteuer in euro | amount |
| international.m2025.q94a | 94a | Bedrag van de verschuldigde revisierente | Amount — only from a supplied figure with provenance; never computed | amount |
| — | 95a–95f | Naam verzekeraar; Polisnummer (every 95 line) | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q95a.line1.ewp | 95a | E / W / P (regel 1) | Tick E (eigen beheer BV), W (waarde in het economisch verkeer) or P (betaalde premies) | tick |
| international.m2025.q95a.line1.bedrag | 95a | Te conserveren inkomen (regel 1) — Waarde van uw opgebouwde pensioenaanspraken in Nederland op het moment van emigratie | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95a.line2.ewp | 95a | E / W / P (regel 2) | Tick | tick |
| international.m2025.q95a.line2.bedrag | 95a | Te conserveren inkomen (regel 2) | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95a.line3.ewp | 95a | E / W / P (regel 3) | Tick | tick |
| international.m2025.q95a.line3.bedrag | 95a | Te conserveren inkomen (regel 3) | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95a.line4.ewp | 95a | E / W / P (regel 4) | Tick | tick |
| international.m2025.q95a.line4.bedrag | 95a | Te conserveren inkomen (regel 4) | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95b.ewp | 95b | E / W / P | Tick | tick |
| international.m2025.q95b.bedrag | 95b | Te conserveren inkomen — Waarde van de aanspraken op inkomensvoorzieningen, bijvoorbeeld lijfrenten, op het moment van emigratie | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95c.ewp | 95c | E / W / P | Tick | tick |
| international.m2025.q95c.bedrag | 95c | Te conserveren inkomen — Waarde van uw buiten Nederland ondergebrachte pensioenaanspraken | Amount (also for non-emigrants) — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95d.ewp | 95d | E / W / P | Tick | tick |
| international.m2025.q95d.bedrag | 95d | Te conserveren inkomen — Waarde van uw kapitaalverzekering eigen woning op het moment van emigratie | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95e.ewp | 95e | E / W / P | Tick | tick |
| international.m2025.q95e.bedrag | 95e | Te conserveren inkomen — Waarde van uw buiten Nederland ondergebrachte lijfrenteaanspraken in de binnenlandse periode | Amount (also for non-emigrants) — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95f.ewp | 95f | E / W / P | Tick | tick |
| international.m2025.q95f.bedrag | 95f | Te conserveren inkomen — Waarde van uw buiten Nederland ondergebrachte lijfrenteaanspraken in de buitenlandse periode | Amount (also for non-emigrants) — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95.totaal_box1 | 95 (na 95f) | Tel op: alle ingevulde bedragen van de vragen 95a t/m 95f. Totaal te conserveren inkomen box 1 | As printed | calculated |
| international.m2025.q95g.line1.omschrijving | 95g | Omschrijving van het aanmerkelijk belang (regel 1) — Te conserveren inkomen: vervreemdingsvoordeel bij emigratie | Share class only; no company name | text |
| international.m2025.q95g.line1.bedrag | 95g | Te conserveren inkomen (regel 1) | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95g.line2.omschrijving | 95g | Omschrijving van het aanmerkelijk belang (regel 2) | Share class only | text |
| international.m2025.q95g.line2.bedrag | 95g | Te conserveren inkomen (regel 2) | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95h.line1.omschrijving | 95h | Omschrijving van het aanmerkelijk belang (regel 1) — Te conserveren inkomen uit aanmerkelijk belang over de buitenlandse periode. | Share class only | text |
| international.m2025.q95h.line1.bedrag | 95h | [bedrag regel 1] | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95h.line2.omschrijving | 95h | Omschrijving van het aanmerkelijk belang (regel 2) | Share class only | text |
| international.m2025.q95h.line2.bedrag | 95h | [bedrag regel 2] | Amount — only from a supplied figure with provenance; never computed | amount |
| international.m2025.q95.totaal_box2 | 95 (na 95h) | Tel op: alle ingevulde bedragen van de vragen 95g en 95h. Totaal te conserveren inkomen box 2 | As printed | calculated |
| international.m2025.q96a | 96a | Werkte u in 2025 in België in loondienst en kon u gebruikmaken van de algemene compensatieregeling? Kruis dan het hokje aan. | Tick | tick |
| international.m2025.q96b | 96b | Werkte u in 2025 in België in loondienst en kon u gebruikmaken van de bijzondere compensatieregeling? Kruis dan het hokje aan. | Tick | tick |
| international.m2025.q96c | 96c | Hebt u vraag 96b aangekruist en veranderde u in 2025 in België van werkgever? Kruis dan het hokje aan. | Tick | tick |
| international.m2025.q96d | 96d | Verschuldigde Belgische belasting en opcentiemen en/of ingehouden bedrijfsvoorheffing in 2025 | Amount | amount |

## Premie-inkomen en arbeidsinkomen (vragen 97–101)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q97a | 97a | Belastbare winst uit onderneming | Worldwide, whole 2025 (±) | amount |
| international.m2025.q97b | 97b | Loon en ziektewetuitkeringen uit Nederland | Whole 2025 | amount |
| international.m2025.q97c | 97c | AOW, pensioen en andere uitkeringen uit Nederland (inclusief afkoopsommen) | Amount | amount |
| international.m2025.q97d | 97d | Loon en dergelijke buiten Nederland | Amount | amount |
| international.m2025.q97e | 97e | Pensioen en uitkeringen buiten Nederland | Amount | amount |
| international.m2025.q97f | 97f | Resultaat uit overig werk | Amount (±) | amount |
| international.m2025.q97g | 97g | Ontvangen partneralimentatie en afkoopsommen daarvan | Amount | amount |
| international.m2025.q97h | 97h | Periodieke uitkeringen en afkoopsommen daarvan | Amount (±) | amount |
| international.m2025.q97i | 97i | Resultaat uit het beschikbaar stellen van bezittingen | Amount (±) | amount |
| international.m2025.q97j | 97j | Uitkering bredeherwaarderingskapitaalverzekering | Amount | amount |
| international.m2025.q97k | 97k | Terugontvangen bedrag of vergoeding voor eerder afgetrokken uitgaven | Amount | amount |
| international.m2025.q97l | 97l | Afkoop lijfrente en andere negatieve uitgaven voor inkomensvoorzieningen | Amount | amount |
| international.m2025.q97m | 97m | Saldo inkomsten en aftrekposten eigen woning. | Amount (±) | amount |
| international.m2025.q97n | 97n | Tel op: 97a t/m 97m. | As printed | calculated |
| international.m2025.q98a | 98a | Betaalde bedragen voor inkomensvoorzieningen | Amount | amount |
| international.m2025.q98b | 98b | Reisaftrek openbaar vervoer | Amount | amount |
| international.m2025.q98c | 98c | Aftrek wegens geen of een kleine eigenwoningschuld | Amount | amount |
| international.m2025.q98d | 98d | Persoonsgebonden aftrek | Amount | amount |
| international.m2025.q98e | 98e | Tel op: 98a t/m 98d. | As printed | calculated |
| international.m2025.q99a | 99a | Neem over van vraag 97n. | Copy of 97n | calculated |
| international.m2025.q99b | 99b | Neem over van vraag 98e. Als u bij vraag 98e niets hebt ingevuld, vul hier dan 0 in. | Copy of 98e or 0 | calculated |
| international.m2025.q99c | 99c | Trek af: 99a min 99b. Premie-inkomen | As printed | calculated |
| international.m2025.q99d | 99d | Ingehouden Nederlandse loonheffing. Let op! Vul deze vraag alleen in als u de Nederlandse loonheffing niet bij vraag 5a, 6a, 6d, 11f of 23e hebt ingevuld. | Amount | amount |
| international.m2025.q100a | 100a | Inkomen dat u bij vraag 97 hebt aangegeven over de periode dat u wel verzekerd was voor de volksverzekeringen, maar waarover in Nederland geen premie verschuldigd is (correctie premie-inkomen) | Amount | amount |
| international.m2025.q100b | 100b | Inkomen dat u bij vraag 97 hebt aangegeven over de periode dat u niet verzekerd was voor de volksverzekeringen (vermindering premie-inkomen) | Amount | amount |
| international.m2025.q100c | 100c | Vrijgesteld inkomen waarover premie volksverzekeringen en inkomensafhankelijke bijdrage Zorgverzekeringswet verschuldigd is. | Per toelichting bij vraag 100c | amount |
| international.m2025.q101a | 101a | Totaal verrekende arbeidskorting | Amount | amount |
| international.m2025.q101b.a | 101b A | Uw inkomsten uit loondienst in Nederland. Neem over van vraag 5a. | Copy of 5a | calculated |
| international.m2025.q101b.b | 101b B | Fooien en andere inkomsten uit loondienst in Nederland. Neem over van vraag 5d. | Copy of 5d | calculated |
| international.m2025.q101b.c | 101b C | Uw inkomsten uit loondienst buiten Nederland. Neem over van vraag 8a. | Copy of 8a | calculated |
| international.m2025.q101b.d | 101b D | Winst uit onderneming: winst vóór ondernemersaftrek. Neem over van vraag 21a. | Copy of 21a (±) | calculated |
| international.m2025.q101b.e | 101b E | Resultaat uit overig werk. Neem over van vraag 11c. | Copy of 11c (±) | calculated |
| international.m2025.q101b.f | 101b F | Tel op: A tot en met E. | As printed | calculated |
| international.m2025.q101c | 101c | Arbeidsinkomen dat u niet hebt ingevuld in deze aangifte. | Per toelichting bij vraag 101c | amount |
| international.m2025.q101d | 101d | Tel op: F plus 101c. Arbeidsinkomen in Nederland en buiten Nederland samen (wereldarbeidsinkomen) | As printed | calculated |

## Heffingskortingen (vragen 102–107)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q102a | 102a | Voldeed u in 2025 aan de voorwaarden voor uitbetaling van de algemene heffingskorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.m2025.q102b | 102b | Wilt u de algemene heffingskorting via uw voorlopige aanslag laten uitbetalen? Vul dan het Nederlands verzamelinkomen van uw fiscale partner in. | Partner's Dutch verzamelinkomen | amount |
| international.m2025.q103a | 103a | Voldeed u in 2025 aan de voorwaarden voor verhoging van de algemene heffingskorting? Kruis dan het hokje aan. | Tick; only valid with 102a ticked | tick |
| international.m2025.q104a | 104a | Voldeed u in 2025 aan de voorwaarden voor de inkomensafhankelijke combinatiekorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| — | 104b | Vul de geboortedatum in van het jongste kind | Entered by the taxpayer directly; never collected | personal |
| international.m2025.q105a | 105a | Voldeed u in 2025 aan de voorwaarden voor de alleenstaandeouderenkorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.m2025.q106a | 106a | Voldeed u in 2025 aan de voorwaarden voor de jonggehandicaptenkorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.m2025.q107a | 107a | Vrijstelling op 1 januari 2025 in box 3 voor groene beleggingen voor u (en uw fiscale partner). Neem over van vraag 31d. | Copy of 31d | calculated |
| international.m2025.q107b | 107b | Vrijstelling in box 3 voor groene beleggingen die u toerekent aan uzelf | Own share: 107a, part of it or € 0. Review: the 107 gate tests "vraag 36c" (schulden buitenlandse periode); the rendementsgrondslag binnenlandse periode is 34c — map by label | amount |

## Inkomensafhankelijke bijdrage Zvw (vraag 108)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.m2025.q108a | 108a | Is het totaal van vraag 97b plus 97c hoger dan € 75.864? Kruis het hokje dat op u van toepassing is. | Tick Ja (stop) or Nee (→ 108b) | tick |
| international.m2025.q108b | 108b | Was u in 2025 militair? Vermeld dan de periode waarin u actief militair of militair met buitengewoon verlof was. | Period in 2025 | date |
| international.m2025.q108c | 108c | In de winst begrepen Zvw-loon waarover de werkgever inkomensafhankelijke bijdrage Zorgverzekeringswet was verschuldigd | Amount | amount |
| international.m2025.q108d | 108d | Winst behaald als deelvisser (geen eigenaar of mede-eigenaar) | Amount | amount |
| international.m2025.q108e | 108e | Omzetting fiscale oudedagsreserve in een lijfrente niet door staking | Amount | amount |
| international.m2025.q108f | 108f | Omzetting fiscale oudedagsreserve in een lijfrente in verband met staking | Amount | amount |
| international.m2025.q108g | 108g | Niet-Nederlands loon waarover de werkgever geen inkomensafhankelijke bijdrage Zorgverzekeringswet was verschuldigd. | Amount | amount |
| international.m2025.q108h | 108h | Inkomen over de periode waarin u wel verzekerd was voor de Zorgverzekeringswet maar waarover in Nederland geen inkomensafhankelijke bijdrage verschuldigd was (correctie bijdrage-inkomen Zvw) | Amount | amount |
| international.m2025.q108i | 108i | Inkomen over de periode waarin u niet verplicht verzekerd was voor de Zorgverzekeringswet (vermindering bijdrage-inkomen Zvw) | Amount | amount |

## Paper-form limits

- 1c: 2 lines for countries lived in outside Nederland (landcode + periode).
- 5a: 5 employer lines; 6a: 5 uitkeringsinstantie lines; 6d: 2 lines.
- 7a and 7b: 1 organisation line each; 8a and 9a: 2 lines each.
- 29a: 3 share-class lines (soort aandeel + aantal), counted on the rendered
  form page on 17 December 2026.
- 45 and 56: one set of boxes for one onroerende zaak in Nederland; 46: one
  onroerende zaak buiten Nederland. The M toelichting (vraag 45) says that
  with meerdere onroerende zaken you should use the online aangifte.
- 66a: 3 foreign bank-account lines.
- 67c–67i: 1 line per income category (one landcode each); 67g, 67h and 67i
  each take one description.
- 68a, 68b and 68c: 2 lines each.
- 76a–76d: 4 regular eigenwoningschulden; 76e–76f: 2 loans after 31-12-2012
  from e.g. a family member, foreign bank or own bv, specified in vraag 80
  (for 76e) and vraag 81 (for 76f).
- 77a–77b: 2 eigen woningen.
- 91: one APV (name + landcode).
- 95a: 4 pension lines; 95b–95f: 1 line each; 95g and 95h: 2 lines each.
- The form has no 29aa, 80o or 81o; do not invent them.
- Ondernemers must also complete the separate jaarstukkenbladen (cover page);
  those pages are not mapped in this file.
- No supporting documents can be sent with the paper return ("Stuur geen
  bijlagen mee"); everything must fit the printed boxes.
