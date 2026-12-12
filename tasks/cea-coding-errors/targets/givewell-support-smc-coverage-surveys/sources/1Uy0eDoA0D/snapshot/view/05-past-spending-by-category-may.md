# Past spending by category, May 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium spending of GiveWell-directed funds on SMC in the period May 2017 to February 2018"
[2] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Summary_Update_May_2018_GiveWell_v2.pdf"
[4] B="Actuals" | C="Committed" | D="Total"
[5] A="SMC activities"
[6] A="Nigeria SMC activities (GiveWell Districts + ACCESS-SMC Support)" | C="-"
    B  entered values: B=515456  fmt "$"#,##0
    D  =sum(B6:C6)   <- as written in D6  fmt "$"#,##0
        values: D=515456
[7] A="Nigeria Management costs" | C="-"
    B  entered values: B=149817  fmt "$"#,##0
    D  =sum(B7:C7)   <- as written in D7  fmt "$"#,##0
        values: D=149817
[8] A="Burkina Faso SMC activities (GiveWell Districts + ACCESS-SMC Support)" | C="-"
    B  entered values: B=841856  fmt "$"#,##0
    D  =sum(B8:C8)   <- as written in D8  fmt "$"#,##0
        values: D=841856
[9] A="Burkina Faso Management costs" | C="-"
    B  entered values: B=68099  fmt "$"#,##0
    D  =sum(B9:C9)   <- as written in D9  fmt "$"#,##0
        values: D=68099
[10] A="Chad SMC activities (GiveWell Districts + ACCESS-SMC Support)" | C="-"
    B  entered values: B=73397  fmt "$"#,##0
    D  =sum(B10:C10)   <- as written in D10  fmt "$"#,##0
        values: D=73397
[11] A="Chad Management costs" | C="-"
    B  entered values: B=48880  fmt "$"#,##0
    D  =sum(B11:C11)   <- as written in D11  fmt "$"#,##0
        values: D=48880
[12] A="Guinea Bissau "GiveWell Districts""
    B:C  entered values: B=272853, C=66224  fmt "$"#,##0
    D  =sum(B12:C12)   <- as written in D12  fmt "$"#,##0
        values: D=339077
[13] A="Total"
    D  =sum(D6:D12)   <- as written in D13  fmt "$"#,##0
        values: D=2036582
[15] A="Drugs procurement & delivery"
    B  entered values: B=536550  fmt "$"#,##0
    D  =sum(B15:C15)   <- as written in D15  fmt "$"#,##0
        values: D=536550
[17] A="Coverage evaluations and other monitoring support"
[18] A="Nigeria Coverage evaluation"
    B:C  entered values: B=137845, C=26830  fmt "$"#,##0
    D  =sum(B18:C18)   <- as written in D18  fmt "$"#,##0
        values: D=164675
[19] A="Burkina Faso Coverage evaluation"
    B:C  entered values: B=59464, C=21933  fmt "$"#,##0
    D  =sum(B19:C19)   <- as written in D19  fmt "$"#,##0
        values: D=81397
[20] A="Chad Coverage evaluation" | C="-"
    B  entered values: B=54352  fmt "$"#,##0
    D  =sum(B20:C20)   <- as written in D20  fmt "$"#,##0
        values: D=54352
[21] A="LSHTM TA Work on coverage surveys"
    B:C  entered values: B=205710, C=122521  fmt "$"#,##0
    D  =sum(B21:C21)   <- as written in D21  fmt "$"#,##0
        values: D=328231
[22] A="Monitoring support in ACCESS-SMC areas"
    B  entered values: B=75437  fmt "$"#,##0
    D  =sum(B22:C22)   <- as written in D22  fmt "$"#,##0
        values: D=75437
[23] A="Total"
    D  =sum(D18:D22)   <- as written in D23  fmt "$"#,##0
        values: D=704092
[25] A="Management and Coordination Costs"
    B  entered values: B=55021  fmt "$"#,##0
    D  =sum(B25:C25)   <- as written in D25  fmt "$"#,##0
        values: D=55021
[27] A="Overheads"
    B:C  entered values: B=409474, C=23751  fmt "$"#,##0
    D  =sum(B27:C27)   <- as written in D27  fmt "$"#,##0
        values: D=433225
[29] A="Grand total estimate"
    B:C  entered values: B=3504211, C=261258  fmt "$"#,##0
    D  =sum(B29:C29)   <- as written in D29  fmt "$"#,##0
        values: D=3765469
[31] A="Percentage of total spending - added by GiveWell"
[32] A="SMC activities"
    B  =D13/D29   <- as written in B32  fmt 0%
        values: B=0.5408574603
[33] A="Drugs procurement and delivery"
    B  =D15/D29   <- as written in B33  fmt 0%
        values: B=0.1424922101
[34] A="Coverage evaluations and other monitoring support"
    B  =D23/D29   <- as written in B34  fmt 0%
        values: B=0.1869865347
[35] A="Management and co-ordination costs"
    B  =D25/D29   <- as written in B35  fmt 0%
        values: B=0.01461199123
[36] A="Overheads"
    B  =D27/D29   <- as written in B36  fmt 0%
        values: B=0.1150520692
```
