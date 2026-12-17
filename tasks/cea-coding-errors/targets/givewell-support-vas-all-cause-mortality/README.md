# Target: GiveWell, Analysis of all-cause mortality rate, December 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1LVYzjq7WwWm7DBlmF-QXogzH3BQP85izQ4MoPHxzJQA
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Mortality among children under five in each vitamin A location, from GBD 2021, UN IGME and other estimates, and the adjustment for the difference between GBD and the other sources.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!J37`, `Inputs!AN37` | 0.03 | `Summary All-cause Mortality Rat!AH13`, `Summary All-cause Mortality Rat!D13` and 2 more |
| vitamin A | `Inputs!K37` | 0.01 | `Summary All-cause Mortality Rat!E13`, `Estimated ACM in Nigeria!O8` |
| vitamin A | `Inputs!L37` | 0.25 | `Summary All-cause Mortality Rat!F13`, `Estimated ACM in Nigeria!O9` and 1 more |
| vitamin A | `Inputs!P37` | 0.11 | `Summary All-cause Mortality Rat!J13`, `Summary All-cause Mortality Rat!G5` and 4 more |
| vitamin A | `Inputs!Q37` | -0.14 | `Summary All-cause Mortality Rat!K13` |
| vitamin A | `Inputs!R37` | 0.35 | `Summary All-cause Mortality Rat!L13` |
| vitamin A | `Inputs!S37` | -0.11 | `Summary All-cause Mortality Rat!M13`, `Estimated ACM in Nigeria!O33` and 1 more |
| vitamin A | `Inputs!T37` | -0.22 | `Summary All-cause Mortality Rat!N13` |
| vitamin A | `Inputs!U37`, `Inputs!AI37` | 0.02 | `Summary All-cause Mortality Rat!O13`, `Summary All-cause Mortality Rat!AC13` |
| vitamin A | `Inputs!V37` | -0.17 | `Summary All-cause Mortality Rat!P13`, `Estimated ACM in Nigeria!O35` |
| vitamin A | `Inputs!X37` | 0.14 | `Summary All-cause Mortality Rat!R13`, `Summary All-cause Mortality Rat!U4` and 1 more |
| vitamin A | `Inputs!Z37` | 0.5 | `Summary All-cause Mortality Rat!T13` |
| vitamin A | `Inputs!AA37`, `Inputs!AC37`, `Inputs!AH37` | 0.21 | `Summary All-cause Mortality Rat!U13`, `Summary All-cause Mortality Rat!W13` and 3 more |
| vitamin A | `Inputs!AB37` | -0.08 | `Summary All-cause Mortality Rat!V13` |
| vitamin A | `Inputs!AD37` | 0.13 | `Summary All-cause Mortality Rat!X13`, `Summary All-cause Mortality Rat!AD3` |
| vitamin A | `Inputs!AF37` | 0.31 | `Summary All-cause Mortality Rat!Z13` |
| vitamin A | `Inputs!AJ37` | 0.39 | `Summary All-cause Mortality Rat!AD13` |
| vitamin A | `Inputs!AK37` | -0.04 | `Summary All-cause Mortality Rat!AE13`, `Estimated ACM in Nigeria!O40` |
| vitamin A | `Inputs!AM37` | -0.02 | `Summary All-cause Mortality Rat!AG13`, `Estimated ACM in Nigeria!O22` |
| vitamin A | `Inputs!AO37` | -0.12 | `Summary All-cause Mortality Rat!AI13`, `Estimated ACM in Nigeria!O43` and 1 more |

**Output cells** (pass to `recalc.py --watch`): `Summary All-cause Mortality Rat!AH13`, `Summary All-cause Mortality Rat!E13`, `Summary All-cause Mortality Rat!F13`, `Summary All-cause Mortality Rat!J13`, `Summary All-cause Mortality Rat!K13`, `Summary All-cause Mortality Rat!L13`, `Summary All-cause Mortality Rat!M13`, `Summary All-cause Mortality Rat!N13`, `Summary All-cause Mortality Rat!O13`, `Summary All-cause Mortality Rat!P13`, `Summary All-cause Mortality Rat!R13`, `Summary All-cause Mortality Rat!T13`, `Summary All-cause Mortality Rat!U13`, `Summary All-cause Mortality Rat!V13`, `Summary All-cause Mortality Rat!X13`, `Summary All-cause Mortality Rat!Z13`, `Summary All-cause Mortality Rat!AD13`, `Summary All-cause Mortality Rat!AE13`, `Summary All-cause Mortality Rat!AG13`, `Summary All-cause Mortality Rat!AI13`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary All-cause Mortality Rat | 307 formulas, 354 cells | GBD 2021 (2021) Probability of , UN IGME 2021, Other mortality estimates, Estimated ACM in Nigeria |
| GBD 2021 (2021) Probability of  | 13 formulas, 127 cells | - |
| Other mortality estimates | 22 formulas, 239 cells | Estimated ACM in Nigeria |
| Estimated ACM in Nigeria | 74 formulas, 599 cells | - |

Pasted data or text, no calculations: UN IGME 2021 (1,499 cells).

## Things to know

- One column per location, in the same order as the vitamin A model's columns. `Summary All-cause Mortality Rat` row 13 is the adjustment; the model types it, rounded to two places, into `Inputs` row 37.
- `UN IGME 2021` is pasted data.
- `recalc.py` reproduces all 416 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
