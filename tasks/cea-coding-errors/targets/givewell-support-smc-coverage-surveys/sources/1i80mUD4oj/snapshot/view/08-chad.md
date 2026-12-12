# Chad

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CHAD COVERAGE SUMMARY"
[2] A="District" | B="Targets" | C="Received SP+AQ" | H="District" | I="Targets" | J="Received SP+AQ" | O="District" | P="Targets" | Q="Received SP+AQ"
[3] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage" | I="TARGET" | J:K="Treated" | L="Total treated" | M="Coverage" | P="TARGET" | Q:R="Treated" | S="Total treated" | T="Coverage"
[4] B="3- 59 M" | C="3-11 M" | D="12-59 M" | I="3- 59 M" | J="3-11 M" | K="12-59 M" | P="3- 59 M" | Q="3-11 M" | R="12-59 M"
[5] A="N'djamena Est" | H="N'djamena Est" | O="N'djamena Est"
    B:D,I:K,P:R  entered values: B=67653.034, C=13597, D=59583, I=67653.034, J=12820, K=60919, P=67653.034, Q=13271, R=67041  fmt #,##0
    E,L,S  =C5+D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=73180, L=73739, S=80312
    F,M,T  =E5/B5   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.08169576, M=1.089958508, T=1.187116013
    G,N  EMPTY (no value, no formula)
[6] A="N'djamena Centre" | H="N'djamena Centre" | O="N'djamena Centre"
    B:D,I:K,P:R  entered values: B=73715.992, C=13293, D=64402, I=73715.992, J=12909, K=68221, P=73715.992, Q=13531, R=70182  fmt #,##0
    E,L,S  =C6+D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=77695, L=81130, S=83713
    F,M,T  =E6/B6   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.053977541, M=1.1005753, T=1.135615186
    G,N  EMPTY (no value, no formula)
[7] A="N'djamena Nord" | H="N'djamena Nord" | O="N'djamena Nord"
    B:D,I:K,P:R  entered values: B=68628.754, C=10729, D=48772, I=68628.754, J=10334, K=52073, P=68628.754, Q=10596, R=54959  fmt #,##0
    E,L,S  =C7+D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=59501, L=62407, S=65555
    F,M,T  =E7/B7   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8669981099, M=0.9093418773, T=0.9552118635
    G,N  EMPTY (no value, no formula)
[8] A="N'djamena Sud" | H="N'djamena Sud" | O="N'djamena Sud"
    B:D,I:K,P:R  entered values: B=99908.65, C=20447, D=92557, I=99908.65, J=18817, K=80740, P=99908.65, Q=22109, R=113826  fmt #,##0
    E,L,S  =C8+D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=113004, L=99557, S=135935
    F,M,T  =E8/B8   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.131073235, M=0.9964802847, T=1.360592902
    G,N  EMPTY (no value, no formula)
[9] A="Ba-Illi" | H="Ba-Illi" | O="Ba-Illi"
    B:D,I:K,P:R  entered values: B=21783.221, C=3554, D=19586, I=21783.221, J=3593, K=19614, P=21783.221, Q=3693, R=19769  fmt #,##0
    E,L,S  =C9+D9   <- as written in E9  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23140, L=23207, S=23462
    F,M,T  =E9/B9   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.062285509, M=1.06536127, T=1.077067528
    G,N  EMPTY (no value, no formula)
[10] A="Bousso" | H="Bousso" | O="Bousso"
    B:D,I:K,P:R  entered values: B=21682.09, C=3620, D=18831, I=21682.09, J=3507, K=18062, P=21682.09, Q=3643, R=20018  fmt #,##0
    E,L,S  =C10+D10   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=22451, L=21569, S=23661
    F,M,T  =E10/B10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.03546291, M=0.9947841744, T=1.091269338
    G,N  EMPTY (no value, no formula)
