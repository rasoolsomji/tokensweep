# Bednets

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Active" | C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="PNG" | I="Togo" | J="Uganda" | K="Zambia" | L="Nigeria"
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C8   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(C7:AA7,,match($A$3,$C$1:$AA$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.001417348
    C  =sum(D7:K7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.001417348
    D:L  entered values: D=0.581832555, E=0.04425370085, F=0.06, G=0.05588176091, H=0.03914914125, I=0.04798872699, J=0.1301937658, K=0.04211769751, L=0  fmt 0%
[9] A="Geographical distribution of net coverage"
[11] A="Arbitrary donation size" [note]
    B  =index(C11:AA11,,match($A$3,$C$1:$AA$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =if($C$11*D7<>0,$C$11*D7,0.01)   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=58183.2555, E=4425.370085, F=6000, G=5588.176091, H=3914.914125, I=4798.872699, J=13019.37658, K=4211.769751, L=0.01
[12] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B  =index(C12:AA12,,match($A$3,$C$1:$AA$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=4.550283842
    C  =average.weighted(D12:AA12,D15:AA15)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=4.550283842
    D:L  entered values: D=4.765832313, E=3.830005521, F=4.511428662, G=3.45774798, H=5.313955395, I=4.86896916, J=4.316758703, K=4.389471388, L=4.59  fmt "$"#,##0.00
[13] A="Number of people covered with each net" [note]
    B  =index(C13:AA13,,match($A$3,$C$1:$AA$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1.8
    C  entered values: C=1.8  fmt #,##0.0
    D:L  =$C$13   <- as written in D13  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1.8, E=1.8, F=1.8, G=1.8, H=1.8, I=1.8, J=1.8, K=1.8, L=1.8
[14] A="Cost per person covered"
    B  =index(C14:AA14,,match($A$3,$C$1:$AA$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.527935468
    C:L  =C12/C13   <- as written in C14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.527935468, D=2.647684618, E=2.127780845, F=2.506349257, G=1.9209711, H=2.952197442, I=2.704982867, J=2.398199279, K=2.438595215, L=2.55
[15] A="Total number of people covered per hypothetical donation ($100,000)"
    B  =index(C15:AA15,,match($A$3,$C$1:$AA$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=39614.0432
    C  =sum(D15:AA15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=39614.0432
    D:L  =D11/D14   <- as written in D15  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=21975.1458, E=2079.805397, F=2393.920155, G=2909.037044, H=1326.101727, I=1774.086172, J=5428.813484, K=1727.129507, L=0.003921568627
[16] A="Of all people covered by hypothetical donation, percentage who reside in each country"
    B  =index(C16:AA16,,match($A$3,$C$1:$AA$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D16:AA16)   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D15/$C$15   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.5547312019, E=0.05250171981, F=0.0604310987, G=0.07343448962, H=0.03347554603, I=0.04478427418, J=0.1370426507, K=0.04359892016, L=9.899440478e-08
[18] A="Age distribution of net coverage"
[20] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =index(C20:AA20,,match($A$3,$C$1:$AA$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1853581713
    C  =sumproduct($D$16:$AA$16,D20:AA20)   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1853581713
    D:E,G:L  entered values: D=0.199, E=0.156, G=0.151, H=0.139, I=0.154, J=0.194, K=0.172, L=0.167136239  fmt 0%
    F  =1966233/11819986.89   <- as written in F20  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.166348154
[21] A="Percent of population ages 5-9" [note]
    B  =index(C21:AA21,,match($A$3,$C$1:$AA$1,0))   <- as written in B21  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1651790959
    C  =sumproduct($D$16:$AA$16,D21:AA21)   <- as written in C21  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1651790959
    D:E,G,I:L  entered values: D=0.171, E=0.134, G=0.168, I=0.165, J=0.166, K=0.173, L=0.15056758  fmt 0%
    F  =1799360/11819986.89   <- as written in F21  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.1522302873
    H  =H23/2   <- as written in H21  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1215
[22] A="Percent of population ages 10-14" [note]
    B  =index(C22:AA22,,match($A$3,$C$1:$AA$1,0))   <- as written in B22  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1434936053
    C  =sumproduct($D$16:$AA$16,D22:AA22)   <- as written in C22  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1434936053
    D:E,G,I:L  entered values: D=0.145, E=0.122, G=0.16, I=0.14, J=0.146, K=0.155, L=0.131052476  fmt 0%
    F  =1525578.54/11819986.89   <- as written in F22  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.1290677015
    H  =H23/2   <- as written in H22  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1215
[23] A="Percent of population ages 5-14 (used for development effects only)"
    B  =index(C23:AA23,,match($A$3,$C$1:$AA$1,0))   <- as written in B23  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3086726733
    C  =sumproduct($D$16:$K$16,D23:K23)   <- as written in C23  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3086726733
    D:G,I:K  =D21+D22   <- as written in D23  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.316, E=0.256, F=0.2812979888, G=0.328, I=0.305, J=0.312, K=0.328
    H  entered values: H=0.243  fmt 0%
    L  =sum(L21:L22)   <- as written in L23  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.281620056
[25] A="Children under 5 covered"
    B  =index(C25:AA25,,match($A$3,$C$1:$AA$1,0))   <- as written in B25  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7342.786604
    C  =sum(D25:KA25)   <- as written in C25  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7342.786604
    D:L  =D15*D20   <- as written in D25  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4373.054013, E=324.4496419, F=398.2241986, G=439.2645937, H=184.32814, I=273.2092705, J=1053.189816, K=297.0662751, L=0.0006554362314
[26] A="Children 5-14 covered"
    B  =index(C26:AA26,,match($A$3,$C$1:$AA$1,0))   <- as written in B26  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=12227.77372
    C  =sum(D26:KA26)   <- as written in C26  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=12227.77372
    D:L  =D15*D23   <- as written in D26  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6944.146071, E=532.4301816, F=673.4049249, G=954.1641505, H=322.2427196, I=541.0962824, J=1693.789807, K=566.4984781, L=0.001104392376
[27] A="Lifespan of an LLIN" [note]
    B  =index(C27:AA27,,match($A$3,$C$1:$AA$1,0))   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=2.096849673
    C  =sumproduct(D27:AA27,D16:AA16)   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=2.096849673
    D  entered values: D=1.998  fmt 0.00
    E:L  entered values: E=2.22, F=2.22, G=2.22, H=2.22, I=2.22, J=2.22, K=2.22, L=2.22
[29] A="Person-years of coverage for under 5s"
    B  =index(C29:AA29,,match($A$3,$C$1:$AA$1,0))   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15330.16827
    C  =sum(D29:AA29)   <- as written in C29  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15330.16827
    D:L  =D25*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8737.361918, E=720.278205, F=884.057721, G=975.1673979, H=409.2084708, I=606.5245805, J=2338.081391, K=659.4871308, L=0.001455068434
[30] A="Person-years of coverage for ages 5-14"
    B  =index(C30:AA30,,match($A$3,$C$1:$AA$1,0))   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=25604.05723
    C  =sum(D30:AA30)   <- as written in C30  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=25604.05723
    D:L  =D26*D27   <- as written in D30  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=13874.40385, E=1181.995003, F=1494.958933, G=2118.244414, H=715.3788375, I=1201.233747, J=3760.213371, K=1257.626621, L=0.002451751076
[31] A="Person-years of coverage for under 15s"
    B  =index(C31:AA31,,match($A$3,$C$1:$AA$1,0))   <- as written in B31  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=40934.2255
    C  =sum(D31:AA31)   <- as written in C31  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=40934.2255
    D:L  =D30+D29   <- as written in D31  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=22611.76577, E=1902.273208, F=2379.016654, G=3093.411812, H=1124.587308, I=1807.758327, J=6098.294763, K=1917.113752, L=0.003906819509
[33] A="Mortality reduction in children under 5"
[35] A="Deaths averted per protected 1-59 month-old child (summary effect from Lengeler 2004 meta-analysis)" [note]
    B  =index(C35:AA35,,match($A$3,$C$1:$AA$1,0))   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.00553
    C  =5.53/1000   <- as written in C35  (pattern 2 of 3 in this row)  fmt #,##0.00000
        values: C=0.00553
    D:L  =$C$35   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0.00000
        values: D=0.00553, E=0.00553, F=0.00553, G=0.00553, H=0.00553, I=0.00553, J=0.00553, K=0.00553, L=0.00553
[37] A="Adjustment for relative mortality in AMF distributions and Lengeler 2004"
[38] A="1-59 month-old all-cause mortality from trials included in Lengeler 2004 (per 1,000 child-years)" [note]
    B  =index(C38:AA38,,match($A$3,$C$1:$AA$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=28.5337
    C  entered values: C=28.5337  fmt 0.0
    D:L  =$C$38   <- as written in D38  (pattern 2 of 2 in this row)  fmt 0.0
        values: D=28.5337, E=28.5337, F=28.5337, G=28.5337, H=28.5337, I=28.5337, J=28.5337, K=28.5337, L=28.5337
[39] A="1-59 month-old all-cause mortality in AMF countries (per 1,000 child-years) (GBD 2017)" [note]
    B  =index(C39:AA39,,match($A$3,$C$1:$AA$1,0))   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.05763607
    C  =sumproduct($D$16:$AA$16,D39:AA39)   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.05763607
    D:L  entered values: D=14.42250493, E=6.126195011, F=15.10278259, G=9.270441726, H=6.630261621, I=8.899116062, J=8.196155613, K=9.133765349, L=16.37337257  fmt 0.0
[40] A="Mortality in AMF contexts relative to study contexts"
    B  =index(C40:AA40,,match($A$3,$C$1:$AA$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.422575273
    C:L  =C39/C38   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.422575273, D=0.505455126, E=0.2147003372, F=0.5292963263, G=0.3248944836, H=0.232365996, I=0.3118809009, J=0.2872447532, K=0.3201044852, L=0.573825777
[41] A="Portion of mortality difference attributed to ITNs" [note]
    B  =index(C41:AA41,,match($A$3,$C$1:$AA$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.25
    C  entered values: C=0.25  fmt 0%
    D:L  =$C$41   <- as written in D41  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25
[42] A="Mortality in AMF contexts relative to study contexts (effect of ITNs stripped out)" [note]
    B  =index(C42:AA42,,match($A$3,$C$1:$AA$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5669314548
    C:L  =C40+(1-C40)*C41   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5669314548, D=0.6290913445, E=0.4110252529, F=0.6469722447, G=0.4936708627, H=0.424274497, I=0.4839106757, J=0.4654335649, K=0.4900783639, L=0.6803693328
[43] A="Adjustment for relative mortality in AMF distributions and Lengeler 2004"
[44] A="Pre-existing net adjustment"
[45] A="Percent of all individuals owning nets (in absence of a distribution)" [note]
    B  =index(C45:AA45,,match($A$3,$C$1:$AA$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:L  =$C$45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2
[46] A="Proportion of "extra" nets distributed that are eventually used" [note]
    B  =index(C46:AA46,,match($A$3,$C$1:$AA$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:L  =$C$46   <- as written in D46  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[47] A="Final adjustment for pre-existing nets"
    B  =index(C47:AA47,,match($A$3,$C$1:$AA$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:L  =(1-C46*C45)   <- as written in C47  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9
[49] A="Other adjustments"
[50] A="Net use adjustment" [note]
    B  =index(C50:AA50,,match($A$3,$C$1:$AA$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:L  =$C$50   <- as written in D50  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9
[51] A="Internal validity adjustment — Nets" [note]
    B  =index(C51:AA51,,match($A$3,$C$1:$AA$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:L  =$C$51   <- as written in D51  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95
[52] A="External validity adjustment — Nets" [note]
    B  =index(C52:AA52,,match($A$3,$C$1:$AA$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:L  =$C$52   <- as written in D52  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95
[53] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in Lengeler 2004" [note]
    B  =index(C53:AA53,,match($A$3,$C$1:$AA$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.991443427
    C  =sumproduct($D$16:$AA$16,D53:AA53)   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.991443427
    D:L  entered values: D=1.145254361, E=0.8419917216, F=1.039835715, G=0.5019874189, H=0.03691025804, I=1.320531002, J=0.9741168613, K=0.4210477241, L=0.8521232218  fmt 0%
[54] A="Efficacy reduction due to insecticide resistance" [note]
    B  =index(C54:AA54,,match($A$3,$C$1:$AA$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1832796458
    C  =sumproduct(D54:AA54,D16:AA16)   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1832796458
    D:L  entered values: D=0.1308090751, E=0.2941009407, F=0.3077085962, G=0.2868105476, H=0, I=0.2726696554, J=0.2406291401, K=0.2392313622, L=0.1373614225  fmt 0%
[56] A="Adjusted deaths averted per protected child under 5"
    B  =index(C56:AA56,,match($A$3,$C$1:$AA$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.001855791714
    C:L  =C35*C42*C47*C50*C51*C52*C53*(1-C54)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.001855791714, D=0.002531559902, E=0.0009875891061, F=0.001882767441, G=0.0007144841523, H=6.33069469e-05, I=0.001878896566, J=0.001391810307, K=0.0006346098598, L=0.002021777539
[58] A="Total number of under-5 deaths averted with hypothetical donation ($100,000)"
    B  =index(C58:AA58,,match($A$3,$C$1:$AA$1,0))   <- as written in B58  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=30.02989919
    C  =sum(D58:AA58)   <- as written in C58  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=30.02989919
    D:L  =D29*D56   <- as written in D58  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=22.11915509, E=0.7113389087, F=1.664475093, G=0.6967416516, H=0.02590573893, I=1.139596951, J=3.254165779, K=0.4185170356, L=2.941824676e-06
[60] A="Comparable valuation"
[61] A="Value assigned to averting the death of an individual under 5 — AMF"
    B  =index(C61:AA61,,match($A$3,$C$1:$AA$1,0))   <- as written in B61  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZG$33,match($A61,'Moral weights'!$A$1:$A$33,0),match(B$1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C61  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$61   <- as written in D61  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[62] A="Total units of value from under-5 deaths averted with hypothetical donation ($100,000) (before accounting for leverage and funging)"
    B  =index(C62:AA62,,match($A$3,$C$1:$AA$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3002.989919
    C  =sum(D62:AA62)   <- as written in C62  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3002.989919
    D:L  =D58*D61   <- as written in D62  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2211.915509, E=71.13389087, F=166.4475093, G=69.67416516, H=2.590573893, I=113.9596951, J=325.4165779, K=41.85170356, L=0.0002941824676
[64] A="Mortality reduction in individuals 5+ years old"
[66] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[67] A="Number of malaria deaths per year (GBD 2017)" [note]
    B  =index(C67:AA67,,match($A$3,$C$1:$AA$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1735074.057
    C  =sum(D67:AA67)   <- as written in C67  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1735074.057
    D:L  entered values: D=81226.47666, E=18757.48597, F=11355.46, G=6883.872205, H=606.0861782, I=6904.311841, J=22236.76643, K=4673.107929, L=1582430.49  fmt #,##0
[68] A="Number of under-5 malaria deaths per year (GBD 2017)" [note]
    B  =index(C68:AA68,,match($A$3,$C$1:$AA$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=873031.2387
    C  =sum(D68:AA68)   <- as written in C68  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=873031.2387
    D:L  entered values: D=48656.10581, E=6005.736365, F=6745.967, G=2994.924881, H=74.53515736, I=3176.565652, J=13925.53195, K=2415.241898, L=789036.63  fmt #,##0
[69] A="Number of age 5+ malaria deaths per year"
    B  =index(C69:AA69,,match($A$3,$C$1:$AA$1,0))   <- as written in B69  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=862042.8185
    C  =sum(D69:AA69)   <- as written in C69  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=862042.8185
    D:L  =D67-D68   <- as written in D69  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=32570.37085, E=12751.74961, F=4609.493, G=3888.947324, H=531.5510208, I=3727.746189, J=8311.23448, K=2257.866031, L=793393.86
[70] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B  =index(C70:AA70,,match($A$3,$C$1:$AA$1,0))   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9874134857
    C:L  =C69/C68   <- as written in C70  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9874134857, D=0.6693994578, E=2.123261634, F=0.6832961086, G=1.298512476, H=7.131547577, I=1.173514606, J=0.5968342545, K=0.9348405362, L=1.005522215
[71] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B  =index(C71:AA71,,match($A$3,$C$1:$AA$1,0))   <- as written in B71  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C  entered values: C=0.8  fmt 0%
    D:L  =$C$71   <- as written in D71  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[73] A="Total number of age 5+ deaths averted per hypothetical donation ($100,000)"
    B  =index(C73:AA73,,match($A$3,$C$1:$AA$1,0))   <- as written in B73  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=17.77159604
    C  =sum(D73:AA73)   <- as written in C73  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=17.77159604
    D:L  =D58*D70*D71   <- as written in D73  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=11.84524034, E=1.208286891, F=0.909863483, G=0.723782182, H=0.1477984078, I=1.069866934, J=1.553758085, K=0.312997352, L=2.366456052e-06
[75] A="Comparable valuation"
[76] A="Value assigned to averting the death of an individual 5 or older"
    B  =index(C76:AA76,,match($A$3,$C$1:$AA$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZG$33,match($A76,'Moral weights'!$A$1:$A$33,0),match(B$1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C76  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$76   <- as written in D76  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[77] A="Total units of value from age 5+ deaths averted with hypothetical donation ($100,000) (before accounting for leverage and funging)"
    B  =index(C77:AA77,,match($A$3,$C$1:$AA$1,0))   <- as written in B77  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1777.159604
    C  =sum(D77:AA77)   <- as written in C77  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1777.159604
    D:L  =D76*D73   <- as written in D77  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1184.524034, E=120.8286891, F=90.9863483, G=72.3782182, H=14.77984078, I=106.9866934, J=155.3758085, K=31.2997352, L=0.0002366456052
[79] A="Overall mortality reduction"
[81] A="Total deaths averted per hypothetical donation ($100,000)"
    B  =index(C81:AA81,,match($A$3,$C$1:$AA$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=47.80149522
    C  =sum(D81:AA81)   <- as written in C81  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=47.80149522
    D:L  =D73+D58   <- as written in D81  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=33.96439542, E=1.919625799, F=2.574338576, G=1.420523834, H=0.1737041467, I=2.209463885, J=4.807923864, K=0.7315143876, L=5.308280728e-06
[83] A="Reduction in malaria prevalence resulting from net distributions"
[85] A="Relative reduction in malaria prevalence"
[86] A="Reduction in malaria incidence for children under 5 (from Lengeler 2004 meta-analysis)" [note]
    B  =index(C86:AA86,,match($A$3,$C$1:$AA$1,0))   <- as written in B86  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:L  =$C$86   <- as written in D86  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[87] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B  =index(C87:AA87,,match($A$3,$C$1:$AA$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2970847792
    C  =sumproduct($D$16:$AA$16,D87:AA87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2970847792
    D:L  =D86*D50*D51*D52*D53*(1-D54)*D47   <- as written in D87  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.36384748, E=0.217246435, F=0.2631212372, G=0.1308579095, H=0.01349116069, I=0.3510609651, J=0.2703754293, K=0.1170809287, L=0.2686788684
[89] A="Baseline malaria prevalence"
[90] A="Malaria prevalence in AMF context (Age <5) (GBD 2017)" [note]
    B  =index(C90:AA90,,match($A$3,$C$1:$AA$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2344648345
    C  =sumproduct($D$16:$AA$16,D90:AA90)   <- as written in C90  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2344648345
    D:E,G:L  entered values: D=0.253975303, E=0.152332404, G=0.160729321, H=0.070463247, I=0.37706719, J=0.233408607, K=0.135363866, L=0.135363866  fmt 0%
    F  =27538.6/100000   <- as written in F90  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.275386
[91] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2017)" [note]
    B  =index(C91:AA91,,match($A$3,$C$1:$AA$1,0))   <- as written in B91  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.259544918
    C  =sumproduct($D$16:$AA$16,D91:AA91)   <- as written in C91  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.259544918
    D:E,G:L  entered values: D=0.281138851, E=0.168657678, G=0.1779777, H=0.080555183, I=0.415704916, J=0.258285739, K=0.149969479, L=0.149969479  fmt 0%
    F  =30473.63/100000   <- as written in F91  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.3047363
[92] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2017)" [note]
    B  =index(C92:AA92,,match($A$3,$C$1:$AA$1,0))   <- as written in B92  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2415519887
    C  =sumproduct($D$16:$AA$16,D92:AA92)   <- as written in C92  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2415519887
    D:E,G:L  entered values: D=0.262442795, E=0.157419949, G=0.165978837, H=0.056906259, I=0.387410053, J=0.240755137, K=0.13982309, L=0.13982309  fmt 0%
    F  =28410.33/100000   <- as written in F92  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.2841033
[93] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2017)"
    B  =index(C93:AA93,,match($A$3,$C$1:$AA$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2511921013
    C  =sumproduct($D$16:$AA$16,D93:AA93)   <- as written in C93  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2511921013
    D:L  =(D91*(D21/(D21+D22)))+(D92*(D22/(D21+D22)))   <- as written in D93  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2725599645, E=0.1633021978, F=0.2952692793, G=0.1721245961, H=0.068730721, I=0.40271711, J=0.2500823163, K=0.1451746915, L=0.1452478359
[94] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B  =index(C94:AA94,,match($A$3,$C$1:$AA$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:L  =$C$94   <- as written in D94  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2
[95] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B  =index(C95:AA95,,match($A$3,$C$1:$AA$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2813578014
    C  =sumproduct($D$16:$AA$16,D95:AA95)   <- as written in C95  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2813578014
    D:L  =D90*(1+D94)   <- as written in D95  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3047703636, E=0.1827988848, F=0.3304632, G=0.1928751852, H=0.0845558964, I=0.452480628, J=0.2800903284, K=0.1624366392, L=0.1624366392
[96] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B  =index(C96:AA96,,match($A$3,$C$1:$AA$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3014305216
    C  =sumproduct($D$16:$AA$16,D96:AA96)   <- as written in C96  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3014305216
    D:L  =D93*(1+D94)   <- as written in D96  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3270719575, E=0.1959626373, F=0.3543231351, G=0.2065495153, H=0.0824768652, I=0.483260532, J=0.3000987795, K=0.1742096298, L=0.1742974031
[98] A="Absolute reduction in malaria prevalence"
[99] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B  =index(C99:AA99,,match($A$3,$C$1:$AA$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.08906654639
    C  =sumproduct($D$16:$K$16,D99:K99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.08906654639
    D:L  =D87*D95   <- as written in D99  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1108899288, E=0.03971240605, F=0.08695188605, G=0.02523924354, H=0.001140757186, I=0.1588482859, J=0.07572954278, K=0.01901823258, L=0.04364329241
[100] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B  =index(C100:AA100,,match($A$3,$C$1:$AA$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0955132337
    C  =sumproduct($D$16:$K$16,D100:K100)   <- as written in C100  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.0955132337
    D:L  =D87*D96   <- as written in D100  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1190043075, E=0.04257218436, F=0.09322994171, G=0.02702863779, H=0.001112708642, I=0.1696539087, J=0.08113933634, K=0.02039662525, L=0.04683002902
[102] A="Income increases — ages 14 and under"
[104] A="Prevalence reduction"
[105] A="Reduction in the number of people infected with malaria at a single point of time with hypothetical donation ($100,000) (Age<5)" [note]
    B  =index(C105:AA105,,match($A$3,$C$1:$AA$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1385.38877
    C  =sum(D105:AA105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1385.38877
    D:L  =D29*D99   <- as written in D105  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=968.8854408, E=28.60398055, F=76.87048622, G=24.61248745, H=0.4668075035, I=96.34538998, J=177.0618347, K=12.54227964, L=6.350397713e-05
[106] A="Reduction in the number of people infected with malaria at a single point of time with hypothetical donation ($100,000) (Age 5-14)" [note]
    B  =index(C106:AA106,,match($A$3,$C$1:$AA$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2445.526302
    C:L  =C30*C100   <- as written in C106  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2445.526302, D=1651.113822, E=50.32010919, F=139.3749342, G=57.25326102, H=0.7960082145, I=203.7940005, J=305.1012175, K=25.65133891, L=0.000114815574
[108] A="Increase in income from prevalence reduction"
[109] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B  =index(C109:AA109,,match($A$3,$C$1:$AA$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.023
    C  entered values: C=0.023  fmt 0.00%
    D:L  =$C$109   <- as written in D109  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.023, E=0.023, F=0.023, G=0.023, H=0.023, I=0.023, J=0.023, K=0.023, L=0.023
[110] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B  =index(C110:AA110,,match($A$3,$C$1:$AA$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  entered values: C=0.52  fmt 0%
    D:L  =$C$110   <- as written in D110  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.52, E=0.52, F=0.52, G=0.52, H=0.52, I=0.52, J=0.52, K=0.52, L=0.52
[111] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C111:AA111,,match($A$3,$C$1:$AA$1,0))   <- as written in B111  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.01182453322
    C:L  =(ln(1+C109)-ln(1))*C110   <- as written in C111  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322, I=0.01182453322, J=0.01182453322, K=0.01182453322, L=0.01182453322
[113] A="Duration of long term benefits"
[114] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B  =index(C114:AA114,,match($A$3,$C$1:$AA$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0
        values: B=10
    C  entered values: C=10  fmt 0
    D:L  =$C$114   <- as written in D114  (pattern 2 of 2 in this row)  fmt 0
        values: D=10, E=10, F=10, G=10, H=10, I=10, J=10, K=10, L=10
[115] A="Discount rate"
    B  =index(C115:AA115,,match($A$3,$C$1:$AA$1,0))   <- as written in B115  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.03995
    C  =index('User inputs'!$A$1:$AAB$24,match($A115,'User inputs'!$A$1:$A$24,0),match(B$1,'User inputs'!$A$1:$AAB$1,0))   <- as written in C115  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03995
    D:L  =$C$115   <- as written in D115  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.03995, E=0.03995, F=0.03995, G=0.03995, H=0.03995, I=0.03995, J=0.03995, K=0.03995, L=0.03995
[116] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(C116:AA116,,match($A$3,$C$1:$AA$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.007992072471
    C:L  =C111/(1+C115)^C114   <- as written in C116  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.007992072471, D=0.007992072471, E=0.007992072471, F=0.007992072471, G=0.007992072471, H=0.007992072471, I=0.007992072471, J=0.007992072471, K=0.007992072471, L=0.007992072471
[117] A="Duration of long term benefits of AMF (in years)" [note]
    B  =index(C117:AA117,,match($A$3,$C$1:$AA$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0
        values: B=40
    C  entered values: C=40  fmt 0
    D:L  =$C$117   <- as written in D117  (pattern 2 of 2 in this row)  fmt 0
        values: D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40
[118] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B  =index(C118:AA118,,match($A$3,$C$1:$AA$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1646272583
    C:L  =pv(C115,C117,-C116,,1)   <- as written in C118  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1646272583, D=0.1646272583, E=0.1646272583, F=0.1646272583, G=0.1646272583, H=0.1646272583, I=0.1646272583, J=0.1646272583, K=0.1646272583, L=0.1646272583
[119] A="Multiplier for resource sharing within households" [note]
    B  =index(C119:AA119,,match($A$3,$C$1:$AA$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2
    C  entered values: C=2  fmt #,##0
    D:L  =$C$119   <- as written in D119  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[121] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C121:AA121,,match($A$3,$C$1:$AA$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3292545165
    C:L  =C119*C118   <- as written in C121  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.3292545165, D=0.3292545165, E=0.3292545165, F=0.3292545165, G=0.3292545165, H=0.3292545165, I=0.3292545165, J=0.3292545165, K=0.3292545165, L=0.3292545165
[123] A="Total units of increase in units of annual ln(income) with hypothetical donation ($100,000) (Age<5) — Present value"
    B  =index(C123:AA123,,match($A$3,$C$1:$AA$1,0))   <- as written in B123  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=456.1455098
    C  =sum(D123:AA123)   <- as written in C123  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=456.1455098
    D:L  =D105*D121   <- as written in D123  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=319.0099074, E=9.417989787, F=25.30995478, G=8.103772655, H=0.1536984789, I=31.7221548, J=58.2984088, K=4.129602218, L=2.090897129e-05
[124] A="Total units of increase in units of annual ln(income) with hypothetical donation ($100,000) (Ages 5-14) — Present value"
    B  =index(C124:AA124,,match($A$3,$C$1:$AA$1,0))   <- as written in B124  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=801.2095231
    C  =sum(D124:AA124)   <- as written in C124  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=801.2095231
    D:L  =D106*D121   <- as written in D124  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=543.6366833, E=16.56812322, F=45.88982658, G=18.85089478, H=0.2620892998, I=67.10009511, J=100.4559539, K=8.445819191, L=3.780354632e-05
[126] A="Comparable valuation"
[127] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(C127:AA127,,match($A$3,$C$1:$AA$1,0))   <- as written in B127  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZI$33,match($A127,'Moral weights'!$A$1:$A$33,0),match(B$1,'Moral weights'!$A$1:$ZI1,0))   <- as written in C127  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:L  =$C$127   <- as written in D127  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
[128] A="Total units of value from development benefits generated per hypothetical donation ($100,000), before accounting for leverage and funging"
    B  =index(C128:AA128,,match($A$3,$C$1:$AA$1,0))   <- as written in B128  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1813.979786
    C  =sum(D128:K128)   <- as written in C128  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1813.979786
    D:L  =D127*sum(D123:D124)   <- as written in D128  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1244.535958, E=37.49003637, F=102.7195715, G=38.88736503, H=0.5998549664, I=142.5703699, J=229.0341317, K=18.1424981, L=8.470425799e-05
[130] A="Results before leverage/funging adjustment"
[132] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage/funging"
    B  =index(C132:AA132,,match($A$3,$C$1:$AA$1,0))   <- as written in B132  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6594.129308
    C:L  =sum(C62,C77,C128)   <- as written in C132  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6594.129308, D=4640.975501, E=229.4526163, F=360.1534291, G=180.9397484, H=17.97026964, I=363.5167584, J=709.8265181, K=91.29393686, L=0.0006155323308
[133] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(C133:AA133,,match($A$3,$C$1:$AA$1,0))   <- as written in B133  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6594.129308
    C  =C132   <- as written in C133  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6594.129308
    D:L  =$C11/D11*D132   <- as written in D133  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=7976.479591, E=5184.936218, F=6002.557151, G=3237.903485, H=459.0207873, I=7575.044831, J=5452.077629, K=2167.590876, L=6155.323308
[135] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C135:AA135,,match($A$3,$C$1:$AA$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19.1676088
    C:L  =C133/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C135  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=19.1676088, D=23.18578136, E=15.0714104, F=17.44804535, G=9.411836563, H=1.334267265, I=22.01890335, J=15.8479287, K=6.300685353, L=17.89210124
[137] A="Leverage/Funging adjustment" [note]
[139] A="Total additional expected value from leverage / funging — Nets"
    B:L  entered values: B=-0.1024810925, C=-0.1024810925, D=-0.1209214856, E=-0.08919172885, F=-0.09097836459, G=-0.005296299043, H=1.52337487, I=-0.1132588352, J=-0.08436200084, K=0.1454667455, L=-0.08687636971  fmt 0%
[141] A="Results after leverage/funging"
[143] A="Detailed results after leverage/funging"
[144] A="Outcomes generated from $100,000 donation"
[145] A="Total number of under-5 deaths averted with hypothetical donation ($100,000)"
    B  =index(C145:AA145,,match($A$3,$C$1:$AA$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=26.95240231
    C:L  =C58*(1+C$139)   <- as written in C145  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=26.95240231, D=19.44447399, E=0.6478933616, F=1.513043871, G=0.6930514995, H=0.06536989061, I=1.010527528, J=2.979637843, K=0.4793973467, L=2.686249628e-06
[146] A="Total number of age 5+ deaths averted per hypothetical donation ($100,000)"
    B  =index(C146:AA146,,match($A$3,$C$1:$AA$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=15.95034346
    C:L  =C73*(1+C$139)   <- as written in C146  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15.95034346, D=10.41289628, E=1.100517694, F=0.8270855914, G=0.7199488151, H=0.372950788, I=0.9486950509, J=1.422679944, K=0.3585280581, L=2.160866941e-06
[147] A="Total units of increase in units of annual ln(income) with hypothetical donation ($100,000) — Present value"
    B  =index(C147:AA147,,match($A$3,$C$1:$AA$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1128.499915
    C:L  =sum(C123,C124)*(1+C$139)   <- as written in C147  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1128.499915, D=758.3340834, E=23.66836666, F=64.72214169, G=26.81190745, H=1.049188432, I=87.62975699, J=145.361527, K=14.40472703, L=5.361178722e-05
[149] A="Units of value generated with hypothetical donation from different outcomes"
[150] A="Total units of value from under-5 deaths averted with hypothetical donation ($100,000)"
    B  =index(C150:AA150,,match($A$3,$C$1:$AA$1,0))   <- as written in B150  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2695.240231
    C:L  =C62*(1+C$139)   <- as written in C150  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2695.240231, D=1944.447399, E=64.78933616, F=151.3043871, G=69.30514995, H=6.536989061, I=101.0527528, J=297.9637843, K=47.93973467, L=0.0002686249628
[151] A="Total units of value from age 5+ deaths averted with hypothetical donation ($100,000)"
    B  =index(C151:AA151,,match($A$3,$C$1:$AA$1,0))   <- as written in B151  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1595.034346
    C:L  =C77*(1+C$139)   <- as written in C151  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1595.034346, D=1041.289628, E=110.0517694, F=82.70855914, G=71.99488151, H=37.2950788, I=94.86950509, J=142.2679944, K=35.85280581, L=0.0002160866941
[152] A="Total units of value from development benefits generated per hypothetical donation ($100,000)"
    B  =index(C152:AA152,,match($A$3,$C$1:$AA$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1628.081156
    C:L  =C128*(1+C$139)   <- as written in C152  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1628.081156, D=1094.044821, E=34.14623521, F=93.37431285, G=38.68140592, H=1.513658948, I=126.4230158, J=209.7123541, K=20.78162826, L=7.734545956e-05
[153] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage/funging"
    B  =index(C153:AA153,,match($A$3,$C$1:$AA$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5918.347188
    C  =sum(D153:K153)   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5918.347188
    D:L  =iferror(D132*(1+D139),"n/a")   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4079.781849, E=208.9873408, F=327.3872591, G=179.9814374, H=45.34572681, I=322.3452737, J=649.9441328, K=104.5741687, L=0.0005620571165
[155] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(C155:AA155,,match($A$3,$C$1:$AA$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5918.347188
    C  =C153   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5918.347188
    D:L  =D153*$C$11/D11   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=7011.95183, E=4722.482792, F=5456.454318, G=3220.75458, H=1158.281519, I=6717.104076, J=4992.129451, K=2482.903267, L=5620.571165
[157] A="CHECKSUM"
    B  =index(C157:AA157,,match($A$3,$C$1:$AA$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-0.008544420717
    C:L  =C153-sum(C150:C152)   <- as written in C157  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-0.008544420717, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[159] A="Cost per outcome"
[160] A="Cost per under-5 death averted — AMF"
    B  =index(C160:AA160,,match($A$3,$C$1:$AA$1,0))   <- as written in B160  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3710.24441
    C:L  =C$11/C145   <- as written in C160  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3710.24441, D=2992.277164, E=6830.39887, F=3965.516212, G=8063.14696, H=59888.64427, I=4748.878746, J=4369.449333, K=8785.550817, L=3722.662218
[161] A="Cost per age 5+ death averted"
    B  =index(C161:AA161,,match($A$3,$C$1:$AA$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=6269.457473
    C:L  =C$11/C146   <- as written in C161  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=6269.457473, D=5587.615006, E=4021.171227, F=7254.388255, G=7761.907477, H=10497.13327, I=5058.393311, J=9151.303942, K=11747.39231, L=4627.772219
[162] A="Cost per death averted at any age"
    B  =index(C162:AA162,,match($A$3,$C$1:$AA$1,0))   <- as written in B162  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2330.853147
    C:L  =C$11/sum(C145:C146)   <- as written in C162  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2330.853147, D=1948.706633, E=2531.081047, F=2563.960711, G=3954.83004, H=8931.62088, I=2449.375968, J=2957.391359, K=5026.425654, L=2063.082217
[163] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(C163:AA163,,match($A$3,$C$1:$AA$1,0))   <- as written in B163  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1689.660928
    C:L  =C11/C153*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C163  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1689.660928, D=1426.136437, E=2117.530214, F=1832.691968, G=3104.862464, H=8633.479714, I=1488.736796, J=2003.153183, K=4027.543132, L=1779.178611
[165] A="Contribution of each outcome to overall cost-effectiveness"
[166] A="Percent of nets' modeled benefits coming from under 5 mortality reduction"
    B  =index(C166:AA166,,match($A$3,$C$1:$AA$1,0))   <- as written in B166  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4554042109
    C:L  =C150/C$153   <- as written in C166  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4554042109, D=0.4766057283, E=0.3100156015, F=0.4621572248, G=0.3850683212, H=0.1441588772, I=0.3134922737, J=0.4584452251, K=0.4584280731, L=0.4779317883
[167] A="Percent of nets' modeled benefits coming from age 5 and over mortality reduction"
    B  =index(C167:AA167,,match($A$3,$C$1:$AA$1,0))   <- as written in B167  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2695067213
    C:L  =C151/C$153   <- as written in C167  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2695067213, D=0.2552316929, E=0.5265953861, F=0.2526321866, G=0.4000128155, H=0.8224607129, I=0.2943102096, J=0.2188926513, K=0.3428457165, L=0.3844568244
[168] A="Percent of nets' modeled benefits coming from development effects"
    B  =index(C168:AA168,,match($A$3,$C$1:$AA$1,0))   <- as written in B168  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2750905116
    C:L  =C152/C$153   <- as written in C168  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2750905116, D=0.2681625788, E=0.1633890124, F=0.2852105886, G=0.2149188632, H=0.0333804099, I=0.3921975166, J=0.3226621236, K=0.1987262104, L=0.1376113873
[170] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(C170:AA170,,match($A$3,$C$1:$AA$1,0))   <- as written in B170  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.20326647
    C:L  =C155/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C170  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.20326647, D=20.38212223, E=13.72716525, F=15.86065072, G=9.361988662, H=3.366856487, I=19.52506801, J=14.51096573, K=7.217225546, L=16.33770044
[172] A="Downside adjusments — AMF" [note]
[174] A="Risk of wastage"
[175] A="Double treatment"
    B  =index(C175:AA175,,match($A$3,$C$1:$AA$1,0))   <- as written in B175  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C175   <- as written in D175  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[176] A="Ineffective goods"
    B  =index(C176:AA176,,match($A$3,$C$1:$AA$1,0))   <- as written in B176  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:L  =$C176   <- as written in D176  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[177] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C177:AA177,,match($A$3,$C$1:$AA$1,0))   <- as written in B177  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C177   <- as written in D177  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[178] A="Total adjustment for risk of wastage"
    B  =index(C178:AA178,,match($A$3,$C$1:$AA$1,0))   <- as written in B178  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C:L  =SUM(C175:C177)   <- as written in C178  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07
[181] A="Misappropriation without monitoring results"
    B  =index(C181:AA181,,match($A$3,$C$1:$AA$1,0))   <- as written in B181  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C181   <- as written in D181  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[182] A="False monitoring results"
    B  =index(C182:AA182,,match($A$3,$C$1:$AA$1,0))   <- as written in B182  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:L  =$C182   <- as written in D182  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[183] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C183:AA183,,match($A$3,$C$1:$AA$1,0))   <- as written in B183  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.13
    C:L  =sum(C180:C182)   <- as written in C183  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.13, D=0.13, E=0.13, F=0.13, G=0.13, H=0.13, I=0.13, J=0.13, K=0.13, L=0.13
[185] A="Confidence in funds being used for intended purpose"
[186] A="Change of priorities"
    B  =index(C186:AA186,,match($A$3,$C$1:$AA$1,0))   <- as written in B186  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C186   <- as written in D186  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[187] A="Non-funding bottlenecks"
    B  =index(C187:AA187,,match($A$3,$C$1:$AA$1,0))   <- as written in B187  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C187   <- as written in D187  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[188] A="Within-org fungibility"
    B  =index(C188:AA188,,match($A$3,$C$1:$AA$1,0))   <- as written in B188  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C188   <- as written in D188  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[189] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C189:AA189,,match($A$3,$C$1:$AA$1,0))   <- as written in B189  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =sum(C186:C188)   <- as written in C189  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[191] A="Total downside adjustment factor"
    B  =index(C191:AA191,,match($A$3,$C$1:$AA$1,0))   <- as written in B191  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C:L  =1-sum(C178,C183,C189)   <- as written in C191  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[193] A="Inclusion/exclusion — AMF"
[194] A="Included effects"
[195]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="AMF",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A195; the stored result is all the export keeps
        values: A=Malaria child mortality
[196] A="Malaria adult mortality"
[197] A="Developmental effects"
[199] A="Adjustments for excluded effects"
[200]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="AMF",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A200; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C200:AA200,,match($A$3,$C$1:$AA$1,0))   <- as written in B200  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A200),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A200)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C200  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C200   <- as written in D200  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[201] A="Short-term anemia effects"
    B  =index(C201:AA201,,match($A$3,$C$1:$AA$1,0))   <- as written in B201  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A201),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A201)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C201  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C201   <- as written in D201  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[202] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B  =index(C202:AA202,,match($A$3,$C$1:$AA$1,0))   <- as written in B202  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =iferror(if(isblank(A202),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A202)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C202  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:L  =$C202   <- as written in D202  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[203] A="Prevention of stillbirths"
    B  =index(C203:AA203,,match($A$3,$C$1:$AA$1,0))   <- as written in B203  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A203),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A203)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C203  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C203   <- as written in D203  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[204] A="Investment of income increases"
    B  =index(C204:AA204,,match($A$3,$C$1:$AA$1,0))   <- as written in B204  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.025
    C  =iferror(if(isblank(A204),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A204)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C204  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.025
    D:L  =$C204   <- as written in D204  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.025, E=0.025, F=0.025, G=0.025, H=0.025, I=0.025, J=0.025, K=0.025, L=0.025
[205] A="Rebound effects / decreased immunity development"
    B  =index(C205:AA205,,match($A$3,$C$1:$AA$1,0))   <- as written in B205  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A205),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A205)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C205  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:L  =$C205   <- as written in D205  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04
[206] A="Effect on fertility"
    B  =index(C206:AA206,,match($A$3,$C$1:$AA$1,0))   <- as written in B206  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A206),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A206)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C206  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:L  =$C206   <- as written in D206  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified
[207] A="Treatment costs averted from prevention"
    B  =index(C207:AA207,,match($A$3,$C$1:$AA$1,0))   <- as written in B207  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A207),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A207)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C207  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C207   <- as written in D207  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[208] A="Subnational adjustments"
    B  =index(C208:AA208,,match($A$3,$C$1:$AA$1,0))   <- as written in B208  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.024
    C  =iferror(if(isblank(A208),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A208)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C208  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.024
    D:L  =$C208   <- as written in D208  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.024, E=0.024, F=0.024, G=0.024, H=0.024, I=0.024, J=0.024, K=0.024, L=0.024
[209] A="Marginal funding goes to lower priority areas"
    B  =index(C209:AA209,,match($A$3,$C$1:$AA$1,0))   <- as written in B209  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.15
    C  =iferror(if(isblank(A209),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A209)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C209  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.15
    D:L  =$C209   <- as written in D209  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.15, E=-0.15, F=-0.15, G=-0.15, H=-0.15, I=-0.15, J=-0.15, K=-0.15, L=-0.15
[210] A="Mosquito insecticide resistance in trials underlying our estimates"
    B  =index(C210:AA210,,match($A$3,$C$1:$AA$1,0))   <- as written in B210  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.05
    C  =iferror(if(isblank(A210),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A210)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C210  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.05
    D:L  =$C210   <- as written in D210  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[211] A="Differences in net types"
    B  =index(C211:AA211,,match($A$3,$C$1:$AA$1,0))   <- as written in B211  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =iferror(if(isblank(A211),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A211)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C211  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:L  =$C211   <- as written in D211  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[212] A="Differences in mosquito species"
    B  =index(C212:AA212,,match($A$3,$C$1:$AA$1,0))   <- as written in B212  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.02
    C  =iferror(if(isblank(A212),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A212)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C212  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.02
    D:L  =$C212   <- as written in D212  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02, I=-0.02, J=-0.02, K=-0.02, L=-0.02
[213]
    D:L  =$C213   <- as written in D213  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=
[214] A="Total adjustment factor for excluded effects"
    B  =index(C214:AA214,,match($A$3,$C$1:$AA$1,0))   <- as written in B214  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.259
    C:L  =1+sum(C198:C212)   <- as written in C214  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.259, D=1.259, E=1.259, F=1.259, G=1.259, H=1.259, I=1.259, J=1.259, K=1.259, L=1.259
[215] A="Checksum"
    B  =index(C215:AA215,,match($A$3,$C$1:$AA$1,0))   <- as written in B215  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C214=index(InclusionExclusion!$L:$L,match("AMF adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C215  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[218] A="Cost-effectiveness after all adjustments"
[219] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C219:AA219,,match($A$3,$C$1:$AA$1,0))   <- as written in B219  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5960.959288
    C:L  =C155*C214*C191   <- as written in C219  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5960.959288, D=7062.437883, E=4756.484668, F=5495.740789, G=3243.944013, H=1166.621146, I=6765.467226, J=5028.072783, K=2500.78017, L=5661.039277
[221] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C221:AA221,,match($A$3,$C$1:$AA$1,0))   <- as written in B221  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.32712999
    C:L  =C219/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C221  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.32712999, D=20.52887351, E=13.82600084, F=15.97484741, G=9.42939498, H=3.391097854, I=19.6656485, J=14.61544468, K=7.26918957, L=16.45533188
```
