# Deaths at older age groups

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Source"
    B:C  ='CEA Main'!B1   <- as written in B1
        values: B=High coverage districts, C=Low coverage districts
[2] A="Inputs"
[3] A="Discount rate for future averted deaths" [note]
    B  entered values: B=0.005  fmt 0.0%
    C  =$B3   <- as written in C3  fmt 0.0%
        values: C=0.005
[4] A="Percent vaccinated at time of IHME data in Sindh" | D="See CEA Main"
    B:C  ='CEA Main'!B17   <- as written in B4  fmt 0.0%
        values: B=0.7672404074, C=0.7672404074
[5] A="Probability of death from vaccine-preventable diseases for unvaccinated children under 5" | D="See CEA Main"
    B:C  ='CEA Main'!B18   <- as written in B5  fmt 0.0%
        values: B=0.0114200575, C=0.0114200575
[6] A="Adjustment for lower vaccine efficacy in Pakistan (includes "biomarkers adjustment")" | D="See CEA Main"
    B:C  ='CEA Main'!B11   <- as written in B6  fmt #,##0.00
        values: B=0.8951427519, C=0.8951427519
[7] A="Adjustment for coverage in trials" | D="See CEA Main"
    B:C  ='CEA Main'!B12   <- as written in B7  fmt #,##0.00
        values: B=0.95, C=0.95
[8] A="Adjustment for higher/lower child mortality in Sindh/targeted area among unvaccinated" | D="See CEA Main"
    B:C  ='CEA Main'!B19   <- as written in B8  fmt #,##0.00
        values: B=0.8166172481, C=1.2
[9] A="Indirect deaths averted for every direct death averted" | D="See CEA Main"
    B:C  ='CEA Main'!B20   <- as written in B9  fmt #,##0.00
        values: B=0.75, C=0.75
[11] A="Individuals 5-14 years old"
[12] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 5-14 years old, adjusted for lower baseline probability of death in the future and higher/lower child mortality in Sindh/targeted area"
    B  =D63*B8   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.000809181013
    C  =D63*C8   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.001189072626
[13] A="Vaccine efficacy weighted by probability of death, adjusted for lower effectiveness over time"
    B  =C87   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5011398821
    C  =$B13   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5011398821
[14] A="Vaccine efficacy weighted by probability of death, adjusted for trial coverage and lower efficacy in Pakistan"
    B:C  =B13*$B$6/$B$7   <- as written in B14  fmt 0%
        values: B=0.4722018243, C=0.4722018243
[15] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B:C  ='CEA Main'!B$17*0.5   <- as written in B15  fmt 0.0%
        values: B=0.3836202037, C=0.3836202037
[16] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 5-14 years old)"
    B:C  =B12/((B15*(1-B14))+(1-B15))   <- as written in B16  fmt 0.00%
        values: B=0.0009881873584, C=0.001452118276
[17] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 5-14 years old), including mortalities indirectly attributable to vaccine-preventable disease"
    B  =B16*(1+$B$9)   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.001729327877
    C  =C16*(1+$C$9)   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.002541206982
[18] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*'CEA Main'!B$26*B14*B17   <- as written in B18  fmt #,##0.00
        values: B=0.01324833867, C=0.07833576705
[19] A="Discounted deaths averted in cohort"
    B:C  =B18*(1/(1+B3))^average(5,15)   <- as written in B19  fmt #,##0.00
        values: B=0.01260377971, C=0.07452457066
[20] A="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B3   <- as written in B20  (pattern 1 of 2 in this row)
        values: B=134
    C  =$B20   <- as written in C20  (pattern 2 of 2 in this row)
        values: C=134
[21] A="Units of value from mortality reduction individuals 5-14 years old"
    B:C  =B19*B20   <- as written in B21  fmt 0
        values: B=1.688906481, C=9.986292469
[23] A="Individuals 15-49 years old"
[24] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 15-49 years old, adjusted for lower baseline probability of death in the future and higher/lower child mortality in Sindh/targeted area"
    B  =F63*B8   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.005055560525
    C  =F63*C8   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.007429028279
[25] A="Vaccine efficacy weighted by probability of death, adjusted for lower effectiveness over time"
    B  =D87   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1877291898
    C  =$B25   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1877291898
[26] A="Vaccine efficacy weighted by probability of death, adjusted for trial coverage and lower efficacy in Pakistan"
    B:C  =B25*$B$6/$B$7   <- as written in B26  fmt 0%
        values: B=0.1768888669, C=0.1768888669
