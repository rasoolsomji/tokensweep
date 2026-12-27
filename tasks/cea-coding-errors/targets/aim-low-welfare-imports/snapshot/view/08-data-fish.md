# Data - Fish

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note:"
[2] A="API scores in green are from World Animal Protection and thus probably fine"
[3] A="API scores in blue are predicted from my R code, and thus very problematic and of limited credibility"
[5] A="Imports of finfish by country in 2020"
[6] A="Source: UK fisheries statistics S4 (2020)"
[8] A="Country" | B="Imports (t)" | C="API - Farmed Animals" | D="Worse than UK? (D)" | E="Not EU, Australia, NZ?" | F="Imports*WorsethanUK" | G="Imports*NotEUAusNZ" | H="Imports*WorsethanUK*NotEUAusNZ"
[9] A="China"
    B,D:E  entered values: B=65216.27, D=1, E=1
    C  ='Data - API'!C11   <- as written in C9  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=G
    F  =B9*D9   <- as written in F9  (pattern 2 of 4 in this row)
        values: F=65216.27
    G  =B9*E9   <- as written in G9  (pattern 3 of 4 in this row)
        values: G=65216.27
    H  =B9*D9*E9   <- as written in H9  (pattern 4 of 4 in this row)
        values: H=65216.27
[10] A="Germany"
    B,D:E  entered values: B=51272.09, D=0, E=0
    C  ='Data - API'!C17   <- as written in C10  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B10*D10   <- as written in F10  (pattern 2 of 4 in this row)
        values: F=0
    G  =B10*E10   <- as written in G10  (pattern 3 of 4 in this row)
        values: G=0
    H  =B10*D10*E10   <- as written in H10  (pattern 4 of 4 in this row)
        values: H=0
[11] A="Iceland"
    B,D:E  entered values: B=48802.94, D=0, E=1
    C  ='Data - API Predicted'!C16   <- as written in C11  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B11*D11   <- as written in F11  (pattern 2 of 4 in this row)
        values: F=0
    G  =B11*E11   <- as written in G11  (pattern 3 of 4 in this row)
        values: G=48802.94
    H  =B11*D11*E11   <- as written in H11  (pattern 4 of 4 in this row)
        values: H=0
[12] A="Sweden"
    B,D:E  entered values: B=47439.46, D=0, E=0
    C  ='Data - API'!C41   <- as written in C12  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=B
    F  =B12*D12   <- as written in F12  (pattern 2 of 4 in this row)
        values: F=0
    G  =B12*E12   <- as written in G12  (pattern 3 of 4 in this row)
        values: G=0
    H  =B12*D12*E12   <- as written in H12  (pattern 4 of 4 in this row)
        values: H=0
[13] A="Others"
    B,D:E  entered values: B=43276.48, D=1, E=1
    F  =B13*D13   <- as written in F13  (pattern 1 of 3 in this row)
        values: F=43276.48
    G  =B13*E13   <- as written in G13  (pattern 2 of 3 in this row)
        values: G=43276.48
    H  =B13*D13*E13   <- as written in H13  (pattern 3 of 3 in this row)
        values: H=43276.48
    C  EMPTY (no value, no formula)
[14] A="Norway"
    B,D:E  entered values: B=32632.09, D=0, E=1
    C  ='Data - API Predicted'!C17   <- as written in C14  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B14*D14   <- as written in F14  (pattern 2 of 4 in this row)
        values: F=0
    G  =B14*E14   <- as written in G14  (pattern 3 of 4 in this row)
        values: G=32632.09
    H  =B14*D14*E14   <- as written in H14  (pattern 4 of 4 in this row)
        values: H=0
[15] A="Denmark"
    B,D:E  entered values: B=31460.52, D=0, E=0
    C  ='Data - API'!C13   <- as written in C15  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B15*D15   <- as written in F15  (pattern 2 of 4 in this row)
        values: F=0
    G  =B15*E15   <- as written in G15  (pattern 3 of 4 in this row)
        values: G=0
    H  =B15*D15*E15   <- as written in H15  (pattern 4 of 4 in this row)
        values: H=0
