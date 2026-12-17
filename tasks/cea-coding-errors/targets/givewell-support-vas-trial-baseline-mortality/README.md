# Target: GiveWell, Analysis of baseline mortality for Imdad et al. 2017 trials for VAS CEA [GBD 2021 update] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1m1BjjmUtOZRd963Yv0S2L9vsclVoC3mIhJum_wpe84I
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Causes of death among children in the populations of the trials in Imdad et al. 2017, from GBD 2021, which the vitamin A model compares with each location to adjust the effect of supplementation.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!H143` | 0.31590438 | `2021 Supplementary calcs for Im!C70` |
| vitamin A | `Inputs!H144` | 0.42897576 | `2021 Supplementary calcs for Im!C71` |

**Output cells** (pass to `recalc.py --watch`): `2021 Supplementary calcs for Im!C70`, `2021 Supplementary calcs for Im!C71`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| 2021 Supplementary calcs for Im | 951 formulas, 1,317 cells | GBD 2021 mortality data - Imdad |

Pasted data or text, no calculations: GBD 2021 mortality data - Imdad (19,669 cells).

## Things to know

- One column per trial, weighted by the trial's weight in the meta-analysis (row 4). `C70` and `C71`, the weighted shares of deaths from measles or diarrhea and from other infectious diseases, are the model's `Inputs!H143` and `Inputs!H144`.
- `GBD 2021 mortality data - Imdad` is pasted data.
- `recalc.py` reproduces all 951 formulas exactly.
