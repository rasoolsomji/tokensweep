# Andersen Iron supplementation C

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | C="type" | D="India" | E="Bihar" | F="Uttar Pradesh" | G="Source"
[2] A="Final cost-effectiveness estimates (copied from below)"
    E:F  =E70   <- as written in E2  fmt 0.0
        values: E=13.09567621, F=12.89529421
[3] A="Costs"
[4] A="GiveWell costs"
[5] B="Grant size" | C="input" | G="Arbitrary value"
    D  entered values: D=1000000  fmt "$"#,##0
    E  =sum('Bihar and UP budget'!G3:G4)+('Bihar and UP budget'!B13*(sum('Bihar and UP budget'!G3:G4)/sum('Bihar and UP budget'!G3:G6)))   <- as written in E5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: E=4029538.978
    F  =sum('Bihar and UP budget'!G5:G6)+('Bihar and UP budget'!B13*(sum('Bihar and UP budget'!G5:G6)/sum('Bihar and UP budget'!G3:G6)))   <- as written in F5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=5024141.022
[6] A="Cost breakdown"
[7] B="Percentage of total costs covered by the grantee" [note] | C="input" | G="GW assumption"
    D:F  entered values: D=1, E=1, F=1  fmt 0%
[8] A="Cost per person covered"
[9] B="Annual cost per person consuming IFA supplements" [note] | C="input" | G="Evidence Action IFA CEA (shared Feb 2022)"
    D:F  entered values: D=0.42, E=0.81, F=0.81  fmt "$"#,##0.00
[10] A="Outputs"
[11] A="Number of individuals covered by iron fortification program"
[12] B="Number of individuals consuming IFA supplements per year" | C="calc"
    D:F  =D5/(D7*D9)   <- as written in D12  fmt #,##0
        values: D=2380952.381, E=4974739.48, F=6202643.237
[13] A="Outcomes"
[14] A="Anemia morbidity averted"
[15] B="Annual anemia years lived with disability (YLDs) per 100,000 people, <20 year-olds" | C="supp" | G="Counterfactual burden sheet"
    D  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="All causes", 'GBD 2021 estimates'!$E$4:$E="Under 20",'GBD 2021 estimates'!$F$4:$F=D$1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in D15; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=1414.424
    E:F  ='Counterfactual burden'!B74   <- as written in E15  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=1601.161582, F=1535.264053
[16] B="Risk ratio for anemia, supplementation with iron, Low et al. 2013" [note] | C="input" | G="Low et al. 2013"
    D:F  entered values: D=0.5, E=0.61, F=0.61
[17] B="Reduction in anemia prevalence" | C="calc"
    D:F  =1-D16   <- as written in D17  fmt 0%
        values: D=0.5, E=0.39, F=0.39
[18] A="Internal and external validity adjustments"
[19] B="Proportion of anemia YLDs attributed to dietary iron deficiency, <20 year-olds" | C="supp" | G="Counterfactual burden sheet"
    D  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="Dietary iron deficiency", 'GBD 2021 estimates'!$E$4:$E="Under 20",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Number")/ filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="All causes", 'GBD 2021 estimates'!$E$4:$E="Under 20",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Number")   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.6982196868
    E:F  ='Counterfactual burden'!B75/'Counterfactual burden'!B74   <- as written in E19  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.6806479628, F=0.6931166456
[20] B="Proportion of anemia YLDs attributed to dietary iron deficiency, trials included in Low et al. 2013" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  ='Iron supplementation trials'!$K$10   <- as written in D20  fmt 0%
        values: D=0.5792468138, E=0.5792468138, F=0.5792468138
[21] B="Adjustment for differences in proportion of anemia YLDs attributed to dietary iron deficiency" | C="calc"
    D:F  =D19/D20-1   <- as written in D21  fmt 0%
        values: D=0.205392365, E=0.1750568955, F=0.1965825776
[22] B="% of program beneficiaries that are children <15" | C="supp" | G=""GBD 2021 estimates" sheet"
    D:F  =(QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = '5-14 years'")+QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = 'Under 5'")) / QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = '<20 years'")   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  fmt 0%
        values: D=0.7368191069, E=0.7368191069, F=0.7368191069
[23] B="% of program beneficiaries that are adults > 15" | C="calc"
    D:F  =1-D22   <- as written in D23  fmt 0%
        values: D=0.2631808931, E=0.2631808931, F=0.2631808931
[24] B="Assumed effect of inflammation on iron absorption" [note] | C="input" | G="GW estimate"
    D:F  entered values: D=0.2, E=0.2, F=0.2  fmt 0%
[25] B="Inflammation exposure index rating (as a % of max score) in program population" [note] | C="input" | G="GW inflammation index analysis"
    D:F  entered values: D=0.2222222222, E=0.2222222222, F=0.2222222222  fmt 0%
