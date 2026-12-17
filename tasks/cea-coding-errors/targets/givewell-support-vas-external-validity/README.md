# Target: HKI VAS - external validity after 2022 revisions (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Vh1_QS0ZohtPzH7751j_yr4Y2qw4x4BkGTUsuVDgiHo
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

GiveWell's 2022 calculations of mortality and vitamin A deficiency in Helen Keller Intl's locations and in the trial populations. The vitamin A model has its own `External validity` tab and copies one row from this workbook.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!I86` | 0.3068667 | `External validity!C5` |
| vitamin A | `Inputs!J86` | 0.3083889 | `External validity!D5` |
| vitamin A | `Inputs!K86` | 0.3005 | `External validity!E5` |
| vitamin A | `Inputs!L86` | 0.328 | `External validity!F5` |
| vitamin A | `Inputs!M86` | 0.2774778 | `External validity!G5` |
| vitamin A | `Inputs!O86` | 0.3055222 | `External validity!I5` |
| vitamin A | `Inputs!P86` | 0.3227778 | `External validity!J5` |
| vitamin A | `Inputs!AL86` | 0.2644151 | `External validity!AB5` |
| vitamin A | `Inputs!AN86` | 0.2635964 | `External validity!AC5` |
| vitamin A | `Inputs!AO86` | 0.2343924 | `External validity!AD5` |

**Output cells** (pass to `recalc.py --watch`): `External validity!C5`, `External validity!D5`, `External validity!E5`, `External validity!F5`, `External validity!G5`, `External validity!I5`, `External validity!J5`, `External validity!AB5`, `External validity!AC5`, `External validity!AD5`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Child mortality rates | 360 formulas, 468 cells | GBD 2019 state-level Nigeria da, GBD 2019 mortality data—HKI cou |
| External validity | 326 formulas, 497 cells | Child mortality rates, Supplementary calculations for , Sheet17, Supplementary calcs for studies, GBD 2019 state-level Nigeria da |
| Supplementary calculations for  | 426 formulas, 544 cells | GBD 2019 mortality data—HKI cou |
| Sheet17 | 714 formulas, 862 cells | GBD 2019 state-level Nigeria da |
| Supplementary calcs for studies | 984 formulas, 1,222 cells | GBD 2019 mortality data - Imdad |
| GBD 2019 mortality data—HKI cou | 2 formulas, 4,334 cells | - |

Pasted data or text, no calculations: GBD 2019 state-level Nigeria da (25,003 cells), GBD 2019 mortality data - Imdad (15,132 cells).

## Things to know

- `External validity` row 5, vitamin A deficiency among children aged 6 to 59 months, is the model's `Inputs` row 86. Its columns are countries in a different order from the model's.
- The three `GBD 2019` tabs are pasted data. No view is kept for the largest (`GBD 2019 state-level Nigeria da`); use `lookup.py`.
- `recalc.py` reproduces all 2,812 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
