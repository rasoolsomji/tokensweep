# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Malaria Consortium" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="All locations" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT (Abuja)" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba" | AL="Source" | AM="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F147   <- as written in F4
        values: F=xcash, H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | F="$" | G="input" | I:R="-" | AD:AJ="-" | AL="Costs quoted by Malaria Consortium" | AM="See "Cost per child calculations" tab"
    H  entered values: H=1000000  fmt "$"#,##0
    S  ='Cost per child calculations'!D3   <- as written in S8  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: S=598747.8
    T  ='Cost per child calculations'!D6   <- as written in T8  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: T=578481.9
    U  ='Cost per child calculations'!D8   <- as written in U8  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: U=933786.3
    V  ='Cost per child calculations'!D5   <- as written in V8  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: V=393507.6
    W  ='Cost per child calculations'!D9   <- as written in W8  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: W=426201.9
    X  ='Cost per child calculations'!D7+409540   <- as written in X8  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: X=829831
    Y  ='Cost per child calculations'!D10   <- as written in Y8  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: Y=277868.4
    Z  ='Cost per child calculations'!D13   <- as written in Z8  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: Z=286253.4
    AA  ='Cost per child calculations'!D11   <- as written in AA8  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: AA=337815.3
    AB  ='Cost per child calculations'!D12   <- as written in AB8  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: AB=88219.5
    AC  ='Cost per child calculations'!D4   <- as written in AC8  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: AC=391502.4
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:Q,AD:AJ  entered values: I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7  fmt 0%
    R  ='Cost per child calculations'!$B$52   <- as written in R11  (pattern 1 of 2 in this row)  fmt 0%
        values: R=
    S:AC  ='Cost per child calculations'!$B$45   <- as written in S11  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:Q,AD:AJ  entered values: I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0  fmt 0%
    R  ='Cost per child calculations'!$B$53   <- as written in R12  (pattern 1 of 2 in this row)  fmt 0%
        values: R=
    S:AC  ='Cost per child calculations'!$B$46   <- as written in S12  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[13] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:AJ  entered values: I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[14] E="Percentage of total costs covered by domestic governments (financial contributions)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:AJ  entered values: I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:Q,AD:AJ  entered values: I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3  fmt 0%
    R  ='Cost per child calculations'!$B$54   <- as written in R15  (pattern 1 of 2 in this row)
        values: R=
    S:AC  ='Cost per child calculations'!$B$47   <- as written in S15  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1
[17] C="Cost per child covered"
[18] E="Cost per vitamin A supplement delivered" | F="$" | G="input" | H="-" | AL="GW analysis" | AM="See "Cost per child calculations" tab"
    I:Q,AD:AF,AI:AJ  entered values: I=1.05602, J=1.13658, K=1.01732, L=1.01732, M=1.39344, N=1.01732, O=1.01732, P=0.80168, Q=0.85963, AD=1.01732, AE=1.01732, AF=1.01732, AI=1.0895, AJ=1.01732  fmt "$"#,##0.00
    R  ='Cost per child calculations'!$B$36   <- as written in R18  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: R=0.4477277815
    S:AC  ='Cost per child calculations'!$B$38   <- as written in S18  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: S=0.4974753128, T=0.4974753128, U=0.4974753128, V=0.4974753128, W=0.4974753128, X=0.4974753128, Y=0.4974753128, Z=0.4974753128, AA=0.4974753128, AB=0.4974753128, AC=0.4974753128
    AG  =AJ18*1.5   <- as written in AG18  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: AG=1.52598
    AH  =AJ18*1.5   <- as written in AH18  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: AH=1.52598
[19] E="Supplementation rounds delivered per year" [note] | F="#" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=1
[21] A="Counterfactual mortality"
[23] C="Malaria mortalities among the SMC-eligible population"
[24] E="Malaria mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    R:AC  =FILTER('GBD estimates'!$BS$4:$BS$151,'GBD estimates'!$BN$4:$BN$151=R$3,'GBD estimates'!$BM$4:$BM$151="Under 5")   <- Google-only formula recovered from the export wrapper, as in R24; the stored result is all the export keeps  fmt #,##0
        values: R=1707.805365, S=3593.574945, T=5051.798193, U=7803.79544, V=3140.509316, W=2451.814706, X=5603.354499, Y=1882.032542, Z=3181.704964, AA=800.9679515, AB=1857.078678, AC=4918.708785
