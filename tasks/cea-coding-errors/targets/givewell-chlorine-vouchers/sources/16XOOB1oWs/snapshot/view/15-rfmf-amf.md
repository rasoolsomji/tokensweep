# RFMF_AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Against Malaria Foundation"
[3] A="Total RFMF"
[4] B="Size of gap ($MM)"
[5] B="2020-21" | E="Total"
    C:D  entered values: C=2022, D=2023
[6] A="Total funding gap"
    B:E  =SUM(B12:B)   <- as written in B6  fmt "$"#,##0.0
        values: B=0, C=0, D=37.80389109, E=37.80389109
[8] A="RFMF by project" [note]
[9] A="Here, we present AMF’s room for more funding by the year in which distributions are scheduled to occur. We expect that AMF will need to commit funding to these distributions about 18 months in advance, meaning that AMF will require additional funding sooner than what is represented here."
[10] B="Size of gap ($MM)"
[11] A="Project" | E="Total" | G="Charity Prioritization" | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[12] A="Current countries of operation, distributions in 2021-23" | H="Extension"
    B:D  entered values: B=0, C=0, D=37.80389109  fmt $0.0
    E  =SUM(B12:D12)   <- as written in E12  fmt $0.0
        values: E=37.80389109
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[16] A="Source:"
[17] A="[Post-OP] GiveWell's room for more funding analysis for AMF [2020]"
```
