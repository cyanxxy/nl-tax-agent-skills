# C-biljet 2025 — paper-form field reference

**Contents**

Voorblad and personal details · Boxes 1–3 · Deductions and credits · Insurance · Paper-form limits

Source: the official paper form *Aangifte Inkomstenbelasting, Premie
volksverzekeringen, Inkomensafhankelijke bijdrage Zvw 2025* — **C-biljet**
(form code printed on the last page: `IB 315 - 2Z51PL`; 48 PDF pages: cover,
instructions, voorblad and aangiftebladen 1–22). It is the file
`Servicedocumenten/C-biljet 2025.pdf` in the Belastingdienst ODB package
"IHZ VPB Aangifte Biljetten 2025", version v07 (dated 01-05-2026; still the
newest 2025 version on odb.belastingdienst.nl on 16 December 2026):
<https://odb.belastingdienst.nl/wp-content/uploads/2026/05/IHZ-VPB-Biljetten-2025-v07.zip>.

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
The screens of the online aangifte for buitenlandse belastingplichtigen are
not public, so every online label, screen order and pre-fill is a **manual
review item**: never present a paper label below as a portal label.

Field IDs are `international.c2025.q<number><letter>` (lowercase, e.g.
`international.c2025.q4a`). Column suffixes: `.loonheffing`, `.loon`, `.nl`,
`.wereld`, `.begin`, `.eind`, and `.line1`..`.lineN` for repeated lines (e.g.
`international.c2025.q4a.line1.loon`). Where the form prints a column or box
those suffixes do not name, this file uses these additional segments (all match
`[a-z][a-z0-9_]*`): `.uitkering`, `.afkoopsom`, `.landcode`, `.periode`,
`.waarde`, `.rente`, `.omschrijving`, `.tarief`, `.inkomsten`, `.aantal`;
`.stap1`..`.stapN` for the tick boxes of a printed decision schema (in printed
order); `.a`..`.u` for lettered rubrieken (A–U) inside one question; `.box1`,
`.box2_voordeel`, `.box2_waarde`, `.box3_waarde` for 57e;
`voorblad.landcode_woonland` for the one non-personal voorblad box (the
voorblad has no question number). Question 28 has no letter on the form, so
its ID is `international.c2025.q28`.

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". A label part in parentheses such as "(regel 1)",
"(linkerkolom)" or "(Op aankoopdatum)" names the printed line, column or
sub-heading the box stands under. In the two-column worksheets (37c, 38c) the
first row carries the printed column headers; the rows after it repeat them as
the short tags "— belast in Nederland" and "— wereldinkomen". "(±)" means the
form says *Zet een minteken voor het bedrag als dit negatief is* (or similar).
Kind is one of `amount`, `date`, `count`, `percentage`, `code`, `tick`, `text`,
`calculated`, `worksheet` or `personal`; `text` is a short write-in description
box (a kind of income or share, never a name). Kind `personal` rows carry
field_id "—": they are entered by the taxpayer directly and never collected or
mapped. "Review:" marks a printed cross-reference or label that looks wrong;
map by label.

## Voorblad

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| — | Voorblad | Voorletter(s) en naam | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Straat en huisnummer | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Burgerservicenummer | Entered by the taxpayer directly; never collected | personal |
| international.c2025.voorblad.landcode_woonland | Voorblad | Landcode van uw woonland | 3-letter landcode of the country of residence | code |
| — | Voorblad | Geboortedatum | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Telefoonnummer | Entered by the taxpayer directly; never collected | personal |
| — | Voorblad | Ondertekening — Datum / Uw handtekening | Taxpayer dates and signs; never collected (human-only signing) | personal |
| — | Voorblad | Ondertekening fiscale partner — Handtekening fiscale partner | Partner signs; never collected | personal |
| — | Voorblad | Beconnummer belastingconsulent | Entered by the adviser directly; never collected | personal |
| — | Elk aangifteblad | Burgerservicenummer en naam (kopregel van elk losgescheurd aangifteblad) | Entered by the taxpayer directly; never collected | personal |

## Persoonlijke situatie (vragen 1–3)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q1a.line1.landcode | 1a | In welk(e) land(en) woonde u in 2025? Vermeld de landcode en periode. — Landcode | Landcode woonland, regel 1 | code |
| international.c2025.q1a.line1.periode | 1a | Periode (… -2025 t/m … -2025) | Woonperiode regel 1 (dd-mm-2025 t/m dd-mm-2025) | date |
| international.c2025.q1a.line2.landcode | 1a | Landcode | Landcode woonland, regel 2 | code |
| international.c2025.q1a.line2.periode | 1a | Periode | Woonperiode regel 2 | date |
| international.c2025.q1b | 1b | Wat is uw nationaliteit? Vermeld de landcode. | Landcode nationaliteit | code |
| international.c2025.q1c.stap1 | 1c | Was u in 2025 in Nederland verplicht verzekerd voor de volksverzekeringen (AOW, Anw en Wlz) en de Zorgverzekeringswet? | Tick Ja or Nee (Nee → ga verder met 1h) | tick |
| international.c2025.q1c.stap2 | 1c | Geldt uw verzekeringsplicht voor heel 2025 voor alle volksverzekeringen (AOW, Anw en Wlz) en de Zorgverzekeringswet? | Tick Ja (→ 1h) or Nee (→ 1d) | tick |
| international.c2025.q1d | 1d | Was u heel 2025 niet in Nederland verzekerd voor de AOW en de Anw? Kruis dan het hokje aan. | Tick if not insured for AOW/Anw all year | tick |
| international.c2025.q1e | 1e | Vul de periode in waarin u verplicht verzekerd was voor de AOW en de Anw | Insurance period AOW/Anw | date |
| international.c2025.q1f | 1f | Was u heel 2025 niet in Nederland verzekerd voor de Wlz en de Zorgverzekeringswet? Kruis dan het hokje aan. | Tick if not insured for Wlz/Zvw all year | tick |
| international.c2025.q1g | 1g | Vul de periode in waarin u verplicht verzekerd was voor de Wlz en de Zorgverzekeringswet | Insurance period Wlz/Zvw | date |
| international.c2025.q1h.stap1 | 1h | Had u in 2025 inkomsten uit Nederland of bezittingen in Nederland? | Tick Ja or Nee | tick |
| international.c2025.q1h.stap2 | 1h | Woonde u in 2025 in de Europese Unie (EU), IJsland, Liechtenstein of Noorwegen of in Zwitserland? Of op Bonaire, Saba of Sint Eustatius? | Tick Ja or Nee | tick |
| international.c2025.q1h.stap3 | 1h | Voldeed u aan de voorwaarden om kwalificerend buitenlands belastingplichtige te zijn? | Tick Ja or Nee (form: vul de berekening 90%-eis in) | tick |
| international.c2025.q1h.stap4 | 1h | Woonde u in Suriname of op Aruba? | Tick Ja or Nee | tick |
| international.c2025.q1h.stap5 | 1h | Woonde u in 2025 in België en had u in Nederland belast inkomen? | Tick Ja or Nee | tick |
| international.c2025.q1i | 1i | Woonde u in 2025 in 1 van de landen die in de toelichting bij vraag 1i worden genoemd? Vul dan de periode in. | Period in a listed country | date |
| international.c2025.q2a.stap1 | 2a | Had u in 2025 een echtgenoot of huisgenoot? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap2 | 2a | Waren u en uw echtgenoot of huisgenoot beiden kwalificerend buitenlands belastingplichtige? Of woonden u en uw echtgenoot of huisgenoot in België … Of woonde uw echtgenoot in Nederland en voldoet u zelf aan 1 van de hiervoor gestelde vragen? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap3 | 2a | Was u heel 2025 getrouwd? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap4 | 2a | Was u een deel van 2025 getrouwd? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap5 | 2a | Stond u heel 2025 samen op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap6 | 2a | Voldeed u in 2025 samen met een huisgenoot aan 1 of meer van de volgende voorwaarden? … | Tick Ja or Nee | tick |
| international.c2025.q2a.stap7 | 2a | Stond u heel 2025 met deze persoon op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.c2025.q2a.stap8 | 2a | Stond u een deel van 2025 met deze persoon op hetzelfde adres ingeschreven bij de gemeente? | Tick Ja or Nee | tick |
| international.c2025.q2b | 2b | Kiest u er samen voor om heel 2025 elkaars fiscale partner te zijn? | Tick Ja or Nee | tick |
| — | 3a | Voorletter(s) en naam van uw fiscale partner | Entered by the taxpayer directly; never collected | personal |
| — | 3b | Geboortedatum fiscale partner | Entered by the taxpayer directly; never collected | personal |
| — | 3b | Burgerservicenummer fiscale partner | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q3c | 3c | Woonde uw fiscale partner in 2025 in een ander land dan u? Vermeld dan de landcode. | Partner's landcode if different | code |
| international.c2025.q3d | 3d | Is er een verzoek tot echtscheiding of scheiding van tafel en bed ingediend? Vul dan de datum in waarop dit verzoek is ingediend. | Filing date of the request | date |

