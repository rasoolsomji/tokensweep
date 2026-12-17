# Negative and offsetting effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Sources"
[4] A="Title" | B="Archive link"
[5] A="RI Hotline Responses, unpublished"
[6] A="New Incentives, Vaccinations Dashboard, Comparison Between Periods, misc" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Vaccinations_Dashboard_Comparison_Between_Periods_misc.pdf"
[7] A="Data on discontent from auditors interviews"
[9] A="Beneficiaries responses to auditors as of June 5, 2020" | C="RI Hotline Responses, unpublished"
    B  entered values: B=722
[10] A="Beneficiaries responses to auditor mentioning long waiting time or not being served, as of June 5, 2020" | C="RI Hotline Responses, unpublished"
    B  entered values: B=28
[11] A="% beneficiaries responses to auditor mentioning long wait times or not being served, as of June 5, 2020" | C="Calc"
    B  =B10/B9   <- as written in B11  fmt 0%
        values: B=0.03878116343
[13] A="Caregivers served as of June 3, 2020 (using enrollments as a proxy)" | C="New Incentives, Vaccinations Dashboard, Comparison Between Periods, misc"
    B  entered values: B=227670  fmt #,##0
[14] A="% of caregivers included in the auditors survey data" | C="Calc"
    B  =B9/B13   <- as written in B14  fmt 0.0%
        values: B=0.003171256643
```
