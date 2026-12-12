# Target: GiveWell's analysis of the counterfactual value of Global Fund spending, July 2023 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1W-_XtJPo2OYKyCdJ2Iyih_n2nCcQC5WSpEKNzfC2cwo
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

What a dollar of Global Fund money achieves, from short cost-effectiveness sketches of its nets, spraying, chemoprevention, case management, HIV and tuberculosis work. Feeds the funging adjustment of both models.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H125` | 0.015433 | `Overall!C15` |
| nets | `Inputs!H236` | 0.015433 | `Overall!C15` |

**Output cells** (pass to `recalc.py --watch`): `Overall!C15`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Overall | 8 formulas, 35 cells | CM, HIV, NetsIRS, SMC, TB |
| NetsIRS | 16 formulas, 95 cells | Calcs |
| SMC | 10 formulas, 45 cells | Calcs |
| CM | 6 formulas, 50 cells | - |
| HIV | 6 formulas, 38 cells | - |
| TB | 7 formulas, 34 cells | Calcs |
| Calcs | 789 formulas, 943 cells | ByCountry, GBD data |

Pasted data or text, no calculations: ByCountry (2,428 cells), GBD data (6,115 cells).

## Things to know

- Some sketches cite internal GiveWell sheets that are not public.
- `recalc.py` reproduces all 842 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
