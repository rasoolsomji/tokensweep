# Adherence adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adherence in trials underlying Kremer et al. meta-analysis vs. DSW and ILC"
[3] A="Weighted average adherence in Kremer et al. meta-analysis trials (pp)"
    B  =B117   <- as written in B3  fmt 0%
        values: B=0.4680983008
[4] F="MC best guess"
[5] A="Vouchers for water treatment adherence adjustment" | B="Best guess" | C="Dupas et al 2021 (Malawi)" | D="Dupas et al 2016 (Kenya)" | E="Notes" | F="Best guess" | G="Dupas et al 2021 (Malawi)" | H="Dupas et al 2016 (Kenya)"
[6] A="Recipient HH baseline chlorine use" | E="Direct chlorine test data only available for Dupas et al 2021, so assuming similar rates across all scenarios. We use this indicator instead of self-reported chlorine use due to potential social desirability bias (see note)." [note]
    B  =C6   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.047
    C,G  entered values: C=0.047, G=0.047  fmt 0.0%
    D  =C6   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.047
    H  =average(B71,B97)   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.09264367184
    F  EMPTY (no value, no formula)
[7] A="Recipient HH positive chlorine test at follow-up" | E="Dupas et al 2021: Calc based on control group mean + pooled coupon effect Best guess: simple mean averaged of Dupas et al 2021 and Dupas et al 2016"
    B  =average(C7:D7)   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3205
    C,G  =26.5%+C6   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.312, G=0.312
    D,H  entered values: D=0.329, H=0.329  fmt 0.0%
    F  EMPTY (no value, no formula)
[8] A="Recipient HH estimated use at follow-up attributable to intervention (pp)" | E="Calc"
    B:D,G:H  =B7-B6   <- as written in B8  fmt 0.0%
        values: B=0.2735, C=0.265, D=0.282, G=0.265, H=0.2363563282
    F  EMPTY (no value, no formula)
[9] A="Recipient HH ever gave WaterGuard and/or voucher away" | E="Best guess: simple mean averaged of Dupas et al 2021 and Dupas et al 2016"
    B  =average(C9:D9)   <- as written in B9  fmt 0.0%
        values: B=0.1805
    C:D,G:H  entered values: C=0.156, D=0.205, G=0.156, H=0.205  fmt 0.0%
    F  EMPTY (no value, no formula)
[10] A="Discount for lower frequency among non-vouchers receipients"
    G:H  entered values: G=0.7, H=0.7  fmt 0.0%
[11] A="Estimated WaterGuard use by non-recipient HH" | E="Calc based on guess that "ever gave WaterGuard away" implies use 50% of the time by non-recipient HH"
    B  =average(C11:D11)   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.09025
    C:D  =C9*0.5   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.078, D=0.1025
    G:H  =G9*G8*(1-G10)   <- as written in G11  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.012402, H=0.01453591418
    F  EMPTY (no value, no formula)
