# 2019 Pakistan targets and treat

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:" | C="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2019.xlsx"
[3] B="Pakistan Treatment Figures"
[4] B="Summary"
    C  entered values: C=2019
[5] B="Program" | C="Round" | D="SAC"
[6] D="Total targeted for STH treatment" | E="Total treated for STH" | F="Treatment coverage (%)"
[7] B="GB"
[8] B="ICT" | C="January"
    D  =E22   <- as written in D8  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=225387
    E:F  =H22   <- as written in E8  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=110670, F=0.4910221086
[9] C="April"
    D  =L22   <- as written in D9  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=259762
    E:F  =O22   <- as written in E9  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=89650, F=0.3451236132
[10] B="KP" | C="October"
    D  =D46   <- as written in D10  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4318816
    E:F  =I46   <- as written in E10  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=2705937, F=0.6265460256
[11] B="Punjab"
[12] B="Sindh"
[13] B="Total"
    D:E  =SUM(D8:D12)   <- as written in D13  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4803965, E=2906257
    F  =E13/D13   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.6049704775
[16] B="Color coding:"
[17] C="Not implemented"
[19] B="ICT" | C="Round 1 wave I- Jan 31, 2019" | J="Round 1 wave II - April 30, 2019"
[20] B="Zone" | C="Targeted Population" | F="Treated Population" | I="STH treatment coverage (%)" | J="Targeted Population" | M="Treated Population" | P="STH treatment coverage (%)"
[21] C="# of enrolled SAC targeted" | D="# of OOSC targeted" | E="Total # of SAC (enrolled + OOSC) targeted" | F="# of enrolled SAC treated" | G="# of OOSC treated" | H="Total # of SAC (enrolled + OOSC) treated" | J="# of enrolled SAC targeted" | K="# of OOSC targeted" | L="Total # of SAC (enrolled + OOSC) targeted" | M="# of enrolled SAC treated" | N="# of OOSC treated" | O="Total # of SAC (enrolled + OOSC) treated"
[22] B="ICT"
    C:E,J:L  entered values: C=214387, D=11000, E=225387, J=253762, K=6000, L=259762  fmt #,##0
    F  =53946+51640   <- as written in F22  (pattern 1 of 7 in this row)  fmt #,##0
        values: F=105586
    G  =2762+2322   <- as written in G22  (pattern 2 of 7 in this row)  fmt #,##0
        values: G=5084
    H  =56708+53962   <- as written in H22  (pattern 3 of 7 in this row)  fmt #,##0
        values: H=110670
    I,P  =H22/E22   <- as written in I22  (pattern 4 of 7 in this row)  fmt 0%
        values: I=0.4910221086, P=0.3451236132
    M  =45493+41176   <- as written in M22  (pattern 5 of 7 in this row)  fmt #,##0
        values: M=86669
    N  =1435+1546   <- as written in N22  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=2981
    O  =46928+42722   <- as written in O22  (pattern 7 of 7 in this row)  fmt #,##0
        values: O=89650
[24] B="KP" | C="Round 1 - Oct 31, 2019"
[25] B="Zone" | C="District" | D="Targeted Population" | G="Treated Population" | J="STH treatment coverage (%)"
[26] D="# of enrolled SAC targeted (5-14 years)" | E="# of OOSC targeted" | F="Total # of SAC (enrolled + OOSC) targeted" | G="# of enrolled SAC treated" | H="# of OOSC treated" | I="Total # of SAC (enrolled + OOSC) treated"
[27] B="KP" | C="Battagram" | E="-"
    D,F  entered values: D=85969, F=85969  fmt #,##0
    G  =44857+22366   <- as written in G27  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=67223
    H  =3755+4171   <- as written in H27  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=7926
    I  =SUM(G27:H27)   <- as written in I27  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=75149
    J  =I27/D27   <- as written in J27  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.8741406786
[28] B="KP" | C="Haripur" | E="-"
    D,F  entered values: D=222682, F=222682  fmt #,##0
    G  =101617+81401   <- as written in G28  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=183018
    H  =10683+7319   <- as written in H28  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=18002
    I  =SUM(G28:H28)   <- as written in I28  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=201020
    J  =I28/D28   <- as written in J28  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.9027222676
[29] B="KP" | C="Kohistan (Kolai Palas, Upper Kohistan, Lower Kohistan)" | E="-"
    D,F  entered values: D=71019, F=71019  fmt #,##0
    G  =46543+15003   <- as written in G29  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=61546
    H  =1861+1183   <- as written in H29  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=3044
    I  =SUM(G29:H29)   <- as written in I29  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=64590
    J  =I29/D29   <- as written in J29  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.9094749292
[32] B="KP" | C="Torghar" | E="-"
    D,F  entered values: D=25384, F=25384  fmt #,##0
    G  =15677+4809   <- as written in G32  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=20486
    H  =1666+1423   <- as written in H32  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=3089
    I  =SUM(G32:H32)   <- as written in I32  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=23575
    J  =I32/D32   <- as written in J32  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.928734636