[25] E="Early neonatal malaria mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    R:AC  entered values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt #,##0
[26] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    R:AC  =FILTER('GBD estimates'!$BS$4:$BS$151,'GBD estimates'!$BN$4:$BN$151=R$3,'GBD estimates'!$BM$4:$BM$151="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R26; the stored result is all the export keeps  fmt #,##0
        values: R=67.45050889, S=77.56124047, T=184.6760881, U=193.6851291, V=84.23526307, W=46.11093473, X=186.3948495, Y=112.9551112, Z=160.3877065, AA=49.43917069, AB=155.6540484, AC=107.7832724
[27] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    R:AC  =FILTER('GBD estimates'!$BS$4:$BS$151,'GBD estimates'!$BN$4:$BN$151=R$3,'GBD estimates'!$BM$4:$BM$151="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R27; the stored result is all the export keeps  fmt #,##0
        values: R=362.4923754, S=514.1128436, T=1090.761934, U=1132.710224, V=501.3440327, W=293.5229117, X=1104.588626, Y=590.6183608, Z=921.5288306, AA=249.8757855, AB=658.0187831, AC=726.8852489
[28] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input" | AL="GBD 2019"
    H  entered values: H=11  fmt 0
[29] E="Number of post-neonatal months of life in which children are under 6 months old" | F="#" | G="input" | AL="GBD 2019"
    H  entered values: H=5  fmt 0
[31] C="Malaria mortality rate among the SMC-eligible population"
[32] E="Annual malaria mortality rate among people under age 5" | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    R:AC  =FILTER('GBD estimates'!$BF$4:$BF$40,'GBD estimates'!$BA$4:$BA$40=R$3)   <- Google-only formula recovered from the export wrapper, as in R32; the stored result is all the export keeps  fmt #,##0
        values: R=178.1742523, S=255.6551987, T=328.4848914, U=227.9717319, V=331.5302296, W=225.7980144, X=270.0680567, Y=288.3183134, Z=210.2157784, AA=240.036585, AB=261.8332491, AC=361.0521294
[33] E="Total number of months of life in which children are under 5 years old" | F="#" | G="input" | AL="GBD 2019"
    H  entered values: H=59  fmt 0
[34] E="Number of months of life in which children are under 6 months old" | F="#" | G="input" | AL="GBD 2019"
    H  entered values: H=5  fmt 0
[35] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019" [note] | F="%" | G="input" | H="-" | AL="GW's SMC CEA" | AM="GW's cost-effectiveness analysis of SMC"
    R  =importrange("https://docs.google.com/spreadsheets/d/1fUZFe-pDvRqXdZVnyvCUdKYs7BgX9S7a5qBEVwwqrzQ/edit#gid=0","Inputs!Q33")   <- Google-only formula recovered from the export wrapper, as in R35; the stored result is all the export keeps  fmt 0%
        values: R=-0.05
    S:AC  entered values: S=-0.05, T=0, U=0, V=-0.05, W=0, X=0, Y=-0.3512063, Z=-0.05, AA=-0.05, AB=0, AC=-0.05  fmt 0%
[37] C="Mortalities per year among people under five"
[38] E="Total mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=98779.14033, J=64035.00739, K=64816.60409, L=168468.4512, M=45406.17471, N=53344.7099, O=48156.10418, P=109642.6225, Q=120216.7235, AG=58764.73414, AH=85575.12265, AI=15010.42875, AJ=91702.41553
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R38; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=16309.24135, S=50343.16943, T=32146.25426, U=117659.4451, V=31281.76706, W=43278.62978, X=45040.57729, Y=9123.288757, Z=19288.09672, AA=3662.544731, AB=6581.703937, AC=53849.62524, AD=4522.234854, AE=6707.239581, AF=34193.94716
[39] E="Total early neonatal mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I39; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=19940.74855, J=17016.72353, K=25085.60233, L=53762.70372, M=11002.66188, N=20427.11313, O=15934.39256, P=31228.72021, Q=22912.70936, AG=20694.58644, AH=19471.00076, AI=5107.64038, AJ=33674.56533
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=5488.482556, S=12038.667, T=9841.647633, U=29275.20818, V=7654.052533, W=9591.616886, X=14136.3269, Y=3539.238243, Z=7512.391839, AA=1489.287, AB=3055.101568, AC=12292.76889, AD=2060.925307, AE=2301.501831, AF=9372.784678
[40] E="Total late neonatal mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I40; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6949.467251, J=4718.894707, K=5328.858472, L=10893.45506, M=3633.856099, N=5221.114399, O=3885.4177, P=6808.063876, Q=7653.323267, AG=3275.622234, AH=5935.057826, AI=819.2103542, AJ=7103.605519
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=1129.730918, S=3514.290869, T=2278.435811, U=8465.862936, V=2157.476934, W=2975.123481, X=3299.395693, Y=686.3639011, Z=1424.805477, AA=256.7525313, AB=468.733994, AC=3782.587311, AD=328.0110029, AE=460.3396178, AF=2484.410708
[41] E="Total post-neonatal mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I41; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=30592.14891, J=19245.01042, K=12225.34139, L=50492.30638, M=11984.04726, N=15329.81801, O=15450.8777, P=28412.93493, Q=30362.1489, AG=17133.41458, AH=27388.4432, AI=3686.52231, AJ=25133.87915
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=4289.541087, S=13484.15271, T=8850.340604, U=32247.01143, V=8318.996559, W=11272.14572, X=12501.05371, Y=2514.043587, Z=5201.646916, AA=901.7446937, AB=1491.65786, AC=14193.58061, AD=1063.922078, AE=1846.545736, AF=9773.849826
[43] C="Estimated mortalities per year among the VAS-eligible population"
[44] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input" | I:AJ="-"
    H  entered values: H=11  fmt #,##0
[45] E="Number of post-neonatal months of life in which children are under 6 months old" | F="#" | G="input" | I:AJ="-"
    H  entered values: H=5  fmt #,##0
[47] C="All-cause mortality rate among the VAS-eligible population"
[48] E="All-cause mortality rate among people under age 5" [note] | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$T$4:$T$1203,'GBD estimates'!$N$4:$N$1203=I$2,'GBD estimates'!$Q$4:$Q$1203="All causes",'GBD estimates'!$P$4:$P$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I48; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2442.031714, J=1522.066664, K=1615.568992, L=1236.060618, M=2118.423217, N=831.4269669, O=1222.490103, P=2697.678735, Q=2477.232682, AG=1141.694553, AH=2567.767314, AI=1346.401636, AJ=1293.450656
    R:AF  =FILTER('GBD estimates'!$AS$4:$AS$1203,'GBD estimates'!$AN$4:$AN$1203=R$3,'GBD estimates'!$AK$4:$AK$1203="All causes",'GBD estimates'!$AM$4:$AM$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R48; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=1701.532823, S=3581.529029, T=2090.257456, U=3437.177164, V=3302.283284, W=3985.71256, X=2170.846264, Y=1397.643861, Z=1274.367772, AA=1097.602879, AB=927.9676449, AC=3952.769459, AD=929.9922997, AE=1560.88469, AF=2711.975471
[49] E="Estimated proportion of people under age 5 who are 6-59-month-olds" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =54/59   <- as written in I49  fmt 0%
        values: I=0.9152542373, J=0.9152542373, K=0.9152542373, L=0.9152542373, M=0.9152542373, N=0.9152542373, O=0.9152542373, P=0.9152542373, Q=0.9152542373, R=0.9152542373, S=0.9152542373, T=0.9152542373, U=0.9152542373, V=0.9152542373, W=0.9152542373, X=0.9152542373, Y=0.9152542373, Z=0.9152542373, AA=0.9152542373, AB=0.9152542373, AC=0.9152542373, AD=0.9152542373, AE=0.9152542373, AF=0.9152542373, AG=0.9152542373, AH=0.9152542373, AI=0.9152542373, AJ=0.9152542373
[51] C="Expected reduction in mortality among VAS-eligible population receiving SMC"
[52] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" [note] | F="%" | G="input" | AL="GW's SMC CEA" | AM="GW's cost-effectiveness analysis of SMC"
    S:AC  entered values: S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.7936949983, AC=0.7936949983  fmt 0%
[53] E="Indirect malaria deaths per direct malaria death" | F="#" | G="input" | S:AC="-" | AL="GW's SMC CEA" | AM="GW's cost-effectiveness analysis of SMC"
    H  entered values: H=0.75  fmt #,##0.00
[54] E="Proportion of annual malaria mortality that occurs during the SMC season" [note] | F="%" | G="input" | AL="GW's SMC CEA" | AM="GW's cost-effectiveness analysis of SMC"
    S:AC  entered values: S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.7, AC=0.7  fmt 0%
[55] E="Adherence adjustment for second and third doses of SMC" | F="%" | G="input" | AL="GW analysis" | AM="GW's analysis of Malaria Consortium's cost per SMC cycle administered"
    S:AC  entered values: S=0.9371016499, T=0.9371016499, U=0.9371016499, V=0.9371016499, W=0.9371016499, X=0.9371016499, Y=0.9371016499, Z=0.9371016499, AA=0.9371016499, AB=0.9371016499, AC=0.9371016499  fmt 0%
[57] C="All-cause mortality rate among the VAS-eligible population in the absence of VAS"
[58] E="Baseline proportion of children receiving VAS in the wider population" | F="#" | G="input" | H="-" | AL="GW analysis" | AM="GW's analysis of VAS coverage in Nigeria"
    R  =MEDIAN(S58:AA58, AC58)   <- as written in R58  (pattern 1 of 2 in this row)  fmt 0%
        values: R=0.39045
    S:AA,AC  entered values: S=0.3911, T=0.3879, U=0.381, V=0.3898, W=0.5365, X=0.3659, Y=0.5148, Z=0.4822, AA=0.5195, AC=0.3482  fmt 0%
    AB  =MEDIAN(S58:AA58, AC58)   <- as written in AB58  (pattern 2 of 2 in this row)  fmt 0%
        values: AB=0.39045
[59] E="Adjustment for differences between the national mortality rate and mortality rates in the subnational areas targeted for VAS" | F="%" | G="input" | H:I="-" | K:AJ="-" | AL="GW analysis" | AM="GW's analysis of subnational mortality rates for VAS"
    J  entered values: J=-0.1408628  fmt 0%
[61] A="External validity"
[63] C="Vitamin A deficiency prevalence in Nigeria according to the latest national survey"
[64] E="Vitamin A deficiency prevalence in Nigeria according to the latest national survey" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Maziya-Dixon et al. 2006"
    R:AF  entered values: R=0.295, S=0.295, T=0.295, U=0.295, V=0.295, W=0.295, X=0.295, Y=0.295, Z=0.295, AA=0.295, AB=0.295, AC=0.295, AD=0.295, AE=0.295, AF=0.295  fmt 0%
[65] E="Year of latest national vitamin A deficiency survey in Nigeria" [note] | F="year" | G="input" | H:Q="-" | R:AF="2001" | AG:AJ="-" | AL="Maziya-Dixon et al. 2006"
[67] C="National data on health proxies for vitamin A deficiency according to DHS surveys" [note]
[68] E="National proportion of people under age 5 who were experiencing stunting in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
    R:AF  entered values: R=0.383, S=0.383, T=0.383, U=0.383, V=0.383, W=0.383, X=0.383, Y=0.383, Z=0.383, AA=0.383, AB=0.383, AC=0.383, AD=0.383, AE=0.383, AF=0.383  fmt 0%
[69] E="National proportion of people age 6-9 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.247, S=0.247, T=0.247, U=0.247, V=0.247, W=0.247, X=0.247, Y=0.247, Z=0.247, AA=0.247, AB=0.247, AC=0.247  fmt 0%
[70] E="National proportion of people age 10-11 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.362, S=0.362, T=0.362, U=0.362, V=0.362, W=0.362, X=0.362, Y=0.362, Z=0.362, AA=0.362, AB=0.362, AC=0.362  fmt 0%
[71] E="National proportion of people age 12-23 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.494, S=0.494, T=0.494, U=0.494, V=0.494, W=0.494, X=0.494, Y=0.494, Z=0.494, AA=0.494, AB=0.494, AC=0.494  fmt 0%
[72] E="National proportion of people age 24-35 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.433, S=0.433, T=0.433, U=0.433, V=0.433, W=0.433, X=0.433, Y=0.433, Z=0.433, AA=0.433, AB=0.433, AC=0.433  fmt 0%
[73] E="National proportion of people age 36-47 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.439, S=0.439, T=0.439, U=0.439, V=0.439, W=0.439, X=0.439, Y=0.439, Z=0.439, AA=0.439, AB=0.439, AC=0.439  fmt 0%
[74] E="National proportion of people age 48-59 months who were experiencing stunting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.413, S=0.413, T=0.413, U=0.413, V=0.413, W=0.413, X=0.413, Y=0.413, Z=0.413, AA=0.413, AB=0.413, AC=0.413  fmt 0%
[75] E="National proportion of people under age 5 who were experiencing wasting in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
    R:AF  entered values: R=0.092, S=0.092, T=0.092, U=0.092, V=0.092, W=0.092, X=0.092, Y=0.092, Z=0.092, AA=0.092, AB=0.092, AC=0.092, AD=0.092, AE=0.092, AF=0.092  fmt 0%
[76] E="National proportion of people age 6-9 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.142, S=0.142, T=0.142, U=0.142, V=0.142, W=0.142, X=0.142, Y=0.142, Z=0.142, AA=0.142, AB=0.142, AC=0.142  fmt 0%
[77] E="National proportion of people age 10-11 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.098, S=0.098, T=0.098, U=0.098, V=0.098, W=0.098, X=0.098, Y=0.098, Z=0.098, AA=0.098, AB=0.098, AC=0.098  fmt 0%
[78] E="National proportion of people age 12-23 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15  fmt 0%
[79] E="National proportion of people age 24-35 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.059, S=0.059, T=0.059, U=0.059, V=0.059, W=0.059, X=0.059, Y=0.059, Z=0.059, AA=0.059, AB=0.059, AC=0.059  fmt 0%
[80] E="National proportion of people age 36-47 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.08, S=0.08, T=0.08, U=0.08, V=0.08, W=0.08, X=0.08, Y=0.08, Z=0.08, AA=0.08, AB=0.08, AC=0.08  fmt 0%
[81] E="National proportion of people age 48-59 months who were experiencing wasting in 2003" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=0.064, S=0.064, T=0.064, U=0.064, V=0.064, W=0.064, X=0.064, Y=0.064, Z=0.064, AA=0.064, AB=0.064, AC=0.064  fmt 0%
[82] E="Number of children 6-9 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=425, S=425, T=425, U=425, V=425, W=425, X=425, Y=425, Z=425, AA=425, AB=425, AC=425
[83] E="Number of children 10-11 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=179, S=179, T=179, U=179, V=179, W=179, X=179, Y=179, Z=179, AA=179, AB=179, AC=179
[84] E="Number of children 12-23 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=889, S=889, T=889, U=889, V=889, W=889, X=889, Y=889, Z=889, AA=889, AB=889, AC=889
[85] E="Number of children 24-35 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=972, S=972, T=972, U=972, V=972, W=972, X=972, Y=972, Z=972, AA=972, AB=972, AC=972
[86] E="Number of children 36-47 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=985, S=985, T=985, U=985, V=985, W=985, X=985, Y=985, Z=985, AA=985, AB=985, AC=985
[87] E="Number of children 48-59 months surveyed in Nigeria DHS 2003" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2003 Final Report"
    R:AC  entered values: R=812, S=812, T=812, U=812, V=812, W=812, X=812, Y=812, Z=812, AA=812, AB=812, AC=812
[88] E="National proportion of people under age 5 who were experiencing stunting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368  fmt 0%
[89] E="National proportion of people age 6-8 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.212, S=0.212, T=0.212, U=0.212, V=0.212, W=0.212, X=0.212, Y=0.212, Z=0.212, AA=0.212, AB=0.212, AC=0.212  fmt 0%
[90] E="National proportion of people age 9-11 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.257, S=0.257, T=0.257, U=0.257, V=0.257, W=0.257, X=0.257, Y=0.257, Z=0.257, AA=0.257, AB=0.257, AC=0.257  fmt 0%
[91] E="National proportion of people age 12-17 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.359, S=0.359, T=0.359, U=0.359, V=0.359, W=0.359, X=0.359, Y=0.359, Z=0.359, AA=0.359, AB=0.359, AC=0.359  fmt 0%
[92] E="National proportion of people age 18-23 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.421, S=0.421, T=0.421, U=0.421, V=0.421, W=0.421, X=0.421, Y=0.421, Z=0.421, AA=0.421, AB=0.421, AC=0.421  fmt 0%
[93] E="National proportion of people age 24-35 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.472, S=0.472, T=0.472, U=0.472, V=0.472, W=0.472, X=0.472, Y=0.472, Z=0.472, AA=0.472, AB=0.472, AC=0.472  fmt 0%
[94] E="National proportion of people age 36-47 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.427, S=0.427, T=0.427, U=0.427, V=0.427, W=0.427, X=0.427, Y=0.427, Z=0.427, AA=0.427, AB=0.427, AC=0.427  fmt 0%
[95] E="National proportion of people age 48-59 months who were experiencing stunting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.35, S=0.35, T=0.35, U=0.35, V=0.35, W=0.35, X=0.35, Y=0.35, Z=0.35, AA=0.35, AB=0.35, AC=0.35  fmt 0%
[96] E="National proportion of people under age 5 who were experiencing wasting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068  fmt 0%
[97] E="National proportion of people age 6-8 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.124, S=0.124, T=0.124, U=0.124, V=0.124, W=0.124, X=0.124, Y=0.124, Z=0.124, AA=0.124, AB=0.124, AC=0.124  fmt 0%
[98] E="National proportion of people age 9-11 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.147, S=0.147, T=0.147, U=0.147, V=0.147, W=0.147, X=0.147, Y=0.147, Z=0.147, AA=0.147, AB=0.147, AC=0.147  fmt 0%
[99] E="National proportion of people age 12-17 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.137, S=0.137, T=0.137, U=0.137, V=0.137, W=0.137, X=0.137, Y=0.137, Z=0.137, AA=0.137, AB=0.137, AC=0.137  fmt 0%
[100] E="National proportion of people age 18-23 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.081, S=0.081, T=0.081, U=0.081, V=0.081, W=0.081, X=0.081, Y=0.081, Z=0.081, AA=0.081, AB=0.081, AC=0.081  fmt 0%
[101] E="National proportion of people age 24-35 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.053, S=0.053, T=0.053, U=0.053, V=0.053, W=0.053, X=0.053, Y=0.053, Z=0.053, AA=0.053, AB=0.053, AC=0.053  fmt 0%
[102] E="National proportion of people age 36-47 months who were experiencing wasting in 2018" [note] | F="%" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.031, S=0.031, T=0.031, U=0.031, V=0.031, W=0.031, X=0.031, Y=0.031, Z=0.031, AA=0.031, AB=0.031, AC=0.031  fmt 0%
[103] E="National proportion of people age 48-59 months who were experiencing wasting in 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=0.039, S=0.039, T=0.039, U=0.039, V=0.039, W=0.039, X=0.039, Y=0.039, Z=0.039, AA=0.039, AB=0.039, AC=0.039  fmt 0%
[104] E="Number of children 6-8 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=702, S=702, T=702, U=702, V=702, W=702, X=702, Y=702, Z=702, AA=702, AB=702, AC=702
[105] E="Number of children 9-11 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=605, S=605, T=605, U=605, V=605, W=605, X=605, Y=605, Z=605, AA=605, AB=605, AC=605
[106] E="Number of children 12-17 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=1471, S=1471, T=1471, U=1471, V=1471, W=1471, X=1471, Y=1471, Z=1471, AA=1471, AB=1471, AC=1471  fmt #,##0
[107] E="Number of children 18-23 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=1156, S=1156, T=1156, U=1156, V=1156, W=1156, X=1156, Y=1156, Z=1156, AA=1156, AB=1156, AC=1156  fmt #,##0
[108] E="Number of children 24-35 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=2444, S=2444, T=2444, U=2444, V=2444, W=2444, X=2444, Y=2444, Z=2444, AA=2444, AB=2444, AC=2444  fmt #,##0
[109] E="Number of children 36-47 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=2533, S=2533, T=2533, U=2533, V=2533, W=2533, X=2533, Y=2533, Z=2533, AA=2533, AB=2533, AC=2533  fmt #,##0
[110] E="Number of children 48-59 months surveyed in Nigeria DHS 2018" [note] | F="#" | G="input" | H="-" | AL="Nigeria DHS 2018 Final Report"
    R:AC  entered values: R=2544, S=2544, T=2544, U=2544, V=2544, W=2544, X=2544, Y=2544, Z=2544, AA=2544, AB=2544, AC=2544  fmt #,##0
[111] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679  fmt 0%
[113] C="National data on economic proxies for vitamin A deficiency according to the World Bank" [note]
[114] E="National proportion of the population below the international poverty line in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="World Bank Open Data"
    R:AF  entered values: R=0.559, S=0.559, T=0.559, U=0.559, V=0.559, W=0.559, X=0.559, Y=0.559, Z=0.559, AA=0.559, AB=0.559, AC=0.559, AD=0.559, AE=0.559, AF=0.559  fmt 0%
[115] E="National proportion of the population below the international poverty line in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="World Bank Open Data"
    R:AF  entered values: R=0.391, S=0.391, T=0.391, U=0.391, V=0.391, W=0.391, X=0.391, Y=0.391, Z=0.391, AA=0.391, AB=0.391, AC=0.391, AD=0.391, AE=0.391, AF=0.391  fmt 0%
[117] C="National data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[118] E="National proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria NBS 2019 Poverty and Equality Report"
    R:AF  entered values: R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009  fmt 0%
[120] C="Change in proxies for vitamin A deficiency over time"
[121] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H121  fmt 0%
        values: H=0.3333333333
[122] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H122  fmt 0%
        values: H=0.3333333333
[123] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H123  fmt 0%
        values: H=0.3333333333
[125] C="Approximated change in vitamin A deficiency prevalence over time"
[126] E="Year of early data points for vitamin A defiency proxies" | F="year" | G="input" | H:Q="-" | R:AF="2003" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
[127] E="Year of late data points for vitamin A defiency proxies" | F="year" | G="input" | H:Q="-" | R:AF="2018" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
[128] E="Expected year of the grantee's VAS campaign" | F="year" | G="input" | H="-" | I:L="2022" | M="-" | N:P="2022" | Q="-" | R:AC="2024" | AD:AJ="2022" | AL="Malaria Consortium"
[130] C="State-level data on health proxies for vitamin A deficiency according to DHS surveys"
[131] E="State-level proportion of people under age 5 who were experiencing stunting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.451, S=0.547, T=0.481, U=0.569, V=0.661, W=0.64, X=0.282, Y=0.212, Z=0.447, AA=0.2, AB=0.345, AC=0.548, AD=0.237, AE=0.168, AF=0.419  fmt 0%
[132] E="State-level proportion of people under age 5 who were experiencing wasting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.16, S=0.085, T=0.048, U=0.064, V=0.123, W=0.096, X=0.047, Y=0.03, Z=0.024, AA=0.039, AB=0.039, AC=0.179, AD=0.045, AE=0.064, AF=0.053  fmt 0%
[133] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.712, S=0.757, T=0.484, U=0.729, V=0.808, W=0.819, X=0.75, Y=0.588, Z=0.553, AA=0.636, AB=0.65, AC=0.796, AD=0.576, AE=0.789, AF=0.709  fmt 0%
[135] C="State-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[136] E="State-level proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria NBS 2019 Poverty and Equality Report"
    R  =MEDIAN(S136:AC136)   <- as written in R136  fmt 0%
        values: R=0.5505
    S:AF  entered values: S=0.615, T=0.435, U=0.5508, V=0.5017, W=0.8702, X=0.6611, Y=0.3866, Z=0.5505, AA=0.285, AB=0.0983, AC=0.8773, AD=0.085, AE=0.239, AF=0.877  fmt 0%
[138] C="Adjustment for variation in vitamin A deficiency prevalence across states"
[139] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R139  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[140] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R140  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[141] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R141  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[142] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R142  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[144] C="Vitamin A deficiency prevalence for countries other than Nigeria"
[145] E="Vitamin A deficiency prevalence found in most recent survey of people under age 5" | F="%" | G="input" | H="-" | M="-" | Q:AJ="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
    I:L,N:P  entered values: I=0.245, J=0.35, K=0.24, L=0.61, N=0.09, O=0.42, P=0.771  fmt 0%
[146] E="Year of most recent vitamin A deficiency survey of people under age 5" | F="year" | G="input" | H="-" | I="2010" | J="2009" | K="2007" | L="1999" | M="-" | N="2011" | O="2000" | P="1997" | Q:AJ="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
[147] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2017" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GBD 2017"
    I:Q,AG:AJ  entered values: I=0.3068667, J=0.3083889, K=0.3005, L=0.328, M=0.2774778, N=0.3636778, O=0.2654, P=0.3055222, Q=0.3227778, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924  fmt 0%
[149] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[150] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
    I:Q,AG:AJ  entered values: I=0.25, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.5, P=0.25, Q=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[151] E="Weight assigned to vitamin A deficiency rates from GBD 2017" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GW analysis"
    I:Q  =1-I150   <- as written in I151  fmt 0%
        values: I=0.75, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.5, P=0.75, Q=1
    AG:AJ  entered values: AG=1, AH=1, AI=1, AJ=1  fmt 0%
[153] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[154] E="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the internal validity adjustment for VAS"
    H  entered values: H=0.5891852  fmt 0%
[156] C="Measles mortalities per year among people under five"
[157] E="Measles mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I157; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2083.452176, J=1942.618027, K=188.8174766, L=3123.420902, M=995.7713051, N=369.2190891, O=1935.712929, P=2443.818724, Q=9653.753707, AG=931.9152524, AH=2382.051646, AI=48.89229568, AJ=3759.250822
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R157; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=207.2461873, S=579.1864062, T=164.2639571, U=829.3746167, V=389.2271019, W=485.0961699, X=320.4482868, Y=17.17852421, Z=68.863039, AA=12.10947664, AB=14.70428928, AC=579.2007556, AD=6.787061154, AE=9.668580475, AF=168.8162065
[158] E="Early neonatal measles mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I158; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=213.1905408, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R158; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[159] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I159; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=43.47452123, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R159; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[160] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I160; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=615.9703476, J=528.3430129, K=51.67506087, L=940.0679784, M=252.3160467, N=111.3914527, O=606.3633556, P=674.5752946, Q=2535.959019, AG=258.3427183, AH=624.7785238, AI=12.52153691, AJ=1053.356701
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R160; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=43.07579025, S=97.60125819, T=31.85696374, U=137.622802, V=69.54205506, W=76.43008061, X=66.91322288, Y=3.961216656, Z=15.35767337, AA=2.477968916, AB=3.96545684, AC=100.4456821, AD=1.659767365, AE=2.107528809, AF=32.08340466
[162] C="Diarrheal disease mortalities per year among people under five"
[163] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I163; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=9151.731106, J=13471.72799, K=3977.855075, L=18979.54673, M=2792.805045, N=7847.490696, O=10970.43312, P=6474.097551, Q=22975.32483, AG=7087.81383, AH=25058.80896, AI=4191.828969, AJ=4492.678036
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R163; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=2343.985392, S=10838.59819, T=4668.894586, U=26312.02747, V=5897.697688, W=10111.64371, X=6089.348895, Y=957.4569507, Z=2051.705485, AA=358.9317813, AB=426.4343775, AC=11416.75972, AD=331.6713724, AE=698.5771604, AF=4971.836451
[164] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I164; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=138.9292767, J=290.1973452, K=108.5208194, L=725.0958856, M=61.52402053, N=637.9846233, O=315.1634272, P=196.5409199, Q=284.0441729, AG=127.5268529, AH=584.7971654, AI=141.5992773, AJ=149.9941463
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R164; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=50.35999502, S=133.5378408, T=70.47472552, U=259.4532749, V=82.08236412, W=110.1431725, X=114.2281227, Y=28.7332815, Z=52.98624723, AA=11.53787961, AB=22.73425724, AC=141.2841795, AD=17.17300355, AE=20.83510073, AF=70.61424279
[165] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I165; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=420.1399361, J=626.5421438, K=245.0759705, L=1156.690402, M=145.2444333, N=865.1332422, O=772.3839288, P=337.493752, Q=846.965731, AG=245.947013, AH=1175.762003, AI=203.8362527, AJ=257.4193881
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R165; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=103.4326751, S=365.3474735, T=165.4257004, U=727.3964979, V=216.62302, W=310.8621079, X=257.7342737, Y=51.6407719, Z=99.31545074, AA=17.78068877, AB=26.60039011, AC=391.4521998, AD=20.56695412, AE=33.96682009, AF=182.2070996
[166] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I166; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4166.392215, J=6046.204418, K=1429.618315, L=10035.0135, M=1141.932824, N=3915.73998, O=5187.831972, P=2834.217454, Q=8339.273184, AG=3774.418903, AH=10890.02466, AI=1665.837634, AJ=2144.982486
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R166; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=1199.554378, S=4742.818115, T=2453.804642, U=11944.06692, V=2613.800858, W=4211.531484, X=3190.1675, Y=544.9193174, Z=1185.128544, AA=190.850842, AB=248.4759716, AC=5011.235413, AD=189.1959992, AE=381.2421014, AF=2509.647553
[168] C="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[169] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I169; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=78851.1003, J=55800.17046, K=57297.85472, L=146985.756, M=38803.1646, N=47856.04109, O=42879.61451, P=94761.37082, Q=106319.1525, AG=49719.73799, AH=76345.82075, AI=13360.25023, AJ=79959.29327
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R169; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=14171.81568, S=43920.55722, T=27966.72765, U=101708.0077, V=27192.3979, W=37447.9678, X=39198.77153, Y=8092.06495, Z=17028.16581, AA=3246.562606, AB=5984.806648, AC=47109.96135, AD=4113.554881, AE=6066.608993, AF=29686.59996
[170] E="Early neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I170; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=17929.3449, J=15658.22488, K=23250.27761, L=47864.25272, M=10088.26102, N=18877.20305, O=14513.51656, P=29206.62819, Q=21199.59032, AG=18925.60143, AH=18123.89347, AI=4718.378935, AJ=31086.85527
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R170; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=5030.929427, S=11160.63, T=9094.253381, U=27197.40292, V=7073.969968, W=8902.169964, X=13035.73616, Y=3251.104423, Z=6916.122354, AA=1368.3101, AB=2809.690085, AC=11417.1731, AD=1899.627952, AE=2126.167861, AF=8648.943249
[171] E="Late neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I171; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5905.479894, J=4182.320652, K=4753.388392, L=9506.047935, M=3198.653959, N=4696.948493, O=3458.453559, P=6125.073722, Q=6872.931093, AG=2795.793939, AH=5382.394896, AI=736.6961144, AJ=6358.738547
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R171; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=977.8481346, S=3113.036548, T=2006.280263, U=7512.837031, V=1902.989132, W=2641.072807, X=2892.813771, Y=606.3793029, Z=1248.613228, AA=226.9085233, AB=423.3992357, AC=3361.557426, AD=297.0060283, AE=414.2474273, AF=2181.283881
[172] E="Post-neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I172; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=24032.13734, J=16398.31882, K=10424.87457, L=44514.11916, M=10131.7027, N=13397.36514, O=13528.25622, P=23752.01117, Q=26673.13569, AG=14268.30019, AH=24356.01256, AI=3250.455847, AJ=21122.08707
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R172; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3591.84511, S=11588.01189, T=7403.713901, U=27417.55284, V=7073.795656, W=9661.172854, X=10444.08646, Y=2125.338329, Z=4349.820707, AA=767.0200692, AB=1313.853291, AC=12232.47873, AD=939.8690807, AE=1620.889213, AF=8194.253746
[174] C="Maternal and neonatal disease mortalities per year among people under five"
[175] E="Maternal and neonatal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I175; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=19280.88532, J=15687.77267, K=23029.54205, L=42976.46898, M=10932.30342, N=18316.72304, O=12503.65652, P=32005.72789, Q=22545.62864, AG=18188.84425, AH=17347.00226, AI=4517.930813, AJ=30954.60232
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R175; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=4655.107971, S=10850.70221, T=8687.011006, U=26702.00323, V=6793.957632, W=8732.954057, X=12404.36807, Y=2992.078746, Z=6369.39095, AA=1209.444206, AB=2461.091144, AC=11161.83233, AD=1641.275026, AE=1884.805775, AF=8412.074946
[176] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I176; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=15502.6788, J=13371.45288, K=20270.83575, L=39188.56776, M=8793.836189, N=15618.10382, O=10818.30135, P=26429.7996, Q=18489.44217, AG=16249.79464, AH=14735.82198, AI=4133.021645, AJ=26328.24175
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R176; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=4173.886447, S=9296.383603, T=7659.016969, U=22758.93075, V=5856.248019, W=7387.643989, X=10926.59018, Y=2720.953489, Z=5761.549878, AA=1116.024653, AB=2312.090072, AC=9492.849925, AD=1541.522823, AE=1729.804881, AF=7301.674866
[177] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I177; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2871.548327, J=1993.632276, K=2448.882897, L=2774.750799, M=1682.633262, N=2147.990078, O=1190.442477, P=3900.950649, Q=3507.607149, AG=1368.346182, AH=2253.178095, AI=318.3604065, AJ=3460.287761
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R177; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=444.6813372, S=1451.495134, T=955.3725939, U=3693.291576, V=872.0518252, W=1252.466538, X=1372.471085, Y=251.2604963, Z=564.0537355, AA=86.7536971, AB=137.7051286, AC=1562.090176, AD=92.99284229, AE=144.3570176, AF=1030.86687
[178] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I178; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=795.514825, J=274.2068971, K=241.1186002, L=914.4215202, M=382.6165192, N=503.5382165, O=438.4947609, P=1466.084547, Q=421.2773139, AG=517.050853, AH=297.4094461, AI=54.21432658, AJ=1067.196919
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R178; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=29.50325728, S=70.74402415, T=57.3160454, U=170.2840425, V=46.42751383, W=61.26772746, X=84.15835745, Y=17.35430674, Z=38.03641771, AA=5.609303214, AB=10.242501, AC=73.14405876, AD=6.023461456, AE=8.99197252, AF=60.96617863
[180] C="Nutritional deficiency mortalities per year among people under five"
[181] E="Nutritional deficiency mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I181; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=3240.766172, J=511.8589187, K=405.2707627, L=3209.696883, M=1366.196343, N=2228.863407, O=2713.235172, P=12360.99778, Q=2170.903038, AG=1856.458748, AH=1797.586184, AI=94.18087009, AJ=2544.791322
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R181; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=84.0183422, S=283.4612247, T=167.9798931, U=342.4262389, V=227.8693983, W=296.5496381, X=273.6193869, Y=44.20051437, Z=87.80935572, AA=14.90612651, AB=14.88482043, AC=346.5626622, AD=12.07559408, AE=27.24434138, AF=217.9004706
[182] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I182; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =IFERROR(FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)"),"-")   <- Google-only formula recovered from the export wrapper, as in R182; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-
[183] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I183; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =IFERROR(FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)"),"-")   <- Google-only formula recovered from the export wrapper, as in R183; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-
[184] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I184; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1314.619861, J=227.6493195, K=142.2047, L=1750.771129, M=474.3186015, N=1018.345263, O=1197.536301, P=3615.922396, Q=666.9676364, AG=905.6977597, AH=756.7462721, AI=35.94181968, AJ=1087.170306
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R184; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=44.76249135, S=110.2005594, T=86.98691166, U=145.6032295, V=93.88567595, W=106.2661656, X=144.1114765, Y=28.70016176, Z=56.01502102, AA=8.749991978, AB=9.711264527, AC=134.390905, AD=8.016956106, AE=16.93959217, AF=108.4879973
[186] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017"
[187] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of baseline mortality for Imdad et al. 2017"
    H  entered values: H=0.3367407  fmt 0%
[188] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of baseline mortality for Imdad et al. 2017"
    H  entered values: H=0.7512944  fmt 0%
[190] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[191] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.8  fmt 0%
[192] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.2  fmt 0%
[194] C="Final external validity adjustment"
[195] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.25  fmt 0%
[197] A="Outcomes"
[199] C="Total children covered"
[200] E="Proportion of children reached with VAS by Malaria Consortium's program" | F="%" | G="input" | S:AC="-" | AL="GW analysis" | AM="GW's analysis of VAS coverage in Malaria Consortium's pilots"
    H  ='Cost per child calculations'!B29   <- as written in H200  fmt 0%
        values: H=0.67005
[201] E="Proportion of children reached by Malaria Consortium's program who would have received VAS in the absence of the program" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GW's analysis of VAS coverage in Nigeria"
    R  =MEDIAN(S201:AA201, AC201)   <- as written in R201  (pattern 1 of 2 in this row)  fmt 0.00%
        values: R=0.4295
    S:AA,AC  entered values: S=0.4302, T=0.4267, U=0.4191, V=0.4288, W=0.5901, X=0.4024, Y=0.5663, Z=0.5304, AA=0.5714, AC=0.383  fmt 0%
    AB  =MEDIAN(S201:AA201, AC201)   <- as written in AB201  (pattern 2 of 2 in this row)  fmt 0%
        values: AB=0.4295
[203] A="Outcomes"
[205] C="Mortality reduction among people under age 5"
[206] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in the Imdad et al. 2017 meta-analysis" [note] | F="%" | G="input" | I:AJ="-" | AL="Imdad et al. 2017"
    H  entered values: H=0.24  fmt 0%
[207] E="Reduced effect on all-cause mortality due to lower number of supplementation rounds delivered" [note] | F="%" | G="input" | AL="GW analysis" | AM="GW's analysis of the effect size of 1 round of VAS"
    H  entered values: H=0.5263431  fmt 0%
[208] E="Proportion of participating children that received VAS in the trials from the Imdad et al. 2017 meta-analysis" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of coverage estimates from RCTs of VAS from Imdad et al. 2017"
    H  entered values: H=0.8729567  fmt 0%
[209] E="Internal validity adjustment" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the internal validity adjustment for VAS"
    H  entered values: H=-0.203417  fmt 0%
[211] C="Long-term income increases for people under age 15"
[212] E="Units of value generated from long-term income increases per treatment year for people under age 15 receiving seasonal malaria chemoprevention (SMC)" | F="UoV" | G="input" | I:AJ="-" | AL="GW's SMC CEA" | AM="GW's October 2023 cost-effectiveness analysis of SMC (unpublished)" [note]
    H  entered values: H=0.11695  fmt 0.00
[213] E="Reduced effect on long-term income due to lower number of supplementation rounds delivered" [note] | F="%" | G="input" | AL="GW guesstimate" | AM="GW's analysis of the effect size of 1 round of VAS"
    H  entered values: H=0.5263431  fmt 0%
[214] E="Ratio of units of value generated from long-term income increases among people receiving VAS compared to those receiving SMC" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's write-up on development effects for VAS"
    H  entered values: H=0.4651163  fmt 0%
[216] A="Value of outcomes"
[218] C="Value of outcomes"
[219] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=118.73259  fmt 0
[220] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[221] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  =H220/ln(2)   <- as written in H221  fmt 0.0
        values: H=1.442695041
[223] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[225] C="Cost-effectiveness of GiveDirectly"
[226] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[228] A="Adjustments"
[230] C="Supplemental charity-level adjustments" [note]
[231] D="Risk of wastage"
[232] E="Double treatment" [note] | F="%" | G="input" | H="-" | AL="GW analysis"
    I:AJ  entered values: I=-0.25, J=-0.25, K=-0.25, L=-0.25, M=-0.25, N=-0.25, O=-0.44, P=-0.25, Q=-0.25, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.25, AE=-0.25, AF=-0.25, AG=-0.25, AH=-0.25, AI=-0.25, AJ=-0.25  fmt 0%
[233] E="Ineffective goods" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[234] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[235] D="Quality of monitoring and evaluation" [note]
[236] E="Misappropriation without monitoring results" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:Q,AD:AJ  entered values: I=-0.15, J=-0.15, K=-0.15, L=-0.15, M=-0.15, N=-0.15, O=-0.15, P=-0.15, Q=-0.15, AD=-0.15, AE=-0.15, AF=-0.15, AG=-0.15, AH=-0.15, AI=-0.15, AJ=-0.15  fmt 0%
    R  ='Cost per child calculations'!$B$39   <- as written in R236  (pattern 1 of 2 in this row)  fmt 0%
        values: R=
    S:AC  ='Cost per child calculations'!$B$26   <- as written in S236  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[237] E="False monitoring results" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:Q,AD:AJ  entered values: I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02  fmt 0%
    R  ='Cost per child calculations'!$B$39   <- as written in R237  (pattern 1 of 2 in this row)  fmt 0%
        values: R=
    S:AC  ='Cost per child calculations'!$B$27   <- as written in S237  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[238] D="Confidence in funds being used for intended purpose"
[239] E="Change of priorities" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05  fmt 0%
[240] E="Non-funding bottlenecks" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[241] E="Within-org fungibility" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02  fmt 0%
[243] C="Supplemental intervention-level adjustments" [note]
[244] E="Short-term consequences of reduced infectious disease morbidity" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[245] E="Short-term anemia effects" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.02  fmt 0%
[246] E="Investment of income increases" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.03  fmt 0%
[247] E="Vision benefits" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[248] E="Negative impacts on other programs normally co-delivered with VAS (e.g. deworming, immunizations)" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.15  fmt 0%
[249] E="Interaction between VAS and vaccines" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.015  fmt 0%
[250] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[251] E="Marginal funding going to lower priority areas" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[253] A="Leverage and funging adjustment"
[255] C="Probability of scenarios in the absence of philanthropic funding" [note]
[256] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, R=0.1, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1  fmt 0%
[257] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, R=0.15, S=0.1, T=0.15, U=0.15, V=0.1, W=0.1, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.1, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3  fmt 0%
[258] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AF  =1-SUM(I256:I257)   <- as written in I258  fmt 0%
        values: I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.85, T=0.8, U=0.8, V=0.85, W=0.85, X=0.8, Y=0.8, Z=0.8, AA=0.8, AB=0.8, AC=0.85, AD=0.75, AE=0.75, AF=0.75
    AG:AJ  entered values: AG=0.6, AH=0.5, AI=0.6, AJ=0.6  fmt 0%
[260] C="Proportion of the program that would still occur in each scenario"
[261] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=1  fmt 0%
[262] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=1  fmt 0%
[263] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=0  fmt 0%
[265] C="Counterfactual value of spending from non-philanthropic actors"
[266] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005071  fmt 0.000
[267] E="Counterfactual value per dollar spent by Nutrition International" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0056391  fmt 0.000
[268] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns" | F="UoV" | G="input" | H="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    I:M,AG:AJ  entered values: I=0.0110901, J=0.0110901, K=0.0110901, L=0.0110901, M=0.0110901, AG=0.0056391, AH=0.0056391, AI=0.0056391, AJ=0.0056391  fmt 0.000
    N:AF  =$H267   <- as written in N268  fmt 0.000
        values: N=0.0056391, O=0.0056391, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391
```