[12] A="Estimated overall increase in water treatment due to vouchers (pp)" | E="Calc"
    B,F  =average(C12:D12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.36375, F=0.2641471212
    C:D,G:H  =C8+C11   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.343, D=0.3845, G=0.277402, H=0.2508922423
[13] A="Adherence adjustment for vouchers" | E="Calc"
    B,F  =B12/$B$3   <- as written in B13  fmt #,##0.00
        values: B=0.7770803683, F=0.5642983978
[15] A="DSW adherence adjustment" | B="Kenya" | C="Uganda" | D="Malawi"
[16] A="% of households whose water tests positive for free chlorine" [note]
    B:D  entered values: B=0.45, C=0.56, D=0.6  fmt 0%
[17] A="% of households that self-report using dispensers" [note]
    B:D  entered values: B=0.6086, C=0.6137, D=0.6853  fmt 0%
[18] A="% of households that self-report using chlorination methods other than dispensers" [note]
    B:D  entered values: B=0.0092, C=0.0093, D=0.0043  fmt 0.0%
[19] A="% of households that self-report chlorinating water"
    B:D  =B17+B18   <- as written in B19  fmt 0%
        values: B=0.6178, C=0.623, D=0.6896
[20] A="% of households whose water tests positive for total chlorine" [note]
    B:D  entered values: B=0.49, C=0.6, D=0.65  fmt 0%
[21] A="Adjustment for self-report bias" [note]
    B:D  =B20/B19   <- as written in B21  fmt #,##0.00
        values: B=0.7931369375, C=0.963081862, D=0.942575406
[22] A="% of chlorinated water that was chlorinated via dispensers use"
    B:D  =B17/(B17+B18)   <- as written in B22  fmt 0%
        values: B=0.9851084493, C=0.9850722311, D=0.9937645012
[23] A="% of households using a water point with a dispenser that use dispensers"
    B:D  =B16*B22   <- as written in B23  fmt 0%
        values: B=0.4432988022, C=0.5516404494, D=0.5962587007
[24] A="% of households that would treat water in the absence of dispensers"
    B:D  =B97   <- as written in B24  fmt 0%
        values: B=0.09841419916, C=0.125118114, D=0.1135763359
[25] A="% of households that self-report non-dispenser water treatment" [note]
    B:D  entered values: B=0.0406, C=0.0261, D=0.0071  fmt 0%
[26] A="% of households that use non-dispenser water treatment, adjusted for self-report bias"
    B:D  =B25*B21   <- as written in B26  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[27] A="Increase in water treatment as a result of dispensers (pp)" [note]
    B:D  =B23-B24+B26   <- as written in B27  fmt 0%
        values: B=0.3770859627, C=0.451658772, D=0.4893746502
[28] A="Adherence adjustment for DSW"
    B  =B27/B$3   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.805570031
    C  =C27/B$3   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.9648801785
    D  =D27/B$3   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.045452738
[30] A="ILC adherence adjustment" | B="Kenya" | C="Uganda" | D="Malawi"
[31] A="% of households that would treat water in the absence of ILC"
    B:D  =B71   <- as written in B31  fmt 0%
        values: B=0.08687314452, C=0.125118114, D=0.1135763359
[32] A="% of households that use non-ILC water treatment, adjusted for self-report bias"
    B:D  =B26   <- as written in B32  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[33] A="Estimate based on Pickering et al. 2019"
[34] A="Adherence in Pickering et al. 2019 (free chlorine rate of samples, point-of-collection)" [note]
    B  =0.8   <- as written in B34  fmt 0%
        values: B=0.8
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[35] A="Adjustment for point-of-collection vs. household-level testing (from EvAc data)" [note]
    B:D  entered values: B=0.82, C=0.82, D=0.82  fmt #,##0.00
[36] A="Adherence, adjusted"
    B:D  =B34*B35   <- as written in B36  fmt 0%
        values: B=0.656, C=0.656, D=0.656
[37] A="Increase in water treatment as a result of ILC (pp)"
    B:D  =B36-B31+B32   <- as written in B37  fmt 0%
        values: B=0.6013282151, C=0.5560183226, D=0.5491159495
[38] A="Estimate based on ILC Kenya pilot 2022-02"
[39] A="% of households testing positive for FCR" [note]
    B:D  entered values: B=0.68, C=0.68, D=0.68  fmt 0%
[40] A="Increase in water treatment as a result of ILC (pp)"
    B:D  =B39-B31+B32   <- as written in B40  fmt 0%
        values: B=0.6253282151, C=0.5800183226, D=0.5731159495
[41] A="Best guess estimate"
[42] A="Weight assigned to Pickering et al. 2019 estimate"
    B:D  entered values: B=1, C=1, D=1  fmt #,##0.0
[43] A="Weight assigned to Kenya pilot 2022-02 estimate"
    B:D  entered values: B=1, C=1, D=1  fmt #,##0.0
[44] A="Increase in water treatment as a result of dispensers (pp)" [note]
    B:D  =((B42*B37)+(B40*B43))/sum(B42:B43)   <- as written in B44  fmt 0%
        values: B=0.6133282151, C=0.5680183226, D=0.5611159495
[45] A="Best guess adherence adjustment for ILC"
    B:D  =B44/$B3   <- as written in B45  fmt #,##0.00
        values: B=1.310255162, C=1.213459484, D=1.198713921
[48] A="Calculations for counterfactual water treatment in ILC" | B="Kenya" | C="Uganda" | D="Malawi"
[49] A="DSW baseline survey / Kenya ILC pilot"
[50] A="Self-reported water treatment rate, all methods"
    B:D  entered values: B=0.103, C=0.0872, D=0  fmt 0.0%
[51] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =5.6%   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.056
    C  =0.0256+0.0051   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[52] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B  =3.5%   <- as written in B52  fmt 0.0%
        values: B=0.035
    C  entered values: C=0.0154  fmt 0.0%
[53] A="Adjustment for self-report bias"
    B:C  =B52/B51   <- as written in B53  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.625, C=0.5016286645
    D  =D21   <- as written in D53  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[54] A="Adjusted counterfactual water treatment rate, all methods"
    B:D  =B50*B53   <- as written in B54  fmt 0.0%
        values: B=0.064375, C=0.04374201954, D=0
[55] A="DHS estimate"
[56] A="Self-reported water treatment rate, all "appropriate" methods, DHS, region DSW plans to work in" [note]
    B,D  entered values: B=0.628, D=0.327  fmt 0.0%
    C  =average(average(37.7%,45.3%),31.1%)   <- as written in C56  fmt 0.0%
        values: C=0.363
[57] A="% of people treating water, country, total" [note]
    B:D  entered values: B=0.445, C=0.518, D=0.262  fmt 0.0%
[58] A="% of people treating water, rural" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[59] A="Adjustment for DSW targeting rural areas"
    B:D  =B58/B57   <- as written in B59  fmt #,##0.00
        values: B=0.993258427, C=0.8532818533, D=1.041984733
[60] A="Adjustment for self-report bias, DHS" [note]
    B  =$B$120   <- as written in B60  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.6666666667
    C:D  =average($B$120)   <- as written in C60  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6666666667, D=0.6666666667
[61] A="[Kenya only] Water treatment due to DSW implementation during DHS survey (pp)" [note]
    B  =1/(0.75*48)*B$27   <- as written in B61  fmt 0.00%
        values: B=0.01047461008
    C:D  entered values: C=0, D=0  fmt 0%
[62] A="Adjusted counterfactual water treatment rate, rural, all "appropriate" methods"
    B:D  =B56*B60*B59-B61   <- as written in B62  fmt 0.0%
        values: B=0.4053695847, C=0.2064942085, D=0.2271526718
[63] A="[Kenya only] Kremer et al 2022 control group follow-up estimate"
[64] A="[Kenya only] Self-reported water treatment rate, estimated appropriate methods" [note]
    B  =0.173*(1-0.1)   <- as written in B64  fmt 0%
        values: B=0.1557
[65] A="[Kenya only] Adjustment for self-report bias" [note]
    B  =0.219/0.85   <- as written in B65  fmt #,##0.00
        values: B=0.2576470588
[66] A="[Kenya only] Adjusted counterfactual water treatment rate"
    B  =B64*B65   <- as written in B66  fmt 0.0%
        values: B=0.04011564706
[67] A="Overall weighted estimate"
[68] A="Weight assigned to ILC baseline estimate" [note]
    B:D  entered values: B=10, C=1, D=1  fmt #,##0
[69] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1  fmt #,##0
[70] A="[Kenya only] Weight assigned to Kremer et al control group follow-up estimate"
    B:D  entered values: B=2, C=0, D=0  fmt #,##0
[71] A="Adjusted counterfactual water treatment rate, weighted average of estimates"
    B:D  =(B54*B68+B62*B69+B66*B70)/(B68+B69+B70)   <- as written in B71  fmt 0.0%
        values: B=0.08687314452, C=0.125118114, D=0.1135763359
[73] A="Calculations for counterfactual water treatment in DSW" | B="Kenya" [note] | C="Uganda" | D="Malawi" [note]
[74] A="DSW baseline estimate"
[75] A="Self-reported water treatment rate, all methods"
    B  =29.4%   <- as written in B75  fmt 0.0%
        values: B=0.294
    C:D  entered values: C=0.0872, D=0  fmt 0.0%
[76] A="[Kenya only] Adjustment for concurrent WaterGuard intervention, and some communities having received the community engagement meetings at the time of the survey"
    B:D  entered values: B=0.9, C=1, D=1  fmt #,##0.00
[77] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =0.1052+0.0023+0.0008   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1083
    C  =0.0256+0.0051   <- as written in C77  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[78] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B:C  entered values: B=0.098, C=0.0154  fmt 0.0%
[79] A="Adjustment for self-report bias, DSW data"
    B:C  =B78/B77   <- as written in B79  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9048938135, C=0.5016286645
    D  =D21   <- as written in D79  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[80] A="Adjusted counterfactual water treatment rate, all methods, DSW"
    B:D  =B75*B76*B79   <- as written in B80  fmt 0.0%
        values: B=0.239434903, C=0.04374201954, D=0
[81] A="DHS estimate"
[82] A="Self-reported water treatment rate, all "appropriate" methods, DHS, region DSW plans to work in" [note]
    B,D  entered values: B=0.628, D=0.327  fmt 0%
    C  =average(average(37.7%,45.3%),31.1%)   <- as written in C82  fmt 0%
        values: C=0.363
[83] A="% of people treating water, country, total" [note]
    B:D  entered values: B=0.445, C=0.518, D=0.262  fmt 0.0%
[84] A="% of people treating water, country, rural" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[85] A="Adjustment for DSW targeting rural areas" [note]
    B:D  =B84/B83   <- as written in B85  fmt #,##0.00
        values: B=0.993258427, C=0.8532818533, D=1.041984733
[86] A="Adjustment for self-report bias, DHS" [note]
    B:D  =$B$120   <- as written in B86  fmt #,##0.00
        values: B=0.6666666667, C=0.6666666667, D=0.6666666667
[87] A="[Kenya only] Water treatment due to DSW implementation during DHS survey (pp)" [note]
    B  =1/(0.75*48)*B$27   <- as written in B87  fmt 0.00%
        values: B=0.01047461008
    C:D  entered values: C=0, D=0  fmt 0%
[88] A="Adjusted counterfactual water treatment rate, rural, all "appropriate" methods, DHS"
    B:D  =B82*B86*B85   <- as written in B88  fmt 0.0%
        values: B=0.4158441948, C=0.2064942085, D=0.2271526718
[89] A="[Kenya only] Kremer et al 2022 control group follow-up estimate"
[90] A="[Kenya only] Self-reported water treatment rate, estimated appropriate methods" [note]
    B  =0.173*(1-0.1)   <- as written in B90  fmt 0%
        values: B=0.1557
[91] A="[Kenya only] Adjustment for self-report bias" [note]
    B  =0.21/0.85   <- as written in B91  fmt #,##0.00
        values: B=0.2470588235
[92] A="[Kenya only] Adjusted counterfactual water treatment rate"
    B  =B90*B91   <- as written in B92  fmt 0.0%
        values: B=0.03846705882
[93] A="Overall weighted estimate"
[94] A="Weight assigned to DSW baseline estimate" [note]
    B:D  entered values: B=2, C=1, D=1  fmt #,##0
[95] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1  fmt #,##0
[96] A="[Kenya only] Weight assigned to Kremer et al control group follow-up estimate"
    B:D  entered values: B=10, C=0, D=0  fmt #,##0
[97] A="Adjusted counterfactual water treatment rate, weighted average of estimates"
    B:D  =(B80*B94+B88*B95+B92*B96)/sum(B94:B96)   <- as written in B97  fmt 0.0%
        values: B=0.09841419916, C=0.125118114, D=0.1135763359
[99] A="Water treatment coverage in Kremer et al. trials"
[100] A="Kremer et al. trial water/chlorine treatment data" | B="Baseline water treatment (%)" | C="Adjustment for self-report bias" | D="Intervention chlorine coverage" | E="Adjusted study weight" | F="Chlorine tested at"
[101] A="Reller 2003" | B="(no data)" | F="Household" [note]
    D  =average(0.36,0.44)   <- as written in D101  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.4
    E  ='Mortality effect size'!Q4   <- as written in E101  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02053813472
[102] A="Boisson 2013" | F="Household" [note]
    B,D  entered values: B=0.44, D=0.32  fmt 0%
    C  =average($B$60:$D$60)   <- as written in C102  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.6666666667
    E  ='Mortality effect size'!Q5   <- as written in E102  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0129467747
[103] A="Luby 2018" | F="Household" [note]
    B  =(4/1382)   <- as written in B103  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.002894356006
    C  =C104   <- as written in C103  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.78,0.84)   <- as written in D103  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.81
    E  ='Mortality effect size'!Q6   <- as written in E103  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2860315298
