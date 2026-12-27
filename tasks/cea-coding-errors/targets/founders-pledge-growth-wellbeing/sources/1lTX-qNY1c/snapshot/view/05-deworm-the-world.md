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
[29] A="Percentage of total costs covered by Deworm the World" [note]
    B:H  entered values: B=0.6105460036, C=0.6615351534, D=0.6062993536, E=0.589803699, F=0.6270353205, G=0.6220757006, H=0.5894016136  fmt 0%
[30] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:H  entered values: B=0.02150123117, C=0, D=0.01847612766, E=0.01217006489, F=0, G=0.02311365514, H=0.03518976883  fmt 0%
[31] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:H  entered values: B=0.003330029243, C=0, D=0.0003790082282, E=0, F=0, G=0, H=0.001507966139  fmt 0%
[32] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B:H  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3  fmt 0%
[33] A="Percentage of total costs covered by drug donations" [note]
    B:H  entered values: B=0.06462273601, C=0.03846484661, D=0.07484545534, E=0.0980261853, F=0.07296462213, G=0.05481063817, H=0.07390065144  fmt 0%
[35] A="Number of children dewormed per year"
[37] A="Donation to Deworm the World (arbitrary size)" [note]
    B:H  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000  fmt "$"#,##0
[38] A="Total spending by all contributors" [note]
    B:H  =B37/B29   <- as written in B38  fmt "$"#,##0
        values: B=163787.8217, C=151163.5466, D=164935.0266, E=169547.9363, F=159480.6492, G=160752.1398, H=169663.6007
[39] A="Proportion of deworming going to children — DtW" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[40] A="Worm burden adjustment — DtW" [note]
    B:H  entered values: B=0.205235143, C=0.02913396089, D=0.07005326223, E=0.1107694855, F=0.205235143, G=0.08326108198, H=0.1233830741  fmt 0.0%
[41] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:H  =B25*B39*B40   <- as written in B41  fmt 0.00000
        values: B=0.04703777968, C=0.006677203589, D=0.01605548575, E=0.02538722451, F=0.04703777968, G=0.01908258192, H=0.02827812903
[42] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A42,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B42  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[43] A="Units of value from each year of deworming — DtW"
    B:H  =(B41*B42)   <- as written in B43  fmt 0.0000
        values: B=0.06786117148, C=0.009633168504, D=0.02316316967, E=0.0366260229, F=0.06786117148, G=0.02753034631, H=0.04079671651
[44] A="Cost per child dewormed (per year) — DtW" [note]
    B:H  entered values: B=0.6555847527, C=0.6229606886, D=0.9687729239, E=0.8573351642, F=1.518246103, G=0.7480077174, H=1.161227598  fmt "$"#,##0.00
[45] A="Total number of children dewormed (per year) — DtW"
    B:H  =B38/B44   <- as written in B45  fmt #,##0
        values: B=249834.7026, C=242653.428, D=170251.4826, E=197761.5563, F=105042.6864, G=214907.0606, H=146107.1033
[47] A="Intuition check"
[49] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B:H  =product(B11:B12,B40)   <- as written in B49  fmt 0.00%
        values: B=0.02401251173, C=0.003408673424, D=0.008196231681, E=0.0129600298, F=0.02401251173, G=0.009741546592, H=0.01443581967
[51] A="Initial results"
[53]
    A:H  =A41   <- as written in A53  fmt 0.000
        values: A=Present value of lifetime benefits from …, B=0.04703777968, C=0.006677203589, D=0.01605548575, E=0.02538722451, F=0.04703777968, G=0.01908258192, H=0.02827812903
[54]
    A:H  =A42   <- as written in A54  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[55]
    A:H  =A45   <- as written in A55  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, B=249834.7026, C=242653.428, D=170251.4826, E=197761.5563, F=105042.6864, G=214907.0606, H=146107.1033
[56] A="Total units of value generated"
    B:H  =product(B53:B55)   <- as written in B56  fmt #,##0
        values: B=16954.0756, C=2337.52136, D=3943.563978, E=7243.219289, F=7128.319753, G=5916.465801, H=5960.690075
[57] A="Units of value generated per dollar spent"
    B:H  =B56/B38   <- as written in B57  fmt #,##0.00
        values: B=0.103512431, C=0.01546352552, D=0.02390980291, E=0.04272077529, F=0.04469708261, G=0.03680489608, H=0.03513240349
[59] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B57/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B59  fmt #,##0.0
        values: B=30.85747018, C=4.609738877, D=7.127607989, E=12.73523418, F=13.32437931, G=10.9716869, H=10.47311016
