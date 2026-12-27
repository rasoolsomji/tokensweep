# 2022 Pakistan targets and treat

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Source:" | C="https://docs.google.com/spreadsheets/d/1HvUECyE-qPKoPxqn_IepBqXouIpeoUQt/edit#gid=823789830"
[4] C="Pakistan Treatment Figures"
[5] C="Summary"
    D,H,L,R  entered values: D=2019, H=2020, L=2021, R=2022
    E:G,I:K,M:Q  EMPTY (no value, no formula)
[6] C="Program" | D="Round" | E="SAC" | H="Round" | I="SAC" | L="Round" | M="SAC" | R="Round" | S="SAC" | V="Adolescelent girls (15-18)" | X="Total treated" | Y="Coverage"
[7] E="Total targeted for STH treatment" | F="Total treated for STH" | G="Treatment coverage (%)" | I="Total targeted for STH treatment" | J="Total treated for STH" | K="Treatment coverage (%)" | M="Total targeted SAC" | N="Total SAC in at risk districts (census)" | O="Total treated for STH" | P="Therapeutic Treatment coverage (%) *" | Q="Total programmatic coverage (%)" | S="Total targeted SAC" | T="Total SAC in at risk districts (census)" | U="Total SAC treated for STH" | V="Total targeted adolescent girls" | W="Total treated adolescent girls" | X="Total SAC + adolescelent girls treated" | Y="Therapeutic Treatment coverage (%) *" | Z="Total programmatic coverage (%)"
[8] C="GB" | R="June 2022, R1"
    S:U,X  entered values: S=185169, T=266519, U=117681, X=117681  fmt #,##0
    Y:Z  entered values: Y=0.44, Z=0.64  fmt 0%
    V:W  EMPTY (no value, no formula)
[9] C="ICT" | D="January R1 W1" | H="January R2" | L="August R3" | R="Jan 2023, R4"
    E  =G25   <- as written in E9  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=225387
    F:G  =J25   <- as written in F9  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=110670, G=0.4910221086
    I:J,M:N,S:U,X  entered values: I=547086, J=168986, M=411492, N=536642, S=432936, T=562938, U=357533, X=357533  fmt #,##0
    K,P:Q,Y:Z  entered values: K=0.3088837952, P=0.4017128738, Q=0.5238886783, Y=0.64, Z=0.83  fmt 0%
    O  entered values: O=215576  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    V:W  EMPTY (no value, no formula)
[10] D="April R1 W2"
    E  =N25   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=259762
    F:G  =Q25   <- as written in F10  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=89650, G=0.3451236132
[11] C="KP" | D="October R1" | L="Oct R2" | R="Nov 2022, R3"
    E  =G46   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=332016
    F:G  =J46   <- as written in F11  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=162278, G=0.4887656017
    M:O,S:U,X  entered values: M=4296475, N=7779071, O=3839905, S=5972313, T=8012207, U=5080920, X=5080920  fmt #,##0
    P:Q,Y:Z  entered values: P=0.4936199965, Q=0.8937338167, Y=0.63, Z=0.85  fmt 0%
    H:K,V:W  EMPTY (no value, no formula)
[12] C="Punjab" | L="Sept/Oct R1" | R="Nov/Dec 2022, R2"
    M:O,S:U,X  entered values: M=2016799, N=3018203, O=1607706, S=2156848, T=3072742, U=1844319, X=1844319  fmt #,##0
    P:Q,Y:Z  entered values: P=0.5326699364, Q=0.7971572774, Y=0.6, Z=0.86  fmt 0%
    V:W  EMPTY (no value, no formula)
[13] C="Sindh" | H="January Pilot" | L="November R1" | R="Jan 2023, R2" | Z="N/A"
    I:J,M:O,S:U,X  entered values: I=545995, J=212005, M=3949835, N=3949835, O=2657391, S=4336730, T=4336730, U=3969894, X=4536025  fmt #,##0
    K,P:Q,Y  entered values: K=0.3882911016, P=0.6727853189, Q=0.6727853189, Y=0.96  fmt 0%
    V:W  entered values: V=408311, W=566131  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[14] C="Balochistan" | R="May 2022, R1"
    S:U,X  entered values: S=193096, T=185040, U=93680, X=93680  fmt #,##0
    Y:Z  entered values: Y=0.51, Z=0.49  fmt 0%
    V:W  EMPTY (no value, no formula)
[15] C="AJK" | R="May/June 2022, R1"
    S:U,X  entered values: S=473958, T=521700, U=303837, X=303837  fmt #,##0
    Y:Z  entered values: Y=0.58, Z=0.64  fmt 0%
    V:W  EMPTY (no value, no formula)
[16] C="Total" | H="Total"
    E:F  =sum(E9:E13)   <- as written in E16  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=817165, F=362598
    G  =F16/E16   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.4437267871
    I:J,M:O,S:U,X  entered values: I=1093081, J=380991, M=10674601, N=15283751, O=8320578, S=13751050, T=16957876, U=11767864, X=12333995  fmt #,##0
    K,P:Q,Y:Z  entered values: K=0.3485478203, P=0.5444068017, Q=0.7794743804, Y=0.69, Z=0.86  fmt 0%
    V:W  entered values: V=408311, W=566131  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    L,R  EMPTY (no value, no formula)
