# Lifetime

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Count"
[2] A="Reference country" | B="Disease" | C="0-28 days" | D="28-364 days" | E="1-4 years" | F="5-9 years" | G="10-14 years" | H="15-19 years" | I="20-24 years" | J="25-29 years" | K="30-34 years" | L="35-39 years" | M="40-44 years" | N="45-49 years" | O="50-54 years" | P="55-59 years" | Q="60-64 years" | R="65-69 years" | S="70-74 years" | T="75-79 years" | U="Total (exc. neonates)"
[3] A="Nigeria" | B="Malaria"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A3,'o5 IHME'!$J$3:$J$374,$B3,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C3  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=4224.066, D=22863.39, E=68548.68, F=6448.521, G=3030.774, H=4773.151, I=4892.417, J=4448.577, K=4357.402, L=4702.692, M=5364.09, N=6462.311, O=7482.284, P=8643.123, Q=9429.255, R=8768.118, S=9400.728, T=4950.098
    U  =SUM(D3:T3)   <- as written in U3  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=184565.611
[4] A="Nigeria" | B="Tetanus"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A4,'o5 IHME'!$J$3:$J$374,$B4,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C4  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2184.225, D=254.498, E=412.6654, F=128.6977, G=87.94501, H=71.54524, I=65.61105, J=48.12733, K=41.25233, L=49.56457, M=55.35201, N=53.53456, O=64.50123, P=58.52285, Q=36.51173, R=79.114, S=36.05783, T=30.17034
    U  =SUM(D4:T4)   <- as written in U4  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1573.67118
[5] A="Nigeria" | B="Whooping cough"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A5,'o5 IHME'!$J$3:$J$374,$B5,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C5  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=6179.106, E=11725.8, F=799.1452, G=143.9634, H=38.92727, I=25.81782, J=14.21452, K=9.812419, L=6.964038, M=7.351121, N=6.53699, O=5.839534, P=6.282863, Q=0, R=0, S=0, T=0
    U  =SUM(D5:T5)   <- as written in U5  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=18969.76118
[6] A="Nigeria" | B="Diphtheria"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A6,'o5 IHME'!$J$3:$J$374,$B6,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C6  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=469.3074, E=2319.368, F=200.1755, G=56.08052, H=12.2942, I=5.996989, J=5.031965, K=5.20606, L=5.532471, M=6.794629, N=11.74922, O=9.887621, P=6.07073, Q=0, R=0, S=0, T=0
    U  =SUM(D6:T6)   <- as written in U6  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=3113.495305
[7] A="Nigeria" | B="Meningitis"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A7,'o5 IHME'!$J$3:$J$374,$B7,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C7  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=3209.679, D=13564.51, E=15914.54, F=1958.407, G=1224.461, H=976.1151, I=763.7499, J=606.0034, K=585.1074, L=643.3888, M=488.8765, N=644.7757, O=637.9076, P=589.9239, Q=606.1252, R=569.0877, S=576.3527, T=516.1916
    U  =SUM(D7:T7)   <- as written in U7  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=40865.5235
[8] A="Nigeria" | B="Diarrheal diseases"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A8,'o5 IHME'!$J$3:$J$374,$B8,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C8  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6686.083, D=62131.26, E=63737.6, F=4455.804, G=1778.375, H=1650.07, I=1686.791, J=1618.828, K=1610.883, L=1703.214, M=1848.264, N=2293.196, O=2790.377, P=3244.253, Q=3630.46, R=3619.042, S=3471.957, T=4722.16
    U  =SUM(D8:T8)   <- as written in U8  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=165992.534
[9] A="Nigeria" | B="Measles"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A9,'o5 IHME'!$J$3:$J$374,$B9,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C9  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=1095.175, E=4981.244, F=508.9697, G=118.5334, H=29.03343, I=12.89736, J=5.620811, K=3.117095, L=1.867202, M=1.269001, N=0.938893, O=0.713105, P=0.609167, Q=0, R=0, S=0, T=0
    U  =SUM(D9:T9)   <- as written in U9  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=6759.988164
[10] A="Nigeria" | B="Nutritional deficiencies"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A10,'o5 IHME'!$J$3:$J$374,$B10,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C10  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=2051.585, E=2482.13, F=102.0012, G=34.31755, H=17.89324, I=17.70582, J=21.83931, K=18.7188, L=21.10822, M=24.81331, N=30.87698, O=38.21189, P=49.89577, Q=53.65112, R=51.71864, S=68.64418, T=117.4771
    U  =SUM(D10:T10)   <- as written in U10  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=5202.58813
[11] A="Nigeria" | B="All causes"
    C:T  =SUMIFS('o5 IHME'!$N$3:$N$374,'o5 IHME'!$D$3:$D$374,$A11,'o5 IHME'!$J$3:$J$374,$B11,'o5 IHME'!$H$3:$H$374,C$2)   <- as written in C11  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=277187, D=207644.6, E=288263.7, F=32848.65, G=19076.31, H=23552.87, I=25969.53, J=29458.44, K=34029.49, L=39873.58, M=44942.48, N=50094.84, O=55249.51, P=58403.88, Q=63694.21, R=65923.42, S=66233.03, T=79480.44
    U  =SUM(D11:T11)   <- as written in U11  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1184738.98
