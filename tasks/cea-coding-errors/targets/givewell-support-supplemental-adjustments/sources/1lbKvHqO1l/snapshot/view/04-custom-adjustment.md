# Custom adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Weights" | B="Ascaris" | C="Whipworm" | D="Hookworm" | E="Schistosomiasis mansoni" | G="Note:"
[2] A="Infection weight" | G="Different species of worm infections have different clinical effects. Individuals may believe some worm species are more likely than others to have contributed to the effect seen in Baird et al. 2016. On this tab, users can assign weights to different types of worm infections. Adjustments are calculated based on the assigned weights and the ratio of each infection's intensity level in our charitie…"
    B:E  entered values: B=0.15, C=0.15, D=0.3, E=0.4  fmt 0%
[3] A="Sum of weights"
    B  =sum(B2:E2)   <- as written in B3  fmt 0%
        values: B=1
[4] A="Reference:"
[5] A="Prevalence level in Miguel and Kremer 2004 (M&K):"
    B:E  ='Worm intensity by program'!J4   <- as written in B5  fmt 0%
        values: B=0.42, C=0.55, D=0.77, E=0.22
[7] A="Charity vs. Miguel and Kremer 2004" | B="Ascaris" | C="Whipworm" | D="Hookworm" | E="Schistosomiasis mansoni" | G="Results:"
[8] A="SCI vs. M&K infection intensity" | G="Calculated SCI intensity adjustment"
    B:E  ='Worm intensity by program'!D53   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1014003754, C=0.1127880427, D=0.0302487632, E=0.1812840753
    H  =sumproduct(B2:E2,B8:E8)   <- as written in H8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.1137165218
    F  EMPTY (no value, no formula)
[9] A="DtWI vs. M&K infection intensity" | G="Calculated DtWI intensity adjustment"
    B:E  ='Worm intensity by program'!D54   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.669765543, C=0.09170458645, D=0.1017199931, E=0.01718350158
    H  =sumproduct(B9:E9,B2:E2)   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.151609918
    F  EMPTY (no value, no formula)
[10] A="END Fund vs. M&K infection intensity" | G="Calculated END Fund intensity adjustment"
    B:E  ='Worm intensity by program'!D56   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.199468802, C=0.01686563036, D=0.03313280682, E=0.02492794807
    H  =sumproduct(B10:E10,$B$2:$E$2)   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.05236118614
    F  EMPTY (no value, no formula)
[11] A="Sightsavers vs. M&K infection intensity" | G="Calculated Sightsavers intensity adjustment"
    B:E  ='Worm intensity by program'!D55   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=#REF!, C=0, D=0, E=0
    H  =sumproduct(B11:E11,$B$2:$E$2)   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=#REF!
    F  EMPTY (no value, no formula)
[12] A="HKI preschool-aged children vs. M&K infection intensity" | G="Calculated HKI (preschool-aged children intensity adjustment)"
    B:E  ='Worm intensity by program'!D57   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.04360671699, C=0.03816350887, D=0.01208237574, E=0
    H  =sumproduct(B12:E12,$B$2:$E$2)   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0158902466
    F  EMPTY (no value, no formula)
[14] A="Country vs. Miguel and Kremer 2004" | B="Ascaris" | C="Whipworm" | D="Hookworm" | E="Schistosomiasis mansoni" | G="Results:"
[15] A="SCI"
[16] A="Ethiopia"
    B:D  ='Worm intensity by program'!D6/'Worm intensity by program'!D$4   <- as written in B16  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.07911852803, C=0.05093167702, D=0.02417840376
    E  =index('Worm intensity by program'!G6/'Worm intensity by program'!G$4,0)   <- as written in E16  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.0989010989
    G  ="Calculated "&A16&" intensity adjustment"   <- as written in G16  (pattern 3 of 4 in this row)
        values: G=Calculated Ethiopia intensity adjustment
    H  =sumproduct(B$2:E$2,B16:E16)   <- as written in H16  (pattern 4 of 4 in this row)  fmt 0.0%
        values: H=0.06632149144
    F  EMPTY (no value, no formula)