[16] A="Faroe Islands"
    B,D:E  entered values: B=30060.93, D=0, E=0
    C  ='Data - API Predicted'!C18   <- as written in C16  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B16*D16   <- as written in F16  (pattern 2 of 4 in this row)
        values: F=0
    G  =B16*E16   <- as written in G16  (pattern 3 of 4 in this row)
        values: G=0
    H  =B16*D16*E16   <- as written in H16  (pattern 4 of 4 in this row)
        values: H=0
[17] A="Ecuador"
    B,D:E  entered values: B=23817.55, D=1, E=1
    C  ='Data - API Predicted'!C19   <- as written in C17  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B17*D17   <- as written in F17  (pattern 2 of 4 in this row)
        values: F=23817.55
    G  =B17*E17   <- as written in G17  (pattern 3 of 4 in this row)
        values: G=23817.55
    H  =B17*D17*E17   <- as written in H17  (pattern 4 of 4 in this row)
        values: H=23817.55
[18] A="Vietnam"
    B,D:E  entered values: B=20880.48, D=1, E=1
    C  ='Data - API'!C51   <- as written in C18  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=G
    F  =B18*D18   <- as written in F18  (pattern 2 of 4 in this row)
        values: F=20880.48
    G  =B18*E18   <- as written in G18  (pattern 3 of 4 in this row)
        values: G=20880.48
    H  =B18*D18*E18   <- as written in H18  (pattern 4 of 4 in this row)
        values: H=20880.48
[19] A="Poland"
    B,D:E  entered values: B=19495.87, D=0, E=0
    C  ='Data - API'!C36   <- as written in C19  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B19*D19   <- as written in F19  (pattern 2 of 4 in this row)
        values: F=0
    G  =B19*E19   <- as written in G19  (pattern 3 of 4 in this row)
        values: G=0
    H  =B19*D19*E19   <- as written in H19  (pattern 4 of 4 in this row)
        values: H=0
[20] A="Russia"
    B,D:E  entered values: B=15817.41, D=1, E=1
    C  ='Data - API'!C38   <- as written in C20  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=G
    F  =B20*D20   <- as written in F20  (pattern 2 of 4 in this row)
        values: F=15817.41
    G  =B20*E20   <- as written in G20  (pattern 3 of 4 in this row)
        values: G=15817.41
    H  =B20*D20*E20   <- as written in H20  (pattern 4 of 4 in this row)
        values: H=15817.41
[21] A="Netherlands"
    B,D:E  entered values: B=15770.65, D=0, E=0
    C  ='Data - API'!C29   <- as written in C21  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=C
    F  =B21*D21   <- as written in F21  (pattern 2 of 4 in this row)
        values: F=0
    G  =B21*E21   <- as written in G21  (pattern 3 of 4 in this row)
        values: G=0
    H  =B21*D21*E21   <- as written in H21  (pattern 4 of 4 in this row)
        values: H=0
[22] A="Seychelles"
    B,D:E  entered values: B=13207.49, D=1, E=1
    C  ='Data - API Predicted'!C20   <- as written in C22  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B22*D22   <- as written in F22  (pattern 2 of 4 in this row)
        values: F=13207.49
    G  =B22*E22   <- as written in G22  (pattern 3 of 4 in this row)
        values: G=13207.49
    H  =B22*D22*E22   <- as written in H22  (pattern 4 of 4 in this row)
        values: H=13207.49
[23] A="USA"
    B,D:E  entered values: B=12977.64, D=1, E=1
    C  ='Data - API'!C49   <- as written in C23  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B23*D23   <- as written in F23  (pattern 2 of 4 in this row)
        values: F=12977.64
    G  =B23*E23   <- as written in G23  (pattern 3 of 4 in this row)
        values: G=12977.64
    H  =B23*D23*E23   <- as written in H23  (pattern 4 of 4 in this row)
        values: H=12977.64
[24] A="Mauritius"
    B,D:E  entered values: B=11497.83, D=1, E=1
    C  ='Data - API Predicted'!C21   <- as written in C24  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B24*D24   <- as written in F24  (pattern 2 of 4 in this row)
        values: F=11497.83
    G  =B24*E24   <- as written in G24  (pattern 3 of 4 in this row)
        values: G=11497.83
    H  =B24*D24*E24   <- as written in H24  (pattern 4 of 4 in this row)
        values: H=11497.83
