# Deworm the World

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | B="Kenya" | C="Azad Jammu and Kashmir, Pakistan" | D="Balochistan, Pakistan" | E="Gilgit-Baltistan, Pakistan" | F="Islamabad Capital Territory, Pakistan" | G="Khyber Pakhtunkhwa, Pakistan" | H="Punjab, Pakistan" | I="Sindh, Pakistan" | J="Lagos, Nigeria" | K="Oyo, Nigeria" | L="Ogun, Nigeria" | M="Rivers, Nigeria" | N="Cross River, Nigeria"
[5] A="Long-term income effects from deworming"
[7] A="Treatment effect of deworming on ln(income) in the Miguel and Kremer 2004 study population" [note]
    B:N  entered values: B=0.109, C=0.109, D=0.109, E=0.109, F=0.109, G=0.109, H=0.109, I=0.109, J=0.109, K=0.109, L=0.109, M=0.109, N=0.109  fmt #,##0.000
[8] A="Coverage in the treatment group (Miguel and Kremer)" [note]
    B:N  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75  fmt 0%
[9] A="Coverage in the control group (Miguel and Kremer)" [note]
    B:N  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[10] A="Estimated treatment effect on the treated" [note]
    B:N  =B7/((B8-B9)-B9*B7)   <- as written in B10  fmt #,##0.000
        values: B=0.1569361457, C=0.1569361457, D=0.1569361457, E=0.1569361457, F=0.1569361457, G=0.1569361457, H=0.1569361457, I=0.1569361457, J=0.1569361457, K=0.1569361457, L=0.1569361457, M=0.1569361457, N=0.1569361457
[11] A="Replicability adjustment for deworming" [note]
    B:N  entered values: B=0.13, C=0.13, D=0.13, E=0.13, F=0.13, G=0.13, H=0.13, I=0.13, J=0.13, K=0.13, L=0.13, M=0.13, N=0.13  fmt 0%
[12] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs" [note]
    B:N  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9  fmt 0%
[13] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B:N  entered values: B=2.41, C=2.41, D=2.41, E=2.41, F=2.41, G=2.41, H=2.41, I=2.41, J=2.41, K=2.41, L=2.41, M=2.41, N=2.41  fmt #,##0.00
[14] A="Estimated annual treatment effect on the treated after adjustments"
    B:N  =B10*B11/B13*B12   <- as written in B14  fmt #,##0.00000
        values: B=0.007618891721, C=0.007618891721, D=0.007618891721, E=0.007618891721, F=0.007618891721, G=0.007618891721, H=0.007618891721, I=0.007618891721, J=0.007618891721, K=0.007618891721, L=0.007618891721, M=0.007618891721, N=0.007618891721
[16] A="Discount rate"
    B:N  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B16  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04
[17] A="Average number of years between deworming and the beginning of long-term benefits" [note]
    B:N  entered values: B=8, C=8, D=8, E=8, F=8, G=8, H=8, I=8, J=8, K=8, L=8, M=8, N=8  fmt #,##0
[18] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)"
    B:N  =B14/(1+B16)^B17   <- as written in B18  fmt 0.000
        values: B=0.005567049553, C=0.005567049553, D=0.005567049553, E=0.005567049553, F=0.005567049553, G=0.005567049553, H=0.005567049553, I=0.005567049553, J=0.005567049553, K=0.005567049553, L=0.005567049553, M=0.005567049553, N=0.005567049553
[19] A="Duration of long-term benefits of deworming (in years)" [note]
    B:N  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40  fmt #,##0
[21] A="Present value of lifetime benefits from a year of deworming (before decay adjustment, in terms of increases in ln(income))"
    B:N  =pv(B16,B19,-B18,,1)   <- as written in B21  fmt 0.000
        values: B=0.1145948471, C=0.1145948471, D=0.1145948471, E=0.1145948471, F=0.1145948471, G=0.1145948471, H=0.1145948471, I=0.1145948471, J=0.1145948471, K=0.1145948471, L=0.1145948471, M=0.1145948471, N=0.1145948471
[22] A="Adjustment for benefits decaying over time" [note]
    B:N  entered values: B=-0.1, C=-0.1, D=-0.1, E=-0.1, F=-0.1, G=-0.1, H=-0.1, I=-0.1, J=-0.1, K=-0.1, L=-0.1, M=-0.1, N=-0.1  fmt 0%
