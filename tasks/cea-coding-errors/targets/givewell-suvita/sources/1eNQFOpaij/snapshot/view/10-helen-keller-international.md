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
        values: B=118.7325895, C=118.7325895, D=118.7325895, E=118.7325895, F=118.7325895, G=118.7325895, H=118.7325895, I=118.7325895, J=118.7325895
[42] A="Total units of value from mortality reduction" [note]
    B:J  =B40*B41   <- as written in B42  fmt #,##0
        values: B=490.2120982, C=3570.750992, D=600.1424135, E=130.3709066, F=222.9263719, G=742.6108158, H=823.2123144, I=3299.473245, J=6912.540378
[44] A="Development benefits"
[45] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B:J  entered values: B=0.4651162791, C=0.4651162791, D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791  fmt 0%
[46] A="Units of value from development effects per treatment-year of SMC, Nigeria"
    B:J  ='Malaria Consortium'!$C$119   <- as written in B46  fmt #,##0.00
        values: B=0.1127030613, C=0.1127030613, D=0.1127030613, E=0.1127030613, F=0.1127030613, G=0.1127030613, H=0.1127030613, I=0.1127030613, J=0.1127030613
[47] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B:J  =B45*B46   <- as written in B47  fmt #,##0.00
        values: B=0.05242002852, C=0.05242002852, D=0.05242002852, E=0.05242002852, F=0.05242002852, G=0.05242002852, H=0.05242002852, I=0.05242002852, J=0.05242002852
[49] A="Units of value from development benefits"
    B:J  =B47*B21*B36*B39   <- as written in B49  fmt #,##0
        values: B=44.23326613, C=674.0957601, D=107.9684131, E=28.42325527, F=24.40698587, G=297.3156885, H=73.73696317, I=273.0508196, J=915.3298355
[51] A="Initial results"
[52] A="Initial cost per life saved estimate"
    B:J  =B17/B40   <- as written in B52  fmt "$"#,##0
        values: B=1975.323202, C=1577.150029, D=3609.327456, E=3358.630378, F=2947.809414, G=6669.512806, H=1319.661402, I=588.2373442, J=1751.307687
[53] A="Total units of value generated"
    B:J  =sum(B42,B49)   <- as written in B53  fmt #,##0
        values: B=534.4453643, C=4244.846752, D=708.1108266, E=158.7941618, F=247.3333578, G=1039.926504, H=896.9492775, I=3572.524064, J=7827.870213
[54] A="Units of value generated per dollar spent"
    B:J  =B53/B17   <- as written in B54  fmt #,##0.00
        values: B=0.0655316441, C=0.08949512561, D=0.03881419369, E=0.04305876545, F=0.04468808906, G=0.02492970882, H=0.0980310042, I=0.2185485349, J=0.07677386789
[56] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:J  =B54/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B56  fmt #,##0.0
        values: B=19.53524552, C=26.67885531, D=11.57066656, E=12.8359904, F=13.32169829, G=7.431646024, H=29.2234349, I=65.15019339, J=22.88659744
[58] A="Percent of total units of value generated from mortality reduction"
    B:J  =B42/B53   <- as written in B58  fmt 0%
        values: B=0.9172351954, C=0.8411966793, D=0.8475261088, E=0.8210056658, F=0.9013194739, G=0.714099326, H=0.9177913791, I=0.9235692147, J=0.8830678319
[59] A="Percent of total units of value generated from development benefits"
    B:J  =B49/B53   <- as written in B59  fmt 0%
        values: B=0.08276480456, C=0.1588033207, D=0.1524738912, E=0.1789943342, F=0.0986805261, G=0.285900674, H=0.08220862095, I=0.07643078527, J=0.1169321681
[61] A="Supplemental charity-level adjustments — Helen Keller International" [note]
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
[80] A="Total adjustment factor"
    B:J  =1-sum(B67,B72,B78)   <- as written in B80  fmt 0%
        values: B=0.74, C=0.74, D=0.74, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74
