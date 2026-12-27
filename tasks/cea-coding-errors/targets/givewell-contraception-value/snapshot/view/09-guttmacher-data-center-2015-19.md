# Guttmacher data center 2015-19 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Women 15-49"
[3] A="Country" | B="Average annual no. of unintended pregnancies per 1,000 women aged 15–49, 2015-2019" | C="Unintended pregnancy rate among women using modern contraception who want to avoid pregnancy" | D="% of women aged 15–49 who want to avoid pregnancy, 2019" | E="Among women aged 15–49 who want to avoid pregnancy, % using a modern method, 2019" [note] | F="Unintended pregnancy rate among women not using modern contraception who want to avoid becoming pregnant" | G="Estimate: Unintended pregnancies averted per year of modern contraception"
[4] A="Côte dIvoire" [note]
    B  entered values: B=96  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C4  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.47, E=0.46  fmt 0%
    F  =(B4/1000-C4*E4*D4)/((1-E4)*D4)   <- as written in F4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3533765169
    G  =F4-C4   <- as written in G4  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.3241765169
[5] A="Ethiopia"
    B  entered values: B=79  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.42, E=0.64  fmt 0%
    F  =(B5/1000-C5*E5*D5)/((1-E5)*D5)   <- as written in F5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.4705756614
    G  =F5-C5   <- as written in G5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.4413756614
[6] A="Indonesia"
    B  entered values: B=40  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.52, E=0.81  fmt 0%
    F  =(B6/1000-C6*E6*D6)/((1-E6)*D6)   <- as written in F6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.2803740891
    G  =F6-C6   <- as written in G6  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.2511740891
[7] A="Kenya"
    B  entered values: B=113  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C7  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.58, E=0.77  fmt 0%
    F  =(B7/1000-C7*E7*D7)/((1-E7)*D7)   <- as written in F7  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.74931994
    G  =F7-C7   <- as written in G7  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.72011994
[8] A="Madagascar"
    B  entered values: B=95  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.54, E=0.63  fmt 0%
    F  =(B8/1000-C8*E8*D8)/((1-E8)*D8)   <- as written in F8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.4257565566
    G  =F8-C8   <- as written in G8  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.3965565566
[9] A="Malawi"
    B  entered values: B=115  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C9  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.61, E=0.76  fmt 0%
    F  =(B9/1000-C9*E9*D9)/((1-E9)*D9)   <- as written in F9  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.693052459
    G  =F9-C9   <- as written in G9  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.663852459
[10] A="Myanmar"
    B  entered values: B=35  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C10  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.41, E=0.77  fmt 0%
    F  =(B10/1000-C10*E10*D10)/((1-E10)*D10)   <- as written in F10  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.2733993637
    G  =F10-C10   <- as written in G10  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.2441993637
[11] A="Niger"
    B  entered values: B=49  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C11  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.31, E=0.47  fmt 0%
    F  =(B11/1000-C11*E11*D11)/((1-E11)*D11)   <- as written in F11  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.2723405965
    G  =F11-C11   <- as written in G11  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.2431405965
[12] A="Nigeria"
    B  entered values: B=68  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.31, E=0.39  fmt 0%
    F  =(B12/1000-C12*E12*D12)/((1-E12)*D12)   <- as written in F12  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3409292438
    G  =F12-C12   <- as written in G12  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.3117292438
[13] A="Rwanda"
    B  entered values: B=98  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C13  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.44, E=0.68  fmt 0%
    F  =(B13/1000-C13*E13*D13)/((1-E13)*D13)   <- as written in F13  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.6339727273
    G  =F13-C13   <- as written in G13  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.6047727273
[14] A="Togo"
    B  entered values: B=100  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C14  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.46, E=0.45  fmt 0%
    F  =(B14/1000-C14*E14*D14)/((1-E14)*D14)   <- as written in F14  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3713660079
    G  =F14-C14   <- as written in G14  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.3421660079
[15] A="Uganda"
    B  entered values: B=145  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C15  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.53, E=0.57  fmt 0%
    F  =(B15/1000-C15*E15*D15)/((1-E15)*D15)   <- as written in F15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.5975369899
    G  =F15-C15   <- as written in G15  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.5683369899
[16] A="Zambia"
    B  entered values: B=123  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C16  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.51, E=0.67  fmt 0%
    F  =(B16/1000-C16*E16*D16)/((1-E16)*D16)   <- as written in F16  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.6715529412
    G  =F16-C16   <- as written in G16  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.6423529412
[17] A="Zimbabwe"
    B  entered values: B=74  fmt #,##0
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C17  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.57, E=0.85  fmt 0%
    F  =(B17/1000-C17*E17*D17)/((1-E17)*D17)   <- as written in F17  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.7000304094
    G  =F17-C17   <- as written in G17  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.6708304094
