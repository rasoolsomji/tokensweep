# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Active" | C="Overall" | D="Burkina Faso" | E="Chad" | F="Nigeria" | G="Togo"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C13   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:AE7,,match($A$3,$A$1:$AE$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:AE7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:G  entered values: D=0.1763210278, E=0.1499242064, F=0.6330671343, G=0.04068763148  fmt 0%
[8] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B  =index(A8:AE8,,match($A$3,$A$1:$AE$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8965940942
    C  =C13/C14   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8965940942
    D:G  entered values: D=0.9088448938, E=0.911770131, F=0.8892588657, G=0.9043698047  fmt 0%
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B  =index(A9:AE9,,match($A$3,$A$1:$AE$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1034059058
    C  =sumproduct(D9:G9,D14:G14)/C14   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1034059058
    D:G  entered values: D=0.09115510622, E=0.08822986903, F=0.1107411343, G=0.09563019534  fmt 0%
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B  =index(A13:AB13,,match($A$3,$A$1:$AB$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:G  =if($C$13*D7<>0,$C$13*D7,1)   <- as written in D13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=17632.10278, E=14992.42064, F=63306.71343, G=4068.763148
[14] A="Total amount spent on the program by all contributors" [note]
    B  =index(A14:AB14,,match($A$3,$A$1:$AB$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=111533.1906
    C  =sum(D14:G14)   <- as written in C14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=111533.1906
    D:G  =D13/D8   <- as written in D14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=19400.56318, E=16443.20222, F=71190.42145, G=4499.003756
[15] A="Number of cycles of SMC per year"
    B  =index(A15:AB15,,match($A$3,$A$1:$AB$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4
    C  entered values: C=4  fmt #,##0
    D:G  =$C$15   <- as written in D15  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=4, E=4, F=4, G=4
[16] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B  =index(A16:AB16,,match($A$3,$A$1:$AB$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=6.928357903
    C  =sumproduct(D16:G16,D18:G18)   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=6.928357903
    D:G  entered values: D=5.807956373, E=7.791738279, F=7.144529628, G=6.586507964  fmt "$"#,##0.00
[17] A="Total number of children treated in one year"
    B  =index(A17:AB17,,match($A$3,$A$1:$AB$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=16098.07001
    C  =sum(D17:AB17)   <- as written in C17  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=16098.07001
    D:G  =D14/D16   <- as written in D17  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3340.342443, E=2110.338108, F=9964.325876, G=683.063587
[18] A="Percentage of treated children who reside in each country"
    B  =index(A18:AB18,,match($A$3,$A$1:$AB$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D18:AB18)   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:G  =D17/$C$17   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2074995599, E=0.1310926158, F=0.6189764281, G=0.04243139621
[20] A="SMC effectiveness from RCTs"
[22] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B  =index(A22:AB22,,match($A$3,$A$1:$AB$1,0))   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.25
    C  entered values: C=0.25  fmt #,##0.00
    D:G  =$C$22   <- as written in D22  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.25, E=0.25, F=0.25, G=0.25
[23] A="Corresponding reduction in clinical malaria among children targeted"
    B  =index(A23:AB23,,match($A$3,$A$1:$AB$1,0))   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.75
    C  =1-C22   <- as written in C23  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.75
    D:G  =$C$23   <- as written in D23  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.75, E=0.75, F=0.75, G=0.75
[24] A="Internal validity adjustment — SMC" [note]
    B  =index(A24:AB24,,match($A$3,$A$1:$AB$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:G  =$C$24   <- as written in D24  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95
[25] A="External validity adjustment — SMC" [note]
    B  =index(A25:AB25,,match($A$3,$A$1:$AB$1,0))   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:G  =$C$25   <- as written in D25  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1
[26] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B  =index(A26:AB26,,match($A$3,$A$1:$AB$1,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8977
    C  entered values: C=0.8977  fmt 0%
    D:G  =$C$26   <- as written in D26  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8977, E=0.8977, F=0.8977, G=0.8977
[27] A="Expected reduction in malaria cases among children treated"
    B  =index(A27:AB27,,match($A$3,$A$1:$AB$1,0))   <- as written in B27  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7936949983
    C  =$C$23/C26*$C$24*$C$25   <- as written in C27  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.7936949983
    D:G  =D23/D26*D24*D25   <- as written in D27  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7936949983, E=0.7936949983, F=0.7936949983, G=0.7936949983
[29] A="Baseline mortality rate"
[31] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[33] A="Percent of 3- to 59-month old deaths due to malaria—using 2017 GBD data"
[34] A="Number of under-5 deaths from malaria (per year)" [note]
    B  =index($A$1:$AB$52,match($A34,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=132931.1625
    C  =sum(D34:AB34)   <- as written in C34  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=132931.1625
    D:G  entered values: D=21006.97574, E=4662.141139, F=104085.48, G=3176.565652  fmt #,##0
[35] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$AB$52,match($A35,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sum(D35:AB35)   <- as written in C35  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt #,##0
[36] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$AB$52,match($A36,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5786.56294
    C  =sum(D36:AB36)   <- as written in C36  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5786.56294
    D:G  entered values: D=887.6601072, E=195.6659514, F=4604.66, G=98.57688146  fmt #,##0
[37] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$AB$52,match($A37,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=35491.82552
    C  =sum(D37:AB37)   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=35491.82552
    D:G  entered values: D=6572.364954, E=1594.780807, F=26329.83, G=994.8497574  fmt #,##0
[38] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B  =index($A$1:$AB$52,match($A38,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1
    C  entered values: C=1  fmt #,##0.0
    D:G  =$C$38   <- as written in D38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1, E=1, F=1, G=1
[39] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B  =index($A$1:$AB$52,match($A39,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B39  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3226.529593
    C  =sum(D39:AB39)   <- as written in C39  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3226.529593
    D:G  =D37/11   <- as written in D39  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=597.4877231, E=144.9800734, F=2393.620909, G=90.44088704
[40] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B  =index($A$1:$AB$52,match($A40,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6453.059185
    C  =sum(D40:AB40)   <- as written in C40  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6453.059185
    D:G  =2*D39*D38   <- as written in D40  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1194.975446, E=289.9601468, F=4787.241818, G=180.8817741
[41] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B  =index($A$1:$AB$52,match($A41,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B41  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=120691.5404
    C  =sum(D41:AB41)   <- as written in C41  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=120691.5404
    D:G  =D34-sum(D35:D36,D40)   <- as written in D41  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=18924.34018, E=4176.51504, F=94693.57818, G=2897.106996
[42] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B  =index($A$1:$AB$52,match($A42,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9079251103
    C:G  =C41/C34   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9079251103, D=0.9008598106, E=0.8958362512, F=0.909767416, G=0.912024908
[44] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B  =index($A$1:$AB$52,match($A44,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=336.3348261
    C  =SUMPRODUCT(D44:AB44,D18:AB18)   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0
        values: C=336.3348261
    D:G  entered values: D=562.6615967, E=152.0889385, F=302.1808439, G=297.0026288  fmt 0
[45] A="Estimated population of 3-59 month olds" [note]
    B  =index($A$1:$AB$52,match($A45,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B45  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40161691.91
    C  =sum(D45:AB45)   <- as written in C45  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40161691.91
    D:G  =((56/59)*(D34/D44))*100000   <- as written in D45  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3543661.864, E=2909536.457, F=32693335.78, G=1015157.804
[46] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B  =index($A$1:$AB$52,match($A46,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B46  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=3.210202412
    C  =SUMPRODUCT(D46:AB46,D18:AB18)   <- as written in C46  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.210202412
    D:G  =(D41/D45)*1000   <- as written in D46  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.340334634, E=1.435457195, F=2.896418365, G=2.853848914
[48] A="Mortality by age group"
[49] A="Malaria deaths in 3- to 59-month olds" [note]
    B  =index($A$1:$AB$52,match($A49,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B49  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=120691.5404
    C  =sum(D49:AB49)   <- as written in C49  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=120691.5404
    D:G  =D41   <- as written in D49  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=18924.34018, E=4176.51504, F=94693.57818, G=2897.106996
[50] A="Malaria deaths, all ages (GBD)" [note]
    B  =index($A$1:$AB$52,match($A50,$A$1:$A$52,0),match($A$3,$A$1:$AB$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=197398.5618
    C  =sum(D50:AB50)   <- as written in C50  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=197398.5618
    D:G  entered values: D=30574.53, E=7679.41, F=152240.31, G=6904.311841  fmt #,##0
[52] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B  =index(A52:AB52,,match($A$3,$A$1:$AB$1,0))   <- as written in B52  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1.672541191
    C  =sumproduct(D52:AB52,D18:AB18)   <- as written in C52  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1.672541191
    D:G  =D50/D49   <- as written in D52  (pattern 3 of 3 in this row)  fmt 0%
        values: D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[54] A="Malaria prevalence"
[55] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A55:AB55,,match($A$3,$A$1:$AB$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2805922085
    C  =sumproduct(D55:AB55,D18:AB18)   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2805922085
    D:G  entered values: D=0.403, E=0.092, F=0.271, G=0.404576675  fmt 0.0%
[56] A="Malaria prevalence (Age 5-9)" [note]
    B  =index(A56:AB56,,match($A$3,$A$1:$AB$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3125651774
    C  =sumproduct(D56:AB56,D18:AB18)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.3125651774
    D:G  entered values: D=0.443, E=0.099, F=0.307, G=0.415704916  fmt 0.0%
[57] A="Malaria prevalence (Age 10-14)" [note]
    B  =index(A57:AB57,,match($A$3,$A$1:$AB$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2444185019
    C  =sumproduct(D57:AB57,D18:AB18)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2444185019
    D:G  entered values: D=0.386, E=0.061, F=0.226, G=0.387410053  fmt 0.0%
[58] A="Malaria prevalence (Age 5-14)"
    B  =index(A58:AB58,,match($A$3,$A$1:$AB$1,0))   <- as written in B58  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.2784918396
    C  =sumproduct(D58:AB58,D18:AB18)   <- as written in C58  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.2784918396
    D:G  =average(D56:D57)   <- as written in D58  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[60] A="Mortality reduction in treated population"
[62] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B  =index($A$1:$AB$94,match($A62,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.210202412
    C  =sumproduct(D62:AB62,D18:AB18)   <- as written in C62  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.210202412
    D:G  =D46   <- as written in D62  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.340334634, E=1.435457195, F=2.896418365, G=2.853848914
[63] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B  =index($A$1:$AB$94,match($A63,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:G  =$C$63   <- as written in D63  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=0.5, E=0.5, F=0.5, G=0.5
[64] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B  =index($A$1:$AB$94,match($A64,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B64  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=4.815303619
    C  =sumproduct(D64:AB64,D18:AB18)   <- as written in C64  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=4.815303619
    D:G  =D62*(1+D63)   <- as written in D64  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=8.01050195, E=2.153185792, F=4.344627548, G=4.280773371
[65] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B  =index($A$1:$AB$94,match($A65,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7
    C  entered values: C=0.7  fmt 0%
    D:G  =$C$65   <- as written in D65  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7, E=0.7, F=0.7, G=0.7
[66] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B  =index($A$1:$AB$94,match($A66,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B66  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.370712533
    C  =C64*$C$65   <- as written in C66  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.370712533
    D:G  =D64*D65   <- as written in D66  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.607351365, E=1.507230054, F=3.041239283, G=2.996541359
[67] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B  =index($A$1:$AB$94,match($A67,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:G  =$C$67   <- as written in D67  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1
[68] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B  =index($A$1:$AB$94,match($A68,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B68  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=2.675317678
    C  =C66*$C$27*$C$67   <- as written in C68  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=2.675317678
    D:G  =D66*D27*D67   <- as written in D68  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=4.450526732, E=1.196280955, F=2.413816408, G=2.378339889
[69] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B  =index($A$1:$AB$94,match($A69,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B69  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=43.06745129
    C  =sum(D69:AB69)   <- as written in C69  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=43.06745129
    D:G  =D17*D68/1000   <- as written in D69  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=14.86628334, E=2.524557288, F=24.05205329, G=1.624557376
[70] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B  =index($A$1:$AB$94,match($A70,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B70  (pattern 1 of 3 in this row)  fmt 0
        values: B=116.9
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A70,'Moral weights and discount rate'!$A$1:$A$35,0),match($B$1,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in C70  (pattern 2 of 3 in this row)  fmt 0
        values: C=116.9
    D:G  =$C$70   <- as written in D70  (pattern 3 of 3 in this row)  fmt 0
        values: D=116.9, E=116.9, F=116.9, G=116.9
[72] A="Total units of value from mortality reduction among treated population" [note]
    B  =index($A$1:$AB$94,match($A72,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5034.585056
    C  =sum(D72:AB72)   <- as written in C72  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5034.585056
    D:G  =D69*D70   <- as written in D72  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1737.868522, E=295.120747, F=2811.68503, G=189.9107572
[74] A="Mortality reduction in untreated population" [note]
[76] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B  =index($A$1:$AB$94,match($A76,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6
    C  entered values: C=0.6  fmt 0%
    D:G  =$C$76   <- as written in D76  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.6, E=0.6, F=0.6, G=0.6
[77] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B  =index($A$1:$AB$94,match($A77,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.26
    C  entered values: C=0.26  fmt 0%
    D:G  =$C$77   <- as written in D77  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.26, E=0.26, F=0.26, G=0.26
[78] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B  =index($A$1:$AB$94,match($A78,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4333333333
    C  =C77/C76   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.4333333333
    D:G  =$C$78   <- as written in D78  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.4333333333, E=0.4333333333, F=0.4333333333, G=0.4333333333
[79] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds" [note]
    B  =index($A$1:$AB$94,match($A79,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.672541191
    C:G  =C52   <- as written in C79  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.672541191, D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[80] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B  =index($A$1:$AB$94,match($A80,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.7796799133
    C  =C68*$C$78*(C79-1)   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=0.7796799133
    D:G  =D68*D78*(D79-1)   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=1.18725981, E=0.4347787916, F=0.6356623212, G=1.425519053
[81] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B  =index($A$1:$AB$94,match($A81,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B81  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.55134183
    C:G  =C17*C80/1000   <- as written in C81  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.55134183, D=3.965854333, E=0.9175302526, F=6.333946515, G=0.9737201575
[82] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B  =index($A$1:$AB$94,match($A82,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B82  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.31
    C  entered values: C=0.31  fmt 0%
    D:G  =$C$82   <- as written in D82  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.31, E=0.31, F=0.31, G=0.31
[83] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B  =index($A$1:$AB$94,match($A83,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B83  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=3.77922589
    C  =sum(D83:AB83)   <- as written in C83  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.77922589
    D:G  =D81*D82   <- as written in D83  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=1.229414843, E=0.2844343783, F=1.96352342, G=0.3018532488
[84] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B  =index($A$1:$AB$94,match($A84,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt 0
        values: B=83.1
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A84,'Moral weights and discount rate'!$A$1:$A$35,0),match($B$1,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in C84  (pattern 2 of 3 in this row)  fmt 0
        values: C=83.1
    D:G  =$C$84   <- as written in D84  (pattern 3 of 3 in this row)  fmt 0
        values: D=83.1, E=83.1, F=83.1, G=83.1
[86] A="Total units of value from mortality reduction among untargeted population" [note]
    B  =index($A$1:$AB$94,match($A86,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=314.0536715
    C  =sum(D86:AB86)   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=314.0536715
    D:G  =D83*D84   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=102.1643735, E=23.63649684, F=163.1687962, G=25.08400498
[88] A="Total mortality reduction"
[89] A="Malaria-attributable deaths averted in treated and untreated populations"
    B  =index(A89:AB89,,match($A$3,$A$1:$AB$1,0))   <- as written in B89  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=46.84667719
    C  =sum(D89:G89)   <- as written in C89  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=46.84667719
    D:G  =D83+D69   <- as written in D89  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=16.09569818, E=2.808991667, F=26.01557671, G=1.926410625
[91] A="Long-term income increases for children currently aged 14 and under"
[93] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A93:AB93,,match($A$3,$A$1:$AB$1,0))   <- as written in B93  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2805922085
    C:G  =C55   <- as written in C93  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2805922085, D=0.403, E=0.092, F=0.271, G=0.404576675
[94] A="Malaria prevalence (Age 5-14)" [note]
    B  =index(A94:AB94,,match($A$3,$A$1:$AB$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2784918396
    C:G  =C58   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2784918396, D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[95] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B  =index(A95:AB95,,match($A$3,$A$1:$AB$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2344259289
    C:G  =C93*C67*(C23/C26)   <- as written in C95  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2344259289, D=0.336693773, E=0.07686309458, F=0.2264119416, G=0.3380110351
[96] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B  =index(A96:AB96,,match($A$3,$A$1:$AB$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02187884259
    C:G  =C94*((C23/C26)*C78*C82)*C65   <- as written in C96  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02187884259, D=0.03256389941, E=0.006284950429, F=0.02093674112, G=0.03154711106
[97] A="Population in country age 1-4" [note]
    B  =index(A97:AB97,,match($A$3,$A$1:$AB$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=33239833.2
    C  =sum(D97:AB97)   <- as written in C97  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=33239833.2
    D:G  entered values: D=2928244, E=2393360, F=27064181, G=854048.2  fmt #,##0
[98] A="Population in country age 5-14" [note]
    B  =index(A98:AB98,,match($A$3,$A$1:$AB$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=70593215
    C  =sum(D98:AB98)   <- as written in C98  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=70593215
    D:G  entered values: D=5921249, E=4678208, F=58038499, G=1955259  fmt #,##0
[99] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B  =index(A99:AB99,,match($A$3,$A$1:$AB$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=33811.6248
    C  =sum(D99:AB99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=33811.6248
    D:G  =(D98/D97)*D17   <- as written in D99  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6754.559849, E=4124.996081, F=21368.26226, G=1563.806617
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B  =index(A100:AB100,,match($A$3,$A$1:$AB$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3773.805016
    C  =sum(D100:AB100)   <- as written in C100  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3773.805016
    D:G  =D95*D17   <- as written in D100  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1124.6725, E=162.2071176, F=2256.042369, G=230.8830301
[101] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B  =index(A101:AB101,,match($A$3,$A$1:$AB$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=742.5955593
    C  =sum(D101:AB101)   <- as written in C101  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=742.5955593
    D:G  =D96*D99   <- as written in D101  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=219.9548075, E=25.92539589, F=447.381775, G=49.333581
[103] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B  =index(A103:AB103,,match($A$3,$A$1:$AB$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.023
    C  entered values: C=0.023  fmt 0.00%
    D:G  =$C$103   <- as written in D103  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.023, E=0.023, F=0.023, G=0.023
[104] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B  =index(A104:AB104,,match($A$3,$A$1:$AB$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  entered values: C=0.52  fmt 0%
    D:G  =$C$104   <- as written in D104  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.52, E=0.52, F=0.52, G=0.52
[105] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(A105:AB105,,match($A$3,$A$1:$AB$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=0.01182453322
    C  =(ln(1+$C$103)-ln(1))*$C$104   <- as written in C105  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=0.01182453322
    D:G  =$C$105   <- as written in D105  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322
[106] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B  =index(A106:AB106,,match($A$3,$A$1:$AB$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10
    C  entered values: C=10  fmt #,##0
    D:G  =$C$106   <- as written in D106  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=10, E=10, F=10, G=10
[107] A="Discount rate"
    B  =index(A107:AB107,,match($A$3,$A$1:$AB$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.04
    C  =index('Moral weights and discount rate'!1:35,match("Overall discount rate",'Moral weights and discount rate'!A:A,0), match("Active",'Moral weights and discount rate'!1:1,0))   <- as written in C107  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.04
    D:G  =$C$107   <- as written in D107  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.04, E=0.04, F=0.04, G=0.04
[108] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(A108:AB108,,match($A$3,$A$1:$AB$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.007988230959
    C  =C105/(1+C107)^C106   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.007988230959
    D:G  =$C$108   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959
[109] A="Duration of long term benefits of SMC (in years)"
    B  =index(A109:AB109,,match($A$3,$A$1:$AB$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40
    C  =index('Deworm the World'!$A$1:$ZK$122,match("Duration of long-term benefits of deworming (in years)",'Deworm the World'!$A$1:$A$122,0),match($B$1,'Deworm the World'!$A$1:$ZK1,0))   <- as written in C109  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40
    D:G  =$C$109   <- as written in D109  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=40, E=40, F=40, G=40
[110] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B  =index(A110:AB110,,match($A$3,$A$1:$AB$1,0))   <- as written in B110  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1644336191
    C  =pv(C107,C109,-C108,,1)   <- as written in C110  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1644336191
    D:G  =$C$110   <- as written in D110  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191
[111] A="Multiplier for resource sharing within households" [note]
    B  =index(A111:AB111,,match($A$3,$A$1:$AB$1,0))   <- as written in B111  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2
    C  =index('Deworm the World'!$A$1:$ZK$122,match("Multiplier for resource sharing within households",'Deworm the World'!$A$1:$A$122,0),match($B$1,'Deworm the World'!$A$1:$ZK1,0))   <- as written in C111  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2
    D:G  =$C$111   <- as written in D111  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2
[112] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(A112:AB112,,match($A$3,$A$1:$AB$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.3288672381
    C  =C110*C111   <- as written in C112  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.3288672381
    D:G  =$C$112   <- as written in D112  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381
[113] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B  =index(A113:AB113,,match($A$3,$A$1:$AB$1,0))   <- as written in B113  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1241.080833
    C  =$C$112*C100   <- as written in C113  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1241.080833
    D:G  =D112*D100   <- as written in D113  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=369.8679389, E=53.34460677, F=741.9384229, G=75.92986445
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B  =index(A114:AB114,,match($A$3,$A$1:$AB$1,0))   <- as written in B114  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=244.2153507
    C  =$C$112*C101   <- as written in C114  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=244.2153507
    D:G  =D112*D101   <- as written in D114  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=72.33593005, E=8.526013343, F=147.1292087, G=16.22419853
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A115:AB115,,match($A$3,$A$1:$AB$1,0))   <- as written in B115  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZW$35,match($A115,'Moral weights and discount rate'!$A$1:$A$35,0),match($B$1,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in C115  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:G  =$C$115   <- as written in D115  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B  =index(A116:AB116,,match($A$3,$A$1:$AB$1,0))   <- as written in B116  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2142.829438
    C  =sum(D116:G116)   <- as written in C116  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2142.829438
    D:G  =D115*sum(D113:D114)   <- as written in D116  (pattern 3 of 3 in this row)  fmt 0
        values: D=637.9653289, E=89.26043681, F=1282.653463, G=132.9502097
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B  =index(A117:AB117,,match($A$3,$A$1:$AB$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1331109528
    C:G  =C116/C17   <- as written in C117  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1331109528, D=0.1909880019, E=0.04229674689, F=0.1287245599, G=0.194638116
[118] A="Internal validity adjustment — SMC" [note]
    B  =index(A118:AB118,,match($A$3,$A$1:$AB$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C:G  =C24   <- as written in C118  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.95, D=0.95, E=0.95, F=0.95, G=0.95
[119] A="External validity adjustment — SMC" [note]
    B  =index(A119:AB119,,match($A$3,$A$1:$AB$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:G  =C25   <- as written in C119  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1
[121] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B  =index(A121:AB121,,match($A$3,$A$1:$AB$1,0))   <- as written in B121  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2035.687967
    C  =sum(D121:AB121)   <- as written in C121  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2035.687967
    D:G  =D116*D118*D119   <- as written in D121  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=606.0670624, E=84.79741497, F=1218.52079, G=126.3026992
[123] A="Initial results" [note]
[124] A="Initial cost per life saved estimate"
    B  =index(A124:AB124,,match($A$3,$A$1:$AB$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2380.813268
    C:G  =C14/C89   <- as written in C124  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2380.813268, D=1205.32598, E=5853.773942, F=2736.453711, G=2335.433421
[125] A="Total units of value generated"
    B  =index(A125:AB125,,match($A$3,$A$1:$AB$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7384.326694
    C:G  =sum(C72,C86,C121)   <- as written in C125  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=7384.326694, D=2446.099958, E=403.5546588, F=4193.374616, G=341.2974614
[126] A="Units of value generated per dollar spent"
    B  =index(A126:AB126,,match($A$3,$A$1:$AB$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06620743704
    C:G  =C125/C14   <- as written in C126  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06620743704, D=0.1260839665, E=0.02454233995, F=0.05890363522, G=0.07586067492
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A128:AB128,,match($A$3,$A$1:$AB$1,0))   <- as written in B128  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=19.24723188
    C:G  =C126/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C128  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=19.24723188, D=36.65399914, E=7.134728803, F=17.12393617, G=22.05353456
[130] A="Downside adjustments — Malaria Consortium" [note]
[132] A="Risk of wastage"
[133] A="Double treatment" [note]
    B  =index(C133:AB133,,match($A$3,$C$1:$AB$1,0))   <- as written in B133  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C133   <- as written in D133  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[134] A="Ineffective goods" [note]
    B  =index(C134:AB134,,match($A$3,$C$1:$AB$1,0))   <- as written in B134  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C134   <- as written in D134  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[135] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C135:AB135,,match($A$3,$C$1:$AB$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C135   <- as written in D135  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[136] A="Total adjustment for risk of wastage"
    B  =index(C136:AB136,,match($A$3,$C$1:$AB$1,0))   <- as written in B136  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:G  =SUM(C133:C135)   <- as written in C136  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0
[138] A="Quality of monitoring and evaluation"
    B  =index(C138:AB138,,match($A$3,$C$1:$AB$1,0))   <- as written in B138  fmt 0%
        values: B=
[139] A="Misappropriation without monitoring results" [note]
    B  =index(C139:AB139,,match($A$3,$C$1:$AB$1,0))   <- as written in B139  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C139   <- as written in D139  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[140] A="False monitoring results" [note]
    B  =index(C140:AB140,,match($A$3,$C$1:$AB$1,0))   <- as written in B140  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:G  =$C140   <- as written in D140  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[141] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C141:AB141,,match($A$3,$C$1:$AB$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =SUM(C138:C140)   <- as written in C141  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:G  =sum(D138:D140)   <- as written in D141  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[143] A="Confidence in funds being used for intended purpose"
[144] A="Change of priorities" [note]
    B  =index(C144:AB144,,match($A$3,$C$1:$AB$1,0))   <- as written in B144  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:G  =$C144   <- as written in D144  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[145] A="Non-funding bottlenecks" [note]
    B  =index(C145:AB145,,match($A$3,$C$1:$AB$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C145   <- as written in D145  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[146] A="Within-org fungibility" [note]
    B  =index(C146:AB146,,match($A$3,$C$1:$AB$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:G  =$C146   <- as written in D146  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05
[147] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C147:AB147,,match($A$3,$C$1:$AB$1,0))   <- as written in B147  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07
    C  =SUM(C144:C146)   <- as written in C147  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.07
    D:G  =sum(D144:D146)   <- as written in D147  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.07, E=0.07, F=0.07, G=0.07
[149] A="Total downside adjustment factor"
    B  =index(C149:AB149,,match($A$3,$C$1:$AB$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.91
    C:G  =1-sum(C136,C141,C147)   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.91, D=0.91, E=0.91, F=0.91, G=0.91
[151] A="Results after downside adjustments"
[152] A="Malaria-attributable deaths averted"
    B  =index(C152:AB152,,match($A$3,$C$1:$AB$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=42.63047624
    C:G  =C89*C149   <- as written in C152  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=42.63047624, D=14.64708534, E=2.556182417, F=23.67417481, G=1.753033669
[153] A="Cost per death averted, after downside adjustments"
    B  =index(C153:AB153,,match($A$3,$C$1:$AB$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2616.278316
    C:G  =C14/C152   <- as written in C153  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2616.278316, D=1324.534044, E=6432.718617, F=3007.09199, G=2566.410353
[155] A="Total units of value generated"
    B  =index(C155:AB155,,match($A$3,$C$1:$AB$1,0))   <- as written in B155  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6719.737292
    C:G  =sum(C72,C86,C121)*C149   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6719.737292, D=2225.950962, E=367.2347395, F=3815.970901, G=310.5806899
[156] A="Units of value generated per dollar spent"
    B  =index(C156:AB156,,match($A$3,$C$1:$AB$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.0602487677
    C:G  =C155/C14   <- as written in C156  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.0602487677, D=0.1147364095, E=0.02233352936, F=0.05360230805, G=0.06903321418
[157] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C157:AB157,,match($A$3,$C$1:$AB$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.51498101
    C:G  =C156/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C157  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.51498101, D=33.35513921, E=6.492603211, F=15.58278192, G=20.06871645
[159] A="Inclusion/exclusion — SMC"
[160] A="Included effects"
[161]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="SMC",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A161; the stored result is all the export keeps
        values: A=Malaria child mortality
[162] A="Developmental effects"
[163] A="Malaria adult mortality"
[165] A="Adjustments for excluded effects"
[166]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="SMC",InclusionExclusion!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A166; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C166:AA166,,match($A$3,$C$1:$AA$1,0))   <- as written in B166  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A166),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A166)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C166  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C166   <- as written in D166  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[167] A="Short-term anemia effects"
    B  =index(C167:AA167,,match($A$3,$C$1:$AA$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A167),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A167)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C167  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C167   <- as written in D167  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[168] A="Investment of income increases"
    B  =index(C168:AA168,,match($A$3,$C$1:$AA$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.05
    C  =iferror(if(isblank(A168),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A168)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C168  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.05
    D:G  =$C168   <- as written in D168  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05
[169] A="Rebound effects / decreased immunity development"
    B  =index(C169:AA169,,match($A$3,$C$1:$AA$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A169),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A169)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C169  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C169   <- as written in D169  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[170] A="Drug resistance"
    B  =index(C170:AA170,,match($A$3,$C$1:$AA$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A170),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A170)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C170  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C170   <- as written in D170  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[171] A="Effect on fertility"
    B  =index(C171:AA171,,match($A$3,$C$1:$AA$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A171),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A171)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C171  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:G  =$C171   <- as written in D171  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified
[172] A="Treatment costs averted from prevention"
    B  =index(C172:AA172,,match($A$3,$C$1:$AA$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A172),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A172)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C172  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C172   <- as written in D172  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[173] A="Subnational adjustments"
    B  =index(C173:AA173,,match($A$3,$C$1:$AA$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.032
    C  =iferror(if(isblank(A173),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A173)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C173  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.032
    D:G  =$C173   <- as written in D173  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.032, E=0.032, F=0.032, G=0.032
[174] A="Marginal funding goes to lower priority areas"
    B  =index(C174:AA174,,match($A$3,$C$1:$AA$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A174),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A174)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C174  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:G  =$C174   <- as written in D174  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025
[175] A="Counterfactual mortality rates"
    B  =index(C175:AA175,,match($A$3,$C$1:$AA$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.016
    C  =iferror(if(isblank(A175),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A175)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C175  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.016
    D:G  =$C175   <- as written in D175  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.016, E=-0.016, F=-0.016, G=-0.016
[176] A="Serious adverse events due to side effects of treatment"
    B  =index(C176:AA176,,match($A$3,$C$1:$AA$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.006
    C  =iferror(if(isblank(A176),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A176)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C176  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.006
    D:G  =$C176   <- as written in D176  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.006, E=-0.006, F=-0.006, G=-0.006
[177] A="Failure to ingest first day of treatment of SMC"
    B  =index(C177:AA177,,match($A$3,$C$1:$AA$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.035
    C  =iferror(if(isblank(A177),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A177)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C177  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.035
    D:G  =$C177   <- as written in D177  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.035, E=-0.035, F=-0.035, G=-0.035
[178]
    B  =index(C178:AA178,,match($A$3,$C$1:$AA$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A178),"",index(InclusionExclusion!$M:M,match(A178,InclusionExclusion!C:C,0))),"Not specified")   <- as written in C178  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:G  =$C178   <- as written in D178  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=
[179] A="Total adjustment factor for excluded effects"
    B  =index(C179:AA179,,match($A$3,$C$1:$AA$1,0))   <- as written in B179  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.16
    C:G  =1+sum(C163:C178)   <- as written in C179  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.16, D=1.16, E=1.16, F=1.16, G=1.16
[181] A="Results after adjustments for excluded effects"
[183] A="Total units of value generated, before accounting for leverage/funging" [note]
    B  =index(A183:AB183,,match($A$3,$A$1:$AB$1,0))   <- as written in B183  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7794.895259
    C:G  =C155*C179   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=7794.895259, D=2582.103116, E=425.9922978, F=4426.526245, G=360.2736003
[184] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(C184:AA184,,match($A$3,$C$1:$AA$1,0))   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06988857054
    C:G  =C183/C14   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06988857054, D=0.133094235, E=0.02590689405, F=0.06217867734, G=0.08007852844
[186] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(A186:AB186,,match($A$3,$A$1:$AB$1,0))   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=20.31737798
    C:G  =C184/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C186  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=20.31737798, D=38.69196149, E=7.531419725, F=18.07602702, G=23.27971108
[188] A="Leverage/Funging adjustment" [note]
[190] A="Cost per treatment breakdown:"
[191] A="Philanthropic actors" [note]
    B  =index(A191:AB191,,match($A$3,$A$1:$AB$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=6.211924778
    C  =sumproduct(D191:G191,D18:G18)   <- as written in C191  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=6.211924778
    D:G  =D16*D8   <- as written in D191  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=5.278531493, E=7.104274232, F=6.353336314, G=5.956638921
[192] A="Domestic government" [note]
    B  =index(A192:AB192,,match($A$3,$A$1:$AB$1,0))   <- as written in B192  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.7164331248
    C  =sumproduct(D192:G192,D18:G18)   <- as written in C192  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.7164331248
    D:G  =D16*D9   <- as written in D192  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.5294248801, E=0.6874640479, F=0.7911933148, G=0.6298690432
[193] A="Total costs"
    B  =index(A193:AB193,,match($A$3,$A$1:$AB$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=6.928357903
    C:G  =sum(C191:C192)   <- as written in C193  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=6.928357903, D=5.807956373, E=7.791738279, F=7.144529628, G=6.586507965
[194] A="CHECKSUM"
    B:G  =B193-B16   <- as written in B194  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=2.634603646e-10
[196] A="Total expenditure attributable to different actors:"
[197] A="Philanthropic actors"
    B  =index(A197:AB197,,match($A$3,$A$1:$AB$1,0))   <- as written in B197  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:G  =C13   <- as written in C197  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=17632.10278, E=14992.42064, F=63306.71343, G=4068.763148
[198] A="Domestic government"
    B  =index(A198:AB198,,match($A$3,$A$1:$AB$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=11533.1906
    C  =sum(D198:G198)   <- as written in C198  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=11533.1906
    D:G  =D192/D191*D197   <- as written in D198  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=1768.460397, E=1450.781578, F=7883.708019, G=430.240608
[199] A="Total expenditure"
    B  =index(A199:AB199,,match($A$3,$A$1:$AB$1,0))   <- as written in B199  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=111533.1906
    C:G  =sum(C197:C198)   <- as written in C199  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=111533.1906, D=19400.56318, E=16443.20222, F=71190.42145, G=4499.003756
[201] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[202] A="Domestic government"
    B  =index(C202:AB202,,match($A$3,$C$1:$AB$1,0))   <- as written in B202  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.004962190749
    C:G  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in C202  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.004962190749, D=0.004962190749, E=0.004962190749, F=0.004962190749, G=0.004962190749
[203] A="The Global Fund"
    B  =index(C203:AB203,,match($A$3,$C$1:$AB$1,0))   <- as written in B203  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.02013223638
    C:G  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$35   <- as written in C203  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.02013223638, D=0.02013223638, E=0.02013223638, F=0.02013223638, G=0.02013223638
[205] A="Probability of scenarios in absence of philanthropic funding"
[206] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(C206:AB206,,match($A$3,$C$1:$AB$1,0))   <- as written in B206  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03165335671
    C  =sumproduct(D206:G206,$D$7:$G$7)/sum($D$7:$G$7)   <- as written in C206  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.03165335671
    D:G  entered values: D=0, E=0, F=0.05, G=0  fmt 0%
[207] A="Scenario 2: Global Fund and/or PMI would replace Malaria Consortium's costs" [note]
    B  =index(C207:AB207,,match($A$3,$C$1:$AB$1,0))   <- as written in B207  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4383057693
    C  =sumproduct(D207:G207,$D$7:$G$7)/sum($D$7:$G$7)   <- as written in C207  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4383057693
    D:G  entered values: D=0.6, E=0.55, F=0.35, G=0.7  fmt 0%
[208] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(C208:AB208,,match($A$3,$C$1:$AB$1,0))   <- as written in B208  fmt 0%
        values: B=0
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[209] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(C209:AB209,,match($A$3,$C$1:$AB$1,0))   <- as written in B209  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.530040874
    C  =sumproduct(D209:G209,$D$7:$G$7)/sum($D$7:$G$7)   <- as written in C209  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.530040874
    D:G  =1-sum(D206:D208)   <- as written in D209  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.4, E=0.45, F=0.6, G=0.3
[211] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[212] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C212:AB212,,match($A$3,$C$1:$AB$1,0))   <- as written in B212  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D212:AB212)   <- as written in C212  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:G  =D197   <- as written in D212  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=17632.10278, E=14992.42064, F=63306.71343, G=4068.763148
[213] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B  =index(C213:AB213,,match($A$3,$C$1:$AB$1,0))   <- as written in B213  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D213:AB213)   <- as written in C213  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:G  =D197   <- as written in D213  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=17632.10278, E=14992.42064, F=63306.71343, G=4068.763148
[214] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C214:AB214,,match($A$3,$C$1:$AB$1,0))   <- as written in B214  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D214:AB214)   <- as written in C214  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt "$"#,##0
[215] A="Scenario 4: Distributions would go unfunded"
    B  =index(C215:AB215,,match($A$3,$C$1:$AB$1,0))   <- as written in B215  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-11533.1906
    C  =sum(D215:AB215)   <- as written in C215  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-11533.1906
    D:G  =-D198   <- as written in D215  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-1768.460397, E=-1450.781578, F=-7883.708019, G=-430.240608
[218] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[219] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C219:AB219,,match($A$3,$C$1:$AB$1,0))   <- as written in B219  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6997.286558
    C  =sum(D219:AB219)   <- as written in C219  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6997.286558
    D:G  =D212*D$184   <- as written in D219  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2346.731232, E=388.4070532, F=3936.327708, G=325.8205655
[220] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B  =index(C220:AB220,,match($A$3,$C$1:$AB$1,0))   <- as written in B220  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6997.286558
    C  =sum(D220:AB220)   <- as written in C220  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6997.286558
    D:G  =D213*D$184   <- as written in D220  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2346.731232, E=388.4070532, F=3936.327708, G=325.8205655
[221] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C221:AB221,,match($A$3,$C$1:$AB$1,0))   <- as written in B221  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D221:AB221)   <- as written in C221  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D214*D$184   <- as written in D221  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[222] A="Scenario 4: Distributions would go unfunded"
    B  =index(C222:AB222,,match($A$3,$C$1:$AB$1,0))   <- as written in B222  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-797.6087004
    C  =sum(D222:AB222)   <- as written in C222  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-797.6087004
    D:G  =D215*D$184   <- as written in D222  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-235.3718838, E=-37.58524464, F=-490.1985372, G=-34.45303477
[224] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[225] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C225:AB225,,match($A$3,$C$1:$AB$1,0))   <- as written in B225  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-496.2190749
    C  =sum(D225:AB225)   <- as written in C225  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-496.2190749
    D  =-D212*D$202   <- as written in D225  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-87.49385731
    E:G  =-E212*E202   <- as written in E225  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=-74.39525101, F=-314.1399877, G=-20.18997885
[226] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B  =index(C226:AB226,,match($A$3,$C$1:$AB$1,0))   <- as written in B226  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2013.223638
    C  =sum(D226:AB226)   <- as written in C226  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2013.223638
    D:G  =-D213*D$203   <- as written in D226  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-354.9736611, E=-301.8309563, F=-1274.505719, G=-81.91330147
[227] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C227:AB227,,match($A$3,$C$1:$AB$1,0))   <- as written in B227  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D227:AB227)   <- as written in C227  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =-D214*D$202   <- as written in D227  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[228] A="Scenario 4: Distributions would go unfunded"
    B  =index(C228:AB228,,match($A$3,$C$1:$AB$1,0))   <- as written in B228  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=57.22989171
    C  =sum(D228:AB228)   <- as written in C228  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=57.22989171
    D:G  =-D215*D$202   <- as written in D228  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8.775437823, E=7.199054926, F=39.120463, G=2.134935965
[230] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[231] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C231:AB231,,match($A$3,$C$1:$AB$1,0))   <- as written in B231  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6501.067483
    C  =sum(D231:AB231)   <- as written in C231  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6501.067483
    D:G  =D219+D225   <- as written in D231  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2259.237375, E=314.0118022, F=3622.18772, G=305.6305866
[232] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B  =index(C232:AB232,,match($A$3,$C$1:$AB$1,0))   <- as written in B232  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4984.06292
    C  =sum(D232:AB232)   <- as written in C232  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4984.06292
    D:G  =D220+D226   <- as written in D232  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1991.757571, E=86.57609693, F=2661.821988, G=243.907264
[233] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C233:AB233,,match($A$3,$C$1:$AB$1,0))   <- as written in B233  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D233:AB233)   <- as written in C233  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D221+D227   <- as written in D233  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[234] A="Scenario 4: Distributions would go unfunded"
    B  =index(C234:AB234,,match($A$3,$C$1:$AB$1,0))   <- as written in B234  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-740.3788086
    C  =sum(D234:AB234)   <- as written in C234  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-740.3788086
    D:G  =D222+D228   <- as written in D234  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-226.596446, E=-30.38618972, F=-451.0780742, G=-32.3180988
[236] A="Net units of value created by philanthropic spending"
[237] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C237:AB237,,match($A$3,$C$1:$AB$1,0))   <- as written in B237  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=496.2190749
    C  =sum(D237:AB237)   <- as written in C237  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=496.2190749
    D:G  =(D$183*D$8)-D231   <- as written in D237  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=87.49385731, E=74.39525101, F=314.1399877, G=20.18997885
[238] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B  =index(C238:AB238,,match($A$3,$C$1:$AB$1,0))   <- as written in B238  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2013.223638
    C  =sum(D238:AB238)   <- as written in C238  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2013.223638
    D:G  =(D$183*D$8)-D232   <- as written in D238  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=354.9736611, E=301.8309563, F=1274.505719, G=81.91330147
[239] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C239:AB239,,match($A$3,$C$1:$AB$1,0))   <- as written in B239  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6997.286558
    C  =sum(D239:AB239)   <- as written in C239  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6997.286558
    D:G  =(D$183*D$8)-D233   <- as written in D239  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2346.731232, E=388.4070532, F=3936.327708, G=325.8205655
[240] A="Scenario 4: Distributions would go unfunded"
    B  =index(C240:AB240,,match($A$3,$C$1:$AB$1,0))   <- as written in B240  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7737.665367
    C  =sum(D240:AB240)   <- as written in C240  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7737.665367
    D:G  =(D$183*D$8)-D234   <- as written in D240  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2573.327678, E=418.7932429, F=4387.405782, G=358.1386643
[241] A="Overall"
    B  =index(C241:AB241,,match($A$3,$C$1:$AB$1,0))   <- as written in B241  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4855.787634
    C  =SUM(D241:G241)   <- as written in C241  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4855.787634
    D:G  =SUMPRODUCT(D237:D240,D206:D209)   <- as written in D241  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1242.315268, E=354.4639852, F=3094.22747, G=164.7809103
[244] A="Results after leverage / funging adjustment"
[246] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(C246:AB246,,match($A$3,$C$1:$AB$1,0))   <- as written in B246  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4855.787634
    C  =sum(D246:G246)   <- as written in C246  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4855.787634
    D:G  =D241   <- as written in D246  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1242.315268, E=354.4639852, F=3094.22747, G=164.7809103
[247] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(C247:AB247,,match($A$3,$C$1:$AB$1,0))   <- as written in B247  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.04855787634
    C:G  =C246/C197   <- as written in C247  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.04855787634, D=0.07045757861, E=0.02364287887, F=0.04887676682, G=0.04049901759
[249] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C249:AB249,,match($A$3,$C$1:$AB$1,0))   <- as written in B249  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.11631
    C:G  =C247/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C249  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=14.11631, D=20.48279489, E=6.873245551, F=14.20901498, G=11.77351092
[250] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C250:AB250,,match($A$3,$C$1:$AB$1,0))   <- as written in B250  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.3052100513
    C:G  =(C249-C186)/C186   <- as written in C250  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.3052100513, D=-0.4706188545, E=-0.087390452, F=-0.2139304194, G=-0.4942587185
[252] A="Cost per life saved estimates"
[253] A="Number of deaths averted, after downside adjustments"
    B  =index(C253:AB253,,match($A$3,$C$1:$AB$1,0))   <- as written in B253  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=42.63047624
    C:G  =C152   <- as written in C253  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=42.63047624, D=14.64708534, E=2.556182417, F=23.67417481, G=1.753033669
[254] A="Adjustments for excluded effects that impact cost per life saved"
    B  =index(C254:AB254,,match($A$3,$C$1:$AB$1,0))   <- as written in B254  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.089
    C:G  =sumif(InclusionExclusion!$N$51:$N$64,"Yes", InclusionExclusion!$M$51:$M$64)   <- as written in C254  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.089, D=-0.089, E=-0.089, F=-0.089, G=-0.089
[255] A="Funging adjustment"
    B  =index(C255:AB255,,match($A$3,$C$1:$AB$1,0))   <- as written in B255  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.3052100513
    C:G  =if(C250<0,C250,0)   <- as written in C255  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.3052100513, D=-0.4706188545, E=-0.087390452, F=-0.2139304194, G=-0.4942587185
[256] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C256:AB,,match($A$3,$C$1:$AB$1,0))   <- as written in B256  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4133.443807
    C:G  =C14/(C253*(1+C254)*(1+C255))   <- as written in C256  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4133.443807, D=2746.478976, E=7737.330882, F=4199.207609, G=5570.30938
```