[27] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B:C  =B4*0.2   <- as written in B27  fmt 0.0%
        values: B=0.1534480815, C=0.1534480815
[28] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 15-49 years old)"
    B:C  =B24/((B27*(1-B26))+(1-B27))   <- as written in B28  fmt 0.00%
        values: B=0.005196613543, C=0.0076363024
[29] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 15-49 years old), including mortalities indirectly attributable to vaccine-preventable disease"
    B:C  =B28*(1+$B$9)   <- as written in B29  fmt 0.00%
        values: B=0.0090940737, C=0.0133635292
[30] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*'CEA Main'!B$26*B29*B26   <- as written in B30  fmt 0.00
        values: B=0.02609849042, C=0.1543171047
[31] A="Discounted deaths averted in cohort"
    B:C  =B30*(1/(1+B3))^average(15,50)   <- as written in B31  fmt 0.00
        values: B=0.02219312098, C=0.1312251444
[32] A="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B4   <- as written in B32  (pattern 1 of 2 in this row)
        values: B=104
    C  =$B32   <- as written in C32  (pattern 2 of 2 in this row)
        values: C=104
[33] A="Units of value from mortality reduction individuals 15-49 years old"
    B:C  =B31*B32   <- as written in B33  fmt 0
        values: B=2.308084582, C=13.64741502
[35] A="Individuals 50-74 years old"
[36] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 50-74 years old, adjusted for lower baseline probability of death in the future and higher/lower child mortality in Sindh/targeted area"
    B  =H63*B8   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.007870693629
    C  =H63*C8   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.01156580072
[37] A="Vaccine efficacy weighted by probability of death, adjusted for lower effectiveness over time"
    B  =E87   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09267627403
    C  =$B37   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.09267627403
[38] A="Vaccine efficacy weighted by probability of death, adjusted for trial coverage and lower efficacy in Pakistan"
    B:C  =B37*$B$6/$B$7   <- as written in B38  fmt 0%
        values: B=0.08732473154, C=0.08732473154
[39] A="Percent vaccinated in Pakistan during time of IHME data" [note]
    B  =B4*0.1   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.07672404074
    C  =$B39   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.07672404074
[40] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 50-74 years old)"
    B:C  =B36/((B39*(1-B38))+(1-B39))   <- as written in B40  fmt 0.0%
        values: B=0.007923782228, C=0.01164381318
[41] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan (for individuals 50-74 years old), including mortalities indirectly attributable to vaccine-preventable disease"
    B:C  =B40*(1+$B$9)   <- as written in B41  fmt 0.0%
        values: B=0.0138666189, C=0.02037667306
[42] A="Deaths averted in cohort"
    B:C  ='CEA Main'!B$7*'CEA Main'!B$26*B41*B38   <- as written in B42  fmt #,##0.00
        values: B=0.01964555296, C=0.1161616939
[43] A="Discounted deaths averted in cohort"
    B:C  =B42*(1/(1+B3))^average(50,75)   <- as written in B43  fmt #,##0.00
        values: B=0.01438418956, C=0.08505191107
[44] A="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases"
    B  ='Moral weights'!B5   <- as written in B44  (pattern 1 of 2 in this row)
        values: B=42
    C  =$B44   <- as written in C44  (pattern 2 of 2 in this row)
        values: C=42
[45] A="Units of value from mortality reduction individuals 50-74 years old"
    B:C  =B43*B44   <- as written in B45  fmt 0.0
        values: B=0.6041359614, C=3.572180265
[46] A="Total units of value from mortality reduction in individuals over 5"
    B:C  =sum(B21,B33,B45)   <- as written in B46  fmt 0.0
        values: B=4.601127025, C=27.20588776
[48] A="Discounted deaths averted in cohort in all older age groups"
    B:C  =SUM(B43,B31,B19)   <- as written in B48  fmt #,##0.00
        values: B=0.04918109025, C=0.2908016262
[50] A="Disease-specific probability of death by age group"
[51] A="Adjustment for lower probability of death over time" [note]
    D,F,H  entered values: D=-0.2, F=-0.4, H=-0.7  fmt 0%
    E,G  EMPTY (no value, no formula)
