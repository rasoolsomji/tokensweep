# Baseline Data Analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DSW Baseline Data Kenya: Percentages are weighted for the size of the installation rounds. The following installation rounds were combined when weighting: KKM and KKM2 and UGS5 and UGS. Uganda: The numbers reported here are only for the Manafwa installation round only. Malawi: Though surveys used for baseline data collection included questions on self reported types of water treatment, our baselin…"
[3] C="Kenya (2014-2015)" | E="Uganda" | G="Malawi"
[4] C="N" | D="%" | E="N" | F="%" | G="N" | H="%"
[5] B="Number of water points installed (through the end 2016)" | D="-" | F="-" | H="-"
    C  ='Baseline Data Representation'!AL29   <- as written in C5  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=20013
    E  ='Baseline Data Representation'!N19   <- as written in E5  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=5731
    G  ='Baseline Data Representation'!L9   <- as written in G5  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=3806
[6] B="Total number of water points/dispensers surveyed at baseline" [note] | D="-" | F="-" | H="-"
    C  entered values: C=143  fmt #,##0
    E  ='Baseline Data Representation'!E21   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=49
    G  ='Baseline Data Representation'!L11   <- as written in G6  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=15
[7] B="Total number of households interviewed at baseline This number reflects those households who consented to the survey" | D="-" | F="-" | H="-"
    C,E,G  entered values: C=1043, E=393, G=117  fmt #,##0
[8] B="Total number of targeted households who did not consent to the survey at baseline If the household did not provide consent to be surveyed, they were replaced with the next household on the randomized list" | D="-" | F="-" | H="-"
    C,E,G  entered values: C=24, E=0, G=0  fmt #,##0
[10] B="Regularly use the water point If households report not regularly using the sampled water point the interview is concluded."
[11] B="Yes"
    C,G  entered values: C=988, G=117  fmt #,##0
    D  entered values: D=0.9488717  fmt 0.00%
    E  =E7-E12   <- as written in E11  (pattern 1 of 3 in this row)  fmt #,##0
        values: E=391
    F  =E11/$E$13   <- as written in F11  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.9949109415
    H  =G11/$G$7   <- as written in H11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[12] B="No"
    C,E,G  entered values: C=55, E=2, G=0  fmt #,##0
    D  entered values: D=0.0511283  fmt 0.00%
    F  =E12/$E$13   <- as written in F12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005089058524
    H  =G12/$G$7   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0
[13] B="Total"
    C  =sum(C9:C12)   <- as written in C13  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=1043
    D,F  =sum(D11:D12)   <- as written in D13  (pattern 2 of 5 in this row)  fmt 0.00%
        values: D=1, F=1
    E  =SUM(E9:E12)   <- as written in E13  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=393
    G  =G9+G10   <- as written in G13  (pattern 4 of 5 in this row)  fmt #,##0
        values: G=0
    H  =G13/$G$7   <- as written in H13  (pattern 5 of 5 in this row)  fmt 0.00%
        values: H=0
[15] B="Provided a glass of drinking water Households are asked for a glass of drinking water before they are asked about water treatment methods and test for chlorine if they reported regularly using the sampled water point. Therefore, this is a qualifying variable for water treatment methods."
[16] B="Yes"
    C,G  entered values: C=962, G=117  fmt #,##0
    D  entered values: D=0.9756783  fmt 0.00%
    E  =352+29   <- as written in E16  (pattern 1 of 3 in this row)  fmt #,##0
        values: E=381
    F  =E16/$E$19   <- as written in F16  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.9744245524
    H  =G16/$G$19   <- as written in H16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[17] B="No"
    C,E,G  entered values: C=26, E=9, G=0  fmt #,##0
    D  =1-D16   <- as written in D17  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.0243217
    F  =E17/$E$19   <- as written in F17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.02301790281
    H  =G17/$G$19   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0
