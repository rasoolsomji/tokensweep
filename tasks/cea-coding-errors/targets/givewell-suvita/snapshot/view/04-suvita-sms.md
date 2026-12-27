# Suvita - SMS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Suvita – SMS" | B="Bihar" | C="Bihar (scaled-up estimate)" | D="Maharashtra"
[3] A="Increase in vaccination rates due to intervention"
[5] A="Unadjusted increase in vaccination rates due to the intervention (in percentage points)" [note]
    B:D  entered values: B=0.02, C=0.02, D=0.02  fmt 0%
[7] A="Adjustment for vaccines with multiple doses" [note]
[8] A="Percent of all vaccine-preventable deaths from diseases targeted by PCV vaccine (three doses)" [note]
    B:D  entered values: B=0.3392247641, C=0.3392247641, D=0.3392247641  fmt 0%
[9] A="Percent of all vaccine-preventable deaths from diseases targeted by DTP vaccine (three doses)" [note]
    B:D  entered values: B=0.3939734857, C=0.3939734857, D=0.3939734857  fmt 0%
[10] A="Percent of all vaccine-preventable deaths from diseases targeted by HiB vaccine (three doses)" [note]
    B:D  entered values: B=0.04329115248, C=0.04329115248, D=0.04329115248  fmt 0%
[11] A="Percent of all vaccine-preventable deaths from diseases targeted by measles vaccine (one dose)" [note]
    B:D  entered values: B=0.08243446165, C=0.08243446165, D=0.08243446165  fmt 0%
[12] A="Percent of all vaccine-preventable deaths from diseases targeted by BCG vaccine (one dose)" [note]
    B:D  entered values: B=0.130511784, C=0.130511784, D=0.130511784  fmt 0%
[13] A="Percent of all vaccine-preventable deaths from diseases targeted by rotavirus vaccine (two doses)" [note]
    B:D  entered values: B=0.01056435207, C=0.01056435207, D=0.01056435207  fmt 0%
[14] A="Adjustment for vaccines with three doses" [note]
    B:D  entered values: B=1.1714, C=1.1714, D=1.1714  fmt 0.00
[15] A="Adjustment for vaccines with two doses" [note]
    B:D  entered values: B=1.0929, C=1.0929, D=1.0929  fmt 0.00
[16] A="Overall adjustment for vaccines with multiple doses" [note]
    B:D  =sumproduct(B8:B13,{B14;B14;B14;1;1;B15})   <- as written in B16  fmt 0.00
        values: B=1.134071712, C=1.134071712, D=1.134071712
[18] A="Adjusted increase in vaccination rates due to intervention (in percentage points)"
    B:D  =B5*B16   <- as written in B18  fmt 0%
        values: B=0.02268143424, C=0.02268143424, D=0.02268143424
[20] A="Number of vaccinations supported with a hypothetical donation"
[22] A="Cost of the program per enrolled infant, Suvita" [note]
    B:D  entered values: B=1.71, C=1.23, D=0.39  fmt "$"#,##0.00
[23] A="$/pp increase"
    B:D  =B22/(B18*100)   <- as written in B23  fmt "$"#,##0.00
        values: B=0.7539205776, C=0.5422937488, D=0.1719467984
[24] A="Government cost per additional (counterfactual) full immunization" [note]
    B:D  entered values: B=10.20169317, C=10.20169317, D=10.20169317  fmt "$"#,##0.00
[25] A="Gavi cost per additional (counterfactual) full immunization" [note]
    B:D  entered values: B=8.135228003, C=8.135228003, D=8.135228003  fmt "$"#,##0.00
[27] A="Donation to Suvita" [note]
    B:D  entered values: B=444482.1663, C=100000, D=2013526.267  fmt "$"#,##0
[28] A="Size of cohort of infants (based on size of donation to charity)" [note]
    B:D  =B27/B22   <- as written in B28  fmt #,##0
        values: B=259931.0914, C=81300.81301, D=5162887.864
[29] A="Number of infants in cohort counterfactually vaccinated"
    B:D  =B28*B18   <- as written in B29  fmt #,##0
        values: B=5895.609956, C=1844.019044, D=117101.7016
[31] A="Total government spending on counterfactual vaccinations"
    B:D  =B24*B29   <- as written in B31  fmt "$"#,##0
        values: B=60145.20384, C=18812.11649, D=1194635.629
[32] A="Total spending by Gavi on counterfactual vaccinations"
    B:D  =B25*B29   <- as written in B32  fmt "$"#,##0
        values: B=47962.13121, C=15001.51536, D=952649.0418
