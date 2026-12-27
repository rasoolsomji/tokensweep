# Iron fortification CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | C="type" | D="India" | E="Bihar" | F="Uttar Pradesh" | G="Source"
[2] A="Costs"
[3] A="GiveWell costs"
[4] B="Grant size" | C="input" | G="Arbitrary value"
    D:F  entered values: D=1000000, E=1000000, F=1000000  fmt "$"#,##0
[5] A="Cost breakdown"
[6] B="Percentage of total costs covered by the grantee" [note] | C="input" | G="GW assumption"
    D:F  entered values: D=1, E=1, F=1  fmt 0%
[7] A="Cost per person covered"
[8] B="Annual cost per person consuming iron-fortified wheat flour (NaFeEDTA)" [note] | C="input" | G="Fortify Health iron fortification CEA [December 2021]"
    D:F  entered values: D=0.43, E=0.43, F=0.43  fmt "$"#,##0.00
[9] A="Outputs"
[10] A="Number of individuals covered by iron fortification program"
[11] B="Number of individuals consuming iron-fortified wheat flour per year" | C="calc"
    D:F  =D4/(D6*D8)   <- as written in D11  fmt #,##0
        values: D=2325581.395, E=2325581.395, F=2325581.395
[12] A="Outcomes"
[13] A="Anemia morbidity averted"
[14] B="Annual anemia years lived with disability (YLDs) per 100,000 people, all ages, 2021" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="All causes", 'GBD 2021 estimates'!$E$4:$E="All ages",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  fmt #,##0
        values: D=1272.0174, E=1464.9333, F=1335.5298
[15] B="Risk ratio for anemia, wheat flour fortification with iron, GiveWell's meta-analysis" [note] | C="input" | G="GiveWell's meta-analysis of iron fortification of wheat flour"
    D:F  entered values: D=0.78, E=0.78, F=0.78
[16] B="Reduction in anemia prevalence from iron fortification" | C="calc"
    D:F  =1-D15   <- as written in D16  fmt 0%
        values: D=0.22, E=0.22, F=0.22
[17] A="Internal and external validity adjustments"
[18] B="Proportion of anemia YLDs attributed to dietary iron deficiency, all ages" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="Dietary iron deficiency", 'GBD 2021 estimates'!$E$4:$E="All ages",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Number")/ filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="All causes", 'GBD 2021 estimates'!$E$4:$E="All ages",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Number")   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  fmt 0%
        values: D=0.6922853712, E=0.6818930643, F=0.6906770281
[19] B="Proportion of anemia YLDs attributed to dietary iron deficiency, trials included in GiveWell's meta-analysis" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  ='Iron fortification trials'!$M$13   <- as written in D19  fmt 0%
        values: D=0.6524914818, E=0.6524914818, F=0.6524914818
[20] B="Adjustment for differences in proportion of anemia YLDs attributed to dietary iron deficiency" | C="calc"
    D:F  =D18/D19-1   <- as written in D20  fmt 0.0%
        values: D=0.06098759988, E=0.04506048491, F=0.05852267407
[21] B="% of program beneficiaries that are under 20 years old" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  =filter('GBD 2021 estimates'!$AF$4:$AF,'GBD 2021 estimates'!$AB$4:$AB="<20 years")/filter('GBD 2021 estimates'!$AF$4:$AF,'GBD 2021 estimates'!$AB$4:$AB="All ages")   <- Google-only formula recovered from the export wrapper, as in D21; the stored result is all the export keeps  fmt 0%
        values: D=0.3670845938, E=0.3670845938, F=0.3670845938
[22] B="% of program beneficiaries that are over 20 years old" | C="calc"
    D:F  =1-D21   <- as written in D22  fmt 0%
        values: D=0.6329154062, E=0.6329154062, F=0.6329154062
[23] B="Assumed effect of inflammation on iron absorption" [note] | C="input" | G="GW estimate"
    D:F  entered values: D=0.2, E=0.2, F=0.2  fmt 0%
