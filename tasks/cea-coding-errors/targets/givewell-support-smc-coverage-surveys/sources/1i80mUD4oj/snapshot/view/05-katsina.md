# Katsina

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="KATSINA COVERAGE SUMMARY"
[2] A="LGA" | B="Targets" | C="Received SP +AQ"
[3] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage"
[4] B="3- 59 M" | C="3-11 M" | D="12-59 M"
[5] A="Maiadua"
    B:D  entered values: B=50623, C=9047, D=31105  fmt #,##0
    E  =C5+D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40152
    F  =E5/B5   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7931572605
[6] A="Dutsi"
    B:D  entered values: B=45642, C=10129, D=35815  fmt #,##0
    E  =C6+D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=45944
    F  =E6/B6   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.006616713
[7] A="Mashi"
    B:D  entered values: B=64599, C=15608, D=56960  fmt #,##0
    E  =C7+D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=72568
    F  =E7/B7   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.123361043
[8] A="Baure"
    B:D  entered values: B=64869.53821, C=7947, D=29663  fmt #,##0
    E  =C8+D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=37610
    F  =E8/B8   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.5797790617
[9] A="Total Cycle 1"
    B:E  =SUM(B5:B8)   <- as written in B9  fmt #,##0
        values: B=225733.5382, C=42731, D=153543, E=196274
    F  entered values: F=0.869  fmt 0.0%
[11] A="Maiadua"
    B:D  entered values: B=50623, C=8946, D=38720  fmt #,##0
    E  =C11+D11   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47666
    F  =E11/B11   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9415878158
[12] A="Dutsi"
    B:D  entered values: B=45642, C=6194, D=25045  fmt #,##0
    E  =C12+D12   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=31239
    F  =E12/B12   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6844353885
[13] A="Mashi"
    B:D  entered values: B=64599, C=7303, D=37049  fmt #,##0
    E  =C13+D13   <- as written in E13  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=44352
    F  =E13/B13   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6865740956
[14] A="Baure"
    B:D  entered values: B=64869.53821, C=2870, D=27775  fmt #,##0
    E  =C14+D14   <- as written in E14  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=30645
    F  =E14/B14   <- as written in F14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.4724097141
[15] A="Total Cycle 2"
    B:E  =SUM(B11:B14)   <- as written in B15  fmt #,##0
        values: B=225733.5382, C=25313, D=128589, E=153902
    F  entered values: F=0.682  fmt 0.0%
[17] A="Maiadua"
    B:D  entered values: B=50623, C=9398, D=38529  fmt #,##0
    E  =C17+D17   <- as written in E17  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47927
    F  =E17/B17   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9467435751
[18] A="Dutsi"
    B:D  entered values: B=45642, C=5230, D=26280  fmt #,##0
    E  =C18+D18   <- as written in E18  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=31510
    F  =E18/B18   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6903729022
[19] A="Mashi"
    B:D  entered values: B=64599, C=10057, D=47658  fmt #,##0
    E  =C19+D19   <- as written in E19  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=57715
    F  =E19/B19   <- as written in F19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8934348829
[20] A="Baure"
    B:D  entered values: B=64869.53821, C=3660, D=36995  fmt #,##0
    E  =C20+D20   <- as written in E20  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40655
    F  =E20/B20   <- as written in F20  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6267194298
[21] A="Total Cycle 3"
    B:E  =SUM(B17:B20)   <- as written in B21  fmt #,##0
        values: B=225733.5382, C=28345, D=149462, E=177807
    F  entered values: F=0.788  fmt 0.0%
[23] A="Maiadua"
    B:D  entered values: B=50623, C=9776, D=37896  fmt #,##0
    E  =C23+D23   <- as written in E23  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47672
    F  =E23/B23   <- as written in F23  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.941706339
[24] A="Dutsi"
    B:D  entered values: B=45642, C=4997, D=25866  fmt #,##0
    E  =C24+D24   <- as written in E24  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=30863
    F  =E24/B24   <- as written in F24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6761973621
[25] A="Mashi"
    B:D  entered values: B=64599, C=10156, D=56838  fmt #,##0
    E  =C25+D25   <- as written in E25  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=66994
    F  =E25/B25   <- as written in F25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.037074877
[26] A="Baure"
    B:D  entered values: B=64869.53821, C=3746, D=44823  fmt #,##0
    E  =C26+D26   <- as written in E26  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=48569
    F  =E26/B26   <- as written in F26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7487181401
[27] A="Total Cycle 4"
    B:E  =SUM(B23:B26)   <- as written in B27  fmt #,##0
        values: B=225733.5382, C=28675, D=165423, E=194098
    F  entered values: F=0.86  fmt 0.0%
```
