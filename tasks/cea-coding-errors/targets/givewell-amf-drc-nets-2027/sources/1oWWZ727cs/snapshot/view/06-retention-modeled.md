# Retention (modeled)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Bertozzi-Villa et al. 2021. Illustrative: we do not use data in this tab (modeled based on DHS survey data) for any final calculations - instead, we use it to sense check the data sources that inform our calculations (longitudinal durability studies)."
[3] A="Country" | B="ISO3" | C="Median Retention Time in Years" | D="Confidence Intervals" | E="Survey Count" | F="Most recent survey" | G="Retention relative to weighted average" | H="Retention relatvie to CEA countries"
[4] A="Angola" | B="AGO" | D="(1.01; 1.26)"
    C,E:F  entered values: C=1.1, E=3, F=2016
    G  =C4/C$46-1   <- as written in G4  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.3902355048
    H  =C4/C$49-1   <- as written in H4  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.3886624676
[5] A="Benin" | B="BEN" | D="(1.01; 1.17)"
    C,E:F  entered values: C=1.07, E=4, F=2018
    G  =C5/C$46-1   <- as written in G5  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4068654455
    H  =C5/C$49-1   <- as written in H5  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.4053353094
[6] A="Burkina Faso" | B="BFA" | D="(1.41; 1.76)"
    C,E:F  entered values: C=1.58, E=5, F=2018
    G  =C6/C$46-1   <- as written in G6  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.1241564523
    H  =C6/C$49-1   <- as written in H6  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.1218969989
[7] A="Burundi" | B="BDI" | D="(1.14; 1.47)"
    C,E:F  entered values: C=1.31, E=4, F=2017
    G  =C7/C$46-1   <- as written in G7  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2738259193
    H  =C7/C$49-1   <- as written in H7  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.271952575
[8] A="Cameroon" | B="CMR" | D="(3.24; 3.78)"
    C,E:F  entered values: C=3.49, E=4, F=2019
    G  =C8/C$46-1   <- as written in G8  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.934616444
    H  =C8/C$49-1   <- as written in H8  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.9396072619
[9] A="Central African Republic" | B="CAF" | D="(1.56; 2.26)"
    C,E:F  entered values: C=1.9, E=2, F=2010
    G  =C9/C$46-1   <- as written in G9  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.0532295827
    H  =C9/C$49-1   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.05594664691
[10] A="Chad" [note] | B="TCD" | D="(1.01; 1.08)"
    C,E:F  entered values: C=1.03, E=1, F=2015
    G  =C10/C$46-1   <- as written in G10  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4290386999
    H  =C10/C$49-1   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.4275657651
[11] A="Comoros" | B="COM" | D="(1.81; 2.39)"
    C,E:F  entered values: C=2.13, E=1, F=2012
    G  =C11/C$46-1   <- as written in G11  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.1807257953
    H  =C11/C$49-1   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1837717673
[12] A="Congo (Republic of)" | B="COG" | D="(2.31; 3.65)"
    C,E:F  entered values: C=2.91, E=3, F=2015
    G  =C12/C$46-1   <- as written in G12  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.6131042556
    H  =C12/C$49-1   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6172656539
[13] A="Cote d'Ivoire" | B="CIV" | D="(1.51; 1.86)"
    C,E:F  entered values: C=1.69, E=4, F=2016
    G  =C13/C$46-1   <- as written in G13  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.06318000275
    H  =C13/C$49-1   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.06076324565
[14] A="Democratic Republic of the Congo" | B="COD" | D="(1.15; 1.64)"
    C,E:F  entered values: C=1.41, E=3, F=2014
    G  =C14/C$46-1   <- as written in G14  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2183927834
    H  =C14/C$49-1   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2163764357
[15] A="Djibouti" | B="DJI" | D="(1.01; 1.13)"
    C,E:F  entered values: C=1.05, E=2, F=2009
    G  =C15/C$46-1   <- as written in G15  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4179520727
    H  =C15/C$49-1   <- as written in H15  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.4164505372
[16] A="Equatorial Guinea" | B="GNQ" | D="(3.27; 3.79)"
    C,E:F  entered values: C=3.59, E=1, F=2011
    G  =C16/C$46-1   <- as written in G16  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.9900495799
    H  =C16/C$49-1   <- as written in H16  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.9951834013