[61] A="Supplemental charity-level adjustments — Deworm the World" [note]
[63] A="Risk of wastage"
[64] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[65] A="Ineffective goods" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[66] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[67] A="Total adjustment for risk of wastage"
    B:H  =SUM(B64:B66)   <- as written in B67  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[69] A="Quality of monitoring and evaluation"
[70] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01  fmt 0%
[71] A="False monitoring results" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[72] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B69:B71)   <- as written in B72  fmt 0%
        values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01
[74] A="Confidence in funds being used for intended purpose"
[75] A="Change of priorities" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[76] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[77] A="Within-org fungibility" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[78] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B75:B77)   <- as written in B78  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[80] A="Total adjustment factor"
    B:H  =1-sum(B67,B72,B78)   <- as written in B80  fmt 0%
        values: B=0.92, C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92
[82] A="Results after supplemental charity-level adjustments"
[84] A="Total units of value generated"
    B:H  =B56*B80   <- as written in B84  fmt #,##0
        values: B=15597.74955, C=2150.519652, D=3628.07886, E=6663.761746, F=6558.054173, G=5443.148537, H=5483.834869
[85] A="Units of value per dollar spent"
    B:H  =B84/B38   <- as written in B85  fmt #,##0.00
        values: B=0.09523143653, C=0.01422644348, D=0.02199701868, E=0.03930311327, F=0.041121316, G=0.0338605044, H=0.03232181121
[86] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B85/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B86  fmt 0.0
        values: B=28.38887256, C=4.240959767, D=6.55739935, E=11.71641545, F=12.25842896, G=10.09395195, H=9.635261347
[88] A="Supplemental intervention-level adjustments — Deworming" [note]
[89] A="Outcomes included in our core model (above)"
[90]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A90; the stored result is all the export keeps
        values: A=Developmental effects
