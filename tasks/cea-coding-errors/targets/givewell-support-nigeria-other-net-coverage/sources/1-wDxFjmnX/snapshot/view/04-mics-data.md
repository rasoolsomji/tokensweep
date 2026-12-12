# MICS data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Year of survey" | E="Mean number of household members" | F="Mean number of ITNs per household" | G="Population who slept under an ITN last night" [note] | M="Existing ITNs used last night" [note] | N="Average number of people who slept under an ITN last night per household" | O="Average ITNs used last night per household" | P="Implied number of people sleeping under each used ITN" | Q="Implied adjustment for usage among age 0-4" | R="Implied adjustment for usage among age 5-14" | S="Implied adjustment for usage among age 15-34" | T="Implied adjustment for usage among age 35-49" | U="Implied adjustment for usage among age 50+"
[2] A="Country" | B="In the nets CEA?" | C="Survey" | G="Total" | H="Age 0-4" | I="Age 5-14" | J="Age 15-34" | K="Age 35-49" | L="Age 50+" | M="Total"
[3] A="Benin" | B="No" | C="2021-22 MICS6"
    D  entered values: D=2021.5  fmt 0
    E,G:K,M  entered values: E=4.7, G=45.7, H=50.3, I=43.7, J=44.8, K=47.6, M=87.6
    F,L  entered values: F=1.5, L=45  fmt 0.0
    N  =E3*(G3/100)   <- as written in N3  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.1479
    O  =(F3*(M3/100))   <- as written in O3  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.314
    P  =N3/O3   <- as written in P3  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.634627093
    Q:U  =(H3-$G3)/H3   <- as written in Q3  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.09145129225, R=-0.04576659039, S=-0.02008928571, T=0.03991596639, U=-0.01555555556
[4] A="Central African Republic" | B="No" | C="2018-19 MICS6"
    D:E,G:I,K:M  entered values: D=2018.5, E=5.6, G=49.9, H=50.5, I=42.9, K=57.2, L=54.5, M=83.6
    F  entered values: F=2.3  fmt 0.0
    J  entered values: J=53.1  fmt #,##0.0
    N  =E4*(G4/100)   <- as written in N4  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.7944
    O  =(F4*(M4/100))   <- as written in O4  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.9228
    P  =N4/O4   <- as written in P4  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.453297275
    Q:U  =(H4-$G4)/H4   <- as written in Q4  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.01188118812, R=-0.1631701632, S=0.06026365348, T=0.1276223776, U=0.08440366972
[5] A="Chad" | B="Yes" | C="2019 MICS6"
    D  entered values: D=2019
    E:M  entered values: E=6, F=2.3, G=51.1, H=54.3, I=48, J=51, K=53.9, L=53.2, M=83.5  fmt 0.0
    N  =E5*(G5/100)   <- as written in N5  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=3.066
    O  =(F5*(M5/100))   <- as written in O5  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.9205
    P  =N5/O5   <- as written in P5  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.596459255
    Q:U  =(H5-$G5)/H5   <- as written in Q5  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.05893186004, R=-0.06458333333, S=-0.001960784314, T=0.05194805195, U=0.03947368421
[6] A="Comoros" | B="No" | C="2022 MICS6"
    D:E,G:H,K:M  entered values: D=2022, E=5.2, G=37, H=41.8, K=36.2, L=40.8, M=90.8
    F  entered values: F=1.6  fmt 0.0
    I:J  entered values: I=38.9, J=31.4  fmt #,##0.0
    N  =E6*(G6/100)   <- as written in N6  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=1.924
    O  =(F6*(M6/100))   <- as written in O6  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.4528
    P  =N6/O6   <- as written in P6  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.324339207
    Q:U  =(H6-$G6)/H6   <- as written in Q6  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1148325359, R=0.04884318766, S=-0.178343949, T=-0.02209944751, U=0.0931372549
