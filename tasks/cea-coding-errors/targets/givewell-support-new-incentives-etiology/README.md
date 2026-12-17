# Target: GW's analysis of disease etiology for lower respiratory infections and meningitis [October 2024]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1bHCRvkrJ3JlPJ3ap0ZlWhA7JesQrA34VsuM1sVjGLw8
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

The share of deaths from lower respiratory infections and meningitis among children under five that are caused by the bacteria the Penta (Hib) and PCV (pneumococcus) vaccines prevent.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!H156` | 0.395126 | `Main!F38` |
| New Incentives | `Inputs!H168` | 0.11261 | `Main!B63` |
| New Incentives | `Inputs!H170` | 1.00085 | `Main!B22` |

**Output cells** (pass to `recalc.py --watch`): `Main!F38`, `Main!B63`, `Main!B22`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Main | 29 formulas, 116 cells | WUENIC PCV3 coverage (2010-2022 |
| WUENIC PCV3 coverage (2010-2022 | 7 formulas, 117 cells | - |

## Things to know

- `Main!F38` is the New Incentives model's `Inputs!H156`; `Main!B63` and `Main!B22` are `Inputs!H168` and `Inputs!H170`.
- `recalc.py` reproduces all 36 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
