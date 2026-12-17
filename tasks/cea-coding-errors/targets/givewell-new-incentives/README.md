# Target: GiveWell's CEA of New Incentives' conditional cash transfers to increase infant vaccination [December 2024] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1mTKQuZRyVMie-K_KUppeCq7eBbXX15Of3jV7uo3z-PM
- **Snapshot:** exported as .xlsx on 2026-12-17; hash in `snapshot/meta.json`
- This is the New Incentives model that GiveWell's page of cost-effectiveness models links. It replaces the September 2024 version, whose Key tab points here.

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms and units, and lists the GiveWell analyses behind the model. No calculations. Read it first. |
| Main CEA | The model. One column per location (I to AV), column H for values shared by all locations. |
| Aggregation across vaccines | Combines per-vaccine figures from Disease burden, Vaccine coverage and Vaccine efficacy into the figures Main CEA uses. |
| Treatment effect | The programme's effect on vaccination rates. Feeds Main CEA. |
| Disease burden | Deaths from vaccine-preventable causes in the target population. Feeds Main CEA, Aggregation across vaccines and Treatment effect. |
| Vaccine coverage | Vaccination rates without the programme, in the target population and in the populations behind the GBD estimates. Feeds Disease burden and Aggregation across vaccines. |
| Vaccine efficacy | How much each incentivised vaccine reduces disease. Feeds Disease burden and Aggregation across vaccines. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA. |
| Inputs | Entered values, with the source in column AX and reasoning in column AY and in cell notes; some values looked up from GBD estimates. |
| GBD estimates | Pasted disease-burden and population data. No formulas. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it, followed by copies of itself run on 25th and 75th percentile values. |
| Confidence intervals | 25th and 75th percentile guesses for Simple CEA parameters. |
| Sensitivity analysis | Results of varying those parameters. |

**Output cells:** `Main CEA!I242:AV242`, cost-effectiveness in multiples of GiveWell's benchmark, one per location (row 4 repeats it). `Main CEA!I264:AV264` (cost per death counterfactually averted) is a second headline figure. Use `--watch 'Main CEA!I242:AV242'` with `recalc.py`.

## Things to know

- Every location is a Nigerian state. Columns I to Q are states where New Incentives worked when the model was made; R to AV are prospective states. Kaduna and Niger appear more than once: `L` is one Kaduna cohort and `AG` the whole state; `AL` is Niger state, `AM` and `AN` are groups of cohorts within it.
- Grant size (`Main CEA` row 8) is entered once, in column H, as 1,000,000; the location columns hold a dash.
- Results are in multiples of the value per dollar in `Main CEA!H177` (`xbenchmark`), not of GiveDirectly's cash transfers as in the vitamin A model.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `supp`, `feed` and so on); the Key tab defines them.
- In `Simple CEA`, the rows from 80 on (a copy of the simple CEA, and its results on 25th and 75th percentile values) are mostly typed values written by GiveWell's sensitivity-analysis script, not formulas. In rows 122 to 152 the columns of the 24 prospective states that have no ranges in `Confidence intervals` hold `#VALUE!`.
- In `Disease burden` rows 375 to 385, the unit and type cells (F and G) hold range formulas such as `=Inputs!D96:F96`. A spreadsheet shows the cell of the range that lies in the formula's own column, and `recalc.py` does the same.
- `Sensitivity analysis` imports its results from a separate workbook that is not public, using Google-only functions (`IMPORTRANGE`). The export keeps only the stored results. The view shows the original formulas, recovered from the export's wrapper; you cannot check what the other workbook returned beyond internal consistency.
- `recalc.py` reproduces 35,853 of the 36,333 formulas exactly. The other 480 are the imports above and keep their stored values.
- `sources/` holds snapshots of 20 public spreadsheets this workbook cites. **One more is not public**: the workbook behind the measles vaccine efficacy in `Inputs!E105:E106`, listed at the end of `sources/README.md`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
