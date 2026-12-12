# Target: Counterfactual scenarios on pre-existing nets [public version]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Qx0xKqUfmgHdbxQbk8pqPWiCzzoYNgV9c23-rZXeCbQ
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How nets left over from earlier campaigns change the benefit of a new one.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Impact on coverage years - aver | 16 formulas, 42 cells | Remaining coverage yrs |
| Impact on coverage years - DRC | 19 formulas, 58 cells | - |
| Remaining coverage yrs | 6 formulas, 25 cells | - |

## Things to know

- Cited on the Key tab of the nets model only. No current input matches it, so a slip here probably has no effect on current results.
- `recalc.py` reproduces all 41 formulas exactly.
