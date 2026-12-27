# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="c" | I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)" | AQ="Source" | AR="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AO  ='Main CEA'!F153   <- as written in F4  fmt #,##0.0000
        values: F=xcash, H=-, I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AO="-" | AQ="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown" [note]
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AO  entered values: I=0.53, J=0.74, K=0.71, L=0.68, M=0.75, N=0.71, O=0.71, P=0.63, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.71, W=0.7, X=0.72, Y=0.7, Z=0.7, AA=0.67, AB=0.7, AC=0.7, AD=0.7, AE=0.71, AF=0.7, AG=0.7, AH=0.7, AI=0.7, AJ=0.7, AK=0.68, AL=0.7, AM=0.7, AN=0.7, AO=0.7  fmt 0%
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AO  entered values: I=0.05, J=0.06, K=0.09, L=0.12, M=0.05, N=0.09, O=0.09, P=0.17, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.09, W=0.1, X=0.08, Y=0.1, Z=0.1, AA=0.13, AB=0.1, AC=0.1, AD=0.1, AE=0.09, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.12, AL=0, AM=0, AN=0, AO=0  fmt 0%
[13] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AO  entered values: I=0.08, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt 0%
[14] E="Percentage of total costs covered by domestic governments (financial contributions)" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AO  entered values: I=0.15, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt 0%
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AO  entered values: I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.2, AG=0.2, AH=0.2, AI=0.2, AJ=0.2, AK=0.2, AL=0.3, AM=0.3, AN=0.3, AO=0.3  fmt 0%
[17] C="Cost per child covered" [note]
[18] E="Cost per vitamin A supplement delivered" | F="$" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Helen Keller International cost per supplement, 2024 v2"
    I:AK,AM:AO  entered values: I=1.541092847, J=1.16628269, K=0.8605225188, L=0.5681609661, M=1.361168893, N=0.8289748553, O=0.8722898502, P=0.4866138955, Q=0.7576535162, R=0.73, S=0.7041515304, T=0.7874537914, U=0.7041515304, V=0.9389156587, W=0.7041515304, X=0.91, Y=0.7041515304, Z=0.7041515304, AA=0.5853970504, AB=0.7041515304, AC=0.7041515304, AD=0.7041515304, AE=0.8405199189, AF=0.5868021311, AG=0.6454783936, AH=0.7077697363, AI=0.7230544151, AJ=0.7428691424, AK=0.6130206367, AM=0.97, AN=1.0895, AO=1.01732  fmt "$"#,##0.00
    AL  =AO18*1.5   <- as written in AL18  fmt "$"#,##0.00
        values: AL=1.52598
[19] E="Supplementation rounds delivered per year" | F="#" | G="input" | I:AJ="-" | AL:AO="-" | AQ="Helen Keller International" [note]
    H  entered values: H=2
[21] A="Counterfactual mortality"
[23] C="Mortalities per year among people under five" [note]
[24] E="Total mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=87795, J=67488, K=64361, L=164568, M=42561, N=49092, O=101133, P=100044, AL=65020, AM=92865, AN=13823, AO=100928
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=14522, R=3678, S=10700, T=28039, U=9066, V=10091, W=6908, X=3363, Y=16895, Z=4699, AA=16008, AB=23060, AC=5446, AD=7153, AE=38506, AF=41900, AG=41173, AH=27287, AI=54956, AJ=29152, AK=13230
[25] E="Total early neonatal mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=20421, J=19242, K=22919, L=51446, M=11636, N=15961, O=34341, P=22567, AL=20489, AM=22051, AN=4922, AO=28343
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=4147, R=1261, S=3939, T=10702, U=3496, V=4216, W=2472, X=1427, Y=7222, Z=1708, AA=6417, AB=9263, AC=2295, AD=2773, AE=10738, AF=12303, AG=11944, AH=10404, AI=12171, AJ=8197, AK=5807
[26] E="Total late neonatal mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I26; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6155, J=4353, K=4740, L=10523, M=3276, N=3878, O=5798, P=6374, AL=3863, AM=6596, AN=741, AO=7357
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q26; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=867, R=288, S=774, T=2031, U=787, V=757, W=515, X=229, Y=888, Z=351, AA=1306, AB=2473, AC=587, AD=477, AE=1992, AF=3009, AG=3548, AH=2422, AI=3742, AJ=1695, AK=919
[27] E="Total post-neonatal mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=27660, J=19552, K=18034, L=50533, M=12283, N=16032, O=28531, P=26104, AL=20278, AM=29998, AN=3377, AO=33019
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=4464, R=977, S=2872, T=8724, U=2410, V=2875, W=1365, X=764, Y=4108, Z=1069, AA=4035, AB=5317, AC=1216, AD=1723, AE=13309, AF=13793, AG=12405, AH=7929, AI=14142, AJ=7940, AK=3353
[29] C="Estimated mortalities per year among the VAS-eligible population"
[30] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GW's analysis of the age breakdown of mortalities under age 1"
    H  entered values: H=0.53  fmt 0%
