# RFMF_Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Sightsavers' deworming program"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[5] A="Total funding gap"
    B:E  =SUM(B10:B13)   <- as written in B5  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0.8975057981, C=1.2458008, D=0.8814840681, E=0.5620650924
    F  =sum(B5:E5)   <- as written in F5  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=3.586855759
[7] A="RFMF by project" [note]
[8] B="Size of gap ($MM)"
[9] A="Project" | F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[10] A="Senegal"
    B:E  entered values: B=0.3381082934, C=0.4335517963, D=0.5211497774, E=0  fmt "$"#,##0.0
    F  =sum(B10:E10)   <- as written in F10  fmt "$"#,##0.0
        values: F=1.292809867
[11] A="Nigeria impact assessment surveys"
    B:E  entered values: B=0.5593975047, C=0.2159576039, D=0.1456687839, E=0  fmt "$"#,##0.0
    F  =sum(B11:E11)   <- as written in F11  fmt "$"#,##0.0
        values: F=0.9210238924
[12] A="Chad (priority 1)" [note]
    B  entered values: B=0  fmt "$"#,##0.0
    C:E  =B27*0.6-C18   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: C=0, D=0, E=0
    F  =sum(B12:E12)   <- as written in F12  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[13] A="Chad (priority 2)" [note]
    B  entered values: B=0  fmt "$"#,##0.0
    C:E  =B28*0.6   <- as written in C13  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: C=0.5962914, D=0.2146655068, E=0.5620650924
    F  =sum(B13:E13)   <- as written in F13  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=1.373021999
[15] A="Sources for RFMF info" [note]
[16] B="Size of grant ($MM)"
[17] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[18] A="Chad priority 1 (April 2021 funding allocation)"
    B  entered values: B=0  fmt "$"#,##0.0
    C:E  =B27*0.6   <- as written in C18  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: C=0.6205128, D=0.3853186574, E=0.5197381846
    F  =sum(C18:E18)   <- as written in F18  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=1.525569642
[20] A="Source:" | B="2021 GiveWell cost-effectiveness analysis — version 1 [change 6 archive]"
[23] B="Size of gap ($MM)"
[24] A="Project" | F="Total" | I="Charity Prioritization" [note] | J="Expansion or extension?" [note]
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[25] A="Senegal" | J="Expansion"
    B:E  entered values: B=0.3381082934, C=0.4335517963, D=0.5211497774, E=0  fmt "$"#,##0.0
    F  =sum(B25:E25)   <- as written in F25  fmt "$"#,##0.0
        values: F=1.292809867
    I  entered values: I=1
    G:H  EMPTY (no value, no formula)
[26] A="Nigeria impact assessment surveys" | J="N/A"
    B:E  entered values: B=0.5593975047, C=0.2159576039, D=0.1456687839, E=0  fmt "$"#,##0.0
    F  =sum(B26:D26)   <- as written in F26  fmt "$"#,##0.0
        values: F=0.9210238924
    I  entered values: I=2
    G:H  EMPTY (no value, no formula)
[27] A="Chad (priority 1)" | J="Expansion"
    B  =1034188/10^6   <- as written in B27  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=1.034188
    C:E  entered values: C=0.6421977624, D=0.8662303077, E=0  fmt "$"#,##0.0
    F  =sum(B27:D27)   <- as written in F27  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=2.54261607
    I  entered values: I=5
    G:H  EMPTY (no value, no formula)
[28] A="Chad (priority 2)" | J="Expansion"
    B  =993819/10^6   <- as written in B28  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0.993819
    C:E  entered values: C=0.3577758447, D=0.9367751539, E=0  fmt "$"#,##0.0
    F  =sum(B28:D28)   <- as written in F28  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=2.288369999
    I  entered values: I=6
    G:H  EMPTY (no value, no formula)
[30] A="Source:"
[31] A="[Post-OP] GiveWell's room for more funding analysis for Sightsavers' deworming program [2020]"
```
