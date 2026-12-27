# ORS Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AU="Nigeria"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohort 32" | AN="Ogun" | AO="Ondo" | AP="Osun" | AQ="Oyo" | AR="Plateau" | AS="Rivers" | AT="Taraba" | AU="Yobe" | AW="Source" | AX="GW analysis and discussion"
[4] E="ORS cost-effectiveness estimate (pulled from "ORS Main CEA" for visibility)" | F="xcash" | G="calc" | H="-"
    I:AU  ='ORS Main CEA'!I4   <- as written in I4  fmt #,##0.0
        values: I=35.81393208, J=26.9854396, K=30.91107099, L=19.57880198, M=27.20004643, N=29.91864865, O=33.7783265, P=42.18018559, Q=45.19786652, R=5.706318436, S=14.35262588, T=4.759882899, U=3.634821661, V=14.17155845, W=18.23769929, X=13.30301341, Y=8.289601027, Z=7.978826509, AA=2.783920541, AB=3.300003972, AC=5.731592742, AD=3.942402039, AE=2.243882764, AF=3.180779435, AG=14.49220652, AH=4.509915992, AI=3.493813111, AJ=4.407452898, AK=9.820790717, AL=11.22099622, AM=11.22099622, AN=7.725615411, AO=4.795247555, AP=3.298212424, AQ=3.446197863, AR=11.3449638, AS=6.120713162, AT=27.42691028, AU=14.08344717
[5] A="Enrolled Population"
[7] C="Total children enrolled"
[8] E="Total children enrolled in the program over 3 years" [note] | F="#" | G="input" | R:AK="-" | AM:AS="-" | AW="New Incentives, Summary of Funding Gap Estimates (unpublished)."
    I:M  entered values: I=820620, J=439992, K=701892, L=254916, M=1669176  fmt #,##0
    N  =701892+108252   <- as written in N8  (pattern 1 of 7 in this row)  fmt #,##0
        values: N=810144
    O  =387612+38412   <- as written in O8  (pattern 2 of 7 in this row)  fmt #,##0
        values: O=426024
    P  =167616+80316   <- as written in P8  (pattern 3 of 7 in this row)  fmt #,##0
        values: P=247932
    Q  =167616+41904   <- as written in Q8  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=209520
    AL  =467520   <- as written in AL8  (pattern 5 of 7 in this row)  fmt #,##0
        values: AL=467520
    AT  =310788   <- as written in AT8  (pattern 6 of 7 in this row)  fmt #,##0
        values: AT=310788
    AU  =268824   <- as written in AU8  (pattern 7 of 7 in this row)  fmt #,##0
        values: AU=268824
[10] A="Costs"
[12] C="Cost of ORS"
[13] E="ORS+Zinc Co-Pack (2x 20.5g ORS sachets + 10 x 20mg Zinc tabs), plus procurement/delivery costs" | F="$" | G="input" | I:AU="-" | AW="New Incentives, Costing Review of ORS, Zinc, and Paracetamol, 2024 (unpublished)."
    H  entered values: H=0.33  fmt "$"#,##0.00
[14] E="Number of ORS+Zinc Co-packs distributed per child enrolled" | F="#" | G="input" | I:AU="-"
    H  entered values: H=3  fmt #,##0.0
[15] E="Adjustment for additional costs" | F="%" | G="input" | I:AU="-"
    H  entered values: H=0.2  fmt 0%
[17] A="ORS Effectiveness"
[19] C="ORS Effectiveness"
[20] E="Estimated diarrhea mortality reduction from using ORS" | F="%" | G="input" | I:AU="-" | AW="CHAI ORS/Zinc CEA - public version"
    H  entered values: H=0.93  fmt 0%
[21] E="Internal validity adjustment (mortality reduction)" | F="%" | G="input" | I:AU="-" | AW="CHAI ORS/Zinc CEA - public version"
    H  entered values: H=-0.2  fmt 0%
[22] E="External validity adjustment (mortality reduction)" | F="%" | G="input" | I:AU="-" | AW="CHAI ORS/Zinc CEA - public version"
    H  entered values: H=-0.2  fmt 0%
[24] A="Baseline ORS coverage"
[27] C="Baseline ORS usage found in 2021 MICS coverage surveys"
[28] E="Percentage of children aged 0-59 months with diarrhoea in the last two weeks who received any ORS (zonal average)" | F="%" | G="input" | H="-" | AW="Nigeria MICS report, 2021" [note]
    I:K,M:AL,AN:AU  =IFERROR(FILTER('MICS2021 ORS'!$I:$I,'MICS2021 ORS'!$A:$A=I$3)%,"-")   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.488, J=0.488, K=0.406, M=0.406, N=0.406, O=0.406, P=0.406, Q=0.406, R=0.657, S=0.488, T=0.494, U=0.657, V=0.494, W=0.519, X=0.488, Y=0.494, Z=0.494, AA=0.657, AB=0.494, AC=0.483, AD=0.657, AE=0.519, AF=0.657, AG=0.406, AH=0.519, AI=0.519, AJ=0.483, AK=0.519, AL=0.519, AN=0.483, AO=0.483, AP=0.483, AQ=0.483, AR=0.519, AS=0.494, AT=0.488, AU=0.488
    L  =IFERROR(FILTER('MICS2021 ORS'!$I:$I,'MICS2021 ORS'!$A:$A="Kaduna")%,"-")   <- Google-only formula recovered from the export wrapper, as in L28; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.406
    AM  =IFERROR(FILTER('MICS2021 ORS'!$I:$I,'MICS2021 ORS'!$A:$A="Niger")%,"-")   <- Google-only formula recovered from the export wrapper, as in AM28; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AM=0.519
