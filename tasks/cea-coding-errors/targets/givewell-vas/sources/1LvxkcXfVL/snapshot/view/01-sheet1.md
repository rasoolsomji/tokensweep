# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Using data from this analysis:" | B="GiveWell, Probability of death by month in DHS data (Nov 2023)"
[3] A="Age window" | B="Observed probability of death in given time period (average across sub-Saharan Africa and South Asia)" | C="Proportion of all under 1 deaths occuring in given time period (average across sub-Saharan Africa and South Asia)" | D="Age bracket"
[4] A="1st month (0-27 days)" | D="0 month olds"
    B:C  entered values: B=0.03225288051, C=0.5430672008  fmt 0.0000
[5] A="2nd month (28-59 days)" | D="1-5 month olds"
    B:C  entered values: B=0.003983741022, C=0.06707739127  fmt 0.0000
[6] A="3rd month (60-90 days)" | D="1-5 month olds"
    B:C  entered values: B=0.003272885775, C=0.05510816052  fmt 0.0000
[7] A="4th month (91-120 days)" | D="1-5 month olds"
    B:C  entered values: B=0.003124160351, C=0.05260395319  fmt 0.0000
[8] A="5th month (121-151 days)" | D="1-5 month olds"
    B:C  entered values: B=0.002160262291, C=0.03637404092  fmt 0.0000
[9] A="6th month (152-181 days)" | D="1-5 month olds"
    B:C  entered values: B=0.001858494065, C=0.03129293116  fmt 0.0000
[10] A="7th month (182-212 days)" | D="6-12 month olds"
    B:C  entered values: B=0.002741442061, C=0.04615982332  fmt 0.0000
[11] A="8th month (213-242 days)" | D="6-12 month olds"
    B:C  entered values: B=0.002168625375, C=0.03651485676  fmt 0.0000
[12] A="9th month (243-272 days)" | D="6-12 month olds"
    B:C  entered values: B=0.002311225393, C=0.03891592579  fmt 0.0000
[13] A="10th month (273-303 days)" | D="6-12 month olds"
    B:C  entered values: B=0.002555062321, C=0.04302160058  fmt 0.0000
[14] A="11th month (304-333 days)" | D="6-12 month olds"
    B:C  entered values: B=0.001321397255, C=0.02224940834  fmt 0.0000
[15] A="12th month (334-364 days)" | D="6-12 month olds"
    B:C  entered values: B=0.001640043545, C=0.02761470737  fmt 0.0000
[17] A="Proportion of post-neonatal (1-11-month-olds) mortalities that are among 1-5-month-olds"
    B  =SUM(C5:C9)/SUM(C5:C15)   <- as written in B17  fmt 0%
        values: B=0.5306173632
```
