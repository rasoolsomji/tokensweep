# Adherence adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adherence in trials underlying Kremer et al. meta-analysis vs. Uduma"
[3] A="Weighted average adherence in Kremer et al. meta-analysis trials (pp)"
    B  =B110   <- as written in B3  fmt 0%
        values: B=0.4709640988
[5] A="Uduma adherence adjustment" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[6] A="Estimate based on Pickering et al. 2019"
[7] A="Adherence in Pickering et al. 2019 (free chlorine rate of samples, point-of-collection)" [note]
    B  =0.8   <- as written in B7  fmt 0%
        values: B=0.8
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[8] A="Adjustment for point-of-collection vs. household-level testing (from EvAc data)" [note]
    B:D  entered values: B=0.82, C=0.82, D=0.82  fmt #,##0.00
[9] A="Adherence, adjusted"
    B:D  =B7*B8   <- as written in B9  fmt 0%
        values: B=0.656, C=0.656, D=0.656
[10] A="Estimate based on ILC Kenya pilot 2022-02"
[11] A="% of households testing positive for FCR" [note]
    B:D  entered values: B=0.68, C=0.68, D=0.68  fmt 0%
[12] A="Total adherence rates"
[13] A="Weight assigned to Pickering et al. 2019 estimate"
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt 0%
[14] A="Weight asigned to Kenya pilot 2022 estimate"
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt 0%
[15] A="Total adherence rates for ILC from previous studies"
    B:D  =AVERAGE.WEIGHTED(B9, B13, B11, B14)   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt 0%
        values: B=0.668, C=0.668, D=0.668
[16] A="Adjustment for implementation at scale" [note]
    B:D  entered values: B=-0.1, C=-0.1, D=-0.1  fmt 0%
[17] A="Adjusted adherence rate for ILC, Uduma"
    B:D  =sum(B15*(1+B16))   <- as written in B17  fmt 0%
        values: B=0.6012, C=0.6012, D=0.6012
[18] A="Counterfactual adherence rates"
    B:D  =B32   <- as written in B18  fmt 0%
        values: B=0.1076421006, C=0.03464210059, D=0.06864210059
[19] A="Increase in chlorination rates as a result of implementing ILC (percentage points)"
    B:D  =B17-B18   <- as written in B19  fmt 0%
        values: B=0.4935578994, C=0.5665578994, D=0.5325578994
[20] A="Overall adherence adjustment"
    B:D  =B19/$B$3   <- as written in B20  fmt #,##0.00
        values: B=1.047973509, C=1.202974708, D=1.130782369
[22] A="Uduma counterfactual water treatment rates" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[23] A="DHS estimates"
[24] A="Self-reported water treatment rate, all "appropriate" methods, DHS, rural areas only" [note]
    B:D  entered values: B=0.161, C=0.015, D=0.083  fmt 0%
[25] A="Adjustment for self-report bias, DHS" [note]
    B:D  =($B$113-1)   <- as written in B25  fmt 0%
        values: B=-0.3333333333, C=-0.3333333333, D=-0.3333333333
[26] A="Adjusted counterfactual water treatment rate"
    B:D  =SUM(B24*(1+B25))   <- as written in B26  fmt 0%
        values: B=0.1073333333, C=0.01, D=0.05533333333
[27] A="Estimates from Evidence Action programs"
[28] A="Adjusted counterfactual water treatment rate for DSW in Kenya / Malawi / Uganda"
    B:D  =AVERAGE($B$84:$D$84)   <- as written in B28  fmt 0%
        values: B=0.1085684024, C=0.1085684024, D=0.1085684024
[29] A="Total counterfactual adherence rates"
[30] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=0.75, C=0.75, D=0.75  fmt 0%
[31] A="Weight assigned to Evidence Action estimates" [note]
    B:D  entered values: B=0.25, C=0.25, D=0.25  fmt 0%
[32] A="Total counterfactual adherence rate"
    B:D  =AVERAGE.WEIGHTED(B26, B30, B28, B31)   <- Google-only formula recovered from the export wrapper, as in B32; the stored result is all the export keeps  fmt 0%
        values: B=0.1076421006, C=0.03464210059, D=0.06864210059
