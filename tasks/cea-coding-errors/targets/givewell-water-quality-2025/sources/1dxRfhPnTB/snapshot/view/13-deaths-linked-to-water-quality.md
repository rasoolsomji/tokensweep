# Deaths linked to water quality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustment for proportion of deaths linked to water quality"
[3] B="Kenya" | C="Uganda" | D="Malawi"
[5] A="Percent of total mortality attributed to enteric infections in 2019"
    B  =SUMIFS($H$25:$H$552, $B$25:$B$552, "Kenya", $G$25:$G$552, 2019, $A$25:$A$552, "deaths", $D$25:$D$552, "All Ages", $E$25:$E$552, "Enteric infections")   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.076547203
    C  =SUMIFS($H$25:$H$552, $B$25:$B$552, "Uganda", $G$25:$G$552, 2019, $A$25:$A$552, "deaths", $D$25:$D$552, "All Ages", $E$25:$E$552, "Enteric infections")   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.048291682
    D  =SUMIFS($H$25:$H$552, $B$25:$B$552, "Malawi", $G$25:$G$552, 2019, $A$25:$A$552, "deaths", $D$25:$D$552, "All Ages", $E$25:$E$552, "Enteric infections")   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.072997811
[6] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs beneficiaries" [note]
    B:D  =B5/$D18   <- as written in B6  fmt 0.00
        values: B=1.142607205, C=0.7208418027, D=1.089626029
[10] A="Calculations for adjustment by total deaths attributed to enteric infections"
[12] A="Trial" | B="Location" | C="Year conducted" | D="% deaths attributed to enteric infections (GBD)" | E="Weight in meta-analysis"
[13] A="Reller 2003" | B="Guatemala" | C="2001-2002"
    D  =(SUMIFS(H$25:H$552, B$25:B$552, "Guatemala", G$25:G$552, 2001, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections")+SUMIFS(H$25:H$552, B$25:B$552, "Guatemala", G$25:G$552, 2002, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections"))/2   <- as written in D13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0725902165
    E  ='Mortality effect size'!Q4   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.01955927109
[14] A="Boisson 2013" | B="India" | C="2010-2011"
    D  =(SUMIFS(H$25:H$552, B$25:B$552, "India", G$25:G$552, 2010, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections")+SUMIFS(H$25:H$552, B$25:B$552, "India", G$25:G$552, 2011, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections"))/2   <- as written in D14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.1015191275
    E  ='Mortality effect size'!Q5   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.01232972125
[15] A="Luby 2018" | B="Bangladesh" | C="2013-2014" [note]
    D  =(SUMIFS(H$25:H$552, B$25:B$552, "Bangladesh", G$25:G$552, 2013, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections")+SUMIFS(H$25:H$552, B$25:B$552, "Bangladesh", G$25:G$552, 2014, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections"))/2   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0550744905
    E  ='Mortality effect size'!Q6   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2723990425
