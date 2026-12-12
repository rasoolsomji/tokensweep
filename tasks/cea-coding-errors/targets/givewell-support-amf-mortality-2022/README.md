# Target: Copy of AMF mortality calculations supplemental spreadsheet [April 2022]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1EPmGcfoi3IRzp6poF5soJwn4ZNyoa23fVCQCfDPHo18
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria and all-cause child mortality in net trials and in today's settings, from GBD 2019.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H52` | 0.75 | `Child mortality meta-analysis!I10` |
| nets | `Inputs!O162` | 0.63857 | `Mortality rate calculations!G12` |
| nets | `Inputs!R162` | 0.53133 | `Nigeria state-level mortality r!G33` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!I162, `givewell-itn-2026` Inputs!J162, `givewell-itn-2026` Inputs!K162, `givewell-itn-2026` Inputs!L162, `givewell-itn-2026` Inputs!M162, `givewell-itn-2026` Inputs!N162 and 13 more. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Mortality rate calculations!G12`, `Nigeria state-level mortality r!G33`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Child mortality meta-analysis | 24 formulas, 71 cells | GBD data for child mortality me |
| Mortality rate calculations | 86 formulas, 121 cells | Child mortality meta-analysis, GBD 2019 mortality, GBD 2019 population |
| Nigeria state-level mortality r | 660 formulas, 718 cells | GBD 2019 Nigeria state-level da |
| Declines in malaria mortality a | 4 formulas, 23 cells | - |

Pasted data or text, no calculations: GBD data for child mortality me (1,453 cells), GBD 2019 mortality (970 cells), GBD 2019 Nigeria state-level da (34,111 cells), GBD 2019 population (325 cells).

## Things to know

- An older workbook. The models take one typed figure from it.
- `recalc.py` reproduces all 774 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
