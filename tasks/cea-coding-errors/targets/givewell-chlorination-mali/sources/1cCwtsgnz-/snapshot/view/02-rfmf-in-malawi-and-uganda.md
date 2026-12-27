# RFMF in Malawi and Uganda

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Source"
[2] A="Total additional offices in Malawi" | C="Conversation on the 20th October, 2021 (unpublished)"
    B  entered values: B=10
[3] A="Total additional offices in Uganda, low bound" | C="Conversation on the 20th October, 2021 (unpublished)"
    B  entered values: B=20
[4] A="Total additional offices in Uganda, high bound" | C="Conversation on the 20th October, 2021 (unpublished)"
    B  entered values: B=27
[5] A="Additional offices covered by this grant, per country" | C=""We are recommending expansion that involves creating three new offices in Malawi and three in Uganda." GiveWell, Evidence Action's Dispensers for Safe Water program – General Support (January 2022)"
    B  entered values: B=3
[6] A="Remaining additional offices, Malawi" | C="Calc"
    B  =B2-$B$5   <- as written in B6
        values: B=7
[7] A="Remaining additional offices, Uganda, low bound" | C="Calc"
    B  =B3-$B$5   <- as written in B7
        values: B=17
[8] A="Remaining additional offices, Uganda, high bound" | C="Calc"
    B  =B4-$B$5   <- as written in B8
        values: B=24
[9] A="Maintenance budget per office per year, Malawi" | C="Calc"
    B  ='Grant size'!C8/Costs!B5/B5   <- as written in B9  fmt "$"#,##0
        values: B=1104091.267
[10] A="Maintenance budget per office per year, Uganda" | C="Calc"
    B  ='Grant size'!D8/Costs!C5/B5   <- as written in B10  fmt "$"#,##0
        values: B=1037173.042
[11] A="Total RFMF/year beyond scale covered by current grant, maintenance, Malawi" | C="Calc"
    B  =B9*B6   <- as written in B11  fmt "$"#,##0
        values: B=7728638.867
[12] A="Total RFMF/year, beyond scale covered by current grant, maintenance, Uganda, low bound" | C="Calc"
    B  =$B$10*B7   <- as written in B12  fmt "$"#,##0
        values: B=17631941.71
[13] A="Total RFMF/year, beyond scale covered by current grant, maintenance, Uganda, high bound" | C="Calc"
    B  =$B$10*B8   <- as written in B13  fmt "$"#,##0
        values: B=24892153
[14] A="Set up and exit RFMF, per office, Malawi" | C="Calc"
    B  =('Grant size'!C5+'Grant size'!C11)/B5   <- as written in B14  fmt "$"#,##0
        values: B=3515610.933
[15] A="Set up and exit RFMF, per office, Uganda" | C="Calc"
    B  =('Grant size'!D5+'Grant size'!D11)/B5   <- as written in B15  fmt "$"#,##0
        values: B=3459760.74
[16] A="Set up and exit RFMF, total beyond scale covered by current grant, Malawi" | C="Calc"
    B  =B14*B6   <- as written in B16  fmt "$"#,##0
        values: B=24609276.53
[17] A="Set up and exit RFMF, total beyond scale covered by current grant, Uganda, low bound" | C="Calc"
    B  =$B$15*B7   <- as written in B17  fmt "$"#,##0
        values: B=58815932.58
[18] A="Set up and exit RFMF, total beyond scale covered by current grant, Uganda, high bound" | C="Calc"
    B  =$B$15*B8   <- as written in B18  fmt "$"#,##0
        values: B=83034257.76
[20] A="Total RFMF/year, incl. scale covered by current grant, maintenance, Malawi" | C="Calc"
    B  =B11+'Grant size'!C7/Costs!B5+'Grant size'!C8/Costs!B5   <- as written in B20  fmt "$"#,##0
        values: B=12601475.42
[21] A="Total RFMF/year, incl. scale covered by current grant, maintenance, Uganda, low bound" | C="Calc"
    B  =B12+'Grant size'!D7/Costs!C5+'Grant size'!D8/Costs!C5   <- as written in B21  fmt "$"#,##0
        values: B=22643474.02
[22] A="Total RFMF/year, incl. scale covered by current grant, maintenance, Uganda, high bound" | C="Calc"
    B  =B13+'Grant size'!D7/Costs!C5+'Grant size'!D8/Costs!C5   <- as written in B22  fmt "$"#,##0
        values: B=29903685.32
```
