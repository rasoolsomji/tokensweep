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
[16] A="Discount rate" [note]
    B:N  entered values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04  fmt 0.0%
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
    B:N  entered values: B=0.6082843, C=0.4014779, D=0.4014779, E=0.4014779, F=0.4014779, G=0.2986440567, H=0.4014779, I=0.4014779, J=0.6581647871, K=0.6084396, L=0.6270353205, M=0.6287920621, N=0.5974066447  fmt 0%
[32] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:N  entered values: B=0.0234169, C=0.2573664, D=0.2573664, E=0.2573664, F=0.2573664, G=0.3402887206, H=0.2573664, I=0.2573664, J=0, K=0.0090019, L=0, M=0.01949191686, N=0.03230288691  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:N  entered values: B=0.009947, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.001507966139  fmt 0%
[34] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B:N  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.2999999, K=0.3000001, L=0.3, M=0.3, N=0.3  fmt 0%
[35] A="Percentage of total costs covered by drug donations" [note]
    B:N  entered values: B=0.0583518, C=0.0411558, D=0.0411558, E=0.0411558, F=0.0411558, G=0.05962208168, H=0.0411558, I=0.0411558, J=0.0418352383, K=0.0825584, L=0.07296462213, M=0.05171601665, N=0.06898751086  fmt 0%
[37] A="Number of children dewormed per year"
[39] A="Donation to Deworm the World (arbitrary size)" [note]
    B:N  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000  fmt "$"#,##0
[40] A="Total spending by all contributors" [note]
    B:N  =B39/B31   <- as written in B40  fmt "$"#,##0
        values: B=164396.8125, C=249079.7127, D=249079.7127, E=249079.7127, F=249079.7127, G=334846.7775, H=249079.7127, I=249079.7127, J=151937.6332, K=164354.8513, L=159480.6492, M=159035.0865, N=167390.1703
[41] A="Proportion of deworming going to children — DtW" [note]
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt 0%
[42] A="Worm burden adjustment — DtW" [note]
    B:N  entered values: B=0.205235143, C=0.0355752, D=0.0128676, E=0.1264055, F=0.0075692, G=0.0531569, H=0.0075692, I=0.0128676, J=0.07005326223, K=0.1107694855, L=0.205235143, M=0.08326108198, N=0.1233830741  fmt 0.0%
[43] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:N  =B27*B41*B42   <- as written in B43  fmt 0.00000
        values: B=0.04233400171, C=0.00733812229, D=0.002654209179, E=0.02607375411, F=0.00156130437, G=0.01096471229, H=0.00156130437, I=0.002654209179, J=0.01444993718, K=0.02284850206, L=0.04233400171, M=0.01717432373, N=0.02545031612
[44] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:N  entered values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041  fmt #,##0.00
[45] A="Units of value from each year of deworming — DtW"
    B:N  =(B43*B44)   <- as written in B45  fmt 0.0000
        values: B=0.06107505433, C=0.01058667264, D=0.00382921442, E=0.03761647575, F=0.002252486073, G=0.01581873605, H=0.002252486073, I=0.00382921442, J=0.02084685271, K=0.03296342061, L=0.06107505433, M=0.02477731168, N=0.03671704486
[46] A="Cost per child dewormed (per year) — DtW" [note]
    B:N  entered values: B=0.64757, C=0.59, D=0.59, E=0.59, F=0.59, G=0.5582714, H=0.59, I=0.59, J=1.11355, K=0.78975, L=1.518246103, M=0.7424582663, N=1.149744282  fmt "$"#,##0.00
