# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Helen Keller International" | Y="Helen Keller International" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | R="Adamawa" | S="Akwa Ibom" | T="Anambra" | U="Benue" | V="Delta" | W="Ebonyi" | X="Edo" | Y="Ekiti" | Z="Imo" | AA="Kogi" | AB="Nasarawa" | AC="Ogun" | AD="Osun" | AE="Rivers" | AF="Taraba" | AL="Source" | AM="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F149   <- as written in F4
        values: F=xbenchmark, H=-, I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AJ="-" | AL="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AJ  entered values: I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, R=0.4659904, S=0.4659904, T=0.4659904, U=0.4659904, V=0.4659904, W=0.4659904, X=0.4659904, Y=0.4659904, Z=0.4659904, AA=0.4659904, AB=0.4659904, AC=0.4659904, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7  fmt 0%
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AJ  entered values: I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, R=0.0697078, S=0.0697078, T=0.0697078, U=0.0697078, V=0.0697078, W=0.0697078, X=0.0697078, Y=0.0697078, Z=0.0697078, AA=0.0697078, AB=0.0697078, AC=0.0697078, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[13] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AJ  entered values: I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0.1323195, S=0.1323195, T=0.1323195, U=0.1323195, V=0.1323195, W=0.1323195, X=0.1323195, Y=0.1323195, Z=0.1323195, AA=0.1323195, AB=0.1323195, AC=0.1323195, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[14] E="Percentage of total costs covered by domestic governments (financial contributions)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AJ  entered values: I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0.0319823, S=0.0319823, T=0.0319823, U=0.0319823, V=0.0319823, W=0.0319823, X=0.0319823, Y=0.0319823, Z=0.0319823, AA=0.0319823, AB=0.0319823, AC=0.0319823, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AJ  entered values: I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3  fmt 0%
[17] C="Cost per child covered"
[18] E="Cost per vitamin A supplement delivered" | F="$" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of Helen Keller International's cost per supplement"
    I:AF,AI:AJ  entered values: I=1.05602, J=1.13658, K=1.01732, L=1.01732, M=1.39344, N=1.01732, O=1.01732, P=0.80168, Q=0.85963, R=1.01732, S=1.01732, T=1.01732, U=1.01732, V=1.01732, W=1.01732, X=1.01732, Y=1.01732, Z=1.01732, AA=1.01732, AB=1.01732, AC=1.01732, AD=1.01732, AE=1.01732, AF=1.01732, AI=1.0895, AJ=1.01732  fmt "$"#,##0.00
    AG  =AJ18*1.5   <- as written in AG18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: AG=1.52598
    AH  =AJ18*1.5   <- as written in AH18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: AH=1.52598
[19] E="Supplementation rounds delivered per year" | F="#" | G="input" | I:AJ="-" | AL="Helen Keller International" [note]
    H  entered values: H=2
