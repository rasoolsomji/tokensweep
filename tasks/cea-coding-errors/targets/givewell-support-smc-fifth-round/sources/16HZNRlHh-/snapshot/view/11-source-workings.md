# Source Workings

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Burkina Faso" [note]
[2] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[3]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B3   <- as written in B3  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2020000
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =F3/((B3*C3*4)+(B3*D3*5))   <- as written in E3  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.012656228
    F  ='Source 2021-24 projections'!E3   <- as written in F3  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=8795932
[4] G="Increase of 0.05 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G3   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2090000
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E3+0.05   <- as written in E4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.062656228
    F  =E4*((B4*C4*4)+(B4*D4*5))   <- as written in F4  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=9550091.525
[5] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J3   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2163150
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E4   <- as written in E5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.062656228
    F  =E5*((B5*C5*4)+(B5*D5*5))   <- as written in F5  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=9884344.728
[6] G="Decrease of 0.03 per unit as procurement of devices not needed"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M3   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2238860.25
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E5-0.03   <- as written in E6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.032656228
    F  =E6*((B6*C6*4)+(B6*D6*5))   <- as written in F6  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=9941483.821
[9] A="Chad"
[10] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[11]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B4   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1080000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F11/((B11*C11*4)+(B11*D11*5))   <- as written in E11  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.153695898
    F  ='Source 2021-24 projections'!E4   <- as written in F11  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4983966.278
[12] G="Reduction of 0.03 per unit due to cost efficiencies"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G4   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1120000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E11-0.03   <- as written in E12  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.123695898
    F  =E12*((B12*C12*4)+(B12*D12*5))   <- as written in F12  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5034157.622
[13] G="Reduction of 0.03 per unit due to cost efficiencies, but increase of 0.02 to support roll-out of digital platform"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J4   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1159200
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E12-0.01   <- as written in E13  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.113695898
    F  =E13*((B13*C13*4)+(B13*D13*5))   <- as written in F13  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5163985.138
[14] G="Increase of 0.03 per unit to support roll-out of digital platfrom"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M4   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1199772
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E13+0.03   <- as written in E14  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.143695898
    F  =E14*((B14*C14*4)+(B14*D14*5))   <- as written in F14  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5488697.258
[17] A="Mozambique"
[18] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[19] A="2021/22" | G="As per M&P Jun 21 - Jun 22"
    B  ='Source 2021-24 projections'!B5   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=110000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F19/((B19*C19*4)+(B19*D19*5))   <- as written in E19  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=7.624990909
    F  entered values: F=3354996  fmt #,##0
[20] A="2022/23" | G="Major reduction in cost per unit due to economies of scale"
    B  ='Source 2021-24 projections'!G5   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1030000
    C:E  entered values: C=1, D=0, E=2  fmt #,##0.00
    F  =E20*((B20*C20*4)+(B20*D20*5))   <- as written in F20  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=8240000
[21] A="2023/24" | G="Further reduction in cost per unit due to cost efficiencies"
    B  ='Source 2021-24 projections'!J5   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2000000
    C:E  entered values: C=1, D=0, E=1.5  fmt #,##0.00
    F  =E21*((B21*C21*4)+(B21*D21*5))   <- as written in F21  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=12000000
[22] A="2024/25" | G="Unit cost remains unchanged compared with previous year"
    B  ='Source 2021-24 projections'!M5   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2070000
    C:E  entered values: C=1, D=0, E=1.5  fmt #,##0.00
    F  =E22*((B22*C22*4)+(B22*D22*5))   <- as written in F22  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=12420000
[25] A="Nigeria"
[26] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[27]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B6   <- as written in B27  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6080000
    C:D  entered values: C=0.54, D=0.46  fmt #,##0.00
    E  =F27/((B27*C27*4)+(B27*D27*5))   <- as written in E27  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9157017052
    F  ='Source 2021-24 projections'!E6   <- as written in F27  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=24830900