[32] C="All-cause mortality rate among the VAS-eligible population"
[33] E="All-cause mortality rate among people under age 5" [note] | F="per 100k" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$T$4:$T$1203,'GBD estimates'!$N$4:$N$1203=I$2,'GBD estimates'!$Q$4:$Q$1203="All causes",'GBD estimates'!$P$4:$P$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2138, J=1388, K=1478, L=1214, M=1891, N=1201, O=2208, P=1963, AL=1154, AM=2554, AN=1179, AO=1379
    Q:AK  =FILTER('GBD estimates'!$AS$4:$AS$1203,'GBD estimates'!$AN$4:$AN$1203=Q$3,'GBD estimates'!$AK$4:$AK$1203="All causes",'GBD estimates'!$AM$4:$AM$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q33; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=2586, R=1227, S=1134, T=1852, U=1513, V=1942, W=1364, X=1486, Y=1096, Z=1123, AA=1641, AB=1338, AC=964, AD=1484, AE=2607, AF=2147, AG=1953, AH=1408, AI=3703, AJ=2926, AK=1429
[34] E="Estimated proportion of people under age 5 who are 6-59-month-olds" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  =54/59   <- as written in I34  fmt 0%
        values: I=0.9152542373, J=0.9152542373, K=0.9152542373, L=0.9152542373, M=0.9152542373, N=0.9152542373, O=0.9152542373, P=0.9152542373, Q=0.9152542373, R=0.9152542373, S=0.9152542373, T=0.9152542373, U=0.9152542373, V=0.9152542373, W=0.9152542373, X=0.9152542373, Y=0.9152542373, Z=0.9152542373, AA=0.9152542373, AB=0.9152542373, AC=0.9152542373, AD=0.9152542373, AE=0.9152542373, AF=0.9152542373, AG=0.9152542373, AH=0.9152542373, AI=0.9152542373, AJ=0.9152542373, AK=0.9152542373, AL=0.9152542373, AM=0.9152542373, AN=0.9152542373, AO=0.9152542373
[36] C="All-cause mortality rate among the VAS-eligible population in the absence of VAS"
[37] E="Adjustment for differences between mortality rates in GBD 2021 and other sources" [note] | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GW's Analysis of All-cause Mortality Rate, December 2024"
    I:AO  entered values: I=-0.38, J=0.03, K=0.01, L=0.25, M=0.05, N=0.05, O=0, P=0.11, Q=-0.14, R=0.35, S=-0.11, T=-0.22, U=0.02, V=-0.17, W=0.08, X=0.14, Y=0.33, Z=0.5, AA=0.21, AB=-0.08, AC=0.21, AD=0.13, AE=0, AF=0.31, AG=0.08, AH=0.21, AI=0.02, AJ=0.39, AK=-0.04, AL=0.09, AM=-0.02, AN=0.03, AO=-0.12  fmt 0%
[38] E="Adjustment for differences between the national mortality rate and mortality rates in the subnational areas targeted for VAS" | F="%" | G="input" | H:M="-" | O:AO="-" | AQ="GW analysis" | AR="GiveWell, Madagascar subnational mortality rates and counterfactual coverage for VAS CEA, 2024"
    N  entered values: N=-0.07  fmt 0%
[40] A="External validity"
[42] C="Vitamin A deficiency prevalence according to the latest survey"
[43] E="Vitamin A deficiency prevalence according to the latest survey" [note] | F="%" | G="input" | H="-" | M="-" | P="-" | AN="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2; Update to Nigerian VAD estimate, October 2024"
    I:L,N:O,Q:AM,AO  entered values: I=0.502, J=0.35, K=0.24, L=0.61, N=0.42, O=0.927, Q=0.135, R=0.135, S=0.135, T=0.135, U=0.135, V=0.135, W=0.135, X=0.135, Y=0.135, Z=0.135, AA=0.135, AB=0.135, AC=0.135, AD=0.135, AE=0.135, AF=0.135, AG=0.135, AH=0.135, AI=0.135, AJ=0.135, AK=0.135, AL=0.64, AM=0.28, AO=0.38  fmt 0%
[44] E="Year of latest vitamin A deficiency survey" [note] | F="year" | G="input" | H="-" | J="2009" | K="2007" | L="1999" | M="-" | N="2000" | O="1997" | P="-" | Q:AK="2021" | AN="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2"
    I  entered values: I=2020
    AL:AM  entered values: AL=1999, AM=2008  fmt @
    AO  entered values: AO=2011  fmt 0
[46] C="National data on health proxies for vitamin A deficiency according to DHS surveys" [note]
[47] E="National proportion of people under age 5 who were experiencing stunting in DHS timed closest to most recent VAD survey" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="DHS STATcompiler" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=0.226, J=0.325, K=0.298, L=0.455, N=0.55, Q=0.368, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368, AG=0.368, AH=0.368, AI=0.368, AJ=0.368, AK=0.368, AO=0.334  fmt 0%
[48] E="National proportion of people under age 5 who were experiencing wasting in in DHS timed closest to most recent VAD survey" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="DHS STATcompiler" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=0.106, J=0.056, K=0.075, L=0.1, N=0.098, Q=0.068, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=0.068, AH=0.068, AI=0.068, AJ=0.068, AK=0.068, AO=0.047  fmt 0%
[49] E="Year of DHS timed closest to the most recent VAD survey" [note] | F="year" | G="input" | H="-" | I="2021" | J="2011" | M="-" | O:P="-" | AL:AN="n/a" | AQ="GW analysis" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    K:L,N,Q:AK,AO  entered values: K=2011, L=2007, N=1997, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AO=2011
[50] E="National proportion of people under age 5 who were experiencing stunting in most recent DHS survey" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="DHS STATcompiler" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AC,AE:AK,AO  entered values: I=0.226, J=0.289, K=0.234, L=0.427, N=0.398, Q=0.368, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AE=0.368, AF=0.368, AG=0.368, AH=0.368, AI=0.368, AJ=0.368, AK=0.368, AO=0.289  fmt 0%
    AD  entered values: AD=0.368  fmt 0.0%
[51] E="National proportion of people under age 5 who were experiencing wasting in most recent DHS survey" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="DHS STATcompiler" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=0.106, J=0.043, K=0.084, L=0.079, N=0.077, Q=0.068, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=0.068, AH=0.068, AI=0.068, AJ=0.068, AK=0.068, AO=0.035  fmt 0%
[52] E="Year of most recent DHS" [note] | F="year" | G="input" | H="-" | J="2018" | K="2021" | L="2013" | M="n/a" | N="2021" | O:P="n/a" | Q:AK="2018" | AL:AN="n/a" | AQ="DHS STATcompiler" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I  entered values: I=2021  fmt @
    AO  entered values: AO=2016
[53] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018 (Nigeria only)" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria DHS 2018 Final Report"
    Q:AK  entered values: Q=0.679, R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679, AG=0.679, AH=0.679, AI=0.679, AJ=0.679, AK=0.679  fmt 0%
[55] C="National data on economic proxies for vitamin A deficiency according to the World Bank" [note]
[56] E="National proportion of the population below the international poverty line - World Bank estimate closest to year of VAD survey" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="World Bank Open Data" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=0.253, J=0.314, K=0.344, L=0.915, N=0.694, Q=0.309, R=0.309, S=0.309, T=0.309, U=0.309, V=0.309, W=0.309, X=0.309, Y=0.309, Z=0.309, AA=0.309, AB=0.309, AC=0.309, AD=0.309, AE=0.309, AF=0.309, AG=0.309, AH=0.309, AI=0.309, AJ=0.309, AK=0.309, AO=0.375  fmt 0%
[57] E="National proportion of the population below the international poverty line - most recent World Bank estimate" [note] | F="%" | G="input" | H="-" | M="-" | O:P="-" | AL:AN="-" | AQ="World Bank Open Data" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=0.253, J=0.23, K=0.097, L=0.789, N=0.807, Q=0.309, R=0.309, S=0.309, T=0.309, U=0.309, V=0.309, W=0.309, X=0.309, Y=0.309, Z=0.309, AA=0.309, AB=0.309, AC=0.309, AD=0.309, AE=0.309, AF=0.309, AG=0.309, AH=0.309, AI=0.309, AJ=0.309, AK=0.309, AO=0.421  fmt 0%
[58] E="Year of World Bank estimate closest to year of VAD survey" | F="year" | G="input" | M="-" | O:P="-" | AL:AN="-" | AQ="GW analysis" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=2021, J=2007, K=2008, L=2004, N=1997, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AO=2012  fmt 0
[59] E="Year of most recent World Bank estimate" | F="year" | G="input" | M="-" | O:P="-" | AL:AN="-" | AQ="World Bank Open Data" | AR="GiveWell, Table of DHS surveys and World Bank data for VAS CEA, 2024 v2"
    I:L,N,Q:AK,AO  entered values: I=2021, J=2021, K=2021, L=2020, N=2012, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AO=2019  fmt 0
[61] C="Nigerian national data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[62] E="National proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria NBS 2019 Poverty and Inequality Report"
    Q:AK  entered values: Q=0.4009, R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009, AG=0.4009, AH=0.4009, AI=0.4009, AJ=0.4009, AK=0.4009  fmt 0%
[64] C="Change in proxies for vitamin A deficiency over time" [note]
[65] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  =1/3   <- as written in H65  fmt 0%
        values: H=0.3333333333
[66] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  =1/3   <- as written in H66  fmt 0%
        values: H=0.3333333333
[67] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  =1/3   <- as written in H67  fmt 0%
        values: H=0.3333333333
[69] C="Nigerian state-level data on health proxies for vitamin A deficiency according to DHS surveys" [note]
[70] E="State-level proportion of people under age 5 who were experiencing stunting in 2018" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria DHS 2018 Final Report"
    Q:AK  entered values: Q=0.397, R=0.196, S=0.14, T=0.208, U=0.237, V=0.252, W=0.16, X=0.221, Y=0.176, Z=0.2, AA=0.314, AB=0.266, AC=0.237, AD=0.168, AE=0.419, AF=0.481, AG=0.282, AH=0.447, AI=0.548, AJ=0.661, AK=0.212  fmt 0%
[71] E="State-level proportion of people under age 5 who were experiencing wasting in 2018" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria DHS 2018 Final Report"
    Q:AK  entered values: Q=0.042, R=0.042, S=0.023, T=0.08, U=0.02, V=0.045, W=0.033, X=0.033, Y=0.069, Z=0.039, AA=0.056, AB=0.057, AC=0.045, AD=0.064, AE=0.053, AF=0.048, AG=0.047, AH=0.024, AI=0.179, AJ=0.123, AK=0.03  fmt 0%
[72] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria DHS 2018 Final Report"
    Q:AK  entered values: Q=0.56, R=0.747, S=0.752, T=0.62, U=0.698, V=0.793, W=0.659, X=0.719, Y=0.592, Z=0.636, AA=0.679, AB=0.595, AC=0.576, AD=0.789, AE=0.709, AF=0.484, AG=0.75, AH=0.553, AI=0.796, AJ=0.808, AK=0.588  fmt 0%
[74] C="Nigerian state-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[75] E="State-level proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="Nigeria NBS 2019 Poverty and Inequality Report"
    Q:AK  entered values: Q=0.754, R=0.268, S=0.148, T=0.329, U=0.06, V=0.798, W=0.12, X=0.28, Y=0.289, Z=0.285, AA=0.573, AB=0.093, AC=0.085, AD=0.239, AE=0.877, AF=0.4348, AG=0.6611, AH=0.5505, AI=0.8773, AJ=0.5017, AK=0.3866  fmt 0%
[77] C="Adjustment for variation in vitamin A deficiency prevalence across Nigerian states" [note]
[78] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="GW guesstimate"
    Q:AK  =1/4   <- as written in Q78  fmt 0%
        values: Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[79] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="GW guesstimate"
    Q:AK  =1/4   <- as written in Q79  fmt 0%
        values: Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[80] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="GW guesstimate"
    Q:AK  =1/4   <- as written in Q80  fmt 0%
        values: Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[81] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:P="-" | AL:AO="-" | AQ="GW guesstimate"
    Q:AK  =1/4   <- as written in Q81  fmt 0%
        values: Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[83] C="Vitamin A deficiency prevalence for countries other than Nigeria" [note]
[84] E="Vitamin A deficiency prevalence found in most recent survey of people under age 5" [note] | F="%" | G="input" | H="-" | M="-" | P:AK="-" | AN="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2"
    I:L,N:O,AL:AM,AO  entered values: I=0.5, J=0.35, K=0.24, L=0.61, N=0.42, O=0.93, AL=0.64, AM=0.28, AO=0.38  fmt 0%
[85] E="Year of most recent vitamin A deficiency survey of people under age 5" | F="year" | G="input" | H="-" | I="2020" | J="2009" | K="2007" | L="1999" | M="-" | N="2000" | O="1997" | P:AK="-" | AM="2008" | AN="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2"
    AL,AO  entered values: AL=1999, AO=2011  fmt @
[86] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2017" [note] | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GBD 2017"
    I:P,AL:AO  entered values: I=0.3068667, J=0.3083889, K=0.3005, L=0.328, M=0.2774778, N=0.2654, O=0.3055222, P=0.3227778, AL=0.2644151, AM=0.2928463, AN=0.2635964, AO=0.2343924  fmt 0%
[87] E="Vitamin A deficiency prevalence rate, 28-364 days old (GBD 2019)" | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GBD 2019"
    I:P,AL:AO  =(FILTER('GBD estimates'!$BF$3:$BF$72,'GBD estimates'!$BA$3:$BA$72=I$2,'GBD estimates'!$AZ$3:$AZ$72="28 to 364 days (post neonatal)"))/100000   <- Google-only formula recovered from the export wrapper, as in I87; the stored result is all the export keeps  fmt 0%
        values: I=0.3513057928, J=0.2596610821, K=0.2507173034, L=0.4499604493, M=0.354653392, N=0.3230570692, O=0.369574595, P=0.6399038244, AL=0.2521832741, AM=0.4434349949, AN=0.2590770038, AO=0.1329559999
[88] E="Vitamin A deficiency prevalence rate, 1-4 yrs old (GBD 2019)" | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GBD 2019"
    I:P,AL:AO  =(FILTER('GBD estimates'!$BF$3:$BF$72,'GBD estimates'!$BA$3:$BA$72=I$2,'GBD estimates'!$AZ$3:$AZ$72="1 to 4"))/100000   <- Google-only formula recovered from the export wrapper, as in I88; the stored result is all the export keeps  fmt 0%
        values: I=0.3567481529, J=0.2851822968, K=0.2665484996, L=0.5340611387, M=0.3895830116, N=0.3803720641, O=0.488415129, P=0.6534472943, AL=0.2692521687, AM=0.5363245427, AN=0.2798851501, AO=0.2390256082
[89] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2019" [note] | F="%" | G="calc" | H="-" | Q:AK="-"
    I:P,AL:AO  =(6/54)*I87+(48/54)*I88   <- as written in I89  fmt 0%
        values: I=0.3561434462, J=0.2823466063, K=0.2647894778, L=0.5247166176, M=0.3857019427, N=0.3740037313, O=0.4752106252, P=0.6519424643, AL=0.2673556248, AM=0.5260034818, AN=0.2775731338, AO=0.2272400962
[90] E="Vitamin A deficiency prevalence rate, 28-364 days old (GBD 2021)" | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GBD 2021"
    I:P,AL:AO  =(FILTER('GBD estimates'!$BS$3:$BS$72,'GBD estimates'!$BN$3:$BN$72=I$2,'GBD estimates'!$BM$3:$BM$72="28 to 364 days (post neonatal)"))/100000   <- Google-only formula recovered from the export wrapper, as in I90; the stored result is all the export keeps  fmt 0%
        values: I=0.32455704, J=0.18205479, K=0.19573723, L=0.31562585, M=0.2730577, N=0.21751404, O=0.36487722, P=0.6180039, AL=0.22725682, AM=0.4232224, AN=0.21978247, AO=0.11601414
[91] E="Vitamin A deficiency prevalence rate, 1-4 yrs old (GBD 2021)" | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GBD 2021"
    I:P,AL:AO  =(FILTER('GBD estimates'!$BS$3:$BS$72,'GBD estimates'!$BN$3:$BN$72=I$2,'GBD estimates'!$BM$3:$BM$72="1 to 4"))/100000   <- Google-only formula recovered from the export wrapper, as in I91; the stored result is all the export keeps  fmt 0%
        values: I=0.37984785, J=0.23158997, K=0.25334, L=0.45952094, M=0.39194253, N=0.34164256, O=0.460878, P=0.7772267, AL=0.31244144, AM=0.6280628, AN=0.25145766, AO=0.16396211
[92] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2021" [note] | F="%" | G="calc" | Q:AK="-"
    I:P,AL:AO  =(6/54)*I90+(48/54)*I91   <- as written in I92  fmt 0%
        values: I=0.3737044267, J=0.2260860611, K=0.2469396922, L=0.4435325967, M=0.3787331044, N=0.3278505022, O=0.4502112467, P=0.7595352778, AL=0.3029764822, AM=0.6053027556, AN=0.2479381944, AO=0.1586345578
[93] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, average of GBD 2017, 2019, 2021" [note] | F="%" | G="calc" | Q:AK="-"
    I:P,AL:AO  =AVERAGE(I86,I89,I92)   <- as written in I93  fmt 0%
        values: I=0.3455715243, J=0.2722738558, K=0.2707430567, L=0.4320830714, M=0.3473042824, N=0.3224180778, O=0.4103146906, P=0.5780851807, AL=0.278249069, AM=0.4747175124, AN=0.2630359094, AO=0.2067556847
[96] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[97] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys" [note] | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2"
    I:P,AL:AO  entered values: I=0.75, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.25, P=0, AL=0, AM=0.25, AN=0, AO=0.5  fmt 0%
[98] E="Weight assigned to vitamin A deficiency rates from GBD" [note] | F="%" | G="input" | H="-" | Q:AK="-" | AQ="GW analysis" | AR="GiveWell's analysis of recent vitamin A deficiency surveys, 2024 v2"
    I:P,AL:AO  entered values: I=0.25, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.75, P=1, AL=1, AM=0.75, AN=1, AO=0.5  fmt 0%
[100] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[101] E="Vitamin A deficiency prevalence in the populations studied by trials from GiveWell's meta-analysis" | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, VAD prevalence estimate from Imdad 2017 trials, 2024"
    H  entered values: H=0.5906511505  fmt 0%
[103] C="Vitamin A deficiency prevalence following vitamin A supplementation in Pedro et al. 2004" [note]
[104] E="Change in VAD prevalence 1-2 months following VAS" | F="%" | G="input" | I:AO="-" | AQ="Pedro et al. 2004, table 2, p. 323."
    H  =(0.327-0.416)/0.416   <- as written in H104  fmt 0.0%
        values: H=-0.2139423077
[105] E="Change in VAD prevalence 3-4 months following VAS" | F="%" | G="input" | I:AO="-" | AQ="Pedro et al. 2004, table 2, p. 323."
    H  =(0.359-0.416)/0.416   <- as written in H105  fmt 0.0%
        values: H=-0.1370192308
[106] E="Change in VAD prevalence 5-6 months following VAS" | F="%" | G="input" | I:AO="-" | AQ="Pedro et al. 2004, table 2, p. 323."
    H  =(0.41-0.416)/0.416   <- as written in H106  fmt 0.00%
        values: H=-0.01442307692
[107] E="Rough guess at VAD coverage reflected in GBD estimates and VAD surveys" [note] | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[109] C="Measles mortalities per year among people under five"
[110] E="Measles mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I110; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=985, J=855, K=699, L=370, M=1713, N=83, O=5821, P=2477, AL=292, AM=3107, AN=178, AO=324
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q110; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=57, R=11, S=28, T=86, U=25, V=27, W=18, X=8, Y=31, Z=21, AA=68, AB=63, AC=12, AD=17, AE=167, AF=243, AG=231, AH=90, AI=659, AJ=309, AK=25
[111] E="Early neonatal measles mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I111; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, AL=0, AM=0, AN=0, AO=0
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q111; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[112] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I112; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, AL=0, AM=0, AN=0, AO=0
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q112; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[113] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I113; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=313, J=257, K=211, L=90, M=517, N=15, O=1802, P=691, AL=88, AM=826, AN=49, AO=89
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q113; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=17, R=3, S=8, T=29, U=7, V=9, W=5, X=2, Y=9, Z=5, AA=21, AB=19, AC=3, AD=5, AE=48, AF=75, AG=69, AH=30, AI=176, AJ=86, AK=8
[115] C="Diarrheal disease mortalities per year among people under five"
[116] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I116; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=7406, J=4274, K=3372, L=6965, M=1391, N=8673, O=4080, P=10246, AL=3387, AM=20371, AN=1425, AO=3907
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q116; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=2039, R=227, S=568, T=3570, U=596, V=828, W=443, X=187, Y=805, Z=301, AA=1287, AB=1353, AC=253, AD=447, AE=5843, AF=4193, AG=5074, AH=2314, AI=9780, AJ=4483, AK=805
[117] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I117; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=147, J=88, K=90, L=175, M=36, N=272, O=124, P=213, AL=65, AM=546, AN=43, AO=106
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q117; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=39, R=8, S=18, T=105, U=19, V=28, W=12, X=7, Y=33, Z=11, AA=40, AB=54, AC=12, AD=14, AE=104, AF=81, AG=117, AH=73, AI=195, AJ=121, AK=28
[118] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I118; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=225, J=103, K=107, L=216, M=51, N=394, O=90, P=286, AL=92, AM=648, AN=40, AO=122
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q118; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=53, R=7, S=16, T=136, U=21, V=25, W=12, X=5, Y=18, Z=9, AA=42, AB=66, AC=13, AD=12, AE=109, AF=98, AG=167, AH=90, AI=242, AJ=103, AK=24
[119] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I119; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4155, J=2334, K=1977, L=4505, M=803, N=4607, O=2305, P=4829, AL=2132, AM=10350, AN=723, AO=2043
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q119; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=1217, R=127, S=341, T=2405, U=363, V=539, W=185, X=100, Y=464, Z=150, AA=756, AB=794, AC=145, AD=238, AE=3647, AF=2681, AG=2960, AH=1540, AI=4269, AJ=2319, AK=503
[121] C="Communicable, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[122] E="Communicable, maternal, neonatal, and nutritional disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I122; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=71023, J=54000, K=54290, L=137636, M=34374, N=38921, O=86790, P=83146, AL=52510, AM=78632, AN=11634, AO=86421
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q122; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=12174, R=3226, S=9446, T=24053, U=7790, V=8738, W=5946, X=2975, Y=15019, Z=4127, AA=13520, AB=20110, AC=4877, AD=6272, AE=31826, AF=35007, AG=34328, AH=23525, AI=45918, AJ=24548, AK=11484
[123] E="Early neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I123; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=18407, J=17702, K=20992, L=47020, M=10467, N=14275, O=31789, P=20871, AL=18745, AM=20571, AN=4513, AO=25880
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q123; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=3828, R=1164, S=3646, T=9884, U=3218, V=3903, W=2279, X=1320, Y=6692, Z=1577, AA=5903, AB=8575, AC=2121, AD=2568, AE=9890, AF=11359, AG=10984, AH=9586, AI=11280, AJ=7584, AK=5375
[124] E="Late neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I124; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5221, J=3848, K=4155, L=9462, M=2789, N=3234, O=5165, P=5683, AL=3359, AM=5973, AN=657, AO=6646
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q124; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=763, R=256, S=702, T=1793, U=693, V=670, W=458, X=206, Y=812, Z=315, AA=1136, AB=2196, AC=528, AD=427, AE=1739, AF=2633, AG=3098, AH=2143, AI=3264, AJ=1476, AK=814
[125] E="Post-neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I125; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=20906, J=14603, K=14060, L=41470, M=9229, N=11791, O=23011, P=20599, AL=15786, AM=24913, AN=2695, AO=27433
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q125; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=3543, R=808, S=2407, T=6978, U=1917, V=2294, W=1128, X=641, Y=3455, Z=901, AA=3100, AB=4321, AC=1044, AD=1427, AE=10332, AF=10611, AG=9563, AH=6294, AI=11216, AJ=6277, AK=2681
[127] C="Maternal and neonatal disease mortalities per year among people under five"
[128] E="Maternal and neonatal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I128; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=20704, J=20858, K=23782, L=50290, M=10885, N=12784, O=38792, P=24654, AL=21959, AM=26039, AN=4846, AO=31003
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q128; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=4404, R=1237, S=3879, T=10764, U=3553, V=4223, W=2358, X=1365, Y=6711, Z=1630, AA=6472, AB=9538, AC=2226, AD=2621, AE=11750, AF=13764, AG=13137, AH=10731, AI=13501, AJ=8312, AK=5630
[129] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I129; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=16080, J=15640, K=18723, L=40489, M=8938, N=10949, O=29226, P=18365, AL=16619, AM=17328, AN=4026, AO=23323
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q129; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=3375, R=1017, S=3177, T=8697, U=2851, V=3466, W=1969, X=1174, Y=5911, Z=1362, AA=5236, AB=7604, AC=1852, AD=2230, AE=8721, AF=10037, AG=9599, AH=8484, AI=9701, AJ=6543, AK=4766
[130] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2477, J=2215, K=2397, L=4159, M=1217, N=1186, O=3441, P=3056, AL=1919, AM=3489, AN=365, AO=3427
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q130; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=432, R=120, S=351, T=1001, U=389, V=381, W=233, X=102, Y=368, Z=152, AA=684, AB=1259, AC=258, AD=208, AE=1022, AF=1532, AG=1817, AH=1237, AI=1894, AJ=819, AK=442
[131] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I131; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1867, J=2548, K=2324, L=5303, M=628, N=616, O=5551, P=2597, AL=3196, AM=4257, AN=374, AO=3920
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q131; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=488, R=85, S=300, T=952, U=271, V=331, W=106, X=73, Y=364, Z=92, AA=468, AB=576, AC=97, AD=146, AE=1734, AF=1928, AG=1461, AH=905, AI=1390, AJ=751, AK=366
[133] C="Nutritional deficiency mortalities per year among people under five"
[134] E="Nutritional deficiency mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I134; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2227, J=507, K=455, L=2721, M=1026, N=2711, O=5924, P=1386, AL=1802, AM=1412, AN=89, AO=2175
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q134; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=87, R=14, S=50, T=132, U=41, V=47, W=36, X=13, Y=62, Z=17, AA=76, AB=73, AC=15, AD=34, AE=248, AF=195, AG=195, AH=115, AI=306, AJ=119, AK=62
[135] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:AO  =IFERROR(FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="0-6 days"),"-")   <- Google-only formula recovered from the export wrapper, as in I135; the stored result is all the export keeps  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[136] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:AO  =IFERROR(FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="7-27 days"),"-")   <- Google-only formula recovered from the export wrapper, as in I136; the stored result is all the export keeps  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[137] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AQ="GBD 2021"
    I:P,AL:AO  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I137; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1036, J=239, K=241, L=1429, M=463, N=1087, O=2496, P=552, AL=876, AM=630, AN=38, AO=968
    Q:AK  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=Q$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q137; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=48, R=8, S=30, T=93, U=27, V=31, W=13, X=7, Y=39, Z=8, AA=45, AB=43, AC=9, AD=18, AE=152, AF=124, AG=115, AH=81, AI=127, AJ=59, AK=40