[7] A="DRC" | B="Yes" | C="2017-18 MICS6"
    D:E  entered values: D=2017.5, E=5.2
    F:M  entered values: F=1.9, G=48.4, H=50.9, I=40.5, J=49.5, K=57.6, L=53.8, M=83  fmt 0.0
    N  =E7*(G7/100)   <- as written in N7  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.5168
    O  =(F7*(M7/100))   <- as written in O7  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.577
    P  =N7/O7   <- as written in P7  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.595941661
    Q:U  =(H7-$G7)/H7   <- as written in Q7  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.04911591356, R=-0.1950617284, S=0.02222222222, T=0.1597222222, U=0.1003717472
[8] A="Gambia" | B="No" | C="2018 MICS6"
    D  entered values: D=2018
    E:M  entered values: E=8, F=4.1, G=47.4, H=55.9, I=48.1, J=40.6, K=49.2, L=51.4, M=53.8  fmt 0.0
    N  =E8*(G8/100)   <- as written in N8  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=3.792
    O  =(F8*(M8/100))   <- as written in O8  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=2.2058
    P  =N8/O8   <- as written in P8  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.71910418
    Q:U  =(H8-$G8)/H8   <- as written in Q8  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1520572451, R=0.01455301455, S=-0.1674876847, T=0.03658536585, U=0.07782101167
[9] A="Ghana" | B="No" | C="2017-18 MICS6"
    D  entered values: D=2017.5
    E:M  entered values: E=4.7, F=1.6, G=27.7, H=34.2, I=27.1, J=24.6, K=28.1, L=28.2, M=50.1  fmt 0.0
    N  =E9*(G9/100)   <- as written in N9  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=1.3019
    O  =(F9*(M9/100))   <- as written in O9  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=0.8016
    P  =N9/O9   <- as written in P9  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.624126747
    Q:U  =(H9-$G9)/H9   <- as written in Q9  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1900584795, R=-0.0221402214, S=-0.1260162602, T=0.01423487544, U=0.01773049645
[10] A="Guinea-Bissau" | B="No" | C="2018-19 MICS6"
    D  entered values: D=2018.5
    E:M  entered values: E=6.8, F=3.6, G=90.9, H=93.6, I=91.8, J=87.7, K=91.9, L=92.7, M=92.5  fmt 0.0
    N  =E10*(G10/100)   <- as written in N10  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=6.1812
    O  =(F10*(M10/100))   <- as written in O10  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=3.33
    P  =N10/O10   <- as written in P10  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.856216216
    Q:U  =(H10-$G10)/H10   <- as written in Q10  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.02884615385, R=0.009803921569, S=-0.03648802737, T=0.01088139282, U=0.01941747573
[11] A="Madagascar" | B="No" | C="2018 MICS6"
    D  entered values: D=2018
    E:M  entered values: E=4.5, F=2, G=55.7, H=62.1, I=52.7, J=53.9, K=56.9, L=57.6, M=62.3  fmt 0.0
    N  =E11*(G11/100)   <- as written in N11  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.5065
    O  =(F11*(M11/100))   <- as written in O11  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.246
    P  =N11/O11   <- as written in P11  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=2.011637239
    Q:U  =(H11-$G11)/H11   <- as written in Q11  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1030595813, R=-0.0569259962, S=-0.03339517625, T=0.02108963093, U=0.03298611111
[12] A="Malawi" | B="No" | C="2019-20 MICS6"
    D  entered values: D=2019.5
    E:M  entered values: E=4.28, F=1.8, G=58.5, H=67.9, I=51.7, J=57.1, K=66, L=61.1, M=83  fmt 0.0
    N  =E12*(G12/100)   <- as written in N12  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.5038
    O  =(F12*(M12/100))   <- as written in O12  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.494
    P  =N12/O12   <- as written in P12  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.675903614
    Q:U  =(H12-$G12)/H12   <- as written in Q12  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1384388807, R=-0.1315280464, S=-0.02451838879, T=0.1136363636, U=0.04255319149