[24] B="Inflammation exposure index rating (as a % of max score) in program population, under 20" | C="input" | G="GW inflammation index analysis"
    D:F  entered values: D=0.2222222222, E=0.2222222222, F=0.2222222222  fmt 0%
[25] B="Inflammation exposure index rating (as a % of max score) in program population, over 20" | C="input" | G="GW inflammation index analysis"
    D:F  entered values: D=0.1333333333, E=0.1333333333, F=0.1333333333  fmt 0%
[26] B="Inflammation exposure index rating (as a % of max score) in program population" [note] | C="calc"
    D:F  =D21*D24+D22*D25   <- as written in D26  fmt 0%
        values: D=0.165963075, E=0.165963075, F=0.165963075
[27] B="Inflammation exposure index rating (as a % of max score) in study population" [note] | C="supp" | G="GW inflammation index analysis"
    D:F  =40.5714139225394%   <- as written in D27  fmt 0%
        values: D=0.4057141392, E=0.4057141392, F=0.4057141392
[28] B="Adjustment for inflammation in program compared to study population" | C="calc"
    D:F  =((D27/D26-1)*D23)   <- as written in D28  fmt 0%
        values: D=0.2889209714, E=0.2889209714, F=0.2889209714
[29] B="Adjustment for fortification implemented at scale" | C="input" | G="GW estimate"
    D:F  entered values: D=-0.2, E=-0.2, F=-0.2  fmt 0%
[30] B="Bioavailability-adjusted iron intake (relative to trial settings)" | C="input" | G="GW bioavailability-adjusted iron absorption"
    D:F  entered values: D=0.4, E=0.4, F=0.4  fmt 0%
[31] B="Assumed effect of increased iron intake on anemia prevalence" | C="input" | G="GW estimate"
    D:F  entered values: D=0.5, E=0.5, F=0.5  fmt 0%
[32] B="Internal validity adjustment" | C="input" | G="GW iron supplementation and fortification intervention report"
    D:F  entered values: D=-0.15, E=-0.15, F=-0.15  fmt 0%
[33] B="External validity adjustment" | C="calc"
    D:F  =(1+D20)*(1+D28)*(1+D29)*(1+(D30*D31))-1   <- as written in D33  fmt 0%
        values: D=0.3128280011, E=0.2931203603, F=0.3097779904
[34] A="Adjusted anemia morbidity averted"
[35] B="Adjusted reduction in anemia from iron fortification" | C="calc"
    D:F  =D16*(1+D32)*(1+D33)   <- as written in D35  fmt 0%
        values: D=0.2454988362, E=0.2418135074, F=0.2449284842
[36] B="Annual anemia YLDs (all ages) averted by iron fortification" | C="calc"
    D:F  =D14*(D11/100000)*D35   <- as written in D36  fmt #,##0
        values: D=7262.297473, E=8238.154869, F=7607.192779
[37] B="Units of value assigned to 1 YLD averted" | C="input" | G="GW moral weights and discount rate"
    D:F  entered values: D=2.3, E=2.3, F=2.3
[38] B="Units of value from anemia YLDs averted" | C="calc"
    D:F  =D36*D37   <- as written in D38  fmt #,##0
        values: D=16703.28419, E=18947.7562, F=17496.54339
[39] A="Development benefits"
[40] A="Estimates from Niemesh 2015 on the introduction of iron fortification in the United States"
[41] B="Estimate of increase in income as an adult for exposure to iron fortification through ages 0 to 19 at a one standard deviation difference in baseline iron consumption, Niemesh 2015" [note] | C="input" | G="Niemesh 2015"
    D:F  entered values: D=0.019, E=0.019, F=0.019  fmt 0.0%
[42] B="Proportion of population consuming less than 75% of RDA of iron, United States, pre-fortification" [note] | C="input" | G="Niemesh 2015"
    D:F  entered values: D=0.4, E=0.4, F=0.4  fmt 0%
