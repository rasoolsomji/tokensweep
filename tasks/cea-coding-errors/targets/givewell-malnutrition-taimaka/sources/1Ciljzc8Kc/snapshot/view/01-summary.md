# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Year" | B="Outpatient" | C="Inpatient" | D="Logistics" | E="M+E" | F="Project and Office Support (Nigeria)" | G="Strategy, Operations, and Fundraising (US)" | H="Total" | I="Caseload" | J="Cost per child treated"
[3]
    A  entered values: A=2025
    B:G  entered values: B=658170, C=307259.75, D=34201.6, E=8330.4, F=13204.07, G=202347.89  fmt "$"#,##0.00
    H  =SUM(B3:G3)   <- as written in H3  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1223513.71
    I  entered values: I=14120  fmt #,##0
    J  =H3/I3   <- as written in J3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00000000
        values: J=86.65111261
[4]
    A  entered values: A=2026
    B:G  entered values: B=966572.85, C=449494.57, D=15183.77, E=19936.22, F=14404.44, G=208418.33  fmt "$"#,##0.00
    H  =SUM(B4:G4)   <- as written in H4  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1674010.18
    I  entered values: I=19160  fmt #,##0
    J  =H4/I4   <- as written in J4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00000000
        values: J=87.37005115
[5]
    A  entered values: A=2027
    B:G  entered values: B=1108198.89, C=511710.03, D=18390.92, E=21776.65, F=15713.94, G=214670.88  fmt "$"#,##0.00
    H  =SUM(B5:G5)   <- as written in H5  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1890461.31
    I  entered values: I=20160  fmt #,##0
    J  =H5/I5   <- as written in J5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00000000
        values: J=93.77288244
[6] A="Total"
    B:I  =sum(B3:B5)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2732941.74, C=1268464.35, D=67776.29, E=50043.27, F=43322.45, G=625437.1, H=4787985.2, I=53440
    J  =H6/I6   <- as written in J6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: J=89.59553144
[9] A="Caseloads accounting for ramp-up time"
[10] B="# of facilities" | C="January" | D="February" | E="March" | F="April" | G="May" | H="June" | I="July" | J="August" | K="September" | L="October" | M="November" | N="December" | O="Annual per facility"
    A  entered values: A=2025
[11] A="Existing OTPs"
    B:N  entered values: B=4, C=210, D=210, E=210, F=210, G=210, H=210, I=210, J=210, K=210, L=210, M=210, N=210
    O  =sum(C11:N11)   <- as written in O11
        values: O=2520
[12] A="New OTPs"
    B:N  entered values: B=2, C=50, D=100, E=100, F=150, G=150, H=210, I=210, J=210, K=210, L=210, M=210, N=210
    O  =sum(C12:N12)   <- as written in O12
        values: O=2020
[13] A="Total patients"
    B  =B11*O11+B12*O12   <- as written in B13
        values: B=14120
[15] B="# of facilities" | C="January" | D="February" | E="March" | F="April" | G="May" | H="June" | I="July" | J="August" | K="September" | L="October" | M="November" | N="December" | O="Annual per facility"
    A  entered values: A=2026
[16] A="Existing OTPs"
    B:N  entered values: B=6, C=210, D=210, E=210, F=210, G=210, H=210, I=210, J=210, K=210, L=210, M=210, N=210
    O  =sum(C16:N16)   <- as written in O16
        values: O=2520
[17] A="New OTPs"
    B:N  entered values: B=2, C=50, D=100, E=100, F=150, G=150, H=210, I=210, J=210, K=210, L=210, M=210, N=210
    O  =sum(C17:N17)   <- as written in O17
        values: O=2020
[18] A="Total patients"
    B  =B16*O16+B17*O17   <- as written in B18
        values: B=19160
[20] B="# of facilities" | C="January" | D="February" | E="March" | F="April" | G="May" | H="June" | I="July" | J="August" | K="September" | L="October" | M="November" | N="December" | O="Annual per facility"
    A  entered values: A=2027
[21] A="Existing OTPs"
    B:N  entered values: B=8, C=210, D=210, E=210, F=210, G=210, H=210, I=210, J=210, K=210, L=210, M=210, N=210
    O  =sum(C21:N21)   <- as written in O21
        values: O=2520
[22] A="New OTPs"
    B  entered values: B=0
    O  =sum(C22:N22)   <- as written in O22
        values: O=0
[23] A="Total patients"
    B  =B21*O21+B22*O22   <- as written in B23
        values: B=20160
```
