# RFMF_Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Sightsavers' deworming program"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] B="2021-22" | C="2022-23" | D="2023-24" | E="Total"
[5] A="Total funding gap"
    B:E  =SUM(B10:B1003)   <- as written in B5  fmt "$"#,##0.0
        values: B=3.482155912, C=1.649483007, D=2.469824023, E=7.601462942
[7] A="RFMF by project" [note]
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity Prioritization" | H="Expansion or extension?" [note]
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Senegal" | H="Expansion"
    B:D  entered values: B=0.3416582934, C=0.4335517963, D=0.5211497774  fmt "$"#,##0.0
    E  =sum(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=1.296359867
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[11] A="Nigeria impact assessment surveys" | H="N/A"
    B:D  entered values: B=0.5593975047, C=0.2159576039, D=0.1456687839  fmt "$"#,##0.0
    E  =sum(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=0.9210238924
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[12] A="Chad" | H="Expansion"
    B:D  entered values: B=2.581100114, C=0.9999736071, D=1.803005462  fmt "$"#,##0.0
    E  =sum(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=5.384079182
    G  entered values: G=5
    F  EMPTY (no value, no formula)
[16] A="Source:"
[17] A="[Post-OP] GiveWell's room for more funding analysis for Sightsavers' deworming program [2020]"
```
