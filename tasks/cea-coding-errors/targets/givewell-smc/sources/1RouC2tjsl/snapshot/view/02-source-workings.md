# Source Workings

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Burkina Faso"
[2] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[3]
    A  entered values: A=2021
    B,F  entered values: B=2020000, F=8795932  fmt #,##0
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =F3/((B3*C3*4)+(B3*D3*5))   <- as written in E3  fmt #,##0.00
        values: E=1.012656228
[4] G="Increase of 0.05 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B,F  entered values: B=2090000, F=9550091.525  fmt #,##0
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E3+0.05   <- as written in E4  fmt #,##0.00
        values: E=1.062656228
[5] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2023
    B,F  entered values: B=1670000, F=7630934.376  fmt #,##0
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E4   <- as written in E5  fmt #,##0.00
        values: E=1.062656228
[6] G="Decrease of 0.03 per unit as procurement of devices not needed"
    A  entered values: A=2024
    B,F  entered values: B=1730000, F=7681929.683  fmt #,##0
    C:D  entered values: C=0.7, D=0.3  fmt #,##0.00
    E  =E5-0.03   <- as written in E6  fmt #,##0.00
        values: E=1.032656228
[9] A="Chad"
[10] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[11]
    A  entered values: A=2021
    B,F  entered values: B=1080000, F=4983966.278  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F11/((B11*C11*4)+(B11*D11*5))   <- as written in E11  fmt #,##0.00
        values: E=1.153695898
[12] G="Reduction of 0.03 per unit due to cost efficiencies"
    A  entered values: A=2022
    B,F  entered values: B=1120000, F=5034157.622  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E11-0.03   <- as written in E12  fmt #,##0.00
        values: E=1.123695898
[13] G="Reduction of 0.03 per unit due to cost efficiencies, but increase of 0.02 to support roll-out of digital platform"
    A  entered values: A=2023
    B,F  entered values: B=900000, F=4009305.232  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E12-0.01   <- as written in E13  fmt #,##0.00
        values: E=1.113695898
[14] G="Increase of 0.03 per unit to support roll-out of digital platfrom"
    A  entered values: A=2024
    B,F  entered values: B=930000, F=4254548.739  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E13+0.03   <- as written in E14  fmt #,##0.00
        values: E=1.143695898
[17] A="Mozambique"
[18] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[19] A="2021/22" | G="As per M&P Jun 21 - Jun 22"
    B,F  entered values: B=110000, F=3354996  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F19/((B19*C19*4)+(B19*D19*5))   <- as written in E19  fmt #,##0.00
        values: E=7.624990909
[20] A="2022/23" | G="Major reduction in cost per unit due to economies of scale"
    B  entered values: B=1030000  fmt #,##0
    C:E  entered values: C=1, D=0, E=2  fmt #,##0.00
    F  =E20*((B20*C20*4)+(B20*D20*5))   <- as written in F20  fmt #,##0
        values: F=8240000
[21] A="2023/24" | G="Further reduction in cost per unit due to cost efficiencies"
    B  entered values: B=2000000  fmt #,##0
    C:E  entered values: C=1, D=0, E=1.5  fmt #,##0.00
    F  =E21*((B21*C21*4)+(B21*D21*5))   <- as written in F21  fmt #,##0
        values: F=12000000
[22] A="2024/25" | G="Unit cost remains unchanged compared with previous year"
    B  entered values: B=2070000  fmt #,##0
    C:E  entered values: C=1, D=0, E=1.5  fmt #,##0.00
    F  =E22*((B22*C22*4)+(B22*D22*5))   <- as written in F22  fmt #,##0
        values: F=12420000
[25] A="Nigeria"
[26] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[27]
    A  entered values: A=2021
    B,F  entered values: B=6080000, F=24830900  fmt #,##0
    C:D  entered values: C=0.54, D=0.46  fmt #,##0.00
    E  =F27/((B27*C27*4)+(B27*D27*5))   <- as written in E27  fmt #,##0.00
        values: E=0.9157017052
[28] G="Increase of 0.02 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B,F  entered values: B=7000000, F=29802099  fmt #,##0
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E27+0.02   <- as written in E28  fmt #,##0.00
        values: E=0.9357017052
