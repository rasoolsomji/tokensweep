# END Fund

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - END Fund" | B="Ethiopia" | C="Angola" | D="DRC" | E="Rwanda" | F="Zimbabwe"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:F  entered values: B=0.358531325, C=0.2622970794, D=0.2040497283, E=0.08963865898, F=0.08548320821  fmt 0%
[8] A="Percentage of total costs covered by The END Fund" [note]
    B:F  entered values: B=0.3329512957, C=0.3329512957, D=0.3329512957, E=0.3329512957, F=0.3329512957  fmt 0%
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:F  entered values: B=0.241700568, C=0.241700568, D=0.241700568, E=0.241700568, F=0.241700568  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[11] A="Percentage of total costs covered by domestic governments (government in-kind costs)" [note]
    B:F  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3  fmt 0%
[12] A="Percentage of total costs covered by drug donations" [note]
    B:F  entered values: B=0.1253481362, C=0.1253481362, D=0.1253481362, E=0.1253481362, F=0.1253481362  fmt 0%
[14] A="Number of children dewormed per year with hypothetical donation (The END Fund)"
[16] A="Donation to The END Fund (arbitrary size)" [note]
    B:F  =100000*B7   <- as written in B16  fmt "$"#,##0
        values: B=35853.1325, C=26229.70794, D=20404.97283, E=8963.865898, F=8548.320821
[17] A="Total spending by all contributors" [note]
    B:F  =B16/B8   <- as written in B17  fmt "$"#,##0
        values: B=107682.8142, C=78779.41393, D=61285.1582, E=26922.45386, F=25674.38821
[18] A="Proportion of deworming going to children — END Fund" [note]
    B:F  ='SCI Foundation'!$B$17   <- as written in B18  fmt 0%
        values: B=0.7862707986, C=0.7862707986, D=0.7862707986, E=0.7862707986, F=0.7862707986
[19] A="Worm burden adjustment — END Fund" [note]
    B:F  entered values: B=0.02131515745, C=0.178456373, D=0.07502395246, E=0.05670895852, F=0.1008622936  fmt 0.0%
[20] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:F  ='Deworm the World'!$B$25   <- as written in B20  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943
[21] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — END Fund"
    B:F  =B19*B18*B20   <- as written in B21  fmt #,##0.00000
        values: B=0.003841101443, C=0.03215875995, D=0.01351970365, E=0.01021924717, F=0.01817590616
[22] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:F  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A22,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B22  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041
[23] A="Units of value from each year of deworming — END Fund"
    B:F  =(B21*B22)   <- as written in B23  fmt #,##0.0000
        values: B=0.005541538004, C=0.0463952835, D=0.01950480941, E=0.01474325721, F=0.02622228968
[24] A="Cost per person dewormed (per year) — END Fund" [note]
    B:F  entered values: B=0.805121139, C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139  fmt "$"#,##0.00
[25] A="Total number of children dewormed (per year) — END Fund"
    B:F  =B17/B24   <- as written in B25  fmt #,##0
        values: B=133747.3443, C=97847.90153, D=76119.17665, E=33439.01006, F=31888.85121
[27] A="Initial results"
[29] A="Total units of value generated"
    B:F  =B23*B25   <- as written in B29  fmt #,##0
        values: B=741.1659912, C=4539.681132, D=1484.690033, E=492.9999261, F=836.1986939
[30] A="Units of value generated per dollar spent"
    B:F  =B29/B17   <- as written in B30  fmt #,##0.00
        values: B=0.006882862386, C=0.05762522092, D=0.02422593131, E=0.0183118496, F=0.03256937174
[32] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:F  =B30/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B32  fmt #,##0.0
        values: B=2.000923979, C=16.75228704, D=7.042745324, E=5.323456568, F=9.468275443
[34] A="Intuition check"
[36] A="Aggregate adjustment to Miguel and Kremer development effect — END Fund"
    B:F  =product('Deworm the World'!$B$11:$B$12,B19)   <- as written in B36  fmt 0.00%
        values: B=0.002493873422, C=0.02087939564, D=0.008777802437, E=0.006634948147, F=0.01180088835
