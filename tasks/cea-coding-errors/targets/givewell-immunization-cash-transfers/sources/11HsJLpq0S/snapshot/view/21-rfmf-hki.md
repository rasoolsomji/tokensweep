# RFMF_HKI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Helen Keller International's vitamin A supplementation program (mass campaigns only)"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[5] A="Total funding gap"
    B:F  =sum(B10:B16)   <- as written in B5  fmt "$"#,##0.0
        values: B=1.29613161, C=1.125, D=1.125, E=0, F=3.54613161
[7] A="RFMF by project"
[8] B="Size of gap ($MM)"
[9] A="Project" | F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[10] A="Nigeria - Akwa Ibom"
    B:E  =B21-B32   <- as written in B10  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B10:E10)   <- as written in F10  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[11] A="Nigeria - Cross River"
    B:E  =B22-B33   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B11:E11)   <- as written in F11  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[12] A="Nigeria - Adamawa"
    B:E  =B23-B34   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B12:E12)   <- as written in F12  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[13] A="Nigeria - Taraba"
    B:E  =B24-B35   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B13:E13)   <- as written in F13  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[14] A="Kenya"
    B:E  =B53   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=1.29613161, C=1.125, D=1.125, E=0
    F  =SUM(B14:E14)   <- as written in F14  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=3.54613161
[15] A="Burkina Faso"
    B:E  =B54   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B15:E15)   <- as written in F15  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[16] A="Cameroon"
    B:E  =B25-B42   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0, E=0
    F  =SUM(B16:E16)   <- as written in F16  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=0
[18] A="Sources for RFMF information"
[19] B="Size of funding allocation ($MM)"
[20] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[21] A="Nigeria - Akwa Ibom (April 2021 funding allocation)"
    B:E  =B32   <- as written in B21  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0.413084, C=0.826167, D=0.826167, E=0.413084
    F  =SUM(B21:E21)   <- as written in F21  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=2.478502
[22] A="Nigeria - Cross River (April 2021 funding allocation)"
    B:E  =B33   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0.582847, D=0.582847, E=0.582847
    F  =SUM(B22:E22)   <- as written in F22  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=1.748541
[23] A="Nigeria - Adamawa (April 2021 funding allocation)"
    B:E  =B34   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0.639162, D=0.639162, E=0.639162
    F  =SUM(B23:E23)   <- as written in F23  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=1.917486
[24] A="Nigeria - Taraba (April 2021 funding allocation)"
    B:E  =B35   <- as written in B24  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0.460086, D=0.460086, E=0.460086
    F  =SUM(B24:E24)   <- as written in F24  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=1.380258
[25] A="Cameroon (April 2021 funding allocation)"
    B:E  =B42   <- as written in B25  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=1.1641, C=1.1641, D=1.1641, E=0
    F  =SUM(B25:E25)   <- as written in F25  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: F=3.4923
[27] A="Source:" | B="2021 GiveWell cost-effectiveness analysis — version 1 [change 6 archive]"
[30] B="Size of gap ($MM)"
[31] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[32] A="Nigeria - Akwa Ibom"
    B  =413084/10^6   <- as written in B32  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0.413084
    C:D  =826167/10^6   <- as written in C32  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0.826167, D=0.826167
    E  =B32   <- as written in E32  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: E=0.413084
    F  =SUM(B32:E32)   <- as written in F32  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: F=2.478502
[33] A="Nigeria - Cross River"
    B  entered values: B=0  fmt "$"#,##0.0
    C:D  =582847/10^6   <- as written in C33  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: C=0.582847, D=0.582847
    E  =D33   <- as written in E33  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: E=0.582847
    F  =SUM(B33:E33)   <- as written in F33  (pattern 3 of 3 in this row)  fmt "$"#,##0.0
        values: F=1.748541
[34] A="Nigeria - Adamawa"
    B  entered values: B=0  fmt "$"#,##0.0
    C:D  =639162/10^6   <- as written in C34  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: C=0.639162, D=0.639162
    E  =D34   <- as written in E34  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: E=0.639162
    F  =SUM(B34:E34)   <- as written in F34  (pattern 3 of 3 in this row)  fmt "$"#,##0.0
        values: F=1.917486
