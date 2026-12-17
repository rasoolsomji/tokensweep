# Target: Counterfactual VAS coverage estimates for codelivery grant, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/15oZFNaG2ckHM14BUAyira_yuga5TOq8mBs4u0Ko2unc
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Vitamin A coverage without campaigns in Nigerian states, from several surveys, made for a 2024 grant that delivers vitamin A alongside seasonal malaria chemoprevention.

## Where it is used

From the notes on the model cells, each of which names the cell it was copied from.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!AF161` | 0.43 | `VAS coverage!I16` |
| vitamin A | `Inputs!AG161` | 0.4 | `VAS coverage!L16` |
| vitamin A | `Inputs!AH161` | 0.53 | `VAS coverage!F16` |
| vitamin A | `Inputs!AI161` | 0.38 | `VAS coverage!H16` |
| vitamin A | `Inputs!AJ161` | 0.43 | `VAS coverage!D16` |
| vitamin A | `Inputs!AK161` | 0.57 | `VAS coverage!E16` |

**Output cells** (pass to `recalc.py --watch`): `VAS coverage!D16:F16`, `VAS coverage!H16:I16`, `VAS coverage!L16`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| VAS coverage | 37 formulas, 130 cells | - |

## Things to know

- One column per state (C to L) and one row per source; row 16 is the weighted estimate. The notes on the vitamin A model's `Inputs!AF161:AK161` cite the cells of row 16 that each was copied from.
- `recalc.py` reproduces all 37 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
