# M-biljet 2025 paper-form fields, part 2 of 3: vragen 31–66 (Box 3)

## Contents

- Box 3 — Fictief rendement (vragen 31–37)
- Box 3 — Werkelijk rendement, binnenlandse periode (vragen 38–55)
- Box 3 — Werkelijk rendement, buitenlandse periode (vragen 56–60)
- Box 3 — Voordeel, verdeling, peildatumarbitrage en buitenlandse rekeningen (vragen 61–66)
- Paper-form limits

The other parts of this form: `international-m-2025-box1-box2.md` has the
voorblad and vragen 1–30; `international-m-2025-deductions-other.md` has
vragen 67–108. A row can refer to a question in another part.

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
`international.m2025.q31a`). Suffixes in this part: `.line1`..`.lineN` for
repeated lines, `.landcode`, `.saldo` (e.g.
`international.m2025.q66a.line1.saldo`).

Conventions: the label column reproduces the printed label; pure reading hints
(*Lees de toelichting bij vraag …*) are left out and long schema texts are
shortened with "…". A label part in parentheses such as "(regel 1)" or "(Op
aankoopdatum)" names the printed line, column or sub-heading the box stands
under. "(±)" means the form says *Zet een minteken voor het bedrag als dit
negatief is* (or similar). Kind is one of `amount`, `date`, `count`,
`percentage`, `code`, `tick`, `text`, `calculated`, `worksheet` or `personal`;
`text` is a short write-in description box (a kind of income, asset or share,
never a name). Kind `personal` rows carry field_id "—": they are entered by
the taxpayer directly and never collected or mapped. "Review:" marks a printed
cross-reference or label that looks wrong; map by label.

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

## Paper-form limits

- 45 and 56: one set of boxes for one onroerende zaak in Nederland; 46: one
  onroerende zaak buiten Nederland. The M toelichting (vraag 45) says that
  with meerdere onroerende zaken you should use the online aangifte.
- 66a: 3 foreign bank-account lines.