[43] B="Estimate of annual income increase among iron deficient population" [note] | C="calc" | G="Niemesh 2015"
    D:F  =D41/D42   <- as written in D43  fmt 0%
        values: D=0.0475, E=0.0475, F=0.0475
[44] B="Number of years of exposure to iron fortification for estimate" [note] | C="input" | G="Niemesh 2015"
    D:F  entered values: D=19, E=19, F=19  fmt #,##0
[45] B="Estimate of income increase among iron deficient population, one year of fortification" | C="calc"
    D:F  =D43/D44   <- as written in D45  fmt 0.00%
        values: D=0.0025, E=0.0025, F=0.0025
[46] A="Adjustments to Niemesh 2015 estimate for current program settings"
[47] B="Increase in iron consumption per day following fortification, Niemesh 2015 (mg)" [note] | C="input" | G="Niemesh 2015"
    D:F  =14-10.5   <- as written in D47  fmt #,##0.0
        values: D=3.5, E=3.5, F=3.5
[48] B="Absorption adjustment factor for electrolytic iron in wheat, relative to NaFeEDTA" | C="input" | G="GW bioavailability-adjusted iron absorption"
    D:F  =1/3   <- as written in D48  fmt #,##0.0
        values: D=0.3333333333, E=0.3333333333, F=0.3333333333
[49] B="NaFeEDTA-equivalent increase in iron consumption per day (mg), Niemesh 2015" | C="calc"
    D:F  =D47*D48   <- as written in D49  fmt #,##0.0
        values: D=1.166666667, E=1.166666667, F=1.166666667
[50] B="NaFeEDTA-equivalent increase in iron consumption per day, current program" | C="input"
    D:F  entered values: D=3, E=3, F=3  fmt #,##0.0
[51] B="Assumed adjustment of increased iron intake" | C="feed"
    D:F  =D31   <- as written in D51  fmt 0%
        values: D=0.5, E=0.5, F=0.5
[52] B="Adjustment for differences in iron increase between study and program settings" | C="calc"
    D:F  =(D50/D49-1)*D51   <- as written in D52  fmt 0%
        values: D=0.7857142857, E=0.7857142857, F=0.7857142857
[53] B="Replicability adjustment" | C="input"
    D:F  entered values: D=-0.7, E=-0.7, F=-0.7  fmt 0%
[54] B="Estimate of income increase per year of iron fortification among iron-deficient population, program settings" | C="calc"
    D:F  =D45*(1+D52)*(1+D53)   <- as written in D54  fmt 0.00%
        values: D=0.001339285714, E=0.001339285714, F=0.001339285714
[55] B="Adjusted increase in ln(income) per anemia case averted among people under age 15" | C="calc"
    D  =ln(1+D54)-ln(1)   <- as written in D55  fmt #,##0.000
        values: D=0.001338389671
[56] B="Average number of years between receiving iron and the beginning of long-term benefits" [note] | C="input"
    D  =17-average(0,14)   <- as written in D56  fmt #,##0
        values: D=10
[57] B="Discount rate for future benefits" | C="input" | G="GW's moral weights and discount rate"
    D  entered values: D=0.04  fmt 0%
[58] B="Discounted increase in ln(income) per person with dietary iron deficiency among people under age 15" | C="calc"
    D  =D55/(1+D57)^D56   <- as written in D58  fmt #,##0.000
        values: D=0.0009041681057
[59] B="Expected number of years the long-term benefits of iron interventions last" [note] | C="input"
    D  entered values: D=40  fmt #,##0
[60] B="Present value of individual lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    D  =pv(D57,D59,-D58,,1)   <- as written in D60  fmt #,##0.00
        values: D=0.01861183466
[61] B="Multiplier for resource sharing within households" [note] | C="input" | G="GW's analysis on estimating multiplier for benefits experienced by other household members"
    D  entered values: D=2  fmt #,##0
