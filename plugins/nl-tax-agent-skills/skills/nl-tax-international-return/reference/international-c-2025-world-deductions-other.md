# C-biljet 2025 paper-form fields, part 2 of 2: vragen 37–72 (world income, deductions, own home, credits, Zvw)

## Contents

- Wereldinkomen en 90%-eis (vragen 37–39)
- Aftrekposten — inkomensvoorzieningen en eigen woning (vragen 40–47)
- Drempelinkomen, persoonsgebonden aftrek en wereldinkomen (vragen 48–56)
- Bijzondere situaties en te verrekenen voorheffingen (vragen 57–60)
- Premie-inkomen (vragen 61–65)
- Heffingskortingen (vragen 66–71)
- Inkomensafhankelijke bijdrage Zvw (vraag 72)
- Paper-form limits

The other part of this form: `international-c-2025-income-box2-box3.md` has
the voorblad and vragen 1–36. A row can refer to a question in it.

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
`international.c2025.q39a`). Suffixes in this part: `.line1`..`.lineN` for
repeated lines, `.nl`, `.wereld`, `.landcode`, `.periode`, `.waarde`,
`.rente`, `.omschrijving`; `.a`..`.u` for lettered rubrieken (A–U) inside one
question; `.box1`, `.box2_voordeel`, `.box2_waarde`, `.box3_waarde` for 57e.

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". A label part in parentheses such as "(regel 1)" or
"(linkerkolom)" names the printed line, column or sub-heading the box stands
under. In the two-column worksheets (37c, 38c) the first row carries the
printed column headers; the rows after it repeat them as the short tags "—
belast in Nederland" and "— wereldinkomen". "(±)" means the form says *Zet een
minteken voor het bedrag als dit negatief is* (or similar). Kind is one of
`amount`, `date`, `count`, `percentage`, `code`, `tick`, `text`, `calculated`,
`worksheet` or `personal`; `text` is a short write-in description box (a kind
of income or share, never a name). Kind `personal` rows carry field_id "—":
they are entered by the taxpayer directly and never collected or mapped.
"Review:" marks a printed cross-reference or label that looks wrong; map by
label.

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

- 42a–42d: 4 regular eigenwoningschulden; 42e–42f: 2 loans after 31-12-2012
  from e.g. a family member, foreign bank or own bv, each with its own
  specification (vraag 46 for 42e, vraag 47 for 42f).
- 43a–43b: 2 eigen woningen (address/landcode and WOZ-waarde/periode per woning).
- 57: one APV (name + landcode).
- The form has no 46o or 47o; do not invent them.