[139] C="Adjustment to proportion of mortalities that are susceptible to prevention through VAS based on incorporating other sources" [note]
[140] E="Adjustment to proportion of mortalities attributed to measles or diarrheal disease to account for other data sources" | F="%" | G="input" | AQ="GW analysis" | AR="GiveWell, Analysis of Shares of Death due to Diarrhea and Measles, 2024"
    I:AO  entered values: I=-0.05864810903, J=0.576877859, K=0.04548896237, L=1.724857185, M=-0.1298399662, N=0.01685407282, O=-0.2938425678, P=0.3708110281, Q=-0.0007214447, R=0.05309144205, S=0.1409229033, T=-0.06812703465, U=0.2283379071, V=0.06364173453, W=0.2122044751, X=0.2052970236, Y=0.1065994509, Z=0.2217256386, AA=0.0904828077, AB=0.2024692661, AC=0.1922904445, AD=0.1802544835, AE=0.01501413821, AF=0.1732223262, AG=0.0797242376, AH=0.1027106168, AI=0.1099766131, AJ=0.108373135, AK=0.1963100879, AL=0.8401695358, AM=-0.1670261814, AN=-0.00380583616, AO=1.130479213  fmt 0%
[142] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017" [note]
[143] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from GiveWell's meta-analysis" | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, Analysis of baseline mortality for Imdad et al. 2017 trials for VAS CEA [GBD 2021 update]"
    H  entered values: H=0.31590438  fmt 0%
