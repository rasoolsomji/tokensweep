# HKI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International (HKI)" | B="Active" | C="Overall" | D="Burkina Faso" | E="Cameroon" | F="Côte d'Ivoire" | G="DRC" | H="Guinea" | I="Kenya" | J="Mali" | K="Niger" | L="Nigeria"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C15   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:L7,,match($A$3,$A$1:$L$1,0))   <- as written in B7  (pattern 1 of 4 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:L7)   <- as written in C7  (pattern 2 of 4 in this row)  fmt 0%
        values: C=1
    D,F:H,J:L  entered values: D=0, F=0, G=0, H=0, J=0, K=0, L=0  fmt 0%
    E  =1.8/(1.8+1.5)   <- as written in E7  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.5454545455
    I  =1.5/(1.8+1.5)   <- as written in I7  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.4545454545
[8] A="Percentage of total program costs covered by HKI" [note]
    B  =index(A8:L8,,match($A$3,$A$1:$L$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1530684083
    C  =sumproduct(D8:L8,$D$7:$L$7)/SUM($D$7:$L$7)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1530684083
    D:L  entered values: D=0.1487891393, E=0.1530684083, F=0.1530684083, G=0.1530684083, H=0.201795784, I=0.1530684083, J=0.1159154539, K=0.1530684083, L=0.1530684083  fmt 0%
[9] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B  =index(A9:L9,,match($A$3,$A$1:$L$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5243711549
    C  =sumproduct(D9:L9,$D$7:$L$7)/SUM($D$7:$L$7)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5243711549
    D:L  entered values: D=0.479833171, E=0.5243711549, F=0.5243711549, G=0.5243711549, H=0.498204216, I=0.5243711549, J=0.5840845461, K=0.5243711549, L=0.5243711549  fmt 0%
[10] A="Percentage of total program costs covered by domestic governments" [note]
    B  =index(A10:L10,,match($A$3,$A$1:$L$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3225604368
    C  =sumproduct(D10:L10,$D$7:$L$7)/SUM($D$7:$L$7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3225604368
    D:L  entered values: D=0.3713776897, E=0.3225604368, F=0.3225604368, G=0.3225604368, H=0.3, I=0.3225604368, J=0.3, K=0.3225604368, L=0.3225604368  fmt 0%
[12] A="Number of children covered with VAS with a hypothetical donation"
[14] A="Donation to HKI (arbitrary size)" [note]
    B  =index(A14:L14,,match($A$3,$A$1:$L$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =if(D7<>0,$C$14*D7,0.01)   <- as written in D14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=0.01, E=54545.45455, F=0.01, G=0.01, H=0.01, I=45454.54545, J=0.01, K=0.01, L=0.01
[15] A="Total amount spent on hypothetical program by all contributors" [note]
    B  =index(A15:L15,,match($A$3,$A$1:$L$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=653303.1356
    C  =SUM(D15:L15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=653303.1356
    D:L  =D14/D8   <- as written in D15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0.06720920658, E=356346.9116, F=0.06533026712, G=0.06533026712, H=0.04955504918, I=296955.7596, J=0.08626977393, K=0.06533026712, L=0.06533026712
[16] A="Cost per child covered per supplementation round" [note]
    B  =index(A16:L16,,match($A$3,$A$1:$L$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.230526254
    C  =average.weighted(D16:L16,D19:L19)   <- Google-only formula recovered from the export wrapper, as in C16; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.230526254
    D:L  entered values: D=1.253839262, E=1.230526268, F=1.230526268, G=1.230526268, H=1.434336877, I=1.230526268, J=1.040140409, K=1.230526268, L=1.230526268  fmt "$"#,##0.00
[17] A="Supplementation rounds per year" [note]
    B  =index(A17:L17,,match($A$3,$A$1:$L$1,0))   <- as written in B17  (pattern 1 of 2 in this row)
        values: B=2
    C  entered values: C=2
    D:L  =$C$17   <- as written in D17  (pattern 2 of 2 in this row)
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[18] A="Cost per child covered per year"
    B  =index(A18:L18,,match($A$3,$A$1:$L$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.461052507
    C:L  =C16*C17   <- as written in C18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.461052507, D=2.507678524, E=2.461052536, F=2.461052536, G=2.461052536, H=2.868673753, I=2.461052536, J=2.080280819, K=2.461052536, L=2.461052536
[19] A="Total number of children covered in one year"
    B  =index(A19:L19,,match($A$3,$A$1:$L$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=265456.805
    C  =sum(D19:L19)   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=265456.805
    D:L  =D15/D18   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.02680136466, E=144794.5163, F=0.02654566133, G=0.02654566133, H=0.01727455035, I=120662.0969, J=0.04147025399, K=0.02654566133, L=0.02654566133
[20] A="Of all children covered, percentage who reside in each country"
    B  =index(A20:L20,,match($A$3,$A$1:$L$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D20:L20)   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D19/$C$19   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=1.009631856e-07, E=0.5454541515, F=9.999992777e-08, G=9.999992777e-08, H=6.507480698e-08, I=0.4545451262, J=1.562222298e-07, K=9.999992777e-08, L=9.999992777e-08
[22] A="Meta-analysis finding on relative rate of mortality reduction"
[24] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B  =index(A24:L24,,match($A$3,$A$1:$L$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.76
    C  entered values: C=0.76  fmt #,##0.00
    D:L  =$C$24   <- as written in D24  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76
[25] A="Corresponding reduction in all-cause mortality rates"
    B  =index(A25:L25,,match($A$3,$A$1:$L$1,0))   <- as written in B25  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.24
    C  =1-C24   <- as written in C25  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.24
    D:L  =$C$25   <- as written in D25  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24, K=0.24, L=0.24
[26] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B  =index(A26:L26,,match($A$3,$A$1:$L$1,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.873
    C  entered values: C=0.873  fmt 0%
    D:L  =$C$26   <- as written in D26  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873, K=0.873, L=0.873
[27] A="Reduction in all-cause mortality rates for all children treated"
    B  =index(A27:L27,,match($A$3,$A$1:$L$1,0))   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2749140893
    C:L  =C25/C26   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893, K=0.2749140893, L=0.2749140893
[29] A="Mortality reduction with hypothetical donation"
[31] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B  =index(A31:L31,,match($A$3,$A$1:$L$1,0))   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=6.967097737
    C  =sumproduct($D$20:$L$20,D31:L31)   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=6.967097737
    D:L  entered values: D=17.27006772, E=8.919776557, F=9.964120259, G=12.81249957, H=13.73095073, I=4.623869542, J=19.03375415, K=18.06829498, L=15.24062853  fmt #,##0.00
[32] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B  =index(A32:L32,,match($A$3,$A$1:$L$1,0))   <- as written in B32  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1849.463506
    C  =sum(D32:L32)   <- as written in C32  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1849.463506
    D:L  =(D31/1000)*D19   <- as written in D32  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0004628613828, E=1291.534732, F=0.0002645041618, G=0.0003401162744, H=0.0002371959997, I=557.925795, J=0.0007893346192, K=0.0004796348393, L=0.0004045725635
[33] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B  =index(A33:L33,,match($A$3,$A$1:$L$1,0))   <- as written in B33  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=508.4435754
    C  =sum(D33:L33)   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=508.4435754
    D:L  =D32*D27   <- as written in D33  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0001272471156, E=355.0610948, F=7.271592078e-05, G=9.350275586e-05, H=6.520852226e-05, I=153.3816619, J=0.000216999208, K=0.0001318583751, L=0.0001112226979
[34] A="Internal validity adjustment — VAS" [note]
    B  =index(A34:L34,,match($A$3,$A$1:$L$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C  entered values: C=0.85  fmt 0%
    D:L  =$C$34   <- as written in D34  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85
[35] A="External validity adjustment — VAS" [note]
    B  =index(A35:L35,,match($A$3,$A$1:$L$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5190476108
    C  =sumproduct($D$20:$L$20,D35:L35)   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5190476108
    D:L  entered values: D=0.2873047331, E=0.4267430625, F=0.3991733284, G=0.294877822, H=0.2738403467, I=0.6298133333, J=0.3032949592, K=0.5305164199, L=0.3794418966  fmt 0%
[36] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B  =index(A36:L36,,match($A$3,$A$1:$L$1,0))   <- as written in B36  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=210.9036691
    C  =sum(D36:L36)   <- as written in C36  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=210.9036691
    D:L  =D33*D34*D35   <- as written in D36  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=3.107489379e-05, E=128.7918801, F=2.467231771e-05, G=2.343610565e-05, H=1.517821569e-05, I=82.11154336, J=5.594255105e-05, K=5.946007811e-05, L=3.587216871e-05
[37] A="Value assigned to averting the death of an individual under 5" [note]
    B  =index(A37:L37,,match($A$3,$A$1:$L$1,0))   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$V$28, match($A37, 'Moral weights'!$A$1:$A$28,0), match($B$1, 'Moral weights'!$A$1:$X$1,0))   <- as written in C37  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$37   <- as written in D37  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[38] A="Total units of value from mortality reduction" [note]
    B  =index(A38:L38,,match($A$3,$A$1:$L$1,0))   <- as written in B38  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21090.36691
    C  =sum(D38:L38)   <- as written in C38  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=21090.36691
    D:L  =D36*D37   <- as written in D38  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.003107489379, E=12879.18801, F=0.002467231771, G=0.002343610565, H=0.001517821569, I=8211.154336, J=0.005594255105, K=0.005946007811, L=0.003587216871
[40] A="Development benefits"
[41] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B  =index(A41:L41,,match($A$3,$A$1:$L$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4651162791
    C  entered values: C=0.4651162791  fmt 0%
    D:L  =$C$41   <- as written in D41  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791, K=0.4651162791, L=0.4651162791
[42] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B  =index(A42:L42,,match($A$3,$A$1:$L$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06302620784
    C:L  =C41*index('Malaria Consortium'!$1:$264,match("Units of value per treatment-year (before internal and external validity adjustments)",'Malaria Consortium'!$A:$A,0),match("Overall",'Malaria Consortium'!$1:$1,0))   <- as written in C42  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06302620784, D=0.06302620784, E=0.06302620784, F=0.06302620784, G=0.06302620784, H=0.06302620784, I=0.06302620784, J=0.06302620784, K=0.06302620784, L=0.06302620784
[44] A="Units of value from development benefits"
    B  =index(A44:L44,,match($A$3,$A$1:$L$1,0))   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7381.441162
    C  =sum(D44:L44)   <- as written in C44  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7381.441162
    D:L  =D42*D19*D34*D35   <- as written in D44  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0004125150442, E=3310.23394, F=0.0005676689861, G=0.0004193491456, H=0.0002534219864, I=4071.203601, J=0.0006738170417, K=0.0007544535085, L=0.0005396086897
[46] A="Initial results"
[47] A="Initial cost per death averted estimate"
    B  =index(A47:L47,,match($A$3,$A$1:$L$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3097.637601
    C:L  =C15/C36   <- as written in C47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3097.637601, D=2162.813718, E=2766.842997, F=2647.917715, G=2787.590571, H=3264.879758, I=3616.492243, J=1542.113692, K=1098.724879, L=1821.196473
[48] A="Total units of value generated"
    B  =index(A48:L48,,match($A$3,$A$1:$L$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=28471.80807
    C:L  =sum(C38,C44)   <- as written in C48  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=28471.80807, D=0.003520004423, E=16189.42195, F=0.003034900757, G=0.002762959711, H=0.001771243556, I=12282.35794, J=0.006268072147, K=0.00670046132, L=0.004126825561
[49] A="Units of value generated per dollar spent"
    B  =index(A49:L49,,match($A$3,$A$1:$L$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04358131245
    C:L  =C48/C15   <- as written in C49  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04358131245, D=0.05237384285, E=0.04543163257, F=0.04645474281, G=0.0422921845, H=0.03574294819, I=0.04136090154, J=0.07265664278, K=0.1025628949, L=0.06316866198
[51] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A51:L51,,match($A$3,$A$1:$L$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=12.66807957
    C:L  =C49/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C51  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=12.66807957, D=15.2238648, E=13.20592484, F=13.50331932, G=12.29335989, H=10.38964837, I=12.02265748, J=21.11960564, K=29.81266145, L=18.36166906
[53] A="Downside adjustments — HKI" [note]
[55] A="Risk of wastage"
[56] A="Double treatment" [note]
    B  =index(C56:Z56,,match($A$3,$C$1:$Z$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C56   <- as written in D56  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[57] A="Ineffective goods" [note]
    B  =index(C57:Z57,,match($A$3,$C$1:$Z$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C57   <- as written in D57  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[58] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C58:Z58,,match($A$3,$C$1:$Z$1,0))   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C58   <- as written in D58  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[59] A="Total adjustment for risk of wastage"
    B  =index(C59:Z59,,match($A$3,$C$1:$Z$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:L  =SUM(C56:C58)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[61] A="Quality of monitoring and evaluation"
    B  =index(C61:Z61,,match($A$3,$C$1:$Z$1,0))   <- as written in B61  fmt 0%
        values: B=
[62] A="Misappropriation without monitoring results" [note]
    B  =index(C62:Z62,,match($A$3,$C$1:$Z$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08
    C  entered values: C=0.08  fmt 0%
    D:L  =$C62   <- as written in D62  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08
[63] A="False monitoring results" [note]
    B  =index(C63:Z63,,match($A$3,$C$1:$Z$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C63   <- as written in D63  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[64] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C64:Z64,,match($A$3,$C$1:$Z$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.11
    C:L  =sum(C61:C63)   <- as written in C64  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.11, D=0.11, E=0.11, F=0.11, G=0.11, H=0.11, I=0.11, J=0.11, K=0.11, L=0.11
[66] A="Confidence in funds being used for intended purpose"
[67] A="Change of priorities" [note]
    B  =index(C67:Z67,,match($A$3,$C$1:$Z$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C67   <- as written in D67  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[68] A="Non-funding bottlenecks" [note]
    B  =index(C68:Z68,,match($A$3,$C$1:$Z$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C68   <- as written in D68  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[69] A="Within-org fungibility" [note]
    B  =index(C69:Z69,,match($A$3,$C$1:$Z$1,0))   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C69   <- as written in D69  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[70] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C70:Z70,,match($A$3,$C$1:$Z$1,0))   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08
    C:L  =sum(C67:C69)   <- as written in C70  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.08, D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08
[72] A="Total downside adjustment factor"
    B  =index(C72:Z72,,match($A$3,$C$1:$Z$1,0))   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.76
    C:L  =1-sum(C59,C64,C70)   <- as written in C72  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76
[74] A="Results after downside adjustments"
[75] A="Expected deaths averted in cohort due to program"
    B  =index(C75:Z75,,match($A$3,$C$1:$Z$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=160.2867885
    C  =sum(D75:L75)   <- as written in C75  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=160.2867885
    D:L  =D36*D72   <- as written in D75  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2.361691928e-05, E=97.8818289, F=1.875096146e-05, G=1.781144029e-05, H=1.153544393e-05, I=62.40477295, J=4.25163388e-05, K=4.518965936e-05, L=2.726284822e-05
[76] A="Cost per death averted, after downside adjustments"
    B  =index(C76:Z76,,match($A$3,$C$1:$Z$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4075.838948
    C:L  =C15/C75   <- as written in C76  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4075.838948, D=2845.807524, E=3640.582891, F=3484.102256, G=3667.88233, H=4295.894419, I=4758.542425, J=2029.096963, K=1445.69063, L=2396.311148
[78] A="Total units of value generated"
    B  =index(C78:Z78,,match($A$3,$C$1:$Z$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21638.57414
    C  =sum(D78:L78)   <- as written in C78  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=21638.57414
    D:L  =sum(D38,D44)*D72   <- as written in D78  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.002675203362, E=12303.96068, F=0.002306524575, G=0.00209984938, H=0.001346145102, I=9334.592032, J=0.004763734832, K=0.005092350603, L=0.003136387426
[79] A="Units of value generated per dollar spent"
    B  =index(C79:Z79,,match($A$3,$C$1:$Z$1,0))   <- as written in B79  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.03312179746
    C:L  =C78/C15   <- as written in C79  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.03312179746, D=0.03980412056, E=0.03452804075, F=0.03530560454, G=0.03214206022, H=0.02716464063, I=0.03143428517, J=0.05521904851, K=0.07794780011, L=0.04800818311
[80] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C80:Z80,,match($A$3,$C$1:$Z$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=9.627740474
    C:L  =C79/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C80  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=9.627740474, D=11.57013725, E=10.03650287, F=10.26252268, G=9.342953519, H=7.896132762, I=9.137219682, J=16.05090029, K=22.6576227, L=13.95486849
[82] A="Inclusion/exclusion — VAS"
[83] A="Included effects"
[84]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="HKI",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A84; the stored result is all the export keeps
        values: A=Mortality effects
[85]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A85; the stored result is all the export keeps
        values: A=Development effects
[87] A="Adjustments for excluded effects"
[88]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="HKI",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A88; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term consequences of reduced infec…
    B  =index(C88:Y88,,match($A$3,$C$1:$Y$1,0))   <- as written in B88  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A88),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A88)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C88  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:L  =$C88   <- as written in D88  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14
[89]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A89; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C89:Y89,,match($A$3,$C$1:$Y$1,0))   <- as written in B89  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A89),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A89)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C89  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C89   <- as written in D89  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[90]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A90; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C90:Y90,,match($A$3,$C$1:$Y$1,0))   <- as written in B90  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.03
    C  =iferror(if(isblank(A90),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A90)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C90  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.03
    D:L  =$C90   <- as written in D90  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[91]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A91; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Vision benefits
    B  =index(C91:Y91,,match($A$3,$C$1:$Y$1,0))   <- as written in B91  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.075
    C  =iferror(if(isblank(A91),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A91)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C91  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.075
    D:L  =$C91   <- as written in D91  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.075, E=0.075, F=0.075, G=0.075, H=0.075, I=0.075, J=0.075, K=0.075, L=0.075
[92]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Benefits from other programs supported b…
    B  =index(C92:Y92,,match($A$3,$C$1:$Y$1,0))   <- as written in B92  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.18
    C  =iferror(if(isblank(A92),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A92)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C92  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.18
    D:L  =$C92   <- as written in D92  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18, K=0.18, L=0.18
[93]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A93; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Interaction between VAS and vaccines
    B  =index(C93:Y93,,match($A$3,$C$1:$Y$1,0))   <- as written in B93  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.015
    C  =iferror(if(isblank(A93),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A93)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C93  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.015
    D:L  =$C93   <- as written in D93  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015
[94]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A94; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Effect on fertility
    B  =index(C94:Y94,,match($A$3,$C$1:$Y$1,0))   <- as written in B94  (pattern 2 of 4 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A94),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A94)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C94  (pattern 3 of 4 in this row)  fmt 0%
        values: C=Not specified
    D:L  =$C94   <- as written in D94  (pattern 4 of 4 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified
[95]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A95; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Treatment costs averted from prevention
    B  =index(C95:Y95,,match($A$3,$C$1:$Y$1,0))   <- as written in B95  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A95),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A95)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C95  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C95   <- as written in D95  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[96]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A96; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C96:Y96,,match($A$3,$C$1:$Y$1,0))   <- as written in B96  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0
    C  =iferror(if(isblank(A96),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A96)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C96  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0
    D:L  =$C96   <- as written in D96  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[97] A="Total adjustment factor for excluded effects"
    B  =index(C97:Y97,,match($A$3,$C$1:$Y$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.59
    C:L  =1+sum(C87:C96)   <- as written in C97  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.59, D=1.59, E=1.59, F=1.59, G=1.59, H=1.59, I=1.59, J=1.59, K=1.59, L=1.59
[98] A="Checksum"
    B  =index(C98:Y98,,match($A$3,$C$1:$Y$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C97=index(InclusionExclusion!$L:$L,match("HKI adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C98  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[100] A="Results after adjustments for excluded effects"
[102] A="Total units of value generated (before accounting for leverage / funging)"
    B  =index(A102:L102,,match($A$3,$A$1:$L$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=34405.33288
    C  =sum(D102:L102)   <- as written in C102  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=34405.33288
    D:L  =D78*D97   <- as written in D102  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.004253573345, E=19563.29749, F=0.003667374075, G=0.003338760514, H=0.002140370713, I=14842.00133, J=0.007574338383, K=0.008096837459, L=0.004986856008
[103] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A103:L103,,match($A$3,$A$1:$L$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05266365796
    C:L  =C102/C15   <- as written in C103  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05266365796, D=0.06328855169, E=0.05489958479, F=0.05613591121, G=0.05110587575, H=0.0431917786, I=0.04998051342, J=0.08779828714, K=0.1239370022, L=0.07633301114
[105] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C105:AA105,,match($A$3,$C$1:$AA$1,0))   <- as written in B105  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.30810735
    C:L  =C103/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C105  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.30810735, D=18.39651823, E=15.95803957, F=16.31741107, G=14.8552961, H=12.55485109, I=14.52817929, J=25.52093146, K=36.02562009, L=22.18824089
[107] A="Leverage/Funging adjustment" [note]
[109] A="Cost per treatment breakdown:"
[110] A="HKI" [note]
    B  =index(A110:L110,,match($A$3,$A$1:$L$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.188354695
    C:L  =C8*C16   <- as written in C110  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.188354695, D=0.1865576646, E=0.1883546971, F=0.1883546971, G=0.1883546971, H=0.2894431345, I=0.1883546971, J=0.1205683476, K=0.1883546971, L=0.1883546971
[111] A="Other philanthropic actors"
    B  =index(A111:L111,,match($A$3,$A$1:$L$1,0))   <- as written in B111  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.6452524728
    C:L  =C9*C16   <- as written in C111  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.6452524728, D=0.601633669, E=0.6452524802, F=0.6452524802, G=0.6452524802, H=0.7145926792, I=0.6452524802, J=0.6075299389, K=0.6452524802, L=0.6452524802
[112] A="Domestic government" [note]
    B  =index(A112:L112,,match($A$3,$A$1:$L$1,0))   <- as written in B112  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3969190859
    C:L  =C10*C16   <- as written in C112  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3969190859, D=0.4656479283, E=0.3969190904, F=0.3969190904, G=0.3969190904, H=0.430301063, I=0.3969190904, J=0.3120421228, K=0.3969190904, L=0.3969190904
[113] A="Total costs"
    B  =index(A113:L113,,match($A$3,$A$1:$L$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.230526254
    C:L  =sum(C110:C112)   <- as written in C113  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.230526254, D=1.253839262, E=1.230526268, F=1.230526268, G=1.230526268, H=1.434336877, I=1.230526268, J=1.040140409, K=1.230526268, L=1.230526268
[114] A="CHECKSUM"
    C:L  =C113-C16   <- as written in C114  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[116] A="Total expenditure attributable to different actors:"
[117] A="HKI" [note]
    B  =index(A117:L117,,match($A$3,$A$1:$L$1,0))   <- as written in B117  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =C$14   <- as written in C117  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:L  =D8*D15   <- as written in D117  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0.01, E=54545.45455, F=0.01, G=0.01, H=0.01, I=45454.54545, J=0.01, K=0.01, L=0.01
[118] A="Other philanthropic actors"
    B  =index(A118:L118,,match($A$3,$A$1:$L$1,0))   <- as written in B118  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=342573.3206
    C  =sum(D118:L118)   <- as written in C118  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=342573.3206
    D:L  =D9*D15   <- as written in D118  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0.03224920671, E=186858.0416, F=0.03425730762, G=0.03425730762, H=0.02468853443, I=155715.0346, J=0.05038884175, K=0.03425730762, L=0.03425730762
[119] A="Domestic government"
    B  =index(A119:L119,,match($A$3,$A$1:$L$1,0))   <- as written in B119  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=210729.745
    C  =sum(D119:L119)   <- as written in C119  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=210729.745
    D:L  =D10*D$15   <- as written in D119  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0.02495999987, E=114943.4155, F=0.0210729595, G=0.0210729595, H=0.01486651475, I=95786.17954, J=0.02588093218, K=0.0210729595, L=0.0210729595
[120] A="Total expenditure"
    B  =index(A120:L120,,match($A$3,$A$1:$L$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=653303.0656
    C:L  =sum(C117:C119)   <- as written in C120  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=653303.0656, D=0.06720920658, E=356346.9116, F=0.06533026712, G=0.06533026712, H=0.04955504918, I=296955.7596, J=0.08626977393, K=0.06533026712, L=0.06533026712
[122] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[123] A="Domestic government"
    B  =index(C123:W123,,match($A$3,$C$1:$W$1,0))   <- as written in B123  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.004775153033
    C:L  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$33   <- as written in C123  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.004775153033, D=0.004775153033, E=0.004775153033, F=0.004775153033, G=0.004775153033, H=0.004775153033, I=0.004775153033, J=0.004775153033, K=0.004775153033, L=0.004775153033
[125] A="Probability of scenarios in absence of philanthropic spending" [note]
[126] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A126:L126,,match($A$3,$A$1:$L$1,0))   <- as written in B126  fmt 0%
        values: B=0.15
    C:L  entered values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15  fmt 0%
[127] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A127:L127,,match($A$3,$A$1:$L$1,0))   <- as written in B127  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[128] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A128:L128,,match($A$3,$A$1:$L$1,0))   <- as written in B128  fmt 0%
        values: B=0.85
    C:L  entered values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85  fmt 0%
[130] A="Expected change in amount of funding spent on VAS by non-philanthropic actors in absence of philanthropic spending"
[131] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A131:L131,,match($A$3,$A$1:$L$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=442573.3906
    C  =sum(D131:L131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=442573.3906
    D:L  =sum(D117:D118)   <- as written in D131  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0.04224920671, E=241403.4961, F=0.04425730762, G=0.04425730762, H=0.03468853443, I=201169.5801, J=0.06038884175, K=0.04425730762, L=0.04425730762
[132] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A132:L132,,match($A$3,$A$1:$L$1,0))   <- as written in B132  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D132:L132)   <- as written in C132  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[133] A="Scenario 4: Distributions would go unfunded"
    B  =index(A133:L133,,match($A$3,$A$1:$L$1,0))   <- as written in B133  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-210729.745
    C  =sum(D133:L133)   <- as written in C133  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-210729.745
    D:L  =-D119   <- as written in D133  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-0.02495999987, E=-114943.4155, F=-0.0210729595, G=-0.0210729595, H=-0.01486651475, I=-95786.17954, J=-0.02588093218, K=-0.0210729595, L=-0.0210729595
[136] A="Units of value generated by changes in amount of funding spent on VAS by non-philanthropic actors in absence of philanthropic spending"
[137] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A137:L137,,match($A$3,$A$1:$L$1,0))   <- as written in B137  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=23307.53369
    C  =sum(D137:L137)   <- as written in C137  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=23307.53369
    D:L  =D131*D$103   <- as written in D137  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.002673891103, E=13252.9517, F=0.002484424291, G=0.002261808465, H=0.001498259499, I=10054.5589, J=0.005302036868, K=0.005485118031, L=0.003378293556
[138] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A138:L138,,match($A$3,$A$1:$L$1,0))   <- as written in B138  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D138:L138)   <- as written in C138  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D132*D$103   <- as written in D138  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[139] A="Scenario 4: Distributions would go unfunded"
    B  =index(A139:L139,,match($A$3,$A$1:$L$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-11097.79919
    C  =sum(D139:L139)   <- as written in C139  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-11097.79919
    D:L  =D133*D$103   <- as written in D139  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.001579682242, E=-6310.345783, F=-0.001182949783, G=-0.00107695205, H=-0.0006421112138, I=-4787.442433, J=-0.002272301515, K=-0.002611719427, L=-0.001608562452
[141] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[142] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A142:L142,,match($A$3,$A$1:$L$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2113.355669
    C  =sum(D142:L142)   <- as written in C142  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2113.355669
    D:L  =-D131*D$123   <- as written in D142  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.0002017464276, E=-1152.738637, F=-0.0002113354167, G=-0.0002113354167, H=-0.0001656430604, I=-960.6155307, J=-0.0002883659609, K=-0.0002113354167, L=-0.0002113354167
[143] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A143:L143,,match($A$3,$A$1:$L$1,0))   <- as written in B143  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D143:L143)   <- as written in C143  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D132*D$123   <- as written in D143  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[144] A="Scenario 4: Distributions would go unfunded"
    B  =index(A144:L144,,match($A$3,$A$1:$L$1,0))   <- as written in B144  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1006.266781
    C  =sum(D144:L144)   <- as written in C144  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1006.266781
    D:L  =-D133*D$123   <- as written in D144  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0001191878191, E=548.872399, F=0.0001006266065, G=0.0001006266065, H=7.098988303e-05, I=457.3936658, J=0.0001235854118, K=0.0001006266065, L=0.0001006266065
[146] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[147] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A147:L147,,match($A$3,$A$1:$L$1,0))   <- as written in B147  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21194.17802
    C  =sum(D147:L147)   <- as written in C147  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=21194.17802
    D:L  =D137+D142   <- as written in D147  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.002472144675, E=12100.21307, F=0.002273088874, G=0.002050473048, H=0.001332616438, I=9093.943368, J=0.005013670907, K=0.005273782614, L=0.003166958139
[148] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A148:L148,,match($A$3,$A$1:$L$1,0))   <- as written in B148  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D148:L148)   <- as written in C148  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D138+D143   <- as written in D148  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[149] A="Scenario 4: Distributions would go unfunded"
    B  =index(A149:L149,,match($A$3,$A$1:$L$1,0))   <- as written in B149  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-10091.53241
    C  =sum(D149:L149)   <- as written in C149  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-10091.53241
    D:L  =D139+D144   <- as written in D149  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.001460494423, E=-5761.473384, F=-0.001082323177, G=-0.0009763254435, H=-0.0005711213308, I=-4330.048767, J=-0.002148716103, K=-0.002511092821, L=-0.001507935846
[151] A="Net units of value created by philanthropic spending"
[152] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A152:L152,,match($A$3,$A$1:$L$1,0))   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2113.355669
    C  =sum(D152:L152)   <- as written in C152  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2113.355669
    D:L  =(D$102*SUM(D8:D9))-D147   <- as written in D152  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0002017464276, E=1152.738637, F=0.0002113354167, G=0.0002113354167, H=0.0001656430604, I=960.6155307, J=0.0002883659609, K=0.0002113354167, L=0.0002113354167
[153] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A153:L153,,match($A$3,$A$1:$L$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=23307.53369
    C  =sum(D153:L153)   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=23307.53369
    D:L  =(D$102*SUM(D8:D9))-D148   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.002673891103, E=13252.9517, F=0.002484424291, G=0.002261808465, H=0.001498259499, I=10054.5589, J=0.005302036868, K=0.005485118031, L=0.003378293556
[154] A="Scenario 4: Distributions would go unfunded"
    B  =index(A154:L154,,match($A$3,$A$1:$L$1,0))   <- as written in B154  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=33399.0661
    C  =sum(D154:L154)   <- as written in C154  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=33399.0661
    D:L  =(D$102*SUM(D8:D9))-D149   <- as written in D154  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.004134385526, E=19014.42509, F=0.003566747468, G=0.003238133908, H=0.00206938083, I=14384.60767, J=0.007450752971, K=0.007996210852, L=0.004886229401
[155] A="Overall"
    B  =index(A155:L155,,match($A$3,$A$1:$L$1,0))   <- as written in B155  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=28706.20953
    C:L  =SUMPRODUCT(C152:C154,C126:C128)   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=28706.20953, D=0.003544489661, E=16335.17212, F=0.00306343566, G=0.002784114134, H=0.001783820164, I=12371.00885, J=0.006376394919, K=0.006828479537, L=0.004184995304
[157] A="Results after leverage / funging adjustment"
[159] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A159:L159,,match($A$3,$A$1:$L$1,0))   <- as written in B159  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=28706.20953
    C  =sum(D159:L159)   <- as written in C159  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=28706.20953
    D:L  =D155   <- as written in D159  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.003544489661, E=16335.17212, F=0.00306343566, G=0.002784114134, H=0.001783820164, I=12371.00885, J=0.006376394919, K=0.006828479537, L=0.004184995304
[160] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A160:L160,,match($A$3,$A$1:$L$1,0))   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06486204251
    C:L  =C159/sum(C117:C118)   <- as written in C160  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06486204251, D=0.08389482163, E=0.06766750434, F=0.06921875335, G=0.06290744476, H=0.05142391265, I=0.0614954251, J=0.1055889587, K=0.1542904416, L=0.09456054895
[161] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(A161:L161,,match($A$3,$A$1:$L$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1541.73375
    C:L  =index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))/C160   <- as written in C161  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1541.73375, D=1191.968682, E=1477.814218, F=1444.69519, G=1589.636972, H=1944.620603, I=1626.137226, J=947.0687201, K=648.1282895, L=1057.523472
[163] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B  =index(C163:F163,,match($A$3,$C$1:$F$1,0))   <- as written in B163  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=18.85389562
    C:L  =C160/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C163  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=18.85389562, D=24.38628431, E=19.66937848, F=20.1202907, G=18.28573926, H=14.94774206, I=17.8752978, J=30.69226822, K=44.84866291, L=27.48656456
[164] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C164:F164,,match($A$3,$C$1:$F$1,0))   <- as written in B164  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2316281287
    C:L  =(C163-C105)/C105   <- as written in C164  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2316281287, D=0.3255923762, E=0.2325685994, F=0.2330565561, G=0.2309239168, H=0.1905949307, I=0.230388023, J=0.2026311922, K=0.2449102276, L=0.2387897128
[166] A="Cost per life saved estimates" [note]
[167] A="Number of deaths averted, after downside adjustments"
    B  =index(C167:F167,,match($A$3,$C$1:$F$1,0))   <- as written in B167  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=160.2867885
    C:L  =C75   <- as written in C167  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=160.2867885, D=2.361691928e-05, E=97.8818289, F=1.875096146e-05, G=1.781144029e-05, H=1.153544393e-05, I=62.40477295, J=4.25163388e-05, K=4.518965936e-05, L=2.726284822e-05
[168] A="Adjustments for excluded effects that impact cost per life saved" [note]
    B  =index(C168:F168,,match($A$3,$C$1:$F$1,0))   <- as written in B168  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.015
    C:L  =sumif(InclusionExclusion!$M$69:$M$79,"Yes",InclusionExclusion!$L$69:$L$79)   <- as written in C168  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015
[169] A="Funging adjustment" [note]
    B  =index(C169:F169,,match($A$3,$C$1:$F$1,0))   <- as written in B169  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =if(C164<0,C164,0)   <- as written in C169  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[170] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C170:F170,,match($A$3,$C$1:$F$1,0))   <- as written in B170  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4015.604875
    C:L  =C15/(C167*(1+C168)*(1+C169))   <- as written in C170  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4015.604875, D=2803.751255, E=3586.781173, F=3432.61306, G=3613.677172, H=4232.408294, I=4688.219138, J=1999.110308, K=1424.325744, L=2360.897683
```
