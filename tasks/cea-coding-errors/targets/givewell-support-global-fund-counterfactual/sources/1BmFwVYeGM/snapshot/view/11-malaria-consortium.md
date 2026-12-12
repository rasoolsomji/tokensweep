# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Active" | C="Overall" | D="Burkina Faso" | E="Chad" | F="Nigeria" | G="Togo"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C14   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:AE7,,match($A$3,$A$1:$AE$1,0))   <- as written in B7  (pattern 1 of 6 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:AE7)   <- as written in C7  (pattern 2 of 6 in this row)  fmt 0%
        values: C=1
    D  =11.3/(11.6+11.3+10.2+2.5)   <- as written in D7  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.3174157303
    E  =10.2/(11.6+11.3+10.2+2.5)   <- as written in E7  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2865168539
    F  =11.6/(11.6+11.3+10.2+2.5)   <- as written in F7  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.3258426966
    G  =2.5/(11.6+11.3+10.2+2.5)   <- as written in G7  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.0702247191
[8] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B  =index(A8:AE8,,match($A$3,$A$1:$AE$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9035603871
    C  =sumproduct(D8:G8,$D$7:$G$7)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9035603871
    D:G  entered values: D=0.9112141886, E=0.9167356498, F=0.8840541085, G=0.9057192658  fmt 0%
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B  =index(A9:AE9,,match($A$3,$A$1:$AE$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09643961286
    C  =sumproduct(D9:G9,$D$7:$G$7)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.09643961286
    D:G  entered values: D=0.08878581144, E=0.08326435016, F=0.1159458915, G=0.09428073423  fmt 0%
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B  =index(A13:AB13,,match($A$3,$A$1:$AB$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:G  =if($C$13*D7<>0,$C$13*D7,1)   <- as written in D13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[14] A="Total amount spent on the program by all contributors" [note]
    B  =index(A14:AB14,,match($A$3,$A$1:$AB$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=110699.6558
    C  =sum(D14:G14)   <- as written in C14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=110699.6558
    D:G  =D13/D8   <- as written in D14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=34834.37092, E=31254.03206, F=36857.77754, G=7753.475249
[15] A="Number of cycles of SMC per year"
    B  =index(A15:AB15,,match($A$3,$A$1:$AB$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4
    C  entered values: C=4  fmt #,##0
    D:G  =$C$15   <- as written in D15  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=4, E=4, F=4, G=4
[16] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B  =index(A16:AB16,,match($A$3,$A$1:$AB$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=7.16714388
    C  =sumproduct(D16:G16,D18:G18)   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=7.16714388
    D:G  entered values: D=6.062378279, E=8.169531551, F=7.786762946, G=6.799069906  fmt "$"#,##0.00
[17] A="Total number of children treated in one year"
    B  =index(A17:AB17,,match($A$3,$A$1:$AB$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15445.43512
    C  =sum(D17:AB17)   <- as written in C17  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15445.43512
    D:G  =D14/D16   <- as written in D17  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=5745.990982, E=3825.682277, F=4733.388931, G=1140.372927
[18] A="Percentage of treated children who reside in each country"
    B  =index(A18:AB18,,match($A$3,$A$1:$AB$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D18:AB18)   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:G  =D17/$C$17   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3720187187, E=0.2476901588, F=0.3064587624, G=0.07383236007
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
        values: B=361.5259521
    C  =SUMPRODUCT(D44:AB44,D18:AB18)   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0
        values: C=361.5259521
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
        values: B=3.440592257
    C  =SUMPRODUCT(D46:AB46,D18:AB18)   <- as written in C46  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.440592257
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
        values: B=1.725125436
    C  =sumproduct(D52:AB52,D18:AB18)   <- as written in C52  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1.725125436
    D:G  =D50/D49   <- as written in D52  (pattern 3 of 3 in this row)  fmt 0%
        values: D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[54] A="Malaria prevalence"
[55] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A55:AB55,,match($A$3,$A$1:$AB$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2856322136
    C  =sumproduct(D55:AB55,D18:AB18)   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2856322136
    D:G  entered values: D=0.403, E=0.092, F=0.271, G=0.404576675  fmt 0.0%
[56] A="Malaria prevalence (Age 5-9)" [note]
    B  =index(A56:AB56,,match($A$3,$A$1:$AB$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3141009332
    C  =sumproduct(D56:AB56,D18:AB18)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.3141009332
    D:G  entered values: D=0.443, E=0.099, F=0.307, G=0.415704916  fmt 0.0%
[57] A="Malaria prevalence (Age 10-14)" [note]
    B  =index(A57:AB57,,match($A$3,$A$1:$AB$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2565714039
    C  =sumproduct(D57:AB57,D18:AB18)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2565714039
    D:G  entered values: D=0.386, E=0.061, F=0.226, G=0.387410053  fmt 0.0%
[58] A="Malaria prevalence (Age 5-14)"
    B  =index(A58:AB58,,match($A$3,$A$1:$AB$1,0))   <- as written in B58  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.2853361686
    C  =sumproduct(D58:AB58,D18:AB18)   <- as written in C58  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.2853361686
    D:G  =average(D56:D57)   <- as written in D58  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[60] A="Mortality reduction in treated population"
[62] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B  =index($A$1:$AB$94,match($A62,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.440592257
    C  =sumproduct(D62:AB62,D18:AB18)   <- as written in C62  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.440592257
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
        values: B=5.160888385
    C  =sumproduct(D64:AB64,D18:AB18)   <- as written in C64  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=5.160888385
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
        values: B=3.612621869
    C  =C64*$C$65   <- as written in C66  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.612621869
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
        values: B=2.867319909
    C  =C66*$C$27*$C$67   <- as written in C68  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=2.867319909
    D:G  =D66*D27*D67   <- as written in D68  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=4.450526732, E=1.196280955, F=2.413816408, G=2.378339889
[69] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B  =index($A$1:$AB$94,match($A69,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B69  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=44.28700361
    C  =sum(D69:AB69)   <- as written in C69  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=44.28700361
    D:G  =D17*D68/1000   <- as written in D69  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=25.57268647, E=4.576590849, F=11.42553187, G=2.712194421
[70] A="Value assigned to averting the death of an individual under 5" [note]
    B  =index($A$1:$AB$94,match($A70,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B70  (pattern 1 of 3 in this row)  fmt 0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZU$28,match($A70,'Moral weights'!$A$1:$A$28,0),match($B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C70  (pattern 2 of 3 in this row)  fmt 0
        values: C=100
    D:G  =$C$70   <- as written in D70  (pattern 3 of 3 in this row)  fmt 0
        values: D=100, E=100, F=100, G=100
[72] A="Total units of value from mortality reduction among treated population" [note]
    B  =index($A$1:$AB$94,match($A72,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4428.700361
    C  =sum(D72:AB72)   <- as written in C72  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4428.700361
    D:G  =D69*D70   <- as written in D72  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2557.268647, E=457.6590849, F=1142.553187, G=271.2194421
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
        values: B=1.725125436
    C:G  =C52   <- as written in C79  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.725125436, D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[80] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B  =index($A$1:$AB$94,match($A80,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.9009721932
    C  =C68*$C$78*(C79-1)   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=0.9009721932
    D:G  =D68*D78*(D79-1)   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=1.18725981, E=0.4347787916, F=0.6356623212, G=1.425519053
[81] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B  =index($A$1:$AB$94,match($A81,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B81  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=13.91590755
    C:G  =C17*C80/1000   <- as written in C81  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=13.91590755, D=6.82198416, E=1.663325518, F=3.008836995, G=1.625623335
[82] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B  =index($A$1:$AB$94,match($A82,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B82  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.31
    C  entered values: C=0.31  fmt 0%
    D:G  =$C$82   <- as written in D82  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.31, E=0.31, F=0.31, G=0.31
[83] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B  =index($A$1:$AB$94,match($A83,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B83  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=4.067128702
    C  =sum(D83:AB83)   <- as written in C83  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=4.067128702
    D:G  =D81*D82   <- as written in D83  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=2.11481509, E=0.5156309104, F=0.9327394685, G=0.5039432337
[84] A="Value assigned to averting the death of an individual 5 or older" [note]
    B  =index($A$1:$AB$94,match($A84,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt 0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZU$28,match($A84,'Moral weights'!$A$1:$A$28,0),match($B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C84  (pattern 2 of 3 in this row)  fmt 0
        values: C=100
    D:G  =$C$84   <- as written in D84  (pattern 3 of 3 in this row)  fmt 0
        values: D=100, E=100, F=100, G=100
[86] A="Total units of value from mortality reduction among untargeted population" [note]
    B  =index($A$1:$AB$94,match($A86,$A$1:$A$94,0),match($A$3,$A$1:$AB$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=406.7128702
    C  =sum(D86:AB86)   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=406.7128702
    D:G  =D83*D84   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=211.481509, E=51.56309104, F=93.27394685, G=50.39432337
[88] A="Total mortality reduction"
[89] A="Malaria-attributable deaths averted in treated and untreated populations"
    B  =index(A89:AB89,,match($A$3,$A$1:$AB$1,0))   <- as written in B89  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=48.35413231
    C  =sum(D89:G89)   <- as written in C89  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=48.35413231
    D:G  =D83+D69   <- as written in D89  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=27.68750156, E=5.09222176, F=12.35827134, G=3.216137655
[91] A="Long-term income increases for children currently aged 14 and under"
[93] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A93:AB93,,match($A$3,$A$1:$AB$1,0))   <- as written in B93  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2856322136
    C:G  =C55   <- as written in C93  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2856322136, D=0.403, E=0.092, F=0.271, G=0.404576675
[94] A="Malaria prevalence (Age 5-14)" [note]
    B  =index(A94:AB94,,match($A$3,$A$1:$AB$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2853361686
    C:G  =C58   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2853361686, D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[95] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B  =index(A95:AB95,,match($A$3,$A$1:$AB$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.238636694
    C:G  =C93*C67*(C23/C26)   <- as written in C95  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.238636694, D=0.336693773, E=0.07686309458, F=0.2264119416, G=0.3380110351
[96] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B  =index(A96:AB96,,match($A$3,$A$1:$AB$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02241654594
    C:G  =C94*((C23/C26)*C78*C82)*C65   <- as written in C96  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02241654594, D=0.03256389941, E=0.006284950429, F=0.02093674112, G=0.03154711106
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
        values: B=31858.38535
    C  =sum(D99:AB99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=31858.38535
    D:G  =(D98/D97)*D17   <- as written in D99  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=11619.06021, E=7477.912823, F=10150.64113, G=2610.771182
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B  =index(A100:AB100,,match($A$3,$A$1:$AB$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3685.847574
    C  =sum(D100:AB100)   <- as written in C100  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3685.847574
    D:G  =D95*D17   <- as written in D100  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1934.639383, E=294.0537787, F=1071.695778, G=385.4586335
[101] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B  =index(A101:AB101,,match($A$3,$A$1:$AB$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=720.2438534
    C  =sum(D101:AB101)   <- as written in C101  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=720.2438534
    D:G  =D96*D99   <- as written in D101  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=378.3619081, E=46.9983114, F=212.5213455, G=82.36228843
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
        values: B=0.03995
    C  =index('User inputs'!$A$1:$AAB$24,match($A107,'User inputs'!$A$1:$A$24,0),match($B$1,'User inputs'!$A$1:$AAB$1,0))   <- as written in C107  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03995
    D:G  =$C$107   <- as written in D107  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.03995, E=0.03995, F=0.03995, G=0.03995
[108] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(A108:AB108,,match($A$3,$A$1:$AB$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.007992072471
    C  =C105/(1+C107)^C106   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.007992072471
    D:G  =$C$108   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.007992072471, E=0.007992072471, F=0.007992072471, G=0.007992072471
[109] A="Duration of long term benefits of SMC (in years)"
    B  =index(A109:AB109,,match($A$3,$A$1:$AB$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40
    C  =index('Deworm the World'!$A$1:$ZT$124,match("Duration of long-term benefits of deworming (in years)",'Deworm the World'!$A$1:$A$124,0),match($B$1,'Deworm the World'!$A$1:$ZT1,0))   <- as written in C109  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40
    D:G  =$C$109   <- as written in D109  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=40, E=40, F=40, G=40
[110] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B  =index(A110:AB110,,match($A$3,$A$1:$AB$1,0))   <- as written in B110  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1646272583
    C  =pv(C107,C109,-C108,,1)   <- as written in C110  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1646272583
    D:G  =$C$110   <- as written in D110  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1646272583, E=0.1646272583, F=0.1646272583, G=0.1646272583
[111] A="Multiplier for resource sharing within households" [note]
    B  =index(A111:AB111,,match($A$3,$A$1:$AB$1,0))   <- as written in B111  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2
    C  =index('Deworm the World'!$A$1:$ZT$124,match("Multiplier for resource sharing within households",'Deworm the World'!$A$1:$A$124,0),match($B$1,'Deworm the World'!$A$1:$ZT1,0))   <- as written in C111  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2
    D:G  =$C$111   <- as written in D111  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2
[112] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(A112:AB112,,match($A$3,$A$1:$AB$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.3292545165
    C  =C110*C111   <- as written in C112  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.3292545165
    D:G  =$C$112   <- as written in D112  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.3292545165, E=0.3292545165, F=0.3292545165, G=0.3292545165
[113] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B  =index(A113:AB113,,match($A$3,$A$1:$AB$1,0))   <- as written in B113  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1213.581961
    C  =$C$112*C100   <- as written in C113  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1213.581961
    D:G  =D112*D100   <- as written in D113  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=636.9887549, E=96.81853473, F=352.8606754, G=126.913996
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B  =index(A114:AB114,,match($A$3,$A$1:$AB$1,0))   <- as written in B114  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=237.1435417
    C  =$C$112*C101   <- as written in C114  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=237.1435417
    D:G  =D112*D101   <- as written in D114  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=124.5773671, E=15.4744063, F=69.97361286, G=27.11815546
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A115:AB115,,match($A$3,$A$1:$AB$1,0))   <- as written in B115  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZW$28,match($A115,'Moral weights'!$A$1:$A$28,0),match($B$1,'Moral weights'!$A$1:$ZW1,0))   <- as written in C115  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:G  =$C$115   <- as written in D115  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B  =index(A116:AB116,,match($A$3,$A$1:$AB$1,0))   <- as written in B116  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2092.954489
    C  =sum(D116:G116)   <- as written in C116  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2092.954489
    D:G  =D115*sum(D113:D114)   <- as written in D116  (pattern 3 of 3 in this row)  fmt 0
        values: D=1098.707667, E=162.0044692, F=610.0209308, G=222.2214211
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B  =index(A117:AB117,,match($A$3,$A$1:$AB$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1355063469
    C:G  =C116/C17   <- as written in C117  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1355063469, D=0.1912129119, E=0.0423465561, F=0.1288761476, G=0.1948673244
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
        values: B=1988.306764
    C  =sum(D121:AB121)   <- as written in C121  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1988.306764
    D:G  =D116*D118*D119   <- as written in D121  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1043.772284, E=153.9042457, F=579.5198843, G=211.11035
[123] A="Initial results" [note]
[124] A="Initial cost per death averted estimate"
    B  =index(A124:AB124,,match($A$3,$A$1:$AB$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2289.352543
    C:G  =C14/C89   <- as written in C124  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2289.352543, D=1258.126193, E=6137.602316, F=2982.437959, G=2410.803293
[125] A="Total units of value generated"
    B  =index(A125:AB125,,match($A$3,$A$1:$AB$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6823.719995
    C:G  =sum(C72,C86,C121)   <- as written in C125  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6823.719995, D=3812.52244, E=663.1264216, F=1815.347018, G=532.7241155
[126] A="Units of value generated per dollar spent"
    B  =index(A126:AB126,,match($A$3,$A$1:$AB$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06164174538
    C:G  =C125/C14   <- as written in C126  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06164174538, D=0.1094471449, E=0.02121730791, F=0.04925275312, G=0.06870778565
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A128:AB128,,match($A$3,$A$1:$AB$1,0))   <- as written in B128  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.91782972
    C:G  =C126/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C128  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.91782972, D=31.8137537, E=6.167380691, F=14.31663621, G=19.9717642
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
        values: B=0.04
    C  entered values: C=0.04  fmt 0%
    D:G  =$C144   <- as written in D144  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04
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
        values: B=0.09
    C  =SUM(C144:C146)   <- as written in C147  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =sum(D144:D146)   <- as written in D147  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[149] A="Total downside adjustment factor"
    B  =index(C149:AB149,,match($A$3,$C$1:$AB$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.89
    C:G  =1-sum(C136,C141,C147)   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.89, D=0.89, E=0.89, F=0.89, G=0.89
[151] A="Results after downside adjustments"
[152] A="Malaria-attributable deaths averted"
    B  =index(C152:AB152,,match($A$3,$C$1:$AB$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=43.03517776
    C:G  =C89*C149   <- as written in C152  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=43.03517776, D=24.64187639, E=4.532077366, F=10.99886149, G=2.862362513
[153] A="Cost per death averted, after downside adjustments"
    B  =index(C153:AB153,,match($A$3,$C$1:$AB$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2572.306228
    C:G  =C14/C152   <- as written in C153  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2572.306228, D=1413.624935, E=6896.182377, F=3351.053886, G=2708.767745
[155] A="Total units of value generated"
    B  =index(C155:AB155,,match($A$3,$C$1:$AB$1,0))   <- as written in B155  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6073.110796
    C:G  =sum(C72,C86,C121)*C149   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6073.110796, D=3393.144972, E=590.1825153, F=1615.658846, G=474.1244628
[156] A="Units of value generated per dollar spent"
    B  =index(C156:AB156,,match($A$3,$C$1:$AB$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.05486115339
    C:G  =C155/C14   <- as written in C156  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.05486115339, D=0.09740795892, E=0.01888340404, F=0.04383495028, G=0.06114992923
[157] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C157:AB157,,match($A$3,$C$1:$AB$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.94686845
    C:G  =C156/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C157  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.94686845, D=28.31424079, E=5.488968815, F=12.74180622, G=17.77487014
[159] A="Inclusion/exclusion — SMC"
[160] A="Included effects"
[161]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="SMC",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A161; the stored result is all the export keeps
        values: A=Malaria child mortality
[162]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A162; the stored result is all the export keeps
        values: A=Developmental effects
[163]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A163; the stored result is all the export keeps
        values: A=Malaria adult mortality
[165] A="Adjustments for excluded effects"
[166]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="SMC",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A166; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C166:AA166,,match($A$3,$C$1:$AA$1,0))   <- as written in B166  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A166),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A166)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C166  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C166   <- as written in D166  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[167]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A167; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C167:AA167,,match($A$3,$C$1:$AA$1,0))   <- as written in B167  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A167),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A167)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C167  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C167   <- as written in D167  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[168]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A168; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C168:AA168,,match($A$3,$C$1:$AA$1,0))   <- as written in B168  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A168),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A168)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C168  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C168   <- as written in D168  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[169]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A169; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Rebound effects / decreased immunity dev…
    B  =index(C169:AA169,,match($A$3,$C$1:$AA$1,0))   <- as written in B169  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A169),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A169)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C169  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C169   <- as written in D169  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[170]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A170; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Drug resistance
    B  =index(C170:AA170,,match($A$3,$C$1:$AA$1,0))   <- as written in B170  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A170),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A170)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C170  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C170   <- as written in D170  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[171]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A171; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Effect on fertility
    B  =index(C171:AA171,,match($A$3,$C$1:$AA$1,0))   <- as written in B171  (pattern 2 of 4 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A171),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A171)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C171  (pattern 3 of 4 in this row)  fmt 0%
        values: C=Not specified
    D:G  =$C171   <- as written in D171  (pattern 4 of 4 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified
[172]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A172; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Treatment costs averted from prevention
    B  =index(C172:AA172,,match($A$3,$C$1:$AA$1,0))   <- as written in B172  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A172),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A172)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C172  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C172   <- as written in D172  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[173]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A173; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Subnational adjustments
    B  =index(C173:AA173,,match($A$3,$C$1:$AA$1,0))   <- as written in B173  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.032
    C  =iferror(if(isblank(A173),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A173)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C173  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.032
    D:G  =$C173   <- as written in D173  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.032, E=0.032, F=0.032, G=0.032
[174]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A174; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C174:AA174,,match($A$3,$C$1:$AA$1,0))   <- as written in B174  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A174),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A174)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C174  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:G  =$C174   <- as written in D174  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025
[175]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A175; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Spillover effects prevent child deaths <…
    B  =index(C175:AA175,,match($A$3,$C$1:$AA$1,0))   <- as written in B175  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.0045
    C  =iferror(if(isblank(A175),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A175)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C175  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.0045
    D:G  =$C175   <- as written in D175  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.0045, E=-0.0045, F=-0.0045, G=-0.0045
[176]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A176; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Counterfactual mortality rates
    B  =index(C176:AA176,,match($A$3,$C$1:$AA$1,0))   <- as written in B176  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.016
    C  =iferror(if(isblank(A176),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A176)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C176  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.016
    D:G  =$C176   <- as written in D176  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.016, E=-0.016, F=-0.016, G=-0.016
[177]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A177; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Serious adverse events due to side effec…
    B  =index(C177:AA177,,match($A$3,$C$1:$AA$1,0))   <- as written in B177  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.006
    C  =iferror(if(isblank(A177),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A177)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C177  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.006
    D:G  =$C177   <- as written in D177  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.006, E=-0.006, F=-0.006, G=-0.006
[178]
    B  =index(C178:AA178,,match($A$3,$C$1:$AA$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A178),"",index(InclusionExclusion!$L:L,match(A178,InclusionExclusion!B:B,0))),"Not specified")   <- as written in C178  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:G  =$C178   <- as written in D178  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=
[179] A="Total adjustment factor for excluded effects"
    B  =index(C179:AA179,,match($A$3,$C$1:$AA$1,0))   <- as written in B179  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.2005
    C:G  =1+sum(C163:C178)   <- as written in C179  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.2005, D=1.2005, E=1.2005, F=1.2005, G=1.2005
[180] A="Checksum"
    B  =index(C180:AA180,,match($A$3,$C$1:$AA$1,0))   <- as written in B180  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:G  =if(C179=index(InclusionExclusion!$L:$L,match("SMC adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C180  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK
[182] A="Results after adjustments for excluded effects"
[184] A="Total units of value generated, before accounting for leverage/funging" [note]
    B  =index(A184:AB184,,match($A$3,$A$1:$AB$1,0))   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7290.76951
    C:G  =C155*C179   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=7290.76951, D=4073.470539, E=708.5141096, F=1939.598444, G=569.1864176
[185] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(C185:AA185,,match($A$3,$C$1:$AA$1,0))   <- as written in B185  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06586081465
    C:G  =C184/C14   <- as written in C185  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06586081465, D=0.1169382547, E=0.02266952655, F=0.05262385781, G=0.07341049004
[187] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(A187:AB187,,match($A$3,$A$1:$AB$1,0))   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=19.14421558
    C:G  =C185/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=19.14421558, D=33.99124607, E=6.589507062, F=15.29653837, G=21.3387316
[189] A="Leverage/Funging adjustment" [note]
[191] A="Cost per treatment breakdown:" [note]
[192] A="Philanthropic actors" [note]
    B  =index(A192:AB192,,match($A$3,$A$1:$AB$1,0))   <- as written in B192  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=6.474404848
    C  =sumproduct(D192:G192,D18:G18)   <- as written in C192  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=6.474404848
    D:G  entered values: D=5.524125104, E=7.489300815, F=6.883919774, G=6.158048603  fmt "$"#,##0.00
[193] A="Domestic government" [note]
    B  =index(A193:AB193,,match($A$3,$A$1:$AB$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.6927390321
    C  =sumproduct(D193:G193,D18:G18)   <- as written in C193  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.6927390321
    D:G  entered values: D=0.5382531747, E=0.6802307357, F=0.9028431717, G=0.6410213028  fmt "$"#,##0.00
[194] A="Total costs"
    B  =index(A194:AB194,,match($A$3,$A$1:$AB$1,0))   <- as written in B194  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=7.16714388
    C:G  =sum(C192:C193)   <- as written in C194  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=7.16714388, D=6.062378279, E=8.169531551, F=7.786762946, G=6.799069906
[195] A="CHECKSUM"
    B:G  =B194-B16   <- as written in B195  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0
[197] A="Total expenditure attributable to different actors:"
[198] A="Philanthropic actors"
    B  =index(A198:AB198,,match($A$3,$A$1:$AB$1,0))   <- as written in B198  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:G  =C13   <- as written in C198  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[199] A="Domestic government"
    B  =index(A199:AB199,,match($A$3,$A$1:$AB$1,0))   <- as written in B199  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=10699.65577
    C  =sum(D199:G199)   <- as written in C199  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=10699.65577
    D:G  =D193/D192*D198   <- as written in D199  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=3092.797888, E=2602.34667, F=4273.507876, G=731.0033394
[200] A="Total expenditure"
    B  =index(A200:AB200,,match($A$3,$A$1:$AB$1,0))   <- as written in B200  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=110699.6558
    C:G  =sum(C198:C199)   <- as written in C200  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=110699.6558, D=34834.37092, E=31254.03206, F=36857.77754, G=7753.475249
[202] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[203] A="Domestic government"
    B  =index(C203:AB203,,match($A$3,$C$1:$AB$1,0))   <- as written in B203  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.004775153033
    C:G  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$33   <- as written in C203  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.004775153033, D=0.004775153033, E=0.004775153033, F=0.004775153033, G=0.004775153033
[204] A="The Global Fund"
    B  =index(C204:AB204,,match($A$3,$C$1:$AB$1,0))   <- as written in B204  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.03145661934
    C:G  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$35   <- as written in C204  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.03145661934, D=0.03145661934, E=0.03145661934, F=0.03145661934, G=0.03145661934
[206] A="Probability of scenarios in absence of philanthropic funding"
[207] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(C207:AB207,,match($A$3,$C$1:$AB$1,0))   <- as written in B207  fmt 0%
        values: B=0.1
    C:G  entered values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1  fmt 0%
[208] A="Scenario 2: Global Fund costs would replace philanthropic costs" [note]
    B  =index(C208:AB208,,match($A$3,$C$1:$AB$1,0))   <- as written in B208  fmt 0%
        values: B=0.25
    C:G  entered values: C=0.25, D=0.25, E=0.25, F=0.25, G=0.25  fmt 0%
[209] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(C209:AB209,,match($A$3,$C$1:$AB$1,0))   <- as written in B209  fmt 0%
        values: B=0
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[210] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(C210:AB210,,match($A$3,$C$1:$AB$1,0))   <- as written in B210  fmt 0%
        values: B=0.65
    C:G  entered values: C=0.65, D=0.65, E=0.65, F=0.65, G=0.65  fmt 0%
[212] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[213] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C213:AB213,,match($A$3,$C$1:$AB$1,0))   <- as written in B213  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D213:AB213)   <- as written in C213  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:G  =D198   <- as written in D213  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[214] A="Scenario 2: Global Fund costs would replace philanthropic costs"
    B  =index(C214:AB214,,match($A$3,$C$1:$AB$1,0))   <- as written in B214  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D214:AB214)   <- as written in C214  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:G  =D198   <- as written in D214  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[215] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C215:AB215,,match($A$3,$C$1:$AB$1,0))   <- as written in B215  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D215:AB215)   <- as written in C215  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt "$"#,##0
[216] A="Scenario 4: Distributions would go unfunded"
    B  =index(C216:AB216,,match($A$3,$C$1:$AB$1,0))   <- as written in B216  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-10699.65577
    C  =sum(D216:AB216)   <- as written in C216  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-10699.65577
    D:G  =-D199   <- as written in D216  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-3092.797888, E=-2602.34667, F=-4273.507876, G=-731.0033394
[219] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[220] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C220:AB220,,match($A$3,$C$1:$AB$1,0))   <- as written in B220  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6591.557372
    C  =sum(D220:AB220)   <- as written in C220  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6591.557372
    D:G  =D213*D$185   <- as written in D220  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3711.804152, E=649.5201427, F=1714.709974, G=515.5231042
[221] A="Scenario 2: Global Fund costs would replace philanthropic costs"
    B  =index(C221:AB221,,match($A$3,$C$1:$AB$1,0))   <- as written in B221  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6591.557372
    C  =sum(D221:AB221)   <- as written in C221  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6591.557372
    D:G  =D214*D$185   <- as written in D221  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3711.804152, E=649.5201427, F=1714.709974, G=515.5231042
[222] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C222:AB222,,match($A$3,$C$1:$AB$1,0))   <- as written in B222  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D222:AB222)   <- as written in C222  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D215*D$185   <- as written in D222  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[223] A="Scenario 4: Distributions would go unfunded"
    B  =index(C223:AB223,,match($A$3,$C$1:$AB$1,0))   <- as written in B223  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-699.2121382
    C  =sum(D223:AB223)   <- as written in C223  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-699.2121382
    D:G  =D216*D$185   <- as written in D223  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-361.6663871, E=-58.99396692, F=-224.8884708, G=-53.66331336
[225] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[226] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C226:AB226,,match($A$3,$C$1:$AB$1,0))   <- as written in B226  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-477.5153033
    C  =sum(D226:AB226)   <- as written in C226  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-477.5153033
    D  =-D213*D$203   <- as written in D226  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-151.5708688
    E:G  =-E213*E203   <- as written in E226  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=-136.8161824, F=-155.5948741, G=-33.53337804
[227] A="Scenario 2: Global Fund costs would replace philanthropic costs"
    B  =index(C227:AB227,,match($A$3,$C$1:$AB$1,0))   <- as written in B227  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3145.661934
    C  =sum(D227:AB227)   <- as written in C227  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3145.661934
    D:G  =-D214*D$204   <- as written in D227  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-998.4825803, E=-901.2851609, F=-1024.990967, G=-220.9032257
[228] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C228:AB228,,match($A$3,$C$1:$AB$1,0))   <- as written in B228  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D228:AB228)   <- as written in C228  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =-D215*D$203   <- as written in D228  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[229] A="Scenario 4: Distributions would go unfunded"
    B  =index(C229:AB229,,match($A$3,$C$1:$AB$1,0))   <- as written in B229  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=51.09249372
    C  =sum(D229:AB229)   <- as written in C229  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=51.09249372
    D:G  =-D216*D$203   <- as written in D229  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=14.76858322, E=12.42660359, F=20.4066541, G=3.490652813
[231] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[232] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C232:AB232,,match($A$3,$C$1:$AB$1,0))   <- as written in B232  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6114.042069
    C  =sum(D232:AB232)   <- as written in C232  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6114.042069
    D:G  =D220+D226   <- as written in D232  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3560.233283, E=512.7039602, F=1559.1151, G=481.9897262
[233] A="Scenario 2: Global Fund costs would replace philanthropic costs"
    B  =index(C233:AB233,,match($A$3,$C$1:$AB$1,0))   <- as written in B233  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3445.895438
    C  =sum(D233:AB233)   <- as written in C233  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3445.895438
    D:G  =D221+D227   <- as written in D233  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2713.321571, E=-251.7650183, F=689.7190063, G=294.6198785
[234] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C234:AB234,,match($A$3,$C$1:$AB$1,0))   <- as written in B234  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D234:AB234)   <- as written in C234  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D222+D228   <- as written in D234  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[235] A="Scenario 4: Distributions would go unfunded"
    B  =index(C235:AB235,,match($A$3,$C$1:$AB$1,0))   <- as written in B235  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-648.1196445
    C  =sum(D235:AB235)   <- as written in C235  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-648.1196445
    D:G  =D223+D229   <- as written in D235  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-346.8978039, E=-46.56736332, F=-204.4818167, G=-50.17266055
[237] A="Net units of value created by philanthropic spending"
[238] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(C238:AB238,,match($A$3,$C$1:$AB$1,0))   <- as written in B238  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=477.5153033
    C  =sum(D238:AB238)   <- as written in C238  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=477.5153033
    D:G  =(D$184*D$8)-D232   <- as written in D238  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=151.5708688, E=136.8161824, F=155.5948741, G=33.53337804
[239] A="Scenario 2: Global Fund costs would replace philanthropic costs"
    B  =index(C239:AB239,,match($A$3,$C$1:$AB$1,0))   <- as written in B239  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3145.661934
    C  =sum(D239:AB239)   <- as written in C239  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3145.661934
    D:G  =(D$184*D$8)-D233   <- as written in D239  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=998.4825803, E=901.2851609, F=1024.990967, G=220.9032257
[240] A="Scenario 3: Government financial costs would stay the same"
    B  =index(C240:AB240,,match($A$3,$C$1:$AB$1,0))   <- as written in B240  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6591.557372
    C  =sum(D240:AB240)   <- as written in C240  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6591.557372
    D:G  =(D$184*D$8)-D234   <- as written in D240  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3711.804152, E=649.5201427, F=1714.709974, G=515.5231042
[241] A="Scenario 4: Distributions would go unfunded"
    B  =index(C241:AB241,,match($A$3,$C$1:$AB$1,0))   <- as written in B241  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7239.677017
    C  =sum(D241:AB241)   <- as written in C241  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7239.677017
    D:G  =(D$184*D$8)-D235   <- as written in D241  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4058.701955, E=696.087506, F=1919.19179, G=565.6957647
[242] A="Overall"
    B  =index(C242:AB242,,match($A$3,$C$1:$AB$1,0))   <- as written in B242  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5539.957075
    C  =SUM(D242:G242)   <- as written in C242  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5539.957075
    D:G  =SUMPRODUCT(D238:D241,D207:D210)   <- as written in D242  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2902.934003, E=691.4597874, F=1519.281893, G=426.2813913
[245] A="Results after leverage / funging adjustment"
[247] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(C247:AB247,,match($A$3,$C$1:$AB$1,0))   <- as written in B247  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5539.957075
    C  =sum(D247:G247)   <- as written in C247  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5539.957075
    D:G  =D242   <- as written in D247  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2902.934003, E=691.4597874, F=1519.281893, G=426.2813913
[248] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(C248:AB248,,match($A$3,$C$1:$AB$1,0))   <- as written in B248  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.05539957075
    C:G  =C247/C198   <- as written in C248  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.05539957075, D=0.09145526594, E=0.02413330238, F=0.04662623741, G=0.06070247012
[250] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(C250:AB250,,match($A$3,$C$1:$AB$1,0))   <- as written in B250  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1805.068138
    C:G  =C13/C247*index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C250  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1805.068138, D=1093.43075, E=4143.651723, F=2144.715198, G=1647.37942
[252] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C252:AB252,,match($A$3,$C$1:$AB$1,0))   <- as written in B252  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=16.10337392
    C:G  =C248/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C252  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=16.10337392, D=26.58393061, E=7.014992843, F=13.55316883, G=17.64480413
[253] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C253:AB253,,match($A$3,$C$1:$AB$1,0))   <- as written in B253  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1588386654
    C:G  =(C252-C187)/C187   <- as written in C253  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1588386654, D=-0.2179183264, E=0.06457019875, F=-0.1139715075, G=-0.1731090462
[255] A="Cost per life saved estimates" [note]
[256] A="Number of deaths averted, after downside adjustments"
    B  =index(C256:AB256,,match($A$3,$C$1:$AB$1,0))   <- as written in B256  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=43.03517776
    C:G  =C152   <- as written in C256  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=43.03517776, D=24.64187639, E=4.532077366, F=10.99886149, G=2.862362513
[257] A="Adjustments for excluded effects that impact cost per life saved" [note]
    B  =index(C257:AB257,,match($A$3,$C$1:$AB$1,0))   <- as written in B257  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.0935
    C:G  =sumif(InclusionExclusion!$M$52:$M$66,"Yes", InclusionExclusion!$L$52:$L$66)   <- as written in C257  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.0935, D=-0.0935, E=-0.0935, F=-0.0935, G=-0.0935
[258] A="Funging adjustment" [note]
    B  =index(C258:AB258,,match($A$3,$C$1:$AB$1,0))   <- as written in B258  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1588386654
    C:G  =if(C253<0,C253,0)   <- as written in C258  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1588386654, D=-0.2179183264, E=0, F=-0.1139715075, G=-0.1731090462
[259] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C259:AB,,match($A$3,$C$1:$AB$1,0))   <- as written in B259  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3373.459957
    C:G  =C14/(C256*(1+C257)*(1+C258))   <- as written in C259  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3373.459957, D=1993.950072, E=7607.481938, F=4172.207651, G=3613.730159
```
