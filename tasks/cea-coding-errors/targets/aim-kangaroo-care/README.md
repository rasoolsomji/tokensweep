# Target: Ambitious Impact, "2024 - Replication - #25 Kangaroo care (KC) - S5 CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1CippqWuyq_DNvwK21-Bq-Mta1ORFcCwdf1HWd7FWstM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve by helping hospitals in Pakistan offer kangaroo care (long skin-to-skin contact) to babies born too small. Costs and take-up come from a pilot by the charity Ansh in two hospitals in Rajasthan, India.
- It is linked from Ambitious Impact's report "Scaling up Kangaroo Care for low birth weight babies (2025 update)" (https://zenodo.org/records/16411917).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| Main CEA | The model, top to bottom: costs, effect on deaths and illness, reach, chance of success, timing and discounting, results. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| Data Standard inputs tools re | The template's standard values and small calculators. Main CEA reads one cell, the DALYs per newborn death averted (`B30`). |
| Data Other data tables | The template's stock of data, pasted side by side: population, birth rates, population growth, purchasing power, wages, disability weights. Read only by two calculators in the tab before, which feed nothing. |

**Output cells:** `Main CEA!B280`, US dollars per DALY averted, and `Main CEA!B281`, DALYs averted per $1,000. Use `--watch 'Main CEA!B280:B281'` with `recalc.py`.

## Things to know

- For `B280` lower is better. The results are costs per DALY, not multiples of a benchmark.
- Everything about Pakistan is typed in. Changing the country in `B4` changes only a label.
- The model counts babies in two ways: babies in the hospitals reached (`B84`), and those who get more than 8 hours of skin-to-skin contact a day (`B91`).
- The template works out the discounted totals twice: with closed formulas under "Timing to scale and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree.
- Discounting is written as `(1 - rate)^years` throughout.
- Columns F and G of Main CEA hold reviewers' notes and replies.
- The `#DIV/0!` cells in `Main CEA!B230:B235` and `B287:B289` belong to an optional section on costs to governments that was left unfilled. The `#N/A` cells in `Data Standard inputs tools re` are calculators with no country filled in. No headline result reads any of them.
- The full name of the standard inputs tab has double spaces: `Data Standard inputs  tools  re`. Copy it exactly when you name it to a tool.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 1,083 of the 1,084 formulas exactly. The other one, in the hidden tab, keeps its stored value.
- `sources/` holds snapshots of 3 public spreadsheets this workbook cites: GiveWell's "Kangaroo Mother Care BOTEC" (cited for `Main CEA!B21`), a copy of GiveWell's 2017 model (cited for the DALYs per death) and an older Fortify Health model. **2 more are not public**, listed at the end of `sources/README.md`: an example named in `Key`, and a table of population growth rates linked in `Data Other data tables!K3`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
