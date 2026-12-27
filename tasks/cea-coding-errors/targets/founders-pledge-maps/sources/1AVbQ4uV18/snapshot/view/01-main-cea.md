# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Action for Happiness cost-effectiveness analysis" | B="Conservative estimate" | C="Best guess estimate" | D="Optimistic estimate" | E="Estimate comparable to StrongMinds CEA best guess" | F="Sources"
[2] A="Benefits per course participant"
[3] A="Average reduction in PHQ-9 score per participant compared to control directly post-treatment" | F="CEP Discussion Paper - A Local Community Course that Raises Mental Wellbeing and Pro-Sociality"
    B  =-'Output of BA'!D2   <- as written in B3  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.4043646407
    C  =-'Output of BA'!F2   <- as written in C3  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.7743126164
    D  =-'Output of BA'!H2   <- as written in D3  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=2.191510359
    E  =D3   <- as written in E3  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=2.191510359
[4] A="PHQ-9 score for average severe major depressive disorder"
    C  =(19.5+27)/2   <- as written in C4  (pattern 1 of 2 in this row)
        values: C=23.25
    E  entered values: E=27
    F  =HYPERLINK("https://www.phqscreeners.com/sites/g/files/g10016261/f/201412/instructions.pdf","PHQ-9 Instruction Manual (Pfizer)")   <- as written in F4  (pattern 2 of 2 in this row)
        values: F=PHQ-9 Instruction Manual (Pfizer)
    D  EMPTY (no value, no formula)
