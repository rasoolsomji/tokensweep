# Target: Ambitious Impact, "2025 - H+C - #221 Brick kiln training - CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1L6vRvGHUNUM1qHODib6m1qyRGbn0yaiFTAcI3zH1JFE
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve by training the owners and operators of zigzag brick kilns in South Asia to burn coal more efficiently. It has two results: dollars per DALY averted through cleaner air, and dollars per ton of CO2 equivalent averted. The effect sizes come from a trial in Bangladesh (Brooks et al. 2025).
- It is linked from Ambitious Impact's report "Reducing Air Pollution by Improving Brick Kiln Energy Efficiency" (https://zenodo.org/records/16410776).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| CEA-Health | The health model, top to bottom: costs, DALYs per kiln, reach, chance of success, timing and discounting, results. |
| CEA-GHG | The same structure for greenhouse gases. Takes many inputs from CEA-Health. |
| Country data | One row per country or state: kiln numbers, engineer cost factor, population growth, and pasted results. Feeds both models through the location chosen in their cell B4. |
| Uncertainty (hidden) | Results of a simulation script, pasted as values. Read by no other tab. No units. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| Data Engineer costs | Engineer salaries by country, and the cost per kiln that follows. Feeds Country data. |
| Data DALY burden from GBD | Pasted DALYs from outdoor air pollution. No formulas. Read only by Calc DALY per kiln (not used). |
| Data Population and land area d | Area and population of Indian states and Pakistani provinces. Read only by the hidden tab Calc Kiln numbers, proportion. |
| Revenue generation | Side calculation: how much kiln owners gain from the training. Feeds nothing. |
| Reach estimate | Side calculation: how many kilns a team can train in a season. Feeds nothing. |
| % air pollution caused by kilns | Published estimates of the kilns' share of air pollution. No formulas. Read only by Calc DALY per kiln (not used). |
| Calc Short-term warming | Side calculation: warming effect over shorter periods than in CEA-GHG. Feeds nothing. |
| Calc DALY per kiln (not used) (hidden) | Earlier estimate of DALYs per kiln. Read only by Calc Short-term warming. |
| Calc Kiln numbers, proportion, (hidden) | Kiln numbers and density by state. Read by no other tab. No units. |
| Countries, Median salaries, Other data tables, GBD weights (hidden) | Data that comes with the template. Read by no visible tab. No units. |

**Output cells:** `CEA-Health!B313`, US dollars per DALY averted, and `CEA-GHG!B321`, US dollars per ton of CO2 equivalent averted. The row above each gives the same result as impact per $1,000. Use `--watch 'CEA-Health!B313' 'CEA-GHG!B321'` with `recalc.py`.

## Things to know

- In both output cells lower is better. The results are costs per unit of benefit, not multiples of a benchmark.
- Each model shows one location at a time, chosen in its own cell `B4`. Both are set to Uttar Pradesh, India. To see another, use `--set 'CEA-Health!B4=PAK-Punjab'` with a name from column A of `Country data`, and do the same for `CEA-GHG!B4`. Only the engineer cost and the population growth rate change with the location: the DALYs per kiln (`CEA-Health` rows 41 to 96) are worked out once, for northern India. `CEA-GHG!B37` switches between warming over 100 years (`GWP-100`, the current setting) and 20 years (`GWP-20`).
- `Country data` columns K and L hold results pasted by a script for every location. The values in L match the report's scenario in which kiln owners pay the variable costs ($166 per DALY in Uttar Pradesh), not the current setting. `CEA-GHG!F311:N315` also holds pasted results, for different numbers of kilns and time horizons.
- The template works out the discounted totals twice: with closed formulas under "Timing to scale and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree.
- Discounting is written as `(1 - rate)^years` throughout.
- Columns I to L of both models are an optional uncertainty section, and column K uses random numbers. Many cells there show `#REF!` or `#NUM!`. Only the hidden Uncertainty tab reads them. The `#DIV/0!` cells further down (`CEA-Health!B262:B267`, `CEA-GHG!B271:B275`) belong to an optional section on government costs that was left unfilled.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 5,247 of the 5,258 formulas exactly. `CEA-GHG!B98` is a very small number (about 9e-11) that the snapshot shows as 0. The other 11 (random numbers in column K, and cells in hidden tabs) keep their stored values.
- The two spreadsheets linked in this workbook are not public, but neither is a source of the model's values: one is an example model named in `Key`, the other a data table linked from a hidden tab.