[19] C="Color coding:"
[20] D="Not implemented/other"
[22] D="ICT is one district so data is not disaggregated" | E="Round 1 wave I- Jan 31, 2019" | L="Round 1 wave II - April 30, 2019" | S="Round 2 - January 23, 2020" | AA="Round 3 - August 2021" | AH="Round 4 - January 2023 (counted for 2022)"
[23] C="Zone" | E="Targeted Population" | H="Treated Population" | K="STH treatment coverage (%)" | L="Targeted Population" | O="Treated Population" | R="STH treatment coverage (%)" | S="Targeted Population" | V="Treated Population" | Z="STH treatment coverage (%)" | AA="Targeted Population" | AC="Treated Population" | AF="STH Programmatic Coverage (%)" | AG="STH Therapeutic Coverage (%)" | AH="Targeted Population" | AJ="Treated Population" | AM="STH Programmatic Coverage (%)" | AN="STH Therapeutic Coverage (%)"
[24] E="# of enrolled SAC targeted" | F="# of OOSC targeted" | G="Total # of SAC (enrolled + OOSC) targeted" | H="# of enrolled SAC treated" | I="# of OOSC treated" | J="Total # of SAC (enrolled + OOSC) treated" | L="# of enrolled SAC targeted" | M="# of OOSC targeted" | N="Total # of SAC (enrolled + OOSC) targeted" | O="# of enrolled SAC treated" | P="# of OOSC treated" | Q="Total # of SAC (enrolled + OOSC) treated" | S="# of enrolled SAC targeted" | T="# of OOSC targeted" | U="Total # of SAC (enrolled + OOSC) targeted" | V="# of enrolled SAC treated" | W="# of OOSC treated" | X="No children treated via health facilities" | Y="Total # of SAC (enrolled + OOSC) treated" | AA="# of enrolled SAC targeted" | AB="# of total SAC (per census)" | AC="# of enrolled SAC treated" | AD="# of OOSC treated" | AE="Total # of SAC (enrolled + OOSC) treated" | AH="# of enrolled SAC targeted" | AI="# of total SAC (per census)" | AJ="# of enrolled SAC treated" | AK="# of OOSC treated" | AL="Total # of SAC (enrolled + OOSC) treated"
[25] C="ICT"
    E:G,L:N,S:U,AA:AD,AH:AI,AL  entered values: E=214387, F=11000, G=225387, L=253762, M=6000, N=259762, S=536086, T=11000, U=547086, AA=411492, AB=536642, AC=203213, AD=12363, AH=432936, AI=562938, AL=357533  fmt #,##0
    H  =53946+51640   <- as written in H25  (pattern 1 of 15 in this row)  fmt #,##0
        values: H=105586
    I  =2762+2322   <- as written in I25  (pattern 2 of 15 in this row)  fmt #,##0
        values: I=5084
    J  =56708+53962   <- as written in J25  (pattern 3 of 15 in this row)  fmt #,##0
        values: J=110670
    K,R  =J25/G25   <- as written in K25  (pattern 4 of 15 in this row)  fmt 0%
        values: K=0.4910221086, R=0.3451236132
    O  =45493+41176   <- as written in O25  (pattern 5 of 15 in this row)  fmt #,##0
        values: O=86669
    P  =1435+1546   <- as written in P25  (pattern 6 of 15 in this row)  fmt #,##0
        values: P=2981
    Q  =46928+42722   <- as written in Q25  (pattern 7 of 15 in this row)  fmt #,##0
        values: Q=89650
    V  =81993+79899   <- as written in V25  (pattern 8 of 15 in this row)  fmt #,##0
        values: V=161892
    W  =3692+3402   <- as written in W25  (pattern 9 of 15 in this row)  fmt #,##0
        values: W=7094
    Y  =V25+W25+X25   <- as written in Y25  (pattern 10 of 15 in this row)  fmt #,##0
        values: Y=168986
    Z,AF,AM  =Y25/U25   <- as written in Z25  (pattern 11 of 15 in this row)  fmt 0%
        values: Z=0.3088837952, AF=0.5238886783, AM=0.8258333795
    AE  =AC25+AD25   <- as written in AE25  (pattern 12 of 15 in this row)  fmt #,##0
        values: AE=215576
    AG,AN  =AE25/AB25   <- as written in AG25  (pattern 13 of 15 in this row)  fmt 0%
        values: AG=0.4017128738, AN=0.6351196757
    AJ  =142130+105054+3666   <- as written in AJ25  (pattern 14 of 15 in this row)  fmt #,##0
        values: AJ=250850
    AK  =7059+99473+151   <- as written in AK25  (pattern 15 of 15 in this row)  fmt #,##0
        values: AK=106683
    X  EMPTY (no value, no formula)
[27] E="Round 1 - Oct 31, 2019" | L="One round conducted in KP in 2019 based on treatment strategy" | S="Round postponed in 2020 due to COVID-19"
    AA,AH  entered values: AA=2021, AH=2022
[28] C="Zone" | D="District" | E="Targeted Population" | H="Treated Population" | K="STH treatment coverage (%)" | AA="Targeted Population" | AC="Treated Population" | AF="STH Programmatic Coverage (%)" | AG="STH Therapeutic Coverage (%)" | AH="Targeted Population" | AK="Treated Population" | AN="STH Programmatic Coverage (%)" | AO="STH Therapeutic Coverage (%)"
[29] E="# of enrolled SAC targeted (5-14 years)" | F="No data for # of OOSC in KP" | G="Total # of SAC (enrolled + OOSC) targeted" | H="# of enrolled SAC treated" | I="# of OOSC treated" | J="Total # of SAC (enrolled + OOSC) treated" | AA="# of enrolled SAC targeted" | AB="# of total SAC (per census)" | AC="# of enrolled SAC treated" | AD="# of OOSC treated" | AE="Total # of SAC (enrolled + OOSC) treated" | AH="# of enrolled SAC targeted" | AI="# of total SAC targeted" | AJ="# of total SAC (per census)" | AK="# of enrolled SAC treated" | AL="# of OOSC treated" | AM="Total # of SAC (enrolled + OOSC) treated"
[30] C="KP" | D="Bajaur"
    AA:AD,AH:AM  entered values: AA=198391, AB=412638, AC=136429, AD=10891, AH=218579, AI=227290, AJ=425966, AK=177477, AL=22724, AM=206636  fmt #,##0
    AE  =AC30+AD30   <- as written in AE30  (pattern 1 of 3 in this row)  fmt #,##0
        values: AE=147320
    AF,AN  =AE30/AA30   <- as written in AF30  (pattern 2 of 3 in this row)  fmt 0%
        values: AF=0.7425740079, AN=0.9091293062
    AG,AO  =AE30/AB30   <- as written in AG30  (pattern 3 of 3 in this row)  fmt 0%
        values: AG=0.3570199545, AO=0.4850997497
[31] C="KP" | D="Battagram"
    E,G,AA:AD,AH:AM  entered values: E=85969, G=85969, AA=96191, AB=163142, AC=78325, AD=35422, AH=90423, AI=101413, AJ=166943, AK=77682, AL=8221, AM=92489  fmt #,##0
    H  =44857+22366   <- as written in H31  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=67223
    I  =3755+4171   <- as written in I31  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=7926
    J  =sum(H31:I31)   <- as written in J31  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=75149
    K  =J31/G31   <- as written in K31  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.8741406786
    AE  =AC31+AD31   <- as written in AE31  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=113747
    AF,AN  =AE31/AA31   <- as written in AF31  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=1.182511877, AN=0.9120033921
    AG,AO  =AE31/AB31   <- as written in AG31  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.6972269557, AO=0.5540154424
    F,L:Z  EMPTY (no value, no formula)
[32] C="KP" | D="Haripur"
    E,G,AA:AD,AH:AM  entered values: E=222682, G=222682, AA=214379, AB=245225, AC=183443, AD=12654, AH=211736, AI=210334, AJ=250032, AK=162929, AL=4948, AM=181288  fmt #,##0
    H  =101617+81401   <- as written in H32  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=183018
    I  =10683+7319   <- as written in I32  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=18002
    J  =sum(H32:I32)   <- as written in J32  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=201020
    K  =J32/G32   <- as written in K32  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.9027222676
    AE  =AC32+AD32   <- as written in AE32  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=196097
    AF,AN  =AE32/AA32   <- as written in AF32  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9147211247, AN=0.8619053505
    AG,AO  =AE32/AB32   <- as written in AG32  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.7996615353, AO=0.7250591924
    F,L:Z  EMPTY (no value, no formula)
[33] C="KP" | D="Khyber"
    AA:AD,AH:AM  entered values: AA=140048, AB=359549, AC=97569, AD=5677, AH=61189, AI=86609, AJ=370839, AK=46457, AL=5415, AM=59217  fmt #,##0
    AE  =AC33+AD33   <- as written in AE33  (pattern 1 of 3 in this row)  fmt #,##0
        values: AE=103246
    AF,AN  =AE33/AA33   <- as written in AF33  (pattern 2 of 3 in this row)  fmt 0%
        values: AF=0.7372186679, AN=0.683728019
    AG,AO  =AE33/AB33   <- as written in AG33  (pattern 3 of 3 in this row)  fmt 0%
        values: AG=0.2871541848, AO=0.159683852
