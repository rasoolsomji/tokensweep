# Target: GiveWell, CEA of 2023 top-up grant - Evidence Action technical assistance to Liberia for syphilis screening and treatment (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1CzcdhfViB1dTDraOT5sFBMxWYV3gYbZ0EBH0tw75UyA
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This model estimates the cost-effectiveness of Evidence Action's support to Liberia's government for screening and treating syphilis in pregnancy, using dual HIV/syphilis tests. It covers a top-up for cost overruns in years 4 and 5 and an extension to year 6, and also the whole programme since 2021.
- GiveWell's page on [the April 2024 exit grant](https://www.givewell.org/research/grants/evidence-action-liberia-syphilis-screening-and-treatment-in-pregnancy-exit-grant-april-2024) links it. It extends GiveWell's original model of the programme, which is in `sources/` (folder `17ivGP0KAT`).

## Orientation

| Tab | Role |
|---|---|
| Results Top-up | Cost-effectiveness of the top-up and extension. Pulls benefits, Evidence Action's costs and Global Fund costs from the tabs below. |
| Results Overall | The same calculation for the whole programme. Also compares the cost with the original estimate. |
| Cost analysis (March 2024) | Budgeted against projected spending for years 4 and 5, the year 6 budget, and how much of each GiveWell should cover. `E24` (Evidence Action's full request) feeds Results Top-up; `E27` (the part of the request GiveWell would not cover) feeds Results Overall. |
| Costs (March 2024) | Programme costs by line and year, 2021 to 2030, for Evidence Action and the Global Fund. Feeds both results tabs. |
| Treatment effects | How often maternal syphilis leads to each bad outcome and how much treatment helps, before and after adjustments. Feeds Benefits. |
| Benefits | Women screened and treated with and without the programme, and outcomes averted, by year from 2021 to 2030. Feeds both results tabs and Costs (March 2024). |
| Assumptions | Inputs in three versions: pessimistic (B), best guess (C) and optimistic (D). The visible tabs read column C. |
| Benefits - pessimistic, Benefits - optimistic | Hidden, no units. Versions of Benefits built on columns B and D of Assumptions. Each feeds only the hidden costs tab of the same name. |
| Unanticipated costs | Hidden, no units. Another version of the costs tab with some different figures for 2023 to 2026. Nothing reads it. |
| Costs - pessimistic, Costs - optimistic | Hidden, no units. Versions of the costs tab for the other two scenarios, starting in 2020. Nothing reads them. |

The five hidden tabs contain formulas, but no visible tab reads them, so they were left out of the units.

**Output cells:** `Results Top-up!B39` and `Results Overall!B40`, cost-effectiveness in multiples of GiveDirectly's cash transfers. `Results Top-up!B35` and `Results Overall!B36` are the cost per life saved, where lives include miscarriages and stillbirths. Use `--watch 'Results Top-up!B39' 'Results Overall!B40' 'Results Top-up!B35' 'Results Overall!B36'` with `recalc.py`.

## Things to know

- The year columns are not the same in every tab. 2021 is column C in `Benefits` and column D in `Costs (March 2024)`.
- The programme's own years are not calendar years: year 4 is September 2023 to August 2024 (`Cost analysis (March 2024)`, row 4).
- In `Cost analysis (March 2024)`, the variance is budgeted minus projected spending, so an overrun is negative. Requests are negative too, and `Results Top-up!B3` turns the sign round.
- In the same tab, column I is a typed 0, 0.5 or 1 for whether each overrun could have been anticipated, and column L is the share of the year 6 budget to cover. The reasons are in the cell notes.
- In `Costs (March 2024)`, the lines for the first three years are built up from unit costs. For years 4 to 6 most lines are typed from Evidence Action's proposal, and some lines are a single typed subtotal. The totals for 2021 to 2023 (`D62:F62`) are typed from the proposal, as their note says. So a formula that changes at column G or I may do so because its source does.
- The tab gives totals without (rows 61 to 66) and with (rows 68 to 72) the money for a direct observation survey. Results Overall reads the first set.
- Results are in multiples of GiveDirectly's value, typed as 0.003355 units of value per dollar in both results tabs. The moral weights are typed in both tabs as well.
- `recalc.py` reproduces all 1,838 formulas. In 18 cells where the sheet stored exactly 0 it gets a tiny number such as 0.00000000003. That is rounding, not an error.
- `sources/` holds snapshots of six public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the estimate of what share of "stillbirths and miscarriages" are miscarriages (`Results Top-up!B17`, `Results Overall!B18`). It cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- One of the cited workbooks, GiveWell's model of cash transfers, is a target of its own (`givewell-support-givedirectly-cash`). An error inside it belongs there.
- Some inputs in `Assumptions` come from Liberian government data that column E says are not public. No source for them is available here.