[17] A="Malawi"
    B:E  ='Worm intensity by program'!D7/'Worm intensity by program'!D$4   <- as written in B17  (pattern 1 of 3 in this row)  fmt 0%
        values: B=3.637141635e-05, C=0, D=0.0008004694836, E=0.02076923077
    G  ="Calculated "&A17&" intensity adjustment"   <- as written in G17  (pattern 2 of 3 in this row)
        values: G=Calculated Malawi intensity adjustment
    H  =sumproduct(B$2:E$2,B17:E17)   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.008553288865
    F  EMPTY (no value, no formula)
[18] A="Mozambique"
    B:E  ='Worm intensity by program'!D8/'Worm intensity by program'!D$4   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0009328198545, C=0.0449068323, D=0.02122065728, E=0.005824175824
    G  ="Calculated "&A18&" intensity adjustment"   <- as written in G18  (pattern 2 of 3 in this row)
        values: G=Calculated Mozambique intensity adjustme…
    H  =sumproduct(B$2:E$2,B18:E18)   <- as written in H18  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.01557181534
    F  EMPTY (no value, no formula)
[19] A="DRC"
    B:E  ='Worm intensity by program'!D9/'Worm intensity by program'!D$4   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.5388532306, C=0.5962732919, D=0.005164319249, E=0.643956044
    G  ="Calculated "&A19&" intensity adjustment"   <- as written in G19  (pattern 2 of 3 in this row)
        values: G=Calculated DRC intensity adjustment
    H  =sumproduct(B$2:E$2,B19:E19)   <- as written in H19  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.4294006917
    F  EMPTY (no value, no formula)
[20] A="Madagascar"
    B:E  ='Worm intensity by program'!D10/'Worm intensity by program'!D$4   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04980744544, C=0.006211180124, D=0.005399061033, E=0.1571428571
    G  ="Calculated "&A20&" intensity adjustment"   <- as written in G20  (pattern 2 of 3 in this row)
        values: G=Calculated Madagascar intensity adjustme…
    H  =sumproduct(B$2:E$2,B20:E20)   <- as written in H20  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.072879655
    F  EMPTY (no value, no formula)
[21] A="Tanzania"
    B:E  ='Worm intensity by program'!D11/'Worm intensity by program'!D$4   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0, C=0, D=0.1070892019, E=0.3238461538
    G  ="Calculated "&A21&" intensity adjustment"   <- as written in G21  (pattern 2 of 3 in this row)
        values: G=Calculated Tanzania intensity adjustment
    H  =sumproduct(B$2:E$2,B21:E21)   <- as written in H21  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.1616652221
    F  EMPTY (no value, no formula)
[22] A="Cote d'Ivoire"
    B:E  ='Worm intensity by program'!D12/'Worm intensity by program'!D$4   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0459991442, C=0.09621118012, D=0.103286385, E=0.372967033
    G  ="Calculated "&A22&" intensity adjustment"   <- as written in G22  (pattern 2 of 3 in this row)
        values: G=Calculated Cote d'Ivoire intensity adjus…
    H  =sumproduct(B$2:E$2,B22:E22)   <- as written in H22  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.2015042773
    F  EMPTY (no value, no formula)
[23] A="Zambia"
    B:E  ='Worm intensity by program'!D13/'Worm intensity by program'!D$4   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.03547282841, C=0.08571428571, D=0.06455399061, E=0.07032967033
    G  ="Calculated "&A23&" intensity adjustment"   <- as written in G23  (pattern 2 of 3 in this row)
        values: G=Calculated Zambia intensity adjustment
    H  =sumproduct(B$2:E$2,B23:E23)   <- as written in H23  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.06567613243
    F  EMPTY (no value, no formula)
