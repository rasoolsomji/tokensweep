# Suvita - Ambassadors 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Suvita – Ambassadors" | B="Bihar" | C="Maharashtra"
[3] A="Increase in vaccination rates due to intervention"
[5] A="Unadjusted increase in vaccination rates due to the intervention (in percentage points)" [note]
    B:C  entered values: B=0.07, C=0.07  fmt 0%
[7] A="Adjustment for vaccines with multiple doses" [note]
[8] A="Percent of all vaccine-preventable deaths from diseases targeted by PCV vaccine (three doses)" [note]
    B:C  entered values: B=0.3392247641, C=0.3392247641  fmt 0%
[9] A="Percent of all vaccine-preventable deaths from diseases targeted by DTP vaccine (three doses)" [note]
    B:C  entered values: B=0.3939734857, C=0.3939734857  fmt 0%
[10] A="Percent of all vaccine-preventable deaths from diseases targeted by HiB vaccine (three doses)" [note]
    B:C  entered values: B=0.04329115248, C=0.04329115248  fmt 0%
[11] A="Percent of all vaccine-preventable deaths from diseases targeted by measles vaccine (one dose)" [note]
    B:C  entered values: B=0.08243446165, C=0.08243446165  fmt 0%
[12] A="Percent of all vaccine-preventable deaths from diseases targeted by BCG vaccine (one dose)" [note]
    B:C  entered values: B=0.130511784, C=0.130511784  fmt 0%
[13] A="Percent of all vaccine-preventable deaths from diseases targeted by rotavirus vaccine (two doses)" [note]
    B:C  entered values: B=0.01056435207, C=0.01056435207  fmt 0%
[14] A="Adjustment for vaccines with three doses" [note]
    B:C  entered values: B=1.1714, C=1.1714  fmt 0.00
[15] A="Adjustment for vaccines with two doses" [note]
    B:C  entered values: B=1.0929, C=1.0929  fmt 0.00
[16] A="Overall adjustment for vaccines with multiple doses" [note]
    B:C  =sumproduct(B8:B13,{B14;B14;B14;1;1;B15})   <- as written in B16  fmt 0.00
        values: B=1.134071712, C=1.134071712
[18] A="Adjusted increase in vaccination rates due to intervention (in percentage points)"
    B:C  =B5*B16   <- as written in B18  fmt 0%
        values: B=0.07938501983, C=0.07938501983
[20] A="Number of vaccinations supported with a hypothetical donation"
[22] A="Cost of the program per enrolled infant, Suvita" [note]
    B:C  entered values: B=1.66, C=1.66  fmt "$"#,##0.00
[23] A="$/pp increase"
    B:C  =B22/(B18*100)   <- as written in B23  fmt "$"#,##0.00
        values: B=0.2091074618, C=0.2091074618
[24] A="Government cost per additional (counterfactual) full immunization" [note]
    B:C  entered values: B=10.20169317, C=10.20169317  fmt "$"#,##0.00
[25] A="Gavi cost per additional (counterfactual) full immunization" [note]
    B:C  entered values: B=8.135228003, C=8.135228003  fmt "$"#,##0.00
[27] A="Donation to Suvita" [note]
    B:C  =847070.642070429/2   <- as written in B27  fmt "$"#,##0
        values: B=423535.321, C=423535.321
[28] A="Size of cohort of infants (based on size of donation to charity)" [note]
    B:C  =B27/B22   <- as written in B28  fmt #,##0
        values: B=255141.7597, C=255141.7597
[29] A="Number of infants in cohort counterfactually vaccinated"
    B:C  =B28*B18   <- as written in B29  fmt #,##0
        values: B=20254.43365, C=20254.43365
[31] A="Total government spending on counterfactual vaccinations"
    B:C  =B24*B29   <- as written in B31  fmt "$"#,##0
        values: B=206629.5175, C=206629.5175
[32] A="Total spending by Gavi on counterfactual vaccinations"
    B:C  =B25*B29   <- as written in B32  fmt "$"#,##0
        values: B=164774.4358, C=164774.4358
[33] A="Total amount spent on program by all contributors"
    B:C  =sum(B27,B31:B32)   <- as written in B33  fmt "$"#,##0
        values: B=794939.2743, C=794939.2743