[25] A="Ghana"
    B,D:E  entered values: B=10810.2, D=1, E=1
    C  ='Data - API Predicted'!C22   <- as written in C25  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B25*D25   <- as written in F25  (pattern 2 of 4 in this row)
        values: F=10810.2
    G  =B25*E25   <- as written in G25  (pattern 3 of 4 in this row)
        values: G=10810.2
    H  =B25*D25*E25   <- as written in H25  (pattern 4 of 4 in this row)
        values: H=10810.2
[26] A="Spain"
    B,D:E  entered values: B=9809.567, D=0, E=0
    C  ='Data - API'!C40   <- as written in C26  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B26*D26   <- as written in F26  (pattern 2 of 4 in this row)
        values: F=0
    G  =B26*E26   <- as written in G26  (pattern 3 of 4 in this row)
        values: G=0
    H  =B26*D26*E26   <- as written in H26  (pattern 4 of 4 in this row)
        values: H=0
[27] A="Philippines"
    B,D:E  entered values: B=9547.678, D=1, E=1
    C  ='Data - API'!C35   <- as written in C27  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B27*D27   <- as written in F27  (pattern 2 of 4 in this row)
        values: F=9547.678
    G  =B27*E27   <- as written in G27  (pattern 3 of 4 in this row)
        values: G=9547.678
    H  =B27*D27*E27   <- as written in H27  (pattern 4 of 4 in this row)
        values: H=9547.678
[28] A="Lithuania"
    B,D:E  entered values: B=9071.329, D=1, E=0
    C  ='Data - API Predicted'!C23   <- as written in C28  (pattern 1 of 4 in this row)
        values: C=E
    F  =B28*D28   <- as written in F28  (pattern 2 of 4 in this row)
        values: F=9071.329
    G  =B28*E28   <- as written in G28  (pattern 3 of 4 in this row)
        values: G=0
    H  =B28*D28*E28   <- as written in H28  (pattern 4 of 4 in this row)
        values: H=0
[29] A="Ireland"
    B,D:E  entered values: B=8417.838, D=0, E=0
    C  ='Data - API Predicted'!C24   <- as written in C29  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=B
    F  =B29*D29   <- as written in F29  (pattern 2 of 4 in this row)
        values: F=0
    G  =B29*E29   <- as written in G29  (pattern 3 of 4 in this row)
        values: G=0
    H  =B29*D29*E29   <- as written in H29  (pattern 4 of 4 in this row)
        values: H=0
[30] A="Thailand"
    B,D:E  entered values: B=5959.878, D=1, E=1
    C  ='Data - API'!C44   <- as written in C30  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B30*D30   <- as written in F30  (pattern 2 of 4 in this row)
        values: F=5959.878
    G  =B30*E30   <- as written in G30  (pattern 3 of 4 in this row)
        values: G=5959.878
    H  =B30*D30*E30   <- as written in H30  (pattern 4 of 4 in this row)
        values: H=5959.878
[31] A="Portugal"
    B,D:E  entered values: B=5618.168, D=1, E=0
    C  ='Data - API Predicted'!C25   <- as written in C31  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B31*D31   <- as written in F31  (pattern 2 of 4 in this row)
        values: F=5618.168
    G  =B31*E31   <- as written in G31  (pattern 3 of 4 in this row)
        values: G=0
    H  =B31*D31*E31   <- as written in H31  (pattern 4 of 4 in this row)
        values: H=0
[32] A="France"
    B,D:E  entered values: B=4426.021, D=0, E=0
    C  ='Data - API'!C16   <- as written in C32  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B32*D32   <- as written in F32  (pattern 2 of 4 in this row)
        values: F=0
    G  =B32*E32   <- as written in G32  (pattern 3 of 4 in this row)
        values: G=0
    H  =B32*D32*E32   <- as written in H32  (pattern 4 of 4 in this row)
        values: H=0
