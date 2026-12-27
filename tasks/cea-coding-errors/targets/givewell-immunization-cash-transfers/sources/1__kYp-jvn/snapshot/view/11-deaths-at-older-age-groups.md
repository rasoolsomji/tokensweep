# Deaths at older age groups

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effect across age groups" | B="Factors affecting weighting of older vs. younger age groups highlighted in peach"
[2] B="Under 5, adjusted" | C="5-14 years" | D="15-49 years" | E="50 to 74 years"
[3] A="Probability of death from vaccine-preventable disease"
    B:E  =B38   <- as written in B3  fmt 0.00%
        values: B=0.007535264656, C=0.00118522687, D=0.001506724954, E=0.008492954913
[4] A="Percent vaccinated in Nigeria during time of IHME data" [note]
    B  ='Baseline vaccination coverage'!B26   <- as written in B4  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.818967665
    C  =B4*0.5   <- as written in C4  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.4094838325
    D  =B4*0.2   <- as written in D4  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.163793533
    E  =B4*0.1   <- as written in E4  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.0818967665
[5] A="Mortality from vaccine-preventable diseases for unvaccinated in Nigeria"
    B:E  =B3/((B4*B11)+(1-B4))   <- as written in B5  fmt 0.00%
        values: B=0.02331244598, C=0.001840121709, D=0.001707244171, E=0.008981788396
[6] A="Adjustment for higher child mortality in North West Nigeria, due to factors other than vaccination rates"
    B  ='CEA Main'!B18   <- as written in B6  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=1
    C  =B6   <- as written in C6  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=1
    D  =B6   <- as written in D6  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=1
    E  =B6   <- as written in E6  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=1
[7] A="Adjustment for lower probability of death in the future" [note]
    B:E  entered values: B=1, C=0.9, D=0.7, E=0.4  fmt #,##0.0
[8] A="Mortality from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:E  =B6*B5*B7   <- as written in B8  fmt 0.00%
        values: B=0.02331244598, C=0.001656109538, D=0.00119507092, E=0.003592715358
[9] A="Vaccine efficacy weighted by probability of death" [note]
    B:E  =B50   <- as written in B9  fmt 0.00
        values: B=0.6901556043, C=0.7258726942, D=0.5988744869, E=0.5550135306
[10] A="Adjustments for biomarkers, all-cause mortality, etc."
    B  ='CEA Main'!B9*'CEA Main'!B10/'CEA Main'!B11   <- as written in B10  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=1.197368421
    C  =B10   <- as written in C10  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=1.197368421
    D  =B10   <- as written in D10  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=1.197368421
    E  =B10   <- as written in E10  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=1.197368421
[11] A="Vaccine RR weighted by probability of death, with adjustments for biomarkers-cause mortality, etc."
    B:E  =1-(B10*B9)   <- as written in B11  fmt 0.00
        values: B=0.1736294738, C=0.1308629583, D=0.2829266013, E=0.3354443252
[12] A="Adjustment for long-term vaccine effectiveness" [note]
    B:E  entered values: B=1, C=0.9, D=0.6, E=0.3
[13] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:E  =B9*B12*B10   <- as written in B13  fmt 0.00
        values: B=0.8263705262, C=0.7822233376, D=0.4302440392, E=0.1993667025
[14] A="Vaccine RR weighted by probability of death, adjusted"
    B:E  =1-B13   <- as written in B14  fmt 0.00
        values: B=0.1736294738, C=0.2177766624, D=0.5697559608, E=0.8006332975
[15] A="NI effect size"
    B  ='CEA Main'!B23   <- as written in B15  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.07077168924
    C  =B15   <- as written in C15  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.07077168924
    D  =B15   <- as written in D15  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.07077168924
    E  =B15   <- as written in E15  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.07077168924
[16] A="Cohort"
    B  ='CEA Main'!B5   <- as written in B16  (pattern 1 of 4 in this row)
        values: B=1000
    C  =B16   <- as written in C16  (pattern 2 of 4 in this row)
        values: C=1000
    D  =B16   <- as written in D16  (pattern 3 of 4 in this row)
        values: D=1000
    E  =B16   <- as written in E16  (pattern 4 of 4 in this row)
        values: E=1000
[17] A="Deaths averted in cohort"
    B:E  =B16*B8*(1-B14)*B15   <- as written in B17  fmt 0.00
        values: B=1.363396654, C=0.09168101005, D=0.03638883089, E=0.05069148314
