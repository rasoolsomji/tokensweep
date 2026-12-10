# Target: GiveWell, insecticide-treated nets (ITN) CEA

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1VEtie59TgRvZSEVjfG7qcKBKcQyJn8zO91Lau9YNqXc
- **Snapshot:** exported as .xlsx on 2026-12-10; hash in `snapshot/meta.json`
- **Superseded:** the workbook's own Key tab says GiveWell has published a more recent version of this analysis. A slip found here matters to the extent that it survives in the newer version, which is not in this repository. Say so in the `impact.basis` of anything you file.

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs and defines terms. No calculations. Read it first. |
| Main CEA | The model. One column per location (I to P), column H for values shared by all locations. |
| Effective coverage | How much protection distributed nets give compared with nets in the trials. Feeds Main CEA. |
| Counterfactual malaria | Malaria mortality and prevalence without net distributions. Feeds Main CEA. |
| Insecticide resistance | Reduction in net effectiveness from resistance. Feeds Main CEA. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA. |
| Inputs | Entered values with sources and reasoning in notes; some values looked up from GBD estimates. |
| Net decay model | Physical decay of nets over time. Feeds Effective coverage. |
| GBD estimates | Pasted disease-burden and population data. No formulas. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it. |
| Confidence intervals | 25th and 75th percentile guesses for Simple CEA parameters. |
| Sensitivity analysis | Results of varying those parameters. |

**Output cells:** `Main CEA!I203:P203`, cost-effectiveness in multiples of the benchmark, one per location. `Main CEA!I225:P225` (cost per life saved) is a second headline figure. Use `--watch 'Main CEA!I203:P203'` with `recalc.py`.

## Things to know

- Grant size (`Main CEA` row 8) is entered once, in column H, as 1,000,000; the location columns hold a dash.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row; the Key tab defines them.
- Part of `Sensitivity analysis` imports results from a separate workbook that is not public (`IMPORTRANGE`). The export keeps only the stored results; the view shows the original formulas, recovered from the export's wrapper.
- `recalc.py` reproduces 4,106 of the 4,330 formulas exactly. The other 224 are those imports and keep their stored values.
- `sources/` holds snapshots of 25 public spreadsheets this workbook cites. One cited sheet is not public and is missing.
