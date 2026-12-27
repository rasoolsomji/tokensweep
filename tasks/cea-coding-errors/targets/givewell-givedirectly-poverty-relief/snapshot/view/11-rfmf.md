# RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[2] A="Population estimate (million)"
    B:F  =Equivalence!B41/1000000   <- as written in B2  fmt 0.0
        values: B=54.027475, C=20.405306, D=33.897345, E=14.094674, F=47.249574
[3] A="Average household size"
    B:F  =Baseline!B4   <- as written in B3
        values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[4] A="Estimated number of households (million)"
    B:F  =B2/B3   <- as written in B4  fmt #,##0.0
        values: B=12.86368452, C=4.534512444, D=7.703942045, E=3.277831163, F=9.84366125
[5] A="Poverty headcount rate (%)"
    B:F  =INDEX(WB!$N$70:$N$114,MATCH(B$1,WB!$C$70:$C$114,0))   <- as written in B5  fmt 0%
        values: B=0.293651, C=0.700606, D=0.745284, E=0.520054, F=0.428616
[6] A="Estimated number of households living in extreme poverty (million)"
    B:F  =B4*B5   <- as written in B6  fmt #,##0.0
        values: B=3.777433824, C=3.176906626, D=5.741624743, E=1.704649208, F=4.21915071
[7] A="Number of households that have received large one-off GD transfers" [note]
    B:F  =Country!B28   <- as written in B7  fmt #,##0
        values: B=122997, C=78579, D=5485, E=120393, F=78929
[8] A="Number of households that have received other types of GD transfers" [note]
    B  =406932-B7   <- as written in B8  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=283935
    C  =186900-C7   <- as written in C8  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=108321
    E  =221157-E7   <- as written in E8  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=100764
    F  =120520-F7   <- as written in F8  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=41591
    D  EMPTY (no value, no formula)
[9] A="Max % of households in extreme poverty that could have received a lump-sum GD transfer"
    B:F  =B7/(B6*1000000)   <- as written in B9  fmt 0.0%
        values: B=0.03256099398, C=0.02473443801, D=0.0009553045079, E=0.07062626109, F=0.01870731942
[10] A="Max % of households in extreme poverty that could have received any GD transfer"
    B:C,E:F  =(B7+B8)/(B6*1000000)   <- as written in B10  fmt 0.0%
        values: B=0.1077271023, C=0.05883081312, E=0.1297375431, F=0.02856499051
    D  EMPTY (no value, no formula)
[11] A="% of households in extreme poverty that have not received transfers"
    B:C,E:F  =1-B9   <- as written in B11  fmt 0%
        values: B=0.967439006, C=0.975265562, E=0.9293737389, F=0.9812926806
    D  EMPTY (no value, no formula)
```
