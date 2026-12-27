# Effects (OLD)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
    G:P  =Results!G2   <- as written in G2
        values: G=Senegal, H=Cuba, I=Germany, J=Trinidad and Tobago, K=Japan, L=Kuwait, M=Jordan, N=Uruguay, O=Algeria, P=Costa Rica
[3] A="Reduced BMI"
[4] A="Effect size" | B="Reduction in obesity due to 20% taxes, depending on income classification. Itria et al. 2021 report 2.54 - 5.9% reduction in obesity in middle income countries, and 0.99 - 2.7% reduction in HICs. This sheet takes the lower limit of these results, but this is probably an underestimate." | C="Data input" | D="Itria et al., 2021" | E="% change in obesity incidence"
    G:P  entered values: G=0.0254, H=0.0254, I=0.0099, J=0.0099, K=0.0099, L=0.0099, M=0.0254, N=0.0099, O=0.0254, P=0.0099  fmt 0.00%
[5] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | B="12/18 studies that measure the relationship between SSB taxation and obesity do so through modelling, and the others use empirical data post-SSB tax implementation" | C="Subjective estimation"
    G:P  entered values: G=-0.1, H=-0.1, I=-0.1, J=-0.1, K=-0.1, L=-0.1, M=-0.1, N=-0.1, O=-0.1, P=-0.1  fmt 0%
[6] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | B="Rationale: the study draws data from MICs and HICs only. The effect is probably more pronounced for LMICs given that low-income households consistently reduce consumption more (than medium/high income) in response to tax: https://pubmed.ncbi.nlm.nih.gov/26738745/" | C="Subjective estimation"
    G:P  entered values: G=-0.2, H=-0.2, I=0, J=0, K=0, L=0, M=-0.2, N=0, O=-0.2, P=0  fmt 0%