[29] G="Increase of 0.03 per unit to support phased roll-out of digital platfrom"
    A  entered values: A=2023
    B,F  entered values: B=7210000, F=31680327  fmt #,##0
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E28+0.03   <- as written in E29  fmt #,##0.00
        values: E=0.9657017052
[30] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2024
    B,F  entered values: B=7440000, F=32690934  fmt #,##0
    C:D  entered values: C=0.45, D=0.55  fmt #,##0.00
    E  =E29   <- as written in E30  fmt #,##0.00
        values: E=0.9657017052
[33] A="Togo"
[34] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[35]
    A  entered values: A=2021
    B,F  entered values: B=490000, F=1187202  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =F35/((B35*C35*4)+(B35*D35*5))   <- as written in E35  fmt #,##0.00
        values: E=0.6057153061
[36] G="Increase of 0.05 per unit to support roll-out of digital platfrom"
    A  entered values: A=2022
    B,F  entered values: B=500000, F=1311430.612  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E35+0.05   <- as written in E36  fmt #,##0.00
        values: E=0.6557153061
[37] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2023
    B,F  entered values: B=510000, F=1337659.224  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E36   <- as written in E37  fmt #,##0.00
        values: E=0.6557153061
[38] G="Decrease of 0.03 per unit as procurement of devices not needed"
    A  entered values: A=2024
    B,F  entered values: B=530000, F=1326516.449  fmt #,##0
    C:D  entered values: C=1, D=0  fmt #,##0.00
    E  =E37-0.03   <- as written in E38  fmt #,##0.00
        values: E=0.6257153061
[41] A="Uganda"
[42] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[43]
    A  entered values: A=2021
    B,F  entered values: B=75000, F=1187202  fmt #,##0
    C:D  entered values: C=0, D=1  fmt #,##0.00
    E  =F43/((B43*C43*4)+(B43*D43*5))   <- as written in E43  fmt #,##0.00
        values: E=3.165872
[44] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2022
    B  entered values: B=125000  fmt #,##0
    C:D  entered values: C=0, D=1  fmt #,##0.00
    E  =E43   <- as written in E44  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: E=3.165872
    F  =E44*((B44*C44*4)+(B44*D44*5))   <- as written in F44  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=1978670
[45] G="Major reduction in cost per unit due to economies of scale"
    A  entered values: A=2023
    B  entered values: B=350000  fmt #,##0
    C:E  entered values: C=0, D=1, E=1.5  fmt #,##0.00
    F  =E45*((B45*C45*4)+(B45*D45*5))   <- as written in F45  fmt #,##0
        values: F=2625000
[46] G="Unit cost remains unchanged compared with previous year"
    A  entered values: A=2024
    B  entered values: B=360000  fmt #,##0
    C:E  entered values: C=0, D=1, E=1.5  fmt #,##0.00
    F  =E46*((B46*C46*4)+(B46*D46*5))   <- as written in F46  fmt #,##0
        values: F=2700000
[49] A="New country"
[50] A="Year" | B="Target population" | C="% 4 cycles" | D="% 5 cycles" | E="Cost per child and cycle" | F="Annual budget" | G="Assumptions"
[51]
    A  entered values: A=2021
    B  entered values: B=0  fmt #,##0
    C:E  entered values: C=0.5, D=0.5, E=0  fmt #,##0.00
[52] G="Scoping costs"
    A  entered values: A=2022
    B,F  entered values: B=0, F=200000  fmt #,##0
    C:E  entered values: C=0.5, D=0.5, E=0  fmt #,##0.00
[53] G="High cost per unit due to start up costs"
    A  entered values: A=2023
    B  entered values: B=150000  fmt #,##0
    C:E  entered values: C=0.5, D=0.5, E=2  fmt #,##0.00
    F  =E53*((B53*C53*4)+(B53*D53*5))   <- as written in F53  fmt #,##0
        values: F=1350000
[54] G="Cost reductions due to cost efficiencies"
    A  entered values: A=2024
    B  entered values: B=1000000  fmt #,##0
    C:E  entered values: C=0.5, D=0.5, E=1.5  fmt #,##0.00
    F  =E54*((B54*C54*4)+(B54*D54*5))   <- as written in F54  fmt #,##0
        values: F=6750000
[57] A="Source:" | B="https://docs.google.com/spreadsheets/d/16HZNRlHh-5S-i7mvlPIVZuCt_6XLaQ7xYPFORVQSEk4/edit#gid=1047447528"
```