[34] A="DSW adherence adjustment" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[35] A="% of households whose water tests positive for free chlorine" [note]
    B:D  entered values: B=0.45, C=0.56, D=0.6  fmt 0%
[36] A="% of households that self-report using dispensers" [note]
    B:D  entered values: B=0.6086, C=0.6137, D=0.6853  fmt 0%
[37] A="% of households that self-report using chlorination methods other than dispensers" [note]
    B:D  entered values: B=0.0092, C=0.0093, D=0.0043  fmt 0.0%
[38] A="% of households that self-report chlorinating water"
    B:D  =B36+B37   <- as written in B38  fmt 0%
        values: B=0.6178, C=0.623, D=0.6896
[39] A="% of households whose water tests positive for total chlorine" [note]
    B:D  entered values: B=0.49, C=0.6, D=0.65  fmt 0%
[40] A="Adjustment for self-report bias" [note]
    B:D  =B39/B38   <- as written in B40  fmt #,##0.00
        values: B=0.7931369375, C=0.963081862, D=0.942575406
[41] A="% of chlorinated water that was chlorinated via dispensers use"
    B:D  =B36/(B36+B37)   <- as written in B41  fmt 0%
        values: B=0.9851084493, C=0.9850722311, D=0.9937645012
[42] A="% of households using a water point with a dispenser that use dispensers"
    B:D  =B35*B41   <- as written in B42  fmt 0%
        values: B=0.4432988022, C=0.5516404494, D=0.5962587007
[43] A="% of households that would treat water in the absence of dispensers"
    B:D  =B90   <- as written in B43  fmt 0%
        values: B=0.0984142, C=0.0923727, D=0.08519211
[44] A="% of households that self-report non-dispenser water treatment" [note]
    B:D  entered values: B=0.0406, C=0.0261, D=0.0071  fmt 0%
[45] A="% of households that use non-dispenser water treatment, adjusted for self-report bias"
    B:D  =B44*B40   <- as written in B45  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[46] A="Increase in water treatment as a result of dispensers (pp)" [note]
    B:D  =B42-(B43+B45)   <- as written in B46  fmt 0%
        values: B=0.3126832425, C=0.4341313128, D=0.5043743053
[47] A="Adherence adjustment for DSW"
    B  =B46/B$3   <- as written in B47  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.6639216096
    C  =C46/B$3   <- as written in C47  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.9217927947
    D  =D46/B$3   <- as written in D47  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.070940028
[49] A="Uduma counterfactual adherence adjustment" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[50] A="DHS estimates"
[51] A="Self-reported water treatment rate, all "appropriate" methods, DHS, rural areas only" [note]
    B:D  entered values: B=0.161, C=0.015, D=0.083  fmt 0%
[52] A="Adjustment for self-report bias, DHS" [note]
    B:D  =($B$113-1)   <- as written in B52  fmt 0%
        values: B=-0.3333333333, C=-0.3333333333, D=-0.3333333333
[53] A="Adjusted counterfactual water treatment rate"
    B:D  =SUM(B51*(1+B52))   <- as written in B53  fmt 0%
        values: B=0.1073333333, C=0.01, D=0.05533333333
[54] A="Estimates from Evidence Action programs"
[55] A="Adjusted counterfactual water treatment rate for DSW in Kenya / Malawi / Uganda"
    B:D  =B$84   <- as written in B55  fmt 0%
        values: B=0.08701075717, C=0.125118114, D=0.1135763359
[56] A="Total counterfactual adherence rates"
[57] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=0.75, C=0.75, D=0.75  fmt 0%
[58] A="Weight assigned to Evidence Action estimates" [note]
    B:D  entered values: B=0.25, C=0.25, D=0.25  fmt 0%
[59] A="Total counterfactual adherence rate"
    B:D  =AVERAGE.WEIGHTED(B53, B57, B55, B58)   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  fmt 0%
        values: B=0.1022526893, C=0.0387795285, D=0.06989408397
[61] A="Calculations for counterfactual water treatment - Evidence Action ILC" [note] | B="Kenya" | C="Uganda" | D="Malawi"
[62] A="DSW baseline survey / Kenya ILC pilot"
[63] A="Self-reported water treatment rate, all methods"
    B:D  entered values: B=0.103, C=0.0872, D=0  fmt 0.0%
