# Government introductiondelivery

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costs of vaccine introduction / delivery"
[2] A="Source: Baral et al 2023"
[3] B="Malawi" | C="Ghana" | D="Kenya" | E="Average"
[5] A="Based on reported cost per dose delivered per Barat et al. 2023" [note]
[6] A="Delivery costs to government per dose, nonrecurrent" [note]
    B  ='Source Cost of malaria vaccinat'!D7-'Source Cost of malaria vaccinat'!C7+('Source Cost of malaria vaccinat'!C7*0.75)   <- as written in B6  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=1.035
    C  ='Source Cost of malaria vaccinat'!F7-'Source Cost of malaria vaccinat'!E7+('Source Cost of malaria vaccinat'!E7*0.75)   <- as written in C6  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=2.9925
    D  ='Source Cost of malaria vaccinat'!H7-'Source Cost of malaria vaccinat'!G7+('Source Cost of malaria vaccinat'!G7*0.75)   <- as written in D6  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=3.6075
[7] A="Delivery costs to government per dose, recurrent" [note]
    B  ='Source Cost of malaria vaccinat'!D10   <- as written in B7  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.5
    C  ='Source Cost of malaria vaccinat'!F10   <- as written in C7  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=2.03
    D  ='Source Cost of malaria vaccinat'!H10   <- as written in D7  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=1.79
[8] A="Delivery costs to government per child fully immunized (4 doses; nonrecurrent)"
    B  =B6*(3+'Dose 34 dropoff'!F13)   <- as written in B8  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=3.722166667
    C  =C6*(3+'Dose 34 dropoff'!F13)   <- as written in C8  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=10.76191667
    D  =D6*(3+'Dose 34 dropoff'!F13)   <- as written in D8  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=12.97363889
    E  =AVERAGE(B8:D8)   <- as written in E8  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=9.152574074
[9] A="Delivery costs to government per child fully immunized (4 doses; recurrent)"
    B  =B7*(3+'Dose 34 dropoff'!F13)   <- as written in B9  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=1.798148148
    C  =C7*(3+'Dose 34 dropoff'!F13)   <- as written in C9  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=7.300481481
    D  =D7*(3+'Dose 34 dropoff'!F13)   <- as written in D9  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=6.43737037
    E  =AVERAGE(B9:D9)   <- as written in E9  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=5.178666667
[10] A="cost to government per child fully immunized (4 doses; years 1-6)" [note]
    E  =(E8*2+E9*4)/6   <- as written in E10  fmt "$"#,##0.00
        values: E=6.503302469
```