[24] A="Uganda"
    B:E  ='Worm intensity by program'!D14/'Worm intensity by program'!D$4   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.004236200257, C=0.006832298137, D=0.05727699531, E=0.03296703297
    G  ="Calculated "&A24&" intensity adjustment"   <- as written in G24  (pattern 2 of 3 in this row)
        values: G=Calculated Uganda intensity adjustment
    H  =sumproduct(B$2:E$2,B24:E24)   <- as written in H24  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.03203018654
    F  EMPTY (no value, no formula)
[25] A="Liberia"
    B:E  ='Worm intensity by program'!D15/'Worm intensity by program'!D$4   <- as written in B25  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.001848523748, C=0.0009316770186, D=0.01185446009, E=0.1793406593
    G  ="Calculated "&A25&" intensity adjustment"   <- as written in G25  (pattern 2 of 3 in this row)
        values: G=Calculated Liberia intensity adjustment
    H  =sumproduct(B$2:E$2,B25:E25)   <- as written in H25  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.07570963188
    F  EMPTY (no value, no formula)
[27] A="Deworm the World"
[28] A="Bihar"
    B:E  ='Worm intensity by program'!D18/'Worm intensity by program'!D$4   <- as written in B28  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.6318314078, C=0.03993602484, D=0.3122159624, E=0
    G  ="Calculated "&A28&" intensity adjustment"   <- as written in G28  (pattern 2 of 3 in this row)
        values: G=Calculated Bihar intensity adjustment
    H  =sumproduct(B$2:E$2,B28:E28)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.1944299036
    F  EMPTY (no value, no formula)
[29] A="Rajasthan"
    B:E  ='Worm intensity by program'!D19/'Worm intensity by program'!D$4   <- as written in B29  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1328867536, C=0.000704659195, D=0.002113664319, E=0
    G  ="Calculated "&A29&" intensity adjustment"   <- as written in G29  (pattern 2 of 3 in this row)
        values: G=Calculated Rajasthan intensity adjustmen…
    H  =sumproduct(B$2:E$2,B29:E29)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.02067281122
    F  EMPTY (no value, no formula)
[30] A="Madhya Pradesh"
    B:E  ='Worm intensity by program'!D20/'Worm intensity by program'!D$4   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0%
        values: B=7.14417116e-05, C=1.05873049e-05, D=0.01508067606, E=0
    G  ="Calculated "&A30&" intensity adjustment"   <- as written in G30  (pattern 2 of 3 in this row)
        values: G=Calculated Madhya Pradesh intensity adju…
    H  =sumproduct(B$2:E$2,B30:E30)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.004536507169
    F  EMPTY (no value, no formula)
[31] A="Kenya"
    B:E  ='Worm intensity by program'!D21/'Worm intensity by program'!D$4   <- as written in B31  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7073170732, C=0.2049689441, D=0.1502347418, E=0.1318681319
    G  ="Calculated "&A31&" intensity adjustment"   <- as written in G31  (pattern 2 of 3 in this row)
        values: G=Calculated Kenya intensity adjustment
    H  =sumproduct(B$2:E$2,B31:E31)   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.2346605779
    F  EMPTY (no value, no formula)
[32] A="Uttar Pradesh"
    B:E  ='Worm intensity by program'!D22/'Worm intensity by program'!D$4   <- as written in B32  (pattern 1 of 3 in this row)  fmt 0%
        values: B=2.947638493, C=0.01599863166, D=0.04042563017, E=0
    G  ="Calculated "&A32&" intensity adjustment"   <- as written in G32  (pattern 2 of 3 in this row)
        values: G=Calculated Uttar Pradesh intensity adjus…
    H  =sumproduct(B$2:E$2,B32:E32)   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.4566732577
    F  EMPTY (no value, no formula)
[33] A="Delhi"
    B:E  ='Worm intensity by program'!D23/'Worm intensity by program'!D$4   <- as written in B33  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.03865265167, C=0.01958317447, D=0.002755246605, E=0
    G  ="Calculated "&A33&" intensity adjustment"   <- as written in G33  (pattern 2 of 3 in this row)
        values: G=Calculated Delhi intensity adjustment
    H  =sumproduct(B$2:E$2,B33:E33)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.009561947903
    F  EMPTY (no value, no formula)