[13] A="Sao Tome and Principe" | B="No" | C="2019 MICS6"
    D  entered values: D=2019
    E:M  entered values: E=4.1, F=2.3, G=59.6, H=62.8, I=56.3, J=58.5, K=64.7, L=61.1, M=73.1  fmt 0.0
    N  =E13*(G13/100)   <- as written in N13  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.4436
    O  =(F13*(M13/100))   <- as written in O13  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.6813
    P  =N13/O13   <- as written in P13  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.453399155
    Q:U  =(H13-$G13)/H13   <- as written in Q13  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.05095541401, R=-0.05861456483, S=-0.0188034188, T=0.07882534776, U=0.02454991817
[14] A="Sierra Leone" | B="No" | C="2017 MICS6"
    D  entered values: D=2017
    E:M  entered values: E=4.9, F=2, G=52.9, H=59.5, I=46.6, J=49.5, K=61, L=59.7, M=75.9  fmt 0.0
    N  =E14*(G14/100)   <- as written in N14  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.5921
    O  =(F14*(M14/100))   <- as written in O14  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.518
    P  =N14/O14   <- as written in P14  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.707575758
    Q:U  =(H14-$G14)/H14   <- as written in Q14  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1109243697, R=-0.135193133, S=-0.06868686869, T=0.1327868852, U=0.1139028476
[15] A="Togo" | B="Yes" | C="2017 MICS6"
    D  entered values: D=2017
    E:M  entered values: E=4.4, F=2.2, G=50.9, H=60.6, I=49.1, J=47.4, K=52.3, L=50.5, M=72.2  fmt 0.0
    N  =E15*(G15/100)   <- as written in N15  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=2.2396
    O  =(F15*(M15/100))   <- as written in O15  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=1.5884
    P  =N15/O15   <- as written in P15  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=1.409972299
    Q:U  =(H15-$G15)/H15   <- as written in Q15  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1600660066, R=-0.0366598778, S=-0.07383966245, T=0.02676864245, U=-0.007920792079
[16] A="Zimbabwe" | B="No" | C="2019 MICS6"
    D  entered values: D=2019
    E:M  entered values: E=4, F=1.4, G=12.3, H=14.9, I=9.1, J=11.6, K=15.8, L=14.9, M=36.5  fmt 0.0
    N  =E16*(G16/100)   <- as written in N16  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: N=0.492
    O  =(F16*(M16/100))   <- as written in O16  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: O=0.511
    P  =N16/O16   <- as written in P16  (pattern 3 of 4 in this row)  fmt 0.00
        values: P=0.9628180039
    Q:U  =(H16-$G16)/H16   <- as written in Q16  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.1744966443, R=-0.3516483516, S=-0.06034482759, T=0.2215189873, U=0.1744966443
[17] A="Overall average" | B:D="-"
    E:U  =AVERAGE(E3:E16)   <- as written in E17  fmt 0.0
        values: E=5.17, F=2.185714286, G=49.14285714, H=54.23571429, I=46.17857143, J=47.19285714, K=52.74285714, L=51.75, M=73.42142857, N=2.607271429, O=1.611657143, P=1.573244122, Q=0.1025082546, R=-0.08486370592, S=-0.0519634613, T=0.07238833301, U=0.05695483606
[18] A="CEA country average" | B:D="-"
    E:U  =AVERAGE(FILTER(E3:E16,$B3:$B16="Yes"))   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  fmt 0.0
        values: E=5.2, F=2.133333333, G=50.13333333, H=55.26666667, I=45.86666667, J=49.3, K=54.6, L=52.5, M=79.56666667, N=2.607466667, O=1.6953, P=1.534124405, Q=0.08937126006, R=-0.09876831318, S=-0.01785940818, T=0.07947963887, U=0.04397487978
```
