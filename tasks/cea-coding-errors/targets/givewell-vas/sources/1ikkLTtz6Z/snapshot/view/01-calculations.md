# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Expected coverage rate" | C="Rough guess"
    B  entered values: B=0.8  fmt 0%
[3] A="Number of years in analysis" | C="See "Updated NI budget" sheet"
    B  entered values: B=3
[4] A="Number of supplementation rounds per year" | C="Standard assumption"
    B  entered values: B=2
[5] A="In-kind government contributions, as a percentage of total costs" | C="Helen Keller International cost per supplement [2020]"
    B  entered values: B=0.3  fmt 0%
[7] A="Angola"
[8] A="Expected number of supplements delivered to children, Y1-Y3" | C="Calculation"
    B  ='NI target populations'!B2*B2*B3*B4   <- as written in B8  fmt #,##0
        values: B=24496430.4
[9] A="NI budget, Y1-Y3" | C="Calculation"
    B  ='Source Updated NI budget'!R16   <- as written in B9  fmt "$"#,##0
        values: B=17172401.01
[10] A="NI budget per supplement delivered" | C="Calculation"
    B  =B9/B8   <- as written in B10  fmt "$"#,##0.00
        values: B=0.7010164635
[11] A="Total cost per child covered per supplementation round (including NI's budget and in-kind government contributions)" | C="Calculation"
    B  =B10/(1-$B$5)   <- as written in B11  fmt "$"#,##0.00
        values: B=1.001452091
[13] A="Chad"
[14] A="Expected number of supplements delivered to children, Y1-Y3" | C="Calculation"
    B  ='NI target populations'!B3*B2*B3*B4   <- as written in B14  fmt #,##0
        values: B=12405873.6
[15] A="NI budget, Y1-Y3" | C="Calculation"
    B  ='Source Updated NI budget'!X16   <- as written in B15  fmt "$"#,##0
        values: B=9494513.386
[16] A="NI budget per supplement delivered" | C="Calculation"
    B  =B15/B14   <- as written in B16  fmt "$"#,##0.00
        values: B=0.7653240466
[17] A="Total cost per child covered per supplementation round (including NI's budget and in-kind government contributions)" | C="Calculation"
    B  =B16/(1-$B$5)   <- as written in B17  fmt "$"#,##0.00
        values: B=1.093320067
[19] A="Uganda"
[20] A="Expected number of supplements delivered to children, Y1-Y3" | C="Calculation"
    B  ='NI target populations'!B5*B2*B3*B4   <- as written in B20  fmt #,##0
        values: B=32160000
[21] A="NI budget, Y1-Y3" | C="Calculation"
    B  ='Source Updated NI budget'!G16   <- as written in B21  fmt "$"#,##0
        values: B=14001790.63
[22] A="NI budget per supplement delivered" | C="Calculation"
    B  =B21/B20   <- as written in B22  fmt "$"#,##0.00
        values: B=0.435379062
[23] A="Total cost per child covered per supplementation round (including NI's budget and in-kind government contributions)" | C="Calculation"
    B  =B22/(1-$B$5)   <- as written in B23  fmt "$"#,##0.00
        values: B=0.6219700885
[25] A="Togo"
[26] A="Expected number of supplements delivered to children, Y1-Y3" | C="Calculation"
    B  ='NI target populations'!B4*B2*B3*B4   <- as written in B26  fmt #,##0
        values: B=4800000
[27] A="NI budget, Y1-Y3" | C="Calculation"
    B  ='Source Updated NI budget'!AD16*0.45   <- as written in B27  fmt "$"#,##0
        values: B=3660720.022
[28] A="NI budget per supplement delivered" | C="Calculation"
    B  =B27/B26   <- as written in B28  fmt "$"#,##0.00
        values: B=0.7626500046
[29] A="Total cost per child covered per supplementation round (including NI's budget and in-kind government contributions)" | C="Calculation"
    B  =B28/(1-$B$5)   <- as written in B29  fmt "$"#,##0.00
        values: B=1.089500007
[31] A="Total"
[32] A="Total budget for Angola, Chad, Togo, and Uganda, Y1-Y3"
    B  =B9+B15+B21+B27   <- as written in B32  fmt "$"#,##0
        values: B=44329425.05
[33] A="Grant made for Chad (January 2022)"
    B  ='NI budget for Chad grant'!E15   <- as written in B33  fmt "$"#,##0
        values: B=8951600
[34] A="Funding gap"
    B  =B32-B33   <- as written in B34  fmt "$"#,##0
        values: B=35377825.05
[35] A="Funding gap for Chad"
    B  =B15-B33   <- as written in B35  fmt "$"#,##0
        values: B=542913.3857
```