[29] E="Percentage of children aged 0-59 months with diarrhoea in the last two weeks who received any ORS (state-level)" | F="%" | G="input" | AW="Nigeria MICS report, 2021" [note]
    H  entered values: H=0.457  fmt 0%
    I:K,M:AL,AN:AU  =IFERROR(FILTER('MICS2021 ORS'!$D:$D,'MICS2021 ORS'!$A:$A=I$3)%,"-")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.456, J=0.437, K=0.417, M=0.424, N=0.342, O=0.384, P=0.353, Q=0.529, R=0.817, S=0.711, T=0.574, U=-, V=0.292, W=0.433, X=0.461, Y=0.292, Z=0.424, AA=0.989, AB=0.737, AC=-, AD=0.543, AE=0.949, AF=-, AG=0.501, AH=-, AI=0.618, AJ=-, AK=0.412, AL=0.641, AN=0.253, AO=-, AP=0.583, AQ=-, AR=0.326, AS=-, AT=0.411, AU=0.531
    L  =FILTER('MICS2021 ORS'!$D:$D,'MICS2021 ORS'!$A:$A="Kaduna")%   <- Google-only formula recovered from the export wrapper, as in L29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.501
    AM  =IFERROR(FILTER('MICS2021 ORS'!$D:$D,'MICS2021 ORS'!$A:$A="Niger")%,"-")   <- Google-only formula recovered from the export wrapper, as in AM29; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AM=0.641
[30] E="Percentage of children age 0-11 months with diarrhoea in the last two weeks who received any ORS (overall)" | F="%" | G="input" | I:K="-" | AW="Nigeria MICS report, 2021" [note]
    H  entered values: H=0.416  fmt 0%
[32] C="Self-report adjustments for MICS surveys"
[33] E="Adjustment for self-report bias from 2021 MICS coverage surveys" [note] | F="%" | G="input" | H:AU="-" | AW="GW analysis" | AX="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
[35] C="Estimated change in counterfactual ORS/Z coverage over time"
[36] E="Estimated change per year in the proportion of children that would receive ORS/Z, in the absence of New Incentives" [note] | F="%" | G="input" | H:AU="-" | AW="GW guesstimate"
[38] A="Disease burden"
[40] C="Diarrheal disease"
[41] E="Probability that a person will die of diarrheal disease before reaching age 5" | F="%" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$AL$3:$AL$1371,'GBD estimates_ORS'!$AG$3:$AG$1371=I$3,'GBD estimates_ORS'!$AJ$3:$AJ$1371="Diarrheal diseases",'GBD estimates_ORS'!$AI$3:$AI$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I41; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.028953826, J=0.019935049, K=0.023778119, M=0.019142781, N=0.020195653, O=0.022145719, P=0.03220683, Q=0.038689546, R=0.008317334, S=0.017929219, T=0.003771386, U=0.003005545, V=0.008466792, W=0.011690826, X=0.009844375, Y=0.004539302, Z=0.00495511, AA=0.007927072, AB=0.004365989, AC=0.004120486, AD=0.00271251, AE=0.004333639, AF=0.002607964, AG=0.01066086, AH=0.003592045, AI=0.002748778, AJ=0.002528933, AK=0.006564346, AL=0.011935639, AN=0.00391545, AO=0.004007555, AP=0.002237864, AQ=0.002368033, AR=0.005945687, AS=0.004619085, AT=0.019506681, AU=0.014523595
    L  =AG41   <- as written in L41  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.01066086
    AM  =AL41   <- as written in AM41  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.011935639
[42] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BH$3:$BH$1713,'GBD estimates_ORS'!$BA$3:$BA$1713=I$3,'GBD estimates_ORS'!$BB$3:$BB$1713="Diarrheal diseases",'GBD estimates_ORS'!$BD$3:$BD$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I42; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=8284.409952, J=2640.339554, K=5560.070956, M=13242.14664, N=8617.388016, O=4482.685739, P=9779.802062, Q=6371.181551, R=1158.951025, S=2039.447727, T=226.7086025, U=568.4169959, V=184.6330508, W=3569.77128, X=1648.8014, Y=288.6730333, Z=595.7234079, AA=828.3284596, AB=443.4822393, AC=187.053837, AD=342.7345588, AE=805.0707054, AF=805.4659353, AG=4192.868343, AH=301.2737867, AI=252.0689133, AJ=338.9915872, AK=1286.590325, AL=5074.362776, AN=1353.408118, AO=394.033726, AP=253.304712, AQ=375.5448951, AR=2313.872491, AS=446.675248, AT=5842.760068, AU=2495.721895
    L  =AG42   <- as written in L42  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=4192.868343
    AM  =AL42   <- as written in AM42  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=5074.362776
