# Adherence adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adherence in trials underlying Kremer et al. meta-analysis vs. DSW and ILC" [note]
[3] A="Weighted average adherence in Kremer et al. meta-analysis trials (pp)"
    B  =B122   <- as written in B3  fmt 0%
        values: B=0.4708918106
[5] A="Vouchers for water treatment adherence adjustment" | B="Best guess" | C="Dupas et al 2021 (Malawi)" [note] | D="Dupas et al 2016 (Kenya)" [note] | E="Notes" | F="Best guess" | G="Dupas et al 2021 (Malawi)" | H="Dupas et al 2016 (Kenya)"
[6] A="Recipient HH baseline chlorine use" | E="Direct chlorine test data only available for Dupas et al 2021, so assuming similar rates across all scenarios. We use this indicator instead of self-reported chlorine use due to potential social desirability bias (see note)." [note]
    B  =C6   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.047
    C,G  entered values: C=0.047, G=0.047  fmt 0.0%
    D  =C6   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.047
    H  =average(B74,B102)   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.09340991013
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
        values: B=0.2735, C=0.265, D=0.282, G=0.265, H=0.2355900899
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
        values: G=0.012402, H=0.01448879053
    F  EMPTY (no value, no formula)
[12] A="Estimated overall increase in water treatment due to vouchers (pp)" | E="Calc"
    B,F  =average(C12:D12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.36375, F=0.2637404402
    C:D,G:H  =C8+C11   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.343, D=0.3845, G=0.277402, H=0.2500788804
[13] A="Adherence adjustment for vouchers" | E="Calc"
    B,F  =B12/$B$3   <- as written in B13  fmt #,##0.00
        values: B=0.7724704312, F=0.5600871246
[15] A="DSW adherence adjustment" | B="Kenya" | C="Uganda" | D="Malawi"
[16] A="% of households whose water tests positive for free chlorine" [note]
    B:D  entered values: B=0.517, C=0.564, D=0.597  fmt 0%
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
        values: B=0.5093010683, C=0.5555807384, D=0.5932774072
[24] A="Downward adjustment to account for lower adherence implied by alternative data sources" [note]
    B  entered values: B=-0.37  fmt 0%
    C:D  =$B24*(2/3)   <- as written in C24  fmt 0%
        values: C=-0.2466666667, D=-0.2466666667
[25] A="Adjusted % households chlorinating water (pp)"
    B:D  =B23*(1+B24)   <- as written in B25  fmt 0%
        values: B=0.320859673, C=0.4185374896, D=0.4469356468
[26] A="% of households that would treat water in the absence of dispensers"
    B:D  =B102   <- as written in B26  fmt 0%
        values: B=0.09968234396, C=0.09237270467, D=0.08519211196
[27] A="% of households that self-report non-dispenser water treatment" [note]
    B:D  entered values: B=0.0406, C=0.0261, D=0.0071  fmt 0%
[28] A="% of households that use non-dispenser water treatment, adjusted for self-report bias"
    B:D  =B27*B21   <- as written in B28  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[29] A="Increase in water treatment as a result of dispensers (pp)" [note]
    B:D  =B25-B26+B28   <- as written in B29  fmt 0%
        values: B=0.2533786887, C=0.3513012215, D=0.3684358202
[30] A="Adherence adjustment for DSW"
    B:D  =B29/$B$3   <- as written in B30  fmt #,##0.00
        values: B=0.5380825978, C=0.7460338311, D=0.7824213798
[32] A="ILC adherence adjustment" | B="Kenya" | C="Uganda" | D="Malawi"
[33] A="% of households that would treat water in the absence of ILC"
    B:D  =B74   <- as written in B33  fmt 0%
        values: B=0.0871374763, C=0.125118114, D=0.1135763359
[34] A="% of households that use non-ILC water treatment, adjusted for self-report bias"
    B:D  =B28   <- as written in B34  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[35] A="Estimate based on Pickering et al. 2019"
[36] A="Adherence in Pickering et al. 2019 (free chlorine rate of samples, point-of-collection)" [note]
    B  =0.8   <- as written in B36  fmt 0%
        values: B=0.8
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[37] A="Adjustment for point-of-collection vs. household-level testing (from EvAc data)" [note]
    B:D  entered values: B=0.82, C=0.82, D=0.82  fmt #,##0.00
[38] A="Adherence, adjusted"
    B:D  =B36*B37   <- as written in B38  fmt 0%
        values: B=0.656, C=0.656, D=0.656
[39] A="Increase in water treatment as a result of ILC (pp)"
    B:D  =B38-B33+B34   <- as written in B39  fmt 0%
        values: B=0.6010638834, C=0.5560183226, D=0.5491159495
[40] A="Estimate based on ILC Kenya pilot 2022-02"
[41] A="% of households testing positive for FCR" [note]
    B:D  entered values: B=0.68, C=0.68, D=0.68  fmt 0%
[42] A="Increase in water treatment as a result of ILC (pp)"
    B:D  =B41-B33+B34   <- as written in B42  fmt 0%
        values: B=0.6250638834, C=0.5800183226, D=0.5731159495
[43] A="Best guess estimate"
[44] A="Weight assigned to Pickering et al. 2019 estimate"
    B:D  entered values: B=1, C=1, D=1  fmt #,##0.0
[45] A="Weight assigned to Kenya pilot 2022-02 estimate"
    B:D  entered values: B=1, C=1, D=1  fmt #,##0.0
[46] A="Increase in water treatment as a result of dispensers (pp)" [note]
    B:D  =((B44*B39)+(B42*B45))/sum(B44:B45)   <- as written in B46  fmt 0%
        values: B=0.6130638834, C=0.5680183226, D=0.5611159495
[47] A="Best guess adherence adjustment for ILC"
    B:D  =B46/$B3   <- as written in B47  fmt #,##0.00
        values: B=1.301920886, C=1.20626078, D=1.191602693
[50] A="Calculations for counterfactual water treatment in ILC" | B="Kenya" | C="Uganda" | D="Malawi"
[51] A="DSW baseline survey / Kenya ILC pilot"
[52] A="Self-reported water treatment rate, all methods"
    B:D  entered values: B=0.103, C=0.0872, D=0  fmt 0.0%
[53] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =5.6%   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.056
    C  =0.0256+0.0051   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[54] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B  =3.5%   <- as written in B54  fmt 0.0%
        values: B=0.035
    C  entered values: C=0.0154  fmt 0.0%
[55] A="Adjustment for self-report bias"
    B:C  =B54/B53   <- as written in B55  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.625, C=0.5016286645
    D  =D21   <- as written in D55  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[56] A="Adjusted counterfactual water treatment rate, all methods"
    B:D  =B52*B55   <- as written in B56  fmt 0.0%
        values: B=0.064375, C=0.04374201954, D=0
[57] A="DHS estimate"
[58] A="Self-reported water treatment rate, all "appropriate" methods, DHS, region DSW plans to work in" [note]
    B,D  entered values: B=0.628, D=0.327  fmt 0.0%
    C  =average(average(37.7%,45.3%),31.1%)   <- as written in C58  fmt 0.0%
        values: C=0.363
[59] A="% of people treating water, country, total" [note]
    B:D  entered values: B=0.445, C=0.518, D=0.262  fmt 0.0%
[60] A="% of people treating water, rural" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[61] A="Adjustment for DSW targeting rural areas"
    B:D  =B60/B59   <- as written in B61  fmt #,##0.00
        values: B=0.993258427, C=0.8532818533, D=1.041984733
[62] A="Adjustment for self-report bias, DHS" [note]
    B  =$B$125   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.6666666667
    C:D  =average($B$125)   <- as written in C62  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6666666667, D=0.6666666667
[63] A="[Kenya only] Water treatment due to DSW implementation during DHS survey (pp)" [note]
    B  =1/(0.75*48)*B$29   <- as written in B63  fmt 0.00%
        values: B=0.007038296909
    C:D  entered values: C=0, D=0  fmt 0%
[64] A="Adjusted counterfactual water treatment rate, rural, all "appropriate" methods"
    B:D  =B58*B62*B61-B63   <- as written in B64  fmt 0.0%
        values: B=0.4088058978, C=0.2064942085, D=0.2271526718
[65] A="[Kenya only] Kremer et al 2022 control group follow-up estimate"
[66] A="[Kenya only] Self-reported water treatment rate, estimated appropriate methods" [note]
    B  =0.173*(1-0.1)   <- as written in B66  fmt 0%
        values: B=0.1557
[67] A="[Kenya only] Adjustment for self-report bias" [note]
    B  =0.219/0.85   <- as written in B67  fmt #,##0.00
        values: B=0.2576470588
[68] A="[Kenya only] Adjusted counterfactual water treatment rate"
    B  =B66*B67   <- as written in B68  fmt 0.0%
        values: B=0.04011564706
[70] A="Overall weighted estimate"
[71] A="Weight assigned to ILC baseline estimate" [note]
    B:D  entered values: B=10, C=1, D=1  fmt #,##0
[72] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1  fmt #,##0
[73] A="[Kenya only] Weight assigned to Kremer et al control group follow-up estimate"
    B:D  entered values: B=2, C=0, D=0  fmt #,##0
[74] A="Adjusted counterfactual water treatment rate, weighted average of estimates"
    B:D  =(B56*B71+B64*B72+B68*B73)/(B71+B72+B73)   <- as written in B74  fmt 0.0%
        values: B=0.0871374763, C=0.125118114, D=0.1135763359
[76] A="Calculations for counterfactual water treatment in DSW" | B="Kenya" [note] | C="Uganda" | D="Malawi" [note]
[77] A="DSW baseline estimate"
[78] A="Self-reported water treatment rate, all methods"
    B  =29.4%   <- as written in B78  fmt 0.0%
        values: B=0.294
    C:D  entered values: C=0.0872, D=0  fmt 0.0%
[79] A="[Kenya only] Adjustment for concurrent WaterGuard intervention, and some communities having received the community engagement meetings at the time of the survey"
    B:D  entered values: B=0.9, C=1, D=1  fmt #,##0.00
[80] A="% of households that self-report chlorinating water at baseline" | D="(no data)"
    B  =0.1052+0.0023+0.0008   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1083
    C  =0.0256+0.0051   <- as written in C80  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0307
[81] A="% of households with positive chlorine test at baseline" | D="(no data)"
    B:C  entered values: B=0.098, C=0.0154  fmt 0.0%
[82] A="Adjustment for self-report bias, DSW data"
    B:C  =B81/B80   <- as written in B82  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9048938135, C=0.5016286645
    D  =D21   <- as written in D82  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.942575406
[83] A="Adjusted counterfactual water treatment rate, all methods, DSW"
    B:D  =B78*B79*B82   <- as written in B83  fmt 0.0%
        values: B=0.239434903, C=0.04374201954, D=0
[84] A="DHS estimate"
[85] A="Self-reported water treatment rate, all "appropriate" methods, DHS, region DSW plans to work in" [note]
    B,D  entered values: B=0.628, D=0.327  fmt 0%
    C  =average(average(37.7%,45.3%),31.1%)   <- as written in C85  fmt 0%
        values: C=0.363
[86] A="% of people treating water, country, total" [note]
    B:D  entered values: B=0.445, C=0.518, D=0.262  fmt 0.0%
[87] A="% of people treating water, country, rural" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[88] A="Adjustment for DSW targeting rural areas" [note]
    B:D  =B87/B86   <- as written in B88  fmt #,##0.00
        values: B=0.993258427, C=0.8532818533, D=1.041984733
[89] A="Adjustment for self-report bias, DHS" [note]
    B:D  =$B$125   <- as written in B89  fmt #,##0.00
        values: B=0.6666666667, C=0.6666666667, D=0.6666666667
[90] A="[Kenya only] Water treatment due to DSW implementation during DHS survey (pp)" [note]
    B  =1/(0.75*48)*B$29   <- as written in B90  fmt 0.00%
        values: B=0.007038296909
    C:D  entered values: C=0, D=0  fmt 0%
[91] A="Adjusted counterfactual water treatment rate, rural, all "appropriate" methods, DHS"
    B:D  =B85*B89*B88   <- as written in B91  fmt 0.0%
        values: B=0.4158441948, C=0.2064942085, D=0.2271526718
[92] A="[Kenya only] Kremer et al 2022 control group follow-up estimate"
[93] A="[Kenya only] Self-reported water treatment rate, estimated appropriate methods" [note]
    B  =0.173*(1-0.1)   <- as written in B93  fmt 0%
        values: B=0.1557
[94] A="[Kenya only] Adjustment for self-report bias" [note]
    B  =0.219/0.85   <- as written in B94  fmt #,##0.00
        values: B=0.2576470588
[95] A="[Kenya only] Adjusted counterfactual water treatment rate" [note]
    B  =B93*B94   <- as written in B95  fmt 0.0%
        values: B=0.04011564706
[96] A="[Uganda and Malawi only] baseline water treatment data from DSW expansion areas" [note]
    C:D  entered values: C=0.076, D=0.071  fmt 0.00%
[97] A="Overall weighted estimate"
[98] A="Weight assigned to DSW baseline estimate" [note]
    B:D  entered values: B=2, C=1, D=1  fmt #,##0
[99] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1  fmt #,##0
[100] A="[Uganda and Malawi only] weight assigned to baseline water treatment data from DSW expansion areas" [note]
    B:D  entered values: B=0, C=4, D=4  fmt #,##0
[101] A="[Kenya only] Weight assigned to Kremer et al control group follow-up estimate"
    B:D  entered values: B=10, C=0, D=0  fmt #,##0
[102] A="Adjusted counterfactual water treatment rate, weighted average of estimates"
    B:D  =(B83*B98+B91*B99+B95*B101+B96*B100)/sum(B98:B101)   <- as written in B102  fmt 0.0%
        values: B=0.09968234396, C=0.09237270467, D=0.08519211196
[104] A="Water treatment coverage in Kremer et al. trials"
[105] A="Kremer et al. trial water/chlorine treatment data" | B="Baseline water treatment (%)" | C="Adjustment for self-report bias" | D="Intervention chlorine coverage" | E="Adjusted study weight" | F="Chlorine tested at"
[106] A="Reller 2003" | B="(no data)" | F="Household" [note]
    D  =average(0.36,0.44)   <- as written in D106  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.4
    E  ='Mortality effect size'!Q4   <- as written in E106  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02053813472
[107] A="Boisson 2013" | F="Household" [note]
    B,D  entered values: B=0.44, D=0.32  fmt 0%
    C  =average($B$62:$D$62)   <- as written in C107  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.6666666667
    E  ='Mortality effect size'!Q5   <- as written in E107  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0129467747
[108] A="Luby 2018" | F="Household" [note]
    B  =(4/1382)   <- as written in B108  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.002894356006
    C  =C109   <- as written in C108  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.78,0.84)   <- as written in D108  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.81
    E  ='Mortality effect size'!Q6   <- as written in E108  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2860315298
