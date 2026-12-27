# Full CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Pilot (Bihar + UP)" | C="Bihar" | D="Uttar Pradesh" | E="Source (see cell note for more details)"
[2] B="Aggregated across 73 districts" | C="26 districts" | D="47 districts"
[3] A="Cost-effectiveness (multiples of cash transfers)"
    B:D  =B276   <- as written in B3  fmt #,##0
        values: B=7.573192409, C=8.056986588, D=7.301418937
[4] A="Costs"
[6] A="Commodity Costs - Pediatric 3HP TB preventative therapy (TPT)"
[7] A="Unit cost of pediatric TPT regimen for those in 10-15 kg weight band" | E="Unit Costs Inputs sheet"
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  ='Unit Cost Inputs'!$B8   <- as written in C7  fmt [$$-409]#,##0.0
        values: C=4.39, D=4.39
[8] A="Unit cost of pediatric TPT regimen for those in 16-23 kg weight band" | E="Unit Costs Inputs sheet"
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  ='Unit Cost Inputs'!$B9   <- as written in C8  fmt [$$-409]#,##0.0
        values: C=6.77, D=6.77
[9]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
[10] A="Proportion of <5 population assumed in 10-15 kg weight band" | E="Assumption based on WHO weight-for-age growth charts" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  entered values: C=0.65, D=0.65  fmt 0%
[11] A="Proportion of <5 population assumed in 16-23 kg weight band" | E="Implied"
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  =1-C10   <- as written in C11  fmt 0%
        values: C=0.35, D=0.35
[13] A="Average unit cost of pediatric 3HP regimen for children <5" | E="Calculation"
    C:D  =C7*C10+C8*C11   <- as written in C13  fmt "$"#,##0.00
        values: C=5.223, D=5.223
[14]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
[15] A="Proportion of commodity costs funded by other international funders" | E="Assumption" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  entered values: C=0, D=0  fmt 0%
[16] A="Proportion of commodity costs funded by government" | E="Assumption"
    C:D  entered values: C=0, D=0  fmt 0%
[18] A="Total TPT cost to implementer" | E="calculation; Assumes implementer only provides TPT to those who test negative and are initiated at home, and includes 15% buffer"
    B  =C18+D18   <- as written in B18  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=1183412.665
    C:D  =C129*C13*1.15   <- as written in C18  (pattern 2 of 2 in this row)  fmt [$$-409]#,##0
        values: C=351772.1948, D=831640.4707
[19] A="Total TPT cost to other international funders" | E="Assumption" [note]
    B  =C19+D19   <- as written in B19  fmt [$$-409]#,##0
        values: B=0
    C:D  entered values: C=0, D=0  fmt [$$-409]#,##0
[20] A="Total TPT costs to government" | E="Assumption"
    B  =C20+D20   <- as written in B20  fmt [$$-409]#,##0
        values: B=0
    C:D  entered values: C=0, D=0  fmt [$$-409]#,##0
[21] A="Government TPT costs averted through TPT initiation at home" | E="calculation (see note)" [note]
    B  =C21+D21   <- as written in B21  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=547090.541
    C:D  =C88*C102*C13   <- as written in C21  (pattern 2 of 2 in this row)  fmt [$$-409]#,##0
        values: C=111832.7551, D=435257.7859
[23] A="Total TPT costs due to intervention, across all actors" | E="calculation"
    B  =C23+D23   <- as written in B23  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=636322.1245
    C:D  =C18-C21   <- as written in C23  (pattern 2 of 2 in this row)  fmt [$$-409]#,##0
        values: C=239939.4396, D=396382.6848
[25] A="Commodity Costs - Diagnosis and treatment of TB disease (incurred at facilities)"
[26] A="Unit cost of testing commodities" | E="Unit Cost Inputs sheet" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  =average('Unit Cost Inputs'!$B$19:$B$20)*1.25   <- as written in C26  fmt "$"#,##0.0
        values: C=9.91875, D=9.91875
[27] A="Unit cost of TB treatment for ages 0-15" | E="Unit Cost Inputs sheet"
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  ='Unit Cost Inputs'!$B14   <- as written in C27  fmt "$"#,##0.0
        values: C=30.24, D=30.24
[29] A="Additional facility-based commodity costs due to increased care-seeking of household contacts (HHCs) with symptoms" | E="calculation (see note)" [note]
    B  =C29+D29   <- as written in B29  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=76294.5183
    C:D  =C27*C158+C26*(C93*(C98-C100))   <- as written in C29  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=22678.72479, D=53615.79351
[30] A="Facility-based costs averted due to fewer TB infections progressing to TB disease" | E="calculation"
    B  =C30+D30   <- as written in B30  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=38110.89367
    C:D  =C182*C100*C26+C182*C99*C27   <- as written in C30  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=15664.75183, D=22446.14184
[31] A="Net additional facility-based costs" | E="calculation"
    B:D  =B29-B30   <- as written in B31  fmt [$$-409]#,##0
        values: B=38183.62463, C=7013.972962, D=31169.65167
[33] A="Additional facility-based costs covered by government or private facilities" | E="Assumption (see note)" [note]
    B  =C33+D33   <- as written in B33  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=30546.89971
    C:D  =C31*0.8   <- as written in C33  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5611.178369, D=24935.72134
[34] A="Additional facility-based costs covered by international funders" | E="calculation"
    B  =C34+D34   <- as written in B34  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=7636.724927
    C:D  =C31-C33   <- as written in C34  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1402.794592, D=6233.930334
[36] A="Non Commodity Costs (deep dive in 'Non Commodity Cost' tab)"
[37] A="Non-commodity cost to implementer" | E="Based on budget provided by implementer"
    B  =C37+D37   <- as written in B37  (pattern 1 of 3 in this row)  fmt [$$-409]#,##0
        values: B=7577794
    C  =2799585   <- as written in C37  (pattern 2 of 3 in this row)  fmt [$$-409]#,##0
        values: C=2799585
    D  =4778209   <- as written in D37  (pattern 3 of 3 in this row)  fmt [$$-409]#,##0
        values: D=4778209
[38] A="Non-commodity cost to government" | E="Assumption (see note)" [note]
    B  =C38+D38   <- as written in B38  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=1515558.8
    C:D  =C37*0.2   <- as written in C38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=559917, D=955641.8