[34] C="KP" | D="Kohistan (Kolai Palas, Upper Kohistan, Lower Kohistan)"
    E,G,AA:AB,AH,AJ:AM  entered values: E=71019, G=71019, AA=72993, AB=294904, AH=60328, AJ=302866, AK=49843, AL=7908, AM=64171  fmt #,##0
    H  =46543+15003   <- as written in H34  (pattern 1 of 10 in this row)  fmt #,##0
        values: H=61546
    I  =1861+1183   <- as written in I34  (pattern 2 of 10 in this row)  fmt #,##0
        values: I=3044
    J  =sum(H34:I34)   <- as written in J34  (pattern 3 of 10 in this row)  fmt #,##0
        values: J=64590
    K  =J34/G34   <- as written in K34  (pattern 4 of 10 in this row)  fmt 0%
        values: K=0.9094749292
    AC  =24220+24150 +11654   <- as written in AC34  (pattern 5 of 10 in this row)  fmt #,##0
        values: AC=60024
    AD  =1660+417+131   <- as written in AD34  (pattern 6 of 10 in this row)  fmt #,##0
        values: AD=2208
    AE  =AC34+AD34   <- as written in AE34  (pattern 7 of 10 in this row)  fmt #,##0
        values: AE=62232
    AF,AN  =AE34/AA34   <- as written in AF34  (pattern 8 of 10 in this row)  fmt 0%
        values: AF=0.8525749044, AN=0.7443136345
    AG,AO  =AE34/AB34   <- as written in AG34  (pattern 9 of 10 in this row)  fmt 0%
        values: AG=0.2110246046, AO=0.2118791809
    AI  =25549+11941+48725   <- as written in AI34  (pattern 10 of 10 in this row)  fmt #,##0
        values: AI=86215
    F,L:Z  EMPTY (no value, no formula)
[35] C="KP" | D="Torghar"
    E,G,AA:AD,AH:AM  entered values: E=25384, G=25384, AA=29749, AB=53484, AC=23290, AD=4177, AH=27997, AI=31471, AJ=53430, AK=22804, AL=1033, AM=24963  fmt #,##0
    H  =15677+4809   <- as written in H35  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=20486
    I  =1666+1423   <- as written in I35  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=3089
    J  =sum(H35:I35)   <- as written in J35  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=23575
    K  =J35/G35   <- as written in K35  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.928734636
    AE  =AC35+AD35   <- as written in AE35  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=27467
    AF,AN  =AE35/AA35   <- as written in AF35  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9232915392, AN=0.793206444
    AG,AO  =AE35/AB35   <- as written in AG35  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.5135554558, AO=0.4672094329
    F,L:Z  EMPTY (no value, no formula)
[36] C="KP" | D="Buner"
    E,G,AA:AD,AH:AM  entered values: E=192602, G=192602, AA=238040, AB=308575, AC=197835, AD=21138, AH=224354, AI=252157, AJ=317955, AK=179801, AL=3701, AM=184983  fmt #,##0
    H  =115734+67156   <- as written in H36  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=182890
    I  =3375+2162   <- as written in I36  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=5537
    J  =sum(H36:I36)   <- as written in J36  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=188427
    K  =J36/G36   <- as written in K36  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.9783231742
    AE  =AC36+AD36   <- as written in AE36  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=218973
    AF,AN  =AE36/AA36   <- as written in AF36  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9199000168, AN=0.7336024778
    AG,AO  =AE36/AB36   <- as written in AG36  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.709626509, AO=0.5817898759
    F,L:Z  EMPTY (no value, no formula)
[37] C="KP" | D="Chitral (Upper Chitral & Lower Chitral)"
    E,G,AA:AB,AH,AJ:AM  entered values: E=106188, G=106188, AA=120545, AB=116087, AH=111354, AJ=118177, AK=97979, AL=2584, AM=101072  fmt #,##0
    H  =39306+35908   <- as written in H37  (pattern 1 of 10 in this row)  fmt #,##0
        values: H=75214
    I  =1343+1441   <- as written in I37  (pattern 2 of 10 in this row)  fmt #,##0
        values: I=2784
    J  =sum(H37:I37)   <- as written in J37  (pattern 3 of 10 in this row)  fmt #,##0
        values: J=77998
    K  =J37/G37   <- as written in K37  (pattern 4 of 10 in this row)  fmt 0%
        values: K=0.7345274419
    AC  =59262+35374   <- as written in AC37  (pattern 5 of 10 in this row)  fmt #,##0
        values: AC=94636
    AD  =7009+3601   <- as written in AD37  (pattern 6 of 10 in this row)  fmt #,##0
        values: AD=10610
    AE  =AC37+AD37   <- as written in AE37  (pattern 7 of 10 in this row)  fmt #,##0
        values: AE=105246
    AF,AN  =AE37/AA37   <- as written in AF37  (pattern 8 of 10 in this row)  fmt 0%
        values: AF=0.8730847401, AN=0.8380693361
    AG,AO  =AE37/AB37   <- as written in AG37  (pattern 9 of 10 in this row)  fmt 0%
        values: AG=0.9066131436, AO=0.8552594837
    AI  =76802+43799   <- as written in AI37  (pattern 10 of 10 in this row)  fmt 0%
        values: AI=120601
    F,L:Z  EMPTY (no value, no formula)
[38] C="KP" | D="Dir Lower"
    E,G,AA:AD,AH:AM  entered values: E=387886, G=387886, AA=441381, AB=497067, AC=385243, AD=28494, AH=364492, AI=431165, AJ=513321, AK=311255, AL=32899, AM=347301  fmt #,##0
    H  =134628+91454   <- as written in H38  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=226082
    I  =7466+4650   <- as written in I38  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=12116
    J  =sum(H38:I38)   <- as written in J38  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=238198
    K  =J38/G38   <- as written in K38  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.6140928005
    AE  =AC38+AD38   <- as written in AE38  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=413737
    AF,AN  =AE38/AA38   <- as written in AF38  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9373693023, AN=0.8054944163
    AG,AO  =AE38/AB38   <- as written in AG38  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.8323566038, AO=0.676576645
    F,L:Z  EMPTY (no value, no formula)
[39] C="KP" | D="Dir Upper"
    E,G,AA:AD,AH:AM  entered values: E=229449, G=229449, AA=221864, AB=348368, AC=208787, AD=2010, AH=285016, AI=275886, AJ=359725, AK=227645, AL=862, AM=235842  fmt #,##0
    H  =89764+59482   <- as written in H39  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=149246
    I  =674+171   <- as written in I39  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=845
    J  =sum(H39:I39)   <- as written in J39  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=150091
    K  =J39/G39   <- as written in K39  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.6541366491
    AE  =AC39+AD39   <- as written in AE39  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=210797
    AF,AN  =AE39/AA39   <- as written in AF39  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9501180904, AN=0.8548530915
    AG,AO  =AE39/AB39   <- as written in AG39  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.6050986313, AO=0.6556174856
    F,L:Z  EMPTY (no value, no formula)
[40] C="KP" | D="Malakand"
    E,G,AA:AD,AH:AM  entered values: E=187931, G=187931, AA=234008, AB=224313, AC=164704, AD=16754, AH=199335, AI=227727, AJ=229831, AK=168595, AL=13903, AM=186600  fmt #,##0
    H  =67962+55342   <- as written in H40  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=123304
    I  =1712+1360   <- as written in I40  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=3072
    J  =sum(H40:I40)   <- as written in J40  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=126376
    K  =J40/G40   <- as written in K40  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.6724595729
    AE  =AC40+AD40   <- as written in AE40  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=181458
    AF,AN  =AE40/AA40   <- as written in AF40  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.7754350279, AN=0.8194021789
    AG,AO  =AE40/AB40   <- as written in AG40  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.808949994, AO=0.8119009185
    F,L:Z  EMPTY (no value, no formula)
