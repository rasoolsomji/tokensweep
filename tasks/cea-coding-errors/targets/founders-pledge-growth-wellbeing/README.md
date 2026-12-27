# Target: Founders Pledge, Easterlin Income Doubling Calculation (August 2024)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1aDUPvizGsgT6rLtIf8RkT8LNTmZyXjlXa7Kddc-UeWM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The workbook turns published regression results on economic growth and happiness into life satisfaction points per doubling of income, compares them with GiveDirectly's cash transfers, and works out what one percentage point of extra growth for 40 years would be worth in a country of Ethiopia's size.
- It is linked from [Does economic growth improve well-being?](https://www.founderspledge.com/research/does-economic-growth-improve-well-being) (20 August 2024), which quotes the result as about 10 billion US dollars.

## Orientation

| Tab | Role |
|---|---|
| Easterlin Regressions | Life satisfaction points per income doubling, from regression coefficients. Rows 3 to 5 are the main case and feed Impacts at the country level. Rows 7 to 36 are alternative specifications, readings from two published graphs, and a check of a sentence in the paper; nothing reads them. |
| HLI Guesstimate | Life satisfaction effect of a cash transfer averaged over a household, after the Happier Lives Institute's method. Feeds Impacts at the country level. |
| Impacts at the country level | Compares the two, then adds up 40 years of discounted extra income (rows 16 to 55, one row per year) for a whole population. |

**Output cells:** `Impacts at the country level!B59`, the spending on StrongMinds, in US dollars, that would give the same benefit as the extra growth. `Impacts at the country level!B57:B58` lead up to it (ln units per person, income doublings for the population). `Easterlin Regressions!B5:C5` are the points per income doubling that the page quotes. Use `--watch 'Impacts at the country level!B57:B59'` with `recalc.py`.

## Things to know

- "LS" stands for life satisfaction, counted in points. The page describes the Cantril Ladder as a "best possible life" score.
- The growth rates compared, 3% against 2%, are typed inside the formulas (`1.03/1.02`).
- `Impacts at the country level!B5` is one multiple of GiveDirectly for both StrongMinds and the Against Malaria Foundation (AMF). `B6` is typed as one over the value per dollar in GiveWell's model.
- The page's second footnote explains the 40-year calculation step by step, including the 8-year delay.
- `recalc.py` reproduces 119 of the 120 formulas exactly. The other, `Easterlin Regressions!D36`, differs only because its stored value (about 1.5e21) was rounded in the export. This is harmless.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites, version 3 of GiveWell's 2022 cost-effectiveness analysis.
