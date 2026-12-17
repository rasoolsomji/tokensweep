# Target: GW's moral weights and discount rate (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1GAcGQSyBQxcB6oGJFGGWCYqwY-jW7oahJJK-cTZOkMc
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

The value GiveWell puts on a life saved at each age and on a doubling of income, and its discount rate. Every GiveWell model uses these.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H67` | 0.04 | `GiveWells moral weights and dis!H37`, `Comparison to conventional valu!H37` and 1 more |
| chemoprevention | `Inputs!H74` | 116.25262 | `GiveWells moral weights and dis!H11`, `Comparison to conventional valu!H8` and 1 more |
| chemoprevention | `Inputs!H75` | 73.1914 | `Comparison to conventional valu!H9` |
| nets | `Inputs!H177` | 0.04 | `GiveWells moral weights and dis!H37`, `Comparison to conventional valu!H37` and 1 more |
| nets | `Inputs!H184` | 116.25262 | `GiveWells moral weights and dis!H11`, `Comparison to conventional valu!H8` and 1 more |
| nets | `Inputs!H185` | 73.1914 | `Comparison to conventional valu!H9` |
| vitamin A | `Inputs!H178` | 118.73259 | `Comparison to conventional valu!H10` |
| New Incentives | `Inputs!H272` | 116.25262 | `GiveWells moral weights and dis!H11`, `Comparison to conventional valu!H8` and 1 more |
| New Incentives | `Inputs!H273` | 133.7 | `Comparison to conventional valu!H12` |
| New Incentives | `Inputs!H274` | 103.58571 | `Comparison to conventional valu!H13` |
| New Incentives | `Inputs!H275` | 42.44 | `Comparison to conventional valu!H14` |

**Output cells** (pass to `recalc.py --watch`): `GiveWells moral weights and dis!H37`, `GiveWells moral weights and dis!H11`, `Comparison to conventional valu!H9`, `Comparison to conventional valu!H10`, `Comparison to conventional valu!H12`, `Comparison to conventional valu!H13`, `Comparison to conventional valu!H14`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| GiveWells moral weights and dis | 10 formulas, 108 cells | - |
| Comparison to conventional valu | 32 formulas, 134 cells | GiveWells moral weights and dis |

## Things to know

- The weights themselves are judgements and not for you to question; how they are combined and compared is.
- One pair of cells (`H28` on each tab) holds a formula with a broken reference inside `IFERROR`, so it shows a blank.
- `recalc.py` reproduces all 42 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