[41] C="KP" | D="Shangla"
    E,G,AA:AD,AH:AM  entered values: E=132064, G=132064, AA=154445, AB=267591, AC=124184, AD=2671, AH=146810, AI=168193, AJ=275565, AK=123167, AL=7631, AM=135170  fmt #,##0
    H  =67859+32078   <- as written in H41  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=99937
    I  =4292+2424   <- as written in I41  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=6716
    J  =sum(H41:I41)   <- as written in J41  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=106653
    K  =J41/G41   <- as written in K41  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.807585716
    AE  =AC41+AD41   <- as written in AE41  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=126855
    AF,AN  =AE41/AA41   <- as written in AF41  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.8213603548, AN=0.803660081
    AG,AO  =AE41/AB41   <- as written in AG41  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.474063029, AO=0.4905194782
    F,L:Z  EMPTY (no value, no formula)
[42] C="KP" | D="Swat"
    E,G,AA:AD,AH:AM  entered values: E=444294, G=444294, AA=364852, AB=785491, AC=331066, AD=25441, AH=490836, AI=692318, AJ=810941, AK=403385, AL=143702, AM=557976  fmt #,##0
    H  =230459+145571   <- as written in H42  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=376030
    I  =2570+1180   <- as written in I42  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=3750
    J  =sum(H42:I42)   <- as written in J42  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=379780
    K  =J42/G42   <- as written in K42  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.8547943479
    AE  =AC42+AD42   <- as written in AE42  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=356507
    AF,AN  =AE42/AA42   <- as written in AF42  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.9771277121, AN=0.8059533336
    AG,AO  =AE42/AB42   <- as written in AG42  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.453865162, AO=0.6880599205
    F,L:Z  EMPTY (no value, no formula)
[43] C="KP" | D="Mardan"
    E,G,AA:AD,AH:AM  entered values: E=540340, G=540340, AA=397494, AB=726253, AC=347257, AD=5591, AH=517200, AI=701129, AJ=745063, AK=413328, AL=320207, AM=733535  fmt #,##0
    H  =117615+57712   <- as written in H43  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=175327
    I  =10655+5750   <- as written in I43  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=16405
    J  =sum(H43:I43)   <- as written in J43  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=191732
    K  =J43/G43   <- as written in K43  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.3548358441
    AE  =AC43+AD43   <- as written in AE43  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=352848
    AF,AN  =AE43/AA43   <- as written in AF43  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.8876813235, AN=1.04621974
    AG,AO  =AE43/AB43   <- as written in AG43  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.4858472185, AO=0.9845274829
    F,L:Z  EMPTY (no value, no formula)
[44] C="KP" | D="Mohmand"
    AA:AD,AH:AM  entered values: AA=57524, AB=164657, AC=57840, AD=4840, AH=224030, AI=82535, AJ=167703, AK=46892, AL=1213, AM=55880  fmt #,##0
    AE  =AC44+AD44   <- as written in AE44  (pattern 1 of 3 in this row)  fmt #,##0
        values: AE=62680
    AF,AN  =AE44/AA44   <- as written in AF44  (pattern 2 of 3 in this row)  fmt 0%
        values: AF=1.089632154, AN=0.6770461017
    AG,AO  =AE44/AB44   <- as written in AG44  (pattern 3 of 3 in this row)  fmt 0%
        values: AG=0.3806701203, AO=0.333208112
[45] C="KP" | D="Swabi"
    E,G,AA:AD,AH:AM  entered values: E=365985, G=365985, AA=227893, AB=481565, AC=199937, AD=0, AH=324742, AI=482089, AJ=493315, AK=271395, AL=77671, AM=349066  fmt #,##0
    H  =93449+71992   <- as written in H45  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=165441
    I  =340+84   <- as written in I45  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=424
    J  =sum(H45:I45)   <- as written in J45  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=165865
    K  =J45/G45   <- as written in K45  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.4532016339
    AE  =AC45+AD45   <- as written in AE45  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=199937
    AF,AN  =AE45/AA45   <- as written in AF45  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.8773283953, AN=0.724069622
    AG,AO  =AE45/AB45   <- as written in AG45  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.4151817512, AO=0.7075925119
    F,L:Z  EMPTY (no value, no formula)
[46] C="KP" | D="Charsadda" | I="-"
    E,G,AA:AD,AH:AM  entered values: E=332016, G=332016, AA=301410, AB=499314, AC=275109, AD=8905, AH=325683, AI=476288, AJ=511398, AK=303316, AL=227116, AM=545143  fmt #,##0
    H  =98616+63662   <- as written in H46  (pattern 1 of 6 in this row)  fmt #,##0
        values: H=162278
    J  =sum(H46:I46)   <- as written in J46  (pattern 2 of 6 in this row)  fmt #,##0
        values: J=162278
    K  =J46/G46   <- as written in K46  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.4887656017
    AE  =AC46+AD46   <- as written in AE46  (pattern 4 of 6 in this row)  fmt #,##0
        values: AE=284014
    AF,AN  =AE46/AA46   <- as written in AF46  (pattern 5 of 6 in this row)  fmt 0%
        values: AF=0.9422845957, AN=1.144565893
    AG,AO  =AE46/AB46   <- as written in AG46  (pattern 6 of 6 in this row)  fmt 0%
        values: AG=0.5688084051, AO=1.065985788
    F,L:Z  EMPTY (no value, no formula)
[47] C="KP" | D="Nowshera"
    E,G,AA:AD,AH:AM  entered values: E=292725, G=292725, AA=291825, AB=457958, AC=217272, AD=24327, AH=297689, AI=458341, AJ=471468, AK=255885, AL=83896, AM=339781  fmt #,##0
    H  =83522+53192   <- as written in H47  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=136714
    I  =2160+1906   <- as written in I47  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=4066
    J  =sum(H47:I47)   <- as written in J47  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=140780
    K  =J47/G47   <- as written in K47  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.4809291998
    AE  =AC47+AD47   <- as written in AE47  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=241599
    AF,AN  =AE47/AA47   <- as written in AF47  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.8278900026, AN=0.7413279632
    AG,AO  =AE47/AB47   <- as written in AG47  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.5275571122, AO=0.7206873001
    F,L:Z  EMPTY (no value, no formula)
[48] C="KP" | D="Peshawar"
    E,G,AA:AD,AH:AM  entered values: E=702282, G=702282, AA=493443, AB=1372890, AC=423608, AD=11537, AH=547160, AI=860552, AJ=1427669, AK=397202, AL=282605, AM=679807  fmt #,##0
    H  =231914+122744   <- as written in H48  (pattern 1 of 7 in this row)  fmt #,##0
        values: H=354658
    I  =22955+35812   <- as written in I48  (pattern 2 of 7 in this row)  fmt #,##0
        values: I=58767
    J  =sum(H48:I48)   <- as written in J48  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=413425
    K  =J48/G48   <- as written in K48  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.5886880199
    AE  =AC48+AD48   <- as written in AE48  (pattern 5 of 7 in this row)  fmt #,##0
        values: AE=435145
    AF,AN  =AE48/AA48   <- as written in AF48  (pattern 6 of 7 in this row)  fmt 0%
        values: AF=0.8818546418, AN=0.7899662077
    AG,AO  =AE48/AB48   <- as written in AG48  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.3169554735, AO=0.4761656939
    F,L:Z  EMPTY (no value, no formula)
