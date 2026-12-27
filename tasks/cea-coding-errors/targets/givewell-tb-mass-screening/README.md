# Target: Mass screen and treatment for tuberculosis, India (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1j5eDzNF_nqrJLpnfbI55oKaqX7O67_eN7x0ypkrQUak
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A rough model of the cost-effectiveness of screening a whole population in India for tuberculosis (TB) and treating those who have it. The main tab is headed "BOTEC" (back-of-the-envelope calculation). Linked from GiveWell's [report on mass screen-and-treatment programs for TB](https://www.givewell.org/international/technical/programs/mass-screen-and-treatment-programs-tuberculosis).
- **The model is small.** It is four visible tabs with 109 formulas. The workbook has 11 more tabs, which are hidden, belong to older versions and are read by no visible tab. They were left out of the snapshot: `CEA_Feb23`, `CEA_RCT_Feb23`, `CEA_superceded`, `CEA_RCT_superceded`, and seven whose names begin with `v9` (budgets and assumptions for a programme in five cities).

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of CEA. Reads CEA, Costs and Moral weights; nothing reads it. |
| CEA | The model, for a population of one million: costs, deaths averted, morbidity averted, cost of illness averted, result. All values are in column B. |
| Moral weights | Value of averting a TB death in India, from GiveWell's values by age and pasted 2019 deaths by age. Feeds CEA and Simple CEA. |
| Costs | Cost per person screened in published studies, averaged, adjusted, and turned into a cost per person in the population (`H14`). Feeds CEA and Simple CEA. |

**Output cells:** `CEA!B57`, cost-effectiveness in multiples of GiveDirectly's cash transfers. `Simple CEA!B17` reaches the same figure by a shorter route, and `Simple CEA!B10` is the cost per death averted in dollars. Use `--watch 'CEA!B57' --watch 'Simple CEA!B17' --watch 'Simple CEA!B10'` with `recalc.py`.

## Things to know

- The population of one million is arbitrary. It is typed twice, in `CEA!B3` and `Simple CEA!B3`.
- `CEA` rows 10 and 25 are typed totals over 20 years from one modelling study (Shrestha et al. 2021). Rows 15 and 28 spread them evenly over the 20 years and discount them with `PV`.
- The cost in `CEA!B6` is per person living in the area, not per person screened. The note on `A6` says so.
- The benchmark is the value of a dollar given to GiveDirectly, typed inside the formulas as 335/100000 (`CEA!B57`) and 0.00335 (`Simple CEA!B12`).
- The model has no section for leverage and funging.
- In `Moral weights`, the pasted deaths (rows 16 to 69) include overlapping age groups. Row 5 picks out only the groups named in row 1.
- `recalc.py` reproduces all 109 formulas exactly.
- `sources/` holds snapshots of the three public spreadsheets this workbook cites. Two more are not public (listed at the end of `sources/README.md`), but only notes on the tabs that were left out cite them.
