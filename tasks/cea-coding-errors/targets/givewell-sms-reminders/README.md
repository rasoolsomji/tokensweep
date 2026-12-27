# Target: SMS reminders for vaccination - May 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1NRhh4OBfG5hFsVR27BP_rlUUnjTgQ7Y9le-uFGeMCuM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of a programme in Nigeria that sends caregivers SMS reminders about infant vaccinations. It is a general model for the intervention, not for one grant. Linked from GiveWell's [report on SMS reminders for vaccination](https://www.givewell.org/international/technical/programs/sms-reminders-for-vaccination).

## Orientation

| Tab | Role |
|---|---|
| CEA_simple | A shortened restatement of CEA - Main, pulling from it, with 25th and 75th percentile guesses beside it. Nothing reads it. |
| CEA - Main | The model, for a donation of $100,000 in Nigeria. All values are in column B. |
| Uptake | The studies in the meta-analysis of SMS reminders, and the step from the pooled effect to the reduction in unvaccinated infants (`B30`, which feeds CEA - Main). |
| Aggregate coverage estimates | Vaccination rates in Nigeria without the programme, combined over vaccines into one figure (`D33`, which feeds CEA - Main). |
| Probability of death | Probability of death by cause and age group, narrowed to the share each vaccine targets. Feeds CEA - Main and both efficacy tabs. |
| Vaccine efficacy data | Efficacy of each vaccine, and each vaccine's share of vaccine-preventable deaths under age 5. Feeds CEA - Main and three supporting tabs. |
| Vaccine efficacy in older age g | The same weighting for ages 5 to 14, 15 to 49 and 50 to 74. Feeds CEA - Main. |
| Vaccination coverage at time of | Vaccination rates behind the mortality data, from the 2017 and 2021 MICS surveys, and each dose's share of the mortality reduction. Feeds CEA - Main, Aggregate coverage estimates and Vaccine efficacy data. |
| Self-report bias for MICS | Share of reported vaccinations that rest on the mother's report, by survey. Feeds Vaccination coverage at time of. |
| Deaths before vaccine administe | Share of under-five deaths that occur before the age of vaccination. Feeds Probability of death. |
| Adjustment for vaccines with mu | Protection from each dose of vaccines given in several doses. Feeds Vaccination coverage at time of. |
| Government and Gavi costs | What the government and Gavi pay per additional child immunised. Feeds the leverage and funging section of CEA - Main. |
| Baseline vaccine coverage and p | Entered coverage rates by vaccine and population under age 1 in Nigeria, by year. No formulas. Feeds Government and Gavi costs. |
| Source WHO total expenditure, Source WHO gov expenditure | Pasted spending on routine immunisation by country and year. No formulas. Feed Government and Gavi costs. |
| Source UNICEF data | Pasted vaccination coverage for eight countries. No formulas, and no tab reads it. |
| Source GBD data | Pasted under-five deaths by cause and age in Nigeria, 2021. No formulas. Feeds Deaths before vaccine administe. |
| RFMF | Room for more funding: births in countries where under 70% of infants get a third DTP dose, times the cost per infant. Reads `CEA - Main!B6`; nothing reads it. |

**Output cells:** `CEA - Main!B264`, cost-effectiveness in multiples of GiveDirectly's cash transfers (row 3 repeats it), and `CEA - Main!B271`, cost per life saved. Use `--watch 'CEA - Main!B264' --watch 'CEA - Main!B271'` with `recalc.py`. `RFMF!K2` is a separate result, in dollars.

## Things to know

- **`recalc.py` cannot follow a change through `Aggregate coverage estimates!D33`**, because that formula uses `TRANSPOSE`. It keeps its stored value and prints a note. Any change to vaccination rates, dose weights or vaccine efficacy then shows only part of its effect on the results. To get the full effect, add this to your command: `--set 'Aggregate coverage estimates!D33==M10*E18+N10*E19+O10*E20+P10*E21+Q10*E22+R10*E23+S10*E24+T10*E25+U10*E26+V10*E27+W10*E28'`. It gives the same value as the stored one when nothing else is changed.
- The donation of $100,000 (`CEA - Main!B5`) is an arbitrary size.
- Results are in multiples of the value per dollar typed in `CEA - Main!B136` (0.0033545).
- BCG rows for tuberculosis are left blank or zero on purpose. The note on `Vaccine efficacy data!A11` explains why.
- In `CEA_simple`, columns E to H hold typed values: percentile guesses for the inputs (E, F) and the cost-effectiveness at each (G, H).
- In `Uptake`, the pooled effect (`B22`) and the study weights (columns M to O) are typed results of a meta-analysis run in R outside the workbook. Study details are in `sources/1Zbh4giRrg`.
- Some tabs use Google's `FILTER` or `AVERAGE.WEIGHTED`. The view says that the export keeps only their stored result, but `recalc.py` does work them out.
- In `RFMF`, 40 cells of column H show `#N/A`, where a country has births but no coverage figure. The total in `I2` skips them.
- `recalc.py` reproduces 1,108 of the 1,109 formulas exactly. The other one is `Aggregate coverage estimates!D33` (above), which keeps its stored value.
- `sources/` holds snapshots of 11 public spreadsheets this workbook cites. **One more is not public**: GiveWell's malaria chemoprevention analysis, cited in the note on `CEA - Main!A111` and listed at the end of `sources/README.md`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- One of the sources, `sources/1wgOBAp8bN`, is a target of its own (`targets/givewell-immunization-cash-transfers`). An error inside it belongs there.
