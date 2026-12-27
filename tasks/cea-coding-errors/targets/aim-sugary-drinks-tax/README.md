# Target: Ambitious Impact, "2025 - W - #1 SSB taxation CEA" (taxes on sugar-sweetened beverages)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1pQJPr5Sr9x_4V4izNiM9g2A6ywbAsdJFQqHbr_1Mfes
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost per DALY averted of a new charity that lobbies one government for a 20% tax on sugar-sweetened beverages (SSBs), in each of ten countries. Benefits are fewer DALYs from ischaemic heart disease and type 2 diabetes.
- It is linked from Ambitious Impact's report "Reducing diet-related disease through taxes on sugary drinks" (https://zenodo.org/records/18176116).

## Orientation

| Tab | Role |
|---|---|
| Guidance (hidden) | General advice on using the template. No calculations, no units. |
| Assumptions & Guidance | Discount rates, conversion factors and other values shared by Ambitious Impact's models, then a list of data sources. No formulas. Feeds Effects, Costing and Results. |
| Results | The results. Copies costs from Costing and DALYs from Effects, divides, and applies Tractability & Counterfactuals. Row 2 sets the country names used in the other tabs. |
| Reach | From tax rate to the fall in consumption: pass-through, price elasticity, enforcement in each country. Feeds Effects. |
| Tractability & Counterfactuals | Chance of success, years to scale, chance the change happens anyway. Feeds Costing and Results. |
| Costing | Fixed costs, with staff salaries by country. Variable costs are zero. Feeds Results. |
| Effects (OLD) (hidden) | Earlier version that worked through obesity. Read by no other tab. No units. |
| Effects | Consumption before and after the tax, relative risks at each level, DALYs averted for the two diseases, discounting over 30 years. Feeds Results. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| GBD Weights 2023 (hidden) | Pasted disability weights. No formulas, read by no other tab. No units. |

**Output cells:** `Results!F9:P9`, US dollars per DALY averted, adjusted for the chance of success. Column F is the average of the ten countries in G to P. Row 10 gives the same result as DALYs per $1,000. Use `--watch 'Results!F9:P9'` with `recalc.py`.

## Things to know

- In row 9 lower is better: it is a cost per DALY averted in 2023 US dollars, not a multiple of a benchmark. The report compares it with a bar of $220 per DALY.
- **The results do not respond to `Reach`.** The relative risks in `Effects` rows 9, 10, 15 and 16 are typed values read off IHME's risk curves at the consumption levels in rows 3 and 6. Changing the tax rate, an elasticity or the enforcement rate therefore moves `Effects` rows 4 to 6 but nothing after them. To measure the effect of a correction there, you would need new relative risks from the curves. Changes to costs, the burden of disease, timing, substitution (`Effects!F29`) or the chance of success do move the results.
- Columns G to P are Senegal, Cuba, Germany, Trinidad and Tobago, Japan, Kuwait, Jordan, Uruguay, Algeria and Costa Rica. Column F holds either their average or a value shared by all.
- Discounting is written as `(1 - rate)^years` throughout, as the descriptions in column B say.
- Many inputs come from CEARCH's report on diabetes, named in column D.
- `recalc.py` reproduces 831 of the 832 formulas exactly. The other one is in the hidden `OLD 2023 CEA` tab and keeps its stored value.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites, a table of years of life lost per death. **Two more are not public**, listed at the end of `sources/README.md`: Ambitious Impact's costing spreadsheet, behind the salaries in `Costing` row 8, and an animal-welfare workbook that the model does not use. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