[18] B="Missing"
    C,E,G  entered values: C=0, E=1, G=0  fmt #,##0
    D  entered values: D=0  fmt 0%
    F  =E18/$E$19   <- as written in F18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.002557544757
    H  =G18/$G$19   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0
[19] B="Total"
    C,F  =sum(C16:C18)   <- as written in C19  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=988, F=1
    D:E  =SUM(D16:D18)   <- as written in D19  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=1, E=391
    G  =G16+G17   <- as written in G19  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=117
    H  =G19/$G$19   <- as written in H19  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=1
[21] B="Self reported water treatment If respondents provided a glass of drinking water, they were asked if the drinking water in the glass was treated with anything."
[22] B="Yes"
    C,E,G  entered values: C=283, E=34, G=0  fmt #,##0
    D  entered values: D=0.2939873  fmt 0.00%
    F  =E22/$E$26   <- as written in F22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.08717948718
    H  =G22/$G$26   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0
[23] B="No"
    C,E,G  entered values: C=672, E=346, G=116  fmt #,##0
    D  entered values: D=0.6729138  fmt 0.00%
    F  =E23/$E$26   <- as written in F23  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.8871794872
    H  =G23/$G$26   <- as written in H23  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.9914529915
[24] B="Don’t know if they treated their water"
    C,E  entered values: C=7, E=1  fmt #,##0
    D  entered values: D=0.0087772  fmt 0.00%
    F  =E24/$E$26   <- as written in F24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.002564102564
    G  entered values: G=1
    H  =G24/$G$26   <- as written in H24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.008547008547
[25] B="Didn't provide a glass of water"
    C  =$C$17   <- as written in C25  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=26
    D  entered values: D=0.0243217  fmt 0.00%
    E  =E17   <- as written in E25  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=9
    F  =E25/$E$26   <- as written in F25  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.02307692308
    G  entered values: G=0
    H  =G25/$G$26   <- as written in H25  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=0
[26] B="Total"
    C  =sum(C22:C25)   <- as written in C26  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=988
    D:G  =SUM(D22:D25)   <- as written in D26  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=1, E=390, F=1, G=117
    H  =G26/$G$26   <- as written in H26  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[28] B="Self reported types of water treatment If respondents self reported treating their water in the previous question (i.e., they state "yes"), then we collected what treatment method was used. Note: Respondents could provide multiple responses if they treated the drinking water in the glass provided with multiple treatment methods. Therefore, the total of responses for the type of water treatment can…"
[29] B="WaterGuard" | G:H="-"
    C,E  entered values: C=97, E=10  fmt #,##0
    D  entered values: D=0.1052119  fmt 0.00%
    F  =E29/$E$26   <- as written in F29  fmt 0.00%
        values: F=0.02564102564
[30] B="Aquatabs" | G:H="-"
    C,E  entered values: C=2, E=2  fmt #,##0
    D  entered values: D=0.0022795  fmt 0.00%
    F  =E30/$E$26   <- as written in F30  fmt 0.00%
        values: F=0.005128205128
[31] B="PUR" | G:H="-"
    C,E  entered values: C=1, E=0  fmt #,##0
    D  entered values: D=0.00083  fmt 0.00%
    F  =E31/$E$26   <- as written in F31  fmt 0.00%
        values: F=0
[32] B="Filtered" | G:H="-"
    C,E  entered values: C=119, E=8  fmt #,##0
    D  entered values: D=0.1180031  fmt 0.00%
    F  =E32/$E$26   <- as written in F32  fmt 0.00%
        values: F=0.02051282051
[33] B="Boiled" | G:H="-"
    C,E  entered values: C=46, E=15  fmt #,##0
    D  entered values: D=0.0481834  fmt 0.00%
    F  =E33/$E$26   <- as written in F33  fmt 0.00%
        values: F=0.03846153846
[34] B="Solar Disinfection" | G:H="-"
    C,E  entered values: C=0, E=1  fmt #,##0
    D  entered values: D=0  fmt 0.00%
    F  =E34/$E$26   <- as written in F34  fmt 0.00%
        values: F=0.002564102564
