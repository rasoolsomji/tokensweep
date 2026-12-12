# Target: Malaria income effect size, April 2023 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1zeVV1nDmM6CnvPK36fRGpujYxIMvPJUHruHwNA_KnXQ
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Effect of averting childhood malaria on adult income, from a study of historical eradication campaigns (Bleakley 2010). Feeds the income benefits of both models.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H65` | 0.0064543 | `Main calcs!D43` |
| nets | `Inputs!H175` | 0.0058088 | `Main calcs!D40` |

**Output cells** (pass to `recalc.py --watch`): `Main calcs!D43`, `Main calcs!D40`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Main calcs | 32 formulas, 115 cells | - |
| Age profile summary | 38 formulas, 75 cells | IHME malaria age profile data |
| IHME malaria age profile data | 20 formulas, 805 cells | - |
| Historical population | 3 formulas, 18 cells | - |
| Bleakley OLS vs. IV results com | 7 formulas, 38 cells | - |

## Things to know

- `recalc.py` reproduces all 100 formulas exactly.