[16] A="Null 2018" | B="Kenya" | C="2014-2016" [note]
    D  =SUMIFS(H$25:H$552, B$25:B$552, "Kenya", G$25:G$552, 2015, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections")   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.086877618
    E  ='Mortality effect size'!Q7   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.4548633439
[17] A="Humphrey 2019" | B="Zimbabwe" | C="2013-2016" [note]
    D  =(SUMIFS(H$25:H$552, B$25:B$552, "Zimbabwe", G$25:G$552, 2013, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections")+SUMIFS(H$25:H$552, B$25:B$552, "Zimbabwe", G$25:G$552, 2016, A$25:A$552, "deaths", D$25:D$552, "All Ages", E$25:E$552, "Enteric infections"))/2   <- as written in D17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0406988305
    E  ='Mortality effect size'!Q8   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2408486213
[18] A="Weighted average"
    D  =SUMPRODUCT(D13:D17,E13:E17)   <- as written in D18  fmt 0.0%
        values: D=0.06699345379
[22] A="GBD raw data" [note]
[24] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[25] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.117682713, I=0.147003699, J=0.091416931
[26] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.100542195, I=0.129911741, J=0.079671727
[27] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.051674175, I=0.064419699, J=0.040822959
[28] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025549862, I=0.029879862, J=0.02191678
[29] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.182504045, I=0.201262698, J=0.163492607
[30] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.096265637, I=0.103665428, J=0.089011577
[31] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.121018418, I=0.143137005, J=0.098830805
[32] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034842165, I=0.039632463, J=0.030389339
[33] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.139588793, I=0.168272556, J=0.112220266
[34] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.135671093, I=0.179502932, J=0.099788584
[35] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034721126, I=0.043053417, J=0.027785461
[36] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025576731, I=0.029557152, J=0.022181372
[37] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.195761336, I=0.258989494, J=0.125072261
[38] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.105306439, I=0.140895274, J=0.071787443
[39] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077567066, I=0.094879524, J=0.063033948
[40] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.022523422, I=0.025725227, J=0.019714208
[41] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161778883, I=0.221077739, J=0.113219697
[42] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.10674014, I=0.141510079, J=0.077046982
[43] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.07982301, I=0.097723178, J=0.064865517
[44] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.02180962, I=0.024701569, J=0.018946378
[45] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.124956822, I=0.165366272, J=0.08940159
[46] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.107766129, I=0.142464914, J=0.078595339
[47] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.06962381, I=0.087612999, J=0.053359805
[48] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.030426118, I=0.035547586, J=0.026035253
[49] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.266453055, I=0.353275765, J=0.17478085
[50] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161780387, I=0.225910713, J=0.101310025
[51] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.087664566, I=0.103970525, J=0.070788155
[52] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.021427779, I=0.025490728, J=0.017982766
[53] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.101904803, I=0.164847565, J=0.054098044
[54] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.068213967, I=0.10063103, J=0.041954506
[55] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077670361, I=0.097366031, J=0.060547815
[56] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.020510314, I=0.023898927, J=0.017357088
[57] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.067925536, I=0.075758399, J=0.060896821
[58] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.014405228, I=0.016580971, J=0.012456326
[59] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.047863916, I=0.060672374, J=0.037788284
[60] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.012799849, I=0.01493757, J=0.01083831
[61] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.152181872, I=0.21802433, J=0.098345505
[62] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.093091213, I=0.128919616, J=0.061423529
[63] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.085598793, I=0.101238828, J=0.069761501
[64] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.024397538, I=0.027573224, J=0.02124355
[65] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.042950501, I=0.065679758, J=0.025797698
[66] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.027276064, I=0.042104325, J=0.01410412
[67] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.081674032, I=0.101901682, J=0.06277384
[68] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.019616594, I=0.022889393, J=0.016752851
[69] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07500268, I=0.097205767, J=0.05585102
[70] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076758024, I=0.109200061, J=0.055682902
[71] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.045754979, I=0.057299903, J=0.035957652
[72] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022919418, I=0.026770631, J=0.019646147
[73] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.163644248, I=0.18459277, J=0.14268145
[74] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07398536, I=0.080422237, J=0.067837346
[75] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.115286985, I=0.138569738, J=0.093397817
[76] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.029920331, I=0.034150593, J=0.026046501
[77] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.131821204, I=0.154151687, J=0.111264589
[78] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.123545961, I=0.168161356, J=0.09116009
[79] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.037436785, I=0.046120015, J=0.030056935
[80] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.025655736, I=0.029641508, J=0.022231144
[81] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.182127961, I=0.240535612, J=0.110608565
[82] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.08553852, I=0.114804063, J=0.058492439
[83] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075124539, I=0.091091528, J=0.060713474
[84] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.021438461, I=0.024395682, J=0.018728954
[85] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.170528723, I=0.225072686, J=0.127671112
[86] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.095913477, I=0.124787861, J=0.071869642
[87] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.082163875, I=0.100606724, J=0.065855936
[88] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022370459, I=0.025727361, J=0.01948062
[89] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.113398296, I=0.144120407, J=0.084258446
[90] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.09401899, I=0.121965243, J=0.069631981
[91] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.06240874, I=0.079877268, J=0.048574216
[92] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.027811851, I=0.032489287, J=0.023868671
[93] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.220636441, I=0.304897294, J=0.141599954
[94] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.126059318, I=0.171525068, J=0.082791841
[95] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.097609712, I=0.116638247, J=0.079428551
[96] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.020155889, I=0.023498621, J=0.016942299
[97] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075527573, I=0.117892568, J=0.042731575
[98] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.054065314, I=0.077155075, J=0.034165096
[99] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.072264398, I=0.090945452, J=0.055944107
[100] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.019728642, I=0.023096024, J=0.016693105
[101] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023110669, I=0.026504409, J=0.020033612
[102] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.003906327, I=0.004560273, J=0.003318902
[103] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.042940593, I=0.054167961, J=0.033536357
[104] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.012813877, I=0.015114344, J=0.010784681
[105] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.197591126, I=0.262834296, J=0.145873573
[106] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.100471114, I=0.129783917, J=0.074510371
[107] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076184617, I=0.09321304, J=0.06112181
[108] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023686533, I=0.02720178, J=0.020479667
[109] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.041690857, I=0.064091161, J=0.024600137
[110] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.02193928, I=0.031599911, J=0.012276723
[111] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076766068, I=0.094195438, J=0.060691107
[112] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.017871386, I=0.020418995, J=0.015454643
[113] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.070690611, I=0.093364733, J=0.052438801
[114] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073205154, I=0.106518671, J=0.05220167
[115] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045588094, I=0.056800655, J=0.035418004
[116] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.02272029, I=0.026614434, J=0.01940964
[117] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.161343961, I=0.181379838, J=0.14153758
[118] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.071195073, I=0.077481135, J=0.065350571
[119] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.114489213, I=0.137255115, J=0.092912572
[120] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.028978363, I=0.033116878, J=0.0252009
[121] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.129518015, I=0.150525753, J=0.109104891
[122] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120676279, I=0.164603138, J=0.089513773
[123] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039571207, I=0.048558009, J=0.031780137
[124] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024783045, I=0.02864293, J=0.021495352
[125] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.176980522, I=0.231101021, J=0.107335838
[126] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.082432729, I=0.110277554, J=0.057250169
[127] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07539232, I=0.091516472, J=0.060829372
[128] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.021372521, I=0.024384698, J=0.018656748
[129] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.162970375, I=0.214710895, J=0.119626517
[130] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.09062676, I=0.118000462, J=0.068146278
[131] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.083991934, I=0.102510015, J=0.067057404
[132] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022735511, I=0.025873934, J=0.019834223
[133] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.110241281, I=0.13953352, J=0.081768754
[134] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.091437645, I=0.119604836, J=0.068129595
[135] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.062518268, I=0.080710817, J=0.048239353
[136] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.027418349, I=0.031971155, J=0.023565417
[137] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.209950428, I=0.286395175, J=0.138575956
[138] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120183172, I=0.160666519, J=0.081340916
[139] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.098931144, I=0.117421802, J=0.080326906
[140] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.020157276, I=0.023509055, J=0.017038726
[141] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07100874, I=0.111026818, J=0.040378485
[142] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.05117451, I=0.073018, J=0.03303622
[143] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073133486, I=0.091997068, J=0.057396038
[144] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.019914777, I=0.023189873, J=0.017010511
[145] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.01853602, I=0.021287584, J=0.015979482
[146] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.003006903, I=0.003533269, J=0.002536845
[147] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039784035, I=0.050207989, J=0.031511433
[148] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.012725056, I=0.015025536, J=0.010619018
[149] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.158042056, I=0.225268659, J=0.106178246
[150] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.081232922, I=0.110300086, J=0.05578726
[151] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.077206966, I=0.094862157, J=0.061743125
[152] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024000729, I=0.027490091, J=0.020897581
[153] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045244903, I=0.067309093, J=0.028570177
[154] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022324316, I=0.031797515, J=0.013545309
[155] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07670747, I=0.093804034, J=0.061138748
[156] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.017870188, I=0.020458027, J=0.01547195
[157] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.067076695, I=0.088878788, J=0.049017598
[158] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.069259949, I=0.102963981, J=0.048113478
[159] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.045622313, I=0.056683642, J=0.035508953
[160] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.022528682, I=0.02647552, J=0.019168795
[161] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.160052204, I=0.179567658, J=0.140214477
[162] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.06789773, I=0.074053727, J=0.062229924
[163] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.113793634, I=0.137326797, J=0.091527396
[164] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.028025837, I=0.032066657, J=0.02433301
[165] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.127427977, I=0.14805564, J=0.108783222
[166] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.118845606, I=0.163405521, J=0.088081087
[167] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.042011036, I=0.051603828, J=0.033534589
[168] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023673604, I=0.027335091, J=0.020516049
[169] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.18962318, I=0.24510268, J=0.120023205
[170] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.084797675, I=0.111927844, J=0.06019395
[171] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.075802484, I=0.091979566, J=0.061445237
[172] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02132152, I=0.024289109, J=0.018648058
[173] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.155236537, I=0.205263173, J=0.115126583
[174] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085047408, I=0.109937935, J=0.064429342
[175] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085975179, I=0.104127556, J=0.068720282
[176] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023135836, I=0.02644866, J=0.020138921
[177] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.107352275, I=0.134968229, J=0.080253465
[178] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.089027589, I=0.117907995, J=0.065795079
[179] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.062702503, I=0.080263183, J=0.048753085
[180] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.027000816, I=0.031302908, J=0.023119113
[181] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.200329761, I=0.271170587, J=0.137638435
[182] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.112663344, I=0.147965634, J=0.078711214
[183] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.10002088, I=0.118832477, J=0.081157163
[184] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020144219, I=0.023276745, J=0.017157519
[185] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.065004234, I=0.102018964, J=0.036728937
[186] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.047602816, I=0.067271864, J=0.03079526
[187] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.074106752, I=0.093612622, J=0.057671017
[188] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020145009, I=0.023289441, J=0.017056434
[189] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.014866181, I=0.017244032, J=0.012742723
[190] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.002360899, I=0.002784859, J=0.001997934
[191] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.036241817, I=0.045800841, J=0.028630198
[192] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.012672443, I=0.01496409, J=0.010632533
[193] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.157914069, I=0.222670958, J=0.108048851
[194] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.080088522, I=0.107576737, J=0.057047541
[195] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.078575103, I=0.095996537, J=0.062729461
[196] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.024365115, I=0.027929018, J=0.02114458
[197] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.040159466, I=0.062999131, J=0.023472845
[198] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02141117, I=0.030701657, J=0.013104999
[199] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.076884615, I=0.094236053, J=0.06116911
[200] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.017957318, I=0.020481464, J=0.015514168
[201] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.061926008, I=0.083294832, J=0.044594366
[202] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.064598788, I=0.099906873, J=0.043323604
[203] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045350255, I=0.056749033, J=0.035159765
[204] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.022114105, I=0.025950961, J=0.018872214
[205] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.156288903, I=0.174968299, J=0.137077367
[206] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.059166998, I=0.064346974, J=0.054336235
[207] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.112952968, I=0.139146995, J=0.089732244
[208] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026257979, I=0.030199076, J=0.02275931
[209] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.124025244, I=0.143634271, J=0.104707053
[210] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.114182163, I=0.156996931, J=0.083450903
[211] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045097898, I=0.055550029, J=0.035925536
[212] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021475075, I=0.024883964, J=0.018591477
[213] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.199671933, I=0.247460794, J=0.131963072
[214] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.087297703, I=0.112254294, J=0.06355375
[215] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076592381, I=0.093133233, J=0.062002835
[216] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021221868, I=0.024204684, J=0.018555597
[217] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.139373636, I=0.182650007, J=0.103278718
[218] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076095526, I=0.09705611, J=0.058417696
[219] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.089849791, I=0.109248836, J=0.072114859
[220] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023921764, I=0.027244288, J=0.020781845
[221] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.102333435, I=0.127486515, J=0.077599782
[222] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080183858, I=0.106206504, J=0.059492187
[223] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.062971853, I=0.081001483, J=0.048626935
[224] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026166039, I=0.030553856, J=0.022330042
[225] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.195693385, I=0.251128258, J=0.145919771
[226] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.109839742, I=0.137546958, J=0.083614013
[227] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.100906437, I=0.120506309, J=0.082322907
[228] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020085692, I=0.023282236, J=0.017038859
[229] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.06121077, I=0.095290408, J=0.035030698
[230] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.046401562, I=0.064487836, J=0.030828654
[231] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076496263, I=0.095907779, J=0.059298767
[232] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020625348, I=0.023974028, J=0.017557389
[233] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.010713465, I=0.012499673, J=0.009083492
[234] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.001626285, I=0.001933101, J=0.001360372
[235] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.031776405, I=0.041010002, J=0.02449067
[236] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.012781917, I=0.01520372, J=0.010592599
[237] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.15946359, I=0.217811126, J=0.111893256
[238] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080851238, I=0.107141155, J=0.058962479
[239] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080972899, I=0.099445762, J=0.064635627
[240] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.024798561, I=0.028517772, J=0.021206623
[241] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.04088886, I=0.064329096, J=0.024088864
[242] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023269716, I=0.032883653, J=0.014779032
[243] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.078715418, I=0.095680256, J=0.062510588
[244] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.018385164, I=0.021103446, J=0.015788102
[245] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055891986, I=0.077335201, J=0.039472778
[246] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055508861, I=0.093692981, J=0.034457699
[247] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.041391216, I=0.052069608, J=0.032378082
[248] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.021013545, I=0.024498751, J=0.017869854
[249] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.139107481, I=0.156766545, J=0.122088687
[250] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.044755814, I=0.049550628, J=0.040769615
[251] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113047212, I=0.140124691, J=0.090027104
[252] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.022598781, I=0.025885511, J=0.019559852
[253] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113058168, I=0.131255416, J=0.094505365
[254] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.102226966, I=0.145921897, J=0.072145324
[255] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.039028625, I=0.048002623, J=0.031105782
[256] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.016465293, I=0.019014859, J=0.014228924
[257] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.229025456, I=0.274055411, J=0.161701035
[258] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.098579106, I=0.126584101, J=0.073972989
[259] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.077808754, I=0.095431977, J=0.062728432
[260] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.01985131, I=0.022853526, J=0.017311145
[261] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.108166741, I=0.146003174, J=0.078601478
[262] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.070458328, I=0.092653029, J=0.053228692
[263] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.097131675, I=0.117491599, J=0.078031316
[264] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025385449, I=0.028867098, J=0.021967594
[265] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.114360612, I=0.137657111, J=0.092126996
[266] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.083269377, I=0.107870745, J=0.063845372
[267] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.07139199, I=0.091843313, J=0.055563494
[268] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025425449, I=0.029730315, J=0.021794122
[269] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.118060214, I=0.16160298, J=0.081839502
[270] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074586511, I=0.098898159, J=0.053841527
[271] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095510641, I=0.115673187, J=0.076176612
[272] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.019414387, I=0.022649387, J=0.016632821
[273] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.054180635, I=0.082406555, J=0.032288109
[274] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.045353805, I=0.061215278, J=0.031072247
[275] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075648428, I=0.09472847, J=0.060223492
[276] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.020280375, I=0.023673413, J=0.01745217
[277] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.009082664, I=0.010748406, J=0.00767441
[278] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.001307495, I=0.001599619, J=0.001083875
[279] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.031826522, I=0.041545804, J=0.02377485
[280] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.013973765, I=0.016685394, J=0.011517154
[281] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.128916785, I=0.170346802, J=0.093233903
[282] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075069478, I=0.09881087, J=0.057401647
[283] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074750307, I=0.092386374, J=0.059508801
[284] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.023238886, I=0.026686606, J=0.019964924
[285] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.05380122, I=0.086269413, J=0.032182697
[286] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.035878294, I=0.049946033, J=0.024045868
[287] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095248985, I=0.115348622, J=0.076529002
[288] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.02180574, I=0.025028366, J=0.018920739
[289] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.054686595, I=0.076418873, J=0.037684767
[290] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055555533, I=0.095062332, J=0.034355178
[291] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.039931369, I=0.050294395, J=0.031376451
[292] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02072949, I=0.024280545, J=0.017667987
[293] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.13455217, I=0.151308539, J=0.119159504
[294] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.042555862, I=0.047251923, J=0.03879345
[295] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.111222094, I=0.135675077, J=0.088403301
[296] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02182783, I=0.024934387, J=0.018933071
[297] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.108718507, I=0.124591868, J=0.091235562
[298] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.100811289, I=0.145742078, J=0.07023715
[299] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.037373532, I=0.045881587, J=0.029504461
[300] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01645222, I=0.018936404, J=0.014200444
[301] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.232006164, I=0.275851323, J=0.166431986
[302] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.099612237, I=0.128497922, J=0.076069075
[303] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.077749361, I=0.095566546, J=0.062408352
[304] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.019816713, I=0.022809012, J=0.017320663
[305] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113397322, I=0.152606366, J=0.081187349
[306] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.073401651, I=0.096093556, J=0.054755584
[307] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.096152978, I=0.115635834, J=0.077885454
[308] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.025146775, I=0.028587948, J=0.021930822
[309] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113454755, I=0.138309115, J=0.090299263
[310] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.082710157, I=0.106349588, J=0.061944891
[311] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072243875, I=0.09318909, J=0.056288929
[312] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02521327, I=0.029498692, J=0.021521681
[313] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113455526, I=0.161516722, J=0.077884851
[314] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072221354, I=0.097500866, J=0.051071557
[315] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.094234906, I=0.112431866, J=0.076146049
[316] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01927789, I=0.022392621, J=0.016408396
[317] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055303262, I=0.083315486, J=0.033165937
[318] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.046258731, I=0.063227992, J=0.031749614
[319] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.075951167, I=0.094163077, J=0.061257539
[320] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.020237062, I=0.023497231, J=0.017511874
[321] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.008942305, I=0.010491726, J=0.007597651
[322] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.001240041, I=0.00149961, J=0.001041218
[323] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.031786181, I=0.041432718, J=0.023399655
[324] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.014040039, I=0.016762185, J=0.011695843
[325] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.129939715, I=0.173898654, J=0.093837538
[326] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.074176966, I=0.097677103, J=0.056273813
[327] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072879605, I=0.08939886, J=0.058182193
[328] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022741235, I=0.025990382, J=0.019713442
[329] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.061323878, I=0.097082764, J=0.036776989
[330] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.040349559, I=0.055609757, J=0.026892677
[331] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.095620267, I=0.114445847, J=0.076959314
[332] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022189618, I=0.025312865, J=0.019290272
[333] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.051993409, I=0.072743441, J=0.034820343
[334] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.055689477, I=0.098790715, J=0.033645932
[335] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.036397409, I=0.045360441, J=0.028453656
[336] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020094511, I=0.023456928, J=0.017155981
[337] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.12592931, I=0.141947096, J=0.111228874
[338] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.038370034, I=0.042315924, J=0.034883407
[339] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.103802409, I=0.127567575, J=0.081619396
[340] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020111985, I=0.02294601, J=0.017310599
[341] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.098920468, I=0.115202281, J=0.081968715
[342] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091616659, I=0.137606819, J=0.062409516
[343] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.033172621, I=0.041389581, J=0.025907874
[344] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.017092598, I=0.019663147, J=0.014821581
[345] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.216179656, I=0.25951749, J=0.15547449
[346] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.094258402, I=0.122114602, J=0.071719563
[347] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07692722, I=0.095732789, J=0.061270243
[348] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019740421, I=0.022743783, J=0.017214195
[349] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.101464556, I=0.13824787, J=0.069625817
[350] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07243416, I=0.095554503, J=0.053109965
[351] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.089659229, I=0.10911905, J=0.071650036
[352] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.024215059, I=0.02768415, J=0.021020568
[353] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.106839226, I=0.133410334, J=0.082060794
[354] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.079141741, I=0.103617295, J=0.059063951
[355] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.074083132, I=0.095507991, J=0.058023965
[356] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.02472548, I=0.028844968, J=0.021229085
[357] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.104323854, I=0.158122724, J=0.06620386
[358] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.066983262, I=0.092614389, J=0.044427694
[359] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091388911, I=0.1105976, J=0.072832516
[360] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019002592, I=0.02207688, J=0.01629725
[361] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068523288, I=0.104515319, J=0.042326109
[362] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.054841219, I=0.075667744, J=0.038359788
[363] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.078244492, I=0.097556276, J=0.062248519
[364] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020291178, I=0.023611906, J=0.017601655
[365] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.008133311, I=0.009489959, J=0.006852762
[366] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.001070321, I=0.001290531, J=0.000896636
[367] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.031591749, I=0.041721393, J=0.022889017
[368] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.014078455, I=0.016790888, J=0.011694529
[369] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.130318866, I=0.177067406, J=0.091744679
[370] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.072241662, I=0.094271423, J=0.054686251
[371] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068580146, I=0.085010272, J=0.054214253
[372] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.021549366, I=0.024848617, J=0.018594287
[373] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.060416534, I=0.100340388, J=0.035208718
[374] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.04165454, I=0.056931483, J=0.026574675
[375] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.095501174, I=0.116059745, J=0.0754505
[376] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.022770446, I=0.026174632, J=0.019757396
[377] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.051778033, I=0.072663424, J=0.033880862
[378] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.054459504, I=0.098707149, J=0.032506629
[379] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.035068721, I=0.043742368, J=0.027446655
[380] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019854928, I=0.022996715, J=0.01686033
[381] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.124465004, I=0.141327394, J=0.10837554
[382] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.037009416, I=0.040705928, J=0.033721181
[383] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099555801, I=0.123142603, J=0.07704086
[384] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019256562, I=0.022041774, J=0.016618465
[385] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.091675183, I=0.10886018, J=0.074347823
[386] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.087064205, I=0.133551949, J=0.057836145
[387] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031282658, I=0.039490082, J=0.024215793
[388] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.017453579, I=0.020022464, J=0.015128854
[389] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.203790082, I=0.244619767, J=0.146173746
[390] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090284349, I=0.118099253, J=0.068439553
[391] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.076672128, I=0.095465837, J=0.060801224
[392] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019729512, I=0.022768812, J=0.017189863
[393] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099351906, I=0.136574708, J=0.067675663
[394] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.072305455, I=0.095957746, J=0.052279863
[395] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.086246632, I=0.10561109, J=0.067558626
[396] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02367007, I=0.027163758, J=0.020417378
[397] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.102817795, I=0.128967342, J=0.078283962
[398] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.077378161, I=0.101364719, J=0.057477681
[399] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.074685721, I=0.09675108, J=0.058065777
[400] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.024485706, I=0.028859982, J=0.020806942
[401] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.111042993, I=0.167964324, J=0.068973065
[402] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.068443398, I=0.09510535, J=0.04484576
[403] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090293338, I=0.11095038, J=0.071722378
[404] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.018889919, I=0.021859808, J=0.016242293
[405] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.0719084, I=0.106309744, J=0.044375743
[406] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.057546268, I=0.079317778, J=0.040097445
[407] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.079226298, I=0.098567981, J=0.063201643
[408] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02031247, I=0.023512857, J=0.017543665
[409] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.00758965, I=0.008908265, J=0.006361135
[410] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.000984511, I=0.001182504, J=0.000819109
[411] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031618417, I=0.042121545, J=0.023104343
[412] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.014124146, I=0.016835857, J=0.011753949
[413] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.132103561, I=0.179436546, J=0.094096057
[414] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.071274441, I=0.093399068, J=0.053056881
[415] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.066862274, I=0.083841628, J=0.052268698
[416] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.020999542, I=0.024129705, J=0.018083543
[417] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.055881244, I=0.097199725, J=0.031354265
[418] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.040364499, I=0.055234119, J=0.0251987
[419] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.095492923, I=0.117723595, J=0.075357241
[420] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.022921558, I=0.026488842, J=0.019924739
[421] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.055101699, I=0.07727607, J=0.035745794
[422] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054629788, I=0.100512532, J=0.032296391
[423] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.034554717, I=0.043498706, J=0.026857217
[424] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019704898, I=0.023032166, J=0.016794114
[425] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.121247725, I=0.137934001, J=0.105619857
[426] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.035419269, I=0.039442775, J=0.032225979
[427] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096234784, I=0.120479936, J=0.073807316
[428] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018454378, I=0.021215166, J=0.015886859
[429] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.083576077, I=0.102950144, J=0.067740129
[430] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.08372176, I=0.130485633, J=0.053596572
[431] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.029910835, I=0.03799562, J=0.023012564
[432] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01762819, I=0.020275144, J=0.015252292
[433] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.191857031, I=0.232722851, J=0.137677336
[434] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.086877618, I=0.115384839, J=0.065564857
[435] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07669649, I=0.09604857, J=0.060391484
[436] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019763055, I=0.022810444, J=0.017211612
[437] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.099691052, I=0.138935748, J=0.068462281
[438] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.072376227, I=0.097354769, J=0.051742683
[439] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.084780743, I=0.105841609, J=0.065993625
[440] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023399381, I=0.026956878, J=0.020210672
[441] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.100200608, I=0.128030373, J=0.07568576
[442] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.075696417, I=0.09883813, J=0.055536317
[443] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.074940327, I=0.096452537, J=0.05799259
[444] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.024301692, I=0.0285668, J=0.020770018
[445] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.108060465, I=0.171253056, J=0.065645071
[446] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.066910988, I=0.094121804, J=0.042969616
[447] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.089934598, I=0.111265605, J=0.070641906
[448] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018877681, I=0.021964895, J=0.016098802
[449] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.068257959, I=0.105963022, J=0.040441823
[450] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.056392769, I=0.078939153, J=0.039043582
[451] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.079311679, I=0.100141627, J=0.062812927
[452] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020232018, I=0.023455383, J=0.017339252
[453] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.007686538, I=0.009141472, J=0.006386677
[454] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.000960235, I=0.001159829, J=0.00079065
[455] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.031828223, I=0.042778031, J=0.022482149
[456] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01420081, I=0.016959749, J=0.011797567
[457] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.133545092, I=0.181484853, J=0.09492289
[458] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07041716, I=0.092361674, J=0.051601182
[459] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.065743622, I=0.082655656, J=0.050928551
[460] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020639222, I=0.023827617, J=0.017539391
[461] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054868134, I=0.09626832, J=0.029829866
[462] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.03984316, I=0.054460543, J=0.024287616
[463] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096443178, I=0.120677388, J=0.074578596
[464] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023165535, I=0.026559163, J=0.020013433
[465] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.053628109, I=0.075383911, J=0.035098147
[466] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054070939, I=0.100770258, J=0.031280112
[467] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.035762075, I=0.044697368, J=0.02787242
[468] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.01995611, I=0.023254972, J=0.017043282
[469] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.119633632, I=0.137432532, J=0.102862062
[470] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.034535494, I=0.038366631, J=0.031322825
[471] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.093765271, I=0.116498801, J=0.073466487
[472] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017530814, I=0.020075238, J=0.015125982
[473] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080501084, I=0.098978967, J=0.065191239
[474] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080953013, I=0.126547595, J=0.051152088
[475] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.028925129, I=0.037151245, J=0.022122386
[476] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017625521, I=0.020241468, J=0.015221005
[477] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.179252917, I=0.218947654, J=0.124971633
[478] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.083442819, I=0.111598473, J=0.062607551
[479] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.076746871, I=0.097469623, J=0.06064273
[480] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019901702, I=0.023002088, J=0.017328122
[481] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097860271, I=0.137554328, J=0.065481612
[482] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.071991358, I=0.097731848, J=0.05119007
[483] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.08504405, I=0.105422258, J=0.065838209
[484] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023633428, I=0.027130897, J=0.020330293
[485] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.096074445, I=0.122435685, J=0.071652799
[486] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.073763695, I=0.098293502, J=0.053826839
[487] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.074383116, I=0.096050595, J=0.056576124
[488] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.024567848, I=0.028746211, J=0.02107349
[489] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.101159186, I=0.164814929, J=0.060057059
[490] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063728956, I=0.09129887, J=0.040252175
[491] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.090392036, I=0.111978226, J=0.070443434
[492] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019260343, I=0.022341295, J=0.016509274
[493] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063434577, I=0.098825497, J=0.036982787
[494] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054418343, I=0.077532562, J=0.037140677
[495] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.075732814, I=0.095309379, J=0.060317501
[496] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020049929, I=0.023188911, J=0.017323145
[497] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.007841754, I=0.009451285, J=0.006524133
[498] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.00094138, I=0.001152461, J=0.000779012
[499] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.033565093, I=0.045267987, J=0.023993042
[500] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.014526193, I=0.017251416, J=0.012137861
[501] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.138224573, I=0.186366419, J=0.09729164
[502] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.07022123, I=0.093020592, J=0.051604453
[503] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.06519853, I=0.082746104, J=0.050441925
[504] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020425102, I=0.023509994, J=0.017406767
[505] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.055037272, I=0.096913652, J=0.030695065
[506] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.039743121, I=0.054031654, J=0.023887746
[507] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097858504, I=0.122122072, J=0.075958272
[508] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023621725, I=0.027132305, J=0.0205038
[509] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.052212647, I=0.075795113, J=0.033331869
[510] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048876008, I=0.096562704, J=0.026642871
[511] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.043804082, I=0.056728013, J=0.032280259
[512] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020518637, I=0.024005607, J=0.017531193
[513] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.110346134, I=0.133551744, J=0.091411077
[514] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.03104269, I=0.03431454, J=0.028129454
[515] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091934991, I=0.116780355, J=0.069889209
[516] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.016582947, I=0.019271417, J=0.014282738
[517] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076486187, I=0.092748802, J=0.062021941
[518] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.07472277, I=0.120476949, J=0.046605372
[519] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.02801721, I=0.036408515, J=0.021081799
[520] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.017499559, I=0.020146983, J=0.015206833
[521] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.1734761, I=0.215723008, J=0.119613401
[522] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076547203, I=0.104580723, J=0.056694169
[523] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.077351308, I=0.098343831, J=0.060979035
[524] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020504013, I=0.0238379, J=0.017826096
[525] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.102833419, I=0.145524702, J=0.068838742
[526] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.072997811, I=0.099726968, J=0.05077567
[527] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.087861418, I=0.111695748, J=0.066617815
[528] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024777567, I=0.028572196, J=0.021130102
[529] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08696615, I=0.113518861, J=0.063232488
[530] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.067674511, I=0.091634317, J=0.047808561
[531] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.06343868, I=0.083693469, J=0.047498923
[532] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024650257, I=0.028756987, J=0.020985703
[533] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.092390896, I=0.153556328, J=0.051828483
[534] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.056884596, I=0.083583817, J=0.033955237
[535] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091904941, I=0.117594636, J=0.070968819
[536] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020539161, I=0.024129911, J=0.017511664
[537] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.051793404, I=0.08336864, J=0.028895467
[538] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048291682, I=0.07081211, J=0.031069871
[539] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08474427, I=0.105771321, J=0.065692898
[540] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.022547719, I=0.026408449, J=0.019337969
[541] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.007869972, I=0.01006477, J=0.006241748
[542] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.000828367, I=0.001034369, J=0.000671697
[543] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.035604457, I=0.048446034, J=0.025516153
[544] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.014598322, I=0.017613885, J=0.012192362
[545] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.123547239, I=0.169560572, J=0.083840362
[546] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.061825824, I=0.085632593, J=0.044883785
[547] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.071430956, I=0.091100638, J=0.054930315
[548] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.021480939, I=0.02480867, J=0.018516177
[549] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.050063108, I=0.09172966, J=0.027100263
[550] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.038231293, I=0.052517727, J=0.022503298
[551] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.100250146, I=0.127507595, J=0.076275232
[552] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024508313, I=0.028457904, J=0.021200463
```
