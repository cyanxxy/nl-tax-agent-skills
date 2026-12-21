# Rule note: Statute reference (income tax and record keeping)

source_ids: law_wet_inkomstenbelasting_2001, law_uitvoeringsbesluit_ib_2001, law_uitvoeringsregeling_ib_2001, law_uwa_2001, law_awr_artikel_52
workflow: annual_return, provisional_assessment, knowledge_only
tax_year: all
status: active
last_checked: "2026-12-21"
review_status: reviewed
review_basis: agent_verified

Use this note to name the legal basis of a rule. **Take every rate, threshold,
percentage and amount from the year note, never from here.** Do not rebuild a
rule from memory when only its article is named.

| Topic | Articles of the Wet IB 2001 |
|---|---|
| Rates | 2.10 Box 1 (2.10a: born before 1946); 2.12 Box 2; 2.13 Box 3 |
| Tariefsaanpassing | 2.10 lid 2, on the **gross** deductions; lid 3 lists them: ondernemersaftrek, positive MKB-winstvrijstelling and terbeschikkingstellingsvrijstelling, own-home costs (3.120), persoonsgebonden aftrek. Ordinary business costs are not listed |
| Partners | 1.2 (with 5a AWR) who is a partner; 2.17 dividing joint items, half each without a choice |
| Entrepreneur | 3.4 ondernemer; 3.3 medegerechtigde (loss cap 3.9); 3.5 zelfstandig beroep; 3.6 hours test |
| Profit and costs | 3.8 winst; 3.10 start-up costs; 3.14 to 3.17 excluded and limited costs; 3.18 occupational pension premiums (10a.24); 3.19 home, 3.20 car, 3.20a bicycle; 3.25 yearly profit |
| Depreciation | 3.30; 3.30a buildings; 3.31 and 3.34 to 3.38 willekeurige afschrijving; 10a.3 assets from before 2007 |
| Investments and reserves | 3.40 to 3.46 KIA, EIA, MIA; 3.47 desinvesteringsbijtelling; 3.53 reserves; 3.54 herinvesteringsreserve; 10a.29 oudedagsreserve |
| Stopping or passing on a business | 3.58, 3.62 death; 3.63, 3.64 doorschuiving; 3.65 into a BV; 3.79 stakingsaftrek |
| Entrepreneur deductions | 3.74 total; 3.76 zelfstandigen- and startersaftrek; 3.77 S&O; 3.78 meewerkaftrek; 3.78a disability starters; 3.79a MKB-winstvrijstelling, also on a loss |
| Other work | 3.90, 3.94, 3.95 ROW; 3.91, 3.92 terbeschikkingstelling; 3.99b its exemption |
| Own home | 3.111 definition; 3.112 forfait; 3.119a, 3.119c debt and repayment; 3.120 costs; 3.123a no or small debt (Hillen) |
| Lijfrente and AOV | 3.124 to 3.126a products; 3.127 room, lid 3 on the **previous** year; 3.129 stakingslijfrente; 3.130 timing; 10a.25 old pension schemes |
| Losses and averaging | 3.148 to 3.153; middeling lapsed in 2023, transition in 10a.28 |
| Box 2 | 4.6 interest; 4.12 and 4.13 benefits; 4.14a, 4.14b excessive borrowing |
| Box 3 | 5.2 fictitious return; 5.3 assets and debts; 5.5 allowance; 5.13 green investments; 5.25 actual return |
| Personal deductions | 6.1, 6.2 order Box 1, 3, 2; 6.17 to 6.20 healthcare; 6.25 weekend costs; 6.33 to 6.39 gifts |
| Late reduction | 9.6, with 45aa Uitvoeringsregeling |

## Implementing rules

- **Uitvoeringsbesluit IB 2001:** 17a value of a let home in Box 3; 19a amounts
  left out of healthcare costs; 20 seriously disabled or dependent on care;
  21bis more kwalificerende buitenlandse belastingplichtigen.
- **Uitvoeringsregeling IB 2001:** 5 start-up costs of the five years before the
  first year as ondernemer, deducted in that first year; 7 work clothing that
  is not only suitable for work needs visible logos of at least 70 cm² in
  total; 45aa late reduction.
- **Uitvoeringsregeling willekeurige afschrijving 2001:** 2 to 5b Vamil; 7 to 9
  starters (ceiling linked to the KIA table, 5-year period); 10 to 12 ships;
  13 to 15 only investments committed in 2023, at most 50%, in use before
  1 January 2026. Amounts are manual review; see
  [afschrijving-en-bedrijfsmiddelen-2025.md](../years/2025/entrepreneur/afschrijving-en-bedrijfsmiddelen-2025.md).
- **AWR article 52:** a business keeps an administration, and keeps it for seven
  years (lid 4). Some records, such as those on property, need longer.

**Text that differs from the guidance.** For a youngtimer car, article 3.20
lid 1 uses 16 years in 2026 (with a 2026 transitional decree, Stcrt. 2026,
6596, for qualifying cars that reached 15 in 2025; the age rises to 17 years
in 2027), while lid 5 onderdeel b still says 15 for the value; the
Belastingdienst applies 16 to both in 2026. A 2026 car aged 15 to 16 is manual
review.

## Official sources

- `law_wet_inkomstenbelasting_2001` — Wet inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0011353/
- `law_uitvoeringsbesluit_ib_2001` — Uitvoeringsbesluit inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0012066/
- `law_uitvoeringsregeling_ib_2001` — Uitvoeringsregeling inkomstenbelasting 2001: https://wetten.overheid.nl/BWBR0012031/
- `law_uwa_2001` — Uitvoeringsregeling willekeurige afschrijving 2001: https://wetten.overheid.nl/BWBR0012035
- `law_awr_artikel_52` — Algemene wet inzake rijksbelastingen — artikel 52: https://wetten.overheid.nl/jci1.3:c:BWBR0002320&artikel=52