[49] C="KP" | D="Total"
    E,G:J  =sum(E31:E48)   <- as written in E49  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=4318816, G=4318816, H=2559394, I=146543, J=2705937
    K  =J49/G49   <- as written in K49  (pattern 2 of 6 in this row)  fmt 0%
        values: K=0.6265460256
    AA:AE  =sum(AA27:AA48)   <- as written in AA49  (pattern 3 of 6 in this row)  fmt #,##0
        values: AA=4298496, AB=7779071, AC=3606558, AD=233347, AE=3839905
    AF,AN  =AE49/AA49   <- as written in AF49  (pattern 4 of 6 in this row)  fmt 0%
        values: AF=0.8933136148, AN=0.8507457663
    AG,AO  =AE49/AB49   <- as written in AG49  (pattern 5 of 6 in this row)  fmt 0%
        values: AG=0.4936199965, AO=0.6341473704
    AH:AM  =SUM(AH30:AH48)   <- as written in AH49  (pattern 6 of 6 in this row)  fmt #,##0
        values: AH=4728953, AI=5972313, AJ=8012207, AK=3737037, AL=1248239, AM=5080920
    F,L:Z  EMPTY (no value, no formula)
[51] E="Program implemented started in 2020" | S="Pilot - Jan 29, 2020" | AA="Round 1 - November 2021" | AH="2022"
[52] C="Zone" | D="District" | S="Targeted Population" | V="Treated Population" | Z="STH treatment coverage (%)" | AA="Targeted Population" | AC="Treated Population" | AG="STH Therapeutic Coverage (%)" | AH="Targeted Population" | AL="Treated Population" | AP="SAC Therapeutic Coverage (%)" | AQ="Female Adolescent STH Therapeutic Coverage (%)" | AR="Total SAC and adolescents coverage"
[53] S="# of enrolled SAC targeted" | T="No OOSC targeted yet, focus on enrolled children in private and public school (~50% of SAC population in Pakistan)" | U="No total for OOSC + # enrolled SAC targeted" | V="# of enrolled SAC treated" | W="# of OOSC treated" | X="# of SAC treated via health facilities" | Y="Total # of SAC (enrolled + OOSC + HTR) treated" | AA="# of enrolled SAC targeted" | AB="# of total SAC (per census)" | AC="# of enrolled SAC treated" | AD="# of SAC treated at households" | AE="# of SAC treated at health facilities" | AF="Total # of SAC (enrolled + HH + HF) treated" | AH="# of enrolled SAC targeted" | AI="# of total at-risk SAC (govt data)" | AJ="# of total Female Adolescents (govt data)" | AL="# of enrolled SAC treated" | AM="# of SAC treated at households" | AN="Total # of SAC (enrolled + HH) treated" | AO="Total # of Female Adolescents treated"
[54] C="Sindh" | D="Central"
    S,AA:AE,AI:AJ,AL:AM,AO  entered values: S=100259, AA=149845, AB=641489, AC=84057, AD=251548, AE=522, AI=854823, AJ=75494, AL=254122, AM=544361, AO=106606  fmt #,##0
    V  =16784+20894   <- as written in V54  (pattern 1 of 10 in this row)  fmt #,##0
        values: V=37678
    W  =286+382   <- as written in W54  (pattern 2 of 10 in this row)  fmt #,##0
        values: W=668
    X  =1705+1840   <- as written in X54  (pattern 3 of 10 in this row)  fmt #,##0
        values: X=3545
    Y,AF  =sum(V54:X54)   <- as written in Y54  (pattern 4 of 10 in this row)  fmt #,##0
        values: Y=41891, AF=336127
    Z  =Y54/S54   <- as written in Z54  (pattern 5 of 10 in this row)  fmt 0%
        values: Z=0.4178278259
    AG  =AF54/AB54   <- as written in AG54  (pattern 6 of 10 in this row)  fmt 0%
        values: AG=0.5239793668
    AH  =175832+157820   <- as written in AH54  (pattern 7 of 10 in this row)  fmt #,##0
        values: AH=333652
    AN  =AL54+AM54   <- as written in AN54  (pattern 8 of 10 in this row)  fmt #,##0
        values: AN=798483
    AP:AQ  =AN54/AI54   <- as written in AP54  (pattern 9 of 10 in this row)  fmt 0%
        values: AP=0.934091619, AQ=1.412112221
    AR  =(AO54+AN54)/(AI54+AJ54)   <- as written in AR54  (pattern 10 of 10 in this row)  fmt 0%
        values: AR=0.9728823616
    T:U,AK  EMPTY (no value, no formula)
[55] C="Sindh" | D="East"
    S,AA:AE,AI:AJ,AL:AM,AO  entered values: S=54406, AA=181018, AB=721629, AC=133884, AD=244937, AE=1303, AI=684924, AJ=82191, AL=183893, AM=412417, AO=77214  fmt #,##0
    V  =5967+8338   <- as written in V55  (pattern 1 of 10 in this row)  fmt #,##0
        values: V=14305
    W  =248+375   <- as written in W55  (pattern 2 of 10 in this row)  fmt #,##0
        values: W=623
    X  =690+830   <- as written in X55  (pattern 3 of 10 in this row)  fmt #,##0
        values: X=1520
    Y,AF  =sum(V55:X55)   <- as written in Y55  (pattern 4 of 10 in this row)  fmt #,##0
        values: Y=16448, AF=380124
    Z  =Y55/S55   <- as written in Z55  (pattern 5 of 10 in this row)  fmt 0%
        values: Z=0.3023195971
    AG  =AF55/AB55   <- as written in AG55  (pattern 6 of 10 in this row)  fmt 0%
        values: AG=0.5267582096
    AH  =118044+119941   <- as written in AH55  (pattern 7 of 10 in this row)  fmt #,##0
        values: AH=237985
    AN  =AL55+AM55   <- as written in AN55  (pattern 8 of 10 in this row)  fmt #,##0
        values: AN=596310
    AP:AQ  =AN55/AI55   <- as written in AP55  (pattern 9 of 10 in this row)  fmt 0%
        values: AP=0.870622142, AQ=0.9394459247
    AR  =(AO55+AN55)/(AI55+AJ55)   <- as written in AR55  (pattern 10 of 10 in this row)  fmt 0%
        values: AR=0.8779961284
    T:U,AK  EMPTY (no value, no formula)
[56] C="Sindh" | D="Kemari" | S="-" | V:Y="-" | Z="-%"
    AA:AE,AI:AJ,AL:AM,AO  entered values: AA=184921, AB=1072230, AC=129232, AD=278644, AE=1289, AI=420237, AJ=36635, AL=151133, AM=225812, AO=60185  fmt #,##0
    AF  =sum(AC56:AE56)   <- as written in AF56  (pattern 1 of 6 in this row)  fmt #,##0
        values: AF=409165
    AG  =(AF56+AF57)/AB56   <- as written in AG56  (pattern 2 of 6 in this row)  fmt 0%
        values: AG=0.8246999245
    AH  =85454+88873   <- as written in AH56  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=174327
    AN  =AL56+AM56   <- as written in AN56  (pattern 4 of 6 in this row)  fmt #,##0
        values: AN=376945
    AP:AQ  =AN56/AI56   <- as written in AP56  (pattern 5 of 6 in this row)  fmt 0%
        values: AP=0.8969819411, AQ=1.642827897
    AR  =(AO56+AN56)/(AI56+AJ56)   <- as written in AR56  (pattern 6 of 6 in this row)  fmt 0%
        values: AR=0.9567887723
    AK  EMPTY (no value, no formula)
