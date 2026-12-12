# Target: GW's analysis of routine ITN coverage, December 2024

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1-tQ7d5CMNJCNEOtfNGLINF5kNfWcr5YsOafB3FaME-4
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Share of infants covered by nets given out at antenatal and vaccination visits, by country and Nigerian state.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!K107`, `Inputs!L107`, `Inputs!M107` | 0.53093 | `Routine coverage!J17` |
| nets | `Inputs!R107` | 0.6304 | `Routine coverage!S17` |
| nets | `Inputs!S107` | 0.34176 | `Routine coverage!T17` |
| nets | `Inputs!U107` | 0.57152 | `Routine coverage!V17` |
| nets | `Inputs!V107` | 0.59648 | `Routine coverage!W17` |
| nets | `Inputs!W107` | 0.62208 | `Routine coverage!X17` |
| nets | `Inputs!Y107` | 0.60032 | `Routine coverage!Z17` |
| nets | `Inputs!AA107` | 0.62144 | `Routine coverage!AB17` |
| nets | `Inputs!AB107` | 0.54528 | `Routine coverage!AC17` |
| nets | `Inputs!AC107` | 0.5696 | `Routine coverage!AD17` |
| nets | `Inputs!K108`, `Inputs!L108`, `Inputs!M108` | 0.35401 | `Routine coverage!J30` |
| nets | `Inputs!Z108` | 0.04 | `Routine coverage!R7` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!J107, `givewell-itn-2026` Inputs!Q107, `givewell-itn-2026` Inputs!T107, `givewell-itn-2026` Inputs!X107, `givewell-itn-2026` Inputs!Z107, `givewell-itn-2026` Inputs!J108 and 2 more. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Routine coverage!J17`, `Routine coverage!S17`, `Routine coverage!T17`, `Routine coverage!V17`, `Routine coverage!W17`, `Routine coverage!X17`, `Routine coverage!Z17`, `Routine coverage!AB17`, `Routine coverage!AC17`, `Routine coverage!AD17`, `Routine coverage!J30`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Routine coverage | 172 formulas, 782 cells | - |

## Things to know

- `recalc.py` reproduces all 172 formulas exactly.
