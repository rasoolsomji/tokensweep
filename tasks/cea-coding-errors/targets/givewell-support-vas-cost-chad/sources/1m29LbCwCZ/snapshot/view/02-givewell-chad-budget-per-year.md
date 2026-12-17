# GiveWell_Chad Budget per year

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Nutrition International"
[2] A="Chad VAS Grant - Revised Budget - Summary per year" | N="Inflation"
    O  entered values: O=0.05  fmt 0%
[3] A="Submitted: 2024-03-31"
[5] A="Approved"
[6] B="Budget" | I="Actuals and Forecast" | N="Variance" | O="Burn"
[7] B="Years" | F="Total Budget" | G="%" | I="Actuals Spending as of March 2024" | K="Forecast" | M="Total Revised Budget"
[8] A="Cost Categories" | B="Y1" | C="Y2" | D="Y3" | E="Y4" | I="Y1" | J="Y2" | K="Y3" | L="Y4"
[9] A="Program Activities (PURE)"
    B:F,I:N  =SUM(B10:B12)   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2618990.711, C=2591031.553, D=2694356.457, E=2926794.279, F=10831173, I=2300266.9, J=1939040.187, K=2844556.457, L=2926794.279, M=10010657.82, N=820515.1765
    G  =+F9/$F$20   <- as written in G9  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7250127448
    O  =(I9+J9)/F9   <- as written in O9  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.3913987052
    H  EMPTY (no value, no formula)
[10] A="Campaign activities"
    B  =1640000+219652.710776258   <- as written in B10  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=1859652.711
    C:E,I:L  entered values: C=1804000, D=1984400, E=2182840, I=1802546.16, J=1048742.15, K=2134600, L=2182840  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B10:E10)   <- as written in F10  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=7830892.711, M=7168728.31
    N  =+F10-M10   <- as written in N10  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=662164.4008
    O  =(I10+J10)/F10   <- as written in O10  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.364107697
    G:H  EMPTY (no value, no formula)
[11] A="Post event coverage surveys"
    B:E,I:L  entered values: B=400000, C=430000, D=430000, E=450000, I=138382.8443, J=533266.38, K=430000, L=450000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B11:E11)   <- as written in F11  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=1710000, M=1551649.224
    N  =+F11-M11   <- as written in N11  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=158350.7758
    O  =(I11+J11)/F11   <- as written in O11  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.3927773241
    G:H  EMPTY (no value, no formula)
[12] A="VACs procurement"
    B:E,I:L  entered values: B=359338, C=357031.5533, D=279956.4566, E=293954.2794, I=359337.8959, J=357031.6574, K=279956.4566, L=293954.2794  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B12:E12)   <- as written in F12  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=1290280.289, M=1290280.289
    N  =+F12-M12   <- as written in N12  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=6.98491931e-10
    O  =(I12+J12)/F12   <- as written in O12  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.5552046011
    G:H  EMPTY (no value, no formula)
[13] A="Program Management (ALLOCATED)"
    B:F,I:N  =SUM(B14:B16)   <- as written in B13  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=277195.3505, C=594220.3797, D=626185.0073, E=653357, F=2150957.737, I=78364.95627, J=501936.4672, K=709775, L=735732.0557, M=2025808.479, N=125149.2583
    G  =+F13/$F$20   <- as written in G13  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.1439799524
    O  =(I13+J13)/F13   <- as written in O13  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.2697874595
    H  EMPTY (no value, no formula)
[14] A="Country Program and Technical Support"
    B,E,I:L  entered values: B=167027.44, E=326033, I=33592.62179, J=251259.72, K=388960, L=408408.0557  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    C  =286156.946912015   <- as written in C14  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=286156.9469
    D  =305369.65652859   <- as written in D14  (pattern 2 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=305369.6565
    F,M  =SUM(B14:E14)   <- as written in F14  (pattern 3 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=1084587.043, M=1082220.398
    N  =+F14-M14   <- as written in N14  (pattern 4 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=2366.645935
    O  =(I14+J14)/F14   <- as written in O14  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.2626366814
    G:H  EMPTY (no value, no formula)
[15] A="Regional and Global Program and Technical Support"
    B:E,I:L  entered values: B=90167.91045, C=288063.4328, D=300815.3507, E=307324, I=42236.19829, J=234986.9639, K=300815, L=307324  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B15:E15)   <- as written in F15  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=986370.694, M=885362.1622
    N  =+F15-M15   <- as written in N15  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=101008.5319
    O  =(I15+J15)/F15   <- as written in O15  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.2810537294
    G:H  EMPTY (no value, no formula)
[16] A="Travel"
    B:E,I:L  entered values: B=20000, C=20000, D=20000, E=20000, I=2536.13619, J=15689.78331, K=20000, L=20000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B16:E16)   <- as written in F16  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=80000, M=58225.9195
    N  =+F16-M16   <- as written in N16  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=21774.0805
    O  =(I16+J16)/F16   <- as written in O16  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.2278239938
    G:H  EMPTY (no value, no formula)
[17] A="Total direct cost"
    B:F,I:N  =SUM(B9,B13)   <- as written in B17  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=2896186.061, C=3185251.933, D=3320541.464, E=3580151.279, F=12982130.74, I=2378631.856, J=2440976.655, K=3554331.457, L=3662526.335, M=12036466.3, N=945664.4349
    G  =+F17/$F$20   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8689926972
    O  =(I17+J17)/F17   <- as written in O17  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.3712494203
    H  EMPTY (no value, no formula)
[18] A="Indirect 15%"
    B:F  =B17*0.15   <- as written in B18  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=434427.9092, C=477787.79, D=498081.2196, E=537022.6919, F=1947319.611
    G  =+F18/$F$20   <- as written in G18  (pattern 2 of 5 in this row)  fmt 0%
        values: G=0.1303489046
    I:L  entered values: I=356794.7785, J=366146.4982, K=533149.7185, L=549378.9503  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    M  =SUM(I18:L18)   <- as written in M18  (pattern 3 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=1805469.945
    N  =+F18-M18   <- as written in N18  (pattern 4 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=141849.6652
    O  =(I18+J18)/F18   <- as written in O18  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.3712494203
    H  EMPTY (no value, no formula)
[19] A="Interest earned as of Feb 2024"
    C  entered values: C=9836  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,M  =SUM(B19:E19)   <- as written in F19  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=9836, M=0
    N  =+F19-M19   <- as written in N19  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=9836
    O  =(I19+J19)/F19   <- as written in O19  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0
    D:E,G:L  EMPTY (no value, no formula)
[20] A="Grand Total"
    B  =SUM(B18,B17)   <- as written in B20  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=3330613.97
    C:F,I:N  =SUM(C18,C17,C19)   <- as written in C20  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=3672875.723, D=3818622.683, E=4117173.971, F=14939286.35, I=2735426.635, J=2807123.153, K=4087481.175, L=4211905.285, M=13841936.25, N=1097350.1
    G  =SUM(G17:G19)   <- as written in G20  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.9993416017
    O  =(I20+J20)/F20   <- as written in O20  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.3710049904
    H  EMPTY (no value, no formula)
[22]
    J  =SUM(I20:J20)   <- as written in J22  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=5542549.788
    N  =+F20-M20-N20   <- as written in N22  (pattern 2 of 2 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: N=-6.98491931e-10
[27]
    I  =1.3+0.5   <- as written in I27
        values: I=1.8
```
