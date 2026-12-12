# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in South Sudan in 2023-2025 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1VCF62k4_1B3-pVOs8UfitMBSb7833gmerSd84TQ8MGc
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers South Sudan, 2023 to 2025.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!Z11` | 0.91399685 | `South Sudan analysis!H25` |
| chemoprevention | `Inputs!Z13` | 0.08600315 | `South Sudan analysis!H27` |
| chemoprevention | `Inputs!Z16` | 5.155467 | `South Sudan analysis!H24` |
| chemoprevention | `Inputs!Z17` | 5 | `South Sudan analysis!G28`, `South Sudan analysis!H28` and 2 more |

**Output cells** (pass to `recalc.py --watch`): `South Sudan analysis!H25`, `South Sudan analysis!H27`, `South Sudan analysis!H24`, `South Sudan analysis!G28`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| South Sudan analysis | 63 formulas, 112 cells | Coverage projection, Source South Sudan Summary 2023 |
| Coverage projection | 6 formulas, 23 cells | - |
| Source South Sudan Summary 2023 | 70 formulas, 165 cells | Source 2023 Malaria Consortium , Source 2025 South Sudan Budget |
| Source 2023 Malaria Consortium  | 134 formulas, 738 cells | - |

Pasted data or text, no calculations: Source 2025 South Sudan Budget (82 cells).

## Things to know

- The pasted 2023 country costs tab is a near copy of the one in `givewell-support-smc-cost-2023` (a few cells differ). `compare.py` works within one target only, so read the two side by side with `rows.py` if a line looks odd.
- `recalc.py` reproduces all 273 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