[7] A="Adjusted effect size" | C="Calculation" | E="% change in obesity incidence"
    F  =AVERAGE(G7:P7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.012458
    G:P  =G4*(1+G5+G6)   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01778, H=0.01778, I=0.00891, J=0.00891, K=0.00891, L=0.00891, M=0.01778, N=0.00891, O=0.01778, P=0.00891
[8] A="Effect size for 20% tax" | B="There are reasons to believe that this effect doesn't just grow linearly, but has a non-linear discrete jump as the tax rates increase (PED is greater for higher taxes). This is a conservative extrapolation from the study's findings." | C="Calculation" | E="% change in obesity incidence"
    F  =AVERAGE(G8:P8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.024916
    G:P  =G7*2   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.03556, H=0.03556, I=0.01782, J=0.01782, K=0.01782, L=0.01782, M=0.03556, N=0.01782, O=0.03556, P=0.01782
[9] A="DALY Burden attributable to obesity" | C="Calculation"
    F  =AVERAGE(G9:P9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=163706.8455
    G:P  =G10+G13+G16   <- as written in G9  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=63188.98352, H=70376.53432, I=456612.4073, J=13912.50347, K=719409.217, L=13304.08961, M=51919.35603, N=17430.95388, O=198338.9727, P=32575.43709
[10] A="Chronic Kidney disease DALYs attributable to obesity" | C="Calculation"
    F  =AVERAGE(G10:P10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=92038.14497
    G:P  =$F$12*G11   <- as written in G10  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=32131.2222, H=44266.57884, I=238987.6038, J=10866.5172, K=408560.8151, L=5116.518, M=30718.9476, N=8788.03596, O=118091.3105, P=22853.90052
[11] A="Chronic Kidney disease total DALY count" | C="Data input" | D="GBD estimates"
    F  =AVERAGE(G11:P11)   <- as written in F11  fmt #,##0
        values: F=232419.558
    G:P  entered values: G=81139.45, H=111784.29, I=603504.05, J=27440.7, K=1031719.23, L=12920.5, M=77573.1, N=22192.01, O=298210.38, P=57711.87  fmt #,##0
[12] A="Percentage of Kidney disease that can be attributed to obesity" | C="Data input" | D="Xie et al., 2025"
    F  entered values: F=0.396  fmt 0.00%
[13] A="Musculoskeletal disease DALYs attributable to obesity" | C="Calculation"
    F  =AVERAGE(G13:P13)   <- as written in F13  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=48223.7518
    G:P  =(G15/100000)*$F$14   <- as written in G13  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=28083.664, H=17117.366, I=131331.515, J=2329.95, K=193183.921, L=7517.972, M=17769.752, N=5265.687, O=71700.328, P=7937.363
[14] A="DALYs caused by obesity through Musculoskeletal disease" | C="Data input" | D="Xie et al., 2025" | E="DALYs per 100,000 people"
    F  entered values: F=155.33  fmt #,##0
[15] A="Population" | C="Data input" | D="OWiD" | E="People"
    F  =AVERAGE(G15:P15)   <- as written in F15  fmt #,##0
        values: F=31046000
    G:P  entered values: G=18080000, H=11020000, I=84550000, J=1500000, K=124370000, L=4840000, M=11440000, N=3390000, O=46160000, P=5110000  fmt #,##0
[16] A="Neoplasms DALYs attributable to obesity" | C="Calculation"
    F  =AVERAGE(G16:P16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=23444.94872
    G:P  =$F$18*G17   <- as written in G16  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2974.097322, H=8992.589478, I=86293.28853, J=716.036274, K=117664.4809, L=669.599614, M=3430.656432, N=3377.230918, O=8547.334188, P=1784.173566
[17] A="Neoplasms total DALY count" | C="Data input" | D="GBD estimates"
    F  =AVERAGE(G17:P17)   <- as written in F17  fmt #,##0
        values: F=677599.674
    G:P  entered values: G=85956.57, H=259901.43, I=2494025.68, J=20694.69, K=3400707.54, L=19352.59, M=99151.92, N=97607.83, O=247032.78, P=51565.71  fmt #,##0
[18] A="Percentage of Neoplasms that can be attribute to Obesity" | C="Data input" | D="Xie et al., 2025"
    F  entered values: F=0.0346  fmt 0.00%
[19] A="DALYs averted due to SSB taxation through reduced Obesity" | C="Calculation"
    F  =AVERAGE(G19:P19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=3598.15949
    G:P  =G9*G8   <- as written in G19  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2247.000254, H=2502.58956, I=8136.833099, J=247.9208119, K=12819.87225, L=237.0788769, M=1846.2523, N=310.6195981, O=7052.933868, P=580.4942889
[21] A="Reduced CVDs"
[22] A="Population attributable fraction of cardiovascular disease attributable to SSBs" | C="Data input" | D="Lara-Castor et al. (2025)" | E="% of all CVD cases"
    F  entered values: F=0.031  fmt 0.00%
[23] A="Reduced SSB consumption due to 20% tax" | C="Calculation" | E="% reduction in consumption"
    F  =AVERAGE(G23:P23)   <- as written in F23  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.1080873238
    G:P  =Reach!G20   <- as written in G23  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.1025757889, H=-0.09913107953, I=-0.1266887542, J=-0.09683460665, K=-0.1335781728, L=-0.1071687346, M=-0.100279316, N=-0.08420400578, O=-0.1094652075, P=-0.1209475719
[24] A="Reduction in population attributable fraction due to reduced SSB consumption" | C="Calculation"
    F  =AVERAGE(G24:P24)   <- as written in F24  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=-0.003350707037
    G:P  =$F$22*G23   <- as written in G24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=-0.003179849455, H=-0.003073063466, I=-0.003927351379, J=-0.003001872806, K=-0.004140923357, L=-0.003322230774, M=-0.003108658795, N=-0.002610324179, O=-0.003393421433, P=-0.00374937473
[25] A="Total DALYs lost due to CVDs in 2023" [note] | C="Data input" | D="GBD estimates" | E="DALYs"
    F  =AVERAGE(G25:P25)   <- as written in F25  fmt #,##0
        values: F=1714903.791
    G:P  entered values: G=577505.68, H=767356.57, I=5703830.42, J=99164.13, K=6506976.49, L=127799.54, M=398778.82, N=176335.76, O=2631744.05, P=159546.45  fmt #,##0
[26] A="DALYs averted due to SSB taxation through reduced CVDs" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G26:P26)   <- as written in F26  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=6549.138831
    G:P  =ABS(G24*G25)   <- as written in G26  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=1836.381122, H=2358.13544, I=22400.94626, J=297.6781052, K=26944.89093, L=424.5795646, M=1239.667286, N=460.293498, O=8930.616665, P=598.1994279
[28] A="Reduced Type 2 Diabetes (T2D)"
[29] A="Effect size [Reduced diabetes incidence due to SSB tax given 20% reduction in consumption]" | B="We didn't find a study that reported empirical differences in T2D rates post-tax. This study models this using vital statistics from Mexico and an established modelling method. Table 2 shows this reduction in incident cases based on a 39% calorie substitution. We have no way to model this for varying levels, and this might vary substantially for other countries based on their food ecosystem." | C="Data input" | D="Sánchez-Romero et al., 2016" | E="% reduction in incidence"
    F  entered values: F=0.095  fmt 0.00%
[30] A="Expected effect size given expected SSB consumption reduction due to 20% tax rate" | C="Calculation"
    F  =AVERAGE(G30:P30)   <- as written in F30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.0513414788
    G:P  =ABS(($F$29/20%)*Reach!G20)   <- as written in G30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.04872349971, H=0.04708726278, I=0.06017715822, J=0.04599643816, K=0.06344963208, L=0.05090514895, M=0.04763267509, N=0.03999690275, O=0.05199597357, P=0.05745009667
[31] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Subjective estimation"
    F  entered values: F=-0.4  fmt 0%
[32] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Subjective estimation"
    F  =(1+F33)*(1+F34)-1   <- as written in F32  fmt 0%
        values: F=-0.06941176471
[33] A="Adjusting for all ages" | B="The study only accounts for subjects aged 35 and above. This adjustment tries to adjust for that." | C="Data input" | D="Aguilar-Salinas et al., 2003" | E="% of diabetic patients below the age of 40"
    F  entered values: F=0.13  fmt 0%
[34] A="Adjusting for Mexico's high diabetes rate" | B="This adjusts for the fact that Mexico has one of the highest baseline diabetes rates. Effects in other countries will likely be smaller." | C="Calculation"
    F  =(F35-F36)/F36   <- as written in F34  fmt 0%
        values: F=-0.1764705882
[35] A="Global prevalence of T2D amongst adults (2022)" | C="Data input" | D="WHO"
    F  entered values: F=0.14  fmt 0%
[36] A="Mexico prevalence of T2D amongst adults (2021)" | C="Data input" | D="International Diabetes Federation"
    F  entered values: F=0.17  fmt 0%
[37] A="Adjusted effect size" | C="Calculation"
    F  =AVERAGE(G37:P37)   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.02866666569
    G:P  =G30*(1+$F$32)*(1+$F$31)   <- as written in G37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.02720490937, H=0.02629131166, I=0.03360009329, J=0.02568224653, K=0.03542728869, L=0.02842303964, M=0.02659584423, N=0.02233238829, O=0.02903210477, P=0.03207743045
[38] A="T2D DALYs lost in 2023" | C="Data input" | D="GBD estimates" | E="DALYs"
    F  =AVERAGE(G38:P38)   <- as written in F38  fmt #,##0
        values: F=339004.538
    G:P  entered values: G=124510.19, H=126568.19, I=821970.37, J=72793.68, K=1372511.66, L=81218.81, M=148523.06, N=30229.14, O=539241.66, P=72478.62  fmt #,##0
[39] A="DALYs averted due to SSB taxation through reduced T2D" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G39:P39)   <- as written in F39  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=10974.10041
    G:P  =G38*G37   <- as written in G39  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=3387.288434, H=3327.64373, I=27618.28111, J=1869.505236, K=48624.36681, L=2308.485456, M=3950.096169, N=675.088892, O=15655.32037, P=2324.927892
[41] A="Reduced oral caries"
[42] A="Effect size [Reduced tooth caries due to a 4g reduction in sugar consumption in 10 years]" | C="Data input" | D="Hajishafiee et al. (2023)" | E="% reduction"
    F  entered values: F=0.028  fmt 0.00%
[43] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Subjective estimation"
    F  entered values: F=0  fmt 0.00%
[44] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Calculation"
    F  =(1+F45)   <- as written in F44  fmt 0%
        values: F=8.75
[45] A="Adjusting for the average sugar content (in g) in average SSB" | C="Calculation"
    F  =F46/4-1   <- as written in F45  fmt #,##0
        values: F=7.75
[46] A="Average sugar content in an SSB" | C="Data input" | D="Malik et. al, 2011" | E="Grams"
    F  entered values: F=35  fmt #,##0
[47] A="Adjusted effect size" | B="=Effect size * (1+Internal validity adjustment) * (1+External validity adjustment)" | C="Calculation"
    F  =F42*(1+F43)*(F44)   <- as written in F47  fmt 0.0%
        values: F=0.245
[48] A="Reduced SSB consumption due to 20% tax" | C="Data input" | E="Reduction of consumption"
    F  =AVERAGE(G48:P48)   <- as written in F48  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.1080873238
    G:P  =Reach!G20   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.1025757889, H=-0.09913107953, I=-0.1266887542, J=-0.09683460665, K=-0.1335781728, L=-0.1071687346, M=-0.100279316, N=-0.08420400578, O=-0.1094652075, P=-0.1209475719
[49] A="Reduction in tooth caries in a year" | C="Calculation"
    F:P  =$F$47*F48   <- as written in F49  fmt 0.00%
        values: F=-0.02648139433, G=-0.02513106827, H=-0.02428711449, I=-0.03103874477, J=-0.02372447863, K=-0.03272665234, L=-0.02625633998, M=-0.02456843241, N=-0.02062998142, O=-0.02681897584, P=-0.02963215513
[50] A="DALY burden for caries in deciduous teeth" | C="Data input" | D="GBD Estimate" | E="DALYs"
    F  =AVERAGE(G50:P50)   <- as written in F50  fmt #,##0
        values: F=468.93
    G:P  entered values: G=708.59, H=170.14, I=756.15, J=21.3, K=1232.28, L=79.17, M=353.93, N=64.73, O=1212.02, P=90.99  fmt #,##0
[51] A="DALY burden for caries in permanent teeth" | C="Data input" | D="GBD Estimate" | E="DALYs"
    F  =AVERAGE(G51:P51)   <- as written in F51  fmt #,##0
        values: F=7376.804
    G:P  entered values: G=4035.97, H=4287.18, I=24711.54, J=398.15, K=14842.58, L=1705.9, M=4767.88, N=1474.34, O=15645.08, P=1899.42  fmt #,##0
[52] A="Total DALY burden for caries" | C="Calculation" | E="DALYs"
    F:P  =F50+F51   <- as written in F52  fmt #,##0
        values: F=7845.734, G=4744.56, H=4457.32, I=25467.69, J=419.45, K=16074.86, L=1785.07, M=5121.81, N=1539.07, O=16857.1, P=1990.41
[53] A="DALYs averted due to SSB taxation through reduced oral caries" | C="Calculation" | E="DALYs"
    F  =ABS(F52*$F$49)   <- as written in F53  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=207.7659758
    G:P  =ABS(G52*G49)   <- as written in G53  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=119.2358613, H=108.2554411, I=790.4851297, J=9.951232561, K=526.0763546, L=46.86940482, M=125.8348428, N=31.7509855, O=452.0901577, P=58.98013788
[56] A="Timing of effect"
[57] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | B="Default of 30 years" | C="Subjective estimation" | E="Years"
    F  entered values: F=30
[58] A="Delay on impact starting from intervention date for Obesity, CVDs, and Oral Caries" | B="Based on CEARCH's analysis, it would take 2.5-3 years for the tax to get instituted. We expect the results for obesity, CVDs, and oral caries to start showing up immediately (year 4 onwards), and for diabetes 3 years after (so year 7 onwards)" | C="Data input" | D="Section 4.7, CEARCH's report on diabetes"
    F  entered values: F=4
[59] A="Delay on impact starting from intervention date for Type 2 Diabetes" | B="Based on CEARCH's analysis, it would take 2.5-3 years for the tax to get instituted. We expect the results for obesity, CVDs, and oral caries to start showing up immediately (year 4 onwards), and for diabetes 3 years after (so year 7 onwards)" | C="Data input" | D="Section 4.7, CEARCH's report on diabetes"
    F  entered values: F=7
[60] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through Obesity, per Country"   <- as written in A60  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G60:P60)   <- as written in F60  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=88339.74079
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$57,-G19)*((1-'Assumptions & Guidance'!$B$10)^F58)   <- as written in G60  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=52321.02303, H=61653.12215, I=200456.828, J=6107.710326, K=315826.9187, L=5840.611337, M=45483.77425, N=7652.340731, O=173754.1785, P=14300.9009
    B,D  EMPTY (no value, no formula)
[61] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through CVDs, per Country"   <- as written in A61  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G61:P61)   <- as written in F61  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=161094.7432
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$57,-G26)*((1-'Assumptions & Guidance'!$B$10)^F58)   <- as written in G61  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=42759.82559, H=58094.38937, I=551863.6768, J=7333.517598, K=663807.0734, L=10459.82776, M=30540.10927, N=11339.6666, O=220012.2661, P=14737.07994
    B,D  EMPTY (no value, no formula)
[62] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through Oral caries, per Country"   <- as written in A62  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G62:P62)   <- as written in F62  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=5575.04429
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$57,-G53)*((1-'Assumptions & Guidance'!$B$10)^F58)   <- as written in G62  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=2776.386978, H=2666.951881, I=19474.17868, J=245.1558843, K=12960.27533, L=1154.662029, M=3100.033285, N=782.2087243, O=11137.57132, P=1453.018786
    B,D  EMPTY (no value, no formula)
[63] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through Diabetes, per Country"   <- as written in A63  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G63:P63)   <- as written in F63  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=269570.7444
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$57,-G39)*((1-'Assumptions & Guidance'!$B$10)^F59)   <- as written in G63  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=75605.95957, H=81978.93439, I=680396.5324, J=46056.62729, K=1197896.8, L=56871.22573, M=97313.50496, N=16631.30806, O=385680.2547, P=57276.29716
    B,D  EMPTY (no value, no formula)
