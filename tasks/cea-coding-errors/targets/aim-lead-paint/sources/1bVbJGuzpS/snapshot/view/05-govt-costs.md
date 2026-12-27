# Govt costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Staff salaries"
[3] C="Annual salaries of each in-house staff" | E="USD" | F="Manuweera"
    H  entered values: H=1879  fmt #,##0
[4] C="Number of in-house staff" | E="#" | F="Manuweera"
    H  entered values: H=33
[5] C="Total in-house staff annual salaries" | E="USD" | F="calc"
    H  entered values: H=62013.6
[7] C="Annual salaries of each field extension officers" | E="USD" | F="Manuweera"
    H  entered values: H=1879  fmt #,##0
[8] C="Number of field extension officers" | E="#" | F="Manuweera"
    H  entered values: H=24
[9] C="Proportion of field extension officer time" | E="%" | F="Manuweera"
    H  entered values: H=0.2  fmt 0%
[10] C="Total field extension officer annual salaries" | E="USD" | F="calc"
    H  entered values: H=9020  fmt #,##0
[12] C="Annual salaries of each enforcement officers" | E="USD" | F="Manuweera"
    H  entered values: H=1879  fmt #,##0
[13] C="Number of enforcement officers" | E="#" | F="https://www.academia.edu/1824760/Pesticide_Regulation_in_Sri_Lanka"
    H  entered values: H=46
[14] C="Proportion of enforcement officer time" | E="%" | F="Manuweera"
    H  entered values: H=0.2  fmt 0%
[15] C="Total enforcement officer annual salaries" | E="USD"
    H  entered values: H=17289  fmt #,##0
[17] C="Total staff annual salaries" | E="USD" | F="calc"
    H  entered values: H=88322  fmt #,##0
[18] C="Adjustment factor to include non-salary benefits" | E="%" | F="input"
    H  entered values: H=1.5
[19] C="Total staff annual costs" | E="USD" | F="calc"
    H  entered values: H=132484  fmt #,##0
[21] B="Training costs"
[22] C="Training costs per session" | E="USD" | F="Manuweera"
    H  entered values: H=17.4
[23] C="Number of sessions per month" | E="#" | F="Manuweera"
    H  entered values: H=4
[24] C="Total annual training costs" | E="USD" | F="calc"
    H  entered values: H=835.2
[26] B="Meeting costs"
[27] C="Meetings with PeTAC per person cost" | E="USD" | F="Manuweera"
    H  entered values: H=1.74
[28] C="Number of people in each meeting" | E="#" | F="Manuweera"
    H  entered values: H=10
[29] C="Number of annual PeTAC meetings" | E="#" | F="Manuweera"
    H  entered values: H=6
[30] C="Total annual PeTAC meeting costs" | E="USD" | F="calc"
    H  entered values: H=104.4
[32] C="Inspections of factories and shops per month" | E="#" | F="Manuweera"
    H  entered values: H=4
[33] C="Cost per inspection" | E="USD" | F="Manuweera"
    H  entered values: H=17.4
[34] C="Total annual inspection costs" | E="USD" | F="calc"
    H  entered values: H=835.2
[36] B="Other costs"
[37] C="Office maintenance annual cost" | E="USD" | F="Manuweera"
    H  entered values: H=2088  fmt #,##0
[38] C="Laboratory analysis annual cost" | E="USD" | F="Manuweera"
    H  entered values: H=10440  fmt #,##0
[40] C="Total costs in Sri Lanka"
    H  =H38+H37+H34+H30+H24+H19   <- as written in H40  fmt #,##0
        values: H=146786.8
[42] C="Sri Lanka population (2005)" | F="World Bank"
    H  entered values: H=19373000  fmt #,##0
[44] C="Cost per capita" | E="USD"
    H  =H40/H42   <- as written in H44
        values: H=0.007576875032
```
