# Target: Nutrition International rough cost per supplement estimates [2022] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ikkLTtz6Z4KKuSgTK9_USCL9GU6rCGn5dnLxEOuho1U
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

A rough 2022 estimate of Nutrition International's cost per child per round of vitamin A supplementation, from its budget for a grant in Chad.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!AN18` | 1.0895 | `Calculations!B29` |

**Output cells** (pass to `recalc.py --watch`): `Calculations!B29`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Calculations | 20 formulas, 76 cells | NI budget for Chad grant, Source Updated NI budget, NI target populations |
| NI budget for Chad grant | 30 formulas, 69 cells | - |
| Source Updated NI budget | 32 formulas, 311 cells | - |

Pasted data or text, no calculations: NI target populations (25 cells).

## Things to know

- The note on the vitamin A model's `Inputs!AL18` says the Angola, Togo and Uganda costs were carried over from the previous version of the model, which used this workbook and Helen Keller Intl's costs. Only the Togo figure (`Inputs!AN18`) matches a cell here.
- `recalc.py` reproduces all 82 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
