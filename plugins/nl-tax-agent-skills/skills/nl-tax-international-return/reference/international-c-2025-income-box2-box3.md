# C-biljet 2025 paper-form fields, part 1 of 2: Voorblad and vragen 1–36 (personal situation, Boxes 1–3, untaxed Dutch income)

## Contents

- Voorblad
- Persoonlijke situatie (vragen 1–3)
- Box 1 — Loon, uitkeringen, reisaftrek en overig werk (vragen 4–9)
- Box 1 — Winst uit onderneming (vragen 10–19)
- Box 1 — Periodieke uitkeringen en negatieve aftrekposten (vragen 20–22)
- Box 2 — Aanmerkelijk belang (vragen 23–24)
- Niet of tegen verlaagd tarief belaste Nederlandse inkomsten (vraag 25)
- Box 3 — Fictief rendement (vragen 26–27)
- Box 3 — Werkelijk rendement (vragen 28–33)
- Box 3 — Tijdsgelange berekening, voordeel en peildatumarbitrage (vragen 34–36)
- Paper-form limits

The other part of this form: `international-c-2025-world-deductions-other.md`
has vragen 37–72. A row can refer to a question in it.

Source: the official paper form *Aangifte Inkomstenbelasting, Premie
volksverzekeringen, Inkomensafhankelijke bijdrage Zvw 2025* — **C-biljet**
(form code printed on the last page: `IB 315 - 2Z51PL`; 48 PDF pages: cover,
instructions, voorblad and aangiftebladen 1–22). It is the file
`Servicedocumenten/C-biljet 2025.pdf` in the Belastingdienst ODB package
"IHZ VPB Aangifte Biljetten 2025", version v07 (dated 01-05-2026; still the
newest 2025 version on odb.belastingdienst.nl on 16 December 2026):
<https://odb.belastingdienst.nl/wp-content/uploads/2026/05/IHZ-VPB-Biljetten-2025-v07.zip>.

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
The screens of the online aangifte for buitenlandse belastingplichtigen are
not public, so every online label, screen order and pre-fill is a **manual
review item**: never present a paper label below as a portal label.

Field IDs are `international.c2025.q<number><letter>` (lowercase, e.g.
`international.c2025.q4a`). Suffixes in this part: `.line1`..`.lineN` for
repeated lines (e.g. `international.c2025.q4a.line1.loon`), `.loonheffing`,
`.loon`, `.uitkering`, `.afkoopsom`, `.begin`, `.eind`, `.landcode`,
`.periode`, `.omschrijving`, `.tarief`, `.inkomsten`, `.aantal`;
`.stap1`..`.stapN` for the tick boxes of a printed decision schema (in printed
order); `voorblad.landcode_woonland` for the one non-personal voorblad box
(the voorblad has no question number). Question 28 has no letter on the form,
so its ID is `international.c2025.q28`.

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". A label part in parentheses such as "(regel 1)" or "(Op
aankoopdatum)" names the printed line, column or sub-heading the box stands
under. "(±)" means the form says *Zet een minteken voor het bedrag als dit
negatief is* (or similar). Kind is one of `amount`, `date`, `count`,
`percentage`, `code`, `tick`, `text`, `calculated`, `worksheet` or `personal`;
`text` is a short write-in description box (a kind of income or share, never a
name). Kind `personal` rows carry field_id "—": they are entered by the
taxpayer directly and never collected or mapped. "Review:" marks a printed
cross-reference or label that looks wrong; map by label.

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

## Paper-form limits

- 1a: 2 woonland lines (landcode + periode).
- 4a: 5 employer lines; 5a: 5 uitkeringsinstantie lines; 5b: 2 lines.
- 23a: 3 share-class lines (soort aandeel + aantal), counted on the rendered
  form page on 17 December 2026.
- 25a, 25b and 25c: 2 lines each.
- 29: one set of boxes for one onroerende zaak in Nederland. The C toelichting
  (vraag 29) says: with meerdere onroerende zaken use the online aangifte; on
  paper add the amounts of the properties together.
- The form has no 35o or 35q; do not invent them.
- Cover-page schema: the C-biljet is for someone who lived outside Nederland
  the whole of 2025; a partial year abroad needs the M-biljet. Vragen 10–19
  take only winst in of vanuit Nederland.
- No supporting documents can be sent with the paper return ("Stuur geen
  bijlagen mee"); everything must fit the printed boxes.