[35] A="Effect of vaccination on disease incidence"
[37] A="Vaccine efficacy" [note]
[38] A="PCV vaccine (three doses)" [note]
    B:C  entered values: B=0.58, C=0.58  fmt 0.00
[39] A="DTP vaccine (three doses)" [note]
    B:C  entered values: B=0.84, C=0.84  fmt 0.00
[40] A="HiB vaccine (three doses)" [note]
    B:C  entered values: B=0.82, C=0.82  fmt 0.00
[41] A="Measles vaccine (one dose)" [note]
    B:C  entered values: B=0.85, C=0.85  fmt 0.00
[42] A="BCG vaccine (one dose)" [note]
    B:C  entered values: B=0.85, C=0.85  fmt 0.00
[43] A="Rotavirus vaccine (two doses)" [note]
    B:C  entered values: B=0.46, C=0.46  fmt 0.00
[44] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:C  entered values: B=1, C=1  fmt 0%
[45] A="Overall unadjusted vaccine efficacy for vaccine-preventable disease from meta-analyses"
    B:C  =SUMPRODUCT(B38:B43*B44,B8:B13)   <- as written in B45  fmt #,##0.00
        values: B=0.7490507469, C=0.7490507469
[46] A="Overall unadjusted relative risk for the incidence of vaccine-preventable diseases from meta-analyses" [note]
    B:C  =1-B45   <- as written in B46  fmt 0.00
        values: B=0.2509492531, C=0.2509492531
[48] A="Adjustment for coverage in trials" [note]
    B:C  =0.95   <- as written in B48  fmt #,##0.00
        values: B=0.95, C=0.95
[50] A="Adjustment for all-cause mortality effect" [note]
[51] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children under 5" [note]
    B:C  entered values: B=0.003287260119, C=0.001238775832  fmt 0.00%
[52] A="Percent vaccinated during time of IHME data" [note]
    B:C  entered values: B=0.8128336714, C=0.7975332729  fmt 0%
[53] A="Indirect deaths averted per direct death averted from vaccination" [note]
    B:C  entered values: B=0.5, C=0.5  fmt #,##0.0
[54] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustments for coverage"
    B:C  =(1-((1-B46)*1/B48))   <- as written in B54  fmt #,##0.00
        values: B=0.2115255295, C=0.2115255295
[55] A="Adjustment for all-cause mortality effect (goal-seek based on indirect deaths averted per direct death averted estimate)" [note]
    B:C  entered values: B=1.135976777, C=1.141189931  fmt #,##0.00
[56] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustment for all-cause mortality effect"
    B:C  =(1-((1-B54)*B55))   <- as written in B56  fmt #,##0.00
        values: B=0.1043113126, C=0.1002008735
[57] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5 (direct only)"
    B:C  =B51/((B52*B54)+(1-B52))   <- as written in B57  fmt 0.0%
        values: B=0.009154127795, C=0.003337530696
[58] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5, (direct and indirect)"
    B:C  =B51/((B52*B56)+(1-B52))   <- as written in B58  fmt 0.0%
        values: B=0.012087556, C=0.004386906657
[59] A="Deaths directly averted per person vaccinated"
    B:C  =(1-B54)*B57   <- as written in B59  fmt #,##0.00
        values: B=0.007217796066, C=0.002631557748
[60] A="Total deaths averted per person vaccinated"
    B:C  =(1-B56)*B58   <- as written in B60  fmt #,##0.00
        values: B=0.01082668716, C=0.003947334778
[61] A="Indirect deaths averted per person vaccinated"
    B:C  =B60-B59   <- as written in B61  fmt #,##0.00
        values: B=0.003608891099, C=0.001315777029
[62] A="Indirect deaths averted per direct death averted from vaccination (calculated)"
    B:C  =B61/B59   <- as written in B62  fmt #,##0.0
        values: B=0.4999990393, C=0.4999992991
[63] A="Check on indirect deaths averted estimate" [note]
    B:C  =if(round(B62,1)=B53,"TRUE","FALSE")   <- as written in B63  fmt #,##0.0
        values: B=TRUE, C=TRUE