[92] A="Supplemental intervention-level adjustments"
[93]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled",'Supplemental intervention-level'!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A93; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:H  =iferror(if(isblank($A93),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A93)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B93  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008
[94] A="HIV reduction"
    B:H  =iferror(if(isblank($A94),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A94)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B94  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[95] A="Possible increases in diseases of affluence (harms of deworming)"
    B:H  =iferror(if(isblank($A95),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A95)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B95  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[96] A="Averted mortality"
    B:H  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B96  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035
[97] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[98] A="Investment of income increases"
    B:H  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[99] A="Non-income long-run benefits of deworming"
    B:H  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[100] A="Drug resistance"
    B:H  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[101] A="Unprogrammed deworming"
    B:H  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14
[102] A="Marginal funding goes to lower priority areas"
    B:H  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[103] A="General equilibrium effects"
    B:H  =iferror(if(isblank($A103),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A103)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B103  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03
[104]
    B:H  =iferror(if(isblank($A104),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A104)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B104  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=
[105]
    B:H  =iferror(if(isblank($A105),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A105)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B105  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=
[106] A="Total adjustment factor"
    B:H  =1+sum(B92:B105)   <- as written in B106  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073
[108] A="Results after supplemental intervention-level adjustments"
[110] A="Total units of value generated"
    B:H  =B84*B106   <- as written in B110  fmt #,##0
        values: B=16736.38527, C=2307.507586, D=3892.928617, E=7150.216353, F=7036.792127, G=5840.49838, H=5884.154815
[111] A="Units of value per dollar spent"
    B:H  =B110/B38   <- as written in B111  fmt #,##0.00
        values: B=0.1021833314, C=0.01526497385, D=0.02360280104, E=0.04217224054, F=0.04412317207, G=0.03633232122, H=0.03468130342
[112] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B111/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B112  fmt #,##0.0
        values: B=30.46126026, C=4.55054983, D=7.036089502, E=12.57171377, F=13.15329427, G=10.83081044, H=10.33863542
[114] A="Leverage/Funging adjustment" [note]
[116] A="Cost per treatment breakdown:" [note]
[117] A="Deworm the World"
    B:H  =B29*B$44   <- as written in B117  fmt "$"#,##0.00
        values: B=0.4002646508, C=0.4121103947, D=0.5873663975, E=0.5056594511, F=0.9519939317, G=0.4653174248, H=0.68442942
[118] A="Other philanthropic actors"
    B:H  =B30*B$44   <- as written in B118  fmt "$"#,##0.00
        values: B=0.01409587932, C=0, D=0.01789917221, E=0.01043382458, F=0, G=0.01728919242, H=0.04086333073
[119] A="Government financial costs"
    B:H  =B31*B$44   <- as written in B119  fmt "$"#,##0.00
        values: B=0.002183116398, C=0, D=0.0003671729094, E=0, F=0, G=0, H=0.001751091897
[120] A="Government in-kind costs"
    B:H  =B32*B$44   <- as written in B120  fmt "$"#,##0.00
        values: B=0.1966754258, C=0.1868882066, D=0.2906318772, E=0.2572005493, F=0.4554738309, G=0.2244023152, H=0.3483682794
[121] A="Drug donations"
    B:H  =B33*B$44   <- as written in B121  fmt "$"#,##0.00
        values: B=0.04236568041, C=0.02396208733, D=0.07250825061, E=0.08404129567, F=0.1107782532, G=0.04099878035, H=0.08581547597
[122] A="Total costs"
    B:H  =sum(B117:B121)   <- as written in B122  fmt "$"#,##0.00
        values: B=0.6555847527, C=0.6229606886, D=0.9687728704, E=0.8573351206, F=1.518246016, G=0.7480077128, H=1.161227598
[123] A="CHECKSUM"
    B:H  =(B122-B44)/B122   <- as written in B123  fmt 0.00%
        values: B=0, C=0, D=-5.518990867e-08, E=-5.080634398e-08, F=-5.740709758e-08, G=-6.107902757e-09, H=0
[125] A="Total expenditure attributable to different actors:"
[126] A="Deworm the World"
    B:H  =B29*B$38   <- as written in B126  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000
[127] A="Other philanthropic actors"
    B:H  =B30*B$38   <- as written in B127  fmt "$"#,##0
        values: B=3521.639818, C=0, D=3047.360606, E=2063.409388, F=0, G=3715.569523, H=5970.422886
[128] A="Government financial costs"
    B:H  =B31*B$38   <- as written in B128  fmt "$"#,##0
        values: B=545.418236, C=0, D=62.51173219, E=0, F=0, G=0, H=255.8469648
[129] A="Government in-kind costs"
    B:H  =B32*B$38   <- as written in B129  fmt "$"#,##0
        values: B=49136.34652, C=45349.06399, D=49480.50797, E=50864.3809, F=47844.19477, G=48225.64195, H=50899.0802
[130] A="Drug donations"
    B:H  =B33*B$38   <- as written in B130  fmt "$"#,##0
        values: B=10584.41717, C=5814.482633, D=12344.63717, E=16620.13742, F=11636.44531, G=8810.927371, H=12538.25062
[131] A="Total expenditure"
    B:H  =sum(B126:B130)   <- as written in B131  fmt "$"#,##0
        values: B=163787.8217, C=151163.5466, D=164935.0175, E=169547.9277, F=159480.6401, G=160752.1388, H=169663.6007
[133] A="Upstream / downstream expenditure"
[134] A="Expenditure causally upstream of our donation" [note]
    B:H  =sum(B126:B127,B128)   <- as written in B134  fmt "$"#,##0
        values: B=104067.0581, C=100000, D=103109.8723, E=102063.4094, F=100000, G=103715.5695, H=106226.2699
[135] A="Expenditure causally downstream of our donation" [note]
    B:H  =sum(B130,B129)   <- as written in B135  fmt "$"#,##0
        values: B=59720.76369, C=51163.54662, D=61825.14514, E=67484.51832, F=59480.64008, G=57036.56932, H=63437.33081
[137] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[138] A="Domestic government financial costs"
    B:H  ='Value of counterfactual spendin'!$B$41   <- as written in B138  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176
[139] A="Domestic government in-kind costs"
    B:H  ='Value of counterfactual spendin'!$B$41   <- as written in B139  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176
[140] A="Donated drug costs"
    B:H  ='Value of counterfactual spendin'!$B$43   <- as written in B140  fmt 0.000
        values: B=0.004599730719, C=0.004599730719, D=0.004599730719, E=0.004599730719, F=0.004599730719, G=0.004599730719, H=0.004599730719
[142] A="Probability of scenarios in absence of philanthropic spending" [note]
[143] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[144] A="Scenario 3: Government financial costs would stay the same" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[145] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[147] A="What fraction of the program would still happen?"
[148] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =1   <- as written in B148  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1
[149] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B128/B134   <- as written in B149  fmt 0.0%
        values: B=0.005241026759, C=0, D=0.000606263307, E=0, F=0, G=0, H=0.002408509356
[150] A="Scenario 4: Distributions would go unfunded"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[152] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[153] A="Scenario 1: Government costs would replace philanthropic costs"
[154] A="Government financial"
    B:H  =sum(B126:B127)   <- as written in B154  fmt "$"#,##0
        values: B=103521.6398, C=100000, D=103047.3606, E=102063.4094, F=100000, G=103715.5695, H=105970.4229
[155] A="Government in-kind"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[156] A="Donated drugs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[158] A="Scenario 3: Government financial costs would stay the same"
[159] A="Government financial"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[160] A="Government in-kind" [note]
    B:H  =(B129-B149*B129)*-1   <- as written in B160  fmt "$"#,##0
        values: B=-48878.82162, C=-45349.06399, D=-49450.50976, E=-50864.3809, F=-47844.19477, G=-48225.64195, H=-50776.48929
[161] A="Donated drugs" [note]
    B:H  =(B130-B149*B130)*-1   <- as written in B161  fmt "$"#,##0
        values: B=-10528.94395, C=-5814.482633, D=-12337.15306, E=-16620.13742, F=-11636.44531, G=-8810.927371, H=-12508.05212
[163] A="Scenario 4: Distributions would go unfunded"
[164] A="Government financial"
    B:H  =-B128   <- as written in B164  fmt "$"#,##0
        values: B=-545.418236, C=0, D=-62.51173219, E=0, F=0, G=0, H=-255.8469648
[165] A="Government in-kind" [note]
    B:H  =-B129   <- as written in B165  fmt "$"#,##0
        values: B=-49136.34652, C=-45349.06399, D=-49480.50797, E=-50864.3809, F=-47844.19477, G=-48225.64195, H=-50899.0802
[166] A="Donated drugs" [note]
    B:H  =-B130   <- as written in B166  fmt "$"#,##0
        values: B=-10584.41717, C=-5814.482633, D=-12344.63717, E=-16620.13742, F=-11636.44531, G=-8810.927371, H=-12538.25062
[168] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[169] A="Scenario 1: Government costs would replace philanthropic costs"
[170] A="Government financial"
    B:H  =B154*B$111   <- as written in B170  fmt #,##0
        values: B=10578.18603, C=1526.497385, D=2432.20635, E=4304.242651, F=4412.317207, G=3768.227387, H=3675.19239
[171] A="Government in-kind"
    B:H  =B155*B$111   <- as written in B171  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[172] A="Donated drugs"
    B:H  =B156*B$111   <- as written in B172  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[174] A="Scenario 3: Government financial costs would stay the same"
[175] A="Government financial"
    B:H  =B159*B$111   <- as written in B175  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[176] A="Government in-kind"
    B:H  =B160*B$111   <- as written in B176  fmt #,##0
        values: B=-4994.600827, C=-692.2522758, D=-1167.170543, E=-2145.064906, F=-2111.037638, G=-1752.149514, H=-1760.994832
[177] A="Donated drugs"
    B:H  =B161*B$111   <- as written in B177  fmt #,##0
        values: B=-1075.882569, C=-88.75792534, D=-291.1913692, E=-700.9084332, F=-513.4368786, G=-320.1214435, H=-433.7955509
[179] A="Scenario 4: Distributions would go unfunded"
[180] A="Government financial"
    B:H  =B164*B$111   <- as written in B180  fmt #,##0
        values: B=-55.73265236, C=0, D=-1.475451977, E=0, F=0, G=0, H=-8.873106216
[181] A="Government in-kind"
    B:H  =B165*B$111   <- as written in B181  fmt #,##0
        values: B=-5020.91558, C=-692.2522758, D=-1167.878585, E=-2145.064906, F=-2111.037638, G=-1752.149514, H=-1765.246444
[182] A="Donated drugs"
    B:H  =B166*B$111   <- as written in B182  fmt #,##0
        values: B=-1081.551007, C=-88.75792534, D=-291.3680149, E=-700.9084332, F=-513.4368786, G=-320.1214435, H=-434.842874
[185] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[186] A="Scenario 1: Government costs would replace philanthropic costs"
[187] A="Government financial"
    B:H  =-B154*B138   <- as written in B187  fmt #,##0
        values: B=-370.4741529, C=-357.8712176, D=-368.7768441, E=-365.2555659, F=-357.8712176, G=-371.1681715, H=-379.2376426
[188] A="Government in-kind"
    B:H  =-B155*B139   <- as written in B188  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[189] A="Donated drugs"
    B:H  =-B156*B140   <- as written in B189  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[191] A="Scenario 3: Government financial costs would stay the same"
[192] A="Government financial"
    B:H  =-B159*B138   <- as written in B192  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[193] A="Government in-kind"
    B:H  =-B160*B139   <- as written in B193  fmt #,##0
        values: B=174.9232341, C=162.2912474, D=176.9691414, E=182.0289792, F=171.2206024, G=172.585692, H=181.7144405
[194] A="Donated drugs"
    B:H  =-B161*B140   <- as written in B194  fmt #,##0
        values: B=48.43030694, C=26.74505438, D=56.74758194, E=76.44815666, F=53.52451495, G=40.52789329, H=57.53367158
[196] A="Scenario 4: Distributions would go unfunded"
[197] A="Government financial"
    B:H  =-B164*B138   <- as written in B197  fmt #,##0
        values: B=1.951894882, C=0, D=0.2237114971, E=0, F=0, G=0, H=0.915602648
[198] A="Government in-kind"
    B:H  =-B165*B139   <- as written in B198  fmt #,##0
        values: B=175.8448416, C=162.2912474, D=177.0764963, E=182.0289792, F=171.2206024, G=172.585692, H=182.153158
[199] A="Donated drugs"
    B:H  =-B166*B140   <- as written in B199  fmt #,##0
        values: B=48.68546878, C=26.74505438, D=56.78200678, E=76.44815666, F=53.52451495, G=40.52789329, H=57.67257652
[202] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[203] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B170:B172,B187:B189)   <- as written in B203  fmt #,##0
        values: B=10207.71187, C=1168.626167, D=2063.429506, E=3938.987085, F=4054.445989, G=3397.059216, H=3295.954747
[204] A="Scenario 3: Government financial costs would stay the same"
    B:H  =sum(B175:B177,B192:B194)   <- as written in B204  fmt #,##0
        values: B=-5847.129855, C=-591.9738993, D=-1224.645189, E=-2587.496203, F=-2399.729399, G=-1859.157372, H=-1955.542271
[205] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B180:B182,B197:B199)   <- as written in B205  fmt #,##0
        values: B=-5931.717034, C=-591.9738993, D=-1226.639837, E=-2587.496203, F=-2399.729399, G=-1859.157372, H=-1968.221087
[207] A="Net units of value created by philanthropic spending"
[208] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B$29:B$30)*B$110-B203   <- as written in B208  fmt #,##0
        values: B=370.4741529, C=357.8712176, D=368.7768441, E=365.2555659, F=357.8712176, G=371.1681715, H=379.2376426
[209] A="Scenario 3: Government financial costs would stay the same"
    B:H  =sum(B$29:B$30)*B$110-B204   <- as written in B209  fmt #,##0
        values: B=16425.31588, C=2118.471284, D=3656.851539, E=6891.738854, F=6812.046606, G=5627.384759, H=5630.734661
[210] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B$29:B$30)*B$110-B205   <- as written in B210  fmt #,##0
        values: B=16509.90306, C=2118.471284, D=3658.846187, E=6891.738854, F=6812.046606, G=5627.384759, H=5643.413478
[211] A="Overall"
    B:H  =SUMPRODUCT(B208:B210,B143:B145)   <- as written in B211  fmt #,##0
        values: B=13282.01728, C=1766.351271, D=3000.832319, E=5586.442196, F=5521.211528, G=4576.141442, H=4590.578311
[213] A="Results after leverage / funging adjustment"
[215] A="Total units of value generated, after accounting for leverage/funging"
    B:H  =B211   <- as written in B215  fmt #,##0
        values: B=13282.01728, C=1766.351271, D=3000.832319, E=5586.442196, F=5521.211528, G=4576.141442, H=4590.578311
[216] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B215/sum(B126:B127)   <- as written in B216  fmt #,##0.00
        values: B=0.128301844, C=0.01766351271, D=0.02912090422, E=0.05473501454, F=0.05521211528, G=0.04412202973, H=0.04331942995
[218] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B216/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B218  fmt #,##0.0
        values: B=38.24729345, C=5.265563869, D=8.681058158, E=16.31672701, F=16.45895265, G=13.15295374, H=12.91369553
[219] A="% change in cost-effectiveness from leverage and funging"
    B:H  =(B218-B112)/B112   <- as written in B219  fmt 0%
        values: B=0.255604434, C=0.1571269551, D=0.2337901834, E=0.2978920218, F=0.2513179062, G=0.2144016196, H=0.249071565
```
