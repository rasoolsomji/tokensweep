# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in Côte d'Ivoire in 2025-2027, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1c-ouQp1N9LpcsJGOLLCaNbid0W7dVtKy6ELBrxTDiHE
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers Côte d'Ivoire, 2025 to 2027.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!K11` | 0.906659 | `Cote DIvoire analysis!H25` |
| chemoprevention | `Inputs!K13` | 0.093341 | `Cote DIvoire analysis!H27` |
| chemoprevention | `Inputs!K16` | 2.80633 | `Cote DIvoire analysis!H24` |
| chemoprevention | `Inputs!K17` | 5 | `Cote DIvoire analysis!G28`, `Cote DIvoire analysis!H28` and 1 more |

**Output cells** (pass to `recalc.py --watch`): `Cote DIvoire analysis!H25`, `Cote DIvoire analysis!H27`, `Cote DIvoire analysis!H24`, `Cote DIvoire analysis!G28`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Cote DIvoire analysis | 64 formulas, 112 cells | Coverage projection, Source Summary 2025-27 |
| Coverage projection | 5 formulas, 23 cells | - |
| Source Summary 2025-27 | 110 formulas, 179 cells | Source 2025 budget, Source 2026 budget, Source 2027 budget |
| Source 2025 budget | 7 formulas, 62 cells | - |
| Source 2026 budget | 6 formulas, 63 cells | - |
| Source 2027 budget | 6 formulas, 63 cells | - |

## Things to know

- `recalc.py` reproduces all 198 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
