# Target: IRD's ZM and mobile cash transfer programme in Sindh, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1wgOBAp8bNYdnbf_5Nz3mBNEY6JSjfYUPaOWXQinQMN4
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of two linked programmes run by IRD in Sindh, Pakistan, to raise infant vaccination rates: ZM, which includes SMS reminders, and mCCTs, small mobile cash transfers paid at vaccination visits. Linked from GiveWell's [report on SMS reminders for vaccination](https://www.givewell.org/international/technical/programs/sms-reminders-for-vaccination).
- GiveWell's 2021 model of the same programme is in `sources/1VGE6PqqxZ`.

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of CEA Main and LeverageFunging, with 25th and 75th percentile guesses beside it. Nothing reads it. |
| CEA Main | The model, for a cohort of 1,000 infants: vaccine efficacy, deaths averted, other benefits, costs and results. |
| LeverageFunging | Splits costs and benefits between ZM and mCCTs, then adjusts for what the government and Gavi would spend otherwise. Returns the final results to CEA Main. |
| Costs | Incentive costs, other programme costs, and vaccination costs to the government and Gavi. Feeds CEA Main, LeverageFunging and others. |
| Expenses projection vs actuals | IRD's 2021 budget against first-year spending. Stands alone. |
| Updates from IRD M&E and progra | Compares 2021 cost figures with 2022 and rolls over the budget. Reads Costs; nothing reads it. |
| Vaccine efficacy and deaths amo | Efficacy and past coverage of each vaccine, combined into one efficacy and one coverage rate. Feeds CEA Main and both effect size tabs. |
| Probability of death | Probability of death by cause and age group, narrowed to the share each vaccine targets. Feeds the efficacy tab and Deaths at older age groups. |
| Effect size - ZM | Effect of ZM on vaccination rates, by vaccine visit. Feeds CEA Main and LeverageFunging. |
| Parameter checks | Typed results of varying each parameter up and down in the 2021 model. Stands alone. |
| Effect size - mCCTs | Effect of the cash transfers, combined from four benchmarks (two trial arms, New Incentives, a University of Chicago study). Feeds CEA Main, LeverageFunging, Costs and Consumption benefits. |
| RFMF | Hidden, no units: room for more funding. Its first cell says it is out of date. No visible tab reads it. |
| Baseline vaccination coverage i | Vaccination rates expected without the programme, for all infants and for those enrolled in ZM. Feeds both effect size tabs. |
| Consumption benefits | Value of the cash itself to households, scaled from New Incentives. Feeds CEA Main. |
| Deaths before vaccine administe | Share of under-five deaths that occur before the age of vaccination. Feeds Probability of death. |
| Deaths at older age groups | Deaths averted from age 5 to 74. Feeds CEA Main. |
| Vaccine efficacy in order age g | Hidden, no units: older version of a weighting by age group. No visible tab reads it. |
| Development benefits | Value of later income gains, scaled from New Incentives. Feeds CEA Main. |
| Moral weights | Entered values for averting a death, by age group. Feeds CEA Main and two others. |
| Biomarkers | Adjustment for lower vaccine efficacy in Pakistan. Feeds CEA Main. |
| InclusionExclusion | Scored adjustments for benefits and harms not modelled, for this and five other programmes. |
| CEA Summary | Hidden, no units: summary of an older layout. Only RFMF reads it. |
| Partial vaccination | Hidden, no units: a partial vaccination adjustment. No tab reads it. |

**Output cells:** `CEA Main!C68`, cost-effectiveness of ZM and mCCTs together in multiples of GiveDirectly's cash transfers, and `CEA Main!C88`, cost per life saved. `CEA Main!C77` is the wider result that adds SMS reminders for perinatal health and other programmes on the ZM platform. Use `--watch 'CEA Main!C68' --watch 'CEA Main!C88' --watch 'CEA Main!C77'` with `recalc.py`.

## Things to know

- Column B is for districts with high vaccination coverage, which get ZM only. Column C is for districts with low coverage, which get ZM and mCCTs. Results that cover both groups sit in column C. In other places the same two groups are called "not high risk" and "high risk".
- The incentive in column B is set to zero on purpose (`CEA Main!B6`), so the cash transfer rows of that column come out as zero.
- Results are in multiples of the value per dollar typed in `CEA Main!B63:C63` (0.00335).
- `CEA Main!B58:C58` and `B71:C71` hold numbers fetched with `IMPORTRANGE` from another GiveWell sheet that is not public. The notes call them rough and not yet vetted. They feed `C77` but not `C68`.
- In `InclusionExclusion`, the model uses only the New Incentives block (rows 24 to 39, total in `M39`). A line at the top says these values have not been adapted to Pakistan. The blocks for AMF, deworming, SMC, HKI and cash feed nothing.
- In `Simple CEA` rows 47 to 52, the best guesses are formulas. Nearly all the percentile inputs and the cost-effectiveness at each are typed.
- Rows 61 to 93 of `Baseline vaccination coverage i` hold the 2021 model's coverage rates, for comparison only. The results do not read them.
- `Parameter checks` is based on the model as of 24 August 2021 (its last row says so), so its values are not expected to match the present model.
- The hidden tabs RFMF, Vaccine efficacy in order age g, CEA Summary and Partial vaccination hold 105 error cells (`#REF!`), from tabs that no longer exist. No visible tab reads them.
- `recalc.py` reproduces 1,865 of the 1,893 formulas exactly. The 24 that differ are all in the hidden tab RFMF, where Google exported an error and `recalc.py` works out a number. The other 4 are the `IMPORTRANGE` cells above, which keep their stored values.
- `sources/` holds snapshots of 16 public spreadsheets this workbook cites. **Four more are not public** or no longer exist: the sheet behind the `IMPORTRANGE` cells, the one used for `Parameter checks`, and two cited in the AMF and HKI blocks of `InclusionExclusion`. They are listed at the end of `sources/README.md`. A typed value whose row cites one of them cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
