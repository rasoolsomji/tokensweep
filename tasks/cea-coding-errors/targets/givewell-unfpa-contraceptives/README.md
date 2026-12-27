# Target: UNFPA Supplies Partnership - CEA - February 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/13zNeNX3hm1ZQDvvg5v_NACifYw7ryPVIOhCPez4XQAs
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This model estimates the cost-effectiveness of a $10 million grant to the UNFPA Supplies Partnership, mainly to buy contraceptives. It gives one result for the whole programme, not one per country.
- GiveWell's page on [the grant](https://www.givewell.org/research/grants/UNFPA-Supplies-Partnership-Reproductive-Health-Commodity-Procurement-February-2026) links it.

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of CEA's best guess (column B), pulling from it. Columns C and D hold typed 25th and 75th percentile ranges. Nothing reads this tab. |
| CEA | The model. Four versions side by side in columns B to E, sources in column F. |
| LeverageFunging | How other funders respond to the grant, for the same four versions (columns H to K). Takes costs and value per dollar from CEA and returns the adjustments in `CEA` rows 30 to 32. |

**Output cells:** `CEA!B33:E33`, cost-effectiveness in multiples of GiveWell's benchmark after leverage and funging, one per version. `Simple CEA!B19` reaches the best guess again in fewer steps. `CEA!B28:E28` is the figure before leverage and funging. Use `--watch 'CEA!B33:E33' 'Simple CEA!B19'` with `recalc.py`.

## Things to know

- The four versions are: best guess (`CEA` column B, `LeverageFunging` column H); a threshold analysis at 8 times the benchmark (C, I); and two sensitivity analyses that change only the value placed on government spending (D and E, J and K). The typed inputs are entered separately in each column, so a change to one column does not reach the others.
- In the threshold column, `CEA!C16:C20` are blank on purpose and `C21` is typed. The note on `C21` says it was solved by hand so that the result comes to about 8.
- `Simple CEA` columns C and D are text, typed by hand after changing one input at a time in CEA. The note on `D2` says they do not update.
- The benchmark, 0.00333 units of value per dollar, is typed inside the formulas (`Simple CEA!B17`, `CEA` row 28, `LeverageFunging!J48`) and has no cell of its own.
- A couple-year of protection (CYP) is valued at 0.7 units of value (`CEA` row 25). The target `givewell-contraception-value` is GiveWell's workbook on the value of a year of modern contraception.
- In `LeverageFunging`, column F gives the unit and column G a "type" tag (`input`, `calc`, `feed`, `main`). Most of its input rows carry their source in a note on column E.
- The budget figures and the cost per CYP come from UNFPA and are marked "unpublished". No source for them is available here.
- `recalc.py` reproduces all 283 formulas exactly.
- `sources/` holds snapshots of the four public spreadsheets this workbook cites. One of them, on the counterfactual value of Global Fund spending, is a target of its own (`givewell-support-global-fund-counterfactual`). An error inside it belongs there.