[35] B="Other Chlorine" | G:H="-"
    C,E  entered values: C=23, E=0  fmt #,##0
    D  entered values: D=0.0233231  fmt 0.00%
    F  =E35/$E$26   <- as written in F35  fmt 0.00%
        values: F=0
[36] B="Doesn't know the treatment" | G:H="-"
    C,E  entered values: C=47, E=0  fmt #,##0
    D  entered values: D=0.0389187  fmt 0.00%
    F  =E36/$E$26   <- as written in F36  fmt 0.00%
        values: F=0
[38] B="No treatment"
    C,E,G  =C23   <- as written in C38  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=672, E=346, G=116
    D  =$D$23   <- as written in D38  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.6729138
    F  =E38/$E$26   <- as written in F38  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.8871794872
    H  =G38/$G$7   <- as written in H38  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=0.9914529915
[39] B="Don’t know if they treated their water"
    C,E,G  =C24   <- as written in C39  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=7, E=1, G=1
    D  =$D$24   <- as written in D39  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.0087772
    F  =E39/$E$26   <- as written in F39  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.002564102564
    H  =G39/$G$7   <- as written in H39  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=0.008547008547
[40] B="Didn't provide a glass of water"
    C  =$C$17   <- as written in C40  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=26
    D  =$D$17   <- as written in D40  (pattern 2 of 5 in this row)  fmt 0.00%
        values: D=0.0243217
    E  =E17   <- as written in E40  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=9
    F  =E40/$E$26   <- as written in F40  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.02307692308
    G  =G25   <- as written in G40  (pattern 5 of 5 in this row)
        values: G=0
    H  entered values: H=0  fmt 0.00%
[42] B="% of households who report using non-chlorine treatment methods If respondents self reported treating their water (see above), we collect what treatment method was used. If they treated their water but don't report using waterguard or the chlorine dispenser (see options above) for treatment at all, then we describe these methods as "non-chlorine treatment methods" below. If they treated their wate…"
[43] B="Non-chlorine treatment methods only (i.e., no waterquard /chlorine dispenser at all)" | G:H="-"
    C  entered values: C=124  fmt #,##0
    D  entered values: D=0.1327956  fmt 0.00%
    E  =8+13+1   <- as written in E43  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=22
    F  =E43/$E$50   <- as written in F43  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.05641025641
[44] B="Non-chlorine treatment AND chlorine treatment methods" | G:H="-"
    C  =3+1   <- as written in C44  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=4
    D  entered values: D=0.0032634  fmt 0.00%
    E  =1   <- as written in E44  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1
    F  =E44/$E$50   <- as written in F44  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.002564102564
[45] B="Chlorine treatment methods only" | G:H="-"
    C  entered values: C=108  fmt #,##0
    D  entered values: D=0.1190096  fmt 0.00%
    E  =2+9   <- as written in E45  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=11
    F  =E45/$E$50   <- as written in F45  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.02820512821
[46] B="Treated water but doesn't know the treatment" | G:H="-"
    C  =C36   <- as written in C46  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=47
    D  =$D$36   <- as written in D46  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0389187
    E  entered values: E=0  fmt #,##0
    F  =E46/$E$50   <- as written in F46  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0
[47] B="No treatment" | G:H="-"
    C,E  =C23   <- as written in C47  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=672, E=346
    D  =$D$23   <- as written in D47  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.6729138
    F  =E47/$E$50   <- as written in F47  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.8871794872
[48] B="Don’t know if they treated their water" | G:H="-"
    C,E  =C24   <- as written in C48  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=7, E=1
    D  =$D$24   <- as written in D48  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0087772
    F  =E48/$E$50   <- as written in F48  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.002564102564
[49] B="Didn't provide a glass of water" | G:H="-"
    C  =$C$17   <- as written in C49  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=26
    D  =$D$17   <- as written in D49  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.0243217
    E  =E25   <- as written in E49  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=9
    F  =E49/$E$50   <- as written in F49  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.02307692308
