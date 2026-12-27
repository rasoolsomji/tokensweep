# Program_calcs, 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reach - current footprint"
[2] B="Kenya" | C="Uganda" | D="Malawi" | E="Total" | G="Source"
[3] A="Avg. No. of PEOPLE per Household (including <5 children), 2019" | G="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916680"
    B:D  entered values: B=5.18, C=5.8, D=4.6
[4] A="Avg. No. of Children <5 per Household, 2019" | G="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916681"
    B:D  entered values: B=0.65, C=0.79, D=0.63
[5] A="Avg. No. of Housholds per Dispenser, 2019" | G="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682"
    B:D  entered values: B=23.06, C=44.85, D=39.43
[6] A="Number of Dispensers Present, 2019 (average)" | G=""The average number of dispensers present in 2019 is 18,003 dispensers in Kenya, 5,302 dispensers in Uganda, and 3,728 dispensers in Malawi. These figures vary slightly from the figures we previously reported because they provide a monthly average of the number of dispensers present in 2019 rather than a snapshot of the number of dispensers present in December 2019" Brett Sedgewick, email to GiveW…"
    B:D  entered values: B=18003, C=5302, D=3728  fmt #,##0
[7] A="No. People using water points with a DSW dispenser in 2019" | G="Calc"
    B:D  =B3*B5*B6   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2150472.752, C=1379209.26, D=676177.184
    E  =sum(B7:D7)   <- as written in E7  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=4205859.196
[8] A="No. U5 using water points with a DSW dispenser in 2019"
    B:D  =B4*B5*B6   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=269846.967, C=187857.813, D=92606.8752
    E  =sum(B8:D8)   <- as written in E8  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=550311.6552
[9] A="Adherence rates" | G="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682"
    B:D  entered values: B=0.49, C=0.5951, D=0.6457  fmt 0%
[10] A="No. People drinking water chlorinated by DSW 2019" | G="Calc"
    B:D  =B3*B5*B6*B9   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1053731.649, C=820767.4306, D=436607.6077
    E  =sum(B10:D10)   <- as written in E10  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=2311106.687
[11] A="No. U5 drinking water chlorinated by DSW in 2019" | G="Calc"
    B:D  =B4*B5*B6*B9   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=132225.0138, C=111794.1845, D=59796.25932
    E  =sum(B11:D11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=303815.4577
[12] A="U5 population as a % of total" | G="Calc"
    B:D  =B11/B10   <- as written in B12  fmt 0.00%
        values: B=0.1254826255, C=0.1362068966, D=0.1369565217
[14] A="Reach - expansion"
[15] B="Kenya" | C="Uganda" | D="Malawi" | E="Total"
[16] A="New dispensers per country" | G="https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1998201915&range=B3:D3"
    C:D  entered values: C=12000, D=12000  fmt #,##0
    E  =SUM(B16:D16)   <- as written in E16  fmt #,##0
        values: E=24000
[17] A="No. People using water points with a DSW dispenser" | G="Assumes same demographics as current footprint, 2019"
    B  entered values: B=0
    C:D  =C16*C3*C5   <- as written in C17  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=3121560, D=2176536
    E  =SUM(B17:D17)   <- as written in E17  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=5298096
[18] A="No. U5 using water points with a DSW dispenser" | G="Assumes same demographics as current footprint, 2020"
    B:E  =B16*B4*B5   <- as written in B18  fmt #,##0
        values: B=0, C=425178, D=298090.8, E=0
[19] A="No. People drinking water chlorinated by DSW" | G="Assumes same demographics as current footprint, 2021"
    B  entered values: B=0
    C:D  =C17*C9   <- as written in C19  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1857640.356, D=1405389.295
    E  =SUM(B19:D19)   <- as written in E19  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=3263029.651
[20] A="No. U5 drinking water chlorinated by DSW" | G="Assumes same demographics as current footprint, 2022"
    B  entered values: B=0
    C:D  =C18*C9   <- as written in C20  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=253023.4278, D=192477.2296
    E  =SUM(B20:D20)   <- as written in E20  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=445500.6574
```
