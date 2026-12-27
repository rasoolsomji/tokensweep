# Target: Ambitious Impact, Tobacco taxation CEA (2022)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1i1wTJgeXiqvJF_OuYcZtMrCUlh_UHJu7a5BpDi56Npc
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that gets the excise tax on tobacco raised, in Mongolia or in Lebanon. A higher price lowers smoking, which improves health and lowers the economic cost of tobacco.
- It is linked from AIM's report "Tobacco Taxation" (January 2022, https://zenodo.org/records/22142572). Its layout is shared with `aim-road-safety`.

## Orientation

| Tab | Role |
|---|---|
| Notes | A date (7 May 2024) and one note by the publisher, given below. |
| CEA - Mongolia (50% tax increas | Mongolia, with the tax rate raised by half. Inputs in rows 3 to 29, a 50-year timeline in rows 32 to 37, results from row 40. |
| CEA - Mongolia (75% tax) | Mongolia, with the tax rate raised to 75%. |
| CEA - Lebanon (50% tax increase | Lebanon, with the tax rate raised by half. |
| CEA - Lebanon (75% tax) | Lebanon, with the tax rate raised to 75%. |
| Calculations | The probability of success (`C8`), a weighted average of three past programmes. Feeds all four CEA tabs. |
| Future growth rates | Pasted growth rates from the International Monetary Fund, 1980 to 2026, with the 2023 to 2026 average in column A. The Mongolia tabs look up their country in it. |

**Output cells:** dollars per DALY averted, for the charity's cost alone and then with the government's cost: `B57:B58` in the two 50% tabs, `B56:B57` in the two 75% tabs. With `recalc.py` use `--watch 'CEA - Mongolia (50% tax increas!B57:B58' --watch 'CEA - Mongolia (75% tax)!B56:B57' --watch 'CEA - Lebanon (50% tax increase!B57:B58' --watch 'CEA - Lebanon (75% tax)!B56:B57'`.

## Things to know

- Lower is better for the cost per DALY, higher is better for the benefit-cost ratios further down (`B62:B63`, or `B61:B62` in the 75% tabs). The cost per DALY counts health only; the economic benefit enters the ratios.
- **The publisher has already noted one error in the Notes tab:** the model "does not discount for the delay between the intervention date and the health effect", which "would reduce the estimate cost effectiveness of this intervention by a small amount".
- "50%" and "75%" are different kinds of number. In the 50% tabs the tax rate itself goes up by half (`B17`). In the 75% tabs the target is a tax rate of 75%, typed as 1.75 inside `B17`. Those tabs have no row for the increase, so from row 17 on they sit one row higher than the 50% tabs.
- `CORRECTED – cell was:` in column G, with a formula in column H, records an earlier version of the price increase. Nothing reads column H.
- The four CEA tabs each have their own typed inputs. Lebanon's growth rate is typed, because the International Monetary Fund table has no forecast for it.
- Some cell notes mention alcohol, or tabs called "Uncertainty analysis" and "CEA point estimate". They were carried over from an earlier model; this workbook has no such tabs.
- The government's costs and all benefits are discounted at the discount rate plus the yearly chance that the law would have passed anyway (`B10+B11`). The charity's own costs are discounted at `B10` only.
- Three averages in Future growth rates (Lebanon, Syria and Venezuela) show `#DIV/0!`, because those countries have no forecast. No result reads them.
- `recalc.py` reproduces all 1,137 formulas exactly.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites. No cited spreadsheet is missing.
