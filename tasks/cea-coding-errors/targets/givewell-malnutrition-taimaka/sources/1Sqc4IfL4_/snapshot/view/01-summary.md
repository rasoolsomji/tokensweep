# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Taimaka - 2025-2027 Treatment Budget, GiveWell Proposal"
[2] A="Year" | B="Outpatient" | C="Inpatient" | D="Logistics" | E="M+E" | F="Project and Office Support (Nigeria)" | G="Strategy, Operations, and Fundraising (US)" | H="Total" | I="Caseload" | J="Cost per child treated"
[3]
    A  entered values: A=2025
    B:G  entered values: B=717056.325, C=333087.627, D=35270.403, E=6810.975, F=13616.7, G=202347.89  fmt "$"#,##0.00
    H  =SUM(B3:G3)   <- as written in H3  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1308189.92
    I  entered values: I=15000  fmt #,##0
    J  =H3/I3   <- as written in J3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: J=87.21266134
[4]
    A  entered values: A=2026
    B:G  entered values: B=1291116.715, C=597463.6037, D=15658.25891, E=11612.12727, F=14854.58182, G=208418.3267  fmt "$"#,##0.00
    H  =SUM(B4:G4)   <- as written in H4  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=2139123.613
    I  entered values: I=25000  fmt #,##0
    J  =H4/I4   <- as written in J4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: J=85.56494452
[5]
    A  entered values: A=2027
    B:G  entered values: B=1968837.724, C=897692.1181, D=45742.49851, E=13456.8, F=16204.99835, G=214670.8765  fmt "$"#,##0.00
    H  =SUM(B5:G5)   <- as written in H5  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=3156605.015
    I  entered values: I=35000  fmt #,##0
    J  =H5/I5   <- as written in J5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: J=90.18871473
[6] A="Total"
    B:I  =sum(B3:B5)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=3977010.764, C=1828243.349, D=96671.16042, E=31879.90227, F=44676.28017, G=625437.0932, H=6603918.548, I=75000
    J  =H6/I6   <- as written in J6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: J=88.05224731
```
