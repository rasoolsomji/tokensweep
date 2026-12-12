# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" [note] | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:N  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=25889129, J=-, K=9980000, L=4880000, M=45800000, N=9760000
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:N  ='Main CEA'!I29/'Main CEA'!I39/'Main CEA'!I40/('Main CEA'!I50*(1+'Main CEA'!$H43))   <- as written in I10  fmt "$"#,##0.00
        values: I=17.2067371, J=17.75824997, K=19.39808836, L=17.75824997, M=20.20077095, N=17.59826351
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:N  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=1504592.582, J=56311.85516, K=514483.6859, L=274801.8532, M=2267240.201, N=554600.1737
[12] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | F="%" | G="input" | H="-"
    I:N  =Coverage!I71/(SUMPRODUCT({Coverage!I26,Coverage!I33,Coverage!I40},{Coverage!I25,Coverage!I32,Coverage!I39})/SUM(Coverage!I25,Coverage!I32,Coverage!I39))   <- as written in I12  fmt 0%
        values: I=0.269046541, J=0.2689250079, K=0.2689250079, L=0.2689250079, M=0.2221340094, N=0.2772299087
[13] E="Additional children sleeping under ITNs as a result of the program" | F="#" | G="calc" | H="-"
    I:N  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=1099787.152, J=41168.18907, K=376126.1566, L=200900.7627, M=1763609.045, N=400848.4182
[14] E="Years of coverage provided by ITNs" | F="#" | G="input" | H="-"
    I:N  =SUM(Coverage!I27/Coverage!I23,Coverage!I34/Coverage!I30,Coverage!I41/Coverage!I37)*(1+'Main CEA'!I63)   <- as written in I14  fmt 0.0
        values: I=1.56760649, J=1.472082491, K=1.472082491, L=1.472082491, M=1.175559023, N=1.573905253
[15] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input"
    H:N  ='Main CEA'!H$107   <- as written in H15
        values: H=-, I=0.004688944659, J=0.005277812627, K=0.01111595303, L=0.005819668057, M=0.006813848427, N=0.002556983486
[16] E="Effect of ITN distributions on deaths related to malaria" | F="%" | G="input" | H="-"
    I:N  =('Main CEA'!$H84*(1+(SUMPRODUCT({'Main CEA'!I87,'Main CEA'!I91,'Main CEA'!I95},{'Main CEA'!I86,'Main CEA'!I90,'Main CEA'!I94})/SUM('Main CEA'!I86,'Main CEA'!I90,'Main CEA'!I94)))*(1+'Main CEA'!I62))   <- as written in I16  fmt 0%
        values: I=0.5131122343, J=0.5027217259, K=0.5027217259, L=0.5027217259, M=0.5518714854, N=0.5239261808
[17] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:N  =I13*I14*I15*I16   <- as written in I17  fmt #,##0
        values: I=4147.946741, J=160.796108, K=3094.140573, L=865.2460012, M=7796.096036, N=845.1947348
[19] C="Initial cost-effectiveness estimate"
[20] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:N  =IF(I7="-",$H7/I17,I7/I17)   <- as written in I20  fmt "$"#,##0
        values: I=6241.432357, J=6219.055997, K=3225.451387, L=5640.014508, M=5874.735225, N=11547.63464
[21] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:N  ='Main CEA'!H$148   <- as written in H21  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-
[22] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:N  =IF(I7="-",((I17*$H21)/$H7)/'Main CEA'!$H$180,((I17*$H21)/I7)/'Main CEA'!$H$180)   <- as written in I22  fmt #,##0.0
        values: I=5.552527078, J=5.572505245, K=10.74445651, L=6.144615783, M=5.899112187, N=3.001110031
[24] C="Adjustments for other benefits"
[25] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:N  ='Main CEA'!I173/'Main CEA'!I172   <- as written in I25  fmt 0%
        values: I=0.3557316713, J=0.2655123156, K=0.2655123156, L=0.2655123156, M=0.4110696876, N=0.4917839626