## Box 1 — Loon, uitkeringen, reisaftrek en overig werk (vragen 4–9)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| — | 4a | Naam van uw werkgever(s) | Entered by the taxpayer directly; never collected (the workpack uses neutral labels such as "werkgever 1") | personal |
| international.c2025.q4a.line1.loonheffing | 4a | Ingehouden Nederlandse loonheffing (regel 1) | Withheld Dutch loonheffing, employer 1 | amount |
| international.c2025.q4a.line1.loon | 4a | Loon (regel 1) | Loon, employer 1 | amount |
| international.c2025.q4a.line2.loonheffing | 4a | Ingehouden Nederlandse loonheffing (regel 2) | Employer 2 | amount |
| international.c2025.q4a.line2.loon | 4a | Loon (regel 2) | Employer 2 | amount |
| international.c2025.q4a.line3.loonheffing | 4a | Ingehouden Nederlandse loonheffing (regel 3) | Employer 3 | amount |
| international.c2025.q4a.line3.loon | 4a | Loon (regel 3) | Employer 3 | amount |
| international.c2025.q4a.line4.loonheffing | 4a | Ingehouden Nederlandse loonheffing (regel 4) | Employer 4 | amount |
| international.c2025.q4a.line4.loon | 4a | Loon (regel 4) | Employer 4 | amount |
| international.c2025.q4a.line5.loonheffing | 4a | Ingehouden Nederlandse loonheffing (regel 5) | Employer 5 | amount |
| international.c2025.q4a.line5.loon | 4a | Loon (regel 5) | Employer 5 | amount |
| international.c2025.q4a.loonheffing | 4a | Totaal (Ingehouden Nederlandse loonheffing) | Sum of lines 1–5 | calculated |
| international.c2025.q4a.loon | 4a | Totaal … 4a (Loon) — Loon, ziektewetuitkering en andere inkomsten uit loondienst in Nederland | Sum of lines 1–5 | calculated |
| international.c2025.q4b | 4b | Fooien en andere inkomsten uit loondienst in Nederland die niet onder de loonheffing vielen | Tips/other employment income without loonheffing | amount |
| — | 5a | Naam van de uitkeringsinstantie(s) | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q5a.line1.loonheffing | 5a | Ingehouden Nederlandse loonheffing (regel 1) | Instantie 1 | amount |
| international.c2025.q5a.line1.uitkering | 5a | Pensioen of uitkering (regel 1) | Instantie 1 | amount |
| international.c2025.q5a.line2.loonheffing | 5a | Ingehouden Nederlandse loonheffing (regel 2) | Instantie 2 | amount |
| international.c2025.q5a.line2.uitkering | 5a | Pensioen of uitkering (regel 2) | Instantie 2 | amount |
| international.c2025.q5a.line3.loonheffing | 5a | Ingehouden Nederlandse loonheffing (regel 3) | Instantie 3 | amount |
| international.c2025.q5a.line3.uitkering | 5a | Pensioen of uitkering (regel 3) | Instantie 3 | amount |
| international.c2025.q5a.line4.loonheffing | 5a | Ingehouden Nederlandse loonheffing (regel 4) | Instantie 4 | amount |
| international.c2025.q5a.line4.uitkering | 5a | Pensioen of uitkering (regel 4) | Instantie 4 | amount |
| international.c2025.q5a.line5.loonheffing | 5a | Ingehouden Nederlandse loonheffing (regel 5) | Instantie 5 | amount |
| international.c2025.q5a.line5.uitkering | 5a | Pensioen of uitkering (regel 5) | Instantie 5 | amount |
| international.c2025.q5a.loonheffing | 5a | Totaal (Ingehouden Nederlandse loonheffing) | Sum of lines 1–5 | calculated |
| international.c2025.q5a.uitkering | 5a | Totaal … 5a — AOW, pensioen, lijfrente en andere uitkeringen uit Nederland en afkoopsommen uit Nederland die onder de loonheffing vielen | Sum of lines 1–5 | calculated |
| — | 5b | Naam van de uitkeringsinstantie(s) | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q5b.line1.loonheffing | 5b | Ingehouden Nederlandse loonheffing (regel 1) | Instantie 1 | amount |
| international.c2025.q5b.line1.afkoopsom | 5b | Afkoopsommen lijfrente (regel 1) | Instantie 1; revisierente case, also vraag 59 | amount |
| international.c2025.q5b.line2.loonheffing | 5b | Ingehouden Nederlandse loonheffing (regel 2) | Instantie 2 | amount |
| international.c2025.q5b.line2.afkoopsom | 5b | Afkoopsommen lijfrente (regel 2) | Instantie 2 | amount |
| international.c2025.q5b.loonheffing | 5b | Totaal (Ingehouden Nederlandse loonheffing) | Sum of lines 1–2 | calculated |
| international.c2025.q5b.afkoopsom | 5b | Totaal … 5b — Afkoopsommen lijfrente waarover u revisierente moet betalen | Sum of lines 1–2 | calculated |
| international.c2025.q6a | 6a | Reisaftrek openbaar vervoer. Neem over uit de rekenhulp in de toelichting bij vraag 6. | From rekenhulp vraag 6 | worksheet |
| international.c2025.q6b | 6b | Vergoedingen van uw werkgever voor het openbaar vervoer. Neem over uit de rekenhulp in de toelichting bij vraag 6. | From rekenhulp vraag 6 | worksheet |
| international.c2025.q6c | 6c | Trek af: 6a min 6b. Totaal reisaftrek openbaar vervoer. Vul 0 in als de uitkomst negatief is. | As printed; minimum 0 | calculated |
| international.c2025.q7a | 7a | Opbrengsten uit overig werk | Gross proceeds, werk in of vanuit Nederland | amount |
| international.c2025.q7b | 7b | Aftrekbare kosten en lasten | Deductible costs | amount |
| international.c2025.q7c | 7c | Trek af: 7a min 7b. Resultaat uit overig werk. | As printed (±) | calculated |
| international.c2025.q7d | 7d | Nederlandse loonheffing die is ingehouden op de bij vraag 7a vermelde opbrengsten die onder de artiesten- of beroepssportersregeling vielen | Withheld loonheffing (artiesten/beroepssporters) | amount |
| international.c2025.q8a | 8a | Opbrengsten uit het beschikbaar stellen van bezittingen | Only bezittingen in Nederland | amount |
| international.c2025.q8b | 8b | Aftrekbare kosten en lasten | Deductible costs | amount |
| international.c2025.q8c | 8c | Vrijstelling. | Exemption per toelichting bij vraag 8c | amount |
| international.c2025.q8d | 8d | Trek af: 8a min 8b min 8c. Resultaat uit het beschikbaar stellen van bezittingen. | As printed (±) | calculated |
| international.c2025.q9a.begin | 9a | Totale waarde onroerende zaken — Boekwaarde op 1 januari 2025 of waarde op de startdatum in 2025 | Not the eigen woning (hoofdverblijf) | amount |
| international.c2025.q9a.eind | 9a | Totale waarde onroerende zaken — Boekwaarde op 31 december 2025 of waarde op de stakingsdatum in 2025 | End value | amount |
| international.c2025.q9b.begin | 9b | Totale waarde overige bezittingen — begin (Alleen invullen als de totale waarde minimaal € 2.500 was.) | Begin value | amount |
| international.c2025.q9b.eind | 9b | Totale waarde overige bezittingen — eind | End value | amount |
| international.c2025.q9c.begin | 9c | Totale waarde schulden — begin (Alleen invullen als de totale waarde minimaal € 2.500 was.) | Begin value | amount |
| international.c2025.q9c.eind | 9c | Totale waarde schulden — eind | End value | amount |
| international.c2025.q9d | 9d | Hebt u de activiteiten, zoals freelancewerkzaamheden, in 2025 doorgeschoven of (gedeeltelijk) gestaakt? Kruis dan het hokje aan. | Tick if applicable | tick |

## Box 1 — Winst uit onderneming (vragen 10–19)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q10a | 10a | Bosbouwvrijstelling en landbouwvrijstelling | Winst in of vanuit Nederland only (vragen 10–19) | amount |
| international.c2025.q10b | 10b | Kwijtscheldingswinstvrijstelling | Amount | amount |
| international.c2025.q10c | 10c | Overige vrijgestelde winstbestanddelen | Amount | amount |
| international.c2025.q10d | 10d | Tel op: 10a t/m 10c. Saldo vrijgestelde winstbestanddelen | As printed | calculated |
| international.c2025.q11a | 11a | Kosten en lasten die niet of gedeeltelijk niet aftrekbaar zijn | Non-deductible part of costs | amount |
| international.c2025.q12a | 12a | Winst uit zeescheepvaart jaarrekening | Amount | amount |
| international.c2025.q12b | 12b | Winst uit zeescheepvaart volgens de tonnageregeling | Amount | amount |
| international.c2025.q12c | 12c | Trek af 12a min 12b. Verschil winst uit zeescheepvaart versus winst naar tonnage | As printed (±) | calculated |
| international.c2025.q13a | 13a | Investeringsaftrek Nederland, Aruba, Curaçao of Sint Maarten | Amount | amount |
| international.c2025.q13b | 13b | Desinvesteringsbijtelling | Amount | amount |
| international.c2025.q13c | 13c | Bereken: 13a min 13b. Totaal investeringsregelingen. | As printed (±) | calculated |
| international.c2025.q14a | 14a | Afname egalisatiereserve | Amount | amount |
| international.c2025.q14b | 14b | Afname herinvesteringsreserve | Amount | amount |
| international.c2025.q14c | 14c | Afname oudedagsreserve | Amount | amount |
| international.c2025.q14d | 14d | Tel op: 14a t/m 14c. Totaal afnames | As printed | calculated |
| international.c2025.q14e | 14e | Toevoeging egalisatiereserve | Amount | amount |
| international.c2025.q14f | 14f | Toevoeging herinvesteringsreserve | Amount | amount |
| international.c2025.q14g | 14g | Tel op: 14e plus 14f. Totaal toevoegingen | As printed | calculated |
| international.c2025.q14h | 14h | Trek af: 14d min 14g. Saldo wijzigingen toelaatbare reserves. | As printed (±) | calculated |
| international.c2025.q15a | 15a | Ondernemingsvermogen op het einde van het boekjaar | Own share; several businesses → totals (±) | amount |
| international.c2025.q15b | 15b | Privé-onttrekkingen | Amount (±) | amount |
| international.c2025.q15c | 15c | Tel op: 15a plus 15b. | As printed | calculated |
| international.c2025.q15d | 15d | Ondernemingsvermogen aan het begin van het boekjaar | Own share (±) | amount |
| international.c2025.q15e | 15e | Privéstortingen | Amount (±) | amount |
| international.c2025.q15f | 15f | Tel op: 15d plus 15e. | As printed | calculated |
| international.c2025.q15g | 15g | Trek af: 15c min 15f. Saldo fiscale winstberekening | As printed (±) | calculated |
| international.c2025.q16a | 16a | Winst uit medegerechtigdheid. | Amount (±) | amount |
| international.c2025.q16b | 16b | Bijtelling maximumverliesbepaling dit jaar | Amount | amount |
| international.c2025.q16c | 16c | Bijtelling maximumverliesbepaling vorig jaar | Amount | amount |
| international.c2025.q17a | 17a | Bereken: 15g-10d+11a-12c-13c+14h+16b-16a-16c. Winst voor ondernemersaftrek | As printed (±) | calculated |
| international.c2025.q18a | 18a | Zelfstandigenaftrek | Amount per knowledge pack conditions | amount |
| international.c2025.q18b | 18b | Startersaftrek | Amount | amount |
| international.c2025.q18c | 18c | Niet-gerealiseerde zelfstandigenaftrek over 2025 | Amount | amount |
| international.c2025.q18d | 18d | In aanmerking te nemen niet-gerealiseerde zelfstandigenaftrek over vorige jaren | Amount | amount |
| international.c2025.q18e | 18e | Bereken: 18a+18b-18c+18d. Gerealiseerde zelfstandigenaftrek | As printed | calculated |
| international.c2025.q18f | 18f | Aftrek speur- en ontwikkelingswerk | Amount | amount |
| international.c2025.q18g | 18g | Meewerkaftrek | Amount | amount |
| international.c2025.q18h | 18h | Startersaftrek bij arbeidsongeschiktheid | Amount | amount |
| international.c2025.q18i | 18i | Stakingsaftrek | Amount | amount |
| international.c2025.q18j | 18j | Tel op: 18e t/m 18i. Totaal ondernemersaftrek | As printed | calculated |
| international.c2025.q19a | 19a | Bereken: 12,70% van (17a-18j). Mkb-winstvrijstelling | As printed | calculated |
| international.c2025.q19b | 19b | Bereken: 16a+17a-18j-19a. Belastbare winst uit onderneming | As printed | calculated |
| international.c2025.q19c | 19c | Ingehouden loonheffing voor in de winst begrepen loon | Withheld loonheffing (verrekende arbeidskorting goes to 65a) | amount |

