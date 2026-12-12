# Target: GiveWell, Analysis of age skew in routine ITN coverage, 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1fou-tXq06NC_SpNtxIGQiZojGUkd3MP4Wt6DpNJG398
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Corrects routine net coverage for the fact that routine channels reach mostly young children and pregnant women. Feeds the age adjustment in the nets model.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!J34` | -0.15 | `Chad!H91`, `DRC!H91` and 4 more |
| nets | `Inputs!I24`* | 0.68011 | `Chad!H19` |
| nets | `Inputs!J24`* | 0.645514 | `Côte dIvoire!H19` |
| nets | `Inputs!K24`*, `Inputs!M24`* | 0.75403 | `DRC!H19` |
| nets | `Inputs!N24`*, `Inputs!O24`* | 0.72508 | `Nigeria - PMI states!H19` |
| nets | `Inputs!I102`* | 0.85671652 | `Chad!H8` |
| nets | `Inputs!J102`*, `Inputs!P102`* | 0.86803761 | `Zambia!H8`, `Côte dIvoire!H8` |
| nets | `Inputs!K102`* | 0.89984626 | `DRC!H8` |
| nets | `Inputs!N102`*, `Inputs!O102`*, `Inputs!Q102`* and 12 more | 0.88311025 | `Nigeria - PMI states!H8` |
| nets | `Inputs!I103`* | 0.70113944 | `Chad!H9` |
| nets | `Inputs!J103`*, `Inputs!P103`* | 0.71505539 | `Zambia!H9`, `Côte dIvoire!H9` |
| nets | `Inputs!K103`* | 0.67283434 | `DRC!H9` |
| nets | `Inputs!N103`*, `Inputs!O103`*, `Inputs!Q103`* and 12 more | 0.78215205 | `Nigeria - PMI states!H9` |
| nets | `Inputs!I104`* | 0.5623015 | `Chad!H10` |
| nets | `Inputs!J104`*, `Inputs!P104`* | 0.57787537 | `Zambia!H10`, `Côte dIvoire!H10` |
| nets | `Inputs!K104`* | 0.47308457 | `DRC!H10` |
| nets | `Inputs!N104`*, `Inputs!O104`*, `Inputs!Q104`* and 12 more | 0.6793241 | `Nigeria - PMI states!H10` |

\* The row does not cite this workbook, but the number has enough digits that a chance match is unlikely.

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!I34, `givewell-itn-2026` Inputs!K34, `givewell-itn-2026` Inputs!L34, `givewell-itn-2026` Inputs!M34, `givewell-itn-2026` Inputs!O34, `givewell-itn-2026` Inputs!P34 and 9 more. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Chad!H91`, `Chad!H19`, `Côte dIvoire!H19`, `DRC!H19`, `Nigeria - PMI states!H19`, `Chad!H8`, `Zambia!H8`, `DRC!H8`, `Nigeria - PMI states!H8`, `Chad!H9`, `Zambia!H9`, `DRC!H9`, `Nigeria - PMI states!H9`, `Chad!H10`, and the others in the table.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Inputs from CEA | 5 formulas, 118 cells | Chad, Côte dIvoire, DRC, Nigeria - PMI states, Zambia |
| Chad | 151 formulas, 456 cells | Côte dIvoire, DRC, Inputs from CEA |
| DRC | 150 formulas, 456 cells | Côte dIvoire, Inputs from CEA |
| Nigeria - PMI states | 151 formulas, 456 cells | Côte dIvoire, DRC, Inputs from CEA |
| Zambia | 151 formulas, 456 cells | Côte dIvoire, DRC, Inputs from CEA |
| Côte dIvoire | 150 formulas, 456 cells | DRC, Inputs from CEA |

## Things to know

- One tab per country on the same template. The same row in another country tab is the natural comparison.
- `Inputs from CEA` is pasted from the nets model, which takes its result back: check that it matches `targets/givewell-itn-2026`, allowing for later revisions.
- `recalc.py` reproduces all 758 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
