# Target: GiveWell's analysis of Malaria Consortium's 2023 cost per SMC cycle administered (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1EpzJgI3mJMU23aVB1sV_bVAIHZnE8IwUNS7Mps1YCw0
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers 2023 for each country and each Nigerian state, and supplies the costs of most locations in the chemoprevention model.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!Q11` | 0.81586554 | `Summary!B19` |
| chemoprevention | `Inputs!Z11` | 0.91399685 | `Coverage Analysis!J7` |
| chemoprevention | `Inputs!AA11` | 0.50149962 | `Summary!G11` |
| chemoprevention | `Inputs!AB11` | 0.89331272 | `Coverage Analysis!J19` |
| chemoprevention | `Inputs!Q12` | 0.08789232 | `Summary!B20` |
| chemoprevention | `Inputs!AA12` | 0.43937414 | `Summary!G12`, `Source 2023 country costs!K26` |
| chemoprevention | `Inputs!Q13` | 0.09624214 | `Summary!B18` |
| chemoprevention | `Inputs!AA13` | 0.05912624 | `Summary!G10` |
| chemoprevention | `Inputs!AB13` | 0.10668728 | `Source 2023 country costs!G32` |
| chemoprevention | `Inputs!I16` | 1.641799 | `Summary!B9`, `Per-country analysis (2023)!F24` |
| chemoprevention | `Inputs!P16` | 2.400734 | `Source 2023 Coverage!C140`, `Source 2023 Coverage!C188` and 1 more |
| chemoprevention | `Inputs!Q16` | 0.884114 | `Summary!B17`, `Nigeria per-state analysis (202!F24` |
| chemoprevention | `Inputs!R16` | 0.738607 | `Summary!C17`, `Nigeria per-state analysis (202!G24` |
| chemoprevention | `Inputs!S16` | 1.517807 | `Summary!D17`, `Nigeria per-state analysis (202!H24` |
| chemoprevention | `Inputs!T16` | 1.128167 | `Summary!E17`, `Nigeria per-state analysis (202!I24` |
| chemoprevention | `Inputs!U16` | 1.361817 | `Summary!F17`, `Nigeria per-state analysis (202!J24` |
| chemoprevention | `Inputs!V16` | 1.151538 | `Summary!G17`, `Nigeria per-state analysis (202!K24` |
| chemoprevention | `Inputs!W16` | 1.808616 | `Summary!H17`, `Nigeria per-state analysis (202!L24` |
| chemoprevention | `Inputs!X16` | 1.246252 | `Summary!I17`, `Nigeria per-state analysis (202!M24` |
| chemoprevention | `Inputs!Y16` | 0.991878 | `Summary!J17`, `Nigeria per-state analysis (202!N24` |
| chemoprevention | `Inputs!AA16` | 1.9326022 | `Summary!G9`, `Per-country analysis (2023)!K24` |
| chemoprevention | `Inputs!I17` | 4.312275 | `Summary!B13` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-smc` Inputs!J11, `givewell-smc` Inputs!K11, `givewell-smc` Inputs!J13, `givewell-smc` Inputs!K13, `givewell-smc` Inputs!Z13, `givewell-smc` Inputs!J16 and 4 more. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Summary!B19`, `Coverage Analysis!J7`, `Summary!G11`, `Coverage Analysis!J19`, `Summary!B20`, `Summary!G12`, `Summary!B18`, `Summary!G10`, `Source 2023 country costs!G32`, `Summary!B9`, `Summary!B17`, `Summary!C17`, `Summary!D17`, `Summary!E17`, and the others in the table.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary | 80 formulas, 114 cells | Coverage Analysis, Nigeria per-state analysis (202, Per-country analysis (2023) |
| Nigeria per-state analysis (202 | 135 formulas, 184 cells | Coverage Analysis, Source 2023 Nigeria costs by st, Summary |
| Per-country analysis (2023) | 105 formulas, 152 cells | Coverage Analysis, Source 2023 Coverage, Source 2023 country costs, Summary |
| Coverage Analysis | 222 formulas, 368 cells | Source 2023 Coverage |
| Source 2023 Nigeria costs by st | 209 formulas, 492 cells | Source 2023 country costs |
| Source 2023 country costs | 134 formulas, 746 cells | - |

Pasted data or text, no calculations: Source 2023 Coverage (1,205 cells).

## Things to know

- The model's cost shares differ from this workbook by about 0.006%: the workbook was revised slightly after they were copied. That is below the reporting threshold.
- `recalc.py` reproduces all 885 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
