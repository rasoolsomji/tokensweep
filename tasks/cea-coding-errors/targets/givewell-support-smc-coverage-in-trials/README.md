# Target: SMC coverage in RCTs

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ejSZi2yXY180qnKXbslvdSTd_tWtrqB1u-P38Q7sHg8
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Average coverage achieved in the chemoprevention trials.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H46` | 0.8977 | `Coverage!P16` |

**Output cells** (pass to `recalc.py --watch`): `Coverage!P16`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Coverage | 33 formulas, 127 cells | - |

Pasted data or text, no calculations: Sources (6 cells).

## Things to know

- `recalc.py` reproduces all 33 formulas exactly.