[21] A="Counterfactual mortality"
[23] C="Mortalities per year among people under five"
[24] E="Total mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=98779.14033, J=64035.00739, K=64816.60409, L=168468.4512, M=45406.17471, N=53344.7099, O=48156.10418, P=109642.6225, Q=120216.7235, AG=58764.73414, AH=85575.12265, AI=15010.42875, AJ=91702.41553
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=13907.73873, S=3462.225164, T=7871.751135, U=26884.78566, V=7861.21423, W=7938.591477, X=5408.39386, Y=2631.649859, Z=11380.79524, AA=3662.544731, AB=13333.45365, AC=20448.01213, AD=4522.234854, AE=6707.239581, AF=34193.94716
[25] E="Total early neonatal mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=19940.74855, J=17016.72353, K=25085.60233, L=53762.70372, M=11002.66188, N=20427.11313, O=15934.39256, P=31228.72021, Q=22912.70936, AG=20694.58644, AH=19471.00076, AI=5107.64038, AJ=33674.56533
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3823.608947, S=1329.358602, T=3453.101975, U=9008.117154, V=2787.57299, W=2640.671913, X=2146.970943, Y=973.8088071, Z=5034.873061, AA=1489.287, AB=4455.531084, AC=8159.989527, AD=2060.925307, AE=2301.501831, AF=9372.784678
[26] E="Total late neonatal mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I26; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6949.467251, J=4718.894707, K=5328.858472, L=10893.45506, M=3633.856099, N=5221.114399, O=3885.4177, P=6808.063876, Q=7653.323267, AG=3275.622234, AH=5935.057826, AI=819.2103542, AJ=7103.605519
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R26; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=961.7471079, S=229.1202135, T=566.9277211, U=1900.406123, V=557.1714584, W=574.2221148, X=383.4652698, Y=185.3151303, Z=845.1846992, AA=256.7525313, AB=962.4266505, AC=1522.781504, AD=328.0110029, AE=460.3396178, AF=2484.410708
[27] E="Total post-neonatal mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="All causes",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=30592.14891, J=19245.01042, K=12225.34139, L=50492.30638, M=11984.04726, N=15329.81801, O=15450.8777, P=28412.93493, Q=30362.1489, AG=17133.41458, AH=27388.4432, AI=3686.52231, AJ=25133.87915
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="All causes",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3814.759117, S=899.2507422, T=1977.83322, U=7596.611931, V=2133.298156, W=2185.101705, X=1406.128139, Y=688.1729607, Z=2904.058815, AA=901.7446937, AB=3747.540591, AC=5457.207151, AD=1063.922078, AE=1846.545736, AF=9773.849826
[29] C="Estimated mortalities per year among the VAS-eligible population"
[30] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" | F="%" | G="input" | M:AJ="-" | AL="GW's analysis of the age breakdown of mortalities under age 1"
    H  entered values: H=0.53  fmt 0%