[40] A="Total intervention cost to all actors (implementer, government, private facilities)" | E="calculation"
    B  =C40+D40   <- as written in B40  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=9767858.549
    C:D  =C23+C31+C37+C38   <- as written in C40  (pattern 2 of 2 in this row)  fmt [$$-409]#,##0
        values: C=3606455.413, D=6161403.137
[41] A="Total intervention cost to implementer" | E="calculation"
    B  =C41+D41   <- as written in B41  (pattern 1 of 2 in this row)  fmt [$$-409]#,##0
        values: B=8761206.665
    C:D  =(C18+C37)   <- as written in C41  (pattern 2 of 2 in this row)  fmt [$$-409]#,##0
        values: C=3151357.195, D=5609849.471
[43] A="Total TPT commodity cost as a % of total intervention cost" | E="calculation"
    B:D  =(B18+B19)/(B41+B19)   <- as written in B43  fmt 0.00%
        values: B=0.1350741639, C=0.1116256181, D=0.1482464859
[44] A="Cost per child reached, excl. implementer non-commodity costs" | E="calculation; for narrative / sense-checking purposes only"
    B  =(B18+B31+B38)/B69   <- as written in B44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=10.83837244
    C:D  =(C18+C38)/C69   <- as written in C44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=12.14468282, D=10.07067103
[45] A="Cost per child reached, incl. implementer non-commodity costs" | E="calculation; for narrative / sense-checking purposes only"
    B:D  =(B40)/B69   <- as written in B45  fmt "$"#,##0
        values: B=38.67800156, C=48.04187364, D=34.71721569
[46] A="Cost per child reached, excl. non-implementer costs" | E="calculation; for narrative / sense-checking purposes only"
    B:D  =B41/B69   <- as written in B46  fmt "$"#,##0
        values: B=34.69194025, C=41.97947481, D=31.60941586
[48] A="Number of individuals reached"
[50] A="Individuals diagnosed with pulmonary TB (5+ years, drug susceptible only) in Y1" | E="Estimates from implementer" [note]
    B  =C50+D50   <- as written in B50  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=415879
    C  entered values: C=112341  fmt #,##0
    D  =303538   <- as written in D50  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=303538
[51] A="YoY change in number of TB cases diagnosed and notified" | E="Assumption" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  entered values: C=0.01, D=0.01  fmt 0%
[52] A="Index patients in Y2" | E="calculation"
    B  =C52+D52   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=420037.79
    C:D  =C50*(1+C51)   <- as written in C52  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=113464.41, D=306573.38
[53] A="Total number of index patients"
    B  =B50+B52   <- as written in B53  fmt #,##0
        values: B=835916.79
[55] A="Discount factor for patients coming from same household" | E="Programmatic data from an earlier TPT program in India" [note]
    B:D  entered values: B=0.011, C=0.011, D=0.011  fmt 0%
[56] A="Unique household in Y1" | E="calculation"
    B  =C56+D56   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=411304.331
    C:D  =C50*(1-C55)   <- as written in C56  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=111105.249, D=300199.082
[57] A="Unique household in Y2" | E="calculation"
    B  =C57+D57   <- as written in B57  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=415417.3743
    C:D  =C52*(1-C$55)   <- as written in C57  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=112216.3015, D=303201.0728
[59] A="Average number of <5 age group per HH" | E="Estimates from implementer, based on NHFS (2019-21) data" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  entered values: C=0.56, D=0.49  fmt #,##0.0
[60] A="<5 age group HHC population (Target for intervention) in Y1" | E="calculation"
    B  =C60+D60   <- as written in B60  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=209317
    C:D  =ROUNDUP(C$59*C56,0)   <- as written in C60  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=62219, D=147098
[61] A="<5 age group HHC population (Target for intervention) in Y2" | E="calculation"
    B  =C61+D61   <- as written in B61  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=211411
    C:D  =ROUNDUP(C$59*C57,0)   <- as written in C61  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=62842, D=148569
[63] A="Households reached in Y1" | E="Estimate from implementer, with GiveWell adjustment" [note]
    B  =(C63*C60+D63*D60)/sum(C60,D60)   <- as written in B63  fmt 0%
        values: B=0.55
    C:D  entered values: C=0.55, D=0.55  fmt 0%
[64] A="Households reached in Y2" | E="Estimate from implementer, with GiveWell adjustment"
    B  =(C64*C61+D64*D61)/sum(C61,D61)   <- as written in B64  fmt 0%
        values: B=0.65
    C:D  entered values: C=0.65, D=0.65  fmt 0%
[66] A="<5 reached in Y1" | E="calculation"
    C:D  =ROUNDUP(C60*C63,0)   <- as written in C66  fmt #,##0
        values: C=34221, D=80904
[67] A="<5 reached in Y2" | E="calculation"
    C:D  =ROUNDUP(C61*C64,0)   <- as written in C67  fmt #,##0
        values: C=40848, D=96570
[69] A="Total <5 HHCs reached" | E="calculation"
    B  =C69+D69   <- as written in B69  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=252543
    C:D  =SUM(C66:C67)   <- as written in C69  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=75069, D=177474
[70] A="Cost per individual reached (to implementer only)" | E="calculation - for narrative purposes only"
    B:D  =B41/B69   <- as written in B70  fmt "$"#,##0
        values: B=34.69194025, C=41.97947481, D=31.60941586
[71] A="Cost per individual reached (all actors)"
    B:D  =B40/B69   <- as written in B71  fmt "$"#,##0
        values: B=38.67800156, C=48.04187364, D=34.71721569
[73] A="TB prevalence and incidence in the absence of the intervention"
[75] A="% of <5 HHCs with TB disease at point of screening" | E="Based off Fox et al 2013 and Martinez et al 2020 meta-analyses" [note]
    B  =(C75*C$69+D75*D$69)/sum(C$69,D$69)   <- as written in B75  fmt 0.0%
        values: B=0.02
    C:D  entered values: C=0.02, D=0.02  fmt 0%
[76] A="% of <5 HHCs with TB disease, conditional on negative symptom screening" | E="Assumption that symptom screening has 80% sensitivity for TB disease - see calculations and sources in linked sheet"
    B  =(C76*C$69+D76*D$69)/sum(C$69,D$69)   <- as written in B76  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.004214963119
    C:D  ='Symptom-based screening'!$B$12   <- as written in C76  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.004214963119, D=0.004214963119
