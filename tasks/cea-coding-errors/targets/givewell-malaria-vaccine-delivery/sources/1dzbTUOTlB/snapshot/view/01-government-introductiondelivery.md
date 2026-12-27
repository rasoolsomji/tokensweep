# Government introductiondelivery

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costs of vaccine delivery"
[2] A="Source: Baral et al 2023"
[4] B="Malawi" | C="Ghana" | D="Kenya" | E="Average"
[5] A="Based on reported cost per dose delivered per Barat et al. 2023" [note]
[6] A="Delivery costs to government per dose, recurrent financial costs in 2020 dollars" [note]
    B  ='Source Cost of malaria vaccinat'!C10   <- as written in B6  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.23
    C  ='Source Cost of malaria vaccinat'!E10   <- as written in C6  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=0.68
    D  ='Source Cost of malaria vaccinat'!G10   <- as written in D6  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=0.31
    E  =AVERAGE(B6:D6)   <- as written in E6  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=0.4066666667
[7] A="Exchange rate, 2020 (LCU per US$)" [note]
    B:D  entered values: B=749.53, C=5.6, D=106.45
[8] A="National CPI (2020), World Bank" [note]
    B:D  entered values: B=454.4, C=306, D=200.2
[9] A="National CPI (2024), World Bank" [note]
    B:D  entered values: B=1023, C=749.3, D=257.4  fmt 0.00
[10] A="Exchange rate, latest year (LCU per US$)" [note]
    B:D  entered values: B=1161.09, C=11.02, D=134.82
[11] A="Delivery costs, adjusted to 2023/24 dollars"
    B:D  =((B6*B7)*(B9/B8))/B10   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3342629815, C=0.8461544666, D=0.3147005531
    E  =AVERAGE(B11:D11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=0.4983726671
[13] B="Malawi" | C="Ghana" | D="Kenya" | E="Average"
[14] A="Based on reported cost per dose delivered per Barat et al. 2023" [note]
[15] A="Cost of delivery per dose, all financial cost in 2020 dollars" [note]
    B  ='Source Cost of malaria vaccinat'!C7   <- as written in B15  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.82
    C  ='Source Cost of malaria vaccinat'!E7   <- as written in C15  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=1.83
    D  ='Source Cost of malaria vaccinat'!G7   <- as written in D15  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=2.13
    E  =AVERAGE(B15:D15)   <- as written in E15  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=1.593333333
[16] A="Cost of delivery per dose, non-recurring financial cost in 2020 dollars"
    B:D  =B15-B6   <- as written in B16  fmt "$"#,##0.00
        values: B=0.59, C=1.15, D=1.82
[17] A="Exchange rate, 2020 (LCU per US$)" [note]
    B:D  entered values: B=749.53, C=5.6, D=106.45
[18] A="National CPI (2020), World Bank" [note]
    B:D  entered values: B=454.4, C=306, D=200.2
[19] A="National CPI (2024), World Bank" [note]
    B:D  entered values: B=1023, C=749.3, D=257.4  fmt 0.00
[20] A="Exchange rate, latest year (LCU per US$)" [note]
    B:D  entered values: B=1161.09, C=11.02, D=134.82
[21] A="Delivery costs, adjusted to 2023/24 dollars"
    B:D  =((B16*B17)*(B19/B18))/B20   <- as written in B21  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.8574572133, C=1.430996524, D=1.847596796
    E  =AVERAGE(B21:D21)   <- as written in E21  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1.378683511
```
