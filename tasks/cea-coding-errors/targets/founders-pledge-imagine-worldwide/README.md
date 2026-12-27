# Target: Founders Pledge, Imagine Worldwide: Public (Malawi, 2023)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1V-Dk9VeaRaSgbak9C-Ube1paUALtPASByZ_DdiMUX78
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of Imagine Worldwide's tablet-based numeracy and literacy lessons for primary schools in Malawi: a six-year scale-up paid for by donors (2023 to 2028), followed by a possible government takeover.
- It is linked from [Education: Evidence and Recommendations](https://www.founderspledge.com/research/education-evidence-and-recommendations) (30 November 2023), which quotes its result as 11 times GiveDirectly.

## Orientation

| Tab | Role |
|---|---|
| CEA | The model: costs, government phase, learning gains, value in WELLBYs, and the result as a multiple of GiveDirectly. Column B holds the values, C the source, D notes. |
| Budget | The budget the CEA uses for the donor-funded phase, one column per year (B to G) and column H for the years after government takeover. Its `B45` and `B46` feed CEA. |
| Budget inputs | Entered assumptions in rows 1 to 28, read by both budgets and CEA. Rows 33 to 54 hold a budget of their own, in which most of the first year is typed; its `H49` feeds CEA. |
| Effect Size | Weighted average of the learning gains in six studies. No tab reads it: its result is typed into `CEA!B16` as 0.33. |
| Sanity Checks Government costs | Asks how high government costs would have to be for the government phase to be worth nothing. A check only; feeds nothing. |
| Optimistic Budget | The same budget with tablet and solar costs spread over five years. An alternative; feeds nothing. |
| Conservative budget, based on 5 | An older projection based on 3 grades and 5 years. An alternative; feeds nothing. |
| Moral weights | Sets of moral weights side by side. The Active column (B) takes the set named in `A16`. Feeds CEA and Income benefits of Education. |
| Income benefits of Education | Turns one standard deviation of learning into a present value of ln(income). Feeds CEA. |

**Output cells:** `CEA!B40`, the final multiple of GiveDirectly after the discount for counterfactual funding; `CEA!B37` is the same before that discount and `CEA!B33` covers the donor-funded phase alone. `CEA!B6` is the cost per student-year in US dollars. Use `--watch 'CEA!B33:B40'` with `recalc.py`.

## Things to know

- Value is counted in WELLBYs. `CEA!B32` and `CEA!B36` are the WELLBYs that a dollar to GiveDirectly produces, typed from an internal Founders Pledge sheet.
- A change in `Effect Size` does not reach the result. To see its effect, set `CEA!B16` as well.
- `Budget` columns B to G are school years 2023 to 2028. `Optimistic Budget` has the same rows one column further right.
- In `Moral weights`, only the Active and FP Update 2022 columns affect the result. The others are earlier or outside sets kept for comparison.
- `Conservative budget, based on 5!G4:G8` show `#REF!`. Nothing reads them.
- `recalc.py` reproduces all 465 formulas exactly.
- `sources/` holds snapshots of 3 public spreadsheets this workbook cites. One of them (`1n3UPqnYP6`, behind the salary increase in `Income benefits of Education!B2`) is the second public version of the workbook in `targets/founders-pledge-education-income-effects`. **Six more are not public**, listed at the end of `sources/README.md`: among them Imagine Worldwide's budget projections (cited in `CEA` rows 4 to 16) and the internal sheets behind `CEA!B25`, `Income benefits of Education!B6:B9` and several cells in `Moral weights`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing. The same goes for the Google Drive files cited in `Budget inputs`.
