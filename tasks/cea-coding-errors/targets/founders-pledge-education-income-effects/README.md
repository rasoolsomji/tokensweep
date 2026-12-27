# Target: Founders Pledge, Income Effects of Education Interventions: Shared (November 2023)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1mB0AaJLfre0_kDOKMPaL17vs8izJI5-gZifFbeM0jb8
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The workbook averages published studies to estimate how much a person's later income rises for each standard deviation (SD) of extra learning. It covers studies from the United States and from low- and middle-income countries (LMICs), and is not about one programme.
- It is linked from [Education: Evidence and Recommendations](https://www.founderspledge.com/research/education-evidence-and-recommendations) (30 November 2023), which quotes the result as 19% per SD.
- The same page also links a second public version of this workbook: https://docs.google.com/spreadsheets/d/1n3UPqnYP669EpfyyG9aDB1vQI9aUr-MUEXDXwUI8ZCc. The model in `targets/founders-pledge-imagine-worldwide` cites that one, and a snapshot of it is in that target's `sources/1n3UPqnYP6`.

## Orientation

| Tab | Role |
|---|---|
| Effect sizes | The model. Rows 3 to 28: one row per study, grouped in five lines of evidence. Rows 30 to 40: the average for each line and the overall averages. |
| graph | Hidden. Repeats the names and results from Effect sizes in a slightly different order. No units: no visible tab reads it. |
| Preschool Effect Sizes Estimate | Income gains worked out from published figures for two preschool programmes. No tab reads it: the results are typed, rounded, into `Effect sizes!E15` (Perry) and `E18` (CCPC). |
| School Spending effect size est | Test score gain from school spending, averaged over three studies. Feeds `Effect sizes!C6`. |

**Output cells:** `Effect sizes!F37`, the simple average, in percent higher income per SD (19.2 means 19.2%). `Effect sizes!F39` is a weighted average and `Effect sizes!F40` leaves out the weakest studies. Use `--watch 'Effect sizes!F31:F40'` with `recalc.py`.

## Things to know

- Percentages in `Effect sizes` columns E and F are whole numbers (8 means 8%), while the two estimate tabs use fractions or percent formats.
- Column F divides the income gain by the test score gain, after undoing "fadeout": a loss of 25% of the learning for each year in column D. Column J explains how many years were assumed for each study.
- In rows 21 to 23 the result is typed directly from the study. In rows 26 to 28, a yearly effect on GDP growth is multiplied by 25 years.
- Chile takes two rows (10 and 11), one per age group, with one result in `F10`.
- `Effect sizes!B6` and `B10` are age ranges that the spreadsheet stored as dates (44730 is 18 June, shown as 6-18; 44725 is 13 June, shown as 6-13). Nothing reads them.
- The chart in the workbook is not in the snapshot.
- `recalc.py` reproduces all 103 formulas exactly.
- `sources/` is empty: the workbook cites papers, not public spreadsheets.