[26] B="Inflammation exposure index rating (as a % of max score) in study population" [note] | C="input" | G="GW inflammation index analysis"
    D:F  entered values: D=0.511, E=0.511, F=0.511  fmt 0%
[27] B="Adjustment for inflammation in program compared to study population" | C="calc"
    D:F  =((D26/D25-1)*D24)   <- as written in D27  fmt 0%
        values: D=0.2599, E=0.2599, F=0.2599
[28] B="Bioavailability-adjusted iron intake (relative to trial settings)" | C="input" | G="GW bioavailability-adjusted iron absorption"
    D:F  entered values: D=-0.82, E=-0.82, F=-0.82  fmt 0%
[29] B="Assumed effect of increased iron intake on anemia prevalence" | C="input" | G="GW estimate"
    D:F  entered values: D=0.5, E=0.5, F=0.5  fmt 0%
[30] B="Adjustment for weekly iron doseage, relative to trials" | C="calc"
    D:F  =D28*D29   <- as written in D30  fmt 0%
        values: D=-0.41, E=-0.41, F=-0.41
[31] B="Internal validity adjustment" | C="input" | G="GW iron supplementation and fortification intervention report"
    D:F  entered values: D=-0.1, E=-0.1, F=-0.1  fmt 0%
[32] B="External validity adjustment" | C="calc"
    D:F  =(1+D21)*(1+D27)*(1+D30)-1   <- as written in D32  fmt 0%
        values: D=-0.103982434, E=-0.1265320323, F=-0.1105311102
[33] A="Adjusted anemia morbidity averted"
[34] B="Adjusted reduction in anemia from iron supplementation" | C="calc"
    D:F  =D17*(1+D31)*(1+D32)   <- as written in D34  fmt 0%
        values: D=0.4032079047, E=0.3065872567, F=0.3122035803
[35] B="Annual anemia YLDs (all ages) averted by iron fortification" | C="calc"
    D:F  =D15*(D12/100000)*D34   <- as written in D35  fmt #,##0
        values: D=13578.7366, E=24420.78403, F=29730.19533
[36] B="Units of value assigned to 1 YLD averted" | C="input" | G="GW moral weights and discount rate"
    D:F  entered values: D=2.3, E=2.3, F=2.3
[37] B="Units of value from anemia YLDs averted" | C="calc"
    D:F  =D35*D36   <- as written in D37  fmt #,##0
        values: D=31231.09419, E=56167.80327, F=68379.44926
[38] A="Development benefits"
[39] B="Estimate of income increase per year of iron fortification among iron-deficient population, program settings" | C="supp"
    D:F  ='Iron fortification CEA'!D54   <- as written in D39  fmt 0.00%
        values: D=0.001339285714, E=0.001339285714, F=0.001339285714
[40] B="Adjustment for higher effectiveness of iron supplementation vs. fortification" | C="calc"
    D:F  =D34/'Iron fortification CEA'!D35   <- as written in D40  fmt 0%
        values: D=1.64240251, E=1.267866547, F=1.274672406
[41] B="Estimate of income increase per year of iron supplementation among iron-deficient population, program settings" | C="calc"
    D:F  =D39*D40   <- as written in D41  fmt 0.00%
        values: D=0.002199646218, E=0.001698035554, F=0.001707150544
[42] B="Adjusted increase in ln(income) per anemia case averted among people under age 15" | C="calc"
    D:F  =ln(1+D41)-ln(1)   <- as written in D42  fmt #,##0.000
        values: D=0.002197230538, E=0.001696595522, F=0.001705695019
[43] B="Average number of years between receiving iron and the beginning of long-term benefits" [note] | C="input"
    D:F  =17-average(0,14)   <- as written in D43  fmt #,##0
        values: D=10, E=10, F=10
[44] B="Discount rate for future benefits" | C="input"
    D:F  entered values: D=0.04, E=0.04, F=0.04  fmt 0%
[45] B="Discounted increase in ln(income) per person with dietary iron deficiency among people under age 15" | C="calc"
    D:F  =D42/(1+D44)^D43   <- as written in D45  fmt #,##0.000
        values: D=0.001484370222, E=0.001146159144, F=0.001152306438
[46] B="Expected number of years the long-term benefits of iron interventions last" [note] | C="input"
    D:F  entered values: D=40, E=40, F=40  fmt #,##0
[47] B="Present value of individual lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    D:F  =pv(D44,D46,-D45,,1)   <- as written in D47  fmt #,##0.00
        values: D=0.03055499634, E=0.02359309551, F=0.0237196344
[48] B="Multiplier for resource sharing within households" [note] | C="input"
    D:F  entered values: D=2, E=2, F=2  fmt #,##0
