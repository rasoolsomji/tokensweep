# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2025 Budget Summary"
[2] A="Activity Code" | B="Category" | D="NGN" | E="USD"
[3] B="OTP"
    A  entered values: A=1
    D  ='AC 1 - OTP'!C4   <- as written in D3  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1085980507
    E  =D3/Inputs!$B$19   <- as written in E3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=658170.0044
    C  EMPTY (no value, no formula)
[4] B="ITP"
    A  entered values: A=2
    D  ='AC 2 - ITP'!C4   <- as written in D4  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=506978592.7
    E  =D4/Inputs!$B$19   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=307259.7532
    C  EMPTY (no value, no formula)
[5] B="Logistics"
    A  entered values: A=3
    D  ='AC 3 - Logistics'!C4   <- as written in D5  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=56432644.8
    E  =D5/Inputs!$B$19   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=34201.60291
    C  EMPTY (no value, no formula)
[6] B="M+E"
    A  entered values: A=4
    D  ='AC 4 - M+E'!C4   <- as written in D6  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=13745160
    E  =D6/Inputs!$B$19   <- as written in E6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=8330.4
    C  EMPTY (no value, no formula)
[7] B="Project and Office Support (Nigeria)"
    A  entered values: A=5
    D  ='AC 5 - Project and Office Suppo'!C4   <- as written in D7  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=21786720
    E  =D7/Inputs!$B$19   <- as written in E7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=13204.07273
    C  EMPTY (no value, no formula)
[8] B="Strategy, Operations, and Fundraising (US)"
    A  entered values: A=6
    E  ='AC 6 - Strategy, Operations, an'!C4   <- as written in E8  fmt "$"#,##0.00
        values: E=202327.89
[10] B="Total"
    E  =sum(E3:E8)   <- as written in E10  fmt "$"#,##0.00
        values: E=1223493.723
[11] D="Cost per child treated"
    E  =E10/Inputs!B2   <- as written in E11  fmt "$"#,##0.00
        values: E=86.64969711
```
