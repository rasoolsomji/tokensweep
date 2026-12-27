# SMC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Active" | C="Overall" | D="Burkina Faso" | E="Chad" | F="Nigeria" | G="Togo"
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C13   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:Z7,,match($A$3,$A$1:$Z$1,0))   <- as written in B7  (pattern 1 of 6 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:Z7)   <- as written in C7  (pattern 2 of 6 in this row)  fmt 0%
        values: C=1
    D  =11.3/(11.6+11.3+10.2+2.5)   <- as written in D7  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.3174157303
    E  =10.2/(11.6+11.3+10.2+2.5)   <- as written in E7  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2865168539
    F  =11.6/(11.6+11.3+10.2+2.5)   <- as written in F7  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.3258426966
    G  =2.5/(11.6+11.3+10.2+2.5)   <- as written in G7  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.0702247191
[9] A="Number of children treated with SMC with a hypothetical donation"
[11] A="Arbitrary donation size" [note]
    B  =index(A11:W11,,match($A$3,$A$1:$W$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:G  =if($C$11*D7<>0,$C$11*D7,1)   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[12] A="Number of cycles of SMC per year"
    B  =index(A12:W12,,match($A$3,$A$1:$W$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4
    C  entered values: C=4  fmt #,##0
    D:G  =$C$12   <- as written in D12  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=4, E=4, F=4, G=4
[13] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B  =index(A13:W13,,match($A$3,$A$1:$W$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=7.423051272
    C  =sumproduct(D13:W13,D7:W7)   <- as written in C13  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=7.423051272
    D:G  entered values: D=6.062378279, E=8.767515119, F=7.700611769, G=6.8  fmt "$"#,##0.00
[14] A="Total number of children treated in one year with hypothetical donation ($100,000)"
    B  =index(A14:W14,,match($A$3,$A$1:$W$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13767.86893
    C  =sum(D14:W14)   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13767.86893
    D:G  =D11/D13   <- as written in D14  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=5235.828511, E=3267.93681, F=4231.387147, G=1032.716457
[15] A="Of all children treated by hypothetical donation, percentage who reside in each country"
    B  =index(A15:W15,,match($A$3,$A$1:$W$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D15:W15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:G  =D14/$C$14   <- as written in D15  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3802933147, E=0.237359669, F=0.3073378436, G=0.07500917266
[17] A="SMC effectiveness from RCTs"
[19] A="Relative risk for malaria cases (intention to treat effect)" [note]
    B  =index(A19:W19,,match($A$3,$A$1:$W$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.25
    C  entered values: C=0.25  fmt #,##0.00
    D:G  =$C$19   <- as written in D19  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.25, E=0.25, F=0.25, G=0.25
[20] A="Corresponding reduction in clinical malaria among children targeted"
    B  =index(A20:W20,,match($A$3,$A$1:$W$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.75
    C  =1-C19   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.75
    D:G  =$C$20   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.75, E=0.75, F=0.75, G=0.75
[21] A="Internal validity adjustment — SMC" [note]
    B  =index(A21:W21,,match($A$3,$A$1:$W$1,0))   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:G  =$C$21   <- as written in D21  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95
[22] A="External validity adjustment — SMC" [note]
    B  =index(A22:W22,,match($A$3,$A$1:$W$1,0))   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:G  =$C$22   <- as written in D22  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1
[23] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B  =index(A23:W23,,match($A$3,$A$1:$W$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8977
    C  entered values: C=0.8977  fmt 0%
    D:G  =$C$23   <- as written in D23  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8977, E=0.8977, F=0.8977, G=0.8977
[24] A="Expected reduction in malaria cases among children treated"
    B  =index(A24:W24,,match($A$3,$A$1:$W$1,0))   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7936949983
    C  =$C$20/C23*$C$21*$C$22   <- as written in C24  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.7936949983
    D:G  =D20/D23*D21*D22   <- as written in D24  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7936949983, E=0.7936949983, F=0.7936949983, G=0.7936949983
[26] A="Baseline mortality rate"
[28] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in the population of the ACCESS-SMC program."
[30] A="Below, we estimate the percent of deaths due to malaria in the ACCESS-SMC population (3- to 59-month olds in the specified countries) based on estimates from the Global Burden of Disease Project (GBD)."
[31] A="Percent of 3- to 59-month old deaths due to malaria—using 2017 GBD data"
[32] A="Number of under-5 deaths from malaria (per year)" [note]
    B  =index($A$1:$W$50,match($A32,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=132931.1625
    C  =sum(D32:W32)   <- as written in C32  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=132931.1625
    D:G  entered values: D=21006.97574, E=4662.141139, F=104085.48, G=3176.565652  fmt #,##0
[33] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$W$50,match($A33,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B33  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sum(D33:W33)   <- as written in C33  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt #,##0
[34] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$W$50,match($A34,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5786.56294
    C  =sum(D34:W34)   <- as written in C34  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5786.56294
    D:G  entered values: D=887.6601072, E=195.6659514, F=4604.66, G=98.57688146  fmt #,##0
[35] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B  =index($A$1:$W$50,match($A35,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=35491.82552
    C  =sum(D35:W35)   <- as written in C35  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=35491.82552
    D:G  entered values: D=6572.364954, E=1594.780807, F=26329.83, G=994.8497574  fmt #,##0
[36] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B  =index($A$1:$W$50,match($A36,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1
    C  entered values: C=1  fmt #,##0.0
    D:G  =$C$36   <- as written in D36  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1, E=1, F=1, G=1
[37] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B  =index($A$1:$W$50,match($A37,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3226.529593
    C  =sum(D37:W37)   <- as written in C37  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3226.529593
    D:G  =D35/11   <- as written in D37  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=597.4877231, E=144.9800734, F=2393.620909, G=90.44088704
[38] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B  =index($A$1:$W$50,match($A38,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B38  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6453.059185
    C  =sum(D38:W38)   <- as written in C38  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6453.059185
    D:G  =2*D37*D36   <- as written in D38  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1194.975446, E=289.9601468, F=4787.241818, G=180.8817741
[39] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B  =index($A$1:$W$50,match($A39,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B39  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=120691.5404
    C  =sum(D39:W39)   <- as written in C39  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=120691.5404
    D:G  =D32-sum(D33:D34,D38)   <- as written in D39  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=18924.34018, E=4176.51504, F=94693.57818, G=2897.106996
[40] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B  =index($A$1:$W$50,match($A40,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9079251103
    C:G  =C39/C32   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9079251103, D=0.9008598106, E=0.8958362512, F=0.909767416, G=0.912024908
[42] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B  =index($A$1:$W$50,match($A42,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=365.2257542
    C  =SUMPRODUCT(D42:W42,D15:W15)   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0
        values: C=365.2257542
    D:G  entered values: D=562.6615967, E=152.0889385, F=302.1808439, G=297.0026288  fmt 0
[43] A="Estimated population of 3-59 month olds" [note]
    B  =index($A$1:$W$50,match($A43,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B43  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40161691.91
    C  =sum(D43:W43)   <- as written in C43  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40161691.91
    D:G  =((56/59)*(D32/D42))*100000   <- as written in D43  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3543661.864, E=2909536.457, F=32693335.78, G=1015157.804
[44] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B  =index($A$1:$W$50,match($A44,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=3.475857025
    C  =SUMPRODUCT(D44:W44,D15:W15)   <- as written in C44  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.475857025
    D:G  =(D39/D43)*1000   <- as written in D44  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.340334634, E=1.435457195, F=2.896418365, G=2.853848914
[46] A="Mortality by age group"
[47] A="Malaria deaths in 3- to 59-month olds" [note]
    B  =index($A$1:$W$50,match($A47,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B47  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=120691.5404
    C  =sum(D47:W47)   <- as written in C47  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=120691.5404
    D:G  =D39   <- as written in D47  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=18924.34018, E=4176.51504, F=94693.57818, G=2897.106996
[48] A="Malaria deaths, all ages (GBD)" [note]
    B  =index($A$1:$W$50,match($A48,$A$1:$A$50,0),match($A$3,$A$1:$W$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=197398.5618
    C  =sum(D48:W48)   <- as written in C48  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=197398.5618
    D:G  entered values: D=30574.53, E=7679.41, F=152240.31, G=6904.311841  fmt #,##0
[50] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B  =index(A50:W50,,match($A$3,$A$1:$W$1,0))   <- as written in B50  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1.723717096
    C  =sumproduct(D50:W50,D15:W15)   <- as written in C50  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1.723717096
    D:G  =D48/D47   <- as written in D50  (pattern 3 of 3 in this row)  fmt 0%
        values: D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[52] A="Malaria prevalence"
[53] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A53:W53,,match($A$3,$A$1:$W$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2887308127
    C  =sumproduct(D53:W53,D15:W15)   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2887308127
    D:G  entered values: D=0.403, E=0.092, F=0.271, G=0.404576675  fmt 0.0%
[54] A="Malaria prevalence (Age 5-9)" [note]
    B  =index(A54:W54,,match($A$3,$A$1:$W$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3175029455
    C  =sumproduct(D54:W54,D15:W15)   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.3175029455
    D:G  entered values: D=0.443, E=0.099, F=0.307, G=0.415704916  fmt 0.0%
[55] A="Malaria prevalence (Age 10-14)" [note]
    B  =index(A55:W55,,match($A$3,$A$1:$W$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2597898195
    C  =sumproduct(D55:W55,D15:W15)   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2597898195
    D:G  entered values: D=0.386, E=0.061, F=0.226, G=0.387410053  fmt 0.0%
[56] A="Malaria prevalence (Age 5-14)"
    B  =index(A56:W56,,match($A$3,$A$1:$W$1,0))   <- as written in B56  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.2886463825
    C  =sumproduct(D56:W56,D15:W15)   <- as written in C56  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.2886463825
    D:G  =average(D54:D55)   <- as written in D56  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[58] A="Mortality reduction in treated population with hypothetical donation"
[60] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B  =index($A$1:$W$92,match($A60,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B60  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.475857025
    C  =sumproduct(D60:W60,D15:W15)   <- as written in C60  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.475857025
    D:G  =D44   <- as written in D60  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.340334634, E=1.435457195, F=2.896418365, G=2.853848914
[61] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B  =index($A$1:$W$92,match($A61,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:G  =$C$61   <- as written in D61  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=0.5, E=0.5, F=0.5, G=0.5
[62] A="Malaria-attributable deaths in ACCESS-SMC's target population (per 1,000 child-years)" [note]
    B  =index($A$1:$W$92,match($A62,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5.213785537
    C  =sumproduct(D62:W62,D15:W15)   <- as written in C62  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=5.213785537
    D:G  =D60*(1+D61)   <- as written in D62  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=8.01050195, E=2.153185792, F=4.344627548, G=4.280773371
[63] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B  =index($A$1:$W$92,match($A63,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7
    C  entered values: C=0.7  fmt 0%
    D:G  =$C$63   <- as written in D63  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7, E=0.7, F=0.7, G=0.7
[64] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B  =index($A$1:$W$92,match($A64,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B64  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.649649876
    C  =C62*$C$63   <- as written in C64  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.649649876
    D:G  =D62*D63   <- as written in D64  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=5.607351365, E=1.507230054, F=3.041239283, G=2.996541359
[65] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B  =index($A$1:$W$92,match($A65,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:G  =$C$65   <- as written in D65  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1
[66] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B  =index($A$1:$W$92,match($A66,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B66  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=2.896708852
    C  =C64*$C$24*$C$65   <- as written in C66  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=2.896708852
    D:G  =D64*D24*D65   <- as written in D66  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=4.450526732, E=1.196280955, F=2.413816408, G=2.378339889
[67] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in treated population (after internal and external validity adjustments)" [note]
    B  =index($A$1:$W$92,match($A67,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B67  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=39.88150779
    C  =sum(D67:W67)   <- as written in C67  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=39.88150779
    D:G  =D14*D66/1000   <- as written in D67  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=23.30219475, E=3.90937057, F=10.21379172, G=2.456150745
[68] A="Value assigned to averting the death of a 3- to 59-month old child— SMC" [note]
    B  =index($A$1:$W$92,match($A68,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B68  (pattern 1 of 3 in this row)  fmt 0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZG$33,match($A68,'Moral weights'!$A$1:$A$33,0),match($B$1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C68  (pattern 2 of 3 in this row)  fmt 0
        values: C=100
    D:G  =$C$68   <- as written in D68  (pattern 3 of 3 in this row)  fmt 0
        values: D=100, E=100, F=100, G=100
[70] A="Total units of value from mortality reduction among treated population with hypothetical donation ($100,000) (before accounting for leverage and funging)" [note]
    B  =index($A$1:$W$92,match($A70,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B70  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3988.150779
    C  =sum(D70:W70)   <- as written in C70  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3988.150779
    D:G  =D67*D68   <- as written in D70  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2330.219475, E=390.937057, F=1021.379172, G=245.6150745
[72] A="Mortality reduction in untreated population with hypothetical donation" [note]
[74] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B  =index($A$1:$W$92,match($A74,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6
    C  entered values: C=0.6  fmt 0%
    D:G  =$C$74   <- as written in D74  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.6, E=0.6, F=0.6, G=0.6
[75] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B  =index($A$1:$W$92,match($A75,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B75  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.26
    C  entered values: C=0.26  fmt 0%
    D:G  =$C$75   <- as written in D75  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.26, E=0.26, F=0.26, G=0.26
[76] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B  =index($A$1:$W$92,match($A76,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4333333333
    C  =C75/C74   <- as written in C76  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.4333333333
    D:G  =$C$76   <- as written in D76  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.4333333333, E=0.4333333333, F=0.4333333333, G=0.4333333333
[77] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds" [note]
    B  =index($A$1:$W$92,match($A77,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.723717096
    C:G  =C50   <- as written in C77  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.723717096, D=1.61561934, E=1.838712402, F=1.607715253, G=2.383174612
[78] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B  =index($A$1:$W$92,match($A78,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.9084390114
    C  =C66*$C$76*(C77-1)   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=0.9084390114
    D:G  =D66*D76*(D77-1)   <- as written in D78  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=1.18725981, E=0.4347787916, F=0.6356623212, G=1.425519053
[79] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in untreated population (before adjustments)"
    B  =index($A$1:$W$92,match($A79,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.50726924
    C:G  =C14*C78/1000   <- as written in C79  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.50726924, D=6.216288761, E=1.420829618, F=2.689733376, G=1.472156986
[80] A="Adjustment to account for higher proportion of people being covered in the trial than ACCESS-SMC" [note]
    B  =index($A$1:$W$92,match($A80,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.31
    C  entered values: C=0.31  fmt 0%
    D:G  =$C$80   <- as written in D80  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.31, E=0.31, F=0.31, G=0.31
[81] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in untreated population (after adjustments)"
    B  =index($A$1:$W$92,match($A81,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=3.657692709
    C  =sum(D81:W81)   <- as written in C81  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.657692709
    D:G  =D79*D80   <- as written in D81  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=1.927049516, E=0.4404571814, F=0.8338173465, G=0.4563686657
[82] A="Value assigned to averting the death of an individual 5 or older" [note]
    B  =index($A$1:$W$92,match($A82,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZG$33,match($A82,'Moral weights'!$A$1:$A$33,0),match($B$1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0
        values: C=100
    D:G  =$C$82   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0
        values: D=100, E=100, F=100, G=100
[84] A="Total units of value from mortality reduction among untargeted population with hypothetical donation ($100,000) (before accounting for leverage and funging)" [note]
    B  =index($A$1:$W$92,match($A84,$A$1:$A$92,0),match($A$3,$A$1:$W$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=365.7692709
    C  =sum(D84:W84)   <- as written in C84  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=365.7692709
    D:G  =D81*D82   <- as written in D84  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=192.7049516, E=44.04571814, F=83.38173465, G=45.63686657
[86] A="Total mortality reduction"
[87] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in treated and untreated populations (after internal and external validity adjustments)"
    B  =index(A87:W87,,match($A$3,$A$1:$W$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=43.5392005
    C  =sum(D87:G87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=43.5392005
    D:G  =D81+D67   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=25.22924427, E=4.349827751, F=11.04760907, G=2.912519411
[89] A="Income increases — ages 14 and under"
[91] A="Malaria prevalence (Age 1-4)" [note]
    B  =index(A91:W91,,match($A$3,$A$1:$W$1,0))   <- as written in B91  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2887308127
    C:G  =C53   <- as written in C91  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2887308127, D=0.403, E=0.092, F=0.271, G=0.404576675
[92] A="Malaria prevalence (Age 5-14)" [note]
    B  =index(A92:W92,,match($A$3,$A$1:$W$1,0))   <- as written in B92  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2886463825
    C:G  =C56   <- as written in C92  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2886463825, D=0.4145, E=0.08, F=0.2665, G=0.4015574845
[93] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B  =index(A93:W93,,match($A$3,$A$1:$W$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2291642019
    C  =C91*$C$65*C24   <- as written in C93  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2291642019
    D:G  =D91*D65*D24   <- as written in D93  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3198590843, E=0.07301993985, F=0.2150913445, G=0.3211104834
[94] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B  =index(A94:W94,,match($A$3,$A$1:$W$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02154277244
    C:G  =C92*(C24*$C$76*$C$80)*$C$63   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02154277244, D=0.03093570444, E=0.005970702907, F=0.01988990406, G=0.0299697555
[95] A="Population in country age 1-4" [note]
    B  =index(A95:W95,,match($A$3,$A$1:$W$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=33239833.2
    C  =sum(D95:W95)   <- as written in C95  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=33239833.2
    D:G  entered values: D=2928244, E=2393360, F=27064181, G=854048.2  fmt #,##0
[96] A="Population in country age 5-14" [note]
    B  =index(A96:W96,,match($A$3,$A$1:$W$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=70593215
    C  =sum(D96:W96)   <- as written in C96  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=70593215
    D:G  entered values: D=5921249, E=4678208, F=58038499, G=1955259  fmt #,##0
[97] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B  =index(A97:W97,,match($A$3,$A$1:$W$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=28413.57436
    C  =sum(D97:W97)   <- as written in C97  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=28413.57436
    D:G  =(D96/D95)*D14   <- as written in D97  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10587.45253, E=6387.709383, F=9074.11012, G=2364.302328
[98] A="Reduction in the number of people infected with malaria at a single point of time with hypothetical donation ($100,000) (Age<5)"
    B  =index(A98:W98,,match($A$3,$A$1:$W$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3155.102694
    C  =sum(D98:W98)   <- as written in C98  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3155.102694
    D:G  =D93*D14   <- as written in D98  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1674.727313, E=238.6245493, F=910.1347508, G=331.6160808
[99] A="Reduction in the number of people infected with malaria at a single point of time with hypothetical donation ($100,000) (Age 5-14)"
    B  =index(A99:W99,,match($A$3,$A$1:$W$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=617.0101595
    C  =sum(D99:W99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=617.0101595
    D:G  =D94*D97   <- as written in D99  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=327.5303021, E=38.13911499, F=180.4831797, G=70.85756271
[101] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B  =index(A101:W101,,match($A$3,$A$1:$W$1,0))   <- as written in B101  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.023
    C  entered values: C=0.023  fmt 0.00%
    D:G  =$C$101   <- as written in D101  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.023, E=0.023, F=0.023, G=0.023
[102] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B  =index(A102:W102,,match($A$3,$A$1:$W$1,0))   <- as written in B102  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  entered values: C=0.52  fmt 0%
    D:G  =$C$102   <- as written in D102  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.52, E=0.52, F=0.52, G=0.52
[103] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(A103:W103,,match($A$3,$A$1:$W$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=0.01182453322
    C  =(ln(1+$C$101)-ln(1))*$C$102   <- as written in C103  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=0.01182453322
    D:G  =$C$103   <- as written in D103  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322
[104] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B  =index(A104:W104,,match($A$3,$A$1:$W$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10
    C  entered values: C=10  fmt #,##0
    D:G  =$C$104   <- as written in D104  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=10, E=10, F=10, G=10
[105] A="Discount rate"
    B  =index(A105:W105,,match($A$3,$A$1:$W$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.03995
    C  =index('User inputs'!$A$1:$AAB$24,match($A105,'User inputs'!$A$1:$A$24,0),match($B$1,'User inputs'!$A$1:$AAB$1,0))   <- as written in C105  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03995
    D:G  =$C$105   <- as written in D105  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.03995, E=0.03995, F=0.03995, G=0.03995
[106] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(A106:W106,,match($A$3,$A$1:$W$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.007992072471
    C  =C103/(1+C105)^C104   <- as written in C106  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.007992072471
    D:G  =$C$106   <- as written in D106  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.007992072471, E=0.007992072471, F=0.007992072471, G=0.007992072471
[107] A="Duration of long term benefits of SMC (in years)"
    B  =index(A107:W107,,match($A$3,$A$1:$W$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40
    C  =index('Deworming - DtW'!$A$1:$ZT$62,match("Duration of long-term benefits of deworming (in years)",'Deworming - DtW'!$A$1:$A$62,0),match($B$1,'Deworming - DtW'!$A$1:$ZT1,0))   <- as written in C107  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40
    D:G  =$C$107   <- as written in D107  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=40, E=40, F=40, G=40
[108] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B  =index(A108:W108,,match($A$3,$A$1:$W$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1646272583
    C  =pv(C105,C107,-C106,,1)   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1646272583
    D:G  =$C$108   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1646272583, E=0.1646272583, F=0.1646272583, G=0.1646272583
[109] A="Multiplier for resource sharing within households" [note]
    B  =index(A109:W109,,match($A$3,$A$1:$W$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2
    C  =index('Deworming - DtW'!$A$1:$ZT$62,match("Multiplier for resource sharing within households",'Deworming - DtW'!$A$1:$A$62,0),match($B$1,'Deworming - DtW'!$A$1:$ZT1,0))   <- as written in C109  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2
    D:G  =$C$109   <- as written in D109  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2
[110] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(A110:W110,,match($A$3,$A$1:$W$1,0))   <- as written in B110  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.3292545165
    C  =C108*C109   <- as written in C110  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.3292545165
    D:G  =$C$110   <- as written in D110  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.3292545165, E=0.3292545165, F=0.3292545165, G=0.3292545165
[111] A="Total units of increase in units of annual ln(income) for those under 5 with hypothetical donation ($100,000) — Present value"
    B  =index(A111:W111,,match($A$3,$A$1:$W$1,0))   <- as written in B111  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1038.831812
    C  =$C$110*C98   <- as written in C111  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1038.831812
    D:G  =D110*D98   <- as written in D111  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=551.4115318, E=78.56821062, F=299.6659774, G=109.1860924
[112] A="Total units of increase in units of annual ln(income) for those age 5-14 with hypothetical donation ($100,000) — Present value"
    B  =index(A112:W112,,match($A$3,$A$1:$W$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=203.1533818
    C  =$C$110*C99   <- as written in C112  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=203.1533818
    D:G  =D110*D99   <- as written in D112  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=107.8408313, E=12.55747587, F=59.42490208, G=23.33017255
[113] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A113:W113,,match($A$3,$A$1:$W$1,0))   <- as written in B113  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZI$33,match($A113,'Moral weights'!$A$1:$A$33,0),match($B$1,'Moral weights'!$A$1:$ZI1,0))   <- as written in C113  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:G  =$C$113   <- as written in D113  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[115] A="Total units of value from development benefits generated with hypothetical donation ($100,000) (before accounting for leverage and funging)"
    B  =index(A115:W115,,match($A$3,$A$1:$W$1,0))   <- as written in B115  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1791.80588
    C  =sum(D115:W115)   <- as written in C115  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1791.80588
    D:G  =D113*sum(D111:D112)   <- as written in D115  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=951.1001149, E=131.466576, F=518.058631, G=191.1805582
[117] A="Results before leverage / funging adjustment"
[119]
    A,C:G  =A87   <- as written in A119  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: A=Malaria-attributable deaths averted with…, C=43.5392005, D=25.22924427, E=4.349827751, F=11.04760907, G=2.912519411
    B  =index(A119:W119,,match($A$3,$A$1:$W$1,0))   <- as written in B119  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=43.5392005
[120] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage/funging" [note]
    B  =index(A120:W120,,match($A$3,$A$1:$W$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6145.72593
    C:G  =C70+C84+C115   <- as written in C120  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6145.72593, D=3474.024542, E=566.4493511, F=1622.819538, G=482.4324993
[121] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(C121:V121,,match($A$3,$C$1:$V$1,0))   <- as written in B121  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6145.72593
    C  =C120   <- as written in C121  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6145.72593
    D:G  =$C11/D11*D120   <- as written in D121  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10944.71449, E=1977.019304, F=4980.377203, G=6869.83879
[123] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(A123:W123,,match($A$3,$A$1:$W$1,0))   <- as written in B123  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=17.86420388
    C:G  =C121/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C123  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=17.86420388, D=31.8137537, E=5.746737867, F=14.47680466, G=19.96903249
[125] A="Contribution of each outcome to overall cost-effectiveness"
[127] A="Percent of SMC's modeled benefits coming from development effects"
    B  =index(A127:W127,,match($A$3,$A$1:$W$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2915531705
    C:G  =C115/C120   <- as written in C127  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2915531705, D=0.2737747254, E=0.2320888456, F=0.3192336664, G=0.3962845756
[128] A="Percent of SMC's modeled benefits coming from mortality reduction (ages 3 to 59 months)"
    B  =index(A128:W128,,match($A$3,$A$1:$W$1,0))   <- as written in B128  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6489307894
    C:G  =C70/C120   <- as written in C128  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6489307894, D=0.6707550414, E=0.6901535966, F=0.629385553, G=0.509118011
[129] A="Percent of SMC's modeled benefits coming from mortality reduction (ages >59 months)"
    B  =index(A129:W129,,match($A$3,$A$1:$W$1,0))   <- as written in B129  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05951604011
    C:G  =C84/C120   <- as written in C129  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05951604011, D=0.05547023323, E=0.07775755778, F=0.05138078061, G=0.09459741339
[131] A="Leverage/Funging adjustment" [note]
[133] A="Cost per treatment breakdown:" [note]
[134] A="Philanthropic actors" [note]
    B  =index(A134:W134,,match($A$3,$A$1:$W$1,0))   <- as written in B134  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=6.274579657
    C  =sumproduct(D134:F134,D7:F7)   <- as written in C134  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=6.274579657
    D:G  entered values: D=5.524125104, E=8.03749367, F=6.807757472, G=6.158048603  fmt "$"#,##0.00
[135] A="Domestic government" [note]
    B  =index(A135:W135,,match($A$3,$A$1:$W$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.6709435251
    C  =sumproduct(D135:F135,D7:F7)   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.6709435251
    D:G  entered values: D=0.5382531747, E=0.730021449, F=0.8928542967, G=0.6410213028  fmt "$"#,##0.00
[136] A="Total costs"
    B  =index(A136:W136,,match($A$3,$A$1:$W$1,0))   <- as written in B136  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=6.945523182
    C:G  =sum(C134:C135)   <- as written in C136  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=6.945523182, D=6.062378279, E=8.767515119, F=7.700611769, G=6.799069906
[137] A="CHECKSUM"
    B:G  =B136-B13   <- as written in B137  fmt #,##0.00
        values: B=-0.4775280899, C=-0.4775280899, D=0, E=0, F=0, G=-0.0009300938905
[139] A="Total expenditure attributable to different actors:"
[140] A="Philanthropic actors"
    B  =index(A140:W140,,match($A$3,$A$1:$W$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =B11   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:G  =D11   <- as written in D140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=31741.57303, E=28651.68539, F=32584.26966, G=7022.47191
[141] A="Domestic government"
    B  =index(A141:W141,,match($A$3,$A$1:$W$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=9660.086181
    C  =(C135/C136)*C140   <- as written in C141  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=9660.086181
    D:G  =D135/D134*D140   <- as written in D141  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=3092.797888, E=2602.34667, F=4273.507876, G=731.0033394
[142] A="Total expenditure"
    B  =index(A142:W142,,match($A$3,$A$1:$W$1,0))   <- as written in B142  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=109660.0862
    C:G  =sum(C140:C141)   <- as written in C142  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=109660.0862, D=34834.37092, E=31254.03206, F=36857.77754, G=7753.475249
[144] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[145] A="Domestic government"
    B  =index(C145:W145,,match($A$3,$C$1:$W$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0
        values: B=477.5153033
    C:G  =100000/'Counterfactual non-philanthropi'!$D$33*'Moral weights'!$B$6   <- as written in C145  (pattern 2 of 2 in this row)  fmt 0
        values: C=477.5153033, D=477.5153033, E=477.5153033, F=477.5153033, G=477.5153033
[146] A="The Global Fund"
    B  =index(C146:W146,,match($A$3,$C$1:$W$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0
        values: B=3956.477585
    C:G  =100000/'Counterfactual non-philanthropi'!$D$35*'Moral weights'!$B$6   <- as written in C146  (pattern 2 of 2 in this row)  fmt 0
        values: C=3956.477585, D=3956.477585, E=3956.477585, F=3956.477585, G=3956.477585
[148] A="Probability of scenarios in absence of philanthropic funding"
[149] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(C149:W149,,match($A$3,$C$1:$W$1,0))   <- as written in B149  fmt 0%
        values: B=0.1
    C:G  entered values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1  fmt 0%
[150] A="2) Global Fund costs would replace philanthropic costs" [note]
    B  =index(C150:W150,,match($A$3,$C$1:$W$1,0))   <- as written in B150  fmt 0%
        values: B=0.25
    C:G  entered values: C=0.25, D=0.25, E=0.25, F=0.25, G=0.25  fmt 0%
[151] A="3) Government financial costs would stay the same" [note]
    B  =index(C151:W151,,match($A$3,$C$1:$W$1,0))   <- as written in B151  fmt 0%
        values: B=0
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[152] A="4) Distributions would go unfunded" [note]
    B  =index(C152:W152,,match($A$3,$C$1:$W$1,0))   <- as written in B152  fmt 0%
        values: B=0.65
    C:G  entered values: C=0.65, D=0.65, E=0.65, F=0.65, G=0.65  fmt 0%
[154] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[155] A="1) Government costs would replace philanthropic costs"
    B  =index(C155:W155,,match($A$3,$C$1:$W$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000
    C  =sum(D155:W155)   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000
    D:G  =-D140   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-31741.57303, E=-28651.68539, F=-32584.26966, G=-7022.47191
[156] A="2) Global Fund costs would replace philanthropic costs"
    B  =index(C156:W156,,match($A$3,$C$1:$W$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000
    C  =sum(D156:W156)   <- as written in C156  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000
    D:G  =-D140   <- as written in D156  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-31741.57303, E=-28651.68539, F=-32584.26966, G=-7022.47191
[157] A="3) Government financial costs would stay the same"
    B  =index(C157:W157,,match($A$3,$C$1:$W$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sum(D157:W157)   <- as written in C157  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt #,##0
[158] A="4) Distributions would go unfunded"
    B  =index(C158:W158,,match($A$3,$C$1:$W$1,0))   <- as written in B158  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10699.65577
    C  =sum(D158:W158)   <- as written in C158  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10699.65577
    D:G  =D141   <- as written in D158  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3092.797888, E=2602.34667, F=4273.507876, G=731.0033394
[160] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[161] A="1) Government costs would replace philanthropic costs"
    B  =index(C161:W161,,match($A$3,$C$1:$W$1,0))   <- as written in B161  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-6145.72593
    C  =sum(D161:W161)   <- as written in C161  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-6145.72593
    D:G  =D155/D$11*D$120   <- as written in D161  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-3474.024542, E=-566.4493511, F=-1622.819538, G=-482.4324993
[162] A="2) Global Fund costs would replace philanthropic costs"
    B  =index(C162:W162,,match($A$3,$C$1:$W$1,0))   <- as written in B162  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-6145.72593
    C  =sum(D162:W162)   <- as written in C162  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-6145.72593
    D:G  =D156/D$11*D$120   <- as written in D162  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-3474.024542, E=-566.4493511, F=-1622.819538, G=-482.4324993
[163] A="3) Government financial costs would stay the same"
    B  =index(C163:W163,,match($A$3,$C$1:$W$1,0))   <- as written in B163  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D163:W163)   <- as written in C163  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D157/D$11*D$120   <- as written in D163  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[164] A="4) Distributions would go unfunded"
    B  =index(C164:W164,,match($A$3,$C$1:$W$1,0))   <- as written in B164  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=653.0023575
    C  =sum(D164:W164)   <- as written in C164  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=653.0023575
    D:G  =D158/D$11*D$120   <- as written in D164  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=338.4978985, E=51.44889601, F=212.836812, G=50.21875096
[166] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[167] A="1) Government costs would replace philanthropic costs"
    B  =index(C167:W167,,match($A$3,$C$1:$W$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=477.5153033
    C  =sum(D167:W167)   <- as written in C167  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=477.5153033
    D:G  =-D155*D145/100000   <- as written in D167  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=151.5708688, E=136.8161824, F=155.5948741, G=33.53337804
[168] A="2) Global Fund costs would replace philanthropic costs"
    B  =index(C168:W168,,match($A$3,$C$1:$W$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3956.477585
    C  =sum(D168:W168)   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3956.477585
    D:G  =-D156*D146/100000   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1255.848222, E=1133.59751, F=1289.189325, G=277.842527
[169] A="3) Government financial costs would stay the same"
    B  =index(C169:W169,,match($A$3,$C$1:$W$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D169:W169)   <- as written in C169  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =-D157*D145/100000   <- as written in D169  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[170] A="4) Distributions would go unfunded"
    B  =index(C170:W170,,match($A$3,$C$1:$W$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-51.09249372
    C  =sum(D170:W170)   <- as written in C170  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-51.09249372
    D:G  =-D158*D145/100000   <- as written in D170  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-14.76858322, E=-12.42660359, F=-20.4066541, G=-3.490652813
[172] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[173] A="1) Government costs would replace philanthropic costs"
    B  =index(C173:W173,,match($A$3,$C$1:$W$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-5668.210627
    C  =sum(D173:W173)   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-5668.210627
    D:G  =D161+D167   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-3322.453673, E=-429.6331687, F=-1467.224664, G=-448.8991213
[174] A="2) Global Fund costs would replace philanthropic costs"
    B  =index(C174:W174,,match($A$3,$C$1:$W$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2189.248345
    C  =sum(D174:W174)   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2189.248345
    D:G  =D162+D168   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-2218.17632, E=567.1481592, F=-333.6302126, G=-204.5899723
[175] A="3) Government financial costs would stay the same"
    B  =index(C175:W175,,match($A$3,$C$1:$W$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D175:W175)   <- as written in C175  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:G  =D163+D169   <- as written in D175  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0
[176] A="4) Distributions would go unfunded"
    B  =index(C176:W176,,match($A$3,$C$1:$W$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=601.9098637
    C  =sum(D176:W176)   <- as written in C176  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=601.9098637
    D:G  =D164+D170   <- as written in D176  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=323.7293153, E=39.02229242, F=192.4301579, G=46.72809815
[178] A="How many units of value are created by this donation?"
[179] A="1) Government costs would replace philanthropic costs"
    B  =index(C179:W179,,match($A$3,$C$1:$W$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=477.5153033
    C  =sum(D179:W179)   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=477.5153033
    D:G  =D$120+D173   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=151.5708688, E=136.8161824, F=155.5948741, G=33.53337804
[180] A="2) Global Fund costs would replace philanthropic costs"
    B  =index(C180:W180,,match($A$3,$C$1:$W$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3956.477585
    C  =sum(D180:W180)   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3956.477585
    D:G  =D$120+D174   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1255.848222, E=1133.59751, F=1289.189325, G=277.842527
[181] A="3) Government financial costs would stay the same"
    B  =index(C181:W181,,match($A$3,$C$1:$W$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6145.72593
    C  =sum(D181:W181)   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6145.72593
    D:G  =D$120+D175   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3474.024542, E=566.4493511, F=1622.819538, G=482.4324993
[182] A="4) Distributions would go unfunded"
    B  =index(C182:W182,,match($A$3,$C$1:$W$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6747.635794
    C  =sum(D182:W182)   <- as written in C182  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6747.635794
    D:G  =D$120+D176   <- as written in D182  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3797.753857, E=605.4716435, F=1815.249696, G=529.1605975
[183] A="Overall"
    B  =index(C183:W183,,match($A$3,$C$1:$W$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5422.834193
    C  =SUM(D183:G183)   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5422.834193
    D:G  =SUMPRODUCT(D179:D182,D149:D152)   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2797.65915, E=690.6375641, F=1517.769121, G=416.7683579
[185] A="Total additional expected value from leverage / funging — SMC"
    B  =index(C185:W185,,match($A$3,$C$1:$W$1,0))   <- as written in B185  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.117625118
    C:G  =C183/C120-1   <- as written in C185  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.117625118, D=-0.1946921745, E=0.219239748, F=-0.06473327097, G=-0.1361105263
[187] A="Results after leverage / funging adjustment"
[189] A="Outcomes generated from $100,000 donation"
[190] A="Total units of increase in units of annual ln(income) for those under 5 with hypothetical donation ($100,000) — Present value"
    B  =index(C190:W190,,match($A$3,$C$1:$W$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=914.4418413
    C  =sum(D190:G190)   <- as written in C190  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=914.4418413
    D:G  =D111*(1+D$185)   <- as written in D190  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=444.0560216, E=95.79348532, F=280.2676184, G=94.32471587
[191] A="Total units of increase in units of annual ln(income) for those age 5-14 with hypothetical donation ($100,000) — Present value"
    B  =index(C191:W191,,match($A$3,$C$1:$W$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=177.8884633
    C  =sum(D191:G191)   <- as written in C191  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=177.8884633
    D:G  =D112*(1+D$185)   <- as written in D191  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=86.84506533, E=15.31057371, F=55.5781338, G=20.15469049
[192] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in treated population (after internal and external validity adjustments)"
    B  =index(C192:W192,,match($A$3,$C$1:$W$1,0))   <- as written in B192  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=35.20636212
    C  =sum(D192:G192)   <- as written in C192  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=35.20636212
    D:G  =D67*(1+D$185)   <- as written in D192  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=18.76543979, E=4.766459988, F=9.552619577, G=2.121842774
[193] A="Malaria-attributable deaths averted with hypothetical donation ($100,000) in untreated population (after adjustments)"
    B  =index(C193:W193,,match($A$3,$C$1:$W$1,0))   <- as written in B193  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3.262984667
    C  =sum(D193:G193)   <- as written in C193  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.262984667
    D:G  =D81*(1+D$185)   <- as written in D193  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=1.551868055, E=0.5370229029, F=0.7798416223, G=0.3942520864
[195] A="Units of value generated from $100,00 donation"
[196] A="Total units of value from mortality reduction among treated population with hypothetical donation ($100,000)"
    B  =index(C196:W196,,match($A$3,$C$1:$W$1,0))   <- as written in B196  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=3520.636212
    C  =sum(D196:G196)   <- as written in C196  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3520.636212
    D:G  =D70*(1+D$185)   <- as written in D196  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=1876.543979, E=476.6459988, F=955.2619577, G=212.1842774
[197] A="Total units of value from mortality reduction among untargeted population with hypothetical donation ($100,000)"
    B  =index(C197:W197,,match($A$3,$C$1:$W$1,0))   <- as written in B197  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=326.2984667
    C  =sum(D197:G197)   <- as written in C197  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=326.2984667
    D:G  =D84*(1+D$185)   <- as written in D197  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=155.1868055, E=53.70229029, F=77.98416223, G=39.42520864
[198] A="Total units of value from development benefits generated with hypothetical donation ($100,000)"
    B  =index(C198:W198,,match($A$3,$C$1:$W$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=1575.899513
    C  =sum(D198:G198)   <- as written in C198  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=1575.899513
    D:G  =D115*(1+D$185)   <- as written in D198  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=765.9283654, E=160.289275, F=484.5230013, G=165.1588718
[199] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage/funging"
    B  =index(C199:W199,,match($A$3,$C$1:$W$1,0))   <- as written in B199  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5422.834193
    C  =sum(D199:G199)   <- as written in C199  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=5422.834193
    D:G  =D120*(1+D$185)   <- as written in D199  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=2797.65915, E=690.6375641, F=1517.769121, G=416.7683579
[200] A="CHECKSUM"
    B  =index(C200:W200,,match($A$3,$C$1:$W$1,0))   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:G  =C199-sum(C196:C198)   <- as written in C200  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0
[202] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(C202:W202,,match($A$3,$C$1:$W$1,0))   <- as written in B202  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=5422.834193
    C:G  =C199*$C11/C11   <- as written in C202  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5422.834193, D=8813.864223, E=2410.460518, F=4657.981096, G=5934.781417
[204] A="Cost per under-5 death averted — SMC"
    B  =index(C204:W204,,match($A$3,$C$1:$W$1,0))   <- as written in B204  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2840.395712
    C:G  =C$11/C192   <- as written in C204  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2840.395712, D=1691.491028, E=6011.103726, F=3411.02976, G=3309.609927
[205] A="Cost per age 5+ death averted"
    B  =index(C205:W205,,match($A$3,$C$1:$W$1,0))   <- as written in B205  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=30646.7882
    C:G  =C$11/C193   <- as written in C205  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=30646.7882, D=20453.78338, E=53352.81836, F=41783.1887, G=17812.13633
[206] A="Cost per death averted at any age"
    B  =index(C206:W206,,match($A$3,$C$1:$W$1,0))   <- as written in B206  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2599.472264
    C:G  =C$11/sum(C192:C193)   <- as written in C206  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2599.472264, D=1562.292272, E=5402.428174, F=3153.582582, G=2791.020331
[207] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(C207:W207,,match($A$3,$C$1:$W$1,0))   <- as written in B207  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1844.054169
    C:G  =C11/C199*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C207  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1844.054169, D=1134.576134, E=4148.584856, F=2146.852852, G=1684.982023
[209] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(C209:W209,,match($A$3,$C$1:$W$1,0))   <- as written in B209  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: B=15.76292479
    C  =C202/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C209  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: C=15.76292479
    D  =D202/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D209  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: D=25.61986481
    E  =E202/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E209  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: E=7.00665123
    F  =F202/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F209  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: F=13.53967374
    G  =G202/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G209  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: G=17.25103697
[211] A="Downside adjusments — Malaria Consortium" [note]
[213] A="Risk of wastage"
[214] A="Double treatment"
    B  =index(C214:W214,,match($A$3,$C$1:$W$1,0))   <- as written in B214  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C214   <- as written in D214  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[215] A="Ineffective goods"
    B  =index(C215:W215,,match($A$3,$C$1:$W$1,0))   <- as written in B215  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C215   <- as written in D215  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[216] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C216:W216,,match($A$3,$C$1:$W$1,0))   <- as written in B216  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C216   <- as written in D216  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[217] A="Total adjustment for risk of wastage"
    B  =index(C217:W217,,match($A$3,$C$1:$W$1,0))   <- as written in B217  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:G  =SUM(C214:C216)   <- as written in C217  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0
[219] A="Quality of monitoring and evaluation"
    B  =index(C219:W219,,match($A$3,$C$1:$W$1,0))   <- as written in B219  fmt 0%
        values: B=
[220] A="Misappropriation without monitoring results"
    B  =index(C220:W220,,match($A$3,$C$1:$W$1,0))   <- as written in B220  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C220   <- as written in D220  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[221] A="False monitoring results"
    B  =index(C221:W221,,match($A$3,$C$1:$W$1,0))   <- as written in B221  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:G  =$C221   <- as written in D221  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[222] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C222:W222,,match($A$3,$C$1:$W$1,0))   <- as written in B222  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =SUM(C219:C221)   <- as written in C222  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:G  =sum(D219:D221)   <- as written in D222  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[224] A="Confidence in funds being used for intended purpose"
[225] A="Change of priorities"
    B  =index(C225:W225,,match($A$3,$C$1:$W$1,0))   <- as written in B225  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.04
    C  entered values: C=0.04  fmt 0%
    D:G  =$C225   <- as written in D225  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04
[226] A="Non-funding bottlenecks"
    B  =index(C226:W226,,match($A$3,$C$1:$W$1,0))   <- as written in B226  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C226   <- as written in D226  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[227] A="Within-org fungibility"
    B  =index(C227:W227,,match($A$3,$C$1:$W$1,0))   <- as written in B227  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:G  =$C227   <- as written in D227  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05
[228] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C228:W228,,match($A$3,$C$1:$W$1,0))   <- as written in B228  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =SUM(C225:C227)   <- as written in C228  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =sum(D225:D227)   <- as written in D228  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[230] A="Total downside adjustment factor"
    B  =index(C230:W230,,match($A$3,$C$1:$W$1,0))   <- as written in B230  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.89
    C:G  =1-sum(C217,C222,C228)   <- as written in C230  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.89, D=0.89, E=0.89, F=0.89, G=0.89
[232] A="Inclusion/exclusion — SMC"
[233] A="Included effects"
[234]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="SMC",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A234; the stored result is all the export keeps
        values: A=Malaria child mortality
[235] A="Developmental effects"
[236] A="Malaria adult mortality"
[238] A="Adjustments for excluded effects"
[239]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="SMC",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A239; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C239:V239,,match($A$3,$C$1:$V$1,0))   <- as written in B239  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A239),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A239)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C239  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C239   <- as written in D239  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[240] A="Short-term anemia effects"
    B  =index(C240:V240,,match($A$3,$C$1:$V$1,0))   <- as written in B240  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A240),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A240)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C240  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C240   <- as written in D240  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[241] A="Investment of income increases"
    B  =index(C241:V241,,match($A$3,$C$1:$V$1,0))   <- as written in B241  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A241),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A241)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C241  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C241   <- as written in D241  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[242] A="Rebound effects / decreased immunity development"
    B  =index(C242:V242,,match($A$3,$C$1:$V$1,0))   <- as written in B242  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A242),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A242)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C242  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C242   <- as written in D242  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[243] A="Drug resistance"
    B  =index(C243:V243,,match($A$3,$C$1:$V$1,0))   <- as written in B243  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A243),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A243)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C243  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C243   <- as written in D243  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[244] A="Effect on fertility"
    B  =index(C244:V244,,match($A$3,$C$1:$V$1,0))   <- as written in B244  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A244),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A244)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C244  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:G  =$C244   <- as written in D244  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified
[245] A="Treatment costs averted from prevention"
    B  =index(C245:V245,,match($A$3,$C$1:$V$1,0))   <- as written in B245  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A245),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A245)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C245  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C245   <- as written in D245  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[246] A="Subnational adjustments"
    B  =index(C246:V246,,match($A$3,$C$1:$V$1,0))   <- as written in B246  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.032
    C  =iferror(if(isblank(A246),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A246)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C246  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.032
    D:G  =$C246   <- as written in D246  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.032, E=0.032, F=0.032, G=0.032
[247] A="Marginal funding goes to lower priority areas"
    B  =index(C247:V247,,match($A$3,$C$1:$V$1,0))   <- as written in B247  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A247),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A247)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C247  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:G  =$C247   <- as written in D247  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025
[248] A="Spillover effects prevent child deaths <3 months, as well as adult deaths"
    B  =index(C248:V248,,match($A$3,$C$1:$V$1,0))   <- as written in B248  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.0045
    C  =iferror(if(isblank(A248),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A248)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C248  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.0045
    D:G  =$C248   <- as written in D248  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.0045, E=-0.0045, F=-0.0045, G=-0.0045
[249] A="Counterfactual mortality rates"
    B  =index(C249:V249,,match($A$3,$C$1:$V$1,0))   <- as written in B249  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.016
    C  =iferror(if(isblank(A249),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A249)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C249  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.016
    D:G  =$C249   <- as written in D249  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.016, E=-0.016, F=-0.016, G=-0.016
[250] A="Serious adverse events due to side effects of treatment"
    B  =index(C250:V250,,match($A$3,$C$1:$V$1,0))   <- as written in B250  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.006
    C  =iferror(if(isblank(A250),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A250)*(InclusionExclusion!A:A="SMC"),0))),"Not specified")   <- as written in C250  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.006
    D:G  =$C250   <- as written in D250  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.006, E=-0.006, F=-0.006, G=-0.006
[251]
    B  =index(C251:V251,,match($A$3,$C$1:$V$1,0))   <- as written in B251  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A251),"",index(InclusionExclusion!$L:L,match(A251,InclusionExclusion!B:B,0))),"Not specified")   <- as written in C251  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:G  =$C251   <- as written in D251  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=
[252] A="Total adjustment factor for excluded effects"
    B  =index(C252:V252,,match($A$3,$C$1:$V$1,0))   <- as written in B252  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.2005
    C:G  =1+sum(C236:C251)   <- as written in C252  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.2005, D=1.2005, E=1.2005, F=1.2005, G=1.2005
[253] A="Checksum"
    B  =index(C253:V253,,match($A$3,$C$1:$V$1,0))   <- as written in B253  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:G  =if(C252=index(InclusionExclusion!$L:$L,match("SMC adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C253  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK
[255] A="Cost-effectiveness after all adjustments"
[256] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C256:V256,,match($A$3,$C$1:$V$1,0))   <- as written in B256  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5794.000079
    C:G  =C202*C230*C252   <- as written in C256  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5794.000079, D=9417.12916, E=2575.444488, F=4976.796612, G=6340.987531
[258] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C258:V258,,match($A$3,$C$1:$V$1,0))   <- as written in B258  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=16.84181818
    C:G  =C256/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C258  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=16.84181818, D=27.37341646, E=7.486221473, F=14.46639671, G=18.4317842
```
