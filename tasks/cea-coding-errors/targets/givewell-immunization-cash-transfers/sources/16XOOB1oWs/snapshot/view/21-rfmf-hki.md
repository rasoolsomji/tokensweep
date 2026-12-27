# RFMF_HKI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Helen Keller International's vitamin A supplementation program (mass campaigns only)"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[5] A="Total funding gap"
    B:E  =sum(B10:B15)   <- as written in B5  fmt "$"#,##0.0
        values: B=2.6540488, C=4.125317, D=5.914777, E=12.6941428
[7] A="RFMF by project"
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity Prioritization" | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Nigeria - Niger state" | H="Expansion"
    B:D  entered values: B=0, C=1.016646, D=1.016646  fmt "$"#,##0.0
    E  =SUM(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=2.033292
    G  entered values: G=7
    F  EMPTY (no value, no formula)
[11] A="Nigeria - Plateau state" | H="Expansion"
    B:D  entered values: B=0, C=0.769566, D=0.769566  fmt "$"#,##0.0
    E  =SUM(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=1.539132
    G  entered values: G=7
    F  EMPTY (no value, no formula)
[12] A="Nigeria - Akwa Ibom state" | H="Expansion"
    B:D  entered values: B=0, C=0, D=1.008915  fmt "$"#,##0.0
    E  =SUM(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=1.008915
    G  entered values: G=7
    F  EMPTY (no value, no formula)
[13] A="Nigeria - Adamawa state" | H="Expansion"
    B:D  entered values: B=0, C=0, D=0.780545  fmt "$"#,##0.0
    E  =SUM(B13:D13)   <- as written in E13  fmt "$"#,##0.0
        values: E=0.780545
    G  entered values: G=7
    F  EMPTY (no value, no formula)
[14] A="Kenya" | H="Expansion"
    B:D  entered values: B=1.29613161, C=1.125, D=1.125  fmt "$"#,##0.0
    E  =SUM(B14:D14)   <- as written in E14  fmt "$"#,##0.0
        values: E=3.54613161
    G  entered values: G=7
    F  EMPTY (no value, no formula)
[15] A="Cameroon" | H="Expansion"
    B:D  entered values: B=1.35791719, C=1.214105, D=1.214105  fmt "$"#,##0.0
    E  =SUM(B15:D15)   <- as written in E15  fmt "$"#,##0.0
        values: E=3.78612719
    G  entered values: G=9
    F  EMPTY (no value, no formula)
[17] A="Source:"
[18] A="[Post-OP] GiveWell's room for more funding analysis for HKI's vitamin A supplementation program (mass campaigns only) [2020]"
```