[62] A="Adjusted estimates of income increases in program settings"
[63] B="Present value of total lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    D  =D60*D61   <- as written in D63  fmt #,##0.00
        values: D=0.03722366933
[64] B="Proportion of children 0 to 14 with dietary iron deficiency, program settings" | C="supp" | G=""GBD 2021 estimates" sheet"
    D  =filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="Dietary iron deficiency",'GBD 2021 estimates'!E4:E="0 to 14",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Rate (per 100,000)")/100000   <- Google-only formula recovered from the export wrapper, as in D64; the stored result is all the export keeps  fmt 0.0%
        values: D=0.34905005
[65] B="Proportion of population that is 0 to 14 years old, program settings" | C="feed"
    D  =QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'Under 5'")/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")+QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '5-14 years'")/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")   <- Google-only formula recovered from the export wrapper, as in D65; the stored result is all the export keeps  fmt 0%
        values: D=0.2704749426
[66] B="Number of children 0 to 14 years old consuming iron-fortified wheat flour per year" | C="calc"
    D  =D11*D64*D65   <- as written in D66  fmt #,##0
        values: D=219556.4936
[67] B="Total present value of units of increase in units of annual ln(income) among people under age 15" | C="calc"
    D  =D63*D66   <- as written in D67  fmt #,##0
        values: D=8172.698315
[68] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="input" | G="GW's moral weights and discount rate"
    D  =1/ln(2)   <- as written in D68  fmt #,##0.0
        values: D=1.442695041
[69] B="Total units of value from development benefits in 0 to 14 year-olds" | C="calc"
    D  =D67*D68   <- as written in D69  fmt #,##0
        values: D=11790.71133
[70] A="Neonatal deaths averted"
[71] B="Annual birth rate, per 1000" | C="input" | G="World Bank estimate"
    D  entered values: D=16
[72] B="Neonatal mortality rate (first 28 days)" [note] | C="input" | G="GBD 2019 Results Tool"
    D  =(31426/365*28)/100000   <- as written in D72  fmt 0.00%
        values: D=0.02410761644
[73] B="Impact of iron supplementation on neonatal mortality, % reduction" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.26  fmt 0%
[74] B="Adjustment for proportion of reproductive-aged women with dietary iron deficiency, relative to trial settings" | C="supp" | G=""Neonatal mortality supplemental" sheet"
    D  ='Neonatal mortality supplemental'!B9/'Neonatal mortality supplemental'!B8-1   <- as written in D74  fmt 0%
        values: D=0.2497553943
[75] B="Percentage of women who take iron and folic acid supplements during pregnancy for at least 100 days" [note] | C="input" | G="NFHS-5 survey"
    D  entered values: D=0.44  fmt 0%
[76] B="Adjustment for self-report and social desirability bias" | C="input"
    D  entered values: D=-0.25  fmt 0%
[77] B="Percentage of women who take iron and folic acid supplements during pregnancy for at least 100 days, after adjustment" [note] | C="calc"
    D  =D75*(1+D76)   <- as written in D77  fmt 0%
        values: D=0.33
[78] B="Internal validity adjustment for use of post-hoc subgroup" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.3  fmt 0%
[79] B="Internal validity adjustment for lack of clear causal mechanism" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.3  fmt 0%
[80] B="External validity adjustment accounting for iron supplementation in the control group of Huda et al. 2022" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.17  fmt 0%
[81] B="Overall internal validity adjustment for neonatal mortality" | C="calc"
    D  =(1+D78)*(1+D79)-1   <- as written in D81  fmt 0%
        values: D=-0.51
[82] B="Overall external validity adjustment for neonatal mortality" | C="calc"
    D  =(1+D80)*(1+D74)-1   <- as written in D82  fmt 0%
        values: D=0.4622138113