[82] A="Results after supplemental charity-level adjustments"
[83] A="Expected deaths averted in cohort due to program"
    B:J  =B40*B80   <- as written in B83  fmt #,##0
        values: B=3.055243333, C=22.25467956, D=3.740383223, E=0.8125357261, F=1.38938699, G=4.628316503, H=5.130664756, I=20.56394298, J=43.08235758
[84] A="Cost per death averted, after supplemental charity-level adjustments"
    B:J  =B17/B83   <- as written in B84  fmt "$"#,##0
        values: B=2669.355679, C=2131.283823, D=4877.469535, E=4538.6897, F=3983.526235, G=9012.855144, H=1783.326219, I=794.91533, J=2366.63201
[86] A="Total units of value generated"
    B:J  =sum(B42,B49)*B80   <- as written in B86  fmt #,##0
        values: B=395.4895696, C=3141.186596, D=524.0020117, E=117.5076798, F=183.0266848, G=769.5456132, H=663.7424654, I=2643.667808, J=5792.623958
[87] A="Units of value generated per dollar spent"
    B:J  =B86/B17   <- as written in B87  fmt #,##0.000
        values: B=0.04849341664, C=0.06622639295, D=0.02872250333, E=0.03186348643, F=0.03306918591, G=0.01844798452, H=0.07254294311, I=0.1617259158, J=0.05681266224
[88] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:J  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B88  fmt #,##0.0
        values: B=14.45608168, C=19.74235293, D=8.562293257, E=9.498632897, F=9.858056737, G=5.499418058, H=21.62534182, I=48.21114311, J=16.93608211
[90] A="Supplemental intervention-level adjustments — VAS" [note]
[91] A="Outcomes included in our core model (above)"
[92]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Mortality effects
[93] A="Development effects"
[95] A="Supplemental intervention-level adjustments"
[96]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A96; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term consequences of reduced infec…
    B:J  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B96  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[97] A="Short-term anemia effects"
    B:J  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[98] A="Investment of income increases"
    B:J  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03
[99] A="Vision benefits"
    B:J  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[100] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B:J  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=0.18, C=0.18, D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18
[101] A="Interaction between VAS and vaccines"
    B:J  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[102] A="Effect on fertility"
    B:J  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified
