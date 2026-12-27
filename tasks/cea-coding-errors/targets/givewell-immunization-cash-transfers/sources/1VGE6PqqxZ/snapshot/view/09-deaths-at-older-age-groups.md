# Deaths at older age groups

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Group"
    B:C  ='CEA Main'!B1   <- as written in B1
        values: B=High coverage districts, C=Low coverage districts
[2] A="Discount rate for future averted deaths" [note]
    B  entered values: B=0.005  fmt 0.0%
    C  =$B2   <- as written in C2  fmt 0.0%
        values: C=0.005
[4] A="Individuals 5-14 years old"
[5] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 5-14 years old"
    B  =C65   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.001238617319
    C  =$B5   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.001238617319
[6] A="Vaccine efficacy weighted by probability of death"
    B  =C77   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.7159141172
    C  =$B6   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.7159141172
[7] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B  =1-(B6*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13))   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1615883128
    C  =$B7   <- as written in C7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1615883128
[8] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B:C  ='CEA Main'!B$18*0.5   <- as written in B8  fmt 0.0%
        values: B=0.3836202037, C=0.3836202037
[9] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 5-14 years old)"
    B:C  =B5/((B8*B7)+(1-B8))   <- as written in B9  fmt 0.00%
        values: B=0.001825877255, C=0.001825877255
[10] A="Adjustment for lower baseline probability of death in the future" [note]
    B  entered values: B=0.8
    C  =$B10   <- as written in C10
        values: C=0.8
[11] A="Adjustment for long-term vaccine effectiveness" [note]
    B  entered values: B=0.7
    C  =$B11   <- as written in C11
        values: C=0.7
[12] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B9*B10*'CEA Main'!B$20   <- as written in B12  fmt 0.00%
        values: B=0.001321182783, C=0.001752842165
[13] A="Vaccine efficacy weighted by probability of death, adjusted"
    B  =B6*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13)*B11   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.586888181
    C  =$B13   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.586888181
[14] A="Vaccine relative risk weighted by probability of death, adjusted"
    B  =1-B13   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.413111819
    C  =$B14   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.413111819
[15] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*B12*(1-B14)*'CEA Main'!B$26   <- as written in B15  fmt 0.00
        values: B=0.01066484655, C=0.03799607076
[16] A="Discounted deaths averted in cohort"
    B:C  =B15*(1/(1+B2))^average(5,14)   <- as written in B16  fmt 0.00
        values: B=0.01017131313, C=0.0362377397
[17] A="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B3   <- as written in B17  (pattern 1 of 2 in this row)
        values: B=134
    C  =$B17   <- as written in C17  (pattern 2 of 2 in this row)
        values: C=134
[18] A="Units of value from mortality reduction individuals 5-14 years old"
    B:C  =B16*B17   <- as written in B18  fmt 0.0
        values: B=1.362955959, C=4.85585712
[20] A="Individuals 15-49 years old"
[21] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 15-49 years old"
    B  =D65   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01031809483
    C  =$B21   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.01031809483
[22] A="Vaccine efficacy weighted by probability of death"
    B  =D77   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.8104223989
    C  =$B22   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.8104223989
[23] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B  =1-(B22*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13))   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05090904846
    C  =$B23   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05090904846
[24] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B:C  ='CEA Main'!B$18*0.2   <- as written in B24  fmt 0.0%
        values: B=0.1534480815, C=0.1534480815
[25] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 15-49 years old)"
    B:C  =B21/((B24*B23)+(1-B24))   <- as written in B25  fmt 0.00%
        values: B=0.01207693334, C=0.01207693334
[26] A="Adjustment for lower baseline probability of death in the future" [note]
    B  entered values: B=0.6
    C  =$B26   <- as written in C26
        values: C=0.6
[27] A="Adjustment for long-term vaccine effectiveness" [note]
    B  entered values: B=0.5
    C  =$B27   <- as written in C27
        values: C=0.5
[28] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B25*B26*'CEA Main'!B$20   <- as written in B28  fmt 0.00%
        values: B=0.006554042589, C=0.008695392003
[29] A="Vaccine efficacy weighted by probability of death, adjusted"
    B  =B22*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13)*B27   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.4745454758
    C  =$B29   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.4745454758
[30] A="Vaccine relative risk weighted by probability of death, adjusted"
    B  =1-B29   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.5254545242
    C  =$B30   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.5254545242
[31] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*B28*(1-B30)*'CEA Main'!B$26   <- as written in B31  fmt 0.00
        values: B=0.0427782918, C=0.1524079127
[32] A="Discounted deaths averted in cohort"
    B:C  =B31*(1/(1+B2))^average(15,49)   <- as written in B32  fmt 0.0
        values: B=0.03646779143, C=0.1299252434