[50] B="Total" | G:H="-"
    C:E  =SUM(C43:C49)   <- as written in C50  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=988, D=1, E=390
    F  =sum(F43:F49)   <- as written in F50  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=1
[52] B="% of households who treat their water with chlorine We only conducted TCR and FCR tests if the respondent provides a glass of drinking water, and we report the rates separately as they are two separate measures."
[53] B="TCR rate"
[54] B="Provided a glass drinking water and tested"
    C,G  entered values: C=943, G=117  fmt #,##0
    D  entered values: D=0.9548042  fmt 0.00%
    E  =E16   <- as written in E54  (pattern 1 of 3 in this row)  fmt #,##0
        values: E=381
    F  =E54/$E$57   <- as written in F54  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.9769230769
    H  =G54/$G$57   <- as written in H54  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[55] B="Did not provide a glass of drinking water"
    C  =$C$17   <- as written in C55  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=26
    D  =$D$17   <- as written in D55  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.0243217
    E  =E17   <- as written in E55  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=9
    F  =E55/$E$57   <- as written in F55  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.02307692308
    G  entered values: G=0  fmt #,##0
    H  entered values: H=0  fmt 0.00%
[56] B="Provided a glass of drinking water but we did not test (e.g., missing testing results)"
    C,E,G  entered values: C=19, E=0, G=0  fmt #,##0
    D,H  entered values: D=0.0208741, H=0  fmt 0.00%
    F  =E56/$E$57   <- as written in F56  fmt 0.00%
        values: F=0
[57] B="Total"
    C:E,G  =SUM(C54:C56)   <- as written in C57  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=988, D=1, E=390, G=117
    F,H  =sum(F54:F56)   <- as written in F57  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=1, H=1
[59] B="TCR rate using all households surveyed for the denominator (current reporting method)"
[60] B="TCR positive"
    C,E,G  entered values: C=91, E=6, G=1  fmt #,##0
    D  entered values: D=0.098031  fmt 0.00%
    F  =E60/$E$63   <- as written in F60  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01538461538
    H  =G60/$G$63   <- as written in H60  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.008547008547
[61] B="TCR negative"
    C,E,G  entered values: C=852, E=375, G=116  fmt #,##0
    D  entered values: D=0.8766193  fmt 0.00%
    F  =E61/$E$63   <- as written in F61  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.9615384615
    H  =G61/$G$63   <- as written in H61  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.9914529915
[62] B="Didn't provide a glass of water"
    C,E,G  entered values: C=26, E=9, G=0  fmt #,##0
    D  entered values: D=0.0253497  fmt 0.00%
    F  =E62/$E$63   <- as written in F62  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02307692308
    H  =G62/$G$63   <- as written in H62  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0
[63] B="Total"
    C,E:G  =sum(C60:C62)   <- as written in C63  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=969, E=390, F=1, G=117
    D  =SUM(D60:D62)   <- as written in D63  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=1
    H  =G63/$G$63   <- as written in H63  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[65] B="TCR rate using only households who provided a glass of drinking water and tested for the denominator"
[66] B="TCR positive"
    C,E,G  entered values: C=91, E=6, G=1  fmt #,##0
    D  entered values: D=0.1002143195  fmt 0.00%
    F  =E66/$E$69   <- as written in F66  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.0157480315
    H  =G66/$G$69   <- as written in H66  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.008547008547
[67] B="95% CI for the TCR positive rate (+/-)"
    D  entered values: D=0.0205  fmt 0.00%
[68] B="TCR negative"
    C,E,G  entered values: C=852, E=375, G=116  fmt #,##0
    D  entered values: D=0.8997856805  fmt 0.00%
    F  =E68/$E$69   <- as written in F68  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.9842519685
    H  =G68/$G$69   <- as written in H68  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.9914529915