[57] C="Sindh" | D="West"
    S,AA,AC:AE,AI:AJ,AL:AM,AO  entered values: S=96068, AA=217292, AC=135956, AD=338272, AE=875, AI=592469, AJ=51631, AL=199422, AM=343714, AO=93850  fmt #,##0
    V  =18834+21506   <- as written in V57  (pattern 1 of 9 in this row)  fmt #,##0
        values: V=40340
    W  =796+838   <- as written in W57  (pattern 2 of 9 in this row)  fmt #,##0
        values: W=1634
    X  =1917+2201   <- as written in X57  (pattern 3 of 9 in this row)  fmt #,##0
        values: X=4118
    Y,AF  =sum(V57:X57)   <- as written in Y57  (pattern 4 of 9 in this row)  fmt #,##0
        values: Y=46092, AF=475103
    Z  =Y57/S57   <- as written in Z57  (pattern 5 of 9 in this row)  fmt 0%
        values: Z=0.4797851522
    AH  =116306+124071   <- as written in AH57  (pattern 6 of 9 in this row)  fmt #,##0
        values: AH=240377
    AN  =AL57+AM57   <- as written in AN57  (pattern 7 of 9 in this row)  fmt #,##0
        values: AN=543136
    AP:AQ  =AN57/AI57   <- as written in AP57  (pattern 8 of 9 in this row)  fmt 0%
        values: AP=0.9167331962, AQ=1.817706417
    AR  =(AO57+AN57)/(AI57+AJ57)   <- as written in AR57  (pattern 9 of 9 in this row)  fmt 0%
        values: AR=0.9889551312
    T:U,AB,AG,AK  EMPTY (no value, no formula)
[58] C="Sindh" | D="Korangi"
    S,AA:AE,AI:AJ,AL:AM,AO  entered values: S=113018, AA=275895, AB=607541, AC=172763, AD=348789, AE=1438, AI=665086, AJ=53053, AL=219366, AM=419989, AO=88580  fmt #,##0
    V  =13827+18708   <- as written in V58  (pattern 1 of 10 in this row)  fmt #,##0
        values: V=32535
    W  =560+853   <- as written in W58  (pattern 2 of 10 in this row)  fmt #,##0
        values: W=1413
    X  =2080+2214   <- as written in X58  (pattern 3 of 10 in this row)  fmt #,##0
        values: X=4294
    Y,AF  =sum(V58:X58)   <- as written in Y58  (pattern 4 of 10 in this row)  fmt #,##0
        values: Y=38242, AF=522990
    Z  =Y58/S58   <- as written in Z58  (pattern 5 of 10 in this row)  fmt 0%
        values: Z=0.338370879
    AG  =AF58/AB58   <- as written in AG58  (pattern 6 of 10 in this row)  fmt 0%
        values: AG=0.8608307917
    AH  =140577+137728   <- as written in AH58  (pattern 7 of 10 in this row)  fmt #,##0
        values: AH=278305
    AN  =AL58+AM58   <- as written in AN58  (pattern 8 of 10 in this row)  fmt #,##0
        values: AN=639355
    AP:AQ  =AN58/AI58   <- as written in AP58  (pattern 9 of 10 in this row)  fmt 0%
        values: AP=0.9613117702, AQ=1.669651104
    AR  =(AO58+AN58)/(AI58+AJ58)   <- as written in AR58  (pattern 10 of 10 in this row)  fmt 0%
        values: AR=1.013640813
    T:U,AK  EMPTY (no value, no formula)
[59] C="Sindh" | D="Malir"
    S,AA:AE,AI:AJ,AL:AM,AO  entered values: S=101262, AA=154134, AB=539673, AC=95380, AD=158762, AE=2669, AI=543775, AJ=58164, AL=192259, AM=256048, AO=77965  fmt #,##0
    V  =15923+12194   <- as written in V59  (pattern 1 of 10 in this row)  fmt #,##0
        values: V=28117
    W  =2895+2435   <- as written in W59  (pattern 2 of 10 in this row)  fmt #,##0
        values: W=5330
    X  =5316+5313   <- as written in X59  (pattern 3 of 10 in this row)  fmt #,##0
        values: X=10629
    Y,AF  =sum(V59:X59)   <- as written in Y59  (pattern 4 of 10 in this row)  fmt #,##0
        values: Y=44076, AF=256811
    Z  =Y59/S59   <- as written in Z59  (pattern 5 of 10 in this row)  fmt 0%
        values: Z=0.4352669313
    AG  =AF59/AB59   <- as written in AG59  (pattern 6 of 10 in this row)  fmt 0%
        values: AG=0.4758640881
    AH  =118214+127095   <- as written in AH59  (pattern 7 of 10 in this row)  fmt #,##0
        values: AH=245309
    AN  =AL59+AM59   <- as written in AN59  (pattern 8 of 10 in this row)  fmt #,##0
        values: AN=448307
    AP:AQ  =AN59/AI59   <- as written in AP59  (pattern 9 of 10 in this row)  fmt 0%
        values: AP=0.8244347386, AQ=1.340433945
    AR  =(AO59+AN59)/(AI59+AJ59)   <- as written in AR59  (pattern 10 of 10 in this row)  fmt 0%
        values: AR=0.8742945714
    T:U,AK  EMPTY (no value, no formula)
[60] C="Sindh" | D="South"
    S,AA:AE,AI:AJ,AL:AM,AO  entered values: S=80982, AA=144611, AB=367273, AC=85505, AD=191096, AE=470, AI=575416, AJ=51143, AL=164719, AM=402639, AO=61731  fmt #,##0
    V  =12025+11560   <- as written in V60  (pattern 1 of 10 in this row)  fmt #,##0
        values: V=23585
    W  =342+248   <- as written in W60  (pattern 2 of 10 in this row)  fmt #,##0
        values: W=590
    X  =395+686   <- as written in X60  (pattern 3 of 10 in this row)  fmt #,##0
        values: X=1081
    Y,AF  =sum(V60:X60)   <- as written in Y60  (pattern 4 of 10 in this row)  fmt #,##0
        values: Y=25256, AF=277071
    Z  =Y60/S60   <- as written in Z60  (pattern 5 of 10 in this row)  fmt 0%
        values: Z=0.311871774
    AG  =AF60/AB60   <- as written in AG60  (pattern 6 of 10 in this row)  fmt 0%
        values: AG=0.7544006774
    AH  =110765+95053   <- as written in AH60  (pattern 7 of 10 in this row)  fmt #,##0
        values: AH=205818
    AN  =AL60+AM60   <- as written in AN60  (pattern 8 of 10 in this row)  fmt #,##0
        values: AN=567358
    AP:AQ  =AN60/AI60   <- as written in AP60  (pattern 9 of 10 in this row)  fmt 0%
        values: AP=0.9859962184, AQ=1.207027355
    AR  =(AO60+AN60)/(AI60+AJ60)   <- as written in AR60  (pattern 10 of 10 in this row)  fmt 0%
        values: AR=1.004037928
    T:U,AK  EMPTY (no value, no formula)