[34] A="Chhattisgarh"
    B:E  ='Worm intensity by program'!D24/'Worm intensity by program'!D$4   <- as written in B34  (pattern 1 of 3 in this row)  fmt 0%
        values: B=3.039131116, C=0.0001763843566, D=0.01354765581, E=0
    G  ="Calculated "&A34&" intensity adjustment"   <- as written in G34  (pattern 2 of 3 in this row)
        values: G=Calculated Chhattisgarh intensity adjust…
    H  =sumproduct(B$2:E$2,B34:E34)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.4599604218
    F  EMPTY (no value, no formula)
[35] A="Pakistan"
    B:E  ='Worm intensity by program'!D25/'Worm intensity by program'!D$4   <- as written in B35  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2473256312, C=0.4223602484, D=0.004694835681, E=0
    G  ="Calculated "&A35&" intensity adjustment"   <- as written in G35  (pattern 2 of 3 in this row)
        values: G=Calculated Pakistan intensity adjustment
    H  =sumproduct(B$2:E$2,B35:E35)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.1018613326
    F  EMPTY (no value, no formula)
[36] A="Nigeria"
    B:E  ='Worm intensity by program'!D26/'Worm intensity by program'!D$4   <- as written in B36  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2718737061, C=0.01797627997, D=0.01042085682, E=0.01637747995
    G  ="Calculated "&A36&" intensity adjustment"   <- as written in G36  (pattern 2 of 3 in this row)
        values: G=Calculated Nigeria intensity adjustment
    H  =sumproduct(B$2:E$2,B36:E36)   <- as written in H36  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.05315474694
    F  EMPTY (no value, no formula)
[38] A="Sightsavers"
[39] A="Guinea"
    B:E  ='Worm intensity by program'!D29/'Worm intensity by program'!D$4   <- as written in B39  (pattern 1 of 3 in this row)  fmt 0%
        values: B=#REF!, C=0, D=0, E=0
    G  ="Calculated "&A39&" intensity adjustment"   <- as written in G39  (pattern 2 of 3 in this row)
        values: G=Calculated Guinea intensity adjustment
    H  =sumproduct(B$2:E$2,B39:E39)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=#REF!
    F  EMPTY (no value, no formula)
[40] A="DRC"
    B:E  ='Worm intensity by program'!D30/'Worm intensity by program'!D$4   <- as written in B40  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0, C=0, D=0, E=0
    G  ="Calculated "&A40&" intensity adjustment"   <- as written in G40  (pattern 2 of 3 in this row)
        values: G=Calculated DRC intensity adjustment
    H  =sumproduct(B$2:E$2,B40:E40)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0
    F  EMPTY (no value, no formula)
[41] A="Nigeria"
    B:E  ='Worm intensity by program'!D31/'Worm intensity by program'!D$4   <- as written in B41  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0, C=0, D=0, E=0
    G  ="Calculated "&A41&" intensity adjustment"   <- as written in G41  (pattern 2 of 3 in this row)
        values: G=Calculated Nigeria intensity adjustment
    H  =sumproduct(B$2:E$2,B41:E41)   <- as written in H41  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0
    F  EMPTY (no value, no formula)
[43] A="The END Fund"
[44] A="Zimbabwe"
    B:E  ='Worm intensity by program'!D34/'Worm intensity by program'!D$4   <- as written in B44  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.002165482698, C=0.0005167242218, D=0.005462621016, E=0.04087677204
    G  ="Calculated "&A44&" intensity adjustment"   <- as written in G44  (pattern 2 of 3 in this row)
        values: G=Calculated Zimbabwe intensity adjustment
    H  =sumproduct(B$2:E$2,B44:E44)   <- as written in H44  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.01839182616
    F  EMPTY (no value, no formula)