[104] A="Null 2018" | F="Household" [note]
    B  entered values: B=0.13  fmt 0%
    C  =average($B$53, B$79:$D$79)   <- as written in C104  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.39, 0.23)   <- as written in D104  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.31
    E  ='Mortality effect size'!Q7   <- as written in E104  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.4275814251
[105] A="Humphrey 2019" | F="Household" [note]
    B  =90/667   <- as written in B105  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1349325337
    C  =average($B$60:$D$60)   <- as written in C105  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.6666666667
    D  =average(0.58, 0.87*C105)   <- as written in D105  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.58
    E  ='Mortality effect size'!Q8   <- as written in E105  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2529021356
[106] A="Weighted average"
    B:C  =SUMPRODUCT(B101:B105,$E$101:$E$105)   <- as written in B106  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09623476916, C=0.7078213017
    D  =SUMPRODUCT(D101:D105,E101:E105)   <- as written in D106  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5232772414
[108] A="Calculations to estimate increase in water treatment as a result of intervention" | C="Notes"
[109] A="% of households that use non-dispenser water treatment, adjusted for self-report bias" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B26:D26)   <- as written in B109  fmt 0%
        values: B=0.02134336055
[110] A="% of households that would treat water in the absence of dispensers" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B24:D24)   <- as written in B110  fmt 0%
        values: B=0.1123695497
