# Target: GW's analysis of subnational malaria burden and stratification for DRC 2024-26 distributions, December 2024

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1DOl-EL288EsMfqydeOs3MqJH838u-qHhgoPiQ0TFj04
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How malaria burden in the DRC health zones that would lose nets for lack of funding compares with the national average.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!J172` | -0.09 | `Malaria burden (MAP vs AMF)!J12`, `Malaria burden (MAP vs AMF)!J6` and 1 more |
| nets | `Inputs!K172`, `Inputs!L172`, `Inputs!M172` | -0.25 | `Summary!C23`, `Malaria burden (MAP vs AMF)!J5` |

**Output cells** (pass to `recalc.py --watch`): `Malaria burden (MAP vs AMF)!J12`, `Summary!C23`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary | 48 formulas, 72 cells | AMF Source Data, Malaria burden (MAP vs AMF) |
| Malaria burden (MAP vs AMF) | 296 formulas, 363 cells | AMF Source Data, Least funded provinces, MAP Source Data |
| Least funded provinces | 324 formulas, 392 cells | AMF Source Data |
| AMF Source Data | 1,142 formulas, 5,379 cells | - |

Pasted data or text, no calculations: MAP Source Data (633 cells).

## Things to know

- `AMF Source Data` lists about 500 health zones with stratification and weighting columns; its totals are at the bottom.
- `recalc.py` reproduces all 1,810 formulas exactly.
