# Target: GW's analysis of non-campaign, non-routine ITN coverage in Nigerian states

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1bEpdUmoLvH12SZ_dUjra41n4A4dw4QTKDwB5lX0n4AY
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Nets in Nigerian states that come from neither mass campaigns nor routine channels, from DHS data.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!R114`* | 0.066772 | `Calculations!J54` |
| nets | `Inputs!S114`* | 0.069773 | `Calculations!K54` |
| nets | `Inputs!U114`* | 0.035543 | `Calculations!Q54` |
| nets | `Inputs!V114`* | 0.031354 | `Calculations!R54` |
| nets | `Inputs!W114`* | 0.045069 | `Calculations!S54` |
| nets | `Inputs!Y114`* | 0.027879 | `Calculations!V54` |
| nets | `Inputs!AB114`* | 0.070283 | `Calculations!AH54` |
| nets | `Inputs!AC114`* | 0.047188 | `Calculations!AL54` |

\* The row does not cite this workbook, but the number has enough digits that a chance match is unlikely.

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!O115. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Calculations!J54`, `Calculations!K54`, `Calculations!Q54`, `Calculations!R54`, `Calculations!S54`, `Calculations!V54`, `Calculations!AH54`, `Calculations!AL54`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Calculations | 731 formulas, 1,413 cells | DHS Data |

Pasted data or text, no calculations: DHS Data (1,259 cells).

## Things to know

- `recalc.py` reproduces all 731 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