[13] A="Count - aggregated" | U="Total (exc. neonates)"
[14] A="Nigeria" | B="Malaria"
    C:T  =C3   <- as written in C14  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=4224.066, D=22863.39, E=68548.68, F=6448.521, G=3030.774, H=4773.151, I=4892.417, J=4448.577, K=4357.402, L=4702.692, M=5364.09, N=6462.311, O=7482.284, P=8643.123, Q=9429.255, R=8768.118, S=9400.728, T=4950.098
    U  =SUM(D14:T14)   <- as written in U14  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=184565.611
[15] A="Nigeria" | B="VPD"
    C:T  =SUM(C4:C7)+C9   <- as written in C15  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5393.904, D=21562.5964, E=35353.6174, F=3595.3951, G=1630.98333, H=1127.91524, I=874.073119, J=678.998026, K=644.495304, L=707.317081, M=559.643261, N=717.535363, O=718.84909, P=661.40951, Q=642.63693, R=648.2017, S=612.41053, T=546.36194
    U  =SUM(D15:T15)   <- as written in U15  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=71282.43932
[16] A="Nigeria" | B="Diarrhoea"
    C:T  =C8   <- as written in C16  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6686.083, D=62131.26, E=63737.6, F=4455.804, G=1778.375, H=1650.07, I=1686.791, J=1618.828, K=1610.883, L=1703.214, M=1848.264, N=2293.196, O=2790.377, P=3244.253, Q=3630.46, R=3619.042, S=3471.957, T=4722.16
    U  =SUM(D16:T16)   <- as written in U16  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=165992.534
[17] A="Nigeria" | B="Malnutrition"
    C:T  =C10   <- as written in C17  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=2051.585, E=2482.13, F=102.0012, G=34.31755, H=17.89324, I=17.70582, J=21.83931, K=18.7188, L=21.10822, M=24.81331, N=30.87698, O=38.21189, P=49.89577, Q=53.65112, R=51.71864, S=68.64418, T=117.4771
    U  =SUM(D17:T17)   <- as written in U17  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=5202.58813
[18] A="Nigeria" | B="All-cause"
    C:T  =C11   <- as written in C18  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=277187, D=207644.6, E=288263.7, F=32848.65, G=19076.31, H=23552.87, I=25969.53, J=29458.44, K=34029.49, L=39873.58, M=44942.48, N=50094.84, O=55249.51, P=58403.88, Q=63694.21, R=65923.42, S=66233.03, T=79480.44
    U  =SUM(D18:T18)   <- as written in U18  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1184738.98
[20] A="% of total" | C="0 days" | D="28-364 days" | E="1-4 years" | F="5-9 years" | G="10-14 years" | H="15-19 years" | I="20-24 years" | J="25-29 years" | K="30-34 years" | L="35-39 years" | M="40-44 years" | N="45-49 years" | O="50-54 years" | P="55-59 years" | Q="60-64 years" | R="65-69 years" | S="70-74 years" | T="75-79 years"
[21] A="Nigeria" | B="Malaria"
    C  entered values: C=0  fmt 0%
    D:T  =D14/$U14   <- as written in D21  fmt 0%
        values: D=0.1238767606, E=0.3714054835, F=0.03493890853, G=0.01642111975, H=0.02586154037, I=0.02650773876, J=0.02410295708, K=0.02360895931, L=0.02547978453, M=0.02906332318, N=0.0350136245, O=0.0405399682, P=0.04682954183, Q=0.05108890518, R=0.04750678066, S=0.05093434226, T=0.02682026177
[22] A="Nigeria" | B="VPD"
    C  entered values: C=0  fmt 0%
    D:T  =D15/$U15   <- as written in D22  fmt 0%
        values: D=0.3024952093, E=0.495965314, F=0.05043872143, G=0.02288057684, H=0.01582318521, I=0.0122621101, J=0.009525460021, K=0.009041431664, L=0.009922739565, M=0.007851067757, N=0.01006608878, O=0.01008451867, P=0.009278715996, Q=0.009015361092, R=0.009093427584, S=0.008591323976, T=0.007664748081
[23] A="Nigeria" | B="Diarrhoea"
    C  entered values: C=0  fmt 0%
    D:T  =D16/$U16   <- as written in D23  fmt 0%
        values: D=0.3743015333, E=0.3839787156, F=0.02684340008, G=0.01071358426, H=0.009940627812, I=0.0101618486, J=0.009752414527, K=0.009704550929, L=0.01026078679, M=0.01113462127, N=0.01381505508, O=0.01681025606, P=0.01954457181, Q=0.02187122464, R=0.02180243842, S=0.02091634435, T=0.02844802646
[24] A="Nigeria" | B="Malnutrition"
    C  entered values: C=0  fmt 0%
    D:T  =D17/$U17   <- as written in D24  fmt 0%
        values: D=0.3943393074, E=0.4770952338, F=0.01960585721, G=0.00659624578, H=0.003439295895, I=0.003403271517, J=0.004197778001, K=0.003597978455, L=0.004057253712, M=0.004769416563, N=0.005934926853, O=0.007344784758, P=0.009590566993, Q=0.01031239042, R=0.009940944528, S=0.01319423685, T=0.02258051129
[25] A="Nigeria" | B="All-cause"
    C  entered values: C=0  fmt 0%
    D:T  =D18/$U18   <- as written in D25  fmt 0%
        values: D=0.1752661164, E=0.2433141011, F=0.02772648706, G=0.01610169862, H=0.01988021868, I=0.02192004352, J=0.02486492003, K=0.02872319606, L=0.03365600413, M=0.03793449929, N=0.04228344036, O=0.04663433122, P=0.0492968333, Q=0.05376223039, R=0.05564383473, S=0.05590516655, T=0.0670868785
```
