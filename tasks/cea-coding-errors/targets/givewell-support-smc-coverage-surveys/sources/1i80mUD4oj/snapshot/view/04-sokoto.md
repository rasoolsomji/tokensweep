# Sokoto

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SOKOTO COVERAGE SUMMARY"
[2] A="LGA" | B="Targets" | C="Received SP+AQ" | H="LGA" | I="Targets" | J="Received SP+AQ" | O="LGA" | P="Targets" | Q="Received SP+AQ"
[3] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage" | I="TARGET" | J:K="Treated" | L="Total treated" | M="Coverage" | P="TARGET" | Q:R="Treated" | S="Total treated" | T="Coverage"
[4] B="3- 59 M" | C="3-11 M" | D="12-59 M" | I="3- 59 M" | J="3-11 M" | K="12-59 M" | P="3- 59 M" | Q="3-11 M" | R="12-59 M"
[5] A="Binji" | H="Binji" | O="Binji"
    B:D,I:K,P:R  entered values: B=27329.03, C=6328, D=16797, I=27329.03, J=5338, K=17519, P=27329.03, Q=4583, R=18004  fmt #,##0
    E,L,S  =C5+D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23125, L=22857, S=22587
    F,M,T  =E5/B5   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8461698055, M=0.8363633836, T=0.8264837793
    G,N  EMPTY (no value, no formula)
[6] A="Bodinga" | H="Bodinga" | O="Bodinga"
    B:D,I:K,P:R  entered values: B=45642.18, C=8872, D=32184, I=45642.18, J=7556, K=38783, P=45642.18, Q=9052, R=35492  fmt #,##0
    E,L,S  =C6+D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=41056, L=46339, S=44544
    F,M,T  =E6/B6   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8995188223, M=1.015267018, T=0.9759393614
    G,N  EMPTY (no value, no formula)
[7] A="Dange Shuni" | H="Dange Shuni" | O="Dange Shuni"
    B:D,I:K,P:R  entered values: B=50622.65, C=8952, D=33522, I=50622.65, J=10542, K=41604, P=50622.65, Q=9241, R=39174  fmt #,##0
    E,L,S  =C7+D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=42474, L=52146, S=48415
    F,M,T  =E7/B7   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8390315402, M=1.030092261, T=0.9563900744
    G,N  EMPTY (no value, no formula)
[8] A="Gada" | H="Gada" | O="Gada"
    B:D,I:K,P:R  entered values: B=64601.33, C=13675, D=56935, I=64601.33, J=11475, K=54104, P=64601.33, Q=11793, R=51912  fmt #,##0
    E,L,S  =C8+D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=70610, L=65579, S=63705
    F,M,T  =E8/B8   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.093011553, M=1.015133899, T=0.9861252083
    G,N  EMPTY (no value, no formula)
[9] A="Goronyo" | H="Goronyo" | O="Goronyo"
    B:D,I:K,P:R  entered values: B=47435.02, C=7965, D=29382, I=47435.02, J=10450, K=38786, P=47435.02, Q=7937, R=35320  fmt #,##0
    E,L,S  =C9+D9   <- as written in E9  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=37347, L=49236, S=43257
    F,M,T  =E9/B9   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7873296986, M=1.037967308, T=0.9119211924
    G,N  EMPTY (no value, no formula)
[10] A="Gudu" | H="Gudu" | O="Gudu"
    B:D,I:K,P:R  entered values: B=24861.5, C=4568, D=19423, I=24861.5, J=4729, K=19311, P=24861.5, Q=4750, R=19709  fmt #,##0
    E,L,S  =C10+D10   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23991, L=24040, S=24459
    F,M,T  =E10/B10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9649860226, M=0.9669569415, T=0.9838103091
    G,N  EMPTY (no value, no formula)
[11] A="Gwadabawa" | H="Gwadabawa" | O="Gwadabawa"
    B:D,I:K,P:R  entered values: B=60201.5, C=11643, D=46161, I=60201.5, J=8370, K=49989, P=60201.5, Q=11007, R=48748  fmt #,##0
    E,L,S  =C11+D11   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=57804, L=58359, S=59755
    F,M,T  =E11/B11   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9601754109, M=0.9693944503, T=0.9925832413
    G,N  EMPTY (no value, no formula)
[12] A="Illela" | H="Illela" | O="Illela"
    B:D,I:K,P:R  entered values: B=39158.62, C=7217, D=26509, I=39158.62, J=7581, K=33773, P=39158.62, Q=9650, R=30109  fmt #,##0
    E,L,S  =C12+D12   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=33726, L=41354, S=39759
    F,M,T  =E12/B12   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8612663061, M=1.056063773, T=1.015332001
    G,N  EMPTY (no value, no formula)
