# Vaccine efficacy and deaths amo

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note: This tab inputs data on probability of death among vaccinated and unvaccinated, vaccination coverage and vaccine efficacy in order to estimate probability of death among unvaccinated."
[3] A="Probability of death from vaccine-preventable diseases and etiologies" [note]
[4] A="Disease"
[5] A="Lower respiratory infections (S.Pneumoniae)"
    B  ='Probability of death'!H5   <- as written in B5  fmt 0.00%
        values: B=0.001888742942
[6] A="Lower respiratory infections (HiB)"
    B  ='Probability of death'!H7   <- as written in B6  fmt 0.00%
        values: B=0
[7] A="Pneumococcal meningitis"
    B  ='Probability of death'!H8   <- as written in B7  fmt 0.00%
        values: B=7.648288412e-05
[8] A="Whooping cough"
    B  ='Probability of death'!H9   <- as written in B8  fmt 0.00%
        values: B=0.0008270198171
[9] A="Diphtheria"
    B  ='Probability of death'!H10   <- as written in B9  fmt 0.00%
        values: B=5.940883072e-06
[10] A="Tetanus"
    B  ='Probability of death'!H11   <- as written in B10  fmt 0.00%
        values: B=4.180767303e-05
[11] A="H influenzae type B meningitis"
    B  ='Probability of death'!H12   <- as written in B11  fmt 0.00%
        values: B=8.445421544e-06
[12] A="Measles"
    B  ='Probability of death'!H13   <- as written in B12  fmt 0.00%
        values: B=0.0002929019008
[13] A="Tuberculosis"
    B  ='Probability of death'!H14   <- as written in B13  fmt 0.00%
        values: B=0.00076
[14] A="Rotavirus"
    B  ='Probability of death'!H17   <- as written in B14  fmt 0.00%
        values: B=0.001651581149
[15] A="Total"
    B  =sum(B5:B14)   <- as written in B15  fmt 0.00%
        values: B=0.00555292267
[17] A="Vaccination coverage in Pakistan at time of IHME data" [note] | J="Notes"
    D:H  entered values: D=2015, E=2016, F=2017, G=2018, H=2019
[18] A="BCG" | J=""Estimate." p. 3"
    B  =average(D18:H18)   <- as written in B18  fmt 0%
        values: B=0.866
    D:H  entered values: D=0.86, E=0.86, F=0.86, G=0.87, H=0.88  fmt 0%
    C  EMPTY (no value, no formula)
[19] A="PCV1" | J="Set based on ratio of DTP3 to DTP1."
    B  =average(D19:H19)   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8651022222
    D:H  =(D$22/D$24)*D21   <- as written in D19  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9111111111, E=0.8528, F=0.8742666667, G=0.8273333333, H=0.86
    C  EMPTY (no value, no formula)
[20] A="PCV2" | J="Set to average of PCV2 and PCV3."
    B  =average(D20:H20)   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8175511111
    D:H  =average(D19,D21)   <- as written in D20  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8555555556, E=0.8164, F=0.8321333333, G=0.7786666667, H=0.805
    C  EMPTY (no value, no formula)
[21] A="PCV3" | J=""Estimate." p. 22"
    B  =average(D21:H21)   <- as written in B21  fmt 0%
        values: B=0.77
    D:H  entered values: D=0.8, E=0.78, F=0.79, G=0.73, H=0.75  fmt 0%
    C  EMPTY (no value, no formula)
[22] A="DTP1" | J=""Estimate." p. 5"
    B  =average(D22:H22)   <- as written in B22  fmt 0%
        values: B=0.836
    D:H  entered values: D=0.82, E=0.82, F=0.83, G=0.85, H=0.86  fmt 0%
    C  EMPTY (no value, no formula)
[23] A="DTP2" | J="Set to average of DTP1 and DTP3"
    B  =average(D23:H23)   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.79
    D:H  =average(D22,D24)   <- as written in D23  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.77, E=0.785, F=0.79, G=0.8, H=0.805
    C  EMPTY (no value, no formula)