[83] B="% reduction after internal and external validity adjustments" | C="calc"
    D  =D73*(1-D77)*(1+D81)*(1+D82)   <- as written in D83  fmt 0%
        values: D=0.1248116465
[84] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" | C="calc"
    D  =D35/'Iron supplementation CEA'!D34   <- as written in D84  fmt 0%
        values: D=0.6088641452
[85] B="% reduction in neonatal mortality, iron fortification" | C="calc"
    D  =D83*D84   <- as written in D85  fmt 0%
        values: D=0.07599333646
[86] B="Deaths averted per 100,000 beneficiaries (general population)" | C="calc"
    D  =D71*D72*D85*100   <- as written in D86  fmt 0.0
        values: D=2.931229132
[87] B="Deaths averted per beneficiary-year" | C="calc"
    D  =D86/100000   <- as written in D87  fmt 0.00000
        values: D=2.931229132e-05
[88] B="Units of value from averting one neonatal death" | C="input" | G="GW's moral weights and discount rate"
    D  entered values: D=84
[89] B="Units of value per beneficiary" | C="calc"
    D  =D87*D88   <- as written in D89  fmt 0.000
        values: D=0.00246223247
[90] B="Units of value from averting neonatal deaths" | C="calc"
    D  =D89*D11   <- as written in D90  fmt #,##0
        values: D=5726.122024
[91] A="Increased physical work capacity"
[92] B="Increase in productivity from iron supplementation in people with anemia working manual labor jobs" [note] | C="supp" | G=""Work capacity supplemental calcs" sheet"
    D  ='Work capacity supplementary cal'!B11   <- as written in D92  fmt 0%
        values: D=0.07338383838
[93] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" | C="feed"
    D  =D84   <- as written in D93  fmt 0%
        values: D=0.6088641452
[94] B="Increase in productivity from iron fortification in people with anemia working manual labor jobs" | C="calc"
    D  =D92*D93   <- as written in D94  fmt 0%
        values: D=0.04468078803
[95] B="Percentage of beneficiaries who are 15-64 years old (working age)" | C="supp" | G=""GBD 2021 estimates" sheet"
    D  =sum(QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '15-49 years'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '50 to 54'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '55 to 59'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '60 to 64'"))/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")   <- Google-only formula recovered from the export wrapper, as in D95; the stored result is all the export keeps  fmt 0%
        values: D=0.6625343689
[96] B="Percentage of beneficiaries 15-64 years old that have anemia" | C="supp" | G=""GBD 2021 estimates" sheet"
    D  =sum(filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="15 to 49",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="50 to 54",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="55 to 59",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="60 to 64",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number")) / sum(filter('GBD 2021 estimates'!AF4:AF,'G…   <- Google-only formula recovered from the export wrapper, as in D96; the stored result is all the export keeps  fmt 0%
        values: D=0.4034776464
[97] B="Percentage of beneficiaries that are working age and have anemia" | C="calc"
    D  =D95*D96   <- as written in D97  fmt 0%
        values: D=0.2673178078
[98] B="Percentage of working-age beneficiaries who are employed and have physically demanding jobs" | C="supp" | G=""Work capacity supplemental calcs" sheet"
    D  ='Work capacity supplementary cal'!B35   <- as written in D98  fmt 0%
        values: D=0.325772
[99] B="Percentage of beneficiaries who have anemia, are working-age, are employed, and have physically demanding jobs" | C="calc"
    D  =D97*D98   <- as written in D99  fmt 0%
        values: D=0.08708465689
[100] B="Degree to which increased productivity would flow through to higher income" [note] | C="input" | G="GW analysis of eyeglasses for rural Indian tea pickers RCT [unpublished]"
    D  entered values: D=0.3  fmt 0%
[101] B="Internal validity adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.2  fmt 0%
[102] B="External validity adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    D  =1.1*1.05-1   <- as written in D102  fmt 0%
        values: D=0.155
[103] B="Double counting adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.5  fmt 0%
[104] B="Average increase in income per beneficiary" | C="calc"
    D  =D94*D99*D100*(1+D101)*(1+D102)*(1+D103)   <- as written in D104  fmt 0.00%
        values: D=0.0005392941377
[105] B="Average increase in income per working-age beneficiary with anemia and physically demanding jobs" | C="calc"
    D  =D94*D100*(1+D101)*(1+D102)*(1+D103)   <- as written in D105  fmt 0.0%
        values: D=0.00619275722
[106] B="Average increase in productivity per working-age beneficiary with anemia and physically demanding jobs" | C="calc"
    D  =D94*(1+D101)*(1+D102)*(1+D103)   <- as written in D106  fmt 0.0%
        values: D=0.02064252407
[107] B="Average household size" [note] | C="input" | G="2019-21 India National Family Health Survey (NFHS-5)"
    D  entered values: D=4.4
[108] B="Proportion of household income resulting from adult consuming iron-fortified foods" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.5  fmt 0%
[109] B="Multiplier for resource sharing" | C="calc"
    D  =D107*D108   <- as written in D109
        values: D=2.2
[110] B="Increase in annual ln(consumption)" | C="calc"
    D  =ln(1+(D104*D109))-ln(1)   <- as written in D110  fmt 0.000
        values: D=0.001185743831
[111] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note] | C="input" | G="GW's moral weights and discount rate"
    D  entered values: D=1.44
