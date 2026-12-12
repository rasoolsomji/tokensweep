# Target: Estimating multiplier for benefits experienced by other household members (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/112uuyYt6QLRZuJojwz6fHv4JQ-GHNeIpiT-SauY3kmM
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How much the rest of a household gains when one member earns more.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Sheet1 | 280 formulas, 306 cells | - |

## Things to know

- A single tab with a year-by-year calculation. The models take the value 2 from it.
- `recalc.py` reproduces all 280 formulas exactly.
