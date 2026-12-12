# Target: GW's Analysis of PBO content declines relative to standard nets, December 2024

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ezR7dKtrI8QIi77FVCPXnCHac63qjfD9qgR2dHOwKDY
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How much faster nets with the synergist PBO lose their extra effect than standard nets lose theirs.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!H80` | -0.2 | `Summary!B36`, `Summary!B8` |
| nets | `Inputs!H81` | -0.4 | `Summary!B37` |

**Output cells** (pass to `recalc.py --watch`): `Summary!B36`, `Summary!B37`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary | 28 formulas, 76 cells | Evidence on chemical content, RCT evidence on net effectivene |
| RCT evidence on net effectivene | 61 formulas, 158 cells | - |
| Evidence on chemical content | 31 formulas, 69 cells | - |

## Things to know

- `recalc.py` reproduces all 120 formulas exactly.
