# Target: GiveWell, Updates to counterfactual coverage of VAS, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1OyiNYufQYZ1U5p5CQBg7z-DrYSjK7yha3Y8yki2_mn4
- **Snapshot:** exported as .xlsx on 2026-12-18 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

The share of children under five who would receive vitamin A without campaigns, in each Helen Keller Intl country outside Nigeria except Madagascar. It weights Helen Keller Intl's guess, GiveWell's prior and, where there is one, a coverage survey, and sets a floor of 15%.

## Where it is used

Row 7, by country, matched to the model's columns by the country names in row 2. The model types the Guinea and Mali values rounded to three places.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!I161` | 0.29 | `Counterfactual coverage estimat!D7` (Burkina Faso) |
| vitamin A | `Inputs!J161` | 0.225 | `Counterfactual coverage estimat!E7` (Cameroon) |
| vitamin A | `Inputs!K161` | 0.4 | `Counterfactual coverage estimat!F7` (Côte d'Ivoire) |
| vitamin A | `Inputs!L161` | 0.2 | `Counterfactual coverage estimat!G7` (DRC) |
| vitamin A | `Inputs!M161` | 0.183 | `Counterfactual coverage estimat!H7` (Guinea, 0.182905) |
| vitamin A | `Inputs!O161` | 0.214 | `Counterfactual coverage estimat!I7` (Mali, 0.213725) |
| vitamin A | `Inputs!P161` | 0.15 | `Counterfactual coverage estimat!J7` (Niger) |

**Output cells** (pass to `recalc.py --watch`): `Counterfactual coverage estimat!D7:J7`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Counterfactual coverage estimat | 24 formulas, 58 cells | - |

## Things to know

- One column per country (D to J). Rows 3 to 5 are the three sources, row 6 their weighted average and row 7 the same with the floor applied. The weights are in columns B (with a survey) and C (without one); the note on `Inputs!E161` in the vitamin A model describes them.
- The model's values for Madagascar (`Inputs!N161`) and the Nigerian states (`Inputs!AF161:AK161`) come from `givewell-support-vas-madagascar` and `givewell-support-vas-codelivery-coverage`. Those for Nutrition International's countries (`Inputs!AL161:AO161`) are not in this workbook.
- `recalc.py` reproduces all 24 formulas exactly.
