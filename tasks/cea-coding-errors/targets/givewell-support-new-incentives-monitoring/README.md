# Target: New Incentives monitoring results [January 2024] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1zSLAGWqQXJvGDXTl-pIMuX3wANz9wVSWT3Zd3FQScdM
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

New Incentives' monitoring results up to December 2023: infants enrolled, incentives paid, BCG scarring, transport costs and checks for fraud, with GiveWell's averages.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!H231` | 0.85 | `Source Indicators through Dec 2!X37`, `Source Indicators through Dec 2!AB19` and 4 more |
| New Incentives | `Inputs!H256` | 0.6772 | `Summary through Dec 2023!I34` |

**Output cells** (pass to `recalc.py --watch`): `Source Indicators through Dec 2!X37`, `Summary through Dec 2023!I34`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary through Dec 2023 | 347 formulas, 507 cells | Source Indicators through Dec 2, Mid 2020 results  |
| Additional 2021 data | 1 formula, 7 cells | - |
| Mid 2020 results  | 36 formulas, 232 cells | Source vaccine supply (12), Source vaccine supply (22) |
| Fraud deterrance and mitigation | 1 formula, 59 cells | - |
| Negative and offsetting effects | 2 formulas, 23 cells | - |
| Source vaccine supply (22) | 63 formulas, 707 cells | - |

Pasted data or text, no calculations: Source Indicators through Dec 2 (2,302 cells), Enrollments_CCTs form methods (58 cells), Retention methods (60 cells), BCG scarring methods (52 cells), Enrollments_audit methods (50 cells), Disbursement days methods (49 cells), Supply side methods (47 cells), Transport costs methods (47 cells), Disbursement fraud_CCT survey m (61 cells), Disbursement fraud_audit method (50 cells), Source vaccine supply (12) (9,160 cells).

## Things to know

- `Summary through Dec 2023` averages the indicators pasted in `Source Indicators through Dec 2`. `I34` is the New Incentives model's `Inputs!H256`.
- The tabs after `Older results and sources >>` hold earlier results and descriptions of New Incentives' methods.
- `recalc.py` reproduces all 450 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
