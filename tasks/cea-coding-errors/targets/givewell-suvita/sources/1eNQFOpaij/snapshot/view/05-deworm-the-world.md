# Deworm the World

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | B="Kenya" | C="Pakistan" | D="Lagos, Nigeria" | E="Oyo, Nigeria" | F="Ogun, Nigeria" | G="Rivers, Nigeria" | H="Cross River, Nigeria"
[5] A="Long-term income effects from deworming"
[7] A="Treatment effect of deworming on ln(income) in the Miguel and Kremer 2004 study population" [note]
    B:H  entered values: B=0.109, C=0.109, D=0.109, E=0.109, F=0.109, G=0.109, H=0.109  fmt #,##0.000
[8] A="Coverage in the treatment group (Miguel and Kremer)" [note]
    B:H  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75  fmt 0%
[9] A="Coverage in the control group (Miguel and Kremer)" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[10] A="Estimated treatment effect on the treated" [note]
    B:H  =B7/((B8-B9)-B9*B7)   <- as written in B10  fmt #,##0.000
        values: B=0.1569361457, C=0.1569361457, D=0.1569361457, E=0.1569361457, F=0.1569361457, G=0.1569361457, H=0.1569361457
[11] A="Replicability adjustment for deworming" [note]
    B:H  entered values: B=0.13, C=0.13, D=0.13, E=0.13, F=0.13, G=0.13, H=0.13  fmt 0%
[12] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs" [note]
    B:H  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9  fmt 0%
[13] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B:H  entered values: B=2.41, C=2.41, D=2.41, E=2.41, F=2.41, G=2.41, H=2.41  fmt #,##0.00
[14] A="Estimated annual treatment effect on the treated after adjustments"
    B:H  =B10*B11/B13*B12   <- as written in B14  fmt #,##0.00000
        values: B=0.007618891721, C=0.007618891721, D=0.007618891721, E=0.007618891721, F=0.007618891721, G=0.007618891721, H=0.007618891721
[16] A="Discount rate"
    B:H  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B16  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[17] A="Average number of years between deworming and the beginning of long-term benefits" [note]
    B:H  entered values: B=8, C=8, D=8, E=8, F=8, G=8, H=8  fmt #,##0
[18] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)"
    B:H  =B14/(1+B16)^B17   <- as written in B18  fmt 0.000
        values: B=0.005567049553, C=0.005567049553, D=0.005567049553, E=0.005567049553, F=0.005567049553, G=0.005567049553, H=0.005567049553
[19] A="Duration of long-term benefits of deworming (in years)" [note]
    B:H  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40  fmt #,##0
[21] A="Present value of lifetime benefits from a year of deworming (in terms of increases in ln(income))"
    B:H  =pv(B16,B19,-B18,,1)   <- as written in B21  fmt 0.000
        values: B=0.1145948471, C=0.1145948471, D=0.1145948471, E=0.1145948471, F=0.1145948471, G=0.1145948471, H=0.1145948471
[23] A="Multiplier for resource sharing within households" [note]
    B:H  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2  fmt #,##0
[25] A="Adjusted long-term benefits per year of deworming per person assigned to treatment in terms of ln(consumption)"
    B:H  =B23*B21   <- as written in B25  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943
[27] A="Funding allocation"
[29] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:H  entered values: B=0.3025394225, C=0.3567755983, D=0.04274711779, E=0.1023037306, F=0.09573907075, G=0.09989506006, H=0  fmt 0%
[30] A="Percentage of total costs covered by Deworm the World" [note]
    B:H  entered values: B=0.6105460036, C=0.6615351534, D=0.6062993536, E=0.589803699, F=0.6270353205, G=0.6220757006, H=0.5894016136  fmt 0%
[31] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:H  entered values: B=0.02150123117, C=0, D=0.01847612766, E=0.01217006489, F=0, G=0.02311365514, H=0.03518976883  fmt 0%
[32] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:H  entered values: B=0.003330029243, C=0, D=0.0003790082282, E=0, F=0, G=0, H=0  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B:H  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3  fmt 0%
[34] A="Percentage of total costs covered by drug donations" [note]
    B:H  entered values: B=0.06462273601, C=0.03846484661, D=0.07484545534, E=0.0980261853, F=0.07296462213, G=0.05481063817, H=0.07390065144  fmt 0%