[13] A="Isa" | H="Isa" | O="Isa"
    B:D,I:K,P:R  entered values: B=38017.29, C=8168, D=32434, I=38017.29, J=8238, K=24625, P=38017.29, Q=7851, R=30767  fmt #,##0
    E,L,S  =C13+D13   <- as written in E13  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40602, L=32863, S=38618
    F,M,T  =E13/B13   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.06798775, M=0.8644224772, T=1.015800968
    G,N  EMPTY (no value, no formula)
[14] A="Kebbe" | H="Kebbe" | O="Kebbe"
    B:D,I:K,P:R  entered values: B=32437.18, C=6708, D=19770, I=32437.18, J=11268, K=27371, P=32437.18, Q=10099, R=25240  fmt #,##0
    E,L,S  =C14+D14   <- as written in E14  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=26478, L=38639, S=35339
    F,M,T  =E14/B14   <- as written in F14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8162855094, M=1.191194796, T=1.089459688
    G,N  EMPTY (no value, no formula)
[15] A="Kware" | H="Kware" | O="Kware"
    B:D,I:K,P:R  entered values: B=34841.82, C=8627, D=25247, I=34841.82, J=9916, K=25785, P=34841.82, Q=8612, R=26331  fmt #,##0
    E,L,S  =C15+D15   <- as written in E15  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=33874, L=35701, S=34943
    F,M,T  =E15/B15   <- as written in F15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9722224614, M=1.024659447, T=1.002903981
    G,N  EMPTY (no value, no formula)
[16] A="Rabah" | H="Rabah" | O="Rabah"
    B:D,I:K,P:R  entered values: B=38814.15, C=8350, D=32182, I=38814.15, J=7632, K=31132, P=38814.15, Q=7062, R=29311  fmt #,##0
    E,L,S  =C16+D16   <- as written in E16  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40532, L=38764, S=36373
    F,M,T  =E16/B16   <- as written in F16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.044258344, M=0.9987079454, T=0.9371066995
    G,N  EMPTY (no value, no formula)
[17] A="Sabon Birni" | H="Sabon Birni" | O="Sabon Birni"
    B:D,I:K,P:R  entered values: B=54019.09, C=10121, D=31601, I=54019.09, J=17705, K=78085, P=54019.09, Q=10094, R=42979  fmt #,##0
    E,L,S  =C17+D17   <- as written in E17  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=41722, L=95790, S=53073
    F,M,T  =E17/B17   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7723565873, M=1.773262008, T=0.9824860063
    G,N  EMPTY (no value, no formula)
[18] A="Shagari" | H="Shagari" | O="Shagari"
    B:D,I:K,P:R  entered values: B=40700.09, C=8786, D=28178, I=40700.09, J=11186, K=37863, P=40700.09, Q=7142, R=30393  fmt #,##0
    E,L,S  =C18+D18   <- as written in E18  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=36964, L=49049, S=37535
    F,M,T  =E18/B18   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9082043799, M=1.20513247, T=0.9222338329
    G,N  EMPTY (no value, no formula)
[19] A="Silame" | H="Silame" | O="Silame"
    B:D,I:K,P:R  entered values: B=27160.12, C=6783, D=17128, I=27160.12, J=13795, K=31959, P=27160.12, Q=4857, R=15833  fmt #,##0
    E,L,S  =C19+D19   <- as written in E19  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23911, L=45754, S=20690
    F,M,T  =E19/B19   <- as written in F19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8803716626, M=1.684602277, T=0.7617786667
    G,N  EMPTY (no value, no formula)
[20] A="Sokoto North" | H="Sokoto North" | O="Sokoto North"
    B:D,I:K,P:R  entered values: B=60588.72, C=14089, D=50673, I=60588.72, J=11013, K=34457, P=60588.72, Q=12572, R=46943  fmt #,##0
    E,L,S  =C20+D20   <- as written in E20  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=64762, L=45470, S=59515
    F,M,T  =E20/B20   <- as written in F20  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.068878828, M=0.7504697244, T=0.9822785495
    G,N  EMPTY (no value, no formula)
[21] A="Sokoto South" | H="Sokoto South" | O="Sokoto South"
    B:D,I:K,P:R  entered values: B=50718.41, C=8921, D=36162, I=50718.41, J=8511, K=32756, P=50718.41, Q=9913, R=41852  fmt #,##0
    E,L,S  =C21+D21   <- as written in E21  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=45083, L=41267, S=51765
    F,M,T  =E21/B21   <- as written in F21  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8888882755, M=0.8136493238, T=1.020635308
    G,N  EMPTY (no value, no formula)