[5] A="DALY weighting of severe major depressive disorder"
    C  entered values: C=0.658  fmt #,##0.00
    F  =HYPERLINK("http://ghdx.healthdata.org/record/global-burden-disease-study-2016-gbd-2016-disability-weights","Global Burden of Disease Study 2016 (GBD 2016) Disability Weights")   <- as written in F5
        values: F=Global Burden of Disease Study 2016 (GBD…
[6] A="DALY weighting per point on PHQ-9 scale" | F="Calculation"
    C  =C5/C4   <- as written in C6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.02830107527
    E  =C5/E4   <- as written in E6  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.02437037037
[7] A="Average reduction in DALYs-equivalent per year per participant compared to control directly post-treatment" | F="Calculation"
    B  =B3*C6   <- as written in B7  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.01144395413
    C  =C3*C6   <- as written in C7  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.02191387964
    D  =D3*C6   <- as written in D7  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.06202209963
    E  =E6*E3   <- as written in E7  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.05340791913
[8] A="Average increase in life satisfaction score per participant compared to control directly post-treatment" | F="CEP Discussion Paper - A Local Community Course that Raises Mental Wellbeing and Pro-Sociality"
    B  ='Output of BA'!D3   <- as written in B8  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.1856632814
    C  ='Output of BA'!F3   <- as written in C8  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.3236982051
    D  ='Output of BA'!H3   <- as written in D8  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=1.110914922
    E  =D8   <- as written in E8  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=1.110914922
[9] A="Average increase in happiness score per participant compared to control directly post-treatment" | F="CEP Discussion Paper - A Local Community Course that Raises Mental Wellbeing and Pro-Sociality"
    B  ='Output of BA'!D4   <- as written in B9  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.151498575
    C  ='Output of BA'!F4   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.3076497847
    D  ='Output of BA'!H4   <- as written in D9  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=1.045746031
    E  =D9   <- as written in E9  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=1.045746031
[10] A="Yearly retention rate of benefits" [note] | F="Subjective estimate"
    B:E  ='Subjective CEA inputs'!J3   <- as written in B10  fmt 0.00
        values: B=0.3, C=0.5, D=0.725, E=0.75
[11] A="Total DALYs-equivalent averted per participant" | F="Calculation"
    B:E  =1/(1-B10)*B7*(1+B10)/2   <- as written in B11  fmt 0.00
        values: B=0.01062652884, C=0.03287081946, D=0.1945238579, E=0.1869277169
[12] A="Total equivalent years of severe major depression averted per participant" | F="Calculation"
    B:E  =B$11/$C$5   <- as written in B12  fmt 0.00
        values: B=0.01614973987, C=0.04995565267, D=0.2956289634, E=0.2840846762
[13] A="Total life satisfaction point years gained per participant" | F="Calculation"
    B:E  =1/(1-B10)*B8*(1+B10)/2   <- as written in B13  fmt 0.00
        values: B=0.1724016184, C=0.4855473076, D=3.484233166, E=3.888202228
[14] A="Total happiness point years gained per participant" | F="Calculation"
    B:E  =1/(1-B10)*B9*(1+B10)/2   <- as written in B14  fmt 0.00
        values: B=0.1406772483, C=0.461474677, D=3.279839826, E=3.66011111
[16] A="Number of course participants"
[17] A="Projected course participants in 2019" | F="AfH growth model v2"
    C  entered values: C=2044  fmt #,##0
[18] A="Projected course participants in 2020" | F="AfH growth model v2"
    C  entered values: C=3000  fmt #,##0
[19] A="Projected course participants in 2021" | F="AfH growth model v2"
    C  entered values: C=4650  fmt #,##0
[20] A="Projected course participants in 2022" | F="AfH growth model v2"
    C  entered values: C=8000  fmt #,##0
[21] A="Projected course participants in 2023 (and beyond)" | F="AfH growth model v2"
    C  entered values: C=10200  fmt #,##0
[22] A="Extra course participants through scale-up funding in 2020" | F="Calculation"
    C  =C18-C$17   <- as written in C22  fmt #,##0
        values: C=956
[23] A="Extra course participants through scale-up funding in 2021" | F="Calculation"
    C  =C19-C$17   <- as written in C23  fmt #,##0
        values: C=2606
[24] A="Extra course participants through scale-up funding in 2022" | F="Calculation"
    C  =C20-C$17   <- as written in C24  fmt #,##0
        values: C=5956
[25] A="Yearly extra course participants through scale-up funding from 2023" | F="Calculation"
    C  =C21-C$17   <- as written in C25  fmt #,##0
        values: C=8156
[26] A="Proportion of participants completing the course" | F="Discussion with AfH 22-10"
    B:D  entered values: B=0.5, C=0.7, D=0.8
    E  =C26   <- as written in E26
        values: E=0.7
[28] A="Costs of scale-up"
[29] A="Budgeted scale-up funding (GBP)" | F="AfH growth model v2"
    C  entered values: C=1000000  fmt #,##0
[30] A="GBP to USD"
    C  entered values: C=1.2911
    F  =HYPERLINK("https://www.poundsterlinglive.com/best-exchange-rates/british-pound-to-us-dollar-exchange-rate-on-2019-12-01","poundsterlinglive.com")   <- as written in F30
        values: F=poundsterlinglive.com
[31] A="Budgeted scale-up funding (USD)" | F="AfH growth model v2"
    C  =C29*C30   <- as written in C31  fmt #,##0
        values: C=1291100
[33] A="Discount - accuracy of AfH planning" [note] | F="Subjective estimate"
    B:E  ='Subjective CEA inputs'!J4   <- as written in B33
        values: B=0.45, C=0.725, D=1, E=0.725
[34] A="Yearly discount rate - inherent uncertainty of prediction" [note] | F="Subjective estimate"
    B:E  ='Subjective CEA inputs'!J5   <- as written in B34
        values: B=0.275, C=0.125, D=0.05, E=0.125
[35] A="Yearly discount rate - chance of other funder facilitating scale-up" [note] | F="Subjective estimate"
    B:E  ='Subjective CEA inputs'!J6   <- as written in B35
        values: B=0.4, C=0.25, D=0.15, E=0.15
[36] A="Total extra course participants through scale-up funding" | F="Calculation"
    B:E  =B33*(exp(-B34)*$C22+exp(-B34*2)*$C23+exp(-B34*3)*$C24+$C25*(exp(-B35)+exp(-B35*2)+exp(-B35*3)+exp(-(B34+B35)*3)/(exp(B34+B35)-1)))   <- as written in B36  fmt 0
        values: B=7895.211066, C=20254.82971, D=46873.33799, E=26477.86797
[38] A="Cost per DALY-equivalent averted (USD)" | F="Calculation"
    B:E  =$C$31/(B36*B$26*B$11)   <- as written in B38  fmt 0
        values: B=30777.59688, C=2770.273922, D=176.9991325, E=372.6534336
[39] A="Cost per equivalent of a year of severe major depressive disorder prevented (USD)" | F="Calculation"
    B:E  =B38*$C$5   <- as written in B39  fmt 0
        values: B=20251.65875, C=1822.840241, D=116.4654292, E=245.2059593
[40] A="Cost per happiness point year gain (USD)" | F="Calculation"
    B:E  =$C$31/(B36*B$26*B$14)   <- as written in B40  fmt 0
        values: B=2324.88924, C=197.3264807, D=10.49763279, E=19.03200571
[41] A="Cost per life satisfaction point year gain (USD)" | F="Calculation"
    B:E  =$C$31/(B36*B$26*B$13)   <- as written in B41  fmt 0
        values: B=1897.076279, C=187.5433609, D=9.88181688, E=17.91554335
```