[43] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA=I$3,'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I43; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=186.6601729, J=55.6352953, K=97.71658596, M=280.5732459, N=170.9802828, O=120.5220324, P=194.8961882, Q=88.41418118, R=26.36533527, S=38.59544484, T=7.802556959, U=17.98321769, V=4.36841713, W=104.8980371, X=45.61202369, Y=7.940290724, Z=18.73477951, AA=27.87589643, AB=12.3771459, AC=6.997506342, AD=11.9632909, AE=27.78061384, AF=32.80596957, AG=81.31101787, AH=10.95262137, AI=10.28972327, AJ=16.89501024, AK=39.98148502, AL=116.7900938, AN=54.05414163, AO=14.90727946, AP=12.16089506, AQ=16.02194237, AR=73.49630531, AS=14.11847333, AT=103.6475582, AU=87.2097434
    L  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Kaduna",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in L43; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=81.31101787
    AM  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Niger",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in AM43; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=116.7900938
[44] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA=I$3,'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I44; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=192.0398033, J=50.88867629, K=94.64718327, M=330.3397102, N=258.344721, O=103.1314378, P=241.8041695, Q=136.0808621, R=41.77445336, S=52.9198806, T=7.020868349, U=16.24688371, V=6.953033941, W=136.1277978, X=63.77770076, Y=7.864694379, Z=20.68238466, AA=24.91145495, AB=12.00700166, AC=5.301157227, AD=14.91823057, AE=24.13717641, AF=17.96206441, AG=98.46007408, AH=9.01224181, AI=11.69385697, AJ=16.35667984, AK=41.66667585, AL=166.9785541, AN=65.92991123, AO=12.73943317, AP=12.63519598, AQ=6.490274099, AR=90.22663128, AS=11.50997047, AT=108.768648, AU=63.8773908
    L  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Kaduna",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in L44; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=98.46007408
    AM  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Niger",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in AM44; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=166.9785541
[45] E="Post neonatal diarrheal disease mortalities per year (children between 28-364 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA=I$3,'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in I45; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=3644.320264, J=1242.554837, K=2513.916636, M=6366.741881, N=4109.563376, O=2319.33864, P=4268.877147, Q=2924.136936, R=723.746939, S=1217.180333, T=127.2569602, U=340.6728017, V=109.5316903, W=2404.995029, X=998.6377026, Y=171.1173182, Z=362.7439319, AA=539.3413898, AB=185.2863493, AC=100.2496916, AD=195.3981509, AE=502.6624657, AF=463.6661752, AG=2680.773149, AH=150.418911, AI=146.7326603, AJ=207.9934017, AK=755.6070103, AL=2959.923915, AN=794.3815585, AO=173.1987703, AP=145.3329797, AQ=195.178049, AR=1540.42804, AS=237.8964504, AT=3646.676429, AU=1209.776729
    L  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Kaduna",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in L45; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=2680.773149
    AM  =FILTER('GBD estimates_ORS'!$BH:$BH,'GBD estimates_ORS'!$BA:$BA="Niger",'GBD estimates_ORS'!$BB:$BB="Diarrheal diseases",'GBD estimates_ORS'!$BD:$BD="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in AM45; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=2959.923915
[46] E="Diarrheal disease mortalities caused by rotavirus per year among people under age 5" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BS$3:$BS$193,'GBD estimates_ORS'!$BL$3:$BL$193=I$3,'GBD estimates_ORS'!$BO$3:$BO$193="Under 5")   <- Google-only formula recovered from the export wrapper, as in I46; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=3625.84195, J=1137.834685, K=2410.60305, M=5377.093494, N=3786.844637, O=2091.245025, P=4572.028262, Q=2970.120621, R=345.3519197, S=739.4865851, T=71.41582122, U=150.2886761, V=66.14280564, W=1294.586663, X=690.0244535, Y=93.3782931, Z=177.9011811, AA=263.2212521, AB=74.54850696, AC=48.08834941, AD=99.83601953, AE=239.3896887, AF=223.1192041, AG=1273.448484, AH=102.1907455, AI=107.931083, AJ=85.10946315, AK=476.5676973, AL=2177.328018, AN=488.6068849, AO=115.2410781, AP=74.45673938, AQ=134.9534832, AR=807.2348061, AS=123.9583812, AT=2380.243036, AU=1117.05
    L  =AG46   <- as written in L46  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=1273.448484
    AM  =AL46   <- as written in AM46  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=2177.328018