[64] B="If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted), per Country"   <- as written in A64  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G64:P64)   <- as written in F64  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=524580.2728
    G:P  =SUM(G60:G63)   <- as written in G64  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=173463.1952, H=204393.3978, I=1452191.216, J=59743.0111, K=2190491.068, L=74326.32686, M=176437.4218, N=36405.52412, O=790584.2707, P=87767.29678
    D  EMPTY (no value, no formula)
[66] A="Costs/Disbenefits to beneficiaries"
[67] A="Substitution to Artificially Sweetened Beverages"
[68] A="Cross price elasticity between SSB prices and diet sodas" | C="Data input" | D="Briggs et al., 2013a"
    F  entered values: F=0.1
[69] A="Increase in SSB price due to 20% tax" | C="Calculation" | D="Andreyeva et al., 2022"
    F  =Reach!F3*Reach!F4   <- as written in F69  fmt 0%
        values: F=0.164
[70] A="Total increase in ASB demand due to 20% SSB tax" | B="Note that if taxation, FOPL, or mass-media campaigns lead to product reformulations, this would be much higher." | C="Calculation"
    F  =F68*F69   <- as written in F70  fmt 0.00%
        values: F=0.0164
[71] A="Proportion of consumers who drink ASBs" | B="High-income countries do seem to consume the most ASBs. We assume this figure to roughly represent the high-income countries in our sample." | C="Calculation" | D="Shaukat Ali et al., 2025"
    F  entered values: F=0.241  fmt 0%
