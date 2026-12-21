# M-biljet 2025 paper-form fields, part 1 of 3: Voorblad and vragen 1–30 (personal situation, Box 1, Box 2)

## Contents

- Voorblad
- Persoonlijke situatie (vragen 1–4)
- Box 1 — Loon, uitkeringen, reisaftrek en overig werk (vragen 5–13)
- Box 1 — Winst uit onderneming (vragen 14–23)
- Box 1 — Alimentatie, periodieke uitkeringen en negatieve aftrekposten (vragen 24–28)
- Box 2 — Aanmerkelijk belang (vragen 29–30)
- Paper-form limits

The other parts of this form: `international-m-2025-box3.md` has vragen 31–66;
`international-m-2025-deductions-other.md` has vragen 67–108. A row can refer
to a question in another part.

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

Verification basis: the full set of tables was built from that official paper
form in October 2026 and re-checked against it by the agent on 16 and 17
December 2026: every row's printed label was compared with the text of the
PDF, every question and lettered sub-question printed on the form was matched
to a row (and every row to a printed question), each row's Kind was compared
with the box printed beside it, and the line counts under Paper-form limits
were counted on the form, using a rendered page where boxes carry no printed
text. No human or tax professional reviewed it.

Question numbers and labels follow the paper form exactly. Printed constants
(fixed amounts, percentages, thresholds) are form label text for matching
only; the knowledge notes and the official form control any rate or threshold.
The online M screens are not public, so every online label, screen order and
pre-fill is a **manual review item**: never present a paper label below as a
portal label.

Field IDs are `international.m2025.q<number><letter>` (lowercase, e.g.
`international.m2025.q5b`). Suffixes in this part: `.line1`..`.lineN` for
repeated lines (e.g. `international.m2025.q5a.line1.loon`), `.loonheffing`,
`.loon`, `.uitkering`, `.afkoopsom`, `.bp` (binnenlandse periode), `.bup`
(buitenlandse periode), `.begin`, `.eind`, `.landcode`, `.periode`,
`.omschrijving`, `.aantal`; `.stap1`..`.stapN` for the tick boxes of a printed
decision schema (in printed order); `voorblad.landcode_woonland` for the one
non-personal voorblad box.

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". "[…]" describes a box that has no printed label of its own
(e.g. an unlabelled total line). A label part in parentheses such as "(regel
1)" names the printed line, column or sub-heading the box stands under. "(±)"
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

## Paper-form limits

- 1c: 2 lines for countries lived in outside Nederland (landcode + periode).
- 5a: 5 employer lines; 6a: 5 uitkeringsinstantie lines; 6d: 2 lines.
- 7a and 7b: 1 organisation line each; 8a and 9a: 2 lines each.
- 29a: 3 share-class lines (soort aandeel + aantal), counted on the rendered
  form page on 17 December 2026.
- The form has no 29aa; do not invent it.
- Ondernemers must also complete the separate jaarstukkenbladen (cover page);
  those pages are not mapped in this file.
- No supporting documents can be sent with the paper return ("Stuur geen
  bijlagen mee"); everything must fit the printed boxes.
