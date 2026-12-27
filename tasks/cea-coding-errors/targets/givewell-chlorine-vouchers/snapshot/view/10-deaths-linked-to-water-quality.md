# Deaths linked to water quality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustment for proportion of deaths linked to water quality"
[3] B="Kenya" | C="Uganda" | D="Malawi" | E="Low SDI countries"
[5] A="Percent of total mortality attributed to enteric infections in 2019"
    B  =SUMIFS($H$25:$H$696, $B$25:$B$696, "Kenya", $G$25:$G$696, 2019, $A$25:$A$696, "deaths", $D$25:$D$696, "All Ages", $E$25:$E$696, "Enteric infections")   <- as written in B5  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.076547203
    C  =SUMIFS($H$25:$H$696, $B$25:$B$696, "Uganda", $G$25:$G$696, 2019, $A$25:$A$696, "deaths", $D$25:$D$696, "All Ages", $E$25:$E$696, "Enteric infections")   <- as written in C5  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.048291682
    D  =SUMIFS($H$25:$H$696, $B$25:$B$696, "Malawi", $G$25:$G$696, 2019, $A$25:$A$696, "deaths", $D$25:$D$696, "All Ages", $E$25:$E$696, "Enteric infections")   <- as written in D5  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.072997811
    E  =SUMIFS($H$25:$H$696, $B$25:$B$696, "Low SDI", $G$25:$G$696, 2019, $A$25:$A$696, "deaths", $D$25:$D$696, "All Ages", $E$25:$E$696, "Enteric infections")   <- as written in E5  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.099554197
[6] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs beneficiaries" [note]
    B:E  =B5/$D18   <- as written in B6  fmt 0.00
        values: B=1.159835444, C=0.7317106598, D=1.106055417, E=1.508435079
[10] A="Calculations for adjustment by total deaths attributed to enteric infections"
[12] A="Trial" | B="Location" | C="Year conducted" | D="% deaths attributed to diarrhea (GBD)" | E="Weight in meta-analysis"
[13] A="Reller 2003" | B="Guatemala" | C="2001-2002"
    D  =(SUMIFS(H$25:H$696, B$25:B$696, "Guatemala", G$25:G$696, 2001, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections")+SUMIFS(H$25:H$696, B$25:B$696, "Guatemala", G$25:G$696, 2002, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections"))/2   <- as written in D13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0725902165
    E  ='Mortality effect size'!Q5   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02053813472
[14] A="Boisson 2013" | B="India" | C="2010-2011"
    D  =(SUMIFS(H$25:H$696, B$25:B$696, "India", G$25:G$696, 2010, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections")+SUMIFS(H$25:H$696, B$25:B$696, "India", G$25:G$696, 2011, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections"))/2   <- as written in D14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.1015191275
    E  ='Mortality effect size'!Q6   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0129467747
[15] A="Luby 2018" | B="Bangladesh" | C="2013-2014" [note]
    D  =(SUMIFS(H$25:H$696, B$25:B$696, "Bangladesh", G$25:G$696, 2013, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections")+SUMIFS(H$25:H$696, B$25:B$696, "Bangladesh", G$25:G$696, 2014, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections"))/2   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0550744905
    E  ='Mortality effect size'!Q7   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2860315298
