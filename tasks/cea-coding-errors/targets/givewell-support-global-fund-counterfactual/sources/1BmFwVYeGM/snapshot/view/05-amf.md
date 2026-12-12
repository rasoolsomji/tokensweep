# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="Active" | C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="PNG" | I="Togo" | J="Uganda" | K="Zambia" | L="Nigeria"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C9   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(C7:AA7,,match($A$3,$C$1:$AA$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:K7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:L  entered values: D=0.679134344, E=0, F=0.06920152828, G=0.06228137545, H=0, I=0.04525431387, J=0.1441284384, K=0, L=0  fmt 0%
[8] A="Percentage of total costs covered by AMF" [note]
    B  =index(C8:AA8,,match($A$3,$C$1:$AA$1,0))   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4753973963
    C  =sumproduct(D8:K8,D7:K7)/sum(D7:K7)   <- as written in C8  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.4753973963
    D:K  entered values: D=0.4332936876, E=0.6167420386, F=0.52318548, G=0.7243021101, H=0.4022819609, I=0.4937973342, J=0.5375104793, K=0.5129530006  fmt 0%
    L  =C8   <- as written in L8  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.4753973963
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(C9:AA9,,match($A$3,$C$1:$AA$1,0))   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02279724065
    C  =sumproduct(D9:K9,D7:K7)/sum(D7:K7)   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02279724065
    D:K  entered values: D=0.03260762667, E=0, F=0, G=0.01047313906, H=0, I=0, J=0, K=0  fmt 0%
    L  =C9   <- as written in L9  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.02279724065
