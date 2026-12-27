# Helen Keller International

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International" | B="Active" | C="Overall" | D="Burkina Faso" | E="Cameroon" | F="Côte d'Ivoire" | G="DRC" | H="Guinea" | I="Kenya" | J="Mali" | K="Niger" | L="Nigeria"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C14   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:L7,,match($A$3,$A$1:$L$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:L7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:L  entered values: D=0.04179581785, E=0.1824379415, F=0.07473087002, G=0.01510644695, H=0.02562078739, I=0.1708735388, J=0.04193626962, K=0.02984151699, L=0.4176568108  fmt 0%
[8] A="Percentage of total program costs covered by Helen Keller International" [note]
    B  =index(A8:L8,,match($A$3,$A$1:$L$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4010751798
    C  =sumproduct(D8:L8,$D$17:$L$17)/$C$17   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4010751798
    D:L  entered values: D=0.5124843142, E=0.4096277525, F=0.4096277525, G=0.4096277525, H=0.4629153297, I=0.4096277525, J=0.4583374697, K=0.1825549584, L=0.4096277525  fmt 0%
[9] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" [note]
    B  =index(A9:L9,,match($A$3,$A$1:$L$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05888610882
    C  =sumproduct(D9:L9,$D$17:$L$17)/$C$17   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05888610882
    D:L  entered values: D=0.042694945, E=0.05893638054, F=0.05893638054, G=0.05893638054, H=0.0438413769, I=0.05893638054, J=0.07797902873, K=0.06072485429, L=0.05893638054  fmt 0%
[10] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B  =index(A10:L10,,match($A$3,$A$1:$L$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2162490495
    C  =sumproduct(D10:L10,$D$17:$L$17)/$C$17   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2162490495
    D:L  entered values: D=0.0107316266, E=0.2084139473, F=0.2084139473, G=0.2084139473, H=0.1932432934, I=0.2084139473, J=0.1636835015, K=0.4567201873, L=0.2084139473  fmt 0%
[11] A="Government financial costs as a percentage of total costs" [note]
    B  =index(A11:L11,,match($A$3,$A$1:$L$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0237896619
    C  =sumproduct(D11:L11,$D$17:$L$17)/$C$17   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.0237896619
    D:L  entered values: D=0.1340891142, E=0.02302191966, F=0.02302191966, G=0.02302191966, H=0, I=0.02302191966, J=0, K=0, L=0.02302191966  fmt 0%
[12] A="In-kind government costs as a percentage of total costs" [note]
    B  =index(A12:L12,,match($A$3,$A$1:$L$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct(D12:L12,$D$17:$L$17)/$C$17   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:L  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3  fmt 0%
[14] A="Number of children covered with VAS with a hypothetical donation"
[16] A="Donation to Helen Keller International (arbitrary size)" [note]
    B  =index(A16:L16,,match($A$3,$A$1:$L$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =if(D7<>0,$C$16*D7,0.01)   <- as written in D16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=4179.581785, E=18243.79415, F=7473.087002, G=1510.644695, H=2562.078739, I=17087.35388, J=4193.626962, K=2984.151699, L=41765.68108
[17] A="Total amount spent on hypothetical program by all contributors" [note]
    B  =index(A17:L17,,match($A$3,$A$1:$L$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=249329.8141
    C  =SUM(D17:L17)   <- as written in C17  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=249329.8141
    D:L  =D16/D8   <- as written in D17  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=8155.531143, E=44537.49543, F=18243.60522, G=3687.84753, H=5534.659525, I=41714.3462, J=9149.648979, K=16346.59352, L=101960.0865
[18] A="Cost per child covered per supplementation round" [note]
    B  =index(A18:L18,,match($A$3,$A$1:$L$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.092451061
    C  =average.weighted(D18:L18,D21:L21)   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.092451061
    D:L  entered values: D=1.421093047, E=1.100629024, F=1.100629024, G=1.320754829, H=1.383932116, I=1.100629024, J=0.7780744449, K=0.9991541388, L=1.100629024  fmt "$"#,##0.00
[19] A="Supplementation rounds per year" [note]
    B  =index(A19:L19,,match($A$3,$A$1:$L$1,0))   <- as written in B19  (pattern 1 of 2 in this row)
        values: B=2
    C  entered values: C=2
    D:L  =$C$19   <- as written in D19  (pattern 2 of 2 in this row)
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[20] A="Cost per child covered per year"
    B  =index(A20:L20,,match($A$3,$A$1:$L$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.184902121
    C:L  =C18*C19   <- as written in C20  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.184902121, D=2.842186094, E=2.201258049, F=2.201258049, G=2.641509658, H=2.767864232, I=2.201258049, J=1.55614889, K=1.998308278, L=2.201258049
[21] A="Total number of children covered in one year"
    B  =index(A21:L21,,match($A$3,$A$1:$L$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=114114.8666
    C  =sum(D21:L21)   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=114114.8666
    D:L  =D17/D20   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2869.457126, E=20232.7462, F=8287.808522, G=1396.11359, H=1999.613804, I=18950.22995, J=5879.674522, K=8180.216087, L=46319.00679
[22] A="Of all children covered, percentage who reside in each country"
    B  =index(A22:L22,,match($A$3,$A$1:$L$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D22:L22)   <- as written in C22  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D21/$C$21   <- as written in D22  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.02514534006, E=0.1773015805, F=0.07262689577, G=0.01223428315, H=0.01752281595, I=0.1660627621, J=0.05152417645, K=0.07168405249, L=0.4058980935
[24] A="Meta-analysis finding on relative rate of mortality reduction"
[26] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B  =index(A26:L26,,match($A$3,$A$1:$L$1,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.76
    C  entered values: C=0.76  fmt #,##0.00
    D:L  =$C$26   <- as written in D26  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76
[27] A="Corresponding reduction in all-cause mortality rates"
    B  =index(A27:L27,,match($A$3,$A$1:$L$1,0))   <- as written in B27  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.24
    C  =1-C26   <- as written in C27  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.24
    D:L  =$C$27   <- as written in D27  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24, K=0.24, L=0.24
[28] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B  =index(A28:L28,,match($A$3,$A$1:$L$1,0))   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.873
    C  entered values: C=0.873  fmt 0%
    D:L  =$C$28   <- as written in D28  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873, K=0.873, L=0.873
[29] A="Reduction in all-cause mortality rates for all children treated"
    B  =index(A29:L29,,match($A$3,$A$1:$L$1,0))   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2749140893
    C:L  =C27/C28   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893, K=0.2749140893, L=0.2749140893
[31] A="Mortality reduction with hypothetical donation"
[33] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B  =index(A33:L33,,match($A$3,$A$1:$L$1,0))   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=12.36667373
    C  =sumproduct($D$22:$L$22,D33:L33)   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=12.36667373
    D:L  entered values: D=17.27006772, E=8.919776557, F=9.964120259, G=12.81249957, H=13.73095073, I=4.623869542, J=19.03375415, K=18.06829498, L=15.24062853  fmt #,##0.00
[34] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B  =index(A34:L34,,match($A$3,$A$1:$L$1,0))   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1411.221323
    C  =sum(D34:L34)   <- as written in C34  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1411.221323
    D:L  =(D33/1000)*D21   <- as written in D34  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=49.5557189, E=180.4715752, F=82.58072079, G=17.88770477, H=27.45659862, I=87.62339108, J=111.9122793, K=147.8025573, L=705.9307765
[35] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B  =index(A35:L35,,match($A$3,$A$1:$L$1,0))   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=387.9646248
    C  =sum(D35:L35)   <- as written in C35  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=387.9646248
    D:L  =D34*D29   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=13.62356533, E=49.61417876, F=22.70260365, G=4.917582067, H=7.548205807, I=24.08890476, J=30.76626236, K=40.63300543, L=194.0703166
[36] A="Internal validity adjustment — VAS" [note]
    B  =index(A36:L36,,match($A$3,$A$1:$L$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C  entered values: C=0.85  fmt 0%
    D:L  =$C$36   <- as written in D36  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85
[37] A="External validity adjustment — VAS" [note]
    B  =index(A37:L37,,match($A$3,$A$1:$L$1,0))   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4325432612
    C  =sumproduct($D$22:$L$22,D37:L37)   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4325432612
    D:L  entered values: D=0.2873047331, E=0.4267430625, F=0.3991733284, G=0.294877822, H=0.2738403467, I=0.6298133333, J=0.3032949592, K=0.5305164199, L=0.3794418966  fmt 0%
[38] A="Additional adjustment for baseline mortality rate and VAD prevalence estimates in Kenya" [note]
    B  =index(A38:L38,,match($A$3,$A$1:$L$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.04151569054
    C  =sumproduct($D$22:$L$22,D38:L38)   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.04151569054
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0.25, J=0, K=0, L=0  fmt 0%
[39] A="External validity adjustment (after additional adjustment)"
    B  =index(A39:L39,,match($A$3,$A$1:$L$1,0))   <- as written in B39  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4063961258
    C  =sumproduct($D$22:$L$22,D39:L39)   <- as written in C39  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.4063961258
    D:L  =D37*(1-D38)   <- as written in D39  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2873047331, E=0.4267430625, F=0.3991733284, G=0.294877822, H=0.2738403467, I=0.47236, J=0.3032949592, K=0.5305164199, L=0.3794418966
[40] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B  =index(A40:L40,,match($A$3,$A$1:$L$1,0))   <- as written in B40  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=130.5351438
    C  =sum(D40:L40)   <- as written in C40  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=130.5351438
    D:H,J:L  =D35*D36*D37   <- as written in D40  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=3.326997582, E=17.9966306, F=7.702932785, G=1.232573006, H=1.756952801, J=7.931564445, K=18.32300508, L=62.59264765
    I  =I35*I36*I39   <- as written in I40  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: I=9.671839795
[41] A="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" [note]
    B  =index(A41:L41,,match($A$3,$A$1:$L$1,0))   <- as written in B41  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=118.4
    C  =index('Moral weights and discount rate'!$A$1:$V$35, match($A41, 'Moral weights and discount rate'!$A$1:$A$35,0), match($B$1, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in C41  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=118.4
    D:L  =$C$41   <- as written in D41  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=118.4, E=118.4, F=118.4, G=118.4, H=118.4, I=118.4, J=118.4, K=118.4, L=118.4
[42] A="Total units of value from mortality reduction" [note]
    B  =index(A42:L42,,match($A$3,$A$1:$L$1,0))   <- as written in B42  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15455.36102
    C  =sum(D42:L42)   <- as written in C42  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15455.36102
    D:L  =D40*D41   <- as written in D42  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=393.9165137, E=2130.801063, F=912.0272418, G=145.9366439, H=208.0232116, I=1145.145832, J=939.0972303, K=2169.443802, L=7410.969482
[44] A="Development benefits"
[45] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B  =index(A45:L45,,match($A$3,$A$1:$L$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4651162791
    C  entered values: C=0.4651162791  fmt 0%
    D:L  =$C$45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791, K=0.4651162791, L=0.4651162791
[46] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B  =index(A46:L46,,match($A$3,$A$1:$L$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06191207109
    C:L  =C45*index('Malaria Consortium'!$1:$261,match("Units of value per treatment-year (before internal and external validity adjustments)",'Malaria Consortium'!$A:$A,0),match("Overall",'Malaria Consortium'!$1:$1,0))   <- as written in C46  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06191207109, D=0.06191207109, E=0.06191207109, F=0.06191207109, G=0.06191207109, H=0.06191207109, I=0.06191207109, J=0.06191207109, K=0.06191207109, L=0.06191207109
[48] A="Units of value from development benefits"
    B  =index(A48:L48,,match($A$3,$A$1:$L$1,0))   <- as written in B48  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2440.54064
    C  =sum(D48:L48)   <- as written in C48  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2440.54064
    D:L  =D46*D21*D36*D39   <- as written in D48  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=43.384718, E=454.3761856, F=174.0986815, G=21.66492165, H=28.81627368, I=471.0661049, J=93.84534519, K=228.3798925, L=924.9085174
[50] A="Initial results"
[51] A="Initial cost per life saved estimate"
    B  =index(A51:L51,,match($A$3,$A$1:$L$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1910.058908
    C:L  =C17/C40   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1910.058908, D=2451.318626, E=2474.768551, F=2368.397301, G=2991.991153, H=3150.14696, I=4312.969103, J=1153.57431, K=892.1349661, L=1628.946695
[52] A="Total units of value generated"
    B  =index(A52:L52,,match($A$3,$A$1:$L$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=17895.90166
    C:L  =sum(C42,C48)   <- as written in C52  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=17895.90166, D=437.3012317, E=2585.177249, F=1086.125923, G=167.6015656, H=236.8394853, I=1616.211937, J=1032.942576, K=2397.823694, L=8335.877999
[53] A="Units of value generated per dollar spent"
    B  =index(A53:L53,,match($A$3,$A$1:$L$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.07177601976
    C:L  =C52/C17   <- as written in C53  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.07177601976, D=0.05362020254, E=0.05804496242, F=0.05953461009, G=0.04544698885, H=0.04279206051, I=0.03874475052, J=0.1128942299, K=0.1466864452, L=0.08175628605
[55] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A55:L55,,match($A$3,$A$1:$L$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=20.86608027
    C:L  =C53/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C55  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=20.86608027, D=15.58798404, E=16.87431052, F=17.30736752, G=13.21194071, H=12.44012377, I=11.26352614, J=32.81959729, K=42.64336684, L=23.76745372
[57] A="Downside adjustments — Helen Keller International" [note]
[59] A="Risk of wastage"
[60] A="Double treatment" [note]
    B  =index(C60:Z60,,match($A$3,$C$1:$Z$1,0))   <- as written in B60  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C,L  entered values: C=0.05, L=0.05  fmt 0%
    D:K  =$C60   <- as written in D60  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05
[61] A="Ineffective goods" [note]
    B  =index(C61:Z61,,match($A$3,$C$1:$Z$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C61   <- as written in D61  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[62] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C62:Z62,,match($A$3,$C$1:$Z$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C62   <- as written in D62  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[63] A="Total adjustment for risk of wastage"
    B  =index(C63:Z63,,match($A$3,$C$1:$Z$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:L  =SUM(C60:C62)   <- as written in C63  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[65] A="Quality of monitoring and evaluation"
    B  =index(C65:Z65,,match($A$3,$C$1:$Z$1,0))   <- as written in B65  fmt 0%
        values: B=
[66] A="Misappropriation without monitoring results" [note]
    B  =index(C66:Z66,,match($A$3,$C$1:$Z$1,0))   <- as written in B66  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08
    C  entered values: C=0.08  fmt 0%
    D:L  =$C66   <- as written in D66  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08
[67] A="False monitoring results" [note]
    B  =index(C67:Z67,,match($A$3,$C$1:$Z$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C67   <- as written in D67  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[68] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C68:Z68,,match($A$3,$C$1:$Z$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.11
    C:L  =sum(C65:C67)   <- as written in C68  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.11, D=0.11, E=0.11, F=0.11, G=0.11, H=0.11, I=0.11, J=0.11, K=0.11, L=0.11
[70] A="Confidence in funds being used for intended purpose"
[71] A="Change of priorities" [note]
    B  =index(C71:Z71,,match($A$3,$C$1:$Z$1,0))   <- as written in B71  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C71   <- as written in D71  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[72] A="Non-funding bottlenecks" [note]
    B  =index(C72:Z72,,match($A$3,$C$1:$Z$1,0))   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C72   <- as written in D72  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[73] A="Within-org fungibility" [note]
    B  =index(C73:Z73,,match($A$3,$C$1:$Z$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C73   <- as written in D73  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[74] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C74:Z74,,match($A$3,$C$1:$Z$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C:L  =sum(C71:C73)   <- as written in C74  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[76] A="Total downside adjustment factor"
    B  =index(C76:Z76,,match($A$3,$C$1:$Z$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.74
    C:L  =1-sum(C63,C68,C74)   <- as written in C76  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.74, D=0.74, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74, K=0.74, L=0.74
[78] A="Results after downside adjustments"
[79] A="Expected deaths averted in cohort due to program"
    B  =index(C79:Z79,,match($A$3,$C$1:$Z$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=96.59600638
    C  =sum(D79:L79)   <- as written in C79  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=96.59600638
    D:L  =D40*D76   <- as written in D79  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2.461978211, E=13.31750664, F=5.700170261, G=0.9121040246, H=1.300145073, I=7.157161448, J=5.86935769, K=13.55902376, L=46.31855926
[80] A="Cost per death averted, after downside adjustments"
    B  =index(C80:Z80,,match($A$3,$C$1:$Z$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2581.160686
    C:L  =C17/C79   <- as written in C80  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2581.160686, D=3312.592738, E=3344.281825, F=3200.536893, G=4043.231288, H=4256.955351, I=5828.336625, J=1558.884202, K=1205.587792, L=2201.279318
[82] A="Total units of value generated"
    B  =index(C82:Z82,,match($A$3,$C$1:$Z$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13242.96723
    C  =sum(D82:L82)   <- as written in C82  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13242.96723
    D:L  =sum(D42,D48)*D76   <- as written in D82  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=323.6029115, E=1913.031164, F=803.7331832, G=124.0251585, H=175.2612191, I=1195.996833, J=764.3775059, K=1774.389534, L=6168.54972
[83] A="Units of value generated per dollar spent"
    B  =index(C83:Z83,,match($A$3,$C$1:$Z$1,0))   <- as written in B83  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.05311425462
    C:L  =C82/C17   <- as written in C83  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.05311425462, D=0.03967894988, E=0.04295327219, F=0.04405561147, G=0.03363077175, H=0.03166612478, I=0.02867111538, J=0.08354173014, K=0.1085479695, L=0.06049965168
[84] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C84:Z84,,match($A$3,$C$1:$Z$1,0))   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.4408994
    C:L  =C83/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C84  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.4408994, D=11.53510819, E=12.48698979, F=12.80745197, G=9.776836125, H=9.205691592, I=8.335009341, J=24.286502, K=31.55609146, L=17.58791575
[86] A="Inclusion/exclusion — VAS"
[87] A="Included effects"
[88]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="HKI",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A88; the stored result is all the export keeps
        values: A=Mortality effects
[89] A="Development effects"
[91] A="Adjustments for excluded effects"
[92]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="HKI",InclusionExclusion!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term consequences of reduced infec…
    B  =index(C92:Y92,,match($A$3,$C$1:$Y$1,0))   <- as written in B92  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A92),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A92)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C92  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C92   <- as written in D92  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[93] A="Short-term anemia effects"
    B  =index(C93:Y93,,match($A$3,$C$1:$Y$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A93),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A93)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C93  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C93   <- as written in D93  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[94] A="Investment of income increases"
    B  =index(C94:Y94,,match($A$3,$C$1:$Y$1,0))   <- as written in B94  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.03
    C  =iferror(if(isblank(A94),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A94)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C94  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.03
    D:L  =$C94   <- as written in D94  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[95] A="Vision benefits"
    B  =index(C95:Y95,,match($A$3,$C$1:$Y$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A95),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A95)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C95  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C95   <- as written in D95  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[96] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B  =index(C96:Y96,,match($A$3,$C$1:$Y$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.18
    C  =iferror(if(isblank(A96),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A96)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C96  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.18
    D:L  =$C96   <- as written in D96  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18, K=0.18, L=0.18
[97] A="Interaction between VAS and vaccines"
    B  =index(C97:Y97,,match($A$3,$C$1:$Y$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.015
    C  =iferror(if(isblank(A97),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A97)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C97  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.015
    D:L  =$C97   <- as written in D97  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015
[98] A="Effect on fertility"
    B  =index(C98:Y98,,match($A$3,$C$1:$Y$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A98),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A98)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C98  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:L  =$C98   <- as written in D98  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified
[99] A="Treatment costs averted from prevention"
    B  =index(C99:Y99,,match($A$3,$C$1:$Y$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A99),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A99)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C99  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C99   <- as written in D99  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[100] A="Marginal funding goes to lower priority areas"
    B  =index(C100:Y100,,match($A$3,$C$1:$Y$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0
    C  =iferror(if(isblank(A100),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A100)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C100  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0
    D:L  =$C100   <- as written in D100  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[101] A="Total adjustment factor for excluded effects"
    B  =index(C101:Y101,,match($A$3,$C$1:$Y$1,0))   <- as written in B101  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.525
    C:L  =1+sum(C91:C100)   <- as written in C101  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.525, D=1.525, E=1.525, F=1.525, G=1.525, H=1.525, I=1.525, J=1.525, K=1.525, L=1.525
[103] A="Results after adjustments for excluded effects"
[105] A="Total units of value generated (before accounting for leverage / funging)"
    B  =index(A105:L105,,match($A$3,$A$1:$L$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20195.52502
    C  =sum(D105:L105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=20195.52502
    D:L  =D82*D101   <- as written in D105  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=493.49444, E=2917.372525, F=1225.693104, G=189.1383668, H=267.2733592, I=1823.895171, J=1165.675696, K=2705.944039, L=9407.038322
[106] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A106:L106,,match($A$3,$A$1:$L$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.0809992383
    C:L  =C105/C17   <- as written in C106  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.0809992383, D=0.06051039857, E=0.0655037401, F=0.06718480749, G=0.05128692691, H=0.04829084029, I=0.04372345096, J=0.1274011385, K=0.1655356534, L=0.09226196881
[108] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C108:AA108,,match($A$3,$C$1:$AA$1,0))   <- as written in B108  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=23.54737159
    C:L  =C106/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C108  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=23.54737159, D=17.59103999, E=19.04265942, F=19.53136425, G=14.90967509, H=14.03867968, I=12.71088924, J=37.03691555, K=48.12303947, L=26.82157152
[110] A="Leverage/Funging adjustment" [note]
[112] A="Cost per treatment breakdown:"
[113] A="Helen Keller International"
    B  =index(A113:L113,,match($A$3,$A$1:$L$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4381550055
    C:L  =C8*C18   <- as written in C113  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4381550055, D=0.7282878957, E=0.4508481936, F=0.4508481936, G=0.5410178322, H=0.6406433917, I=0.4508481936, J=0.3566206723, K=0.1824005422, L=0.4508481936
[114] A="Nutrition International (vitamin A capsule procurement)"
    B  =index(A114:L114,,match($A$3,$A$1:$L$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.06433019203
    C:L  =C9*C$18   <- as written in C114  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.06433019203, D=0.06067348949, E=0.06486709102, F=0.06486709102, G=0.0778405092, H=0.06067348949, I=0.06486709102, J=0.06067348949, K=0.06067348949, L=0.06486709102
[115] A="Other philanthropic actors"
    B  =index(A115:L115,,match($A$3,$A$1:$L$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2362415035
    C:L  =C10*C18   <- as written in C115  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2362415035, D=0.01525063994, E=0.2293864395, F=0.2293864395, G=0.2752637274, H=0.2674355998, I=0.2293864395, J=0.1273579496, K=0.4563338655, L=0.2293864395
[116] A="Government financial"
    B  =index(A116:L116,,match($A$3,$A$1:$L$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.02598904137
    C:L  =C11*C$18   <- as written in C116  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.02598904137, D=0.1905531079, E=0.02533859297, F=0.02533859297, G=0.03040631156, H=0, I=0.02533859297, J=0, K=0, L=0.02533859297
[117] A="In-kind government"
    B  =index(A117:L117,,match($A$3,$A$1:$L$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3277353182
    C:L  =C12*C$18   <- as written in C117  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3277353182, D=0.4263279142, E=0.3301887073, F=0.3301887073, G=0.3962264487, H=0.4151796348, I=0.3301887073, J=0.2334223335, K=0.2997462416, L=0.3301887073
[118] A="Total costs"
    B  =index(A118:L118,,match($A$3,$A$1:$L$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.092451061
    C:L  =sum(C113:C117)   <- as written in C118  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.092451061, D=1.421093047, E=1.100629024, F=1.100629024, G=1.320754829, H=1.383932116, I=1.100629024, J=0.7780744449, K=0.9991541388, L=1.100629024
[119] A="CHECKSUM"
    C:L  =C118-C18   <- as written in C119  fmt #,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[121] A="Total expenditure attributable to different actors:"
[122] A="Helen Keller International"
    B  =index(A122:L122,,match($A$3,$A$1:$L$1,0))   <- as written in B122  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =C$16   <- as written in C122  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:L  =D8*D17   <- as written in D122  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=4179.581785, E=18243.79415, F=7473.087002, G=1510.644695, H=2562.078739, I=17087.35388, J=4193.626962, K=2984.151699, L=41765.68108
[123] A="Nutrition International (vitamin A capsule procurement)"
    B  =index(A123:L123,,match($A$3,$A$1:$L$1,0))   <- as written in B123  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=14682.06256
    C  =sum(D123:L123)   <- as written in C123  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=14682.06256
    D:L  =D9*D$17   <- as written in D123  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=348.1999536, E=2624.878779, F=1075.21206, G=217.3483854, H=242.6470942, I=2458.492582, J=713.4807406, K=992.6445096, L=6009.158459
[124] A="Other philanthropic actors"
    B  =index(A124:L124,,match($A$3,$A$1:$L$1,0))   <- as written in B124  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=53917.3353
    C  =sum(D124:L124)   <- as written in C124  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=53917.3353
    D:L  =D10*D$17   <- as written in D124  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=87.52211494, E=9282.235226, F=3802.221777, G=768.598861, H=1069.535834, I=8693.851552, J=1497.646583, K=7465.819254, L=21249.9041
[125] A="Government financial"
    B  =index(A125:L125,,match($A$3,$A$1:$L$1,0))   <- as written in B125  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=5931.471979
    C  =sum(D125:L125)   <- as written in C125  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=5931.471979
    D:L  =D11*D$17   <- as written in D125  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=1093.567947, E=1025.338642, F=420.0028136, G=84.90132955, H=0, I=960.3443268, J=0, K=0, L=2347.31692
[126] A="In-kind government"
    B  =index(A126:L126,,match($A$3,$A$1:$L$1,0))   <- as written in B126  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=74798.94422
    C  =sum(D126:L126)   <- as written in C126  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=74798.94422
    D:L  =D12*D$17   <- as written in D126  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=2446.659343, E=13361.24863, F=5473.081565, G=1106.354259, H=1660.397858, I=12514.30386, J=2744.894694, K=4903.978056, L=30588.02596
[127] A="Total expenditure"
    B  =index(A127:L127,,match($A$3,$A$1:$L$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=249329.8141
    C:L  =sum(C122:C126)   <- as written in C127  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=249329.8141, D=8155.531143, E=44537.49543, F=18243.60522, G=3687.84753, H=5534.659525, I=41714.3462, J=9149.648979, K=16346.59352, L=101960.0865
[129] A="Upstream / downstream expenditure"
[130] A="Expenditure causally upstream of our donation" [note]
    B  =index(A130:L130,,match($A$3,$A$1:$L$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=159848.8073
    C  =sum(D130:L130)   <- as written in C130  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=159848.8073
    D:L  =sum(D122,D124:D125)   <- as written in D130  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5360.671846, E=28551.36802, F=11695.31159, G=2364.144886, H=3631.614573, I=26741.54976, J=5691.273545, K=10449.97095, L=65362.90211
[131] A="Expenditure causally downstream of our donation" [note]
    B  =index(A131:L131,,match($A$3,$A$1:$L$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=89481.00678
    C  =sum(D131:L131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=89481.00678
    D:L  =sum(D123,D126)   <- as written in D131  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=2794.859296, E=15986.12741, F=6548.293625, G=1323.702645, H=1903.044952, I=14972.79644, J=3458.375434, K=5896.622565, L=36597.18442
[133] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[134] A="Nutrition International (vitamin A capsule procurement)"
    B  =index(C134:W134,,match($A$3,$C$1:$W$1,0))   <- as written in B134  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.005843394921
    C:L  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$36   <- as written in C134  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.005843394921, D=0.005843394921, E=0.005843394921, F=0.005843394921, G=0.005843394921, H=0.005843394921, I=0.005843394921, J=0.005843394921, K=0.005843394921, L=0.005843394921
[135] A="Other philanthropic actors supporting VAS campaigns"
    B  =index(C135:W135,,match($A$3,$C$1:$W$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.005843394921
    C:L  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$36   <- as written in C135  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.005843394921, D=0.005843394921, E=0.005843394921, F=0.005843394921, G=0.005843394921, H=0.005843394921, I=0.005843394921, J=0.005843394921, K=0.005843394921, L=0.005843394921
[136] A="Government financial"
    B  =index(C136:W136,,match($A$3,$C$1:$W$1,0))   <- as written in B136  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.004962190749
    C:L  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in C136  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.004962190749, D=0.004962190749, E=0.004962190749, F=0.004962190749, G=0.004962190749, H=0.004962190749, I=0.004962190749, J=0.004962190749, K=0.004962190749, L=0.004962190749
[137] A="In-kind government"
    B  =index(C137:W137,,match($A$3,$C$1:$W$1,0))   <- as written in B137  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.004962190749
    C:L  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in C137  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.004962190749, D=0.004962190749, E=0.004962190749, F=0.004962190749, G=0.004962190749, H=0.004962190749, I=0.004962190749, J=0.004962190749, K=0.004962190749, L=0.004962190749
[139] A="Probability of scenarios in absence of HKI's spending"
[140] A="Scenario 1: Government costs would replace HKI's costs" [note]
    B  =index(A140:L140,,match($A$3,$A$1:$L$1,0))   <- as written in B140  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1417656811
    C  =sumproduct(D140:L140,$D$7:$L$7)   <- as written in C140  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1417656811
    D:L  entered values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.2  fmt 0%
[141] A="Scenario 2: Other philanthropic actors would replace HKI's costs" [note]
    B  =index(A141:L141,,match($A$3,$A$1:$L$1,0))   <- as written in B141  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2691516514
    C  =sumproduct(D141:L141,$D$7:$L$7)   <- as written in C141  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2691516514
    D:L  entered values: D=0.2, E=0.4, F=0.2, G=0.1, H=0.2, I=0.4, J=0.2, K=0.2, L=0.2  fmt 0%
[142] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B  =index(A142:L142,,match($A$3,$A$1:$L$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.5890826675
    C  =sumproduct(D142:L142,$D$7:$L$7)   <- as written in C142  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.5890826675
    D:L  =1-sum(D140:D141)   <- as written in D142  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7, E=0.5, F=0.7, G=0.8, H=0.7, I=0.5, J=0.7, K=0.7, L=0.6
[143] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A143:L143,,match($A$3,$A$1:$L$1,0))   <- as written in B143  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =sumproduct(D143:L143,$D$7:$L$7)   <- as written in C143  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[145] A="What fraction of the program would still happen?"
[146] A="Scenario 1: Government costs would replace HKI's costs"
    B  =index(A146:L146,,match($A$3,$A$1:$L$1,0))   <- as written in B146  fmt 0%
        values: B=1
    C:L  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1  fmt 0%
[147] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B  =index(A147:L147,,match($A$3,$A$1:$L$1,0))   <- as written in B147  fmt 0%
        values: B=1
    C:L  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1  fmt 0%
[148] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B  =index(A148:L148,,match($A$3,$A$1:$L$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3744088448
    C:L  =sum(C124:C125)/C130   <- as written in C148  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3744088448, D=0.2203250069, E=0.3610185635, F=0.3610185635, G=0.3610185635, H=0.2945069783, I=0.3610185635, J=0.2631478826, K=0.7144344503, L=0.3610185635
[149] A="Scenario 4: Distributions would go unfunded"
    B  =index(A149:L149,,match($A$3,$A$1:$L$1,0))   <- as written in B149  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[151] A="Expected change in amount of funding spent on VAS by other actors in absence of HKI's spending"
[152] A="Scenario 1: Government costs would replace HKI's costs"
[153] A="Donated vitamin A capsules"
    B  =index(A153:L153,,match($A$3,$A$1:$L$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D153:L153)   <- as written in C153  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[154] A="Other philanthropic actors"
    B  =index(A154:L154,,match($A$3,$A$1:$L$1,0))   <- as written in B154  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D154:L154)   <- as written in C154  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[155] A="Government financial"
    B  =index(A155:L155,,match($A$3,$A$1:$L$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D155:L155)   <- as written in C155  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:L  =D122   <- as written in D155  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=4179.581785, E=18243.79415, F=7473.087002, G=1510.644695, H=2562.078739, I=17087.35388, J=4193.626962, K=2984.151699, L=41765.68108
[156] A="Government in-kind"
    B  =index(A156:L156,,match($A$3,$A$1:$L$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D156:L156)   <- as written in C156  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[158] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[159] A="Donated vitamin A capsules"
    B  =index(A159:L159,,match($A$3,$A$1:$L$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D159:L159)   <- as written in C159  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[160] A="Other philanthropic actors"
    B  =index(A160:L160,,match($A$3,$A$1:$L$1,0))   <- as written in B160  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D160:L160)   <- as written in C160  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:L  =D122   <- as written in D160  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=4179.581785, E=18243.79415, F=7473.087002, G=1510.644695, H=2562.078739, I=17087.35388, J=4193.626962, K=2984.151699, L=41765.68108
[161] A="Government financial"
    B  =index(A161:L161,,match($A$3,$A$1:$L$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D161:L161)   <- as written in C161  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[162] A="Government in-kind"
    B  =index(A162:L162,,match($A$3,$A$1:$L$1,0))   <- as written in B162  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D162:L162)   <- as written in C162  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[164] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[165] A="Donated vitamin A capsules"
    B  =index(A165:L165,,match($A$3,$A$1:$L$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-9165.706267
    C  =sum(D165:L165)   <- as written in C165  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-9165.706267
    D:L  =-D123*(1-D148)   <- as written in D165  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-271.4827964, E=-1677.248813, F=-687.0405464, G=-138.8815835, H=-171.1858317, I=-1570.931122, J=-525.7297945, K=-283.465075, L=-3839.740705
[166] A="Other philanthropic actors"
    B  =index(A166:L166,,match($A$3,$A$1:$L$1,0))   <- as written in B166  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D166:L166)   <- as written in C166  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[167] A="Government financial"
    B  =index(A167:L167,,match($A$3,$A$1:$L$1,0))   <- as written in B167  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D167:L167)   <- as written in C167  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[168] A="Government in-kind"
    B  =index(A168:L168,,match($A$3,$A$1:$L$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-46785.30269
    C  =sum(D168:L168)   <- as written in C168  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-46785.30269
    D:L  =-D126*(1-D148)   <- as written in D168  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-1907.599106, E=-8537.589843, F=-3497.197521, G=-706.9398338, H=-1171.399102, I=-7996.407858, J=-2022.581467, K=-1400.407189, L=-19545.18077
[170] A="Scenario 4: Distributions would go unfunded"
[171] A="Donated vitamin A capsules"
    B  =index(A171:L171,,match($A$3,$A$1:$L$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-14682.06256
    C  =SUM(D171:L171)   <- as written in C171  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-14682.06256
    D:L  =-D123   <- as written in D171  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-348.1999536, E=-2624.878779, F=-1075.21206, G=-217.3483854, H=-242.6470942, I=-2458.492582, J=-713.4807406, K=-992.6445096, L=-6009.158459
[172] A="Other philanthropic actors"
    B  =index(A172:L172,,match($A$3,$A$1:$L$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-53917.3353
    C  =SUM(D172:L172)   <- as written in C172  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-53917.3353
    D:L  =-D124   <- as written in D172  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-87.52211494, E=-9282.235226, F=-3802.221777, G=-768.598861, H=-1069.535834, I=-8693.851552, J=-1497.646583, K=-7465.819254, L=-21249.9041
[173] A="Government financial"
    B  =index(A173:L173,,match($A$3,$A$1:$L$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-5931.471979
    C  =SUM(D173:L173)   <- as written in C173  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-5931.471979
    D:L  =-D125   <- as written in D173  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-1093.567947, E=-1025.338642, F=-420.0028136, G=-84.90132955, H=0, I=-960.3443268, J=0, K=0, L=-2347.31692
[174] A="Government in-kind"
    B  =index(A174:L174,,match($A$3,$A$1:$L$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-74798.94422
    C  =SUM(D174:L174)   <- as written in C174  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-74798.94422
    D:L  =-D126   <- as written in D174  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-2446.659343, E=-13361.24863, F=-5473.081565, G=-1106.354259, H=-1660.397858, I=-12514.30386, J=-2744.894694, K=-4903.978056, L=-30588.02596
[176] A="Units of value generated by changes in amount of funding spent on VAS by other actors in absence of HKI's spending"
[177] A="Scenario 1: Government costs would replace philanthropic costs"
[178] A="Donated vitamin A capsules"
    B  =index(A178:L178,,match($A$3,$A$1:$L$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D178:L178)   <- as written in C178  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D153*D$106   <- as written in D178  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[179] A="Other philanthropic actors"
    B  =index(A179:L179,,match($A$3,$A$1:$L$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D179:L179)   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D154*D$106   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[180] A="Government financial"
    B  =index(A180:L180,,match($A$3,$A$1:$L$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7779.982477
    C  =SUM(D180:L180)   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7779.982477
    D:L  =D155*D$106   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=252.9081596, E=1195.036751, F=502.0779116, G=77.47632408, H=123.7249352, I=747.1180794, J=534.2728493, K=493.9835014, L=3853.383965
[181] A="Government in-kind"
    B  =index(A181:L181,,match($A$3,$A$1:$L$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D181:L181)   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D156*D$106   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[183] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[184] A="Donated vitamin A capsules"
    B  =index(A184:L184,,match($A$3,$A$1:$L$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D184:L184)   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D159*D$106   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[185] A="Other philanthropic actors"
    B  =index(A185:L185,,match($A$3,$A$1:$L$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7779.982477
    C  =SUM(D185:L185)   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7779.982477
    D:L  =D160*D$106   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=252.9081596, E=1195.036751, F=502.0779116, G=77.47632408, H=123.7249352, I=747.1180794, J=534.2728493, K=493.9835014, L=3853.383965
[186] A="Government financial"
    B  =index(A186:L186,,match($A$3,$A$1:$L$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D186:L186)   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D161*D$106   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[187] A="Government in-kind"
    B  =index(A187:L187,,match($A$3,$A$1:$L$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D187:L187)   <- as written in C187  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D162*D$106   <- as written in D187  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[189] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[190] A="Donated vitamin A capsules"
    B  =index(A190:L190,,match($A$3,$A$1:$L$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-724.6925244
    C  =SUM(D190:L190)   <- as written in C190  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-724.6925244
    D:L  =D165*D$106   <- as written in D190  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-16.42753222, E=-109.8660703, F=-46.15868685, G=-7.122809625, H=-8.26670766, I=-68.68652986, J=-66.97857434, K=-46.92357641, L=-354.2620371
[191] A="Other philanthropic actors"
    B  =index(A191:L191,,match($A$3,$A$1:$L$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D191:L191)   <- as written in C191  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D166*D$106   <- as written in D191  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[192] A="Government financial"
    B  =index(A192:L192,,match($A$3,$A$1:$L$1,0))   <- as written in B192  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D192:L192)   <- as written in C192  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D167*D$106   <- as written in D192  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[193] A="Government in-kind"
    B  =index(A193:L193,,match($A$3,$A$1:$L$1,0))   <- as written in B193  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3644.860715
    C  =SUM(D193:L193)   <- as written in C193  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3644.860715
    D:L  =D168*D$106   <- as written in D193  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-115.4295822, E=-559.2440661, F=-234.9585422, G=-36.25677159, H=-56.56784694, I=-349.6305468, J=-257.6791815, K=-231.8173191, L=-1803.276858
[195] A="Scenario 4: Distributions would go unfunded"
[196] A="Donated vitamin A capsules"
    B  =index(A196:L196,,match($A$3,$A$1:$L$1,0))   <- as written in B196  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1205.23866
    C  =SUM(D196:L196)   <- as written in C196  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1205.23866
    D:L  =D171*D$106   <- as written in D196  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-21.06971797, E=-171.9393773, F=-72.23791523, G=-11.14713076, H=-11.71763208, I=-107.4937798, J=-90.89825863, K=-164.3180575, L=-554.4167903
[197] A="Other philanthropic actors"
    B  =index(A197:L197,,match($A$3,$A$1:$L$1,0))   <- as written in B197  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-4727.180847
    C  =SUM(D197:L197)   <- as written in C197  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-4727.180847
    D:L  =D172*D$106   <- as written in D197  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-5.295998059, E=-608.0211238, F=-255.4515381, G=-39.41907361, H=-51.64878416, I=-380.125192, J=-190.8018797, K=-1235.859269, L=-1960.557989
[198] A="Government financial"
    B  =index(A198:L198,,match($A$3,$A$1:$L$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-424.4655332
    C  =SUM(D198:L198)   <- as written in C198  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-424.4655332
    D:L  =D173*D$106   <- as written in D198  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-66.17223233, E=-67.16351588, F=-28.21780818, G=-4.354328284, H=0, I=-41.98956808, J=0, K=0, L=-216.5680805
[199] A="Government in-kind"
    B  =index(A199:L199,,match($A$3,$A$1:$L$1,0))   <- as written in B199  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-6058.657507
    C  =SUM(D199:L199)   <- as written in C199  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-6058.657507
    D:L  =D174*D$106   <- as written in D199  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-148.048332, E=-875.2117575, F=-367.7079313, G=-56.74151003, H=-80.18200776, I=-547.1685512, J=-349.7027089, K=-811.7832118, L=-2822.111497
[201] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of HKI's spending"
[202] A="Scenario 1: Government costs would replace philanthropic costs"
[203] A="Donated vitamin A capsules"
    B  =index(A203:L203,,match($A$3,$A$1:$L$1,0))   <- as written in B203  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D203:L203)   <- as written in C203  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D153*D134   <- as written in D203  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[204] A="Other philanthropic actors"
    B  =index(A204:L204,,match($A$3,$A$1:$L$1,0))   <- as written in B204  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D204:L204)   <- as written in C204  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D154*D135   <- as written in D204  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[205] A="Government financial"
    B  =index(A205:L205,,match($A$3,$A$1:$L$1,0))   <- as written in B205  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-496.2190749
    C  =SUM(D205:L205)   <- as written in C205  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-496.2190749
    D:L  =-D155*D136   <- as written in D205  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-20.73988207, E=-90.52918657, F=-37.08288319, G=-7.496107132, H=-12.71352342, I=-84.79070935, J=-20.80957692, K=-14.80792996, L=-207.2492763
[206] A="Government in-kind"
    B  =index(A206:L206,,match($A$3,$A$1:$L$1,0))   <- as written in B206  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D206:L206)   <- as written in C206  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D156*D137   <- as written in D206  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[208] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[209] A="Donated vitamin A capsules"
    B  =index(A209:L209,,match($A$3,$A$1:$L$1,0))   <- as written in B209  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D209:L209)   <- as written in C209  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D159*D134   <- as written in D209  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[210] A="Other philanthropic actors"
    B  =index(A210:L210,,match($A$3,$A$1:$L$1,0))   <- as written in B210  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-584.3394921
    C  =SUM(D210:L210)   <- as written in C210  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-584.3394921
    D:L  =-D160*D135   <- as written in D210  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-24.42294697, E=-106.6056941, F=-43.66819863, G=-8.82729354, H=-14.97123789, I=-99.84815687, J=-24.50501849, K=-17.43757688, L=-244.0533687
[211] A="Government financial"
    B  =index(A211:L211,,match($A$3,$A$1:$L$1,0))   <- as written in B211  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D211:L211)   <- as written in C211  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D161*D136   <- as written in D211  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[212] A="Government in-kind"
    B  =index(A212:L212,,match($A$3,$A$1:$L$1,0))   <- as written in B212  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D212:L212)   <- as written in C212  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D162*D137   <- as written in D212  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[214] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[215] A="Donated vitamin A capsules"
    B  =index(A215:L215,,match($A$3,$A$1:$L$1,0))   <- as written in B215  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=53.55884144
    C  =SUM(D215:L215)   <- as written in C215  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=53.55884144
    D:L  =-D165*D134   <- as written in D215  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1.586381194, E=9.800827194, F=4.014649239, G=0.8115399399, H=1.00030642, I=9.179570937, J=3.072046811, K=1.656398379, L=22.43712133
[216] A="Other philanthropic actors"
    B  =index(A216:L216,,match($A$3,$A$1:$L$1,0))   <- as written in B216  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D216:L216)   <- as written in C216  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D166*D135   <- as written in D216  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[217] A="Government financial"
    B  =index(A217:L217,,match($A$3,$A$1:$L$1,0))   <- as written in B217  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =SUM(D217:L217)   <- as written in C217  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D167*D136   <- as written in D217  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[218] A="Government in-kind"
    B  =index(A218:L218,,match($A$3,$A$1:$L$1,0))   <- as written in B218  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=232.1575962
    C  =SUM(D218:L218)   <- as written in C218  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=232.1575962
    D:L  =-D168*D137   <- as written in D218  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9.465870637, E=42.36514933, F=17.35376118, G=3.507970303, H=5.812705786, I=39.6797011, J=10.03643504, K=6.949087598, L=96.98691518
[220] A="Scenario 4: Distributions would go unfunded"
[221] A="Donated vitamin A capsules"
    B  =index(A221:L221,,match($A$3,$A$1:$L$1,0))   <- as written in B221  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=85.7930898
    C  =SUM(D221:L221)   <- as written in C221  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=85.7930898
    D:L  =-D171*D134   <- as written in D221  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2.03466984, E=15.33820332, F=6.282888687, G=1.270052451, H=1.417882798, I=14.36594306, J=4.169149736, K=5.800413885, L=35.11388602
[222] A="Other philanthropic actors"
    B  =index(A222:L222,,match($A$3,$A$1:$L$1,0))   <- as written in B222  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=315.0602833
    C  =SUM(D222:L222)   <- as written in C222  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=315.0602833
    D:L  =-D172*D135   <- as written in D222  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.5114262819, E=54.23976617, F=22.21788342, G=4.49122668, H=6.249720261, I=50.801608, J=8.751340434, K=43.62573031, L=124.1715817
[223] A="Government financial"
    B  =index(A223:L223,,match($A$3,$A$1:$L$1,0))   <- as written in B223  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=29.43309538
    C  =SUM(D223:L223)   <- as written in C223  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=29.43309538
    D:L  =-D173*D136   <- as written in D223  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=5.426492749, E=5.087925921, F=2.084134076, G=0.4212965921, H=0, I=4.765411734, J=0, K=0, L=11.64783431
[224] A="Government in-kind"
    B  =index(A224:L224,,match($A$3,$A$1:$L$1,0))   <- as written in B224  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=371.166629
    C  =SUM(D224:L224)   <- as written in C224  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=371.166629
    D:L  =-D174*D137   <- as written in D224  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=12.14079036, E=66.30106434, F=27.15847471, G=5.489940869, H=8.239210888, I=62.09836285, J=13.62069106, K=24.33447454, L=151.7836194
[226] A="Net units of value created by changes in spending by other actors in absence of HKI's spending"
[227] A="Scenario 1: Government costs would replace HKI's costs"
    B  =index(A227:L227,,match($A$3,$A$1:$L$1,0))   <- as written in B227  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7283.763402
    C  =SUM(D227:L227)   <- as written in C227  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7283.763402
    D:L  =sum(D178:D181,D203:D206)   <- as written in D227  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=232.1682776, E=1104.507564, F=464.9950284, G=69.98021695, H=111.0114118, I=662.3273701, J=513.4632723, K=479.1755715, L=3646.134689
[228] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B  =index(A228:L228,,match($A$3,$A$1:$L$1,0))   <- as written in B228  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7195.642985
    C  =SUM(D228:L228)   <- as written in C228  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7195.642985
    D:L  =sum(D184:D187,D209:D212)   <- as written in D228  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=228.4852127, E=1088.431057, F=458.409713, G=68.64903054, H=108.7536973, I=647.2699226, J=509.7678308, K=476.5459245, L=3609.330597
[229] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B  =index(A229:L229,,match($A$3,$A$1:$L$1,0))   <- as written in B229  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-4083.836801
    C  =SUM(D229:L229)   <- as written in C229  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-4083.836801
    D:L  =sum(D190:D193,D215:D218)   <- as written in D229  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-120.8048626, E=-616.9441599, F=-259.7488186, G=-39.06007097, H=-58.02154239, I=-369.4578047, J=-311.549274, K=-270.1354095, L=-2038.114859
[230] A="Scenario 4: Distributions would go unfunded"
    B  =index(A230:L230,,match($A$3,$A$1:$L$1,0))   <- as written in B230  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-11614.08945
    C  =SUM(D230:L230)   <- as written in C230  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-11614.08945
    D:L  =sum(D196:D199,D221:D224)   <- as written in D230  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-220.4729011, E=-1581.368815, F=-665.871812, G=-99.98952608, H=-127.64161, I=-944.7457654, J=-604.861666, K=-2138.199919, L=-5230.937435
[232] A="Net units of value created by HKI's spending"
[233] A="Scenario 1: Government costs would replace HKI's costs"
    B  =index(A233:L233,,match($A$3,$A$1:$L$1,0))   <- as written in B233  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=496.2190749
    C  =SUM(D233:L233)   <- as written in C233  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=496.2190749
    D:L  =D$8*D$105-D227   <- as written in D233  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20.73988207, E=90.52918657, F=37.08288319, G=7.496107132, H=12.71352342, I=84.79070935, J=20.80957692, K=14.80792996, L=207.2492763
[234] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B  =index(A234:L234,,match($A$3,$A$1:$L$1,0))   <- as written in B234  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=584.3394921
    C  =SUM(D234:L234)   <- as written in C234  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=584.3394921
    D:L  =D$8*D$105-D228   <- as written in D234  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=24.42294697, E=106.6056941, F=43.66819863, G=8.82729354, H=14.97123789, I=99.84815687, J=24.50501849, K=17.43757688, L=244.0533687
[235] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B  =index(A235:L235,,match($A$3,$A$1:$L$1,0))   <- as written in B235  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=11863.81928
    C  =SUM(D235:L235)   <- as written in C235  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=11863.81928
    D:L  =D$8*D$105-D229   <- as written in D235  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=373.7130222, E=1811.98091, F=761.8267302, G=116.536395, H=181.7464776, I=1116.575884, J=845.8221233, K=764.1189109, L=5891.498824
[236] A="Scenario 4: Distributions would go unfunded"
    B  =index(A236:L236,,match($A$3,$A$1:$L$1,0))   <- as written in B236  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19394.07193
    C  =SUM(D236:L236)   <- as written in C236  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=19394.07193
    D:L  =D$8*D$105-D230   <- as written in D236  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=473.3810608, E=2776.405565, F=1167.949724, G=177.4658502, H=251.3665452, I=1691.863845, J=1139.134515, K=2632.18342, L=9084.321401
[237] A="Overall"
    B  =index(A237:L237,,match($A$3,$A$1:$L$1,0))   <- as written in B237  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7369.088667
    C  =sum(D237:L237)   <- as written in C237  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7369.088667
    D:L  =SUMPRODUCT(D233:D236,D140:D143)   <- as written in D237  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=268.5576932, E=957.6856515, F=545.7206392, G=94.86145611, H=131.4881342, I=606.7062757, J=599.0574477, K=539.851546, L=3625.159824
[239] A="Results after leverage / funging adjustment"
[241] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A241:L241,,match($A$3,$A$1:$L$1,0))   <- as written in B241  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7369.088667
    C  =sum(D241:L241)   <- as written in C241  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7369.088667
    D:L  =D237   <- as written in D241  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=268.5576932, E=957.6856515, F=545.7206392, G=94.86145611, H=131.4881342, I=606.7062757, J=599.0574477, K=539.851546, L=3625.159824
[242] A="Units of value generated per dollar spent by HKI"
    B  =index(A242:L242,,match($A$3,$A$1:$L$1,0))   <- as written in B242  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.07369088667
    C:L  =C241/C16   <- as written in C242  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.07369088667, D=0.06425468073, E=0.05249377643, F=0.07302479404, G=0.06279534585, H=0.0513208795, I=0.03550615736, J=0.142849484, K=0.1809062006, L=0.08679757469
[244] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B  =index(C244:F244,,match($A$3,$C$1:$F$1,0))   <- as written in B244  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=21.4227532
    C:L  =C242/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C244  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=21.4227532, D=18.6795441, E=15.26051955, F=21.22911273, G=18.25529936, H=14.91954548, I=10.3220314, J=41.52791992, K=52.59142701, L=25.23301191
[245] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C245:F245,,match($A$3,$C$1:$F$1,0))   <- as written in B245  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.09022741174
    C:L  =(C244-C108)/C108   <- as written in C245  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.09022741174, D=0.06187832594, E=-0.1986140585, F=0.08692421353, G=0.2243928353, H=0.06274563024, I=-0.1879379011, J=0.1212575157, K=0.09285339382, L=-0.05922694025
[247] A="Cost per life saved estimates"
[248] A="Number of deaths averted, after downside adjustments"
    B  =index(C248:F248,,match($A$3,$C$1:$F$1,0))   <- as written in B248  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=96.59600638
    C:L  =C79   <- as written in C248  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=96.59600638, D=2.461978211, E=13.31750664, F=5.700170261, G=0.9121040246, H=1.300145073, I=7.157161448, J=5.86935769, K=13.55902376, L=46.31855926
[249] A="Adjustments for excluded effects that impact cost per life saved"
    B  =index(C249:F249,,match($A$3,$C$1:$F$1,0))   <- as written in B249  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.015
    C:L  =sumif(InclusionExclusion!$N$68:$N$78,"Yes",InclusionExclusion!$M$68:$M$78)   <- as written in C249  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015
[250] A="Funging adjustment"
    B  =index(C250:F250,,match($A$3,$C$1:$F$1,0))   <- as written in B250  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.09022741174
    C:L  =if(C245<0,C245,0)   <- as written in C250  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.09022741174, D=0, E=-0.1986140585, F=0, G=0, H=0, I=-0.1879379011, J=0, K=0, L=-0.05922694025
[251] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C251:F251,,match($A$3,$C$1:$F$1,0))   <- as written in B251  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2795.221011
    C:L  =C17/(C248*(1+C249)*(1+C250))   <- as written in C251  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2795.221011, D=3263.638166, E=4111.450888, F=3153.238318, G=3983.479102, H=4194.044681, I=7071.138499, J=1535.846505, K=1187.771224, L=2305.282952
```