[77] A="% of <5 HHCs with TB disease, conditional on positive symptom screening"
    B  =(C77*C$69+D77*D$69)/sum(C$69,D$69)   <- as written in B77  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3137254902
    C:D  ='Symptom-based screening'!$B$13   <- as written in C77  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3137254902, D=0.3137254902
    E  =E76   <- as written in E77  (pattern 3 of 3 in this row)
        values: E=Assumption that symptom screening has 80…
[78] A="% of <5 HHCs with (non-active) TB infection at point of screening" | E="Based off Fox et al 2013 and Martinez et al 2020 meta-analyses" [note]
    B  =(C78*C$69+D78*D$69)/sum(C$69,D$69)   <- as written in B78  fmt 0%
        values: B=0.3
    C:D  entered values: C=0.3, D=0.3  fmt 0%
[79] A="% of <5 HHCs with (non-active) TB infection, conditional on negative symptom screening"
    B  =(C79*C$69+D79*D$69)/sum(C$69,D$69)   <- as written in B79  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3048321541
    C:D  ='Symptom-based screening'!$B$14   <- as written in C79  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3048321541, D=0.3048321541
    E  =E76   <- as written in E79  (pattern 3 of 3 in this row)
        values: E=Assumption that symptom screening has 80…
[80] A="% of <5 HHCs with (non-active) TB infection, conditional on positive symptom screening"
    B  =(C80*C$69+D80*D$69)/sum(C$69,D$69)   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2100840336
    C:D  ='Symptom-based screening'!$B$15   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2100840336, D=0.2100840336
    E  =E76   <- as written in E80  (pattern 3 of 3 in this row)
        values: E=Assumption that symptom screening has 80…
[82] A="Risk of progression to TB disease among <5s with TB infection" | E="Martinez et al 2020 meta-analysis" [note]
    B  =(C82*C$69+D82*D$69)/sum(C$69,D$69)   <- as written in B82  fmt 0%
        values: B=0.19
    C:D  entered values: C=0.19, D=0.19  fmt 0%
[84] A="Change in uptake of TPT and treatment for TB disease as a result of the intervention"
[86] A="% of <5 HHCs screened positive for TB disease based on symptoms at health worker's household visit" | E="Programmatic data from an earlier TPT program in India" [note]
    B  =(C86*C69+D86*D69)/sum(C69,D69)   <- as written in B86  fmt 0%
        values: B=0.051
    C:D  entered values: C=0.051, D=0.051  fmt 0%
[88] A="Number screened negative" | E="calculation"
    B  =C88+D88   <- as written in B88  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=239663.307
    C:D  =C69*(1-C86)   <- as written in C88  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=71240.481, D=168422.826
[89] A="Of those screening negative, number with (non-active) TB infection" | E="calculation"
    B  =C89+D89   <- as written in B89  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=73057.08214
    C:D  =C88*C79   <- as written in C89  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=21716.38929, D=51340.69286
[90] A="Of those screening negative, number with TB disease" | E="calculation"
    B  =C90+D90   <- as written in B90  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1010.172
    C:D  =C88*C76   <- as written in C90  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=300.276, D=709.896
[91] A="Of those screening negative, number without TB infection" | E="calculation"
    B  =C91+D91   <- as written in B91  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=165596.0529
    C:D  =C88-C89-C90   <- as written in C91  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=49223.81571, D=116372.2371
[93] A="Number screened positive" | E="calculation"
    B  =C93+D93   <- as written in B93  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=12879.693
    C:D  =C69*C86   <- as written in C93  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=3828.519, D=9051.174
[94] A="Of those screening positive, number with (non-active) TB infection" | E="calculation"
    B  =C94+D94   <- as written in B94  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2705.817857
    C:D  =C93*C80   <- as written in C94  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=804.3107143, D=1901.507143
[95] A="Of those screening positive, number with TB disease" | E="calculation"
    B  =C95+D95   <- as written in B95  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=4040.688
    C:D  =C93*C77   <- as written in C95  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1201.104, D=2839.584
[96] A="Of those screening positive, number without TB infection" | E="calculation"
    B  =C96+D96   <- as written in B96  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=6133.187143
    C:D  =C93-C94-C95   <- as written in C96  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=1823.104286, D=4310.082857
[98] A="Of those screening positive, % successfully referred to a health facility and tested for TB disease" | E="India TB Reports 2022 and 2023" [note]
    B  =(C98*C$93+D98*D$93)/sum(C$93,D$93)   <- as written in B98  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.755
    C:D  =average(0.71,0.8)   <- as written in C98  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.755, D=0.755
[99] A="% Current rate of TB treatment for HHCs with TB disease" | E="Based off WHO case detection ratio estimates for India, with an upward adjustment for HHCs" [note]
    B  =(C99*C$93+D99*D$93)/sum(C$93,D$93)   <- as written in B99  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3005228571
    C:D  ='WHO estimates'!$L$3*1.3   <- as written in C99  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3005228571, D=0.3005228571
[100] A="Estimated % of <5s with TB disease who seek care in absence of intervention" | E="Calculation - see assumptions in cellnote" [note]
    B  =(C100*C$93+D100*D$93)/sum(C$93,D$93)   <- as written in B100  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4317857143
    C:D  =C99/(C105*C134)   <- as written in C100  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4317857143, D=0.4317857143
[102] A="Counterfactual (in the absence of this program) TPT coverage rate, as a percent of those eligible for TPT" | E="See linked sheet for calculation" [note]
    B  =(C102*C88+D102*D88)/sum(C88,D88)   <- as written in B102  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4370565493
    C:D  =average('Counterfactual TPT coverage'!B12:B13)   <- as written in C102  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3005537531, D=0.4947953077
[104] A="Among those who don't have TB disease, % who are not provided TB treatment" | E="Based off TB test specificity estimates, with downward adjustment for false positives in clinical diagnosis" [note]
    B  =(C104*C$69+D104*D$69)/sum(C$69,D$69)   <- as written in B104  fmt 0%
        values: B=0.9
    C:D  entered values: C=0.9, D=0.9  fmt 0%
[105] A="Among those with TB disease, % who are provided TB treatment" | E="Based off TB test sensitivity estimates, with upward adjustment for false negatives that get treated via clinical diagnosis" [note]
    B  =(C105*C$69+D105*D$69)/sum(C$69,D$69)   <- as written in B105  fmt 0%
        values: B=0.8
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[107] A="Uptake of TPT"
[108] A="Estimated TPT participation rate (percentage who will initiate treatment) among those offered TPT" | E="Guess based on previous studies of community-based HCM programs and an implementer's estimates based off a previous HCM program in India" [note]
    B  =(C108*C94+D108*D94)/sum(C94,D94)   <- as written in B108  fmt 0%
        values: B=0.8
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[110] A="Uptake of TPT among those with (non-active) TB infection"
[111] A="Number offered TPT" | E="calculation" [note]
    B  =C111+D111   <- as written in B111  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=74895.68538
    C:D  =C89+C94*C98*C104   <- as written in C111  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=22262.91842, D=52632.76696
