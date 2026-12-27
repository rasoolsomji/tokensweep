# Target: Ambitious Impact, CEA: Imports to Meet UK Welfare Standards (2022)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/14_cmI93PBqhKQGPHicLRWLX7b_lo2HxuxhDFuCbe894
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates how many animals would live under better conditions if the United Kingdom required imported animal products to meet its own welfare standards, and how much a campaign for that costs. It turns tonnes imported into animals, and animals into years of life.
- It is linked from AIM's report "Ban low-welfare imports" (October 2022, https://zenodo.org/records/22160617). The import data are for 2020.

## Orientation

| Tab | Role |
|---|---|
| Main - Key Outputs | Results for four scenarios, the share of each species, the campaign's cost and the cost-effectiveness, with corporate campaigns for comparison. |
| Main - Effectiveness | The main calculation. Columns A to D hold conversion factors, weights, lifespans and the probability of success; columns F to J turn imports into animal-years, one column per scenario. |
| Main - Cost | Cost of one campaign, averaged from the budgets of two charities, and the published estimate for corporate campaigns. |
| Intermediate - Fish Biology | Average weight and age of farmed fish, from the three commercially farmed species. Feeds Main - Effectiveness. |
| Intermediate - Import Numbers | Tonnes imported per product and scenario, scaled to a government or industry total where one was found. Feeds Main - Effectiveness. |
| Intermediate - FAO Aggregate | Import totals pasted from the author's R script. Typed again into Import Numbers. No formulas. |
| Data - FAO | Pasted trade data from the UN Food and Agriculture Organization, by product and partner country. No formulas, and nothing reads it. |
| Data - Fish | Finfish imports by country in 2020, with typed 1 or 0 flags for "Worse than UK?" and "Not EU, Australia, NZ?". Totals in row 53 feed Main - Effectiveness. |
| Data - API | Animal Protection Index grade (A to G) and income per person by country. Feeds Data - Fish. |
| Data - API Predicted | Grades predicted from income for countries without one, and an average grade for the European Union. Feeds Data - Fish. |

**Output cells:** `Main - Key Outputs!C24:F24`, animal-years improved per year per pound, for the four scenarios. Use `--watch 'Main - Key Outputs!C24:F24'` with `recalc.py`.

## Things to know

- Higher is better. An animal-year is one animal living for one year; it is not weighted by species or by how much the animal's life improves.
- **The results leave out fish.** Fish are calculated in Main - Effectiveness, on lines of their own (rows 78, 86 and 91), but Key Outputs reads the lines for other animals (rows 85 and 90).
- The scenarios are: 1, all countries; 2, countries with a lower welfare grade than the UK; 3, countries without a trade agreement (not the EU, Australia or New Zealand); 4, both 2 and 3. They are columns C to F in Key Outputs, G to J in Main - Effectiveness, B to E and I to L in Import Numbers, and E to H in row 53 of Data - Fish.
- Main - Effectiveness has two unrelated blocks side by side. A row number does not link the label in column A to the figures in columns F to J.
- The results are the gain in expectation: animal-years if the campaign succeeds, times the change in the probability of success (`Main - Effectiveness!B77`), not the probability itself.
- Columns B to E of Import Numbers were copied by hand from the FAO Aggregate tab, as a note in `B18` says. The R script that made them is not in the workbook.
- The grades in Data - Fish are for information. The totals use the typed flags in columns D and E, so changing a grade changes no result.
- `COLUMN(INDIRECT(B2&"1"))` in the two API tabs turns a grade into a number: A is 1, G is 7.
- Costs are in pounds. The exchange rate is typed in `Main - Cost!B4`.
- `recalc.py` reproduces 703 of the 704 formulas exactly. The other one is a `MODE` in `Data - API Predicted!I43`; it keeps its stored value, and no result uses it.
- `sources/` holds no spreadsheets: the workbook cites none.
