# Helen Keller International

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International" | B="Burkina Faso" | C="Cameroon" | D="Côte d'Ivoire" | E="DRC" | F="Guinea" | G="Kenya" | H="Mali" | I="Niger" | J="Nigeria"
[5] A="Funding allocation"
[7] A="Percentage of total program costs covered by Helen Keller International" [note]
    B:J  entered values: B=0.5124843142, C=0.3846383026, D=0.4096277525, E=0.4096277525, F=0.4629153297, G=0.4096277525, H=0.4583374697, I=0.1825549584, J=0.4096277525  fmt 0%
[8] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" [note]
    B:J  entered values: B=0.042694945, C=0.05893638054, D=0.05893638054, E=0.05893638054, F=0.0438413769, G=0.05893638054, H=0.07797902873, I=0.06072485429, J=0.05893638054  fmt 0%
[9] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B:J  entered values: B=0.0107316266, C=0.1923190858, D=0.2084139473, E=0.2084139473, F=0.1932432934, G=0.2084139473, H=0.1636835015, I=0.4567201873, J=0.2084139473  fmt 0%
[10] A="Government financial costs as a percentage of total costs" [note]
    B:J  entered values: B=0.1340891142, C=0.06410623104, D=0.02302191966, E=0.02302191966, F=0, G=0.02302191966, H=0, I=0, J=0.02302191966  fmt 0%
[11] A="In-kind government costs as a percentage of total costs" [note]
    B:J  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3  fmt 0%
[13] A="Number of children covered with VAS with a hypothetical donation"
[15] A="Donation to Helen Keller International (arbitrary size)" [note]
    B:J  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000  fmt "$"#,##0
[16] A="Total amount spent on hypothetical program by all contributors" [note]
    B:J  =B15/B7   <- as written in B16  fmt "$"#,##0
        values: B=195127.9234, C=259984.5084, D=244124.0844, E=244124.0844, F=216022.226, G=244124.0844, H=218179.8491, I=547780.246, J=244124.0844
[17] A="Cost per child covered per supplementation round" [note]
    B:J  entered values: B=1.421093047, C=1.100629024, D=1.100629024, E=1.320754829, F=1.383932116, G=1.100629024, H=0.7780744449, I=0.9991541388, J=1.100629024  fmt "$"#,##0.00
[18] A="Supplementation rounds per year" [note]
    B:J  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2
[19] A="Cost per child covered per year"
    B:J  =B17*B18   <- as written in B19  fmt "$"#,##0.00
        values: B=2.842186094, C=2.201258049, D=2.201258049, E=2.641509658, F=2.767864232, G=2.201258049, H=1.55614889, I=1.998308278, J=2.201258049
[20] A="Total number of children covered in one year"
    B:J  =B16/B19   <- as written in B20  fmt #,##0
        values: B=68654.16863, C=118107.238, D=110902.0746, E=92418.39553, F=78046.53984, G=110902.0746, H=140204.9962, I=274121.9921, J=110902.0746
[22] A="Meta-analysis finding on relative rate of mortality reduction"
[24] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B:J  entered values: B=0.76, C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76  fmt #,##0.00
[25] A="Corresponding reduction in all-cause mortality rates"
    B:J  =1-B24   <- as written in B25  fmt 0%
        values: B=0.24, C=0.24, D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24
[26] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B:J  entered values: B=0.873, C=0.873, D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873  fmt 0%
[27] A="Reduction in all-cause mortality rates for all children treated"
    B:J  =B25/B26   <- as written in B27  fmt 0%
        values: B=0.2749140893, C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893
[29] A="Mortality reduction with hypothetical donation"
[31] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B:J  entered values: B=17.79775942, C=8.506840401, D=8.926637872, E=7.366092784, F=14.6682267, G=4.011194849, H=17.92903545, I=19.4057951, J=12.12803321  fmt 0.0
[32] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B:J  =(B31/1000)*B20   <- as written in B32  fmt #,##0
        values: B=1221.890376, C=1004.719424, D=989.9826592, E=680.7624764, F=1144.804339, G=444.8498304, H=2513.740347, I=5319.555213, J=1345.024044
[33] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B:J  =B32*B27   <- as written in B33  fmt #,##0
        values: B=335.9148801, C=276.2115256, D=272.1601812, E=187.1511963, F=314.7228425, G=122.295486, H=691.0626384, I=1462.420677, J=369.7660602
[34] A="Internal validity adjustment — VAS" [note]
    B:J  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85  fmt 0%