[23] A="Present value of lifetime benefits from a year of deworming (after decay adjustment, in terms of increases in ln(income))"
    B:N  =B21*(1+B22)   <- as written in B23  fmt 0.000
        values: B=0.1031353624, C=0.1031353624, D=0.1031353624, E=0.1031353624, F=0.1031353624, G=0.1031353624, H=0.1031353624, I=0.1031353624, J=0.1031353624, K=0.1031353624, L=0.1031353624, M=0.1031353624, N=0.1031353624
[25] A="Multiplier for resource sharing within households" [note]
    B:N  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2  fmt #,##0
[27] A="Adjusted long-term benefits per year of deworming per person assigned to treatment in terms of ln(consumption)"
    B:N  =B25*B23   <- as written in B27  fmt #,##0.00
        values: B=0.2062707248, C=0.2062707248, D=0.2062707248, E=0.2062707248, F=0.2062707248, G=0.2062707248, H=0.2062707248, I=0.2062707248, J=0.2062707248, K=0.2062707248, L=0.2062707248, M=0.2062707248, N=0.2062707248
[29] A="Funding allocation"
[31] A="Percentage of total costs covered by Deworm the World" [note]
    B:N  entered values: B=0.6082843, C=0.4014779, D=0.4014779, E=0.4014779, F=0.4014779, G=0.4014779, H=0.4014779, I=0.4014779, J=0.6735345, K=0.6084396, L=0.6270353205, M=0.6220757006, N=0.5894016136  fmt 0%
[32] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:N  entered values: B=0.0234169, C=0.2573664, D=0.2573664, E=0.2573664, F=0.2573664, G=0.2573664, H=0.2573664, I=0.2573664, J=0, K=0.0090019, L=0, M=0.02311365514, N=0.03518976883  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:N  entered values: B=0.009947, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.001507966139  fmt 0%
[34] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B:N  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.2999999, K=0.3000001, L=0.3, M=0.3, N=0.3  fmt 0%
[35] A="Percentage of total costs covered by drug donations" [note]
    B:N  entered values: B=0.0583518, C=0.0411558, D=0.0411558, E=0.0411558, F=0.0411558, G=0.0411558, H=0.0411558, I=0.0411558, J=0.0264655, K=0.0825584, L=0.07296462213, M=0.05481063817, N=0.07390065144  fmt 0%
[37] A="Number of children dewormed per year"
[39] A="Donation to Deworm the World (arbitrary size)" [note]
    B:N  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000  fmt "$"#,##0
[40] A="Total spending by all contributors" [note]
    B:N  =B39/B31   <- as written in B40  fmt "$"#,##0
        values: B=164396.8125, C=249079.7127, D=249079.7127, E=249079.7127, F=249079.7127, G=249079.7127, H=249079.7127, I=249079.7127, J=148470.4941, K=164354.8513, L=159480.6492, M=160752.1398, N=169663.6007
[41] A="Proportion of deworming going to children — DtW" [note]
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt 0%
[42] A="Worm burden adjustment — DtW" [note]
    B:N  entered values: B=0.205235143, C=0.0355752, D=0.0128676, E=0.1264055, F=0.0075692, G=0.0531569, H=0.0075692, I=0.0128676, J=0.07005326223, K=0.1107694855, L=0.205235143, M=0.08326108198, N=0.1233830741  fmt 0.0%
[43] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:N  =B27*B41*B42   <- as written in B43  fmt 0.00000
        values: B=0.04233400171, C=0.00733812229, D=0.002654209179, E=0.02607375411, F=0.00156130437, G=0.01096471229, H=0.00156130437, I=0.002654209179, J=0.01444993718, K=0.02284850206, L=0.04233400171, M=0.01717432373, N=0.02545031612
[44] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A44,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B44  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
[45] A="Units of value from each year of deworming — DtW"
    B:N  =(B43*B44)   <- as written in B45  fmt 0.0000
        values: B=0.06107505433, C=0.01058667264, D=0.00382921442, E=0.03761647575, F=0.002252486073, G=0.01581873605, H=0.002252486073, I=0.00382921442, J=0.02084685271, K=0.03296342061, L=0.06107505433, M=0.02477731168, N=0.03671704486
[46] A="Cost per child dewormed (per year) — DtW" [note]
    B:N  entered values: B=0.64757, C=0.74247, D=0.74247, E=0.74247, F=0.74247, G=0.74247, H=0.74247, I=0.74247, J=0.75506, K=0.78975, L=1.518246103, M=0.7480077174, N=1.161227598  fmt "$"#,##0.00
