# Target: GW's subnational counterfactual mortality calculations, December 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1M8oDu73Yce2dxgyjPLvlDVpL-E7p1sof1nuhBQ3f2Co
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria mortality, incidence and population for Nigerian states and for part of Chad, from GBD.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!N147` | 66102.3 | `Nigeria!P18` |
| nets | `Inputs!O147` | 35706.2 | `Nigeria!D18` |
| nets | `Inputs!R147` | 2554.8911 | `Nigeria!T18` |
| nets | `Inputs!S147` | 276.22874 | `Nigeria!AP6` |
| nets | `Inputs!Z147` | 1060.8685 | `Nigeria!U7` |
| nets | `Inputs!AA147` | 1659.3331 | `Nigeria!AO12` |
| nets | `Inputs!N148` | 107424.47 | `Nigeria!P17` |
| nets | `Inputs!O148` | 63075.53 | `Nigeria!D17` |
| nets | `Inputs!R148` | 5566.5402 | `Nigeria!W18` |
| nets | `Inputs!T148` | 3875.1917 | `Nigeria!U18` |
| nets | `Inputs!Y148` | 14328.912 | `Nigeria!Y8` |
| nets | `Inputs!AC148` | 4350.2771 | `Nigeria!AB12` |
| nets | `Inputs!I170`, `Inputs!I171` | 22099.7 | `Chad!G45` |
| nets | `Inputs!N170` | 86224.4 | `Nigeria!P27` |
| nets | `Inputs!O170` | 80815.34 | `Nigeria!D27` |
| nets | `Inputs!Q170` | 91693 | `Nigeria!AP9` |
| nets | `Inputs!U170` | 76803 | `Nigeria!AN9` |
| nets | `Inputs!N171` | 36257.98 | `Nigeria!P28` |
| nets | `Inputs!O171` | 34001.63 | `Nigeria!D28` |
| nets | `Inputs!R171` | 29044 | `Nigeria!AH28` |
| nets | `Inputs!Y171` | 39112 | `Nigeria!H28` |
| nets | `Inputs!AB171` | 37787 | `Nigeria!W28` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!Q147, `givewell-itn-2026` Inputs!T147, `givewell-itn-2026` Inputs!U147, `givewell-itn-2026` Inputs!V147, `givewell-itn-2026` Inputs!W147, `givewell-itn-2026` Inputs!X147 and 33 more. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Nigeria!P18`, `Nigeria!D18`, `Nigeria!T18`, `Nigeria!AP6`, `Nigeria!U7`, `Nigeria!AO12`, `Nigeria!P17`, `Nigeria!D17`, `Nigeria!W18`, `Nigeria!U18`, `Nigeria!Y8`, `Nigeria!AB12`, `Chad!G45`, `Nigeria!P27`, and the others in the table.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad | 49 formulas, 272 cells | GBD estimates |
| Nigeria | 783 formulas, 885 cells | GBD estimates |

Pasted data or text, no calculations: GBD estimates (58,121 cells).

## Things to know

- One wide tab per country: each Nigerian state is a column.
- Formulas look values up in `GBD estimates` with `FILTER`. In some the range slides down a row from one cell to the next (H4:H2400, then H5:H2401): this matters only if it drops a row that is needed.
- `recalc.py` reproduces all 832 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