[64] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =5.6%   <- as written in B64  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.056
    C  =0.0256+0.0051   <- as written in C64  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[65] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B  =3.5%   <- as written in B65  fmt 0.0%
        values: B=0.035
    C  entered values: C=0.0154  fmt 0.0%
[66] A="Adjustment for self-report bias"
    B:C  =B65/B64   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.625, C=0.5016286645
    D  =D40   <- as written in D66  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[67] A="Adjusted counterfactual water treatment rate, all methods"
    B:D  =B63*B66   <- as written in B67  fmt 0.0%
        values: B=0.064375, C=0.04374201954, D=0
[68] A="DHS estimate"
[69] A="Self-reported water treatment rate, all "appropriate" methods, DHS, region DSW plans to work in" [note]
    B,D  entered values: B=0.628, D=0.327  fmt 0.0%
    C  =average(average(37.7%,45.3%),31.1%)   <- as written in C69  fmt 0.0%
        values: C=0.363
[70] A="% of people treating water, country, total" [note]
    B:D  entered values: B=0.445, C=0.518, D=0.262  fmt 0.0%
[71] A="% of people treating water, rural" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[72] A="Adjustment for DSW targeting rural areas"
    B:D  =B71/B70   <- as written in B72  fmt #,##0.00
        values: B=0.993258427, C=0.8532818533, D=1.041984733
[73] A="Adjustment for self-report bias, DHS" [note]
    B:D  =$B$113   <- as written in B73  fmt #,##0.00
        values: B=0.6666666667, C=0.6666666667, D=0.6666666667
[74] A="[Kenya only] Water treatment due to DSW implementation during DHS survey (pp)" [note]
    B  =1/(0.75*48)*B$46   <- as written in B74  fmt 0.00%
        values: B=0.008685645626
    C:D  entered values: C=0, D=0  fmt 0%
[75] A="Adjusted counterfactual water treatment rate, rural, all "appropriate" methods"
    B:D  =B69*B73*B72-B74   <- as written in B75  fmt 0.0%
        values: B=0.4071585491, C=0.2064942085, D=0.2271526718
[76] A="[Kenya only] Kremer et al 2022 control group follow-up estimate"
[77] A="[Kenya only] Self-reported water treatment rate, estimated appropriate methods" [note]
    B  =0.173*(1-0.1)   <- as written in B77  fmt 0%
        values: B=0.1557
[78] A="[Kenya only] Adjustment for self-report bias" [note]
    B  =0.219/0.85   <- as written in B78  fmt #,##0.00
        values: B=0.2576470588
[79] A="[Kenya only] Adjusted counterfactual water treatment rate"
    B  =B77*B78   <- as written in B79  fmt 0.0%
        values: B=0.04011564706
[80] A="Overall weighted estimate"
[81] A="Weight assigned to ILC baseline estimate" [note]
    B:D  entered values: B=10, C=1, D=1  fmt #,##0
[82] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1  fmt #,##0
[83] A="[Kenya only] Weight assigned to Kremer et al control group follow-up estimate"
    B:D  entered values: B=2, C=0, D=0  fmt #,##0
[84] A="Adjusted counterfactual water treatment rate, weighted average of estimates"
    B:D  =(B67*B81+B75*B82+B79*B83)/(B81+B82+B83)   <- as written in B84  fmt 0.0%
        values: B=0.08701075717, C=0.125118114, D=0.1135763359
[86] A="Calculations for counterfactual water treatment - Evidence Action dispensers (DSW)" [note] | B="Kenya" [note] | C="Uganda" | D="Malawi" [note]
[87] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =0.1052+0.0023+0.0008   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1083
    C  =0.0256+0.0051   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[88] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B:C  entered values: B=0.098, C=0.0154  fmt 0.0%
[89] A="Adjustment for self-report bias, DSW data"
    B:C  =B88/B87   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9048938135, C=0.5016286645
    D  =D40   <- as written in D89  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[90] A="Adjusted counterfactual water treatment rate, weighted average of estimates" [note]
    B:D  entered values: B=0.0984142, C=0.0923727, D=0.08519211  fmt 0.0%
