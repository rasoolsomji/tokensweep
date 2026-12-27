# RFMF_SCI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: SCI"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] B="2021-22" | C="2022-23" | D="2023-24" | E="Total"
[5] A="Total funding gap"
    B:E  =sum(B10:B13)   <- as written in B5  fmt "$"#,##0.0
        values: B=0, C=5.961917688, D=16.95354643, E=22.91546412
[7] A="RFMF by project"
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity prioritization" | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Maintenance of 2021 scale" | H="Extension"
    B:D  entered values: B=0, C=0.02909160767, D=10.12794527  fmt "$"#,##0.0
    E  =SUM(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=10.15703688
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[11] A="Expansion in 2022" | H="Expansion"
    B:D  entered values: B=0, C=5.93282608, D=0  fmt "$"#,##0.0
    E  =SUM(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=5.93282608
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[12] A="Maintenance of 2022 expansion" | H="Extension"
    B:D  entered values: B=0, C=0, D=5.327941173  fmt "$"#,##0.0
    E  =SUM(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=5.327941173
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[13] A="Expansion in 2023" | H="Expansion"
    B:D  entered values: B=0, C=0, D=1.497659985  fmt "$"#,##0.0
    E  =SUM(B13:D13)   <- as written in E13  fmt "$"#,##0.0
        values: E=1.497659985
    G  entered values: G=4
    F  EMPTY (no value, no formula)
[17] A="Source:"
[18] A="[Post-OP] GiveWell's room for more funding analysis for SCI Foundation [2020]"
```
