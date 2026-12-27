# Target: MiracleFeet Jan 2023 Grant (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1gGsv0m_jpxNgi7XS_ttPMH5vAm9bqe6HXovvQTgUpEU
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a five-year grant to MiracleFeet, which supports treatment of children born with clubfoot, in the Philippines, Chad and Côte d'Ivoire. It counts less disability and higher income in adulthood.
- GiveWell's page on the grant links it: https://www.givewell.org/research/grants/miraclefeet-clubfoot-treatment-january-2023

## Orientation

Tab names are cut to 31 characters in the export.

| Tab | Role |
|---|---|
| Simple CEA | Short version of the grant-period result, with rounded inputs and a rough low and high case. |
| Cost-effectiveness analysis (CE | The main model. Columns B to E are the whole grant period (three countries, then the total). F to I are the best guess at scale, J to L an optimistic case and M to O a pessimistic case. R is a two-country total. |
| No leveraging_Cost-effectivenes | Copy of the main model with government costs set to 0% in columns B to E (row 10). Row 198 feeds the leverage factor in Simple CEA. |
| No funging_Cost-effectiveness a | Copy of the main model in which, in columns B to D, nobody else would have paid (rows 133 to 135). Row 198 feeds the funging factor in Simple CEA. |
| Sensitivity Analyses - counterf | Copy of the grant-period columns with 20% of children assumed to be treated anyway (row 18). Row 199 compares it with the main model. |
| Sensitivity Analyses - intraorg | Copy of the grant-period columns without the lower cost-effectiveness of a smaller programme (row 160). Rows 202 and 203 compare it with the main model. |
| Children treated by country | MiracleFeet's targets and budgets by country and year, with overhead added. Gives the main model and its copies their costs and numbers of children. |
| Initial Correction | Share of cases corrected at first, from MiracleFeet's monitoring data. |
| Treatment of neglected cases | Value of also treating children of walking age, as a share of the value of treating infants. |
| Intraorg funging adjustment - P | For the Philippines: how much of the budget MiracleFeet would fund anyway, and how cost-effective that smaller programme would be. |
| Intraorg funging - Whole portfo | The model repeated for each country MiracleFeet works in: financial year 2023 in columns A to AM, 2023 to 2028 in AO to CQ. Pasted budgets are to the right, from CS. Other tabs read only `C5`, the weighted average for 2023. |
| Room for more funding (RFMF) | Three blocks side by side: budgets by country (B to H), the cost per child needed to reach 8, 10 and 12 times cash (J to M), and the countries that meet it (O to X). Nothing reads it. |
| Historical growth of other prog | Compares planned growth in patients with past growth in similar countries. Nothing reads it. |
| Alternative Disability Weights | Compares the disability weights used with those of a published study. Nothing reads it. |

**Output cells:** `Cost-effectiveness analysis (CE!E191` is the headline: the three countries over the grant period, in multiples of GiveDirectly's cash transfers. `B191:D191` gives each country, `I191` the three countries at scale and `R191` the two-country total. `Simple CEA!B22` is the short version. `Room for more funding (RFMF)!P10:R10` is a separate result, in US dollars. Use `--watch 'Cost-effectiveness analysis (CE!B191:O191' --watch 'Simple CEA!B22'` with `recalc.py`.

## Things to know

- Results are divided by 0.00335 units of value per dollar (row 73 of the main model).
- The countries and cases have their own typed inputs, so a change in columns B to D does not reach F to O.
- The copies of the main model do not read its inputs; each has its own typed values. Rows in the two sensitivity tabs are one lower down than in the main model (row 17 there is row 18 here).
- The total columns E and I are built differently. In the main model many rows are blank there and the totals add up the countries; the copies work the calculation through in column E, and the two "No" tabs also in column I.
- The two "No" tabs say "Changes in red". The snapshot does not show colours; the changed rows are those named in the table above.
- 28 cells show `#VALUE!`, all in column I of the two "No" tabs, from row 139 down. No other tab reads them.
- In Simple CEA, `B7` and `B11` are typed round numbers, and rows 2, 4 and 8 are rounded. The note on `B22` says it therefore differs a little from the main model.
- In Room for more funding, `K7:M7` were adjusted by hand until row 5 reached the threshold, and the four countries in column O were listed by hand, according to the notes there.
- Many inputs are marked "Subjective guess" or "Assumption" in the Source column (P) of the main model.
- `recalc.py` reproduces all 12,950 formulas exactly.
- `sources/` holds snapshots of the three public spreadsheets this workbook cites.