[33] A="Total amount spent on program by all contributors"
    B:D  =sum(B27,B31:B32)   <- as written in B33  fmt "$"#,##0
        values: B=552589.5014, C=133813.6319, D=4160810.938
[35] A="Effect of vaccination on disease incidence"
[37] A="Vaccine efficacy" [note]
[38] A="PCV vaccine (three doses)" [note]
    B:D  entered values: B=0.58, C=0.58, D=0.58  fmt 0.00
[39] A="DTP vaccine (three doses)" [note]
    B:D  entered values: B=0.84, C=0.84, D=0.84  fmt 0.00
[40] A="HiB vaccine (three doses)" [note]
    B:D  entered values: B=0.82, C=0.82, D=0.82  fmt 0.00
[41] A="Measles vaccine (one dose)" [note]
    B:D  entered values: B=0.85, C=0.85, D=0.85  fmt 0.00
[42] A="BCG vaccine (one dose)" [note]
    B:D  entered values: B=0.85, C=0.85, D=0.85  fmt 0.00
[43] A="Rotavirus vaccine (two doses)" [note]
    B:D  entered values: B=0.46, C=0.46, D=0.46  fmt 0.00
[44] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[45] A="Overall unadjusted vaccine efficacy for vaccine-preventable disease from meta-analyses"
    B:D  =SUMPRODUCT(B38:B43*B44,B8:B13)   <- as written in B45  fmt #,##0.00
        values: B=0.7490507469, C=0.7490507469, D=0.7490507469
[46] A="Overall unadjusted relative risk for the incidence of vaccine-preventable diseases from meta-analyses" [note]
    B:D  =1-B45   <- as written in B46  fmt 0.00
        values: B=0.2509492531, C=0.2509492531, D=0.2509492531
[48] A="Adjustment for coverage in trials" [note]
    B:D  =0.95   <- as written in B48  fmt #,##0.00
        values: B=0.95, C=0.95, D=0.95
[50] A="Adjustment for all-cause mortality effect" [note]
[51] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children under 5" [note]
    B:D  entered values: B=0.003287260119, C=0.003287260119, D=0.001238775832  fmt 0.00%
[52] A="Percent vaccinated during time of IHME data" [note]
    B:D  entered values: B=0.8128336714, C=0.8128336714, D=0.7975332729  fmt 0%
[53] A="Indirect deaths averted per direct death averted from vaccination" [note]
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt #,##0.0
[54] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustments for coverage"
    B:D  =(1-((1-B46)*1/B48))   <- as written in B54  fmt #,##0.00
        values: B=0.2115255295, C=0.2115255295, D=0.2115255295
[55] A="Adjustment for all-cause mortality effect (goal-seek based on indirect deaths averted per direct death averted estimate)" [note]
    B:D  entered values: B=1.135976777, C=1.135976777, D=1.141189931  fmt #,##0.00
[56] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustment for all-cause mortality effect"
    B:D  =(1-((1-B54)*B55))   <- as written in B56  fmt #,##0.00
        values: B=0.1043113126, C=0.1043113126, D=0.1002008735
[57] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5 (direct only)"
    B:D  =B51/((B52*B54)+(1-B52))   <- as written in B57  fmt 0.0%
        values: B=0.009154127795, C=0.009154127795, D=0.003337530696
[58] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5, (direct and indirect)"
    B:D  =B51/((B52*B56)+(1-B52))   <- as written in B58  fmt 0.0%
        values: B=0.012087556, C=0.012087556, D=0.004386906657
[59] A="Deaths directly averted per person vaccinated"
    B:D  =(1-B54)*B57   <- as written in B59  fmt #,##0.00
        values: B=0.007217796066, C=0.007217796066, D=0.002631557748
[60] A="Total deaths averted per person vaccinated"
    B:D  =(1-B56)*B58   <- as written in B60  fmt #,##0.00
        values: B=0.01082668716, C=0.01082668716, D=0.003947334778
[61] A="Indirect deaths averted per person vaccinated"
    B:D  =B60-B59   <- as written in B61  fmt #,##0.00
        values: B=0.003608891099, C=0.003608891099, D=0.001315777029
[62] A="Indirect deaths averted per direct death averted from vaccination (calculated)"
    B:D  =B61/B59   <- as written in B62  fmt #,##0.0
        values: B=0.4999990393, C=0.4999990393, D=0.4999992991
