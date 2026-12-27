# Target: Ambitious Impact, "#159 - CEA - Boosting access to asset-collateralized loans for small-scale farms"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1i3RAtRytLMSrSRFB6mHGxRI6B2XDS2Ok1fiKniOszwk
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve in Kenya by helping savings and credit cooperatives (SACCOs) offer small dairy farmers loans for a water tank, with the tank itself as the security. The gain is extra income from milk, less the loan repayments. The effect sizes come from a trial in Kenya (Jack et al. 2023).
- It is linked from Ambitious Impact's report "Increasing Access to Novel, Low-Risk Loans for Smallholder Farmers" (https://zenodo.org/records/16315074).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| Notes (hidden) | Six lines on what counts as a cost: a loan is not a cost to the lender, and its interest and repayments are a cost to the farmer. No formulas. No units. |
| Main CEA | The model, top to bottom: shared parameters, costs, income effect, girls' education, reach, chance of success, timing and discounting, results. |
| Per-month farm economics | One row per month for 30 years: loan balance and payments, extra milk sales, income doublings, household size. The totals in row 364 feed the income effect in Main CEA. |
| Household size extrapolation | Fits a curve to six survey values of rural household size and extends it to 2060. Feeds the household size in Per-month farm economics. |
| Household size extrapolation te (hidden) | Blank version of the same calculation. Read by no other tab. No units. |
| Country data (hidden) | The template's list of countries, not filled in. Shows the headline result and feeds nothing. No units. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |

**Output cells:** `Main CEA!B366`, US dollars per consumption doubling, and `Main CEA!B367`, the same result in US dollars per DALY averted. `B365` gives consumption doublings per $1,000. Use `--watch 'Main CEA!B365:B367'` with `recalc.py`.

## Things to know

- One consumption doubling is one person's consumption doubled for a year. Lower dollar figures are better. The results are costs per unit of benefit, not multiples of a benchmark.
- Money appears in Kenyan shillings (KSH) and US dollars. The rate is in `Main CEA!B16`, which also has the name `KSHtoUSD`.
- `recalc.py` cannot follow two things in this workbook, so a change to them shows too small an effect or none: the household size looked up in column AA of the monthly tab, and the curve fitted in rows 5 to 9 of `Household size extrapolation`. Work those out by hand. The tool prints a note when a change runs into them.
- In `Household size extrapolation`, `C5:C9`, `H5:H9`, `B6:B9` and `G6:G9` look typed but are filled by the `LINEST` formulas in `B5` and `G5`.
- The effects of the trial are measured per farmer offered a loan. Rows 108 to 113 of Main CEA convert them to effects per farmer who took one.
- Girls' education (rows 121 to 155) is modelled but switched off in `B122`. To switch it on in `recalc.py`, use `--set 'Main CEA!B122=1'`, not `TRUE`.
- The template works out the discounted totals twice: with closed formulas under "Timing to scale and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree.
- In `Main CEA` discounting is written as `(1 - rate)^years`. The monthly tab divides by `(1 + monthly rate)^months`.
- Columns I to L of Main CEA are an optional uncertainty section. Column K uses random numbers and has `#REF!` cells. No result reads it. The error cells in `B315:B319` and `B372:B374` belong to an optional section on costs to governments that was left unfilled.
- Columns F and G of Main CEA hold reviewers' comments and the author's replies. They explain several choices.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 10,249 of the 10,812 formulas exactly. Two more agree to nine digits (`Main CEA!A1`, `Household size extrapolation!K94`). The other 561, nearly all in the monthly tab, keep their stored values.
- The one spreadsheet this workbook cites, an example named in `Key`, is not public. No value in the model depends on it.
