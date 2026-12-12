# Additional calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Notes"
[2] A="Weight on measles and diarrhea mortality" [note] | C="We use these weights in our external validity adjustment for VAS programs, to estimate vitamin A susceptible mortality. See this spreadsheet and this section of our review of Helen Keller International for more details."
    B  entered values: B=0.85  fmt 0%
[3] A="Weight on all infectious diseases" [note] | C="We use these weights in our external validity adjustment for VAS programs, to estimate vitamin A susceptible mortality. See this spreadsheet and this section of our review of Helen Keller International for more details."
    B  entered values: B=0.15  fmt 0%
[4] A="Proportion of 6- to 59-month-old mortalities that occur in children aged 6- to 11-months, measles and diarrrhea"
    B  =sum('Mortalities by age group, SSA'!B9:C9)/sum('Mortalities by age group, SSA'!B11:C11)   <- as written in B4  fmt 0%
        values: B=0.3244756592
[5] A="Proportion of 6- to 59-month-old mortalities that occur in children aged 6- to 11-months, all infectious diseases"
    B  ='Mortalities by age group, SSA'!G9/'Mortalities by age group, SSA'!G11   <- as written in B5  fmt 0%
        values: B=0.3085252628
[6] A="Weighted average, vitamin A susceptible mortality"
    B  =AVERAGE.WEIGHTED(B4:B5,B2:B3)   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt 0%
        values: B=0.3220830997
```