[144] E="Proportion of mortalities among 6-59-month-olds attributed to other infectious diseases for the populations studied by trials from GiveWell's meta-analysis" | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, Analysis of baseline mortality for Imdad et al. 2017 trials for VAS CEA [GBD 2021 update]"
    H  entered values: H=0.42897576  fmt 0%
[146] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[147] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease" [note] | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.8  fmt 0%
[148] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease" [note] | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.2  fmt 0%
[150] C="Final external validity adjustment"
[151] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality" [note] | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  entered values: H=-0.25  fmt 0%
[153] C="Adjustment for supplementation frequency"
[154] E="Adjustment for supplementation frequency in VAS trials vs. current contexts" [note] | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, Vitamin A supplementation frequency adjustment calculations based on meta-regression, 2024"
    H  entered values: H=-0.17  fmt 0%
[156] C="Additional location-specific adjustment to account for lower effectiveness of VAS when co-delivered with azithromycin" [note]
[157] E="Adjustment" | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, External validity adjustment for azithromycin mass drug administration, September 2024"
    K,O:Q,AF,AI:AJ  entered values: K=-0.01, O=-0.11, P=-0.11, Q=-0.11, AF=-0.11, AI=-0.11, AJ=-0.11  fmt 0%
    L:N,R:AE,AG:AH  EMPTY (no value, no formula)
