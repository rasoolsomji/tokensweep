# RFMF_AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Against Malaria Foundation"
[3] A="Total RFMF"
[4] B="Size of gap ($MM)"
[5] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[6] A="Total funding gap"
    B:D  =sum(B12)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=0, C=0, D=0.913452
    E  =sum(B6:D6)   <- as written in E6  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: E=0.913452
[8] A="RFMF by project"
[10] B="Size of gap ($MM)"
[11] A="Project" | E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[12] A="DRC distributions"
    B:C  entered values: B=0, C=0  fmt $0.0
    D  =D26-D19   <- as written in D12  (pattern 1 of 2 in this row)  fmt $0.0
        values: D=0.913452
    E  =sum(B12:D12)   <- as written in E12  (pattern 2 of 2 in this row)  fmt $0.0
        values: E=0.913452
[15] A="Sources for RFMF information"
[17] B="Size of grant ($MM)"
[18] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[19] A="DRC distributions (April 2021 funding allocation)"
    B:D  entered values: B=0, C=0, D=1.9589  fmt $0.0
    E  =sum(B19:D19)   <- as written in E19  fmt $0.0
        values: E=1.9589
[21] A="Source:" | B="2021 GiveWell cost-effectiveness analysis — version 1 [change 6 archive]"
[24] B="Size of gap ($MM)"
[25] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[26] A="DRC distributions"
    B:D  entered values: B=0, C=0, D=2.872352  fmt $0.0
    E  =sum(B26:D26)   <- as written in E26  fmt $0.0
        values: E=2.872352
[28] A="Source:" | B="GiveWell's room for more funding analysis for AMF [March 2021]"
```
