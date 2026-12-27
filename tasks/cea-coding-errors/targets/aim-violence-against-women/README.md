# Target: Ambitious Impact, VAWG CEA (January 2023)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1KFi1YrBzwXIgcs-Q_epufZKOWV2LgJ5PcrtBT0GyZHQ
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of community programmes that reduce violence against women and girls (VAWG) by changing social norms, in the style of SASA! in Uganda. It turns a year free from intimate partner violence (IPV) into health and income gains. No single country is modelled; the trials are from Uganda, Rwanda, Ghana and the Democratic Republic of the Congo.
- It is linked from the Founders Pledge report on violence against women and girls (August 2024, https://www.founderspledge.com/research/violence-against-women-and-girls). The Introduction says it was last updated on 6 January 2023.

## Orientation

| Tab | Role |
|---|---|
| Introduction | Purpose, date and colour key. No calculations, no units. It mentions a summary sheet and a page for each intervention; this workbook has one intervention and no summary. |
| CEA | The model. Rows 3 to 31 give the result for one participant, rows 35 to 53 the same as a programme that grows over 40 years, rows 59 to 67 unwanted pregnancies avoided. |
| Health effects | DALYs lost per year of violence (`B12`), a weighted average of three methods. Feeds CEA. |
| Economic impacts | Income lost per year of violence, converted to DALYs (`B5`). Feeds CEA. |
| Calculations | Average cost per participant (`A6`) and average yearly reduction in violence (`B17`) from published studies. Feeds CEA. |

**Output cells:** `CEA!B53`, dollars per DALY averted by the growing programme, and `CEA!B30`, dollars per DALY for one participant. Use `--watch 'CEA!B53' --watch 'CEA!B30'` with `recalc.py`.

## Things to know

- **Reductions are negative numbers.** The fall in violence is entered as a negative percentage, so `CEA!B12:B31` and `B64:B67` are negative. `B30` reads -421, meaning 421 dollars per DALY averted. The timeline takes absolute values, so `B53` is positive. For both, closer to zero is better.
- `B53` counts health only. `B30` also counts the income gain, so a change in Economic impacts moves `B30` and not `B53`.
- In the timeline, the DALYs of a year come from the people reached in the year before, and the later effect from the year before that. A remark in `A55` says the delay and the discount rate are why this result is higher.
- In Calculations the cost per participant is in column A, with its source in column B. In the table below, column A is the change over the whole study and column B the change per year.
- Rows 69 to 76 of CEA are headed "OTHER DATA NOT USED".
- In Health effects, `E24` records a change the author made to method 1, and `E23` an open question about the same figure.
- `AVERAGE.WEIGHTED` in `Health effects!B12` exists only in Google Sheets. `recalc.py` handles it.
- `recalc.py` reproduces all 445 formulas exactly.
- `sources/` holds no spreadsheets: the workbook cites papers and a document, but no public sheet.