[111] A="Proportion of baseline water treatment that is displaced by chlorine intervention" | C="Calc"
    B  =1-(B109/B110)   <- as written in B111  fmt 0%
        values: B=0.8100609942
[112] A="% of households self-reporting treating water at baseline" | C="Weighted average, see above"
    B  =B106   <- as written in B112  fmt 0%
        values: B=0.09623476916
[113] A="Adjustment for self-report bias" | C="Weighted average, see above"
    B  =C106   <- as written in B113  fmt #,##0.00
        values: B=0.7078213017
[114] A="% of households treating water at baseline, adjusted for self-report bias" | C="Calc"
    B  =B112*B113   <- as written in B114  fmt 0%
        values: B=0.06811701958
[115] A="% of households that displace baseline water treatment with chlorine" | C="Calc"
    B  =B114*B111   <- as written in B115  fmt 0%
        values: B=0.0551789406
[116] A="Intervention chlorine coverage (minus counterfactual chlorine coverage)" | C="Weighted average, see above"
    B  =D106   <- as written in B116  fmt 0%
        values: B=0.5232772414
[117] A="Increase in water treatment as a result of intervention (pp)" | C="Calc"
    B  =B116-B115   <- as written in B117  fmt 0%
        values: B=0.4680983008
[119] A="Adjustment to compare DHS standard practice data to CEA point-in-time data"
[120] A="Ratio between (i) % HH testing positive for chlorine and (ii) % of HH self reporting "ever treating" their water" | C="(i) % HH testing positive for chlorine is based on the following sentence: "too few samples of water were tested for free chlorine to objectively validate water chlorination. Of the 752 water samples from WASH households that were tested at 12 months, only 438 (58%) had more than 0·1 parts per million of free chlorine." (ii) % of HH self reporting "ever treating" their water is based on WASH group…"
    B  =0.58/(0.87)   <- as written in B120  fmt #,##0.00
        values: B=0.6666666667
```