[52] A="Disease" | D="5-14 years, adjusted for lower probability of death over time" | F="15-49 years, adjusted for lower probability of death over time" | H="50-74 years, adjusted for lower probability of death over time"
    B:C  ='Probability of death'!H1   <- as written in B52  (pattern 1 of 3 in this row)
        values: B=Under 5, adjusted for etiological fracti…, C=5-14 years
    E  ='Probability of death'!J1   <- as written in E52  (pattern 2 of 3 in this row)
        values: E=15-49 years
    G  ='Probability of death'!K1   <- as written in G52  (pattern 3 of 3 in this row)
        values: G=50-74 years
[53] A="Lower respiratory infections (S.Pneumoniae)"
    B:C  ='Probability of death'!H5   <- as written in B53  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.001888742942, C=0.000231
    D,F,H  =C53*(1+D$51)   <- as written in D53  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.0001848, F=0.0003024, H=0.001071
    E  ='Probability of death'!J5   <- as written in E53  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.000504
    G  ='Probability of death'!K5   <- as written in G53  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.00357
[54] A="Lower respiratory infections (HiB)"
    B:C  ='Probability of death'!H7   <- as written in B54  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0, C=0
    D,F,H  =C54*(1+D$51)   <- as written in D54  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0, F=0, H=0
    E  ='Probability of death'!J7   <- as written in E54  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0
    G  ='Probability of death'!K7   <- as written in G54  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0
[55] A="Pneumococcal meningitis"
    B:C  ='Probability of death'!H8   <- as written in B55  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=7.648288412e-05, C=1.481907088e-05
    D,F,H  =C55*(1+D$51)   <- as written in D55  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=1.18552567e-05, F=2.635149222e-05, H=3.300435311e-05
    E  ='Probability of death'!J8   <- as written in E55  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=4.391915371e-05
    G  ='Probability of death'!K8   <- as written in G55  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.0001100145104
[56] A="Whooping cough"
    B:C  ='Probability of death'!H9   <- as written in B56  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.0008270198171, C=9.6e-05
    D,F,H  =C56*(1+D$51)   <- as written in D56  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=7.68e-05, F=1.62e-05, H=1.95e-06
    E  ='Probability of death'!J9   <- as written in E56  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=2.7e-05
    G  ='Probability of death'!K9   <- as written in G56  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=6.5e-06
[57] A="Diphtheria"
    B:C  ='Probability of death'!H10   <- as written in B57  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=5.940883072e-06, C=3.5e-06
    D,F,H  =C57*(1+D$51)   <- as written in D57  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=2.8e-06, F=1.74e-06, H=4.5e-07
    E  ='Probability of death'!J10   <- as written in E57  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=2.9e-06
    G  ='Probability of death'!K10   <- as written in G57  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=1.5e-06
[58] A="Tetanus"
    B:C  ='Probability of death'!H11   <- as written in B58  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=4.180767303e-05, C=3e-05
    D,F,H  =C58*(1+D$51)   <- as written in D58  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=2.4e-05, F=0.000108, H=0.000153
    E  ='Probability of death'!J11   <- as written in E58  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.00018
    G  ='Probability of death'!K11   <- as written in G58  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.00051
[59] A="H influenzae type B meningitis"
    B:C  ='Probability of death'!H12   <- as written in B59  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=8.445421544e-06, C=1.998247837e-06
    D,F,H  =C59*(1+D$51)   <- as written in D59  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=1.598598269e-06, F=2.56540699e-06, H=2.474912593e-06
    E  ='Probability of death'!J12   <- as written in E59  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=4.275678316e-06
    G  ='Probability of death'!K12   <- as written in G59  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=8.249708644e-06
[60] A="Measles"
    B:C  ='Probability of death'!H13   <- as written in B60  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.0002929019008, C=7.9e-05
    D,F,H  =C60*(1+D$51)   <- as written in D60  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=6.32e-05, F=9.6e-06, H=2.88e-07
    E  ='Probability of death'!J13   <- as written in E60  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=1.6e-05
    G  ='Probability of death'!K13   <- as written in G60  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=9.6e-07
[61] A="Tuberculosis"
    B:C  ='Probability of death'!H14   <- as written in B61  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.00076, C=0.00049
    D,F,H  =C61*(1+D$51)   <- as written in D61  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.000392, F=0.00528, H=0.0066
    E  ='Probability of death'!J14   <- as written in E61  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.0088
    G  ='Probability of death'!K14   <- as written in G61  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.022