[72] A="Internal validity adjustement" | B="VC: Maybe this adjustment should be negative as although this specific study found significant results, basically all the other studies on substitution effects found insignificant results. See Section 3.3.2." | C="Subjective estimation" | D="Social Desirability bias leading to possible underreporting of ASB consumption"
    F  entered values: F=0.05  fmt 0%
[73] A="External validity adjustment" | B="Very uncertain guess, based on the premise that the consumption of ASBs is lower in LMICs than HICs. The study only includes one study from a non-high income country. There is some evidence that the non-calorific sweetener market is currently concentrated within HICs: https://www.futuremarketinsights.com/reports/low-and-no-calorie-soda-market" | C="Subjective estimation"
    F  =AVERAGE(G73:P73)   <- as written in F73  fmt 0%
        values: F=-0.08
    G:P  entered values: G=-0.2, H=-0.2, I=0, J=0, K=0, L=0, M=-0.2, N=0, O=-0.2, P=0  fmt 0%
[74] A="Adjusted proportion of ASB consumers" | C="Calculation"
    F  =AVERAGE(G74:P74)   <- as written in F74  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.23377
    G:P  =$F$71*(1+$F$72+G73)   <- as written in G74  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.20485, H=0.20485, I=0.25305, J=0.25305, K=0.25305, L=0.25305, M=0.20485, N=0.25305, O=0.20485, P=0.25305
