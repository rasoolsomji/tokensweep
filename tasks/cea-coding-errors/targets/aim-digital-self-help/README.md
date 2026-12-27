# Target: Ambitious Impact, "Treating depression with guided digital self-help programs", S5 CEA (2025)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1_2cLjvu-qJp2r9Hpj4HLWd4XcoV-_INdXlr_yQ_HReg
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost per DALY averted and per WELLBY gained of a new charity offering guided digital self-help for depression in eleven countries, reaching 100,000 people a year at scale. Most inputs come from Kaya Guides, a charity running such a programme in India, and from trials of the WHO's Step-by-Step programme.
- It is linked from Ambitious Impact's report "Treating depression with guided digital self-help programs" (https://zenodo.org/records/18311110).

## Orientation

| Tab | Role |
|---|---|
| Guidance (hidden) | How to use the model. No calculations, no units. |
| Assumptions & Guidance | Discount rates, conversion factors to 2023 US dollars and other values shared by Ambitious Impact's models, then a list of data sources. No formulas. Feeds Costs and Effects. |
| Results | The results. Copies total costs from Costs and total benefits from Effects, applies Tractability & Counterfactuals, and divides. |
| Reach | People recruited per year at scale, sessions and calls completed. Feeds Costs and Effects. |
| Tractability & Counterfactuals | Chance of success, years to scale, chance the change happens anyway. Feeds Results, Costs and Effects. |
| Costs | Fixed costs (staff, engineering, programme development) and variable costs (guides, supervisors, calls, recruitment). Mostly Kaya Guides' figures for India, scaled to other countries with Cost Conversions. |
| Effects | Effect per person by two methods, household spillovers, discounting, and total impact per year. |
| Effects WHO Step-by-Step | Method 1: converts PHQ-9 scores in each trial to disability weights and pools the trials. Feeds Effects. |
| Conversion DW PHQ-9 | Lookup from PHQ-9 score to disability weight, built on GBD Weights 2023. Feeds Effects WHO Step-by-Step. |
| Effects in SDs WHO Step-by-Step | Method 2: trial effects in standard deviations, with a weight for each study. Feeds Effects. |
| Attrition Rates Discount from R | Session completion and attrition in the trials. Feeds Reach, Effects and Adjustments Based on Kaya Guide. |
| Adjustments Based on Kaya Guide | Discount for lower completion in Kaya Guides' programme than in the trials. Feeds Effects. |
| Cost Conversions | Ratio of each country's salaries and price level to India's, partly imported from other workbooks. Feeds Costs. |
| HLI data on Kaya Guides | Table of trial data with one row per outcome and follow-up. Feeds the three trial tabs above. |
| Duration (hidden) | Notes on how long effects last. No formulas, no units. |
| Results Table, Results Table 2 (hidden) | Tables laid out for the report. Read by no other tab. No units. |
| GBD Weights 2023 | Pasted disability weights. No formulas. |
| ControlGroup, Costing (Joel Attempt 1), Effects (Joel Nov 14) (hidden) | Earlier attempts. Read by no visible tab. No units. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |

**Output cells:** `Results!F17:Q17`, US dollars per DALY averted (average of Methods 1 and 2), and `Results!F20:Q20`, US dollars per WELLBY. Column F is the average of the eleven countries in G to Q. Rows 15, 16, 18 and 19 give the two methods separately. Use `--watch 'Results!F17:Q17' 'Results!F20:Q20'` with `recalc.py`.

## Things to know

- Lower is better: the results are costs per unit of benefit in 2023 US dollars, not multiples of a benchmark. The report compares them with a bar of $220 per DALY.
- Method 1 goes from PHQ-9 scores to DALYs and then to WELLBYs; Method 2 goes from standard deviations to WELLBYs and then to DALYs. Both use 3.82 WELLBYs per DALY, typed inside the formulas. The note on `Results!A6` calls the average of the two the authors' best guess.
- Column F holds either the average of the countries or a value shared by all of them. A dash (`-`) in the country columns marks the shared values.
- Discounting is written as `(1 - rate)^years` throughout, as the descriptions in column B say.
- `Cost Conversions` rows 2, 5 and 9 use `IMPORTRANGE`, a Google-only function. The export keeps only the stored results, and you cannot check what the other workbooks returned. China, Tajikistan and Malaysia show `#N/A` in rows 2 and 5; the note on `Cost Conversions!A4` explains that these three use price levels (row 10) instead. `Cost Conversions!E3` is a second result of the import in `E2`, not a typed number.
- `recalc.py` reproduces 2,981 of the 3,015 formulas exactly. The other 34 are the 33 imports above and one cell in the hidden `OLD 2023 CEA` tab, and keep their stored values.
- `sources/` holds a snapshot of one public spreadsheet this workbook cites, a table of years of life lost per death. Kaya Guides' public cost-effectiveness analysis is also public but was left out, because it holds data on single study participants. **Four more are not public**, listed at the end of `sources/README.md`. They include Ambitious Impact's costing spreadsheet (behind `Costs!F16` and `Cost Conversions`) and the "Kaya Public CEA" linked in column D of `Costs`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
