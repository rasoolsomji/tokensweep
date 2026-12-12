# Target: GiveWell, insecticide-treated nets (ITN) CEA, 2026 version 1

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1v3WuUPQEY9WULeL-CZVqylCv80GZ6TyDtIGpVB4Hofg
- **Snapshot:** exported as .xlsx on 2026-12-12; hash in `snapshot/meta.json`
- This is the current nets model. It replaces the 2024 version in `targets/givewell-itn`, which is retired.

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms and lists the GiveWell analyses behind the model. No calculations. Read it first. Some tab names in it are the 2024 ones: "Effective coverage" is now Coverage and Durability, "Counterfactual malaria" is now Malaria mortality. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it. |
| Main CEA | The model. One column per location (I to AC), column H for values shared by all locations. |
| Malaria mortality | Malaria deaths without net distributions. Feeds Main CEA. |
| Coverage | Years of effective protection per net, for nets given out in mass campaigns and through routine channels. Feeds Main CEA. |
| Insecticide resistance | Reduction in net effectiveness from resistance, by net type. Feeds Main CEA. |
| Durability | How long nets last and keep their insecticide. Feeds Coverage and Insecticide resistance. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA. |
| Inputs | Entered values with sources and reasoning in notes (column AF and cell notes); some values looked up from GBD estimates. |
| GBD estimates | Pasted disease-burden and population data. No formulas. |
| Confidence intervals | 25th and 75th percentile guesses for Simple CEA parameters. |
| Sensitivity analysis | Results of varying those parameters. |

**Output cells:** `Main CEA!I239:AC239`, cost-effectiveness in multiples of the benchmark, one per location (row 4 repeats it). `Main CEA!I260:AC260` (cost per life saved) is a second headline figure. Use `--watch 'Main CEA!I239:AC239'` with `recalc.py`.

## Things to know

- Grant size (`Main CEA` row 8) is entered once, in column H, as 1,000,000; the location columns hold a dash.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row; the Key tab defines them.
- Nigeria appears many times: columns N and O are groups of states, and Q onwards are single states.
- `recalc.py` reproduces 9,940 of the 10,108 formulas exactly. The other 168, in `Sensitivity analysis`, import results from a separate workbook that is not public (`IMPORTRANGE`) and keep their stored values.
- `sources/` holds snapshots of 31 public spreadsheets this workbook cites. **Another 15 that it cites are not public**, listed at the end of `sources/README.md`, including those behind the cost per net and cost shares (`Inputs` rows 11 to 16), most net-durability inputs (rows 40 to 69 and 102 to 104) and the projected mosquito mortality rates (rows 74 and 78). A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
