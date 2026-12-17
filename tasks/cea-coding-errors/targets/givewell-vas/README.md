# Target: GiveWell, CEA of vitamin A supplementation, 2024 v2 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1L6D1mf8AMKoUHrN0gBGiJjtstic4RvqLZCxXZ99kdnA
- **Snapshot:** exported as .xlsx on 2026-12-17; hash in `snapshot/meta.json`
- This is the vitamin A model that GiveWell's page of cost-effectiveness models links, for Helen Keller Intl's vitamin A supplementation (VAS) programme.

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms and units, and lists the GiveWell analyses behind the model. No calculations. Read it first. |
| Main CEA | The model. One column per location (I to AO), column H for values shared by all locations. |
| Counterfactual mortality | Mortality among children under five without VAS. Feeds Main CEA. |
| External validity | How far vitamin A deficiency and the causes of death it affects differ between the trial populations and each location. Feeds Main CEA. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA. |
| GBD estimates | Pasted disease-burden data, several tables side by side. No formulas. |
| Inputs | Entered values, with the source in column AQ and reasoning in column AR and in cell notes; some values looked up from GBD estimates. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it, followed by copies of itself run on 25th and 75th percentile values. |
| Sensitivity analysis | 25th and 75th percentile guesses for the Simple CEA parameters, and the cost-effectiveness ranges they imply. |

**Output cells:** `Main CEA!I153:AO153`, cost-effectiveness in multiples of GiveDirectly's cash transfers, one per location (row 4 repeats it). `Main CEA!I174:AO174` (cost per life counterfactually saved) is a second headline figure. Use `--watch 'Main CEA!I153:AO153'` with `recalc.py`.

## Things to know

- Columns I to AK are Helen Keller Intl's locations (Q to AK are Nigerian states); AL to AO are Nutrition International's (Angola, Chad, Togo, Uganda). Row 1 names the grantee, row 2 the country and row 3 the state.
- Grant size (`Main CEA` row 9) is entered once, in column H, as 1,000,000; the location columns hold a dash.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); the Key tab defines them.
- Results are in multiples of GiveDirectly's value per dollar (`Main CEA!H96`). The note on `Main CEA!E96` says why an older estimate of that value is still used.
- In `Simple CEA`, the rows from 72 on (a copy of the simple CEA, and its results on 25th and 75th percentile values) are mostly typed values written by GiveWell's sensitivity-analysis script, not formulas.
- `recalc.py` reproduces all 15,153 formulas exactly.
- `sources/` holds snapshots of 25 public spreadsheets this workbook cites. **Two more are not public**, listed at the end of `sources/README.md`: the 2024 v2 table of DHS surveys and World Bank data behind the deficiency proxies in `Inputs` rows 47 to 52 (the public folder `1e8duDmKRz` is the earlier version), and an unpublished analysis behind the Burkina Faso adjustment in `Inputs!I37`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