[45] A="DRC"
    B:E  ='Worm intensity by program'!D35/'Worm intensity by program'!D$4   <- as written in B45  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1383775838, C=0.02459487997, D=0.03201295652, E=0.03738561218
    G  ="Calculated "&A45&" intensity adjustment"   <- as written in G45  (pattern 2 of 3 in this row)
        values: G=Calculated DRC intensity adjustment
    H  =sumproduct(B$2:E$2,B45:E45)   <- as written in H45  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.0490040014
    F  EMPTY (no value, no formula)
[46] A="Nigeria"
    B:E  ='Worm intensity by program'!D36/'Worm intensity by program'!D$4   <- as written in B46  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2680349743, C=0.03169469119, D=0.1331132804, E=0.003057835903
    G  ="Calculated "&A46&" intensity adjustment"   <- as written in G46  (pattern 2 of 3 in this row)
        values: G=Calculated Nigeria intensity adjustment
    H  =sumproduct(B$2:E$2,B46:E46)   <- as written in H46  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.0861165683
    F  EMPTY (no value, no formula)
[47] A="Ethiopia"
    B:E  ='Worm intensity by program'!D37/'Worm intensity by program'!D$4   <- as written in B47  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02810697475, C=0.0135500673, D=0.007956694535, E=0.01870706739
    G  ="Calculated "&A47&" intensity adjustment"   <- as written in G47  (pattern 2 of 3 in this row)
        values: G=Calculated Ethiopia intensity adjustment
    H  =sumproduct(B$2:E$2,B47:E47)   <- as written in H47  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.01611839162
    F  EMPTY (no value, no formula)
[48] A="Weighted average of anonymized locations"
    B:E  ='Worm intensity by program'!D38/'Worm intensity by program'!D$4   <- as written in B48  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3860528051, C=0.01215333077, D=0.01171792492, E=0.03160505089
    G  ="Calculated "&A48&" intensity adjustment"   <- as written in G48  (pattern 2 of 3 in this row)
        values: G=Calculated Weighted average of anonymize…
    H  =sumproduct(B$2:E$2,B48:E48)   <- as written in H48  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.07588831822
    F  EMPTY (no value, no formula)
[50] A="HKI"
[51] A="Burkina Faso"
    B:E  ='Worm intensity by program'!D41/'Worm intensity by program'!$D$4   <- as written in B51  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0005807803908, C=0.0002700917423, D=0.00117283333, E=0
    G  ="Calculated "&A51&" intensity adjustment"   <- as written in G51  (pattern 2 of 3 in this row)
        values: G=Calculated Burkina Faso intensity adjust…
    H  =sumproduct(B$2:E$2,B51:E51)   <- as written in H51  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.000479480819
    I  entered values: I=0.000479480819
    F  EMPTY (no value, no formula)
[52] A="Guinea"
    B:E  ='Worm intensity by program'!D42/'Worm intensity by program'!$D$4   <- as written in B52  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.01105946694, C=0.001775309637, D=0.003238491063, E=0
    G  ="Calculated "&A52&" intensity adjustment"   <- as written in G52  (pattern 2 of 3 in this row)
        values: G=Calculated Guinea intensity adjustment
    H  =sumproduct(B$2:E$2,B52:E52)   <- as written in H52  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.002896763805
    I  entered values: I=0.002896763805
    F  EMPTY (no value, no formula)
[53] A="Mali"
    B:E  ='Worm intensity by program'!D43/'Worm intensity by program'!$D$4   <- as written in B53  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0001000834705, C=0.0001644544732, D=0.001263636949, E=0
    G  ="Calculated "&A53&" intensity adjustment"   <- as written in G53  (pattern 2 of 3 in this row)
        values: G=Calculated Mali intensity adjustment
    H  =sumproduct(B$2:E$2,B53:E53)   <- as written in H53  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0004187717761
    I  entered values: I=0.0004187717761
    F  EMPTY (no value, no formula)
