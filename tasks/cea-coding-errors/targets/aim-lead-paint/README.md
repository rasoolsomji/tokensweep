# Target: Ambitious Impact, CEA - lead paint regulation (2020)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/15em-6D42SIxnR91fpG7w9mHLQKtS5WiQC0dTTnpt4B4
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that gets lead paint regulation introduced in an average country in Sub-Saharan Africa (SSA) without such rules. The benefits are better health and higher earnings; costs to the charity and to the government are both counted.
- It is linked from AIM's report "Lead paint regulation" (2020, https://zenodo.org/records/22127053). It is one of the publisher's older models, on a different template from those of 2023 and later.

## Orientation

| Tab | Role |
|---|---|
| Overview of workbook | Says what each tab is for. No calculations, no units. Read it first. |
| CEA | The model with uncertainty: a central, a lowest and a highest value for each input, a random draw between them (column E), a yearly timeline calculated from that draw (rows 37 to 50), and the results averaged over 1,000 draws (rows 52 to 61). |
| Uncertainty analysis | Row 2 holds the result of the current draw. Rows 3 to 1002 are 1,000 stored results, pasted as numbers. The last four rows give their mean, spread and 90% interval, which feed CEA. |
| Histogram | A chart. No cells, no units. |
| CEA point estimate | The same model run on the central values only. The overview calls it the easiest place to test a change. |
| CEA with counterfactuals | The point estimate again, less the good that the founders and donors would otherwise have done. |
| Paint market | How fast exposure to lead through paint grows each year (`B20`). Feeds the three CEA tabs. |
| DALYs | Pasted disease burden from lead in SSA, 1990 to 2017. Only 2017 (`I29`) is read, by the three CEA tabs. No formulas. |
| DALYs breakdown | The 2017 burden by cause, and the share that starts in childhood. Nothing reads it. |
| Other economic impacts | Costs of lead other than lost earnings, as a share of lost earnings (`B12`). Feeds the three CEA tabs. |
| Key | Colour key. No units. |

**Output cells:** `CEA point estimate!B59`, benefit-cost ratio, and `CEA point estimate!B60`, dollars per DALY-equivalent; the same two figures are `CEA with counterfactuals!B65:B66`. The headline figures with uncertainty are `CEA!B58:B61`. Use `--watch 'CEA point estimate!B59:B60' --watch 'CEA with counterfactuals!B65:B66'` with `recalc.py`.

## Things to know

- Higher is better for the benefit-cost ratio, lower is better for the cost per DALY-equivalent. The overview says all money is in international dollars.
- **`CEA!B53:B60` do not move when an input changes**, because they average stored results. `B61` moves only with the income per person and the moral weight it reads directly. Column E of the CEA tab uses `NORMINV(rand(), ...)`, which `recalc.py` does not support, so a change in column B, C or D stops there too. To test a formula of the CEA tab, set the value in column E itself and watch `Uncertainty analysis!F2`.
- The three CEA tabs share a layout, and each has its own typed copy of the inputs. The rows of CEA and CEA point estimate line up down to row 50. CEA with counterfactuals has four more input rows (5 to 8) and two more timeline rows (44 and 45).
- The stored random draw in column E is from the moment of export. It is not the draw behind any of the 1,000 stored results, and it is not meant to equal column B.
- The timeline runs to column BU (year 72), but stops counting after the time horizon plus the delay. The first cell after the end shows `-` and the rest of the year row shows `#VALUE!`. The rows below test for a number first, so the error goes no further.
- The country is an average: population is that of SSA divided by 46, and paint sales are those of Africa divided by 54.
- `recalc.py` reproduces 3,223 of the 3,248 formulas exactly. The other 25 are the random draws and keep their stored values.
- The units of `Uncertainty analysis` between rows 92 and 991 hold only stored results. There is nothing in them to check but whether the numbers in a row fit together.
- `sources/` holds snapshots of the three public spreadsheets this workbook cites. No cited spreadsheet is missing.
