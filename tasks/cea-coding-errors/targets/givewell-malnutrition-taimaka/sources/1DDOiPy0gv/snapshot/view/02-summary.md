# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2027 Budget Summary"
[2] A="Activity Code" | B="Category" | D="NGN" | E="USD"
[3] B="OTP"
    A  entered values: A=1
    D  ='AC 1 - OTP'!C4   <- as written in D3  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2212519083
    E  =D3/Inputs!$B$19   <- as written in E3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1108198.89
    C  EMPTY (no value, no formula)
[4] B="ITP"
    A  entered values: A=2
    D  ='AC 2 - ITP'!C4   <- as written in D4  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1021629073
    E  =D4/Inputs!$B$19   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=511710.0291
    C  EMPTY (no value, no formula)
[5] B="Logistics"
    A  entered values: A=3
    D  ='AC 3 - Logistics'!C4   <- as written in D5  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=36717477.12
    E  =D5/Inputs!$B$19   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=18390.92267
    C  EMPTY (no value, no formula)
[6] B="M+E"
    A  entered values: A=4
    D  ='AC 4 - M+E'!C4   <- as written in D6  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=43477084.8
    E  =D6/Inputs!$B$19   <- as written in E6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=21776.65154
    C  EMPTY (no value, no formula)
[7] B="Project and Office Support (Nigeria)"
    A  entered values: A=5
    D  ='AC 5 - Project and Office Suppo'!C4   <- as written in D7  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=31372876.8
    E  =D7/Inputs!$B$19   <- as written in E7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=15713.93779
    C  EMPTY (no value, no formula)
[8] B="Strategy, Operations, and Fundraising (US)"
    A  entered values: A=6
    E  ='AC 6 - Strategy, Operations, an'!C4   <- as written in E8  fmt "$"#,##0.00
        values: E=214670.8765
[10] B="Total"
    E  =sum(E3:E8)   <- as written in E10  fmt "$"#,##0.00
        values: E=1890461.307
[11] D="Cost per child treated"
    E  =E10/Inputs!B2   <- as written in E11  fmt "$"#,##0.00
        values: E=93.77288231
```