## Box 1 — Periodieke uitkeringen en negatieve aftrekposten (vragen 20–22)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q20a | 20a | Periodieke overheidsbijdragen voor een woning waarvan u eigenaar was, zoals een Rijksbijdrage eigen woning | Inkomsten uit Nederland only | amount |
| international.c2025.q20b | 20b | Overige periodieke uitkeringen en verstrekkingen waarop geen loonheffing is ingehouden, zoals studietoelagen en uitkeringen in verband met invaliditeit, ziekte of een ongeval, afkoopsommen daarvan en lijfrente-uitkeringen | Amount | amount |
| international.c2025.q20c | 20c | Tel op: 20a plus 20b. Totaal periodieke uitkeringen | As printed | calculated |
| international.c2025.q20d | 20d | Aftrekbare kosten. | Per toelichting bij vraag 20d | amount |
| international.c2025.q20e | 20e | Trek af: 20c min 20d. Periodieke uitkeringen en afkoopsommen daarvan | As printed (±) | calculated |
| international.c2025.q21a | 21a | Terugontvangen bedrag of vergoeding voor een bedrag dat eerder is afgetrokken | Refund of earlier persoonsgebonden aftrek | amount |
| international.c2025.q22a | 22a | Afkoopsommen van lijfrenten die niet onder de loonheffing vielen en andere negatieve uitgaven voor inkomensvoorzieningen | Amount; probably also vraag 59 | amount |
| international.c2025.q22b | 22b | Teruggekregen premies voor een lijfrente of een arbeidsongeschiktheidsverzekering die eerder zijn afgetrokken | Amount | amount |
| international.c2025.q22c | 22c | Tel op: 22a plus 22b. Negatieve uitgaven voor inkomensvoorzieningen | As printed | calculated |

## Box 2 — Aanmerkelijk belang (vragen 23–24)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q23a.line1.omschrijving | 23a | Omschrijving soort aandelen en dergelijke die in 2025 bij het aanmerkelijk belang hoorden van u en uw fiscale partner (regel 1) | Soort aandeel (e.g. 'preferent') only; the vennootschap name is entered by the taxpayer directly; never collected | text |
| international.c2025.q23a.line1.aantal | 23a | Aantal (regel 1) | Number of shares | count |
| international.c2025.q23a.line2.omschrijving | 23a | Omschrijving soort aandelen … (regel 2) | As line 1 | text |
| international.c2025.q23a.line2.aantal | 23a | Aantal (regel 2) | Number of shares | count |
| international.c2025.q23a.line3.omschrijving | 23a | Omschrijving soort aandelen … (regel 3) | As line 1 | text |
| international.c2025.q23a.line3.aantal | 23a | Aantal (regel 3) | Number of shares | count |
| international.c2025.q23b | 23b | Uw schulden bij vennootschappen waarin u of uw fiscale partner een AB had | Only if > € 500.000 gate is Ja | amount |
| international.c2025.q23c | 23c | Schulden van uw fiscale partner bij vennootschappen waarin u of uw fiscale partner een AB had | Amount | amount |
| international.c2025.q23d | 23d | Totaal eigenwoningschuld bij vennootschappen waarin u of uw fiscale partner een AB had. | Amount | amount |
| international.c2025.q23e | 23e | Schulden verbonden personen bij vennootschappen waarin u of uw fiscale partner een AB had. | Amount | amount |
| international.c2025.q23f | 23f | Eigenwoningschulden van verbonden personen bij vennootschappen waarin u of uw fiscale partner een AB had | Amount | amount |
| international.c2025.q23g | 23g | Toegerekende schulden aan u. | Per toelichting bij vraag 23g | amount |
| international.c2025.q23h | 23h | Bereken 23b plus 23c min 23d plus 23g. Totaal schulden bij vennootschappen waarin u of uw fiscale partner een AB had | As printed | calculated |
| international.c2025.q23i | 23i | Totaal schulden bij vennootschappen waarin u of uw fiscale partner een AB had. Neem over van vraag 23h. | Copy of 23h | calculated |
| international.c2025.q23j | 23j | Eerder in Nederlandse heffing betrokken schuld bij AB vennootschappen. | Amount | amount |
| international.c2025.q23k | 23k | Eerder in Nederlandse heffing betrokken fictief regulier voordeel bij partner | Amount | amount |
| international.c2025.q23l | 23l | Toedeling fictief regulier voordeel bij einde partnerschap | Amount | amount |
| international.c2025.q23m | 23m | Maximumbedrag toegestane schulden. | Per toelichting bij vraag 23m | amount |
| international.c2025.q23n | 23n | Trek af 23h min 23m. Fictief regulier voordeel | As printed | calculated |
| international.c2025.q23o | 23o | Toedeling cumulatief saldo fictief regulier voordeel bij einde partnerschap | Amount | amount |
| international.c2025.q23p | 23p | Cumulatief saldo fictief regulier voordeel AB eindstand. Neem over uit de rekenhulp bij vraag 23p. | From rekenhulp 23p | worksheet |
| international.c2025.q23q | 23q | Reguliere voordelen uit het AB | Dividends etc. | amount |
| international.c2025.q23r | 23r | Aftrekbare kosten | Amount | amount |
| international.c2025.q23s | 23s | Bereken: 23n plus 23q min 23r. | As printed (±) | calculated |
| international.c2025.q23t | 23t | Overdrachtsprijs bij verkoop en dergelijke van het AB | Sale price | amount |
| international.c2025.q23u | 23u | Verkrijgingsprijs. Alleen invullen als vraag 23t ingevuld is. | Acquisition price | amount |
| international.c2025.q23v | 23v | Trek af: 23t min 23u. Vervreemdingsvoordeel. | As printed (±) | calculated |
| international.c2025.q23w | 23w | Tel op: 23s plus 23v. Voordeel uit AB. | As printed (±) | calculated |
| international.c2025.q23x | 23x | Het voordeel uit AB dat u zelf aangeeft. Dit is het bedrag bij 23w, een deel ervan of 0. | Own share (±). Review: the printed "Let op! Vul vraag 23u alleen in als u heel 2025 een fiscale partner had." stands directly above 23x and fits 23x (partner allocation), not 23u (verkrijgingsprijs) | amount |
| international.c2025.q23y | 23y | Te conserveren inkomen uit AB. | Per toelichting bij vraag 23y | amount |
| international.c2025.q24a | 24a | Overdracht vanwege schenking | Tick if this doorschuifmogelijkheid applies | tick |
| international.c2025.q24b | 24b | Overgang vanwege erfenis | Tick | tick |
| international.c2025.q24c | 24c | Verdeling nalatenschap | Tick | tick |
| international.c2025.q24d | 24d | Overgang vanwege huwelijksvermogensrecht en verdeling huwelijksgemeenschap | Tick. Review: the PDF text of the C form has no space between "huwelijksvermogensrecht" and "en", so it can print as "huwelijksvermogensrechten verdeling"; the M form (30d) reads "huwelijksvermogensrecht en verdeling" | tick |
| international.c2025.q24e | 24e | Geruisloze terugkeer | Tick | tick |
| international.c2025.q24f | 24f | Bij niet meer aanwezig zijn AB, bij doorschuiving verkrijgingsprijs | Tick | tick |
| international.c2025.q24g | 24g | Vanwege aandelenfusie | Tick | tick |
| international.c2025.q24h | 24h | Vanwege juridische fusie of splitsing | Tick | tick |
| international.c2025.q24i | 24i | Vallen alle aandelen van dit AB onder deze doorschuifmogelijkheid? | Tick Ja or Nee | tick |
| international.c2025.q24j | 24j | Moet of wilt u over de resterende aandelen van dit AB afrekenen? | Tick Ja or Nee | tick |

## Niet of tegen verlaagd tarief belaste Nederlandse inkomsten (vraag 25)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q25a.line1.omschrijving | 25a | Omschrijving inkomsten box 1 (regel 1) | Short description of the income (no names) | text |
| international.c2025.q25a.line1.inkomsten | 25a | Inkomsten (regel 1) | Amount (±) | amount |
| international.c2025.q25a.line2.omschrijving | 25a | Omschrijving inkomsten box 1 (regel 2) | Description | text |
| international.c2025.q25a.line2.inkomsten | 25a | Inkomsten (regel 2) | Amount (±) | amount |
| international.c2025.q25b.line1.omschrijving | 25b | Omschrijving inkomsten box 2 (regel 1) | Description | text |
| international.c2025.q25b.line1.inkomsten | 25b | Inkomsten (regel 1) | Amount (±) | amount |
| international.c2025.q25b.line2.omschrijving | 25b | Omschrijving inkomsten box 2 (regel 2) | Description | text |
| international.c2025.q25b.line2.inkomsten | 25b | Inkomsten (regel 2) | Amount (±) | amount |
| international.c2025.q25c.line1.omschrijving | 25c | Omschrijving inkomsten (regel 1) | Income with a reduced treaty/BRK rate | text |
| international.c2025.q25c.line1.tarief | 25c | Verlaagd tarief (regel 1) | Reduced rate, NN,NN % | percentage |
| international.c2025.q25c.line1.landcode | 25c | Landcode (regel 1) | Treaty country | code |
| international.c2025.q25c.line1.inkomsten | 25c | Inkomsten (regel 1) | Amount | amount |
| international.c2025.q25c.line2.omschrijving | 25c | Omschrijving inkomsten (regel 2) | Description | text |
| international.c2025.q25c.line2.tarief | 25c | Verlaagd tarief (regel 2) | Percentage | percentage |
| international.c2025.q25c.line2.landcode | 25c | Landcode (regel 2) | Treaty country | code |
| international.c2025.q25c.line2.inkomsten | 25c | Inkomsten (regel 2) | Amount | amount |

## Box 3 — Fictief rendement (vragen 26–27)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q26a | 26a | Onroerende zaken in Nederland, zoals een tweede woning, vakantiewoning, of rechten op deze onroerende zaken. | Waarde op 1 januari 2025 | amount |
| international.c2025.q26b | 26b | Winstrechten in Nederland | Waarde op 1 januari 2025 | amount |
| international.c2025.q26c | 26c | Tel op: 26a plus 26b. | As printed | calculated |
| international.c2025.q27a | 27a | Schulden voor onroerende zaken in Nederland | Waarde op 1 januari 2025 | amount |
| international.c2025.q27b | 27b | Schulden voor winstrechten in Nederland | Waarde op 1 januari 2025 | amount |
| international.c2025.q27c | 27c | Tel op: 27a plus 27b. Totale waarde van de schulden op 1 januari 2025 | As printed | calculated |
| international.c2025.q27d | 27d | Drempel. Let op! Vul deze drempel (€ 3.800) alleen in als u in 2025 kwalificerend buitenlands belastingplichtige was. | Fixed amount printed on the form, only for kwalificerend buitenlands belastingplichtige | calculated |
| international.c2025.q27e | 27e | Aftrekbare schulden. Trek af: 27c min 27d. Vul 0 in als de uitkomst negatief is. | As printed | calculated |
| international.c2025.q27f | 27f | Fictief rendement aftrekbare schulden. Neem over uit de rekenhulp bij vraag 27f in de toelichting. | From rekenhulp 27f | worksheet |

