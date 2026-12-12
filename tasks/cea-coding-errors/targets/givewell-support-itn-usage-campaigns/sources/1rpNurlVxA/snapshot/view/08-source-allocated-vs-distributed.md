# Source Allocated vs Distributed

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Net use results, by PDM"
[4] C="Not weighted" | J="Weighted to reflect PDM sample" | Q="Weighted to distribution area"
[5] C="Simple aggregation, as reported in the DES" | J="As requested, results for each village are weighted by a factor of (HHs in village)/(total HHs in villages surveyed). Results for larger villages count more." | Q="Results weighted to account for any differences between the composition of villages in the PDM sample and villages in the distribution area. See Explanation tab."
[7] B="REGISTERED (as the denominator)"
[9] B="PDM" | C="% Hung" | E="% Present Not Hung" | F="% Missing" | G="% Worn Out" | H="% Allocated but not accounted for" | J="% Hung" | K="vs Not weighted" | L="% Present Not Hung" | M="% Missing" | N="% Worn Out" | O="% Allocated but not accounted for" | Q="% Hung" | R="vs Not weighted" | S="% Present Not Hung" | T="% Missing" | U="% Worn Out" | V="% Allocated but not accounted for"
[10] B="Uganda 6m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7872565586, E=0.135934593, F=0.02328161538, G=0.01090685647, H=0.04262037653, J=0.8136646176, L=0.1438121304, M=0.02518653559, N=0.01499456248, O=0.002342153895, Q=0.8278849165, S=0.1476654199, T=0.02520414735, U=0.01717601847, V=-0.0179305023  fmt 0%
    K  =J10-C10   <- as written in K10  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.02640805897
    R  =Q10-C10   <- as written in R10  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.04062835791
    D,I,P  EMPTY (no value, no formula)
[11] B="Uganda 12m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7771556742, E=0.1198943812, F=0.04412708327, G=0.02868175236, H=0.030141109, J=0.8152775979, L=0.1206580799, M=0.04814473311, N=0.03069956787, O=-0.01477997878, Q=0.8039332439, S=0.12095814, T=0.04575346476, U=0.02945171945, V=-9.656810046e-05  fmt 0%
    K  =J11-C11   <- as written in K11  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03812192368
    R  =Q11-C11   <- as written in R11  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02677756971
    D,I,P  EMPTY (no value, no formula)
[12] B="Uganda 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7664759626, E=0.1310165845, F=0.03187619994, G=0.01506015379, H=0.05557109917, J=0.7881888776, L=0.1281485073, M=0.03282754843, N=0.01799918001, O=0.03283588661, Q=0.7852362763, S=0.1304012058, T=0.03295028637, U=0.01661837893, V=0.03479385261  fmt 0%
    K  =J12-C12   <- as written in K12  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.021712915
    R  =Q12-C12   <- as written in R12  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.01876031371
    D,I,P  EMPTY (no value, no formula)
[13] B="Uganda 18m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7518291466, E=0.1037659155, F=0.04593045627, G=0.05167899599, H=0.04679548565, J=0.7829554124, L=0.1009626009, M=0.04726250179, N=0.05646116126, O=0.0123583236, Q=0.7757247781, S=0.1020408086, T=0.04668567924, U=0.05436654274, V=0.02118219134  fmt 0%
    K  =J13-C13   <- as written in K13  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03112626584
    R  =Q13-C13   <- as written in R13  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02389563154
    D,I,P  EMPTY (no value, no formula)
[14] B="Uganda 24m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7010463546, E=0.07636650993, F=0.05645943204, G=0.1231133952, H=0.04301430821, J=0.7410348288, L=0.07595410073, M=0.05750153912, N=0.1270012324, O=-0.001491701096, Q=0.7311500513, S=0.0765728767, T=0.05671291103, U=0.1256702618, V=0.009893899101  fmt 0%
    K  =J14-C14   <- as written in K14  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03998847427
    R  =Q14-C14   <- as written in R14  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.03010369676
    D,I,P  EMPTY (no value, no formula)
[15] B="Uganda 30m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.6710656244, E=0.05345790442, F=0.05192883728, G=0.1806677037, H=0.04287993025, J=0.7013304376, L=0.05203227031, M=0.05228089012, N=0.1924362512, O=0.001920150755, Q=0.6941283503, S=0.05282021897, T=0.05228086765, U=0.1877538753, V=0.01301668786  fmt 0%
    K  =J15-C15   <- as written in K15  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03026481324
    R  =Q15-C15   <- as written in R15  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02306272587
    D,I,P  EMPTY (no value, no formula)
[16] B="Togo 18m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7989484096, E=0.03982508199, F=0.02053724816, G=0.08168046228, H=0.05900879796, J=0.8087311033, L=0.0493736947, M=0.020715129, N=0.1070560242, O=0.01412404879, Q=0.8137670195, S=0.04832596201, T=0.02145362028, U=0.1003596807, V=0.01609371749  fmt 0%
    K  =J16-C16   <- as written in K16  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.00978269372
    R  =Q16-C16   <- as written in R16  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.01481860993
    D,I,P  EMPTY (no value, no formula)
