# Target: GiveWell, subnational analysis of malaria burden, Nov 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1d9bK31oYQwYZR_UoK2cQhPqkw0IoUeUz3Igdw6iP2HI
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Adjusts national malaria mortality to the areas GiveWell funds nets in, for Chad, Zambia and two provinces of DRC, comparing MAP, UN IGME and AMF data.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!I135` | 0.0343 | `Chad!C28` |
| nets | `Inputs!L135` | 0.2637 | `DRC - Ituri!C32` |
| nets | `Inputs!M135` | -0.3384 | `DRC - KO!C51` |
| nets | `Inputs!P135` | -0.0756 | `Zambia!C28` |
| nets | `Inputs!N218` | -0.05 | `DRC - KO!C33` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!J135, `givewell-itn-2026` Inputs!K135, `givewell-itn-2026` Inputs!AA135. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Chad!C28`, `DRC - Ituri!C32`, `DRC - KO!C51`, `Zambia!C28`, `DRC - KO!C33`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad | 41 formulas, 85 cells | GBD data, MAP data - National, MAP data - Subnational, UN IGME data |
| Zambia | 23 formulas, 55 cells | GBD data, MAP data - National, MAP data - Subnational, UN IGME data |
| DRC - Ituri | 23 formulas, 58 cells | GBD data, MAP data - National, MAP data - Subnational, UN IGME data |
| DRC - KO | 39 formulas, 86 cells | AMF Source Data - KO, GBD data, MAP data - National, MAP data - Subnational, UN IGME data |
| GBD Estimates | 1 formulas, 123 cells | - |
| UN IGME and other survey data | 6 formulas, 40 cells | - |
| Copy of AMF Source Data | 1,142 formulas, 5,380 cells. Not split into units here; see below | - |
| AMF Source Data - KO | 53 formulas, 218 cells | - |

Pasted data or text, no calculations: UN IGME data (112 cells), GBD data (143 cells), MAP data - National (70 cells), MAP data - Subnational (2,840 cells).

## Things to know

- `Copy of AMF Source Data` is the same table as `AMF Source Data` in `givewell-support-drc-malaria-burden` and is audited there.
- `recalc.py` reproduces all 1,328 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
