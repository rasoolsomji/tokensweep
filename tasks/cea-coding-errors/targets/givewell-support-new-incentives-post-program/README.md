# Target: GiveWell's analysis of post-program effects for New Incentives [October 2024]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1mNmvYDlq2GAkESpiUPaTVluujZXgy3H8xbigXMMtrSw
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How much of New Incentives' benefit is lost after the programme leaves a state, because later siblings are less likely to be vaccinated once the incentives stop. The tabs after the divider tab `2024-26 Grant ------>` are a copy of an earlier version of the New Incentives model, from which the first tabs take each state's cost-effectiveness and the children it vaccinates.

## Where it is used

The model types row 4 of `Post-Program BOTEC`, rounded and with the opposite sign, for the prospective states it was worked out for.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!AL313` | -0.15 | `Post-Program BOTEC!N4` (0.147, Niger) |
| New Incentives | `Inputs!AM313` | -0.11 | `Post-Program BOTEC!O4` (0.105, Niger cohorts 32 & 36) |
| New Incentives | `Inputs!AU313` | -0.3 | `Post-Program BOTEC!P4` (0.297, Taraba) |
| New Incentives | `Inputs!AV313` | -0.11 | `Post-Program BOTEC!Q4` (0.108, Yobe) |

**Output cells** (pass to `recalc.py --watch`): `Post-Program BOTEC!N4:Q4`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Post-Program Simple BOTEC | 12 formulas, 53 cells | Post-Program BOTEC |
| Post-Program BOTEC | 280 formulas, 421 cells | Exit Date, Post-Program Effects Evidence, Main CEA |
| Exit Date | 2,544 formulas, 2,716 cells | Main CEA, Inputs |
| Post-Program Effects Evidence | 15 formulas, 50 cells | Karing, Finetti, and Kuloszewsk |
| Karing, Finetti, and Kuloszewsk | 59 formulas, 167 cells | Aggregation across vaccines |
| DHS18_Birth Intervals | 1 formula, 453 cells | - |
| Main CEA | 6,143 formulas, 7,117 cells. Not split into units here; see below | Aggregation across vaccines, Treatment effect, Disease burden, LeverageFunging, Inputs |
| Aggregation across vaccines | 4,315 formulas, 4,740 cells. Not split into units here; see below | Main CEA, Disease burden, Vaccine coverage, Vaccine efficacy, Inputs |
| Treatment effect | 1,078 formulas, 2,025 cells. Not split into units here; see below | Main CEA, Disease burden, Inputs |
| Disease burden | 10,036 formulas, 11,952 cells. Not split into units here; see below | Main CEA, Vaccine coverage, Vaccine efficacy, Inputs |
| Vaccine coverage | 4,066 formulas, 4,611 cells. Not split into units here; see below | Main CEA, Inputs |
| Vaccine efficacy | 787 formulas, 1,524 cells. Not split into units here; see below | Main CEA, Aggregation across vaccines, Inputs |
| LeverageFunging | 2,007 formulas, 2,375 cells. Not split into units here; see below | Main CEA, Inputs |
| Inputs | 2,042 formulas, 9,144 cells. Not split into units here; see below | Main CEA, GBD estimates |
| Simple CEA | 1,685 formulas, 4,064 cells. Not split into units here; see below | Main CEA, LeverageFunging, Inputs, Sensitivity analysis |
| Sensitivity analysis | 1,373 formulas, 2,356 cells. Not split into units here; see below | Simple CEA |

Pasted data or text, no calculations: Key (103 cells), GBD estimates (29,975 cells).

## Things to know

- `Post-Program BOTEC` has one column per state. Row 4 is the post-program adjustment; for the prospective states Niger, Taraba and Yobe the model types it, rounded and with the opposite sign, into `Inputs` row 313. `feeds.py` does not find these matches because of the sign.
- The copied model (`Main CEA` to `Sensitivity analysis`) is not the current one. Its tabs are not split into units, because the current model is audited as `givewell-new-incentives`. They stay in the snapshot so that the first tabs can be traced into them.
- `Exit Date` projects each state's cost-effectiveness year by year to find the year the programme would leave it (row 15).
- `recalc.py` reproduces all 36,443 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