[16] A="Null 2018" | B="Kenya" | C="2014-2016" [note]
    D  =SUMIFS(H$25:H$696, B$25:B$696, "Kenya", G$25:G$696, 2015, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections")   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.086877618
    E  ='Mortality effect size'!Q8   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.4275814251
[17] A="Humphrey 2019" | B="Zimbabwe" | C="2013-2016" [note]
    D  =(SUMIFS(H$25:H$696, B$25:B$696, "Zimbabwe", G$25:G$696, 2013, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections")+SUMIFS(H$25:H$696, B$25:B$696, "Zimbabwe", G$25:G$696, 2016, A$25:A$696, "deaths", D$25:D$696, "All Ages", E$25:E$696, "Enteric infections"))/2   <- as written in D17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.0406988305
    E  ='Mortality effect size'!Q9   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2529021356
[18] A="Weighted average"
    D  =SUMPRODUCT(D13:D17,E13:E17)   <- as written in D18  fmt 0.0%
        values: D=0.06599833056
[22] A="GBD raw data" [note]
[24] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[25] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.898714703, I=0.938449528, J=0.862466366
[26] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.690132449, I=0.715357863, J=0.662173871
[27] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.18305575, I=0.218801626, J=0.153719231
[28] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.165366566, I=0.185362692, J=0.146276909
[29] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.168718264, I=0.204115186, J=0.133109426
[30] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.137329019, I=0.173163444, J=0.104583245
[31] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.174769132, I=0.20598401, J=0.148957791
[32] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.155642938, I=0.172605071, J=0.139154112
[33] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.164776967, I=0.198957966, J=0.128655392
[34] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.128478628, I=0.159735361, J=0.099752665
[35] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.899369047, I=0.936326619, J=0.863262543
[36] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.678178648, I=0.702568705, J=0.652196074
[37] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.896905126, I=0.933931897, J=0.86094345
[38] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.671283575, I=0.695654244, J=0.644870368
[39] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.173023496, I=0.2023879, J=0.147765979
[40] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.153214862, I=0.169024852, J=0.137452753
[41] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.163579047, I=0.196841451, J=0.129057556
[42] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.125850238, I=0.154862159, J=0.099420156
[43] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.894767839, I=0.931788809, J=0.859132114
[44] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.665659062, I=0.688861771, J=0.640252517
[45] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.171330601, I=0.200369282, J=0.147139197
[46] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.151308862, I=0.16602293, J=0.135979056
[47] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.161396134, I=0.193360323, J=0.126858268
[48] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.123419942, I=0.152360288, J=0.099146412
[49] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.889489622, I=0.926938918, J=0.855410073
[50] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.652587052, I=0.675073225, J=0.629548068
[51] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.168422415, I=0.195287742, J=0.146023113
[52] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.147928231, I=0.161249789, J=0.134431263
[53] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.160469517, I=0.190123699, J=0.128405606
[54] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.120568841, I=0.147601486, J=0.098529644
[55] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.872829312, I=0.907390809, J=0.838029453
[56] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.593463707, I=0.616992294, J=0.569435212
[57] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.877360472, I=0.911287895, J=0.842739003
[58] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.601106632, I=0.625568639, J=0.576343657
[59] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.159822607, I=0.181143143, J=0.139107431
[60] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.137347481, I=0.148176691, J=0.125895318
[61] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.155692849, I=0.179678239, J=0.128835677
[62] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.11270262, I=0.137047107, J=0.094365034
[63] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.158408385, I=0.179812999, J=0.137689929
[64] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.138993609, I=0.149961199, J=0.127440236
[65] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.154458071, I=0.177755583, J=0.127378716
[66] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.114055879, I=0.138877, J=0.094708496
[67] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.869808103, I=0.903388156, J=0.834409363
[68] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.576385641, I=0.602708652, J=0.54982048
[69] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.15985884, I=0.180470199, J=0.139546689
[70] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.138951153, I=0.149567975, J=0.127758105
[71] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.149011278, I=0.171728403, J=0.123233925
[72] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.108958361, I=0.135232231, J=0.089547449
[73] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.160914065, I=0.180639376, J=0.140132769
[74] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.138904274, I=0.149275676, J=0.127303008
[75] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.147458222, I=0.170440782, J=0.122695604
[76] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.106964653, I=0.132414643, J=0.087397708
[77] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.866398703, I=0.900636844, J=0.831370377
[78] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.566096826, I=0.592828978, J=0.540861636
[79] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.861491841, I=0.895863892, J=0.826468957
[80] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.552593868, I=0.579616457, J=0.52582506
[81] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.161119486, I=0.180945848, J=0.139379104
[82] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.138021127, I=0.148740624, J=0.126563053
[83] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.146158644, I=0.169905473, J=0.120878062
[84] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.105424615, I=0.131194606, J=0.085555442
[85] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.160417657, I=0.179446116, J=0.139272977
[86] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.136824538, I=0.147244898, J=0.126107799
[87] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.148505783, I=0.1728938, J=0.122758038
[88] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.105452903, I=0.131258485, J=0.085266384
[89] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.859692376, I=0.893607043, J=0.823626486
[90] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.541739864, I=0.569504059, J=0.514328822
[91] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.853725601, I=0.885248485, J=0.820614665
[92] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.507600424, I=0.539801921, J=0.476672386
[93] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.152427905, I=0.169448273, J=0.132541094
[94] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.130200132, I=0.139961579, J=0.120038913
[95] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.144913409, I=0.170758007, J=0.11805844
[96] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.099554197, I=0.125351025, J=0.078955164
[97] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.687996149, I=0.708116883, J=0.667840097
[98] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.330424119, I=0.358072709, J=0.303117921
[99] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.044396591, I=0.052115036, J=0.036869464
[100] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.029726279, I=0.033247268, J=0.026594332
[101] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.067558438, I=0.081085104, J=0.055560821
[102] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025172064, I=0.028918077, J=0.021907861
[103] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.687694481, I=0.707273972, J=0.667224765
[104] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.323977049, I=0.350655133, J=0.296864716
[105] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.042058067, I=0.049423838, J=0.03528585
[106] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.028751191, I=0.032203566, J=0.025668147
[107] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.068677523, I=0.081486872, J=0.056970732
[108] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.024782591, I=0.02835562, J=0.021617234
[109] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.68670209, I=0.706322763, J=0.665975528
[110] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.32120622, I=0.347947841, J=0.294130851
[111] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.041045287, I=0.04818479, J=0.034323976
[112] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.028198338, I=0.031591416, J=0.025167297
[113] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.070126051, I=0.083052184, J=0.058074275
[114] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.024459759, I=0.027934517, J=0.021333948
[115] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.041564215, I=0.048643813, J=0.034748721
[116] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.028486726, I=0.031932187, J=0.025408106
[117] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.069411756, I=0.08209167, J=0.057424575
[118] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024635995, I=0.02815006, J=0.021488312
[119] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.685722785, I=0.704863534, J=0.665187972
[120] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.318269387, I=0.344983997, J=0.291382076
[121] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.040147904, I=0.046967141, J=0.033466549
[122] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.027675715, I=0.03108445, J=0.024681457
[123] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.070909299, I=0.083777804, J=0.058847288
[124] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.024081095, I=0.02746694, J=0.021024616
[125] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.683296651, I=0.702966828, J=0.662477909
[126] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.31233751, I=0.339165732, J=0.285497395
[127] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.671553162, I=0.690821306, J=0.650130843
[128] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.290084874, I=0.316584062, J=0.263127605
[129] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.038937193, I=0.046094118, J=0.032194671
[130] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.026373454, I=0.029747759, J=0.023485528
[131] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.069937494, I=0.083099619, J=0.057650314
[132] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.023159199, I=0.026437146, J=0.020146358
[133] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.038936676, I=0.046267563, J=0.032212567
[134] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.026206056, I=0.029551757, J=0.023321751
[135] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.069793825, I=0.083326812, J=0.057587189
[136] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.023106303, I=0.026340726, J=0.020058263
[137] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.670900262, I=0.690193096, J=0.649381328
[138] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.287588652, I=0.314129966, J=0.26073799
[139] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.669352812, I=0.68858581, J=0.647763618
[140] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.282641818, I=0.308742349, J=0.255976551
[141] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.039146466, I=0.046448858, J=0.032388578
[142] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.025881575, I=0.029212414, J=0.022923844
[143] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.069245378, I=0.082915127, J=0.057214563
[144] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.023094026, I=0.026409627, J=0.020128424
[145] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.668567317, I=0.688277704, J=0.64745978
[146] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.280258372, I=0.30572739, J=0.253875935
[147] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.039197514, I=0.046708557, J=0.032369354
[148] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.025714083, I=0.029087611, J=0.022743705
[149] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.068855522, I=0.082738984, J=0.056690811
[150] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.023074764, I=0.026514948, J=0.02009197
[151] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.667421776, I=0.687009272, J=0.646395141
[152] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.277814229, I=0.302871458, J=0.251737591
[153] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.039101541, I=0.046765221, J=0.032127032
[154] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.025540948, I=0.028908493, J=0.022653481
[155] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.068422614, I=0.082286065, J=0.056054229
[156] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.02300633, I=0.026503875, J=0.020041689
[157] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.665963259, I=0.685977031, J=0.645689115
[158] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.274879638, I=0.299697945, J=0.249462275
[159] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.038835041, I=0.046543545, J=0.031905359
[160] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.02529244, I=0.028610734, J=0.022328683
[161] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.06741207, I=0.081601132, J=0.054709199
[162] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023040099, I=0.026689383, J=0.020050127
[163] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.659516141, I=0.679890955, J=0.638237282
[164] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.263735408, I=0.2881245, J=0.238173226
[165] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.03877033, I=0.047124891, J=0.031293192
[166] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.024537404, I=0.027914176, J=0.021631434
[167] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.066822559, I=0.082417521, J=0.053885443
[168] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.023586505, I=0.027433267, J=0.020453829
[169] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.117682713, I=0.147003699, J=0.091416931
[170] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.100542195, I=0.129911741, J=0.079671727
[171] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.051674175, I=0.064419699, J=0.040822959
[172] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025549862, I=0.029879862, J=0.02191678
[173] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.182504045, I=0.201262698, J=0.163492607
[174] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.096265637, I=0.103665428, J=0.089011577
[175] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.121018418, I=0.143137005, J=0.098830805
[176] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034842165, I=0.039632463, J=0.030389339
[177] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.139588793, I=0.168272556, J=0.112220266
[178] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.135671093, I=0.179502932, J=0.099788584
[179] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034721126, I=0.043053417, J=0.027785461
[180] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025576731, I=0.029557152, J=0.022181372
[181] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.195761336, I=0.258989494, J=0.125072261
[182] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.105306439, I=0.140895274, J=0.071787443
[183] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077567066, I=0.094879524, J=0.063033948
[184] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.022523422, I=0.025725227, J=0.019714208
[185] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161778883, I=0.221077739, J=0.113219697
[186] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.10674014, I=0.141510079, J=0.077046982
[187] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.07982301, I=0.097723178, J=0.064865517
[188] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.02180962, I=0.024701569, J=0.018946378
[189] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.124956822, I=0.165366272, J=0.08940159
[190] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.107766129, I=0.142464914, J=0.078595339
[191] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.06962381, I=0.087612999, J=0.053359805
[192] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.030426118, I=0.035547586, J=0.026035253
[193] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.266453055, I=0.353275765, J=0.17478085
[194] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161780387, I=0.225910713, J=0.101310025
[195] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.087664566, I=0.103970525, J=0.070788155
[196] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.021427779, I=0.025490728, J=0.017982766
[197] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.101904803, I=0.164847565, J=0.054098044
[198] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.068213967, I=0.10063103, J=0.041954506
[199] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077670361, I=0.097366031, J=0.060547815
[200] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.020510314, I=0.023898927, J=0.017357088
[201] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.067925536, I=0.075758399, J=0.060896821
[202] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.014405228, I=0.016580971, J=0.012456326
[203] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.047863916, I=0.060672374, J=0.037788284
[204] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.012799849, I=0.01493757, J=0.01083831
[205] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.152181872, I=0.21802433, J=0.098345505
[206] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.093091213, I=0.128919616, J=0.061423529
[207] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.085598793, I=0.101238828, J=0.069761501
[208] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.024397538, I=0.027573224, J=0.02124355
[209] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.042950501, I=0.065679758, J=0.025797698
[210] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.027276064, I=0.042104325, J=0.01410412
[211] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.081674032, I=0.101901682, J=0.06277384
[212] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.019616594, I=0.022889393, J=0.016752851
[213] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07500268, I=0.097205767, J=0.05585102
[214] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076758024, I=0.109200061, J=0.055682902
[215] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.045754979, I=0.057299903, J=0.035957652
[216] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022919418, I=0.026770631, J=0.019646147
[217] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.163644248, I=0.18459277, J=0.14268145
[218] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07398536, I=0.080422237, J=0.067837346
[219] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.115286985, I=0.138569738, J=0.093397817
[220] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.029920331, I=0.034150593, J=0.026046501
[221] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.131821204, I=0.154151687, J=0.111264589
[222] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.123545961, I=0.168161356, J=0.09116009
[223] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.037436785, I=0.046120015, J=0.030056935
[224] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.025655736, I=0.029641508, J=0.022231144
[225] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.182127961, I=0.240535612, J=0.110608565
[226] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.08553852, I=0.114804063, J=0.058492439
[227] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075124539, I=0.091091528, J=0.060713474
[228] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.021438461, I=0.024395682, J=0.018728954
[229] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.170528723, I=0.225072686, J=0.127671112
[230] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.095913477, I=0.124787861, J=0.071869642
[231] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.082163875, I=0.100606724, J=0.065855936
[232] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022370459, I=0.025727361, J=0.01948062
[233] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.113398296, I=0.144120407, J=0.084258446
[234] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.09401899, I=0.121965243, J=0.069631981
[235] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.06240874, I=0.079877268, J=0.048574216
[236] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.027811851, I=0.032489287, J=0.023868671
[237] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.220636441, I=0.304897294, J=0.141599954
[238] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.126059318, I=0.171525068, J=0.082791841
[239] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.097609712, I=0.116638247, J=0.079428551
[240] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.020155889, I=0.023498621, J=0.016942299
[241] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075527573, I=0.117892568, J=0.042731575
[242] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.054065314, I=0.077155075, J=0.034165096
[243] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.072264398, I=0.090945452, J=0.055944107
[244] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.019728642, I=0.023096024, J=0.016693105
[245] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023110669, I=0.026504409, J=0.020033612
[246] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.003906327, I=0.004560273, J=0.003318902
[247] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.042940593, I=0.054167961, J=0.033536357
[248] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.012813877, I=0.015114344, J=0.010784681
[249] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.197591126, I=0.262834296, J=0.145873573
[250] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.100471114, I=0.129783917, J=0.074510371
[251] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076184617, I=0.09321304, J=0.06112181
[252] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023686533, I=0.02720178, J=0.020479667
[253] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.041690857, I=0.064091161, J=0.024600137
[254] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.02193928, I=0.031599911, J=0.012276723
[255] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076766068, I=0.094195438, J=0.060691107
[256] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.017871386, I=0.020418995, J=0.015454643
[257] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.070690611, I=0.093364733, J=0.052438801
[258] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073205154, I=0.106518671, J=0.05220167
[259] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045588094, I=0.056800655, J=0.035418004
[260] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.02272029, I=0.026614434, J=0.01940964
[261] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.161343961, I=0.181379838, J=0.14153758
[262] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.071195073, I=0.077481135, J=0.065350571
[263] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.114489213, I=0.137255115, J=0.092912572
[264] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.028978363, I=0.033116878, J=0.0252009
[265] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.129518015, I=0.150525753, J=0.109104891
[266] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120676279, I=0.164603138, J=0.089513773
[267] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039571207, I=0.048558009, J=0.031780137
[268] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024783045, I=0.02864293, J=0.021495352
[269] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.176980522, I=0.231101021, J=0.107335838
[270] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.082432729, I=0.110277554, J=0.057250169
[271] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07539232, I=0.091516472, J=0.060829372
[272] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.021372521, I=0.024384698, J=0.018656748
[273] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.162970375, I=0.214710895, J=0.119626517
[274] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.09062676, I=0.118000462, J=0.068146278
[275] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.083991934, I=0.102510015, J=0.067057404
[276] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022735511, I=0.025873934, J=0.019834223
[277] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.110241281, I=0.13953352, J=0.081768754
[278] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.091437645, I=0.119604836, J=0.068129595
[279] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.062518268, I=0.080710817, J=0.048239353
[280] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.027418349, I=0.031971155, J=0.023565417
[281] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.209950428, I=0.286395175, J=0.138575956
[282] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120183172, I=0.160666519, J=0.081340916
[283] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.098931144, I=0.117421802, J=0.080326906
[284] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.020157276, I=0.023509055, J=0.017038726
[285] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07100874, I=0.111026818, J=0.040378485
[286] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.05117451, I=0.073018, J=0.03303622
[287] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073133486, I=0.091997068, J=0.057396038
[288] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.019914777, I=0.023189873, J=0.017010511
[289] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.01853602, I=0.021287584, J=0.015979482
[290] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.003006903, I=0.003533269, J=0.002536845
[291] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039784035, I=0.050207989, J=0.031511433
[292] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.012725056, I=0.015025536, J=0.010619018
[293] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.158042056, I=0.225268659, J=0.106178246
[294] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.081232922, I=0.110300086, J=0.05578726
[295] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.077206966, I=0.094862157, J=0.061743125
[296] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024000729, I=0.027490091, J=0.020897581
[297] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045244903, I=0.067309093, J=0.028570177
[298] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022324316, I=0.031797515, J=0.013545309
[299] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07670747, I=0.093804034, J=0.061138748
[300] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.017870188, I=0.020458027, J=0.01547195
[301] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.067076695, I=0.088878788, J=0.049017598
[302] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.069259949, I=0.102963981, J=0.048113478
[303] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.045622313, I=0.056683642, J=0.035508953
[304] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.022528682, I=0.02647552, J=0.019168795
[305] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.160052204, I=0.179567658, J=0.140214477
[306] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.06789773, I=0.074053727, J=0.062229924
[307] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.113793634, I=0.137326797, J=0.091527396
[308] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.028025837, I=0.032066657, J=0.02433301
[309] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.127427977, I=0.14805564, J=0.108783222
[310] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.118845606, I=0.163405521, J=0.088081087
[311] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.042011036, I=0.051603828, J=0.033534589
[312] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023673604, I=0.027335091, J=0.020516049
[313] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.18962318, I=0.24510268, J=0.120023205
[314] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.084797675, I=0.111927844, J=0.06019395
[315] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.075802484, I=0.091979566, J=0.061445237
[316] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02132152, I=0.024289109, J=0.018648058
[317] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.155236537, I=0.205263173, J=0.115126583
[318] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085047408, I=0.109937935, J=0.064429342
[319] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085975179, I=0.104127556, J=0.068720282
[320] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023135836, I=0.02644866, J=0.020138921
[321] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.107352275, I=0.134968229, J=0.080253465
[322] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.089027589, I=0.117907995, J=0.065795079
[323] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.062702503, I=0.080263183, J=0.048753085
[324] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.027000816, I=0.031302908, J=0.023119113
[325] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.200329761, I=0.271170587, J=0.137638435
[326] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.112663344, I=0.147965634, J=0.078711214
[327] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.10002088, I=0.118832477, J=0.081157163
[328] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020144219, I=0.023276745, J=0.017157519
[329] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.065004234, I=0.102018964, J=0.036728937
[330] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.047602816, I=0.067271864, J=0.03079526
[331] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.074106752, I=0.093612622, J=0.057671017
[332] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020145009, I=0.023289441, J=0.017056434
[333] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.014866181, I=0.017244032, J=0.012742723
[334] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.002360899, I=0.002784859, J=0.001997934
[335] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.036241817, I=0.045800841, J=0.028630198
[336] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.012672443, I=0.01496409, J=0.010632533
[337] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.157914069, I=0.222670958, J=0.108048851
[338] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.080088522, I=0.107576737, J=0.057047541
[339] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.078575103, I=0.095996537, J=0.062729461
[340] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.024365115, I=0.027929018, J=0.02114458
[341] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.040159466, I=0.062999131, J=0.023472845
[342] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02141117, I=0.030701657, J=0.013104999
[343] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.076884615, I=0.094236053, J=0.06116911
[344] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.017957318, I=0.020481464, J=0.015514168
[345] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.061926008, I=0.083294832, J=0.044594366
[346] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.064598788, I=0.099906873, J=0.043323604
[347] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045350255, I=0.056749033, J=0.035159765
[348] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.022114105, I=0.025950961, J=0.018872214
[349] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.156288903, I=0.174968299, J=0.137077367
[350] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.059166998, I=0.064346974, J=0.054336235
[351] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.112952968, I=0.139146995, J=0.089732244
[352] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026257979, I=0.030199076, J=0.02275931
[353] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.124025244, I=0.143634271, J=0.104707053
[354] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.114182163, I=0.156996931, J=0.083450903
[355] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045097898, I=0.055550029, J=0.035925536
[356] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021475075, I=0.024883964, J=0.018591477
[357] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.199671933, I=0.247460794, J=0.131963072
[358] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.087297703, I=0.112254294, J=0.06355375
[359] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076592381, I=0.093133233, J=0.062002835
[360] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021221868, I=0.024204684, J=0.018555597
[361] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.139373636, I=0.182650007, J=0.103278718
[362] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076095526, I=0.09705611, J=0.058417696
[363] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.089849791, I=0.109248836, J=0.072114859
[364] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023921764, I=0.027244288, J=0.020781845
[365] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.102333435, I=0.127486515, J=0.077599782
[366] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080183858, I=0.106206504, J=0.059492187
[367] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.062971853, I=0.081001483, J=0.048626935
[368] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026166039, I=0.030553856, J=0.022330042
[369] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.195693385, I=0.251128258, J=0.145919771
[370] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.109839742, I=0.137546958, J=0.083614013
[371] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.100906437, I=0.120506309, J=0.082322907
[372] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020085692, I=0.023282236, J=0.017038859
[373] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.06121077, I=0.095290408, J=0.035030698
[374] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.046401562, I=0.064487836, J=0.030828654
[375] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076496263, I=0.095907779, J=0.059298767
[376] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020625348, I=0.023974028, J=0.017557389
[377] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.010713465, I=0.012499673, J=0.009083492
[378] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.001626285, I=0.001933101, J=0.001360372
[379] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.031776405, I=0.041010002, J=0.02449067
[380] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.012781917, I=0.01520372, J=0.010592599
[381] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.15946359, I=0.217811126, J=0.111893256
[382] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080851238, I=0.107141155, J=0.058962479
[383] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080972899, I=0.099445762, J=0.064635627
[384] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.024798561, I=0.028517772, J=0.021206623
[385] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.04088886, I=0.064329096, J=0.024088864
[386] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023269716, I=0.032883653, J=0.014779032
[387] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.078715418, I=0.095680256, J=0.062510588
[388] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.018385164, I=0.021103446, J=0.015788102
[389] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055891986, I=0.077335201, J=0.039472778
[390] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055508861, I=0.093692981, J=0.034457699
[391] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.041391216, I=0.052069608, J=0.032378082
[392] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.021013545, I=0.024498751, J=0.017869854
[393] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.139107481, I=0.156766545, J=0.122088687
[394] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.044755814, I=0.049550628, J=0.040769615
[395] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113047212, I=0.140124691, J=0.090027104
[396] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.022598781, I=0.025885511, J=0.019559852
[397] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113058168, I=0.131255416, J=0.094505365
[398] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.102226966, I=0.145921897, J=0.072145324
[399] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.039028625, I=0.048002623, J=0.031105782
[400] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.016465293, I=0.019014859, J=0.014228924
[401] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.229025456, I=0.274055411, J=0.161701035
[402] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.098579106, I=0.126584101, J=0.073972989
[403] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.077808754, I=0.095431977, J=0.062728432
[404] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.01985131, I=0.022853526, J=0.017311145
[405] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.108166741, I=0.146003174, J=0.078601478
[406] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.070458328, I=0.092653029, J=0.053228692
[407] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.097131675, I=0.117491599, J=0.078031316
[408] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025385449, I=0.028867098, J=0.021967594
[409] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.114360612, I=0.137657111, J=0.092126996
[410] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.083269377, I=0.107870745, J=0.063845372
[411] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.07139199, I=0.091843313, J=0.055563494
[412] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025425449, I=0.029730315, J=0.021794122
[413] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.118060214, I=0.16160298, J=0.081839502
[414] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074586511, I=0.098898159, J=0.053841527
[415] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095510641, I=0.115673187, J=0.076176612
[416] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.019414387, I=0.022649387, J=0.016632821
[417] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.054180635, I=0.082406555, J=0.032288109
[418] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.045353805, I=0.061215278, J=0.031072247
[419] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075648428, I=0.09472847, J=0.060223492
[420] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.020280375, I=0.023673413, J=0.01745217
[421] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.009082664, I=0.010748406, J=0.00767441
[422] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.001307495, I=0.001599619, J=0.001083875
[423] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.031826522, I=0.041545804, J=0.02377485
[424] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.013973765, I=0.016685394, J=0.011517154
[425] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.128916785, I=0.170346802, J=0.093233903
[426] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075069478, I=0.09881087, J=0.057401647
[427] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074750307, I=0.092386374, J=0.059508801
[428] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.023238886, I=0.026686606, J=0.019964924
[429] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.05380122, I=0.086269413, J=0.032182697
[430] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.035878294, I=0.049946033, J=0.024045868
[431] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095248985, I=0.115348622, J=0.076529002
[432] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.02180574, I=0.025028366, J=0.018920739
[433] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.054686595, I=0.076418873, J=0.037684767
[434] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055555533, I=0.095062332, J=0.034355178
[435] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.039931369, I=0.050294395, J=0.031376451
[436] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02072949, I=0.024280545, J=0.017667987
[437] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.13455217, I=0.151308539, J=0.119159504
[438] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.042555862, I=0.047251923, J=0.03879345
[439] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.111222094, I=0.135675077, J=0.088403301
[440] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02182783, I=0.024934387, J=0.018933071
[441] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.108718507, I=0.124591868, J=0.091235562
[442] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.100811289, I=0.145742078, J=0.07023715
[443] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.037373532, I=0.045881587, J=0.029504461
[444] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01645222, I=0.018936404, J=0.014200444
[445] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.232006164, I=0.275851323, J=0.166431986
[446] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.099612237, I=0.128497922, J=0.076069075
[447] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.077749361, I=0.095566546, J=0.062408352
[448] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.019816713, I=0.022809012, J=0.017320663
[449] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113397322, I=0.152606366, J=0.081187349
[450] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.073401651, I=0.096093556, J=0.054755584
[451] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.096152978, I=0.115635834, J=0.077885454
[452] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.025146775, I=0.028587948, J=0.021930822
[453] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113454755, I=0.138309115, J=0.090299263
[454] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.082710157, I=0.106349588, J=0.061944891
[455] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072243875, I=0.09318909, J=0.056288929
[456] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02521327, I=0.029498692, J=0.021521681
[457] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113455526, I=0.161516722, J=0.077884851
[458] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072221354, I=0.097500866, J=0.051071557
[459] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.094234906, I=0.112431866, J=0.076146049
[460] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01927789, I=0.022392621, J=0.016408396
[461] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055303262, I=0.083315486, J=0.033165937
[462] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.046258731, I=0.063227992, J=0.031749614
[463] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.075951167, I=0.094163077, J=0.061257539
[464] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.020237062, I=0.023497231, J=0.017511874
[465] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.008942305, I=0.010491726, J=0.007597651
[466] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.001240041, I=0.00149961, J=0.001041218
[467] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.031786181, I=0.041432718, J=0.023399655
[468] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.014040039, I=0.016762185, J=0.011695843
[469] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.129939715, I=0.173898654, J=0.093837538
[470] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.074176966, I=0.097677103, J=0.056273813
[471] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072879605, I=0.08939886, J=0.058182193
[472] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022741235, I=0.025990382, J=0.019713442
[473] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.061323878, I=0.097082764, J=0.036776989
[474] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.040349559, I=0.055609757, J=0.026892677
[475] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.095620267, I=0.114445847, J=0.076959314
[476] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022189618, I=0.025312865, J=0.019290272
[477] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.051993409, I=0.072743441, J=0.034820343
[478] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.055689477, I=0.098790715, J=0.033645932
[479] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.036397409, I=0.045360441, J=0.028453656
[480] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020094511, I=0.023456928, J=0.017155981
[481] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.12592931, I=0.141947096, J=0.111228874
[482] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.038370034, I=0.042315924, J=0.034883407
[483] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.103802409, I=0.127567575, J=0.081619396
[484] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020111985, I=0.02294601, J=0.017310599
[485] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.098920468, I=0.115202281, J=0.081968715
[486] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091616659, I=0.137606819, J=0.062409516
[487] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.033172621, I=0.041389581, J=0.025907874
[488] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.017092598, I=0.019663147, J=0.014821581
[489] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.216179656, I=0.25951749, J=0.15547449
[490] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.094258402, I=0.122114602, J=0.071719563
[491] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07692722, I=0.095732789, J=0.061270243
[492] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019740421, I=0.022743783, J=0.017214195
[493] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.101464556, I=0.13824787, J=0.069625817
[494] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07243416, I=0.095554503, J=0.053109965
[495] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.089659229, I=0.10911905, J=0.071650036
[496] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.024215059, I=0.02768415, J=0.021020568
[497] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.106839226, I=0.133410334, J=0.082060794
[498] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.079141741, I=0.103617295, J=0.059063951
[499] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.074083132, I=0.095507991, J=0.058023965
[500] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.02472548, I=0.028844968, J=0.021229085
[501] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.104323854, I=0.158122724, J=0.06620386
[502] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.066983262, I=0.092614389, J=0.044427694
[503] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091388911, I=0.1105976, J=0.072832516
[504] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019002592, I=0.02207688, J=0.01629725
[505] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068523288, I=0.104515319, J=0.042326109
[506] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.054841219, I=0.075667744, J=0.038359788
[507] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.078244492, I=0.097556276, J=0.062248519
[508] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020291178, I=0.023611906, J=0.017601655
[509] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.008133311, I=0.009489959, J=0.006852762
[510] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.001070321, I=0.001290531, J=0.000896636
[511] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.031591749, I=0.041721393, J=0.022889017
[512] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.014078455, I=0.016790888, J=0.011694529
[513] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.130318866, I=0.177067406, J=0.091744679
[514] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.072241662, I=0.094271423, J=0.054686251
[515] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068580146, I=0.085010272, J=0.054214253
[516] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.021549366, I=0.024848617, J=0.018594287
[517] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.060416534, I=0.100340388, J=0.035208718
[518] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.04165454, I=0.056931483, J=0.026574675
[519] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.095501174, I=0.116059745, J=0.0754505
[520] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.022770446, I=0.026174632, J=0.019757396
[521] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.051778033, I=0.072663424, J=0.033880862
[522] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.054459504, I=0.098707149, J=0.032506629
[523] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.035068721, I=0.043742368, J=0.027446655
[524] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019854928, I=0.022996715, J=0.01686033
[525] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.124465004, I=0.141327394, J=0.10837554
[526] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.037009416, I=0.040705928, J=0.033721181
[527] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099555801, I=0.123142603, J=0.07704086
[528] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019256562, I=0.022041774, J=0.016618465
[529] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.091675183, I=0.10886018, J=0.074347823
[530] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.087064205, I=0.133551949, J=0.057836145
[531] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031282658, I=0.039490082, J=0.024215793
[532] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.017453579, I=0.020022464, J=0.015128854
[533] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.203790082, I=0.244619767, J=0.146173746
[534] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090284349, I=0.118099253, J=0.068439553
[535] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.076672128, I=0.095465837, J=0.060801224
[536] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019729512, I=0.022768812, J=0.017189863
[537] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099351906, I=0.136574708, J=0.067675663
[538] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.072305455, I=0.095957746, J=0.052279863
[539] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.086246632, I=0.10561109, J=0.067558626
[540] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02367007, I=0.027163758, J=0.020417378
[541] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.102817795, I=0.128967342, J=0.078283962
[542] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.077378161, I=0.101364719, J=0.057477681
[543] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.074685721, I=0.09675108, J=0.058065777
[544] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.024485706, I=0.028859982, J=0.020806942
[545] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.111042993, I=0.167964324, J=0.068973065
[546] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.068443398, I=0.09510535, J=0.04484576
[547] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090293338, I=0.11095038, J=0.071722378
[548] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.018889919, I=0.021859808, J=0.016242293
[549] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.0719084, I=0.106309744, J=0.044375743
[550] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.057546268, I=0.079317778, J=0.040097445
[551] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.079226298, I=0.098567981, J=0.063201643
[552] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02031247, I=0.023512857, J=0.017543665
[553] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.00758965, I=0.008908265, J=0.006361135
[554] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.000984511, I=0.001182504, J=0.000819109
[555] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031618417, I=0.042121545, J=0.023104343
[556] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.014124146, I=0.016835857, J=0.011753949
[557] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.132103561, I=0.179436546, J=0.094096057
[558] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.071274441, I=0.093399068, J=0.053056881
[559] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.066862274, I=0.083841628, J=0.052268698
[560] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.020999542, I=0.024129705, J=0.018083543
[561] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.055881244, I=0.097199725, J=0.031354265
[562] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.040364499, I=0.055234119, J=0.0251987
[563] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.095492923, I=0.117723595, J=0.075357241
[564] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.022921558, I=0.026488842, J=0.019924739
[565] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.055101699, I=0.07727607, J=0.035745794
[566] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054629788, I=0.100512532, J=0.032296391
[567] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.034554717, I=0.043498706, J=0.026857217
[568] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019704898, I=0.023032166, J=0.016794114
[569] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.121247725, I=0.137934001, J=0.105619857
[570] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.035419269, I=0.039442775, J=0.032225979
[571] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096234784, I=0.120479936, J=0.073807316
[572] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018454378, I=0.021215166, J=0.015886859
[573] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.083576077, I=0.102950144, J=0.067740129
[574] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.08372176, I=0.130485633, J=0.053596572
[575] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.029910835, I=0.03799562, J=0.023012564
[576] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01762819, I=0.020275144, J=0.015252292
[577] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.191857031, I=0.232722851, J=0.137677336
[578] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.086877618, I=0.115384839, J=0.065564857
[579] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07669649, I=0.09604857, J=0.060391484
[580] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019763055, I=0.022810444, J=0.017211612
[581] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.099691052, I=0.138935748, J=0.068462281
[582] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.072376227, I=0.097354769, J=0.051742683
[583] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.084780743, I=0.105841609, J=0.065993625
[584] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023399381, I=0.026956878, J=0.020210672
[585] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.100200608, I=0.128030373, J=0.07568576
[586] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.075696417, I=0.09883813, J=0.055536317
[587] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.074940327, I=0.096452537, J=0.05799259
[588] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.024301692, I=0.0285668, J=0.020770018
[589] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.108060465, I=0.171253056, J=0.065645071
[590] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.066910988, I=0.094121804, J=0.042969616
[591] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.089934598, I=0.111265605, J=0.070641906
[592] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018877681, I=0.021964895, J=0.016098802
[593] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.068257959, I=0.105963022, J=0.040441823
[594] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.056392769, I=0.078939153, J=0.039043582
[595] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.079311679, I=0.100141627, J=0.062812927
[596] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020232018, I=0.023455383, J=0.017339252
[597] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.007686538, I=0.009141472, J=0.006386677
[598] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.000960235, I=0.001159829, J=0.00079065
[599] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.031828223, I=0.042778031, J=0.022482149
[600] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01420081, I=0.016959749, J=0.011797567
[601] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.133545092, I=0.181484853, J=0.09492289
[602] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07041716, I=0.092361674, J=0.051601182
[603] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.065743622, I=0.082655656, J=0.050928551
[604] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020639222, I=0.023827617, J=0.017539391
[605] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054868134, I=0.09626832, J=0.029829866
[606] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.03984316, I=0.054460543, J=0.024287616
[607] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096443178, I=0.120677388, J=0.074578596
[608] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023165535, I=0.026559163, J=0.020013433
[609] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.053628109, I=0.075383911, J=0.035098147
[610] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054070939, I=0.100770258, J=0.031280112
[611] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.035762075, I=0.044697368, J=0.02787242
[612] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.01995611, I=0.023254972, J=0.017043282
[613] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.119633632, I=0.137432532, J=0.102862062
[614] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.034535494, I=0.038366631, J=0.031322825
[615] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.093765271, I=0.116498801, J=0.073466487
[616] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017530814, I=0.020075238, J=0.015125982
[617] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080501084, I=0.098978967, J=0.065191239
[618] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080953013, I=0.126547595, J=0.051152088
[619] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.028925129, I=0.037151245, J=0.022122386
[620] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017625521, I=0.020241468, J=0.015221005
[621] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.179252917, I=0.218947654, J=0.124971633
[622] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.083442819, I=0.111598473, J=0.062607551
[623] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.076746871, I=0.097469623, J=0.06064273
[624] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019901702, I=0.023002088, J=0.017328122
[625] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097860271, I=0.137554328, J=0.065481612
[626] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.071991358, I=0.097731848, J=0.05119007
[627] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.08504405, I=0.105422258, J=0.065838209
[628] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023633428, I=0.027130897, J=0.020330293
[629] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.096074445, I=0.122435685, J=0.071652799
[630] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.073763695, I=0.098293502, J=0.053826839
[631] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.074383116, I=0.096050595, J=0.056576124
[632] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.024567848, I=0.028746211, J=0.02107349
[633] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.101159186, I=0.164814929, J=0.060057059
[634] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063728956, I=0.09129887, J=0.040252175
[635] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.090392036, I=0.111978226, J=0.070443434
[636] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019260343, I=0.022341295, J=0.016509274
[637] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063434577, I=0.098825497, J=0.036982787
[638] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054418343, I=0.077532562, J=0.037140677
[639] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.075732814, I=0.095309379, J=0.060317501
[640] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020049929, I=0.023188911, J=0.017323145
[641] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.007841754, I=0.009451285, J=0.006524133
[642] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.00094138, I=0.001152461, J=0.000779012
[643] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.033565093, I=0.045267987, J=0.023993042
[644] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.014526193, I=0.017251416, J=0.012137861
[645] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.138224573, I=0.186366419, J=0.09729164
[646] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.07022123, I=0.093020592, J=0.051604453
[647] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.06519853, I=0.082746104, J=0.050441925
[648] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020425102, I=0.023509994, J=0.017406767
[649] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.055037272, I=0.096913652, J=0.030695065
[650] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.039743121, I=0.054031654, J=0.023887746
[651] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097858504, I=0.122122072, J=0.075958272
[652] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023621725, I=0.027132305, J=0.0205038
[653] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.052212647, I=0.075795113, J=0.033331869
[654] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048876008, I=0.096562704, J=0.026642871
[655] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.043804082, I=0.056728013, J=0.032280259
[656] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020518637, I=0.024005607, J=0.017531193
[657] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.110346134, I=0.133551744, J=0.091411077
[658] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.03104269, I=0.03431454, J=0.028129454
[659] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091934991, I=0.116780355, J=0.069889209
[660] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.016582947, I=0.019271417, J=0.014282738
[661] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076486187, I=0.092748802, J=0.062021941
[662] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.07472277, I=0.120476949, J=0.046605372
[663] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.02801721, I=0.036408515, J=0.021081799
[664] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.017499559, I=0.020146983, J=0.015206833
[665] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.1734761, I=0.215723008, J=0.119613401
[666] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076547203, I=0.104580723, J=0.056694169
[667] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.077351308, I=0.098343831, J=0.060979035
[668] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020504013, I=0.0238379, J=0.017826096
[669] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.102833419, I=0.145524702, J=0.068838742
[670] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.072997811, I=0.099726968, J=0.05077567
[671] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.087861418, I=0.111695748, J=0.066617815
[672] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024777567, I=0.028572196, J=0.021130102
[673] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08696615, I=0.113518861, J=0.063232488
[674] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.067674511, I=0.091634317, J=0.047808561
[675] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.06343868, I=0.083693469, J=0.047498923
[676] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024650257, I=0.028756987, J=0.020985703
[677] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.092390896, I=0.153556328, J=0.051828483
[678] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.056884596, I=0.083583817, J=0.033955237
[679] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091904941, I=0.117594636, J=0.070968819
[680] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020539161, I=0.024129911, J=0.017511664
[681] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.051793404, I=0.08336864, J=0.028895467
[682] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048291682, I=0.07081211, J=0.031069871
[683] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08474427, I=0.105771321, J=0.065692898
[684] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.022547719, I=0.026408449, J=0.019337969
[685] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.007869972, I=0.01006477, J=0.006241748
[686] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.000828367, I=0.001034369, J=0.000671697
[687] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.035604457, I=0.048446034, J=0.025516153
[688] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.014598322, I=0.017613885, J=0.012192362
[689] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.123547239, I=0.169560572, J=0.083840362
[690] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.061825824, I=0.085632593, J=0.044883785
[691] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.071430956, I=0.091100638, J=0.054930315
[692] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.021480939, I=0.02480867, J=0.018516177
[693] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.050063108, I=0.09172966, J=0.027100263
[694] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.038231293, I=0.052517727, J=0.022503298
[695] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.100250146, I=0.127507595, J=0.076275232
[696] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024508313, I=0.028457904, J=0.021200463
```