[22] A="Tambuwal" | H="Tambuwal" | O="Tambuwal"
    B:D,I:K,P:R  entered values: B=58529.12, C=11781, D=46287, I=58529.12, J=17365, K=55145, P=58529.12, Q=10160, R=41933  fmt #,##0
    E,L,S  =C22+D22   <- as written in E22  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=58068, L=72510, S=52093
    F,M,T  =E22/B22   <- as written in F22  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9921215286, M=1.238870497, T=0.8900355925
    G,N  EMPTY (no value, no formula)
[23] A="Tangaza" | H="Tangaza" | O="Tangaza"
    B:D,I:K,P:R  entered values: B=29625.56, C=7274, D=23430, I=29625.56, J=5606, K=24116, P=29625.56, Q=5316, R=24085  fmt #,##0
    E,L,S  =C23+D23   <- as written in E23  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=30704, L=29722, S=29401
    F,M,T  =E23/B23   <- as written in F23  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.03640235, M=1.003255297, T=0.9924200589
    G,N  EMPTY (no value, no formula)
[24] A="Tureta" | H="Tureta" | O="Tureta"
    B:D,I:K,P:R  entered values: B=17790.46, C=2753, D=11290, I=17790.46, J=8305, K=23367, P=17790.46, Q=5475, R=18581  fmt #,##0
    E,L,S  =C24+D24   <- as written in E24  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=14043, L=31672, S=24056
    F,M,T  =E24/B24   <- as written in F24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7893556434, M=1.780279993, T=1.352185385
    G,N  EMPTY (no value, no formula)
[25] A="Wamakko" | H="Wamakko" | O="Wamakko"
    B:D,I:K,P:R  entered values: B=46738.48, C=14302, D=61644, I=46738.48, J=8424, K=46989, P=46738.48, Q=8884, R=42511  fmt #,##0
    E,L,S  =C25+D25   <- as written in E25  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=75946, L=55413, S=51395
    F,M,T  =E25/B25   <- as written in F25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.624913776, M=1.185596964, T=1.099629256
    G,N  EMPTY (no value, no formula)
[26] A="Wurno" | H="Wurno" | O="Wurno"
    B:D,I:K,P:R  entered values: B=42233.77, C=6860, D=28650, I=42233.77, J=6310, K=27968, P=42233.77, Q=7881, R=34078  fmt #,##0
    E,L,S  =C26+D26   <- as written in E26  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=35510, L=34278, S=41959
    F,M,T  =E26/B26   <- as written in F26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.840796358, M=0.8116253889, T=0.9934940688
    G,N  EMPTY (no value, no formula)
[27] A="Yabo" | H="Yabo" | O="Yabo"
    B:D,I:K,P:R  entered values: B=29926.9, C=6271, D=21589, I=29926.9, J=6117, K=25612, P=29926.9, Q=5494, R=24487  fmt #,##0
    E,L,S  =C27+D27   <- as written in E27  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=27860, L=31729, S=29981
    F,M,T  =E27/B27   <- as written in F27  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9309350451, M=1.060216728, T=1.001807738
    G,N  EMPTY (no value, no formula)
[28] A="TOTAL CYCLE 1" | H="TOTAL CYCLE 2" | O="TOTAL CYCLE 3"
    B:E,I:L,P:S  =SUM(B5:B27)   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=961992.99, C=199014, D=727178, E=926192, I=961992.99, J=217432, K=821099, L=1038531, P=961992.99, Q=189425, R=753792, S=943217
    F,M,T  =E28/B28   <- as written in F28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9627845625, M=1.079561921, T=0.9804821967
    G,N  EMPTY (no value, no formula)
[30] A="LGA" | B="Targets" | C="Received SP+AQ"
[31] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage"
[32] B="3- 59 M" | C="3-11 M" | D="12-59 M"
[33] A="Binji"
    B:D  entered values: B=27329.03, C=3638, D=13899  fmt #,##0
    E  =C33+D33   <- as written in E33  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=17537
    F  =E33/B33   <- as written in F33  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6416985894
[34] A="Bodinga"
    B:D  entered values: B=45642.18, C=8454, D=29617  fmt #,##0
    E  =C34+D34   <- as written in E34  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=38071
    F  =E34/B34   <- as written in F34  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.834118791
[35] A="Dange Shuni"
    B:D  entered values: B=50622.65, C=8275, D=30241  fmt #,##0
    E  =C35+D35   <- as written in E35  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=38516
    F  =E35/B35   <- as written in F35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7608451948
[36] A="Gada"
    B:D  entered values: B=64601.33, C=11772, D=51842  fmt #,##0
    E  =C36+D36   <- as written in E36  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=63614
    F  =E36/B36   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9847165685