[38] A="Downside adjustments — END Fund" [note]
[40] A="Risk of wastage"
[41] A="Double treatment" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[42] A="Ineffective goods" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[43] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[44] A="Total adjustment for risk of wastage"
    B:F  =SUM(B41:B43)   <- as written in B44  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[46] A="Quality of monitoring and evaluation"
[47] A="Misappropriation without monitoring results" [note]
    B:F  entered values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07  fmt 0%
[48] A="False monitoring results" [note]
    B:F  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1  fmt 0%
[49] A="Total adjustment for quality of monitoring and evaluation"
    B:F  =sum(B46:B48)   <- as written in B49  fmt 0%
        values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17
[51] A="Confidence in funds being used for intended purpose"
[52] A="Change of priorities" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[53] A="Non-funding bottlenecks" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[54] A="Within-org fungibility" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[55] A="Total adjustment for confidence in funds being used for intended purpose"
    B:F  =sum(B52:B54)   <- as written in B55  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[57] A="Total downside adjustment factor"
    B:F  =1-sum(B44,B49,B55)   <- as written in B57  fmt 0%
        values: B=0.83, C=0.83, D=0.83, E=0.83, F=0.83
[59] A="Results after downside adjustments"
[61] A="Total units of value generated"
    B:F  =B29*B57   <- as written in B61  fmt #,##0
        values: B=615.1677727, C=3767.935339, D=1232.292728, E=409.1899387, F=694.0449159
[62] A="Units of value per dollar spent"
    B:F  =B61/B17   <- as written in B62  fmt #,##0.00
        values: B=0.00571277578, C=0.04782893337, D=0.02010752299, E=0.01519883517, F=0.02703257855
[63] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:F  =B62/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B63  fmt #,##0.0
        values: B=1.660766903, C=13.90439824, D=5.845478619, E=4.418468951, F=7.858668618
[65] A="Adjustments for effects excluded from our core model — Deworming"
[66] A="Effects included in our core model (above)"
[67]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A67; the stored result is all the export keeps
        values: A=Developmental effects
