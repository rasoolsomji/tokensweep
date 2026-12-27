# Target: Ambitious Impact, CEA alcohol - taxation (2020)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1McM8tcNOnYwcHshBtrb4WSfyc2AvroWxRoz05OOF_Uw
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that gets the excise tax on alcohol raised by half in an average country in Sub-Saharan Africa (SSA). A higher price lowers drinking, which improves health and lowers the economic cost of alcohol.
- It is linked from AIM's report "Alcohol regulation" (2020, https://zenodo.org/records/22127021). It is one of the publisher's older models, on the same template as `aim-lead-paint`.

## Orientation

| Tab | Role |
|---|---|
| Overview of workbook | Says what each tab is for. No calculations, no units. Read it first. |
| CEA | The model with uncertainty: a central, a lowest and a highest value for each input, a random draw between them (column E), a yearly timeline calculated from that draw (rows 38 to 43), and two blocks of results. Rows 46 to 54 come from the current draw; rows 57 to 65 come from the stored results in Uncertainty analysis. |
| Uncertainty analysis | 1,000 stored results, pasted as numbers. The last four rows give their mean, spread and 90% interval, which feed CEA. |
| Histogram | A chart. No cells, no units. |
| CEA point estimate | The same model run on the central values only. The overview calls it the easiest place to test a change. |
| CEA with counterfactuals | The point estimate again, less the good that the founders and donors would otherwise have done. |
| DALYs | Disease burden from alcohol in SSA in 2017 by cause, its total (`I48`), and the share that would be averted right away or later (`D50:D51`). Feeds CEA and the point estimate. |
| Economic impacts | Published estimates of the economic cost of alcohol as a share of GDP (`B52`), and the share felt now or later (`B53:B54`). Feeds the three CEA tabs. |
| Africa excise taxes | Excise tax rates on beer, wine and spirits in 17 African countries; the average (`E20`) feeds the three CEA tabs. |
| Alcohol taxes | Pasted World Health Organization data on excise duty by country and year. No formulas, and nothing reads it. |
| Key | Colour key. No units. |

**Output cells:** `CEA point estimate!B51`, benefit-cost ratio, and `CEA point estimate!B52`, dollars per DALY-equivalent; the same two figures are `CEA with counterfactuals!B57:B58`. The headline figures with uncertainty are `CEA!B62:B65`. Use `--watch 'CEA point estimate!B51:B52' --watch 'CEA with counterfactuals!B57:B58'` with `recalc.py`.

## Things to know

- Higher is better for the benefit-cost ratio, lower is better for the cost per DALY-equivalent. The overview says all money is in international dollars. A note on `CEA with counterfactuals!B57` says that the report uses the uncertainty analysis, not the point estimate.
- **`CEA!B57:B64` do not move when an input changes**, because they summarise stored results. `B65` moves only with the income per person and the moral weight it reads directly. Column E of the CEA tab uses `NORMINV(rand(), ...)`, which `recalc.py` does not support, so a change in column B, C or D stops there too. To test a formula of the CEA tab, set the value in column E itself and watch `CEA!B51`.
- The random draw in column E is from the moment of export, and is not meant to equal column B. The results in `CEA!B46:B54` follow from it.
- The three CEA tabs share a layout, and each has its own typed copy of the inputs. The rows of CEA and CEA point estimate line up down to row 51. CEA with counterfactuals has four more input rows (5 to 8) and two more timeline rows (45 and 46).
- The timeline runs to column BN (year 65), but stops counting after the time horizon plus the delay. The first cell after the end shows `-` and the rest of the year row shows `#VALUE!`. The rows below test for a number first, so the error goes no further.
- In Africa excise taxes and Economic impacts the figures are in percent, not fractions: 10 means 10%. The CEA tabs divide by 100, or `B52` does.
- The country is an average: its population is that of SSA divided by 46.
- `recalc.py` reproduces 1,560 of the 1,584 formulas exactly. The other 24 are the random draws and keep their stored values.
- Eleven of the units hold only the stored results of Uncertainty analysis, and there is little in them to check.
- `sources/` holds snapshots of the three public spreadsheets this workbook cites. No cited spreadsheet is missing.