[69] B="Total"
    C  =SUM(C66:C68)   <- as written in C69  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=943
    D,F  =SUM(D66,D68)   <- as written in D69  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=1, F=1
    E,G  =sum(E66:E68)   <- as written in E69  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=381, G=117
    H  =G69/$G$69   <- as written in H69  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=1
[71] B="FCR rate"
[72] B="Provided a glass drinking water and tested"
    C  entered values: C=943  fmt #,##0
    D  entered values: D=0.9548042  fmt 0.00%
    E,G  =E54   <- as written in E72  (pattern 1 of 3 in this row)  fmt #,##0
        values: E=381, G=117
    F  =E72/$E$57   <- as written in F72  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.9769230769
    H  =G72/$G$57   <- as written in H72  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[73] B="Did not provide a glass of drinking water"
    C  =$C$17   <- as written in C73  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=26
    D  =$D$17   <- as written in D73  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.0243217
    E,G  =E55   <- as written in E73  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=9, G=0
    F  =E73/$E$57   <- as written in F73  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.02307692308
    H  entered values: H=0  fmt 0.00%
[74] B="Provided a glass of drinking water but we did not test (e.g., missing testing results)"
    C  entered values: C=19  fmt #,##0
    D,H  entered values: D=0.0208741, H=0  fmt 0.00%
    E,G  =E56   <- as written in E74  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=0, G=0
    F  =E74/$E$57   <- as written in F74  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0
[75] B="Total"
    C,F,H  =sum(C72:C74)   <- as written in C75  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=988, F=1, H=1
    D:E,G  =SUM(D72:D74)   <- as written in D75  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=1, E=390, G=117
[77] B="FCR rate using all households surveyed for the denominator (current reporting method)"
[78] B="FCR positive"
    C,E,G  entered values: C=77, E=2, G=1  fmt #,##0
    D  entered values: D=0.0833827  fmt 0.00%
    F  =E78/$E$81   <- as written in F78  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005128205128
    H  =G78/$G$63   <- as written in H78  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.008547008547
[79] B="FCR negative"
    C,E,G  entered values: C=866, E=379, G=116  fmt #,##0
    D  entered values: D=0.8912676  fmt 0.00%
    F  =E79/$E$81   <- as written in F79  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.9717948718
    H  =G79/$G$63   <- as written in H79  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.9914529915
[80] B="Didn't provide a glass of water"
    C,E,G  entered values: C=26, E=9, G=0  fmt #,##0
    D  entered values: D=0.0253497  fmt 0.00%
    F  =E80/$E$81   <- as written in F80  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02307692308
    H  =G80/$G$63   <- as written in H80  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0
[81] B="Total"
    C:D  =SUM(C78:C80)   <- as written in C81  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=969, D=1
    E:G  =sum(E78:E80)   <- as written in E81  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=390, F=1, G=117
    H  =G81/$G$63   <- as written in H81  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=1
[83] B="FCR rate using only households who provided a glass of drinking water and tested for the denominator"
[84] B="FCR positive"
    C,E,G  entered values: C=77, E=2, G=1  fmt #,##0
    D  entered values: D=0.08491542556  fmt 0.00%
    F  =E84/$E$87   <- as written in F84  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005277044855
    H  =G84/$G$69   <- as written in H84  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.008547008547
[85] B="95% CI for the FCR positive rate (+/-)"
    D  entered values: D=0.019  fmt 0.00%
[86] B="FCR negative"
    C,E,G  entered values: C=866, E=377, G=116  fmt #,##0
    D  entered values: D=0.9150845744  fmt 0.00%
    F  =E86/$E$87   <- as written in F86  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.9947229551
    H  =G86/$G$69   <- as written in H86  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.9914529915
[87] B="Total"
    C  =SUM(C84:C86)   <- as written in C87  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=943
    D,F  =SUM(D84,D86)   <- as written in D87  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=1, F=1
    E,G  =sum(E84:E86)   <- as written in E87  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=379, G=117
    H  =G87/$G$69   <- as written in H87  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=1
```