[33] A="Canada"
    B,D:E  entered values: B=3719.787, D=0, E=1
    C  ='Data - API'!C9   <- as written in C33  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B33*D33   <- as written in F33  (pattern 2 of 4 in this row)
        values: F=0
    G  =B33*E33   <- as written in G33  (pattern 3 of 4 in this row)
        values: G=3719.787
    H  =B33*D33*E33   <- as written in H33  (pattern 4 of 4 in this row)
        values: H=0
[34] A="Indonesia"
    B,D:E  entered values: B=3403.455, D=1, E=1
    C  ='Data - API'!C19   <- as written in C34  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B34*D34   <- as written in F34  (pattern 2 of 4 in this row)
        values: F=3403.455
    G  =B34*E34   <- as written in G34  (pattern 3 of 4 in this row)
        values: G=3403.455
    H  =B34*D34*E34   <- as written in H34  (pattern 4 of 4 in this row)
        values: H=3403.455
[35] A="India"
    B,D:E  entered values: B=2682.354, D=1, E=1
    C  ='Data - API'!C18   <- as written in C35  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B35*D35   <- as written in F35  (pattern 2 of 4 in this row)
        values: F=2682.354
    G  =B35*E35   <- as written in G35  (pattern 3 of 4 in this row)
        values: G=2682.354
    H  =B35*D35*E35   <- as written in H35  (pattern 4 of 4 in this row)
        values: H=2682.354
[36] A="Latvia"
    B,D:E  entered values: B=2269.031, D=1, E=0
    C  ='Data - API Predicted'!C26   <- as written in C36  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B36*D36   <- as written in F36  (pattern 2 of 4 in this row)
        values: F=2269.031
    G  =B36*E36   <- as written in G36  (pattern 3 of 4 in this row)
        values: G=0
    H  =B36*D36*E36   <- as written in H36  (pattern 4 of 4 in this row)
        values: H=0
[37] A="Belgium"
    B,D:E  entered values: B=2014.749, D=0, E=0
    C  ='Data - API Predicted'!C27   <- as written in C37  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B37*D37   <- as written in F37  (pattern 2 of 4 in this row)
        values: F=0
    G  =B37*E37   <- as written in G37  (pattern 3 of 4 in this row)
        values: G=0
    H  =B37*D37*E37   <- as written in H37  (pattern 4 of 4 in this row)
        values: H=0
[38] A="Other EU 14"
    B,D:E  entered values: B=1984.395, D=1, E=0
    C  ='Data - API Predicted'!H45   <- as written in C38  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B38*D38   <- as written in F38  (pattern 2 of 4 in this row)
        values: F=1984.395
    G  =B38*E38   <- as written in G38  (pattern 3 of 4 in this row)
        values: G=0
    H  =B38*D38*E38   <- as written in H38  (pattern 4 of 4 in this row)
        values: H=0
[39] A="Italy"
    B,D:E  entered values: B=1849.388, D=0, E=0
    C  ='Data - API'!C21   <- as written in C39  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B39*D39   <- as written in F39  (pattern 2 of 4 in this row)
        values: F=0
    G  =B39*E39   <- as written in G39  (pattern 3 of 4 in this row)
        values: G=0
    H  =B39*D39*E39   <- as written in H39  (pattern 4 of 4 in this row)
        values: H=0
[40] A="Bangladesh"
    B,D:E  entered values: B=1546.791, D=1, E=1
    C  ='Data - API Predicted'!C28   <- as written in C40  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B40*D40   <- as written in F40  (pattern 2 of 4 in this row)
        values: F=1546.791
    G  =B40*E40   <- as written in G40  (pattern 3 of 4 in this row)
        values: G=1546.791
    H  =B40*D40*E40   <- as written in H40  (pattern 4 of 4 in this row)
        values: H=1546.791
[41] A="Greece"
    B,D:E  entered values: B=710.82, D=1, E=0
    C  ='Data - API Predicted'!C29   <- as written in C41  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B41*D41   <- as written in F41  (pattern 2 of 4 in this row)
        values: F=710.82
    G  =B41*E41   <- as written in G41  (pattern 3 of 4 in this row)
        values: G=0
    H  =B41*D41*E41   <- as written in H41  (pattern 4 of 4 in this row)
        values: H=0