[33] B="KP" | C="Buner" | E="-"
    D,F  entered values: D=192602, F=192602  fmt #,##0
    G  =115734+67156   <- as written in G33  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=182890
    H  =3375+2162   <- as written in H33  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=5537
    I  =SUM(G33:H33)   <- as written in I33  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=188427
    J  =I33/D33   <- as written in J33  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.9783231742
[34] B="KP" | C="Chitral (Upper Chitral & Lower Chitral)" | E="-"
    D,F  entered values: D=106188, F=106188  fmt #,##0
    G  =39306+35908   <- as written in G34  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=75214
    H  =1343+1441   <- as written in H34  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=2784
    I  =SUM(G34:H34)   <- as written in I34  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=77998
    J  =I34/D34   <- as written in J34  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.7345274419
[36] B="KP" | C="Dir Lower" | E="-"
    D,F  entered values: D=387886, F=387886  fmt #,##0
    G  =134628+91454   <- as written in G36  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=226082
    H  =7466+4650   <- as written in H36  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=12116
    I  =SUM(G36:H36)   <- as written in I36  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=238198
    J  =I36/D36   <- as written in J36  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.6140928005
[37] B="KP" | C="Dir Upper" | E="-"
    D,F  entered values: D=229449, F=229449  fmt #,##0
    G  =89764+59482   <- as written in G37  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=149246
    H  =674+171   <- as written in H37  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=845
    I  =SUM(G37:H37)   <- as written in I37  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=150091
    J  =I37/D37   <- as written in J37  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.6541366491
[38] B="KP" | C="Malakand" | E="-"
    D,F  entered values: D=187931, F=187931  fmt #,##0
    G  =67962+55342   <- as written in G38  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=123304
    H  =1712+1360   <- as written in H38  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=3072
    I  =SUM(G38:H38)   <- as written in I38  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=126376
    J  =I38/D38   <- as written in J38  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.6724595729
[39] B="KP" | C="Shangla" | E="-"
    D,F  entered values: D=132064, F=132064  fmt #,##0
    G  =67859+32078   <- as written in G39  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=99937
    H  =4292+2424   <- as written in H39  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=6716
    I  =SUM(G39:H39)   <- as written in I39  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=106653
    J  =I39/D39   <- as written in J39  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.807585716
[40] B="KP" | C="Swat" | E="-"
    D,F  entered values: D=444294, F=444294  fmt #,##0
    G  =230459+145571   <- as written in G40  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=376030
    H  =2570+1180   <- as written in H40  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=3750
    I  =SUM(G40:H40)   <- as written in I40  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=379780
    J  =I40/D40   <- as written in J40  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.8547943479
[41] B="KP" | C="Mardan" | E="-"
    D,F  entered values: D=540340, F=540340  fmt #,##0
    G  =117615+57712   <- as written in G41  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=175327
    H  =10655+5750   <- as written in H41  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=16405
    I  =SUM(G41:H41)   <- as written in I41  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=191732
    J  =I41/D41   <- as written in J41  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.3548358441
[42] B="KP" | C="Swabi" | E="-"
    D,F  entered values: D=365985, F=365985  fmt #,##0
    G  =93449+71992   <- as written in G42  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=165441
    H  =340+84   <- as written in H42  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=424
    I  =SUM(G42:H42)   <- as written in I42  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=165865
    J  =I42/D42   <- as written in J42  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.4532016339
[43] B="KP" | C="Charsadda" | E="-"
    D,F  entered values: D=332016, F=332016  fmt #,##0
    G  =98616+63662   <- as written in G43  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=162278
    I  =SUM(G43:H43)   <- as written in I43  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=162278
    J  =I43/D43   <- as written in J43  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.4887656017
    H  EMPTY (no value, no formula)
[44] B="KP" | C="Nowshera" | E="-"
    D,F  entered values: D=292725, F=292725  fmt #,##0
    G  =83522+53192   <- as written in G44  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=136714
    H  =2160+1906   <- as written in H44  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=4066
    I  =SUM(G44:H44)   <- as written in I44  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=140780
    J  =I44/D44   <- as written in J44  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.4809291998
[45] B="KP" | C="Peshawar" | E="-"
    D,F  entered values: D=702282, F=702282  fmt #,##0
    G  =231914+122744   <- as written in G45  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=354658
    H  =22955+35812   <- as written in H45  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=58767
    I  =SUM(G45:H45)   <- as written in I45  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=413425
    J  =I45/D45   <- as written in J45  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.5886880199
[46] B="KP" | C="Total"
    D:I  =SUM(D27:D45)   <- as written in D46  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4318816, E=0, F=4318816, G=2559394, H=146543, I=2705937
    J  =I46/D46   <- as written in J46  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.6265460256
```
