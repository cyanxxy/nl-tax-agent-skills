# Rule note: VAT private use of a business car

source_ids: bd_vat_car_private_use, bd_vat_car_commuting, bd_vat_car_policy, bd_vat_car_ib_2025, bd_vat_car_ib_2026, bd_vat_computer_private_use
workflow: all
tax_year: 2025, 2026, 2027
status: active
last_checked: "2026-12-17"
review_status: reviewed
review_basis: agent_verified

The official sources below were read and compared with this note by the agent
on 16 and 17 December 2026. No human or tax-professional review has taken
place. Where two official sources disagree, this note says so and the point
is a manual review item.

The cited VAT pages state these rules without a year limit (read 2026-12-22), so
they cover 2025, 2026 and 2027. They are separate from income-tax
bijtelling. An IB no-bijtelling conclusion is not proof of no VAT private use.
VAT commuting includes travel between home and a fixed workplace; ordinary
customer-site travel is not automatically commuting.

## Contents

- Forfait and cap
- Actual use
- Summary parameters
- Official sources

## Forfait and cap

When the records do not show the private use or the costs attributable to it,
and the entrepreneur deducts all VAT on the car costs within the normal
taxable-use limit (bd_vat_car_policy, section 2.2), the standard forfait is 2.7%
of catalogue value including VAT/BPM; it is 1.5% when no acquisition VAT was
deducted or after the fourth year following the entrepreneur's first-use year.
Thus first use in 2021 means 2.7% through 2025, then 1.5% in 2026. A used car's
original registration year alone does not establish the entrepreneur's window.
Both percentages also apply to a leased car (bd_vat_car_private_use). Lease,
employment contributions, and different purchase/first-use dates need their own
evidence.

Declare car private-use VAT in the last return of the bookyear; when the
bookyear is longer than one calendar year, use the last return of the calendar
year in which the private use takes place (bd_vat_car_private_use).

Raw annual VAT = catalogue value × applicable fraction × time available for
private use in that year × taxable-use fraction. Use the same taxable/exempt
allocation as the deduction; do not apply it again to an already reduced cap.
For an owned car in the four years after purchase, the maximum is operating/
maintenance VAT actually deducted that year plus one fifth of acquisition VAT
actually deducted. After the acquisition component expires, or without
acquisition deduction, the cap is operating/maintenance VAT actually deducted.
Take the lower of raw forfait and applicable cap. In acquisition year, or with
lease and differing dates, return raw arithmetic and a specific cap-basis
question if the established source treatment does not settle the cap; never
silently reuse a post-acquisition-year cap.

Manual review item, acquisition component of the cap: the two official sources
word it differently. bd_vat_car_private_use gives the cap for "de 4 jaren na
het jaar van aankoop" as that year's deducted operating VAT plus "1/5 deel van
de afgetrokken btw bij aankoop" (VAT deducted). bd_vat_car_policy section 2.2
gives it for the whole "herzieningsperiode", which it describes as five years
including the year of first use, as the VAT deducted in the year plus "1/5 deel
van de btw die ter zake van de aanschaf in rekening is gebracht" (VAT charged).
The two differ in the acquisition/first-use year and whenever the acquisition
VAT was only partly deducted; in those cases return both readings as a
question naming both sources instead of choosing one.

## Actual use

Accept reliable actual-use evidence, including corroborated administrative
evidence rather than assuming only a mileage log is admissible. For a plain
owned car without user contributions, the private fraction is private distance
including commuting divided by total distance.

Commuting (woon-werkverkeer) is travel between the home or place of stay and
the fixed workplace. Without an agreed fixed workplace, every journey between
home and a business address of the entrepreneur counts as commuting, including
an occasional trip there to collect materials. Travel to a building site or a
customer's address is not commuting unless that place was agreed as a fixed
workplace (bd_vat_car_commuting; bd_vat_car_policy, section 2.1).

If confirmed private use consists only of commuting (woon-werkverkeer), the
cited source (bd_vat_car_commuting) allows a shorter method: private distance
= the home-to-fixed-workplace distance × the number of times that distance is
driven in the year, set once a year against the total distance driven with
that car in the year (bd_vat_car_policy, section 2.3: "de totaal met de
desbetreffende auto in dat jaar gereden kilometers"; the bd_vat_car_commuting
example divides 5,000 by the 30,000 kilometres driven in total). The prose of
bd_vat_car_commuting words the comparison as against the kilometres "waarvoor
de auto is gebruikt voor het behalen van de belaste omzet"; do not silently use
business-only kilometres as the denominator, and return it as a manual review
item when the two readings give different amounts. For the number of working
days, the same source
allows 214 working days a year, which already accounts for holidays, sickness,
and incidental home working. Apply the 214 days pro rata when fewer than five
days a week are worked or when the private use starts or stops during the year.
Working days are not trips: convert the confirmed working days into the number
of times the home-to-workplace distance is driven (an outward and a return
journey on one working day drive it twice) and record that conversion. The
source example reports 5,000/30,000 × EUR 1,500 = EUR 250 in the last VAT
return of the year. Without any record showing the private use, the forfait
applies instead.

Multiply the source-confirmed
annual VAT cost component (current deductible operating VAT plus applicable
annual acquisition component) by that fraction. Establish acquisition-component
timing separately; do not multiply the full newly deducted purchase VAT by the
private fraction as a replacement for an annual use component. Taxable/exempt
use and private use are different allocations.

The no-administration forfait goes in the private-use rubric of the return
(bd_vat_car_private_use: "de rubriek privégebruik"; bd_vat_computer_private_use
names it "rubriek 1d 'Privégebruik'") with a zero left-column base and the VAT
in the right column; actual-use calculations need the tax base supported by the
cost evidence in the left column. Add other private-use amounts in the same
rubric. The owner aggregates at year end. Employee payments require
cost/normal-value analysis; do not run the plain no-contribution formula.

## Summary parameters

```yaml
vat_adjustment_policy:
  car_standard_fraction: '0.027'
  car_reduced_fraction: '0.015'
  car_following_years: 4
  car_acquisition_parts: 5
```

## Official sources

- bd_vat_car_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak/
- bd_vat_car_commuting: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak/woon_werkverkeer
- bd_vat_car_policy: https://zoek.officielebekendmakingen.nl/stcrt-2020-35053.html
- bd_vat_car_ib_2025: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2025/winst_uit_onderneming
- bd_vat_car_ib_2026: https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/winst_uit_onderneming
- bd_vat_computer_private_use: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik/investeringsgoederen/roerende_investeringsgoederen/voorbeeld_computer_geheel_bedrijfsvermogen (rolling page — checked 2026-12-17)
