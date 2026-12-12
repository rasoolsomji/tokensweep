# Target: GiveWell, Malaria mortality adjustments due to vaccine rollout (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/13THU_t4rYFwPAFGptR-2SRZQl3-eZSJYCZFtMTFO9K8
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How much the malaria vaccine rollout lowers the malaria deaths left for chemoprevention to avert, by location.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!J51` | -0.06 | `Vaccine adjustment for SMC CEA!J127` |
| chemoprevention | `Inputs!K51` | -0.12 | `Vaccine adjustment for SMC CEA!K127` |
| chemoprevention | `Inputs!P51`, `Inputs!AB51` | -0.17 | `Vaccine adjustment for SMC CEA!P127`, `Vaccine adjustment for SMC CEA!AB127` |
| chemoprevention | `Inputs!AA51` | -0.13 | `Vaccine adjustment for SMC CEA!AA127` |

**Output cells** (pass to `recalc.py --watch`): `Vaccine adjustment for SMC CEA!J127`, `Vaccine adjustment for SMC CEA!K127`, `Vaccine adjustment for SMC CEA!P127`, `Vaccine adjustment for SMC CEA!AA127`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Vaccine adjustment for SMC CEA | 789 formulas, 2,009 cells | - |

## Things to know

- The models also link a version dated November 2024 (`targets/givewell-smc/sources/1dNqYgIXoP`). The two differ only in the Chad column (`J7`, `J94`, `J97`), and the chemoprevention model's Chad input matches this one.
- One column per location, matching the columns of the chemoprevention model.
- `recalc.py` reproduces all 789 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