[47] A="Total number of children dewormed (per year) — DtW"
    B:N  =B40/B46   <- as written in B47  fmt #,##0
        values: B=253867.246, C=335474.4471, D=335474.4471, E=335474.4471, F=335474.4471, G=335474.4471, H=335474.4471, I=335474.4471, J=196634.0345, K=208109.9732, L=105042.6864, M=214907.0606, N=146107.1033
[49] A="Intuition check"
[51] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B:N  =product(B11:B12,B42)   <- as written in B51  fmt 0.00%
        values: B=0.02401251173, C=0.0041622984, D=0.0015055092, E=0.0147894435, F=0.0008855964, G=0.0062193573, H=0.0008855964, I=0.0015055092, J=0.008196231681, K=0.0129600298, L=0.02401251173, M=0.009741546592, N=0.01443581967
[53] A="Initial results"
[55]
    A:N  =A43   <- as written in A55  fmt 0.000
        values: A=Present value of lifetime benefits from …, B=0.04233400171, C=0.00733812229, D=0.002654209179, E=0.02607375411, F=0.00156130437, G=0.01096471229, H=0.00156130437, I=0.002654209179, J=0.01444993718, K=0.02284850206, L=0.04233400171, M=0.01717432373, N=0.02545031612
[56]
    A:N  =A44   <- as written in A56  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
[57]
    A:N  =A47   <- as written in A57  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, B=253867.246, C=335474.4471, D=335474.4471, E=335474.4471, F=335474.4471, G=335474.4471, H=335474.4471, I=335474.4471, J=196634.0345, K=208109.9732, L=105042.6864, M=214907.0606, N=146107.1033
[58] A="Total units of value generated"
    B:N  =product(B55:B57)   <- as written in B58  fmt #,##0
        values: B=15504.95584, C=3551.55815, D=1284.60359, E=12619.3664, F=755.6515198, G=5306.78173, H=755.6515198, I=1284.60359, J=4099.200754, K=6860.016579, L=6415.487778, M=5324.819221, N=5364.621068
[59] A="Units of value generated per dollar spent"
    B:N  =B58/B40   <- as written in B59  fmt #,##0.000
        values: B=0.09431421211, C=0.01425872108, D=0.005157399518, E=0.05066396723, F=0.003033773853, G=0.02130555585, H=0.003033773853, I=0.005157399518, J=0.0276095313, K=0.04173905744, L=0.04022737435, M=0.03312440647, N=0.03161916314
[61] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:N  =B59/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B61  fmt #,##0.0
        values: B=28.11544429, C=4.250581849, D=1.537441448, E=15.1031315, F=0.9043801337, G=6.351271512, H=0.9043801337, I=1.537441448, J=8.230511838, K=12.44258016, L=11.99194137, M=9.87451821, N=9.425799143
[63] A="Supplemental charity-level adjustments — Deworm the World" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[67] A="Ineffective goods" [note]
    B:N  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02  fmt 0%
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[69] A="Total adjustment for risk of wastage"
    B:N  =SUM(B66:B68)   <- as written in B69  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02
[71] A="Quality of monitoring and evaluation"
[72] A="Misappropriation without monitoring results" [note]
    B:N  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[73] A="False monitoring results" [note]
    B:N  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01  fmt 0%
[74] A="Total adjustment for quality of monitoring and evaluation"
    B:N  =sum(B71:B73)   <- as written in B74  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[78] A="Non-funding bottlenecks" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[79] A="Within-org fungibility" [note]
    B:N  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B:N  =sum(B77:B79)   <- as written in B80  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[82] A="Total adjustment factor"
    B:N  =1-sum(B69,B74,B80)   <- as written in B82  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91, I=0.91, J=0.87, K=0.87, L=0.87, M=0.87, N=0.87
[84] A="Results after supplemental charity-level adjustments"
[86] A="Total units of value generated"
    B:N  =B58*B82   <- as written in B86  fmt #,##0
        values: B=14109.50982, C=3231.917916, D=1168.989267, E=11483.62343, F=687.642883, G=4829.171374, H=687.642883, I=1168.989267, J=3566.304656, K=5968.214424, L=5581.474367, M=4632.592722, N=4667.220329
[87] A="Units of value per dollar spent"
    B:N  =B86/B40   <- as written in B87  fmt #,##0.000
        values: B=0.08582593302, C=0.01297543618, D=0.004693233561, E=0.04610421018, F=0.002760734206, G=0.01938805582, H=0.002760734206, I=0.004693233561, J=0.02402029223, K=0.03631297997, L=0.03499781568, M=0.02881823363, N=0.02750867193