[158] A="Outputs"
[160] C="Total children covered"
[161] E="Best guess of the proportion of people under age 5 who receive VAS in the absence of campaigns" [note] | F="%" | G="input" | H="-" | AQ="GW analysis" | AR="GiveWell, Updates to counterfactual coverage of VAS, 2024"
    I:P,AF:AO  entered values: I=0.29, J=0.225, K=0.4, L=0.2, M=0.183, N=0.33, O=0.214, P=0.15, AF=0.43, AG=0.4, AH=0.53, AI=0.38, AJ=0.43, AK=0.57, AL=0.3, AM=0.1, AN=0.3, AO=0.3  fmt 0%
    Q:AE  =average($AF$161:$AK$161)   <- as written in Q161  fmt 0%
        values: Q=0.4566666667, R=0.4566666667, S=0.4566666667, T=0.4566666667, U=0.4566666667, V=0.4566666667, W=0.4566666667, X=0.4566666667, Y=0.4566666667, Z=0.4566666667, AA=0.4566666667, AB=0.4566666667, AC=0.4566666667, AD=0.4566666667, AE=0.4566666667
[163] A="Outcomes"
[165] C="Mortality reduction among people under age 5"
[166] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in GiveWell's meta-analysis" [note] | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, VAS meta-analysis ACM-specific trials only, 2024 (R script)"
    H  entered values: H=0.19  fmt 0%
