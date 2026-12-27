# Target: GiveWell, CEA of malaria vaccine procurement for 2026 malaria vaccine grant to Gavi, November 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1JHrn7T3cqMdYXHnnvRWv3e_5AVzNUIRM-c0I6J8K1W8
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a grant to Gavi that pays for malaria vaccines (RTS,S and R21) in 28 African countries and a group called "Other eligible countries".
- It is linked from GiveWell's page on the grant: https://www.givewell.org/research/grants/Gavi-Malaria-vaccine-procurement-November-2026
- Two long tabs of pasted coverage data were cut down when this snapshot was made. See "Things to know".

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms, units and type tags, and lists the GiveWell analyses behind the model. No calculations. Read it first. |
| Summary | Splits the grant budget by cost-effectiveness range and gives the overall estimate, both for the full grant and weighted by the likelihood that countries take it up. Reads CEA and Inputs. |
| Simple CEA | A shortened restatement of CEA, pulling from it. Column AL is all countries together; AM and AN split the result between children who get 1 or 2 doses and those who get 3 or 4. Feeds Confidence intervals. |
| CEA | The model. One column per country (I to AK), column H for overall results and values shared by all countries. |
| LeverageFunging | How other funders respond to the grant. Feeds CEA and Simple CEA. |
| Income increases | Long-term income gains from fewer malaria cases in childhood. Feeds CEA. |
| Malaria mortality | Probability of dying from malaria before age 5, with adjustments, and the split of those deaths by age. Feeds CEA and Vaccine efficacy. |
| Vaccine efficacy | Effect of 1 to 4 doses on malaria deaths and cases over five years. Feeds CEA and Income increases. |
| Children vaccinated | Doses received per child, children reached by the grant and cost per child. Feeds CEA, Vaccine efficacy, Income increases, LeverageFunging and Simple CEA. |
| Inputs | Entered values, with the source in column AM and comments in column AN and in cell notes; coverage and burden figures looked up from the data tabs. |
| Confidence intervals | 25th and 75th percentile guesses for the Simple CEA parameters. Feeds Sensitivity analysis. |
| Sensitivity analysis | Results of varying those parameters (typed), above a copy of the ranges from Confidence intervals. |
| Vaccination coverage ---> | Divider that describes the coverage tabs after it. No formulas, no unit. |
| GW Estimates | GiveWell's estimates of baseline coverage by country and vaccine, pasted as values. Feeds Inputs. |
| IHME Coverage Data 2026 release | Pasted coverage estimates by country, region, year and vaccine, with one added formula column (L, population under 1). Cut down. Feeds Inputs. |
| WHO Routine vaccination coverag | Pasted WHO/UNICEF coverage estimates by country, vaccine and year, with two added formula columns (Q and R, yearly change in the unvaccinated). Cut down. Feeds Inputs. |
| DHS Vaccination coverage | Pasted survey data. No formulas, and no formula reads it. |
| WHO Malaria vaccination coverag | Pasted malaria vaccine coverage reported by countries. No formulas, and no formula reads it. |
| Surveys with malaria vaccine co | Pasted survey results on malaria vaccine coverage, with some dropout calculations beside them. No formula elsewhere reads it; `Inputs` rows 33 to 38 name it as background to typed guesses. |
| Burden data ---> | Divider that describes the burden tabs after it. No formulas, no unit. |
| GiveWell estimates of malaria b | Births, deaths and malaria mortality risk by country and age group, pasted as values. Feeds Inputs. |
| Subnational burden adjustment | Share of each country's population in high- and moderate-burden areas (HMBAs), and the adjustments for where vaccines have already gone. Reads `Inputs` row 46 and feeds Inputs. |
| GBD estimates | Pasted disease-burden and population data, several tables side by side. No formulas. Feeds Inputs. |
| Gavi status | Pasted list of each country's Gavi co-financing phase. No formulas, no unit, and no formula reads it. |

**Output cells:** `CEA!H5:AK5`, cost-effectiveness in multiples of GiveWell's benchmark: H overall, I to AK one per country. `CEA!H61:AK61` (cost per life-saved equivalent, in dollars) is a second headline figure. Use `--watch 'CEA!H5:AK5'` with `recalc.py`.

## Things to know

- **`IHME Coverage Data 2026 release` keeps 40,234 of its 647,394 cells**: the first two rows, plus the rows of the model's 28 countries. For those it keeps the national rows, and the subnational rows for BCG only (the tab's own population totals in column L add those up).
- **`WHO Routine vaccination coverag` keeps 54,198 of its 351,664 cells**: the first two rows and every row of the same 28 countries.
- In both tabs the row numbers are unchanged, so a gap in them is where rows were left out. A formula there that points at the row above may point at a row that was left out.
- The formulas of those two tabs run unchanged down thousands of rows, so each tab has one unit, on the first country kept (Angola). Look at the rest with `tools/lookup.py`.
- **Do not run `recalc.py` without arguments on this target**: a full recalculation takes many minutes because of the IHME tab. A normal run with `--set` and `--watch` takes seconds.
- Column AD, "Other eligible countries", is not built like the country columns. Most of its `Inputs` rows are typed where the other columns look up or calculate, and so are `Children vaccinated` row 66, `Malaria mortality` row 17, `Vaccine efficacy` row 100, `Income increases` rows 24 and 41, `LeverageFunging` rows 62, 63 and 65, and `CEA` row 30. A change to one of its inputs may therefore not reach its result.
- Results are in multiples of the value per dollar in `Inputs!H162` (`xbenchmark`).
- `CEA!H8` is a toggle. At 1, the overall result in `CEA!H5` weights countries by the expected grant (the grant times the likelihood that the country takes it up); at 0, by the full grant. `CEA!H59` and `CEA!H58` always show the two versions. Simple CEA uses the first whatever the toggle says.
- Baseline coverage comes from GW Estimates. For a country without an estimate there (Gambia and Guinea-Bissau), the lookup gives a dash and the weights in `Inputs` rows 28 to 30 switch to IHME and WUENIC (the WHO/UNICEF estimates).
- A dash (`-`) is used as text for "not applicable". Several formulas test for it.
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); the Key tab defines them.
- `Sensitivity analysis` rows 9 to 23 are typed results, not formulas, so they do not move with `recalc.py`.
- The view marks some lookups (`FILTER`, `AVERAGE.WEIGHTED`) as Google-only formulas recovered from the export. `recalc.py` does calculate them.
- `recalc.py` reproduces exactly all 9,021 formulas outside the two cut-down tabs, and every one of a sample of those tabs' formulas (619 of 3,285 in the IHME tab, 1,663 of 6,374 in the WHO tab).
- `sources/` holds snapshots of 8 public spreadsheets this workbook cites. Several inputs instead cite unpublished Gavi documents or internal GiveWell analyses, for example `Inputs` rows 44, 52 and 68, `GiveWell estimates of malaria b` and `Subnational burden adjustment`. Those values cannot be checked against their source: do not call one stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
