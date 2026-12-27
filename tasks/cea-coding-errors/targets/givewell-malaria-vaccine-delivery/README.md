# Target: GiveWell's CEA of direct delivery for malaria vaccines (RTS,S and R21), November 2026 [public]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1gO12cXIluPFviG0QbQlfzcMFrWQCFRzK89cgXmF2eCg
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a hypothetical grant that pays for malaria vaccines and their delivery in five countries: Burkina Faso, DRC, Mozambique, Nigeria and Uganda. The countries are illustrative.
- It is linked from GiveWell's report on malaria vaccines: https://www.givewell.org/international/technical/programs/malaria-vaccines

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms, units and type tags. No calculations. Read it first. |
| CEA | The model. One column per country (I to M), column H for values shared by all countries. |
| LeverageFunging | How other funders respond to the grant. Feeds CEA. |
| Costs to all actors | Cost per vaccinated child, split between domestic governments and Gavi. Only LeverageFunging reads it, for row labels; the cost per child in CEA comes from Children vaccinated. |
| Income increases | Long-term income gains from fewer malaria cases in childhood. Feeds CEA. |
| Malaria mortality | Probability of dying from malaria before age 5, adjusted for other sources, indirect deaths and seasonal malaria chemoprevention (SMC), and the split of deaths by age. Feeds CEA and Vaccine efficacy. |
| Vaccine efficacy | Effect of 1 to 4 doses on malaria deaths and cases over five years. Feeds CEA and Income increases. |
| Children vaccinated | Doses received per child, cost per child and number of children the grant reaches. Feeds CEA, Vaccine efficacy, Income increases, LeverageFunging and Costs to all actors. |
| Inputs | Entered values, with the source in column O and links to analyses in column P and in cell notes; coverage and burden figures looked up from the data tabs. |
| Confidence intervals | 25th and 75th percentile guesses for five parameters of CEA, and the cost-effectiveness each implies. All formulas apart from the guesses. |
| DHS Vaccination coverage | Pasted survey data. No formulas. Feeds Inputs. |
| WHO Malaria vaccination coverag | Pasted malaria vaccine coverage reported by countries. Columns M and N compare it with the model's own dose rates from Children vaccinated. No formula elsewhere reads it. |
| GBD estimates | Pasted disease-burden and population data, many tables side by side. No formulas. Feeds Inputs. |
| IGME Estimates | Pasted UN child mortality estimates, two tables side by side. No formulas. Feeds Inputs. |
| ACM Triangulation | A separate check of the vaccine's effect on all-cause mortality against trial results in Ghana, Kenya and Malawi. No formula elsewhere reads it. |

**Output cells:** `CEA!I39:M39`, cost-effectiveness in multiples of GiveWell's benchmark, one per country (row 4 repeats it). `CEA!I41:M41` (cost per life-saved equivalent, in dollars) is a second headline figure. Use `--watch 'CEA!I39:M39'` with `recalc.py`.

## Things to know

- Grant size is entered once in `Inputs!H20`, as 1,000,000; the country columns hold a dash. The supplemental grantee-level adjustments are 0 because the programme is hypothetical (note on `Inputs!C149`).
- Results are in multiples of the value per dollar in `Inputs!H145` (`xbenchmark`).
- `Inputs` row 23 chooses the vaccine per country, and R21 is chosen in all five. The choice changes the price per dose and the cost of injection supplies. Efficacy does not depend on it: `Vaccine efficacy` row 57 averages the trial results of RTS,S and R21.
- `Inputs` row 86 sets malaria transmission intensity (`High`, `Medium` or `Low`), and is `Medium` in every column. Formulas in Malaria mortality and Vaccine efficacy branch on it.
- The leverage and funging adjustment is 0 in every column. The three scenario probabilities in `Inputs` rows 177 to 179 are 0, and `LeverageFunging` rows 13 to 15 (costs not covered by the grant) are blank. To see the effect of a change in that tab, also set `Inputs!H178` above 0 (setting `H177` alone moves nothing).
- In `Confidence intervals` each country takes three columns (25th percentile, best guess, 75th percentile), from F to T. The guesses in rows 11 to 19 are relative changes: -20% means a fifth below the best guess.
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); the Key tab defines them.
- `recalc.py` reproduces all 1,983 formulas exactly.
- `sources/` holds snapshots of 10 public spreadsheets this workbook cites. The SMC figures in `Inputs` row 78 cite an unpublished internal analysis instead, so they cannot be checked against their source: do not call them stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
- `targets/givewell-gavi-malaria-vaccines` (GiveWell's model of a grant to Gavi) and `targets/givewell-path-vaccine-threshold` cover the same vaccines with many of the same rows, and are useful for comparison.
