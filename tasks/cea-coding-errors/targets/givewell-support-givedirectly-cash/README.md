# Target: GiveWell's CEA for GiveDirectly's unconditional cash transfers [Dec 2023] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

GiveWell's December 2023 model of GiveDirectly's cash transfers, once the benchmark for its other programmes.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!H82` | 0.0033545 | `Main calcs!H92` |
| vitamin A | `Inputs!H185` | 0.0033545 | `Main calcs!H92` |
| New Incentives | `Inputs!H267` | 285.92 | `Main calcs!H21` |

**Output cells** (pass to `recalc.py --watch`): `Main calcs!H92`, `Main calcs!H21`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Main calcs | 56 formulas, 240 cells | Inputs |
| Inputs | 4 formulas, 165 cells | Main calcs |

## Things to know

- The chemoprevention model cites it, but its benchmark value does not match this version.
- `recalc.py` reproduces all 60 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