[18] A="Discount factor (with discount rate of 0.5%)" [note]
    B  =1   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=1
    C  =(1/(1+0.005))^average(5,14)   <- as written in C18  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=0.953723345
    D  =(1/(1+0.005))^average(15,49)   <- as written in D18  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=0.8524835823
    E  =(1/(1+0.005))^average(50,74)   <- as written in E18  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: E=0.7340137088
[19] A="Value of averting the death of an individual in this age group"
    B  ='Moral weights'!B2   <- as written in B19  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=117
    C  ='Moral weights'!B3   <- as written in C19  (pattern 2 of 4 in this row)  fmt 0.0
        values: C=134
    D  ='Moral weights'!B4   <- as written in D19  (pattern 3 of 4 in this row)  fmt 0.0
        values: D=104
    E  ='Moral weights'!B5   <- as written in E19  (pattern 4 of 4 in this row)  fmt 0.0
        values: E=42
[20] A="Adjustment for moral weights for older age groups" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0.0
[21] A="Total adjustment"
    B:E  =B18*B20   <- as written in B21  fmt 0.00
        values: B=1, C=0.953723345, D=0.8524835823, E=0.7340137088
[22] A="Total discounted deaths averted in cohort"
    B:E  =B21*B17   <- as written in B22  fmt 0.00
        values: B=1.363396654, C=0.08743831957, D=0.03102088091, E=0.03720824354
[23] A="Share of total"
    B:E  =B22/sum($B$22:$E$22)   <- as written in B23  fmt 0%
        values: B=0.8975241109, C=0.05756065179, D=0.02042104804, E=0.02449418929
[24] A="Have not updated this with Pakistan-specific estimates."
[26] A="Probability of death from vaccine-preventable diseases and etiologies (from "Probability of death" tab)"
[27] A="Disease"
    B:E  ='Probability of death'!H1   <- as written in B27
        values: B=Under 5, adjusted for etiological fracti…, C=5-14 years, D=15-49 years, E=50 to 74 years
[28] A="Lower respiratory infections (S.Pneumoniae)"
    B:E  ='Probability of death'!H5   <- as written in B28  fmt 0.00%
        values: B=0.00242772656, C=0.00028043941, D=0.0005250302121, E=0.003797623092
[29] A="Lower respiratory infections (HiB)"
    B:E  ='Probability of death'!H7   <- as written in B29  fmt 0.00%
        values: B=0.0001374184845, C=1.587392887e-05, D=2.971869125e-05, E=0.0002149597977
[30] A="Pneumococcal meningitis"
    B:E  ='Probability of death'!H8   <- as written in B30  fmt 0.00%
        values: B=0.0001393557104, C=2.744272385e-05, D=8.133176612e-05, E=0.0007171001634
[31] A="Whooping cough"
    B:E  ='Probability of death'!H9   <- as written in B31  fmt 0.00%
        values: B=0.0007471119274, C=9.057322586e-05, D=2.437594259e-05, E=4.82083297e-06
[32] A="Diphtheria"
    B:E  ='Probability of death'!H10   <- as written in B32  fmt 0.00%
        values: B=5.222325314e-06, C=3.130924888e-06, D=2.196109531e-06, E=1.112685586e-06
[33] A="Tetanus"
    B:E  ='Probability of death'!H11   <- as written in B33  fmt 0.00%
        values: B=3.939280081e-05, C=3.067422887e-05, D=0.0001606828209, E=0.0003936631526
[34] A="H influenzae type B meningitis"
    B:E  ='Probability of death'!H12   <- as written in B34  fmt 0.00%
        values: B=9.339562126e-05, C=2.198072621e-05, D=4.703246148e-05, E=9.074679508e-05
[35] A="Measles"
    B:E  ='Probability of death'!H13   <- as written in B35  fmt 0.00%
        values: B=0.00212867806, C=0.0004329899324, D=7.24e-05, E=6.85e-06
[36] A="Tuberculosis"
    B:E  ='Probability of death'!H14   <- as written in B36  fmt 0.00%
        values: B=0.0002709379832, C=6.863224309e-05, D=1.497166833e-05, E=6.762377086e-07
[37] A="Rotavirus"
    B:E  ='Probability of death'!H17   <- as written in B37  fmt 0.00%
        values: B=0.001546025184, C=0.0002134895261, D=0.0005489852813, E=0.003265402156