[47] E="Early neonatal diarrheal disease mortalities caused by rotavirus per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BS$3:$BS$193,'GBD estimates_ORS'!$BL$3:$BL$193=I$3,'GBD estimates_ORS'!$BO$3:$BO$193="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I47; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=96.03063654, J=28.65677424, K=50.36035612, M=144.822164, N=88.0938199, O=62.04717829, P=100.3682836, Q=45.55628334, R=13.63670803, S=19.9199481, T=4.026044539, U=9.323578194, V=2.258670114, W=54.1284809, X=23.56598928, Y=4.107578218, Z=9.718463401, AA=14.37802528, AB=4.227489024, AC=3.622453428, AD=6.25564421, AE=14.38416767, AF=16.91253031, AG=30.22220588, AH=5.643334207, AI=6.095884171, AJ=8.754156649, AK=20.66530714, AL=60.25987435, AN=27.97002503, AO=7.69293674, AP=6.283501683, AQ=8.293630658, AR=37.95574115, AS=7.313247348, AT=53.52855002, AU=44.82340316
    L  =AG47   <- as written in L47  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=30.22220588
    AM  =AL47   <- as written in AM47  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=60.25987435
[48] E="Late neonatal diarrheal disease mortalities caused by rotavirus per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:J,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BS$3:$BS$193,'GBD estimates_ORS'!$BL$3:$BL$193=I$3,'GBD estimates_ORS'!$BO$3:$BO$193="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I48; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=98.96516718, J=26.23729569, M=170.2882011, N=132.9720289, O=53.28450667, P=124.715188, Q=70.13753585, R=21.61580495, S=27.37456524, T=3.634324906, U=8.425251297, V=3.594939414, W=70.28343001, X=32.90400786, Y=4.058509018, Z=10.68371767, AA=12.83494185, AB=4.108390579, AC=2.740234995, AD=7.777543056, AE=12.46753535, AF=9.218298886, AG=36.54373339, AH=4.688631751, AI=6.915606089, AJ=8.469825947, AK=21.54317609, AL=86.34534535, AN=34.02095421, AO=6.59126176, AP=6.517577825, AQ=3.348123559, AR=46.4290133, AS=5.946327088, AT=56.00350404, AU=33.0291859
    K  =FILTER('GBD estimates_ORS'!$BS$3:$BS$193,'GBD estimates_ORS'!$BL$3:$BL$193=K$3,'GBD estimates_ORS'!$BO$3:$BO$193="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in K48; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=50.36035612
    L  =AG48   <- as written in L48  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=36.54373339
    AM  =AL48   <- as written in AM48  (pattern 4 of 4 in this row)  fmt #,##0
        values: AM=86.34534535
[49] E="Post neonatal diarrheal disease mortalities cause by rotavirus per year (children between 28-364 days old)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$BS:$BS,'GBD estimates_ORS'!$BL:$BL=I$3,'GBD estimates_ORS'!$BM:$BM="Rotavirus",'GBD estimates_ORS'!$BO:$BO="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in I49; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=1698.731591, J=569.1554704, K=1168.613414, M=2755.42342, N=1912.411613, O=1142.180171, P=2118.546003, Q=1439.86721, R=216.1703913, S=457.2098462, T=40.4909403, U=89.70743959, V=40.11415175, W=878.120055, X=429.4072025, Y=56.21920056, Z=109.1749972, AA=170.6233263, AB=29.84144269, AC=25.76987416, AD=57.360163, AE=149.8086318, AF=129.3071454, AG=817.0856577, AH=52.96966266, AI=63.8495019, AJ=49.03068651, AK=286.9267459, AL=1315.541809, AN=288.8556059, AO=51.90932469, AP=41.66792899, AQ=72.89465277, AR=538.345908, AS=67.17829987, AT=1540.824337, AU=570.5930366
    L  =FILTER('GBD estimates_ORS'!$BS:$BS,'GBD estimates_ORS'!$BL:$BL="Kaduna",'GBD estimates_ORS'!$BM:$BM="Rotavirus",'GBD estimates_ORS'!$BO:$BO="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in L49; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=817.0856577
    AM  =FILTER('GBD estimates_ORS'!$BS:$BS,'GBD estimates_ORS'!$BL:$BL="Niger",'GBD estimates_ORS'!$BM:$BM="Rotavirus",'GBD estimates_ORS'!$BO:$BO="Post Neonatal")   <- Google-only formula recovered from the export wrapper, as in AM49; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=1315.541809
[50] E="Assumed ratio of diarrheal disease mortalities caused by rotavirus among people under age 5 occurring after the neonatal period but before the age of rotavirus vaccination (6 weeks) to diarrheal disease mortalities caused by rotavirus occurring in the neonatal period" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[52] D="Diarrheal disease - DALYs"
[53] E="DALYs per 100,000 under 1 children (2019)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP=I$3,'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2019)   <- Google-only formula recovered from the export wrapper, as in I53; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=126426.3389, J=111919.5685, K=126276.4121, M=110886.2214, N=113209.4236, O=125574.3451, P=149816.889, Q=189420.7551, R=33950.34492, S=110786.231, T=32988.50036, U=25185.12524, V=35512.31792, W=73576.96863, X=57043.51561, Y=39161.86518, Z=44112.59378, AA=70232.67052, AB=25469.63765, AC=32969.11097, AD=23845.75648, AE=36843.08286, AF=21860.049, AG=84693.02236, AH=27374.99214, AI=23048.91621, AJ=23933.90997, AK=52373.62039, AL=83369.50333, AN=32833.76834, AO=25724.55544, AP=20327.95754, AQ=17754.30397, AR=55068.58369, AS=38941.78847, AT=142577.1373, AU=86998.04115
    L  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP="Kaduna",'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2019)   <- Google-only formula recovered from the export wrapper, as in L53; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=84693.02236
    AM  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP="Niger",'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2019)   <- Google-only formula recovered from the export wrapper, as in AM53; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=83369.50333
[54] E="DALYs per 100,000 under 1 children (2021)" | F="#" | G="input" | H="-" | AW="GBD 2021"
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP=I$3,'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2021)   <- Google-only formula recovered from the export wrapper, as in I54; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=116605.3012, J=86159.25453, K=96580.24695, M=84076.50457, N=87925.74579, O=104050.6539, P=126253.8199, Q=159480.2201, R=50506.46566, S=102523.6416, T=21675.81154, U=17678.48483, V=50162.9071, W=76499.53745, X=59073.3537, Y=26573.3151, Z=30095.38765, AA=49290.18236, AB=17748.76247, AC=22189.43247, AD=16159.58336, AE=25483.59042, AF=14815.32572, AG=61134.92525, AH=18610.80666, AI=16193.69871, AJ=16422.62795, AK=36653.37749, AL=64706.84598, AN=23192.98807, AO=18427.04665, AP=13584.27516, AQ=12212.93922, AR=39335.84148, AS=25097.58717, AT=109032.0191, AU=67223.67128
    L  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP="Kaduna",'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2021)   <- Google-only formula recovered from the export wrapper, as in L54; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=61134.92525
    AM  =FILTER('GBD estimates_ORS'!$AW:$AW,'GBD estimates_ORS'!$AP:$AP="Niger",'GBD estimates_ORS'!$AS:$AS="Under 1",'GBD estimates_ORS'!$AT:$AT=2021)   <- Google-only formula recovered from the export wrapper, as in AM54; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=64706.84598
[56] C="Rotavirus coverage"
[57] E="Estimated proportion of children enrolled by NI who receive at least 1 dose of the rotavirus vaccine" | F="%" | G="input" | AW="GW guesstimate" | AX="See Program Monitoring Indicators here: https://docs.google.com/spreadsheets/d/1zSLAGWqQXJvGDXTl-pIMuX3wANz9wVSWT3Zd3FQScdM/edit?usp=sharing"
    H  entered values: H=0.9  fmt 0%
[59] C="Diarrheal incidence"
[60] E="Average diarrhea episodes per year, <28 days (not currently used)" | F="#" | G="input" | AW="GBD 2021"
    H  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="0 to 6 days (early neonatal)",'GBD estimates_ORS'!$K:$K="Nigeria")/100000*(7/365)+FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="7 to 27 days (late neonatal)",'GBD estimates_ORS'!$K:$K="Nigeria")/100000*(21/365)   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=0.1933501222
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="0 to 6 days (early neonatal)",'GBD estimates_ORS'!$K:$K=I$3)/100000*(7/365)+FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="7 to 27 days (late neonatal)",'GBD estimates_ORS'!$K:$K=I$3)/100000*(21/365)   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=0.2118809173, J=0.2070220926, K=0.2082326055, M=0.2093329901, N=0.2067734066, O=0.2116077293, P=0.2031046414, Q=0.2140421471, R=0.2131431841, S=0.1894428296, T=0.1810840797, U=0.1805622959, V=0.1512655775, W=0.1699629592, X=0.1547568496, Y=0.170761851, Z=0.2219168825, AA=0.1678767885, AB=0.190892311, AC=0.2307947351, AD=0.1432193211, AE=0.2029970888, AF=0.1942097126, AG=0.1969927189, AH=0.1709173392, AI=0.1266810636, AJ=0.2231573975, AK=0.1833584564, AL=0.1851696997, AN=0.168391231, AO=0.1945344263, AP=0.2012339614, AQ=0.1631818981, AR=0.1621969329, AS=0.2407663329, AT=0.2070814066, AU=0.2053799386
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="0 to 6 days (early neonatal)",'GBD estimates_ORS'!$K:$K="Kaduna")/100000*(7/365)+FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="7 to 27 days (late neonatal)",'GBD estimates_ORS'!$K:$K="Kaduna")/100000*(21/365)   <- Google-only formula recovered from the export wrapper, as in L60; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=0.1969927189
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="0 to 6 days (early neonatal)",'GBD estimates_ORS'!$K:$K="Niger")/100000*(7/365)+FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="7 to 27 days (late neonatal)",'GBD estimates_ORS'!$K:$K="Niger")/100000*(21/365)   <- Google-only formula recovered from the export wrapper, as in AM60; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=0.1851696997
[61] E="Average diarrhea episodes per year, 1 to 5 months (not currently used)" | F="#" | G="calc" | AW="GBD 2021"
    H  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="1 to 5 months",'GBD estimates_ORS'!$K:$K="Nigeria")/100000*((365*(5/12)/365))   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=0.907865
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="1 to 5 months",'GBD estimates_ORS'!$K:$K=I$3)/100000*((365*(5/12))/365)   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=1.0205115, J=0.99449275, K=1.012706458, M=1.015628958, N=0.9996000833, O=1.020219167, P=0.9898332917, Q=1.0556975, R=0.9625668333, S=0.9018422083, T=0.812571875, U=0.8104426667, V=0.693206625, W=0.78586375, X=0.72320025, Y=0.7731355417, Z=1.019591583, AA=0.7772035417, AB=0.8649255833, AC=1.052297917, AD=0.6415524167, AE=0.9237550833, AF=0.867262, AG=0.92826275, AH=0.779428625, AI=0.5675243333, AJ=1.0134625, AK=0.85306725, AL=0.8724659583, AN=0.7706032083, AO=0.8830339583, AP=0.90482325, AQ=0.73460725, AR=0.74083175, AS=1.09989575, AT=0.9891782083, AU=0.9796525833
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="1 to 5 months",'GBD estimates_ORS'!$K:$K="Kaduna")/100000*((365*(5/12))/365)   <- Google-only formula recovered from the export wrapper, as in L61; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=0.92826275
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="1 to 5 months",'GBD estimates_ORS'!$K:$K="Niger")/100000*((365*(5/12))/365)   <- Google-only formula recovered from the export wrapper, as in AM61; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=0.8724659583
[62] E="Average diarrhea episodes per year, 6-11 months (not currently used)" | F="#" | G="calc" | AW="GBD 2021"
    H  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="6-11 months",'GBD estimates_ORS'!$K:$K="Nigeria")/100000*(365/2)/365   <- Google-only formula recovered from the export wrapper, as in H62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=0.79291875
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="6-11 months",'GBD estimates_ORS'!$K:$K=I$3)/100000*(365/2)/365   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=0.95947075, J=0.9275175, K=0.9758383, M=0.97315915, N=0.9481348, O=0.9613891, P=0.957981, Q=1.0539396, R=0.7448775, S=0.8190121, T=0.61170285, U=0.61088395, V=0.55851465, W=0.65328825, X=0.61975565, Y=0.5996768, Z=0.83654655, AA=0.6482718, AB=0.6746753, AC=0.8434313, AD=0.4774458, AE=0.7325509, AF=0.642899, AG=0.81997045, AH=0.619476, AI=0.42159205, AJ=0.80055505, AK=0.7241108, AL=0.7690779, AN=0.61959175, AO=0.69349625, AP=0.6882444, AQ=0.5579726, AR=0.5911789, AS=0.8892591, AT=0.9090891, AU=0.8960876
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="6-11 months",'GBD estimates_ORS'!$K:$K="Kaduna")/100000*(365/2)/365   <- Google-only formula recovered from the export wrapper, as in L62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=0.81997045
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="6-11 months",'GBD estimates_ORS'!$K:$K="Niger")/100000*(365/2)/365   <- Google-only formula recovered from the export wrapper, as in AM62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=0.7690779
[63] E="Average diarrhea episodes per year, <1 year" | F="#" | G="input" | AW="GBD 2021"
    H  =191338.83/100000   <- as written in H63  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=1.9133883
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="Under 1",'GBD estimates_ORS'!$K:$K=I$3)/100000   <- Google-only formula recovered from the export wrapper, as in I63; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=2.2130005, J=2.1491714, K=2.2177708, M=2.2195144, N=2.1752906, O=2.2143047, P=2.1731007, Q=2.345385, R=1.9408466, S=1.9274161, T=1.6154333, U=1.6179197, V=1.4093969, W=1.6263586, X=1.5107545, Y=1.5547527, Z=2.0954757, AA=1.6090066, AB=1.7450464, AC=2.1412733, AD=1.273949, AE=1.8843161, AF=1.7251083, AG=1.9652164, AH=1.5821933, AI=1.1252712, AJ=2.0502791, AK=1.7803178, AL=1.846682, AN=1.5760554, AO=1.7865069, AP=1.810323, AQ=1.4662886, AR=1.5126017, AS=2.2458646, AT=2.1298273, AU=2.102202
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="Under 1",'GBD estimates_ORS'!$K:$K="Kaduna")/100000   <- Google-only formula recovered from the export wrapper, as in L63; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=1.9652164
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="Under 1",'GBD estimates_ORS'!$K:$K="Niger")/100000   <- Google-only formula recovered from the export wrapper, as in AM63; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=1.846682
[64] E="Average diarrhea episodes per year, 12-23 months (not currently used)" | F="#" | G="input" | AW="GBD 2021"
    H  =(109699.15)/100000   <- as written in H64  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=1.0969915
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="12 to 23 months",'GBD estimates_ORS'!$K:$K=I$3)/100000   <- Google-only formula recovered from the export wrapper, as in I64; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=1.4553117, J=1.4059069, K=1.5364354, M=1.4795569, N=1.4609692, O=1.4936237, P=1.5218762, Q=1.7392097, R=0.8655787, S=1.1873463, T=0.6854199, U=0.685381, V=0.7046046, W=0.8300854, X=0.859157, Y=0.7146653, Z=1.0564446, AA=0.83516204, AB=0.79963356, AC=1.0353874, AD=0.5293908, AE=0.8718246, AF=0.69524205, AG=1.1422887, AH=0.7649967, AI=0.47814944, AJ=0.9661964, AK=0.9491736, AL=1.0785633, AN=0.7566152, AO=0.8247369, AP=0.8034222, AQ=0.6530678, AR=0.7129125, AS=1.0916575, AT=1.3200573, AU=1.3382864
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="12 to 23 months",'GBD estimates_ORS'!$K:$K="Kaduna")/100000   <- Google-only formula recovered from the export wrapper, as in L64; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=1.1422887
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="12 to 23 months",'GBD estimates_ORS'!$K:$K="Niger")/100000   <- Google-only formula recovered from the export wrapper, as in AM64; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=1.0785633
[65] E="Average diarrhea episodes per year, 2 to 4 years (not currently used)" | F="#" | G="input" | AW="GBD 2021"
    H  =(84693.4)/100000   <- as written in H65  (pattern 1 of 4 in this row)  fmt 0.0
        values: H=0.846934
    I:K,M:AL,AN:AU  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="2 to 4",'GBD estimates_ORS'!$K:$K=I$3)/100000   <- Google-only formula recovered from the export wrapper, as in I65; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: I=1.1699796, J=1.129794, K=1.2122735, M=1.0900912, N=1.1693469, O=1.2445083, P=1.2224299, Q=1.3713894, R=0.62043184, S=0.9084909, T=0.5073545, U=0.5422828, V=0.5226987, W=0.6511689, X=0.8003178, Y=0.6239874, Z=0.70529044, AA=0.59458596, AB=0.566949, AC=0.7002712, AD=0.43039665, AE=0.61122525, AF=0.5336307, AG=0.8597897, AH=0.58365345, AI=0.41834062, AJ=0.6724745, AK=0.70279217, AL=0.8919843, AN=0.550573, AO=0.59457535, AP=0.62235767, AQ=0.6060336, AR=0.5611768, AS=0.72404665, AT=1.0151559, AU=1.1797118
    L  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="2 to 4",'GBD estimates_ORS'!$K:$K="Kaduna")/100000   <- Google-only formula recovered from the export wrapper, as in L65; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=0.8597897
    AM  =FILTER('GBD estimates_ORS'!$R:$R,'GBD estimates_ORS'!$P:$P="Rate (per 100,000)",'GBD estimates_ORS'!$M:$M="2 to 4",'GBD estimates_ORS'!$K:$K="Niger")/100000   <- Google-only formula recovered from the export wrapper, as in AM65; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: AM=0.8919843