[103] A="Treatment costs averted from prevention"
    B:J  =iferror(if(isblank($A103),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A103)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B103  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[104] A="Marginal funding goes to lower priority areas"
    B:J  =iferror(if(isblank($A104),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A104)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B104  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[105] A="Total adjustment factor"
    B:J  =1+sum(B95:B104)   <- as written in B105  fmt 0%
        values: B=1.525, C=1.525, D=1.525, E=1.525, F=1.525, G=1.525, H=1.525, I=1.525, J=1.525
[107] A="Results after supplemental intervention-level adjustments"
[109] A="Total units of value generated, after supplemental intervention-level adjustments"
    B:J  =B86*B105   <- as written in B109  fmt #,##0
        values: B=603.1215937, C=4790.309559, D=799.1030678, E=179.1992116, F=279.1156943, G=1173.55706, H=1012.20726, I=4031.593406, J=8833.751535
[110] A="Units of value generated per dollar spent, after supplemental intervention-level adjustments"
    B:J  =B109/B17   <- as written in B110  fmt #,##0.00
        values: B=0.07395246037, C=0.1009952492, D=0.04380181758, E=0.04859181681, F=0.05043050851, G=0.0281331764, H=0.1106279882, I=0.2466320216, J=0.08663930992
[112] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:J  =B110/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B112  fmt #,##0.0
        values: B=22.04552456, C=30.10708822, D=13.05749722, E=14.48541517, F=15.03353652, G=8.386612538, H=32.97864628, I=73.52199324, J=25.82752522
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
    B:J  ='Value of counterfactual spendin'!$B$45   <- as written in B138  fmt 0.00000
        values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842, G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842
[139] A="Other philanthropic actors supporting VAS campaigns"
    B:J  ='Value of counterfactual spendin'!$B$45   <- as written in B139  fmt 0.00000
        values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842, G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842
[140] A="Government financial"
    B:J  ='Value of counterfactual spendin'!$B$42   <- as written in B140  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557
[141] A="In-kind government"
    B:J  ='Value of counterfactual spendin'!$B$42   <- as written in B141  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557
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
        values: B=309.0903563, C=1842.536538, D=327.3347937, E=73.4049703, F=129.2069336, G=480.7215409, H=463.9325143, I=735.9873665, J=3618.549787
[185] A="Government in-kind"
    B:J  =B160*B$110   <- as written in B185  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[187] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[188] A="Donated vitamin A capsules"
    B:J  =B163*B$110   <- as written in B188  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[189] A="Other philanthropic actors"
    B:J  =B164*B$110   <- as written in B189  fmt #,##0
        values: B=309.0903563, C=1842.536538, D=327.3347937, E=73.4049703, F=129.2069336, G=480.7215409, H=463.9325143, I=735.9873665, J=3618.549787
[190] A="Government financial"
    B:J  =B165*B$110   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[191] A="Government in-kind"
    B:J  =B166*B$110   <- as written in B191  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[193] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[194] A="Donated vitamin A capsules"
    B:J  =B169*B$110   <- as written in B194  fmt #,##0
        values: B=-20.07682074, C=-169.3941619, D=-30.09362469, E=-6.748508466, F=-8.632988543, G=-44.19528236, H=-58.16042952, I=-69.91156451, J=-332.6724849
[195] A="Other philanthropic actors"
    B:J  =B170*B$110   <- as written in B195  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[196] A="Government financial"
    B:J  =B171*B$110   <- as written in B196  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[197] A="Government in-kind"
    B:J  =B172*B$110   <- as written in B197  fmt #,##0
        values: B=-141.0716473, C=-862.2560141, D=-153.1836079, E=-34.3514909, F=-59.07425237, G=-224.9643528, H=-223.7541188, I=-345.3852561, J=-1693.380974
[199] A="Scenario 4: Distributions would go unfunded"
[200] A="Donated vitamin A capsules"
    B:J  =B175*B$110   <- as written in B200  fmt #,##0
        values: B=-25.75024327, C=-282.3235071, D=-47.0962425, E=-10.56135293, F=-12.23681635, G=-69.16520548, H=-78.93093899, I=-244.8179222, J=-520.6293421
[201] A="Other philanthropic actors"
    B:J  =B176*B$110   <- as written in B201  fmt #,##0
        values: B=-6.472475737, C=-921.2679553, D=-166.5442247, E=-37.34761505, F=-53.93723599, G=-244.5856593, H=-165.6816285, I=-1841.310096, J=-1841.077027
[202] A="Government financial"
    B:J  =B177*B$110   <- as written in B202  fmt #,##0
        values: B=-80.87204025, C=-307.0886914, D=-18.39688663, E=-4.125509853, F=0, G=-27.01753635, H=0, I=0, J=-203.3699181
[203] A="Government in-kind"
    B:J  =B178*B$110   <- as written in B203  fmt #,##0
        values: B=-180.9364781, C=-1437.092868, D=-239.7309203, E=-53.75976349, F=-83.73470828, G=-352.067118, H=-303.6621779, I=-1209.478022, J=-2650.125461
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
        values: B=-21.19482038, C=-92.51498357, D=-37.89631232, E=-7.660537495, F=-12.99240007, G=-86.65063036, H=-21.26604402, I=-15.13274833, J=-211.7953791
[210] A="Government in-kind"
    B:J  =-B160*B141   <- as written in B210  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[212] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[213] A="Donated vitamin A capsules"
    B:J  =-B163*B138   <- as written in B213  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[214] A="Other philanthropic actors"
    B:J  =-B164*B139   <- as written in B214  fmt #,##0
        values: B=-23.56897031, C=-102.8781024, D=-42.14128943, E=-8.518636986, F=-14.4477512, G=-96.35685029, H=-23.6481721, I=-16.82785179, J=-235.5197597
[215] A="Government financial"
    B:J  =-B165*B140   <- as written in B215  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[216] A="Government in-kind"
    B:J  =-B166*B141   <- as written in B216  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[218] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[219] A="Donated vitamin A capsules"
    B:J  =-B169*B138   <- as written in B219  fmt #,##0
        values: B=1.530911536, C=9.458129907, D=3.874272373, E=0.7831635049, F=0.9653295458, G=8.858596595, H=2.964629132, I=1.598480489, J=21.65258137
[220] A="Other philanthropic actors"
    B:J  =-B170*B139   <- as written in B220  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[221] A="Government financial"
    B:J  =-B171*B140   <- as written in B221  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[222] A="Government in-kind"
    B:J  =-B172*B141   <- as written in B222  fmt #,##0
        values: B=9.673508617, C=43.29444727, D=17.73442347, E=3.584919154, F=5.94021001, G=40.55009256, H=10.2565886, I=7.10151885, J=99.11436526
[224] A="Scenario 4: Distributions would go unfunded"
[225] A="Donated vitamin A capsules"
    B:J  =-B175*B138   <- as written in B225  fmt #,##0
        values: B=1.96352525, C=15.76354448, D=6.063200199, E=1.225643595, F=1.368304882, G=13.86362121, H=4.023370581, I=5.597595688, J=33.88608828
[226] A="Other philanthropic actors"
    B:J  =-B176*B139   <- as written in B226  fmt #,##0
        values: B=0.4935436689, C=51.43903368, D=21.44100936, E=4.334185732, F=6.031191546, G=49.02527087, H=8.445339669, I=42.10030606, J=119.8297784
[227] A="Government financial"
    B:J  =-B177*B140   <- as written in B227  fmt #,##0
        values: B=5.545525223, C=15.41912719, D=2.129850462, E=0.4305379157, F=0, G=4.869943109, H=0, I=0, J=11.90333461
[228] A="Government in-kind"
    B:J  =-B178*B141   <- as written in B228  fmt #,##0
        values: B=12.40710386, C=72.15738756, D=27.75420764, E=5.610365105, F=8.419941555, G=63.46051739, H=13.91946683, I=24.8682618, J=155.113059
[230] A="Net units of value created by changes in spending by other actors in absence of HKI's spending"
[231] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =sum(B182:B185,B207:B210)   <- as written in B231  fmt #,##0
        values: B=287.8955359, C=1750.021554, D=289.4384813, E=65.74443281, F=116.2145336, G=394.0709106, H=442.6664702, I=720.8546182, J=3406.754408
[232] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =sum(B188:B191,B213:B216)   <- as written in B232  fmt #,##0
        values: B=285.521386, C=1739.658435, D=285.1935042, E=64.88633332, F=114.7591824, G=384.3646906, H=440.2843421, I=719.1595147, J=3383.030028
[233] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =sum(B194:B197,B219:B222)   <- as written in B233  fmt #,##0
        values: B=-149.9440479, C=-978.8975989, D=-161.6685367, E=-36.73191671, F=-60.80170135, G=-219.750946, H=-268.6933305, I=-406.5968213, J=-1905.286512
[234] A="Scenario 4: Distributions would go unfunded"
    B:J  =sum(B200:B203,B225:B228)   <- as written in B234  fmt #,##0
        values: B=-273.6215394, C=-2792.993929, D=-414.3800065, E=-94.19350898, F=-134.0893226, G=-561.6161666, H=-521.8865684, I=-3223.039876, J=-4894.469488
[236] A="Net units of value created by HKI's spending"
[237] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =B$8*B$109-B231   <- as written in B237  fmt #,##0
        values: B=21.19482038, C=92.51498357, D=37.89631232, E=7.660537495, F=12.99240007, G=86.65063036, H=21.26604402, I=15.13274833, J=211.7953791
[238] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =B$8*B$109-B232   <- as written in B238  fmt #,##0
        values: B=23.56897031, C=102.8781024, D=42.14128943, E=8.518636986, F=14.4477512, G=96.35685029, H=23.6481721, I=16.82785179, J=235.5197597
[239] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =B$8*B$109-B233   <- as written in B239  fmt #,##0
        values: B=459.0344042, C=2821.434137, D=489.0033304, E=110.136887, F=190.008635, G=700.472487, H=732.6258448, I=1142.584188, J=5523.836299
[240] A="Scenario 4: Distributions would go unfunded"
    B:J  =B$8*B$109-B234   <- as written in B240  fmt #,##0
        values: B=582.7118956, C=4635.530466, D=741.7148002, E=167.5984793, F=263.2962563, G=1042.337708, H=985.8190826, I=3959.027243, J=8513.019275
[241] A="Overall"
    B:J  =SUMPRODUCT(B237:B240,B144:B147)   <- as written in B241  fmt #,##0
        values: B=328.157359, C=1732.975411, D=354.5202204, E=89.72742706, F=137.1948347, G=397.4440466, H=519.6943302, I=804.6877767, J=3403.764807
[243] A="Results after leverage / funging adjustment"
[245] A="Total units of value generated, after accounting for leverage/funging"
    B:J  =B241   <- as written in B245  fmt #,##0
        values: B=328.157359, C=1732.975411, D=354.5202204, E=89.72742706, F=137.1948347, G=397.4440466, H=519.6943302, I=804.6877767, J=3403.764807
[246] A="Units of value generated per dollar spent by HKI"
    B:J  =B245/B16   <- as written in B246  fmt #,##0.00
        values: B=0.07851440071, C=0.09498985773, D=0.04743959495, E=0.05939677764, F=0.05354825074, G=0.02325954325, H=0.1239247875, I=0.2696537769, J=0.08149669104
[248] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:J  =B246/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B248  fmt #,##0.0
        values: B=23.40545725, C=28.31685696, D=14.14193322, E=17.70641726, F=15.96294797, G=6.933762981, H=36.94247539, I=80.38487067, J=24.29448994
[249] A="% change in cost-effectiveness from leverage and funging"
    B:J  =(B248-B112)/B112   <- as written in B249  fmt 0%
        values: B=0.06168747212, C=-0.05946211891, D=0.08305083126, E=0.2223617377, F=0.06182254215, G=-0.1732343721, H=0.1201938088, I=0.09334455086, J=-0.05935664632
[251] A="Cost per life saved estimates"
[252] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:J  =B83   <- as written in B252  fmt #,##0
        values: B=3.055243333, C=22.25467956, D=3.740383223, E=0.8125357261, F=1.38938699, G=4.628316503, H=5.130664756, I=20.56394298, J=43.08235758
[253] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:J  =sumif('Supplemental intervention-level'!$N$70:$N$80,"Yes",'Supplemental intervention-level'!$M$70:$M$80)   <- as written in B253  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[254] A="Funging adjustment"
    B:J  =if(B249<0,B249,0)   <- as written in B254  fmt 0%
        values: B=0, C=-0.05946211891, D=0, E=0, F=0, G=-0.1732343721, H=0, I=0, J=-0.05935664632
[255] A="Cost per life saved, after all adjustments"
    B:J  =B17/(B252*(1+B253)*(1+B254))   <- as written in B255  fmt "$"#,##0
        values: B=2629.907073, C=2232.538487, D=4805.388704, E=4471.615468, F=3924.656389, G=10740.23876, H=1756.971644, I=783.1678128, J=2478.789802
```
