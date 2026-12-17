# Subnational mortality rates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Madagascar regional mortality rates, 2021 DHS survey" [note]
[3] A="Region" [note] | B="Neonatal mortality rate" [note] | C="Post-neonatal mortality rate" [note] | D="Infant mortality rate" [note] | E="Child mortality rate" [note] | F="Under-5 mortality rate" [note] | G="HKI target region?" [note] | H="% stunted, under-5s" [note] | I="% wasted, under-5s" [note] | J="Children 6-59 months" [note]
[4] A="Antananarivo" | G="N"
    B:F  entered values: B=27, C=10, D=37, E=16, F=52
[5] A="Analamanga sans Antananarivo" | G="N"
    B:F  entered values: B=23, C=15, D=38, E=13, F=50
[6] A="Analamanga" | G="N"
    B:F  entered values: B=24, C=13, D=37, E=14, F=51
[7] A="Itasy" | G="N"
    B:F  entered values: B=24, C=14, D=38, E=14, F=51
[8] A="Bongolava" | G="N"
    B:F  entered values: B=39, C=19, D=58, E=28, F=84
[9] A="Vakinankaratra" | G="N"
    B:F  entered values: B=31, C=19, D=50, E=22, F=71
[10] A="Haute matsiatra" | G="N"
    B:F  entered values: B=29, C=24, D=53, E=16, F=68
[11] A="Amoron i mania" | G="N"
    B:F  entered values: B=39, C=21, D=60, E=22, F=81
[12] A="Vatovavy fitovinany" | G="N"
    B:F  entered values: B=47, C=19, D=66, E=56, F=119
[13] A="Atsimo atsinanana" | G="N"
    B:F  entered values: B=19, C=21, D=40, E=35, F=74
[14] A="Atsinanana" | G="N"
    B:F  entered values: B=23, C=19, D=41, E=32, F=72
[15] A="Analanjirofo" | G="N"
    B:F  entered values: B=31, C=19, D=50, E=29, F=78
[16] A="Alaotra mangoro" | G="N"
    B:F  entered values: B=27, C=22, D=49, E=11, F=60
[17] A="Atsimo andrefana" | G="N"
    B:F  entered values: B=16, C=34, D=50, E=41, F=89
[18] A="Androy" | G="N"
    B:F  entered values: B=14, C=21, D=35, E=20, F=54
[19] A="Anosy" | G="N"
    B:F  entered values: B=12, C=30, D=42, E=36, F=77
[20] A="Ihorombe" | G="Y"
    B:F,H:I  entered values: B=10, C=11, D=20, E=26, F=46, H=0.326, I=0.052
    J  entered values: J=85154  fmt #,##0
[21] A="Boeny" | G="Y"
    B:F,H:I  entered values: B=18, C=13, D=31, E=30, F=60, H=0.288, I=0.037
    J  entered values: J=180047  fmt #,##0
[22] A="Sofia" | G="Y"
    B:F,H:I  entered values: B=20, C=21, D=41, E=32, F=72, H=0.281, I=0.124
    J  entered values: J=286472  fmt #,##0
[23] A="Betsiboka" | G="Y"
    B:F,H:I  entered values: B=29, C=17, D=46, E=38, F=83, H=0.296, I=0.073
    J  entered values: J=75234  fmt #,##0
[24] A="Melaky" | G="Y"
    B:F,H:I  entered values: B=22, C=25, D=47, E=39, F=84, H=0.223, I=0.059
    J  entered values: J=61701  fmt #,##0
[25] A="Menabe" | G="Y"
    B:F,H:I  entered values: B=38, C=22, D=61, E=16, F=76, H=0.349, I=0.067
    J  entered values: J=130593  fmt #,##0
[26] A="Diana" | G="Y"
    B:F,H:I  entered values: B=12, C=6, D=19, E=17, F=35, H=0.217, I=0.078
    J  entered values: J=175073  fmt #,##0
[27] A="Sava" | G="Y"
    B:F,H:I  entered values: B=10, C=23, D=33, E=9, F=42, H=0.31, I=0.095
    J  entered values: J=220270  fmt #,##0
[28] A="Overall average" [note]
    H:I  entered values: H=0.398, I=0.077
[29] A="Overall average" [note]
    B:F  =average(B4:B27)   <- as written in B29  fmt 0.00
        values: B=24.33333333, C=19.08333333, D=43.41666667, E=25.5, F=67.875
[30] A="HKI region average" [note]
    B:F,H:I  =sumproduct(B20:B27,$J20:$J27)/sum($J20:$J27)   <- as written in B30  fmt 0.00
        values: B=18.63015584, C=17.37640958, D=36.18812493, E=23.95624037, F=59.34503567, H=0.2865210787, I=0.08157447651
    G  EMPTY (no value, no formula)
[31] A="Implied mortality adjustment" [note]
    B:F  =B30/B29   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.7656228429, C=0.9105542139, D=0.8335076758, E=0.9394604065, F=0.874328334
    H:I  =H30/H28   <- as written in H31  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.7199022078, I=1.059408786
    G  EMPTY (no value, no formula)
[33] A="Malnutrition adjustment" [note]
[34] A="Weight on stunting"
    B  entered values: B=0.5
[35] A="Weight on wasting"
    B  =1-B34   <- as written in B35
        values: B=0.5
[36] A="Malnutrition adjustment"
    B  =B34*H31+B35*I31   <- as written in B36  fmt 0%
        values: B=0.8896554968
[38] A="Mortality rate adjustment for ages 6-59 months"
[39] B="6-11 months old" [note] | C="12-59 months old" | D="6-59 months old"
[40] A="Average mortality across all regions"
    B  =(6/11)*C29   <- as written in B40  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=10.40909091
    C  =E29   <- as written in C40  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=25.5
    D  =sum(B40:C40)   <- as written in D40  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=35.90909091
[41] A="Average mortality across HKI regions"
    B  =(6/11)*C30   <- as written in B41  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=9.47804159
    C  =E30   <- as written in C41  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=23.95624037
    D  =sum(B41:C41)   <- as written in D41  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=33.43428196
[42] A="Implied mortality adjustment for children 6-59 months old" [note]
    D  =D41/D40-1   <- as written in D42  fmt 0%
        values: D=-0.06891873031
```
