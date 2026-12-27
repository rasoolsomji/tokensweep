# RFMF_GD

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: GiveDirectly"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[5] A="Total funding gap"
    B:E  =SUM(B10:B1008)   <- as written in B5  fmt "$"#,##0.0
        values: B=110.0712176, C=146.689808, D=198.689808, E=455.4508336
[7] A="RFMF by project" [note]
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity Prioritization" | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Maintain rolling programs" | H="Extension"
    B:D  entered values: B=10.07121759, C=6.689808, D=6.689808  fmt "$"#,##0.0
    E  =SUM(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=23.45083359
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[11] A="Scale rolling programs" | H="Expansion"
    B:D  entered values: B=88, C=117, D=154  fmt "$"#,##0.0
    E  =SUM(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=359
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[12] A="Expand to new countries" | H="Expansion"
    B:D  entered values: B=12, C=23, D=38  fmt "$"#,##0.0
    E  =SUM(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=73
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[14] A="Source:"
[15] A="[Post-OP] GiveWell's 2020 room for more funding analysis of GiveDirectly"
```
