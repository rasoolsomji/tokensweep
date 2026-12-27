# Helen Keller International

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International" | B="Burkina Faso" | C="Cameroon" | D="Côte d'Ivoire" | E="DRC" | F="Guinea" | G="Kenya" | H="Mali" | I="Niger" | J="Nigeria"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:J  entered values: B=0.04179581785, C=0.1824379415, D=0.07473087002, E=0.01510644695, F=0.02562078739, G=0.1708735388, H=0.04193626962, I=0.02984151699, J=0.4176568108  fmt 0%
[8] A="Percentage of total program costs covered by Helen Keller International" [note]
    B:J  entered values: B=0.5124843142, C=0.3846383026, D=0.4096277525, E=0.4096277525, F=0.4629153297, G=0.4096277525, H=0.4583374697, I=0.1825549584, J=0.4096277525  fmt 0%
[9] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" [note]
    B:J  entered values: B=0.042694945, C=0.05893638054, D=0.05893638054, E=0.05893638054, F=0.0438413769, G=0.05893638054, H=0.07797902873, I=0.06072485429, J=0.05893638054  fmt 0%
[10] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B:J  entered values: B=0.0107316266, C=0.1923190858, D=0.2084139473, E=0.2084139473, F=0.1932432934, G=0.2084139473, H=0.1636835015, I=0.4567201873, J=0.2084139473  fmt 0%
[11] A="Government financial costs as a percentage of total costs" [note]
    B:J  entered values: B=0.1340891142, C=0.06410623104, D=0.02302191966, E=0.02302191966, F=0, G=0.02302191966, H=0, I=0, J=0.02302191966  fmt 0%
[12] A="In-kind government costs as a percentage of total costs" [note]
    B:J  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3  fmt 0%
[14] A="Number of children covered with VAS with a hypothetical donation"
[16] A="Donation to Helen Keller International (arbitrary size)" [note]
    B:J  =if(B7<>0,100000*B7,0.01)   <- as written in B16  fmt "$"#,##0
        values: B=4179.581785, C=18243.79415, D=7473.087002, E=1510.644695, F=2562.078739, G=17087.35388, H=4193.626962, I=2984.151699, J=41765.68108
[17] A="Total amount spent on hypothetical program by all contributors" [note]
    B:J  =B16/B8   <- as written in B17  fmt "$"#,##0
        values: B=8155.531143, C=47431.03854, D=18243.60522, E=3687.84753, F=5534.659525, G=41714.3462, H=9149.648979, I=16346.59352, J=101960.0865
[18] A="Cost per child covered per supplementation round" [note]
    B:J  entered values: B=1.421093047, C=1.100629024, D=1.100629024, E=1.320754829, F=1.383932116, G=1.100629024, H=0.7780744449, I=0.9991541388, J=1.100629024  fmt "$"#,##0.00
[19] A="Supplementation rounds per year" [note]
    B:J  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2
[20] A="Cost per child covered per year"
    B:J  =B18*B19   <- as written in B20  fmt "$"#,##0.00
        values: B=2.842186094, C=2.201258049, D=2.201258049, E=2.641509658, F=2.767864232, G=2.201258049, H=1.55614889, I=1.998308278, J=2.201258049
[21] A="Total number of children covered in one year"
    B:J  =B17/B20   <- as written in B21  fmt #,##0
        values: B=2869.457126, C=21547.24139, D=8287.808522, E=1396.11359, F=1999.613804, G=18950.22995, H=5879.674522, I=8180.216087, J=46319.00679
[22] A="Of all children covered, percentage who reside in each country"
    B:J  =B21/sum($B$21:$J$21)   <- as written in B22  fmt 0.0%
        values: B=0.02485898806, C=0.1866703675, D=0.07179982973, E=0.01209496066, F=0.0173232683, G=0.1641716601, H=0.05093742555, I=0.07086772344, J=0.4012757766
[24] A="Meta-analysis finding on relative rate of mortality reduction"
[26] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B:J  entered values: B=0.76, C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76  fmt #,##0.00
[27] A="Corresponding reduction in all-cause mortality rates"
    B:J  =1-B26   <- as written in B27  fmt 0%
        values: B=0.24, C=0.24, D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24
[28] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B:J  entered values: B=0.873, C=0.873, D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873  fmt 0%
[29] A="Reduction in all-cause mortality rates for all children treated"
    B:J  =B27/B28   <- as written in B29  fmt 0%
        values: B=0.2749140893, C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893
[31] A="Mortality reduction with hypothetical donation"
[33] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B:J  entered values: B=17.79775942, C=8.506840401, D=8.926637872, E=7.366092784, F=14.6682267, G=4.011194849, H=17.92903545, I=19.4057951, J=12.12803321  fmt 0.0
[34] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B:J  =(B33/1000)*B21   <- as written in B34  fmt #,##0
        values: B=51.0699076, C=183.2989436, D=73.98226543, E=10.28390224, F=29.33078858, G=76.01306475, H=105.416893, I=158.7435973, J=561.7584527
