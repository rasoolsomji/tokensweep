# RFMF_MC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Malaria Consortium's SMC program"
[3] A="Total RFMF (millions USD)"
[5] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[6] A="Total funding gap"
    B:E  =sum(B11:B24)   <- as written in B6  fmt "$"#,##0.0
        values: B=0, C=0.6494476932, D=11.45665274, E=12.10610043
[8] A="RFMF by project (millions USD)"
[9] B="Size of gap ($MM)"
[10] A="Project" | E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[11] A="Expansion in Chad in 2022"
    B:D  entered values: B=0, C=0.6494476932, D=0  fmt "$"#,##0.0
    E  =sum(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=0.6494476932
[12] A="Maintain 2020 scale in Chad in 2023"
    B:D  entered values: B=0, C=0, D=6.662133693  fmt "$"#,##0.0
    E  =sum(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=6.662133693
[13] A="Maintain 2021 expansion in Burkina Faso in 2023"
    B:D  entered values: B=0, C=0, D=0.4532304839  fmt "$"#,##0.0
    E  =sum(B13:D13)   <- as written in E13  fmt "$"#,##0.0
        values: E=0.4532304839
[14] A="Maintain 2021 expansion in Chad in 2023"
    B:D  entered values: B=0, C=0, D=0.4402435891  fmt "$"#,##0.0
    E  =sum(B14:D14)   <- as written in E14  fmt "$"#,##0.0
        values: E=0.4402435891
[15] A="Maintain 2021 expansion in Nigeria in 2023"
    B:D  entered values: B=0, C=0, D=3.238659826  fmt "$"#,##0.0
    E  =sum(B15:D15)   <- as written in E15  fmt "$"#,##0.0
        values: E=3.238659826
[16] A="Maintain 2022 expansion in Chad in 2023"
    B:D  entered values: B=0, C=0, D=0.6623851492  fmt "$"#,##0.0
    E  =sum(B16:D16)   <- as written in E16  fmt "$"#,##0.0
        values: E=0.6623851492
[19] A="Source:" | B="[Q1 2021] GiveWell's room for more funding analysis for Malaria Consortium's SMC program"
```
