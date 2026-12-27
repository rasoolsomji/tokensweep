# Target: GiveWell, Taimaka malnutrition treatment CEA, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1O6V1IUGmZhSfVM0y215uJkB-_CT7pUsa9CSIdGL3fK8
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of a three-year grant (2025 to 2027, $4.8 million) to Taimaka to treat severe acute malnutrition in children in Gombe state, Nigeria.
- GiveWell's [page on the grant](https://www.givewell.org/research/grants/taimaka-acute-malnutrition-treatment-in-gombe-state-nigeria-november-2024-and-program-monitoring-march-2025) links it. `targets/givewell-malnutrition` is an earlier model built on the same template, for ALIMA.

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of Main CEA, with typed 25th to 75th percentile ranges in columns G and H. |
| Main CEA | The model: value from mortality reduction and development effects, then adjustments, cost and result. One column. |
| Optionality | Adds the value of what GiveWell may learn from the grant for future funding, under three benchmarks and three ten-year budget scenarios. Reads the result of Main CEA; nothing reads it. |
| Leverage and funging | How the government and other funders respond to the grant. Takes total value from Main CEA and returns the adjusted value to it. |
| Untreated mortality | Annual mortality of children with untreated moderate (MAM) and severe (SAM) acute malnutrition. The results are in rows 45 and 46; the supporting calculations are in the rows below. Feeds Main CEA and MR ceiling analysis. |
| Treatment effect | Typed mortality ratios of untreated to treated children, for government and NGO treatment. No formulas; it is audited as a data unit. Feeds Main CEA and Leverage and funging. |
| Treatment change | How many children move from no treatment, or from government treatment, to Taimaka, with population and coverage calculations below. Feeds Main CEA, Leverage and funging, Optionality and Untreated mortality. |
| Excluded effects | Percentage adjustments for effects not modelled. Feeds Main CEA. |
| Costs | The three-year budget. Cell `B1` feeds the model. The rest is a breakdown by category and a copy of Taimaka's 2025 outpatient budget in naira. |
| Population calc | Pasted IHME deaths and death rates for Gombe, 2021. No formulas; it is audited as a data unit. Feeds Untreated mortality. |
| Moral weights | Value of averting a death by age, averaged with the age split of treated children. Feeds Main CEA. |
| Downside adjustment | Typed percentages for wastage, monitoring and similar risks. Feeds Main CEA. |
| MR ceiling analysis | Highest plausible mortality among untreated malnourished children, giving the plausibility adjustment in Main CEA row 6. |
| Incidence correction factor (IC | The factor that turns prevalence at one moment into cases over a year. Feeds Treatment change and MR ceiling analysis. |

**Output cells:** `Main CEA!B63`, cost-effectiveness in multiples of GiveDirectly's cash transfers. `Simple CEA!F41` is the shortened model's version of the same figure. `Optionality!B32` is the figure with the value of learning included. Use `--watch 'Main CEA!B63' --watch 'Simple CEA!F41' --watch 'Optionality!B32'` with `recalc.py`.

## Things to know

- The model counts only SAM cases. MAM cases are typed as 0, so every MAM row downstream is 0.
- `Treatment change` and `Costs!B1` are three-year totals; `Main CEA` works per year and divides them by 3.
- Cases and children are different counts: `Treatment change` row 5 converts one into the other.
- The benchmark is typed: 33.5 units of value per $10,000 in `Main CEA!B62`, and 0.00335 per dollar in `Optionality` row 9. The cell notes say why an older value is still used.
- `Optionality` columns B to D are three possible benchmarks for future grants (8, 10 and 12 times cash), weighted in row 8. Budgets from row 37 on are in millions of dollars.
- In `Costs` rows 33 to 165, unit costs and line totals are stored as text such as `₦75,000.00`; only quantities and subtotals are numbers. The original is in `sources/1acFUDU2-N`, tab "AC 1 - OTP". These rows feed only the percentages in `J5:J15`, which nothing outside the tab reads.
- `Untreated mortality!C3:D4` and `L69:L73` are side calculations that nothing reads.
- `MR ceiling analysis` reads the unadjusted mortality rates from `Main CEA` rows 4 and 5 and returns the adjustment to row 6. It and `Incidence correction factor (IC` also read each other. None of this is circular.
- Several formulas use the Google function `AVERAGE.WEIGHTED`. The view marks them as recovered from the export; `recalc.py` does compute them.
- `recalc.py` reproduces all 391 formulas exactly.
- `sources/` holds snapshots of 11 public spreadsheets this workbook cites, including Taimaka's budgets and its own model. Some inputs come from emails and conversations that are not public; the cell notes say so. One of the 11, `1sdCMECxGX`, is the target `givewell-malnutrition`: an error inside it belongs there.