[88] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:N  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B88  fmt 0.0
        values: B=25.5850543, C=3.868029483, D=1.399071718, E=13.74384967, F=0.8229859216, G=5.779657076, H=0.8229859216, I=1.399071718, J=7.160545299, K=10.82504474, L=10.432989, M=8.590830843, N=8.200445255
[90] A="Supplemental intervention-level adjustments — Deworming" [note]
[91] A="Outcomes included in our core model (above)"
[92]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Developmental effects
[94] A="Supplemental intervention-level adjustments"
[95]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled",'Supplemental intervention-level'!B:B="Unlimit HealthDTWI")   <- Google-only formula recovered from the export wrapper, as in A95; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:N  =iferror(if(isblank($A95),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A95)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B95  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008
[96]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A96; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=HIV reduction
    B:N  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B96  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[97]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A97; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Possible increases in diseases of afflue…
    B:N  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B97  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[98]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A98; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Averted mortality
    B:N  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B98  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035
[99]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A99; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:N  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B99  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09
[100]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A100; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:N  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B100  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1
[101]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A101; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B:N  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B101  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04
[102]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A102; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Drug resistance
    B:N  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B102  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04
[103]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A103; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Unprogrammed deworming
    B:N  =iferror(if(isblank($A103),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A103)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B103  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14
[104]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A104; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Marginal funding goes to lower priority …
    B:N  =iferror(if(isblank($A104),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A104)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B104  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[105]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A105; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=General equilibrium effects
    B:N  =iferror(if(isblank($A105),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A105)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B105  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03
[106]
    B:N  =iferror(if(isblank($A106),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A106)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B106  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=
[107]
    B:N  =iferror(if(isblank($A107),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A107)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B107  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=
[108] A="Total adjustment factor"
    B:N  =1+sum(B94:B107)   <- as written in B108  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073, J=1.073, K=1.073, L=1.073, M=1.073, N=1.073
[110] A="Results after supplemental intervention-level adjustments"
[112] A="Total units of value generated"
    B:N  =B86*B108   <- as written in B112  fmt #,##0
        values: B=15139.50403, C=3467.847924, D=1254.325484, E=12321.92794, F=737.8408134, G=5181.700885, H=737.8408134, I=1254.325484, J=3826.644896, K=6403.894077, L=5988.921995, M=4970.771991, N=5007.927413
[113] A="Units of value per dollar spent"
    B:N  =B112/B40   <- as written in B113  fmt #,##0.000
        values: B=0.09209122613, C=0.01392264302, D=0.005035839611, E=0.04946981752, F=0.002962267803, G=0.0208033839, H=0.002962267803, I=0.005035839611, J=0.02577377357, K=0.03896382751, L=0.03755265623, M=0.03092196469, N=0.02951680498
[114] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:N  =B113/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B114  fmt #,##0.0
        values: B=27.45276327, C=4.150395635, D=1.501203953, E=14.7471507, F=0.8830638939, G=6.201572042, H=0.8830638939, I=1.501203953, J=7.683265106, K=11.615273, L=11.19459719, M=9.217961494, N=8.799077758
[116] A="Leverage/Funging adjustment" [note]
[118] A="Cost per treatment breakdown:" [note]
[119] A="Deworm the World"
    B:N  =B31*B$46   <- as written in B119  fmt "$"#,##0.00
        values: B=0.3939066642, C=0.2980852964, D=0.2980852964, E=0.2980852964, F=0.2980852964, G=0.2980852964, H=0.2980852964, I=0.2980852964, J=0.5085589596, K=0.4805151741, L=0.9519939317, M=0.4653174248, N=0.68442942
[120] A="Other philanthropic actors"
    B:N  =B32*B$46   <- as written in B120  fmt "$"#,##0.00
        values: B=0.01516408193, C=0.191086831, D=0.191086831, E=0.191086831, F=0.191086831, G=0.191086831, H=0.191086831, I=0.191086831, J=0, K=0.007109250525, L=0, M=0.01728919242, N=0.04086333073
[121] A="Government financial costs"
    B:N  =B33*B$46   <- as written in B121  fmt "$"#,##0.00
        values: B=0.00644137879, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.001751091897
[122] A="Government in-kind costs"
    B:N  =B34*B$46   <- as written in B122  fmt "$"#,##0.00
        values: B=0.194271, C=0.222741, D=0.222741, E=0.222741, F=0.222741, G=0.222741, H=0.222741, I=0.222741, J=0.2265179245, K=0.236925079, L=0.4554738309, M=0.2244023152, N=0.3483682794
[123] A="Drug donations"
    B:N  =B35*B$46   <- as written in B123  fmt "$"#,##0.00
        values: B=0.03778687513, C=0.03055694683, D=0.03055694683, E=0.03055694683, F=0.03055694683, G=0.03055694683, H=0.03055694683, I=0.03055694683, J=0.01998304043, K=0.0652004964, L=0.1107782532, M=0.04099878035, N=0.08581547597
[124] A="Total costs"
    B:N  =sum(B119:B123)   <- as written in B124  fmt "$"#,##0.00
        values: B=0.64757, C=0.7424700742, D=0.7424700742, E=0.7424700742, F=0.7424700742, G=0.7424700742, H=0.7424700742, I=0.7424700742, J=0.7550599245, K=0.78975, L=1.518246016, M=0.7480077128, N=1.161227598
[125] A="CHECKSUM"
    B:N  =(B124-B46)/B124   <- as written in B125  fmt 0.00%
        values: B=0, C=9.999998984e-08, D=9.999998984e-08, E=9.999998984e-08, F=9.999998984e-08, G=9.999998984e-08, H=9.999998984e-08, I=9.999998984e-08, J=-1.0000001e-07, K=0, L=-5.740709758e-08, M=-6.107902757e-09, N=0
[127] A="Total expenditure attributable to different actors:"
[128] A="Deworm the World"
    B:N  =B31*B$40   <- as written in B128  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000
[129] A="Other philanthropic actors"
    B:N  =B32*B$40   <- as written in B129  fmt "$"#,##0
        values: B=3849.663718, C=64104.74898, D=64104.74898, E=64104.74898, F=64104.74898, G=64104.74898, H=64104.74898, I=64104.74898, J=0, K=1479.505936, L=0, M=3715.569523, N=5970.422886
[130] A="Government financial costs"
    B:N  =B33*B$40   <- as written in B130  fmt "$"#,##0
        values: B=1635.255094, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=255.8469648
[131] A="Government in-kind costs"
    B:N  =B34*B$40   <- as written in B131  fmt "$"#,##0
        values: B=49319.04374, C=74723.91382, D=74723.91382, E=74723.91382, F=74723.91382, G=74723.91382, H=74723.91382, I=74723.91382, J=44541.13338, K=49306.47183, L=47844.19477, M=48225.64195, N=50899.0802
[132] A="Drug donations"
    B:N  =B35*B$40   <- as written in B132  fmt "$"#,##0
        values: B=9592.849922, C=10251.07484, D=10251.07484, E=10251.07484, F=10251.07484, G=10251.07484, H=10251.07484, I=10251.07484, J=3929.345861, K=13568.87356, L=11636.44531, M=8810.927371, N=12538.25062
[133] A="Total expenditure"
    B:N  =sum(B128:B132)   <- as written in B133  fmt "$"#,##0
        values: B=164396.8125, C=249079.7376, D=249079.7376, E=249079.7376, F=249079.7376, G=249079.7376, H=249079.7376, I=249079.7376, J=148470.4792, K=164354.8513, L=159480.6401, M=160752.1388, N=169663.6007
[135] A="Upstream / downstream expenditure"
[136] A="Expenditure causally upstream of our donation" [note]
    B:N  =sum(B128:B129,B130)   <- as written in B136  fmt "$"#,##0
        values: B=105484.9188, C=164104.749, D=164104.749, E=164104.749, F=164104.749, G=164104.749, H=164104.749, I=164104.749, J=100000, K=101479.5059, L=100000, M=103715.5695, N=106226.2699
[137] A="Expenditure causally downstream of our donation" [note]
    B:N  =sum(B132,B131)   <- as written in B137  fmt "$"#,##0
        values: B=58911.89367, C=84974.98866, D=84974.98866, E=84974.98866, F=84974.98866, G=84974.98866, H=84974.98866, I=84974.98866, J=48470.47924, K=62875.34539, L=59480.64008, M=57036.56932, N=63437.33081
[139] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[140] A="Domestic government financial costs"
    B:N  ='Value of counterfactual spendin'!$B$41   <- as written in B140  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176
[141] A="Domestic government in-kind costs"
    B:N  ='Value of counterfactual spendin'!$B$41   <- as written in B141  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176
[142] A="Donated drug costs"
    B:N  ='Value of counterfactual spendin'!$B$43   <- as written in B142  fmt 0.000
        values: B=0.00433715893, C=0.00433715893, D=0.00433715893, E=0.00433715893, F=0.00433715893, G=0.00433715893, H=0.00433715893, I=0.00433715893, J=0.00433715893, K=0.00433715893, L=0.00433715893, M=0.00433715893, N=0.00433715893
[144] A="Probability of scenarios in absence of philanthropic spending"
[145] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:N  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2  fmt 0%
[146] A="Scenario 3: Government financial costs would stay the same" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[147] A="Scenario 4: Distributions would go unfunded" [note]
    B:N  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8  fmt 0%
[149] A="What fraction of the program would still happen?"
[150] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =1   <- as written in B150  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[151] A="Scenario 3: Government financial costs would stay the same"
    B:N  =B130/B136   <- as written in B151  fmt 0.0%
        values: B=0.01550226432, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.002408509356
[152] A="Scenario 4: Distributions would go unfunded"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[154] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[155] A="Scenario 1: Government costs would replace philanthropic costs"
[156] A="Government financial"
    B:N  =sum(B128:B129)   <- as written in B156  fmt "$"#,##0
        values: B=103849.6637, C=164104.749, D=164104.749, E=164104.749, F=164104.749, G=164104.749, H=164104.749, I=164104.749, J=100000, K=101479.5059, L=100000, M=103715.5695, N=105970.4229
[157] A="Government in-kind"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[158] A="Donated drugs"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[160] A="Scenario 3: Government financial costs would stay the same"
[161] A="Government financial"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[162] A="Government in-kind" [note]
    B:N  =(B131-B151*B131)*-1   <- as written in B162  fmt "$"#,##0
        values: B=-48554.48689, C=-74723.91382, D=-74723.91382, E=-74723.91382, F=-74723.91382, G=-74723.91382, H=-74723.91382, I=-74723.91382, J=-44541.13338, K=-49306.47183, L=-47844.19477, M=-48225.64195, N=-50776.48929
[163] A="Donated drugs" [note]
    B:N  =(B132-B151*B132)*-1   <- as written in B163  fmt "$"#,##0
        values: B=-9444.139027, C=-10251.07484, D=-10251.07484, E=-10251.07484, F=-10251.07484, G=-10251.07484, H=-10251.07484, I=-10251.07484, J=-3929.345861, K=-13568.87356, L=-11636.44531, M=-8810.927371, N=-12508.05212
[165] A="Scenario 4: Distributions would go unfunded"
[166] A="Government financial"
    B:N  =-B130   <- as written in B166  fmt "$"#,##0
        values: B=-1635.255094, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=-255.8469648
[167] A="Government in-kind" [note]
    B:N  =-B131   <- as written in B167  fmt "$"#,##0
        values: B=-49319.04374, C=-74723.91382, D=-74723.91382, E=-74723.91382, F=-74723.91382, G=-74723.91382, H=-74723.91382, I=-74723.91382, J=-44541.13338, K=-49306.47183, L=-47844.19477, M=-48225.64195, N=-50899.0802
[168] A="Donated drugs" [note]
    B:N  =-B132   <- as written in B168  fmt "$"#,##0
        values: B=-9592.849922, C=-10251.07484, D=-10251.07484, E=-10251.07484, F=-10251.07484, G=-10251.07484, H=-10251.07484, I=-10251.07484, J=-3929.345861, K=-13568.87356, L=-11636.44531, M=-8810.927371, N=-12538.25062
[170] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[171] A="Scenario 1: Government costs would replace philanthropic costs"
[172] A="Government financial"
    B:N  =B156*B$113   <- as written in B172  fmt #,##0
        values: B=9563.642865, C=2284.771838, D=826.4051953, E=8118.231987, F=486.1222142, G=3413.934092, H=486.1222142, I=826.4051953, J=2577.377357, K=3954.029965, L=3755.265623, M=3207.089178, N=3127.908306
[173] A="Government in-kind"
    B:N  =B157*B$113   <- as written in B173  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[174] A="Donated drugs"
    B:N  =B158*B$113   <- as written in B174  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[176] A="Scenario 3: Government financial costs would stay the same"
[177] A="Government financial"
    B:N  =B161*B$113   <- as written in B177  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[178] A="Government in-kind"
    B:N  =B162*B$113   <- as written in B178  fmt #,##0
        values: B=-4471.442232, C=-1040.354377, D=-376.2976451, E=-3696.578381, F=-221.352244, G=-1554.510265, H=-221.352244, I=-376.2976451, J=-1147.993086, K=-1921.168864, L=-1796.676599, M=-1491.231597, N=-1498.759732
[179] A="Donated drugs"
    B:N  =B163*B$113   <- as written in B179  fmt #,##0
        values: B=-869.7223427, C=-142.7220556, D=-51.62276874, E=-507.1188018, F=-30.36642895, G=-213.2570453, H=-30.36642895, I=-51.62276874, J=-101.2740705, K=-528.6952488, L=-436.9794304, M=-272.451185, N=-369.1977351
[181] A="Scenario 4: Distributions would go unfunded"
[182] A="Government financial"
    B:N  =B166*B$113   <- as written in B182  fmt #,##0
        values: B=-150.5926466, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=-7.551784964
[183] A="Government in-kind"
    B:N  =B167*B$113   <- as written in B183  fmt #,##0
        values: B=-4541.85121, C=-1040.354377, D=-376.2976451, E=-3696.578381, F=-221.352244, G=-1554.510265, H=-221.352244, I=-376.2976451, J=-1147.993086, K=-1921.168864, L=-1796.676599, M=-1491.231597, N=-1502.378224
[184] A="Donated drugs"
    B:N  =B168*B$113   <- as written in B184  fmt #,##0
        values: B=-883.4173114, C=-142.7220556, D=-51.62276874, E=-507.1188018, F=-30.36642895, G=-213.2570453, H=-30.36642895, I=-51.62276874, J=-101.2740705, K=-528.6952488, L=-436.9794304, M=-272.451185, N=-370.0890982
[187] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[188] A="Scenario 1: Government costs would replace philanthropic costs"
[189] A="Government financial"
    B:N  =-B156*B140   <- as written in B189  fmt #,##0
        values: B=-371.648056, C=-587.2836633, D=-587.2836633, E=-587.2836633, F=-587.2836633, G=-587.2836633, H=-587.2836633, I=-587.2836633, J=-357.8712176, K=-363.1659435, L=-357.8712176, M=-371.1681715, N=-379.2376426
[190] A="Government in-kind"
    B:N  =-B157*B141   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[191] A="Donated drugs"
    B:N  =-B158*B142   <- as written in B191  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[193] A="Scenario 3: Government financial costs would stay the same"
[194] A="Government financial"
    B:N  =-B161*B140   <- as written in B194  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[195] A="Government in-kind"
    B:N  =-B162*B141   <- as written in B195  fmt #,##0
        values: B=173.7625334, C=267.4153802, D=267.4153802, E=267.4153802, F=267.4153802, G=267.4153802, H=267.4153802, I=267.4153802, J=159.3998963, K=176.4536711, L=171.2206024, M=172.585692, N=181.7144405
[196] A="Donated drugs"
    B:N  =-B163*B142   <- as written in B196  fmt #,##0
        values: B=40.96073192, C=44.46054079, D=44.46054079, E=44.46054079, F=44.46054079, G=44.46054079, H=44.46054079, I=44.46054079, J=17.04219749, K=58.85036112, L=50.46911268, M=38.21439233, N=54.24940995
[198] A="Scenario 4: Distributions would go unfunded"
[199] A="Government financial"
    B:N  =-B166*B140   <- as written in B199  fmt #,##0
        values: B=5.852107314, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.915602648
[200] A="Government in-kind"
    B:N  =-B167*B141   <- as written in B200  fmt #,##0
        values: B=176.4986623, C=267.4153802, D=267.4153802, E=267.4153802, F=267.4153802, G=267.4153802, H=267.4153802, I=267.4153802, J=159.3998963, K=176.4536711, L=171.2206024, M=172.585692, N=182.153158
[201] A="Donated drugs"
    B:N  =-B168*B142   <- as written in B201  fmt #,##0
        values: B=41.60571471, C=44.46054079, D=44.46054079, E=44.46054079, F=44.46054079, G=44.46054079, H=44.46054079, I=44.46054079, J=17.04219749, K=58.85036112, L=50.46911268, M=38.21439233, N=54.38038562
[204] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[205] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =sum(B172:B174,B189:B191)   <- as written in B205  fmt #,##0
        values: B=9191.994809, C=1697.488175, D=239.121532, E=7530.948323, F=-101.161449, G=2826.650429, H=-101.161449, I=239.121532, J=2219.506139, K=3590.864021, L=3397.394405, M=2835.921007, N=2748.670663
[206] A="Scenario 3: Government financial costs would stay the same"
    B:N  =sum(B177:B179,B194:B196)   <- as written in B206  fmt #,##0
        values: B=-5126.441309, C=-871.2005118, D=-116.0444929, E=-3891.821262, F=60.15724801, G=-1455.89139, H=60.15724801, I=-116.0444929, J=-1072.825063, K=-2214.56008, L=-2011.966314, M=-1552.882698, N=-1631.993617
[207] A="Scenario 4: Distributions would go unfunded"
    B:N  =sum(B182:B184,B199:B201)   <- as written in B207  fmt #,##0
        values: B=-5351.904683, C=-871.2005118, D=-116.0444929, E=-3891.821262, F=60.15724801, G=-1455.89139, H=60.15724801, I=-116.0444929, J=-1072.825063, K=-2214.56008, L=-2011.966314, M=-1552.882698, N=-1642.569961
[209] A="Net units of value created by philanthropic spending"
[210] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =sum(B$31:B$32)*B$112-B205   <- as written in B210  fmt #,##0
        values: B=371.648056, C=587.2836633, D=587.2836633, E=587.2836633, F=587.2836633, G=587.2836633, H=587.2836633, I=587.2836633, J=357.8712176, K=363.1659435, L=357.8712176, M=371.1681715, N=379.2376426
[211] A="Scenario 3: Government financial costs would stay the same"
    B:N  =sum(B$31:B$32)*B$112-B206   <- as written in B211  fmt #,##0
        values: B=14690.08417, C=3155.97235, D=942.4496881, E=12010.05325, F=425.9649662, G=4869.825482, H=425.9649662, I=942.4496881, J=3650.20242, K=6168.590045, L=5767.231936, M=4759.971876, N=4759.901923
[212] A="Scenario 4: Distributions would go unfunded"
    B:N  =sum(B$31:B$32)*B$112-B207   <- as written in B212  fmt #,##0
        values: B=14915.54755, C=3155.97235, D=942.4496881, E=12010.05325, F=425.9649662, G=4869.825482, H=425.9649662, I=942.4496881, J=3650.20242, K=6168.590045, L=5767.231936, M=4759.971876, N=4770.478267
[213] A="Overall"
    B:N  =SUMPRODUCT(B210:B212,B145:B147)   <- as written in B213  fmt #,##0
        values: B=12006.76765, C=2642.234612, D=871.4164831, E=9725.499331, F=458.2287056, G=4013.317118, H=458.2287056, I=871.4164831, J=2991.736179, K=5007.505225, L=4685.359793, M=3882.211135, N=3892.230142
[215] A="Results after leverage / funging adjustment"
[217] A="Total units of value generated, after accounting for leverage/funging"
    B:N  =B213   <- as written in B217  fmt #,##0
        values: B=12006.76765, C=2642.234612, D=871.4164831, E=9725.499331, F=458.2287056, G=4013.317118, H=458.2287056, I=871.4164831, J=2991.736179, K=5007.505225, L=4685.359793, M=3882.211135, N=3892.230142
[218] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:N  =B217/sum(B128:B129)   <- as written in B218  fmt #,##0.000
        values: B=0.1156168178, C=0.0161009028, D=0.005310123495, E=0.05926397251, F=0.002792293998, G=0.02445582558, H=0.002792293998, I=0.005310123495, J=0.02991736179, K=0.04934499019, L=0.04685359793, M=0.03743132447, N=0.03672940086
[220] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:N  =B218/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B220  fmt #,##0.0
        values: B=34.46583635, C=4.799743598, D=1.582969077, E=17.66682751, F=0.832394022, G=7.290379534, H=0.832394022, I=1.582969077, J=8.918485348, K=14.70993917, L=13.96724516, M=11.15842771, N=10.94918147
[221] A="% change in cost-effectiveness from leverage and funging"
    B:N  =(B220-B114)/B114   <- as written in B221  fmt 0%
        values: B=0.2554596423, C=0.1564544733, D=0.05446636606, E=0.197982436, F=-0.05737962139, G=0.175569595, H=-0.05737962139, I=0.05446636606, J=0.1607676196, K=0.266430773, L=0.2476773319, M=0.210509256, N=0.2443555761
```