[32] C="All-cause mortality rate among the VAS-eligible population"
[33] E="All-cause mortality rate among people under age 5" [note] | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$T$4:$T$1203,'GBD estimates'!$N$4:$N$1203=I$2,'GBD estimates'!$Q$4:$Q$1203="All causes",'GBD estimates'!$P$4:$P$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2442.031714, J=1522.066664, K=1615.568992, L=1236.060618, M=2118.423217, N=831.4269669, O=1222.490103, P=2697.678735, Q=2477.232682, AG=1141.694553, AH=2567.767314, AI=1346.401636, AJ=1293.450656
    R:AF  =FILTER('GBD estimates'!$AS$4:$AS$1203,'GBD estimates'!$AN$4:$AN$1203=R$3,'GBD estimates'!$AK$4:$AK$1203="All causes",'GBD estimates'!$AM$4:$AM$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R33; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=2457.694788, S=1223.997163, T=1006.968781, U=1771.778908, V=1546.205875, W=1814.277484, X=1286.059774, Y=1405.186606, Z=1006.944899, AA=1097.602879, AB=1763.388791, AC=1354.029628, AD=929.9922997, AE=1560.88469, AF=2711.975471
[34] E="Estimated proportion of people under age 5 who are 6-59-month-olds" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =54/59   <- as written in I34  fmt 0%
        values: I=0.9152542373, J=0.9152542373, K=0.9152542373, L=0.9152542373, M=0.9152542373, N=0.9152542373, O=0.9152542373, P=0.9152542373, Q=0.9152542373, R=0.9152542373, S=0.9152542373, T=0.9152542373, U=0.9152542373, V=0.9152542373, W=0.9152542373, X=0.9152542373, Y=0.9152542373, Z=0.9152542373, AA=0.9152542373, AB=0.9152542373, AC=0.9152542373, AD=0.9152542373, AE=0.9152542373, AF=0.9152542373, AG=0.9152542373, AH=0.9152542373, AI=0.9152542373, AJ=0.9152542373
[36] C="All-cause mortality rate among the VAS-eligible population in the absence of VAS"
[37] E="Adjustment for differences between the national mortality rate and mortality rates in the subnational areas targeted for VAS" | F="%" | G="input" | H:I="-" | K:N="-" | P:AJ="-" | AL="GW analysis" | AM="GW's analysis of subnational mortality rates for VAS"
    J,O  entered values: J=-0.1408628, O=0.17  fmt 0%
[39] A="External validity"
[41] C="Vitamin A deficiency prevalence in Nigeria according to the latest national survey"
[42] E="Vitamin A deficiency prevalence in Nigeria according to the latest national survey" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Maziya-Dixon et al. 2006"
    R:AF  entered values: R=0.295, S=0.295, T=0.295, U=0.295, V=0.295, W=0.295, X=0.295, Y=0.295, Z=0.295, AA=0.295, AB=0.295, AC=0.295, AD=0.295, AE=0.295, AF=0.295  fmt 0%
[43] E="Year of latest national vitamin A deficiency survey in Nigeria" [note] | F="year" | G="input" | H:Q="-" | R:AF="2001" | AG:AJ="-" | AL="Maziya-Dixon et al. 2006"
[45] C="National data on health proxies for vitamin A deficiency according to DHS surveys" [note]
[46] E="National proportion of people under age 5 who were experiencing stunting in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
    R:AF  entered values: R=0.383, S=0.383, T=0.383, U=0.383, V=0.383, W=0.383, X=0.383, Y=0.383, Z=0.383, AA=0.383, AB=0.383, AC=0.383, AD=0.383, AE=0.383, AF=0.383  fmt 0%
[47] E="National proportion of people under age 5 who were experiencing wasting in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
    R:AF  entered values: R=0.092, S=0.092, T=0.092, U=0.092, V=0.092, W=0.092, X=0.092, Y=0.092, Z=0.092, AA=0.092, AB=0.092, AC=0.092, AD=0.092, AE=0.092, AF=0.092  fmt 0%
[48] E="National proportion of people under age 5 who were experiencing stunting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368  fmt 0%
[49] E="National proportion of people under age 5 who were experiencing wasting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068  fmt 0%
[50] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679  fmt 0%
[52] C="National data on economic proxies for vitamin A deficiency according to the World Bank" [note]
[53] E="National proportion of the population below the international poverty line in 2003" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="World Bank Open Data"
    R:AF  entered values: R=0.559, S=0.559, T=0.559, U=0.559, V=0.559, W=0.559, X=0.559, Y=0.559, Z=0.559, AA=0.559, AB=0.559, AC=0.559, AD=0.559, AE=0.559, AF=0.559  fmt 0%
[54] E="National proportion of the population below the international poverty line in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="World Bank Open Data"
    R:AF  entered values: R=0.391, S=0.391, T=0.391, U=0.391, V=0.391, W=0.391, X=0.391, Y=0.391, Z=0.391, AA=0.391, AB=0.391, AC=0.391, AD=0.391, AE=0.391, AF=0.391  fmt 0%
[56] C="National data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[57] E="National proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria NBS 2019 Poverty and Equality Report"
    R:AF  entered values: R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009  fmt 0%
[59] C="Change in proxies for vitamin A deficiency over time" [note]
[60] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H60  fmt 0%
        values: H=0.3333333333
[61] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H61  fmt 0%
        values: H=0.3333333333
[62] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =1/3   <- as written in H62  fmt 0%
        values: H=0.3333333333
[64] C="Approximated change in vitamin A deficiency prevalence over time"
[65] E="Year of early data points for vitamin A defiency proxies" | F="year" | G="input" | H:Q="-" | R:AF="2003" | AG:AJ="-" | AL="Nigeria DHS 2003 Final Report"
[66] E="Year of late data points for vitamin A defiency proxies" | F="year" | G="input" | H:Q="-" | R:AF="2018" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
[67] E="Expected year of the grantee's VAS campaign" | F="year" | G="input" | H="-" | I:L="2022" | M="-" | N:P="2022" | Q="-" | R:AJ="2022" | AL="Helen Keller International"
[69] C="State-level data on health proxies for vitamin A deficiency according to DHS surveys"
[70] E="State-level proportion of people under age 5 who were experiencing stunting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.397, S=0.196, T=0.14, U=0.208, V=0.237, W=0.252, X=0.16, Y=0.221, Z=0.176, AA=0.2, AB=0.314, AC=0.266, AD=0.237, AE=0.168, AF=0.419  fmt 0%
[71] E="State-level proportion of people under age 5 who were experiencing wasting in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.042, S=0.042, T=0.023, U=0.08, V=0.02, W=0.045, X=0.033, Y=0.033, Z=0.069, AA=0.039, AB=0.056, AC=0.057, AD=0.045, AE=0.064, AF=0.053  fmt 0%
[72] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria DHS 2018 Final Report"
    R:AF  entered values: R=0.56, S=0.747, T=0.752, U=0.62, V=0.698, W=0.793, X=0.659, Y=0.719, Z=0.592, AA=0.636, AB=0.679, AC=0.595, AD=0.576, AE=0.789, AF=0.709  fmt 0%
[74] C="State-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[75] E="State-level proportion of the population below Nigeria's poverty line in 2019" [note] | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="Nigeria NBS 2019 Poverty and Equality Report"
    R:AF  entered values: R=0.754, S=0.268, T=0.148, U=0.329, V=0.06, W=0.798, X=0.12, Y=0.28, Z=0.289, AA=0.285, AB=0.573, AC=0.093, AD=0.085, AE=0.239, AF=0.877  fmt 0%
[77] C="Adjustment for variation in vitamin A deficiency prevalence across states"
[78] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R78  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[79] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R79  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[80] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R80  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[81] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input" | H:Q="-" | AG:AJ="-" | AL="GW guesstimate"
    R:AF  =1/4   <- as written in R81  fmt 0%
        values: R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25
[83] C="Vitamin A deficiency prevalence for countries other than Nigeria"
[84] E="Vitamin A deficiency prevalence found in most recent survey of people under age 5" [note] | F="%" | G="input" | H="-" | M="-" | Q:AG="-" | AI:AJ="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
    I:L,N:P,AH  entered values: I=0.245, J=0.35, K=0.24, L=0.61, N=0.09, O=0.42, P=0.771, AH=0.28  fmt 0%
[85] E="Year of most recent vitamin A deficiency survey of people under age 5" | F="year" | G="input" | H="-" | I="2010" | J="2009" | K="2007" | L="1999" | M="-" | N="2011" | O="2000" | P="1997" | Q:AG="-" | AH="2008" | AI:AJ="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
[86] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2017" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GBD 2017"
    I:Q,AG:AJ  entered values: I=0.3068667, J=0.3083889, K=0.3005, L=0.328, M=0.2774778, N=0.3636778, O=0.2654, P=0.3055222, Q=0.3227778, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924  fmt 0%
[88] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[89] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GW analysis" | AM="GW's analysis of recent vitamin A deficiency surveys"
    I:Q,AG:AJ  entered values: I=0.25, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.5, P=0.25, Q=0, AG=0, AH=0.25, AI=0, AJ=0  fmt 0%
[90] E="Weight assigned to vitamin A deficiency rates from GBD 2017" [note] | F="%" | G="input" | H="-" | R:AF="-" | AL="GW analysis"
    I:Q  =1-I89   <- as written in I90  fmt 0%
        values: I=0.75, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.5, P=0.75, Q=1
    AG:AJ  entered values: AG=1, AH=0.75, AI=1, AJ=1  fmt 0%
[92] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[93] E="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's VAS supplementary analysis (2024), Imdad 2017 VAD prevalence estimates"
    H  entered values: H=0.5891852  fmt 0%
[95] C="Measles mortalities per year among people under five"
[96] E="Measles mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I96; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2083.452176, J=1942.618027, K=188.8174766, L=3123.420902, M=995.7713051, N=369.2190891, O=1935.712929, P=2443.818724, Q=9653.753707, AG=931.9152524, AH=2382.051646, AI=48.89229568, AJ=3759.250822
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R96; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=73.24455414, S=5.309874607, T=17.85969748, U=125.4070902, V=18.72352073, W=25.16038522, X=11.55855753, Y=4.157590193, Z=15.49645298, AA=12.10947664, AB=50.87708862, AC=55.7358234, AD=6.787061154, AE=9.668580475, AF=168.8162065
[97] E="Early neonatal measles mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I97; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=213.1905408, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R97; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[98] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I98; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=43.47452123, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R98; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[99] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Measles",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I99; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=615.9703476, J=528.3430129, K=51.67506087, L=940.0679784, M=252.3160467, N=111.3914527, O=606.3633556, P=674.5752946, Q=2535.959019, AG=258.3427183, AH=624.7785238, AI=12.52153691, AJ=1053.356701
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Measles",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R99; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=13.73704183, S=1.406138079, T=4.423358327, U=27.96352296, V=3.76375812, W=5.388017886, X=2.585096967, Y=0.8928297742, Z=4.272886535, AA=2.477968916, AB=10.62345897, AC=13.68694176, AD=1.659767365, AE=2.107528809, AF=32.08340466
[101] C="Diarrheal disease mortalities per year among people under five"
[102] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I102; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=9151.731106, J=13471.72799, K=3977.855075, L=18979.54673, M=2792.805045, N=7847.490696, O=10970.43312, P=6474.097551, Q=22975.32483, AG=7087.81383, AH=25058.80896, AI=4191.828969, AJ=4492.678036
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R102; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=1792.518985, S=235.8614688, T=527.3843021, U=2598.681099, V=932.7184668, W=863.7292974, X=531.9093041, Y=261.3046733, Z=684.6036095, AA=358.9317813, AB=1488.494934, AC=1961.576696, AD=331.6713724, AE=698.5771604, AF=4971.836451
[103] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I103; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=138.9292767, J=290.1973452, K=108.5208194, L=725.0958856, M=61.52402053, N=637.9846233, O=315.1634272, P=196.5409199, Q=284.0441729, AG=127.5268529, AH=584.7971654, AI=141.5992773, AJ=149.9941463
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R103; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=27.40055133, S=11.54580852, T=24.09495771, U=56.43793913, V=22.96305318, W=19.58391461, X=17.45744143, Y=8.35399898, Z=38.53956214, AA=11.53787961, AB=32.05425906, AC=58.34086374, AD=17.17300355, AE=20.83510073, AF=70.61424279
[104] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I104; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=420.1399361, J=626.5421438, K=245.0759705, L=1156.690402, M=145.2444333, N=865.1332422, O=772.3839288, P=337.493752, Q=846.965731, AG=245.947013, AH=1175.762003, AI=203.8362527, AJ=257.4193881
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R104; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=66.87657355, S=14.23559134, T=32.27285513, U=116.4531636, V=43.09390723, W=38.95461712, X=26.97215714, Y=12.47435059, Z=45.10719646, AA=17.78068877, AB=67.02773261, AC=98.09492995, AD=20.56695412, AE=33.96682009, AF=182.2070996
[105] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Diarrheal diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I105; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4166.392215, J=6046.204418, K=1429.618315, L=10035.0135, M=1141.932824, N=3915.73998, O=5187.831972, P=2834.217454, Q=8339.273184, AG=3774.418903, AH=10890.02466, AI=1665.837634, AJ=2144.982486
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Diarrheal diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R105; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=864.7450087, S=139.4161985, T=315.2501924, U=1457.282354, V=491.3626913, W=459.6910012, X=295.2342368, Y=136.2337778, Z=426.6946491, AA=190.850842, AB=796.09716, AC=1165.234307, AD=189.1959992, AE=381.2421014, AF=2509.647553
[107] C="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[108] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I108; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=78851.1003, J=55800.17046, K=57297.85472, L=146985.756, M=38803.1646, N=47856.04109, O=42879.61451, P=94761.37082, Q=106319.1525, AG=49719.73799, AH=76345.82075, AI=13360.25023, AJ=79959.29327
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R108; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=12131.5791, S=3191.557343, T=7142.110275, U=23702.07949, V=6913.635617, W=6993.988801, X=4812.805935, Y=2368.286167, Z=10489.90213, AA=3246.562606, AB=11638.50733, AC=18287.14449, AD=4113.554881, AE=6066.608993, AF=29686.59996
[109] E="Early neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I109; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=17929.3449, J=15658.22488, K=23250.27761, L=47864.25272, M=10088.26102, N=18877.20305, O=14513.51656, P=29206.62819, Q=21199.59032, AG=18925.60143, AH=18123.89347, AI=4718.378935, AJ=31086.85527
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R109; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3535.385867, S=1223.261877, T=3189.001908, U=8320.314551, V=2568.288103, W=2433.354076, X=1971.471576, Y=897.8366006, Z=4660.979503, AA=1368.3101, AB=4091.97616, AC=7540.901279, AD=1899.627952, AE=2126.167861, AF=8648.943249
[110] E="Late neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I110; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5905.479894, J=4182.320652, K=4753.388392, L=9506.047935, M=3198.653959, N=4696.948493, O=3458.453559, P=6125.073722, Q=6872.931093, AG=2795.793939, AH=5382.394896, AI=736.6961144, AJ=6358.738547
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R110; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=848.9223243, S=207.8687477, T=509.2620502, U=1672.997698, V=492.2771106, W=508.7455817, X=340.4576432, Y=166.8130442, Z=773.7757722, AA=226.9085233, AB=840.6320517, AC=1358.278824, AD=297.0060283, AE=414.2474273, AF=2181.283881
[111] E="Post-neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I111; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=24032.13734, J=16398.31882, K=10424.87457, L=44514.11916, M=10131.7027, N=13397.36514, O=13528.25622, P=23752.01117, Q=26673.13569, AG=14268.30019, AH=24356.01256, AI=3250.455847, AJ=21122.08707
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Communicable, maternal, neonatal, and nutritional diseases",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R111; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3201.40251, S=811.9118308, T=1731.97017, U=6376.165976, V=1799.650355, W=1849.39778, X=1202.263105, Y=599.6632835, Z=2617.713561, AA=767.0200692, AB=3116.060354, AC=4685.581409, AD=939.8690807, AE=1620.889213, AF=8194.253746
[113] C="Maternal and neonatal disease mortalities per year among people under five"
[114] E="Maternal and neonatal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I114; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=19280.88532, J=15687.77267, K=23029.54205, L=42976.46898, M=10932.30342, N=18316.72304, O=12503.65652, P=32005.72789, Q=22545.62864, AG=18188.84425, AH=17347.00226, AI=4517.930813, AJ=30954.60232
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R114; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=3362.015582, S=1038.480657, T=2861.377272, U=7866.124946, V=2316.256909, W=2261.482853, X=1748.086437, Y=800.3554528, Z=4131.503659, AA=1209.444206, AB=3849.674858, AC=6997.868826, AD=1641.275026, AE=1884.805775, AF=8412.074946
[115] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I115; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=15502.6788, J=13371.45288, K=20270.83575, L=39188.56776, M=8793.836189, N=15618.10382, O=10818.30135, P=26429.7996, Q=18489.44217, AG=16249.79464, AH=14735.82198, AI=4133.021645, AJ=26328.24175
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)")   <- Google-only formula recovered from the export wrapper, as in R115; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=2948.295794, S=975.2040703, T=2662.141716, U=7017.417331, V=2098.355926, W=2033.510476, X=1609.344906, Y=738.4436004, Z=3883.983124, AA=1116.024653, AB=3435.724413, AC=6392.322875, AD=1541.522823, AE=1729.804881, AF=7301.674866
[116] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I116; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2871.548327, J=1993.632276, K=2448.882897, L=2774.750799, M=1682.633262, N=2147.990078, O=1190.442477, P=3900.950649, Q=3507.607149, AG=1368.346182, AH=2253.178095, AI=318.3604065, AJ=3460.287761
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in R116; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=382.1643007, S=59.37587154, T=185.4924038, U=782.5246299, V=201.4449966, W=211.9590836, X=128.6627436, Y=57.53671422, Z=231.9343086, AA=86.7536971, AB=383.3115867, AC=566.2539728, AD=92.99284229, AE=144.3570176, AF=1030.86687
[117] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Maternal and neonatal disorders",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I117; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=795.514825, J=274.2068971, K=241.1186002, L=914.4215202, M=382.6165192, N=503.5382165, O=438.4947609, P=1466.084547, Q=421.2773139, AG=517.050853, AH=297.4094461, AI=54.21432658, AJ=1067.196919
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Maternal and neonatal disorders",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R117; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=23.93739897, S=3.470194986, T=12.40965662, U=56.5762361, V=13.55421143, W=13.08172858, X=8.62938334, Y=3.668498765, Z=14.27049462, AA=5.609303214, AB=25.34467223, AC=34.276653, AD=6.023461456, AE=8.99197252, AF=60.96617863
[119] C="Nutritional deficiency mortalities per year among people under five"
[120] E="Nutritional deficiency mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="<5 years")   <- Google-only formula recovered from the export wrapper, as in I120; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=3240.766172, J=511.8589187, K=405.2707627, L=3209.696883, M=1366.196343, N=2228.863407, O=2713.235172, P=12360.99778, Q=2170.903038, AG=1856.458748, AH=1797.586184, AI=94.18087009, AJ=2544.791322
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="Under 5")   <- Google-only formula recovered from the export wrapper, as in R120; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=93.41445483, S=7.981324951, T=22.19935276, U=137.2677538, V=42.083102, W=41.36376613, X=22.16163252, Y=10.94014326, Z=26.03646214, AA=14.90612651, AB=76.47365451, AC=81.16861838, AD=12.07559408, AE=27.24434138, AF=217.9004706
[121] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I121; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =IFERROR(FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="0 to 6 days (early neonatal)"),"-")   <- Google-only formula recovered from the export wrapper, as in R121; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-
[122] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I122; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, AG=0, AH=0, AI=0, AJ=0
    R:AF  =IFERROR(FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="7 to 27 days (late neonatal)"),"-")   <- Google-only formula recovered from the export wrapper, as in R122; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-