[67] A="Treatment effect"
[69] C="Number of ORS packets received for under-1 children reached by New Incentives"
[70] E="% of beneficiaries that received BCG at point of enrollment (in 2023)" | F="%" | G="inputs" | J:AU="-" | AW="New Incentives monitoring results [January 2024] (public)"
    H  entered values: H=0.79  fmt 0%
[71] E="Retention rate: PENTA1 (in 2023)" | F="%" | G="inputs" | J:AU="-" | AW="New Incentives monitoring results [January 2024] (public)"
    H  entered values: H=0.96  fmt 0%
[72] E="Retention rate: PENTA2 (in 2023)" | F="%" | G="inputs" | J:AU="-" | AW="New Incentives monitoring results [January 2024] (public)"
    H  entered values: H=0.92  fmt 0%
[73] E="Retention rate: Measles 1 (in 2023)" | F="%" | G="inputs" | J:AU="-" | AW="New Incentives monitoring results [January 2024] (public)"
    H  entered values: H=0.87  fmt 0%
[75] C="Increase in under-1 ORS uptake caused by New Incentives"
[76] E="Immunization days where CCTs were offered (2023)" | F="%" | G="input" | AW="New Incentives monitoring results [January 2024] (public)"
    H  entered values: H=0.889  fmt 0%