[37] A="Goronyo"
    B:D  entered values: B=47435.02, C=6232, D=24365  fmt #,##0
    E  =C37+D37   <- as written in E37  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=30597
    F  =E37/B37   <- as written in F37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6450297691
[38] A="Gudu"
    B:D  entered values: B=24861.5, C=3764, D=14102  fmt #,##0
    E  =C38+D38   <- as written in E38  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=17866
    F  =E38/B38   <- as written in F38  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7186211612
[39] A="Gwadabawa"
    B:D  entered values: B=60201.5, C=9406, D=38057  fmt #,##0
    E  =C39+D39   <- as written in E39  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47463
    F  =E39/B39   <- as written in F39  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7884022823
[40] A="Illela"
    B:D  entered values: B=39158.62, C=7317, D=24735  fmt #,##0
    E  =C40+D40   <- as written in E40  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=32052
    F  =E40/B40   <- as written in F40  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8185170979
[41] A="Isa"
    B:D  entered values: B=38017.29, C=7537, D=28652  fmt #,##0
    E  =C41+D41   <- as written in E41  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=36189
    F  =E41/B41   <- as written in F41  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9519089867
[42] A="Kebbe"
    B:D  entered values: B=32437.18, C=6291, D=18002  fmt #,##0
    E  =C42+D42   <- as written in E42  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=24293
    F  =E42/B42   <- as written in F42  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7489245366
[43] A="Kware"
    B:D  entered values: B=34841.82, C=9970, D=23892  fmt #,##0
    E  =C43+D43   <- as written in E43  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=33862
    F  =E43/B43   <- as written in F43  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9718780477
[44] A="Rabah"
    B:D  entered values: B=38814.15, C=4020, D=20184  fmt #,##0
    E  =C44+D44   <- as written in E44  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=24204
    F  =E44/B44   <- as written in F44  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6235870166
[45] A="Sabon Birni"
    B:D  entered values: B=54019.09, C=8127, D=31193  fmt #,##0
    E  =C45+D45   <- as written in E45  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=39320
    F  =E45/B45   <- as written in F45  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7278908253
[46] A="Shagari"
    B:D  entered values: B=40700.09, C=6885, D=23180  fmt #,##0
    E  =C46+D46   <- as written in E46  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=30065
    F  =E46/B46   <- as written in F46  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7386961552
[47] A="Silame"
    B:D  entered values: B=27160.12, C=4192, D=14278  fmt #,##0
    E  =C47+D47   <- as written in E47  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=18470
    F  =E47/B47   <- as written in F47  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.680041178
[48] A="Sokoto North"
    B:D  entered values: B=60588.72, C=12572, D=46943  fmt #,##0
    E  =C48+D48   <- as written in E48  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=59515
    F  =E48/B48   <- as written in F48  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9822785495
[49] A="Sokoto South"
    B:D  entered values: B=50718.41, C=8018, D=35700  fmt #,##0
    E  =C49+D49   <- as written in E49  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=43718
    F  =E49/B49   <- as written in F49  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8619749712
[50] A="Tambuwal"
    B:D  entered values: B=58529.12, C=8318, D=32627  fmt #,##0
    E  =C50+D50   <- as written in E50  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40945
    F  =E50/B50   <- as written in F50  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6995663014
[51] A="Tangaza"
    B:D  entered values: B=29625.56, C=4483, D=18288  fmt #,##0
    E  =C51+D51   <- as written in E51  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=22771
    F  =E51/B51   <- as written in F51  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7686268209
[52] A="Tureta"
    B:D  entered values: B=17790.46, C=2854, D=11262  fmt #,##0
    E  =C52+D52   <- as written in E52  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=14116
    F  =E52/B52   <- as written in F52  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.7934589662
[53] A="Wamakko"
    B:D  entered values: B=46738.48, C=9477, D=37967  fmt #,##0
    E  =C53+D53   <- as written in E53  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=47444
    F  =E53/B53   <- as written in F53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.015095057
[54] A="Wurno"
    B:D  entered values: B=42233.77, C=7178, D=26421  fmt #,##0
    E  =C54+D54   <- as written in E54  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=33599
    F  =E54/B54   <- as written in F54  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.795548207
[55] A="Yabo"
    B:D  entered values: B=29926.9, C=5423, D=19638  fmt #,##0
    E  =C55+D55   <- as written in E55  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=25061
    F  =E55/B55   <- as written in F55  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8374071488
[56] A="TOTAL CYCLE 4+A13"
    B:E  =SUM(B33:B55)   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=961992.99, C=164203, D=615085, E=779288
    F  =E56/B56   <- as written in F56  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.810076589
```