[75] A="Risk Ratio (RR) of ASB consumption for obesity" | C="Data input" | D="Diaz et al., 2023"
    F  entered values: F=1.55
[76] A="Population attributable fraction for obesity" | B="This PAF may be an overestimate, but we don't have better estimates for the proportion of ASB consumers or the risk ratio." | C="Calculation"
    F  =AVERAGE(G76:P76)   <- as written in F76  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.1138077688
    G:P  =(G74*($F$75-1))/(G74*($F$75-1) + 1)   <- as written in G76  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1012589116, H=0.1012589116, I=0.1221736735, J=0.1221736735, K=0.1221736735, L=0.1221736735, M=0.1012589116, N=0.1221736735, O=0.1012589116, P=0.1221736735
[77] A="Total DALYs lost in 2023" | C="Calculation"
    F  =AVERAGE(G76:P77)   <- as written in F77  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=81853.47965
    G:P  =G9   <- as written in G77  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=63188.98352, H=70376.53432, I=456612.4073, J=13912.50347, K=719409.217, L=13304.08961, M=51919.35603, N=17430.95388, O=198338.9727, P=32575.43709
[78] A="DALYs lost due to increased consumption of ASBs through obesity" | C="Calculation"
    F  =AVERAGE(G78:P78)   <- as written in F78  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=649.0461755
    G:P  =G77*$F$70*G74   <- as written in G78  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=212.2859177, H=236.4327821, I=1894.950623, J=57.73716767, K=2985.562639, L=55.21223798, M=174.4251534, N=72.33880721, O=666.3277122, P=135.1887154