[77] E="Share of children reached with any ORS in Wagner et al. 2019" [note] | F="%" | G="input" | I:AU="-" | AW="Wagner et al. 2019"
    H  entered values: H=0.701  fmt 0%
[78] E="Reduction in number of children not treated for diarrhea in intervention (Wagner et al. 2019)" [note] | F="%" | G="calc" | I:AU="-" | AW="Wagner et al. 2019"
    H  =1-(((584-448)/584)/((597-335)/597))   <- as written in H78  fmt 0%
        values: H=0.4693610792
[79] E="Internal validity (ORS usage)" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[80] E="External validity (ORS usage)" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=-0.5  fmt 0%
[82] A="Outcomes"
[84] C="Mortality reduction among people under age 5"
[85] E="Mortalities indirectly attributable to diarrheal disease per mortality directly caused by diarrheal disease" | F="#" | G="input" | I:AU="-" | AW="GW guesstimate" | AX="CHAI ORS/Z CEA"
    H  entered values: H=0.5  fmt #,##0.00
[86] E="Reduction in indirect deaths due to benefits of immunizations" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=-0.35  fmt 0%
[88] C="Long-term income increases for people under age 15"
[89] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | F="#" | G="input" | I:AU="-" | AW="GW's SMC CEA" [note]
    H  entered values: H=0.30647  fmt 0.00
