# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in Chad in 2026-2027 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1cvydkOgMlXr5kbHx9m4CU_d9r3j8nYUvddRY6DE0FVw
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers the expansion districts in Chad, 2026 and 2027.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!J8` | 10427075 | `Chad analysis!H5`, `Source Summary 2026-27!F46` |
| chemoprevention | `Inputs!J16` | 2.144263 | `Chad analysis!G24` |
| chemoprevention | `Inputs!J17` | 4.666167 | `Chad analysis!G28` |

**Output cells** (pass to `recalc.py --watch`): `Chad analysis!H5`, `Chad analysis!G24`, `Chad analysis!G28`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad analysis | 48 formulas, 95 cells | Coverage projection, Source Summary 2026-27 |
| Coverage projection | 12 formulas, 23 cells | Source Target population 2026_2 |
| Source Summary 2026-27 | 171 formulas, 237 cells | Source 2026 Budget, Source 2027 Budget |
| Source 2026 Budget | 11 formulas, 78 cells | - |
| Source 2027 Budget | 11 formulas, 78 cells | - |
| Source Target population 2026_2 | 65 formulas, 256 cells | - |
| Source SPAQ 2026 | 129 formulas, 236 cells | - |
| Source SPAQ 2027 | 177 formulas, 321 cells | - |

## Things to know

- The heading on `Chad analysis` still says 2025-2026.
- `recalc.py` reproduces all 624 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