[123] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:Q,AG:AJ  =FILTER('GBD estimates'!$I$4:$I$1203,'GBD estimates'!$C$4:$C$1203=I$2,'GBD estimates'!$F$4:$F$1203="Nutritional deficiencies",'GBD estimates'!$E$4:$E$1203="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I123; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1314.619861, J=227.6493195, K=142.2047, L=1750.771129, M=474.3186015, N=1018.345263, O=1197.536301, P=3615.922396, Q=666.9676364, AG=905.6977597, AH=756.7462721, AI=35.94181968, AJ=1087.170306
    R:AF  =FILTER('GBD estimates'!$AF$4:$AF$1203,'GBD estimates'!$AA$4:$AA$1203=R$3,'GBD estimates'!$X$4:$X$1203="Nutritional deficiencies",'GBD estimates'!$Z$4:$Z$1203="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in R123; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=45.85553736, S=5.57284467, T=15.29420849, U=83.94278256, V=23.99536706, W=23.76993056, X=13.79276453, Y=6.504526225, Z=18.98935739, AA=8.749991978, AB=44.7369121, AC=52.91201047, AD=8.016956106, AE=16.93959217, AF=108.4879973
[125] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017"
[126] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of baseline mortality for Imdad et al. 2017"
    H  entered values: H=0.3367407  fmt 0%
[127] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of baseline mortality for Imdad et al. 2017"
    H  entered values: H=0.7512944  fmt 0%
[129] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[130] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.8  fmt 0%
[131] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of disease-specific mortality effects of VAS"
    H  entered values: H=0.2  fmt 0%
[133] C="Final external validity adjustment"
[134] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.25  fmt 0%
[136] A="Outputs"
[138] C="Total children covered"
[139] E="Baseline proportion of people under age 5 who receive VAS from non-campaign sources" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.44, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25  fmt 0%
[141] A="Outcomes"
[143] C="Mortality reduction among people under age 5"
[144] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in the Imdad et al. 2017 meta-analysis" [note] | F="%" | G="input" | I:AJ="-" | AL="Imdad et al. 2017" [note]
    H  entered values: H=0.24  fmt 0%
[145] E="Proportion of participating children that received VAS in the trials from the Imdad et al. 2017 meta-analysis" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of coverage estimates from RCTs of VAS from Imdad et al. 2017"
    H  entered values: H=0.8729567  fmt 0%
[146] E="Internal validity adjustment" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.25  fmt 0%
[147] E="Proportion of people under age 5 represented in GBD 2019 disease burden estimates who received VAS" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GW's analysis of baseline VAS coverage"
    I:AJ  entered values: I=0.401, J=0.518, K=0.468, L=0.541, M=0.448, N=0.608, O=0.409, P=0.589, Q=0.5, R=0.47, S=0.47, T=0.47, U=0.47, V=0.47, W=0.47, X=0.47, Y=0.47, Z=0.47, AA=0.47, AB=0.47, AC=0.47, AD=0.47, AE=0.47, AF=0.47, AG=0.323, AH=0.474, AI=0.568, AJ=0.538  fmt 0%
[149] C="Long-term income increases for people under age 15"
[150] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | F="#" | G="input" | I:AJ="-" | AL="GW's SMC CEA" [note]
    H  entered values: H=0.30647  fmt 0.00
[151] E="Adjustment for income increases generated by VAS compared to SMC" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[153] A="Value of outcomes"
[155] C="Value of outcomes"
[156] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=118.73259  fmt 0
[157] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[158] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  =H157/ln(2)   <- as written in H158  fmt 0.0
        values: H=1.442695041
[160] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[162] C="Cost-effectiveness benchmark"
[163] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[165] A="Adjustments"
[167] C="Supplemental grantee-level adjustments" [note]
[168] D="Risk of wastage"
[169] E="Double treatment" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[170] E="Ineffective goods" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[171] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[172] D="Quality of monitoring and evaluation"
[173] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=-0.15, J=-0.15, K=-0.15, L=-0.15, M=-0.15, N=-0.15, O=-0.15, P=-0.15, Q=-0.15, R=-0.15, S=-0.15, T=-0.15, U=-0.15, V=-0.15, W=-0.15, X=-0.15, Y=-0.15, Z=-0.15, AA=-0.15, AB=-0.15, AC=-0.15, AD=-0.15, AE=-0.15, AF=-0.15, AG=-0.15, AH=-0.15, AI=-0.15, AJ=-0.15  fmt 0%
[174] E="False monitoring results" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02  fmt 0%
[175] D="Confidence in funds being used for intended purpose"
[176] E="Change of priorities" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05  fmt 0%
[177] E="Non-funding bottlenecks" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[178] E="Within-org fungibility" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02  fmt 0%
[180] C="Supplemental intervention-level adjustments" [note]
[181] E="Short-term consequences of reduced infectious disease morbidity" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[182] E="Short-term anemia effects" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[183] E="Investment of income increases" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.03  fmt 0%
[184] E="Vision benefits" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[185] E="Benefits from other programs supported by our funding (e.g. deworming, immunizations)" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.18  fmt 0%
[186] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[187] E="Interaction between VAS and vaccines" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.015  fmt 0%
[188] E="Marginal funding going to lower priority areas" | F="%" | G="input" | H="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[190] A="Leverage and funging adjustment"
[192] C="Probability of scenarios in the absence of philanthropic funding"
[193] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1  fmt 0%
[194] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3  fmt 0%
[195] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AF  =1-SUM(I193:I194)   <- as written in I195  fmt 0%
        values: I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75, Z=0.75, AA=0.75, AB=0.75, AC=0.75, AD=0.75, AE=0.75, AF=0.75
    AG:AJ  entered values: AG=0.6, AH=0.5, AI=0.6, AJ=0.6  fmt 0%
[197] C="Proportion of the program that would still occur in each scenario"
[198] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=1  fmt 0%
[199] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=1  fmt 0%
[200] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input" | I:AJ="-" | AL="GW analysis"
    H  entered values: H=0  fmt 0%
[202] C="Counterfactual value of spending from non-philanthropic actors"
[203] E="Counterfactual value per dollar spent by domestic governments on VAS programs" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[204] E="Counterfactual value per dollar spent by Nutrition International" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0056391  fmt 0.000
[205] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns" [note] | F="UoV" | G="input" | H="-" | AL="GW analysis" | AM="GW's analysis of the counterfactual value of other actors' spending"
    I:M,O,AG:AJ  entered values: I=0.01231, J=0.01231, K=0.01231, L=0.01231, M=0.01231, O=0.01231, AG=0.01231, AH=0.01231, AI=0.01231, AJ=0.0056391  fmt 0.000
    N,P:AF  =$H204   <- as written in N205  fmt 0.000
        values: N=0.0056391, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391
```