[109] A="Null 2018" | F="Household" [note]
    B  entered values: B=0.13  fmt 0%
    C  =average($B$55, B$82:$D$82)   <- as written in C109  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.743524471
    D  =average(0.39, 0.23)   <- as written in D109  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.31
    E  ='Mortality effect size'!Q7   <- as written in E109  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.4275814251
[110] A="Humphrey 2019" | F="Household" [note]
    B  =90/667   <- as written in B110  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1349325337
    C  =average($B$62:$D$62)   <- as written in C110  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.6666666667
    D  =average(0.58, 0.87*C110)   <- as written in D110  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.58
    E  ='Mortality effect size'!Q8   <- as written in E110  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2529021356
[111] A="Weighted average"
    B:C  =SUMPRODUCT(B106:B110,$E$106:$E$110)   <- as written in B111  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09623476916, C=0.7078213017
    D  =SUMPRODUCT(D106:D110,E106:E110)   <- as written in D111  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5232772414
[113] A="Calculations to estimate increase in water treatment as a result of intervention" | C="Notes"
[114] A="% of households that use non-dispenser water treatment, adjusted for self-report bias" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B28:D28)   <- as written in B114  fmt 0%
        values: B=0.02134336055
[115] A="% of households that would treat water in the absence of dispensers" | C="Using DSW data as proxy, simple mean of country-specific estimates"
    B  =average(B26:D26)   <- as written in B115  fmt 0%
        values: B=0.0924157202