[36] A="Number of children dewormed per year"
[38] A="Donation to Deworm the World (arbitrary size)" [note]
    B:H  =if(100000*B29<>0,100000*B29,0.01)   <- as written in B38  fmt "$"#,##0
        values: B=30253.94225, C=35677.55983, D=4274.711779, E=10230.37306, F=9573.907075, G=9989.506006, H=0.01
[39] A="Total spending by all contributors" [note]
    B:H  =B38/B30   <- as written in B39  fmt "$"#,##0
        values: B=49552.27301, C=53931.46478, D=7050.497009, E=17345.3864, F=15268.52916, G=16058.34466, H=0.01696636007
[40] A="Proportion of deworming going to children — DtW" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[41] A="Worm burden adjustment — DtW" [note]
    B:G  entered values: B=0.178456373, C=0.02913396089, D=0.07004960108, E=0.110400789, F=0.178456373, G=0.08326108198  fmt 0.0%
    H  entered values: H=0.1233821399  fmt 0.00%
[42] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:H  =B25*B40*B41   <- as written in B42  fmt 0.00000
        values: B=0.04090036157, C=0.006677203589, D=0.01605464665, E=0.02530272308, F=0.04090036157, G=0.01908258192, H=0.02827791492
[43] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A43,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B43  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[44] A="Units of value from each year of deworming — DtW"
    B:H  =(B42*B43)   <- as written in B44  fmt 0.0000
        values: B=0.0590067488, C=0.009633168504, D=0.02316195911, E=0.0365041131, F=0.0590067488, G=0.02753034631, H=0.04079640762
[45] A="Cost per child dewormed (per year) — DtW" [note]
    B:H  entered values: B=0.6555847527, C=0.6229606886, D=0.9687729239, E=0.8573351642, F=1.518246103, G=0.7480077174, H=1.161227598  fmt "$"#,##0.00
[46] A="Total number of children dewormed (per year) — DtW"
    B:H  =B39/B45   <- as written in B46  fmt #,##0
        values: B=75584.84666, C=86572.82196, D=7277.76018, E=20231.74498, F=10056.68918, G=21468.15372, H=0.01461071033
[47] A="Percentage of children dewormed (per year) in each country"
    B:H  =B46/sum($B$46:$G$46)   <- as written in B47  fmt 0%
        values: B=0.3417159796, C=0.3913921635, D=0.03290245412, E=0.09146688601, F=0.04546587772, G=0.09705663904, H=6.605441983e-08
[49] A="Intuition check"
[51] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B:H  =product(B11:B12,B41)   <- as written in B51  fmt 0.00%
        values: B=0.02087939564, C=0.003408673424, D=0.008195803326, E=0.01291689231, F=0.02087939564, G=0.009741546592, H=0.01443571037
[53] A="Initial results"
[55]
    A:H  =A42   <- as written in A55  fmt 0.000
        values: A=Present value of lifetime benefits from …, B=0.04090036157, C=0.006677203589, D=0.01605464665, E=0.02530272308, F=0.04090036157, G=0.01908258192, H=0.02827791492
[56]
    A:H  =A43   <- as written in A56  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[57]
    A:H  =A46   <- as written in A57  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, B=75584.84666, C=86572.82196, D=7277.76018, E=20231.74498, F=10056.68918, G=21468.15372, H=0.01461071033
[58] A="Total units of value generated"
    B:H  =product(B55:B57)   <- as written in B58  fmt #,##0
        values: B=4460.01606, C=833.9705818, D=168.5671837, E=738.5419069, F=593.4125323, G=591.0257065, H=0.0005960644945
[59] A="Units of value generated per dollar spent"
    B:H  =B58/B39   <- as written in B59  fmt #,##0.00
        values: B=0.09000628608, C=0.01546352552, D=0.02390855333, E=0.0425785791, F=0.03886507509, G=0.03680489608, H=0.03513213748
[61] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B59/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B61  fmt #,##0.0
        values: B=26.83123429, C=4.609738877, D=7.127235483, E=12.69284493, F=11.58583451, G=10.9716869, H=10.47303086
[63] A="Supplemental charity-level adjustments — Deworm the World" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[67] A="Ineffective goods" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[69] A="Total adjustment for risk of wastage"
    B:H  =SUM(B66:B68)   <- as written in B69  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[71] A="Quality of monitoring and evaluation"