## Box 3 — Werkelijk rendement (vragen 28–33)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q28 | 28 | Wilt u of willen u en uw fiscale partner gebruikmaken van het opgeven van het werkelijk rendement? Kruis dan het hokje aan. | Tick to opt for werkelijk rendement (annual 2025 only) | tick |
| international.c2025.q29a | 29a | WOZ-waarde tweede woning in het belastingjaar | Amount | amount |
| international.c2025.q29b | 29b | WOZ-waarde tweede woning in het jaar na het belastingjaar | Amount | amount |
| international.c2025.q29c | 29c | Aankoopdatum tweede woning | Date if bought in 2025 | date |
| international.c2025.q29d | 29d | Verkoopdatum tweede woning | Date if sold in 2025 | date |
| international.c2025.q29e | 29e | Herleide WOZ-waarde (Op 1 januari) | Not bought in 2025 | amount |
| international.c2025.q29f | 29f | Berekende jaarhuur (Op 1 januari) | Amount | amount |
| international.c2025.q29g | 29g | Leegwaarderatio (Op 1 januari) | Percentage per toelichting | percentage |
| international.c2025.q29h | 29h | Waarde onroerende zaak (Op 1 januari) | Amount | amount |
| international.c2025.q29i | 29i | Herleide WOZ-waarde (Op aankoopdatum) | Bought in 2025 | amount |
| international.c2025.q29j | 29j | Berekende jaarhuur (Op aankoopdatum) | Amount | amount |
| international.c2025.q29k | 29k | Leegwaarderatio (Op aankoopdatum) | Percentage | percentage |
| international.c2025.q29l | 29l | Waarde onroerende zaak (Op aankoopdatum) | Amount | amount |
| international.c2025.q29m | 29m | Totaalbedrag van de investeringen | Verbetering/uitbreiding in 2025 | amount |
| international.c2025.q29n | 29n | Bedrag van de investering die heeft geleid tot een stijging van de WOZ-waarde | Amount | amount |
| international.c2025.q29o | 29o | Bedrag van de investering die heeft geleid tot een stijging van de WEV | Amount | amount |
| international.c2025.q29p | 29p | Herleide WOZ-waarde (Op verkoopdatum) | Sold in 2025 | amount |
| international.c2025.q29q | 29q | Berekende jaarhuur (Op verkoopdatum) | Amount | amount |
| international.c2025.q29r | 29r | Leegwaarderatio (Op verkoopdatum) | Percentage | percentage |
| international.c2025.q29s | 29s | Waarde onroerende zaak (Op verkoopdatum) | Amount | amount |
| international.c2025.q29t | 29t | Herleide WOZ-waarde (Op 31 december) | Not sold in 2025 | amount |
| international.c2025.q29u | 29u | Berekende jaarhuur (Op 31 december) | Amount | amount |
| international.c2025.q29v | 29v | Leegwaarderatio (Op 31 december) | Percentage | percentage |
| international.c2025.q29w | 29w | Waarde onroerende zaak (Op 31 december) | Amount | amount |
| international.c2025.q29x | 29x | Ontvangen huur- of pachtopbrengsten | Only if let | amount |
| international.c2025.q29y | 29y | Totaal waardemutaties onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 29y in de toelichting. | From rekenhulp 29y (±) | worksheet |
| international.c2025.q29z | 29z | Werkelijk rendement onroerende zaken in Nederland. Neem over uit de rekenhulp bij vraag 29z in de toelichting. | From rekenhulp 29z (±) | worksheet |
| international.c2025.q30a | 30a | Ontvangen inkomsten | E.g. winstrechten op Nederlandse ondernemingen | amount |
| international.c2025.q30b | 30b | Waarde op 31 december | Amount | amount |
| international.c2025.q30c | 30c | Waarde op 1 januari | Amount | amount |
| international.c2025.q30d | 30d | Waarde stortingen, verkrijging of aankoop | Amount | amount |
| international.c2025.q30e | 30e | Waarde onttrekkingen, vervreemding of verkoop | Amount | amount |
| international.c2025.q30f | 30f | Totaal waardemutaties overige bezittingen. Bereken: 30b min 30c min 30d plus 30e. | As printed (±) | calculated |
| international.c2025.q30g | 30g | Werkelijk rendement overige bezittingen. Tel op: 30a plus 30f. | As printed (±) | calculated |
| international.c2025.q31a | 31a | Betaalde rente | Debt for onroerende zaak in NL (vraag 29) | amount |
| international.c2025.q31b | 31b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.c2025.q31c | 31c | Werkelijk rendement schulden onroerende zaken. Trek af: 31a min 31b. | As printed (±) | calculated |
| international.c2025.q32a | 32a | Betaalde rente | Debt for overige bezittingen (vraag 30) | amount |
| international.c2025.q32b | 32b | Koerswinst of koersverlies en bijzondere waardeveranderingen | Minus sign for koersverlies | amount |
| international.c2025.q32c | 32c | Werkelijk rendement schulden overige bezittingen. Trek af: 32a min 32b. | As printed (±) | calculated |
| international.c2025.q33a | 33a | Totaal werkelijk rendement bezittingen. Neem over uit de rekenhulp bij vraag 33a uit de toelichting. | From rekenhulp 33a (±) | worksheet |
| international.c2025.q33b | 33b | Totaal werkelijk rendement schulden. Neem over uit de de rekenhulp bij vraag 33b uit de toelichting. | From rekenhulp 33b (±) | worksheet |
| international.c2025.q33c | 33c | Saldo werkelijk rendement. Trek af: 33a min 33b. Vul 0 in als de uitkomst negatief is | As printed; minimum 0 | calculated |

## Box 3 — Tijdsgelange berekening, voordeel en peildatumarbitrage (vragen 34–36)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q34a | 34a | Waarde bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 34a | amount |
| international.c2025.q34b | 34b | Berekend rendement over uw bezittingen voor tijdsgelange berekening | Per toelichting | worksheet |
| international.c2025.q34c | 34c | Waarde schulden over uw bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 34a | amount |
| international.c2025.q34d | 34d | Berekend rendement over uw schulden voor tijdsgelange berekening | Per toelichting | worksheet |
| international.c2025.q35a | 35a | Waarde bezittingen. Neem over van vraag 26c. | Copy of 26c | calculated |
| international.c2025.q35b | 35b | Waarde aftrekbare schulden. Neem over van vraag 27e. Als u bij vraag 27e niets hebt ingevuld, vul hier dan 0 in. | Copy of 27e or 0 | calculated |
| international.c2025.q35c | 35c | Trek af: 35a min 35b. Rendementsgrondslag. Vul 0 in als de uitkomst negatief is | As printed; minimum 0 | calculated |
| international.c2025.q35d | 35d | Heffingsvrij vermogen van u en uw eventuele fiscale partner samen | Rule amount from the knowledge pack (partner amount only under partner conditions); not a raw fact | calculated |
| international.c2025.q35e | 35e | Trek af: 35c min 35d. Grondslag sparen en beleggen | As printed; negative → 0 | calculated |
| international.c2025.q35f | 35f | Had u heel 2025 een fiscale partner? Vul dan het deel in van de grondslag sparen en beleggen dat u zelf aangeeft. Dit is het bedrag van 35e, een deel ervan of 0. | Own allocated share | amount |
| international.c2025.q35g | 35g | Belastbaar rendement | From rekenhulp bij vraag 35g | worksheet |
| international.c2025.q35h | 35h | Verhouding van uw aandeel in de grondslag en rendementsgrondslag | From rekenhulp bij vraag 35g, NN,NN % | worksheet |
| international.c2025.q35i | 35i | Uw voordeel uit sparen en beleggen. Vermenigvuldig 35g met 35h. | As printed | calculated |
| international.c2025.q35j | 35j | Vermindering voordeel sparen en beleggen vanwege tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 35g in de toelichting. | From rekenhulp 35g | worksheet |
| international.c2025.q35k | 35k | Trek af: 35i min 35j. Uw voordeel uit sparen en beleggen na tijdsgelange berekening | As printed | calculated |
| international.c2025.q35l | 35l | Saldo werkelijk rendement. Neem over van vraag 33c. | Copy of 33c; 0 → ga naar 35p | calculated |
| international.c2025.q35m | 35m | Verhouding van uw grondslag in de totale grondslag. Neem over uit de rekenhulp bij vraag 35m in de toelichting. | From rekenhulp 35m, NN,NN % | worksheet |
| international.c2025.q35n | 35n | Voordeel uit sparen en beleggen werkelijk rendement. Neem over uit de rekenhulp bij vraag 35m in de toelichting. | From rekenhulp 35m | worksheet |
| international.c2025.q35p | 35p | Toegepast stelsel rendement. | One letter: B (fictief rendement) or C (werkelijk rendement) per toelichting bij vraag 35p. The form has no 35o or 35q | code |
| international.c2025.q35r | 35r | Uw aangeversdeel in het belastbaar rendement. | Per toelichting bij vraag 35r (depends on 35p) | worksheet |
| international.c2025.q35s | 35s | Vermindering voordeel uit sparen en beleggen wegens tijdsgelange berekening. | Per toelichting bij vraag 35s | worksheet |
| international.c2025.q35t | 35t | Uw voordeel uit sparen en beleggen. Trek af: 35r min 35s. | As printed | calculated |
| international.c2025.q36a | 36a | Hebt u in een periode van 3 maanden, met daarin de peildatum 1 januari 2025, bezittingen verkocht en deze vervolgens (gedeeltelijk) weer aangekocht? | Tick Ja or Nee | tick |
| international.c2025.q36b | 36b | Als u vraag 36a met Ja hebt beantwoord. Voor welk bedrag? | Amount | amount |