[18] A="Burkina Faso"
    B  entered values: B=75
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C18  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.49, E=0.56  fmt 0%
    F  =(B18/1000-C18*E18*D18)/((1-E18)*D18)   <- as written in F18  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3107027829
    G  =F18-C18   <- as written in G18  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.2815027829
[19] A="Chad"
    B  entered values: B=60
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C19  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.25, E=0.24  fmt 0%
    F  =(B19/1000-C19*E19*D19)/((1-E19)*D19)   <- as written in F19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3065684211
    G  =F19-C19   <- as written in G19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.2773684211
[20] A="Democratic Republic of the Congo"
    B  entered values: B=117
    C  =(0.006+0.014+0.017+0.055+0.054)/5   <- as written in C20  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.0292
    D:E  entered values: D=0.43, E=0.26  fmt 0%
    F  =(B20/1000-C20*E20*D20)/((1-E20)*D20)   <- as written in F20  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.3574338152
    G  =F20-C20   <- as written in G20  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.3282338152
[21] A="Median"
    B:G  =MEDIAN(B4:B20)   <- as written in B21  fmt #,##0
        values: B=95, C=0.0292, D=0.47, E=0.63, F=0.3713660079, G=0.3421660079
[22] A="Notes/sources" | B="Accessed from Guttmacher Institute Data Center" | C="Polis et al 2016; Figure 3. We take an average of the failure rates of the modern methods." | D:E="Guttmacher Institute Data Center" | F:G="Calculation"
[26] A="Adolescents (15-19)"
[29] A="Country" | B="Adolescent birth rate" | C="Average annual no. of unintended pregnancies per women aged 15–19, 2015-2019" | D="Unintended pregnancy rate among women using modern contraception who want to avoid pregnancy" | E="% of women aged 15–19 who want to avoid pregnancy, 2019 [1]" | F="Among women aged 15–19 who want to avoid pregnancy, % using a modern method, 2019 [2, 1]" | G="Unintended pregnancy rate among women not using modern contraception who want to avoid becoming pregnant" | H="Estimate: Unintended pregnancies averted per year of modern contraception"
[30] A="Côte d'Ivoire"
    B  entered values: B=31.32
    C  =B30*(0.49/0.57)   <- as written in C30  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=26.92421053
    D  =6.5%   <- as written in D30  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.39, F=0.41  fmt 0%
    G  =(C30/1000-D30*F30*E30)/((1-F30)*E30)   <- as written in G30  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.07184141906
    H  =G30-D30   <- as written in H30  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.006841419063
[31] A="Ethiopia"
    B  entered values: B=86.82
    C  =B31*(0.49/0.57)   <- as written in C31  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=74.63473684
    D  =6.5%   <- as written in D31  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.15, F=0.64  fmt 0%
    G  =(C31/1000-D31*F31*E31)/((1-F31)*E31)   <- as written in G31  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=1.266569201
    H  =G31-D31   <- as written in H31  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=1.201569201
[32] A="Indonesia"
    B  entered values: B=150.3
    C  =B32*(0.49/0.57)   <- as written in C32  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=129.2052632
    D  =6.5%   <- as written in D32  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.06, F=0.75  fmt 0%
    G  =(C32/1000-D32*F32*E32)/((1-F32)*E32)   <- as written in G32  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=8.418684211
    H  =G32-D32   <- as written in H32  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=8.353684211
[33] A="Kenya"
    B  entered values: B=43.8
    C  =B33*(0.49/0.57)   <- as written in C33  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=37.65263158
    D  =6.5%   <- as written in D33  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.22, F=0.53  fmt 0%
    G  =(C33/1000-D33*F33*E33)/((1-F33)*E33)   <- as written in G33  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.2908475008
    H  =G33-D33   <- as written in H33  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.2258475008
[34] A="Madagascar"
    B  entered values: B=74.63
    C  =B34*(0.49/0.57)   <- as written in C34  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=64.15561404
    D  =6.5%   <- as written in D34  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.33, F=0.55  fmt 0%
    G  =(C34/1000-D34*F34*E34)/((1-F34)*E34)   <- as written in G34  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.3525798925
    H  =G34-D34   <- as written in H34  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.2875798925
[35] A="Malawi"
    B  entered values: B=95.99
    C  =B35*(0.49/0.57)   <- as written in C35  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=82.5177193
    D  =6.5%   <- as written in D35  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.27, F=0.59  fmt 0%
    G  =(C35/1000-D35*F35*E35)/((1-F35)*E35)   <- as written in G35  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.6518809331
    H  =G35-D35   <- as written in H35  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.5868809331
[36] A="Myanmar"
    B  entered values: B=143
    C  =B36*(0.49/0.57)   <- as written in C36  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=122.9298246
    D  =6.5%   <- as written in D36  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.09, F=0.75  fmt 0%
    G  =(C36/1000-D36*F36*E36)/((1-F36)*E36)   <- as written in G36  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=5.268547758
    H  =G36-D36   <- as written in H36  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=5.203547758
