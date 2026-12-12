# Target: GW's analysis of the indirect effects of Malaria Consortium's SMC programs relative to Cisse et al. 2016 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1y0xZlu9CFNOgDSlARiXAByw3lyjl4gexGISLn_Df7eA
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Compares the share of the population treated in Malaria Consortium's programmes with that in the main trial, to scale the effect size.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H58` | -0.6912579 | `Relative effect size!B13` |

**Output cells** (pass to `recalc.py --watch`): `Relative effect size!B13`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Relative effect size | 4 formulas, 18 cells | Population treated |
| Population treated | 28 formulas, 135 cells | - |

## Things to know

- `recalc.py` reproduces all 32 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