[17] A="Eritrea" | B="ERI" | D="(1.94; 3.79)"
    C,E:F  entered values: C=3.01, E=1, F=2008
    G  =C17/C$46-1   <- as written in G17  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.6685373915
    H  =C17/C$49-1   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6728417933
[18] A="Ethiopia" | B="ETH" | D="(1.19; 1.48)"
    C,E:F  entered values: C=1.33, E=4, F=2015
    G  =C18/C$46-1   <- as written in G18  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2627392921
    H  =C18/C$49-1   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2608373472
[19] A="Gabon" | B="GAB" | D="(2.63; 3.79)"
    C,E:F  entered values: C=3.34, E=1, F=2012
    G  =C19/C$46-1   <- as written in G19  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.8514667401
    H  =C19/C$49-1   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.856243053
[20] A="Gambia" | B="GMB" | D="(1.39; 1.85)"
    C,E:F  entered values: C=1.62, E=4, F=2017
    G  =C20/C$46-1   <- as written in G20  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.1019831979
    H  =C20/C$49-1   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.09966654316
[21] A="Ghana" | B="GHA" | D="(1.67; 1.90)"
    C,E:F  entered values: C=1.78, E=7, F=2019
    G  =C21/C$46-1   <- as written in G21  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.01329018042
    H  =C21/C$49-1   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.01074472027
[22] A="Guinea" | B="GIN" | D="(1.28; 1.75)"
    C,E:F  entered values: C=1.51, E=4, F=2018
    G  =C22/C$46-1   <- as written in G22  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.1629596474
    H  =C22/C$49-1   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.1608002964
[23] A="Guinea-Bissau" | B="GNB" | D="(1.01; 2.16)"
    C,E:F  entered values: C=1.38, E=2, F=2014
    G  =C23/C$46-1   <- as written in G23  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2350227241
    H  =C23/C$49-1   <- as written in H23  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2330492775
[24] A="Kenya" | B="KEN" | D="(1.98; 2.58)"
    C,E:F  entered values: C=2.26, E=5, F=2015
    G  =C24/C$46-1   <- as written in G24  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.2527888721
    H  =C24/C$49-1   <- as written in H24  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2560207484
[25] A="Liberia" | B="LBR" | D="(1.01; 1.07)"
    C,E:F  entered values: C=1.03, E=4, F=2016
    G  =C25/C$46-1   <- as written in G25  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4290386999
    H  =C25/C$49-1   <- as written in H25  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.4275657651
[26] A="Madagascar" | B="MDG" | D="(1.48; 1.81)"
    C,E:F  entered values: C=1.65, E=4, F=2016
    G  =C26/C$46-1   <- as written in G26  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.08535325713
    H  =C26/C$49-1   <- as written in H26  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.08299370137
[27] A="Mali" | B="MLI" | D="(2.46; 3.14)"
    C,E:F  entered values: C=2.81, E=6, F=2018
    G  =C27/C$46-1   <- as written in G27  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.5576711197
    H  =C27/C$49-1   <- as written in H27  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.5616895146
[28] A="Mauritania" | B="MRT" | D="(1.01; 1.16)"
    C,E:F  entered values: C=1.07, E=2, F=2015
    G  =C28/C$46-1   <- as written in G28  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4068654455
    H  =C28/C$49-1   <- as written in H28  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.4053353094
[29] A="Mozambique" | B="MOZ" | D="(1.21; 1.50)"
    C,E:F  entered values: C=1.34, E=3, F=2018
    G  =C29/C$46-1   <- as written in G29  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2571959785
    H  =C29/C$49-1   <- as written in H29  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2552797332
[30] A="Malawi" | B="MWI" | D="(1.21; 1.45)"
    C,E:F  entered values: C=1.33, E=9, F=2017
    G  =C30/C$46-1   <- as written in G30  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2627392921
    H  =C30/C$49-1   <- as written in H30  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2608373472
[31] A="Niger" | B="NER" | D="(3.25; 3.78)"
    C,E:F  entered values: C=3.5, E=2, F=2012
    G  =C31/C$46-1   <- as written in G31  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.9401597576
    H  =C31/C$49-1   <- as written in H31  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.9451648759
[32] A="Nigeria" | B="NGA" | D="(2.00; 2.47)"
    C,E:F  entered values: C=2.22, E=9, F=2018
    G  =C32/C$46-1   <- as written in G32  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.2306156177
    H  =C32/C$49-1   <- as written in H32  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2337902927
