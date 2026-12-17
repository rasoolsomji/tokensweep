# Target: GiveWell, Nutrition International cost per supplement estimates for Chad, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Bj_PX-g8idVaGEnBvczw3iBL1ar4qmPQwU4_-iQG-Ek
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Nutrition International's cost per child per round of vitamin A supplementation in Chad, from its spending and the supplements it delivered.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!AM18` | 0.97 | `Calculations!B11` |

**Output cells** (pass to `recalc.py --watch`): `Calculations!B11`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Calculations | 15 formulas, 41 cells | Supplements delivered, NI spending, NI spending vs. budgets |
| Supplements delivered | 9 formulas, 80 cells | - |
| NI spending | 2 formulas, 7 cells | - |
| Comparison of 2022 and 2024 tar | 7 formulas, 22 cells | - |
| NI spending vs. budgets | 43 formulas, 102 cells | NI spending |

## Things to know

- `Calculations!B11` is the cost the vitamin A model uses for Chad (`Inputs!AM18`, whose note cites this cell).
- `recalc.py` reproduces all 76 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