[11] A="Dourbali" | H="Dourbali" | O="Dourbali"
    B:D,I:K,P:R  entered values: B=45058.196, C=6633, D=36740, I=45058.196, J=7820, K=42895, P=45058.196, Q=7988, R=44329  fmt #,##0
    E,L,S  =C11+D11   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=43373, L=50715, S=52317
    F,M,T  =E11/B11   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9625995679, M=1.125544396, T=1.161098416
    G,N  EMPTY (no value, no formula)
[12] A="Kouno" | H="Kouno" | O="Kouno"
    B:D,I:K,P:R  entered values: B=7222, C=1205, D=6662, I=7222, J=1207, K=6797, P=7222, Q=1286, R=6824  fmt #,##0
    E,L,S  =C12+D12   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=7867, L=8004, S=8110
    F,M,T  =E12/B12   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.08931044, M=1.108280255, T=1.122957629
    G,N  EMPTY (no value, no formula)
[13] A="Mandelia" | H="Mandelia" | O="Mandelia"
    B:D,I:K,P:R  entered values: B=41195.279, C=6188, D=35393, I=41195.279, J=5943, K=34202, P=41195.279, Q=5908, R=34896  fmt #,##0
    E,L,S  =C13+D13   <- as written in E13  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=41581, L=40145, S=40804
    F,M,T  =E13/B13   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.009363233, M=0.9745048698, T=0.9905018485
    G,N  EMPTY (no value, no formula)
[14] A="Massenya" | H="Massenya" | O="Massenya"
    B:D,I:K,P:R  entered values: B=34492.567, C=6362, D=33619, I=34492.567, J=6268, K=33425, P=34492.567, Q=5878, R=32667  fmt #,##0
    E,L,S  =C14+D14   <- as written in E14  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=39981, L=39693, S=38545
    F,M,T  =E14/B14   <- as written in F14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.159119297, M=1.150769672, T=1.117487139
    G,N  EMPTY (no value, no formula)
[15] A="Massaguet" | H="Massaguet" | O="Massaguet"
    B:D,I:K,P:R  entered values: B=32687, C=5664, D=27023, I=32687, J=5775, K=27050, P=32687, Q=4852, R=23597  fmt #,##0
    E,L,S  =C15+D15   <- as written in E15  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=32687, L=32825, S=28449
    F,M,T  =E15/B15   <- as written in F15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1, M=1.004221862, T=0.8703460091
    G,N  EMPTY (no value, no formula)
[16] A="Mani" | H="Mani" | O="Mani"
    B:D,I:K,P:R  entered values: B=18543.178, C=3106, D=17235, I=18543.178, J=3178, K=17234, P=18543.178, Q=3195, R=17328  fmt #,##0
    E,L,S  =C16+D16   <- as written in E16  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=20341, L=20412, S=20523
    F,M,T  =E16/B16   <- as written in F16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.096953284, M=1.100782185, T=1.106768214
    G,N  EMPTY (no value, no formula)
[17] A="Massakory" | H="Massakory" | O="Massakory"
    B:D,I:K,P:R  entered values: B=43633.195, C=8687, D=43443, I=43633.195, J=8533, K=47006, P=43633.195, Q=9028, R=46620  fmt #,##0
    E,L,S  =C17+D17   <- as written in E17  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=52130, L=55539, S=55648
    F,M,T  =E17/B17   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.194732588, M=1.272861178, T=1.275359276
    G,N  EMPTY (no value, no formula)
[18] A="Bongor" | H="Bongor" | O="Bongor"
    B:D,I:K,P:R  entered values: B=58202.736, C=9242, D=47720, I=58202.736, J=9815, K=49790, P=58202.736, Q=10277, R=51426  fmt #,##0
    E,L,S  =C18+D18   <- as written in E18  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=56962, L=59605, S=61703
    F,M,T  =E18/B18   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9786825142, M=1.024092751, T=1.060139166
    G,N  EMPTY (no value, no formula)
