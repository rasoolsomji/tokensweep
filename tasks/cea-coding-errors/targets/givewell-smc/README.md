# Target: GiveWell, seasonal malaria chemoprevention (SMC) CEA

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1-wRh8CVwcCXWfvn4-n-A5owWG2LsbNuo0pGWLoqGd54
- **Snapshot:** exported as .xlsx on 2026-12-06; hash in `snapshot/meta.json`

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs and defines terms. No calculations. Read it first. |
| Main CEA | The model. One column per location (I to AB), column H for values shared by all locations. |
| Counterfactual malaria | Malaria mortality and prevalence without SMC. Feeds Main CEA. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA. |
| Inputs | Entered values with sources and reasoning in notes. |
| GBD estimates | Pasted disease-burden and population data. No formulas. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it. |
| Confidence intervals | 25th and 75th percentile guesses for Simple CEA parameters. |
| Sensitivity analysis | Results of varying those parameters. |

**Output cells:** `Main CEA!I193:AB193`, cost-effectiveness in multiples of cash transfers, one per location. Row 4 of several tabs repeats it. Use `--watch 'Main CEA!I193:AB193'` with `recalc.py`. `Main CEA!I214:AB214` (cost per life saved) is a second headline figure.

## Things to know

- In `Main CEA` row 8, grant size is 0.01 in every location column except one. This looks like a placeholder in the public copy. Dollar totals derived from it are therefore tiny in most columns; ratios are unaffected.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `feed`, `supp` and so on); the Key tab defines them.
- About half of `Sensitivity analysis` (rows 9 to 25) imports results from a separate workbook that is not public, using Google-only functions (`IMPORTRANGE`). The export keeps only the stored results. The view shows the original formulas, recovered from the export's wrapper, so you can check what they ask for; you cannot check what the other workbook returned beyond internal consistency.
- `Inputs` pulls many burden figures from the `GBD estimates` tab with Google's `FILTER`. These are recovered and recomputed like any other formula.
- `recalc.py` reproduces 6,258 of the 6,858 formulas exactly. The other 600 are the imports above and keep their stored values.
- `sources/` holds snapshots of the 27 public spreadsheets this workbook cites, including GiveWell's malaria-burden analysis, from which many typed values in `Inputs` are taken. Most of them are now targets of their own (`targets/givewell-support-*`): an error inside one of those belongs there.
