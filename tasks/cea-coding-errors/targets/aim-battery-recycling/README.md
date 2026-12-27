# Target: Ambitious Impact, "2024- I&G - #16 ULAB regulation - S5 Cost Effectiveness Analysis (CEA)"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/18D2h-PDdpo2_ev1LK8nN_otvsLc-fZk13z_k0wtjfOw
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new policy charity would achieve by persuading governments to regulate the recycling of used lead-acid batteries (ULAB), which poisons people living nearby with lead. It is worked out for Thailand and scaled to three countries. The expected effect of regulation is modelled on Brazil.
- It is linked from Ambitious Impact's report "Advocacy for used lead-acid battery recycling regulation" (https://zenodo.org/records/16411925).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| Main model | The model, top to bottom: costs, cut in lead exposure, health effect, effect on IQ and income, reach, chance of success, timing and discounting, results. |
| Top Down - GBD (hidden) | Earlier estimate from the national health burden of lead, for Bangladesh, Argentina and Thailand. Its results show `#REF!`. Read only by Bottom Up. No units. |
| Top Down - BLL (hidden) | Earlier estimate from blood lead levels, for the same countries. Its results show `#REF!`. Read by no other tab. No units. |
| Overall GBD ULAB recycling | Low, best and high estimates of the share of the world's lead burden that comes from battery recycling. No formula in Main model reads it, but `Main model!D34` names it as one basis for the typed 15% in `B34`. |
| Bottom Up (hidden) | Earlier estimate from the number of recycling sites. Its results show `#REF!`. Read by no other tab. No units. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| Median salaries | Median salary by country. Columns A to G are the matched table, columns M onwards the source data. Feeds the policy costs in Main model. |
| Countries | List of country names and their variants, used for matching. No formulas, so no units. |
| Data Other data tables | The template's stock of data, pasted side by side: population, birth rates, population growth, purchasing power, wages, disability weights. Read by no other tab. |

**Output cells:** `Main model!B283`, US dollars per DALY-equivalent, and `Main model!B285`, US dollars per consumption doubling. The cell below each gives the same result per $1,000. Use `--watch 'Main model!B283:B286'` with `recalc.py`.

## Things to know

- A DALY-equivalent adds health effects (DALYs averted) and income effects (converted at 2.5 consumption doublings per DALY). For `B283` and `B285` lower is better. The results are costs per unit of benefit, not multiples of a benchmark.
- Everything about Thailand except the median salary is typed in. Changing the country in `B4` changes only the salary and the policy costs.
- The template works out the discounted totals twice: with closed formulas under "Scale timing and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree, and `C267` says so for the impact. The two are not built alike there: the timeline (row 266) moves from the discount rate in `B165` to the one in `B166` after year 11, and the closed formulas use `B165` throughout.
- Discounting is written as `(1 - rate)^years`, except `B86`, which uses the spreadsheet's `PV` function.
- Rows 64 to 68 and 91 to 93 sketch how the effects might grow over time. The authors say in `D64` and `D91` that this is not part of the model.
- The error cells in `B223:B236` and `B290:B298` belong to an optional section on costs to governments that was left unfilled. No headline result reads them.
- `Main model!B165`, `B166` and column AH of `Data Other data tables` use a function that exists only in Google Sheets (`AVERAGE.WEIGHTED`). `recalc.py` works it out.
- The hidden tabs that show `#REF!` point to a tab that is not in this workbook ("Main CEA - Top down GBD").
- The `#VALUE!` cells in `Median salaries` are countries whose source data is "NA".
- Suggested defaults in square brackets, such as "[suggest: 4]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 4,498 of the 4,499 formulas exactly. The other one, in a hidden tab, keeps its stored value.
- `sources/` holds snapshots of 2 public spreadsheets this workbook cites: a Fortify Health model (cited for `Main model!B79`) and GiveWell's "Pure Earth BOTEC" (cited only in a hidden tab). One more is not public: a table of population growth rates linked in `Data Other data tables!K3`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