[63] A="Check on indirect deaths averted estimate" [note]
    B:D  =if(round(B62,1)=B53,"TRUE","FALSE")   <- as written in B63  fmt #,##0.0
        values: B=TRUE, C=TRUE, D=TRUE
[64] A="Adjustment for reductions in mortality from causes other than vaccine-preventable diseases" [note]
    B:D  =B55   <- as written in B64  fmt #,##0.00
        values: B=1.135976777, C=1.135976777, D=1.141189931
[65] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted"
    B:D  =B45*B64/B48   <- as written in B65  fmt #,##0.00
        values: B=0.8956886874, C=0.8956886874, D=0.8997991265
[66] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:D  =1-B65   <- as written in B66  fmt #,##0.00
        values: B=0.1043113126, C=0.1043113126, D=0.1002008735
[68] A="Mortality reduction for children under 5"
[70] A="Probability of death from vaccine-preventable diseases for unvaccinated children under 5"
    B:D  =B58   <- as written in B70  fmt 0.0%
        values: B=0.012087556, C=0.012087556, D=0.004386906657
[71] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:D  =B44   <- as written in B71  fmt 0%
        values: B=1, C=1, D=1
[72] A="Number of deaths of children under five averted in cohort"
    B:D  =B28*(1-B66)*B18*B70   <- as written in B72  fmt 0
        values: B=63.82992464, C=19.96461731, D=462.2396191