[116] A="Proportion of baseline water treatment that is displaced by chlorine intervention" | C="Calc"
    B  =1-(B114/B115)   <- as written in B116  fmt 0%
        values: B=0.7690505414
[117] A="% of households self-reporting treating water at baseline" | C="Weighted average, see above"
    B  =B111   <- as written in B117  fmt 0%
        values: B=0.09623476916
[118] A="Adjustment for self-report bias" | C="Weighted average, see above"
    B  =C111   <- as written in B118  fmt #,##0.00
        values: B=0.7078213017
[119] A="% of households treating water at baseline, adjusted for self-report bias" | C="Calc"
    B  =B117*B118   <- as written in B119  fmt 0%
        values: B=0.06811701958
[120] A="% of households that displace baseline water treatment with chlorine" | C="Calc"
    B  =B119*B116   <- as written in B120  fmt 0%
        values: B=0.05238543078
[121] A="Intervention chlorine coverage (minus counterfactual chlorine coverage)" | C="Weighted average, see above"
    B  =D111   <- as written in B121  fmt 0%
        values: B=0.5232772414
[122] A="Increase in water treatment as a result of intervention (pp)" | C="Calc"
    B  =B121-B120   <- as written in B122  fmt 0%
        values: B=0.4708918106
[124] A="Adjustment to compare DHS standard practice data to CEA point-in-time data"
[125] A="Ratio between (i) % HH testing positive for chlorine and (ii) % of HH self reporting "ever treating" their water" | C="(i) % HH testing positive for chlorine is based on the following sentence: "too few samples of water were tested for free chlorine to objectively validate water chlorination. Of the 752 water samples from WASH households that were tested at 12 months, only 438 (58%) had more than 0·1 parts per million of free chlorine." (ii) % of HH self reporting "ever treating" their water is based on WASH group…"
    B  =0.58/(0.87)   <- as written in B125  fmt #,##0.00
        values: B=0.6666666667
```
