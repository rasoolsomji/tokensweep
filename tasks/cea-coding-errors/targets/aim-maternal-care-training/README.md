# Target: Ambitious Impact, "2026 - HSS - #254: Simulation-based training for BEmONC - CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1qzLTQbqSK3VSZki6Y_nDRbJ0ArZuSpKk8ZYE9B19gvQ
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost per DALY averted of a charity that trains birth attendants in health facilities in basic emergency obstetric and newborn care (BEmONC), through short, repeated simulation sessions led by travelling "master mentors". It covers ten countries. Benefits are neonatal deaths, stillbirths and maternal deaths averted.
- It is linked from Ambitious Impact's report "Simulation-based training for emergency obstetric and newborn care" (https://research.ambitiousimpact.com/bemonc/simulation-based-training-for-emergency-obstetric-and-newborn-care/6-cost-effectiveness-analysis).

## Orientation

| Tab | Role |
|---|---|
| Assumptions & Guidance | What the model covers, then discount rates, years of life lost per death by age and conversion factors to 2023 US dollars. Feeds Costing and Effects. |
| Results table | Summary for the report, pulling from Results, with an average over eight countries. |
| Results | The results: copies costs from Costing and DALYs from Effects, divides, and adjusts for the chance of success. |
| Costing | Fixed costs, then variable costs: trainers, master mentors, training sessions, text messages, and drugs. Feeds Results. |
| Reach | Births, facilities and staff per year at scale (rows 1 to 40), then a section per country estimating births per facility (from row 43). Feeds Costing, Effects and Tractability & Counterfactuals. |
| Tractability & Counterfactuals | Chance of success, years to scale, chance the change happens anyway. Feeds Results, Effects and Costing. |
| Effects | DALYs averted per birth from the three kinds of death, then the total per year. Feeds Results. |
| Cost Conversions | Salaries by country imported from another workbook, and ratios to Ghana. Feeds Costing. |
| Data for Reach - # Births, Data - Neonatal Mortality, Data - Stillbirths, Data - Maternal Mortality, Data - Neonatal Mortality Ratio, data_pricelevel | Pasted tables from Our World in Data, WHO and the World Bank. The first feeds Reach, the last feeds Costing, the others feed Effects. |
| Data - OWID - neonatal mortalit | Table loaded from Our World in Data with `IMPORTDATA`. Read by no other tab. No units. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| GBD Weights 2023 | Pasted disability weights. No formulas, read by no other tab. No units. |

**Output cells:** `Results!F6:O6`, US dollars per DALY averted when the charity pays only for training, and `Results!F10:O10`, the same when it also pays for drugs. There is one column per country. `Results table!C13:D13` averages eight countries. Use `--watch 'Results!F6:O6' 'Results!F10:O10' 'Results table!C13:D13'` with `recalc.py`.

## Things to know

- Lower is better: the results are costs per DALY averted in 2023 US dollars, not multiples of a benchmark.
- Columns F to O are Ghana, Nigeria, Pakistan, Ethiopia, India, Chad, Guinea-Bissau, Sierra Leone, Angola and Côte d'Ivoire. Column E holds values shared by all countries. `Cost Conversions` has the same order, starting in column B.
- Ghana is included as the reference country, where a key study took place; it is not one of the authors' preferred countries (note on `Reach!F2`). Several costs are worked out for Ghana and scaled to the others with the price level in `Costing` row 86.
- The average in `Results table` row 13 leaves out Chad and Guinea-Bissau, as its label ("dropping two") indicates.
- Costs come in several years' dollars. The unit column (D in `Costing`) gives the year, and formulas convert with `Assumptions & Guidance` rows 63 to 107.
- `Assumptions & Guidance` rows 4 to 8 give a colour code for sourced inputs, guesses and calculations. The snapshot does not show colours.
- `Reach` holds a few comments by reviewers in columns E and F.
- `Cost Conversions` rows 2, 6 and 10 use `IMPORTRANGE`, a Google-only function. The export keeps only the stored results, and you cannot check what the other workbooks returned. Sierra Leone (column I) shows `#N/A` in rows 2 and 6; `Costing!M20` falls back on the price level and `Costing!M24` uses Guinea-Bissau's figure. `Cost Conversions!C3` is a second result of the import in `C2`, not a typed number.
- `Results table!A3:A11` is filled by the `TRANSPOSE` in `A2`.
- In `Data - Neonatal Mortality`, the formulas in column E beside Ghana's rows apply a fixed yearly decline to column D. Nothing reads them.
- `Data for Reach - # Births` and `Data - Maternal Mortality` were cut down to the ten countries of the model. `Data - Stillbirths`, `Data - OWID - neonatal mortalit` and `GBD Weights 2023` have no reading view: use `lookup.py` or `rows.py`.
- `recalc.py` reproduces 978 of the 1,011 formulas exactly. The other 33 (the 30 imports above, the `TRANSPOSE`, the `IMPORTDATA` and one cell in the hidden tab) keep their stored values.
- `sources/` holds snapshots of 2 public spreadsheets this workbook cites: a table of years of life lost per death and a public copy of a "Facility-based MNH BOTEC", which is behind the effect sizes in `Effects`. **Three more are not public**, listed at the end of `sources/README.md` (one of them twice, under a shortened address): Ambitious Impact's costing spreadsheet and the workbook with the price levels, both behind `Cost Conversions`, and the "#14 BEMONC CEA - SDG+ 2023" cited in column C of `Effects`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
