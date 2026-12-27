# All-cause mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculations for all-cause mortality" | B="Base case" | C="Adjustment that leads to 0.5 indirect deaths averted for each death directly averted"
[2] A="Under 5 mortality rate"
    B  =0.0582*'CEA Main'!B18   <- as written in B2  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0582
    C  =0.0582*'CEA Main'!B18   <- as written in C2  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.0582
[3] A="Prob. death vaccine-preventable disease"
    B  ='Probability of death'!$H$19*'CEA Main'!B18   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.007535264656
    C  ='Probability of death'!$H$19*'CEA Main'!B18   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.007535264656
[4] A="Adjustment factor"
    B  entered values: B=1
    C  entered values: C=1.1375  fmt 0.00
[5] A="RR vaccine-preventable disease with adjustments from main CEA"
    B  =(1-((1-'CEA Main'!B7)*'CEA Main'!B9/'CEA Main'!B11))   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.2221019907
    C  =B5   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.2221019907
[6] A="RR vaccine-preventable disease with adjustment factor above"
    B:C  =(1-((1-B5)*B4))   <- as written in B6  fmt 0.00
        values: B=0.2221019907, C=0.1151410144
[7] A="Percent vaccinated"
    B  ='CEA Main'!B16   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.818967665
    C  ='CEA Main'!B16   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.818967665
[8] A="Prob. death vaccine-preventable disease among unprotected"
    B:C  =B3/((B7*B6)+(1-B7))   <- as written in B8  fmt 0.00%
        values: B=0.02076249831, C=0.02736820984
[9] A="Prob. death among unprotected"
    B:C  =B8+B2-B3   <- as written in B9  fmt 0.00%
        values: B=0.07142723365, C=0.07803294518
[10] A="Prob. death among protected"
    B:C  =(B8*B6)+B2-B3   <- as written in B10  fmt 0.00%
        values: B=0.05527612755, C=0.05381593879
[11] A="RR"
    B:C  =B10/B9   <- as written in B11  fmt #,##0.00
        values: B=0.7738802796, C=0.68965664
[13] A="Total deaths prevented per 1,000 vaccinated"
    B:C  =(1-B6)*B8*1000   <- as written in B13  fmt 0.00
        values: B=16.1511061, C=24.21700639
[14] A="Directly prevented deaths per 1,000 vaccinated"
    B  =B13-B15   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=16.1511061
    C  =$B$13   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=16.1511061
[15] A="Indirectly prevented deaths per 1,000 vaccinated"
    B  =(1-B6)*B8*1000*(B4-1)   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0
    C  =C13-C14   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=8.065900291
[16] A="For every directly prevented death, this implies how many indirectly prevented deaths?"
    B:C  =B15/B14   <- as written in B16
        values: B=0, C=0.4994023467
```
