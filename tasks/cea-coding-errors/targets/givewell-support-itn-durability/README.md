# Target: GW's analysis of ITN durability, December 2024

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1oWWZ727csWReOCK8tBPyFpwv4eoKg0MzmHREEtpUCE8
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How long nets survive and stay in usable condition, from durability studies.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| CEA Inputs | 455 formulas, 643 cells | Attrition, CauseOfLoss, PhysicalDecay, Summary |
| Summary | 120 formulas, 193 cells | Attrition, PhysicalDecay |
| Attrition | 40 formulas, 350 cells | - |
| PhysicalDecay | 234 formulas, 654 cells | - |
| CauseOfLoss | 98 formulas, 432 cells | - |
| Retention (modeled) | 86 formulas, 342 cells | - |
| Insecticide loss in CTNs vs ITN | 5 formulas, 45 cells | - |

Pasted data or text, no calculations: Insecticide loss model (19 cells).

## Things to know

- **The current nets model no longer takes its durability inputs from here.** Its `Inputs` rows cite a newer workbook that is not public, and the values do not match this one. Only its Key tab still links here. So a slip here has no effect on current results: mark the impact on this workbook's own outputs, and say so.
- `recalc.py` reproduces all 1,038 formulas exactly.
