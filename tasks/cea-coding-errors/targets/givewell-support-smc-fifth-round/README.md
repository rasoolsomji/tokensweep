# Target: SMC fourth to fifth round calculations [January 2022] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1RouC2tjslAYJjB8Y4iLKAiU_9Zbu6ziZr8hFgAjDZ4k
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Average number of chemoprevention cycles per year, from January 2022 workings.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| SMC parameters | 10 formulas, 18 cells | Source Workings |
| Source Workings | 27 formulas, 247 cells | - |

## Things to know

- Cited on the Key tab of the chemoprevention model only. No current input matches it, so a slip here probably has no effect on current results.
- `recalc.py` reproduces all 37 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