[79] A="Risk Ratio (RR) of ASB consumption for diabetes" | C="Data input" | D="Diaz et al., 2023"
    F  entered values: F=1.39
[80] A="Population attributable fraction for diabetes" | C="Calculation"
    F  =AVERAGE(G80:P80)   <- as written in F80  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.08348726211
    G:P  =(G74*($F$79-1))/(G74*($F$79-1) + 1)   <- as written in G80  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07398104347, H=0.07398104347, I=0.0898247412, J=0.0898247412, K=0.0898247412, L=0.0898247412, M=0.07398104347, N=0.0898247412, O=0.07398104347, P=0.0898247412
[81] A="T2D DALYs lost in 2023" | C="Data input" | D="GBD estimates" | E="DALYs"
    F  =AVERAGE(G81:P81)   <- as written in F81  fmt #,##0
        values: F=339004.538
    G:P  entered values: G=124510.19, H=126568.19, I=821970.37, J=72793.68, K=1372511.66, L=81218.81, M=148523.06, N=30229.14, O=539241.66, P=72478.62  fmt #,##0
[82] A="DALYs lost due to increased consumption of ASBs through T2D" | B="The PAF increases by the same % as the increase in demand. This is the DALYs lost due to this increased PAF." | C="Calculation" | E="DALYs"
    F  =AVERAGE(G82:P82)   <- as written in F82  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1332.661943
    G:P  =$F$70*G81*G74   <- as written in G82  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=418.2969637, H=425.210897, I=3411.193475, J=302.0952279, K=5695.950839, L=337.0596859, M=498.969161, N=125.4515356, O=1811.603926, P=300.7877226