[42] A="South Korea"
    B,D:E  entered values: B=519.463, D=0, E=1
    C  ='Data - API'!C24   <- as written in C42  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B42*D42   <- as written in F42  (pattern 2 of 4 in this row)
        values: F=0
    G  =B42*E42   <- as written in G42  (pattern 3 of 4 in this row)
        values: G=519.463
    H  =B42*D42*E42   <- as written in H42  (pattern 4 of 4 in this row)
        values: H=0
[43] A="Romania"
    B,D:E  entered values: B=346.562, D=1, E=0
    C  ='Data - API'!C37   <- as written in C43  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B43*D43   <- as written in F43  (pattern 2 of 4 in this row)
        values: F=346.562
    G  =B43*E43   <- as written in G43  (pattern 3 of 4 in this row)
        values: G=0
    H  =B43*D43*E43   <- as written in H43  (pattern 4 of 4 in this row)
        values: H=0
[44] A="Japan"
    B,D:E  entered values: B=111.807, D=1, E=1
    C  ='Data - API'!C22   <- as written in C44  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=G
    F  =B44*D44   <- as written in F44  (pattern 2 of 4 in this row)
        values: F=111.807
    G  =B44*E44   <- as written in G44  (pattern 3 of 4 in this row)
        values: G=111.807
    H  =B44*D44*E44   <- as written in H44  (pattern 4 of 4 in this row)
        values: H=111.807
[45] A="Cameroon"
    B,D:E  entered values: B=44.589, D=1, E=1
    C  ='Data - API Predicted'!C30   <- as written in C45  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=F
    F  =B45*D45   <- as written in F45  (pattern 2 of 4 in this row)
        values: F=44.589
    G  =B45*E45   <- as written in G45  (pattern 3 of 4 in this row)
        values: G=44.589
    H  =B45*D45*E45   <- as written in H45  (pattern 4 of 4 in this row)
        values: H=44.589
[46] A="Ukraine"
    B,D:E  entered values: B=36.175, D=1, E=1
    C  ='Data - API'!C46   <- as written in C46  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B46*D46   <- as written in F46  (pattern 2 of 4 in this row)
        values: F=36.175
    G  =B46*E46   <- as written in G46  (pattern 3 of 4 in this row)
        values: G=36.175
    H  =B46*D46*E46   <- as written in H46  (pattern 4 of 4 in this row)
        values: H=36.175
[47] A="U.A.E."
    B,D:E  entered values: B=22.099, D=0, E=1
    C  ='Data - API Predicted'!C31   <- as written in C47  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=D
    F  =B47*D47   <- as written in F47  (pattern 2 of 4 in this row)
        values: F=0
    G  =B47*E47   <- as written in G47  (pattern 3 of 4 in this row)
        values: G=22.099
    H  =B47*D47*E47   <- as written in H47  (pattern 4 of 4 in this row)
        values: H=0
[48] A="Nigeria"
    B,D:E  entered values: B=17.972, D=1, E=1
    C  ='Data - API'!C32   <- as written in C48  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=G
    F  =B48*D48   <- as written in F48  (pattern 2 of 4 in this row)
        values: F=17.972
    G  =B48*E48   <- as written in G48  (pattern 3 of 4 in this row)
        values: G=17.972
    H  =B48*D48*E48   <- as written in H48  (pattern 4 of 4 in this row)
        values: H=17.972
[49] A="Other EFTA"
    B,D:E  entered values: B=3.163, D=1, E=1
    C  ='Data - API Predicted'!H45   <- as written in C49  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=E
    F  =B49*D49   <- as written in F49  (pattern 2 of 4 in this row)
        values: F=3.163
    G  =B49*E49   <- as written in G49  (pattern 3 of 4 in this row)
        values: G=3.163
    H  =B49*D49*E49   <- as written in H49  (pattern 4 of 4 in this row)
        values: H=3.163
[51] A="TOTAL"
[52] E="All countries (t)" | F="Lower-welfare countries (t)" | G="Non-agreement countries (t)" | H="Lower-welfare, non-agreement countries (t)"
[53]
    E  =sum(B9:B49)   <- as written in E53  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=568568.979
    F:H  =sum(F9:F49)   <- as written in F53  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=260855.517, G=326551.591, H=240855.212
```
