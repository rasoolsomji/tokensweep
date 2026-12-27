# NI budget for Chad grant

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Chad"
[3] B="Years" | E="Total" | F="%"
[4] A="Cost categories" | B="Y1" | C="Y2" | D="Y3"
[5] A="Program activities"
    B:E  =sum(B6:B8)   <- as written in B5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2190000, C=2190000, D=2190000, E=6570000
    F  =E5/E15   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.7339470039
[6] A="Campaign activities"
    B:D  entered values: B=1600000, C=1600000, D=1600000  fmt "$"#,##0
    E  =SUM(B6:D6)   <- as written in E6  fmt "$"#,##0
        values: E=4800000
[7] A="PEC surveys"
    B:D  entered values: B=400000, C=400000, D=400000  fmt "$"#,##0
    E  =SUM(B7:D7)   <- as written in E7  fmt "$"#,##0
        values: E=1200000
[8] A="VAC"
    B:D  entered values: B=190000, C=190000, D=190000  fmt "$"#,##0
    E  =SUM(B8:D8)   <- as written in E8  fmt "$"#,##0
        values: E=570000
[9] A="Program Management"
    B:E  =sum(B10:B12)   <- as written in B9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=386000, C=404000, D=424000, E=1214000
    F  =E9/E15   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.1356182135
[10] A="Country Staff"
    B:D  entered values: B=308000, C=323000, D=340000  fmt "$"#,##0
    E  =SUM(B10:D10)   <- as written in E10  fmt "$"#,##0
        values: E=971000
[11] A="Global Support"
    B:D  entered values: B=58000, C=61000, D=64000  fmt "$"#,##0
    E  =SUM(B11:D11)   <- as written in E11  fmt "$"#,##0
        values: E=183000
[12] A="Travel"
    B:D  entered values: B=20000, C=20000, D=20000  fmt "$"#,##0
    E  =SUM(B12:D12)   <- as written in E12  fmt "$"#,##0
        values: E=60000
[13] A="Total direct cost"
    B:E  =sum(B5,B9)   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2576000, C=2594000, D=2614000, E=7784000
    F  =E13/E15   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.8695652174
[14] A="Indirect 15%"
    B:E  =B13*0.15   <- as written in B14  fmt "$"#,##0
        values: B=386400, C=389100, D=392100, E=1167600
[15] A="Grand Total"
    B:E  =sum(B13:B14)   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2962400, C=2983100, D=3006100, E=8951600
    F  =E15/E15   <- as written in F15  (pattern 2 of 2 in this row)  fmt 0%
        values: F=1
[17] A="Source:" | B="Nutrition International budget for Chad grant, 2021 (unpublished)"
```
