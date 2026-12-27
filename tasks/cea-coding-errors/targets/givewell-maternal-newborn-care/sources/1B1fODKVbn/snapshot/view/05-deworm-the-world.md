# Deworm the World

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | B="Kenya" | C="Pakistan" | D="Lagos, Nigeria" | E="Oyo, Nigeria" | F="Ogun, Nigeria" | G="Rivers, Nigeria"
[5] A="Long-term income effects from deworming"
[7] A="Treatment effect of deworming on ln(income) in the Miguel and Kremer 2004 study population" [note]
    B:G  entered values: B=0.109, C=0.109, D=0.109, E=0.109, F=0.109, G=0.109  fmt #,##0.000
[8] A="Coverage in the treatment group (Miguel and Kremer)" [note]
    B:G  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75  fmt 0%
[9] A="Coverage in the control group (Miguel and Kremer)" [note]
    B:G  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05  fmt 0%
[10] A="Estimated treatment effect on the treated" [note]
    B:G  =B7/((B8-B9)-B9*B7)   <- as written in B10  fmt #,##0.000
        values: B=0.1569361457, C=0.1569361457, D=0.1569361457, E=0.1569361457, F=0.1569361457, G=0.1569361457
[11] A="Replicability adjustment for deworming" [note]
    B:G  entered values: B=0.13, C=0.13, D=0.13, E=0.13, F=0.13, G=0.13  fmt 0%
[12] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs" [note]
    B:G  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9  fmt 0%
[13] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B:G  entered values: B=2.41, C=2.41, D=2.41, E=2.41, F=2.41, G=2.41  fmt #,##0.00
[14] A="Estimated annual treatment effect on the treated after adjustments"
    B:G  =B10*B11/B13*B12   <- as written in B14  fmt #,##0.00000
        values: B=0.007618891721, C=0.007618891721, D=0.007618891721, E=0.007618891721, F=0.007618891721, G=0.007618891721
[16] A="Discount rate"
    B:G  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B16  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04
[17] A="Average number of years between deworming and the beginning of long-term benefits" [note]
    B:G  entered values: B=8, C=8, D=8, E=8, F=8, G=8  fmt #,##0
[18] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)"
    B:G  =B14/(1+B16)^B17   <- as written in B18  fmt 0.000
        values: B=0.005567049553, C=0.005567049553, D=0.005567049553, E=0.005567049553, F=0.005567049553, G=0.005567049553
[19] A="Duration of long-term benefits of deworming (in years)" [note]
    B:G  entered values: B=40, C=40, D=40, E=40, F=40, G=40  fmt #,##0
[21] A="Present value of lifetime benefits from a year of deworming (in terms of increases in ln(income))"
    B:G  =pv(B16,B19,-B18,,1)   <- as written in B21  fmt 0.000
        values: B=0.1145948471, C=0.1145948471, D=0.1145948471, E=0.1145948471, F=0.1145948471, G=0.1145948471
[23] A="Multiplier for resource sharing within households" [note]
    B:G  entered values: B=2, C=2, D=2, E=2, F=2, G=2  fmt #,##0
[25] A="Adjusted long-term benefits per year of deworming per person assigned to treatment in terms of ln(consumption)"
    B:G  =B23*B21   <- as written in B25  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943
[27] A="Funding allocation"
[29] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:G  entered values: B=0.3025394225, C=0.3567755983, D=0.04274711779, E=0.1023037306, F=0.09573907075, G=0.09989506006  fmt 0%
[30] A="Percentage of total costs covered by Deworm the World" [note]
    B:G  entered values: B=0.6105460036, C=0.6615351534, D=0.6062993536, E=0.589803699, F=0.6270353205, G=0.6220757006  fmt 0%
[31] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:G  entered values: B=0.02150123117, C=0, D=0.01847612766, E=0.01217006489, F=0, G=0.02311365514  fmt 0%
[32] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:G  entered values: B=0.003330029243, C=0, D=0.0003790082282, E=0, F=0, G=0  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B:G  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3  fmt 0%
[34] A="Percentage of total costs covered by drug donations" [note]
    B:G  entered values: B=0.06462273601, C=0.03846484661, D=0.07484545534, E=0.0980261853, F=0.07296462213, G=0.05481063817  fmt 0%
