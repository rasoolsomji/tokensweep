# RFMF_NI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Helen Keller International's vitamin A supplementation program (mass campaigns only)"
[2] A="Total RFMF"
[3] B="Size of gap ($MM)"
[4] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[5] A="Total funding gap"
    B:E  =sum(B10:B16)   <- as written in B5  fmt "$"#,##0.0
        values: B=11.4, C=7.898436376, D=8.324401883, E=27.62283826
[7] A="RFMF by project"
[8] B="Size of gap ($MM)"
[9] A="Project" | E="Total" | G="Charity Prioritization" | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Scale up in Northern Nigeria" | G="n/a" | H="Expansion"
    B:D  entered values: B=11.4, C=7.898436376, D=8.324401883  fmt "$"#,##0.0
    E  =sum(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=27.62283826
[13] A="Source:"
[14] A="GiveWell's 2020 room for more funding analysis for New Incentives"
```
