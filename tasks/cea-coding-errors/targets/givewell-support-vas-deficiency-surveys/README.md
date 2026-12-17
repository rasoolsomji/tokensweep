# Target: GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1pcVjE4zHq2k4rTGTFcHRiC6mteSOZA3oRFsXRqUBcy4
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

The latest national surveys of vitamin A deficiency in each country where GiveWell funds supplementation, from the WHO's micronutrient database, and the prevalence and survey year the vitamin A model uses.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!I43` | 0.502 | `Past VAD surveys!B37`, `Past VAD surveys!B17` and 1 more |
| vitamin A | `Inputs!J43`, `Inputs!J84` | 0.35 | `Past VAD surveys!C37`, `Past VAD surveys!C18` |
| vitamin A | `Inputs!K43`, `Inputs!K84` | 0.24 | `Past VAD surveys!D37`, `Past VAD surveys!D17` and 1 more |
| vitamin A | `Inputs!L43`, `Inputs!L84` | 0.61 | `Past VAD surveys!E37`, `Past VAD surveys!E17` and 1 more |
| vitamin A | `Inputs!N43`, `Inputs!N84` | 0.42 | `Past VAD surveys!H37`, `Past VAD surveys!H17` and 1 more |
| vitamin A | `Inputs!O43` | 0.927 | `Past VAD surveys!I37` |
| vitamin A | `Inputs!AL43`, `Inputs!AL84` | 0.64 | `Past VAD surveys!L37`, `Past VAD surveys!L17` and 1 more |
| vitamin A | `Inputs!AO43`, `Inputs!AO84` | 0.38 | `Past VAD surveys!O37`, `Past VAD surveys!O18` |
| vitamin A | `Inputs!I44` | 2020 | `Past VAD surveys!B19` |
| vitamin A | `Inputs!AL44`, `Inputs!AL85` | 1999 | `Past VAD surveys!E19`, `Past VAD surveys!L19` |
| vitamin A | `Inputs!AM44` | 2008 | `Past VAD surveys!M27` |
| vitamin A | `Inputs!AO44`, `Inputs!AO85` | 2011 | `Past VAD surveys!G19`, `Past VAD surveys!O19` |
| vitamin A | `Inputs!I84` | 0.5 | `Past VAD surveys!B37`, `Past VAD surveys!B17` and 1 more |
| vitamin A | `Inputs!O84` | 0.93 | `Past VAD surveys!I37` |
| vitamin A | `Inputs!AM84` | 0.28 | `Past VAD surveys!M37` |

**Output cells** (pass to `recalc.py --watch`): `Past VAD surveys!B37`, `Past VAD surveys!C37`, `Past VAD surveys!D37`, `Past VAD surveys!E37`, `Past VAD surveys!H37`, `Past VAD surveys!I37`, `Past VAD surveys!L37`, `Past VAD surveys!O37`, `Past VAD surveys!B19`, `Past VAD surveys!E19`, `Past VAD surveys!M27`, `Past VAD surveys!G19`, `Past VAD surveys!M37`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Past VAD surveys | 45 formulas, 362 cells | - |

## Things to know

- One column per country. Row 37 is the prevalence and row 19 the year of the latest survey; the model types them into `Inputs` rows 43 to 44 and 84 to 85.
- `recalc.py` reproduces all 45 formulas exactly.
