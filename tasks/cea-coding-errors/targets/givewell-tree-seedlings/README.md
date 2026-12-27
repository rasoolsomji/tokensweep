# Target: GiveWell, Updated value of information analysis of One Acre Fund's Rwanda seedlings RCT grant [2024] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1lIEYkle23H4kA9orEyHh6zEYv3xwG__0shWUaMmGyLI
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The workbook holds two things: a cost-effectiveness analysis of One Acre Fund's tree seedlings programme in Kenya, Burundi, Rwanda, Malawi and Ethiopia, and an estimate of what a randomised trial of the programme in Rwanda is worth, given how its result could change GiveWell's later funding.
- GiveWell's page on the trial grant links it: https://www.givewell.org/research/grants/one-acre-fund-tree-rct-january-2023
- The 2023 version of the workbook is in `sources/1GEQDO03Zt`. All tabs but the last are identical to it, cell for cell. In `Updated VOI` only the study cost (`B4`) was changed, with the results that follow from it.

## Orientation

| Tab | Role |
|---|---|
| Cost-effectiveness analysis | The model at current costs. Three columns per country (B to P), one per scenario of cost and duration of benefits. No other tab reads its results. |
| Cost-effectiveness analysis at (name cut short: the costs are "at scale") | The same model, row for row, at the lower costs expected at a larger scale. One column per country (B to F). Feeds Program costs and room for more. |
| Program costs and room for more | Cost per farmer and funding gaps, pasted from One Acre Fund's internal projections, and a summary table (A1:C7) for the value of information estimate. Feeds both analysis tabs and Updated VOI. |
| Kenya, Burundi, Rwanda, Malawi, Ethiopia | One tab per country: what a tree yields and costs a farmer each year for 20 years, turned into a change in the logarithm of household income over 15 and over 10 years. Feed both analysis tabs and Summary Tables. |
| Summary Tables | Farmer costs and tree revenues by country, collected from the country tabs. Nothing reads it. |
| Substitution Evidence | How far the programme's trees replace trees farmers would have planted anyway (`B22`). Feeds the country tabs. |
| Household Income | Mean household income by country. Feeds the country tabs. |
| Seedling survival adjustment | Trees lost after the first year, in three scenarios (`K23`). Feeds both analysis tabs. |
| Updated VOI | The value of the trial: three scenarios for its result, weighted by probability. |

**Output cells:** `Updated VOI!B44`, the cost-effectiveness of paying for the trial in multiples of cash transfers, and `Updated VOI!B51`, the same allowing for the chance that One Acre Fund would have paid for it. For the programme itself: `Cost-effectiveness analysis!B132:P132` and `Cost-effectiveness analysis at !B132:F132`, also in multiples of cash transfers. Use `--watch 'Updated VOI!B44' --watch 'Updated VOI!B51' --watch 'Cost-effectiveness analysis!B132:P132' --watch 'Cost-effectiveness analysis at !B132:F132'` with `recalc.py`.

## Things to know

- The name of the tab `Cost-effectiveness analysis at ` ends in a space. Keep it in cell addresses.
- In `Cost-effectiveness analysis`, columns B to D are Kenya, E to G Burundi, H to J Rwanda, K to M Malawi and N to P Ethiopia. Within each country the first column has costs averaged over three years and benefits for 15 years, the second has costs under faster growth and benefits for 15 years, and the third has costs as in the first and benefits for 10 years.
- In `Program costs and room for more` the summary in columns A to C lists Kenya, Burundi, Rwanda, while the cost and funding blocks to its right list Kenya, Rwanda, Burundi. Costs and funding gaps in those blocks are negative numbers; funding gaps are in thousands of dollars and the summary in millions.
- Results are in multiples of GiveDirectly's cash transfers. The figure 335 inside the formulas of the analysis tabs is GiveDirectly's units of value per 100,000 dollars, and `Updated VOI!B10` holds the same quantity per dollar (0.00335). The donation of 100,000 dollars is arbitrary.
- The country tabs are adapted from One Acre Fund's own model and do not share a row layout: rows and products differ from tab to tab. Malawi models a different tree species from the others.
- Income is discounted at 6.5% in the country tabs, not GiveWell's usual 4%; the notes there say why.
- The leverage and funging rows (43 to 133) come from GiveWell's shared template. Some labels and notes still mention other programmes, such as a "Community Health Program" or the Global Fund.
- `AVERAGE.WEIGHTED` in `Updated VOI` is a Google-only function, but `recalc.py` can compute it. It reproduces all 3,898 formulas exactly.
- `sources/` holds snapshots of four public spreadsheets this workbook cites, all those it links. The costs, funding gaps and tree data that One Acre Fund sent to GiveWell are not published as spreadsheets. A typed value whose note cites them cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