[64] A="Adjustment for reductions in mortality from causes other than vaccine-preventable diseases" [note]
    B:C  =B55   <- as written in B64  fmt #,##0.00
        values: B=1.135976777, C=1.141189931
[65] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted"
    B:C  =B45*B64/B48   <- as written in B65  fmt #,##0.00
        values: B=0.8956886874, C=0.8997991265
[66] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:C  =1-B65   <- as written in B66  fmt #,##0.00
        values: B=0.1043113126, C=0.1002008735
[68] A="Mortality reduction for children under 5"
[70] A="Probability of death from vaccine-preventable diseases for unvaccinated children under 5"
    B:C  =B58   <- as written in B70  fmt 0.0%
        values: B=0.012087556, C=0.004386906657
[71] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:C  =B44   <- as written in B71  fmt 0%
        values: B=1, C=1
[72] A="Number of deaths of children under five averted in cohort"
    B:C  =B28*(1-B66)*B18*B70   <- as written in B72  fmt 0
        values: B=219.2884168, C=79.95103035
[73] A="Value assigned to averting the death of an individual under 5 from vaccine-preventable diseases"
    B:C  =index('Moral weights and discount rate'!$A$1:$V$39, match($A73, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B73  fmt 0
        values: B=116.2526158, C=116.2526158
[74] A="Units of value from mortality reduction among children under 5"
    B:C  =B72*B73   <- as written in B74  fmt #,##0
        values: B=25492.85207, C=9294.516413
[76] A="Mortality reduction for individuals older than 5" [note]
[78] A="Discount rate for future averted deaths" [note]
    B:C  entered values: B=0.005, C=0.005  fmt 0.0%
[80] A="Individuals 5-14 years old"
[81] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 5-14 years old" [note]
    B:C  entered values: B=0.0004430094556, C=0.0003272100062  fmt 0.00%
[82] A="Vaccine efficacy weighted by probability of death" [note]
    B:C  entered values: B=0.702240358, C=0.6962083745  fmt 0.00
[83] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:C  =1-(B82*(B64/B48))   <- as written in B83  fmt #,##0.00
        values: B=0.1602855386, C=0.1636779086
[84] A="Percent vaccinated during time of IHME data" [note]
    B:C  =B52*0.5   <- as written in B84  fmt 0.0%
        values: B=0.4064168357, C=0.3987666364
[85] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 5-14 years old)"
    B:C  =B81/((B84*B83)+(1-B84))   <- as written in B85  fmt 0.00%
        values: B=0.0006725247205, C=0.0004909357899
[86] A="Adjustment for lower baseline probability of death in the future" [note]
    B:C  entered values: B=0.9, C=0.9
[87] A="Adjustment for long-term vaccine effectiveness" [note]
    B:C  entered values: B=0.9, C=0.9
[88] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B85*B86   <- as written in B88  fmt 0.00%
        values: B=0.0006052722485, C=0.0004418422109
[89] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:C  =B82*(B$64/B$48)*B87   <- as written in B89  fmt 0.00
        values: B=0.7557430153, C=0.7526898823
[90] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:C  =1-B89   <- as written in B90  fmt 0.00
        values: B=0.2442569847, C=0.2473101177
[91] A="Deaths averted in cohort"
    B:C  =B$28*B88*(1-B90)*B$18   <- as written in B91  fmt 0.00
        values: B=9.264991137, C=6.736020274
[92] A="Discounted deaths averted in cohort"
    B:C  =B91*(1/(1+B78))^average(5,14)   <- as written in B92  fmt 0.00
        values: B=8.836238338, C=6.424299788
[93] A="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases"
    B:C  =index('Moral weights and discount rate'!$A$1:$V$39, match($A93, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B93  fmt 0
        values: B=133.7, C=133.7
[94] A="Units of value from mortality reduction individuals 5-14 years old"
    B:C  =B92*B93   <- as written in B94  fmt 0
        values: B=1181.405066, C=858.9288817
[96] A="Individuals 15-49 years old"
[97] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 15-49 years old" [note]
    B:C  entered values: B=0.005896564026, C=0.00602633373  fmt 0.00%
[98] A="Vaccine efficacy weighted by probability of death" [note]
    B:C  entered values: B=0.8137071798, C=0.8177528881  fmt 0.00
[99] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:C  =1-(B98*(B$64/B$48))   <- as written in B99  fmt 0.00
        values: B=0.02699741134, C=0.01767225068
[100] A="Percent vaccinated during time of IHME data" [note]
    B:C  =B52*0.2   <- as written in B100  fmt 0%
        values: B=0.1625667343, C=0.1595066546
[101] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 15-49 years old)"
    B:C  =B97/((B100*B99)+(1-B100))   <- as written in B101  fmt 0.00%
        values: B=0.007004524707, C=0.007146029457
[102] A="Adjustment for lower baseline probability of death in the future" [note]
    B:C  entered values: B=0.7, C=0.7
[103] A="Adjustment for long-term vaccine effectiveness" [note]
    B:C  entered values: B=0.6, C=0.6
[104] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B101*B102   <- as written in B104  fmt 0.00%
        values: B=0.004903167295, C=0.00500222062
[105] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:C  =B98*(B$64/B$48)*B103   <- as written in B105  fmt 0.00
        values: B=0.5838015532, C=0.5893966496
[106] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:C  =1-B105   <- as written in B106  fmt 0.00
        values: B=0.4161984468, C=0.4106033504
[107] A="Deaths averted in cohort"
    B:C  =B$28*B104*(1-B106)*B$18   <- as written in B107  fmt 0.00
        values: B=57.97784404, C=59.71598619
[108] A="Discounted deaths averted in cohort"
    B:C  =B107*(1/(1+B78))^average(15,49)   <- as written in B108  fmt 0.0
        values: B=49.42516018, C=50.90689782
[109] A="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases"
    B:C  =index('Moral weights and discount rate'!$A$1:$V$39, match($A109, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B109  fmt 0
        values: B=103.5857143, C=103.5857143
[110] A="Units of value from mortality reduction individuals 15-49 years old"
    B:C  =B108*B109   <- as written in B110  fmt 0
        values: B=5119.740521, C=5273.227373
[112] A="Individuals 50-74 years old"
[113] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 50-74 years old" [note]
    B:C  entered values: B=0.02826928834, C=0.02301196764  fmt 0.00%
[114] A="Vaccine efficacy weighted by probability of death" [note]
    B:C  entered values: B=0.7811281337, C=0.7630499179  fmt 0.00
[115] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:C  =1-(B114*(B$64/B$48))   <- as written in B115  fmt 0.00
        values: B=0.06595429528, C=0.08338433354
[116] A="Percent vaccinated during time of IHME data" [note]
    B:C  =B52*0.1   <- as written in B116  fmt 0.0%
        values: B=0.08128336714, C=0.07975332729
[117] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 50-74 years old)"
    B:C  =B113/((B116*B115)+(1-B116))   <- as written in B117  fmt 0.0%
        values: B=0.03059189805, C=0.0248268916
[118] A="Adjustment for lower baseline probability of death in the future" [note]
    B:C  entered values: B=0.4, C=0.4
[119] A="Adjustment for long-term vaccine effectiveness" [note]
    B:C  entered values: B=0.3, C=0.3
[120] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B117*B118   <- as written in B120  fmt 0.00%
        values: B=0.01223675922, C=0.00993075664
[121] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:C  =B114*(B$64/B$48)*B119   <- as written in B121  fmt 0.00
        values: B=0.2802137114, C=0.2749846999
[122] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:C  =1-B121   <- as written in B122  fmt 0.00
        values: B=0.7197862886, C=0.7250153001
[123] A="Deaths averted in cohort"
    B:C  =B$28*B120*(1-B122)*B$18   <- as written in B123  fmt 0.00
        values: B=69.45058384, C=55.31093167
[124] A="Discounted deaths averted in cohort"
    B:C  =B123*(1/(1+B78))^average(50,74)   <- as written in B124  fmt 0.00
        values: B=50.97768062, C=40.59898209
[125] A="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases"
    B:C  =index('Moral weights and discount rate'!$A$1:$V$39, match($A125, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B125  fmt 0
        values: B=42.44, C=42.44
[126] A="Units of value from mortality reduction individuals 50-74 years old"
    B:C  =B124*B125   <- as written in B126  fmt 0
        values: B=2163.492766, C=1723.0208
[128] A="Development benefits"
[129] A="Units of value from development effects per year of protection provided by vaccination, compared to SMC" [note]
    B:C  entered values: B=0.523255814, C=0.523255814  fmt 0%
[130] A="Number of years of protection provided by vaccination" [note]
    B:C  entered values: B=7, C=7  fmt #,##0
[131] A="Units of value from development effects per treatment-year of SMC, Nigeria" [note]
    B:C  entered values: B=0.1031353429, C=0.1031353429  fmt #,##0.00
[132] A="Units of value from development effects per year of protection provided by vaccination"
    B:C  =B131*B129   <- as written in B132  fmt #,##0.00
        values: B=0.05396616782, C=0.05396616782
[133] A="Units of value from development effects per counterfactually vaccinated infant in cohort"
    B:C  =B130*B132   <- as written in B133  fmt #,##0.00
        values: B=0.3777631747, C=0.3777631747
[134] A="Units of value from development effects"
    B:C  =B29*B133   <- as written in B134  fmt #,##0
        values: B=7651.379158, C=7651.379158
[136] A="Initial results"
[137] A="Initial cost per life saved estimate"
    B:C  =B33/sum(B72,B92,B108,B124)   <- as written in B137  fmt "$"#,##0
        values: B=2419.703934, C=4468.933363
[138] A="Total units of value generated"
    B:C  =sum(B74,B94,B110,B126,B134)   <- as written in B138  fmt #,##0
        values: B=41608.86958, C=24801.07263
[139] A="Units of value generated per dollar spent"
    B:C  =B138/B33   <- as written in B139  fmt #,##0.00
        values: B=0.05234219886, C=0.03119870086
[141] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:C  =B139/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B141  fmt #,##0.0
        values: B=15.60341907, C=9.300457656
[143] A="Percent of total units of value generated from mortality reduction for children under 5"
    B:C  =B74/B138   <- as written in B143  fmt 0%
        values: B=0.6126783142, C=0.3747626787
[144] A="Percent of total units of value generated from mortality reduction for individuals older than 5"
    B:C  =sum(B94,B110,B126)/B138   <- as written in B144  fmt 0%
        values: B=0.2034335092, C=0.3167273115
[145] A="Percent of total units of value generated from development benefits"
    B:C  =B134/B138   <- as written in B145  fmt 0%
        values: B=0.1838881766, C=0.3085100098
[147] A="Supplemental charity-level adjustments — New Incentives" [note]
[149] A="Risk of wastage"
[150] A="Double treatment" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[151] A="Ineffective goods" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[152] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:C  entered values: B=0, C=0  fmt 0%
[153] A="Total adjustment for risk of wastage"
    B:C  =SUM(B150:B152)   <- as written in B153  fmt 0%
        values: B=0, C=0
[155] A="Quality of monitoring and evaluation"
[156] A="Misappropriation without monitoring results" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[157] A="False monitoring results" [note]
    B:C  entered values: B=0.02, C=0.02  fmt 0%
[158] A="Total adjustment for quality of monitoring and evaluation"
    B:C  =sum(B156:B157)   <- as written in B158  fmt 0%
        values: B=0.02, C=0.02
[160] A="Confidence in funds being used for intended purpose"
[161] A="Change of priorities" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[162] A="Non-funding bottlenecks" [note]
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[163] A="Within-org fungibility" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[164] A="Total adjustment for confidence in funds being used for intended purpose"
    B:C  =sum(B161:B163)   <- as written in B164  fmt 0%
        values: B=0.05, C=0.05
[166] A="Total downside adjustment factor" [note]
    B:C  =1-sum(B153,B158,B164)   <- as written in B166  fmt 0%
        values: B=0.93, C=0.93
[168] A="Results after supplemental charity-level adjustments"
[169] A="Expected deaths averted in cohort due to program"
    B:C  =sum(B72,B92,B108,B124)*(B166)   <- as written in B169  fmt 0.0
        values: B=305.5305712, C=165.4295253
[170] A="Cost per death averted, after supplemental charity-level adjustments"
    B:C  =B33/B169   <- as written in B170  fmt "$"#,##0
        values: B=2601.832187, C=4805.304692
[172] A="Total units of value generated"
    B:C  =B138*(B166)   <- as written in B172  fmt 0
        values: B=38696.24871, C=23064.99754
[173] A="Units of value generated per dollar spent"
    B:C  =B172/B33   <- as written in B173  fmt #,##0.00
        values: B=0.04867824494, C=0.0290147918
[174] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:C  =B173/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B174  fmt 0.0
        values: B=14.51117974, C=8.649425621
[176] A="Supplemental intervention-level adjustments — Suvita" [note]
[177] A="Outcomes included in our core model (above)"
[178]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="NI",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A178; the stored result is all the export keeps
        values: A=Vaccine-preventable disease mortality fo…
[179] A="Vaccine-preventable disease mortality for individuals 5 and older"
[180] A="Developmental effects"
[181] A="Consumption benefits"
[183] A="Supplemental intervention-level adjustments"
[184]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SU",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A184; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Lower likelihood of infecting others
    B:C  =iferror(if(isblank($A184),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A184)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B184  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06
[185] A="Benefits of SMS reminders for breastfeeding"
    B:C  entered values: B=0, C=0  fmt 0%
[186] A="Benefits of SMS reminders for healthcare during pregnancy"
    B:C  entered values: B=0, C=0  fmt 0%
[187] A="Herd immunity"
    B:C  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=0, C=0
[188] A="Morbidity effects from directly incentivized vaccines and rotavirus"
    B:C  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=0.06, C=0.06
[189] A="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    B:C  =iferror(if(isblank($A189),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A189)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B189  fmt 0%
        values: B=0.036, C=0.036
[190] A="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    B:C  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B190  fmt 0%
        values: B=0.007, C=0.007
[191] A="Effects during outbreaks"
    B:C  =iferror(if(isblank($A191),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A191)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B191  fmt 0%
        values: B=0.04, C=0.04
[192] A="COVID-19 leading to greater effects of cash incentives and vaccination"
    B:C  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B192  fmt 0%
        values: B=0.04, C=0.04
[193] A="COVID-19 leading to weaker effects of cash incentives and vaccination"
    B:C  =iferror(if(isblank($A193),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A193)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B193  fmt 0%
        values: B=-0.04, C=-0.04
[194] A="Crowding out of Suvita"
    B:C  =iferror(if(isblank($A194),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A194)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B194  fmt 0%
        values: B=-0.07, C=-0.07
[195] A="Vaccine-derived polio outbreaks"
    B:C  =iferror(if(isblank($A195),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A195)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B195  fmt 0%
        values: B=-0.02, C=-0.02
[196] A="Serotype replacement"
    B:C  =iferror(if(isblank($A196),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A196)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B196  fmt 0%
        values: B=-0.04, C=-0.04
[197] A="Treatment costs/economic losses averted from prevention"
    B:C  =iferror(if(isblank($A197),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A197)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B197  fmt 0%
        values: B=0.06, C=0.06
[198] A="Increased timeliness of vaccination"
    B:C  =iferror(if(isblank($A198),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A198)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B198  fmt 0%
        values: B=0.035, C=0.035
[200] A="Total adjustment factor"
    B:C  =1+sum(B184:B198)   <- as written in B200  fmt 0%
        values: B=1.168, C=1.168
[202] A="Results after supplemental intervention-level adjustments"
[204] A="Total units of value generated (before accounting for leverage / funging)"
    B:C  =B172*B200   <- as written in B204  fmt #,##0
        values: B=45197.21849, C=26939.91713
[205] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:C  =B204/B33   <- as written in B205  fmt #,##0.00
        values: B=0.05685619009, C=0.03388927683
[207] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:C  =B205/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B207  fmt 0.0
        values: B=16.94905793, C=10.10252912
[209] A="Leverage/Funging adjustment" [note]
[211] A="Total expenditure attributable to different actors:"
[212] A="Suvita"
    B:C  =B27   <- as written in B212  fmt "$"#,##0
        values: B=423535.321, C=423535.321
[213] A="Domestic government"
    B:C  =B31   <- as written in B213  fmt "$"#,##0
        values: B=206629.5175, C=206629.5175
[214] A="Gavi"
    B:C  =B32   <- as written in B214  fmt "$"#,##0
        values: B=164774.4358, C=164774.4358
[215] A="Total expenditure"
    B:C  =sum(B212:B214)   <- as written in B215  fmt "$"#,##0
        values: B=794939.2743, C=794939.2743
[217] A="Upstream / downstream expenditure"
[218] A="Expenditure causally upstream of our donation" [note]
    B:C  =B212   <- as written in B218  fmt "$"#,##0
        values: B=423535.321, C=423535.321
[219] A="Expenditure causally downstream of our donation" [note]
    B:C  =sum(B213:B214)   <- as written in B219  fmt "$"#,##0
        values: B=371403.9533, C=371403.9533
[221] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[222] A="Domestic government"
    B:C  ='Value of counterfactual spendin'!$B$42   <- as written in B222  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557
[223] A="Gavi" [note]
    B:C  entered values: B=0.007, C=0.007  fmt 0.00000
[225] A="Probability of scenarios in absence of Suvita's spending"
[226] A="Scenario 1: Government costs would replace Suvita's costs" [note]
    B:C  entered values: B=0.1, C=0.1  fmt 0%
[227] A="Scenario 2: Government financial costs would stay the same" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[228] A="Scenario 3: Distributions would go unfunded" [note]
    B:C  entered values: B=0.9, C=0.9  fmt 0%
[230] A="What fraction of the program would still happen?"
[231] A="Scenario 1: Government costs would replace Suvita's costs"
    B:C  entered values: B=1, C=1  fmt 0%
[232] A="Scenario 2: Government financial costs would stay the same"
    B:C  entered values: B=0, C=0  fmt 0%
[233] A="Scenario 3: Distributions would go unfunded"
    B:C  entered values: B=0, C=0  fmt 0%
[235] A="Expected change in amount of funding spent on the program by other actors in absence of Suvita's spending"
[236] A="Scenario 1: Government costs would replace New Incentives' costs"
[237] A="Government spending"
    B:C  =B218   <- as written in B237  fmt "$"#,##0
        values: B=423535.321, C=423535.321
[238] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[240] A="Scenario 2: Government financial costs would stay the same"
[241] A="Government spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[242] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[244] A="Scenario 3: Distributions would go unfunded"
[245] A="Government spending"
    B:C  =-B213   <- as written in B245  fmt "$"#,##0
        values: B=-206629.5175, C=-206629.5175
[246] A="Gavi spending"
    B:C  =-B214   <- as written in B246  fmt "$"#,##0
        values: B=-164774.4358, C=-164774.4358
[248] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of Suvita's spending"
[249] A="Scenario 1: Government costs would replace philanthropic costs"
[250] A="Government spending"
    B:C  =B237*B$205   <- as written in B250  fmt #,##0
        values: B=24080.60472, C=14353.30574
[251] A="Gavi spending"
    B:C  =B238*B$205   <- as written in B251  fmt #,##0
        values: B=0, C=0
[253] A="Scenario 2: Government financial costs would stay the same"
[254] A="Government spending"
    B:C  =B241*B$205   <- as written in B254  fmt #,##0
        values: B=0, C=0
[255] A="Gavi spending"
    B:C  =B242*B$205   <- as written in B255  fmt #,##0
        values: B=0, C=0
[257] A="Scenario 3: Distributions would go unfunded"
[258] A="Government spending"
    B:C  =B245*B$205   <- as written in B258  fmt #,##0
        values: B=-11748.16712, C=-7002.524918
[259] A="Gavi spending"
    B:C  =B246*B$205   <- as written in B259  fmt #,##0
        values: B=-9368.446645, C=-5584.08647
[261] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of Suvita's spending"
[262] A="Scenario 1: Government costs would replace philanthropic costs"
[263] A="Government spending"
    B:C  =-B237*B222   <- as written in B263  fmt #,##0
        values: B=-2147.763943, C=-2147.763943
[264] A="Gavi spending"
    B:C  =-B238*B223   <- as written in B264  fmt #,##0
        values: B=0, C=0
[266] A="Scenario 2: Government financial costs would stay the same"
[267] A="Government spending"
    B:C  =-B241*B222   <- as written in B267  fmt #,##0
        values: B=0, C=0
[268] A="Gavi spending"
    B:C  =-B242*B223   <- as written in B268  fmt #,##0
        values: B=0, C=0
[270] A="Scenario 3: Distributions would go unfunded"
[271] A="Government spending"
    B:C  =-B245*B222   <- as written in B271  fmt #,##0
        values: B=1047.82625, C=1047.82625
[272] A="Gavi spending"
    B:C  =-B246*B223   <- as written in B272  fmt #,##0
        values: B=1153.421051, C=1153.421051
[274] A="Net units of value created by changes in spending by other actors in absence of Suvita's spending"
[275] A="Scenario 1: Government costs would replace philanthropic costs"
    B:C  =sum(B250:B251,B263:B264)   <- as written in B275  fmt #,##0
        values: B=21932.84078, C=12205.5418
[276] A="Scenario 2: Government financial costs would stay the same"
    B:C  =sum(B254:B255,B267:B268)   <- as written in B276  fmt #,##0
        values: B=0, C=0
[277] A="Scenario 3: Distributions would go unfunded"
    B:C  =sum(B258:B259,B271:B272)   <- as written in B277  fmt #,##0
        values: B=-18915.36647, C=-10385.36409
[279] A="Net units of value created by Suvita's spending"
[280] A="Scenario 1: Government costs would replace philanthropic costs"
    B:C  =(B$27/B33)*B$204-B275   <- as written in B280  fmt #,##0
        values: B=2147.763943, C=2147.763943
[281] A="Scenario 2: Government financial costs would stay the same"
    B:C  =(B$27/B33)*B$204-B276   <- as written in B281  fmt #,##0
        values: B=24080.60472, C=14353.30574
[282] A="Scenario 3: Distributions would go unfunded"
    B:C  =(B$27/B33)*B$204-B277   <- as written in B282  fmt #,##0
        values: B=42995.97119, C=24738.66983
[283] A="Overall"
    B:C  =sumproduct(B226:B228,B280:B282)   <- as written in B283  fmt #,##0
        values: B=38911.15046, C=22479.57924
[285] A="Results after leverage / funging adjustment"
[287] A="Total units of value generated, after accounting for leverage/funging"
    B:C  =B283   <- as written in B287  fmt #,##0
        values: B=38911.15046, C=22479.57924
[288] A="Units of value generated per dollar spent by Suvita"
    B:C  =B287/B212   <- as written in B288  fmt #,##0.00
        values: B=0.09187226787, C=0.05307604377
[290] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:C  =B288/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B290  fmt #,##0.0
        values: B=27.38749093, C=15.82218118
[291] A="% change in cost-effectiveness from leverage and funging"
    B:C  =(B290-B207)/B207   <- as written in B291  fmt 0%
        values: B=0.6158709847, C=0.5661604125
[293] A="Cost per life saved estimates"
[294] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:C  =B169   <- as written in B294  fmt #,##0
        values: B=305.5305712, C=165.4295253
[295] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:C  =sumif('Supplemental intervention-level'!$N$90:$N$109,"Yes",'Supplemental intervention-level'!$M$90:$M$109)   <- as written in B295  fmt 0%
        values: B=0.061, C=0.061
[296] A="Funging adjustment"
    B:C  =if(B291<0,B291,0)   <- as written in B296  fmt 0%
        values: B=0, C=0
[297] A="Cost per life saved, after all adjustments"
    B:C  =sum(B27:B32)/(B294*(1+B295)*(1+B296))   <- as written in B297  fmt "$"#,##0
        values: B=3301.79314, C=6098.057418
[299] A="Sense check"
[300] A="Cost per infant counterfactually vaccinated"
    B:C  =B33/B29   <- as written in B300  fmt "$"#,##0
        values: B=39.24766735, C=39.24766735
[301] A="Probability of death from vaccine-preventable diseases"
    B:C  =B58   <- as written in B301  fmt 0.0%
        values: B=0.012087556, C=0.004386906657
```