[28] G="Increase of 0.02 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G6   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7000000
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E27+0.02   <- as written in E28  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9357017052
    F  =E28*((B28*C28*4)+(B28*D28*5))   <- as written in F28  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=29802099.31
[29] G="Increase of 0.03 per unit to support phased roll-out of digital platfrom"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J6   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7210000
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E28+0.03   <- as written in E29  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9657017052
    F  =E29*((B29*C29*4)+(B29*D29*5))   <- as written in F29  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=31680327.29
[30] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M6   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7440000
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E29   <- as written in E30  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9657017052
    F  =E30*((B30*C30*4)+(B30*D30*5))   <- as written in F30  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=32690934.12
[33] A="Togo"
[34] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[35]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B7   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=490000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F35/((B35*C35*4)+(B35*D35*5))   <- as written in E35  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.6057153061
    F  ='Source 2021-24 projections'!E7   <- as written in F35  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1187202
[36] G="Increase of 0.05 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G7   <- as written in B36  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=500000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E35+0.05   <- as written in E36  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.6557153061
    F  =E36*((B36*C36*4)+(B36*D36*5))   <- as written in F36  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1311430.612
[37] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J7   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=510000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E36   <- as written in E37  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.6557153061
    F  =E37*((B37*C37*4)+(B37*D37*5))   <- as written in F37  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1337659.224
[38] G="Decrease of 0.03 per unit as procurement of devices not needed"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M7   <- as written in B38  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=530000
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E37-0.03   <- as written in E38  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.6257153061
    F  =E38*((B38*C38*4)+(B38*D38*5))   <- as written in F38  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1326516.449
[41] A="Uganda"
[42] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[43]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B8   <- as written in B43  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75000
    C:D  entered values: C=0, D=1  fmt #,##0.00
    E  =F43/((B43*C43*4)+(B43*D43*5))   <- as written in E43  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=2.829670507
    F  ='Source 2021-24 projections'!E8   <- as written in F43  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1061126.44
[44] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G8   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=125000
    C:D  entered values: C=0, D=1  fmt #,##0.00
    E  =E43   <- as written in E44  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=2.829670507
    F  =E44*((B44*C44*4)+(B44*D44*5))   <- as written in F44  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1768544.067
[45] G="Major reduction in cost per unit due to economies of scale"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J8   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=350000
    C:E  entered values: C=0, D=1, E=1.5  fmt #,##0.00
    F  =E45*((B45*C45*4)+(B45*D45*5))   <- as written in F45  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2625000
[46] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M8   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=360000
    C:E  entered values: C=0, D=1, E=1.5  fmt #,##0.00
    F  =E46*((B46*C46*4)+(B46*D46*5))   <- as written in F46  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2700000
[49] A="New country"
[50] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[51]
    A  entered values: A=2021
    B  ='Source 2021-24 projections'!B9   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:E  entered values: C=0.5, D=0.5, E=0  fmt #,##0.00
    F  ='Source 2021-24 projections'!E16   <- as written in F51  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=
[52] G="Scoping costs"
    A  entered values: A=2022
    B  ='Source 2021-24 projections'!G9   <- as written in B52  fmt #,##0
        values: B=0
    C:E  entered values: C=0.5, D=0.5, E=0  fmt #,##0.00
    F  entered values: F=200000  fmt #,##0
[53] G="High cost per unit due to start up costs"
    A  entered values: A=2023
    B  ='Source 2021-24 projections'!J9   <- as written in B53  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=150000
    C:E  entered values: C=0.5, D=0.5, E=2  fmt #,##0.00
    F  =E53*((B53*C53*4)+(B53*D53*5))   <- as written in F53  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=1350000
[54] G="Cost reductions due to cost efficiencies"
    A  entered values: A=2024
    B  ='Source 2021-24 projections'!M9   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1000000
    C:E  entered values: C=0.5, D=0.5, E=1.5  fmt #,##0.00
    F  =E54*((B54*C54*4)+(B54*D54*5))   <- as written in F54  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=6750000
```