[167] E="Proportion of participating children that received VAS in the trials from GiveWell's meta-analysis" [note] | F="%" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GiveWell, Coverage estimates from RCTs of vitamin A supplementation included in Imdad et al 2017 meta-analysis, 2024"
    H  entered values: H=0.8817054658  fmt 0%
[168] E="Internal validity adjustment" [note] | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[169] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received VAS" | F="%" | G="input" | H="-" | AQ="GW's analysis of baseline VAS coverage"
    I:AO  entered values: I=0.37594444, J=0.5262963, K=0.46144444, L=0.5510321, M=0.43696296, N=0.38544444, O=0.61562963, P=0.4996, Q=0.46496296, R=0.46496296, S=0.46496296, T=0.46496296, U=0.46496296, V=0.46496296, W=0.46496296, X=0.46496296, Y=0.46496296, Z=0.46496296, AA=0.46496296, AB=0.46496296, AC=0.46496296, AD=0.46496296, AE=0.46496296, AF=0.46496296, AG=0.46496296, AH=0.46496296, AI=0.46496296, AJ=0.46496296, AK=0.46496296, AL=0.28254198, AM=0.47053148, AN=0.58367654, AO=0.54961975  fmt 0%
[171] C="Long-term income increases for people under age 15"
[172] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | F="#" | G="input" | I:AO="-" | AQ="GW's SMC CEA" [note]
    H  entered values: H=0.30647  fmt 0.00