## Wereldinkomen en 90%-eis (vragen 37–39)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q37a.a | 37a A | Banktegoeden, contant geld en niet-vrijgesteld deel groene spaartegoeden | Worldwide value 1-1-2025, by eigendomsverhouding | amount |
| international.c2025.q37a.b | 37a B | Andere bezittingen zoals beleggingen en onroerende zaken | Worldwide value 1-1-2025 | amount |
| international.c2025.q37a.c | 37a C | Schulden | Worldwide value 1-1-2025 | amount |
| international.c2025.q37a.d | 37a D | Schuldendrempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.c2025.q37a.e | 37a E | Trek af: C min D. Aftrekbare schulden. Vul € 0 in als de uitkomst negatief is. | As printed | calculated |
| international.c2025.q37a.f | 37a F | Bereken: A plus B min E. Rendementsgrondslag | As printed | calculated |
| international.c2025.q37a.g | 37a G | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.c2025.q37a.h | 37a H | Trek af: F min G. Grondslag sparen en beleggen | As printed | calculated |
| international.c2025.q37a.i | 37a I | Rendement banktegoeden etc. Neem over uit de rekenhulp bij vraag 37a in de toelichting. | From rekenhulp 37a | worksheet |
| international.c2025.q37a.j | 37a J | Rendement andere bezittingen. Neem over uit de rekenhulp bij vraag 37a in de toelichting. | From rekenhulp 37a | worksheet |
| international.c2025.q37a.k | 37a K | Rendement schulden. Neem over uit de rekenhulp bij vraag 37a in de toelichting. | From rekenhulp 37a | worksheet |
| international.c2025.q37b.a | 37b A | Waarde van uw bezittingen in box 3, belast in Nederland | Value, by eigendomsverhouding | amount |
| international.c2025.q37b.b | 37b B | Waarde van uw schulden in box 3, belast in Nederland | Value | amount |
| international.c2025.q37b.c | 37b C | Drempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.c2025.q37b.d | 37b D | Trek af: B min C. Vul € 0 in als de uitkomst negatief is. | As printed | calculated |
| international.c2025.q37b.e | 37b E | Trek af: A min D. Rendementsgrondslag box 3, belast in Nederland | As printed | calculated |
| international.c2025.q37b.f | 37b F | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.c2025.q37b.g | 37b G | Trek af: E min F. Grondslag sparen en beleggen. | As printed; negative → 0 and go to 37c | calculated |
| international.c2025.q37b.h | 37b H | Voordeel uit sparen en beleggen in Nederland voor correctie. Neem over uit de rekenhulp bij vraag 37b in de toelichting. | From rekenhulp 37b | worksheet |
| international.c2025.q37b.i | 37b I | Waarde bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 37b | amount |
| international.c2025.q37b.j | 37b J | Berekend rendement over uw bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 37b in de toelichting. | From rekenhulp 37b | worksheet |
| international.c2025.q37b.k | 37b K | Waarde schulden over uw bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 37b | amount |
| international.c2025.q37b.l | 37b L | Berekend rendement over uw schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 37b in de toelichting. | From rekenhulp 37b | worksheet |
| international.c2025.q37b.m | 37b M | Vermindering voordeel uit sparen en beleggen in Nederland. Neem over uit de rekenhulp bij vraag 37b in de toelichting. | From rekenhulp 37b | worksheet |
| international.c2025.q37c.a.nl | 37c A | Belastbare winst uit onderneming — Uw inkomsten belast in Nederland (19b) | Copy of 19b | calculated |
| international.c2025.q37c.a.wereld | 37c A | Belastbare winst uit onderneming — Uw inkomsten in Nederland en buiten Nederland (wereldinkomen) | Worldwide amount | amount |
| international.c2025.q37c.b.nl | 37c B | Loon en ziektewetuitkeringen uit Nederland (4a) | Copy of 4a | calculated |
| international.c2025.q37c.b.wereld | 37c B | Loon en ziektewetuitkeringen uit Nederland — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.c.nl | 37c C | Fooien en andere inkomsten (4b) | Copy of 4b | calculated |
| international.c2025.q37c.c.wereld | 37c C | Fooien en andere inkomsten — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.d.nl | 37c D | AOW, pensioen en andere uitkeringen uit Nederland (5a) | Copy of 5a | calculated |
| international.c2025.q37c.d.wereld | 37c D | AOW, pensioen en andere uitkeringen uit Nederland — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.e.nl | 37c E | Afkoopsommen lijfrente (5b) | Copy of 5b | calculated |
| international.c2025.q37c.e.wereld | 37c E | Afkoopsommen lijfrente — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.f.wereld | 37c F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie | Wereldinkomen column only | amount |
| international.c2025.q37c.g.wereld | 37c G | Vrijgesteld pensioen van de EU | Wereldinkomen column only | amount |
| international.c2025.q37c.h.wereld | 37c H | Loon buiten Nederland | Wereldinkomen column only | amount |
| international.c2025.q37c.i.wereld | 37c I | Pensioen en uitkeringen buiten Nederland | Wereldinkomen column only | amount |
| international.c2025.q37c.j.nl | 37c J | Resultaat uit overig werk (7c) | Copy of 7c | calculated |
| international.c2025.q37c.j.wereld | 37c J | Resultaat uit overig werk — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.k.nl | 37c K | Resultaat uit het beschikbaar stellen van bezittingen (8d) | Copy of 8d | calculated |
| international.c2025.q37c.k.wereld | 37c K | Resultaat uit het beschikbaar stellen van bezittingen — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.l.wereld | 37c L | Partneralimentatie en afkoopsommen daarvan | Wereldinkomen column only | amount |
| international.c2025.q37c.m.nl | 37c M | Periodieke uitkeringen en afkoopsommen daarvan (20e) | Copy of 20e | calculated |
| international.c2025.q37c.m.wereld | 37c M | Periodieke uitkeringen en afkoopsommen daarvan — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.n.wereld | 37c N | Uitkering bredeherwaarderingskapitaalverzekeringen | Wereldinkomen column only | amount |
| international.c2025.q37c.o.nl | 37c O | Voordeel uit aanmerkelijk belang (23t) | Review: printed reference 23t (Overdrachtsprijs) does not match the label; the toelichting points to the voordeel uit AB (23w/23x) — map by label | calculated |
| international.c2025.q37c.o.wereld | 37c O | Voordeel uit aanmerkelijk belang — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.p.nl | 37c P | Voordeel uit sparen en beleggen — belast in Nederland | Per toelichting: 37b H (minus 37b M when 37b I is filled) | calculated |
| international.c2025.q37c.p.wereld | 37c P | Voordeel uit sparen en beleggen — wereldinkomen | From Rekenhulp voordeel uit sparen en beleggen wereldinkomen (bij 37a/38a) | worksheet |
| international.c2025.q37c.q.nl | 37c Q | Tel op: A t/m P. (linkerkolom) | As printed | calculated |
| international.c2025.q37c.q.wereld | 37c Q | Tel op: A t/m P. (rechterkolom) | As printed | calculated |
| international.c2025.q37c.r.nl | 37c R | Reisaftrek openbaar vervoer (6a) | Review: printed reference 6a; the net reisaftrek after employer reimbursements is 6c — map by label | calculated |
| international.c2025.q37c.r.wereld | 37c R | Reisaftrek openbaar vervoer — wereldinkomen | Worldwide amount | amount |
| international.c2025.q37c.s.nl | 37c S | Elders belast box 1 (24a) | Review: printed reference 24a (a doorschuif tick) means 25a (Omschrijving inkomsten box 1) — total of the 25a lines; linkerkolom only | calculated |
| international.c2025.q37c.t.nl | 37c T | Elders belast box 2 (24b) | Review: printed reference 24b means 25b — total of the 25b lines; linkerkolom only | calculated |
| international.c2025.q37c.u.nl | 37c U | Trek af: Q min R min S min T. (linkerkolom) | As printed | calculated |
| international.c2025.q37c.u.wereld | 37c U | Trek af: Q min R min S min T. (rechterkolom) | As printed (no S/T in this column) | calculated |
| international.c2025.q38a.a | 38a A | Banktegoeden, contant geld en niet-vrijgesteld deel groene spaartegoeden | Partner's worldwide value 1-1-2025 | amount |
| international.c2025.q38a.b | 38a B | Andere bezittingen, zoals beleggingen en onroerende zaken | Partner value | amount |
| international.c2025.q38a.c | 38a C | Schulden | Partner value | amount |
| international.c2025.q38a.d | 38a D | Schuldendrempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.c2025.q38a.e | 38a E | Trek af: C min D. Aftrekbare schulden. Vul € 0 in als de uitkomst negatief is. | As printed | calculated |
| international.c2025.q38a.f | 38a F | Bereken: A plus B min E. Rendementsgrondslag | As printed | calculated |
| international.c2025.q38a.g | 38a G | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.c2025.q38a.h | 38a H | Trek af: F min G. Grondslag sparen en beleggen | As printed | calculated |
| international.c2025.q38a.i | 38a I | Rendement banktegoeden etc. Neem over uit de rekenhulp bij vraag 38a in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38a.j | 38a J | Rendement andere bezittingen. Neem over uit de rekenhulp bij vraag 38a in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38a.k | 38a K | Rendement schulden. Neem over uit de rekenhulp bij vraag 38a in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38b.a | 38b A | Waarde van zijn bezittingen in box 3, belast in Nederland | Partner value | amount |
| international.c2025.q38b.b | 38b B | Waarde van zijn schulden in box 3, belast in Nederland | Partner value | amount |
| international.c2025.q38b.c | 38b C | Drempel. Vul € 3.800 in. | Fixed amount printed on the form | calculated |
| international.c2025.q38b.d | 38b D | Trek af: B min C. Vul € 0 in als de uitkomst negatief is. | As printed | calculated |
| international.c2025.q38b.e | 38b E | Trek af: A min D. Rendementsgrondslag box 3, belast in Nederland | As printed | calculated |
| international.c2025.q38b.f | 38b F | Heffingsvrij vermogen. Vul € 57.684 in. | Fixed amount printed on the form | calculated |
| international.c2025.q38b.g | 38b G | Trek af: E min F. Grondslag sparen en beleggen. | As printed; negative → 0 and go to 39 | calculated |
| international.c2025.q38b.h | 38b H | Voordeel uit sparen en beleggen in Nederland voor correctie. Neem over uit de rekenhulp bij vraag 38b in de toelichting. | From rekenhulp 38b | worksheet |
| international.c2025.q38b.i | 38b I | Waarde bezittingen in Nederland voor tijdsgelange berekening. | Per toelichting bij vraag 38b | amount |
| international.c2025.q38b.j | 38b J | Berekend rendement over de bezittingen voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 38b in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38b.k | 38b K | Waarde schulden over de bezittingen in Nederland voor tijdsgelange berekening | Per toelichting bij vraag 38b | amount |
| international.c2025.q38b.l | 38b L | Berekend rendement over de schulden voor tijdsgelange berekening. Neem over uit de rekenhulp bij vraag 38b in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38b.m | 38b M | Vermindering voordeel uit sparen en beleggen in Nederland. Neem over uit de rekenhulp bij vraag 38b in de toelichting. | From rekenhulp | worksheet |
| international.c2025.q38c.a.nl | 38c A | Belastbare winst uit onderneming — Inkomsten van uw partner belast in Nederland | Partner amount | amount |
| international.c2025.q38c.a.wereld | 38c A | Belastbare winst uit onderneming — Inkomsten van uw partner in Nederland en buiten Nederland samen (wereldinkomen) | Partner amount | amount |
| international.c2025.q38c.b.nl | 38c B | Loon en ziektewetuitkeringen uit Nederland — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.b.wereld | 38c B | Loon en ziektewetuitkeringen uit Nederland — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.c.nl | 38c C | Fooien en andere inkomsten — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.c.wereld | 38c C | Fooien en andere inkomsten — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.d.nl | 38c D | AOW, pensioen en andere uitkeringen uit Nederland — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.d.wereld | 38c D | AOW, pensioen en andere uitkeringen uit Nederland — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.e.nl | 38c E | Afkoopsommen lijfrente — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.e.wereld | 38c E | Afkoopsommen lijfrente — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.f.wereld | 38c F | Vrijgestelde inkomsten als werknemer bij een internationale organisatie | Wereldinkomen column only | amount |
| international.c2025.q38c.g.wereld | 38c G | Vrijgesteld pensioen van de EU | Wereldinkomen column only | amount |
| international.c2025.q38c.h.wereld | 38c H | Loon buiten Nederland | Wereldinkomen column only | amount |
| international.c2025.q38c.i.wereld | 38c I | Pensioen en uitkeringen buiten Nederland | Wereldinkomen column only | amount |
| international.c2025.q38c.j.nl | 38c J | Resultaat uit overig werk — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.j.wereld | 38c J | Resultaat uit overig werk — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.k.nl | 38c K | Resultaat uit het beschikbaar stellen van bezittingen — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.k.wereld | 38c K | Resultaat uit het beschikbaar stellen van bezittingen — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.l.wereld | 38c L | Partneralimentatie en afkoopsommen daarvan | Wereldinkomen column only | amount |
| international.c2025.q38c.m.nl | 38c M | Periodieke uitkeringen en afkoopsommen daarvan — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.m.wereld | 38c M | Periodieke uitkeringen en afkoopsommen daarvan — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.n.wereld | 38c N | Uitkering bredeherwaarderingskapitaalverzekeringen | Wereldinkomen column only | amount |
| international.c2025.q38c.o.nl | 38c O | Voordeel uit aanmerkelijk belang — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.o.wereld | 38c O | Voordeel uit aanmerkelijk belang — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.p.nl | 38c P | Voordeel uit sparen en beleggen — belast in Nederland | Per toelichting: 38b H (minus 38b M when 38b I is filled) | calculated |
| international.c2025.q38c.p.wereld | 38c P | Voordeel uit sparen en beleggen — wereldinkomen | From Rekenhulp voordeel uit sparen en beleggen wereldinkomen | worksheet |
| international.c2025.q38c.q.nl | 38c Q | Tel op: A t/m P. (linkerkolom) | As printed | calculated |
| international.c2025.q38c.q.wereld | 38c Q | Tel op: A t/m P. (rechterkolom) | As printed | calculated |
| international.c2025.q38c.r.nl | 38c R | Reisaftrek openbaar vervoer — belast in Nederland | Partner amount | amount |
| international.c2025.q38c.r.wereld | 38c R | Reisaftrek openbaar vervoer — wereldinkomen | Partner amount | amount |
| international.c2025.q38c.s.nl | 38c S | Elders belast box 1 | Partner amount; linkerkolom only | amount |
| international.c2025.q38c.t.nl | 38c T | Elders belast box 2 | Partner amount; linkerkolom only | amount |
| international.c2025.q38c.u.nl | 38c U | Trek af: Q min R min S min T. (linkerkolom) | As printed | calculated |
| international.c2025.q38c.u.wereld | 38c U | Trek af: Q min R min S min T. (rechterkolom) | As printed | calculated |
| international.c2025.q39a | 39a | Hebt u vraag 37c ingevuld? Neem de uitkomst van de berekening over uit de rekenhulp bij vraag 39a in de toelichting. | Whole percent (0–100) from rekenhulp 39a | worksheet |
| international.c2025.q39b | 39b | Hebt u vraag 38c ingevuld? Neem de uitkomst van de berekening over uit de rekenhulp bij vraag 39b in de toelichting. | Whole percent from rekenhulp 39b | worksheet |
| international.c2025.q39c | 39c | Is de uitkomst van vraag 39a of 39b minder dan 90%? Neem dan de uitkomst over van de berekening uit de rekenhulp bij vraag 39c in de toelichting. | Whole percent from rekenhulp 39c; only if 39a or 39b < 90% | worksheet |
| international.c2025.q39d | 39d | Is het antwoord van vraag 39a en 39c minder dan 90%? En bestaat uw Nederlandse inkomen uitsluitend uit pensioen, lijfrente of een soortgelijke uitkering? En bent u over 2025 in uw woonland wegens een laag inkomen geen inkomstenbelasting verschuldigd? Kruis dan het hokje aan. | Tick if all conditions hold | tick |
| international.c2025.q39e | 39e | Is het antwoord van vraag 39b en 39c minder dan 90%? En bestaat het Nederlandse inkomen van uw partner uitsluitend uit pensioen, lijfrente of een soortgelijke uitkering? En is hij over 2025 in zijn woonland wegens een laag inkomen geen inkomstenbelasting verschuldigd? Kruis dan het hokje aan. | Tick if all conditions hold for the partner | tick |

