# Country

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[2] A="[ARCHIVE] Average household size"
    B:C,E:F  entered values: B=3.85, C=4.28, E=4.33, F=6.25
    D  EMPTY (no value, no formula)
[3] A="Demographics"
[4] A="Average rural household size"
    B:F  entered values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[5] A="Fertility rate per woman"
    B:C,E:F  entered values: B=3.9, C=4.7, E=4.3, F=5.9
    D  EMPTY (no value, no formula)
[6] A="Percent of rural population under 5"
    B:C,E:F  entered values: B=0.129, C=0.154, E=0.149, F=0.184  fmt 0.0%
    D  EMPTY (no value, no formula)
[8] A="Consumption - RCT data"
[9] A="Annual consumption per capita (nominal)"
    B  =(2536/B4)/1.871   <- as written in B9  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=322.7202158
    C  =((13.96+19.18)/C4)*12   <- as written in C9  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=88.37333333
    E  =10.7*12   <- as written in E9  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=128.4
    F  =((249.02*12)/F4)/(2828/1000)   <- as written in F9  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: F=220.1379066
    D  EMPTY (no value, no formula)
[11] A="Consumption - Gov't data" [note]
[12] A="Annual consumption per capita (local currency)"
    B:C,E:F  entered values: B=40776, C=76823, E=86000, F=366372  fmt #,##0
    D  EMPTY (no value, no formula)
[13] A="Annual consumption per capita (nominal)"
    B  =B12/109.7   <- as written in B13  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=371.704649
    C  =C12/744   <- as written in C13  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=103.2567204
    E  =E12/685   <- as written in E13  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=125.5474453
    F  =F12/1708   <- as written in F13  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: F=214.5035129
    D  EMPTY (no value, no formula)
[14] A="Annual consumption per capita (PPP)"
    B  =B12/46.41   <- as written in B14  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=878.6037492
    C  =C12/306.03   <- as written in C14  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=251.0309447
    E  =E12/265.95   <- as written in E14  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=323.3690543
    F  =F12/835.65   <- as written in F14  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: F=438.4275714
    D  EMPTY (no value, no formula)
[16] A="Income - GD survey data" [note]
[17] A="Annual income per capita (local currency)"
    B:C,E:F  entered values: B=29832.0176, C=129259.494, E=66959.6462, F=388978.5772  fmt #,##0
    D  EMPTY (no value, no formula)
[18] A="Annual income per capita (nominal)"
    B:C,E:F  entered values: B=220.13, C=94.9, E=56.57, F=104.59  fmt "$"#,##0
    D  EMPTY (no value, no formula)
[19] A="Annual income per capita (PPP)"
    B  =B17/46.26   <- as written in B19  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=644.8771639
    C  =C17/357.89   <- as written in C19  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=361.1710134
    E  =E17/326.27   <- as written in E19  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=205.2277139
    F  =F17/1221.99   <- as written in F19  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: F=318.3156795
    D  EMPTY (no value, no formula)
[21] A="Programs context"
[22] A="Current transfer size per household (nominal)"
    B:C,E:F  entered values: B=865, C=1100, E=1100, F=955  fmt "$"#,##0
    D  EMPTY (no value, no formula)
[23] A="Current targeting approach" | B="Village saturation within poorest subcounties in Baringo, Kilifi, and Bomet regions" | C="Village saturation within poorest subdistricts in Lilongwe Rural" | E="Targeting adults living on <$2.15/day in Gikomero, Shingiro, Murama, and Butare sectors" | F="Village saturation within poorest subcounties in Karamoja region"
[24] A="Historic targeting approach" | B="Saturation of poorest villages since 2018; previously within-village targeting" | C="Saturation of poorest villages since 2020 launch; UBI pilot studied targeting tradeoffs to inform current approach" | E="Saturation of poorest villages from 2016 to 2023; targeted poorest villages via ubedehe social registry" | F="Saturation of poorest villages since 2016 launch"
[26] A="Recipients paid since 2011" [note] | G="Sources"
[27] A="All programs" | G="GD estimates"
    B:C,E:F  entered values: B=406932, C=186900, E=221157, F=120520  fmt #,##0
    D  EMPTY (no value, no formula)
[28] A="Just large transfer programs" | G="GD estimates"
    B:F  entered values: B=122997, C=78579, D=5485, E=120393, F=78929  fmt #,##0
[29] A="Population estimate (million)" | G="Population pyramids"
    B:F  entered values: B=54, C=20.4, D=33.9, E=14.1, F=47.2  fmt #,##0.0
[30] A="Average rural household size"
    B:F  =B4   <- as written in B30  fmt #,##0.0
        values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[31] A="Estimated number of households (million)"
    B:F  =B29/B30   <- as written in B31  fmt #,##0.0
        values: B=12.85714286, C=4.533333333, D=7.704545455, E=3.279069767, F=9.833333333
[32] A="Poverty headcount rate" | G="World Bank"
    B:F  entered values: B=0.29, C=0.7, D=0.75, E=0.52, F=0.43  fmt 0%
[33] A="Estimated number of households in extreme poverty"
    B:F  =B31*1000000*B32   <- as written in B33  fmt #,##0
        values: B=3728571.429, C=3173333.333, D=5778409.091, E=1705116.279, F=4228333.333
[34] A="Households that have received large transfers (as % of those in extreme poverty)"
    B:F  =B28/B33   <- as written in B34  fmt 0.0%
        values: B=0.03298770115, C=0.02476228992, D=0.0009492232055, E=0.07060691489, F=0.01866669294
```