[24] A="DTP3" | J=""Estimate." p. 7"
    B  =average(D24:H24)   <- as written in B24  fmt 0%
        values: B=0.744
    D:H  entered values: D=0.72, E=0.75, F=0.75, G=0.75, H=0.75  fmt 0%
    C  EMPTY (no value, no formula)
[25] A="HiB1" | J="Set based on ratio of DTP3 to DTP1."
    B  =average(D25:H25)   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.836
    D:H  =(D$22/D$24)*D27   <- as written in D25  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.82, E=0.82, F=0.83, G=0.85, H=0.86
    C  EMPTY (no value, no formula)
[26] A="HiB2" | J="Set to average of HiB1 and HiB3."
    B  =average(D26:H26)   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.79
    D:H  =average(D25,D27)   <- as written in D26  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.77, E=0.785, F=0.79, G=0.8, H=0.805
    C  EMPTY (no value, no formula)
[27] A="HiB3" | J=""Estimate." p. 19"
    B  =average(D27:H27)   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.744
    D:H  =D24   <- as written in D27  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.72, E=0.75, F=0.75, G=0.75, H=0.75
    C  EMPTY (no value, no formula)
[28] A="Rota1" | J="Set based on ratio of DTP3 to DTP1."
    B  =average(D28:H28)   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3300266667
    D:H  =(D$22/D$24)*D29   <- as written in D28  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0.1328, G=0.6573333333, H=0.86
    C  EMPTY (no value, no formula)
[29] A="Rota2" | J=""Estimate." p. 21" [note]
    B  =average(D29:H29)   <- as written in B29  fmt 0%
        values: B=0.29
    D:H  entered values: D=0, E=0, F=0.12, G=0.58, H=0.75  fmt 0%
    C  EMPTY (no value, no formula)
[30] A="MCV1" | J=""Estimate." p. 12"
    B  =average(D30:H30)   <- as written in B30  fmt 0%
        values: B=0.748
    D:H  entered values: D=0.75, E=0.75, F=0.76, G=0.73, H=0.75  fmt 0%
    C  EMPTY (no value, no formula)
[31] A="MCV2" | J=""Estimate." p. 14"
    B  =average(D31:H31)   <- as written in B31  fmt 0%
        values: B=0.652
    D:H  entered values: D=0.54, E=0.67, F=0.67, G=0.67, H=0.71  fmt 0%
    C  EMPTY (no value, no formula)
[33] A="Partial vaccination efficacy"
[34] A="Vaccines with three doses"
[35] A="Doses" | B="Value" | C="Notes"
[36] A="Percent of full vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.4  fmt 0%
[37] A="Percent of full vaccine efficacy from 2 doses" | C="Guess" [note]
    B  entered values: B=0.95  fmt 0%
[38] A="Percent of full vaccine efficacy from 3 doses" | C="By construction" [note]
    B  entered values: B=1  fmt 0%
[39] A="Vaccines with two doses"
[40] A="Doses" | B="Value" | C="Notes"
[41] A="Percent of full vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.68  fmt 0%
[42] A="Percent of full vacine efficacy from 2 doses" | C="By construction" [note]
    B  entered values: B=1  fmt 0%
[44] A="Weights for estimating weighted vaccine efficacy and weighted effect of ZM and mCCTs on vaccination rates"
[45] A="Vaccine" | B="Vaccine efficacy" [note] | C="Probability of death from diseases prevented by vaccine" | D="Coverage according to IRD data for Sindh, with adjustments for partial vaccination" | E="Probability of death from diseases prevented by vaccine among unvaccinated" | F="Probability of death from diseases prevented by vaccine among unvaccinated x Vaccine efficacy" | G="Weight for weighted vaccine efficacy" | H="Weight for weighted effect of ZM and mCCTs on vaccination rates (split into visits below) and coverage rate"
[46] A="BCG vaccine"
    B  entered values: B=0.85
    C  =B13   <- as written in C46  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.00076
    D  =B18   <- as written in D46  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.866
    E  =C46/(D46*(1-B46)+(1-D46))   <- as written in E46  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.002879878742
    F  =B46*E46   <- as written in F46  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.002447896931
    G:H  =E46/sum(E$46:E$51)   <- as written in G46  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.2358485368, H=0.2820944199