[35] A="External validity adjustment — VAS" [note]
    B:J  entered values: B=0.3459657365, C=0.7021238733, D=0.2923754014, E=0.4569165432, F=0.2739377251, G=0.6016117011, H=0.2814594166, I=0.7491392121, J=0.4435087594  fmt 0%
[36] A="Additional adjustment for baseline mortality rate and VAD prevalence estimates in Kenya" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0.4147102897, H=0, I=0, J=0  fmt 0%
[37] A="External validity adjustment (after additional adjustment)"
    B:J  =B35*(1-B36)   <- as written in B37  fmt 0%
        values: B=0.3459657365, C=0.7021238733, D=0.2923754014, E=0.4569165432, F=0.2739377251, G=0.3521171382, H=0.2814594166, I=0.7491392121, J=0.4435087594
[38] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B:F,H:J  =B33*B34*B35   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=98.78278307, C=164.8445003, D=67.6370009, E=72.68560601, F=73.28229059, H=165.330174, I=931.2231727, J=139.3953136
    G  =G33*G34*G37   <- as written in G38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=36.60298607
[39] A="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" [note]
    B:J  =index('Moral weights and discount rate'!$A$1:$V$39, match($A39, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B39  fmt #,##0
        values: B=118.7325895, C=118.7325895, D=118.7325895, E=118.7325895, F=118.7325895, G=118.7325895, H=118.7325895, I=118.7325895, J=118.7325895
[40] A="Total units of value from mortality reduction" [note]
    B:J  =B38*B39   <- as written in B40  fmt #,##0
        values: B=11728.73564, C=19572.41439, D=8030.716266, E=8630.150224, F=8700.996129, G=4345.967322, H=19630.07969, I=110566.5387, J=16550.76656
[42] A="Development benefits"
[43] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B:J  entered values: B=0.4651162791, C=0.4651162791, D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791  fmt 0%
[44] A="Units of value from development effects per treatment-year of SMC, Nigeria" [note]
    B:J  ='Malaria Consortium'!$C$117   <- as written in B44  fmt #,##0.00
        values: B=0.1031353429, C=0.1031353429, D=0.1031353429, E=0.1031353429, F=0.1031353429, G=0.1031353429, H=0.1031353429, I=0.1031353429, J=0.1031353429
[45] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B:J  =B43*B44   <- as written in B45  fmt #,##0.00
        values: B=0.04796992695, C=0.04796992695, D=0.04796992695, E=0.04796992695, F=0.04796992695, G=0.04796992695, H=0.04796992695, I=0.04796992695, J=0.04796992695
[47] A="Units of value from development benefits"
    B:J  =B45*B20*B34*B37   <- as written in B47  fmt #,##0
        values: B=968.4740419, C=3381.257427, D=1322.112722, E=1721.802324, F=871.7530617, G=1592.263049, H=1609.041538, I=8373.256437, J=2005.533196
[49] A="Initial results"
[50] A="Initial cost per life saved estimate"
    B:J  =B16/B38   <- as written in B50  fmt "$"#,##0
        values: B=1975.323202, C=1577.150029, D=3609.327456, E=3358.630378, F=2947.809414, G=6669.512806, H=1319.661402, I=588.2373442, J=1751.307687
[51] A="Total units of value generated"
    B:J  =sum(B40,B47)   <- as written in B51  fmt #,##0
        values: B=12697.20968, C=22953.67181, D=9352.828988, E=10351.95255, F=9572.749191, G=5938.230371, H=21239.12122, I=118939.7952, J=18556.29975
[52] A="Units of value generated per dollar spent"
    B:J  =B51/B16   <- as written in B52  fmt #,##0.00
        values: B=0.06507120794, C=0.08828861365, D=0.03831178318, E=0.04240447056, F=0.04431372348, G=0.0243246396, H=0.09734685081, I=0.2171304936, J=0.07601175362
[54] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:J  =B52/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B54  fmt #,##0.0
        values: B=19.39798765, C=26.31918926, D=11.42089598, E=12.64094247, F=13.21009842, G=7.251272469, H=29.01948603, I=64.72746959, J=22.65940813
[56] A="Percent of total units of value generated from mortality reduction"
    B:J  =B40/B51   <- as written in B56  fmt 0%
        values: B=0.9237254431, C=0.8526920898, D=0.8586403404, E=0.8336736653, F=0.9089338868, G=0.7318623648, H=0.9242416143, I=0.929600884, J=0.8919217073
[57] A="Percent of total units of value generated from development benefits"
    B:J  =B47/B51   <- as written in B57  fmt 0%
        values: B=0.07627455689, C=0.1473079102, D=0.1413596596, E=0.1663263347, F=0.09106611322, G=0.2681376352, H=0.07575838573, I=0.070399116, J=0.1080782927
[59] A="Supplemental charity-level adjustments — Helen Keller International" [note]
[61] A="Risk of wastage"
[62] A="Double treatment" [note]
    B:J  entered values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15  fmt 0%
[63] A="Ineffective goods" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[64] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[65] A="Total adjustment for risk of wastage"
    B:J  =SUM(B62:B64)   <- as written in B65  fmt 0%
        values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15
[67] A="Quality of monitoring and evaluation"
[68] A="Misappropriation without monitoring results" [note]
    B:J  entered values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06  fmt 0%
[69] A="False monitoring results" [note]
    B:J  entered values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03  fmt 0%
[70] A="Total adjustment for quality of monitoring and evaluation"
    B:J  =sum(B67:B69)   <- as written in B70  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[72] A="Confidence in funds being used for intended purpose"
[73] A="Change of priorities" [note]
    B:J  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05  fmt 0%
[74] A="Non-funding bottlenecks" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[75] A="Within-org fungibility" [note]
    B:J  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05  fmt 0%
[76] A="Total adjustment for confidence in funds being used for intended purpose"
    B:J  =sum(B73:B75)   <- as written in B76  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1
[78] A="Total adjustment factor"
    B:J  =1-sum(B65,B70,B76)   <- as written in B78  fmt 0%
        values: B=0.66, C=0.66, D=0.66, E=0.66, F=0.66, G=0.66, H=0.66, I=0.66, J=0.66
[80] A="Results after supplemental charity-level adjustments"
[81] A="Expected deaths averted in cohort due to program"
    B:J  =B38*B78   <- as written in B81  fmt #,##0
        values: B=65.19663682, C=108.7973702, D=44.64042059, E=47.97249997, F=48.36631179, G=24.15797081, H=109.1179148, I=614.607294, J=92.000907
[82] A="Cost per death averted, after supplemental charity-level adjustments"
    B:J  =B16/B81   <- as written in B82  fmt "$"#,##0
        values: B=2992.913943, C=2389.621256, D=5468.677963, E=5088.833906, F=4466.377899, G=10105.32243, H=1999.486972, I=891.2687034, J=2653.496496
[84] A="Total units of value generated"
    B:J  =sum(B40,B47)*B78   <- as written in B84  fmt #,##0
        values: B=8380.158387, C=15149.4234, D=6172.867132, E=6832.288682, F=6318.014466, G=3919.232045, H=14017.82001, I=78500.26481, J=12247.15784
[85] A="Units of value generated per dollar spent"
    B:J  =B84/B16   <- as written in B85  fmt #,##0.000
        values: B=0.04294699724, C=0.05827048501, D=0.0252857769, E=0.02798695057, F=0.0292470575, G=0.01605426214, H=0.06424892153, I=0.1433061258, J=0.05016775739
[86] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:J  =B85/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B86  fmt #,##0.0
        values: B=12.80267185, C=17.37066491, D=7.537791344, E=8.343022033, F=8.718664954, G=4.785839829, H=19.15286078, I=42.72012993, J=14.95520936
[88] A="Supplemental intervention-level adjustments — VAS" [note]
[89] A="Outcomes included in our core model (above)"
[90]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A90; the stored result is all the export keeps
        values: A=Mortality effects
[91] A="Development effects"
[93] A="Supplemental intervention-level adjustments"
[94]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A94; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term consequences of reduced infec…
    B:J  =iferror(if(isblank($A94),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A94)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B94  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[95] A="Short-term anemia effects"
    B:J  =iferror(if(isblank($A95),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A95)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B95  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[96] A="Investment of income increases"
    B:J  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B96  fmt 0%
        values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03
[97] A="Vision benefits"
    B:J  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09
[98] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B:J  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.18, C=0.18, D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18
[99] A="Interaction between VAS and vaccines"
    B:J  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[100] A="Effect on fertility"
    B:J  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified
[101] A="Treatment costs averted from prevention"
    B:J  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06
[102] A="Marginal funding goes to lower priority areas"
    B:J  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[103] A="Total adjustment factor"
    B:J  =1+sum(B93:B102)   <- as written in B103  fmt 0%
        values: B=1.525, C=1.525, D=1.525, E=1.525, F=1.525, G=1.525, H=1.525, I=1.525, J=1.525
[105] A="Results after supplemental intervention-level adjustments"
[107] A="Total units of value generated, after supplemental intervention-level adjustments"
    B:J  =B84*B103   <- as written in B107  fmt #,##0
        values: B=12779.74154, C=23102.87068, D=9413.622376, E=10419.24024, F=9634.972061, G=5976.828868, H=21377.17551, I=119712.9038, J=18676.9157
[108] A="Units of value generated per dollar spent, after supplemental intervention-level adjustments"
    B:J  =B107/B16   <- as written in B108  fmt #,##0.00
        values: B=0.06549417079, C=0.08886248964, D=0.03856080977, E=0.04268009962, F=0.04460176269, G=0.02448274976, H=0.09797960534, I=0.2185418418, J=0.07650583002
[110] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:J  =B108/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B110  fmt #,##0.0
        values: B=19.52407457, C=26.49026399, D=11.4951318, E=12.7231086, F=13.29596406, G=7.29840574, H=29.20811269, I=65.14819814, J=22.80669428
[112] A="Leverage/Funging adjustment" [note]
[114] A="Cost per treatment breakdown:"
[115] A="Helen Keller International"
    B:J  =B7*B17   <- as written in B115  fmt "$"#,##0.00
        values: B=0.7282878957, C=0.4233440797, D=0.4508481936, E=0.5410178322, F=0.6406433917, G=0.4508481936, H=0.3566206723, I=0.1824005422, J=0.4508481936
[116] A="Nutrition International (vitamin A capsule procurement)"
    B:J  =B8*B$17   <- as written in B116  fmt "$"#,##0.00
        values: B=0.06067348949, C=0.06486709102, D=0.06486709102, E=0.0778405092, F=0.06067348949, G=0.06486709102, H=0.06067348949, I=0.06067348949, J=0.06486709102
[117] A="Other philanthropic actors"
    B:J  =B9*B17   <- as written in B117  fmt "$"#,##0.00
        values: B=0.01525063994, C=0.2116719678, D=0.2293864395, E=0.2752637274, F=0.2674355998, G=0.2293864395, H=0.1273579496, I=0.4563338655, J=0.2293864395
[118] A="Government financial"
    B:J  =B10*B$17   <- as written in B118  fmt "$"#,##0.00
        values: B=0.1905531079, C=0.07055717853, D=0.02533859297, E=0.03040631156, F=0, G=0.02533859297, H=0, I=0, J=0.02533859297
[119] A="In-kind government"
    B:J  =B11*B$17   <- as written in B119  fmt "$"#,##0.00
        values: B=0.4263279142, C=0.3301887073, D=0.3301887073, E=0.3962264487, F=0.4151796348, G=0.3301887073, H=0.2334223335, I=0.2997462416, J=0.3301887073
[120] A="Total costs"
    B:J  =sum(B115:B119)   <- as written in B120  fmt "$"#,##0.00
        values: B=1.421093047, C=1.100629024, D=1.100629024, E=1.320754829, F=1.383932116, G=1.100629024, H=0.7780744449, I=0.9991541388, J=1.100629024
[121] A="CHECKSUM"
    B:J  =B120-B17   <- as written in B121  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[123] A="Total expenditure attributable to different actors:"
[124] A="Helen Keller International"
    B:J  =B7*B16   <- as written in B124  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000
[125] A="Nutrition International (vitamin A capsule procurement)"
    B:J  =B8*B$16   <- as written in B125  fmt "$"#,##0
        values: B=8330.975958, C=15322.54592, D=14387.78993, E=14387.78993, F=9470.711831, G=14387.78993, H=17013.45272, I=33263.87562, J=14387.78993
[126] A="Other philanthropic actors"
    B:J  =B9*B$16   <- as written in B126  fmt "$"#,##0
        values: B=2094.040013, C=49999.98298, D=50878.86406, E=50878.86406, F=41744.8464, G=50878.86406, H=35712.44167, I=250182.2966, J=50878.86406
[127] A="Government financial"
    B:J  =B10*B$16   <- as written in B127  fmt "$"#,##0
        values: B=26164.53041, C=16666.62696, D=5620.205057, E=5620.205057, F=0, G=5620.205057, H=0, I=0, J=5620.205057
[128] A="In-kind government"
    B:J  =B11*B$16   <- as written in B128  fmt "$"#,##0
        values: B=58538.37702, C=77995.35251, D=73237.22531, E=73237.22531, F=64806.66781, G=73237.22531, H=65453.95474, I=164334.0738, J=73237.22531
[129] A="Total expenditure"
    B:J  =sum(B124:B128)   <- as written in B129  fmt "$"#,##0
        values: B=195127.9234, C=259984.5084, D=244124.0844, E=244124.0844, F=216022.226, G=244124.0844, H=218179.8491, I=547780.246, J=244124.0844
[131] A="Upstream / downstream expenditure"
[132] A="Expenditure causally upstream of our donation" [note]
    B:J  =sum(B124,B126:B127)   <- as written in B132  fmt "$"#,##0
        values: B=128258.5704, C=166666.6099, D=156499.0691, E=156499.0691, F=141744.8464, G=156499.0691, H=135712.4417, I=350182.2966, J=156499.0691
[133] A="Expenditure causally downstream of our donation" [note]
    B:J  =sum(B125,B128)   <- as written in B133  fmt "$"#,##0
        values: B=66869.35298, C=93317.89843, D=87625.01524, E=87625.01524, F=74277.37964, G=87625.01524, H=82467.40747, I=197597.9494, J=87625.01524
[135] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[136] A="Nutrition International (vitamin A capsule procurement)"
    B:J  ='Value of counterfactual spendin'!$B$45   <- as written in B136  fmt 0.00000
        values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842, G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842
[137] A="Other philanthropic actors supporting VAS campaigns"
    B:J  ='Value of counterfactual spendin'!$B$45   <- as written in B137  fmt 0.00000
        values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842, G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842
[138] A="Government financial"
    B:J  ='Value of counterfactual spendin'!$B$42   <- as written in B138  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557
[139] A="In-kind government"
    B:J  ='Value of counterfactual spendin'!$B$42   <- as written in B139  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557
[141] A="Probability of scenarios in absence of HKI's spending"
[142] A="Scenario 1: Government costs would replace HKI's costs" [note]
    B:J  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1  fmt 0%
[143] A="Scenario 2: Other philanthropic actors would replace HKI's costs" [note]
    B:J  entered values: B=0.25, C=0.25, D=0.35, E=0.1, F=0.35, G=0.25, H=0.25, I=0.35, J=0.2  fmt 0%
[144] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B,D:J  =1-sum(B142:B143)   <- as written in B144  fmt 0%
        values: B=0.65, D=0.55, E=0.8, F=0.55, G=0.65, H=0.65, I=0.55, J=0.7
    C  entered values: C=0.6  fmt 0%
[145] A="Scenario 4: Distributions would go unfunded" [note]
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[147] A="What fraction of the program would still happen?"
[148] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1  fmt 0%
[149] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1  fmt 0%
[150] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =sum(B126:B127)/B132   <- as written in B150  fmt 0%
        values: B=0.2203250069, C=0.3999997958, D=0.3610185635, E=0.3610185635, F=0.2945069783, G=0.3610185635, H=0.2631478826, I=0.7144344503, J=0.3610185635
[151] A="Scenario 4: Distributions would go unfunded"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[153] A="Expected change in amount of funding spent on VAS by other actors in absence of HKI's spending"
[154] A="Scenario 1: Government costs would replace HKI's costs"
[155] A="Donated vitamin A capsules"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[156] A="Other philanthropic actors"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[157] A="Government financial"
    B:J  =B124   <- as written in B157  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000
[158] A="Government in-kind"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[160] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[161] A="Donated vitamin A capsules"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[162] A="Other philanthropic actors"
    B:J  =B124   <- as written in B162  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000
[163] A="Government financial"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[164] A="Government in-kind"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[166] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[167] A="Donated vitamin A capsules"
    B:J  =-B125*(1-B150)   <- as written in B167  fmt "$"#,##0
        values: B=-6495.453622, C=-9193.530681, D=-9193.530681, E=-9193.530681, F=-6681.521107, G=-9193.530681, H=-12536.39866, I=-9499.016926, J=-9193.530681
[168] A="Other philanthropic actors"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[169] A="Government financial"
    B:J  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt "$"#,##0
[170] A="Government in-kind"
    B:J  =-B128*(1-B150)   <- as written in B170  fmt "$"#,##0
        values: B=-45640.9087, C=-46797.22743, D=-46797.22743, E=-46797.22743, F=-45720.6519, G=-46797.22743, H=-48229.88514, I=-46928.15011, J=-46797.22743
[172] A="Scenario 4: Distributions would go unfunded"
[173] A="Donated vitamin A capsules"
    B:J  =-B125   <- as written in B173  fmt "$"#,##0
        values: B=-8330.975958, C=-15322.54592, D=-14387.78993, E=-14387.78993, F=-9470.711831, G=-14387.78993, H=-17013.45272, I=-33263.87562, J=-14387.78993
[174] A="Other philanthropic actors"
    B:J  =-B126   <- as written in B174  fmt "$"#,##0
        values: B=-2094.040013, C=-49999.98298, D=-50878.86406, E=-50878.86406, F=-41744.8464, G=-50878.86406, H=-35712.44167, I=-250182.2966, J=-50878.86406
[175] A="Government financial"
    B:J  =-B127   <- as written in B175  fmt "$"#,##0
        values: B=-26164.53041, C=-16666.62696, D=-5620.205057, E=-5620.205057, F=0, G=-5620.205057, H=0, I=0, J=-5620.205057
[176] A="Government in-kind"
    B:J  =-B128   <- as written in B176  fmt "$"#,##0
        values: B=-58538.37702, C=-77995.35251, D=-73237.22531, E=-73237.22531, F=-64806.66781, G=-73237.22531, H=-65453.95474, I=-164334.0738, J=-73237.22531
[178] A="Units of value generated by changes in amount of funding spent on VAS by other actors in absence of HKI's spending"
[179] A="Scenario 1: Government costs would replace philanthropic costs"
[180] A="Donated vitamin A capsules"
    B:J  =B155*B$108   <- as written in B180  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[181] A="Other philanthropic actors"
    B:J  =B156*B$108   <- as written in B181  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[182] A="Government financial"
    B:J  =B157*B$108   <- as written in B182  fmt #,##0
        values: B=6549.417079, C=8886.248964, D=3856.080977, E=4268.009962, F=4460.176269, G=2448.274976, H=9797.960534, I=21854.18418, J=7650.583002
[183] A="Government in-kind"
    B:J  =B158*B$108   <- as written in B183  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[185] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[186] A="Donated vitamin A capsules"
    B:J  =B161*B$108   <- as written in B186  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[187] A="Other philanthropic actors"
    B:J  =B162*B$108   <- as written in B187  fmt #,##0
        values: B=6549.417079, C=8886.248964, D=3856.080977, E=4268.009962, F=4460.176269, G=2448.274976, H=9797.960534, I=21854.18418, J=7650.583002
[188] A="Government financial"
    B:J  =B163*B$108   <- as written in B188  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[189] A="Government in-kind"
    B:J  =B164*B$108   <- as written in B189  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[191] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[192] A="Donated vitamin A capsules"
    B:J  =B167*B$108   <- as written in B192  fmt #,##0
        values: B=-425.4143489, C=-816.9600249, D=-354.5099877, E=-392.3808053, F=-298.0076188, G=-225.0829111, H=-1228.311393, I=-2075.932654, J=-703.3586956
[193] A="Other philanthropic actors"
    B:J  =B168*B$108   <- as written in B193  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[194] A="Government financial"
    B:J  =B169*B$108   <- as written in B194  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[195] A="Government in-kind"
    B:J  =B170*B$108   <- as written in B195  fmt #,##0
        values: B=-2989.213469, C=-4158.518138, D=-1804.538985, E=-1997.310329, F=-2039.221666, G=-1145.724809, H=-4725.545112, I=-10255.76436, J=-3580.260728
[197] A="Scenario 4: Distributions would go unfunded"
[198] A="Donated vitamin A capsules"
    B:J  =B173*B$108   <- as written in B198  fmt #,##0
        values: B=-545.6303622, C=-1361.599578, D=-554.8048306, E=-614.0723077, F=-422.4104415, G=-352.2526606, H=-1666.971383, I=-7269.548643, J=-1100.749811
[199] A="Other philanthropic actors"
    B:J  =B174*B$108   <- as written in B199  fmt #,##0
        values: B=-137.1474142, C=-4443.12297, D=-1961.930198, E=-2171.514987, F=-1861.893732, G=-1245.654497, H=-3499.090941, I=-54675.29987, J=-3892.529725
[200] A="Government financial"
    B:J  =B175*B$108   <- as written in B200  fmt #,##0
        values: B=-1713.624223, C=-1481.037966, D=-216.719658, E=-239.8709117, F=0, G=-137.598074, H=0, I=0, J=-429.9784528
[201] A="Government in-kind"
    B:J  =B176*B$108   <- as written in B201  fmt #,##0
        values: B=-3833.922462, C=-6930.861204, D=-2824.086713, E=-3125.772072, F=-2890.491618, G=-1793.04866, H=-6413.152653, I=-35913.87115, J=-5603.074711
[203] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of HKI's spending"
[204] A="Scenario 1: Government costs would replace philanthropic costs"
[205] A="Donated vitamin A capsules"
    B:J  =-B155*B136   <- as written in B205  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[206] A="Other philanthropic actors"
    B:J  =-B156*B137   <- as written in B206  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[207] A="Government financial"
    B:J  =-B157*B138   <- as written in B207  fmt #,##0
        values: B=-507.1038557, C=-507.1038557, D=-507.1038557, E=-507.1038557, F=-507.1038557, G=-507.1038557, H=-507.1038557, I=-507.1038557, J=-507.1038557
[208] A="Government in-kind"
    B:J  =-B158*B139   <- as written in B208  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[210] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[211] A="Donated vitamin A capsules"
    B:J  =-B161*B136   <- as written in B211  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[212] A="Other philanthropic actors"
    B:J  =-B162*B137   <- as written in B212  fmt #,##0
        values: B=-563.9073842, C=-563.9073842, D=-563.9073842, E=-563.9073842, F=-563.9073842, G=-563.9073842, H=-563.9073842, I=-563.9073842, J=-563.9073842
[213] A="Government financial"
    B:J  =-B163*B138   <- as written in B213  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[214] A="Government in-kind"
    B:J  =-B164*B139   <- as written in B214  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[216] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[217] A="Donated vitamin A capsules"
    B:J  =-B167*B136   <- as written in B217  fmt #,##0
        values: B=36.62834261, C=51.84299838, D=51.84299838, E=51.84299838, F=37.6775909, G=51.84299838, H=70.69367778, I=53.56565787, J=51.84299838
[218] A="Other philanthropic actors"
    B:J  =-B168*B137   <- as written in B218  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[219] A="Government financial"
    B:J  =-B169*B138   <- as written in B219  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[220] A="Government in-kind"
    B:J  =-B170*B139   <- as written in B220  fmt #,##0
        values: B=231.4468077, C=237.3105447, D=237.3105447, E=237.3105447, F=231.8511886, G=237.3105447, H=244.5756071, I=237.9744586, J=237.3105447
[222] A="Scenario 4: Distributions would go unfunded"
[223] A="Donated vitamin A capsules"
    B:J  =-B173*B136   <- as written in B223  fmt #,##0
        values: B=46.9789886, C=86.40496789, D=81.13380986, E=81.13380986, F=53.40604335, G=81.13380986, H=95.94011622, I=187.5774509, J=81.13380986
[224] A="Other philanthropic actors"
    B:J  =-B174*B137   <- as written in B224  fmt #,##0
        values: B=11.80844626, C=281.9535961, D=286.9096714, E=286.9096714, F=235.4022714, G=286.9096714, H=201.3850956, I=1410.796444, J=286.9096714
[225] A="Government financial"
    B:J  =-B175*B138   <- as written in B225  fmt #,##0
        values: B=132.6813425, C=84.51710793, D=28.50027654, E=28.50027654, F=0, G=28.50027654, H=0, I=0, J=28.50027654
[226] A="Government in-kind"
    B:J  =-B176*B139   <- as written in B226  fmt #,##0
        values: B=296.8503669, C=395.5174398, D=371.3887933, E=371.3887933, F=328.6371112, G=371.3887933, H=331.9195282, I=833.3444243, J=371.3887933
[228] A="Net units of value created by changes in spending by other actors in absence of HKI's spending"
[229] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =sum(B180:B183,B205:B208)   <- as written in B229  fmt #,##0
        values: B=6042.313223, C=8379.145108, D=3348.977121, E=3760.906106, F=3953.072413, G=1941.17112, H=9290.856678, I=21347.08032, J=7143.479147
[230] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =sum(B186:B189,B211:B214)   <- as written in B230  fmt #,##0
        values: B=5985.509695, C=8322.341579, D=3292.173593, E=3704.102578, F=3896.268884, G=1884.367592, H=9234.05315, I=21290.27679, J=7086.675618
[231] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =sum(B192:B195,B217:B220)   <- as written in B231  fmt #,##0
        values: B=-3146.552668, C=-4686.32462, D=-1869.895429, E=-2100.537591, F=-2067.700505, G=-1081.654177, H=-5638.58722, I=-12040.15689, J=-3994.46588
[232] A="Scenario 4: Distributions would go unfunded"
    B:J  =sum(B198:B201,B223:B226)   <- as written in B232  fmt #,##0
        values: B=-5742.005318, C=-13368.22861, D=-4789.608849, E=-5383.297727, F=-4557.350366, G=-2760.621341, H=-10949.97024, I=-95427.00135, J=-10258.40015
[234] A="Net units of value created by HKI's spending"
[235] A="Scenario 1: Government costs would replace HKI's costs"
    B:J  =B$7*B$107-B229   <- as written in B235  fmt #,##0
        values: B=507.1038557, C=507.1038557, D=507.1038557, E=507.1038557, F=507.1038557, G=507.1038557, H=507.1038557, I=507.1038557, J=507.1038557
[236] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:J  =B$7*B$107-B230   <- as written in B236  fmt #,##0
        values: B=563.9073842, C=563.9073842, D=563.9073842, E=563.9073842, F=563.9073842, G=563.9073842, H=563.9073842, I=563.9073842, J=563.9073842
[237] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:J  =B$7*B$107-B231   <- as written in B237  fmt #,##0
        values: B=9695.969747, C=13572.57358, D=5725.976406, E=6368.547553, F=6527.876774, G=3529.929153, H=15436.54775, I=33894.34107, J=11645.04888
[238] A="Scenario 4: Distributions would go unfunded"
    B:J  =B$7*B$107-B232   <- as written in B238  fmt #,##0
        values: B=12291.4224, C=22254.47757, D=8645.689825, E=9651.307689, F=9017.526635, G=5208.896317, H=20747.93077, I=117281.1855, J=17908.98315
[239] A="Overall"
    B:J  =SUMPRODUCT(B235:B238,B142:B145)   <- as written in B239  fmt #,##0
        values: B=6494.067567, C=8335.231382, D=3397.364993, E=5201.939167, F=3838.410196, G=2486.141181, H=10225.44327, I=18889.96556, J=8315.02608
[241] A="Results after leverage / funging adjustment"
[243] A="Total units of value generated, after accounting for leverage/funging"
    B:J  =B239   <- as written in B243  fmt #,##0
        values: B=6494.067567, C=8335.231382, D=3397.364993, E=5201.939167, F=3838.410196, G=2486.141181, H=10225.44327, I=18889.96556, J=8315.02608
[244] A="Units of value generated per dollar spent by HKI"
    B:J  =B243/B15   <- as written in B244  fmt #,##0.00
        values: B=0.06494067567, C=0.08335231382, D=0.03397364993, E=0.05201939167, F=0.03838410196, G=0.02486141181, H=0.1022544327, I=0.1888996556, J=0.0831502608
[246] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:J  =B244/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B246  fmt #,##0.0
        values: B=19.35907546, C=24.84765852, D=10.12768109, E=15.50718896, F=11.44245449, G=7.411286413, H=30.48245585, I=56.31174374, J=24.7874257
[247] A="% change in cost-effectiveness from leverage and funging"
    B:J  =(B246-B110)/B110   <- as written in B247  fmt 0%
        values: B=-0.008451059296, C=-0.0620078938, D=-0.1189591158, E=0.2188207649, F=-0.1394039239, G=0.01546648366, H=0.04362976728, I=-0.1356362056, J=0.08684868561
[249] A="Cost per life saved estimates"
[250] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:J  =B81   <- as written in B250  fmt #,##0
        values: B=65.19663682, C=108.7973702, D=44.64042059, E=47.97249997, F=48.36631179, G=24.15797081, H=109.1179148, I=614.607294, J=92.000907
[251] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:J  =sumif('Supplemental intervention-level'!$N$69:$N$79,"Yes",'Supplemental intervention-level'!$M$69:$M$79)   <- as written in B251  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015
[252] A="Funging adjustment"
    B:J  =if(B247<0,B247,0)   <- as written in B252  fmt 0%
        values: B=-0.008451059296, C=-0.0620078938, D=-0.1189591158, E=0, F=-0.1394039239, G=0, H=0, I=-0.1356362056, J=0
[253] A="Cost per life saved, after all adjustments"
    B:J  =B16/(B250*(1+B251)*(1+B252))   <- as written in B253  fmt "$"#,##0
        values: B=2973.81558, C=2509.942931, D=6115.334894, E=5013.629464, F=5113.167997, G=9955.982693, H=1969.937904, I=1015.888507, J=2614.282262
```