[173] E="Adjustment for income increases generated by VAS compared to SMC" [note] | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[175] A="Value of outcomes"
[177] C="Value of outcomes"
[178] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | F="UoV" | G="input" | I:AO="-" | AQ="GW value judgment" | AR="GW's moral weights and discount rate"
    H  entered values: H=118.73259  fmt 0
[179] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AO="-" | AQ="GW value judgment" | AR="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[180] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AO="-" | AQ="GW value judgment" | AR="GW's moral weights and discount rate"
    H  =H179/ln(2)   <- as written in H180  fmt 0.0
        values: H=1.442695041
[182] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[184] C="Cost-effectiveness of GiveDirectly"
[185] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note] | F="UoV" | G="input" | I:AO="-" | AQ="GW analysis" | AR="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[187] A="Adjustments"
[189] C="Supplemental grantee-level adjustments" [note]
[190] D="Coverage benefits outside of areas supported by Helen Keller" | H="-" | J="-" | P:AO="-"
    I,K:O  entered values: I=0.1, K=0.05, L=0.1, M=0.05, N=0.1, O=0.1  fmt 0%
[191] D="Risk of wastage"
[192] E="Double treatment" [note] | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[193] E="Ineffective goods" [note] | F="%" | G="input" | I:AJ="-" | AK="-%" | AL:AO="-" | AQ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[194] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:AJ="-" | AK="-%" | AL:AO="-" | AQ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[195] D="Quality of monitoring and evaluation"
[196] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  entered values: I=-0.07, J=-0.07, K=-0.07, L=-0.07, M=-0.05, N=-0.07, O=-0.15, P=-0.07, Q=-0.07, R=-0.07, S=-0.07, T=-0.07, U=-0.07, V=-0.07, W=-0.07, X=-0.07, Y=-0.07, Z=-0.07, AA=-0.07, AB=-0.07, AC=-0.07, AD=-0.07, AE=-0.07, AF=-0.07, AG=-0.07, AH=-0.07, AI=-0.07, AJ=-0.07, AK=-0.07, AL=-0.15, AM=-0.15, AN=-0.15, AO=-0.15  fmt 0%
[197] E="Biased monitoring results" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  entered values: I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02, AK=-0.02, AL=-0.02, AM=-0.02, AN=-0.02, AO=-0.02  fmt 0%
[198] D="Confidence in funds being used for intended purpose"
[199] E="Change of priorities" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=-0.05, AM=-0.05, AN=-0.05, AO=-0.05  fmt 0%
[200] E="Non-funding bottlenecks" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt 0%
[201] E="Within-org fungibility" [note] | F="%" | G="input" | H="-" | AQ="GW guesstimate"
    I:AO  entered values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05, AK=-0.05, AL=-0.02, AM=-0.02, AN=-0.02, AO=-0.02  fmt 0%