[61] C="Sindh" | D="Total"
    S,V:Y,AA:AF,AH:AJ,AL:AO  =sum(S54:S60)   <- as written in S61  (pattern 1 of 5 in this row)  fmt #,##0
        values: S=545995, V=176560, W=10258, X=25187, Y=212005, AA=1307716, AB=3949835, AC=836777, AD=1812048, AE=8566, AF=2657391, AH=1715773, AI=4336730, AJ=408311, AL=1364914, AM=2604980, AN=3969894, AO=566131
    Z  =Y61/S61   <- as written in Z61  (pattern 2 of 5 in this row)  fmt 0%
        values: Z=0.3882911016
    AG  =AF61/AB61   <- as written in AG61  (pattern 3 of 5 in this row)  fmt 0%
        values: AG=0.6727853189
    AP:AQ  =AN61/AI61   <- as written in AP61  (pattern 4 of 5 in this row)  fmt 0%
        values: AP=0.9154118426, AQ=1.386519099
    AR  =AO61/AJ61   <- as written in AR61  (pattern 5 of 5 in this row)  fmt 0%
        values: AR=1.386519099
    T:U,AK  EMPTY (no value, no formula)
[64] F="Program implemented in 2021" | T="Program implemented in 2021" | AB="Round 1 - Sept. 27-Oct. 1, 2021"
    AI  entered values: AI=2022
[65] C="Zone" | D="District" | E="Baseline Prevalence" | AB="Targeted Population" | AD="Treated Population" | AG="STH Programmatic Coverage (%)" | AH="STH Therapeutic Coverage (%)" | AI="Targeted Population" | AL="Treated Population" | AO="STH Programmatic Coverage (%)" | AP="STH Therapeutic Coverage (%)"
[66] E="STH" | AB="# of enrolled SAC targeted" | AC="# of total SAC (per census)" | AD="# of enrolled SAC treated" | AE="# of OOSC treated" | AF="Total # of SAC (enrolled + OOSC) treated" | AI="# of enrolled SAC targeted" | AK="# of total SAC (per census)" | AL="# of enrolled SAC treated" | AM="# of OOSC treated" | AN="Total # of SAC (enrolled + OOSC) treated"
[67] C="Punjab" | D="Attock"
    E  entered values: E=0.062  fmt 0.0%
    AB:AE,AI,AK:AN  entered values: AB=363110, AC=447077, AD=231632, AE=2523, AI=326053, AK=456376, AL=289967, AM=11732, AN=301699  fmt #,##0
    AF  =AD67+AE67   <- as written in AF67  (pattern 1 of 4 in this row)  fmt #,##0
        values: AF=234155
    AG  =AF67/AB67   <- as written in AG67  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.6448596844
    AH,AP  =AF67/AC67   <- as written in AH67  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.5237464687, AP=0.6610755167
    AO  =AN67/AI67   <- as written in AO67  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.9253066219
    F:AA,AJ  EMPTY (no value, no formula)
[68] C="Punjab" | D="Chakwal"
    AB:AE,AI,AK:AN  entered values: AB=344576, AC=336086, AD=239874, AE=2746, AI=250258, AK=341833, AL=214116, AM=7187, AN=221303  fmt #,##0
    AF  =AD68+AE68   <- as written in AF68  (pattern 1 of 4 in this row)  fmt #,##0
        values: AF=242620
    AG  =AF68/AB68   <- as written in AG68  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.7041117199
    AH,AP  =AF68/AC68   <- as written in AH68  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.7218985617, AP=0.6474009238
    AO  =AN68/AI68   <- as written in AO68  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.884299403
    AJ  EMPTY (no value, no formula)
[69] C="Punjab" | D="Gujrat"
    AB:AE,AI,AK:AN  entered values: AB=512529, AC=678576, AD=448124, AE=4589, AI=542212, AK=689230, AL=484569, AM=14735, AN=499304  fmt #,##0
    AF  =AD69+AE69   <- as written in AF69  (pattern 1 of 4 in this row)  fmt #,##0
        values: AF=452713
    AG  =AF69/AB69   <- as written in AG69  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.8832924576
    AH,AP  =AF69/AC69   <- as written in AH69  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.6671515055, AP=0.7244374157
    AO  =AN69/AI69   <- as written in AO69  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.9208649016
    AJ  EMPTY (no value, no formula)
[70] C="Punjab" | D="Jhelum"
    AB:AE,AI,AK:AN  entered values: AB=266729, AC=280049, AD=222862, AE=2539, AI=250374, AK=283998, AL=235358, AM=4392, AN=239750  fmt #,##0
    AF  =AD70+AE70   <- as written in AF70  (pattern 1 of 4 in this row)  fmt #,##0
        values: AF=225401
    AG  =AF70/AB70   <- as written in AG70  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.8450562181
    AH,AP  =AF70/AC70   <- as written in AH70  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.8048627205, AP=0.8441960859
    AO  =AN70/AI70   <- as written in AO70  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.9575674791
    AJ  EMPTY (no value, no formula)
[71] C="Punjab" | D="Rawalpindi"
    AB:AE,AI,AK:AN  entered values: AB=529855, AC=1276415, AD=445532, AE=7285, AI=613717, AK=1301305, AL=498527, AM=83736, AN=582263  fmt #,##0
    AF  =AD71+AE71   <- as written in AF71  (pattern 1 of 4 in this row)  fmt #,##0
        values: AF=452817
    AG  =AF71/AB71   <- as written in AG71  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.8546055053
    AH,AP  =AF71/AC71   <- as written in AH71  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.3547568777, AP=0.447445449
    AO  =AN71/AI71   <- as written in AO71  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.9487483645
    AJ  EMPTY (no value, no formula)
[72] C="Punjab" | D="Total"
    AB:AF,AI,AK:AN  =sum(AB67:AB71)   <- as written in AB72  (pattern 1 of 4 in this row)  fmt #,##0
        values: AB=2016799, AC=3018203, AD=1588024, AE=19682, AF=1607706, AI=1982614, AK=3072742, AL=1722537, AM=121782, AN=1844319
    AG  =AF72/AB72   <- as written in AG72  (pattern 2 of 4 in this row)  fmt 0%
        values: AG=0.7971572774
    AH,AP  =AF72/AC72   <- as written in AH72  (pattern 3 of 4 in this row)  fmt 0%
        values: AH=0.5326699364, AP=0.600219283
    AO  =AN72/AI72   <- as written in AO72  (pattern 4 of 4 in this row)  fmt 0%
        values: AO=0.9302461296
    AJ  EMPTY (no value, no formula)
[75] F="Program implemented in 2022" | T="Program implemented in 2022" | AB="Program implemented in 2022" | AI="Round 1 (May 16-21st, 2022)"
[76] C="Zone" | D="District" | E="Baseline Prevalence" | AI="Targeted population" | AL="Treated poulation" | AP="STH Therapeutic coverage" | AQ="STH Programmatic Coverage (%)"
[77] E="STH" | AI="# of secured SAC (program target)" | AK="# of total SAC (per census)" | AL="# of children treated in schools" | AM="# of children treated in communities" | AN="# of children treated in health facilities" | AO="Total children dewormed"
[78] C="Balochistan" | D="Lasbela"
    AI,AK:AO  entered values: AI=193096, AK=185040, AL=29292, AM=62611, AN=1777, AO=93680  fmt #,##0
    AP:AQ  entered values: AP=50.61157453, AQ=48.51472843  fmt 0.0
    AJ  EMPTY (no value, no formula)