[33] A="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B4   <- as written in B33  (pattern 1 of 2 in this row)
        values: B=104
    C  =$B33   <- as written in C33  (pattern 2 of 2 in this row)
        values: C=104
[34] A="Units of value from mortality reduction individuals 15-49 years old"
    B:C  =B32*B33   <- as written in B34  fmt 0
        values: B=3.792650309, C=13.51222531
[36] A="Individuals 50-74 years old"
[37] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 50-74 years old" [note]
    B  =E65   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.03212722422
    C  =$B37   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.03212722422
[38] A="Vaccine efficacy weighted by probability of death"
    B  =E77   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.7544118039
    C  =$B38   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.7544118039
[39] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B  =1-(B38*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13))   <- as written in B39  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1165034212
    C  =$B39   <- as written in C39  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1165034212
[40] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B  ='CEA Main'!B$18*0.1   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.07672404074
    C  =$B40   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.07672404074
[41] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 50-74 years old)"
    B:C  =B37/((B40*B39)+(1-B40))   <- as written in B41  fmt 0.0%
        values: B=0.0344633362, C=0.0344633362
[42] A="Adjustment for lower baseline probability of death in the future" [note]
    B  entered values: B=0.3
    C  =$B42   <- as written in C42
        values: C=0.3
[43] A="Adjustment for long-term vaccine effectiveness" [note]
    B  entered values: B=0.2
    C  =$B43   <- as written in C43
        values: C=0.2
[44] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:C  =B41*B42*'CEA Main'!B$20   <- as written in B44  fmt 0.00%
        values: B=0.009351470563, C=0.01240680103
[45] A="Vaccine efficacy weighted by probability of death, adjusted"
    B  =B38*('CEA Main'!B$11*'CEA Main'!B$12/'CEA Main'!B$13)*B43   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1766993158
    C  =$B45   <- as written in C45  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1766993158
[46] A="Vaccine relative risk weighted by probability of death, adjusted"
    B  =1-B45   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.8233006842
    C  =$B46   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.8233006842
[47] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*B44*(1-B46)*'CEA Main'!B$26   <- as written in B47  fmt 0.00
        values: B=0.02272747146, C=0.08097206175
[48] A="Discounted deaths averted in cohort"
    B:C  =B47*(1/(1+B2))^average(50,74)   <- as written in B48  fmt 0.00
        values: B=0.01668227561, C=0.05943460336
[49] A="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B5   <- as written in B49  (pattern 1 of 2 in this row)
        values: B=42
    C  =$B49   <- as written in C49  (pattern 2 of 2 in this row)
        values: C=42
[50] A="Units of value from mortality reduction individuals 50-74 years old"
    B:C  =B48*B49   <- as written in B50  fmt 0
        values: B=0.7006555758, C=2.496253341
[51] A="Total units of value from mortality reduction in individuals over 5"
    B:C  =sum(B18,B34,B50)   <- as written in B51  fmt 0.0
        values: B=5.856261844, C=20.86433577
[53] A="Disease-specific probability of death by age group"
[54] A="Disease"
    B:E  ='Probability of death'!H1   <- as written in B54
        values: B=Under 5, adjusted for etiological fracti…, C=5-14 years, D=15-49 years, E=50-74 years
[55] A="Lower respiratory infections (S.Pneumoniae)"
    B:E  ='Probability of death'!H5   <- as written in B55  fmt 0.00%
        values: B=0.001888742942, C=0.000231, D=0.000504, E=0.00357
[56] A="Lower respiratory infections (HiB)"
    B:E  ='Probability of death'!H7   <- as written in B56  fmt 0.00%
        values: B=0, C=0, D=0, E=0
[57] A="Pneumococcal meningitis"
    B:E  ='Probability of death'!H8   <- as written in B57  fmt 0.00%
        values: B=7.648288412e-05, C=1.481907088e-05, D=4.391915371e-05, E=0.0001100145104
[58] A="Whooping cough"
    B:E  ='Probability of death'!H9   <- as written in B58  fmt 0.00%
        values: B=0.0008270198171, C=9.6e-05, D=2.7e-05, E=6.5e-06
[59] A="Diphtheria"
    B:E  ='Probability of death'!H10   <- as written in B59  fmt 0.00%
        values: B=5.940883072e-06, C=3.5e-06, D=2.9e-06, E=1.5e-06
[60] A="Tetanus"
    B:E  ='Probability of death'!H11   <- as written in B60  fmt 0.00%
        values: B=4.180767303e-05, C=3e-05, D=0.00018, E=0.00051
[61] A="H influenzae type B meningitis"
    B:E  ='Probability of death'!H12   <- as written in B61  fmt 0.00%
        values: B=8.445421544e-06, C=1.998247837e-06, D=4.275678316e-06, E=8.249708644e-06