[35] A="Nigeria - Taraba"
    B  entered values: B=0  fmt "$"#,##0.0
    C:D  =460086/10^6   <- as written in C35  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: C=0.460086, D=0.460086
    E  =D35   <- as written in E35  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: E=0.460086
    F  =SUM(B35:E35)   <- as written in F35  (pattern 3 of 3 in this row)  fmt "$"#,##0.0
        values: F=1.380258
[37] A="Source:" [note] | B="David Doledec, Helen Keller Regional VAS Program Manager, email to GiveWell, April 14, 2021"
[40] B="Size of gap ($MM)"
[41] F="Total"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[42] A="Cameroon"
    B:D  =$F$42/counta($B$41:$D$41)   <- as written in B42  fmt "$"#,##0.0
        values: B=1.1641, C=1.1641, D=1.1641
    E:F  entered values: E=0, F=3.4923  fmt "$"#,##0.0
[44] A="Source:" [note] | B="Rolf Klemm, Helen Keller Vice President of Nutrition, email to GiveWell, March 22, 2021"
[47] B="Size of gap ($MM)"
[48] A="Project" | F="Total" | H="Charity Prioritization" | I="Expansion or extension?"
    B:E  entered values: B=2021, C=2022, D=2023, E=2024
[49] A="Nigeria - Niger state" | I="Expansion"
    B:E  entered values: B=0, C=1.016646, D=1.016646, E=0  fmt "$"#,##0.0
    F  =SUM(B49:E49)   <- as written in F49  fmt "$"#,##0.0
        values: F=2.033292
    H  entered values: H=7
    G  EMPTY (no value, no formula)
[50] A="Nigeria - Plateau state" | I="Expansion"
    B:E  entered values: B=0, C=0.769566, D=0.769566, E=0  fmt "$"#,##0.0
    F  =SUM(B50:D50)   <- as written in F50  fmt "$"#,##0.0
        values: F=1.539132
    H  entered values: H=7
    G  EMPTY (no value, no formula)
[51] A="Nigeria - Akwa Ibom state" | I="Expansion"
    B:E  entered values: B=0, C=0, D=1.008915, E=0  fmt "$"#,##0.0
    F  =SUM(B51:D51)   <- as written in F51  fmt "$"#,##0.0
        values: F=1.008915
    H  entered values: H=7
    G  EMPTY (no value, no formula)
[52] A="Nigeria - Adamawa state" | I="Expansion"
    B:E  entered values: B=0, C=0, D=0.780545, E=0  fmt "$"#,##0.0
    F  =SUM(B52:D52)   <- as written in F52  fmt "$"#,##0.0
        values: F=0.780545
    H  entered values: H=7
    G  EMPTY (no value, no formula)
[53] A="Kenya" | I="Expansion"
    B:E  entered values: B=1.29613161, C=1.125, D=1.125, E=0  fmt "$"#,##0.0
    F  =SUM(B53:D53)   <- as written in F53  fmt "$"#,##0.0
        values: F=3.54613161
    H  entered values: H=7
    G  EMPTY (no value, no formula)
[54] A="Burkina Faso" | I="Extension"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0.0
    F  =SUM(B54:D54)   <- as written in F54  fmt "$"#,##0.0
        values: F=0
    H  entered values: H=8
    G  EMPTY (no value, no formula)
[55] A="Cameroon" | I="Expansion"
    B:E  entered values: B=1.35791719, C=1.214105, D=1.214105, E=0  fmt "$"#,##0.0
    F  =SUM(B55:D55)   <- as written in F55  fmt "$"#,##0.0
        values: F=3.78612719
    H  entered values: H=9
    G  EMPTY (no value, no formula)
[57] A="Source:" | B="[Post-OP] GiveWell's room for more funding analysis for HKI's vitamin A supplementation program (mass campaigns only) [2020]"
```
