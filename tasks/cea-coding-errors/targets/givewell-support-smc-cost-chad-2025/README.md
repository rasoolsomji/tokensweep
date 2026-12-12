# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in Chad in 2025-2026, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1sUiGiVWhOHeEOVsJBx9NGe3QXSHLbue6jExX9vIc2fA
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers Chad, 2025 and 2026.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!J11` | 0.90224903 | `Chad analysis!G25` |
| chemoprevention | `Inputs!J13` | 0.09775097 | `Chad analysis!G27` |

**Output cells** (pass to `recalc.py --watch`): `Chad analysis!G25`, `Chad analysis!G27`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad analysis | 48 formulas, 95 cells | Coverage projection, Source Summary 2025-26 |
| Coverage projection | 4 formulas, 18 cells | Sheet33, Source Chad SMC target populati |
| Source Summary 2025-26 | 117 formulas, 187 cells | Source 2025 Budget, Source 2026 Budget |
| Source 2025 Budget | 13 formulas, 84 cells | - |
| Source 2026 Budget | 13 formulas, 84 cells | Source 2025 Budget |
| Source Chad SMC target populati | 24 formulas, 75 cells | - |
| Sheet33 | 44 formulas, 75 cells | Source Chad SMC target populati |

## Things to know

- `recalc.py` reproduces all 263 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