[62] A="Measles"
    B:E  ='Probability of death'!H13   <- as written in B62  fmt 0.00%
        values: B=0.0002929019008, C=7.9e-05, D=1.6e-05, E=9.6e-07
[63] A="Tuberculosis"
    B:E  ='Probability of death'!H14   <- as written in B63  fmt 0.00%
        values: B=0.00076, C=0.00049, D=0.0088, E=0.022
[64] A="Rotavirus"
    B:E  ='Probability of death'!H17   <- as written in B64  fmt 0.00%
        values: B=0.001651581149, C=0.0002923, D=0.00074, E=0.00592
[65] A="Total"
    B:E  =sum(B55:B64)   <- as written in B65  fmt 0.00%
        values: B=0.00555292267, C=0.001238617319, D=0.01031809483, E=0.03212722422
[67] A="Weighted vaccine efficacy by age group"
[68] D="Under 5, adjusted" | E="5-14 years" | F="15-49 years" | G="50 to 74 years" | H="Under 5, adjusted" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[69] A="Vaccine" | B="Vaccine efficacy (VE)" | C="Risk reduction (RR, equals 1 - VE)" | D:G="Probability of death from diseases prevented by vaccine" | H:K="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[70] A="PCV vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B47   <- as written in B70  (pattern 1 of 4 in this row)
        values: B=0.58
    C  =1-B70   <- as written in C70  (pattern 2 of 4 in this row)
        values: C=0.42
    D:G  =B55+B57   <- as written in D70  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.001965225826, E=0.0002458190709, F=0.0005479191537, G=0.00368001451
    H:K  =D70/B$65   <- as written in H70  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.3539083727, I=0.1984624849, J=0.05310274451, K=0.1145450502
[71] A="DTP vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B48   <- as written in B71  (pattern 1 of 4 in this row)
        values: B=0.84
    C  =1-B71   <- as written in C71  (pattern 2 of 4 in this row)
        values: C=0.16
    D:G  =B58+B59+B60   <- as written in D71  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.0008747683732, E=0.0001295, F=0.0002099, G=0.000518
    H:K  =D71/B$65   <- as written in H71  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1575329651, I=0.1045520663, J=0.02034290278, K=0.01612339729
[72] A="HiB vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B49   <- as written in B72  (pattern 1 of 4 in this row)
        values: B=0.82
    C  =1-B72   <- as written in C72  (pattern 2 of 4 in this row)
        values: C=0.18
    D:G  =B56+B61   <- as written in D72  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=8.445421544e-06, E=1.998247837e-06, F=4.275678316e-06, G=8.249708644e-06
    H:K  =D72/B$65   <- as written in H72  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.00152089666, I=0.001613289114, J=0.0004143864139, K=0.0002567824904
[73] A="Measles vaccine"
    B  ='Vaccine efficacy and deaths amo'!B51   <- as written in B73  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.9
    C  =1-B73   <- as written in C73  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.1
    D:G  =B62   <- as written in D73  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.0002929019008, E=7.9e-05, F=1.6e-05, G=9.6e-07
    H:K  =D73/B$65   <- as written in H73  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.05274734013, I=0.06378079719, J=0.001550673866, K=2.988119962e-05
[74] A="BCG vaccine"
    B  ='Vaccine efficacy and deaths amo'!B46   <- as written in B74  (pattern 1 of 4 in this row)
        values: B=0.85
    C  =1-B74   <- as written in C74  (pattern 2 of 4 in this row)
        values: C=0.15
    D:G  =B63   <- as written in D74  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.00076, E=0.00049, F=0.0088, G=0.022
    H:K  =D74/B$65   <- as written in H74  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1368648629, I=0.3956024129, J=0.8528706261, K=0.6847774912
[75] A="Rotavirus vaccine"
    B  ='Vaccine efficacy and deaths amo'!B50   <- as written in B75  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.5
    C  =1-B75   <- as written in C75  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.5
    D:G  =B64   <- as written in D75  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.001651581149, E=0.0002923, F=0.00074, G=0.00592
    H:K  =D75/B$65   <- as written in H75  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2974255625, I=0.2359889496, J=0.07171866629, K=0.1842673976
[76] B="Under 5, adjusted" | C="5-14 years" | D="15-49 years" | E="50 to 74 years"
[77] A="Weighted VE"
    B:E  =sumproduct($B70:$B75,H70:H75)   <- as written in B77  fmt 0.00
        values: B=0.651362203, C=0.7159141172, D=0.8104223989, E=0.7544118039
[78] A="Weighted RR"
    B:E  =sumproduct($C70:$C75,H70:H75)   <- as written in B78  fmt 0.00
        values: B=0.348637797, C=0.2840858828, D=0.1895776011, E=0.2455881961
[80] A="Note: These do not match up with weighted VE for under-5 because we're not weighting by probability of death among unvaccinated. These tab is intended to give a rough estimate for effects at older age groups."
```
