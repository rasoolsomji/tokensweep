# Target: GiveWell, Madagascar subnational mortality rates and counterfactual coverage for VAS CEA, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1O-D-jnNd04xSbGfTidabVKkRqEuIoSlqJbam3vvzgGY
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Mortality in the regions of Madagascar where Helen Keller Intl works, from the 2021 DHS, and vitamin A coverage there without its campaigns.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!N38` | -0.07 | `Subnational mortality rates!D42` |
| vitamin A | `Inputs!N161` | 0.33 | `Counterfactual VAS coverage!B11` |

**Output cells** (pass to `recalc.py --watch`): `Subnational mortality rates!D42`, `Counterfactual VAS coverage!B11`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Subnational mortality rates | 28 formulas, 249 cells | - |
| Counterfactual VAS coverage | 2 formulas, 53 cells | - |

Pasted data or text, no calculations: Source (25 cells).

## Things to know

- `Subnational mortality rates!D42` is the model's `Inputs!N38` and `Counterfactual VAS coverage!B11` its `Inputs!N161`.
- `recalc.py` reproduces all 30 formulas exactly.