[72] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01  fmt 0%
[73] A="False monitoring results" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[74] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B71:B73)   <- as written in B74  fmt 0%
        values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[78] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[79] A="Within-org fungibility" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B77:B79)   <- as written in B80  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[82] A="Total adjustment factor"
    B:H  =1-sum(B69,B74,B80)   <- as written in B82  fmt 0%
        values: B=0.92, C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92
[84] A="Results after supplemental charity-level adjustments"
[86] A="Total units of value generated"
    B:H  =B58*B82   <- as written in B86  fmt #,##0
        values: B=4103.214775, C=767.2529353, D=155.081809, E=679.4585543, F=545.9395298, G=543.74365, H=0.0005483793349
[87] A="Units of value per dollar spent"
    B:H  =B86/B39   <- as written in B87  fmt #,##0.00
        values: B=0.08280578319, C=0.01422644348, D=0.02199586906, E=0.03917229277, F=0.03575586908, G=0.0338605044, H=0.03232156648
[88] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B88  fmt 0.0
        values: B=24.68473555, C=4.240959767, D=6.557056644, E=11.67741733, F=10.65896775, G=10.09395195, H=9.635188394
[90] A="Supplemental intervention-level adjustments — Deworming" [note]
[91] A="Outcomes included in our core model (above)"
[92]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Developmental effects
[94] A="Supplemental intervention-level adjustments"
[95]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled",'Supplemental intervention-level'!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A95; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:H  =iferror(if(isblank($A95),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A95)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B95  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008
[96] A="HIV reduction"
    B:H  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B96  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[97] A="Possible increases in diseases of affluence (harms of deworming)"
    B:H  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[98] A="Averted mortality"
    B:H  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035
