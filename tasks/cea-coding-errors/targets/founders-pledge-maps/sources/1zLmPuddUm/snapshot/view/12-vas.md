# VAS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International (HKI)" | B="Active" | C="Overall" | D="Burkina Faso" | E="Cameroon" | F="Côte d'Ivoire" | G="DRC" | H="Guinea" | I="Kenya" | J="Mali" | K="Niger" | L="Nigeria"
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C14   <- as written in A3  fmt 0.0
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
[9] A="Number of children covered with VAS with a hypothetical donation"
[11] A="Arbitrary donation size" [note]
    B  =index(A11:L11,,match($A$3,$A$1:$L$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =if(D7<>0,$C$11*D7,0.01)   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=0.01, E=54545.45455, F=0.01, G=0.01, H=0.01, I=45454.54545, J=0.01, K=0.01, L=0.01
[12] A="Cost per child covered per supplementation round" [note]
    B  =index(A12:L12,,match($A$3,$A$1:$L$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.230526265
    C  =average.weighted(D12:L12,D15:L15)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.230526265
    D:L  entered values: D=1.253839262, E=1.230526268, F=1.230526268, G=1.230526268, H=1.434336877, I=1.230526268, J=1.040140409, K=1.230526268, L=1.230526268  fmt "$"#,##0.00
[13] A="Supplementation rounds per year" [note]
    B  =index(A13:L13,,match($A$3,$A$1:$L$1,0))   <- as written in B13  (pattern 1 of 2 in this row)
        values: B=2
    C  entered values: C=2
    D:L  =$C$13   <- as written in D13  (pattern 2 of 2 in this row)
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[14] A="Cost per child covered per year"
    B  =index(A14:L14,,match($A$3,$A$1:$L$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.46105253
    C:L  =C12*C13   <- as written in C14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.46105253, D=2.507678524, E=2.461052536, F=2.461052536, G=2.461052536, H=2.868673753, I=2.461052536, J=2.080280819, K=2.461052536, L=2.461052536
[15] A="Total number of children covered in one year with hypothetical donation ($100,000)"
    B  =index(A15:L15,,match($A$3,$A$1:$L$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40633.04979
    C  =sum(D15:L15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40633.04979
    D:L  =D11/D14   <- as written in D15  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.003987751981, E=22163.46614, F=0.004063302126, G=0.004063302126, H=0.00348593143, I=18469.55512, J=0.004807043314, K=0.004063302126, L=0.004063302126
[16] A="Of all children covered by hypothetical donation ($100,000), percentage who reside in each country"
    B  =index(A16:L16,,match($A$3,$A$1:$L$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D16:L16)   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D15/$C$15   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=9.814060231e-08, E=0.5454541624, F=9.999992978e-08, G=9.999992978e-08, H=8.579054361e-08, I=0.4545451353, J=1.183037783e-07, K=9.999992978e-08, L=9.999992978e-08
[18] A="Meta-analysis finding on relative rate of mortality reduction"
[20] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B  =index(A20:L20,,match($A$3,$A$1:$L$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.76
    C  entered values: C=0.76  fmt #,##0.00
    D:L  =$C$20   <- as written in D20  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76
[21] A="Corresponding reduction in all-cause mortality rates"
    B  =index(A21:L21,,match($A$3,$A$1:$L$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.24
    C  =1-C20   <- as written in C21  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.24
    D:L  =$C$21   <- as written in D21  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24, K=0.24, L=0.24
[22] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B  =index(A22:L22,,match($A$3,$A$1:$L$1,0))   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.873
    C  entered values: C=0.873  fmt 0%
    D:L  =$C$22   <- as written in D22  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873, K=0.873, L=0.873
[23] A="Reduction in all-cause mortality rates for all children treated"
    B  =index(A23:L23,,match($A$3,$A$1:$L$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2749140893
    C:L  =C21/C22   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893, K=0.2749140893, L=0.2749140893
[25] A="Mortality reduction with hypothetical donation"
[27] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B  =index(A27:L27,,match($A$3,$A$1:$L$1,0))   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=6.967097391
    C  =sumproduct($D$16:$L$16,D27:L27)   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=6.967097391
    D:L  entered values: D=17.27006772, E=8.919776557, F=9.964120259, G=12.81249957, H=13.73095073, I=4.623869542, J=19.03375415, K=18.06829498, L=15.24062853  fmt #,##0.00
[28] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B  =index(A28:L28,,match($A$3,$A$1:$L$1,0))   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=283.0944152
    C  =sum(D28:L28)   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=283.0944152
    D:L  =(D27/1000)*D15   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6.886874677e-05, E=197.6931657, F=4.048723103e-05, G=5.206105675e-05, H=4.786515272e-05, I=85.40081337, J=9.149608064e-05, K=7.34169414e-05, L=6.192727832e-05
[29] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B  =index(A29:L29,,match($A$3,$A$1:$L$1,0))   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=77.82664335
    C  =sum(D29:L29)   <- as written in C29  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=77.82664335
    D:L  =D28*D23   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1.89329888e-05, E=54.34863662, F=1.113051025e-05, G=1.431231801e-05, H=1.315880487e-05, I=23.47788684, J=2.515356169e-05, K=2.018335159e-05, L=1.702468133e-05
[30] A="Internal validity adjustment — VAS" [note]
    B  =index(A30:L30,,match($A$3,$A$1:$L$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C  entered values: C=0.85  fmt 0%
    D:L  =$C$30   <- as written in D30  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85
[31] A="External validity adjustment — VAS" [note]
    B  =index(A31:L31,,match($A$3,$A$1:$L$1,0))   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.4538934245
    C  =sumproduct($D$16:$L$16,D31:L31)   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.4538934245
    D:L  entered values: D=0.3362590751, E=0.3719920488, F=0.4110008932, G=0.4154760027, H=0.3226536707, I=0.5521752125, J=0.3337408065, K=0.4171099729, L=0.3186227996  fmt 0%
[32] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B  =index(A32:L32,,match($A$3,$A$1:$L$1,0))   <- as written in B32  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=28.20402953
    C  =sum(D32:L32)   <- as written in C32  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=28.20402953
    D:L  =D29*D30*D31   <- as written in D32  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=5.411430907e-06, E=17.18467158, F=3.888452206e-06, G=5.054460974e-06, H=3.608876189e-06, I=11.01932108, J=7.135554469e-06, K=7.155875649e-06, L=4.610783882e-06
[33] A="Value assigned to averting the death of a 6- to 59-month old child — HKI" [note]
    B  =index(A33:L33,,match($A$3,$A$1:$L$1,0))   <- as written in B33  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$H$33, match($A33, 'Moral weights'!$A$1:$A$33,0), match($B$1, 'Moral weights'!$A$1:$J$1,0))   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$33   <- as written in D33  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[34] A="Total units of value from mortality reduction with hypothetical donation ($100,000)" [note]
    B  =index(A34:L34,,match($A$3,$A$1:$L$1,0))   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2820.402953
    C  =sum(D34:L34)   <- as written in C34  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2820.402953
    D:L  =D32*D33   <- as written in D34  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0005411430907, E=1718.467158, F=0.0003888452206, G=0.0005054460974, H=0.0003608876189, I=1101.932108, J=0.0007135554469, K=0.0007155875649, L=0.0004610783882
[36] A="Development benefits"
[38] A="Estimated percentage of total benefits of VAS that come from development effects" [note]
    B  =index(A38:L38,,match($A$3,$A$1:$L$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.225
    C  entered values: C=0.225  fmt 0%
    D:L  =$C$38   <- as written in D38  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.225, E=0.225, F=0.225, G=0.225, H=0.225, I=0.225, J=0.225, K=0.225, L=0.225
[40] A="Units of value from development benefits with hypothetical donation ($100,000)"
    B  =index(A40:L40,,match($A$3,$A$1:$L$1,0))   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=818.8266637
    C  =sum(D40:L40)   <- as written in C40  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=818.8266637
    D:L  =D34/(1-D38)-D34   <- as written in D40  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0001571060586, E=498.9098201, F=0.0001128905479, G=0.0001467424154, H=0.0001047738249, I=319.9157733, J=0.0002071612588, K=0.0002077512285, L=0.0001338614675
[42] A="Results before leverage / funging adjustment"
[44]
    A,C:L  =A32   <- as written in A44  (pattern 1 of 2 in this row)
        values: A=Expected deaths averted in cohort due to…, C=28.20402953, D=5.411430907e-06, E=17.18467158, F=3.888452206e-06, G=5.054460974e-06, H=3.608876189e-06, I=11.01932108, J=7.135554469e-06, K=7.155875649e-06, L=4.610783882e-06
    B  =index(A44:L44,,match($A$3,$A$1:$L$1,0))   <- as written in B44  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=28.20402953
[45]
    A,C:L  =A33   <- as written in A45  (pattern 1 of 2 in this row)
        values: A=Value assigned to averting the death of …, C=100, D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
    B  =index(A45:L45,,match($A$3,$A$1:$L$1,0))   <- as written in B45  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=100
[46]
    A,C:L  =A34   <- as written in A46  (pattern 1 of 2 in this row)
        values: A=Total units of value from mortality redu…, C=2820.402953, D=0.0005411430907, E=1718.467158, F=0.0003888452206, G=0.0005054460974, H=0.0003608876189, I=1101.932108, J=0.0007135554469, K=0.0007155875649, L=0.0004610783882
    B  =index(A46:L46,,match($A$3,$A$1:$L$1,0))   <- as written in B46  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=2820.402953
[47]
    A,C:L  =A40   <- as written in A47  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Units of value from development benefits…, C=818.8266637, D=0.0001571060586, E=498.9098201, F=0.0001128905479, G=0.0001467424154, H=0.0001047738249, I=319.9157733, J=0.0002071612588, K=0.0002077512285, L=0.0001338614675
    B  =index(A47:L47,,match($A$3,$A$1:$L$1,0))   <- as written in B47  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=818.8266637
[48] A="Total units of value generated with hypothetical donation ($100,000) (before accounting for leverage / funging)"
    B  =index(A48:L48,,match($A$3,$A$1:$L$1,0))   <- as written in B48  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3639.229616
    C  =sum(D48:L48)   <- as written in C48  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3639.229616
    D:L  =sum(D46:D47)   <- as written in D48  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0006982491493, E=2217.376978, F=0.0005017357685, G=0.0006521885127, H=0.0004656614438, I=1421.847881, J=0.0009207167057, K=0.0009233387934, L=0.0005949398558
[49] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(A49:L49,,match($A$3,$A$1:$L$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3639.229616
    C:L  =$C11/C11*C48   <- as written in C49  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3639.229616, D=6982.491493, E=4065.191127, F=5017.357685, G=6521.885127, H=4656.614438, I=3128.065339, J=9207.167057, K=9233.387934, L=5949.398558
[51] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C51:AA51,,match($A$3,$C$1:$AA$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=10.57839881
    C:L  =C49/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C51  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=10.57839881, D=20.29648785, E=11.8165704, F=14.58429837, G=18.95761167, H=13.53570118, I=9.092562475, J=26.76310518, K=26.83932321, L=17.29352562
[53] A="Leverage/Funging adjustment" [note]
[55] A="Cost per treatment breakdown:"
[56] A="HKI and other philanthropic" [note]
    B  =index(A56:L56,,match($A$3,$A$1:$L$1,0))   <- as written in B56  fmt "$"#,##0.00
        values: B=0.8336071774
    C:L  entered values: C=0.8336071774, D=0.7881913336, E=0.8613683875, F=0.8613683875, G=0.8613683875, H=1.004035814, I=0.8613683875, J=0.7280982865, K=0.8613683875, L=0.8613683875  fmt "$"#,##0.00
[57] A="Domestic government" [note]
    B  =index(A57:L57,,match($A$3,$A$1:$L$1,0))   <- as written in B57  fmt "$"#,##0.00
        values: B=0.3969190904
    C:L  entered values: C=0.3969190904, D=0.4656479283, E=0.3691578803, F=0.3691578803, G=0.3691578803, H=0.430301063, I=0.3691578803, J=0.3120421228, K=0.3691578803, L=0.3691578803  fmt "$"#,##0.00
[58] A="Total costs"
    B  =index(A58:L58,,match($A$3,$A$1:$L$1,0))   <- as written in B58  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.230526268
    C:L  =sum(C56:C57)   <- as written in C58  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.230526268, D=1.253839262, E=1.230526268, F=1.230526268, G=1.230526268, H=1.434336877, I=1.230526268, J=1.040140409, K=1.230526268, L=1.230526268
[59] A="CHECKSUM"
    C:L  =C58-C12   <- as written in C59  fmt #,##0.0
        values: C=2.750392136e-09, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[61] A="Total expenditure attributable to different actors:"
[62] A="HKI and other philanthropic" [note]
    B  =index(A62:L62,,match($A$3,$A$1:$L$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:L  =C$11   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=0.01, E=54545.45455, F=0.01, G=0.01, H=0.01, I=45454.54545, J=0.01, K=0.01, L=0.01
[63] A="Domestic government"
    B  =index(A63:L63,,match($A$3,$A$1:$L$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=47614.64407
    C:L  =C57/C56*C62   <- as written in C63  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=47614.64407, D=0.005907803201, E=23376.62338, F=0.004285714286, G=0.004285714286, H=0.004285714286, I=19480.51948, J=0.004285714286, K=0.004285714286, L=0.004285714286
[64] A="Total expenditure"
    B  =index(A64:L64,,match($A$3,$A$1:$L$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=147614.6441
    C:L  =sum(C62:C63)   <- as written in C64  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=147614.6441, D=0.0159078032, E=77922.07792, F=0.01428571429, G=0.01428571429, H=0.01428571429, I=64935.06494, J=0.01428571429, K=0.01428571429, L=0.01428571429
[66] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[67] A="Domestic government"
    B  =index(A67:L67,,match($A$3,$A$1:$L$1,0))   <- as written in B67  (pattern 1 of 3 in this row)  fmt 0
        values: B=477.5153033
    C  =100000/'Counterfactual non-philanthropi'!$D$33*'Moral weights'!$B$6   <- as written in C67  (pattern 2 of 3 in this row)  fmt 0
        values: C=477.5153033
    D:L  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in D67  (pattern 3 of 3 in this row)  fmt 0
        values: D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507
[69] A="Probability of scenarios in absence of philanthropic funding" [note]
[70] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(A70:L70,,match($A$3,$A$1:$L$1,0))   <- as written in B70  fmt 0%
        values: B=0.15
    C:L  entered values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15  fmt 0%
[71] A="3) Government financial costs would stay the same" [note]
    B  =index(A71:L71,,match($A$3,$A$1:$L$1,0))   <- as written in B71  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[72] A="4) Distributions would go unfunded" [note]
    B  =index(A72:L72,,match($A$3,$A$1:$L$1,0))   <- as written in B72  fmt 0%
        values: B=0.85
    C:L  entered values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85  fmt 0%
[74] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[75] A="1) Government costs would replace philanthropic costs"
    B  =index(A75:L75,,match($A$3,$A$1:$L$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000.07
    C  =sum(D75:L75)   <- as written in C75  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000.07
    D:L  =-D62   <- as written in D75  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.01, E=-54545.45455, F=-0.01, G=-0.01, H=-0.01, I=-45454.54545, J=-0.01, K=-0.01, L=-0.01
[76] A="3) Government financial costs would stay the same"
    B  =index(A76:L76,,match($A$3,$A$1:$L$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sum(D76:L76)   <- as written in C76  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt #,##0
[77] A="4) Distributions would go unfunded"
    B  =index(A77:L77,,match($A$3,$A$1:$L$1,0))   <- as written in B77  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=42857.17448
    C  =sum(D77:L77)   <- as written in C77  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=42857.17448
    D:L  =D63   <- as written in D77  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.005907803201, E=23376.62338, F=0.004285714286, G=0.004285714286, H=0.004285714286, I=19480.51948, J=0.004285714286, K=0.004285714286, L=0.004285714286
[79] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[80] A="1) Government costs would replace philanthropic costs"
    B  =index(A80:L80,,match($A$3,$A$1:$L$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3639.229616
    C  =sum(D80:L80)   <- as written in C80  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3639.229616
    D:L  =D75/D$11*D48   <- as written in D80  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.0006982491493, E=-2217.376978, F=-0.0005017357685, G=-0.0006521885127, H=-0.0004656614438, I=-1421.847881, J=-0.0009207167057, K=-0.0009233387934, L=-0.0005949398558
[81] A="3) Government financial costs would stay the same"
    B  =index(A81:L81,,match($A$3,$A$1:$L$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D81:L81)   <- as written in C81  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D76/D$11*D48   <- as written in D81  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[82] A="4) Distributions would go unfunded"
    B  =index(A82:L82,,match($A$3,$A$1:$L$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1559.669949
    C  =sum(D82:L82)   <- as written in C82  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1559.669949
    D:L  =D77/D$11*D48   <- as written in D82  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.000412511856, E=950.3044193, F=0.0002150296151, G=0.0002795093626, H=0.0001995691902, I=609.3633777, J=0.0003945928739, K=0.0003957166257, L=0.0002549742239
[84] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[85] A="1) Government costs would replace philanthropic costs"
    B  =index(A85:L85,,match($A$3,$A$1:$L$1,0))   <- as written in B85  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7684011
    C  =sum(D85:L85)   <- as written in C85  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7684011
    D:L  =-D75*D67/100000   <- as written in D85  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3.577681507e-05, E=195.146264, F=3.577681507e-05, G=3.577681507e-05, H=3.577681507e-05, I=162.6218867, J=3.577681507e-05, K=3.577681507e-05, L=3.577681507e-05
[86] A="3) Government financial costs would stay the same"
    B  =index(A86:L86,,match($A$3,$A$1:$L$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D86:L86)   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D76*D67/100000   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[87] A="4) Distributions would go unfunded"
    B  =index(A87:L87,,match($A$3,$A$1:$L$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-153.3293206
    C  =sum(D87:L87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-153.3293206
    D:L  =-D77*D67/100000   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-2.113623826e-05, E=-83.63411315, F=-1.533292074e-05, G=-1.533292074e-05, H=-1.533292074e-05, I=-69.69509429, J=-1.533292074e-05, K=-1.533292074e-05, L=-1.533292074e-05
[89] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[90] A="1) Government costs would replace philanthropic costs"
    B  =index(A90:L90,,match($A$3,$A$1:$L$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3281.461215
    C  =sum(D90:L90)   <- as written in C90  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3281.461215
    D:L  =D80+D85   <- as written in D90  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-0.0006624723343, E=-2022.230714, F=-0.0004659589535, G=-0.0006164116977, H=-0.0004298846287, I=-1259.225995, J=-0.0008849398906, K=-0.0008875619783, L=-0.0005591630407
[91] A="3) Government financial costs would stay the same"
    B  =index(A91:L91,,match($A$3,$A$1:$L$1,0))   <- as written in B91  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D91:L91)   <- as written in C91  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D81+D86   <- as written in D91  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[92] A="4) Distributions would go unfunded"
    B  =index(A92:L92,,match($A$3,$A$1:$L$1,0))   <- as written in B92  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1406.340628
    C  =sum(D92:L92)   <- as written in C92  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1406.340628
    D:L  =D82+D87   <- as written in D92  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0003913756177, E=866.6703061, F=0.0001996966943, G=0.0002641764419, H=0.0001842362694, I=539.6682834, J=0.0003792599531, K=0.000380383705, L=0.0002396413032
[94] A="How many units of value are created by this donation?"
[95] A="1) Government costs would replace philanthropic costs"
    B  =index(A95:L95,,match($A$3,$A$1:$L$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7684011
    C  =sum(D95:L95)   <- as written in C95  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7684011
    D:L  =D48+D90   <- as written in D95  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3.577681507e-05, E=195.146264, F=3.577681507e-05, G=3.577681507e-05, H=3.577681507e-05, I=162.6218867, J=3.577681507e-05, K=3.577681507e-05, L=3.577681507e-05
[96] A="3) Government financial costs would stay the same"
    B  =index(A96:L96,,match($A$3,$A$1:$L$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3639.229616
    C  =sum(D96:L96)   <- as written in C96  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3639.229616
    D:L  =D48+D91   <- as written in D96  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.0006982491493, E=2217.376978, F=0.0005017357685, G=0.0006521885127, H=0.0004656614438, I=1421.847881, J=0.0009207167057, K=0.0009233387934, L=0.0005949398558
[97] A="4) Distributions would go unfunded"
    B  =index(A97:L97,,match($A$3,$A$1:$L$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5045.570245
    C  =sum(D97:L97)   <- as written in C97  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5045.570245
    D:L  =D48+D92   <- as written in D97  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.001089624767, E=3084.047284, F=0.0007014324629, G=0.0009163649546, H=0.0006498977132, I=1961.516165, J=0.001299976659, K=0.001303722498, L=0.0008345811589
[98] A="Overall"
    B  =index(A98:L98,,match($A$3,$A$1:$L$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4342.399968
    C:L  =SUMPRODUCT(C95:C97,C70:C72)   <- as written in C98  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4342.399968, D=0.0009315475742, E=2650.712131, F=0.0006015841157, G=0.0007842767337, H=0.0005577795785, I=1691.682023, J=0.001110346682, K=0.001113530646, L=0.0007147605073
[100] A="Total additional expected value from leverage / funging — VAS"
    B  =index(A100:L100,,match($A$3,$A$1:$L$1,0))   <- as written in B100  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1932195618
    C:L  =C98/C48-1   <- as written in C100  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1932195618, D=0.3341191681, E=0.1954269199, F=0.1990058382, G=0.2025307382, H=0.1978221215, I=0.1897770818, J=0.2059590919, K=0.2059827377, L=0.2013996044
[102] A="Results after leverage / funging adjustment"
[104] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage/funging"
    B  =index(A104:L104,,match($A$3,$A$1:$L$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4342.399968
    C:L  =C48*(1+C$100)   <- as written in C104  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4342.399968, D=0.0009315475742, E=2650.712131, F=0.0006015841157, G=0.0007842767337, H=0.0005577795785, I=1691.682023, J=0.001110346682, K=0.001113530646, L=0.0007147605073
[105] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(A105:L105,,match($A$3,$A$1:$L$1,0))   <- as written in B105  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4342.399968
    C:L  =C104*$C11/C11   <- as written in C105  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4342.399968, D=9315.475742, E=4859.638908, F=6015.841157, G=7842.767337, H=5577.795785, I=3721.70045, J=11103.46682, K=11135.30646, L=7147.605073
[106] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(A106:L106,,match($A$3,$A$1:$L$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2302.874004
    C:L  =if(C11<>0,C11/C104*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in C106  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2302.874004, D=1073.48248, E=2057.766058, F=1662.277932, G=1275.060138, H=1792.822897, I=2686.943813, J=900.6196136, K=898.0444352, L=1399.070024
[108] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(C108:F108,,match($A$3,$C$1:$F$1,0))   <- as written in B108  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: B=12.62235239
    C  =C105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C108  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: C=12.62235239
    D  =D105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D108  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: D=27.07793348
    E  =E105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E108  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: E=14.12584636
    F  =F105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F108  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: F=17.48665889
    G  =G105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G108  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: G=22.79711076
    H  =H105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in H108  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: H=16.2133623
    I  =I105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in I108  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: I=10.81812245
    J  =J105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in J108  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: J=32.27521002
    K  =K105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in K108  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: K=32.36776048
    L  =L105/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in L108  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: L=20.77643484
[110] A="Downside adjusments — HKI" [note]
[112] A="Risk of wastage"
[113] A="Double treatment"
    B  =index(C113:Z113,,match($A$3,$C$1:$Z$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C113   <- as written in D113  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[114] A="Ineffective goods"
    B  =index(C114:Z114,,match($A$3,$C$1:$Z$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C114   <- as written in D114  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[115] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C115:Z115,,match($A$3,$C$1:$Z$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C115   <- as written in D115  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[116] A="Total adjustment for risk of wastage"
    B  =index(C116:Z116,,match($A$3,$C$1:$Z$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:L  =SUM(C113:C115)   <- as written in C116  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[118] A="Quality of monitoring and evaluation"
    B  =index(C118:Z118,,match($A$3,$C$1:$Z$1,0))   <- as written in B118  fmt 0%
        values: B=
[119] A="Misappropriation without monitoring results"
    B  =index(C119:Z119,,match($A$3,$C$1:$Z$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08
    C  entered values: C=0.08  fmt 0%
    D:L  =$C119   <- as written in D119  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08
[120] A="False monitoring results"
    B  =index(C120:Z120,,match($A$3,$C$1:$Z$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C120   <- as written in D120  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[121] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C121:Z121,,match($A$3,$C$1:$Z$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.11
    C:L  =sum(C118:C120)   <- as written in C121  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.11, D=0.11, E=0.11, F=0.11, G=0.11, H=0.11, I=0.11, J=0.11, K=0.11, L=0.11
[123] A="Confidence in funds being used for intended purpose"
[124] A="Change of priorities"
    B  =index(C124:Z124,,match($A$3,$C$1:$Z$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C124   <- as written in D124  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[125] A="Non-funding bottlenecks"
    B  =index(C125:Z125,,match($A$3,$C$1:$Z$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C125   <- as written in D125  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[126] A="Within-org fungibility"
    B  =index(C126:Z126,,match($A$3,$C$1:$Z$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C126   <- as written in D126  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[127] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C127:Z127,,match($A$3,$C$1:$Z$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08
    C:L  =sum(C124:C126)   <- as written in C127  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.08, D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08
[129] A="Total downside adjustment factor"
    B  =index(C129:Z129,,match($A$3,$C$1:$Z$1,0))   <- as written in B129  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.76
    C:L  =1-sum(C116,C121,C127)   <- as written in C129  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76
[131] A="Inclusion/exclusion — VAS"
[132] A="Included effects"
[133]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="HKI",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A133; the stored result is all the export keeps
        values: A=Mortality effects
[134] A="Development effects"
[136] A="Adjustments for excluded effects"
[137]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="HKI",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A137; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term consequences of reduced infec…
    B  =index(C137:Y137,,match($A$3,$C$1:$Y$1,0))   <- as written in B137  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A137),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A137)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C137  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:L  =$C137   <- as written in D137  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14
[138] A="Short-term anemia effects"
    B  =index(C138:Y138,,match($A$3,$C$1:$Y$1,0))   <- as written in B138  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A138),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A138)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C138  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C138   <- as written in D138  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[139] A="Vision benefits"
    B  =index(C139:Y139,,match($A$3,$C$1:$Y$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.075
    C  =iferror(if(isblank(A139),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A139)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C139  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.075
    D:L  =$C139   <- as written in D139  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.075, E=0.075, F=0.075, G=0.075, H=0.075, I=0.075, J=0.075, K=0.075, L=0.075
[140] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B  =index(C140:Y140,,match($A$3,$C$1:$Y$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.18
    C  =iferror(if(isblank(A140),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A140)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C140  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.18
    D:L  =$C140   <- as written in D140  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18, K=0.18, L=0.18
[141] A="Interaction between VAS and vaccines"
    B  =index(C141:Y141,,match($A$3,$C$1:$Y$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.015
    C  =iferror(if(isblank(A141),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A141)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C141  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.015
    D:L  =$C141   <- as written in D141  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015
[142] A="Effect on fertility"
    B  =index(C142:Y142,,match($A$3,$C$1:$Y$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A142),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A142)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C142  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:L  =$C142   <- as written in D142  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified
[143] A="Treatment costs averted from prevention"
    B  =index(C143:Y143,,match($A$3,$C$1:$Y$1,0))   <- as written in B143  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A143),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A143)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C143  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C143   <- as written in D143  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[144] A="Marginal funding goes to lower priority areas"
    B  =index(C144:Y144,,match($A$3,$C$1:$Y$1,0))   <- as written in B144  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0
    C  =iferror(if(isblank(A144),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A144)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C144  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0
    D:L  =$C144   <- as written in D144  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[145]
    B  =index(C145:Y145,,match($A$3,$C$1:$Y$1,0))   <- as written in B145  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A145),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A145)*(InclusionExclusion!A:A="HKI"),0))),"Not specified")   <- as written in C145  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:L  =$C145   <- as written in D145  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=
[146] A="Total adjustment factor for excluded effects"
    B  =index(C146:Y146,,match($A$3,$C$1:$Y$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.56
    C:L  =1+sum(C136:C145)   <- as written in C146  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.56, D=1.56, E=1.56, F=1.56, G=1.56, H=1.56, I=1.56, J=1.56, K=1.56, L=1.56
[147] A="Checksum"
    B  =index(C147:Y147,,match($A$3,$C$1:$Y$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C146=index(InclusionExclusion!$L:$L,match("HKI adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C147  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[149] A="Cost-effectiveness after all adjustments"
[150] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C150:Y150,,match($A$3,$C$1:$Y$1,0))   <- as written in B150  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5148.349402
    C:L  =C105*(C129)*C146   <- as written in C150  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5148.349402, D=11044.42804, E=5761.587889, F=7132.381276, G=9298.384954, H=6613.034683, I=4412.448054, J=13164.27026, K=13202.01934, L=8474.200575
[152] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C152:Y,,match($A$3,$C$1:$Y$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.96506099
    C:L  =C150/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C152  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=14.96506099, D=32.10359794, E=16.74760344, F=20.73218278, G=27.02825451, H=19.22256235, I=12.82596597, J=38.265489, K=38.37521683, L=24.63254114
```