## Aftrekposten — inkomensvoorzieningen en eigen woning (vragen 40–47)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q40a | 40a | Bedrag voor een lijfrente bij gebruik van de jaarruimte | Amount | amount |
| international.c2025.q40b | 40b | Bedrag voor een lijfrente bij gebruik van de reserveringsruimte | Amount | amount |
| international.c2025.q40c | 40c | Bedrag in verband met afname oudedagsreserve niet bij staking | Amount | amount |
| international.c2025.q40d | 40d | Bedrag in verband met afname oudedagsreserve bij staking | Amount | amount |
| international.c2025.q40e | 40e | Bedrag in verband met afname stakingswinst (geen afname oudedagsreserve) | Amount | amount |
| international.c2025.q40f | 40f | Premies voor lijfrenten voor een meerderjarig invalide kind of kleinkind | Amount | amount |
| international.c2025.q40g | 40g | Premies voor arbeidsongeschiktheidsverzekering | Amount | amount |
| international.c2025.q40h | 40h | Tel op: 40a t/m 40g. Uitgaven voor inkomensvoorzieningen | As printed | calculated |
| international.c2025.q40i | 40i | Hebt u bij vraag 40c, 40d of 40e bedragen ingevuld die u betaalde na 31 december 2025, maar voor 1 juli 2026? En wilt u die bedragen in 2025 aftrekken? Vermeld dan het totaal van die bedragen. | Total paid 1-1-2026 to 30-6-2026 | amount |
| international.c2025.q41a | 41a | Verkoopprijs van de verkochte woning min de verkoopkosten | Amount | amount |
| international.c2025.q41b | 41b | Eigenwoningschuld voor de verkochte woning | Amount | amount |
| international.c2025.q41c | 41c | Trek af: 41a min 41b. Overwaarde van de verkochte woning | As printed (±) | calculated |
| international.c2025.q41d | 41d | Aankoopprijs van de gekochte woning, inclusief de aankoopkosten | Amount | amount |
| international.c2025.q41e | 41e | Kosten voor onderhoud of verbouwing van de eigen woning | Amount | amount |
| international.c2025.q42a | 42a | Waarde van schuld 1 op 31 december 2025 | Eigenwoningschuld 1 | amount |
| — | 42a–42d | Nummer hypotheek of lening | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q42a.rente | 42a | Aftrekbare (hypotheek)rente van deze schuld | Deductible interest, schuld 1 | amount |
| international.c2025.q42b | 42b | Waarde van schuld 2 op 31 december 2025 | Eigenwoningschuld 2 | amount |
| international.c2025.q42b.rente | 42b | Aftrekbare (hypotheek)rente van deze schuld | Schuld 2 | amount |
| international.c2025.q42c | 42c | Waarde van schuld 3 op 31 december 2025 | Eigenwoningschuld 3 | amount |
| international.c2025.q42c.rente | 42c | Aftrekbare (hypotheek)rente van deze schuld | Schuld 3 | amount |
| international.c2025.q42d | 42d | Waarde van schuld 4 op 31 december 2025 | Eigenwoningschuld 4 | amount |
| international.c2025.q42d.rente | 42d | Aftrekbare (hypotheek)rente van deze schuld | Schuld 4 | amount |
| international.c2025.q42e | 42e | Waarde van schuld 1 op 31 december 2025. Let op! U moet ook vraag 46 invullen. | Loan after 31-12-2012 from e.g. family, foreign bank or own bv | amount |
| international.c2025.q42e.omschrijving | 42e | Omschrijving van deze schuld | Neutral description (no lender name) | text |
| international.c2025.q42e.rente | 42e | Aftrekbare rente van deze schuld | Amount | amount |
| international.c2025.q42f | 42f | Waarde van schuld 2 op 31 december 2025. Let op! U moet ook vraag 47 invullen. | Second such loan | amount |
| international.c2025.q42f.omschrijving | 42f | Omschrijving van deze schuld | Neutral description | text |
| international.c2025.q42f.rente | 42f | Aftrekbare rente van deze schuld | Amount | amount |
| international.c2025.q42g | 42g | Tel op: 42a t/m 42f. Totaal van de eigenwoningschuld op 31 december 2025 | As printed | calculated |
| international.c2025.q42h | 42h | Restschuld vroegere eigen woning op 31 december 2025. Let op! Vul deze vraag alleen in als u in 2025 kwalificerend buitenlands belastingplichtige was. | Amount | amount |
| — | 43a | Adres van de eigen woning — Straat en huisnummer, Postcode, Plaats (woning 1 en 2) | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q43a.line1.landcode | 43a | Landcode (woning 1) | Country of eigen woning 1 | code |
| international.c2025.q43a.line2.landcode | 43a | Landcode (woning 2) | Country of eigen woning 2 | code |
| international.c2025.q43b.line1.waarde | 43b | WOZ-waarde van de eigen woning (regel 1) | WOZ value woning 1 | amount |
| international.c2025.q43b.line1.periode | 43b | Periode (regel 1) | dd-mm-2025 t/m dd-mm-2025 | date |
| international.c2025.q43b.line2.waarde | 43b | WOZ-waarde van de eigen woning (regel 2) | WOZ value woning 2 | amount |
| international.c2025.q43b.line2.periode | 43b | Periode (regel 2) | Period | date |
| international.c2025.q43c | 43c | Eigenwoningforfait. | Per toelichting bij vraag 43c | worksheet |
| international.c2025.q43d | 43d | Verzoekt u om de helft van een uitkering uit een kapitaalverzekering eigen woning of spaarrekening eigen woning over te dragen aan uw fiscale partner? Kruis dan het hokje aan. | Tick if requested | tick |
| international.c2025.q43e | 43e | Verzoekt u om de helft van een uitkering uit een kapitaalverzekering eigen woning of spaarrekening eigen woning van uw fiscale partner over te dragen aan uzelf? Kruis dan het hokje aan. | Tick if requested | tick |
| international.c2025.q43f | 43f | Belastbaar deel van een uitkering uit een kapitaalverzekering eigen woning of een spaarrekening eigen woning | Amount | amount |
| international.c2025.q43g | 43g | Totale huuropbrengst tijdelijke verhuur eigen woning | Amount | amount |
| international.c2025.q43h | 43h | Totale kosten tijdelijke verhuur eigen woning | Amount | amount |
| international.c2025.q43i | 43i | Trek af: 43g min 43h. Voordelen tijdelijke verhuur | As printed | calculated |
| international.c2025.q43j | 43j | Bereken: 70% van 43i. Inkomsten uit tijdelijke verhuur | As printed | calculated |
| international.c2025.q43k | 43k | Tel op: 43c plus 43f plus 43j. Totaal inkomsten uit de eigen woning | As printed | calculated |
| international.c2025.q43l | 43l | Maakt u bij vraag 43f gebruik van een vrijstelling voor een uitkering uit een kapitaalverzekering eigen woning of een spaarrekening eigen woning? Vul dan de in 2025 gebruikte vrijstelling in, ook als de uitkering helemaal was vrijgesteld. | Exemption used | amount |
| international.c2025.q43m | 43m | Maakt uw fiscale partner bij vraag 43f gebruik van een vrijstelling … Vul dan de in 2025 gebruikte vrijstelling in, ook als de uitkering helemaal was vrijgesteld. | Partner's exemption used | amount |
| international.c2025.q44a | 44a | Totaal inkomsten uit de eigen woning. Neem over van vraag 43k. | Copy of 43k | calculated |
| international.c2025.q44b | 44b | Aftrekbare rente eigenwoningschuld | Per toelichting bij vraag 44b | amount |
| international.c2025.q44c | 44c | Aftrekbare financieringskosten eigen woning | Amount | amount |
| international.c2025.q44d | 44d | Aftrekbare periodieke betalingen voor erfpacht, opstal of beklemming eigen woning | Amount | amount |
| international.c2025.q44e | 44e | Aftrekbare rente restschuld vroegere eigen woning. Let op! Vul vraag 44e alleen in als u in 2025 kwalificerend buitenlands belastingplichtige was. | Amount | amount |
| international.c2025.q44f | 44f | Tel op: 44b t/m 44e. Tussensaldo aftrekposten eigen woning | As printed | calculated |
| international.c2025.q44g | 44g | Restant terugontvangen (boete)rente eigenwoningschuld. | Per toelichting bij vraag 44g | amount |
| international.c2025.q44h | 44h | Trek af: 44f min 44g. Saldo aftrekposten eigen woning | As printed (±) | calculated |
| international.c2025.q44i | 44i | Trek af: 44a min 44h. Saldo inkomsten en aftrekposten eigen woning | As printed (±) | calculated |
| international.c2025.q44j | 44j | Uw aandeel in de inkomsten uit eigen woning. | Own allocated share per toelichting | amount |
| international.c2025.q44k | 44k | Uw aandeel in de aftrekposten eigen woning. | Own allocated share per toelichting | amount |
| international.c2025.q44l | 44l | Trek af: 44j min 44k. Het saldo van de inkomsten en aftrekposten eigen woning dat u aangeeft. | As printed (±) | calculated |
| international.c2025.q45a | 45a | Saldo omdat u geen of een kleine eigenwoningschuld had. Neem over uit de rekenhulp in de toelichting bij vraag 45. | From rekenhulp 45 | worksheet |
| international.c2025.q45b | 45b | Aftrek omdat u geen of een kleine eigenwoningschuld had. Neem over uit de rekenhulp in de toelichting bij vraag 45. | From rekenhulp 45 | worksheet |
| — | 46a | Naam leningverstrekker | Entered by the taxpayer directly; never collected | personal |
| — | 46b | Voorletters en tussenvoegsel (optioneel) | Entered by the taxpayer directly; never collected | personal |
| — | 46c | Burgerservicenummer (bsn) of RSIN | Entered by the taxpayer directly; never collected | personal |
| — | 46d | Buitenlands fiscaal identificatienummer (TIN) | Entered by the taxpayer directly; never collected | personal |
| — | 46e | Straatnaam | Entered by the taxpayer directly; never collected | personal |
| — | 46f | Huisnummer en toevoeging | Entered by the taxpayer directly; never collected | personal |
| — | 46g | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | 46h | Landcode. | Part of the lender's identifying data; entered by the taxpayer directly; never collected | personal |
| international.c2025.q46i | 46i | Omschrijving van deze schuld. Neem over van vraag 42e. | Same neutral description as 42e | text |
| — | 46j | Leningnummer (optioneel) | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q46k | 46k | Valuta. | 3-letter valutacode (only for a foreign-currency loan) | code |
| international.c2025.q46l | 46l | Bedrag van de lening op de ingangsdatum in buitenlandse valuta | Amount in the foreign currency (not euro) | amount |
| international.c2025.q46m | 46m | Totale waarde van de lening op de ingangsdatum | Euro value per toelichting bij vraag 46m | amount |
| international.c2025.q46n | 46n | Ingangsdatum lening | Date | date |
| international.c2025.q46p | 46p | Einddatum lening | Date (the form has no 46o) | date |
| international.c2025.q46q | 46q | Rentepercentage. | NN,NN % per toelichting | percentage |
| international.c2025.q46r | 46r | Geef aan hoe de lening werd afgelost | Tick one: Annuïtair / Lineair / Overig | tick |
| international.c2025.q46s | 46s | Totale waarde van de lening op 31 december 2025 in buitenlandse valuta | Foreign-currency amount | amount |
| international.c2025.q46t | 46t | Totale waarde van de lening op 31 december 2025. | Euro value per toelichting bij vraag 46t | amount |
| international.c2025.q46u | 46u | Uw deel van de totale waarde van de lening op 31 december 2025. | Euro value per toelichting bij vraag 46u | amount |
| international.c2025.q46v | 46v | Waarde van de eigenwoningschuld op 31 december 2025. Neem over van vraag 42e. | Copy of 42e | calculated |
| international.c2025.q46w | 46w | Aftrekbare rente in 2025 voor dit deel van deze eigenwoningschuld. Neem over van vraag 42e. | Copy of the 42e rente box | calculated |
| — | 47a | Naam leningverstrekker | Entered by the taxpayer directly; never collected | personal |
| — | 47b | Voorletters en tussenvoegsel (optioneel) | Entered by the taxpayer directly; never collected | personal |
| — | 47c | Burgerservicenummer (bsn) of RSIN | Entered by the taxpayer directly; never collected | personal |
| — | 47d | Buitenlands fiscaal identificatienummer (TIN) | Entered by the taxpayer directly; never collected | personal |
| — | 47e | Straatnaam | Entered by the taxpayer directly; never collected | personal |
| — | 47f | Huisnummer en toevoeging | Entered by the taxpayer directly; never collected | personal |
| — | 47g | Postcode en plaats | Entered by the taxpayer directly; never collected | personal |
| — | 47h | Landcode. | Part of the lender's identifying data; entered by the taxpayer directly; never collected | personal |
| international.c2025.q47i | 47i | Omschrijving van deze schuld. Neem over van vraag 42f. | Same neutral description as 42f | text |
| — | 47j | Leningnummer (optioneel) | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q47k | 47k | Valuta. | 3-letter valutacode | code |
| international.c2025.q47l | 47l | Bedrag van de lening op de ingangsdatum in buitenlandse valuta | Foreign-currency amount | amount |
| international.c2025.q47m | 47m | Totale waarde van de lening op de ingangsdatum | Euro value | amount |
| international.c2025.q47n | 47n | Ingangsdatum lening | Date | date |
| international.c2025.q47p | 47p | Einddatum lening | Date (the form has no 47o) | date |
| international.c2025.q47q | 47q | Rentepercentage. | NN,NN % | percentage |
| international.c2025.q47r | 47r | Geef aan hoe de lening werd afgelost | Tick one: Annuïtair / Lineair / Overig | tick |
| international.c2025.q47s | 47s | Totale waarde van de lening op 31 december 2025 in buitenlandse valuta | Foreign-currency amount | amount |
| international.c2025.q47t | 47t | Totale waarde van de lening op 31 december 2025. | Euro value | amount |
| international.c2025.q47u | 47u | Uw deel van de totale waarde van de lening op 31 december 2025. | Euro value | amount |
| international.c2025.q47v | 47v | Waarde van de eigenwoningschuld op 31 december 2025. Neem over van vraag 42f. | Copy of 42f | calculated |
| international.c2025.q47w | 47w | Aftrekbare rente in 2025 voor dit deel van deze eigenwoningschuld. Neem over van vraag 42f. | Copy of the 42f rente box | calculated |

