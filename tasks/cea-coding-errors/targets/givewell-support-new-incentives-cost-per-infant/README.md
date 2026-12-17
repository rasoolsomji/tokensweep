# Target: New Incentives cost per infant immunized [May 2024] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1d6r-QJ6m1oBlSKBJBPYxDXlFHRoSeAiniqtmvIWSWfM
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

New Incentives' cost per infant enrolled, year by year from 2020 to 2023 and projected for 2024, and the costs that governments and Gavi bear per child vaccinated.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!H12` | 0.107211 | `Projected 2024 cost per child!C20`, `2020-2023 per-year analysis!E11` |
| New Incentives | `Inputs!H318` | 34.28598 | `Summary!B6`, `2020-2023 per-year analysis!B19` and 5 more |
| New Incentives | `Inputs!H319` | 28.63798 | `Summary!B7`, `2020-2023 per-year analysis!B20` and 5 more |

**Output cells** (pass to `recalc.py --watch`): `Projected 2024 cost per child!C20`, `Summary!B6`, `Summary!B7`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary | 3 formulas, 9 cells | Projected 2024 cost per child, Government and Gavi costs |
| Projected 2024 cost per child | 4 formulas, 37 cells | 2020-2023 per-year analysis |
| 2020-2023 per-year analysis | 43 formulas, 95 cells | Government and Gavi costs, Source NI Nov 2017 - Dec 2023 m |
| Government and Gavi costs | 24 formulas, 82 cells | Baseline vaccine coverage and p, Source WHO total expenditure ro, Source WHO gov expenditure rout |
| Summary (1) | 20 formulas, 30 cells | - |

Pasted data or text, no calculations: Baseline vaccine coverage and p (84 cells), Source NI Nov 2017 - Dec 2023 m (4,814 cells), Source WHO total expenditure ro (2,337 cells), Source WHO gov expenditure rout (2,431 cells), Sources (11 cells).

## Things to know

- `Source` tabs hold New Incentives' monthly reports and WHO expenditure data, pasted.
- `Summary (1)` reads tabs that are not in this workbook. Its stored values are `#N/A`; `recalc.py` gives `#REF!`. Nothing else in the workbook reads it.
- `recalc.py` reproduces 74 of the 94 formulas exactly. The other 20 are the `Summary (1)` cells above.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