[17] B="Togo 24m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.8099253192, E=0.01508070344, F=0.01211756203, G=0.1081185257, H=0.05475788967, J=0.8632525513, L=0.01743434008, M=0.01285398249, N=0.1084621574, O=-0.002003031235, Q=0.8599845497, S=0.01759116686, T=0.01336002734, U=0.1078905319, V=0.001173724271  fmt 0%
    K  =J17-C17   <- as written in K17  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.05332723205
    R  =Q17-C17   <- as written in R17  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.05005923046
    D,I,P  EMPTY (no value, no formula)
[18] B="Malawi 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.614772997, E=0.1942155766, F=0.0588953311, G=0.02239514461, H=0.1097209507, J=0.6275308808, L=0.190915111, M=0.05654007373, N=0.0241681165, O=0.100845818, Q=0.6219066291, S=0.193685809, T=0.05776442719, U=0.02342607218, V=0.1032170626  fmt 0%
    K  =J18-C18   <- as written in K18  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.01275788385
    R  =Q18-C18   <- as written in R18  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.007133632118
    D,I,P  EMPTY (no value, no formula)
[19] B="Guinea 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7463989343, E=0.1113069301, F=0.03970192334, G=0.01769309761, H=0.08489911465, J=0.7580995906, L=0.1203982052, M=0.04535220309, N=0.01967410649, O=0.05647589459, Q=0.7674051895, S=0.119800936, T=0.04435708069, U=0.01971885227, V=0.0487179416  fmt 0%
    K  =J19-C19   <- as written in K19  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.01170065636
    R  =Q19-C19   <- as written in R19  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02100625524
    D,I,P  EMPTY (no value, no formula)
[21] B="DISTRIBUTED (as the denominator)"
[23] B="PDM" | C="% Hung" | E="% Present Not Hung" | F="% Missing" | G="% Worn Out" | H="% Distributed but not accounted for" | J="% Hung" | K="vs Not weighted" | L="% Present Not Hung" | M="% Missing" | N="% Worn Out" | O="% Distributed but not accounted for" | Q="% Hung" | R="vs Not weighted" | S="% Present Not Hung" | T="% Missing" | U="% Worn Out" | V="% Distributed but not accounted for"
[24] B="Uganda 6m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.793295609, E=0.1369773482, F=0.0234602088, G=0.01099052304, H=0.03527631104, J=0.8384096545, L=0.1500272354, M=0.0257200359, N=0.01532778524, O=-0.02948471102, Q=0.8532484925, S=0.1538261934, T=0.02567079233, U=0.01765133547, V=-0.05039681372  fmt 0%
    K  =J24-C24   <- as written in K24  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.04511404551
    R  =Q24-C24   <- as written in R24  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.05995288357
    D,I,P  EMPTY (no value, no formula)
[25] B="Uganda 12m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7820405131, E=0.1206479815, F=0.04440444559, G=0.02886203251, H=0.02404502728, J=0.8228859692, L=0.1217771419, M=0.04870547302, N=0.03089974721, O=-0.02426833135, Q=0.8108620628, S=0.1218681274, T=0.04622087478, U=0.02963554382, V=-0.008586608766  fmt 0%
    K  =J25-C25   <- as written in K25  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.04084545611
    R  =Q25-C25   <- as written in R25  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02882154968
    D,I,P  EMPTY (no value, no formula)
[26] B="Uganda 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7743501272, E=0.1323625447, F=0.03220367067, G=0.01521486983, H=0.04586878759, J=0.7963302461, L=0.1294800559, M=0.03304835725, N=0.01811923563, O=0.02302210512, Q=0.793308323, S=0.1318233132, T=0.03321619034, U=0.01675817452, V=0.02489399886  fmt 0%
    K  =J26-C26   <- as written in K26  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.02198011893
    R  =Q26-C26   <- as written in R26  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.01895819584
    D,I,P  EMPTY (no value, no formula)
[27] B="Uganda 18m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7566339989, E=0.1044290714, F=0.04622399245, G=0.05200927042, H=0.04070366682, J=0.7934839491, L=0.1020962438, M=0.04785402017, N=0.05756959, O=-0.001003803093, Q=0.7858666585, S=0.103154233, T=0.0471870756, U=0.05541047492, V=0.00838155804  fmt 0%
    K  =J27-C27   <- as written in K27  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03684995016
    R  =Q27-C27   <- as written in R27  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02923265956
    D,I,P  EMPTY (no value, no formula)
[28] B="Uganda 24m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.7053115309, E=0.07683112489, F=0.05680293206, G=0.1238624189, H=0.03719199323, J=0.7517712615, L=0.07693488244, M=0.05792995931, N=0.1286425355, O=-0.01527863872, Q=0.7394711808, S=0.07740073181, T=0.05713246468, U=0.12684145, V=-0.0008458272733  fmt 0%
    K  =J28-C28   <- as written in K28  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.04645973064
    R  =Q28-C28   <- as written in R28  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.03415964993
    D,I,P  EMPTY (no value, no formula)