[69] A="Adjustments for excluded effects"
[70]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A70; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:F  =iferror(if(isblank($A70),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A70)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B70  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008
[71] A="HIV reduction"
    B:F  =iferror(if(isblank($A71),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A71)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B71  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06
[72] A="Possible increases in diseases of affluence (harms of deworming)"
    B:F  =iferror(if(isblank($A72),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A72)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B72  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025
[73] A="Averted mortality"
    B:F  =iferror(if(isblank($A73),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A73)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B73  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035
[74] A="Short-term anemia effects"
    B:F  =iferror(if(isblank($A74),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A74)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09
[75] A="Investment of income increases"
    B:F  =iferror(if(isblank($A75),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A75)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1
[76] A="Non-income long-run benefits of deworming"
    B:F  =iferror(if(isblank($A76),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A76)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04
[77] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B:F  =iferror(if(isblank($A77),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A77)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  fmt 0%
        values: B=0.14, C=0.14, D=0.14, E=0.14, F=0.14
[78] A="Drug resistance"
    B:F  =iferror(if(isblank($A78),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A78)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04
[79] A="Unprogrammed deworming"
    B:F  =iferror(if(isblank($A79),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A79)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14
[80] A="Marginal funding goes to lower priority areas"
    B:F  =iferror(if(isblank($A80),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A80)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025
[81] A="General equilibrium effects"
    B:F  =iferror(if(isblank($A81),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A81)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03
[82]
    B:F  =iferror(if(isblank($A82),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A82)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B82  fmt 0%
        values: B=, C=, D=, E=, F=
[83] A="Total adjustment factor for excluded effects"
    B:F  =1+sum(B69:B82)   <- as written in B83  fmt 0%
        values: B=1.213, C=1.213, D=1.213, E=1.213, F=1.213
[85] A="Results after adjustments for excluded effects"
[87] A="Total units of value generated"
    B:F  =B61*B83   <- as written in B87  fmt #,##0
        values: B=746.1985083, C=4570.505566, D=1494.771079, E=496.3473956, F=841.876483
[88] A="Units of value per dollar spent"
    B:F  =B87/B17   <- as written in B88  fmt #,##0.00
        values: B=0.006929597021, C=0.05801649617, D=0.02439042539, E=0.01843618706, F=0.03279051778
[89] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:F  =B88/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B89  fmt #,##0.0
        values: B=2.014510253, C=16.86603507, D=7.090565564, E=5.359602838, F=9.532565033
[91] A="Leverage/Funging adjustment" [note]
[93] A="Cost per treatment breakdown:" [note]
[94] A="The END Fund"
    B:F  =B8*B$24   <- as written in B94  fmt "$"#,##0.00
        values: B=0.2680661265, C=0.2680661265, D=0.2680661265, E=0.2680661265, F=0.2680661265
[95] A="Other philanthropic actors"
    B:F  =B9*B$24   <- as written in B95  fmt "$"#,##0.00
        values: B=0.1945982366, C=0.1945982366, D=0.1945982366, E=0.1945982366, F=0.1945982366
[96] A="Government financial costs"
    B:F  =B10*B$24   <- as written in B96  fmt "$"#,##0.00
        values: B=0, C=0, D=0, E=0, F=0
[97] A="Government in-kind costs"
    B:F  =B11*B$24   <- as written in B97  fmt "$"#,##0.00
        values: B=0.2415363417, C=0.2415363417, D=0.2415363417, E=0.2415363417, F=0.2415363417
[98] A="Donated drug costs"
    B:F  =B12*B$24   <- as written in B98  fmt "$"#,##0.00
        values: B=0.1009204342, C=0.1009204342, D=0.1009204342, E=0.1009204342, F=0.1009204342
[99] A="Total costs"
    B:F  =sum(B94:B98)   <- as written in B99  fmt "$"#,##0.00
        values: B=0.805121139, C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139
[100] A="CHECKSUM"
    B:F  =(B99-B24)/B99   <- as written in B100  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0
[102] A="Total expenditure attributable to different actors:"
[103] A="The END Fund"
    B:F  =B16   <- as written in B103  fmt "$"#,##0
        values: B=35853.1325, C=26229.70794, D=20404.97283, E=8963.865898, F=8548.320821
[104] A="Other philanthropic actors"
    B:F  =B9*B17   <- as written in B104  fmt "$"#,##0
        values: B=26026.99735, C=19041.0291, D=14812.65755, E=6507.172392, F=6205.514214
[105] A="Government financial costs"
    B:F  =(B96/B94)*B103   <- as written in B105  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0
[106] A="Government in-kind costs"
    B:F  =(B97/B94)*B103   <- as written in B106  fmt "$"#,##0
        values: B=32304.84425, C=23633.82418, D=18385.54746, E=8076.736159, F=7702.316463
[107] A="Donated drug costs"
    B:F  =(B98/B94)*B103   <- as written in B107  fmt "$"#,##0
        values: B=13497.84006, C=9874.852708, D=7681.980358, E=3374.679414, F=3218.23671
[108] A="Total expenditure"
    B:F  =sum(B103:B107)   <- as written in B108  fmt "$"#,##0
        values: B=107682.8142, C=78779.41393, D=61285.1582, E=26922.45386, F=25674.38821
[110] A="Upstream / downstream expenditure"
[111] A="Expenditure causally upstream of our donation" [note]
    B:F  =sum(B103:B105)   <- as written in B111  fmt "$"#,##0
        values: B=61880.12985, C=45270.73704, D=35217.63038, E=15471.03829, F=14753.83504
[112] A="Expenditure causally downstream of our donation" [note]
    B:F  =B106+B107   <- as written in B112  fmt "$"#,##0
        values: B=45802.6843, C=33508.67689, D=26067.52782, E=11451.41557, F=10920.55317
[114] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[115] A="Domestic government financial costs"
    B:F  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B115  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606
[116] A="Domestic government in-kind costs"
    B:F  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B116  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606
[117] A="Donated drug costs"
    B:F  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in B117  fmt 0.000
        values: B=0.005443126011, C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011
[119] A="Probability of scenarios in absence of philanthropic spending"
[120] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:F  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2  fmt 0%
[121] A="Scenario 3: Government financial costs would stay the same" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[122] A="Scenario 4: Distributions would go unfunded" [note]
    B:F  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8  fmt 0%
[124] A="What fraction of the program would still happen?"
[125] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =1   <- as written in B125  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1
[126] A="Scenario 3: Government financial costs would stay the same"
    B:F  =B105/B111   <- as written in B126  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[127] A="Scenario 4: Distributions would go unfunded"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[129] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[130] A="Scenario 1: Government costs would replace philanthropic costs"
[131] A="Government financial"
    B:F  =sum(B103:B104)   <- as written in B131  fmt "$"#,##0
        values: B=61880.12985, C=45270.73704, D=35217.63038, E=15471.03829, F=14753.83504
[132] A="Government in-kind"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[133] A="Donated drugs"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[135] A="Scenario 3: Government financial costs would stay the same"
[136] A="Government financial"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[137] A="Government in-kind" [note]
    B:F  =(B106-B126*B106)*-1   <- as written in B137  fmt "$"#,##0
        values: B=-32304.84425, C=-23633.82418, D=-18385.54746, E=-8076.736159, F=-7702.316463
[138] A="Donated drugs" [note]
    B:F  =(B107-B107*B126)*-1   <- as written in B138  fmt "$"#,##0
        values: B=-13497.84006, C=-9874.852708, D=-7681.980358, E=-3374.679414, F=-3218.23671
[140] A="Scenario 4: Distributions would go unfunded"
[141] A="Government financial"
    B:F  =-B105   <- as written in B141  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0
[142] A="Government in-kind" [note]
    B:F  =-B106   <- as written in B142  fmt "$"#,##0
        values: B=-32304.84425, C=-23633.82418, D=-18385.54746, E=-8076.736159, F=-7702.316463
[143] A="Donated drugs" [note]
    B:F  =-B107   <- as written in B143  fmt "$"#,##0
        values: B=-13497.84006, C=-9874.852708, D=-7681.980358, E=-3374.679414, F=-3218.23671
[145] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[146] A="Scenario 1: Government costs would replace philanthropic costs"
[147] A="Government financial"
    B  =B131*B$30   <- as written in B147  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=425.9124182
    C:F  =C131*C30   <- as written in C147  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2608.736223, D=853.1798947, E=283.3033264, F=480.5231379
[148] A="Government in-kind"
    B:F  =B132*B$30   <- as written in B148  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[149] A="Donated drugs"
    B:F  =B133*B$30   <- as written in B149  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[151] A="Scenario 3: Government financial costs would stay the same"
[152] A="Government financial"
    B:F  =B136*B$30   <- as written in B152  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[153] A="Government in-kind"
    B:F  =B137*B$30   <- as written in B153  fmt #,##0
        values: B=-222.3497974, C=-1361.904339, D=-445.40701, E=-147.8999778, F=-250.8596082
[154] A="Donated drugs"
    B:F  =B138*B$30   <- as written in B154  fmt #,##0
        values: B=-92.90377562, C=-569.0405688, D=-186.1031285, E=-61.79662189, F=-104.8159478
[156] A="Scenario 4: Distributions would go unfunded"
[157] A="Government financial"
    B:F  =B141*B$88   <- as written in B157  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[158] A="Government in-kind"
    B:F  =B142*B$88   <- as written in B158  fmt #,##0
        values: B=-223.8595525, C=-1371.15167, D=-448.4313236, E=-148.9042187, F=-252.5629449
[159] A="Donated drugs"
    B:F  =B143*B$88   <- as written in B159  fmt #,##0
        values: B=-93.53459226, C=-572.9043543, D=-187.3667688, E=-62.21622096, F=-105.5276481
[162] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[163] A="Scenario 1: Government costs would replace philanthropic costs"
[164] A="Government financial"
    B:F  =-B131*B115   <- as written in B164  fmt #,##0
        values: B=-223.3585601, C=-163.4063578, D=-127.1193068, E=-55.8432706, F=-53.25449959
[165] A="Government in-kind"
    B:F  =-B132*B116   <- as written in B165  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[166] A="Donated drugs"
    B:F  =-B133*B117   <- as written in B166  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[168] A="Scenario 3: Government financial costs would stay the same"
[169] A="Government financial"
    B:F  =-B136*B115   <- as written in B169  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[170] A="Government in-kind"
    B:F  =-B137*B116   <- as written in B170  fmt #,##0
        values: B=116.6055002, C=85.30714062, D=66.36329655, E=29.15327042, F=27.80178902
[171] A="Donated drugs"
    B:F  =-B138*B117   <- as written in B171  fmt #,##0
        values: B=73.47044431, C=53.75006763, D=41.81398711, E=18.3688053, F=17.51726795
[173] A="Scenario 4: Distributions would go unfunded"
[174] A="Government financial"
    B:F  =-B141*B115   <- as written in B174  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[175] A="Government in-kind"
    B:F  =-B142*B116   <- as written in B175  fmt #,##0
        values: B=116.6055002, C=85.30714062, D=66.36329655, E=29.15327042, F=27.80178902
[176] A="Donated drugs"
    B:F  =-B143*B117   <- as written in B176  fmt #,##0
        values: B=73.47044431, C=53.75006763, D=41.81398711, E=18.3688053, F=17.51726795
[179] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[180] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =sum(B147:B149,B164:B166)   <- as written in B180  fmt #,##0
        values: B=202.5538581, C=2445.329865, D=726.0605879, E=227.4600558, F=427.2686384
[181] A="Scenario 3: Government financial costs would stay the same"
    B:F  =sum(B152:B154,B169:B171)   <- as written in B181  fmt #,##0
        values: B=-125.1776284, C=-1791.8877, D=-523.3328548, E=-162.174524, F=-310.356499
[182] A="Scenario 4: Distributions would go unfunded"
    B:F  =sum(B157:B159,B174:B176)   <- as written in B182  fmt #,##0
        values: B=-127.3182002, C=-1804.998816, D=-527.6208087, E=-163.5983639, F=-312.771536
[184] A="Net units of value created by philanthropic spending"
[185] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =sum(B$8:B$9)*B$87-B180   <- as written in B185  fmt #,##0
        values: B=226.2505055, C=181.1196768, D=132.9123983, E=57.76690019, F=56.5172517
[186] A="Scenario 2: Government financial costs would stay the same"
    B:F  =sum(B$8:B$9)*B$87-B181   <- as written in B186  fmt #,##0
        values: B=553.9819919, C=4418.337242, D=1382.305841, E=447.40148, F=794.142389
[187] A="Scenario 4: Distributions would go unfunded"
    B:F  =sum(B$8:B$9)*B$87-B182   <- as written in B187  fmt #,##0
        values: B=556.1225637, C=4431.448358, D=1386.593795, E=448.8253199, F=796.5574261
[188] A="Overall"
    B:F  =SUMPRODUCT(B185:B187,B120:B122)   <- as written in B188  fmt #,##0
        values: B=490.1481521, C=3581.382622, D=1135.857516, E=370.613636, F=648.5493912
[190] A="Results after leverage / funging"
[191] A="Total units of value generated, after accounting for leverage and funging"
    B:F  =B188   <- as written in B191  fmt #,##0
        values: B=490.1481521, C=3581.382622, D=1135.857516, E=370.613636, F=648.5493912
[192] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:F  =B191/sum(B103:B104)   <- as written in B192  fmt #,##0.000
        values: B=0.007920929597, C=0.07911032283, D=0.03225252532, E=0.02395531761, F=0.04395802106
[194] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:F  =B192/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B194  fmt #,##0.0
        values: B=2.302701562, C=22.99824304, D=9.376164693, E=6.964074936, F=12.77908136
[195] A="% change in cost-effectiveness from leverage and funging"
    B:F  =(B194-B89)/B89   <- as written in B195  fmt 0%
        values: B=0.1430577526, C=0.3635832573, D=0.3223436986, E=0.2993639914, F=0.3405711174
```