[33] A="Rwanda" | B="RWA" | D="(1.48; 1.70)"
    C,E:F  entered values: C=1.59, E=6, F=2017
    G  =C33/C$46-1   <- as written in G33  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.1186131387
    H  =C33/C$49-1   <- as written in H33  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.116339385
[34] A="Senegal" | B="SEN" | D="(1.22; 1.48)"
    C,E:F  entered values: C=1.35, E=10, F=2017
    G  =C34/C$46-1   <- as written in G34  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2516526649
    H  =C34/C$49-1   <- as written in H34  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2497221193
[35] A="Sierra Leone" | B="SLE" | D="(1.31; 1.63)"
    C,E:F  entered values: C=1.47, E=5, F=2016
    G  =C35/C$46-1   <- as written in G35  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.1851329018
    H  =C35/C$49-1   <- as written in H35  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.1830307521
[36] A="Somalia" | B="SOM" | D="(1.02; 3.66)"
    C,E:F  entered values: C=2.35, E=1, F=2006
    G  =C36/C$46-1   <- as written in G36  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.3026786944
    H  =C36/C$49-1   <- as written in H36  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3060392738
[37] A="South Sudan" | B="SSD" | D="(1.01; 1.04)"
    C,E:F  entered values: C=1.02, E=3, F=2017
    G  =C37/C$46-1   <- as written in G37  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.4345820135
    H  =C37/C$49-1   <- as written in H37  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.433123379
[38] A="Sudan" | B="SDN" | D="(2.11; 3.77)"
    C,E:F  entered values: C=2.91, E=2, F=2012
    G  =C38/C$46-1   <- as written in G38  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.6131042556
    H  =C38/C$49-1   <- as written in H38  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6172656539
[39] A="Tanzania" | B="TZA" | D="(1.88; 2.43)"
    C,E:F  entered values: C=2.15, E=6, F=2017
    G  =C39/C$46-1   <- as written in G39  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.1918124225
    H  =C39/C$49-1   <- as written in H39  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1948869952
[40] A="Togo" | B="TGO" | D="(2.21; 2.61)"
    C,E:F  entered values: C=2.42, E=4, F=2017
    G  =C40/C$46-1   <- as written in G40  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.3414818895
    H  =C40/C$49-1   <- as written in H40  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3449425713
[41] A="Uganda" | B="UGA" | D="(1.55; 1.78)"
    C,E:F  entered values: C=1.66, E=6, F=2019
    G  =C41/C$46-1   <- as written in G41  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.07980994353
    H  =C41/C$49-1   <- as written in H41  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.07743608744
[42] A="Zambia" | B="ZMB" | D="(1.21; 1.44)"
    C,E:F  entered values: C=1.32, E=9, F=2019
    G  =C42/C$46-1   <- as written in G42  (pattern 1 of 2 in this row)  fmt 0%
        values: G=-0.2682826057
    H  =C42/C$49-1   <- as written in H42  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2663949611
[43] A="Zimbabwe" | B="ZWE" | D="(2.26; 3.38)"
    C,E  entered values: C=2.79, E=5
    F  entered values: F=2016  fmt 0
    G  =C43/C$46-1   <- as written in G43  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.5465844925
    H  =C43/C$49-1   <- as written in H43  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.5505742868
[45] A="Summary: Average retention"
[46] A="Weighted average, all countries"
    C  =average.weighted(C4:C43,E4:E43)   <- Google-only formula recovered from the export wrapper, as in C46; the stored result is all the export keeps  fmt 0.00
        values: C=1.803975155
[47] A="Median, all countries"
    C  =MEDIAN(C4:C43)   <- as written in C47  fmt 0.00
        values: C=1.635
[48] A="Unweighted average, all countries"
    C  =AVERAGE(C4:C43)   <- as written in C48  fmt 0.00
        values: C=1.91175
[49] A="Weighted average, only CEA countries"
    C  =average.weighted(C10,E10,C14,E14,C22,E22,C32,E32,C37,E37,C40,E40,C41,E41)   <- Google-only formula recovered from the export wrapper, as in C49; the stored result is all the export keeps  fmt 0.00
        values: C=1.799333333
[50] A="Median, only CEA countries"
    C  =MEDIAN(C10,C14,C22,C32,C37,C40,C41)   <- as written in C50
        values: C=1.51
[51] A="Unweighted average, only CEA countries"
    C  =average(C10,C14,C22,C32,C37,C40,C41)   <- as written in C51  fmt 0.00
        values: C=1.61
```