[54] A="Cameroon"
    B:E  ='Worm intensity by program'!D44/'Worm intensity by program'!$D$4   <- as written in B54  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07957701952, C=0.002466728943, D=0.001714725776, E=0
    G  ="Calculated "&A54&" intensity adjustment"   <- as written in G54  (pattern 2 of 3 in this row)
        values: G=Calculated Cameroon intensity adjustment
    H  =sumproduct(B$2:E$2,B54:E54)   <- as written in H54  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.01282098
    I  entered values: I=0.01282098
    F  EMPTY (no value, no formula)
[55] A="DRC"
    B:E  ='Worm intensity by program'!D45/'Worm intensity by program'!$D$4   <- as written in B55  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1030681742, C=0.003653236611, D=0.002834615444, E=0
    G  ="Calculated "&A55&" intensity adjustment"   <- as written in G55  (pattern 2 of 3 in this row)
        values: G=Calculated DRC intensity adjustment
    H  =sumproduct(B$2:E$2,B55:E55)   <- as written in H55  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.01685859625
    I  entered values: I=0.01685859625
    F  EMPTY (no value, no formula)
[56] A="Kenya"
    B:E  ='Worm intensity by program'!D46/'Worm intensity by program'!$D$4   <- as written in B56  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.004177165236, C=0.0006778475392, D=0.00108278194, E=0
    G  ="Calculated "&A56&" intensity adjustment"   <- as written in G56  (pattern 2 of 3 in this row)
        values: G=Calculated Kenya intensity adjustment
    H  =sumproduct(B$2:E$2,B56:E56)   <- as written in H56  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.001053086498
    I  entered values: I=0.001053086498
    F  EMPTY (no value, no formula)
[57] A="Mozambique"
    B:E  ='Worm intensity by program'!D47/'Worm intensity by program'!$D$4   <- as written in B57  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.01906905824, C=0.006834221952, D=0.002686203076, E=0
    G  ="Calculated "&A57&" intensity adjustment"   <- as written in G57  (pattern 2 of 3 in this row)
        values: G=Calculated Mozambique intensity adjustme…
    H  =sumproduct(B$2:E$2,B57:E57)   <- as written in H57  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.004691352952
    I  entered values: I=0.004691352952
    F  EMPTY (no value, no formula)
[58] A="Niger"
    B:E  ='Worm intensity by program'!D48/'Worm intensity by program'!$D$4   <- as written in B58  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.0005363109596, C=5.096832041e-05, D=0.0004067618181, E=0
    G  ="Calculated "&A58&" intensity adjustment"   <- as written in G58  (pattern 2 of 3 in this row)
        values: G=Calculated Niger intensity adjustment
    H  =sumproduct(B$2:E$2,B58:E58)   <- as written in H58  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0002101204374
    I  entered values: I=0.0002101204374
    F  EMPTY (no value, no formula)
[59] A="Côte d'Ivoire"
    B:E  ='Worm intensity by program'!D49/'Worm intensity by program'!$D$4   <- as written in B59  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.01548813237, C=0.001987654118, D=0.002709510446, E=0
    G  ="Calculated "&A59&" intensity adjustment"   <- as written in G59  (pattern 2 of 3 in this row)
        values: G=Calculated Côte d'Ivoire intensity adjus…
    H  =sumproduct(B$2:E$2,B59:E59)   <- as written in H59  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.003434221108
    I  entered values: I=0.003434221108
    F  EMPTY (no value, no formula)
[60] A="Nigeria"
    B:E  ='Worm intensity by program'!D50/'Worm intensity by program'!$D$4   <- as written in B60  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1280575543, C=0.0008903365512, D=0.001590127038, E=0
    G  ="Calculated "&A60&" intensity adjustment"   <- as written in G60  (pattern 2 of 3 in this row)
        values: G=Calculated Nigeria intensity adjustment
    H  =sumproduct(B$2:E$2,B60:E60)   <- as written in H60  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.01981922173
    I  entered values: I=0.01981922173
    F  EMPTY (no value, no formula)
```
