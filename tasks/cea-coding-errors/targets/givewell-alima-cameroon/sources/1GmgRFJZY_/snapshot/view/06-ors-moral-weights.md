# ORS Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Early Neonatal" | C="Late Neonatal" | D="Post Neonatal" | E="1 to 4" | I="See "GBD estimates""
[2] B="0-6 days" | C="7-27 days" | D="28-364 days" | I="GBD 2021: Mortalities among people under age 5"
[3] A="Moral weights" | I="Location" | J="rei_name" | K="Sex" | L="Age" | M="Year" | N="Measure" | O="Metric" | P="Value" | Q="Lower" | R="Upper"
    B:E  entered values: B=83.6, C=84.5, D=100.7, E=127.3
[4] I="Nigeria" | J="Diarrheal diseases" | K="Both" | L="Under 5" | N="death" | O="Number"
    M  entered values: M=2021
    P:R  entered values: P=97592.76361, Q=65039.05246, R=136490.408  fmt #,##0
[5] A="Nigeria" | I="Nigeria" | J="Diarrheal diseases" | K="Both" | L="Early Neonatal" | N="death" | O="Number"
    M  entered values: M=2021
    P:R  entered values: P=2239.334801, Q=1513.205177, R=3229.328105  fmt #,##0
[6] A="Number of deaths from diarrhea (2021, IHME, Nigeria)" | I="Nigeria" | J="Diarrheal diseases" | K="Both" | L="Late Neonatal" | N="death" | O="Number"
    B  =P5   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2239.334801
    C  =P6   <- as written in C6  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2576.226884
    D  =(P7-P6-P5)   <- as written in D6  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=97592.76361
    M  entered values: M=2021
    P:R  entered values: P=2576.226884, Q=1879.497686, R=3451.528281  fmt #,##0
    E:H  EMPTY (no value, no formula)
[7] A="% of deaths in each age bracket (under 1)" | I="Nigeria" | J="Diarrheal diseases" | K="Both" | L="<1 year" | N="death" | O="Number"
    B:D  =B6/sum($B6:$D6)   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02186672611, C=0.0251564204, D=0.9529768535
    M  entered values: M=2021
    P  =SUM(P4:P6)   <- as written in P7  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=102408.3253
    E:H  EMPTY (no value, no formula)
[8] A="Value of preventing an under 1 death from diarrhea (Nigeria)" | I="Nigeria" | J="Diarrheal diseases" | K="Both" | L="1 to 4" | N="death" | O="Number"
    B  =SUMPRODUCT(B7:D7,$B$3:$D$3)   <- as written in B8  fmt 0
        values: B=99.91854497
    M  entered values: M=2021
    P:R  entered values: P=42100.94723, Q=24514.77276, R=61470.33589  fmt #,##0
    C:H  EMPTY (no value, no formula)
[10] A="Number of deaths from diarrhea (2021, IHME, Nigeria)"
    B:D  =B6   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2239.334801, C=2576.226884, D=97592.76361
    E  =P8   <- as written in E10  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=42100.94723
[11] A="% of deaths in each age bracket (under 5)"
    B:E  =B10/SUM($B$10:$E$10)   <- as written in B11  fmt 0%
        values: B=0.01549613227, C=0.01782741577, D=0.6753391108, E=0.2913373412
[12] A="Value of preventing an under 5 death from diarrhea (Nigeria)"
    B  =SUMPRODUCT(B3:E3,B11:E11)   <- as written in B12  fmt 0
        values: B=107.8957853
```
