# Target: Ambitious Impact, "2024 - I&G - #71 - S5 CEA Differential Learning"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1_aj1K6JH9XhlwWBIRm3mJpmwbqRVkn8ognzyAcKbDKw
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve by bringing Teaching at the Right Level (grouping children by what they can do, not by age) to 10% of eligible children in a country. The gain is higher income as an adult. The country chosen is the Philippines.
- It is linked from Ambitious Impact's report "Differentiated Learning for Foundational Education" (https://zenodo.org/records/16411886).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| Main CEA | The model, top to bottom: costs, effect on test scores and income, reach, chance of success, timing and discounting, results. |
| Country data | One row per country: income per person, number of eligible children, and pasted results. Feeds Main CEA through the country chosen in its cell B4. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| LIC, LMC | Sorts countries into income groups and averages income per person in each. Feeds the cost per learner in Main CEA. |
| Uncertainty | The template's simulation tab, never run. Rows 15 to 1014 hold only the numbers 1 to 1000. Feeds nothing. |
| Countries | List of country names and their variants, used for matching. No formulas, so no units. |
| Data Median salaries | Median salary by country. Columns A to G are the matched table, columns M onwards the source data. Feeds staff costs in Main CEA. |
| Data Fertility rate (2022) | Births per woman by country, in the same layout. Feeds nothing. |

**Output cells:** `Main CEA!B270`, US dollars per consumption doubling, and `Main CEA!B269`, consumption doublings per $1,000. Use `--watch 'Main CEA!B269:B270'` with `recalc.py`.

## Things to know

- One consumption doubling is one person's consumption doubled for a year. For `B270` lower is better. The results are costs per unit of benefit, not multiples of a benchmark.
- To see another country, use `--set 'Main CEA!B4=India'` with a name from column A of `Country data`. That changes income per person, the cost per learner, salaries and the number of children. The fertility rate in `B63` is typed for the Philippines and does not change.
- `Country data` column C holds results pasted by a script, one per country. They do not match the current settings: the Philippines shows $11.60 there and $44.90 in Main CEA. The report gives a range of $12 to $45, depending on how strongly test scores raise income (`Main CEA!B49`).
- The template works out the discounted totals twice: with closed formulas under "Timing to scale and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree.
- Discounting is written as `(1 - rate)^years` throughout.
- Columns I to L of Main CEA are an optional uncertainty section. Column K uses random numbers and has `#REF!` cells. Only the Uncertainty tab reads it. The `#DIV/0!` cells in `B219:B223` belong to an optional section on costs to governments that was left unfilled.
- The `#VALUE!` cells in `Data Median salaries` are countries whose source data is "NA".
- In `Uncertainty`, `C4:E6` look typed but are filled by the formulas in `B4:B6`.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 7,121 of the 7,142 formulas exactly. The other 21 (random numbers in column K, regional averages in `Country data`, and cells in Uncertainty and the hidden tab) keep their stored values.
- `sources/` holds snapshots of 2 public spreadsheets this workbook cites: Ambitious Impact's geographic assessment for the same idea (cited for `Country data` column E) and an older Fortify Health model (cited for `Main CEA!B45`). One more is not public: an example named in `Key`, behind no value in the model.