## Drempelinkomen, persoonsgebonden aftrek en wereldinkomen (vragen 48–56)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q48a | 48a | Uitgaven inkomensvoorzieningen in Nederland en buiten Nederland samen (wereldinkomen). | Worldwide amount | amount |
| international.c2025.q48b | 48b | Saldo inkomsten en aftrekposten eigen woning buiten Nederland | Amount (±) | amount |
| international.c2025.q48c | 48c | Aftrek omdat u geen of een kleine eigenwoningschuld had buiten Nederland | Amount | amount |
| international.c2025.q48d | 48d | Uw drempelinkomen. Neem over uit de rekenhulp in de toelichting bij vraag 48. | From rekenhulp 48 | worksheet |
| international.c2025.q49a | 49a | Neem over uit rubriek U uit de rechterkolom van vraag 38c. | Copy of 38c U (rechterkolom) | calculated |
| international.c2025.q49b | 49b | Negatieve persoonsgebonden aftrek | Partner amount | amount |
| international.c2025.q49c | 49c | Afkoop lijfrente of andere negatieve uitgaven voor inkomensvoorzieningen | Partner amount | amount |
| international.c2025.q49d | 49d | Het saldo inkomsten en aftrekposten eigen woning dat uw fiscale partner aangeeft. | Partner amount (±) | amount |
| international.c2025.q49e | 49e | Tel op: 49a t/m 49d. | As printed | calculated |
| international.c2025.q49f | 49f | Aftrek omdat u geen of een kleine eigenwoningschuld had | Partner amount | amount |
| international.c2025.q49g | 49g | Uitgaven voor inkomensvoorzieningen | Partner amount | amount |
| international.c2025.q49h | 49h | Tel op: 49f plus 49g. | As printed | calculated |
| international.c2025.q49i | 49i | Trek af: 49e min 49h. Drempelinkomen van uw fiscale partner | As printed | calculated |
| international.c2025.q50a | 50a | Aftrek betaalde partneralimentatie en andere onderhoudsverplichtingen aan de ex-partner. Let op! Betaalde alimentatie voor de kinderen mag u niet aftrekken. | Amount (Belgian residents: pro-rata) | amount |
| — | 50b | Gegevens van de persoon aan wie u of uw fiscale partner in 2025 partneralimentatie of andere onderhoudsverplichtingen heeft betaald — Voorletter(s) en naam, Straat en huisnummer, Postcode en plaats, Landcode, Geboortedatum, Burgerservicenummer | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q51a | 51a | Aftrek uitgaven voor tijdelijk verblijf thuis van ernstig gehandicapten van 21 jaar of ouder. Neem over uit de rekenhulp in de toelichting bij vraag 51. | From rekenhulp 51 | worksheet |
| international.c2025.q52a | 52a | Aftrek specifieke zorgkosten. Neem over uit de rekenhulp in de toelichting bij vraag 52. | From rekenhulp 52 | worksheet |
| international.c2025.q53a | 53a | Aftrek studiekosten en andere scholingsuitgaven | Amount | amount |
| international.c2025.q54a | 54a | Aftrek giften. Neem over uit de rekenhulp in de toelichting bij vraag 54. | From rekenhulp 54 | worksheet |
| international.c2025.q55a | 55a | Restant persoonsgebonden aftrek over vorige jaren | Amount | amount |
| international.c2025.q56a.a | 56a A | Uitgaven voor specifieke zorgkosten. | Per toelichting bij vraag 56 | amount |
| international.c2025.q56a.b | 56a B | Studiekosten prestatiebeurs definitief niet omgezet in een gift | Per toelichting bij vraag 56 | amount |
| international.c2025.q56a.c | 56a C | Giften. | Per toelichting bij vraag 56 | amount |
| international.c2025.q56a.d | 56a D | Betaalde partneralimentatie (pro-ratadeel België). | Per toelichting bij vraag 56 | amount |
| international.c2025.q56a.e | 56a E | Uitgaven voor tijdelijk verblijf thuis ernstig gehandicapten (pro-ratadeel België) | Per toelichting bij vraag 56 | amount |
| international.c2025.q56a.f | 56a F | Tel op: A t/m E. | As printed | calculated |
| international.c2025.q56b.a | 56b A | Neem over van vraag 48d. Drempelinkomen | Copy of 48d | calculated |
| international.c2025.q56b.b | 56b B | Tel op: vraag 50 t/m 55. Persoonsgebonden aftrek | As printed | calculated |
| international.c2025.q56b.c | 56b C | Neem over uit rubriek F van vraag 56a. Als u bij vraag 56a niets hebt ingevuld, vul hier dan 0 in. | Copy of 56a F or 0 | calculated |
| international.c2025.q56b.d | 56b D | Tel op: B plus C. | As printed | calculated |
| international.c2025.q56b.e | 56b E | Trek af: A min D. Wereldinkomen | As printed | calculated |