[47] A="Total number of children dewormed (per year) — DtW"
    B:N  =B40/B46   <- as written in B47  fmt #,##0
        values: B=253867.246, C=422169.0046, D=422169.0046, E=422169.0046, F=422169.0046, G=599792.1037, H=422169.0046, I=422169.0046, J=136444.3745, K=208109.9732, L=105042.6864, M=214200.7083, N=145589.0435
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
        values: A=Total number of children dewormed (per y…, B=253867.246, C=422169.0046, D=422169.0046, E=422169.0046, F=422169.0046, G=599792.1037, H=422169.0046, I=422169.0046, J=136444.3745, K=208109.9732, L=105042.6864, M=214200.7083, N=145589.0435
[58] A="Total units of value generated"
    B:N  =product(B55:B57)   <- as written in B58  fmt #,##0
        values: B=15504.95584, C=4469.36505, D=1616.57564, E=15880.51012, F=950.9298032, G=9487.952974, H=950.9298032, I=1616.57564, J=2844.435777, K=6860.016579, L=6415.487778, M=5307.31771, N=5345.599442
[59] A="Units of value generated per dollar spent"
    B:N  =B58/B40   <- as written in B59  fmt #,##0.00
        values: B=0.09431421211, C=0.01794351294, D=0.006490193932, E=0.06375673856, F=0.003817773004, G=0.02833520766, H=0.003817773004, I=0.006490193932, J=0.01872107468, K=0.04173905744, L=0.04022737435, M=0.03337199247, N=0.03193496627
[61] A="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note]
    B:N  entered values: B=0.0033545, C=0.0033545, D=0.0033545, E=0.0033545, F=0.0033545, G=0.0033545, H=0.0033545, I=0.0033545, J=0.0033545, K=0.0033545, L=0.0033545, M=0.0033545, N=0.0033545  fmt #,##0.000
[63] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:N  =B59/B61   <- as written in B63  fmt #,##0.0
        values: B=28.11572875, C=5.34908718, D=1.934772375, E=19.00633136, F=1.138104935, G=8.446924329, H=1.138104935, I=1.934772375, J=5.580883791, K=12.44270605, L=11.99206271, M=9.948425242, N=9.520037641
[65] A="Supplemental grantee-level adjustments — Deworm the World" [note]
[67] A="Risk of wastage"
[68] A="Double treatment" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[69] A="Ineffective goods" [note]
    B:N  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02  fmt 0%
[70] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[71] A="Total adjustment for risk of wastage"
    B:N  =SUM(B68:B70)   <- as written in B71  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02
[73] A="Quality of monitoring and evaluation"
[74] A="Misappropriation without monitoring results" [note]
    B:N  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[75] A="False monitoring results" [note]
    B:N  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01  fmt 0%
[76] A="Total adjustment for quality of monitoring and evaluation"
    B:N  =sum(B73:B75)   <- as written in B76  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[78] A="Confidence in funds being used for intended purpose"
[79] A="Change of priorities" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[80] A="Non-funding bottlenecks" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[81] A="Within-org fungibility" [note]
    B:N  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[82] A="Total adjustment for confidence in funds being used for intended purpose"
    B:N  =sum(B79:B81)   <- as written in B82  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[84] A="Total adjustment factor"
    B:N  =1-sum(B71,B76,B82)   <- as written in B84  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91, I=0.91, J=0.87, K=0.87, L=0.87, M=0.87, N=0.87
[86] A="Results after supplemental grantee-level adjustments"
[88] A="Total units of value generated"
    B:N  =B58*B84   <- as written in B88  fmt #,##0
        values: B=14109.50982, C=4067.122195, D=1471.083833, E=14451.26421, F=865.3461209, G=8634.037206, H=865.3461209, I=1471.083833, J=2474.659126, K=5968.214424, L=5581.474367, M=4617.366408, N=4650.671515
[89] A="Units of value per dollar spent"
    B:N  =B88/B40   <- as written in B89  fmt #,##0.000
        values: B=0.08582593302, C=0.01632859678, D=0.005906076478, E=0.05801863209, F=0.003474173434, G=0.02578503897, H=0.003474173434, I=0.005906076478, J=0.01628733497, K=0.03631297997, L=0.03499781568, M=0.02903363345, N=0.02778342065
[90] A="Cost-effectiveness in multiples of cash transfers, after supplemental grantee-level adjustments"
    B:N  =B89/B61   <- as written in B90  fmt 0.0
        values: B=25.58531317, C=4.867669334, D=1.760642861, E=17.29576154, F=1.035675491, G=7.686701139, H=1.035675491, I=1.760642861, J=4.855368898, K=10.82515426, L=10.43309455, M=8.655129961, N=8.282432748
[92] A="Supplemental intervention-level adjustments — Deworming" [note]
[93] A="Outcomes included in our core model (above)"
[94] A="Developmental effects"
[96] A="Supplemental intervention-level adjustments" [note]
[97] A="Direct health effects"
    B:N  entered values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008  fmt 0%
[98] A="HIV reduction"
    B:N  entered values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06  fmt 0%
[99] A="Possible increases in diseases of affluence (harms of deworming)"
    B:N  entered values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025  fmt 0%
[100] A="Averted mortality"
    B:N  entered values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035  fmt 0%
[101] A="Short-term anemia effects"
    B:N  entered values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09  fmt 0%
[102] A="Investment of income increases"
    B:N  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1  fmt 0%
[103] A="Non-income long-run benefits of deworming"
    B:N  entered values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04  fmt 0%
[104] A="Drug resistance"
    B:N  entered values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04  fmt 0%
[105] A="Unprogrammed deworming"
    B:N  entered values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14  fmt 0%
[106] A="Marginal funding goes to lower priority areas"
    B:N  entered values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025  fmt 0%
[107] A="General equilibrium effects"
    B:N  entered values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03  fmt 0%
[110] A="Total adjustment factor"
    B:N  =1+sum(B96:B109)   <- as written in B110  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073, J=1.073, K=1.073, L=1.073, M=1.073, N=1.073
[112] A="Results after supplemental intervention-level adjustments"
[114] A="Total units of value generated"
    B:N  =B88*B110   <- as written in B114  fmt #,##0
        values: B=15139.50403, C=4364.022115, D=1578.472952, E=15506.2065, F=928.5163877, G=9264.321922, H=928.5163877, I=1578.472952, J=2655.309242, K=6403.894077, L=5988.921995, M=4954.434156, N=4990.170535
[115] A="Units of value per dollar spent"
    B:N  =B114/B40   <- as written in B115  fmt #,##0.000
        values: B=0.09209122613, C=0.01752058434, D=0.006337220061, E=0.06225399223, F=0.003727788095, G=0.02766734682, H=0.003727788095, I=0.006337220061, J=0.01747631042, K=0.03896382751, L=0.03755265623, M=0.03115308869, N=0.02981161036
[116] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:N  =B115/B61   <- as written in B116  fmt #,##0.0
        values: B=27.45304103, C=5.223009195, D=1.88916979, E=18.55835213, F=1.111279802, G=8.247830322, H=1.111279802, I=1.88916979, J=5.209810828, K=11.61539052, L=11.19471046, M=9.286954448, N=8.887050339
[118] A="Leverage/Funging adjustment" [note]
[120] A="Cost per treatment breakdown:" [note]
[121] A="Deworm the World"
    B:N  =B31*B$46   <- as written in B121  fmt "$"#,##0.00
        values: B=0.3939066642, C=0.236871961, D=0.236871961, E=0.236871961, F=0.236871961, G=0.1667244356, H=0.236871961, I=0.236871961, J=0.7328993987, K=0.4805151741, L=0.9519939317, M=0.4668518643, N=0.6868648738
[122] A="Other philanthropic actors"
    B:N  =B32*B$46   <- as written in B122  fmt "$"#,##0.00
        values: B=0.01516408193, C=0.151846176, D=0.151846176, E=0.151846176, F=0.151846176, G=0.1899734605, H=0.151846176, I=0.151846176, J=0, K=0.007109250525, L=0, M=0.0144719348, N=0.03714005952
[123] A="Government financial costs"
    B:N  =B33*B$46   <- as written in B123  fmt "$"#,##0.00
        values: B=0.00644137879, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.001733775445
[124] A="Government in-kind costs"
    B:N  =B34*B$46   <- as written in B124  fmt "$"#,##0.00
        values: B=0.194271, C=0.177, D=0.177, E=0.177, F=0.177, G=0.16748142, H=0.177, I=0.177, J=0.3340648886, K=0.236925079, L=0.4554738309, M=0.2227374799, N=0.3449232846
[125] A="Drug donations"
    B:N  =B35*B$46   <- as written in B125  fmt "$"#,##0.00
        values: B=0.03778687513, C=0.024281922, D=0.024281922, E=0.024281922, F=0.024281922, G=0.03328530301, H=0.024281922, I=0.024281922, J=0.0465856296, K=0.0652004964, L=0.1107782532, M=0.03839698406, N=0.07931799614
[126] A="Total costs"
    B:N  =sum(B121:B125)   <- as written in B126  fmt "$"#,##0.00
        values: B=0.64757, C=0.590000059, D=0.590000059, E=0.590000059, F=0.590000059, G=0.5574646191, H=0.590000059, I=0.590000059, J=1.113549917, K=0.78975, L=1.518246016, M=0.7424582631, N=1.149979989
[127] A="CHECKSUM"
    B:N  =(B126-B46)/B126   <- as written in B127  fmt 0.00%
        values: B=0, C=9.999998999e-08, D=9.999998999e-08, E=9.999998999e-08, F=9.999998999e-08, G=-0.001447232448, H=9.999998999e-08, I=9.999998999e-08, J=-7.458765915e-08, K=0, L=-5.740709758e-08, M=-4.378239323e-09, N=0.0002049666134
[129] A="Total expenditure attributable to different actors:"
[130] A="Deworm the World"
    B:N  =B31*B$40   <- as written in B130  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000
[131] A="Other philanthropic actors"
    B:N  =B32*B$40   <- as written in B131  fmt "$"#,##0
        values: B=3849.663718, C=64104.74898, D=64104.74898, E=64104.74898, F=64104.74898, G=113944.5815, H=64104.74898, I=64104.74898, J=0, K=1479.505936, L=0, M=3099.898684, N=5407.185742
[132] A="Government financial costs"
    B:N  =B33*B$40   <- as written in B132  fmt "$"#,##0
        values: B=1635.255094, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=252.4187088
[133] A="Government in-kind costs"
    B:N  =B34*B$40   <- as written in B133  fmt "$"#,##0
        values: B=49319.04374, C=74723.91382, D=74723.91382, E=74723.91382, F=74723.91382, G=100454.0332, H=74723.91382, I=74723.91382, J=45581.27476, K=49306.47183, L=47844.19477, M=47710.52596, N=50217.05109
[134] A="Drug donations"
    B:N  =B35*B$40   <- as written in B134  fmt "$"#,##0
        values: B=9592.849922, C=10251.07484, D=10251.07484, E=10251.07484, F=10251.07484, G=19964.26192, H=10251.07484, I=10251.07484, J=6356.34709, K=13568.87356, L=11636.44531, M=8224.661182, N=11547.83119
[135] A="Total expenditure"
    B:N  =sum(B130:B134)   <- as written in B135  fmt "$"#,##0
        values: B=164396.8125, C=249079.7376, D=249079.7376, E=249079.7376, F=249079.7376, G=334362.8767, H=249079.7376, I=249079.7376, J=151937.6219, K=164354.8513, L=159480.6401, M=159035.0858, N=167424.4867
[137] A="Upstream / downstream expenditure"
[138] A="Expenditure causally upstream of our donation" [note]
    B:N  =sum(B130:B131,B132)   <- as written in B138  fmt "$"#,##0
        values: B=105484.9188, C=164104.749, D=164104.749, E=164104.749, F=164104.749, G=213944.5815, H=164104.749, I=164104.749, J=100000, K=101479.5059, L=100000, M=103099.8987, N=105659.6045
[139] A="Expenditure causally downstream of our donation" [note]
    B:N  =sum(B134,B133)   <- as written in B139  fmt "$"#,##0
        values: B=58911.89367, C=84974.98866, D=84974.98866, E=84974.98866, F=84974.98866, G=120418.2952, H=84974.98866, I=84974.98866, J=51937.62185, K=62875.34539, L=59480.64008, M=55935.18714, N=61764.88228
[141] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[142] A="Domestic government financial costs" [note]
    B:N  entered values: B=0.0035249, C=0.0035249, D=0.0035249, E=0.0035249, F=0.0035249, G=0.0035249, H=0.0035249, I=0.0035249, J=0.0035249, K=0.0035249, L=0.0035249, M=0.0035249, N=0.0035249  fmt 0.000
[143] A="Domestic government in-kind costs" [note]
    B:N  entered values: B=0.0035249, C=0.0035249, D=0.0035249, E=0.0035249, F=0.0035249, G=0.0035249, H=0.0035249, I=0.0035249, J=0.0035249, K=0.0035249, L=0.0035249, M=0.0035249, N=0.0035249  fmt 0.000
[144] A="Donated drug costs" [note]
    B:N  entered values: B=0.0040378, C=0.0040378, D=0.0040378, E=0.0040378, F=0.0040378, G=0.0040378, H=0.0040378, I=0.0040378, J=0.0040378, K=0.0040378, L=0.0040378, M=0.0040378, N=0.0040378  fmt 0.000
[146] A="Probability of scenarios in absence of philanthropic spending"
[147] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:N  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2  fmt 0%
[148] A="Scenario 3: Government financial costs would stay the same" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[149] A="Scenario 4: Distributions would go unfunded" [note]
    B:N  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8  fmt 0%
[151] A="What fraction of the program would still happen?"
[152] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =1   <- as written in B152  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[153] A="Scenario 3: Government financial costs would stay the same"
    B:N  =B132/B138   <- as written in B153  fmt 0.0%
        values: B=0.01550226432, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.002388980255
[154] A="Scenario 4: Distributions would go unfunded"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[156] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[157] A="Scenario 1: Government costs would replace philanthropic costs"
[158] A="Government financial"
    B:N  =sum(B130:B131)   <- as written in B158  fmt "$"#,##0
        values: B=103849.6637, C=164104.749, D=164104.749, E=164104.749, F=164104.749, G=213944.5815, H=164104.749, I=164104.749, J=100000, K=101479.5059, L=100000, M=103099.8987, N=105407.1857
[159] A="Government in-kind"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[160] A="Donated drugs"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[162] A="Scenario 3: Government financial costs would stay the same"
[163] A="Government financial"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[164] A="Government in-kind" [note]
    B:N  =(B133-B153*B133)*-1   <- as written in B164  fmt "$"#,##0
        values: B=-48554.48689, C=-74723.91382, D=-74723.91382, E=-74723.91382, F=-74723.91382, G=-100454.0332, H=-74723.91382, I=-74723.91382, J=-45581.27476, K=-49306.47183, L=-47844.19477, M=-47710.52596, N=-50097.08355
[165] A="Donated drugs" [note]
    B:N  =(B134-B153*B134)*-1   <- as written in B165  fmt "$"#,##0
        values: B=-9444.139027, C=-10251.07484, D=-10251.07484, E=-10251.07484, F=-10251.07484, G=-19964.26192, H=-10251.07484, I=-10251.07484, J=-6356.34709, K=-13568.87356, L=-11636.44531, M=-8224.661182, N=-11520.24365
[167] A="Scenario 4: Distributions would go unfunded"
[168] A="Government financial"
    B:N  =-B132   <- as written in B168  fmt "$"#,##0
        values: B=-1635.255094, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=-252.4187088
[169] A="Government in-kind" [note]
    B:N  =-B133   <- as written in B169  fmt "$"#,##0
        values: B=-49319.04374, C=-74723.91382, D=-74723.91382, E=-74723.91382, F=-74723.91382, G=-100454.0332, H=-74723.91382, I=-74723.91382, J=-45581.27476, K=-49306.47183, L=-47844.19477, M=-47710.52596, N=-50217.05109
[170] A="Donated drugs" [note]
    B:N  =-B134   <- as written in B170  fmt "$"#,##0
        values: B=-9592.849922, C=-10251.07484, D=-10251.07484, E=-10251.07484, F=-10251.07484, G=-19964.26192, H=-10251.07484, I=-10251.07484, J=-6356.34709, K=-13568.87356, L=-11636.44531, M=-8224.661182, N=-11547.83119
[172] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[173] A="Scenario 1: Government costs would replace philanthropic costs"
[174] A="Government financial"
    B:N  =B158*B$115   <- as written in B174  fmt #,##0
        values: B=9563.642865, C=2875.211096, D=1039.967907, E=10216.17577, F=611.7477295, G=5919.278936, H=611.7477295, I=1039.967907, J=1747.631042, K=3954.029965, L=3755.265623, M=3211.880288, N=3142.357951
[175] A="Government in-kind"
    B:N  =B159*B$115   <- as written in B175  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[176] A="Donated drugs"
    B:N  =B160*B$115   <- as written in B176  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[178] A="Scenario 3: Government financial costs would stay the same"
[179] A="Government financial"
    B:N  =B163*B$115   <- as written in B179  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[180] A="Government in-kind"
    B:N  =B164*B$115   <- as written in B180  fmt #,##0
        values: B=-4471.442232, C=-1309.206635, D=-473.5418857, E=-4651.86195, F=-278.5549163, G=-2779.296577, H=-278.5549163, I=-473.5418857, J=-796.5925071, K=-1921.168864, L=-1796.676599, M=-1486.330247, N=-1493.474735
[181] A="Donated drugs"
    B:N  =B165*B$115   <- as written in B181  fmt #,##0
        values: B=-869.7223427, C=-179.6048214, D=-64.96331713, E=-638.1703335, F=-38.21383475, G=-552.3581584, H=-38.21383475, I=-64.96331713, J=-111.0854949, K=-528.6952488, L=-436.9794304, M=-256.2235993, N=-343.437015
[183] A="Scenario 4: Distributions would go unfunded"
[184] A="Government financial"
    B:N  =B168*B$115   <- as written in B184  fmt #,##0
        values: B=-150.5926466, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=-7.525008194
[185] A="Government in-kind"
    B:N  =B169*B$115   <- as written in B185  fmt #,##0
        values: B=-4541.85121, C=-1309.206635, D=-473.5418857, E=-4651.86195, F=-278.5549163, G=-2779.296577, H=-278.5549163, I=-473.5418857, J=-796.5925071, K=-1921.168864, L=-1796.676599, M=-1486.330247, N=-1497.051161
[186] A="Donated drugs"
    B:N  =B170*B$115   <- as written in B186  fmt #,##0
        values: B=-883.4173114, C=-179.6048214, D=-64.96331713, E=-638.1703335, F=-38.21383475, G=-552.3581584, H=-38.21383475, I=-64.96331713, J=-111.0854949, K=-528.6952488, L=-436.9794304, M=-256.2235993, N=-344.259444
[189] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[190] A="Scenario 1: Government costs would replace philanthropic costs"
[191] A="Government financial"
    B:N  =-B158*B142   <- as written in B191  fmt #,##0
        values: B=-366.0596796, C=-578.4528297, D=-578.4528297, E=-578.4528297, F=-578.4528297, G=-754.1332553, H=-578.4528297, I=-578.4528297, J=-352.49, K=-357.7051105, L=-352.49, M=-363.4168329, N=-371.549789
[192] A="Government in-kind"
    B:N  =-B159*B143   <- as written in B192  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[193] A="Donated drugs"
    B:N  =-B160*B144   <- as written in B193  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[195] A="Scenario 3: Government financial costs would stay the same"
[196] A="Government financial"
    B:N  =-B163*B142   <- as written in B196  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[197] A="Government in-kind"
    B:N  =-B164*B143   <- as written in B197  fmt #,##0
        values: B=171.1497108, C=263.3943238, D=263.3943238, E=263.3943238, F=263.3943238, G=354.0904218, H=263.3943238, I=263.3943238, J=160.6694354, K=173.8003826, L=168.6460021, M=168.1748329, N=176.5872098
[198] A="Donated drugs"
    B:N  =-B165*B144   <- as written in B198  fmt #,##0
        values: B=38.13354456, C=41.39178999, D=41.39178999, E=41.39178999, F=41.39178999, G=80.61169676, H=41.39178999, I=41.39178999, J=25.66565828, K=54.78839765, L=46.98563887, M=33.20953692, N=46.51643981
[200] A="Scenario 4: Distributions would go unfunded"
[201] A="Government financial"
    B:N  =-B168*B142   <- as written in B201  fmt #,##0
        values: B=5.76411068, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0.8897507066
[202] A="Government in-kind"
    B:N  =-B169*B143   <- as written in B202  fmt #,##0
        values: B=173.8446973, C=263.3943238, D=263.3943238, E=263.3943238, F=263.3943238, G=354.0904218, H=263.3943238, I=263.3943238, J=160.6694354, K=173.8003826, L=168.6460021, M=168.1748329, N=177.0100834
[203] A="Donated drugs"
    B:N  =-B170*B144   <- as written in B203  fmt #,##0
        values: B=38.73400942, C=41.39178999, D=41.39178999, E=41.39178999, F=41.39178999, G=80.61169676, H=41.39178999, I=41.39178999, J=25.66565828, K=54.78839765, L=46.98563887, M=33.20953692, N=46.62783279
[206] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[207] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =sum(B174:B176,B191:B193)   <- as written in B207  fmt #,##0
        values: B=9197.583185, C=2296.758266, D=461.5150777, E=9637.722938, F=33.29489983, G=5165.145681, H=33.29489983, I=461.5150777, J=1395.141042, K=3596.324854, L=3402.775623, M=2848.463455, N=2770.808162
[208] A="Scenario 3: Government financial costs would stay the same"
    B:N  =sum(B179:B181,B196:B198)   <- as written in B208  fmt #,##0
        values: B=-5131.881319, C=-1184.025342, D=-233.719089, E=-4985.24617, F=-11.98263725, G=-2896.952617, H=-11.98263725, I=-233.719089, J=-721.3429084, K=-2221.275332, L=-2018.024388, M=-1541.169476, N=-1613.8081
[209] A="Scenario 4: Distributions would go unfunded"
    B:N  =sum(B184:B186,B201:B203)   <- as written in B209  fmt #,##0
        values: B=-5357.51835, C=-1184.025342, D=-233.719089, E=-4985.24617, F=-11.98263725, G=-2896.952617, H=-11.98263725, I=-233.719089, J=-721.3429084, K=-2221.275332, L=-2018.024388, M=-1541.169476, N=-1624.307946
[211] A="Net units of value created by philanthropic spending"
[212] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =sum(B$31:B$32)*B$114-B207   <- as written in B212  fmt #,##0
        values: B=366.0596796, C=578.4528297, D=578.4528297, E=578.4528297, F=578.4528297, G=754.1332553, H=578.4528297, I=578.4528297, J=352.49, K=357.7051105, L=352.49, M=363.4168329, N=371.549789
[213] A="Scenario 3: Government financial costs would stay the same"
    B:N  =sum(B$31:B$32)*B$114-B208   <- as written in B213  fmt #,##0
        values: B=14695.52418, C=4059.236438, D=1273.686996, E=15201.42194, F=623.7303668, G=8816.231552, H=623.7303668, I=1273.686996, J=2468.973951, K=6175.305297, L=5773.290011, M=4753.049764, N=4756.166051
[214] A="Scenario 4: Distributions would go unfunded"
    B:N  =sum(B$31:B$32)*B$114-B209   <- as written in B214  fmt #,##0
        values: B=14921.16122, C=4059.236438, D=1273.686996, E=15201.42194, F=623.7303668, G=8816.231552, H=623.7303668, I=1273.686996, J=2468.973951, K=6175.305297, L=5773.290011, M=4753.049764, N=4766.665896
[215] A="Overall"
    B:N  =SUMPRODUCT(B212:B214,B147:B149)   <- as written in B215  fmt #,##0
        values: B=12010.14091, C=3363.079716, D=1134.640163, E=12276.82812, F=614.6748593, G=7203.811893, H=614.6748593, I=1134.640163, J=2045.67716, K=5011.78526, L=4689.130008, M=3875.123178, N=3887.642675
[217] A="Results after leverage / funging adjustment"
[219] A="Total units of value generated, after accounting for leverage/funging"
    B:N  =B215   <- as written in B219  fmt #,##0
        values: B=12010.14091, C=3363.079716, D=1134.640163, E=12276.82812, F=614.6748593, G=7203.811893, H=614.6748593, I=1134.640163, J=2045.67716, K=5011.78526, L=4689.130008, M=3875.123178, N=3887.642675
[220] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:N  =B219/sum(B130:B131)   <- as written in B220  fmt #,##0.000
        values: B=0.1156492999, C=0.02049349417, D=0.006914121438, E=0.07481092529, F=0.003745625055, G=0.03367139211, H=0.003745625055, I=0.006914121438, J=0.0204567716, K=0.04938716654, L=0.04689130008, M=0.03758610074, N=0.03688214089
[222] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:N  =B220/B61   <- as written in B222  fmt #,##0.0
        values: B=34.47586822, C=6.109254485, D=2.061148141, E=22.30166203, F=1.116597125, G=10.03767837, H=1.116597125, I=2.061148141, J=6.09830723, K=14.72266106, L=13.97862575, M=11.2046805, N=10.99482513
[223] A="% change in cost-effectiveness from leverage and funging"
    B:N  =(B222-B116)/B116   <- as written in B223  fmt 0%
        values: B=0.2558123591, C=0.1696809745, D=0.09103382422, E=0.2017048644, F=0.004784864238, G=0.2170083503, H=0.004784864238, I=0.09103382422, J=0.1705429299, K=0.2675132218, L=0.248681313, M=0.2064967653, N=0.2371737199
```
