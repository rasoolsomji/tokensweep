# Target: Ambitious Impact, "2024 SDG – CEA – #48 – Education information"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1DhAZz9nxuoKISwYbw1NSpPEWGJGxvoWH8gVnxblG_KE
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A small break-even model of sending text messages about education to families of primary school students aged 10 to 12 in South Africa. It does not estimate a cost-effectiveness figure. It works out how many students a charity would have to reach each year to meet Ambitious Impact's cost-effectiveness bar.
- It is linked from Ambitious Impact's report "Using Mass Communication to Improve Learning Outcomes" (https://zenodo.org/records/18007261).

## Orientation

| Tab | Role |
|---|---|
| CEA | The whole model, top to bottom: assumptions, costs, effect on test scores and income, students needed to meet the bar, and that number as a share of the target population. Sources and reasoning are in column F. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. The visible tab does not read it. No units. |

**Output cells:** `CEA!B53:C53`, students to reach per year at scale to meet the bar (`B52:C52` is the same before scaling up). `CEA!B63:C65` restates the figures as a percentage of the target population. Use `--watch 'CEA!B52:C54' 'CEA!B63:C65'` with `recalc.py`.

## Things to know

- Lower is better: fewer students are needed when the programme is more cost-effective.
- Column B is the conservative case and column C the optimistic case. They differ in one input, the income gain from a one standard deviation rise in test scores (row 36). Where column C is empty, both cases use column B.
- The bar is $30 per income doubling, converted to dollars per DALY equivalent in `B50`.
- Percentages are typed as whole numbers (`B3` is 4, meaning 4%), and the formulas divide by 100.
- Some formulas end in `+N("...")`. This is a comment inside the formula and adds zero.
- `D48` repeats `C48` with the built-in `PV` function. Nothing reads it.
- `recalc.py` reproduces 95 of the 96 formulas exactly. The other one is in the hidden tab and keeps its stored value.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites, the "Lesson plans CEA" quoted in `CEA!F63:F64`, which is also a target of its own (`targets/aim-structured-pedagogy`). **One more is not public**, listed at the end of `sources/README.md`: Ambitious Impact's 2023 model of vaccine reminders, behind the costs in rows 10 to 20. Those typed values cannot be checked against their source: do not call them stale or mistyped on the ground that `whence.py` finds nothing.