[112] A="Number initiating TPT" | E="calculation"
    B  =C112+D112   <- as written in B112  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=59916.5483
    C:D  =C111*C108   <- as written in C112  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=17810.33473, D=42106.21357
[113] A="Number initiating TPT in counterfactual" | E="calculation" [note]
    B  =C113+D113   <- as written in B113  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=32994.4121
    C:D  =(C89+C94*C104)*C102   <- as written in C113  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6744.507047, D=26249.90505
[114] A="# of additional HHCs <5 with TB infection enrolled on TPT due to this program" | E="calculation"
    B  =C114+D114   <- as written in B114  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=26922.1362
    C:D  =C112-C113   <- as written in C114  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=11065.82769, D=15856.30852
[116] A="Uptake of TPT among those with TB disease"
[117] A="Number offered TPT" | E="calculation" [note]
    B  =C117+D117   <- as written in B117  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1620.315888
    C:D  =C90+C95*C98*(1-C105)   <- as written in C117  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=481.642704, D=1138.673184
[118] A="Number initiating TPT" | E="calculation"
    B  =C118+D118   <- as written in B118  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1296.25271
    C:D  =C117*C108   <- as written in C118  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=385.3141632, D=910.9385472
[119] A="Number initiating TPT in counterfactual" | E="calculation" [note]
    B  =C119+D119   <- as written in B119  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=794.7041194
    C:D  =(C90+C95*(1-C105))*C102   <- as written in C119  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=162.4483418, D=632.2557776
[120] A="# of additional HHCs <5 with TB disease enrolled on TPT due to this program" | E="calculation"
    B  =C120+D120   <- as written in B120  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=501.548591
    C:D  =C118-C119   <- as written in C120  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=222.8658214, D=278.6827696
[122] A="Uptake of TPT among those without TB infection"
[123] A="Number offered TPT" | E="calculation" [note]
    B  =C123+D123   <- as written in B123  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=169763.5535
    C:D  =C91+C96*C98*C104   <- as written in C123  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=50462.61508, D=119300.9384
[124] A="Number initiating TPT" | E="calculation"
    B  =C124+D124   <- as written in B124  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=135810.8428
    C:D  =C123*C108   <- as written in C124  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=40370.09206, D=95440.75076
[125] A="Number initiating TPT in counterfactual" | E="calculation" [note]
    B  =C125+D125   <- as written in B125  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=74787.33409
    C:D  =(C91+C96*C104)*C102   <- as written in C125  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=15287.54931, D=59499.78479
[126] A="# of additional HHCs <5 without TB infection enrolled on TPT due to this program" | E="calculation"
    B  =C126+D126   <- as written in B126  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=61023.50872
    C:D  =C124-C125   <- as written in C126  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=25082.54275, D=35940.96597
[129] A="Total # of HHCs <5 enrolled on TPT" | E="calculation"
    B  =C129+D129   <- as written in B129  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=197023.6438
    C:D  =sum(C112,C118,C124)   <- as written in C129  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=58565.74096, D=138457.9029
[130] A="Total # of additional HHCs <5 enrolled on TPT due to this program" | E="calculation"
    B  =C130+D130   <- as written in B130  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=88447.19352
    C:D  =sum(C114,C120,C126)   <- as written in C130  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=36371.23626, D=52075.95726
[131] A="Total cost (all actors) per incremental HHC on TPT" | E="calculation - used for narrative purposes only"
    B  =B40/B130   <- as written in B131  fmt "$"#,##0
        values: B=110.4371791
[133] A="Uptake of treatment for TB disease"
[134] A="Estimated TB treatment participation rate among those offered TB treatment" | E="Based off MacPherson et al 2014 meta-analysis of pre-treatment loss to follow-up in TB patients" [note]
    B  =(C134*C$69+D134*D$69)/sum(C$69,D$69)   <- as written in B134  fmt 0%
        values: B=0.87
    C:D  entered values: C=0.87, D=0.87  fmt 0%
[135] A="Population-wide TB treatment rate under the program" | E="calculation; for sense-checking and narrative purposes only"
    B  =(C135*C$69+D135*D$69)/sum(C$69,D$69)   <- as written in B135  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4085022857
    C:D  =average(C63:C64)*(('Symptom-based screening'!$F$7*C98*C105*C134+'Symptom-based screening'!$F$8*C100*C105*C134)/('Symptom-based screening'!$F$7+'Symptom-based screening'!$F$8))+(1-average(C63:C64))*C99   <- as written in C135  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4085022857, D=0.4085022857
[136] A="Increase in TB treatment rate achieved by the program (percentage points)" | E="calculation; for sense-checking and narrative purposes only"
    B  =(C136*C$69+D136*D$69)/sum(C$69,D$69)   <- as written in B136  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1079794286
    C:D  =C135-C99   <- as written in C136  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1079794286, D=0.1079794286
[138] A="Uptake of treatment for TB disease among those with (non-active) TB infection"
[139] A="Number offered TB treatment" | E="calculation" [note]
    B  =C139+D139   <- as written in B139  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=204.2892482
    C:D  =C89*0+C94*C98*(1-C104)   <- as written in C139  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=60.72545893, D=143.5637893
[140] A="Number initiating TB treatment" | E="calculation"
    B  =C140+D140   <- as written in B140  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=177.7316459
    C:D  =C139*C134   <- as written in C140  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=52.83114927, D=124.9004967
[141] A="Number initiating TB treatment in counterfactual" | E="calculation" [note]
    B  =C141+D141   <- as written in B141  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=101.6450142
    C:D  =C89*0+C94*C100*(1-C104)*C134   <- as written in C141  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=30.21421924, D=71.43079493
[142] A="# of additional HHCs <5 with TB infection enrolled on TB treatment due to this program" | E="calculation"
    B  =C142+D142   <- as written in B142  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=76.08663178
    C:D  =C140-C141   <- as written in C142  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=22.61693003, D=53.46970175