[62] A="Rotavirus"
    B:C  ='Probability of death'!H17   <- as written in B62  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.001651581149, C=0.0002923
    D,F,H  =C62*(1+D$51)   <- as written in D62  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.00023384, F=0.000444, H=0.001776
    E  ='Probability of death'!J17   <- as written in E62  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.00074
    G  ='Probability of death'!K17   <- as written in G62  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.00592
[63] A="Total"
    B:H  =sum(B53:B62)   <- as written in B63  fmt 0.00%
        values: B=0.00555292267, C=0.001238617319, D=0.000990893855, E=0.01031809483, F=0.006190856899, G=0.03212722422, H=0.009638167266
[65] A="Disease-specific probability of death by vaccine and age group, adjusted for lower probability of death over time" | B="Under 5, adjusted" | C="5-14 years" | D="15-49 years" | E="50 to 74 years" | F="Under 5, adjusted" | G="5-14 years" | H="15-49 years" | I="50 to 74 years"
[66] A="Vaccine" | B:E="Probability of death from diseases prevented by vaccine" | F:I="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[67] A="PCV vaccine (3 doses)"
    B  =B53+B55   <- as written in B67  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.001965225826
    C  =D53+D55   <- as written in C67  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=0.0001966552567
    D  =F53+F55   <- as written in D67  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=0.0003287514922
    E  =H53+H55   <- as written in E67  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=0.001104004353
    F  =B67/B$63   <- as written in F67  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.3539083727
    G  =C67/D$63   <- as written in G67  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.1984624849
    H  =D67/F$63   <- as written in H67  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.05310274451
    I  =E67/H$63   <- as written in I67  (pattern 8 of 8 in this row)  fmt 0%
        values: I=0.1145450502
[68] A="DTP vaccine (3 doses)"
    B  =B56+B57+B58   <- as written in B68  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.0008747683732
    C  =D56+D57+D58   <- as written in C68  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=0.0001036
    D  =F56+F57+F58   <- as written in D68  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=0.00012594
    E  =H56+H57+H58   <- as written in E68  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=0.0001554
    F  =B68/B$63   <- as written in F68  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.1575329651
    G  =C68/D$63   <- as written in G68  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.1045520663
    H  =D68/F$63   <- as written in H68  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.02034290278
    I  =E68/H$63   <- as written in I68  (pattern 8 of 8 in this row)  fmt 0%
        values: I=0.01612339729
[69] A="HiB vaccine (3 doses)"
    B  =B54+B59   <- as written in B69  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=8.445421544e-06
    C  =D54+D59   <- as written in C69  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=1.598598269e-06
    D  =F54+F59   <- as written in D69  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=2.56540699e-06
    E  =H54+H59   <- as written in E69  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=2.474912593e-06
    F  =B69/B$63   <- as written in F69  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.00152089666
    G  =C69/D$63   <- as written in G69  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.001613289114
    H  =D69/F$63   <- as written in H69  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.0004143864139
    I  =E69/H$63   <- as written in I69  (pattern 8 of 8 in this row)  fmt 0%
        values: I=0.0002567824904
[70] A="Measles vaccine"
    B  =B60   <- as written in B70  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.0002929019008
    C  =D60   <- as written in C70  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=6.32e-05
    D  =F60   <- as written in D70  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=9.6e-06
    E  =H60   <- as written in E70  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=2.88e-07
    F  =B70/B$63   <- as written in F70  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.05274734013
    G  =C70/D$63   <- as written in G70  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.06378079719
    H  =D70/F$63   <- as written in H70  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.001550673866
    I  =E70/H$63   <- as written in I70  (pattern 8 of 8 in this row)  fmt 0%
        values: I=2.988119962e-05
[71] A="BCG vaccine"
    B  =B61   <- as written in B71  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.00076
    C  =D61   <- as written in C71  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=0.000392
    D  =F61   <- as written in D71  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=0.00528
    E  =H61   <- as written in E71  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=0.0066
    F  =B71/B$63   <- as written in F71  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.1368648629
    G  =C71/D$63   <- as written in G71  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.3956024129
    H  =D71/F$63   <- as written in H71  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.8528706261
    I  =E71/H$63   <- as written in I71  (pattern 8 of 8 in this row)  fmt 0%
        values: I=0.6847774912