[99] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[100] A="Investment of income increases"
    B:H  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[101] A="Non-income long-run benefits of deworming"
    B:H  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[102] A="Drug resistance"
    B:H  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[103] A="Unprogrammed deworming"
    B:H  =iferror(if(isblank($A103),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A103)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B103  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14
[104] A="Marginal funding goes to lower priority areas"
    B:H  =iferror(if(isblank($A104),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A104)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B104  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[105] A="General equilibrium effects"
    B:H  =iferror(if(isblank($A105),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A105)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B105  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03
[106]
    B:H  =iferror(if(isblank($A106),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A106)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B106  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=
[107]
    B:H  =iferror(if(isblank($A107),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A107)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B107  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=
[108] A="Total adjustment factor"
    B:H  =1+sum(B94:B107)   <- as written in B108  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073
[110] A="Results after supplemental intervention-level adjustments"
[112] A="Total units of value generated"
    B:H  =B86*B108   <- as written in B112  fmt #,##0
        values: B=4402.749454, C=823.2623995, D=166.4027811, E=729.0590288, F=585.7931154, G=583.4369365, H=0.0005884110263
[113] A="Units of value per dollar spent"
    B:H  =B112/B39   <- as written in B113  fmt #,##0.00
        values: B=0.08885060537, C=0.01526497385, D=0.0236015675, E=0.04203187014, F=0.03836604753, G=0.03633232122, H=0.03468104084
[114] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B113/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B114  fmt #,##0.0
        values: B=26.48672124, C=4.55054983, D=7.03572178, E=12.5298688, F=11.4370724, G=10.83081044, H=10.33855715
[116] A="Leverage/Funging adjustment" [note]
[118] A="Cost per treatment breakdown:" [note]
[119] A="Deworm the World"
    B:H  =B30*B$45   <- as written in B119  fmt "$"#,##0.00
        values: B=0.4002646508, C=0.4121103947, D=0.5873663975, E=0.5056594511, F=0.9519939317, G=0.4653174248, H=0.68442942
[120] A="Other philanthropic actors"
    B:H  =B31*B$45   <- as written in B120  fmt "$"#,##0.00
        values: B=0.01409587932, C=0, D=0.01789917221, E=0.01043382458, F=0, G=0.01728919242, H=0.04086333073
[121] A="Government financial costs"
    B:H  =B32*B$45   <- as written in B121  fmt "$"#,##0.00
        values: B=0.002183116398, C=0, D=0.0003671729094, E=0, F=0, G=0, H=0
[122] A="Government in-kind costs"
    B:H  =B33*B$45   <- as written in B122  fmt "$"#,##0.00
        values: B=0.1966754258, C=0.1868882066, D=0.2906318772, E=0.2572005493, F=0.4554738309, G=0.2244023152, H=0.3483682794
[123] A="Drug donations"
    B:H  =B34*B$45   <- as written in B123  fmt "$"#,##0.00
        values: B=0.04236568041, C=0.02396208733, D=0.07250825061, E=0.08404129567, F=0.1107782532, G=0.04099878035, H=0.08581547597
[124] A="Total costs"
    B:H  =sum(B119:B123)   <- as written in B124  fmt "$"#,##0.00
        values: B=0.6555847527, C=0.6229606886, D=0.9687728704, E=0.8573351206, F=1.518246016, G=0.7480077128, H=1.159476506
[125] A="CHECKSUM"
    B:H  =(B124-B45)/B124   <- as written in B125  fmt 0.00%
        values: B=0, C=0, D=-5.518990867e-08, E=-5.080634398e-08, F=-5.740709758e-08, G=-6.107902757e-09, H=-0.001510243535
[127] A="Total expenditure attributable to different actors:"
[128] A="Deworm the World"
    B:H  =B30*B$39   <- as written in B128  fmt "$"#,##0
        values: B=30253.94225, C=35677.55983, D=4274.711779, E=10230.37306, F=9573.907075, G=9989.506006, H=0.01
[129] A="Other philanthropic actors"
    B:H  =B31*B$39   <- as written in B129  fmt "$"#,##0
        values: B=1065.434877, C=0, D=130.2658828, E=211.0944781, F=0, G=371.1670406, H=0.0005970422886
[130] A="Government financial costs"
    B:H  =B32*B$39   <- as written in B130  fmt "$"#,##0
        values: B=165.0105182, C=0, D=2.672196379, E=0, F=0, G=0, H=0
[131] A="Government in-kind costs"
    B:H  =B33*B$39   <- as written in B131  fmt "$"#,##0
        values: B=14865.6819, C=16179.43943, D=2115.149103, E=5203.61592, F=4580.558748, G=4817.503399, H=0.00508990802
[132] A="Drug donations"
    B:H  =B34*B$39   <- as written in B132  fmt "$"#,##0
        values: B=3202.203457, C=2074.46552, D=527.697659, E=1700.302061, F=1114.062461, G=880.1681189, H=0.001253825062
[133] A="Total expenditure"
    B:H  =sum(B128:B132)   <- as written in B133  fmt "$"#,##0
        values: B=49552.27301, C=53931.46478, D=7050.49662, E=17345.38552, F=15268.52828, G=16058.34456, H=0.01694077537
[135] A="Upstream / downstream expenditure"
[136] A="Expenditure causally upstream of our donation" [note]
    B:H  =sum(B128:B129,B130)   <- as written in B136  fmt "$"#,##0
        values: B=31484.38765, C=35677.55983, D=4407.649858, E=10441.46754, F=9573.907075, G=10360.67305, H=0.01059704229
[137] A="Expenditure causally downstream of our donation" [note]
    B:H  =sum(B132,B131)   <- as written in B137  fmt "$"#,##0
        values: B=18067.88536, C=18253.90495, D=2642.846762, E=6903.917982, F=5694.621209, G=5697.671518, H=0.006343733081
[139] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[140] A="Domestic government financial costs"
    B:H  ='Value of counterfactual spendin'!$B$41   <- as written in B140  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176
[141] A="Domestic government in-kind costs"
    B:H  ='Value of counterfactual spendin'!$B$41   <- as written in B141  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176
[142] A="Donated drug costs"
    B:H  ='Value of counterfactual spendin'!$B$43   <- as written in B142  fmt 0.000
        values: B=0.004574585574, C=0.004574585574, D=0.004574585574, E=0.004574585574, F=0.004574585574, G=0.004574585574, H=0.004574585574
[144] A="Probability of scenarios in absence of philanthropic spending" [note]
[145] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[146] A="Scenario 3: Government financial costs would stay the same" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[147] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[149] A="What fraction of the program would still happen?"
[150] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =1   <- as written in B150  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1
[151] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B130/B136   <- as written in B151  fmt 0.0%
        values: B=0.005241026759, C=0, D=0.000606263307, E=0, F=0, G=0, H=0
[152] A="Scenario 4: Distributions would go unfunded"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[154] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[155] A="Scenario 1: Government costs would replace philanthropic costs"
[156] A="Government financial"
    B:H  =sum(B128:B129)   <- as written in B156  fmt "$"#,##0
        values: B=31319.37713, C=35677.55983, D=4404.977662, E=10441.46754, F=9573.907075, G=10360.67305, H=0.01059704229
[157] A="Government in-kind"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[158] A="Donated drugs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[160] A="Scenario 3: Government financial costs would stay the same"
[161] A="Government financial"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[162] A="Government in-kind" [note]
    B:H  =(B131-B151*B131)*-1   <- as written in B162  fmt "$"#,##0
        values: B=-14787.77047, C=-16179.43943, D=-2113.866765, E=-5203.61592, F=-4580.558748, G=-4817.503399, H=-0.00508990802
[163] A="Donated drugs" [note]
    B:H  =(B132-B151*B132)*-1   <- as written in B163  fmt "$"#,##0
        values: B=-3185.420623, C=-2074.46552, D=-527.3777352, E=-1700.302061, F=-1114.062461, G=-880.1681189, H=-0.001253825062
[165] A="Scenario 4: Distributions would go unfunded"
[166] A="Government financial"
    B:H  =-B130   <- as written in B166  fmt "$"#,##0
        values: B=-165.0105182, C=0, D=-2.672196379, E=0, F=0, G=0, H=0
[167] A="Government in-kind" [note]
    B:H  =-B131   <- as written in B167  fmt "$"#,##0
        values: B=-14865.6819, C=-16179.43943, D=-2115.149103, E=-5203.61592, F=-4580.558748, G=-4817.503399, H=-0.00508990802
[168] A="Donated drugs" [note]
    B:H  =-B132   <- as written in B168  fmt "$"#,##0
        values: B=-3202.203457, C=-2074.46552, D=-527.697659, E=-1700.302061, F=-1114.062461, G=-880.1681189, H=-0.001253825062
[170] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[171] A="Scenario 1: Government costs would replace philanthropic costs"
[172] A="Government financial"
    B:H  =B156*B$113   <- as written in B172  fmt #,##0
        values: B=2782.745618, C=544.6170178, D=103.9643776, E=438.8744077, F=367.3129739, G=376.4273012, H=0.0003675164564
[173] A="Government in-kind"
    B:H  =B157*B$113   <- as written in B173  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[174] A="Donated drugs"
    B:H  =B158*B$113   <- as written in B174  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[176] A="Scenario 3: Government financial costs would stay the same"
[177] A="Government financial"
    B:H  =B161*B$113   <- as written in B177  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[178] A="Government in-kind"
    B:H  =B162*B$113   <- as written in B178  fmt #,##0
        values: B=-1313.902358, C=-246.9787199, D=-49.89056915, E=-218.7177086, F=-175.7379346, G=-175.0310809, H=-0.0001765233079
[179] A="Donated drugs"
    B:H  =B163*B$113   <- as written in B179  fmt #,##0
        values: B=-283.0265507, C=-31.66666192, D=-12.44694122, E=-71.46687545, F=-42.74217331, G=-31.97855082, H=-4.348395816e-05
[181] A="Scenario 4: Distributions would go unfunded"
[182] A="Government financial"
    B:H  =B166*B$113   <- as written in B182  fmt #,##0
        values: B=-14.66128443, C=0, D=-0.06306802321, E=0, F=0, G=0, H=0
[183] A="Government in-kind"
    B:H  =B167*B$113   <- as written in B183  fmt #,##0
        values: B=-1320.824836, C=-246.9787199, D=-49.92083432, E=-218.7177086, F=-175.7379346, G=-175.0310809, H=-0.0001765233079
[184] A="Donated drugs"
    B:H  =B168*B$113   <- as written in B184  fmt #,##0
        values: B=-284.5177157, C=-31.66666192, D=-12.45449192, E=-71.46687545, F=-42.74217331, G=-31.97855082, H=-4.348395816e-05
[187] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[188] A="Scenario 1: Government costs would replace philanthropic costs"
[189] A="Government financial"
    B:H  =-B156*B140   <- as written in B189  fmt #,##0
        values: B=-112.0830363, C=-127.6797178, D=-15.76414719, E=-37.36700701, F=-34.26225782, G=-37.07786678, H=-3.792376426e-05
[190] A="Government in-kind"
    B:H  =-B157*B141   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[191] A="Donated drugs"
    B:H  =-B158*B142   <- as written in B191  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[193] A="Scenario 3: Government financial costs would stay the same"
[194] A="Government financial"
    B:H  =-B161*B140   <- as written in B194  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[195] A="Government in-kind"
    B:H  =-B162*B141   <- as written in B195  fmt #,##0
        values: B=52.92117422, C=57.9015569, D=7.564920731, E=18.62224365, F=16.39250136, G=17.24045807, H=1.82153158e-05
[196] A="Donated drugs"
    B:H  =-B163*B142   <- as written in B196  fmt #,##0
        values: B=14.57197923, C=9.489820042, D=2.41253458, E=7.778177282, F=5.096374061, G=4.026404379, H=5.735730039e-06
[198] A="Scenario 4: Distributions would go unfunded"
[199] A="Government financial"
    B:H  =-B166*B140   <- as written in B199  fmt #,##0
        values: B=0.5905251505, C=0, D=0.009563021717, E=0, F=0, G=0, H=0
[200] A="Government in-kind"
    B:H  =-B167*B141   <- as written in B200  fmt #,##0
        values: B=53.19999682, C=57.9015569, D=7.569509847, E=18.62224365, F=16.39250136, G=17.24045807, H=1.82153158e-05
[201] A="Donated drugs"
    B:H  =-B168*B142   <- as written in B201  fmt #,##0
        values: B=14.64875374, C=9.489820042, D=2.413998098, E=7.778177282, F=5.096374061, G=4.026404379, H=5.735730039e-06
[204] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[205] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B172:B174,B189:B191)   <- as written in B205  fmt #,##0
        values: B=2670.662581, C=416.9373, D=88.20023043, E=401.5074007, F=333.050716, G=339.3494344, H=0.0003295926921
[206] A="Scenario 3: Government financial costs would stay the same"
    B:H  =sum(B177:B179,B194:B196)   <- as written in B206  fmt #,##0
        values: B=-1529.435755, C=-211.2540048, D=-52.36005506, E=-263.7841632, F=-196.9912325, G=-185.7427693, H=-0.0001960562202
[207] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B182:B184,B199:B201)   <- as written in B207  fmt #,##0
        values: B=-1551.564561, C=-211.2540048, D=-52.44532329, E=-263.7841632, F=-196.9912325, G=-185.7427693, H=-0.0001960562202
[209] A="Net units of value created by philanthropic spending"
[210] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B$30:B$31)*B$112-B205   <- as written in B210  fmt #,##0
        values: B=112.0830363, C=127.6797178, D=15.76414719, E=37.36700701, F=34.26225782, G=37.07786678, H=3.792376426e-05
[211] A="Scenario 3: Government financial costs would stay the same"
    B:H  =sum(B$30:B$31)*B$112-B206   <- as written in B211  fmt #,##0
        values: B=4312.181373, C=755.8710226, D=156.3244327, E=702.6585708, F=564.3042064, G=562.1700705, H=0.0005635726766
[212] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B$30:B$31)*B$112-B207   <- as written in B212  fmt #,##0
        values: B=4334.310178, C=755.8710226, D=156.4097009, E=702.6585708, F=564.3042064, G=562.1700705, H=0.0005635726766
[213] A="Overall"
    B:H  =SUMPRODUCT(B210:B212,B145:B147)   <- as written in B213  fmt #,##0
        values: B=3489.86475, C=630.2327616, D=128.2805902, E=569.6002581, F=458.2958167, G=457.1516297, H=0.0004584428941
[215] A="Results after leverage / funging adjustment"
[217] A="Total units of value generated, after accounting for leverage/funging"
    B:H  =B213   <- as written in B217  fmt #,##0
        values: B=3489.86475, C=630.2327616, D=128.2805902, E=569.6002581, F=458.2958167, G=457.1516297, H=0.0004584428941
[218] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B217/sum(B128:B129)   <- as written in B218  fmt #,##0.00
        values: B=0.1114282936, C=0.01766468236, D=0.02912173455, E=0.05455174342, F=0.04786925683, G=0.04412373865, H=0.04326140084
[220] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B218/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B220  fmt #,##0.0
        values: B=33.21722051, C=5.265912545, D=8.681305682, E=16.26209315, F=14.27001714, G=13.15346318, H=12.89639682
[221] A="% change in cost-effectiveness from leverage and funging"
    B:H  =(B220-B114)/B114   <- as written in B221  fmt 0%
        values: B=0.2541084344, C=0.1572035781, D=0.2338898487, E=0.2978661961, F=0.2476984187, G=0.2144486554, H=0.2474077995
```