[11] A="Number of people covered"
[13] A="Donation to AMF (arbitrary size)" [note]
    B  =index(C13:AA13,,match($A$3,$C$1:$AA$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =if($C$13*D7<>0,$C$13*D7,0.01)   <- as written in D13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=67913.4344, E=0.01, F=6920.152828, G=6228.137545, H=0.01, I=4525.431387, J=14412.84384, K=0.01, L=0.01
[14] A="Total spending by all contributors" [note]
    B  =index(C14:AA14,,match($A$3,$C$1:$AA$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=214542.1249
    C  =sum(D14:L14)   <- as written in C14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=214542.1249
    D:L  =D13/D8   <- as written in D14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=156737.6501, E=0.01621423444, F=13226.95888, G=8598.81182, H=0.02485818648, I=9164.552082, J=26814.07041, K=0.01949496345, L=0.02103503317
[15] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B  =index(C15:AA15,,match($A$3,$C$1:$AA$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=4.952562934
    C  =average.weighted(D15:K15,D18:K18)   <- Google-only formula recovered from the export wrapper, as in C15; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=4.952562934
    D:K  entered values: D=5.246286842, E=3.815903665, F=4.497279902, G=3.628789842, H=5.295948713, I=4.858036491, J=4.292797675, K=4.376388313  fmt "$"#,##0.00
    L  =C15   <- as written in L15  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: L=4.952562934
[16] A="Number of people covered with each net" [note]
    B  =index(C16:AA16,,match($A$3,$C$1:$AA$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1.8
    C  entered values: C=1.8  fmt #,##0.0
    D:L  =$C$16   <- as written in D16  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1.8, E=1.8, F=1.8, G=1.8, H=1.8, I=1.8, J=1.8, K=1.8, L=1.8
[17] A="Cost per person covered"
    B  =index(C17:AA17,,match($A$3,$C$1:$AA$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.751423852
    C:L  =C15/C16   <- as written in C17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.751423852, D=2.914603801, E=2.11994648, F=2.498488834, G=2.015994357, H=2.942193729, I=2.698909161, J=2.384887597, K=2.431326841, L=2.751423852
[18] A="Total number of people covered"
    B  =index(C18:AA18,,match($A$3,$C$1:$AA$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=77974.94549
    C  =sum(D18:AA18)   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=77974.94549
    D:L  =D14/D17   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=53776.65741, E=0.007648416876, F=5293.983585, G=4265.295581, H=0.008448861212, I=3395.65044, J=11243.32671, K=0.008018240545, L=0.007645144586
[19] A="Of all people covered, percentage who reside in each country"
    B  =index(C19:AA19,,match($A$3,$C$1:$AA$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D19:AA19)   <- as written in C19  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D18/$C$18   <- as written in D19  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.6896658546, E=9.808813368e-08, F=0.06789339257, G=0.05470084723, H=1.083535379e-07, I=0.04354796812, J=0.1441915302, K=1.028309862e-07, L=9.804616776e-08
[21] A="Age distribution of net coverage"
[23] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =index(C23:AA23,,match($A$3,$C$1:$AA$1,0))   <- as written in B23  (pattern 1 of 11 in this row)  fmt 0%
        values: B=0.1641217134
    C  =sumproduct($D$19:$AA$19,D23:AA23)   <- as written in C23  (pattern 2 of 11 in this row)  fmt 0%
        values: C=0.1641217134
    D  =13169078.7169635/80884670.6650421   <- as written in D23  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.162813035
    E  =4058081.82980292/30205291.7137156   <- as written in E23  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.1343500294
    F  =1966232.67393298/11819986.8900984   <- as written in F23  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.1663481265
    G  =2739914.30172645/17191216.5620286   <- as written in G23  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.1593787323
    H  =1355537.16926344/9227550.75112999   <- as written in H23  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.1469010798
    I  =1069541.2576137/7516030.25407419   <- as written in I23  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.1423013508
    J  =6945095.66448517/39078381.5066312   <- as written in J23  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.1777221931
    K  =2867716.47383173/17364087.958707   <- as written in K23  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.1651521508
    L  =34444764.2490883/206087946.779778   <- as written in L23  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.1671362386
[24] A="Percent of population ages 5-9" [note]
    B  =index(C24:AA24,,match($A$3,$C$1:$AA$1,0))   <- as written in B24  (pattern 1 of 11 in this row)  fmt 0%
        values: B=0.1471402396
    C  =sumproduct($D$19:$AA$19,D24:AA24)   <- as written in C24  (pattern 2 of 11 in this row)  fmt 0%
        values: C=0.1471402396
    D  =11788276.4270344/80884670.6650421   <- as written in D24  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.1457417868
    E  =3606558.82530622/30205291.7137156   <- as written in E24  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.1194015558
    F  =1799360.0276805/11819986.8900984   <- as written in F24  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.1522302896
    G  =2440595.27822667/17191216.5620286   <- as written in G24  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.1419675722
    H  =1109850.77401845/9227550.75112999   <- as written in H24  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.1202757702
    I  =1038855.74134748/7516030.25407419   <- as written in I24  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.1382186748
    J  =6099710.8202998/39078381.5066312   <- as written in J24  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.1560891364
    K  =2529386.21514163/17364087.958707   <- as written in K24  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.1456676689
    L  =31030163.3993159/206087946.779778   <- as written in L24  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.1505675799
[25] A="Percent of population ages 10-14" [note]
    B  =index(C25:AA25,,match($A$3,$C$1:$AA$1,0))   <- as written in B25  (pattern 1 of 11 in this row)  fmt 0%
        values: B=0.1282772065
    C  =sumproduct($D$19:$AA$19,D25:AA25)   <- as written in C25  (pattern 2 of 11 in this row)  fmt 0%
        values: C=0.1282772065
    D  =10208254.8004927/80884670.6650421   <- as written in D25  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.1262075337
    E  =3429482.52615773/30205291.7137156   <- as written in E25  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.1135391295
    F  =1525578.53981579/11819986.8900984   <- as written in F25  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.1290677015
    G  =2245086.78639475/17191216.5620286   <- as written in G25  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.1305949918
    H  =975938.943689575/9227550.75112999   <- as written in H25  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.1057635953
    I  =916402.78300582/7516030.25407419   <- as written in I25  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.1219264362
    J  =5425758.9755405/39078381.5066312   <- as written in J25  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.1388429809
    K  =2225736.89520155/17364087.958707   <- as written in K25  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.1281804665
    L  =27008335.6410215/206087946.779778   <- as written in L25  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.1310524757
[26] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =index(C26:AA26,,match($A$3,$C$1:$AA$1,0))   <- as written in B26  (pattern 1 of 11 in this row)  fmt 0%
        values: B=0.2754174184
    C  =sumproduct($D$19:$K$19,D26:K26)   <- as written in C26  (pattern 2 of 11 in this row)  fmt 0%
        values: C=0.2754174184
    D  =21996531.2275271/80884670.6650421   <- as written in D26  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.2719493205
    E  =7036041.35146395/30205291.7137156   <- as written in E26  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.2329406853
    F  =3324938.56749629/11819986.8900984   <- as written in F26  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.2812979911
    G  =4685682.06462142/17191216.5620286   <- as written in G26  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.272562564
    H  =2085789.71770802/9227550.75112999   <- as written in H26  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.2260393656
    I  =1955258.5243533/7516030.25407419   <- as written in I26  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.260145111
    J  =11525469.7958403/39078381.5066312   <- as written in J26  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.2949321172
    K  =4755123.11034317/17364087.958707   <- as written in K26  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.2738481354
    L  =58038499.0403373/206087946.779778   <- as written in L26  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.2816200556
[28] A="Children under 5 covered"
    B  =index(C28:AA28,,match($A$3,$C$1:$AA$1,0))   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=12797.38165
    C  =sum(D28:KA28)   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=12797.38165
    D:L  =D18*D23   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8755.540806, E=0.001027565032, F=880.6442508, G=679.7974024, H=0.001241146835, I=483.2056444, J=1998.18868, K=0.001324229672, L=0.00127778071
[29] A="Children 5-14 covered"
    B  =index(C29:AA29,,match($A$3,$C$1:$AA$1,0))   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21475.66034
    C  =sum(D29:KA29)   <- as written in C29  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=21475.66034
    D:L  =D18*D26   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=14624.52544, E=0.001781627469, F=1489.186947, G=1162.5599, H=0.001909775228, I=883.3618604, J=3316.01815, K=0.002195780222, L=0.002153026044
[30] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =index(C30:AA30,,match($A$3,$C$1:$AA$1,0))   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.964480505
    C  =sumproduct(D30:AA30,D19:AA19)   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=1.964480505
    D  =2.11-(2.11*0.1)   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.899
    E:L  entered values: E=2.11, F=2.11, G=2.11, H=2.11, I=2.11, J=2.11, K=2.11, L=2.11
[32] A="Person-years of coverage for under 5s"
    B  =index(C32:AA32,,match($A$3,$C$1:$AA$1,0))   <- as written in B32  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=25155.05618
    C  =sum(D32:AA32)   <- as written in C32  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=25155.05618
    D:L  =D28*D30   <- as written in D32  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=16626.77199, E=0.002168162218, F=1858.159369, G=1434.372519, H=0.002618819822, I=1019.56391, J=4216.178115, K=0.002794124608, L=0.002696117298
[33] A="Person-years of coverage for ages 5-14"
    B  =index(C33:AA33,,match($A$3,$C$1:$AA$1,0))   <- as written in B33  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=42227.86845
    C  =sum(D33:AA33)   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=42227.86845
    D:L  =D29*D30   <- as written in D33  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=27771.97382, E=0.003759233959, F=3142.184459, G=2453.001388, H=0.004029625732, I=1863.893526, J=6996.798297, K=0.004633096269, L=0.004542884953
[34] A="Person-years of coverage for under 15s"
    B  =index(C34:AA34,,match($A$3,$C$1:$AA$1,0))   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=67382.92463
    C  =sum(D34:AA34)   <- as written in C34  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=67382.92463
    D:L  =D33+D32   <- as written in D34  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=44398.74581, E=0.005927396177, F=5000.343828, G=3887.373907, H=0.006648445554, I=2883.457435, J=11212.97641, K=0.007427220877, L=0.00723900225
[36] A="Mortality reduction in children under 5"
[38] A="Relative risk of death averted per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B  =index(C38:AA38,,match($A$3,$C$1:$AA$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.17
    C  entered values: C=0.17  fmt #,##0.00
    D:L  =$C$38   <- as written in D38  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.17, E=0.17, F=0.17, G=0.17, H=0.17, I=0.17, J=0.17, K=0.17, L=0.17
[40] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[41] A="Baseline 1-59 month-old all-cause mortality in AMF countries before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B  =index(C41:AA41,,match($A$3,$C$1:$AA$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=23.68872325
    C  =sumproduct($D$19:$AA$19,D41:AA41)   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=23.68872325
    D:L  entered values: D=25, E=12.1, F=25.6, G=21.2, H=9.2, I=17.6, J=19.3, K=20.8, L=30.4  fmt 0.0
[42] A="1-59 month-old all-cause mortality in AMF countries (per 1,000 child-years, GBD 2017)" [note]
    B  =index(C42:AA42,,match($A$3,$C$1:$AA$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.03769809
    C  =sumproduct($D$19:$AA$19,D42:AA42)   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.03769809
    D:L  entered values: D=13.3, E=5.7, F=14.1, G=8.5, H=6, I=8.3, J=7.5, K=8.3, L=15.4  fmt 0.0
[43] A="Mortality in AMF contexts today relative to pre-nets baseline"
    B  =index(C43:AA43,,match($A$3,$C$1:$AA$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.50816154
    C:L  =C42/C41   <- as written in C43  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.50816154, D=0.532, E=0.4710743802, F=0.55078125, G=0.4009433962, H=0.652173913, I=0.4715909091, J=0.3886010363, K=0.3990384615, L=0.5065789474
[44] A="Portion of mortality difference attributed to nets" [note]
    B  =index(C44:AA44,,match($A$3,$C$1:$AA$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.25
    C  entered values: C=0.25  fmt 0%
    D:L  =$C$44   <- as written in D44  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25
[45] A="Counterfactual mortality in AMF contexts with no bednet distribution (per 1,000 child-years)" [note]
    B  =index(C45:AA45,,match($A$3,$C$1:$AA$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.95045438
    C:L  =C42+C41*(1-C43)*C44   <- as written in C45  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=14.95045438, D=16.225, E=7.3, F=16.975, G=11.675, H=6.8, I=10.625, J=10.45, K=11.425, L=19.15
[47] A="Pre-existing net adjustment"
[48] A="Percent of all individuals owning nets (in absence of a distribution)" [note]
    B  =index(C48:AA48,,match($A$3,$C$1:$AA$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:L  =$C$48   <- as written in D48  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2
[49] A="Proportion of "extra" nets distributed that are eventually used" [note]
    B  =index(C49:AA49,,match($A$3,$C$1:$AA$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:L  =$C$49   <- as written in D49  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[50] A="Final adjustment for pre-existing nets"
    B  =index(C50:AA50,,match($A$3,$C$1:$AA$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:L  =(1-C49*C48)   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9
[52] A="Other adjustments"
[53] A="Net use adjustment" [note]
    B  =index(C53:AA53,,match($A$3,$C$1:$AA$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:L  =$C$53   <- as written in D53  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9
[54] A="Internal validity adjustment — Nets" [note]
    B  =index(C54:AA54,,match($A$3,$C$1:$AA$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:L  =$C$54   <- as written in D54  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95
[55] A="External validity adjustment — Nets" [note]
    B  =index(C55:AA55,,match($A$3,$C$1:$AA$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:L  =$C$55   <- as written in D55  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95
[56] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Pryce et al. 2018 meta-analysis" [note]
    B  =index(C56:AA56,,match($A$3,$C$1:$AA$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.275478612
    C  =sumproduct($D$19:$AA$19,D56:AA56)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.275478612
    D:L  entered values: D=1.32, E=1.22, F=1.17, G=0.63, H=0.1, I=1.63, J=1.25, K=0.53, L=0.97  fmt 0%
[57] A="Efficacy reduction due to insecticide resistance" [note]
    B  =index(C57:AA57,,match($A$3,$C$1:$AA$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1680069607
    C  =sumproduct(D57:AA57,D19:AA19)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1680069607
    D:L  entered values: D=0.1308090751, E=0.2941009407, F=0.3077085962, G=0.1888465676, H=0, I=0.2726696554, J=0.2406291401, K=0.2392313622, L=0.1373614225  fmt 0%
[59] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B  =index(C59:AA59,,match($A$3,$C$1:$AA$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.971643613
    C:L  =C38*C45*C50*C53*C54*C55*C56*(1-C57)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1.971643613, D=2.313422583, E=0.7812795283, F=1.708699666, G=0.7414495395, H=0.08450649, I=1.565414675, J=1.232711313, K=0.5724872646, L=1.991363485
[61] A="Total number of under-5 deaths averted"
    B  =index(C61:AA61,,match($A$3,$C$1:$AA$1,0))   <- as written in B61  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=49.4966806
    C  =sum(D61:AA61)   <- as written in C61  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=49.4966806
    D:L  =(D32/1000)*D59   <- as written in D61  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=38.46474981, E=1.693940755e-06, F=3.175036293, G=1.063514844, H=2.213072711e-07, I=1.596040307, J=5.197330461, K=1.599600754e-06, L=5.368949539e-06
[63] A="Comparable valuation"
[64] A="Value assigned to averting the death of an individual under 5"
    B  =index(C64:AA64,,match($A$3,$C$1:$AA$1,0))   <- as written in B64  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZU$28,match($A64,'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C64  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$64   <- as written in D64  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[65] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B  =index(C65:AA65,,match($A$3,$C$1:$AA$1,0))   <- as written in B65  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4949.66806
    C  =sum(D65:AA65)   <- as written in C65  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4949.66806
    D:L  =D61*D64   <- as written in D65  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3846.474981, E=0.0001693940755, F=317.5036293, G=106.3514844, H=2.213072711e-05, I=159.6040307, J=519.7330461, K=0.0001599600754, L=0.0005368949539
[67] A="Mortality reduction in individuals 5+ years old"
[69] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[70] A="Number of malaria deaths per year (GBD 2017)" [note]
    B  =index(C70:AA70,,match($A$3,$C$1:$AA$1,0))   <- as written in B70  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=304883.8772
    C  =sum(D70:AA70)   <- as written in C70  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=304883.8772
    D:L  entered values: D=81226.47666, E=18757.48597, F=11355.46, G=6883.872205, H=606.0861782, I=6904.311841, J=22236.76643, K=4673.107929, L=152240.31  fmt #,##0
[71] A="Number of under-5 malaria deaths per year (GBD 2017)" [note]
    B  =index(C71:AA71,,match($A$3,$C$1:$AA$1,0))   <- as written in B71  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=188080.0887
    C  =sum(D71:AA71)   <- as written in C71  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=188080.0887
    D:L  entered values: D=48656.10581, E=6005.736365, F=6745.967, G=2994.924881, H=74.53515736, I=3176.565652, J=13925.53195, K=2415.241898, L=104085.48  fmt #,##0
[72] A="Number of age 5+ malaria deaths per year"
    B  =index(C72:AA72,,match($A$3,$C$1:$AA$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=116803.7885
    C  =sum(D72:AA72)   <- as written in C72  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=116803.7885
    D:L  =D70-D71   <- as written in D72  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=32570.37085, E=12751.74961, F=4609.493, G=3888.947324, H=531.5510208, I=3727.746189, J=8311.23448, K=2257.866031, L=48154.83
[73] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B  =index(C73:AA73,,match($A$3,$C$1:$AA$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6210321853
    C:L  =C72/C71   <- as written in C73  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6210321853, D=0.6693994578, E=2.123261634, F=0.6832961086, G=1.298512476, H=7.131547577, I=1.173514606, J=0.5968342545, K=0.9348405362, L=0.4626469513
[74] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B  =index(C74:AA74,,match($A$3,$C$1:$AA$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C  entered values: C=0.8  fmt 0%
    D:L  =$C$74   <- as written in D74  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[76] A="Total number of age 5+ deaths averted"
    B  =index(C76:AA76,,match($A$3,$C$1:$AA$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=27.41895242
    C  =sum(D76:AA76)   <- as written in C76  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=27.41895242
    D:L  =D61*D73*D74   <- as written in D76  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20.59862613, E=2.877343532e-06, F=1.735591955, G=1.104789835, H=1.262610666e-06, I=1.498381289, J=2.481555881, K=1.196297301e-06, L=1.987142509e-06
[78] A="Comparable valuation"
[79] A="Value assigned to averting the death of an individual 5 or older"
    B  =index(C79:AA79,,match($A$3,$C$1:$AA$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=100
    C  =index('Moral weights'!$A$1:$ZU$28,match($A79,'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C79  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=100
    D:L  =$C$79   <- as written in D79  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=100, E=100, F=100, G=100, H=100, I=100, J=100, K=100, L=100
[80] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B  =index(C80:AA80,,match($A$3,$C$1:$AA$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2741.895242
    C  =sum(D80:AA80)   <- as written in C80  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2741.895242
    D:L  =D79*D76   <- as written in D80  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2059.862613, E=0.0002877343532, F=173.5591955, G=110.4789835, H=0.0001262610666, I=149.8381289, J=248.1555881, K=0.0001196297301, L=0.0001987142509
[82] A="Overall mortality reduction"
[84] A="Total deaths averted"
    B  =index(C84:AA84,,match($A$3,$C$1:$AA$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=76.91563302
    C  =sum(D84:AA84)   <- as written in C84  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=76.91563302
    D:L  =D76+D61   <- as written in D84  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=59.06337594, E=4.571284287e-06, F=4.910628249, G=2.168304678, H=1.483917938e-06, I=3.094421596, J=7.678886342, K=2.795898055e-06, L=7.356092048e-06
[86] A="Reduction in malaria prevalence (used for estimating income increases)"
[88] A="Relative reduction in malaria prevalence"
[89] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B  =index(C89:AA89,,match($A$3,$C$1:$AA$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.45
    C  entered values: C=0.45  fmt 0%
    D:L  =$C$89   <- as written in D89  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.45, E=0.45, F=0.45, G=0.45, H=0.45, I=0.45, J=0.45, K=0.45, L=0.45
[90] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B  =index(C90:AA90,,match($A$3,$C$1:$AA$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3495932612
    C  =sumproduct($D$19:$AA$19,D90:AA90)   <- as written in C90  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3495932612
    D:L  =D89*D53*D54*D55*D56*(1-D57)*D50   <- as written in D90  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3774277757, E=0.283300393, F=0.2664523433, G=0.1681079697, H=0.032896125, I=0.3899995039, J=0.3122544841, K=0.1326396031, L=0.2752614248
[92] A="Baseline malaria prevalence"
[93] A="Malaria prevalence in AMF context (Age <5) (GBD 2017)" [note]
    B  =index(C93:AA93,,match($A$3,$C$1:$AA$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2527231215
    C  =sumproduct($D$19:$AA$19,D93:AA93)   <- as written in C93  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2527231215
    D:E,G:L  entered values: D=0.253975303, E=0.152332404, G=0.160729321, H=0.070463247, I=0.37706719, J=0.233408607, K=0.135363866, L=0.1689  fmt 0%
    F  =27538.6/100000   <- as written in F93  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.275386
[94] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2017)" [note]
    B  =index(C94:AA94,,match($A$3,$C$1:$AA$1,0))   <- as written in B94  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2796627569
    C  =sumproduct($D$19:$AA$19,D94:AA94)   <- as written in C94  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2796627569
    D:E,G:L  entered values: D=0.281138851, E=0.168657678, G=0.1779777, H=0.080555183, I=0.415704916, J=0.258285739, K=0.149969479, L=0.1808  fmt 0%
    F  =30473.63/100000   <- as written in F94  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.3047363
[95] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2017)" [note]
    B  =index(C95:AA95,,match($A$3,$C$1:$AA$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.260951579
    C  =sumproduct($D$19:$AA$19,D95:AA95)   <- as written in C95  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.260951579
    D:E,G:L  entered values: D=0.262442795, E=0.157419949, G=0.165978837, H=0.056906259, I=0.387410053, J=0.240755137, K=0.13982309, L=0.1672  fmt 0%
    F  =28410.33/100000   <- as written in F95  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.2841033
[96] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2017)"
    B  =index(C96:AA96,,match($A$3,$C$1:$AA$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2709541172
    C  =sumproduct($D$19:$AA$19,D96:AA96)   <- as written in C96  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2709541172
    D:L  =(D94*(D24/(D24+D25)))+(D95*(D25/(D24+D25)))   <- as written in D96  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2724622964, E=0.1631802237, F=0.2952692794, G=0.1722285927, H=0.06948987488, I=0.4024435028, J=0.250032989, K=0.145220245, L=0.1744712119
[97] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B  =index(C97:AA97,,match($A$3,$C$1:$AA$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:L  =$C$97   <- as written in D97  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2
[98] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B  =index(C98:AA98,,match($A$3,$C$1:$AA$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3032677457
    C  =sumproduct($D$19:$AA$19,D98:AA98)   <- as written in C98  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3032677457
    D:L  =D93*(1+D97)   <- as written in D98  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3047703636, E=0.1827988848, F=0.3304632, G=0.1928751852, H=0.0845558964, I=0.452480628, J=0.2800903284, K=0.1624366392, L=0.20268
[99] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B  =index(C99:AA99,,match($A$3,$C$1:$AA$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3251449407
    C  =sumproduct($D$19:$AA$19,D99:AA99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3251449407
    D:L  =D96*(1+D97)   <- as written in D99  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3269547557, E=0.1958162684, F=0.3543231352, G=0.2066743113, H=0.08338784985, I=0.4829322034, J=0.3000395868, K=0.174264294, L=0.2093654542
[101] A="Absolute reduction in malaria prevalence"
[102] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B  =index(C102:AA102,,match($A$3,$C$1:$AA$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1073789545
    C  =sumproduct($D$19:$K$19,D102:K102)   <- as written in C102  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1073789545
    D:L  =D90*D98   <- as written in D102  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1150288004, E=0.05178699591, F=0.08805269402, G=0.03242385578, H=0.002781561337, I=0.1764672204, J=0.08745946099, K=0.02154553135, L=0.05578998558
[103] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B  =index(C103:AA103,,match($A$3,$C$1:$AA$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1151274422
    C  =sumproduct($D$19:$K$19,D103:K103)   <- as written in C103  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1151274422
    D:L  =D90*D99   <- as written in D103  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1234018062, E=0.0554748258, F=0.09441022967, G=0.03474359885, H=0.002743137132, I=0.1883433197, J=0.09368870637, K=0.02311434679, L=0.05763023323
[105] A="Long-term income increases for children currently aged 14 and under"
[107] A="Prevalence reduction"
[108] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B  =index(C108:AA108,,match($A$3,$C$1:$AA$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2671.346068
    C  =sum(D108:AA108)   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2671.346068
    D:L  =D32*D102   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1912.557637, E=0.0001122826079, F=163.6159384, G=46.50788769, H=7.284407967e-06, I=179.9196092, J=368.7446654, K=6.020089933e-05, L=0.0001504163452
[109] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B  =index(C109:AA109,,match($A$3,$C$1:$AA$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4861.586482
    C:L  =C33*C103   <- as written in C109  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4861.586482, D=3427.111731, E=0.000208542849, F=296.6543565, G=85.22609622, H=1.105381597e-05, I=351.0518942, J=655.5209812, K=0.0001070909939, L=0.0002618075194
[111] A="Increase in income from prevalence reduction"
[112] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B  =index(C112:AA112,,match($A$3,$C$1:$AA$1,0))   <- as written in B112  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.023
    C  entered values: C=0.023  fmt 0.00%
    D:L  =$C$112   <- as written in D112  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.023, E=0.023, F=0.023, G=0.023, H=0.023, I=0.023, J=0.023, K=0.023, L=0.023
[113] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B  =index(C113:AA113,,match($A$3,$C$1:$AA$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  entered values: C=0.52  fmt 0%
    D:L  =$C$113   <- as written in D113  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.52, E=0.52, F=0.52, G=0.52, H=0.52, I=0.52, J=0.52, K=0.52, L=0.52
[114] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C114:AA114,,match($A$3,$C$1:$AA$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.01182453322
    C:L  =(ln(1+C112)-ln(1))*C113   <- as written in C114  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322, I=0.01182453322, J=0.01182453322, K=0.01182453322, L=0.01182453322
[116] A="Duration of long term benefits"
[117] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B  =index(C117:AA117,,match($A$3,$C$1:$AA$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0
        values: B=10
    C  entered values: C=10  fmt 0
    D:L  =$C$117   <- as written in D117  (pattern 2 of 2 in this row)  fmt 0
        values: D=10, E=10, F=10, G=10, H=10, I=10, J=10, K=10, L=10
[118] A="Discount rate"
    B  =index(C118:AA118,,match($A$3,$C$1:$AA$1,0))   <- as written in B118  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.03995
    C  =index('User inputs'!$A$1:$AAB$24,match($A118,'User inputs'!$A$1:$A$24,0),match(B$1,'User inputs'!$A$1:$AAB$1,0))   <- as written in C118  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03995
    D:L  =$C$118   <- as written in D118  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.03995, E=0.03995, F=0.03995, G=0.03995, H=0.03995, I=0.03995, J=0.03995, K=0.03995, L=0.03995
[119] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(C119:AA119,,match($A$3,$C$1:$AA$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.007992072471
    C:L  =C114/(1+C118)^C117   <- as written in C119  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.007992072471, D=0.007992072471, E=0.007992072471, F=0.007992072471, G=0.007992072471, H=0.007992072471, I=0.007992072471, J=0.007992072471, K=0.007992072471, L=0.007992072471
[120] A="Duration of long term benefits of AMF (in years)" [note]
    B  =index(C120:AA120,,match($A$3,$C$1:$AA$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0
        values: B=40
    C  entered values: C=40  fmt 0
    D:L  =$C$120   <- as written in D120  (pattern 2 of 2 in this row)  fmt 0
        values: D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40
[121] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B  =index(C121:AA121,,match($A$3,$C$1:$AA$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1646272583
    C:L  =pv(C118,C120,-C119,,1)   <- as written in C121  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1646272583, D=0.1646272583, E=0.1646272583, F=0.1646272583, G=0.1646272583, H=0.1646272583, I=0.1646272583, J=0.1646272583, K=0.1646272583, L=0.1646272583
[122] A="Multiplier for resource sharing within households" [note]
    B  =index(C122:AA122,,match($A$3,$C$1:$AA$1,0))   <- as written in B122  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2
    C  entered values: C=2  fmt #,##0
    D:L  =$C$122   <- as written in D122  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[124] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C124:AA124,,match($A$3,$C$1:$AA$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3292545165
    C:L  =C122*C121   <- as written in C124  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.3292545165, D=0.3292545165, E=0.3292545165, F=0.3292545165, G=0.3292545165, H=0.3292545165, I=0.3292545165, J=0.3292545165, K=0.3292545165, L=0.3292545165
[126] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B  =index(C126:AA126,,match($A$3,$C$1:$AA$1,0))   <- as written in B126  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=879.5527582
    C  =sum(D126:AA126)   <- as written in C126  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=879.5527582
    D:L  =D108*D124   <- as written in D126  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=629.7182403, E=3.696955578e-05, F=53.87128669, G=15.31293208, H=2.398424224e-06, I=59.23934394, J=121.4108465, K=1.982141801e-05, L=4.952526101e-05
[127] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B  =index(C127:AA127,,match($A$3,$C$1:$AA$1,0))   <- as written in B127  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1585.546739
    C  =sum(D127:AA127)   <- as written in C127  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1585.546739
    D:L  =D109*D124   <- as written in D127  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1128.392016, E=6.866367492e-05, F=97.67478672, G=28.06107711, H=3.639518834e-06, I=115.5854217, J=215.8332437, K=3.526019341e-05, L=8.620130822e-05
[129] A="Comparable valuation"
[130] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(C130:AA130,,match($A$3,$C$1:$AA$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZW$28,match($A130,'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZW1,0))   <- as written in C130  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:L  =$C$130   <- as written in D130  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
[131] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B  =index(C131:AA131,,match($A$3,$C$1:$AA$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3556.386624
    C  =sum(D131:K131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3556.386624
    D:L  =D130*sum(D126:D127)   <- as written in D131  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2536.416948, E=0.0001523965381, F=218.6347686, G=62.57546796, H=8.710910507e-06, I=252.2188224, J=486.5403766, K=7.946596764e-05, L=0.0001958120483
[133] A="Initial results"
[135] A="Initial cost per death averted estimate"
    B  =index(C135:AA135,,match($A$3,$C$1:$AA$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2789.317548
    C:L  =C14/(C61+C76)   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2789.317548, D=2653.719798, E=3546.975734, F=2693.536999, G=3965.6843, H=16751.72585, I=2961.636545, J=3491.921773, K=6972.701818, L=2859.539145
[137] A="Total units of value generated"
    B  =index(C137:AA137,,match($A$3,$C$1:$AA$1,0))   <- as written in B137  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=11247.94993
    C:L  =sum(C65,C80,C131)   <- as written in C137  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=11247.94993, D=8442.754543, E=0.0006095249667, F=709.6975934, G=279.4059358, H=0.0001571027043, I=561.660982, J=1254.429011, K=0.0003590557731, L=0.0009314212532
[138] A="Units of value generated per dollar spent"
    B  =index(C138:AA138,,match($A$3,$C$1:$AA$1,0))   <- as written in B138  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.0524276989
    C:L  =C137/C14   <- as written in C138  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.0524276989, D=0.05386551692, E=0.03759196705, F=0.05365538671, G=0.03249355163, H=0.006319958393, I=0.06128624476, J=0.04678249111, K=0.01841787362, L=0.04427952386
[140] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C140:AA140,,match($A$3,$C$1:$AA$1,0))   <- as written in B140  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.23951951
    C:L  =C138/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C140  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.23951951, D=15.65745996, E=10.92711539, F=15.59637996, G=9.445123941, H=1.837065736, I=17.81449391, J=13.59858817, K=5.35364989, L=12.87103348
[142] A="Downside adjustments — AMF" [note]
[144] A="Risk of wastage"
[145] A="Double treatment" [note]
    B  =index(C145:AA145,,match($A$3,$C$1:$AA$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C145   <- as written in D145  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[146] A="Ineffective goods" [note]
    B  =index(C146:AA146,,match($A$3,$C$1:$AA$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:L  =$C146   <- as written in D146  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[147] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C147:AA147,,match($A$3,$C$1:$AA$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C147   <- as written in D147  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[148] A="Total adjustment for risk of wastage"
    B  =index(C148:AA148,,match($A$3,$C$1:$AA$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C:L  =SUM(C145:C147)   <- as written in C148  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07
[150] A="Quality of monitoring and evaluation"
[151] A="Misappropriation without monitoring results" [note]
    B  =index(C151:AA151,,match($A$3,$C$1:$AA$1,0))   <- as written in B151  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03
    C  entered values: C=0.03  fmt 0%
    D:L  =$C151   <- as written in D151  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03
[152] A="False monitoring results" [note]
    B  =index(C152:AA152,,match($A$3,$C$1:$AA$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:L  =$C152   <- as written in D152  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[153] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C153:AA153,,match($A$3,$C$1:$AA$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.13
    C:L  =sum(C150:C152)   <- as written in C153  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.13, D=0.13, E=0.13, F=0.13, G=0.13, H=0.13, I=0.13, J=0.13, K=0.13, L=0.13
[155] A="Confidence in funds being used for intended purpose"
[156] A="Change of priorities" [note]
    B  =index(C156:AA156,,match($A$3,$C$1:$AA$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C156   <- as written in D156  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[157] A="Non-funding bottlenecks" [note]
    B  =index(C157:AA157,,match($A$3,$C$1:$AA$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C157   <- as written in D157  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[158] A="Within-org fungibility" [note]
    B  =index(C158:AA158,,match($A$3,$C$1:$AA$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C158   <- as written in D158  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[159] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C159:AA159,,match($A$3,$C$1:$AA$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =sum(C156:C158)   <- as written in C159  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[161] A="Total downside adjustment factor"
    B  =index(C161:AA161,,match($A$3,$C$1:$AA$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C:L  =1-sum(C148,C153,C159)   <- as written in C161  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[163] A="Results after downside adjustments"
[165] A="Number of deaths averted"
    B  =index(C165:AA165,,match($A$3,$C$1:$AA$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=61.53250641
    C  =sum(D165:L165)   <- as written in C165  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=61.53250641
    D:L  =D84*D161   <- as written in D165  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=47.25070076, E=3.657027429e-06, F=3.928502599, G=1.734643743, H=1.18713435e-06, I=2.475537276, J=6.143109073, K=2.236718444e-06, L=5.884873639e-06
[166] A="Cost per death averted, after downside adjustments"
    B  =index(C166:AA166,,match($A$3,$C$1:$AA$1,0))   <- as written in B166  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3486.646935
    C:L  =C14/C165   <- as written in C166  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3486.646935, D=3317.149748, E=4433.719667, F=3366.921248, G=4957.105374, H=20939.65732, I=3702.045681, J=4364.902217, K=8715.877273, L=3574.423932
[168] A="Total units of value generated, after downside adjustments"
    B  =index(C168:AA168,,match($A$3,$C$1:$AA$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8998.360098
    C  =sum(D168:L168)   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=8998.360098
    D:L  =D137*D161   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6754.203634, E=0.0004876199734, F=567.7580747, G=223.5247486, H=0.0001256821634, I=449.3287856, J=1003.543209, K=0.0002872446185, L=0.0007451370025
[169] A="Units of value generated per dollar spent, after downside adjustments"
    B  =index(C169:AA169,,match($A$3,$C$1:$AA$1,0))   <- as written in B169  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04194215985
    C:L  =C168/C14   <- as written in C169  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04194215985, D=0.04309241353, E=0.03007357364, F=0.04292430937, G=0.0259948413, H=0.005055966714, I=0.04902899581, J=0.03742599289, K=0.0147342989, L=0.03542361909
[170] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C170:AA170,,match($A$3,$C$1:$AA$1,0))   <- as written in B170  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=12.19161582
    C:L  =C169/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C170  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=12.19161582, D=12.52596796, E=8.741692311, F=12.47710397, G=7.556099153, H=1.469652588, I=14.25159513, J=10.87887054, K=4.282919912, L=10.29682679
[172] A="Inclusion/exclusion — AMF" [note]
[173] A="Included effects"
[174]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="AMF",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A174; the stored result is all the export keeps
        values: A=Malaria child mortality
[175]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A175; the stored result is all the export keeps
        values: A=Malaria adult mortality
[176]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A176; the stored result is all the export keeps
        values: A=Developmental effects
[178] A="Adjustments for excluded effects"
[179]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="AMF",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A179; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C179:AA179,,match($A$3,$C$1:$AA$1,0))   <- as written in B179  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A179),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A179)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C179  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C179   <- as written in D179  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[180]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A180; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C180:AA180,,match($A$3,$C$1:$AA$1,0))   <- as written in B180  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A180),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A180)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C180  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C180   <- as written in D180  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[181]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A181; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Prevention of diseases other than malari…
    B  =index(C181:AA181,,match($A$3,$C$1:$AA$1,0))   <- as written in B181  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.02
    C  =iferror(if(isblank(A181),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A181)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C181  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.02
    D:L  =$C181   <- as written in D181  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[182]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A182; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Prevention of stillbirths
    B  =index(C182:AA182,,match($A$3,$C$1:$AA$1,0))   <- as written in B182  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A182),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A182)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C182  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C182   <- as written in D182  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[183]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A183; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C183:AA183,,match($A$3,$C$1:$AA$1,0))   <- as written in B183  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.025
    C  =iferror(if(isblank(A183),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A183)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C183  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.025
    D:L  =$C183   <- as written in D183  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.025, E=0.025, F=0.025, G=0.025, H=0.025, I=0.025, J=0.025, K=0.025, L=0.025
[184]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A184; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Rebound effects / decreased immunity dev…
    B  =index(C184:AA184,,match($A$3,$C$1:$AA$1,0))   <- as written in B184  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A184),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A184)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C184  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:L  =$C184   <- as written in D184  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04
[185]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A185; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Effect on fertility
    B  =index(C185:AA185,,match($A$3,$C$1:$AA$1,0))   <- as written in B185  (pattern 2 of 4 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A185),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A185)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C185  (pattern 3 of 4 in this row)  fmt 0%
        values: C=Not specified
    D:L  =$C185   <- as written in D185  (pattern 4 of 4 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified
[186]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A186; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Treatment costs averted from prevention
    B  =index(C186:AA186,,match($A$3,$C$1:$AA$1,0))   <- as written in B186  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A186),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A186)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C186  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C186   <- as written in D186  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[187]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A187; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Subnational adjustments
    B  =index(C187:AA187,,match($A$3,$C$1:$AA$1,0))   <- as written in B187  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.024
    C  =iferror(if(isblank(A187),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A187)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C187  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.024
    D:L  =$C187   <- as written in D187  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.024, E=0.024, F=0.024, G=0.024, H=0.024, I=0.024, J=0.024, K=0.024, L=0.024
[188]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A188; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C188:AA188,,match($A$3,$C$1:$AA$1,0))   <- as written in B188  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.15
    C  =iferror(if(isblank(A188),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A188)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C188  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.15
    D:L  =$C188   <- as written in D188  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.15, E=-0.15, F=-0.15, G=-0.15, H=-0.15, I=-0.15, J=-0.15, K=-0.15, L=-0.15
[189]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A189; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Mosquito insecticide resistance in trial…
    B  =index(C189:AA189,,match($A$3,$C$1:$AA$1,0))   <- as written in B189  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.05
    C  =iferror(if(isblank(A189),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A189)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C189  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.05
    D:L  =$C189   <- as written in D189  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[190]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A190; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Differences in net types
    B  =index(C190:AA190,,match($A$3,$C$1:$AA$1,0))   <- as written in B190  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.02
    C  =iferror(if(isblank(A190),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A190)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C190  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.02
    D:L  =$C190   <- as written in D190  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02
[191]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A191; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Differences in mosquito species
    B  =index(C191:AA191,,match($A$3,$C$1:$AA$1,0))   <- as written in B191  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.02
    C  =iferror(if(isblank(A191),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A191)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C191  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.02
    D:L  =$C191   <- as written in D191  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02, I=-0.02, J=-0.02, K=-0.02, L=-0.02
[192]
    D:L  =$C192   <- as written in D192  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=
[193] A="Total adjustment factor for excluded effects"
    B  =index(C193:AA193,,match($A$3,$C$1:$AA$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.259
    C:L  =1+sum(C177:C191)   <- as written in C193  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.259, D=1.259, E=1.259, F=1.259, G=1.259, H=1.259, I=1.259, J=1.259, K=1.259, L=1.259
[194] A="Checksum"
    B  =index(C194:AA194,,match($A$3,$C$1:$AA$1,0))   <- as written in B194  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C193=index(InclusionExclusion!$L:$L,match("AMF adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C194  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[196] A="Results after adjustments for excluded effects"
[198] A="Total units of value generated"
    B  =index(C198:AA198,,match($A$3,$C$1:$AA$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=11328.93536
    C  =sum(D198:L198)   <- as written in C198  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=11328.93536
    D:L  =D168*D193   <- as written in D198  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8503.542376, E=0.0006139135465, F=714.8074161, G=281.4176585, H=0.0001582338437, I=565.7049411, J=1263.4609, K=0.0003616409747, L=0.0009381274862
[199] A="Units of value generated per dollar spent"
    B  =index(C199:AA199,,match($A$3,$C$1:$AA$1,0))   <- as written in B199  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05280517926
    C:L  =C198/C14   <- as written in C199  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05280517926, D=0.05425334864, E=0.03786262922, F=0.05404170549, G=0.0327275052, H=0.006365462093, I=0.06172750572, J=0.04711932505, K=0.01855048231, L=0.04459833643
[200] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C200:AA200,,match($A$3,$C$1:$AA$1,0))   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.34924432
    C:L  =C199/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C200  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.34924432, D=15.77019367, E=11.00579062, F=15.7086739, G=9.513128833, H=1.850292609, I=17.94275827, J=13.69649801, K=5.392196169, L=12.96370492
[202] A="Results after leverage/funging" [note]
[204] A="Probability of scenarios in absence of philanthropic funding"
[205] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(C205:AA205,,match($A$3,$C$1:$AA$1,0))   <- as written in B205  fmt 0%
        values: B=0.1
    C:L  entered values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1  fmt 0%
[206] A="Scenario 2: Global Fund costs would replace philanthropic costs" [note]
    B  =index(C206:AA206,,match($A$3,$C$1:$AA$1,0))   <- as written in B206  fmt 0%
        values: B=0.2
    C:L  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2  fmt 0%
[207] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(C207:AA207,,match($A$3,$C$1:$AA$1,0))   <- as written in B207  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[208] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(C208:AA208,,match($A$3,$C$1:$AA$1,0))   <- as written in B208  fmt 0%
        values: B=0.7
    C:L  entered values: C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7  fmt 0%
[210] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B  =index(C210:AA210,,match($A$3,$C$1:$AA$1,0))   <- as written in B210  fmt #,##0
        values: B=5002.907749
    C:L  entered values: C=5002.907749, D=3612.235135, E=0.0003506850951, F=334.4254228, G=194.4077454, H=0.0001140518595, I=247.166635, J=614.6717059, K=0.0002079155223, L=0.0004321158796  fmt #,##0
[211] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(C211:AA211,,match($A$3,$C$1:$AA$1,0))   <- as written in B211  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04680700671
    C:L  =C210/(sum(C8:C9)*C14)   <- as written in C211  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04680700671, D=0.0494662224, E=0.03506850951, F=0.04832630595, G=0.03076951141, H=0.01140518595, I=0.05461725389, J=0.04264749641, K=0.02079155223, L=0.04123423836
[212] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C212:AA212,,match($A$3,$C$1:$AA$1,0))   <- as written in B212  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=13.60571429
    C:L  =C211/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C212  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=13.60571429, D=14.37868679, E=10.19360464, F=14.04733944, G=8.943985324, H=3.315223773, I=15.87597251, J=12.39664085, K=6.043623362, L=11.98583942
[213] A="% change in cost-effectiveness from leverage/funging"
    B  =index(C213:AA213,,match($A$3,$C$1:$AA$1,0))   <- as written in B213  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1135906104
    C:L  =(C212-C200)/C200   <- as written in C213  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1135906104, D=-0.08823651183, E=-0.07379624102, F=-0.105759052, G=-0.05982716303, H=0.7917294579, I=-0.1151877392, J=-0.09490434414, K=0.1208092532, L=-0.07543102154
[215] A="Cost per life saved estimates" [note]
[216] A="Number of deaths averted, after downside adjustments"
    B  =index(C216:AA216,,match($A$3,$C$1:$AA$1,0))   <- as written in B216  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=61.53250641
    C:L  =C165   <- as written in C216  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=61.53250641, D=47.25070076, E=3.657027429e-06, F=3.928502599, G=1.734643743, H=1.18713435e-06, I=2.475537276, J=6.143109073, K=2.236718444e-06, L=5.884873639e-06
[217] A="Adjustments for excluded effects that impact cost per life saved" [note]
    B  =index(C217:AA217,,match($A$3,$C$1:$AA$1,0))   <- as written in B217  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.116
    C:L  =sumif(InclusionExclusion!$M$19:$M$34,"Yes",InclusionExclusion!$L$19:$L$34)   <- as written in C217  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.116, D=-0.116, E=-0.116, F=-0.116, G=-0.116, H=-0.116, I=-0.116, J=-0.116, K=-0.116, L=-0.116
[218] A="Funging adjustment" [note]
    B  =index(C218:AA218,,match($A$3,$C$1:$AA$1,0))   <- as written in B218  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1135906104
    C:L  =if(C213<0,C213,0)   <- as written in C218  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1135906104, D=-0.08823651183, E=-0.07379624102, F=-0.105759052, G=-0.05982716303, H=0, I=-0.1151877392, J=-0.09490434414, K=0, L=-0.07543102154
[219] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C219:AA219,,match($A$3,$C$1:$AA$1,0))   <- as written in B219  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4449.603972
    C:L  =C14/((C216)*(1+C217)*(1+C218))   <- as written in C219  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4449.603972, D=4115.575903, E=5415.13672, F=4259.181435, G=5964.419567, H=23687.39515, I=4733.0204, J=5455.41475, K=9859.589675, L=4373.352427
```
