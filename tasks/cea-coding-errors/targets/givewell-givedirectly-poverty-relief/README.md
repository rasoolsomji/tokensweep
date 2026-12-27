# Target: GiveWell, CEA of GiveDirectly's Cash for Poverty Relief program, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1LqkkwWCud9qGjSJmw9re6DIm5ocpPOaqOJ-KIEVLppk
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of GiveDirectly's Cash for Poverty Relief programme (large one-off cash transfers to households) in Kenya, Malawi, Mozambique, Rwanda and Uganda. It counts consumption gains to recipients, spillovers to non-recipients, and deaths averted.
- GiveWell's page on the programme links it: https://www.givewell.org/international/technical/programs/givedirectly-cash-for-poverty-relief-program (November 2024). Many cell notes point to sections of that page for their reasoning.

## Orientation

| Tab | Role |
|---|---|
| Start here (hidden) | Colour code (blue: typed input, green: pulled from another tab, black: calculation) and an index of GiveWell's 2023 workbook, whose tabs are not in this one. Its five formulas are web links. No units. |
| Index | One line on each tab. No formulas, no units. Read it first. |
| New CEA | The model. One column per country (B to F). |
| Analysis, Uncertainty, Raw, GD data | Divider tabs: each only lists the tabs that follow it. No formulas, no units. |
| Baseline | Recipients' consumption without the programme, from government surveys and trials, and the PPP conversion. Feeds New CEA, Consumption, RFMF, Equivalence and Mortality. |
| Consumption | Consumption gains over ten years, one block of rows per country, followed by sense checks. Feeds New CEA row 23 and GE. |
| GE | The adjustment that takes recipients' own gains out of the Egger et al. multiplier (`B7`, read by New CEA row 32), followed by sense checks. |
| Spillover | Rebuilds the Egger et al. multiplier from the trial's own figures. A check: nothing reads it. |
| Mortality | Compares the trial's child mortality result with mortality and consumption in other countries. A check: nothing reads it. |
| Development | What effects on children's later earnings might add. A check: nothing reads it. |
| RFMF | Households in extreme poverty and the share GiveDirectly has already reached. Nothing reads it. |
| Inputs | The model for one country (named in `E2`), with 25th and 75th percentile values for the uncertain parameters, and percentiles of the simulated results. Feeds Sims and reads results back from it. |
| Sims | 500 simulated runs of the model, one per column (G to SL). Column B is the run without randomness; C to E check each draw's average and quartiles. |
| WB | Pasted World Bank and other country data in several blocks. Feeds Baseline, Mortality and RFMF. Rows 116 to 271 (GDP and agriculture) are read by nothing. |
| IHME | Pasted deaths by cause and country. No formulas, and nothing reads it. |
| UNICEF | Pasted under-five mortality rates by country and year. Feeds New CEA and Mortality. |
| Equivalence | Population by age, and the factor that turns consumption per adult equivalent into consumption per person. Feeds New CEA, Baseline, Development and RFMF. |
| Papers, u5m papers | Published estimates of economic multipliers, and cash programmes from a study of mortality, with summary statistics. Nothing reads them. |
| Summ | Totals GiveDirectly's budgets by programme, year and country from Historic. Nothing reads it. |
| Historic | Pasted GiveDirectly budget lines by year. No formulas. Feeds Summ. |
| Flex | GiveDirectly's planned use of flexible funds (October 2024). Feeds the country weights in New CEA row 67, and Summ. |
| Country | Country figures supplied by GiveDirectly: household size, consumption, income, transfer size and recipients so far. RFMF reads row 28; nothing else is read by another tab. |

**Output cells:** `New CEA!B66:F66`, cost-effectiveness per country in multiples of cash, and `New CEA!B68`, their average weighted by where a marginal dollar goes (row 67). `New CEA!B69:F69` (cost per life saved, US dollars) is a second headline figure. Use `--watch 'New CEA!B66:F68'` with `recalc.py`. The simulated range around the Kenya result is `Inputs!C66:G66`.

## Things to know

- Columns B to F of `New CEA` are Kenya, Malawi, Mozambique, Rwanda and Uganda.
- "x cash" and "x previous benchmark" mean multiples of `New CEA` row 28: 0.003355 units of value per dollar, GiveWell's previous estimate for GiveDirectly, typed from its 2023 workbook. It is not this model's own result.
- The donation in `New CEA` row 4 is an arbitrary 1,000,000 dollars.
- **The simulation holds one random draw.** Rows 5, 11, 20, 23, 33, 34, 35 and 49 of `Sims` (columns G to SL, 4,000 cells) use `RANDBETWEEN`, which draws new numbers every time the sheet recalculates. The snapshot has the draw that was stored when it was exported.
  - These results depend on the draw: most of the calculated rows in columns G to SL, the checks in `Sims!C:E`, and the percentiles in `Inputs` (columns D and F of rows 26, 29, 37 and 55, and `C66`, `D66`, `F66` and `G66`). Figures quoted elsewhere from these cells need not match the stored ones.
  - Nothing in `New CEA` reads `Inputs` or `Sims`, so the headline results do not depend on the draw.
  - Each draw is uniform, with the 25th and 75th percentiles given in `Inputs` columns D and F. The check columns in `Sims` come close to those values but not exactly, because 500 draws are a sample. A small gap there is not an error.
  - `recalc.py` cannot redraw. The 4,000 cells keep their stored values even if you change the limits they are drawn from, and it prints a note saying so. A change to a parameter that is drawn, or to its spread, therefore does not reach the simulated percentiles; a change to any other parameter does. Judge a draw formula by reading it.
- `Inputs!E2` chooses the country for `Inputs` and `Sims`. It is a typed name, now Kenya.
- `AVERAGE.WEIGHTED` in `New CEA!B68` is a Google-only function, but `recalc.py` can compute it.
- `Baseline!B83:G83` is a typed copy of row 36 with an older Kenya figure beside it. Mozambique (column D) has no trial data, so several cells in `Baseline` and `Country` are empty there.
- `recalc.py` reproduces 27,894 of the 31,894 formulas exactly. The other 4,000 are the random draws and keep their stored values.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites, GiveWell's 2023 cost-effectiveness analysis (version 4), the source of the values in `New CEA` rows 20, 28 and 52. Several notes cite unpublished data from GiveDirectly and from the Egger et al. authors, which cannot be checked.