[36] A="Number of children dewormed per year"
[38] A="Donation to Deworm the World (arbitrary size)" [note]
    B:G  =if(100000*B29<>0,100000*B29,0.01)   <- as written in B38  fmt "$"#,##0
        values: B=30253.94225, C=35677.55983, D=4274.711779, E=10230.37306, F=9573.907075, G=9989.506006
[39] A="Total spending by all contributors" [note]
    B:G  =B38/B30   <- as written in B39  fmt "$"#,##0
        values: B=49552.27301, C=53931.46478, D=7050.497009, E=17345.3864, F=15268.52916, G=16058.34466
[40] A="Proportion of deworming going to children — DtW" [note]
    B:G  entered values: B=1, C=1, D=1, E=1, F=1, G=1  fmt 0%
[41] A="Worm burden adjustment — DtW" [note]
    B:G  entered values: B=0.178456373, C=0.02913396089, D=0.04541513563, E=0.110400789, F=0.178456373, G=0.08326108198  fmt 0.0%
[42] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:G  =B25*B40*B41   <- as written in B42  fmt 0.00000
        values: B=0.04090036157, C=0.006677203589, D=0.01040868105, E=0.02530272308, F=0.04090036157, G=0.01908258192
[43] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:G  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A43,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B43  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[44] A="Units of value from each year of deworming — DtW"
    B:G  =(B42*B43)   <- as written in B44  fmt 0.0000
        values: B=0.0590067488, C=0.009633168504, D=0.01501655253, E=0.0365041131, F=0.0590067488, G=0.02753034631
[45] A="Cost per child dewormed (per year) — DtW" [note]
    B:G  entered values: B=0.6555847527, C=0.6229606886, D=0.9687729239, E=0.8573351642, F=1.518246103, G=0.7480077174  fmt "$"#,##0.00
[46] A="Total number of children dewormed (per year) — DtW"
    B:G  =B39/B45   <- as written in B46  fmt #,##0
        values: B=75584.84666, C=86572.82196, D=7277.76018, E=20231.74498, F=10056.68918, G=21468.15372
[47] A="Percentage of children dewormed (per year) in each country"
    B:G  =B46/sum($B$46:$G$46)   <- as written in B47  fmt 0%
        values: B=0.3417159796, C=0.3913921635, D=0.03290245412, E=0.09146688601, F=0.04546587772, G=0.09705663904
[49] A="Intuition check"
[51] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B:G  =product(B11:B12,B41)   <- as written in B51  fmt 0.00%
        values: B=0.02087939564, C=0.003408673424, D=0.005313570868, E=0.01291689231, F=0.02087939564, G=0.009741546592
[53] A="Initial results"
[55]
    A:G  =A42   <- as written in A55  fmt 0.000
        values: A=Present value of lifetime benefits from …, B=0.04090036157, C=0.006677203589, D=0.01040868105, E=0.02530272308, F=0.04090036157, G=0.01908258192
[56]
    A:G  =A43   <- as written in A56  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[57]
    A:G  =A46   <- as written in A57  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, B=75584.84666, C=86572.82196, D=7277.76018, E=20231.74498, F=10056.68918, G=21468.15372
[58] A="Total units of value generated"
    B:G  =product(B55:B57)   <- as written in B58  fmt #,##0
        values: B=4460.01606, C=833.9705818, D=109.2868681, E=738.5419069, F=593.4125323, G=591.0257065
[59] A="Units of value generated per dollar spent"
    B:G  =B58/B39   <- as written in B59  fmt #,##0.00
        values: B=0.09000628608, C=0.01546352552, D=0.01550059066, E=0.0425785791, F=0.03886507509, G=0.03680489608
[61] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:G  =B59/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B61  fmt #,##0.0
        values: B=26.16581968, C=4.495417353, D=4.506192597, E=12.37806237, F=11.29850582, G=10.69958906
[63] A="Downside adjustments — Deworm the World" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[67] A="Ineffective goods" [note]
    B:G  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02  fmt 0%
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[69] A="Total adjustment for risk of wastage"
    B:G  =SUM(B66:B68)   <- as written in B69  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02
[71] A="Quality of monitoring and evaluation"
[72] A="Misappropriation without monitoring results" [note]
    B:G  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01  fmt 0%