[92] A="Water treatment coverage in Kremer et al. trials"
[93] A="Kremer et al. trial water/chlorine treatment data" | B="Baseline water treatment (%)" | C="Adjustment for self-report bias" | D="Intervention chlorine coverage" | E="Adjusted study weight" | F="Chlorine tested at"
[94] A="Reller 2003" | B="(no data)" | F="Household" [note]
    D  =average(0.36,0.44)   <- as written in D94  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.4
    E  ='Mortality effect'!Q5   <- as written in E94  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02053813472
[95] A="Boisson 2013" | F="Household" [note]
    B,D  entered values: B=0.44, D=0.32  fmt 0%
    C  =average($B$73:$D$73)   <- as written in C95  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.6666666667
    E  ='Mortality effect'!Q6   <- as written in E95  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0129467747
[96] A="Luby 2018" | F="Household" [note]
    B  =(4/1382)   <- as written in B96  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.002894356006
    C  =C97   <- as written in C96  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.78,0.84)   <- as written in D96  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.81
    E  ='Mortality effect'!Q7   <- as written in E96  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2860315298
[97] A="Null 2018" | F="Household" [note]
    B  entered values: B=0.13  fmt 0%
    C  =average($B$66, B$89:$D$89)   <- as written in C97  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.39, 0.23)   <- as written in D97  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.31
    E  ='Mortality effect'!Q8   <- as written in E97  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.4275814251
[98] A="Humphrey 2019" | F="Household" [note]
    B  =90/667   <- as written in B98  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1349325337
    C  =average($B$73:$D$73)   <- as written in C98  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.6666666667
    D  =average(0.58, 0.87*C98)   <- as written in D98  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.58
    E  ='Mortality effect'!Q9   <- as written in E98  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2529021356
[99] A="Weighted average"
    B:C  =SUMPRODUCT(B94:B98,$E$94:$E$98)   <- as written in B99  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09623476916, C=0.7078213017
    D  =SUMPRODUCT(D94:D98,E94:E98)   <- as written in D99  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5232772414
[101] A="Calculations to estimate increase in water treatment as a result of intervention" | C="Notes"
[102] A="% of households that use non-dispenser water treatment, adjusted for self-report bias" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B45:D45)   <- as written in B102  fmt 0%
        values: B=0.02134336055
[103] A="% of households that would treat water in the absence of dispensers" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B43:D43)   <- as written in B103  fmt 0%
        values: B=0.09199300333
[104] A="Proportion of baseline water treatment that is displaced by chlorine intervention" | C="Calc"
    B  =1-(B102/B103)   <- as written in B104  fmt 0%
        values: B=0.767989306
[105] A="% of households self-reporting treating water at baseline" | C="Weighted average, see above"
    B  =B99   <- as written in B105  fmt 0%
        values: B=0.09623476916
[106] A="Adjustment for self-report bias" | C="Weighted average, see above"
    B  =C99   <- as written in B106  fmt #,##0.00
        values: B=0.7078213017
[107] A="% of households treating water at baseline, adjusted for self-report bias" | C="Calc"
    B  =B105*B106   <- as written in B107  fmt 0%
        values: B=0.06811701958
[108] A="% of households that displace baseline water treatment with chlorine" | C="Calc"
    B  =B107*B104   <- as written in B108  fmt 0%
        values: B=0.05231314259
[109] A="Intervention chlorine coverage (minus counterfactual chlorine coverage)" | C="Weighted average, see above"
    B  =D99   <- as written in B109  fmt 0%
        values: B=0.5232772414
[110] A="Increase in water treatment as a result of intervention (pp)" | C="Calc"
    B  =B109-B108   <- as written in B110  fmt 0%
        values: B=0.4709640988
[112] A="Adjustment to compare DHS standard practice data to CEA point-in-time data"
[113] A="Ratio between (i) % HH testing positive for chlorine and (ii) % of HH self reporting "ever treating" their water" | C="(i) % HH testing positive for chlorine is based on the following sentence: "too few samples of water were tested for free chlorine to objectively validate water chlorination. Of the 752 water samples from WASH households that were tested at 12 months, only 438 (58%) had more than 0·1 parts per million of free chlorine." (ii) % of HH self reporting "ever treating" their water is based on WASH group…"
    B  =0.58/(0.87)   <- as written in B113  fmt #,##0.00
        values: B=0.6666666667
```