[47] A="PCV vaccine (3 doses)"
    B  entered values: B=0.58
    C  =B5+B7   <- as written in C47  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.001965225826
    D  =B19*B36+B20*(B37-B36)+B21*(B38-B37)   <- as written in D47  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.834194
    E  =C47/(D47*(1-B47)+(1-D47))   <- as written in E47  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.00380734142
    F  =B47*E47   <- as written in F47  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.002208258023
    G:H  =E47/sum(E$46:E$51)   <- as written in G47  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.3118033721, H=0.2544785519
[48] A="DTP vaccine (3 doses)"
    B  entered values: B=0.84
    C  =B8+B9+B10   <- as written in C48  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.0008747683732
    D  =B22*B36+B23*(B37-B36)+B24*(B38-B37)   <- as written in D48  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.8061
    E  =C48/(D48*(1-B48)+(1-D48))   <- as written in E48  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.002709301321
    F  =B48*E48   <- as written in F48  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.002275813109
    G:H  =E48/sum(E$46:E$51)   <- as written in G48  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.2218790475, H=0.2622635663
[49] A="HiB vaccine (3 doses)"
    B  entered values: B=0.82
    C  =B6+B11   <- as written in C49  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=8.445421544e-06
    D  =B25*B36+B26*(B37-B36)+B27*(B38-B37)   <- as written in D49  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.8061
    E  =C49/(D49*(1-B49)+(1-D49))   <- as written in E49  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=2.49128949e-05
    F  =B49*E49   <- as written in F49  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=2.042857382e-05
    G:H  =E49/sum(E$46:E$51)   <- as written in G49  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.00204024903, H=0.002354178645
[50] A="Rotavirus vaccine (2 doses)"
    B  entered values: B=0.5  fmt 0.00
    C  =B14   <- as written in C50  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.001651581149
    D  =B28*B41+B29*(B42-B41)   <- as written in D50  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.3172181333
    E  =C50/(D50*(1-B50)+(1-D50))   <- as written in E50  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.001962917692
    F  =B50*E50   <- as written in F50  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.0009814588458
    G:H  =E50/sum(E$46:E$51)   <- as written in G50  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.1607537354, H=0.1131028273
[51] A="Measles vaccine (2 doses)"
    B  entered values: B=0.9  fmt 0.00
    C  =B12   <- as written in C51  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.0002929019008
    D  =B30*B41+B31*(B42-B41)   <- as written in D51  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.71728
    E  =C51/(D51*(1-B51)+(1-D51))   <- as written in E51  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.0008263607096
    F  =B51*E51   <- as written in F51  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.0007437246387
    G:H  =E51/sum(E$46:E$51)   <- as written in G51  (pattern 5 of 5 in this row)  fmt 0%
        values: G=0.06767505916, H=0.08570645597
[52] A="Weighted vaccine efficacy"
    B  =sumproduct(B46:B51,G46:G51)   <- as written in B52  fmt 0.00
        values: B=0.7106530371
[53] A="Weighted coverage rate"
    B  =sumproduct(D46:D51,H46:H51)   <- as written in B53  fmt 0%
        values: B=0.7672404074
[55] A="Percent of vaccine-preventable disease per visit (for weighting effect sizes)"
[56] A="Visit"
[57] A="BCG"
    B  =H46   <- as written in B57  fmt 0%
        values: B=0.2820944199
[58] A="Penta-1"
    B  =(H47+H48+H49)*B36+H50*B41   <- as written in B58  fmt 0%
        values: B=0.2845484413
[59] A="Penta-2"
    B  =(H47+H48+H49)*(B37-B36)+H50*(B42-B41)   <- as written in B59  fmt 0%
        values: B=0.321695868
[60] A="Penta-3"
    B  =(H47+H48+H49)*(B38-B37)   <- as written in B60  fmt 0%
        values: B=0.02595481484
[61] A="Measles 1"
    B  =H51*B41   <- as written in B61  fmt 0%
        values: B=0.05828039006
[62] A="Measles 2"
    B  =H51*(B42-B41)   <- as written in B62  fmt 0%
        values: B=0.02742606591
```