[19] A="TOTAL CYCLE 1" | H="TOTAL CYCLE 2" | O="TOTAL CYCLE 3"
    B:E,I:L,P:S  =SUM(B5:B18)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=634405.892, C=112327, D=551566, E=663893, I=634405.892, J=110519, K=558028, L=668547, P=634405.892, Q=115255, R=603482, S=718737
    F,M,T  =E19/B19   <- as written in F19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.046479877, M=1.053815875, T=1.132929264
    G,N  EMPTY (no value, no formula)
[21] A="District+A21" | B="Targets" | C="Received SP+AQ"
[22] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage"
[23] B="3- 59 M" | C="3-11 M" | D="12-59 M"
[24] A="N'djamena Est"
    B:D  entered values: B=67653.034, C=14335, D=67068  fmt #,##0
    E  =C24+D24   <- as written in E24  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=81403
    F  =E24/B24   <- as written in F24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.203242415
[25] A="N'djamena Centre"
    B:D  entered values: B=73715.992, C=12438, D=70020  fmt #,##0
    E  =C25+D25   <- as written in E25  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=82458
    F  =E25/B25   <- as written in F25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.118590387
[26] A="N'djamena Nord"
    B:D  entered values: B=68628.754, C=9648, D=53197  fmt #,##0
    E  =C26+D26   <- as written in E26  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=62845
    F  =E26/B26   <- as written in F26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9157240418
[27] A="N'djamena Sud"
    B:D  entered values: B=99908.65, C=20951, D=98308  fmt #,##0
    E  =C27+D27   <- as written in E27  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=119259
    F  =E27/B27   <- as written in F27  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.193680427
[28] A="Ba-Illi"
    B:D  entered values: B=21783.221, C=3718, D=19860  fmt #,##0
    E  =C28+D28   <- as written in E28  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23578
    F  =E28/B28   <- as written in F28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.082392728
[29] A="Bousso"
    B:D  entered values: B=21682.09, C=466, D=18554  fmt #,##0
    E  =C29+D29   <- as written in E29  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=19020
    F  =E29/B29   <- as written in F29  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8772217069
[30] A="Dourbali"
    B:D  entered values: B=45058.196, C=7797, D=39920  fmt #,##0
    E  =C30+D30   <- as written in E30  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47717
    F  =E30/B30   <- as written in F30  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.059008221
[31] A="Kouno"
    B:D  entered values: B=7222, C=1274, D=6794  fmt #,##0
    E  =C31+D31   <- as written in E31  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=8068
    F  =E31/B31   <- as written in F31  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.117142066
[32] A="Mandelia"
    B:D  entered values: B=41195.279, C=6057, D=36159  fmt #,##0
    E  =C32+D32   <- as written in E32  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=42216
    F  =E32/B32   <- as written in F32  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.024777621
[33] A="Massenya"
    B:D  entered values: B=34492.567, C=6212, D=32957  fmt #,##0
    E  =C33+D33   <- as written in E33  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=39169
    F  =E33/B33   <- as written in F33  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.135577993
[34] A="Massaguet"
    B:D  entered values: B=32687, C=5675, D=27330  fmt #,##0
    E  =C34+D34   <- as written in E34  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=33005
    F  =E34/B34   <- as written in F34  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.009728638
[35] A="Mani"
    B:D  entered values: B=18543.178, C=3267, D=17336  fmt #,##0
    E  =C35+D35   <- as written in E35  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=20603
    F  =E35/B35   <- as written in F35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.111082469
[36] A="Massakory"
    B:D  entered values: B=43633.195, C=9774, D=49217  fmt #,##0
    E  =C36+D36   <- as written in E36  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=58991
    F  =E36/B36   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.351975256
[37] A="Bongor"
    B:D  entered values: B=58202.736, C=9621, D=51447  fmt #,##0
    E  =C37+D37   <- as written in E37  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=61068
    F  =E37/B37   <- as written in F37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.049229026
[38] A="TOTAL CYCLE 4+A13"
    B:E  =SUM(B24:B37)   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=634405.892, C=111233, D=588167, E=699400
    F  =E38/B38   <- as written in F38  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.102448777
```