[35] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B:J  =B34*B29   <- as written in B35  fmt #,##0
        values: B=14.03983714, C=50.39146215, D=20.33876713, E=2.827189619, F=8.063447033, G=20.89706248, H=28.98058913, I=43.64085149, J=154.4353135
[36] A="Internal validity adjustment — VAS" [note]
    B:J  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85  fmt 0%
[37] A="External validity adjustment — VAS" [note]
    B:J  entered values: B=0.3459657365, C=0.7021238733, D=0.2923754014, E=0.4569165432, F=0.2739377251, G=0.6016117011, H=0.2814594166, I=0.7491392121, J=0.4435087594  fmt 0%
[38] A="Additional adjustment for baseline mortality rate and VAD prevalence estimates in Kenya" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0.4147102897, H=0, I=0, J=0  fmt 0%
[39] A="External validity adjustment (after additional adjustment)"
    B:J  =B37*(1-B38)   <- as written in B39  fmt 0%
        values: B=0.3459657365, C=0.7021238733, D=0.2923754014, E=0.4569165432, F=0.2739377251, G=0.3521171382, H=0.2814594166, I=0.7491392121, J=0.4435087594
[40] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B:F,H:J  =B35*B36*B37   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.128707207, C=30.0738913, D=5.054571923, E=1.098021251, F=1.877549987, H=6.933330752, I=27.78911213, J=58.21940214
    G  =G35*G36*G39   <- as written in G40  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=6.254481761