[73] A="Value assigned to averting the death of an individual under 5 from vaccine-preventable diseases"
    B:D  =index('Moral weights and discount rate'!$A$1:$V$39, match($A73, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B73  fmt 0
        values: B=116.2526158, C=116.2526158, D=116.2526158
[74] A="Units of value from mortality reduction among children under 5"
    B:D  =B72*B73   <- as written in B74  fmt #,##0
        values: B=7420.395705, C=2320.938986, D=53736.56484
[76] A="Mortality reduction for individuals older than 5" [note]
[78] A="Discount rate for future averted deaths" [note]
    B:D  entered values: B=0.005, C=0.005, D=0.005  fmt 0.0%
[80] A="Individuals 5-14 years old"
[81] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 5-14 years old" [note]
    B:D  entered values: B=0.0004430094556, C=0.0004430094556, D=0.0003272100062  fmt 0.00%
[82] A="Vaccine efficacy weighted by probability of death" [note]
    B:D  entered values: B=0.702240358, C=0.702240358, D=0.6962083745  fmt 0.00
[83] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:D  =1-(B82*(B64/B48))   <- as written in B83  fmt #,##0.00
        values: B=0.1602855386, C=0.1602855386, D=0.1636779086
[84] A="Percent vaccinated during time of IHME data" [note]
    B:D  =B52*0.5   <- as written in B84  fmt 0.0%
        values: B=0.4064168357, C=0.4064168357, D=0.3987666364
[85] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 5-14 years old)"
    B:D  =B81/((B84*B83)+(1-B84))   <- as written in B85  fmt 0.00%
        values: B=0.0006725247205, C=0.0006725247205, D=0.0004909357899
[86] A="Adjustment for lower baseline probability of death in the future" [note]
    B:D  entered values: B=0.9, C=0.9, D=0.9
[87] A="Adjustment for long-term vaccine effectiveness" [note]
    B:D  entered values: B=0.9, C=0.9, D=0.9
[88] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:D  =B85*B86   <- as written in B88  fmt 0.00%
        values: B=0.0006052722485, C=0.0006052722485, D=0.0004418422109
[89] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:D  =B82*(B$64/B$48)*B87   <- as written in B89  fmt 0.00
        values: B=0.7557430153, C=0.7557430153, D=0.7526898823
[90] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:D  =1-B89   <- as written in B90  fmt 0.00
        values: B=0.2442569847, C=0.2442569847, D=0.2473101177
[91] A="Deaths averted in cohort"
    B:D  =B$28*B88*(1-B90)*B$18   <- as written in B91  fmt 0.00
        values: B=2.696830478, C=0.8435101366, D=38.94453183
[92] A="Discounted deaths averted in cohort"
    B:D  =B91*(1/(1+B78))^average(5,14)   <- as written in B92  fmt 0.00
        values: B=2.572030185, C=0.804475309, D=37.14230916
[93] A="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases"
    B:D  =index('Moral weights and discount rate'!$A$1:$V$39, match($A93, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B93  fmt 0
        values: B=133.7, C=133.7, D=133.7
[94] A="Units of value from mortality reduction individuals 5-14 years old"
    B:D  =B92*B93   <- as written in B94  fmt 0
        values: B=343.8804357, C=107.5583488, D=4965.926735
[96] A="Individuals 15-49 years old"
[97] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 15-49 years old" [note]
    B:D  entered values: B=0.005896564026, C=0.005896564026, D=0.00602633373  fmt 0.00%
[98] A="Vaccine efficacy weighted by probability of death" [note]
    B:D  entered values: B=0.8137071798, C=0.8137071798, D=0.8177528881  fmt 0.00
[99] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:D  =1-(B98*(B$64/B$48))   <- as written in B99  fmt 0.00
        values: B=0.02699741134, C=0.02699741134, D=0.01767225068
[100] A="Percent vaccinated during time of IHME data" [note]
    B:D  =B52*0.2   <- as written in B100  fmt 0%
        values: B=0.1625667343, C=0.1625667343, D=0.1595066546
[101] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 15-49 years old)"
    B:D  =B97/((B100*B99)+(1-B100))   <- as written in B101  fmt 0.00%
        values: B=0.007004524707, C=0.007004524707, D=0.007146029457
[102] A="Adjustment for lower baseline probability of death in the future" [note]
    B:D  entered values: B=0.7, C=0.7, D=0.7
[103] A="Adjustment for long-term vaccine effectiveness" [note]
    B:D  entered values: B=0.6, C=0.6, D=0.6
[104] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:D  =B101*B102   <- as written in B104  fmt 0.00%
        values: B=0.004903167295, C=0.004903167295, D=0.00500222062
[105] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:D  =B98*(B$64/B$48)*B103   <- as written in B105  fmt 0.00
        values: B=0.5838015532, C=0.5838015532, D=0.5893966496
[106] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:D  =1-B105   <- as written in B106  fmt 0.00
        values: B=0.4161984468, C=0.4161984468, D=0.4106033504
[107] A="Deaths averted in cohort"
    B:D  =B$28*B104*(1-B106)*B$18   <- as written in B107  fmt 0.00
        values: B=16.87604603, C=5.278461514, D=345.2500185
[108] A="Discounted deaths averted in cohort"
    B:D  =B107*(1/(1+B78))^average(15,49)   <- as written in B108  fmt 0.0
        values: B=14.38655217, C=4.499801781, D=294.3199726
[109] A="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases"
    B:D  =index('Moral weights and discount rate'!$A$1:$V$39, match($A109, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B109  fmt 0
        values: B=103.5857143, C=103.5857143, D=103.5857143
[110] A="Units of value from mortality reduction individuals 15-49 years old"
    B:D  =B108*B109   <- as written in B110  fmt 0
        values: B=1490.241283, C=466.1151816, D=30487.34459
[112] A="Individuals 50-74 years old"
[113] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 50-74 years old" [note]
    B:D  entered values: B=0.02826928834, C=0.02826928834, D=0.02301196764  fmt 0.00%
[114] A="Vaccine efficacy weighted by probability of death" [note]
    B:D  entered values: B=0.7811281337, C=0.7811281337, D=0.7630499179  fmt 0.00
[115] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:D  =1-(B114*(B$64/B$48))   <- as written in B115  fmt 0.00
        values: B=0.06595429528, C=0.06595429528, D=0.08338433354
[116] A="Percent vaccinated during time of IHME data" [note]
    B:D  =B52*0.1   <- as written in B116  fmt 0.0%
        values: B=0.08128336714, C=0.08128336714, D=0.07975332729
[117] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 50-74 years old)"
    B:D  =B113/((B116*B115)+(1-B116))   <- as written in B117  fmt 0.0%
        values: B=0.03059189805, C=0.03059189805, D=0.0248268916
[118] A="Adjustment for lower baseline probability of death in the future" [note]
    B:D  entered values: B=0.4, C=0.4, D=0.4
[119] A="Adjustment for long-term vaccine effectiveness" [note]
    B:D  entered values: B=0.3, C=0.3, D=0.3
[120] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:D  =B117*B118   <- as written in B120  fmt 0.00%
        values: B=0.01223675922, C=0.01223675922, D=0.00993075664
[121] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:D  =B114*(B$64/B$48)*B119   <- as written in B121  fmt 0.00
        values: B=0.2802137114, C=0.2802137114, D=0.2749846999
[122] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:D  =1-B121   <- as written in B122  fmt 0.00
        values: B=0.7197862886, C=0.7197862886, D=0.7250153001
[123] A="Deaths averted in cohort"
    B:D  =B$28*B120*(1-B122)*B$18   <- as written in B123  fmt 0.00
        values: B=20.21550247, C=6.322971128, D=319.782045
[124] A="Discounted deaths averted in cohort"
    B:D  =B123*(1/(1+B78))^average(50,74)   <- as written in B124  fmt 0.00
        values: B=14.83845595, C=4.641147489, D=234.7244049
[125] A="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases"
    B:D  =index('Moral weights and discount rate'!$A$1:$V$39, match($A125, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B125  fmt 0
        values: B=42.44, C=42.44, D=42.44
[126] A="Units of value from mortality reduction individuals 50-74 years old"
    B:D  =B124*B125   <- as written in B126  fmt 0
        values: B=629.7440703, C=196.9702994, D=9961.703744
[128] A="Development benefits"
[129] A="Units of value from development effects per year of protection provided by vaccination, compared to SMC" [note]
    B:D  entered values: B=0.523255814, C=0.523255814, D=0.523255814  fmt 0%
[130] A="Number of years of protection provided by vaccination" [note]
    B:D  entered values: B=7, C=7, D=7  fmt #,##0
[131] A="Units of value from development effects per treatment-year of SMC, Nigeria" [note]
    B:D  entered values: B=0.1031353429, C=0.1031353429, D=0.1031353429  fmt #,##0.00
[132] A="Units of value from development effects per year of protection provided by vaccination"
    B:D  =B131*B129   <- as written in B132  fmt #,##0.00
        values: B=0.05396616782, C=0.05396616782, D=0.05396616782
[133] A="Units of value from development effects per counterfactually vaccinated infant in cohort"
    B:D  =B130*B132   <- as written in B133  fmt #,##0.00
        values: B=0.3777631747, C=0.3777631747, D=0.3777631747
[134] A="Units of value from development effects"
    B:D  =B29*B133   <- as written in B134  fmt #,##0
        values: B=2227.144334, C=696.6024882, D=44236.71055
[136] A="Initial results"
[137] A="Initial cost per life saved estimate"
    B:D  =B33/sum(B72,B92,B108,B124)   <- as written in B137  fmt "$"#,##0
        values: B=5778.59512, C=4473.869757, D=4045.803686
[138] A="Total units of value generated"
    B:D  =sum(B74,B94,B110,B126,B134)   <- as written in B138  fmt #,##0
        values: B=12111.40583, C=3788.185304, D=143388.2505
[139] A="Units of value generated per dollar spent"
    B:D  =B138/B33   <- as written in B139  fmt #,##0.00
        values: B=0.02191754602, C=0.02830941251, D=0.03446161159
[141] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:D  =B139/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B141  fmt #,##0.0
        values: B=6.533708233, C=8.439149229, D=10.27314441
[143] A="Percent of total units of value generated from mortality reduction for children under 5"
    B:D  =B74/B138   <- as written in B143  fmt 0%
        values: B=0.6126783142, C=0.6126783142, D=0.3747626787
[144] A="Percent of total units of value generated from mortality reduction for individuals older than 5"
    B:D  =sum(B94,B110,B126)/B138   <- as written in B144  fmt 0%
        values: B=0.2034335092, C=0.2034335092, D=0.3167273115
[145] A="Percent of total units of value generated from development benefits"
    B:D  =B134/B138   <- as written in B145  fmt 0%
        values: B=0.1838881766, C=0.1838881766, D=0.3085100098
[147] A="Supplemental charity-level adjustments — New Incentives" [note]
[149] A="Risk of wastage"
[150] A="Double treatment" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[151] A="Ineffective goods" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[152] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[153] A="Total adjustment for risk of wastage"
    B:D  =SUM(B150:B152)   <- as written in B153  fmt 0%
        values: B=0, C=0, D=0
[155] A="Quality of monitoring and evaluation"
[156] A="Misappropriation without monitoring results" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[157] A="False monitoring results" [note]
    B:D  entered values: B=0.02, C=0.02, D=0.02  fmt 0%
[158] A="Total adjustment for quality of monitoring and evaluation"
    B:D  =sum(B156:B157)   <- as written in B158  fmt 0%
        values: B=0.02, C=0.02, D=0.02
[160] A="Confidence in funds being used for intended purpose"
[161] A="Change of priorities" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[162] A="Non-funding bottlenecks" [note]
    B:D  entered values: B=0.05, C=0.05, D=0.05  fmt 0%
[163] A="Within-org fungibility" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[164] A="Total adjustment for confidence in funds being used for intended purpose"
    B:D  =sum(B161:B163)   <- as written in B164  fmt 0%
        values: B=0.05, C=0.05, D=0.05
[166] A="Total downside adjustment factor" [note]
    B:D  =1-sum(B153,B158,B164)   <- as written in B166  fmt 0%
        values: B=0.93, C=0.93, D=0.93
[168] A="Results after supplemental charity-level adjustments"
[169] A="Expected deaths averted in cohort due to program"
    B:D  =sum(B72,B92,B108,B124)*(B166)   <- as written in B169  fmt 0.0
        values: B=88.93307554, C=27.81633896, D=956.4364643
[170] A="Cost per death averted, after supplemental charity-level adjustments"
    B:D  =B33/B169   <- as written in B170  fmt "$"#,##0
        values: B=6213.54314, C=4810.612642, D=4350.326544
[172] A="Total units of value generated"
    B:D  =B138*(B166)   <- as written in B172  fmt 0
        values: B=11263.60742, C=3523.012332, D=133351.0729
[173] A="Units of value generated per dollar spent"
    B:D  =B172/B33   <- as written in B173  fmt #,##0.00
        values: B=0.0203833178, C=0.02632775364, D=0.03204929878
[174] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:D  =B173/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B174  fmt 0.0
        values: B=6.076348657, C=7.848408783, D=9.554024301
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
    B:D  =iferror(if(isblank($A184),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A184)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B184  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06
[185] A="Benefits of SMS reminders for breastfeeding"
    B:D  =iferror(if(isblank($A185),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A185)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B185  fmt 0%
        values: B=0.225, C=0.225, D=0.225
[186] A="Benefits of SMS reminders for healthcare during pregnancy" [note]
    B:C  entered values: B=0, C=0  fmt 0%
    D  =iferror(if(isblank($A186),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A186)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in D186  fmt 0%
        values: D=0.18
[187] A="Herd immunity"
    B:D  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=0, C=0, D=0
[188] A="Morbidity effects from directly incentivized vaccines and rotavirus"
    B:D  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=0.06, C=0.06, D=0.06
[189] A="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    B:D  =iferror(if(isblank($A189),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A189)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B189  fmt 0%
        values: B=0.036, C=0.036, D=0.036
[190] A="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    B:D  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B190  fmt 0%
        values: B=0.007, C=0.007, D=0.007
[191] A="Effects during outbreaks"
    B:D  =iferror(if(isblank($A191),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A191)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B191  fmt 0%
        values: B=0.04, C=0.04, D=0.04
[192] A="COVID-19 leading to greater effects of cash incentives and vaccination"
    B:D  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B192  fmt 0%
        values: B=0.04, C=0.04, D=0.04
[193] A="COVID-19 leading to weaker effects of cash incentives and vaccination"
    B:D  =iferror(if(isblank($A193),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A193)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B193  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04
[194] A="Crowding out of Suvita"
    B:D  =iferror(if(isblank($A194),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A194)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B194  fmt 0%
        values: B=-0.07, C=-0.07, D=-0.07
[195] A="Vaccine-derived polio outbreaks"
    B:D  =iferror(if(isblank($A195),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A195)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B195  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02
[196] A="Serotype replacement"
    B:D  =iferror(if(isblank($A196),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A196)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B196  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04
[197] A="Treatment costs/economic losses averted from prevention"
    B:D  =iferror(if(isblank($A197),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A197)*('Supplemental intervention-level'!$A:$A="SU"),0))),"Not specified")   <- as written in B197  fmt 0%
        values: B=0.06, C=0.06, D=0.06
[198] A="Increased timeliness of vaccination"
    B:D  =iferror(if(isblank($A198),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A198)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B198  fmt 0%
        values: B=0.035, C=0.035, D=0.035
[201] A="Total adjustment factor"
    B:D  =1+sum(B184:B198)   <- as written in B201  fmt 0%
        values: B=1.393, C=1.393, D=1.573
[203] A="Results after supplemental intervention-level adjustments"
[205] A="Total units of value generated (before accounting for leverage / funging)"
    B:D  =B172*B201   <- as written in B205  fmt #,##0
        values: B=15690.20514, C=4907.556179, D=209761.2377
[206] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:D  =B205/B33   <- as written in B206  fmt #,##0.00
        values: B=0.0283939617, C=0.03667456081, D=0.05041354698
[208] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:D  =B206/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B208  fmt 0.0
        values: B=8.464353679, C=10.93283343, D=15.02848023
[210] A="Leverage/Funging adjustment" [note]
[212] A="Total expenditure attributable to different actors:"
[213] A="Suvita"
    B:D  =B27   <- as written in B213  fmt "$"#,##0
        values: B=444482.1663, C=100000, D=2013526.267
[214] A="Domestic government"
    B:D  =B31   <- as written in B214  fmt "$"#,##0
        values: B=60145.20384, C=18812.11649, D=1194635.629
[215] A="Gavi"
    B:D  =B32   <- as written in B215  fmt "$"#,##0
        values: B=47962.13121, C=15001.51536, D=952649.0418
[216] A="Total expenditure"
    B:D  =sum(B213:B215)   <- as written in B216  fmt "$"#,##0
        values: B=552589.5014, C=133813.6319, D=4160810.938
[218] A="Upstream / downstream expenditure"
[219] A="Expenditure causally upstream of our donation" [note]
    B:D  =B213   <- as written in B219  fmt "$"#,##0
        values: B=444482.1663, C=100000, D=2013526.267
[220] A="Expenditure causally downstream of our donation" [note]
    B:D  =sum(B214:B215)   <- as written in B220  fmt "$"#,##0
        values: B=108107.3351, C=33813.63185, D=2147284.671
[222] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[223] A="Domestic government"
    B:D  ='Value of counterfactual spendin'!$B$42   <- as written in B223  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557
[224] A="Gavi" [note]
    B:D  entered values: B=0.007, C=0.007, D=0.007  fmt 0.00000
[226] A="Probability of scenarios in absence of Suvita's spending"
[227] A="Scenario 1: Government costs would replace Suvita's costs" [note]
    B:D  entered values: B=0.1, C=0.1, D=0.1  fmt 0%
[228] A="Scenario 2: Government financial costs would stay the same" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[229] A="Scenario 3: Distributions would go unfunded" [note]
    B:D  entered values: B=0.9, C=0.9, D=0.9  fmt 0%
[231] A="What fraction of the program would still happen?"
[232] A="Scenario 1: Government costs would replace Suvita's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[233] A="Scenario 2: Government financial costs would stay the same"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[234] A="Scenario 3: Distributions would go unfunded"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[236] A="Expected change in amount of funding spent on the program by other actors in absence of Suvita's spending"
[237] A="Scenario 1: Government costs would replace New Incentives' costs"
[238] A="Government spending"
    B:D  =B219   <- as written in B238  fmt "$"#,##0
        values: B=444482.1663, C=100000, D=2013526.267
[239] A="Gavi spending"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[241] A="Scenario 2: Government financial costs would stay the same"
[242] A="Government spending"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[243] A="Gavi spending"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[245] A="Scenario 3: Distributions would go unfunded"
[246] A="Government spending"
    B:D  =-B214   <- as written in B246  fmt "$"#,##0
        values: B=-60145.20384, C=-18812.11649, D=-1194635.629
[247] A="Gavi spending"
    B:D  =-B215   <- as written in B247  fmt "$"#,##0
        values: B=-47962.13121, C=-15001.51536, D=-952649.0418
[249] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of Suvita's spending"
[250] A="Scenario 1: Government costs would replace philanthropic costs"
[251] A="Government spending"
    B:D  =B238*B$206   <- as written in B251  fmt #,##0
        values: B=12620.60961, C=3667.456081, D=101509.0011
[252] A="Gavi spending"
    B:D  =B239*B$206   <- as written in B252  fmt #,##0
        values: B=0, C=0, D=0
[254] A="Scenario 2: Government financial costs would stay the same"
[255] A="Government spending"
    B:D  =B242*B$206   <- as written in B255  fmt #,##0
        values: B=0, C=0, D=0
[256] A="Gavi spending"
    B:D  =B243*B$206   <- as written in B256  fmt #,##0
        values: B=0, C=0, D=0
[258] A="Scenario 3: Distributions would go unfunded"
[259] A="Government spending"
    B:D  =B246*B$206   <- as written in B259  fmt #,##0
        values: B=-1707.760614, C=-689.9261101, D=-60225.81942
[260] A="Gavi spending"
    B:D  =B247*B$206   <- as written in B260  fmt #,##0
        values: B=-1361.834917, C=-550.1739875, D=-48026.41723
[262] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of Suvita's spending"
[263] A="Scenario 1: Government costs would replace philanthropic costs"
[264] A="Government spending"
    B:D  =-B238*B223   <- as written in B264  fmt #,##0
        values: B=-2253.986203, C=-507.1038557, D=-10210.66933
[265] A="Gavi spending"
    B:D  =-B239*B224   <- as written in B265  fmt #,##0
        values: B=0, C=0, D=0
[267] A="Scenario 2: Government financial costs would stay the same"
[268] A="Government spending"
    B:D  =-B242*B223   <- as written in B268  fmt #,##0
        values: B=0, C=0, D=0
[269] A="Gavi spending"
    B:D  =-B243*B224   <- as written in B269  fmt #,##0
        values: B=0, C=0, D=0
[271] A="Scenario 3: Distributions would go unfunded"
[272] A="Government spending"
    B:D  =-B246*B223   <- as written in B272  fmt #,##0
        values: B=304.9986476, C=95.39696804, D=6058.043337
[273] A="Gavi spending"
    B:D  =-B247*B224   <- as written in B273  fmt #,##0
        values: B=335.7349185, C=105.0106075, D=6668.543293
[275] A="Net units of value created by changes in spending by other actors in absence of Suvita's spending"
[276] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D  =sum(B251:B252,B264:B265)   <- as written in B276  fmt #,##0
        values: B=10366.6234, C=3160.352226, D=91298.33173
[277] A="Scenario 2: Government financial costs would stay the same"
    B:D  =sum(B255:B256,B268:B269)   <- as written in B277  fmt #,##0
        values: B=0, C=0, D=0
[278] A="Scenario 3: Distributions would go unfunded"
    B:D  =sum(B259:B260,B272:B273)   <- as written in B278  fmt #,##0
        values: B=-2428.861964, C=-1039.692522, D=-95525.65002
[280] A="Net units of value created by Suvita's spending"
[281] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D  =(B$27/B33)*B$205-B276   <- as written in B281  fmt #,##0
        values: B=2253.986203, C=507.1038557, D=10210.66933
[282] A="Scenario 2: Government financial costs would stay the same"
    B:D  =(B$27/B33)*B$205-B277   <- as written in B282  fmt #,##0
        values: B=12620.60961, C=3667.456081, D=101509.0011
[283] A="Scenario 3: Distributions would go unfunded"
    B:D  =(B$27/B33)*B$205-B278   <- as written in B283  fmt #,##0
        values: B=15049.47157, C=4707.148603, D=197034.6511
[284] A="Overall"
    B:D  =sumproduct(B227:B229,B281:B283)   <- as written in B284  fmt #,##0
        values: B=13769.92303, C=4287.144129, D=178352.2529
[286] A="Results after leverage / funging adjustment"
[288] A="Total units of value generated, after accounting for leverage/funging"
    B:D  =B284   <- as written in B288  fmt #,##0
        values: B=13769.92303, C=4287.144129, D=178352.2529
[289] A="Units of value generated per dollar spent by Suvita"
    B:D  =B288/B213   <- as written in B289  fmt #,##0.00
        values: B=0.03097969745, C=0.04287144129, D=0.08857706792
[291] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:D  =B289/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B291  fmt #,##0.0
        values: B=9.23517186, C=12.78014832, D=26.40517863
[292] A="% change in cost-effectiveness from leverage and funging"
    B:D  =(B291-B208)/B208   <- as written in B292  fmt 0%
        values: B=0.09106639565, C=0.1689694528, D=0.757009241
[294] A="Cost per life saved estimates"
[295] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:D  =B169   <- as written in B295  fmt #,##0
        values: B=88.93307554, C=27.81633896, D=956.4364643
[296] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:D  =sumif('Supplemental intervention-level'!$N$90:$N$109,"Yes",'Supplemental intervention-level'!$M$90:$M$109)   <- as written in B296  fmt 0%
        values: B=0.061, C=0.061, D=0.061
[297] A="Funging adjustment"
    B:D  =if(B292<0,B292,0)   <- as written in B297  fmt 0%
        values: B=0, C=0, D=0
[298] A="Cost per life saved, after all adjustments"
    B:D  =sum(B27:B32)/(B295*(1+B296)*(1+B297))   <- as written in B298  fmt "$"#,##0
        values: B=8673.522777, C=7351.250867, D=9303.306118
[300] A="Sense check"
[301] A="Cost per infant counterfactually vaccinated"
    B:D  =B33/B29   <- as written in B301  fmt "$"#,##0
        values: B=93.72897893, C=72.56629605, D=35.53160101
[302] A="Probability of death from vaccine-preventable diseases"
    B:D  =B58   <- as written in B302  fmt 0.0%
        values: B=0.012087556, C=0.012087556, D=0.004386906657
```