[37] A="Niger"
    B  entered values: B=135.6
    C  =B37*(0.49/0.57)   <- as written in C37  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=116.5684211
    D  =6.5%   <- as written in D37  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.18, F=0.36  fmt 0%
    G  =(C37/1000-D37*F37*E37)/((1-F37)*E37)   <- as written in G37  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.975316155
    H  =G37-D37   <- as written in H37  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.910316155
[38] A="Nigeria"
    B  entered values: B=111.4
    C  =B38*(0.49/0.57)   <- as written in C38  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=95.76491228
    D  =6.5%   <- as written in D38  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.11, F=0.31  fmt 0%
    G  =(C38/1000-D38*F38*E38)/((1-F38)*E38)   <- as written in G38  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=1.232521901
    H  =G38-D38   <- as written in H38  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=1.167521901
[39] A="Rwanda"
    B  entered values: B=134.6
    C  =B39*(0.49/0.57)   <- as written in C39  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=115.7087719
    D  =6.5%   <- as written in D39  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.06, F=0.33  fmt 0%
    G  =(C39/1000-D39*F39*E39)/((1-F39)*E39)   <- as written in G39  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=2.846312735
    H  =G39-D39   <- as written in H39  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=2.781312735
[40] A="Togo"
    B  entered values: B=72.42
    C  =B40*(0.49/0.57)   <- as written in C40  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=62.25578947
    D  =6.5%   <- as written in D40  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.25, F=0.49  fmt 0%
    G  =(C40/1000-D40*F40*E40)/((1-F40)*E40)   <- as written in G40  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.4258297214
    H  =G40-D40   <- as written in H40  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.3608297214
[41] A="Uganda"
    B  entered values: B=36.11
    C  =B41*(0.49/0.57)   <- as written in C41  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=31.04192982
    D  =6.5%   <- as written in D41  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.26, F=0.46  fmt 0%
    G  =(C41/1000-D41*F41*E41)/((1-F41)*E41)   <- as written in G41  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.1657259959
    H  =G41-D41   <- as written in H41  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.1007259959
[42] A="Zambia"
    B  entered values: B=78.97
    C  =B42*(0.49/0.57)   <- as written in C42  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=67.88649123
    D  =6.5%   <- as written in D42  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.24, F=0.45  fmt 0%
    G  =(C42/1000-D42*F42*E42)/((1-F42)*E42)   <- as written in G42  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.461109782
    H  =G42-D42   <- as written in H42  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.396109782
[43] A="Zimbabwe"
    B  entered values: B=36.46
    C  =B43*(0.49/0.57)   <- as written in C43  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=31.34280702
    D  =6.5%   <- as written in D43  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.17, F=0.7  fmt 0%
    G  =(C43/1000-D43*F43*E43)/((1-F43)*E43)   <- as written in G43  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=0.4628981768
    H  =G43-D43   <- as written in H43  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=0.3978981768
[44] A="Burkina Faso"
    C  =B44*(0.49/0.57)   <- as written in C44  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=0
    D  =6.5%   <- as written in D44  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.25, F=0.48  fmt 0%
    G  =(C44/1000-D44*F44*E44)/((1-F44)*E44)   <- as written in G44  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=-0.06
    H  =G44-D44   <- as written in H44  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=-0.125
[45] A="Chad"
    C  =B45*(0.49/0.57)   <- as written in C45  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=0
    D  =6.5%   <- as written in D45  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.14, F=0.16  fmt 0%
    G  =(C45/1000-D45*F45*E45)/((1-F45)*E45)   <- as written in G45  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=-0.01238095238
    H  =G45-D45   <- as written in H45  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=-0.07738095238
[46] A="Democratic Republic of the Congo"
    C  =B46*(0.49/0.57)   <- as written in C46  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=0
    D  =6.5%   <- as written in D46  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.065
    E:F  entered values: E=0.27, F=0.27  fmt 0%
    G  =(C46/1000-D46*F46*E46)/((1-F46)*E46)   <- as written in G46  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: G=-0.02404109589
    H  =G46-D46   <- as written in H46  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: H=-0.08904109589
[47] A="Median"
    B:H  =MEDIAN(B30:B46)   <- as written in B47
        values: B=82.895, C=64.15561404, D=0.065, E=0.22, F=0.48, G=0.461109782, H=0.396109782
[48] A="Notes/sources" | B="Guttmacher Institute Data Center" | C="Calculated based on ratio of births to unintended pregnancies implied by Darroch et al (2016): "In 2016, adolescent women aged 15–19 in developing regions will have an estimated 21 million pregnancies, of which about 12 million will result in a birth (Table 1).10 About half (49%) of pregnancies to women in this age-group are unintended, and more than half of these end in induced abortion. An estim…" | D="Polis et al 2016; Figure 3. We take an average of the failure rates of the modern methods. Adjusted upward by 4% based on Adding It Up estimate of higher failure rates among 15-19 yos." | E:F="Guttmacher Institute Data Center" | G:H="Calculation"
```