[72] A="Rotavirus vaccine"
    B  =B62   <- as written in B72  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.001651581149
    C  =D62   <- as written in C72  (pattern 2 of 8 in this row)  fmt 0.00%
        values: C=0.00023384
    D  =F62   <- as written in D72  (pattern 3 of 8 in this row)  fmt 0.00%
        values: D=0.000444
    E  =H62   <- as written in E72  (pattern 4 of 8 in this row)  fmt 0.00%
        values: E=0.001776
    F  =B72/B$63   <- as written in F72  (pattern 5 of 8 in this row)  fmt 0%
        values: F=0.2974255625
    G  =C72/D$63   <- as written in G72  (pattern 6 of 8 in this row)  fmt 0%
        values: G=0.2359889496
    H  =D72/F$63   <- as written in H72  (pattern 7 of 8 in this row)  fmt 0%
        values: H=0.07171866629
    I  =E72/H$63   <- as written in I72  (pattern 8 of 8 in this row)  fmt 0%
        values: I=0.1842673976
[74] A="Weighted vaccine efficacy by age group"
[75] A="Non-BCG Adjustment for lower vaccine efficacy over time" [note]
    C:E  entered values: C=-0.3, D=-0.5, E=-0.8  fmt 0%
[76] A="BCG Adjustment for lower vaccine efficacy over time" [note]
    C:E  entered values: C=-0.3, D=-0.8, E=-0.9  fmt 0%
[77] B="Under 5" | C="5-14 years" | D="15-49 years" | E="50 to 74 years"
[78] A="Vaccine" | B="Vaccine efficacy (VE)" | C:E="Vaccine efficacy (VE), adjusted for lower efficacy over time"
[79] A="PCV vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B47   <- as written in B79  (pattern 1 of 4 in this row)
        values: B=0.58
    C  =B79*(1+C$75)   <- as written in C79  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.406
    D  =B79*(1+D$75)   <- as written in D79  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.29
    E  =B79*(1+E$75)   <- as written in E79  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.116
[80] A="DTP vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B48   <- as written in B80  (pattern 1 of 4 in this row)
        values: B=0.84
    C  =B80*(1+C$75)   <- as written in C80  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.588
    D  =B80*(1+D$75)   <- as written in D80  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.42
    E  =B80*(1+E$75)   <- as written in E80  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.168
[81] A="HiB vaccine (3 doses)"
    B  ='Vaccine efficacy and deaths amo'!B49   <- as written in B81  (pattern 1 of 4 in this row)
        values: B=0.82
    C  =B81*(1+C$75)   <- as written in C81  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.574
    D  =B81*(1+D$75)   <- as written in D81  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.41
    E  =B81*(1+E$75)   <- as written in E81  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.164
[82] A="Measles vaccine"
    B  ='Vaccine efficacy and deaths amo'!B51   <- as written in B82  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.9
    C  =B82*(1+C$75)   <- as written in C82  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.63
    D  =B82*(1+D$75)   <- as written in D82  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.45
    E  =B82*(1+E$75)   <- as written in E82  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.18
[83] A="BCG vaccine"
    B  ='Vaccine efficacy and deaths amo'!B46   <- as written in B83  (pattern 1 of 4 in this row)
        values: B=0.85
    C  =B83*(1+C$75)   <- as written in C83  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.595
    D  =B83*(1+D76)   <- as written in D83  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.17
    E  =B83*(1+E76)   <- as written in E83  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.085
[84] A="Rotavirus vaccine"
    B  ='Vaccine efficacy and deaths amo'!B50   <- as written in B84  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.5
    C  =B84*(1+C$75)   <- as written in C84  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.35
    D  =B84*(1+D$75)   <- as written in D84  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.25
    E  =B84*(1+E$75)   <- as written in E84  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.1
[86] B="Under 5, adjusted" | C="5-14 years" | D="15-49 years" | E="50 to 74 years"
[87] A="Weighted VE, adjusted for lower probability of death and efficacy over time"
    B  entered values: B=0.651362203  fmt 0.00
    C,E  =SUMPRODUCT(C79:C84,G67:G72)   <- as written in C87  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.5011398821, E=0.09267627403
    D  =sumproduct(D79:D84,H67:H72)   <- as written in D87  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.1877291898
[89] A="Note: These do not match up with weighted VE for under-5 because we're not weighting by probability of death among unvaccinated. These tab is intended to give a rough estimate for effects at older age groups."
```