[144] A="Uptake of treatment for TB disease among those with TB disease"
[145] A="Number offered TB treatment" | E="calculation" [note]
    B  =C145+D145   <- as written in B145  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2789.517823
    C:D  =C90*C100*C105+C95*C98*C105   <- as written in C145  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=829.1907257, D=1960.327097
[146] A="Number initiating TB treatment" | E="calculation"
    B  =C146+D146   <- as written in B146  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2426.880506
    C:D  =C145*C134   <- as written in C146  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=721.3959314, D=1705.484575
[147] A="Number initiating TB treatment in counterfactual" | E="calculation"
    B  =C147+D147   <- as written in B147  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1517.898878
    C:D  =(C90+C95)*C99   <- as written in C147  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=451.1990073, D=1066.699871
[148] A="# of additional HHCs <5 with TB disease enrolled on TB treatment due to this program" | E="calculation"
    B  =C148+D148   <- as written in B148  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=908.9816277
    C:D  =C146-C147   <- as written in C148  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=270.1969241, D=638.7847035
[150] A="Uptake of treatment for TB disease among those without TB infection"
[151] A="Number offered TB treatment" | E="calculation" [note]
    B  =C151+D151   <- as written in B151  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=463.0556293
    C:D  =C91*0+C96*C98*(1-C104)   <- as written in C151  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=137.6443736, D=325.4112557
[152] A="Number initiating TB treatment" | E="calculation"
    B  =C152+D152   <- as written in B152  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=402.8583975
    C:D  =C151*C134   <- as written in C152  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=119.750605, D=283.1077925
[153] A="Number initiating TB treatment in counterfactual" | E="calculation" [note]
    B  =C153+D153   <- as written in B153  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=230.3953654
    C:D  =C91*0+C96*C100*(1-C104)*C134   <- as written in C153  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=68.4855636, D=161.9098018
[154] A="# of additional HHCs <5 without TB infection enrolled on TB treatment due to this program" | E="calculation"
    B  =C154+D154   <- as written in B154  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=172.463032
    C:D  =C152-C153   <- as written in C154  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=51.26504141, D=121.1979906
[157] A="Total # of HHCs <5 enrolled on TB treatment" | E="calculation"
    B  =C157+D157   <- as written in B157  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=3007.470549
    C:D  =sum(C140,C146,C152)   <- as written in C157  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=893.9776856, D=2113.492864
[158] A="Total # of additional HHCs <5 enrolled on TB treatment due to this program" | E="calculation"
    B  =C158+D158   <- as written in B158  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1157.531291
    C:D  =sum(C142,C148,C154)   <- as written in C158  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=344.0788956, D=813.4523959
[160] A="Benefits of increased uptake of treatment"
[162] A="Under-5 deaths directly averted"
[164] A="Untreated case fatality ratio (as % of patients with TB disease)" | E="Based off Jenkins et al 2017 meta-analysis, with downward adjustment to account for differences between current context and study contexts" [note]
    B  =(C164*C$69+D164*D$69)/sum(C$69,D$69)   <- as written in B164  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3480207787
    C:D  ='CFR estimation'!$D$9   <- as written in C164  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.3480207787, D=0.3480207787
[166] A="Efficacy of TPT in preventing TB disease" | E="Based off Ayieko et al 2014 meta-analysis, with upward adjustment to account for larger effect on children with evidence of TB infection" [note]
    B  =(C166*C$69+D166*D$69)/sum(C$69,D$69)   <- as written in B166  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.649
    C:D  =59%*1.1   <- as written in C166  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.649, D=0.649
[167] A="Adjustment factor for adherence to TPT compared to study" | E="Based off studies comparing completion rates for short-course TPT regimens vs longer regimens which use only isoniazid" [note]
    B  =(C167*C$69+D167*D$69)/sum(C$69,D$69)   <- as written in B167  fmt 0%
        values: B=1.06
    C:D  entered values: C=1.06, D=1.06  fmt 0%
[168] A="Internal validity adjustment" | E="See cell note" [note]
    B  =(C168*C$69+D168*D$69)/sum(C$69,D$69)   <- as written in B168  fmt 0%
        values: B=0.9
    C:D  entered values: C=0.9, D=0.9  fmt 0%
[169] A="External validity adjustment" | E="See cell note" [note]
    B  =(C169*C$69+D169*D$69)/sum(C$69,D$69)   <- as written in B169  fmt 0%
        values: B=0.9
    C:D  entered values: C=0.9, D=0.9  fmt 0%
[171] A="Efficacy of TB treatment in successfully treating TB disease" | E="Based off India TB Reports (2022/2023) and WHO (2022)" [note]
    B  =(C171*C$69+D171*D$69)/sum(C$69,D$69)   <- as written in B171  fmt 0%
        values: B=0.87
    C:D  entered values: C=0.87, D=0.87  fmt 0%
[172] A="Efficacy of 3HP TPT in succesfully treating TB disease" | E="Assumption" [note]
    B  =(C172*C$69+D172*D$69)/sum(C$69,D$69)   <- as written in B172  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.087
    C:D  =C171*0.1   <- as written in C172  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.087, D=0.087
[174] A="Implied number dying in 2022 due to TB disease and no access to TB treatment" | E="This row is just for sense-checking only"
    C:D  =C60*C75*(1-C99)*C164   <- as written in C174  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=302.9226338, D=716.1689128
[175] A="Implied number dying in 2022 due to a TB infection and no access to TPT and no access to TB treatment" | E="This row is just for sense-checking only"
    C:D  =(C60*C78)*C82*(1-'Counterfactual TPT coverage'!B10)*(1-C99)*C164   <- as written in C175  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=760.629412, D=1318.447149
[176] A="Implied number dying in 2022 due to a TB infection, unsuccessful TPT treatment and no TB treatment" | E="This row is just for sense-checking only"
    C:D  =(C60*C78)*C82*'Counterfactual TPT coverage'!B10*(1-C166*C167*C168*C169)*(1-C99)*C164   <- as written in C176  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=45.47237698, D=319.9597565
[177] A="Total implied number dying in target districts (assuming TB treatment is always successful in preventing death)" | E="This row is just for sense-checking only"
    C:D  =sum(C174:C176)   <- as written in C177  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=1109.024423, D=2354.575818
[178] A="Total implied number dying in state as a whole (assuming TB treatment is always successful in preventing death)" | E="This row is just for sense-checking only"
    C  =C177/(C50/'Notifications by district'!E246)   <- as written in C178  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=#REF!
    D  =D177/(D50/'Notifications by district'!E247)   <- as written in D178  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=#REF!
