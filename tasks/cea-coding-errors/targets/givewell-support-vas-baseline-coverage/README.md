# Target: GiveWell, Analysis of baseline VAS coverage, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1oGRiIQRRdCbXmMyIMNFUqfwIX1rZtXptma53_LCoUq0
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Vitamin A supplementation coverage in each country before Helen Keller Intl's campaigns, from recent surveys compiled by Rethink Priorities for GiveWell.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!I169` | 0.37594444 | `Sheet1!F16` |
| vitamin A | `Inputs!J169` | 0.5262963 | `Sheet1!G16` |
| vitamin A | `Inputs!K169` | 0.46144444 | `Sheet1!I16` |
| vitamin A | `Inputs!L169` | 0.5510321 | `Sheet1!J16` |
| vitamin A | `Inputs!M169` | 0.43696296 | `Sheet1!K16` |
| vitamin A | `Inputs!N169` | 0.38544444 | `Sheet1!M16` |
| vitamin A | `Inputs!O169` | 0.61562963 | `Sheet1!N16` |
| vitamin A | `Inputs!P169` | 0.4996 | `Sheet1!O16` |
| vitamin A | `Inputs!Q169:AK169` | 0.46496296 | `Sheet1!P16` |
| vitamin A | `Inputs!AL169` | 0.28254198 | `Sheet1!E16` |
| vitamin A | `Inputs!AM169` | 0.47053148 | `Sheet1!H16` |
| vitamin A | `Inputs!AN169` | 0.58367654 | `Sheet1!Q16` |
| vitamin A | `Inputs!AO169` | 0.54961975 | `Sheet1!R16` |

**Output cells** (pass to `recalc.py --watch`): `Sheet1!F16`, `Sheet1!G16`, `Sheet1!I16`, `Sheet1!J16`, `Sheet1!K16`, `Sheet1!M16`, `Sheet1!N16`, `Sheet1!O16`, `Sheet1!P16`, `Sheet1!E16`, `Sheet1!H16`, `Sheet1!Q16`, `Sheet1!R16`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Sheet1 | 58 formulas, 194 cells | - |

## Things to know

- Row 16 is the coverage the vitamin A model types into `Inputs` row 169.
- `recalc.py` reproduces all 58 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
