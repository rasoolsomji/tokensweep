# RFMF_DtW

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Evidence Action's Deworm the World"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[5] A="Total funding gap"
    B:E  =SUM(B10:B1019)   <- as written in B5  fmt "$"#,##0.0
        values: B=0, C=0, D=2.518656958, E=2.518656958
[7] A="RFMF by project" [note]
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity Prioritization" [note] | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Nigeria, Lagos State, program expansion and extension" | G="N/A" | H="Expansion and extension"
    B:D  entered values: B=0, C=0, D=0.2694848662  fmt "$"#,##0.0
    E  =SUM(B10:D10)   <- as written in E10  fmt $0.0
        values: E=0.2694848662
[11] A="Pakistan, program extension" | G="N/A" | H="Extension"
    B:D  entered values: B=0, C=0, D=2.249172092  fmt "$"#,##0.0
    E  =SUM(B11:D11)   <- as written in E11  fmt $0.0
        values: E=2.249172092
[16] A="Source:"
[17] A="[Post-OP] GiveWell's room for more funding analysis for Deworm the World [2020]"
```