[79] C="Balochistan" | D="Total"
    AI,AK:AQ  =AI78   <- as written in AI79  fmt #,##0
        values: AI=193096, AK=185040, AL=29292, AM=62611, AN=1777, AO=93680, AP=50.61157453, AQ=48.51472843
    AJ  EMPTY (no value, no formula)
[81] F="Program implemented in 2021" | T="Program implemented in 2022" | AB="Program implemented in 2022" | AI="Round 1 (May 30th - June 2nd, 2022)"
[82] C="Province" | D="District" | E="Baseline Prevalence" | AI="Targeted population" | AL="Treated poulation" | AO="STH Therapeutic coverage" | AP="STH Programmatic Coverage (%)"
[83] E="STH" | AI="# of secured SAC (program target)" | AK="# of total SAC (per census)" | AL="Total enrolled SAC dewormed" | AM="Total OOSC dewormed" | AN="Total SAC dewormed"
[84] C="AJK" | D="Mirpur"
    AI,AK:AM  entered values: AI=111450, AK=111601, AL=58208, AM=2310  fmt #,##0
    AN  =AL84+AM84   <- as written in AN84  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=60518
    AO  =AN84/AK84*100   <- as written in AO84  (pattern 2 of 3 in this row)  fmt 0.0
        values: AO=54.22711266
    AP  =AN84/AI84*100   <- as written in AP84  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=54.30058322
    AJ  EMPTY (no value, no formula)
[85] C="AJK" | D="Bhimber"
    AI,AK:AM  entered values: AI=102249, AK=111111, AL=63474, AM=4976  fmt #,##0
    AN  =AL85+AM85   <- as written in AN85  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=68450
    AO  =AN85/AK85*100   <- as written in AO85  (pattern 2 of 3 in this row)  fmt 0.0
        values: AO=61.60506161
    AP  =AN85/AI85*100   <- as written in AP85  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=66.94441999
    AJ  EMPTY (no value, no formula)
[86] C="AJK" | D="Sudhnoti"
    AI,AK:AM  entered values: AI=68962, AK=82472, AL=38545, AM=4551  fmt #,##0
    AN  =AL86+AM86   <- as written in AN86  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=43096
    AO  =AN86/AK86*100   <- as written in AO86  (pattern 2 of 3 in this row)  fmt 0.0
        values: AO=52.25531089
    AP  =AN86/AI86*100   <- as written in AP86  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=62.49238711
    AJ  EMPTY (no value, no formula)
[87] C="AJK" | D="Kotli"
    AI,AK:AM  entered values: AI=191297, AK=216516, AL=119796, AM=11977  fmt #,##0
    AN  =AL87+AM87   <- as written in AN87  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=131773
    AO  =AN87/AK87*100   <- as written in AO87  (pattern 2 of 3 in this row)  fmt 0.0
        values: AO=60.86062924
    AP  =AN87/AI87*100   <- as written in AP87  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=68.88398668
    AJ  EMPTY (no value, no formula)
[88] C="AJK" | D="Total"
    AI,AK:AN  =sum(AI84:AI87)   <- as written in AI88  (pattern 1 of 3 in this row)  fmt #,##0
        values: AI=473958, AK=521700, AL=280023, AM=23814, AN=303837
    AO  =AN88/AK88*100   <- as written in AO88  (pattern 2 of 3 in this row)  fmt 0.0
        values: AO=58.23979298
    AP  =AN88/AI88*100   <- as written in AP88  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=64.10631322
    AJ  EMPTY (no value, no formula)
[91] F="Program implemented in 2021" | T="Program implemented in 2022" | AB="Program implemented in 2022" | AI="Round 1 (Jue 7-9th, 2022)"
[92] C="Zone" | D="District" | E="Baseline Prevalence" | AI="Targeted population" | AL="Treated poulation" | AO="STH Therapeutic coverage" | AP="STH Programmatic Coverage (%)"
[93] E="STH" | AI="# of secured SAC (program target)" | AK="# of total SAC (per census)" | AL="Total enrolled SAC dewormed" | AM="Total OOSC dewormed" | AN="Total SAC dewormed"
[94] C="GB" | D="Gilgit"
    AI,AK:AM  entered values: AI=76130, AK=86958, AL=25825, AM=1536  fmt #,##0
    AN  =AL94+AM94   <- as written in AN94  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=27361
    AO  =AN94/AK94*100   <- as written in AO94  (pattern 2 of 3 in this row)  fmt 0.000
        values: AO=31.4646151
    AP  =AN94/AI94*100   <- as written in AP94  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=35.93983975
    AJ  EMPTY (no value, no formula)
[95] C="GB" | D="Nagar"
    AI,AL:AM  entered values: AI=12348, AL=6777, AM=178  fmt #,##0
    AK  entered values: AK=21661
    AN  =AL95+AM95   <- as written in AN95  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=6955
    AO  =AN95/AK95*100   <- as written in AO95  (pattern 2 of 3 in this row)  fmt 0.000
        values: AO=32.10839758
    AP  =AN95/AI95*100   <- as written in AP95  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=56.32491092
    AJ  EMPTY (no value, no formula)
[96] C="GB" | D="Hunza"
    AI,AL:AM  entered values: AI=11988, AL=5562, AM=40  fmt #,##0
    AK  entered values: AK=11222
    AN  =AL96+AM96   <- as written in AN96  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=5602
    AO  =AN96/AK96*100   <- as written in AO96  (pattern 2 of 3 in this row)  fmt 0.000
        values: AO=49.91980039
    AP  =AN96/AI96*100   <- as written in AP96  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=46.7300634
    AJ  EMPTY (no value, no formula)
[97] C="GB" | D="Ghizer"
    AI,AK:AM  entered values: AI=36544, AK=48432, AL=26457, AM=2218  fmt #,##0
    AN  =AL97+AM97   <- as written in AN97  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=28675
    AO  =AN97/AK97*100   <- as written in AO97  (pattern 2 of 3 in this row)  fmt 0.000
        values: AO=59.20672283
    AP  =AN97/AI97*100   <- as written in AP97  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=78.46705342
    AJ  EMPTY (no value, no formula)
[98] C="GB" | D="Diamer"
    AI,AK:AM  entered values: AI=48159, AK=98246, AL=34681, AM=14407  fmt #,##0
    AN  =AL98+AM98   <- as written in AN98  (pattern 1 of 3 in this row)  fmt #,##0
        values: AN=49088
    AO  =AN98/AK98*100   <- as written in AO98  (pattern 2 of 3 in this row)  fmt 0.000
        values: AO=49.96437514
    AP  =AN98/AI98*100   <- as written in AP98  (pattern 3 of 3 in this row)  fmt 0.0
        values: AP=101.9290268
    AJ  EMPTY (no value, no formula)
[99] C="GB" | D="Total"
    AI,AK:AM  =sum(AI94:AI98)   <- as written in AI99  (pattern 1 of 4 in this row)  fmt #,##0
        values: AI=185169, AK=266519, AL=99302, AM=18379
    AN  =AL99+AM99   <- as written in AN99  (pattern 2 of 4 in this row)  fmt #,##0
        values: AN=117681
    AO  =AN99/AK99*100   <- as written in AO99  (pattern 3 of 4 in this row)  fmt 0.000
        values: AO=44.15482573
    AP  =AN99/AI99*100   <- as written in AP99  (pattern 4 of 4 in this row)  fmt 0.0
        values: AP=63.55329456
    AJ  EMPTY (no value, no formula)
```