[112] B="Units of value per beneficiary" | C="calc"
    D  =D110*D111   <- as written in D112  fmt 0.000
        values: D=0.001707471116
[113] B="Units of value from increased physical work capacity" | C="calc"
    D  =D112*D11   <- as written in D113  fmt #,##0
        values: D=3970.863061
[114] A="Additional adjustments"
[115] A="Supplemental intervention-level adjustments"
[116] B="Risk of wastage and ineffective fortification" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.1  fmt 0%
[117] B="Cognitive benefits in adults" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.1  fmt 0%
[118] B="Benefits of other micronutrients" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.05  fmt 0%
[119] B="Medical costs averted" | C="input" | G="GW iron supplementation and fortification intervention report"
    D  entered values: D=0.05  fmt 0%
[120] A="Summary of outcomes and cost-effectiveness estimates"
[121] B="Total units of value" | C="calc"
    D  =sum(D38,D69,D90,D113)*(1+sum(D116:D119))   <- as written in D121  fmt #,##0
        values: D=42010.07866
[122] B="Units of value per dollar" | C="calc"
    D  =D121/D4   <- as written in D122  fmt #,##0.00
        values: D=0.04201007866
[123] B="Units of value per dollar, GiveDirectly" | C="input" | G="2023 GiveWell cost-effectiveness analysis – version 4 (public)"
    D  entered values: D=0.0033545  fmt 0.00000
[124] B="Cost-effectiveness, multiples of cash transfers" | C="calc"
    D  =D122/D123   <- as written in D124  fmt 0.0
        values: D=12.52349938
[125] A="Proportion of units of value from each benefit"
[126] B="Proportion of total benefits from anemia reduction" | C="calc"
    D  =D38/sum(D38,D69,D90,D113)   <- as written in D126  fmt 0%
        values: D=0.4373620139
[127] B="Proportion of total benefits from development effects" | C="calc"
    D  =D69/sum(D38,D69,D90,D113)   <- as written in D127  fmt 0%
        values: D=0.3087302589
[128] B="Proportion of total benefits from averted neonatal mortality" | C="calc"
    D  =D90/sum(D38,D69,D90,D113)   <- as written in D128  fmt 0%
        values: D=0.1499338832
[129] B="Proportion of total benefits from increased physical work capacity and income" | C="calc"
    D  =D113/sum(D38,D69,D90,D113)   <- as written in D129  fmt 0%
        values: D=0.1039738441
```
