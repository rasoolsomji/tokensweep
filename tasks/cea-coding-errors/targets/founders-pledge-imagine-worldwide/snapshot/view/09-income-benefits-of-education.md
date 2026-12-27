# Income benefits of Education

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Income benefits" | B="Value" | C="Source" | D="Notes"
[2] A="Annual salary increase per SD" | C="https://docs.google.com/spreadsheets/d/1n3UPqnYP669EpfyyG9aDB1vQI9aUr-MUEXDXwUI8ZCc/edit#gid=95714170" | D="average across 5 lines of evidence"
    B  entered values: B=0.191  fmt 0.0%
[3] A="Replicability Adjustment" | C="https://docs.google.com/spreadsheets/d/1OmY1mWyOZAzP3MsjjqyxDbJBG8-MZz3nMM7tYC3nWmk/edit#gid=742384018&range=F16" | D="average across two methods of comparing evidence to evidence for deworming"
    B  entered values: B=0.175  fmt 0.0%
[4] A="Salary increase per SD after adjustment" | C="Calc"
    B  =B2*B3   <- as written in B4  fmt 0.0%
        values: B=0.033425
[5] A="Salary increase expressed in ln(income)" | C="Calc"
    B  =ln(1+B4)   <- as written in B5  fmt 0.000
        values: B=0.03287852857
[6] A="Years till benefit" | C="https://docs.google.com/spreadsheets/d/1Ut1EurGgvjdPf1pdW7TCU5FJ4SzIbJ_rvplWQJ_6vPw/edit#gid=342235884" | D="chosen for consistency with deworming"
    B  entered values: B=8
[7] A="Duration of benefits" | C="https://docs.google.com/spreadsheets/d/1Ut1EurGgvjdPf1pdW7TCU5FJ4SzIbJ_rvplWQJ_6vPw/edit#gid=342235884" | D="chosen for consistency with deworming"
    B  entered values: B=40
[8] A="Discount rate" | C="https://docs.google.com/spreadsheets/d/1V-Dk9VeaRaSgbak9C-Ube1paUALtPASByZ_DdiMUX78/edit#gid=1034941933"
    B  =index('Moral weights'!$A$1:$ZQ$38,match($A8,'Moral weights'!$A$1:$A$38,0),match("Active",'Moral weights'!$A$1:$ZQ$1,0))   <- as written in B8  fmt 0.0%
        values: B=0.04
[9] A="Household multiplier" | C="https://docs.google.com/spreadsheets/d/1Ut1EurGgvjdPf1pdW7TCU5FJ4SzIbJ_rvplWQJ_6vPw/edit#gid=342235884" | D="chosen for consistency with deworming"
    B  entered values: B=2
[10] A="PV of ln(income), per SD" | C="Calc"
    B  =B9*(-PV(B8,B7,B5,0,1)) / (1+B8)^B6   <- as written in B10  fmt 0.000
        values: B=0.9890441006
[11] A="Income Doubings per SD" | C="Calc"
    B  =B10/ln(2)   <- as written in B11  fmt 0.000
        values: B=1.426889019
```
