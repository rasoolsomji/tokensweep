# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in Mozambique in 2025/26-2026/27 (January 2025) (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Nd71VQv6Jkhzdil_1kCUA9Rxc1CV5G0z-geE7eqzDI8
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers Mozambique, 2025/26 and 2026/27, with and without one set of costs.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!P16` | 2.400734 | `Mozambique analysis (including !H24` |

**Output cells** (pass to `recalc.py --watch`): `Mozambique analysis (including !H24`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Mozambique analysis (including  | 48 formulas, 95 cells | Coverage projection, Source Summary 2025-27 |
| Mozambique analysis (without ca | 48 formulas, 95 cells | Coverage projection, Source Summary 2025-27 |
| Coverage projection | 6 formulas, 18 cells | - |
| Source Summary 2025-27 | 144 formulas, 221 cells | Source 2025_26 Budget, Source 2026_27 Budget |
| Source 2025_26 Budget | 33 formulas, 104 cells | - |
| Source 2026_27 Budget | 32 formulas, 105 cells | - |
| Source February 2024 RFMF proje | 126 formulas, 243 cells | - |

## Things to know

- The two analysis tabs are the same calculation on two versions of the budget: compare them row by row.
- `recalc.py` reproduces all 437 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
