# Maintenance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Fully funded level"
[3] B="Number of eligible children" | F="Year-on-year growth"
[4]
    B:H  entered values: B=2021, C=2022, D=2023, E=2024, F=2022, G=2023, H=2024
[5] A="Burkina Faso"
    B  ='Source 2021-24 projections'!B3   <- as written in B5  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=2020000
    C  ='Source 2021-24 projections'!G3   <- as written in C5  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=2090000
    D  ='Source 2021-24 projections'!J3   <- as written in D5  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=2163150
    E  ='Source 2021-24 projections'!M3   <- as written in E5  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=2238860.25
    F:H  =(C5-B5)/B5   <- as written in F5  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.03465346535, G=0.035, H=0.035
[6] A="Chad"
    B  ='Source 2021-24 projections'!B4   <- as written in B6  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1080000
    C  ='Source 2021-24 projections'!G4   <- as written in C6  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=1120000
    D  ='Source 2021-24 projections'!J4   <- as written in D6  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=1159200
    E  ='Source 2021-24 projections'!M4   <- as written in E6  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=1199772
    F:H  =(C6-B6)/B6   <- as written in F6  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.03703703704, G=0.035, H=0.035
[7] A="Nigeria"
    B  ='Source 2021-24 projections'!B6   <- as written in B7  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=6080000
    C  ='Source 2021-24 projections'!G6   <- as written in C7  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=7000000
    D  ='Source 2021-24 projections'!J6   <- as written in D7  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=7210000
    E  ='Source 2021-24 projections'!M6   <- as written in E7  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=7440000
    F:H  =(C7-B7)/B7   <- as written in F7  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.1513157895, G=0.03, H=0.0319001387
[8] A="Togo"
    B  ='Source 2021-24 projections'!B7   <- as written in B8  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=490000
    C  ='Source 2021-24 projections'!G7   <- as written in C8  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=500000
    D  ='Source 2021-24 projections'!J7   <- as written in D8  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=510000
    E  ='Source 2021-24 projections'!M7   <- as written in E8  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=530000
    F:H  =(C8-B8)/B8   <- as written in F8  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.02040816327, G=0.02, H=0.03921568627
[11] A="Maintaining 2021 level"
[12] B="Number of eligible children" | E="Estimated line-item budget"
[13] H="Total"
    B:G  entered values: B=2022, C=2023, D=2024, E=2022, F=2023, G=2024
[14] A="Burkina Faso"
    B  =B5*(1+F5)   <- as written in B14  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=2090000
    C  =D5   <- as written in C14  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=2163150
    D  =C14*(1+H5)   <- as written in D14  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2238860.25
    E  =B14/C5*'Source 2021-24 projections'!H3   <- as written in E14  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=9550091.525
    F  =C14/D5*'Source 2021-24 projections'!K3   <- as written in F14  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=9884344.728
    G  =D14/E5*'Source 2021-24 projections'!N3   <- as written in G14  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=9941483.821
    H  =sum(E14:G14)   <- as written in H14  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=29375920.07
[15] A="Chad"
    B  =B6*(1+F6)   <- as written in B15  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1120000
    C  =D6   <- as written in C15  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=1159200
    D  =C15*(1+H6)   <- as written in D15  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1199772
    E  =B15/C6*'Source 2021-24 projections'!H4   <- as written in E15  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=5034157.622
    F  =C15/D6*'Source 2021-24 projections'!K4   <- as written in F15  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=5163985.138
    G  =D15/E6*'Source 2021-24 projections'!N4   <- as written in G15  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=5488697.258
    H  =sum(E15:G15)   <- as written in H15  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=15686840.02
[16] A="Nigeria"
    B  =B7*(1+G7)   <- as written in B16  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=6262400
    C:D  =B16*(1+G7)   <- as written in C16  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=6450272, D=6656036.571
    E  =B16/C7*'Source 2021-24 projections'!H6   <- as written in E16  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: E=26661809.53
    F  =C16/D7*'Source 2021-24 projections'!K6   <- as written in F16  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: F=28342125.95
    G  =D16/E7*'Source 2021-24 projections'!N6   <- as written in G16  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: G=29246243.69
    H  =sum(E16:G16)   <- as written in H16  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: H=84250179.17
[17] A="Togo"
    B  =B8*(1+F8)   <- as written in B17  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=500000
    C:D  =B17*(1+G8)   <- as written in C17  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=510000, D=530000
    E  =B17/C8*'Source 2021-24 projections'!H7   <- as written in E17  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: E=1311430.612
    F  =C17/D8*'Source 2021-24 projections'!K7   <- as written in F17  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: F=1337659.224
    G  =D17/E8*'Source 2021-24 projections'!N7   <- as written in G17  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: G=1326516.449
    H  =sum(E17:G17)   <- as written in H17  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: H=3975606.286
[18] A="Total"
    B:H  =sum(B14:B17)   <- as written in B18  fmt #,##0
        values: B=9972400, C=10282622, D=10624668.82, E=42557489.29, F=44728115.04, G=46002941.22, H=133288545.6
[20] A="Nigeria 2022 expansion and maintenance"
[21] B="Number of eligible children" | E="Estimated line-item budget"
[22] H="Total"
    B:G  entered values: B=2022, C=2023, D=2024, E=2022, F=2023, G=2024
[23] A="Nigeria"
    B:D  =C7-B16   <- as written in B23  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=737600, C=759728, D=783963.4286
    E  =B23/C7*'Source 2021-24 projections'!H6   <- as written in E23  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: E=3140289.779
    F  =C23/D7*'Source 2021-24 projections'!K6   <- as written in F23  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: F=3338201.344
    G  =D23/E7*'Source 2021-24 projections'!N6   <- as written in G23  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: G=3444690.43
    H  =sum(E23:G23)   <- as written in H23  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: H=9923181.553
[24] A="Total"
    B:H  =sum(B23)   <- as written in B24  fmt #,##0
        values: B=737600, C=759728, D=783963.4286, E=3140289.779, F=3338201.344, G=3444690.43, H=9923181.553
```