[26] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:N  ='Main CEA'!I174/SUM('Main CEA'!I172:I173)   <- as written in I26  fmt 0%
        values: I=0.2156308114, J=0.5540965486, K=0.2630829541, L=0.5025059389, M=0.421459438, N=0.6362961796
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I30:I31)   <- as written in I29  fmt 0%
        values: I=0.6067706411, J=0.5084586361, K=0.6256072167, L=0.5259172633, M=0.4985595803, N=0.4096681018
[30] E="Mortalities averted for people age five and older" | F="%" | G="calc" | H="-"
    I:N  =I25/((1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.2158475343, J=0.1350020298, K=0.1661064207, L=0.1396375104, M=0.204942731, N=0.2014682025
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:N  =I26/(1+I26)   <- as written in I31  fmt 0%
        values: I=0.1773818246, J=0.3565393341, K=0.2082863626, L=0.3344452264, M=0.2964976887, N=0.3888636957
[33] C="Additional adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:N  ='Main CEA'!I225   <- as written in I34  fmt 0%
        values: I=0.529, J=0.529, K=0.529, L=0.529, M=0.529, N=0.529
[35] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:N  ='Main CEA'!I208   <- as written in I35  fmt 0%
        values: I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[36] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:N  =LeverageFunging!I111   <- as written in I36  fmt 0%
        values: I=-0.00374512059, J=-0.005672389854, K=-0.003619747082, L=-0.005320881954, M=-0.002787993216, N=-0.005074614822
[37] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$231   <- as written in H37  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:N  =LeverageFunging!I112   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.1643716207, J=-0.09852202095, K=-0.1171501309, L=-0.1017120197, M=-0.1470209401, N=-0.1430368753
[39] C="Final cost-effectiveness estimate"
[40] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:N  =I22/I29*(1+I34)*(1+I35)*(1+SUM(I36:I37))   <- as written in I40  fmt #,##0.0
        values: I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[41] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:N  =I20*('Main CEA'!I110/SUM('Main CEA'!I110,'Main CEA'!I115))/(1+'Main CEA'!I252)   <- as written in I41  fmt "$"#,##0
        values: I=4924.84193, J=6019.601546, K=3180.863171, L=5476.483824, M=4294.488639, N=7818.22587
[43] A="25th percentile values (from sensitivity analysis)"
[45] C="Under-five mortality benefits"
[46] E="Cost per person under age five reached" | F:H="-"
    I:N  =FILTER('Confidence intervals'!27:27,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I46; the stored result is all the export keeps  fmt "$"#,##0.00
        values: I=12.90505283, J=13.31868747, K=14.54856627, L=13.31868747, M=15.15057821, N=13.19869763
[47] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | F:H="-"
    I:N  =FILTER('Confidence intervals'!28:28,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I47; the stored result is all the export keeps  fmt 0%
        values: I=0.1748802517, J=0.1748012551, K=0.1748012551, L=0.1748012551, M=0.1443871061, N=0.1801994407
[48] E="Years of effective coverage provided by nets" | F:H="-"
    I:N  =FILTER('Confidence intervals'!29:29,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I48; the stored result is all the export keeps  fmt #,##0.0
        values: I=1.097324543, J=1.030457744, K=1.030457744, L=1.030457744, M=0.8228913158, N=1.101733677
[49] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I:N  =FILTER('Confidence intervals'!30:30,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I49; the stored result is all the export keeps  fmt 0.00%
        values: I=0.0009377889318, J=0.002111125051, K=0.004446381211, L=0.002327867223, M=0.003406924213, N=0.001278491743
[50] E="Effect of ITN distributions on deaths related to malaria" | F:H="-"
    I:N  =FILTER('Confidence intervals'!31:31,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I50; the stored result is all the export keeps  fmt 0%
        values: I=0.3078673406, J=0.4021773807, K=0.4021773807, L=0.4021773807, M=0.4414971883, N=0.4191409446
[52] C="Adjustments for other benefits"
[53] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I:N  =FILTER('Confidence intervals'!34:34,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I53; the stored result is all the export keeps  fmt 0%
        values: I=0.1778658357, J=0.1327561578, K=0.1327561578, L=0.1327561578, M=0.2055348438, N=0.2458919813
[54] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I:N  =FILTER('Confidence intervals'!35:35,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I54; the stored result is all the export keeps  fmt 0%
        values: I=0.09703386513, J=0.2493434469, K=0.1183873294, L=0.2261276725, M=0.1896567471, N=0.2863332808
[56] C="Additional adjustments"
[57] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I:N  =FILTER('Confidence intervals'!38:38,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  fmt 0%
        values: I=0.4232, J=0.4232, K=0.4232, L=0.4232, M=0.39675, N=0.34385
[58] E="Adjustment for grantee-level factors" | F:H="-"
    I:N  =FILTER('Confidence intervals'!39:39,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I58; the stored result is all the export keeps  fmt 0%
        values: I=-0.08, J=-0.4, K=-0.4, L=-0.4, M=-0.08, N=-0.08
[59] E="Adjustment for funging" | F:H="-"
    I:N  =FILTER('Confidence intervals'!40:40,'Confidence intervals'!$2:$2=I$2,'Confidence intervals'!$3:$3=I$3,'Confidence intervals'!$4:$4="25th")   <- Google-only formula recovered from the export wrapper, as in I59; the stored result is all the export keeps  fmt 0%
        values: I=-0.4109290518, J=-0.1773396377, K=-0.2108702355, L=-0.1830816354, M=-0.2646376921, N=-0.243162688
[61] A="75th percentile values (from sensitivity analysis)"
[63] C="Under-five mortality benefits"
[64] E="Cost per person under age five reached" | F:H="-"
    I  ='Confidence intervals'!H27   <- as written in I64  (pattern 1 of 6 in this row)  fmt "$"#,##0.00
        values: I=21.50842138
    J  ='Confidence intervals'!K27   <- as written in J64  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: J=22.19781246
    K  ='Confidence intervals'!N27   <- as written in K64  (pattern 3 of 6 in this row)  fmt "$"#,##0.00
        values: K=24.24761045
    L  ='Confidence intervals'!Q27   <- as written in L64  (pattern 4 of 6 in this row)  fmt "$"#,##0.00
        values: L=22.19781246
    M  ='Confidence intervals'!T27   <- as written in M64  (pattern 5 of 6 in this row)  fmt "$"#,##0.00
        values: M=25.25096369
    N  ='Confidence intervals'!W27   <- as written in N64  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: N=21.99782939
[65] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | F:H="-"
    I  ='Confidence intervals'!H28   <- as written in I65  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.3632128304
    J  ='Confidence intervals'!K28   <- as written in J65  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.3630487607
    K  ='Confidence intervals'!N28   <- as written in K65  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.3630487607
    L  ='Confidence intervals'!Q28   <- as written in L65  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.3630487607
    M  ='Confidence intervals'!T28   <- as written in M65  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.2998809127
    N  ='Confidence intervals'!W28   <- as written in N65  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.3742603768
[66] E="Years of effective coverage provided by nets" | F:H="-"
    I  ='Confidence intervals'!H29   <- as written in I66  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: I=2.037888437
    J  ='Confidence intervals'!K29   <- as written in J66  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: J=1.913707238
    K  ='Confidence intervals'!N29   <- as written in K66  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: K=1.913707238
    L  ='Confidence intervals'!Q29   <- as written in L66  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: L=1.913707238
    M  ='Confidence intervals'!T29   <- as written in M66  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: M=1.528226729
    N  ='Confidence intervals'!W29   <- as written in N66  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: N=2.046076828
[67] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I  ='Confidence intervals'!H30   <- as written in I67  (pattern 1 of 6 in this row)  fmt 0.00%
        values: I=0.008440100386
    J  ='Confidence intervals'!K30   <- as written in J67  (pattern 2 of 6 in this row)  fmt 0.00%
        values: J=0.008444500203
    K  ='Confidence intervals'!N30   <- as written in K67  (pattern 3 of 6 in this row)  fmt 0.00%
        values: K=0.01778552484
    L  ='Confidence intervals'!Q30   <- as written in L67  (pattern 4 of 6 in this row)  fmt 0.00%
        values: L=0.009311468891
    M  ='Confidence intervals'!T30   <- as written in M67  (pattern 5 of 6 in this row)  fmt 0.00%
        values: M=0.01022077264
    N  ='Confidence intervals'!W30   <- as written in N67  (pattern 6 of 6 in this row)  fmt 0.00%
        values: N=0.003835475229
[68] E="Effect of ITN distributions on deaths related to malaria" | F:H="-"
    I  ='Confidence intervals'!H31   <- as written in I68  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.718357128
    J  ='Confidence intervals'!K31   <- as written in J68  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.603266071
    K  ='Confidence intervals'!N31   <- as written in K68  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.603266071
    L  ='Confidence intervals'!Q31   <- as written in L68  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.603266071
    M  ='Confidence intervals'!T31   <- as written in M68  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.6622457825
    N  ='Confidence intervals'!W31   <- as written in N68  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.628711417
[70] C="Adjustments for other benefits"
[71] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I  ='Confidence intervals'!H34   <- as written in I71  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.533597507
    J  ='Confidence intervals'!K34   <- as written in J71  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.3982684734
    K  ='Confidence intervals'!N34   <- as written in K71  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.3982684734
    L  ='Confidence intervals'!Q34   <- as written in L71  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.3982684734
    M  ='Confidence intervals'!T34   <- as written in M71  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.6166045314
    N  ='Confidence intervals'!W34   <- as written in N71  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.7376759439
[72] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I  ='Confidence intervals'!H35   <- as written in I72  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.3342277577
    J  ='Confidence intervals'!K35   <- as written in J72  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.8588496503
    K  ='Confidence intervals'!N35   <- as written in K72  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.4077785789
    L  ='Confidence intervals'!Q35   <- as written in L72  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.7788842052
    M  ='Confidence intervals'!T35   <- as written in M72  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.6532621288
    N  ='Confidence intervals'!W35   <- as written in N72  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.9862590784
[74] C="Additional adjustments"
[75] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I  ='Confidence intervals'!H38   <- as written in I75  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.6348
    J  ='Confidence intervals'!K38   <- as written in J75  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.6348
    K  ='Confidence intervals'!N38   <- as written in K75  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.6348
    L  ='Confidence intervals'!Q38   <- as written in L75  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.6348
    M  ='Confidence intervals'!T38   <- as written in M75  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.66125
    N  ='Confidence intervals'!W38   <- as written in N75  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.71415
[76] E="Adjustment for grantee-level factors" | F:H="-"
    I  ='Confidence intervals'!H39   <- as written in I76  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0
    J  ='Confidence intervals'!K39   <- as written in J76  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0
    K  ='Confidence intervals'!N39   <- as written in K76  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0
    L  ='Confidence intervals'!Q39   <- as written in L76  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0
    M  ='Confidence intervals'!T39   <- as written in M76  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0
    N  ='Confidence intervals'!W39   <- as written in N76  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0
[77] E="Adjustment for funging" | F:H="-"
    I  ='Confidence intervals'!H40   <- as written in I77  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.08218581035
    J  ='Confidence intervals'!K40   <- as written in J77  (pattern 2 of 6 in this row)  fmt 0%
        values: J=-0.01970440419
    K  ='Confidence intervals'!N40   <- as written in K77  (pattern 3 of 6 in this row)  fmt 0%
        values: K=-0.02343002617
    L  ='Confidence intervals'!Q40   <- as written in L77  (pattern 4 of 6 in this row)  fmt 0%
        values: L=-0.02034240393
    M  ='Confidence intervals'!T40   <- as written in M77  (pattern 5 of 6 in this row)  fmt 0%
        values: M=-0.02940418802
    N  ='Confidence intervals'!W40   <- as written in N77  (pattern 6 of 6 in this row)  fmt 0%
        values: N=-0.04291106259
[79] A="Copy of simple CEA (for sensitivity analysis)"
[81] C="Grant"
[82] E="Grant size" | F="$" | G="input" | I:N="-"
    H  entered values: H=1000000  fmt "$"#,##0
[84] C="Under-five mortality benefits"
[85] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:N  entered values: I=17.2067371, J=17.75824997, K=19.39808836, L=17.75824997, M=20.20077095, N=17.59826351  fmt "$"#,##0.00
[86] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:N  =IF(I82="-",$H82/I85,I82/I85)   <- as written in I86  fmt #,##0
        values: I=58116.77101, J=56311.85516, K=51551.47153, L=56311.85516, M=49503.06117, N=56823.78829
[87] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.269046541, J=0.2689250079, K=0.2689250079, L=0.2689250079, M=0.2221340094, N=0.2772299087  fmt 0%
[88] E="Additional children sleeping under ITNs as a result of the program" | F="#" | G="calc" | H="-"
    I:N  =I86*(1-I87)   <- as written in I88  fmt #,##0
        values: I=42480.65479, J=41168.18907, K=37687.99164, L=41168.18907, M=38506.74771, N=41070.53465
[89] E="Years of coverage provided by ITNs" | F="#" | G="input" | H="-"
    I:N  entered values: I=1.56760649, J=1.472082491, K=1.472082491, L=1.472082491, M=1.175559023, N=1.573905253  fmt 0.0
[90] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.004688944659, J=0.005277812627, K=0.01111595303, L=0.005819668057, M=0.006813848427, N=0.002556983486  fmt 0.00%
[91] E="Effect of ITN distributions on deaths related to malaria" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.5131122343, J=0.5027217259, K=0.5027217259, L=0.5027217259, M=0.5518714854, N=0.5239261808  fmt 0%
[92] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:N  =I88*I89*I90*I91   <- as written in I92  fmt #,##0
        values: I=160.2196327, J=160.796108, K=310.0341255, L=177.3045085, M=170.2204375, N=86.59782118
[94] C="Initial cost-effectiveness estimate"
[95] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:N  =IF(I82="-",$H82/I92,I82/I92)   <- as written in I95  fmt "$"#,##0
        values: I=6241.432357, J=6219.055997, K=3225.451387, L=5640.014508, M=5874.735225, N=11547.63464
[96] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:N="-"
    H  entered values: H=116.25262  fmt 0
[97] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:N  =IF(I82="-",((I92*$H96)/$H82)/'Main CEA'!$H$180,((I92*$H96)/I82)/'Main CEA'!$H$180)   <- as written in I97  fmt #,##0.0
        values: I=5.552527078, J=5.572505245, K=10.74445651, L=6.144615783, M=5.899112187, N=3.001110031
[99] C="Adjustments for other benefits"
[100] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.3557316713, J=0.2655123156, K=0.2655123156, L=0.2655123156, M=0.4110696876, N=0.4917839626  fmt 0%
[101] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.2156308114, J=0.5540965486, K=0.2630829541, L=0.5025059389, M=0.421459438, N=0.6362961796  fmt 0%
[103] C="Percentage of program impact coming from different benefits"
[104] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I105:I106)   <- as written in I104  fmt 0%
        values: I=0.6067706411, J=0.5084586361, K=0.6256072167, L=0.5259172633, M=0.4985595803, N=0.4096681018
[105] E="Mortalities averted for people age five and older" | F="%" | G="calc" | H="-"
    I:N  =I100/((1+I100)*(1+I101))   <- as written in I105  fmt 0%
        values: I=0.2158475343, J=0.1350020298, K=0.1661064207, L=0.1396375104, M=0.204942731, N=0.2014682025
[106] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:N  =I101/(1+I101)   <- as written in I106  fmt 0%
        values: I=0.1773818246, J=0.3565393341, K=0.2082863626, L=0.3344452264, M=0.2964976887, N=0.3888636957
[108] C="Additional adjustments"
[109] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:N  entered values: I=0.529, J=0.529, K=0.529, L=0.529, M=0.529, N=0.529  fmt 0%
[110] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:N  entered values: I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04  fmt 0%
[111] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:N  entered values: I=-0.00374512059, J=-0.005672389854, K=-0.003619747082, L=-0.005320881954, M=-0.002787993216, N=-0.005074614822  fmt 0%
[112] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:N  entered values: I=-0.1643716207, J=-0.09852202095, K=-0.1171501309, L=-0.1017120197, M=-0.1470209401, N=-0.1430368753  fmt 0%
[114] C="Final cost-effectiveness estimate"
[115] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:N  =I97/I104*(1+I109)*(1+I110)*(1+SUM(I111:I112))   <- as written in I115  fmt #,##0.0
        values: I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[117] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[119] C="Under-five mortality benefits"
[120] E="Cost per person under age five reached" | F:H="-"
    I:N  entered values: I=14.89861733, J=16.01197247, K=24.62756478, L=17.01566677, M=19.68808981, N=12.21377695  fmt #,##0.0
[121] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | H="-"
    I:N  entered values: I=12.61346728, J=13.55510008, K=20.84871843, L=14.40478782, M=16.24192056, N=10.39008942  fmt #,##0.0
[122] E="Years of effective coverage provided by nets" | F:H="-"
    I:N  entered values: I=7.821774099, J=8.406285544, K=12.92947151, L=8.933225053, M=10.33624715, N=6.412232897  fmt #,##0.0
[123] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I:N  entered values: I=2.2347926, J=4.80359174, K=7.388269434, L=5.10470003, M=7.383033679, N=4.580166355  fmt #,##0.0
[124] E="Effect of ITN distributions on deaths related to malaria" | F:H="-"
    I:N  entered values: I=6.704377799, J=9.607183479, K=14.77653887, L=10.20940006, M=11.81285389, N=7.328266168  fmt #,##0.0
[126] C="Adjustments for other benefits"
[127] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I:N  entered values: I=9.707989821, J=10.74920026, K=16.53304277, L=11.423003, M=12.61525838, N=7.650427512  fmt #,##0.0
[128] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I:N  entered values: I=10.08383113, J=9.654058924, K=16.35471941, L=10.41429156, M=12.3581097, N=7.201166253  fmt #,##0.0
[130] C="Additional adjustments"
[131] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I:N  entered values: I=10.40077445, J=11.17801139, K=17.19258512, L=11.87869373, M=13.48888462, N=8.051087713  fmt #,##0.0
[132] E="Adjustment for grantee-level factors" | F:H="-"
    I:N  entered values: I=10.70838121, J=9.006734512, K=13.85300519, L=9.571312556, M=14.15081455, N=8.778652181  fmt #,##0.0
[133] E="Adjustment for funging" | F:H="-"
    I:N  entered values: I=7.862171852, J=10.95236713, K=16.50182218, L=11.59886434, M=12.72330668, N=8.083682718  fmt #,##0.0
[135] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[137] C="Under-five mortality benefits"
[138] E="Cost per person under age five reached" | F:H="-"
    I:N  entered values: I=8.939170399, J=9.607183479, K=14.77653887, L=10.20940006, M=11.81285389, N=7.328266168  fmt #,##0.0
[139] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | H="-"
    I:N  entered values: I=9.734458718, J=10.46285862, K=16.09262874, L=11.11871233, M=13.29021416, N=7.930575999  fmt #,##0.0
[140] E="Years of effective coverage provided by nets" | F:H="-"
    I:N  entered values: I=14.5261519, J=15.61167315, K=24.01187566, L=16.5902751, M=19.19588757, N=11.90843252  fmt #,##0.0
[141] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I:N  entered values: I=20.1131334, J=19.21436696, K=29.55307773, L=20.41880012, M=22.14910104, N=13.74049907  fmt #,##0.0
[142] E="Effect of ITN distributions on deaths related to malaria" | F:H="-"
    I:N  entered values: I=15.6435482, J=14.41077522, K=22.1648083, L=15.31410009, M=17.71928083, N=10.99239925  fmt #,##0.0
[144] C="Adjustments for other benefits"
[145] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I:N  entered values: I=12.63993618, J=13.26875844, K=20.4083044, L=14.10049715, M=16.91687633, N=10.67023791  fmt #,##0.0
[146] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I:N  entered values: I=12.26409487, J=14.36389977, K=20.58662776, L=15.10920859, M=17.17402502, N=11.11949917  fmt #,##0.0
[148] C="Additional adjustments"
[149] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I:N  entered values: I=11.94715154, J=12.83994731, K=19.74876205, L=13.64480642, M=16.0432501, N=10.26957771  fmt #,##0.0
[150] E="Adjustment for grantee-level factors" | F:H="-"
    I:N  entered values: I=11.63954479, J=15.01122419, K=23.08834198, L=15.95218759, M=15.38132017, N=9.54201324  fmt #,##0.0
[151] E="Adjustment for funging" | F:H="-"
    I:N  entered values: I=14.48575415, J=13.06559157, K=20.43952499, L=13.92463581, M=16.80882804, N=10.2369827  fmt #,##0.0
```