## Bijzondere situaties en te verrekenen voorheffingen (vragen 57–60)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q57a | 57a | Hadden u, uw fiscale partner of de minderjarige kinderen in 2025 vermogen ondergebracht in een afgezonderd particulier vermogen (APV)? … Kruis dan het hokje aan en vul hieronder de gegevens in. | Tick if any APV situation applies | tick |
| — | 57a | De volledige naam van het APV | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q57a.landcode | 57a | Landcode | Country of the APV | code |
| international.c2025.q57b | 57b | Was het APV een onderneming? Kruis dan het hokje aan … | Tick if the APV was an onderneming | tick |
| international.c2025.q57c | 57c | Moest deze onderneming winstbelasting betalen? Kruis dan het hokje aan … | Tick if subject to winstbelasting | tick |
| international.c2025.q57d | 57d | Omschrijf de activiteiten van de onderneming | Short description of activities | text |
| international.c2025.q57e.box1 | 57e | Box 1: inkomen uit werk en woning | APV amount; also report in box 1 | amount |
| international.c2025.q57e.box2_voordeel | 57e | Box 2: voordeel uit aanmerkelijk belang | APV amount; also report in box 2 | amount |
| international.c2025.q57e.box2_waarde | 57e | Box 2: waarde op 1 januari 2025 | APV value | amount |
| international.c2025.q57e.box3_waarde | 57e | Box 3: waarde op 1 januari 2025 | APV value; also report in box 3 | amount |
| international.c2025.q58a | 58a | Nederlandse dividendbelasting die is ingehouden op dividend op aandelen die tot uw onderneming of uw aanmerkelijk belang in Nederland hoorden. Of de Nederlandse kansspelbelasting die is ingehouden op opbrengsten die belast zijn voor de inkomstenbelasting. | Withheld Dutch tax to be credited | amount |
| international.c2025.q59a | 59a | Bedrag van de revisierente die u moet betalen | Amount — only from a supplied figure with provenance; never computed | amount |
| international.c2025.q60a | 60a | Te conserveren inkomen | Amount — only from a supplied figure with provenance; never computed | amount |

## Premie-inkomen (vragen 61–65)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q61a | 61a | Belastbare winst uit onderneming | Worldwide, whole 2025 (±) | amount |
| international.c2025.q61b | 61b | Loon en ziektewetuitkeringen uit Nederland | Worldwide, whole 2025 | amount |
| international.c2025.q61c | 61c | AOW, pensioen en andere uitkeringen uit Nederland (inclusief afkoopsommen) | Amount | amount |
| international.c2025.q61d | 61d | Loon en dergelijke buiten Nederland | Amount | amount |
| international.c2025.q61e | 61e | Pensioen en uitkeringen buiten Nederland | Amount | amount |
| international.c2025.q61f | 61f | Resultaat uit overig werk | Amount (±) | amount |
| international.c2025.q61g | 61g | Ontvangen partneralimentatie en afkoopsommen daarvan | Amount | amount |
| international.c2025.q61h | 61h | Periodieke uitkeringen en afkoopsommen daarvan | Amount (±) | amount |
| international.c2025.q61i | 61i | Resultaat uit het beschikbaar stellen van bezittingen | Amount (±) | amount |
| international.c2025.q61j | 61j | Uitkering bredeherwaarderingskapitaalverzekering | Amount | amount |
| international.c2025.q61k | 61k | Terugontvangen bedrag of vergoeding voor eerder afgetrokken uitgaven | Amount | amount |
| international.c2025.q61l | 61l | Afkoop lijfrente of andere negatieve uitgaven voor inkomensvoorzieningen | Amount | amount |
| international.c2025.q61m | 61m | Saldo inkomsten en aftrekposten eigen woning | Amount (±) | amount |
| international.c2025.q61n | 61n | Tel op: 61a t/m 61m. | As printed | calculated |
| international.c2025.q62a | 62a | Betaalde bedragen voor inkomensvoorzieningen | Amount | amount |
| international.c2025.q62b | 62b | Reisaftrek openbaar vervoer | Amount | amount |
| international.c2025.q62c | 62c | Aftrek omdat u geen of een kleine eigenwoningschuld had | Amount | amount |
| international.c2025.q62d | 62d | Persoonsgebonden aftrek | Amount | amount |
| international.c2025.q62e | 62e | Tel op: 62a t/m 62d. | As printed | calculated |
| international.c2025.q63a | 63a | Neem over van vraag 61n. | Copy of 61n | calculated |
| international.c2025.q63b | 63b | Neem over van vraag 62e. Als u bij vraag 62e niets hebt ingevuld, vul hier dan 0 in. | Copy of 62e or 0 | calculated |
| international.c2025.q63c | 63c | Trek af: 63a min 63b. Premie-inkomen | As printed | calculated |
| international.c2025.q63d | 63d | Ingehouden Nederlandse loonheffing. Let op! Vul deze vraag alleen in als u de Nederlandse loonheffing niet hebt ingevuld bij vraag 4a, vraag 5a, vraag 5b, vraag 7d of vraag 19c. | Amount | amount |
| international.c2025.q64a | 64a | Inkomen dat u bij vraag 61 hebt aangegeven over de periode dat u wel verzekerd was voor de volksverzekeringen, maar waarover in Nederland geen premie verschuldigd is (correctie premie-inkomen). | Amount | amount |
| international.c2025.q64b | 64b | Inkomen dat u bij vraag 61 hebt aangegeven over de periode dat u niet verzekerd was voor de volksverzekeringen (vermindering premie-inkomen) | Amount | amount |
| international.c2025.q65a | 65a | Totaal verrekende arbeidskorting | Amount | amount |
| international.c2025.q65b | 65b | Uw inkomsten uit loondienst in Nederland. Neem over van vraag 4a. | Copy of 4a | calculated |
| international.c2025.q65c | 65c | Fooien en andere inkomsten uit loondienst in Nederland. Neem over van vraag 4b. | Copy of 4b | calculated |
| international.c2025.q65d | 65d | Resultaat uit overig werk in Nederland. Neem over van vraag 7c. | Copy of 7c (±) | calculated |
| international.c2025.q65e | 65e | Winst uit onderneming in Nederland. Neem over van vraag 17a. | Copy of 17a (±) | calculated |
| international.c2025.q65f | 65f | Tel op: 65b t/m 65e. Arbeidsinkomen in Nederland | As printed | calculated |
| international.c2025.q65g | 65g | Uw inkomsten uit loondienst buiten Nederland | Amount | amount |
| international.c2025.q65h | 65h | Fooien en andere inkomsten uit loondienst buiten Nederland | Amount | amount |
| international.c2025.q65i | 65i | Resultaat uit overig werk buiten Nederland. | Amount (±) | amount |
| international.c2025.q65j | 65j | Winst uit onderneming buiten Nederland. | Amount (±) | amount |
| international.c2025.q65k | 65k | Tel op: 65g t/m 65j. Arbeidsinkomen buiten Nederland | As printed | calculated |
| international.c2025.q65l | 65l | Tel op: 65f plus 65k. Arbeidsinkomen in Nederland en buiten Nederland samen (wereldarbeidsinkomen) | As printed | calculated |

## Heffingskortingen (vragen 66–71)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q66a | 66a | Voldeed u in 2025 aan de voorwaarden voor uitbetaling van de algemene heffingskorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.c2025.q66b | 66b | Wilt u de algemene heffingskorting via uw voorlopige aanslag laten uitbetalen? Vul dan het Nederlandse verzamelinkomen van uw fiscale partner in. | Partner's Dutch verzamelinkomen | amount |
| international.c2025.q67a | 67a | Voldeed u in 2025 aan de voorwaarden voor verhoging van de algemene heffingskorting? Kruis dan het hokje aan. | Tick; only valid with 66a ticked | tick |
| international.c2025.q68a | 68a | Voldeed u in 2025 aan de voorwaarden voor de inkomensafhankelijke combinatiekorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| — | 68b | Vul de geboortedatum in van het jongste kind | Entered by the taxpayer directly; never collected | personal |
| international.c2025.q69a | 69a | Voldeed u in 2025 aan de voorwaarden voor de alleenstaandeouderenkorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.c2025.q70a | 70a | Voldeed u in 2025 aan de voorwaarden voor de jonggehandicaptenkorting? Kruis dan het hokje aan. | Tick if conditions met | tick |
| international.c2025.q71a | 71a | Totaal groene spaartegoeden | Value 1-1-2025 | amount |
| international.c2025.q71b | 71b | Totaal groene beleggingen | Value 1-1-2025 | amount |
| international.c2025.q71c | 71c | Saldo groene spaartegoeden en beleggingen. Tel op: 71a plus 71b. | As printed | calculated |
| international.c2025.q71d | 71d | Vrijstelling op 1 januari 2025 in box 3 voor groene beleggingen van u (en uw fiscale partner) | Exemption amount | amount |
| international.c2025.q71e | 71e | Vrijstelling in box 3 voor groene beleggingen die u toerekent aan uzelf | Own share: 71d, part of it or € 0 | amount |

## Inkomensafhankelijke bijdrage Zvw (vraag 72)

| field_id | Vraag | Exact Dutch label (as printed) | What goes in it | Kind |
|---|---|---|---|---|
| international.c2025.q72a | 72a | Zijn de inkomsten van vraag 61b en vraag 61c hoger dan € 75.864? Kruis het hokje aan dat op u van toepassing is. | Tick Ja (stop) or Nee (→ 72b) | tick |
| international.c2025.q72b | 72b | Was u in 2025 militair? Vermeld dan de periode waarin u actief militair of militair met buitengewoon verlof was. | Period in 2025 | date |
| international.c2025.q72c | 72c | In de winst begrepen loon Zorgverzekeringswet. | Per toelichting bij vraag 72c | amount |
| international.c2025.q72d | 72d | Winst behaald als deelvisser (geen eigenaar of mede-eigenaar) | Amount | amount |
| international.c2025.q72e | 72e | Omzetting fiscale oudedagsreserve in een lijfrente niet door staking | Amount | amount |
| international.c2025.q72f | 72f | Omzetting fiscale oudedagsreserve in een lijfrente in verband met staking | Amount | amount |
| international.c2025.q72g | 72g | Niet-Nederlands loon waarover de werkgever geen inkomensafhankelijke bijdrage Zorgverzekeringswet was verschuldigd. | Amount | amount |
| international.c2025.q72h | 72h | Inkomen dat u bij vraag 61 hebt aangegeven over de periode waarin u wel verzekerd was voor de Zorgverzekeringswet, maar waarover in Nederland geen inkomensafhankelijke bijdrage verschuldigd was (correctie bijdrage-inkomen Zvw). | Amount | amount |
| international.c2025.q72i | 72i | Inkomen dat u bij vraag 61 hebt aangegeven over de periode waarin u niet verplicht verzekerd was voor de Zorgverzekeringswet (vermindering bijdrage-inkomen Zvw). | Amount | amount |

## Paper-form limits

- 1a: 2 woonland lines (landcode + periode).
- 4a: 5 employer lines; 5a: 5 uitkeringsinstantie lines; 5b: 2 lines.
- 23a: 3 share-class lines (soort aandeel + aantal), counted on the rendered
  form page on 17 December 2026.
- 25a, 25b and 25c: 2 lines each.
- 29: one set of boxes for one onroerende zaak in Nederland. The C toelichting
  (vraag 29) says: with meerdere onroerende zaken use the online aangifte; on
  paper add the amounts of the properties together.
- 42a–42d: 4 regular eigenwoningschulden; 42e–42f: 2 loans after 31-12-2012
  from e.g. a family member, foreign bank or own bv, each with its own
  specification (vraag 46 for 42e, vraag 47 for 42f).
- 43a–43b: 2 eigen woningen (address/landcode and WOZ-waarde/periode per woning).
- 57: one APV (name + landcode).
- The form has no 35o, 35q, 46o or 47o; do not invent them.
- Cover-page schema: the C-biljet is for someone who lived outside Nederland
  the whole of 2025; a partial year abroad needs the M-biljet. Vragen 10–19
  take only winst in of vanuit Nederland.
- No supporting documents can be sent with the paper return ("Stuur geen
  bijlagen mee"); everything must fit the printed boxes.