[49] B="Present value of total lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    D:F  =D47*D48   <- as written in D49  fmt #,##0.00
        values: D=0.06110999267, E=0.04718619103, F=0.0474392688
[50] B="Proportion of children 0 to 14 with dietary iron deficiency, program settings" | C="supp"
    D:F  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="Dietary iron deficiency",'GBD 2021 estimates'!$E$4:$E="0 to 14",'GBD 2021 estimates'!$F$4:$F=D1,'GBD 2021 estimates'!$G$4:$G="Prevalence",'GBD 2021 estimates'!$H$4:$H="Rate (per 100,000)")/100000   <- Google-only formula recovered from the export wrapper, as in D50; the stored result is all the export keeps  fmt 0.0%
        values: D=0.34905005, E=0.4083608, F=0.3970374
[51] B="Proportion of population that is 0 to 14 years old, program settings" | C="feed"
    D:F  =QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = 'Under 5'")/QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")+QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = '5-14 years'")/QUERY('GBD 2021 estimates'!$Z$4:$AH$500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")   <- Google-only formula recovered from the export wrapper, as in D51; the stored result is all the export keeps  fmt 0%
        values: D=0.2704749426, E=0.2704749426, F=0.2704749426
[52] B="Number of children 0 to 14 years old consuming iron supplements per year" | C="calc"
    D:F  =D12*D50*D51   <- as written in D52  fmt #,##0
        values: D=224784.0291, E=549466.7607, F=666093.595
[53] B="Total present value of units of increase in units of annual ln(income) among people under age 15" | C="calc"
    D:F  =D49*D52   <- as written in D53  fmt #,##0
        values: D=13736.55037, E=25927.24353, F=31598.9931
[54] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="input"
    D:F  =1/ln(2)   <- as written in D54  fmt #,##0.0
        values: D=1.442695041, E=1.442695041, F=1.442695041
[55] B="Total units of value from development benefits in 0 to 14 year-olds" | C="calc"
    D:F  =D53*D54   <- as written in D55  fmt #,##0
        values: D=19817.6531, E=37405.10567, F=45587.71064
[56] A="Adjustments"
[57] A="Supplemental organization-level adjustments"
[58] B="Total downside adjustment factor" | C="input"
    E:F  entered values: E=-0.1, F=-0.1  fmt 0%
[60] A="Supplemental intervention-level adjustments"
[61] B="Benefits of increased physical work capacity and reductions in neonatal mortality" | C="input"
    D:F  entered values: D=0.02, E=0.02, F=0.02  fmt 0%
[62] B="Benefits of folic acid" | C="input"
    D:F  entered values: D=0.02, E=0.02, F=0.02  fmt 0%
[63] B="Medical costs averted" | C="input"
    D:F  entered values: D=0.05, E=0.05, F=0.05  fmt 0%
[64] A="Summary of outcomes and initial cost-effectiveness estimates"
[65] B="Total units of value" | C="calc"
    D  =sum(D37,D55)*(1+sum(D61:D63))   <- as written in D65  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=55643.13455
    E:F  =sum(E37,E55)*(1+sum(E58:E63))   <- as written in E65  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=92637.17985, F=112827.4883
[66] B="Units of value per dollar" | C="calc"
    D:F  =D65/D5   <- as written in D66  fmt #,##0.00
        values: D=0.05564313455, E=0.02298952321, F=0.02245707034
[67] B="Units of value per dollar, GiveDirectly" | C="input" | G="2023 GiveWell cost-effectiveness analysis – version 4 (public)"
    D:F  entered values: D=0.0033545, E=0.0033545, F=0.0033545  fmt 0.00000
[68] B="Cost-effectiveness, multiples of cash transfers" | C="calc"
    D:F  =D66/D67   <- as written in D68  fmt 0.0
        values: D=16.58760905, E=6.853338264, F=6.694610326
[69] A="Cost-effectiveness after leverage and funging"
[70] B="Cost-effectiveness, multiples of cash transfers, after leverage and funging" | C="calc"
    D  =D68/D69   <- as written in D70  (pattern 1 of 2 in this row)  fmt 0.0
        values: D=#DIV/0!
    E:F  ='Andersen Leverage and funging'!B65   <- as written in E70  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=13.09567621, F=12.89529421
[73] A="Proportion of units of value from each benefit"
[74] B="Proportion of total benefits from anemia reduction" | C="calc"
    D:F  =D37/sum(D37,D55)   <- as written in D74  fmt 0%
        values: D=0.6117896295, E=0.6002571033, F=0.5999925709
[75] B="Proportion of total benefits from development effects" | C="calc"
    D:F  =D55/sum(D37,D55)   <- as written in D75  fmt 0%
        values: D=0.3882103705, E=0.3997428967, F=0.4000074291
```
