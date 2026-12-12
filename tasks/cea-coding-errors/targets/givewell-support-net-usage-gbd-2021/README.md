# Target: GBD 2021 - Net usage estimates

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Egi812gFKPY0ZUsApC2zh7l9qW9RvBhh5nSiFXMR4AA
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Net-use estimates by country and Nigerian state from GBD 2021, reshaped for the nets model.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!I164` | 0.44971 | `National_level_model!F223` |
| nets | `Inputs!J164` | 0.63505483 | `National_level_model!F170`, `National_level_model!F68` |
| nets | `Inputs!K164` | 0.64759956 | `National_level_model!E453`, `National_level_model!G230` |
| nets | `Inputs!L164`, `Inputs!M164` | 0.67518 | `National_level_model!E16`, `National_level_model!E76` and 2 more |
| nets | `Inputs!N164` | 0.4632 | `Nigeria_A1!M2` |
| nets | `Inputs!O164` | 0.50267 | `National_level_model!E64`, `selected_A0!G6` and 1 more |
| nets | `Inputs!P164` | 0.53928 | `Nigeria_A1!G29`, `National_level_model!G40` and 4 more |
| nets | `Inputs!Q164`, `Inputs!V164` | 0.21 | `National_level_model!F440`, `National_level_model!F300` and 7 more |
| nets | `Inputs!R164`, `Inputs!Y164` | 0.15 | `Nigeria_A1!G123`, `National_level_model!F159` |
| nets | `Inputs!S164`, `Inputs!U164` | 0.28 | `Nigeria_A1!H22` |
| nets | `Inputs!W164` | 0.18 | `Nigeria_A1!H122` |
| nets | `Inputs!X164`, `Inputs!AB164` | 0.32 | `Nigeria_A1!H117` |
| nets | `Inputs!Z164` | 0.33 | `Nigeria_A1!H52`, `Nigeria_A1!H152` and 2 more |
| nets | `Inputs!AA164` | 0.13 | `National_level_model!F136`, `National_level_model!F135` and 1 more |

**Output cells** (pass to `recalc.py --watch`): `Nigeria_A1!M2`, `Nigeria_A1!H22`, `Nigeria_A1!H122`, `Nigeria_A1!H117`, `Nigeria_A1!H52`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| selected_A0 | 7 formulas, 288 cells | - |
| Nigeria_A1 | 40 formulas, 1,495 cells | - |

Pasted data or text, no calculations: National_level_model (3,192 cells).

## Things to know

- Mostly pasted data with a few averages.
- `recalc.py` reproduces all 47 formulas exactly.