[29] B="Uganda 30m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.6747916992, E=0.05375472807, F=0.05221717083, G=0.1816708565, H=0.03756554543, J=0.7061661473, L=0.0523889826, M=0.05258163659, N=0.1935286797, O=-0.004665446182, Q=0.6988027003, S=0.05320405457, T=0.05262292589, U=0.1889267482, V=0.006443571049  fmt 0%
    K  =J29-C29   <- as written in K29  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03137444808
    R  =Q29-C29   <- as written in R29  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.02401100113
    D,I,P  EMPTY (no value, no formula)
[30] B="Togo 18m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.8288954901, E=0.04131785039, F=0.02130704834, G=0.084742101, H=0.02373751013, J=0.8631891183, L=0.05213769811, M=0.02158479678, N=0.1183817823, O=-0.05529339549, Q=0.8657640988, S=0.050934391, T=0.02233301474, U=0.1104350371, V=-0.04946654163  fmt 0%
    K  =J30-C30   <- as written in K30  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.03429362812
    R  =Q30-C30   <- as written in R30  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.03686860864
    D,I,P  EMPTY (no value, no formula)
[31] B="Togo 24m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.8541777812, E=0.01590325941, F=0.01277849757, G=0.1140157, H=0.003124761832, J=0.9676977846, L=0.01904471865, M=0.01423530186, N=0.118221012, O=-0.1191988171, Q=0.9545235481, S=0.01907080947, T=0.01453409797, U=0.1165769487, V=-0.1047054042  fmt 0%
    K  =J31-C31   <- as written in K31  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.1135200034
    R  =Q31-C31   <- as written in R31  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.1003457669
    D,I,P  EMPTY (no value, no formula)
[32] B="Malawi 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.6907733049, E=0.2182171503, F=0.06618529597, G=0.02512907466, H=-0.000304825773, J=0.6871408581, L=0.201557742, M=0.06176307902, N=0.02539084293, O=0.02414747797, Q=0.6779722025, S=0.2040759284, T=0.06295269537, U=0.02467752136, V=0.03032165238  fmt 0%
    K  =J32-C32   <- as written in K32  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=-0.003632446759
    R  =Q32-C32   <- as written in R32  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=-0.0128011024
    D,I,P  EMPTY (no value, no formula)
[33] B="Guinea 9m"
    C,E:H,J,L:O,Q,S:V  entered values: C=0.837112541, E=0.124435439, F=0.04451525088, G=0.01986017447, H=-0.02592340531, J=0.9203669588, L=0.1466089176, M=0.05740375334, N=0.02415553618, O=-0.1485351659, Q=0.9164390964, S=0.1441452568, T=0.05535308011, U=0.02388433419, V=-0.1398217674  fmt 0%
    K  =J33-C33   <- as written in K33  (pattern 1 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: K=0.08325441779
    R  =Q33-C33   <- as written in R33  (pattern 2 of 2 in this row)  fmt [Blue]\+#,##0%;[Red]\-#,##0%
        values: R=0.07932655536
    D,I,P  EMPTY (no value, no formula)
[35] B="Explanation"
[37] B="1. Add relevant information from registration to PDM survey records, using Household IDs"
[39] C="This is done where the household ID is known, and found within the same village."
[40] C="If the number of nets allocated during registration is not known, that household is excluded from the analysis."
[41] C="Overall, < 1% of PDM records are excluded."
[43] B="2. Calculate net use percentages, as normal"
[45] C="This is done by simple aggregation, e.g. total number of nets hung/ total number of nets allocated"
[47] B="3. Calculate net use percentages, weighted to reflect PDM sample (as requested)"
[49] C="Net use percentages are calculated for each village, e.g. nets hung/ nets allocated"
[50] C="The weighting for each village is determined as: Total HHs in village/ Total HHs in villages surveyed for the PDM"
[51] C="The overall result is calculated as the sum of (weighting * village net use result) for all villages"
[53] B="4. Calculate net use percentages, weighted to reflect distribution area"
[55] C="All villages in the distribution area are split into four groups."
[56] C="Each group has ~25% of the total households in the distribution area"
[57] C="The first group has the smallest n villages, such that the total number of households = total households/ 4"
[58] C="The second group has the next smallest n villages, such that the total number of households = total households/4, etc"
[60] C="Net use percentages are calculated for each village, e.g. nets hung/ nets allocated"
[61] C="The weighting for each village is determined as: Total HHs in village/ Total HHs in villages in the group surveyed for the PDM"
[62] C="A group result is calculated for each group as the sum of (weighting * village net use result) for all villages in that group"
[64] C="A weighting for each group is determined as: Total HHs in villages in group/ Total HHs in distribution area (i.e., ~25%)"
[65] C="The overall result is calculatedas the sume of (weighting * group net use result) for the four groups"
```