[73] A="False monitoring results" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[74] A="Total adjustment for quality of monitoring and evaluation"
    B:G  =sum(B71:B73)   <- as written in B74  fmt 0%
        values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[78] A="Non-funding bottlenecks" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[79] A="Within-org fungibility" [note]
    B:G  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05  fmt 0%
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B:G  =sum(B77:B79)   <- as written in B80  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05
[82] A="Total downside adjustment factor"
    B:G  =1-sum(B69,B74,B80)   <- as written in B82  fmt 0%
        values: B=0.92, C=0.92, D=0.92, E=0.92, F=0.92, G=0.92
[84] A="Results after downside adjustments"
[86] A="Total units of value generated"
    B:G  =B58*B82   <- as written in B86  fmt #,##0
        values: B=4103.214775, C=767.2529353, D=100.5439186, E=679.4585543, F=545.9395298, G=543.74365
[87] A="Units of value per dollar spent"
    B:G  =B86/B39   <- as written in B87  fmt #,##0.00
        values: B=0.08280578319, C=0.01422644348, D=0.0142605434, E=0.03917229277, F=0.03575586908, G=0.0338605044
[88] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:G  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B88  fmt 0.0
        values: B=24.07255411, C=4.135783965, D=4.14569719, E=11.38781738, F=10.39462535, G=9.843621939
