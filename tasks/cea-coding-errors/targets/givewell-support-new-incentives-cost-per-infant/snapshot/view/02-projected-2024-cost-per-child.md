# Projected 2024 cost per child

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Note: In May 2024, we updated our cost-effectiveness analysis for New Incentives' program to use a projected cost per child rather than a cost per child calculated solely from previous years of program data. We did this because New Incentives is making some changes to its program in 2024 that we expect to affect its cost per child and using previous data would not take these changes into account. …"
[4] B="Cost per child in most recent program year (2023)" | D="Notes/sources"
[5] B="Total incentives available to caregivers across the routine immunization schedule (naira)" | D="As of August 2023, New Incentives offered 1,000 naira at each of the six vaccination visits in the routine immunization schedule."
    C  entered values: C=6000  fmt #,##0
[6] B="Cost per child in 2023 (not adjusted for repeat enrollments)" | D="See calculation on '2020-2023 per-year analysis' tab."
    C  ='2020-2023 per-year analysis'!E17   <- as written in C6  fmt "$"#,##0.00
        values: C=15.40923757
[8] B="Assumptions for 2024 projected cost per child" | D="Notes"
[9] B="Additional program costs"
[10] B="Monthly stipend for government-employed clinic staff (naira)" | D="New Incentives assumes this would amount to an additional cost of 10,000 naira per clinic per month, assuming 2 clinic staff members at each clinic. Source for this estimate: https://files.givewell.org/files/DWDA%202009/NewIncentives/New%20Incentives_Proposal_for_Program_Additions_to_Increase_Coverage_Rates.pdf, p. 1."
    C  entered values: C=5000  fmt #,##0
[11] B="Additional incentive offered to caregivers for completion of the full routine immunization schedule (naira)" | D="New Incentives estimates 80% of caregivers will be eligible for this additional incentive. Source for this estimate: https://files.givewell.org/files/DWDA%202009/NewIncentives/New%20Incentives_Proposal_for_Program_Additions_to_Increase_Coverage_Rates.pdf, p. 1."
    C  entered values: C=5000  fmt #,##0
[12] B="Total incentives available to caregivers across the routine immunization schedule (naira)"
    C  =C5+C11   <- as written in C12  fmt #,##0
        values: C=11000
[14] B="Foreign exchange rate assumption"
[15] B="Average exchange rate New Incentives received in 2023 (naira per USD)" | D="Comment from New Incentives, June 14 2024 (unpublished)"
    C  entered values: C=879.586  fmt #,##0.00;(#,##0.00)
[16] B="Exchange rate New Incentives projects receiving in 2024 (naira per USD)" | D="This was New Incentives' best guess as of February 2024. The real foreign exchange rate is likely to fluctuate. Source: New Incentives, Summary of Funding Gap Estimates (unpublished)"
    C  entered values: C=1250  fmt #,##0
[18] B="2024 cost per child projection"
[19] B="New Incentives' estimated cost per child in 2024 (not adjusted for repeat enrollments)" | D="New Incentives, Summary of Funding Gap Estimates (unpublished)"
    C  entered values: C=16.26  fmt "$"#,##0.00
[20] B="Adjustment for repeat enrollments in 2023" | D="See calculation on '2020-2023 per-year analysis' tab."
    C  ='2020-2023 per-year analysis'!E11   <- as written in C20  fmt 0.00%
        values: C=0.1072111111
[21] B="Projected 2024 cost per child, adjusted for repeat enrollments" | D="Calculation"
    C  =C19/(1-C20)   <- as written in C21  fmt "$"#,##0.00
        values: C=18.21259225
```