[203] C="Supplemental intervention-level adjustments" [note]
[204] E="Short-term consequences of reduced infectious disease morbidity" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[205] E="Short-term anemia effects" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[206] E="Investment of income increases" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.03  fmt 0%
[207] E="Vision benefits" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[208] E="Benefits from other programs supported by our funding (e.g. deworming, immunizations)" | F="%" | G="input" | H="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    I:AO  entered values: I=0.18, J=0.18, K=0.18, L=0.18, M=0.18, N=0.18, O=0.18, P=0.18, Q=0.18, R=0.18, S=0.18, T=0.18, U=0.18, V=0.18, W=0.18, X=0.18, Y=0.18, Z=0.18, AA=0.18, AB=0.18, AC=0.18, AD=0.18, AE=0.18, AF=0.18, AG=0.18, AH=0.18, AI=0.18, AJ=0.18, AK=0.18, AL=0, AM=0, AN=0, AO=0  fmt 0%
[209] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[210] E="Interaction between VAS and vaccines" | F="%" | G="input" | I:AO="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.015  fmt 0%
[211] E="Children reached by VAS campaigns may have lower than average baseline mortality rates" | F="%" | G="input" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.1  fmt 0%
[212] E="Marginal funding going to lower priority areas" | F="%" | G="input" | H="-" | AQ="GW guesstimate" | AR="GW's supplemental intervention-level adjustments"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt 0%
[214] A="Leverage and funging adjustment"
[216] C="Probability of scenarios in the absence of philanthropic funding"
[217] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AQ="GW analysis"
    I:AO  entered values: I=0.25, J=0.1, K=0.1, L=0.1, M=0.1, N=0.05, O=0.1, P=0.1, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AF=0.05, AG=0.05, AH=0.05, AI=0.05, AJ=0.05, AK=0.05, AL=0.1, AM=0.1, AN=0.1, AO=0.1  fmt 0%
[218] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AQ="GW analysis"
    I:M,O:AK,AM  entered values: I=0.3, J=0.2, K=0.15, L=0.25, M=0.2, O=0.3, P=0.3, Q=0.15, R=0.2, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.2, AA=0.2, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.2, AG=0.2, AH=0.2, AI=0.15, AJ=0.15, AK=0.2, AM=0.65  fmt 0%
    N  =10.5%+20%   <- as written in N218  (pattern 1 of 2 in this row)  fmt 0%
        values: N=0.305
    AL,AN:AO  =30%+10.5%   <- as written in AL218  (pattern 2 of 2 in this row)  fmt 0%
        values: AL=0.405, AN=0.405, AO=0.405
[219] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="input" | AQ="GW guesstimate"
    I:AO  =1-SUM(I217:I218)   <- as written in I219  fmt 0%
        values: I=0.45, J=0.7, K=0.75, L=0.65, M=0.7, N=0.645, O=0.6, P=0.6, Q=0.8, R=0.75, S=0.8, T=0.8, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.75, AA=0.75, AB=0.8, AC=0.8, AD=0.8, AE=0.8, AF=0.75, AG=0.75, AH=0.75, AI=0.8, AJ=0.8, AK=0.75, AL=0.495, AM=0.25, AN=0.495, AO=0.495
[221] C="Proportion of the program that would still occur in each scenario"
[222] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AO="-" | AQ="GW analysis"
    H  entered values: H=1  fmt 0%
[223] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input" | I:AO="-" | AQ="GW analysis"
    H  entered values: H=1  fmt 0%
[224] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input" | I:AO="-" | AQ="GW analysis"
    H  entered values: H=0  fmt 0%
[226] C="Counterfactual value of spending from other actors"
[227] E="Counterfactual value per dollar spent by domestic governments on VAS programs" [note] | F="UoV" | G="input" | I:AJ="-" | AL:AO="-" | AQ="GW analysis" | AR="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[228] E="Counterfactual value per dollar spent by Nutrition International" [note] | F="UoV" | G="input" | I:AJ="-" | AL:AO="-" | AQ="GW analysis" | AR="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0056391  fmt 0.000
[229] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns" [note] | F="UoV" | G="input" | H="-" | AQ="GW analysis" | AR="GW's analysis of the counterfactual value of other actors' spending"
    I:N,AL:AO  entered values: I=0.01231, J=0.01231, K=0.01231, L=0.01231, M=0.01231, N=0.01231, AL=0.01231, AM=0.01231, AN=0.01231, AO=0.0056391  fmt 0.000
    O:AK  =$H228   <- as written in O229  fmt 0.000
        values: O=0.0056391, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391, AG=0.0056391, AH=0.0056391, AI=0.0056391, AJ=0.0056391, AK=0.0056391
```
