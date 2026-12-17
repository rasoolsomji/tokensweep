# Target: GiveWell, Coverage estimates from RCTs of vitamin A supplementation included in Imdad et al 2017 meta-analysis, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1XGAx7pqmKHaIjV6_KI-iRGlFsWlfOj6MpeUzt5UrBOM
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

The share of the target population that received vitamin A in each trial of Imdad et al. 2017, and the weighted average.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!H167` | 0.88170547 | `Coverage!G17` |

**Output cells** (pass to `recalc.py --watch`): `Coverage!G17`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Coverage | 35 formulas, 98 cells | - |

## Things to know

- `Coverage!G17` is the model's `Inputs!H167`.
- `recalc.py` reproduces all 35 formulas exactly.