[179] A="Total adjusted for incomplete notification of adult TB cases" | E="This row is just for sense-checking only. We use the WHO's estimate that 80% of TB cases in India are notified (i.e. diagnosed and reported). See https://worldhealthorg.shinyapps.io/tb_profiles/?_inputs_&entity_type=%22country%22&iso2=%22IN%22&lan=%22EN%22"
    C:D  =C178/0.8   <- as written in C179  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=#REF!, D=#REF!
[180] A="Estimated number of all under-5 TB deaths (including non HHCs) in 2022" | E="This row is for sense-checking only. We apply a guess that 80% of under-5 TB deaths are among household contacts."
    C:D  =C179/0.8   <- as written in C180  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=#REF!, D=#REF!
[182] A="TB disease cases averted through increased TPT uptake for those with (non-active) TB infection" | E="calculation" [note]
    B  =C182+D182   <- as written in B182  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2850.353333
    C:D  =C114*C82*C166*C167*C168*C169   <- as written in C182  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1171.583064, D=1678.770269
[183] A="Deaths averted among cases who would have received TB treatment if infection progressed to TB disease" | E="calculation" [note]
    B  =C183+D183   <- as written in B183  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=38.75473172
    C:D  =C182*C99*(1-C171)*C164   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15.92938911, D=22.82534261
[184] A="Deaths averted among those who would not have received TB treatment if infection progressed to TB disease" | E="calculation"
    B  =C184+D184   <- as written in B184  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=693.8688655
    C:D  =C182*(1-C99)*C164   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=285.2014879, D=408.6673776
[185] A="Total deaths averted from averting TB disease cases through increased TPT uptake" | E="calculation - number of those who would have died if they had developed TB cases, given current treatment rates and likelihood of treatment success"
    B  =C185+D185   <- as written in B185  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=732.6235972
    C:D  =C183+C184   <- as written in C185  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=301.130877, D=431.4927202
[186] A="Deaths averted through increased treatment of TB disease cases with TPT (among those who screen or test negative)" | E="calculation"
    B  =C186+D186   <- as written in B186  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=12.30049137
    C:D  =C120*C164*C172*C168*C169   <- as written in C186  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5.46578968, D=6.834701689
[187] A="Total deaths averted through increased TPT uptake" | E="calculation"
    B  =C187+D187   <- as written in B187  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=744.9240886
    C:D  =sum(C185:C186)   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=306.5966667, D=438.3274219
[189] A="Deaths averted through increased TB treatment uptake for those with TB disease" | E="calculation" [note]
    B  =C189+D189   <- as written in B189  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=222.9279648
    C:D  =C148*C164*C171*C168*C169   <- as written in C189  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=66.26586122, D=156.6621036
[190] A="Deaths averted through increased TB treatment uptake for those with (non-active) TB infection" | E="calculation; assumes treatment for TB disease is 100% effective at preventing a TB infection from progressing to TB disease; we think this is a reasonable assumption because treatment for TB disease contains similar drugs to TPT but is typically more intensive" [note]
    B  =C190+D190   <- as written in B190  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2.850530425
    C:D  =C142*C82*(1-C99)*C164*C168*C169   <- as written in C190  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0.8473268649, D=2.00320356
[191] A="Total deaths averted through increased TB treatment uptake" | E="calculation"
    B  =C191+D191   <- as written in B191  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=225.7784952
    C:D  =sum(C189:C190)   <- as written in C191  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=67.11318809, D=158.6653072
[192] A="Total deaths averted through increased TB treatment uptake, as % of deaths averted through increased TPT uptake" | E="calculation - for narrative purposes only"
    B:D  =B191/B187   <- as written in B192  fmt 0%
        values: B=0.303089266, C=0.2188973181, D=0.3619789665
[194] A="TOTAL UNDER-5 DEATHS DIRECTLY AVERTED"
    B  =C194+D194   <- as written in B194  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=970.7025838
    C:D  =(C187+C191)   <- as written in C194  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=373.7098548, D=596.9927291
[195] A="Deaths averted per year" | E="This row is just for sense-checking"
    C:D  =C194/2   <- as written in C195  fmt 0
        values: C=186.8549274, D=298.4963645
[196] A="Deaths averted per year as % of counterfactual under-5 deaths due to TB" | E="This row is just for sense-checking"
    C:D  =C195/(C174/2)   <- as written in C196  fmt 0%
        values: C=1.233680858, D=0.8335920736
[199] A="Initial results"
[200] A="Moral value per death averted for children <5" | E="Based on GiveWell's moral weights by age" [note]
    B  =average('Moral weights'!F2,'Moral weights'!G2)   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=114
    C:D  =$B200   <- as written in C200  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=114, D=114
[201] A="Total units of value of death averted" | E="calculation"
    B  =B200*B194   <- as written in B201  (pattern 1 of 2 in this row)  fmt 0
        values: B=110660.0946
    C:D  =C194*C200   <- as written in C201  (pattern 2 of 2 in this row)  fmt 0
        values: C=42602.92344, D=68057.17111
[202] A="Total units of value of death averted per USD" | E="calculation"
    B:D  =B201/B41   <- as written in B202  fmt 0.00
        values: B=0.01263069104, C=0.0135189129, D=0.01213172857
[203] A="Total units of value of death averted per $100k" | E="calculation"
    B:D  =B202*(10^5)   <- as written in B203  fmt 0
        values: B=1263.069104, C=1351.89129, D=1213.172857
[205] A="Developmental benefits (long-term increases in income for children who avoid getting TB as a result of the program)"
[206] A="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | E="See cell note" [note]
    B  entered values: B=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"_-;_-@
    C:D  entered values: C=0.31, D=0.31
[207] A="Adjustment for income increases generated by TB U5 HCM compared to SMC" | E="Assumption" [note]
    C:D  entered values: C=0, D=0  fmt 0%
[208] A="Estimate of total units of value from TB U5 HCM income effects" | E="calculation"
    B  =C208+D208   <- as written in B208  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=34304.62931
    C:D  =C206*(1+C207)*C201   <- as written in C208  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=13206.90627, D=21097.72305
[209] A="Total units of value from income effects per $100k" | E="calculation"
    B:D  =B208/B41*10^5   <- as written in B209  fmt 0
        values: B=391.5514223, C=419.0863, D=376.0835858
