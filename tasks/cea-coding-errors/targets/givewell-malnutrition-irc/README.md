# Target: GiveWell, Malnutrition treatment CEA (IRC standard protocol), 2023 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1gTa8AglabnV3BK06hMf-UYtMOK3MxgI3iT2RtWJ5MtM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of extending the International Rescue Committee's (IRC) treatment of acute malnutrition in children aged 6 to 59 months, under the standard protocol, in DRC, Burkina Faso, Somalia, Niger and Chad.
- GiveWell's [page on the grant](https://www.givewell.org/research/grants/international-rescue-committee-malnutrition-treatment-january-2024) links it. `targets/givewell-malnutrition` is built on the same template for ALIMA's combined protocol.

## Orientation

| Tab | Role |
|---|---|
| Moral weights | Value of averting a death by age, averaged with the age split of treated children (`B11`), and development benefits per treatment-year of seasonal malaria chemoprevention (`B22`). Feeds IRC Main CEA. |
| Simple CEA | A shortened restatement of IRC Main CEA for each country, with typed 25th to 75th percentile ranges in columns G and H, and the average across countries (`F35`). |
| IRC Main CEA | The model: value from mortality reduction, development effects and vaccination, then adjustments, cost and result. One column per country. |
| IRC Leverage and funging | How governments, UNICEF, the World Food Programme and other funders respond to the grant. Takes total value from IRC Main CEA and returns the adjusted value to it. |
| IRC Treatment effect | Typed mortality ratios of untreated to treated children, for government and IRC treatment. No formulas; it is audited as a data unit. Feeds IRC Main CEA and IRC Leverage and funging. |
| IRC Costs | IRC's extension budgets and treatment targets, turned into a one-year cost per country in row 2. Feeds IRC Main CEA, IRC Treatment change and Simple CEA. |
| IRC Untreated mortality | Annual mortality of children with untreated moderate (MAM) and severe (SAM) acute malnutrition. The results are in rows 44 and 45; the supporting calculations are in the rows below. Feeds IRC Main CEA, and one cell each of Moral weights and IRC Treatment change. |
| IRC Treatment change | How many children move from no treatment, or from government treatment, to IRC treatment. Rows 31 to 47 are sense checks. Feeds IRC Main CEA, IRC Leverage and funging and Simple CEA. |
| IRC Downside adjustment | Typed percentages for wastage, monitoring and similar risks. Feeds IRC Main CEA. |

**Output cells:** `IRC Main CEA!B74:F74`, cost-effectiveness in multiples of GiveDirectly's cash transfers, one per country. `Simple CEA!F35` is the average across the five countries, weighted by budget. Use `--watch 'IRC Main CEA!B74:F74' --watch 'Simple CEA!F35'` with `recalc.py`.

## Things to know

- The country order differs between tabs. The `IRC` tabs run DRC, Burkina Faso, Somalia, Niger, Chad in B to F. `Simple CEA` has Burkina Faso in F, then DRC, Somalia, Niger and Chad in I to L; G and H hold its typed ranges.
- `IRC Costs` holds three budgets: three months, year 4 and year 5. DRC and Somalia have 15 months of budget and the others 27. Row 2, and row 29 of `IRC Treatment change`, divide by those months and multiply by 12.
- Somalia is the only country with MAM cases in the model; the MAM rows are 0 elsewhere.
- Placeholders are marked in the sheet: column D of `IRC Treatment effect` is headed Ethiopia and stands in for Somalia, as do the ratios in `IRC Untreated mortality!D40:D41`; Nigeria's age split stands in for Niger's (`E104`), and Mali's for all countries (rows 108 to 112).
- Vaccination benefits are modelled only for Somalia and Chad. The note on `IRC Main CEA!A62` explains the different excluded-effects figures for DRC and Somalia.
- The benchmark is typed in `IRC Main CEA` row 73: 33.5 units of value per $10,000 given to GiveDirectly.
- Several formulas use the Google function `AVERAGE.WEIGHTED`. The view marks them as recovered from the export; `recalc.py` does compute them.
- `recalc.py` reproduces all 1,040 formulas exactly.
- `sources/` holds snapshots of 4 public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the development effects workbook behind `IRC Main CEA` row 43. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing. Many other inputs come from surveys, reports and emails that are not in `sources/`; the cell notes name them.