[90] E="Adjustment for income increases generated by ORS/Zinc usage compared to SMC" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0.22  fmt 0%
[92] A="Value of outcomes"
[94] C="Value of outcomes"
[95] E="Value assigned to averting a death from a diarrheal disease of a person under age 1" | F="UoV" | G="input" | I:AU="-" | AW="GW value judgment"
    H  ='ORS Moral weights'!B8   <- as written in H95  fmt 0
        values: H=99.91854497
[96] E="Value assigned to averting a death from a diarrheal disease of a person under age 5" | F="UoV" | G="input" | I:AU="-" | AW="GW value judgment"
    H  ='ORS Moral weights'!B12   <- as written in H96  fmt 0
        values: H=107.8957853
[97] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AU="-" | AW="GW value judgment" | AX="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[98] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="calc" | I:AU="-" | AW="GW value judgment" | AX="GW's moral weights and discount rate"
    H  =H97/ln(2)   <- as written in H98  fmt 0.0
        values: H=1.442695041
[99] E="Units of value (costs averted) per DALY averted" | F="UoV" | G="input" | AX="Based on GiveWell work here"
    H  entered values: H=0.43  fmt 0.0
[100] E="Subjective adjustment for units of value (costs averted) compared with malaria interventions" | F="UoV" | G="input" | AX="We make a strict adjustment because ORS provision is a treatment rather than a preventive intervention, and our guess is that this means that fewer medical costs are averted. Estimate based on GiveWell work here"
    H  entered values: H=0.33  fmt 0.0