[211] A="Morbidity benefits (reductions in morbidity averted due to averted TB disease)"
[212] A="Disability weight" | E="Global Burden of Disease Study 2019 disability weights for drug-susceptible tuberculosis" [note]
    C:D  entered values: C=0.333, D=0.333
[213] A="Average duration of TB symptoms in children (in years)" | E="Assumption" [note]
    C:D  =C99*(0.25)+(1-C99)*1.5   <- as written in C213  fmt #,##0.0
        values: C=1.124346429, D=1.124346429
[214] A="Years lived with disability (YLDs) averted" | E="calculation" [note]
    C:D  =C212*C213*C182+C212*(1.5-0.25)*C148   <- as written in C214  fmt #,##0
        values: C=551.1187926, D=894.4380784
[215] A="Moral value of a YLD averted" | E="See linked sheet"
    C:D  ='Moral weights'!$B$4   <- as written in C215
        values: C=2.3, D=2.3
[216] A="Total units of value from morbidity benefits" | E="calculation"
    B  =C216+D216   <- as written in B216  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=3324.780803
    C:D  =C215*C214   <- as written in C216  (pattern 2 of 2 in this row)  fmt 0
        values: C=1267.573223, D=2057.20758
[217] A="Total units of value from morbidity effects per $100k" | E="calculation"
    B:D  =B216/B41*10^5   <- as written in B217  fmt 0
        values: B=37.9488914, C=40.22308944, D=36.67135083
[219] A="Deaths and morbidity averted due to averted post-TB sequelae"
[220] A="Estimated units of value from post-TB sequelae morbidity and death averted relative to direct-TB morbidity and death averted" | E="Based on Menzies et al 2021 estimate with downward adjustment" [note]
    C:D  =0.94*0.8   <- as written in C220  fmt 0.00
        values: C=0.752, D=0.752
[221] A="Annual discount rate for value generated by improved health in the future" | E="Assumption" [note]
    C:D  entered values: C=0.014, D=0.014  fmt 0.0%
[222] A="Average age of children for whom TB disease is averted" | E="Assuming this is at the midpoint of the targeted age range (<5 years)"
    C:D  entered values: C=2.5, D=2.5
[223] A="Average age at which long-term morbidity and mortality occurs" | E="Based on GBD estimate for average age of death due to respiratory conditions for individuals aged >=5 years" [note]
    C:D  ='Age of death due to respiratory'!$T$3-10   <- as written in C223  fmt 0
        values: C=58.11276175, D=58.11276175
[224] A="Number of years between current age and age of averted post-TB death" | E="calculation"
    C:D  =C223-C222   <- as written in C224  fmt 0
        values: C=55.61276175, D=55.61276175
[225] A="Present value of units of value from averted post-TB sequelae" | E="calculation; we assume that the effect on DALYs is approximately the same as the effect on GiveWell's units of moral value"
    B  =C225+D225   <- as written in B225  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=39561.95244
    C:D  =C220*(C216+C201)*(1/(1+C221))^C224   <- as written in C225  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15226.60351, D=24335.34894
[226] A="Total units of value from averted post-TB sequelae per $100k" | E="calculation"
    B:D  =B225/B41*10^5   <- as written in B226  fmt #,##0
        values: B=451.5582608, C=483.1760592, D=433.7968258
[228] A="Averted patient costs associated with TB illness"
[229] A="Upward adjustment used to account for cost of illness in Top Charities CEAs" | E="Approach used for GiveWell top charities that focus on averting deaths of children under-5" [note]
    B:D  entered values: B=0.2, C=0.2, D=0.2  fmt 0%
[230] A="Costs for childhood TB as a ratio of costs for childhood malaria" | E="Assumption" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[231] A="Total units of value from costs averted" | E="calculation - upwards adjustment is applied to a base of mortality benefits and long-term income benefits, in line with approach taken for GiveWell Top Charities"
    B  =C231+D231   <- as written in B231  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=28992.94477
    C:D  =(C201+C208)*C229*C230   <- as written in C231  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=11161.96594, D=17830.97883
[232] A="Total units of value from costs averted per $100k" | E="calculation"
    B:D  =B231/B41*10^5   <- as written in B232  fmt #,##0
        values: B=330.9241053, C=354.1955181, D=317.8512886
[234] A="Benefits for over-5 household contacts"
[235] A="Benefits for over-5 HHCs as % of benefits to under-5 HHCs" | E="See 'additional benefits' tab"
    C  ='Additional benefits'!B10   <- as written in C235  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.07112477621
    D  ='Additional benefits'!B10   <- as written in D235  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.07112477621
[236] A="Total units of value from benefits for over-5 HHCs" | E="calculation"
    B  =C236+D236   <- as written in B236  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=15423.00956
    C:D  =C235*sum(C201,C208,C216,C225,C231)   <- as written in C236  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5936.498607, D=9486.51095
[237] A="Total units of value from benefits for over-5 HHCs per $100k" | E="calculation"
    B:D  =B236/B41*10^5   <- as written in B237  fmt #,##0
        values: B=176.0375043, C=188.3791091, D=169.1045544
[239] A="Final results"
[240] A="Total units of value, before leverage and funging" | E="calculation"
    B  =C240+D240   <- as written in B240  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=232267.4114
    C:D  =sum(C201,C208,C216,C225,C231,C236)   <- as written in C240  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=89402.47099, D=142864.9405
[241] A="Total units of value generated by GiveDirectly via $100k hypothetical donation" [note] | E="From GiveWell's CEA for GiveDirectly" [note]
    B:D  entered values: B=335, C=335, D=335
[242] A="Total units of value from implementer program per $100k funding to implementer, before leverage and funging adjustments" | E="calculation"
    B:D  =(B203+B209+B217+B226+B232+B237)   <- as written in B242  fmt #,##0
        values: B=2651.089288, C=2836.951366, D=2546.680463
[243] A="Cost-effectiveness in multiples of cash, before leverage and funging adjustments"
    B:D  =B242/B241   <- as written in B243  fmt #,##0
        values: B=7.913699368, C=8.468511541, D=7.602031232
[245] A="Leverage and funging adjustments"
[247] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[248] A="Other international funders" | E="Assumption" [note]
    B:D  entered values: B=0.015433, C=0.015433, D=0.015433  fmt 0.0000
[249] A="Government" | E="Assumption" [note]
    B:D  =0.0056   <- as written in B249  fmt #,##0.0000
        values: B=0.0056, C=0.0056, D=0.0056
