# Target: GiveWell, Analysis of self-report bias in vaccine coverage sources for New Incentives, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Xy0Zi8Uh7-AnIVLvYDG8u6w7KAyAcQDwRB4CmPaVlLA
- **Snapshot:** exported as .xlsx on 2026-12-18 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How far reported vaccination overstates true vaccination: in the New Incentives RCT, from BCG scars against reported BCG vaccination, and in the 2017 and 2021 MICS surveys of Nigeria, from the share of vaccinations known only from the mother's report.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!H76` | 0.217176 | `MICS!F12` |
| New Incentives | `Inputs!H77` | 0.4415068 | `MICS!F24` |
| New Incentives | `Inputs!H218` | -0.2768959 | `New Incentives RCT!F18` |

**Output cells** (pass to `recalc.py --watch`): `MICS!F12`, `MICS!F24`, `New Incentives RCT!F18`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| New Incentives RCT | 3 formulas, 61 cells | - |
| MICS | 24 formulas, 102 cells | - |

## Things to know

- `New Incentives RCT` rows 8 to 11 are the control group's endline coverage from IDinsight's report, typed in. Rows 14 to 18 work out the adjustment from the BCG figure in row 11 and two typed inputs (rows 15 and 16).
- `MICS` has two tables of the same shape, 2021 (rows 2 to 12) and 2017 (rows 14 to 24). Column F of each `Average` row is what the model uses.
- `recalc.py` reproduces all 27 formulas exactly.