[102] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[104] C="Cost-effectiveness of GiveDirectly"
[105] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note] | F="UoV" | G="input" | I:AU="-" | AW="GW analysis" | AX="GW's GiveDirectly CEA" [note]
    H  entered values: H=0.003355  fmt 0.000
[107] A="Adjustments"
[109] C="Supplemental grantee-level adjustments" [note]
[110] D="Risk of wastage"
[111] E="Double treatment" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[112] E="Ineffective goods" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[113] E="Goods purchased and left in storage until they expire" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[114] D="Quality of monitoring and evaluation" | K:L="-"
[115] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[116] E="False monitoring results" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[117] D="Confidence in funds being used for intended purpose" | K:L="-"
[118] E="Change of priorities" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[119] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[120] E="Within-org fungibility" [note] | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[122] C="Supplemental intervention-level adjustments" [note]
[123] E="Diarrhea morbidity" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate" | AX="GW's supplemental intervention-level adjustments for ORS/Zinc"
    H  entered values: H=0.0018  fmt 0.0%
[124] E="Higher quality of treatment for other illnesses" | F="%" | G="input" | AW="GW guesstimate" | AX="GW's supplemental intervention-level adjustments for ORS/Zinc"
    H  entered values: H=0.0015  fmt 0.0%
[125] E="Other morbidity effects (respiratory infections)" | F="%" | G="input" | AW="GW guesstimate" | AX="GW's supplemental intervention-level adjustments for ORS/Zinc"
    H  entered values: H=0.0014  fmt 0.0%
[127] A="Leverage and funging adjustment"
[129] C="Probability of scenarios in the absence of philanthropic funding"
[130] E="Scenario 1: Government costs would replace philanthropic costs" | F="%" | G="input" | AW="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
    I  =H130   <- as written in I130  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1
    J:AU  =H$130   <- as written in J130  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1, AL=0.1, AM=0.1, AN=0.1, AO=0.1, AP=0.1, AQ=0.1, AR=0.1, AS=0.1, AT=0.1, AU=0.1
[131] E="Scenario 2: Other philanthropic actors would replace philanthropic costs" | F="%" | G="input" | AW="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
    I  =H131   <- as written in I131  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.15
    J:AU  =H$131   <- as written in J131  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.15, AH=0.15, AI=0.15, AJ=0.15, AK=0.15, AL=0.15, AM=0.15, AN=0.15, AO=0.15, AP=0.15, AQ=0.15, AR=0.15, AS=0.15, AT=0.15, AU=0.15
[133] C="Proportion of the program that would still occur in each scenario"
[134] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=1  fmt 0%
[135] E="Scenario 2: Other philanthropic actors would replace philanthropic costs" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=1  fmt 0%
[136] E="Scenario 3: Distributions would go unfunded" | F="%" | G="input" | I:AU="-" | AW="GW guesstimate"
    H  entered values: H=0  fmt 0%
[138] C="Counterfactual value of spending from other actors"
[139] E="Counterfactual value per dollar spent by domestic governments on immunization programs" | F="UoV" | G="input" | I:AU="-" | AW="GW analysis" | AX="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[140] E="Counterfactual value per dollar spent by The Global Fund" [note] | F="UoV" | G="input" | AW="GW analysis" | AX="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0154  fmt 0.000
[141] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:AU="-" | AW="GW analysis" | AX="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.007  fmt 0.000
```