[251] A="Probability of scenarios in absence of philanthropic funding for this program"
[252] A="Scenario 1: Government funding would replace philanthropic funding" | E="Guess based on information contained in the Indian government's Global Fund request" [note]
    B  entered values: B=0  fmt 0%
    C:D  =$B252   <- as written in C252  fmt 0%
        values: C=0, D=0
[253] A="Scenario 2: Other international funders would replace philanthropic funding" | E="Guess based on conversations with other large funders of TB programs in India"
    B  entered values: B=0.1  fmt 0%
    C:D  =$B253   <- as written in C253  fmt 0%
        values: C=0.1, D=0.1
[254] A="Scenario 3: Program would go unfunded" | E="Implied"
    B  =100%-B252-B253   <- as written in B254  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:D  =$B254   <- as written in C254  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9, D=0.9
[255]
    C:D  =$B255   <- as written in C255
        values: C=, D=
[256] A="What fraction of the program would still happen?"
    C:D  =$B256   <- as written in C256
        values: C=, D=
[257] A="Scenario 1: Government funding would replace philanthropic funding" | E="Guess based on impression that the Indian government generally pays for full scale-up of programs"
    B  entered values: B=1  fmt 0%
    C:D  =$B257   <- as written in C257  fmt 0%
        values: C=1, D=1
[258] A="Scenario 2: Other international funders would replace philanthropic funding" | E="Guess based on impression that the relevant funders typically fund smaller-scale pilots than what we have modelled here"
    B  entered values: B=0.5  fmt 0%
    C:D  =$B258   <- as written in C258  fmt 0%
        values: C=0.5, D=0.5
[259] A="Scenario 3: Program would go unfunded" | E="Implied"
    B  entered values: B=0  fmt 0%
    C:D  =$B259   <- as written in C259  fmt 0%
        values: C=0, D=0
[261] A="Value generated across different counterfactual scenarios"
[262] A="Scenario 1: Government funding would replace philanthropic funding"
[263] A="Change in value generated by the implementer program if this scenario represented the true counterfactual" | E="calculation"
    B  =C263+D263   <- as written in B263  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-183204.6541
    C:D  =C41*C257*(C249-C242/100000)   <- as written in C263  (pattern 2 of 2 in this row)  fmt 0
        values: C=-71754.8707, D=-111449.7834
[264] A="Expected change in value generated by implementer program" | E="calculation"
    B  =C264+D264   <- as written in B264  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:D  =C263*C252   <- as written in C264  (pattern 2 of 2 in this row)  fmt 0
        values: C=0, D=0
[265] A="Scenario 2: Other international funders would replace philanthropic funding"
[266] A="Change in value generated by the implementer program if this scenario represented the true counterfactual" | E="calculation"
    B  =C266+D266   <- as written in B266  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-48527.85449
    C:D  =C41*C258*(C248-C242/100000)   <- as written in C266  (pattern 2 of 2 in this row)  fmt 0
        values: C=-20383.7877, D=-28144.06679
[267] A="Expected change in value generated by implementer program" | E="calculation"
    B  =C267+D267   <- as written in B267  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-4852.785449
    C:D  =C266*C253   <- as written in C267  (pattern 2 of 2 in this row)  fmt 0
        values: C=-2038.37877, D=-2814.406679
[268] A="Scenario 3: Program would go unfunded"
[269] A="Value of government costs downstream of implementer program (additional spending on tests & drugs, plus additional time for health workers)" | E="calculation"
    B  =C269+D269   <- as written in B269  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5594.484889
    C:D  =(C20-C21+C33+C38)*C249   <- as written in C269  (pattern 2 of 2 in this row)  fmt 0
        values: C=2540.69437, D=3053.790519
[270] A="Value of Global Fund costs downstream of implementer program (additional spending on tests & drugs)" | E="calculation"
    B  =C270+D270   <- as written in B270  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=117.8575758
    C:D  =(C19+C34)*C248   <- as written in C270  (pattern 2 of 2 in this row)  fmt 0
        values: C=21.64932894, D=96.20824685
[271] A="Change in value generated by the implementer program if this scenario represented the true counterfactual" | E="calculation" [note]
    B  =C271+D271   <- as written in B271  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-5712.342465
    C:D  =sum(C269:C270)*-1   <- as written in C271  (pattern 2 of 2 in this row)  fmt 0
        values: C=-2562.343699, D=-3149.998766
[272] A="Expected change in value generated by implementer program" | E="calculation"
    B  =C272+D272   <- as written in B272  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-5141.108218
    C:D  =C271*C254   <- as written in C272  (pattern 2 of 2 in this row)  fmt 0
        values: C=-2306.109329, D=-2834.998889
[274] A="Total units of value after accounting for leverage and funging" | E="calculation"
    B  =C274+D274   <- as written in B274  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=222273.5178
    C:D  =C240+C264+C267+C272   <- as written in C274  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=85057.98289, D=137215.5349
[275] A="Units of value per USD to implementer" | E="calculation"
    B:D  =B274/B41   <- as written in B275  fmt 0.00
        values: B=0.02537019457, C=0.02699090507, D=0.02445975344
[276] A="Cost-effectiveness in multiples of cash, after leverage and funging adjustments" | E="calculation"
    B:D  =B275/(B241/100000)   <- as written in B276  fmt 0
        values: B=7.573192409, C=8.056986588, D=7.301418937
[278] A="Approximate number of lives saved via averted post-TB sequelae" | E="Calculation. Assumes post-TB sequelae have the same proportional effect on number of deaths from TB as on the amount of TB-related morbidity."
    B  =C278+D278   <- as written in B278  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=729.9683431
    C:D  =C194*C220   <- as written in C278  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=281.0298108, D=448.9385323
[279] A="Approximate number of lives saved among over-5 HHCs" | E="calculation"
    B  =C279+D279   <- as written in B279  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=69.04100404
    C:D  =C194*C235   <- as written in C279  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=26.58002979, D=42.46097425
[280] A="Leverage and funging adjustment" | E="calculation"
    B:D  =B274/B240-1   <- as written in B280  fmt 0%
        values: B=-0.04302753281, C=-0.04859472061, D=-0.03954368055
[281] A="Cost per life saved (after adjustments)" | E="calculation"
    B:D  =B41/((B194+B278+B279)*(1+B280))   <- as written in B281  fmt "$"#,##0
        values: B=5173.231378, C=4861.621356, D=5366.463189
```