[90] A="Adjustments for effects excluded from our core model — Deworming"
[91] A="Effects included in our core model (above)"
[92]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Developmental effects
[94] A="Adjustments for excluded effects"
[95]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Excluded",'Adjustments for excluded effect'!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A95; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:G  =iferror(if(isblank($A95),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A95)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B95  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008
[96] A="HIV reduction"
    B:G  =iferror(if(isblank($A96),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A96)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B96  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06
[97] A="Possible increases in diseases of affluence (harms of deworming)"
    B:G  =iferror(if(isblank($A97),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A97)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025
[98] A="Averted mortality"
    B:G  =iferror(if(isblank($A98),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A98)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035
[99] A="Short-term anemia effects"
    B:G  =iferror(if(isblank($A99),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A99)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09
[100] A="Investment of income increases"
    B:G  =iferror(if(isblank($A100),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A100)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1
[101] A="Non-income long-run benefits of deworming"
    B:G  =iferror(if(isblank($A101),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A101)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04
[102] A="Drug resistance"
    B:G  =iferror(if(isblank($A102),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A102)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04
[103] A="Unprogrammed deworming"
    B:G  =iferror(if(isblank($A103),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A103)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B103  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14
[104] A="Marginal funding goes to lower priority areas"
    B:G  =iferror(if(isblank($A104),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A104)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B104  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025
[105] A="General equilibrium effects"
    B:G  =iferror(if(isblank($A105),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A105)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B105  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03
[106]
    B:G  =iferror(if(isblank($A106),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A106)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B106  fmt 0%
        values: B=, C=, D=, E=, F=, G=
[107]
    B:G  =iferror(if(isblank($A107),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A107)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B107  fmt 0%
        values: B=, C=, D=, E=, F=, G=
[108] A="Total adjustment factor for excluded effects"
    B:G  =1+sum(B94:B107)   <- as written in B108  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073
[110] A="Results after adjustments for excluded effects"
[112] A="Total units of value generated"
    B:G  =B86*B108   <- as written in B112  fmt #,##0
        values: B=4402.749454, C=823.2623995, D=107.8836247, E=729.0590288, F=585.7931154, G=583.4369365
[113] A="Units of value per dollar spent"
    B:G  =B112/B39   <- as written in B113  fmt #,##0.00
        values: B=0.08885060537, C=0.01526497385, D=0.01530156307, E=0.04203187014, F=0.03836604753, G=0.03633232122
[114] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:G  =B113/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B114  fmt #,##0.0
        values: B=25.82985056, C=4.437696194, D=4.448333084, E=12.21912805, F=11.153433, G=10.56220634
[116] A="Leverage/Funging adjustment" [note]
[118] A="Cost per treatment breakdown:" [note]
[119] A="Deworm the World"
    B:G  =B30*B$45   <- as written in B119  fmt "$"#,##0.00
        values: B=0.4002646508, C=0.4121103947, D=0.5873663975, E=0.5056594511, F=0.9519939317, G=0.4653174248
[120] A="Other philanthropic actors"
    B:G  =B31*B$45   <- as written in B120  fmt "$"#,##0.00
        values: B=0.01409587932, C=0, D=0.01789917221, E=0.01043382458, F=0, G=0.01728919242
[121] A="Government financial costs"
    B:G  =B32*B$45   <- as written in B121  fmt "$"#,##0.00
        values: B=0.002183116398, C=0, D=0.0003671729094, E=0, F=0, G=0
[122] A="Government in-kind costs"
    B:G  =B33*B$45   <- as written in B122  fmt "$"#,##0.00
        values: B=0.1966754258, C=0.1868882066, D=0.2906318772, E=0.2572005493, F=0.4554738309, G=0.2244023152
[123] A="Drug donations"
    B:G  =B34*B$45   <- as written in B123  fmt "$"#,##0.00
        values: B=0.04236568041, C=0.02396208733, D=0.07250825061, E=0.08404129567, F=0.1107782532, G=0.04099878035
[124] A="Total costs"
    B:G  =sum(B119:B123)   <- as written in B124  fmt "$"#,##0.00
        values: B=0.6555847527, C=0.6229606886, D=0.9687728704, E=0.8573351206, F=1.518246016, G=0.7480077128
[125] A="CHECKSUM"
    B:G  =(B124-B45)/B124   <- as written in B125  fmt 0.00%
        values: B=0, C=0, D=-5.518990867e-08, E=-5.080634398e-08, F=-5.740709758e-08, G=-6.107902757e-09
[127] A="Total expenditure attributable to different actors:"
[128] A="Deworm the World"
    B:G  =B30*B$39   <- as written in B128  fmt "$"#,##0
        values: B=30253.94225, C=35677.55983, D=4274.711779, E=10230.37306, F=9573.907075, G=9989.506006
[129] A="Other philanthropic actors"
    B:G  =B31*B$39   <- as written in B129  fmt "$"#,##0
        values: B=1065.434877, C=0, D=130.2658828, E=211.0944781, F=0, G=371.1670406
[130] A="Government financial costs"
    B:G  =B32*B$39   <- as written in B130  fmt "$"#,##0
        values: B=165.0105182, C=0, D=2.672196379, E=0, F=0, G=0
[131] A="Government in-kind costs"
    B:G  =B33*B$39   <- as written in B131  fmt "$"#,##0
        values: B=14865.6819, C=16179.43943, D=2115.149103, E=5203.61592, F=4580.558748, G=4817.503399
[132] A="Drug donations"
    B:G  =B34*B$39   <- as written in B132  fmt "$"#,##0
        values: B=3202.203457, C=2074.46552, D=527.697659, E=1700.302061, F=1114.062461, G=880.1681189
[133] A="Total expenditure"
    B:G  =sum(B128:B132)   <- as written in B133  fmt "$"#,##0
        values: B=49552.27301, C=53931.46478, D=7050.49662, E=17345.38552, F=15268.52828, G=16058.34456
[135] A="Upstream / downstream expenditure"
[136] A="Expenditure causally upstream of our donation" [note]
    B:G  =sum(B128:B129,B130)   <- as written in B136  fmt "$"#,##0
        values: B=31484.38765, C=35677.55983, D=4407.649858, E=10441.46754, F=9573.907075, G=10360.67305
[137] A="Expenditure causally downstream of our donation" [note]
    B:G  =sum(B132,B131)   <- as written in B137  fmt "$"#,##0
        values: B=18067.88536, C=18253.90495, D=2642.846762, E=6903.917982, F=5694.621209, G=5697.671518
[139] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[140] A="Domestic government financial costs"
    B:G  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B140  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606
[141] A="Domestic government in-kind costs"
    B:G  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B141  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606
[142] A="Donated drug costs"
    B:G  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in B142  fmt 0.000
        values: B=0.005443126011, C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011
[144] A="Probability of scenarios in absence of philanthropic spending" [note]
[145] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:G  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2  fmt 0%
[146] A="Scenario 3: Government financial costs would stay the same" [note]
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[147] A="Scenario 4: Distributions would go unfunded" [note]
    B:G  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8  fmt 0%
[149] A="What fraction of the program would still happen?"
[150] A="Scenario 1: Government costs would replace philanthropic costs"
    B:G  =1   <- as written in B150  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1
[151] A="Scenario 3: Government financial costs would stay the same"
    B:G  =B130/B136   <- as written in B151  fmt 0.0%
        values: B=0.005241026759, C=0, D=0.000606263307, E=0, F=0, G=0
[152] A="Scenario 4: Distributions would go unfunded"
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt 0%
[154] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[155] A="Scenario 1: Government costs would replace philanthropic costs"
[156] A="Government financial"
    B:G  =sum(B128:B129)   <- as written in B156  fmt "$"#,##0
        values: B=31319.37713, C=35677.55983, D=4404.977662, E=10441.46754, F=9573.907075, G=10360.67305
[157] A="Government in-kind"
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt "$"#,##0
[158] A="Donated drugs"
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt "$"#,##0
[160] A="Scenario 3: Government financial costs would stay the same"
[161] A="Government financial"
    B:G  entered values: B=0, C=0, D=0, E=0, F=0, G=0  fmt "$"#,##0
[162] A="Government in-kind" [note]
    B:G  =(B131-B151*B131)*-1   <- as written in B162  fmt "$"#,##0
        values: B=-14787.77047, C=-16179.43943, D=-2113.866765, E=-5203.61592, F=-4580.558748, G=-4817.503399
[163] A="Donated drugs" [note]
    B:G  =(B132-B151*B132)*-1   <- as written in B163  fmt "$"#,##0
        values: B=-3185.420623, C=-2074.46552, D=-527.3777352, E=-1700.302061, F=-1114.062461, G=-880.1681189
[165] A="Scenario 4: Distributions would go unfunded"
[166] A="Government financial"
    B:G  =-B130   <- as written in B166  fmt "$"#,##0
        values: B=-165.0105182, C=0, D=-2.672196379, E=0, F=0, G=0
[167] A="Government in-kind" [note]
    B:G  =-B131   <- as written in B167  fmt "$"#,##0
        values: B=-14865.6819, C=-16179.43943, D=-2115.149103, E=-5203.61592, F=-4580.558748, G=-4817.503399
[168] A="Donated drugs" [note]
    B:G  =-B132   <- as written in B168  fmt "$"#,##0
        values: B=-3202.203457, C=-2074.46552, D=-527.697659, E=-1700.302061, F=-1114.062461, G=-880.1681189
[170] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[171] A="Scenario 1: Government costs would replace philanthropic costs"
[172] A="Government financial"
    B:G  =B156*B$113   <- as written in B172  fmt #,##0
        values: B=2782.745618, C=544.6170178, D=67.40304352, E=438.8744077, F=367.3129739, G=376.4273012
[173] A="Government in-kind"
    B:G  =B157*B$113   <- as written in B173  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[174] A="Donated drugs"
    B:G  =B158*B$113   <- as written in B174  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[176] A="Scenario 3: Government financial costs would stay the same"
[177] A="Government financial"
    B:G  =B161*B$113   <- as written in B177  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[178] A="Government in-kind"
    B:G  =B162*B$113   <- as written in B178  fmt #,##0
        values: B=-1313.902358, C=-246.9787199, D=-32.34546563, E=-218.7177086, F=-175.7379346, G=-175.0310809
[179] A="Donated drugs"
    B:G  =B163*B$113   <- as written in B179  fmt #,##0
        values: B=-283.0265507, C=-31.66666192, D=-8.069703678, E=-71.46687545, F=-42.74217331, G=-31.97855082
[181] A="Scenario 4: Distributions would go unfunded"
[182] A="Government financial"
    B:G  =B166*B$113   <- as written in B182  fmt #,##0
        values: B=-14.66128443, C=0, D=-0.04088878143, E=0, F=0, G=0
[183] A="Government in-kind"
    B:G  =B167*B$113   <- as written in B183  fmt #,##0
        values: B=-1320.824836, C=-246.9787199, D=-32.3650874, E=-218.7177086, F=-175.7379346, G=-175.0310809
[184] A="Donated drugs"
    B:G  =B168*B$113   <- as written in B184  fmt #,##0
        values: B=-284.5177157, C=-31.66666192, D=-8.074599011, E=-71.46687545, F=-42.74217331, G=-31.97855082
[187] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[188] A="Scenario 1: Government costs would replace philanthropic costs"
[189] A="Government financial"
    B:G  =-B156*B140   <- as written in B189  fmt #,##0
        values: B=-113.0484211, C=-128.7794387, D=-15.89992572, E=-37.6888536, F=-34.55736283, G=-37.39722297
[190] A="Government in-kind"
    B:G  =-B157*B141   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[191] A="Donated drugs"
    B:G  =-B158*B142   <- as written in B191  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[193] A="Scenario 3: Government financial costs would stay the same"
[194] A="Government financial"
    B:G  =-B161*B140   <- as written in B194  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0
[195] A="Government in-kind"
    B:G  =-B162*B141   <- as written in B195  fmt #,##0
        values: B=53.37699075, C=58.40027008, D=7.630078317, E=18.78263931, F=16.53369198, G=17.38895224
[196] A="Donated drugs"
    B:G  =-B163*B142   <- as written in B196  fmt #,##0
        values: B=17.33864585, C=11.29157723, D=2.870583469, E=9.254958378, F=6.063982358, G=4.790865982
[198] A="Scenario 4: Distributions would go unfunded"
[199] A="Government financial"
    B:G  =-B166*B140   <- as written in B199  fmt #,##0
        values: B=0.5956114157, C=0, D=0.00964538919, E=0, F=0, G=0
[200] A="Government in-kind"
    B:G  =-B167*B141   <- as written in B200  fmt #,##0
        values: B=53.65821489, C=58.40027008, D=7.634706959, E=18.78263931, F=16.53369198, G=17.38895224
[201] A="Donated drugs"
    B:G  =-B168*B142   <- as written in B201  fmt #,##0
        values: B=17.42999693, C=11.29157723, D=2.872324854, E=9.254958378, F=6.063982358, G=4.790865982
[204] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[205] A="Scenario 1: Government costs would replace philanthropic costs"
    B:G  =sum(B172:B174,B189:B191)   <- as written in B205  fmt #,##0
        values: B=2669.697197, C=415.837579, D=51.5031178, E=401.1855541, F=332.755611, G=339.0300782
[206] A="Scenario 3: Government financial costs would stay the same"
    B:G  =sum(B177:B179,B194:B196)   <- as written in B206  fmt #,##0
        values: B=-1526.213272, C=-208.9535345, D=-29.91450753, E=-262.1469864, F=-195.8824336, G=-184.8298135
[207] A="Scenario 4: Distributions would go unfunded"
    B:G  =sum(B182:B184,B199:B201)   <- as written in B207  fmt #,##0
        values: B=-1548.320013, C=-208.9535345, D=-29.96389799, E=-262.1469864, F=-195.8824336, G=-184.8298135
[209] A="Net units of value created by philanthropic spending"
[210] A="Scenario 1: Government costs would replace philanthropic costs"
    B:G  =sum(B$30:B$31)*B$112-B205   <- as written in B210  fmt #,##0
        values: B=113.0484211, C=128.7794387, D=15.89992572, E=37.6888536, F=34.55736283, G=37.39722297
[211] A="Scenario 3: Government financial costs would stay the same"
    B:G  =sum(B$30:B$31)*B$112-B206   <- as written in B211  fmt #,##0
        values: B=4308.95889, C=753.5705522, D=97.31755105, E=701.0213941, F=563.1954075, G=561.2571147
[212] A="Scenario 4: Distributions would go unfunded"
    B:G  =sum(B$30:B$31)*B$112-B207   <- as written in B212  fmt #,##0
        values: B=4331.065631, C=753.5705522, D=97.36694151, E=701.0213941, F=563.1954075, G=561.2571147
[213] A="Overall"
    B:G  =SUMPRODUCT(B210:B212,B145:B147)   <- as written in B213  fmt #,##0
        values: B=3487.462189, C=628.6123295, D=81.07353835, E=568.354886, F=457.4677985, G=456.4851363
[215] A="Results after leverage / funging adjustment"
[217] A="Total units of value generated, after accounting for leverage/funging"
    B:G  =B213   <- as written in B217  fmt #,##0
        values: B=3487.462189, C=628.6123295, D=81.07353835, E=568.354886, F=457.4677985, G=456.4851363
[218] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:G  =B217/sum(B128:B129)   <- as written in B218  fmt #,##0.00
        values: B=0.1113515819, C=0.01761926355, D=0.01840498286, E=0.05443247167, F=0.04778276987, G=0.04405940949
[220] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:G  =B218/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B220  fmt #,##0.0
        values: B=32.37113252, C=5.122114167, D=5.350531431, E=15.82411963, F=13.89097801, G=12.80855609
[221] A="% change in cost-effectiveness from leverage and funging"
    B:G  =(B220-B114)/B114   <- as written in B221  fmt 0%
        values: B=0.2532450565, C=0.1542282173, D=0.2028171744, E=0.2950285459, F=0.245444161, G=0.2126780788
```
