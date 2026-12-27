# Target: GiveWell's CEA of insecticide-treated net (ITN) distributions [DRC 2027-29], 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ud2BUyRTxOMK2DgI8XM0SeDQLjv7snCacluPpkoaB-0
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of mass campaigns that give out insecticide-treated nets. This copy was made for a grant to the Against Malaria Foundation (AMF) for campaigns in DRC in 2027 to 2029, and also holds columns for other places.
- It is linked from GiveWell's page on the grant: https://www.givewell.org/research/grants/Against-Malaria-Foundation-ITN-Campaigns-in-DRC-in-2027-2029-May-2026
- It has the same layout as GiveWell's general nets model, `targets/givewell-itn-2026`, with the same row numbers in the model tabs, but more locations and some different inputs. The two are useful for comparison.

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms and lists the GiveWell analyses behind the model. No calculations. Read it first. |
| Simple CEA | A shortened restatement of Main CEA, pulling from it and from Coverage, LeverageFunging and Inputs. Feeds Confidence intervals. |
| Main CEA | The model. One column per location (I to AH), column H for values shared by all locations. |
| Malaria mortality | Malaria deaths without net distributions. Feeds Main CEA. |
| Coverage | Years of effective protection per net, for nets given out in mass campaigns and through routine channels. Feeds Main CEA and Simple CEA. |
| Insecticide resistance | Reduction in net effectiveness from resistance, by net type. Feeds Main CEA. |
| Durability | How long nets last and keep their insecticide. Feeds Coverage and Insecticide resistance. |
| LeverageFunging | How other funders respond to the grant. Feeds Main CEA and Simple CEA. |
| Inputs | Entered values, with the source in columns AJ and AK and reasoning in cell notes; burden and population figures looked up from GBD estimates. |
| GBD estimates | Pasted disease-burden and population data, three tables side by side. No formulas. Feeds Inputs. |
| Confidence intervals | 25th and 75th percentile guesses for the Simple CEA parameters, three columns per location. Feeds Sensitivity analysis. |
| Sensitivity analysis | Results of varying those parameters, for 10 of the locations. Only the DRC columns (L to N) hold results. |

**Output cells:** `Main CEA!I239:AH239`, cost-effectiveness in multiples of the benchmark, one per location (row 4 repeats it). `Main CEA!I260:AH260` (cost per life saved, in dollars) is a second headline figure. Use `--watch 'Main CEA!I239:AH239'` with `recalc.py`.

## Things to know

- **DRC has three columns:** K (DRC, no province named), L (Ituri) and M (Kasai Oriental). A note on `Inputs!K135` ties column K to this grant.
- Nigeria appears many times: columns P and Q are groups of states, and V onwards are single states. Column headings are in rows 1 to 3.
- Grant size (`Inputs!H8`) is entered once, in column H, as 276,000,000 with the source "AMF Budget"; the location columns hold a dash. Each location column spends the whole amount. Changing it does not move the outputs.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row; the Key tab defines them.
- In GBD estimates the DRC rows are for 2023 and all other countries are for 2021.
- The Ghana columns of `Confidence intervals` (U to W, between rows 27 and 40) show `#N/A`. Only the Ghana columns of `Sensitivity analysis` (O to Q) read them, and show `#N/A` too. No output depends on them.
- `recalc.py` reproduces 12,286 of the 12,542 formulas exactly. The other 256, in `Sensitivity analysis`, import results from a separate workbook (`IMPORTRANGE`) and keep their stored values. The cells that should hold that workbook's address (row 8) are empty, and the stored values are all dashes.
- The DRC results in `Sensitivity analysis` (columns L and N, rows 10 to 19 and 24) are typed. The note on `A6` says they come from a Monte Carlo simulation, which is not in this workbook, and that GiveWell adjusts some final results by hand, so they cannot be recalculated.
- `sources/` holds snapshots of 29 public spreadsheets this workbook cites. **Another 5 that it links are not public**, listed at the end of `sources/README.md`: those behind the cost shares and cost per net (`Inputs` rows 11 to 13 and 16) and survey data on net use (row 111). Other rows of `Inputs` name an analysis marked "(unpublished)" in column AK without a link, including most net-durability inputs (rows 40 to 69 and 102 to 104), the projected mosquito mortality rates (rows 74 and 78) and several mortality adjustments (rows 132, 133, 150 and 162). A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