[38] A="Total"
    B:E  =sum(B28:B37)   <- as written in B38  fmt 0.00%
        values: B=0.007535264656, C=0.00118522687, D=0.001506724954, E=0.008492954913
[40] A="Weighted vaccine efficacy, risk reduction, and New Incentives effect size"
[41] D="Under 5, adjusted" | E="5-14 years" | F="15-49 years" | G="50 to 74 years" | H="Under 5, adjusted" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[42] A="Vaccine" | B="Vaccine efficacy (VE)" [note] | C="Risk reduction (RR, equals 1 - VE)" | D:G="Probability of death from diseases prevented by vaccine" | H:K="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[43] A="PCV vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B17   <- as written in B43  (pattern 1 of 4 in this row)
        values: B=0.58
    C  =1-B43   <- as written in C43  (pattern 2 of 4 in this row)
        values: C=0.42
    D:G  =B28+B30   <- as written in D43  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.00256708227, E=0.0003078821338, F=0.0006063619782, G=0.004514723256
    H:K  =D43/B$38   <- as written in H43  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.3406757941, I=0.259766414, J=0.4024370717, K=0.5315845076
[44] A="DTP vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B18   <- as written in B44  (pattern 1 of 4 in this row)
        values: B=0.84
    C  =1-B44   <- as written in C44  (pattern 2 of 4 in this row)
        values: C=0.16
    D:G  =B31+B32+B33   <- as written in D44  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.0007917270536, E=0.0001243783796, F=0.000187254873, G=0.0003995966712
    H:K  =D44/B$38   <- as written in H44  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1050695748, I=0.1049405669, J=0.1242793999, K=0.04705037001
[45] A="HiB vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B19   <- as written in B45  (pattern 1 of 4 in this row)
        values: B=0.82
    C  =1-B45   <- as written in C45  (pattern 2 of 4 in this row)
        values: C=0.18
    D:G  =B29+B34   <- as written in D45  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.0002308141058, E=3.785465507e-05, F=7.675115273e-05, G=0.0003057065928
    H:K  =D45/B$38   <- as written in H45  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.03063118766, I=0.03193874188, J=0.05093905994, K=0.03599531563
[46] A="Measles vaccine"
    B  ='Vaccine efficacy data'!B20   <- as written in B46  (pattern 1 of 4 in this row)
        values: B=0.9
    C  =1-B46   <- as written in C46  (pattern 2 of 4 in this row)
        values: C=0.1
    D:G  =B35   <- as written in D46  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.00212867806, E=0.0004329899324, F=7.24e-05, G=6.85e-06
    H:K  =D46/B$38   <- as written in H46  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2824954606, I=0.3653224065, J=0.04805123843, K=0.0008065508495
[47] A="BCG vaccine"
    B  ='Vaccine efficacy data'!B21   <- as written in B47  (pattern 1 of 4 in this row)
        values: B=0.85
    C  =1-B47   <- as written in C47  (pattern 2 of 4 in this row)
        values: C=0.15
    D:G  =B36   <- as written in D47  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.0002709379832, E=6.863224309e-05, F=1.497166833e-05, G=6.762377086e-07
    H:K  =D47/B$38   <- as written in H47  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.03595600095, I=0.05790641844, J=0.009936563598, K=7.962337201e-05
[48] A="Rotavirus vaccine"
    B  ='Vaccine efficacy data'!B22   <- as written in B48  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.46
    C  =1-B48   <- as written in C48  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.54
    D:G  =B37   <- as written in D48  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.001546025184, E=0.0002134895261, F=0.0005489852813, G=0.003265402156
    H:K  =D48/B$38   <- as written in H48  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2051719819, I=0.1801254524, J=0.3643566664, K=0.3844836325
[49] B="Under 5, adjusted" | C="5-14 years" | D="15-49 years" | E="50 to 74 years"
[50] A="Weighted VE"
    B:E  =sumproduct($B43:$B48,H43:H48)   <- as written in B50  fmt 0.00
        values: B=0.6901556043, C=0.7258726942, D=0.5988744869, E=0.5550135306
[51] A="Weighted RR"
    B:E  =sumproduct($C43:$C48,H43:H48)   <- as written in B51  fmt 0.00
        values: B=0.3098443957, C=0.2741273058, D=0.4011255131, E=0.4449864694
```