[41] A="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" [note]
    B:J  =index('Moral weights and discount rate'!$A$1:$V$39, match($A41, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B41  fmt #,##0
        values: B=118.4, C=118.4, D=118.4, E=118.4, F=118.4, G=118.4, H=118.4, I=118.4, J=118.4
[42] A="Total units of value from mortality reduction" [note]
    B:J  =B40*B41   <- as written in B42  fmt #,##0
        values: B=488.8389333, C=3560.74873, D=598.4613157, E=130.0057162, F=222.3019184, G=740.5306405, H=820.906361, I=3290.230876, J=6893.177213
[44] A="Development benefits"
[45] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B:J  entered values: B=0.4651162791, C=0.4651162791, D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791  fmt 0%
[46] A="Overall units of value from development effects per treatment-year of SMC, 2020 CEA version 2" [note]
    B:J  entered values: B=0.1331109528, C=0.1331109528, D=0.1331109528, E=0.1331109528, F=0.1331109528, G=0.1331109528, H=0.1331109528, I=0.1331109528, J=0.1331109528  fmt #,##0.00
[47] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B:J  =B45*B46   <- as written in B47  fmt #,##0.00
        values: B=0.06191207109, C=0.06191207109, D=0.06191207109, E=0.06191207109, F=0.06191207109, G=0.06191207109, H=0.06191207109, I=0.06191207109, J=0.06191207109
[49] A="Units of value from development benefits"
    B:J  =B47*B21*B36*B39   <- as written in B49  fmt #,##0
        values: B=52.24287729, C=796.1587546, D=127.5189705, E=33.5700428, F=28.82652083, G=351.1526141, H=87.08900462, I=322.4939443, J=1081.074686
[51] A="Initial results"
[52] A="Initial cost per life saved estimate"
    B:J  =B17/B40   <- as written in B52  fmt "$"#,##0
        values: B=1975.323202, C=1577.150029, D=3609.327456, E=3358.630378, F=2947.809414, G=6669.512806, H=1319.661402, I=588.2373442, J=1751.307687
[53] A="Total units of value generated"
    B:J  =sum(B42,B49)   <- as written in B53  fmt #,##0
        values: B=541.0818106, C=4356.907484, D=725.9802862, E=163.575759, F=251.1284392, G=1091.683255, H=907.9953656, I=3612.724821, J=7974.251898
[54] A="Units of value generated per dollar spent"
    B:J  =B53/B17   <- as written in B54  fmt #,##0.00
        values: B=0.06634537974, C=0.091857729, D=0.03979368538, E=0.04435534756, F=0.04537378282, G=0.02617045103, H=0.09923827326, I=0.2210078092, J=0.07820954425
[56] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:J  =B54/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B56  fmt #,##0.0
        values: B=19.28733335, C=26.70405455, D=11.56846306, E=12.89458855, F=13.19065891, G=7.608038644, H=28.84966014, I=64.24940673, J=22.73637677
[58] A="Percent of total units of value generated from mortality reduction"
    B:J  =B42/B53   <- as written in B58  fmt 0%
        values: B=0.90344736, C=0.8172651686, D=0.8243492655, E=0.7947737304, F=0.8852120416, G=0.6783383709, H=0.9040865098, I=0.9107338753, J=0.8644293284
[59] A="Percent of total units of value generated from development benefits"
    B:J  =B49/B53   <- as written in B59  fmt 0%
        values: B=0.09655264002, C=0.1827348314, D=0.1756507345, E=0.2052262696, F=0.1147879584, G=0.3216616291, H=0.09591349022, I=0.08926612468, J=0.1355706716
[61] A="Downside adjustments — Helen Keller International" [note]
[63] A="Risk of wastage"
[64] A="Double treatment" [note]
    B:J  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05  fmt 0%
[65] A="Ineffective goods" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[66] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[67] A="Total adjustment for risk of wastage"
    B:J  =SUM(B64:B66)   <- as written in B67  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05
[69] A="Quality of monitoring and evaluation"
[70] A="Misappropriation without monitoring results" [note]
    B:J  entered values: B=0.08, C=0.08, D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08  fmt 0%
[71] A="False monitoring results" [note]
    B:J  entered values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03  fmt 0%
[72] A="Total adjustment for quality of monitoring and evaluation"
    B:J  =sum(B69:B71)   <- as written in B72  fmt 0%
        values: B=0.11, C=0.11, D=0.11, E=0.11, F=0.11, G=0.11, H=0.11, I=0.11, J=0.11
[74] A="Confidence in funds being used for intended purpose"
[75] A="Change of priorities" [note]
    B:J  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05  fmt 0%
[76] A="Non-funding bottlenecks" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[77] A="Within-org fungibility" [note]
    B:J  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05  fmt 0%
[78] A="Total adjustment for confidence in funds being used for intended purpose"
    B:J  =sum(B75:B77)   <- as written in B78  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1
[80] A="Total downside adjustment factor"
    B:J  =1-sum(B67,B72,B78)   <- as written in B80  fmt 0%
        values: B=0.74, C=0.74, D=0.74, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74
[82] A="Results after downside adjustments"
[83] A="Expected deaths averted in cohort due to program"
    B:J  =B40*B80   <- as written in B83  fmt #,##0
        values: B=3.055243333, C=22.25467956, D=3.740383223, E=0.8125357261, F=1.38938699, G=4.628316503, H=5.130664756, I=20.56394298, J=43.08235758
[84] A="Cost per death averted, after downside adjustments"
    B:J  =B17/B83   <- as written in B84  fmt "$"#,##0
        values: B=2669.355679, C=2131.283823, D=4877.469535, E=4538.6897, F=3983.526235, G=9012.855144, H=1783.326219, I=794.91533, J=2366.63201
[86] A="Total units of value generated"
    B:J  =sum(B42,B49)*B80   <- as written in B86  fmt #,##0
        values: B=400.4005399, C=3224.111538, D=537.2254118, E=121.0460616, F=185.835045, G=807.8456084, H=671.9165706, I=2673.416367, J=5900.946405
[87] A="Units of value generated per dollar spent"
    B:J  =B86/B17   <- as written in B87  fmt #,##0.000
        values: B=0.04909558101, C=0.06797471946, D=0.02944732718, E=0.0328229572, F=0.03357659928, G=0.01936613376, H=0.07343632221, I=0.1635457788, J=0.05787506275
[88] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:J  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B88  fmt #,##0.0
        values: B=14.27262668, C=19.76100037, D=8.560662667, E=9.54199553, F=9.761087593, G=5.629948596, H=21.3487485, I=47.54456098, J=16.82491881
[90] A="Adjustments for effects excluded from our core model — VAS"
[91] A="Effects included in our core model (above)"
[92]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="HKI",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Mortality effects
[93] A="Development effects"
[95] A="Adjustments for excluded effects"
[96]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="HKI",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A96; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term consequences of reduced infec…
    B:J  =iferror(if(isblank($A96),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A96)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B96  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[97] A="Short-term anemia effects"
    B:J  =iferror(if(isblank($A97),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A97)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[98] A="Investment of income increases"
    B:J  =iferror(if(isblank($A98),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A98)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03
[99] A="Vision benefits"
    B:J  =iferror(if(isblank($A99),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A99)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[100] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B:J  =iferror(if(isblank($A100),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A100)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=0.18, C=0.18, D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18
[101] A="Interaction between VAS and vaccines"
    B:J  =iferror(if(isblank($A101),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A101)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[102] A="Effect on fertility"
    B:J  =iferror(if(isblank($A102),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A102)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified
[103] A="Treatment costs averted from prevention"
    B:J  =iferror(if(isblank($A103),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A103)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B103  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[104] A="Marginal funding goes to lower priority areas"
    B:J  =iferror(if(isblank($A104),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A104)*('Adjustments for excluded effect'!$A:$A="HKI"),0))),"Not specified")   <- as written in B104  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[105] A="Total adjustment factor for excluded effects"
    B:J  =1+sum(B95:B104)   <- as written in B105  fmt 0%
        values: B=1.525, C=1.525, D=1.525, E=1.525, F=1.525, G=1.525, H=1.525, I=1.525, J=1.525
[107] A="Results after adjustments for excluded effects"
[109] A="Total units of value generated (before accounting for leverage / funging)"
    B:J  =B86*B105   <- as written in B109  fmt #,##0
        values: B=610.6108233, C=4916.770096, D=819.2687529, E=184.595244, F=283.3984437, G=1231.964553, H=1024.67277, I=4076.95996, J=8998.943267
[110] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:J  =B109/B17   <- as written in B110  fmt #,##0.00
        values: B=0.07487076103, C=0.1036614472, D=0.04490717395, E=0.05005500973, F=0.05120431391, G=0.02953335399, H=0.1119903914, I=0.2494073126, J=0.08825947069
[112] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:J  =B110/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B112  fmt #,##0.0
        values: B=21.76575568, C=30.13552556, D=13.05501057, E=14.55154318, F=14.88565858, G=8.58567161, H=32.55684147, I=72.50545549, J=25.65800119
[114] A="Leverage/Funging adjustment" [note]
[116] A="Cost per treatment breakdown:"
[117] A="Helen Keller International"
    B:J  =B8*B18   <- as written in B117  fmt "$"#,##0.00
        values: B=0.7282878957, C=0.4233440797, D=0.4508481936, E=0.5410178322, F=0.6406433917, G=0.4508481936, H=0.3566206723, I=0.1824005422, J=0.4508481936
[118] A="Nutrition International (vitamin A capsule procurement)"
    B:J  =B9*B$18   <- as written in B118  fmt "$"#,##0.00
        values: B=0.06067348949, C=0.06486709102, D=0.06486709102, E=0.0778405092, F=0.06067348949, G=0.06486709102, H=0.06067348949, I=0.06067348949, J=0.06486709102
[119] A="Other philanthropic actors"
    B:J  =B10*B18   <- as written in B119  fmt "$"#,##0.00
        values: B=0.01525063994, C=0.2116719678, D=0.2293864395, E=0.2752637274, F=0.2674355998, G=0.2293864395, H=0.1273579496, I=0.4563338655, J=0.2293864395
[120] A="Government financial"
    B:J  =B11*B$18   <- as written in B120  fmt "$"#,##0.00
        values: B=0.1905531079, C=0.07055717853, D=0.02533859297, E=0.03040631156, F=0, G=0.02533859297, H=0, I=0, J=0.02533859297
[121] A="In-kind government"
    B:J  =B12*B$18   <- as written in B121  fmt "$"#,##0.00
        values: B=0.4263279142, C=0.3301887073, D=0.3301887073, E=0.3962264487, F=0.4151796348, G=0.3301887073, H=0.2334223335, I=0.2997462416, J=0.3301887073
[122] A="Total costs"
    B:J  =sum(B117:B121)   <- as written in B122  fmt "$"#,##0.00
        values: B=1.421093047, C=1.100629024, D=1.100629024, E=1.320754829, F=1.383932116, G=1.100629024, H=0.7780744449, I=0.9991541388, J=1.100629024
[123] A="CHECKSUM"
    B:J  =B122-B18   <- as written in B123  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[125] A="Total expenditure attributable to different actors:"
[126] A="Helen Keller International"
    B:J  =B8*B17   <- as written in B126  fmt "$"#,##0
        values: B=4179.581785, C=18243.79415, D=7473.087002, E=1510.644695, F=2562.078739, G=17087.35388, H=4193.626962, I=2984.151699, J=41765.68108
[127] A="Nutrition International (vitamin A capsule procurement)"
    B:J  =B9*B$17   <- as written in B127  fmt "$"#,##0
        values: B=348.1999536, C=2795.413737, D=1075.21206, E=217.3483854, F=242.6470942, G=2458.492582, H=713.4807406, I=992.6445096, J=6009.158459
[128] A="Other philanthropic actors"
    B:J  =B10*B$17   <- as written in B128  fmt "$"#,##0
        values: B=87.52211494, C=9121.893972, D=3802.221777, E=768.598861, F=1069.535834, G=8693.851552, H=1497.646583, I=7465.819254, J=21249.9041
[129] A="Government financial"
    B:J  =B11*B$17   <- as written in B129  fmt "$"#,##0
        values: B=1093.567947, C=3040.625115, D=420.0028136, E=84.90132955, F=0, G=960.3443268, H=0, I=0, J=2347.31692
[130] A="In-kind government"
    B:J  =B12*B$17   <- as written in B130  fmt "$"#,##0
        values: B=2446.659343, C=14229.31156, D=5473.081565, E=1106.354259, F=1660.397858, G=12514.30386, H=2744.894694, I=4903.978056, J=30588.02596
[131] A="Total expenditure"
    B:J  =sum(B126:B130)   <- as written in B131  fmt "$"#,##0
        values: B=8155.531143, C=47431.03854, D=18243.60522, E=3687.84753, F=5534.659525, G=41714.3462, H=9149.648979, I=16346.59352, J=101960.0865
[133] A="Upstream / downstream expenditure"
[134] A="Expenditure causally upstream of our donation" [note]
    B:J  =sum(B126,B128:B129)   <- as written in B134  fmt "$"#,##0
        values: B=5360.671846, C=30406.31324, D=11695.31159, E=2364.144886, F=3631.614573, G=26741.54976, H=5691.273545, I=10449.97095, J=65362.90211
[135] A="Expenditure causally downstream of our donation" [note]
    B:J  =sum(B127,B130)   <- as written in B135  fmt "$"#,##0
        values: B=2794.859296, C=17024.7253, D=6548.293625, E=1323.702645, F=1903.044952, G=14972.79644, H=3458.375434, I=5896.622565, J=36597.18442
[137] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[138] A="Nutrition International (vitamin A capsule procurement)"
    B:J  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$36   <- as written in B138  fmt 0.00000
        values: B=0.005843394921, C=0.005843394921, D=0.005843394921, E=0.005843394921, F=0.005843394921, G=0.005843394921, H=0.005843394921, I=0.005843394921, J=0.005843394921
[139] A="Other philanthropic actors supporting VAS campaigns"
    B:J  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$36   <- as written in B139  fmt 0.00000
        values: B=0.005843394921, C=0.005843394921, D=0.005843394921, E=0.005843394921, F=0.005843394921, G=0.005843394921, H=0.005843394921, I=0.005843394921, J=0.005843394921
[140] A="Government financial"
    B:J  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in B140  fmt 0.00000
        values: B=0.004962190749, C=0.004962190749, D=0.004962190749, E=0.004962190749, F=0.004962190749, G=0.004962190749, H=0.004962190749, I=0.004962190749, J=0.004962190749
[141] A="In-kind government"
    B:J  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in B141  fmt 0.00000
        values: B=0.004962190749, C=0.004962190749, D=0.004962190749, E=0.004962190749, F=0.004962190749, G=0.004962190749, H=0.004962190749, I=0.004962190749, J=0.004962190749
[143] A="Probability of scenarios in absence of HKI's spending"
[144] A="Scenario 1: Government costs would replace HKI's costs" [note]
    B:J  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.2  fmt 0%
[145] A="Scenario 2: Other philanthropic actors would replace HKI's costs" [note]
    B:J  entered values: B=0.2, C=0.3, D=0.2, E=0.1, F=0.2, G=0.4, H=0.2, I=0.2, J=0.2  fmt 0%
[146] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B,D:J  =1-sum(B144:B145)   <- as written in B146  fmt 0%
        values: B=0.7, D=0.7, E=0.8, F=0.7, G=0.5, H=0.7, I=0.7, J=0.6
    C  entered values: C=0.6  fmt 0%
[147] A="Scenario 4: Distributions would go unfunded" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[149] A="What fraction of the program would still happen?"
[150] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1  fmt 0%
[151] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1  fmt 0%
[152] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =sum(B128:B129)/B134   <- as written in B152  fmt 0%
        values: B=0.2203250069, C=0.3999997958, D=0.3610185635, E=0.3610185635, F=0.2945069783, G=0.3610185635, H=0.2631478826, I=0.7144344503, J=0.3610185635
[153] A="Scenario 4: Distributions would go unfunded"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[155] A="Expected change in amount of funding spent on VAS by other actors in absence of HKI's spending"
[156] A="Scenario 1: Government costs would replace HKI's costs"
[157] A="Donated vitamin A capsules"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[158] A="Other philanthropic actors"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[159] A="Government financial"
    B:J  =B126   <- as written in B159  fmt "$"#,##0
        values: B=4179.581785, C=18243.79415, D=7473.087002, E=1510.644695, F=2562.078739, G=17087.35388, H=4193.626962, I=2984.151699, J=41765.68108
[160] A="Government in-kind"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[162] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[163] A="Donated vitamin A capsules"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[164] A="Other philanthropic actors"
    B:J  =B126   <- as written in B164  fmt "$"#,##0
        values: B=4179.581785, C=18243.79415, D=7473.087002, E=1510.644695, F=2562.078739, G=17087.35388, H=4193.626962, I=2984.151699, J=41765.68108
[165] A="Government financial"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[166] A="Government in-kind"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[168] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[169] A="Donated vitamin A capsules"
    B:J  =-B127*(1-B152)   <- as written in B169  fmt "$"#,##0
        values: B=-271.4827964, C=-1677.248813, D=-687.0405464, E=-138.8815835, F=-171.1858317, G=-1570.931122, H=-525.7297945, I=-283.465075, J=-3839.740705
[170] A="Other philanthropic actors"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[171] A="Government financial"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[172] A="Government in-kind"
    B:J  =-B130*(1-B152)   <- as written in B172  fmt "$"#,##0
        values: B=-1907.599106, C=-8537.589843, D=-3497.197521, E=-706.9398338, F=-1171.399102, G=-7996.407858, H=-2022.581467, I=-1400.407189, J=-19545.18077
[174] A="Scenario 4: Distributions would go unfunded"
[175] A="Donated vitamin A capsules"
    B:J  =-B127   <- as written in B175  fmt "$"#,##0
        values: B=-348.1999536, C=-2795.413737, D=-1075.21206, E=-217.3483854, F=-242.6470942, G=-2458.492582, H=-713.4807406, I=-992.6445096, J=-6009.158459
[176] A="Other philanthropic actors"
    B:J  =-B128   <- as written in B176  fmt "$"#,##0
        values: B=-87.52211494, C=-9121.893972, D=-3802.221777, E=-768.598861, F=-1069.535834, G=-8693.851552, H=-1497.646583, I=-7465.819254, J=-21249.9041
[177] A="Government financial"
    B:J  =-B129   <- as written in B177  fmt "$"#,##0
        values: B=-1093.567947, C=-3040.625115, D=-420.0028136, E=-84.90132955, F=0, G=-960.3443268, H=0, I=0, J=-2347.31692
[178] A="Government in-kind"
    B:J  =-B130   <- as written in B178  fmt "$"#,##0
        values: B=-2446.659343, C=-14229.31156, D=-5473.081565, E=-1106.354259, F=-1660.397858, G=-12514.30386, H=-2744.894694, I=-4903.978056, J=-30588.02596
[180] A="Units of value generated by changes in amount of funding spent on VAS by other actors in absence of HKI's spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
[182] A="Donated vitamin A capsules"
    B:J  =B157*B$110   <- as written in B182  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[183] A="Other philanthropic actors"
    B:J  =B158*B$110   <- as written in B183  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[184] A="Government financial"
    B:J  =B159*B$110   <- as written in B184  fmt #,##0
        values: B=312.928469, C=1891.178104, D=335.5952179, E=75.61533492, F=131.189484, G=504.6468709, H=469.6459248, I=744.2692558, J=3686.216905
[185] A="Government in-kind"
    B:J  =B160*B$110   <- as written in B185  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[187] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[188] A="Donated vitamin A capsules"
    B:J  =B163*B$110   <- as written in B188  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[189] A="Other philanthropic actors"
    B:J  =B164*B$110   <- as written in B189  fmt #,##0
        values: B=312.928469, C=1891.178104, D=335.5952179, E=75.61533492, F=131.189484, G=504.6468709, H=469.6459248, I=744.2692558, J=3686.216905
[190] A="Government financial"
    B:J  =B165*B$110   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[191] A="Government in-kind"
    B:J  =B166*B$110   <- as written in B191  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[193] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[194] A="Donated vitamin A capsules"
    B:J  =B169*B$110   <- as written in B194  fmt #,##0
        values: B=-20.32612358, C=-173.8660392, D=-30.85304933, E=-6.951719015, F=-8.765453065, G=-46.39486491, H=-58.87668544, I=-70.69826258, J=-338.8934822
[195] A="Other philanthropic actors"
    B:J  =B170*B$110   <- as written in B195  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[196] A="Government financial"
    B:J  =B171*B$110   <- as written in B196  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[197] A="Government in-kind"
    B:J  =B172*B$110   <- as written in B197  fmt #,##0
        values: B=-142.8233968, C=-885.0189185, D=-157.0492574, E=-35.38588026, F=-59.98068732, G=-236.1607439, H=-226.5096901, I=-349.2717936, J=-1725.047309
[199] A="Scenario 4: Distributions would go unfunded"
[200] A="Donated vitamin A capsules"
    B:J  =B175*B$110   <- as written in B200  fmt #,##0
        values: B=-26.06999552, C=-289.7766334, D=-48.28473499, E=-10.87937555, F=-12.42457798, G=-72.6075317, H=-79.90298738, I=-247.5727995, J=-530.3651449
[201] A="Other philanthropic actors"
    B:J  =B176*B$110   <- as written in B201  fmt #,##0
        values: B=-6.552847353, C=-945.5887302, D=-170.7470347, E=-38.47222346, F=-54.76484859, G=-256.7585954, H=-167.7220269, I=-1862.029917, J=-1875.505288
[202] A="Government financial"
    B:J  =B177*B$110   <- as written in B202  fmt #,##0
        values: B=-81.87626442, C=-315.1955998, D=-18.86113941, E=-4.249736877, F=0, G=-28.36218896, H=0, I=0, J=-207.1729489
[203] A="Government in-kind"
    B:J  =B178*B$110   <- as written in B203  fmt #,##0
        values: B=-183.183247, C=-1475.031029, D=-245.7806259, E=-55.3785732, F=-85.01953311, G=-369.5893659, H=-307.401831, I=-1223.087988, J=-2699.68298
[205] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of HKI's spending"
[206] A="Scenario 1: Government costs would replace philanthropic costs"
[207] A="Donated vitamin A capsules"
    B:J  =-B157*B138   <- as written in B207  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[208] A="Other philanthropic actors"
    B:J  =-B158*B139   <- as written in B208  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[209] A="Government financial"
    B:J  =-B159*B140   <- as written in B209  fmt #,##0
        values: B=-20.73988207, C=-90.52918657, D=-37.08288319, E=-7.496107132, F=-12.71352342, G=-84.79070935, H=-20.80957692, I=-14.80792996, J=-207.2492763
[210] A="Government in-kind"
    B:J  =-B160*B141   <- as written in B210  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[212] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[213] A="Donated vitamin A capsules"
    B:J  =-B163*B138   <- as written in B213  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[214] A="Other philanthropic actors"
    B:J  =-B164*B139   <- as written in B214  fmt #,##0
        values: B=-24.42294697, C=-106.6056941, D=-43.66819863, E=-8.82729354, F=-14.97123789, G=-99.84815687, H=-24.50501849, I=-17.43757688, J=-244.0533687
[215] A="Government financial"
    B:J  =-B165*B140   <- as written in B215  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[216] A="Government in-kind"
    B:J  =-B166*B141   <- as written in B216  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[218] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[219] A="Donated vitamin A capsules"
    B:J  =-B169*B138   <- as written in B219  fmt #,##0
        values: B=1.586381194, C=9.800827194, D=4.014649239, E=0.8115399399, F=1.00030642, G=9.179570937, H=3.072046811, I=1.656398379, J=22.43712133
[220] A="Other philanthropic actors"
    B:J  =-B170*B139   <- as written in B220  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[221] A="Government financial"
    B:J  =-B171*B140   <- as written in B221  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[222] A="Government in-kind"
    B:J  =-B172*B141   <- as written in B222  fmt #,##0
        values: B=9.465870637, C=42.36514933, D=17.35376118, E=3.507970303, F=5.812705786, G=39.6797011, H=10.03643504, I=6.949087598, J=96.98691518
[224] A="Scenario 4: Distributions would go unfunded"
[225] A="Donated vitamin A capsules"
    B:J  =-B175*B138   <- as written in B225  fmt #,##0
        values: B=2.03466984, C=16.33470643, D=6.282888687, E=1.270052451, F=1.417882798, G=14.36594306, H=4.169149736, I=5.800413885, J=35.11388602
[226] A="Other philanthropic actors"
    B:J  =-B176*B139   <- as written in B226  fmt #,##0
        values: B=0.5114262819, C=53.3028289, D=22.21788342, E=4.49122668, F=6.249720261, G=50.801608, H=8.751340434, I=43.62573031, J=124.1715817
[227] A="Government financial"
    B:J  =-B177*B140   <- as written in B227  fmt #,##0
        values: B=5.426492749, C=15.08816182, D=2.084134076, E=0.4212965921, F=0, G=4.765411734, H=0, I=0, J=11.64783431
[228] A="Government in-kind"
    B:J  =-B178*B141   <- as written in B228  fmt #,##0
        values: B=12.14079036, C=70.60855819, D=27.15847471, E=5.489940869, F=8.239210888, G=62.09836285, H=13.62069106, I=24.33447454, J=151.7836194
[230] A="Net units of value created by changes in spending by other actors in absence of HKI's spending"
[231] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =sum(B182:B185,B207:B210)   <- as written in B231  fmt #,##0
        values: B=292.1885869, C=1800.648917, D=298.5123348, E=68.11922779, F=118.4759606, G=419.8561616, H=448.8363479, I=729.4613258, J=3478.967629
[232] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =sum(B188:B191,B213:B216)   <- as written in B232  fmt #,##0
        values: B=288.505522, C=1784.57241, D=291.9270193, E=66.78804138, F=116.2182461, G=404.798714, H=445.1409063, I=726.8316789, J=3442.163537
[233] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =sum(B194:B197,B219:B222)   <- as written in B233  fmt #,##0
        values: B=-152.0972686, C=-1006.718981, D=-166.5338963, E=-38.01808903, F=-61.93312818, G=-233.6963368, H=-272.2778937, I=-411.3645702, J=-1944.516755
[234] A="Scenario 4: Distributions would go unfunded"
    B:J  =sum(B200:B203,B225:B228)   <- as written in B234  fmt #,##0
        values: B=-277.5689751, C=-2870.257737, D=-425.9301541, E=-97.30739249, F=-136.3021457, G=-595.2863563, H=-528.4856641, I=-3258.930086, J=-4990.009441
[236] A="Net units of value created by HKI's spending"
[237] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =B$8*B$109-B231   <- as written in B237  fmt #,##0
        values: B=20.73988207, C=90.52918657, D=37.08288319, E=7.496107132, F=12.71352342, G=84.79070935, H=20.80957692, I=14.80792996, J=207.2492763
[238] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =B$8*B$109-B232   <- as written in B238  fmt #,##0
        values: B=24.42294697, C=106.6056941, D=43.66819863, E=8.82729354, F=14.97123789, G=99.84815687, H=24.50501849, I=17.43757688, J=244.0533687
[239] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =B$8*B$109-B233   <- as written in B239  fmt #,##0
        values: B=465.0257376, C=2897.897085, D=502.1291142, E=113.6334239, F=193.1226122, G=738.3432077, H=741.9238184, I=1155.633826, J=5630.73366
[240] A="Scenario 4: Distributions would go unfunded"
    B:J  =B$8*B$109-B234   <- as written in B240  fmt #,##0
        values: B=590.4974441, C=4761.435841, D=761.5253721, E=172.9227274, F=267.4916297, G=1099.933227, H=998.1315889, I=4003.199341, J=8676.226346
[241] A="Overall"
    B:J  =SUMPRODUCT(B237:B240,B144:B147)   <- as written in B241  fmt #,##0
        values: B=332.4765939, C=1779.772878, D=363.932308, E=92.53907922, F=139.4514285, G=417.5899375, H=526.3286343, I=813.9119866, J=3468.700725
[243] A="Results after leverage / funging adjustment"
[245] A="Total units of value generated, after accounting for leverage/funging"
    B:J  =B241   <- as written in B245  fmt #,##0
        values: B=332.4765939, C=1779.772878, D=363.932308, E=92.53907922, F=139.4514285, G=417.5899375, H=526.3286343, I=813.9119866, J=3468.700725
[246] A="Units of value generated per dollar spent by HKI"
    B:J  =B245/B16   <- as written in B246  fmt #,##0.00
        values: B=0.07954781388, C=0.09755497475, D=0.04869905943, E=0.06125800429, F=0.05442901747, G=0.02443853744, H=0.1255067842, I=0.2727448429, J=0.0830514584
[248] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B:J  =B246/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B248  fmt #,##0.0
        values: B=23.12542651, C=28.3603067, D=14.15735348, E=17.80837722, F=15.82311546, G=7.104552268, H=36.48620589, I=79.28993285, J=24.1439746
[249] A="% change in cost-effectiveness from leverage and funging"
    B:J  =(B248-B112)/B112   <- as written in B249  fmt 0%
        values: B=0.06246834926, C=-0.05890784466, D=0.08443830114, E=0.2238136527, F=0.06297718527, G=-0.1725105978, H=0.1206924335, I=0.09357195696, J=-0.05900797104
[251] A="Cost per life saved estimates"
[252] A="Number of deaths averted, after downside adjustments"
    B:J  =B83   <- as written in B252  fmt #,##0
        values: B=3.055243333, C=22.25467956, D=3.740383223, E=0.8125357261, F=1.38938699, G=4.628316503, H=5.130664756, I=20.56394298, J=43.08235758
[253] A="Adjustments for excluded effects that impact cost per life saved"
    B:J  =sumif('Adjustments for excluded effect'!$N$70:$N$80,"Yes",'Adjustments for excluded effect'!$M$70:$M$80)   <- as written in B253  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[254] A="Funging adjustment"
    B:J  =if(B249<0,B249,0)   <- as written in B254  fmt 0%
        values: B=0, C=-0.05890784466, D=0, E=0, F=0, G=-0.1725105978, H=0, I=0, J=-0.05900797104
[255] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B:J  =B17/(B252*(1+B253)*(1+B254))   <- as written in B255  fmt "$"#,##0
        values: B=2629.907073, C=2231.223591, D=4805.388704, E=4471.615468, F=3924.656389, G=10730.84467, H=1756.971644, I=783.1678128, J=2477.871311
```