[83] A="Risk Ratio (RR) of ASB consumption for CVDs" | C="Data input" | D="Diaz et al., 2023"
    F  entered values: F=1.23
[84] A="Population attributable fraction for CVDs" | C="Calculation"
    F  =(F$74*(F83-1))/(F$74*(F83-1) + 1)   <- as written in F84  fmt 0%
        values: F=0.05102370344
[85] A="Total DALYs lost due to CVDs in 2023" | C="Data input" | D="GBD estimates" | E="DALYs"
    F  =AVERAGE(G85:P85)   <- as written in F85  fmt #,##0
        values: F=1714903.791
    G:P  entered values: G=577505.68, H=767356.57, I=5703830.42, J=99164.13, K=6506976.49, L=127799.54, M=398778.82, N=176335.76, O=2631744.05, P=159546.45  fmt #,##0
[86] A="DALYs lost due to increased consumption of ASBs through CVDs" | B="The PAF increases by the same % as the increase in demand. This is the DALYs lost due to this increased PAF." | C="Calculation" | E="DALYs"
    F  =AVERAGE(G86:P86)   <- as written in F86  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=6771.019588
    G:P  =$F$70*G85*G74   <- as written in G86  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=1940.153432, H=2577.965091, I=23671.01032, J=411.5331228, K=27004.08257, L=530.370647, M=1339.713397, N=731.7969307, O=8841.449406, P=662.1209584
[87] C="Calculation"
    A  ="Health disbenefits per year through ASBs"   <- as written in A87  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per year through ASBs
    F  =AVERAGE(G87:P87)   <- as written in F87  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=8752.727707
    G:P  =G78+G82+G86   <- as written in G87  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=2570.736314, H=3239.60877, I=28977.15442, J=771.3655183, K=35685.59605, L=922.6425708, M=2013.107711, N=929.5872735, O=11319.38104, P=1098.097396
    B,D:E  EMPTY (no value, no formula)
[88] A="Non-ASB substitution (alcohol, sweetened coffee, yoghurt, other sugary products)" | C="Subjective estimation"
    F  entered values: F=0.5  fmt 0%
[89] C="Calculation"
    A  ="Health disbenefits per year (adjusted for other substitution)"   <- as written in A89  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per year (adjusted fo…
    F  =AVERAGE(G89:P89)   <- as written in F89  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=13129.09156
    G:P  =G87*(1+$F$88)   <- as written in G89  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=3856.10447, H=4859.413155, I=43465.73163, J=1157.048277, K=53528.39408, L=1383.963856, M=3019.661567, N=1394.38091, O=16979.07157, P=1647.146095
    B,D:E  EMPTY (no value, no formula)
[91] A="Total impact"
[92] A="Total net DALYs" | B="= Sum off all Benefits - Disbenefits" | C="Calculation"
    E  ='Assumptions & Guidance'!B7   <- as written in E92  (pattern 1 of 3 in this row)
        values: E=DALY
    F  =AVERAGE(G92:P92)   <- as written in F92  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=511451.1812
    G:P  =G64-G89   <- as written in G92  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=169607.0907, H=199533.9846, I=1408725.484, J=58585.96282, K=2136962.674, L=72942.363, M=173417.7602, N=35011.14321, O=773605.1991, P=86120.15069
```
