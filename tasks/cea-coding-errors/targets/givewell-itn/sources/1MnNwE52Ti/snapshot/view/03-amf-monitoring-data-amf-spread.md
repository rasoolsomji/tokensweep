# AMF monitoring data (AMF spread

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="AMF - PDM Data Across Countries - People per Net"
[4] D="All nets (AMF and other nets)" | H="AMF-purchased nets only" | L="Delta" | N="Added by GiveWell"
[5] B="Country, Region, Year" | C="PDM Month" | D="Number of hanging Nets" | E="Number of people sleeping under nets" | F="Number of people per net" | H="Number of hanging Nets" | I="Number of people sleeping under nets" | J="Number of people per net" | L="All nets vs AMF only" | N="% hanging nets that are from AMF" | O="Difference between % of nets hanging that are from AMF in DES data vs. here" | P="Difference between # of AMF nets hanging from DES data vs. here" | Q="Difference between # of people sleeping under nets from DES data vs. here"
[6] B="DRC 2016" | O:Q="-"
    C  entered values: C=6
    D:E,H:I  entered values: D=15847, E=34847, H=15847, I=34847  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E6/D6   <- as written in F6  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.198965104, J=2.198965104
    L  =F6-J6   <- as written in L6  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0
    N  =H6/D6   <- as written in N6  (pattern 3 of 3 in this row)  fmt 0%
        values: N=1
    G,K,M  EMPTY (no value, no formula)
[7] B="DRC 2016"
    C  entered values: C=12
    D:E,H:I  entered values: D=20084, E=44697, H=19948, I=44414  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E7/D7   <- as written in F7  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.225502888, J=2.226488871
    L  =F7-J7   <- as written in L7  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.0009859831938
    N  =H7/D7   <- as written in N7  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9932284405
    O  =IFERROR(((1-'AMF monitoring data (copied fro'!X3)-N7)/N7,"-")   <- as written in O7  (pattern 4 of 6 in this row)  fmt 0%
        values: O=-
    P  =('AMF monitoring data (copied fro'!I3-H7)/H7   <- as written in P7  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.006817726088
    Q  =('AMF monitoring data (copied fro'!N3-E7)/E7   <- as written in Q7  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[8] B="DRC 2016"
    C  entered values: C=18
    D:E,H:I  entered values: D=16395, E=39111, H=16353, I=39015  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E8/D8   <- as written in F8  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.385544373, J=2.385800771
    L  =F8-J8   <- as written in L8  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.0002563972163
    N  =H8/D8   <- as written in N8  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9974382434
    O  =IFERROR(((1-'AMF monitoring data (copied fro'!X4)-N8)/N8,"-")   <- as written in O8  (pattern 4 of 6 in this row)  fmt 0%
        values: O=-
    P  =('AMF monitoring data (copied fro'!I4-H8)/H8   <- as written in P8  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.002568336085
    Q  =('AMF monitoring data (copied fro'!N4-E8)/E8   <- as written in Q8  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[9] B="DRC 2016"
    C  entered values: C=24
    D:E,H:I  entered values: D=17237, E=44571, H=17219, I=44511  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E9/D9   <- as written in F9  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.585774787, J=2.584993321
    L  =F9-J9   <- as written in L9  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.0007814654648
    N  =H9/D9   <- as written in N9  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9989557348
    O  =IFERROR(((1-'AMF monitoring data (copied fro'!X5)-N9)/N9,"-")   <- as written in O9  (pattern 4 of 6 in this row)  fmt 0%
        values: O=-
    P  =('AMF monitoring data (copied fro'!I5-H9)/H9   <- as written in P9  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.008420930368
    Q  =('AMF monitoring data (copied fro'!N5-E9)/E9   <- as written in Q9  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[10] B="DRC 1: Equateur 2019"
    C  entered values: C=9
    D:E,H:I  entered values: D=12942, E=27073, H=12451, I=26155  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E10/D10   <- as written in F10  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.091871426, J=2.100634487
    L  =F10-J10   <- as written in L10  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.008763060826
    N  =H10/D10   <- as written in N10  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9620615052
    O  =IFERROR((('AMF monitoring data (copied fro'!X7)-N10)/N10,"-")   <- as written in O10  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0
    P  =('AMF monitoring data (copied fro'!I7-H10)/H10   <- as written in P10  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N7-E10)/E10   <- as written in Q10  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[11] B="DRC 1: Equateur 2019"
    C  entered values: C=18
    D:E,H:I  entered values: D=13751, E=32224, H=12348, I=28898  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E11/D11   <- as written in F11  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.343393208, J=2.340298024
    L  =F11-J11   <- as written in L11  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.003095183795
    N  =H11/D11   <- as written in N11  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8979710567
    O  =IFERROR((('AMF monitoring data (copied fro'!X8)-N11)/N11,"-")   <- as written in O11  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0
    P  =('AMF monitoring data (copied fro'!I8-H11)/H11   <- as written in P11  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N8-E11)/E11   <- as written in Q11  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[12] B="DRC 1: Equateur 2019" | O:Q="-"
    C  entered values: C=27
    D:E,H:I  entered values: D=9552, E=21895, H=6044, I=14322  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E12/D12   <- as written in F12  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.292190117, J=2.369622766
    L  =F12-J12   <- as written in L12  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=-0.07743264913
    N  =H12/D12   <- as written in N12  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.6327470687
    G,K,M  EMPTY (no value, no formula)
[13] B="DRC 1: Haut Katanga 2019"
    C  entered values: C=9
    D:E,H:I  entered values: D=46697, E=109035, H=42813, I=100942  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E13/D13   <- as written in F13  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.33494657, J=2.357741807
    L  =F13-J13   <- as written in L13  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.02279523695
    N  =H13/D13   <- as written in N13  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.916825492
    O  =IFERROR((('AMF monitoring data (copied fro'!X10)-N13)/N13,"-")   <- as written in O13  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0
    P  =('AMF monitoring data (copied fro'!I10-H13)/H13   <- as written in P13  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N10-E13)/E13   <- as written in Q13  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[14] B="DRC 1: Haut Katanga 2019"
    C  entered values: C=18
    D:E,H:I  entered values: D=37749, E=87741, H=33326, I=78080  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E14/D14   <- as written in F14  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.324326472, J=2.342915441
    L  =F14-J14   <- as written in L14  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01858896917
    N  =H14/D14   <- as written in N14  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8828313333
    O  =IFERROR((('AMF monitoring data (copied fro'!X11)-N14)/N14,"-")   <- as written in O14  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.001890415891
    P  =('AMF monitoring data (copied fro'!I11-H14)/H14   <- as written in P14  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.001890415891
    Q  =('AMF monitoring data (copied fro'!N11-E14)/E14   <- as written in Q14  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[15] B="DRC 1: Haut Lomami 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=23772, E=56457, H=23131, I=55513  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E15/D15   <- as written in F15  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.374936901, J=2.399939475
    L  =F15-J15   <- as written in L15  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.02500257461
    N  =H15/D15   <- as written in N15  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.973035504
    O  =IFERROR((('AMF monitoring data (copied fro'!X12)-N15)/N15,"-")   <- as written in O15  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.0002185247713
    P  =('AMF monitoring data (copied fro'!I12-H15)/H15   <- as written in P15  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01227789546
    Q  =('AMF monitoring data (copied fro'!N12-E15)/E15   <- as written in Q15  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.01308960802
    G,K,M  EMPTY (no value, no formula)
[16] B="DRC 1: Sud Ubangi 2019" | O:Q="-"
    C  entered values: C=18
    D:E,H:I  entered values: D=16322, E=38026, H=15665, I=36543  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E16/D16   <- as written in F16  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.329739003, J=2.332780083
    L  =F16-J16   <- as written in L16  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=-0.003041080414
    N  =H16/D16   <- as written in N16  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.95974758
    G,K,M  EMPTY (no value, no formula)
[17] B="DRC 1: Tanganyika 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=18356, E=43828, H=17989, I=43152  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E17/D17   <- as written in F17  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.387666158, J=2.398799266
    L  =F17-J17   <- as written in L17  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01113310801
    N  =H17/D17   <- as written in N17  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9800065374
    O  =IFERROR((('AMF monitoring data (copied fro'!X13)-N17)/N17,"-")   <- as written in O17  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.0604013104
    P  =('AMF monitoring data (copied fro'!I13-H17)/H17   <- as written in P17  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N13-E17)/E17   <- as written in Q17  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[18] B="DRC 2: Haut Uele 2021"
    C  entered values: C=9
    D:E,H:I  entered values: D=12681, E=27161, H=12306, I=26445  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E18/D18   <- as written in F18  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.141865783, J=2.148951731
    L  =F18-J18   <- as written in L18  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.007085947407
    N  =H18/D18   <- as written in N18  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9704281997
    O  =IFERROR((('AMF monitoring data (copied fro'!X14)-N18)/N18,"-")   <- as written in O18  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1271938881
    P  =('AMF monitoring data (copied fro'!I14-H18)/H18   <- as written in P18  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N14-E18)/E18   <- as written in Q18  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[19] B="DRC 2: Ituri 2021"
    C  entered values: C=9
    D:E,H:I  entered values: D=24106, E=50376, H=23221, I=48916  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E19/D19   <- as written in F19  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.089770182, J=2.106541493
    L  =F19-J19   <- as written in L19  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01677131092
    N  =H19/D19   <- as written in N19  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9632871484
    O  =IFERROR((('AMF monitoring data (copied fro'!X15)-N19)/N19,"-")   <- as written in O19  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1176831876
    P  =('AMF monitoring data (copied fro'!I15-H19)/H19   <- as written in P19  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.006890314801
    Q  =('AMF monitoring data (copied fro'!N15-E19)/E19   <- as written in Q19  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.008833571542
    G,K,M  EMPTY (no value, no formula)
[20] B="DRC 2: Kinshasa 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=40197, E=89504, H=38866, I=86847  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E20/D20   <- as written in F20  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.226633828, J=2.234523748
    L  =F20-J20   <- as written in L20  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.007889919868
    N  =H20/D20   <- as written in N20  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9668880762
    O  =IFERROR((('AMF monitoring data (copied fro'!X16)-N20)/N20,"-")   <- as written in O20  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1055879782
    P  =('AMF monitoring data (copied fro'!I16-H20)/H20   <- as written in P20  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.008619358823
    Q  =('AMF monitoring data (copied fro'!N16-E20)/E20   <- as written in Q20  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.008178405434
    G,K,M  EMPTY (no value, no formula)
[21] B="DRC 2: Kongo Central 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=29310, E=64301, H=28835, I=63520  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E21/D21   <- as written in F21  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.193824633, J=2.202878446
    L  =F21-J21   <- as written in L21  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.009053813102
    N  =H21/D21   <- as written in N21  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.983793927
    O  =IFERROR((('AMF monitoring data (copied fro'!X18)-N21)/N21,"-")   <- as written in O21  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1076286758
    P  =('AMF monitoring data (copied fro'!I18-H21)/H21   <- as written in P21  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01373331021
    Q  =('AMF monitoring data (copied fro'!N18-E21)/E21   <- as written in Q21  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.01309466416
    G,K,M  EMPTY (no value, no formula)
[22] B="DRC 2: Tshopo 2021"
    C  entered values: C=9
    D:E,H:I  entered values: D=25238, E=54696, H=24620, I=53468  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E22/D22   <- as written in F22  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.167208178, J=2.171730301
    L  =F22-J22   <- as written in L22  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004522122425
    N  =H22/D22   <- as written in N22  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9755131151
    O  =IFERROR((('AMF monitoring data (copied fro'!X20)-N22)/N22,"-")   <- as written in O22  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1169349195
    P  =('AMF monitoring data (copied fro'!I20-H22)/H22   <- as written in P22  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N20-E22)/E22   <- as written in Q22  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[23] B="DRC TOTAL"
    D:E,H:I  =SUM(D6:D22)   <- as written in D23  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=380236, E=865543, H=360982, I=825588
    F,J  =E23/D23   <- as written in F23  (pattern 2 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.276331015, J=2.287061405
    L  =F23-J23   <- as written in L23  (pattern 3 of 3 in this row)  fmt 0.0
        values: L=-0.01073038925
    G,K  EMPTY (no value, no formula)
[25] B="Ghana 2016 (Gr. Accra)"
    C  entered values: C=6
    D:E,H:I  entered values: D=33455, E=58395, H=32718, I=57237  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E25/D25   <- as written in F25  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.745479002, J=1.749403998
    L  =F25-J25   <- as written in L25  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.003924996155
    N  =H25/D25   <- as written in N25  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.977970408
    O  =IFERROR((('AMF monitoring data (copied fro'!X21)-N25)/N25,"-")   <- as written in O25  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.008388102065
    P  =('AMF monitoring data (copied fro'!I21-H25)/H25   <- as written in P25  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01372333272
    Q  =('AMF monitoring data (copied fro'!N21-E25)/E25   <- as written in Q25  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[26] B="Ghana 2016 (Gr. Accra)"
    C  entered values: C=12
    D:E,H:I  entered values: D=51620, E=93097, H=49765, I=89771  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E26/D26   <- as written in F26  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.803506393, J=1.803898322
    L  =F26-J26   <- as written in L26  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.000391929243
    N  =H26/D26   <- as written in N26  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9640643162
    O  =IFERROR((('AMF monitoring data (copied fro'!X22)-N26)/N26,"-")   <- as written in O26  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.02751520759
    P  =('AMF monitoring data (copied fro'!I22-H26)/H26   <- as written in P26  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.02602230483
    Q  =('AMF monitoring data (copied fro'!N22-E26)/E26   <- as written in Q26  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[27] B="Ghana 2016 (Gr. Accra)"
    C  entered values: C=18
    D:E,H:I  entered values: D=43845, E=81270, H=41948, I=77860  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E27/D27   <- as written in F27  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.853575094, J=1.856107562
    L  =F27-J27   <- as written in L27  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.002532467662
    N  =H27/D27   <- as written in N27  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9567339491
    O  =IFERROR((('AMF monitoring data (copied fro'!X23)-N27)/N27,"-")   <- as written in O27  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.04047695609
    P  =('AMF monitoring data (copied fro'!I23-H27)/H27   <- as written in P27  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.04009726328
    Q  =('AMF monitoring data (copied fro'!N23-E27)/E27   <- as written in Q27  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[28] B="Ghana 2016 (Gr. Accra)"
    C  entered values: C=24
    D:E,H:I  entered values: D=43156, E=81351, H=42334, I=79919  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E28/D28   <- as written in F28  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.885044953, J=1.887820664
    L  =F28-J28   <- as written in L28  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.002775711048
    N  =H28/D28   <- as written in N28  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9809528223
    O  =IFERROR((('AMF monitoring data (copied fro'!X24)-N28)/N28,"-")   <- as written in O28  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.06488591788
    P  =('AMF monitoring data (copied fro'!I24-H28)/H28   <- as written in P28  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.06273916946
    Q  =('AMF monitoring data (copied fro'!N24-E28)/E28   <- as written in Q28  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[29] B="Ghana 2016 (Northern)"
    C  entered values: C=6
    D:E,H:I  entered values: D=59704, E=116230, H=58270, I=113740  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E29/D29   <- as written in F29  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.946770736, J=1.951947829
    L  =F29-J29   <- as written in L29  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.005177093442
    N  =H29/D29   <- as written in N29  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9759815088
    O  =IFERROR((('AMF monitoring data (copied fro'!X25)-N29)/N29,"-")   <- as written in O29  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.002978757558
    P  =('AMF monitoring data (copied fro'!I25-H29)/H29   <- as written in P29  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.001046850867
    Q  =('AMF monitoring data (copied fro'!N25-E29)/E29   <- as written in Q29  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[30] B="Ghana 2016 (Northern)"
    C  entered values: C=12
    D:E,H:I  entered values: D=59828, E=111592, H=57993, I=108287  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E30/D30   <- as written in F30  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.865213612, J=1.867242598
    L  =F30-J30   <- as written in L30  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.002028985889
    N  =H30/D30   <- as written in N30  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9693287424
    O  =IFERROR((('AMF monitoring data (copied fro'!X26)-N30)/N30,"-")   <- as written in O30  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.01723614394
    P  =('AMF monitoring data (copied fro'!I26-H30)/H30   <- as written in P30  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.01550187092
    Q  =('AMF monitoring data (copied fro'!N26-E30)/E30   <- as written in Q30  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[31] B="Ghana 2016 (Northern)"
    C  entered values: C=18
    D:E,H:I  entered values: D=56322, E=105717, H=55222, I=103722  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E31/D31   <- as written in F31  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.87701076, J=1.878273152
    L  =F31-J31   <- as written in L31  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.001262392444
    N  =H31/D31   <- as written in N31  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9804694436
    O  =IFERROR((('AMF monitoring data (copied fro'!X27)-N31)/N31,"-")   <- as written in O31  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.08917149418
    P  =('AMF monitoring data (copied fro'!I27-H31)/H31   <- as written in P31  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.0876824454
    Q  =('AMF monitoring data (copied fro'!N27-E31)/E31   <- as written in Q31  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.0009364624422
    G,K,M  EMPTY (no value, no formula)
[32] B="Ghana 2016 (Northern)"
    C  entered values: C=24
    D:E,H:I  entered values: D=52659, E=102979, H=51113, I=100125  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E32/D32   <- as written in F32  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.955582142, J=1.958894997
    L  =F32-J32   <- as written in L32  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.003312855655
    N  =H32/D32   <- as written in N32  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9706412959
    O  =IFERROR((('AMF monitoring data (copied fro'!X28)-N32)/N32,"-")   <- as written in O32  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.1727451228
    P  =('AMF monitoring data (copied fro'!I28-H32)/H32   <- as written in P32  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.1725001467
    Q  =('AMF monitoring data (copied fro'!N28-E32)/E32   <- as written in Q32  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[33] B="Ghana 2016 (Up. West)"
    C  entered values: C=6
    D:E,H:I  entered values: D=19691, E=34023, H=19252, I=33366  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E33/D33   <- as written in F33  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.727845208, J=1.733118637
    L  =F33-J33   <- as written in L33  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.005273428554
    N  =H33/D33   <- as written in N33  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9777055508
    O  =IFERROR((('AMF monitoring data (copied fro'!X29)-N33)/N33,"-")   <- as written in O33  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.01115539301
    P  =('AMF monitoring data (copied fro'!I29-H33)/H33   <- as written in P33  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01231040931
    Q  =('AMF monitoring data (copied fro'!N29-E33)/E33   <- as written in Q33  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[34] B="Ghana 2016 (Up. West)"
    C  entered values: C=12
    D:E,H:I  entered values: D=22438, E=41165, H=21421, I=39439  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E34/D34   <- as written in F34  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.834610928, J=1.841137202
    L  =F34-J34   <- as written in L34  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.006526273921
    N  =H34/D34   <- as written in N34  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9546751047
    O  =IFERROR((('AMF monitoring data (copied fro'!X30)-N34)/N34,"-")   <- as written in O34  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.08347720597
    P  =('AMF monitoring data (copied fro'!I30-H34)/H34   <- as written in P34  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.08043508706
    Q  =('AMF monitoring data (copied fro'!N30-E34)/E34   <- as written in Q34  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[35] B="Ghana 2016 (Up. West)"
    C  entered values: C=18
    D:E,H:I  entered values: D=19930, E=35669, H=19099, I=34238  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E35/D35   <- as written in F35  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.789713999, J=1.792659302
    L  =F35-J35   <- as written in L35  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.002945302538
    N  =H35/D35   <- as written in N35  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9583040642
    O  =IFERROR((('AMF monitoring data (copied fro'!X31)-N35)/N35,"-")   <- as written in O35  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.1199439151
    P  =('AMF monitoring data (copied fro'!I31-H35)/H35   <- as written in P35  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.1170218336
    Q  =('AMF monitoring data (copied fro'!N31-E35)/E35   <- as written in Q35  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[36] B="Ghana 2018"
    C  entered values: C=9
    D:E,H:I  entered values: D=54915, E=109890, H=51038, I=101587  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E36/D36   <- as written in F36  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.001092598, J=1.990418904
    L  =F36-J36   <- as written in L36  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.01067369409
    N  =H36/D36   <- as written in N36  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9293999818
    O  =IFERROR((('AMF monitoring data (copied fro'!X32)-N36)/N36,"-")   <- as written in O36  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.007033974686
    P  =('AMF monitoring data (copied fro'!I32-H36)/H36   <- as written in P36  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.007033974686
    Q  =('AMF monitoring data (copied fro'!N32-E36)/E36   <- as written in Q36  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[37] B="Ghana 2018"
    C  entered values: C=18
    D:E,H:I  entered values: D=44265, E=82918, H=41400, I=77731  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E37/D37   <- as written in F37  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.873218118, J=1.877560386
    L  =F37-J37   <- as written in L37  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004342268321
    N  =H37/D37   <- as written in N37  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9352761776
    O  =IFERROR((('AMF monitoring data (copied fro'!X33)-N37)/N37,"-")   <- as written in O37  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.01287439614
    P  =('AMF monitoring data (copied fro'!I33-H37)/H37   <- as written in P37  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01287439614
    Q  =('AMF monitoring data (copied fro'!N33-E37)/E37   <- as written in Q37  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[38] B="Ghana 2018"
    C  entered values: C=27
    D:E,H:I  entered values: D=39152, E=71472, H=34980, I=63978  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E38/D38   <- as written in F38  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.825500613, J=1.828987993
    L  =F38-J38   <- as written in L38  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.003487380143
    N  =H38/D38   <- as written in N38  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8934409481
    O  =IFERROR((('AMF monitoring data (copied fro'!X34)-N38)/N38,"-")   <- as written in O38  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.001636848928
    P  =('AMF monitoring data (copied fro'!I34-H38)/H38   <- as written in P38  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.02166952544
    Q  =('AMF monitoring data (copied fro'!N34-E38)/E38   <- as written in Q38  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[39] B="Ghana TOTAL"
    D:E,H:I  =SUM(D25:D38)   <- as written in D39  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=600980, E=1125768, H=576553, I=1081000
    F,J  =E39/D39   <- as written in F39  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.873220407, J=1.874936042
    L  =F39-J39   <- as written in L39  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=-0.001715635637
    N:Q  =AVERAGE(N25:N38)   <- as written in N39  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.9589245938, O=0.0414725503, P=0.03824538099, Q=-6.689017444e-05
    G,K,M  EMPTY (no value, no formula)
[41] B="Malawi 2014 (Dedza)" | O:Q="-"
    C  entered values: C=6
    D:E,H:I  entered values: D=15340, E=34046, H=14650, I=32746  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E41/D41   <- as written in F41  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.219426336, J=2.235221843
    L  =F41-J41   <- as written in L41  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=-0.01579550663
    N  =H41/D41   <- as written in N41  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.9550195567
    G,K,M  EMPTY (no value, no formula)
[42] B="Malawi 2014 (Dedza)" | O:Q="-"
    C  entered values: C=12
    D:E,H:I  entered values: D=13933, E=31768, H=12252, I=27897  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E42/D42   <- as written in F42  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.280054547, J=2.276934378
    L  =F42-J42   <- as written in L42  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.003120168699
    N  =H42/D42   <- as written in N42  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.8793511807
    G,K,M  EMPTY (no value, no formula)
[43] B="Malawi 2014 (Dedza)" | O:Q="-"
    C  entered values: C=18
    D:E,H:I  entered values: D=13572, E=31968, H=10239, I=23982  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E43/D43   <- as written in F43  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.355437666, J=2.34222092
    L  =F43-J43   <- as written in L43  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.01321674577
    N  =H43/D43   <- as written in N43  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.7544208665
    G,K,M  EMPTY (no value, no formula)
[44] B="Malawi 2014 (Dedza)" | O:Q="-"
    C  entered values: C=24
    D:E,H:I  entered values: D=8882, E=20881, H=6723, I=15492  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E44/D44   <- as written in F44  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.350934474, J=2.304328425
    L  =F44-J44   <- as written in L44  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.04660604941
    N  =H44/D44   <- as written in N44  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.7569241162
    G,K,M  EMPTY (no value, no formula)
[45] B="Malawi 2014 (Dedza)" | O:Q="-"
    C  entered values: C=30
    D:E,H:I  entered values: D=9077, E=22498, H=5400, I=12935  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E45/D45   <- as written in F45  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.478572215, J=2.39537037
    L  =F45-J45   <- as written in L45  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.08320184512
    N  =H45/D45   <- as written in N45  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.5949102126
    G,K,M  EMPTY (no value, no formula)
[46] B="Malawi 2014 (Dowa)" | O:Q="-"
    C  entered values: C=6
    D:E,H:I  entered values: D=14017, E=29659, H=13105, I=27644  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E46/D46   <- as written in F46  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.115930656, J=2.109423884
    L  =F46-J46   <- as written in L46  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.006506771619
    N  =H46/D46   <- as written in N46  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.934936149
    G,K,M  EMPTY (no value, no formula)
[47] B="Malawi 2014 (Dowa)" | O:Q="-"
    C  entered values: C=12
    D:E,H:I  entered values: D=12924, E=28951, H=11191, I=24943  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E47/D47   <- as written in F47  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.240095946, J=2.228844607
    L  =F47-J47   <- as written in L47  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.01125133825
    N  =H47/D47   <- as written in N47  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.8659083875
    G,K,M  EMPTY (no value, no formula)
[48] B="Malawi 2014 (Dowa)" | O:Q="-"
    C  entered values: C=18
    D:E,H:I  entered values: D=11848, E=26144, H=10445, I=22697  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E48/D48   <- as written in F48  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.206617151, J=2.173001436
    L  =F48-J48   <- as written in L48  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.03361571448
    N  =H48/D48   <- as written in N48  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.8815833896
    G,K,M  EMPTY (no value, no formula)
[49] B="Malawi 2014 (Dowa)" | O:Q="-"
    C  entered values: C=24
    D:E,H:I  entered values: D=11034, E=25663, H=8547, I=19230  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E49/D49   <- as written in F49  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.325811129, J=2.24991225
    L  =F49-J49   <- as written in L49  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.07589887932
    N  =H49/D49   <- as written in N49  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.774605764
    G,K,M  EMPTY (no value, no formula)
[50] B="Malawi 2014 (Dowa)"
    C  entered values: C=30
    D:E,H:I  entered values: D=5489, E=12734, H=4004, I=8899  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E50/D50   <- as written in F50  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.319912552, J=2.222527473
    L  =F50-J50   <- as written in L50  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.09738507985
    N  =H50/D50   <- as written in N50  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.7294589178
    O  =IFERROR((('AMF monitoring data (copied fro'!X38)-N50)/N50,"-")   <- as written in O50  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.005744255744
    P  =('AMF monitoring data (copied fro'!I38-H50)/H50   <- as written in P50  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.005744255744
    Q  =('AMF monitoring data (copied fro'!N38-E50)/E50   <- as written in Q50  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[51] B="Malawi 2015 (Balaka)" | O:Q="-"
    C  entered values: C=6
    D:E,H:I  entered values: D=11331, E=22719, H=10031, I=19789  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E51/D51   <- as written in F51  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.005030447, J=1.972784368
    L  =F51-J51   <- as written in L51  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.03224607899
    N  =H51/D51   <- as written in N51  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.8852704969
    G,K,M  EMPTY (no value, no formula)
[52] B="Malawi 2015 (Balaka)" | O:Q="-"
    C  entered values: C=12
    D:E,H:I  entered values: D=13932, E=27832, H=13003, I=25812  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E52/D52   <- as written in F52  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.997703129, J=1.985080366
    L  =F52-J52   <- as written in L52  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.01262276342
    N  =H52/D52   <- as written in N52  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.9333189779
    G,K,M  EMPTY (no value, no formula)
[53] B="Malawi 2015 (Balaka)"
    C  entered values: C=18
    D:E,H:I  entered values: D=10581, E=20749, H=9694, I=18868  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E53/D53   <- as written in F53  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.960967772, J=1.946358572
    L  =F53-J53   <- as written in L53  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.01460920011
    N  =H53/D53   <- as written in N53  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9161704943
    O  =IFERROR((('AMF monitoring data (copied fro'!X39)-N53)/N53,"-")   <- as written in O53  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.007633587786
    P  =('AMF monitoring data (copied fro'!I39-H53)/H53   <- as written in P53  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.007633587786
    Q  =('AMF monitoring data (copied fro'!N39-E53)/E53   <- as written in Q53  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[54] B="Malawi 2015 (Balaka)"
    C  entered values: C=24
    D:E,H:I  entered values: D=8638, E=17580, H=6481, I=12997  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E54/D54   <- as written in F54  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.035193332, J=2.005400401
    L  =F54-J54   <- as written in L54  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.02979293062
    N  =H54/D54   <- as written in N54  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.7502894188
    O  =IFERROR((('AMF monitoring data (copied fro'!X40)-N54)/N54,"-")   <- as written in O54  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.1476623978
    P  =('AMF monitoring data (copied fro'!I40-H54)/H54   <- as written in P54  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.1476623978
    Q  =('AMF monitoring data (copied fro'!N40-E54)/E54   <- as written in Q54  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[55] B="Malawi 2015 (Ntcheu)" | O:Q="-"
    C  entered values: C=6
    D:E,H:I  entered values: D=17980, E=34861, H=16849, I=32267  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E55/D55   <- as written in F55  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.938876529, J=1.915069144
    L  =F55-J55   <- as written in L55  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.02380738591
    N  =H55/D55   <- as written in N55  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.9370967742
    G,K,M  EMPTY (no value, no formula)
[56] B="Malawi 2015 (Ntcheu)" | O:Q="-"
    C  entered values: C=12
    D:E,H:I  entered values: D=14953, E=29580, H=13771, I=26915  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E56/D56   <- as written in F56  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.978198355, J=1.954469537
    L  =F56-J56   <- as written in L56  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=0.02372881741
    N  =H56/D56   <- as written in N56  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.9209523173
    G,K,M  EMPTY (no value, no formula)
[57] B="Malawi 2015 (Ntcheu)"
    C  entered values: C=18
    D:E,H:I  entered values: D=10701, E=21416, H=9732, I=19086  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E57/D57   <- as written in F57  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.001308289, J=1.961159063
    L  =F57-J57   <- as written in L57  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.04014922606
    N  =H57/D57   <- as written in N57  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9094477152
    O  =IFERROR((('AMF monitoring data (copied fro'!X41)-N57)/N57,"-")   <- as written in O57  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.004726674887
    P  =('AMF monitoring data (copied fro'!I41-H57)/H57   <- as written in P57  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.004726674887
    Q  =('AMF monitoring data (copied fro'!N41-E57)/E57   <- as written in Q57  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[58] B="Malawi 2015 (Ntcheu)"
    C  entered values: C=24
    D:E,H:I  entered values: D=8003, E=15850, H=7319, I=14155  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E58/D58   <- as written in F58  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.98050731, J=1.934007378
    L  =F58-J58   <- as written in L58  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0.0464999317
    N  =H58/D58   <- as written in N58  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9145320505
    O  =IFERROR((('AMF monitoring data (copied fro'!X42)-N58)/N58,"-")   <- as written in O58  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.01147697773
    P  =('AMF monitoring data (copied fro'!I42-H58)/H58   <- as written in P58  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.01147697773
    Q  =('AMF monitoring data (copied fro'!N42-E58)/E58   <- as written in Q58  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[59] B="Malawi 2018"
    C  entered values: C=9
    D:E,H:I  entered values: D=39146, E=92303, H=36466, I=88230  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E59/D59   <- as written in F59  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.357916518, J=2.419514068
    L  =F59-J59   <- as written in L59  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.06159755025
    N  =H59/D59   <- as written in N59  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9315383436
    O  =IFERROR((('AMF monitoring data (copied fro'!X43)-N59)/N59,"-")   <- as written in O59  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0
    P  =('AMF monitoring data (copied fro'!I43-H59)/H59   <- as written in P59  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N43-E59)/E59   <- as written in Q59  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[60] B="Malawi 2018"
    C  entered values: C=18
    D:E,H:I  entered values: D=30633, E=56266, H=28204, I=53137  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E60/D60   <- as written in F60  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.836777332, J=1.884023543
    L  =F60-J60   <- as written in L60  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.04724621112
    N  =H60/D60   <- as written in N60  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9207064277
    O  =IFERROR((('AMF monitoring data (copied fro'!X44)-N60)/N60,"-")   <- as written in O60  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0
    P  =('AMF monitoring data (copied fro'!I44-H60)/H60   <- as written in P60  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N44-E60)/E60   <- as written in Q60  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[61] B="Malawi 2018"
    C  entered values: C=27
    D:E,H:I  entered values: D=24434, E=47119, H=24434, I=47119  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E61/D61   <- as written in F61  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.928419416, J=1.928419416
    L  =F61-J61   <- as written in L61  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=0
    N  =H61/D61   <- as written in N61  (pattern 3 of 6 in this row)  fmt 0%
        values: N=1
    O  =IFERROR((('AMF monitoring data (copied fro'!X47)-N61)/N61,"-")   <- as written in O61  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.1856717226
    P  =('AMF monitoring data (copied fro'!I45-H61)/H61   <- as written in P61  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.004460996971
    Q  =('AMF monitoring data (copied fro'!N45-E61)/E61   <- as written in Q61  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[62] B="Malawi TOTAL"
    D:E,H:I  =SUM(D41:D61)   <- as written in D62  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=306448, E=650587, H=272540, I=574840
    F,J  =E62/D62   <- as written in F62  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.122993134, J=2.109194981
    L  =F62-J62   <- as written in L62  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=0.01379815368
    N:Q  =AVERAGE(N41:N61)   <- as written in N62  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.8641162646, O=0.04536445207, P=0.02159786212, Q=0
    G,K,M  EMPTY (no value, no formula)
[64] B="PNG 2017"
    C  entered values: C=18
    D:E,H:I  entered values: D=2721, E=5448, H=2675, I=5398  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E64/D64   <- as written in F64  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.002205072, J=2.017943925
    L  =F64-J64   <- as written in L64  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01573885357
    N  =H64/D64   <- as written in N64  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9830944506
    O  =IFERROR((('AMF monitoring data (copied fro'!X46)-N64)/N64,"-")   <- as written in O64  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.01538697645
    P  =('AMF monitoring data (copied fro'!I46-H64)/H64   <- as written in P64  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01719626168
    Q  =('AMF monitoring data (copied fro'!N46-E64)/E64   <- as written in Q64  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[65] B="PNG 2017"
    C  entered values: C=24
    D:E,H:I  entered values: D=6410, E=12294, H=5809, I=11265  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E65/D65   <- as written in F65  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.917940718, J=1.939232226
    L  =F65-J65   <- as written in L65  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.02129150823
    N  =H65/D65   <- as written in N65  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9062402496
    O  =IFERROR((('AMF monitoring data (copied fro'!X47)-N65)/N65,"-")   <- as written in O65  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.3083414946
    P  =('AMF monitoring data (copied fro'!I47-H65)/H65   <- as written in P65  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.5071440868
    Q  =('AMF monitoring data (copied fro'!N47-E65)/E65   <- as written in Q65  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0.1495851635
    G,K,M  EMPTY (no value, no formula)
[66] B="PNG 2017"
    C  entered values: C=26
    D:E,H:I  entered values: D=639, E=1246, H=623, I=1221  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E66/D66   <- as written in F66  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.949921753, J=1.959871589
    L  =F66-J66   <- as written in L66  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.009949836346
    N  =H66/D66   <- as written in N66  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9749608764
    O  =IFERROR((('AMF monitoring data (copied fro'!X48)-N66)/N66,"-")   <- as written in O66  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.001605136437
    P  =('AMF monitoring data (copied fro'!I48-H66)/H66   <- as written in P66  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.001605136437
    Q  =('AMF monitoring data (copied fro'!N48-E66)/E66   <- as written in Q66  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[67] B="PNG 2018"
    C  entered values: C=13
    D:E,H:I  entered values: D=2933, E=5707, H=2923, I=5697  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E67/D67   <- as written in F67  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.945789294, J=1.949024974
    L  =F67-J67   <- as written in L67  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.003235680103
    N  =H67/D67   <- as written in N67  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9965905217
    O  =IFERROR((('AMF monitoring data (copied fro'!X49)-N67)/N67,"-")   <- as written in O67  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.05442191251
    P  =('AMF monitoring data (copied fro'!I49-H67)/H67   <- as written in P67  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.06602805337
    Q  =('AMF monitoring data (copied fro'!N49-E67)/E67   <- as written in Q67  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[68] B="PNG 2018"
    C  entered values: C=24
    D:E,H:I  entered values: D=8540, E=17689, H=7817, I=16319  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E68/D68   <- as written in F68  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.071311475, J=2.087629525
    L  =F68-J68   <- as written in L68  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01631804998
    N  =H68/D68   <- as written in N68  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9153395785
    O  =IFERROR((('AMF monitoring data (copied fro'!X50)-N68)/N68,"-")   <- as written in O68  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.6050051361
    P  =('AMF monitoring data (copied fro'!I50-H68)/H68   <- as written in P68  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=1.303952923
    Q  =('AMF monitoring data (copied fro'!N50-E68)/E68   <- as written in Q68  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0.4240488439
    G,K,M  EMPTY (no value, no formula)
[69] B="PNG 2019"
    C  entered values: C=13
    D:E,H:I  entered values: D=7162, E=14415, H=6671, I=13513  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E69/D69   <- as written in F69  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.012705948, J=2.025633338
    L  =F69-J69   <- as written in L69  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01292739027
    N  =H69/D69   <- as written in N69  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9314437308
    O  =IFERROR((('AMF monitoring data (copied fro'!X51)-N69)/N69,"-")   <- as written in O69  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.009168201504
    P  =('AMF monitoring data (copied fro'!I51-H69)/H69   <- as written in P69  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.1879778144
    Q  =('AMF monitoring data (copied fro'!N51-E69)/E69   <- as written in Q69  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0.1528269164
    G,K,M  EMPTY (no value, no formula)
[70] B="PNG TOTAL"
    D:E,H:I  =SUM(D64:D69)   <- as written in D70  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=28405, E=56799, H=26518, I=53413
    F,J  =E70/D70   <- as written in F70  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.999612744, J=2.014216758
    L  =F70-J70   <- as written in L70  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=-0.01460401419
    N:Q  =AVERAGE(N64:N69)   <- as written in N70  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.9512782346, O=0.1423851799, P=0.3195759409, Q=0.1210768206
    G,K,M  EMPTY (no value, no formula)
[72] B="Togo 2017"
    C  entered values: C=18
    D:E,H:I  entered values: D=31872, E=66193, H=31398, I=65363  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E72/D72   <- as written in F72  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.076838604, J=2.0817568
    L  =F72-J72   <- as written in L72  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004918195378
    N  =H72/D72   <- as written in N72  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.985128012
    O  =IFERROR((('AMF monitoring data (copied fro'!X52)-N72)/N72,"-")   <- as written in O72  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-
    P  =('AMF monitoring data (copied fro'!I52-H72)/H72   <- as written in P72  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01637046946
    Q  =('AMF monitoring data (copied fro'!N52-E72)/E72   <- as written in Q72  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[73] B="Togo 2017"
    C  entered values: C=24
    D:E,H:I  entered values: D=34282, E=59171, H=33728, I=58358  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E73/D73   <- as written in F73  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.726007818, J=1.730253795
    L  =F73-J73   <- as written in L73  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004245977553
    N  =H73/D73   <- as written in N73  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.983839916
    O  =IFERROR((('AMF monitoring data (copied fro'!X53)-N73)/N73,"-")   <- as written in O73  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.003113140417
    P  =('AMF monitoring data (copied fro'!I53-H73)/H73   <- as written in P73  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.003113140417
    Q  =('AMF monitoring data (copied fro'!N53-E73)/E73   <- as written in Q73  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[74] B="Togo 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=45710, E=81678, H=39427, I=70879  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E74/D74   <- as written in F74  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.786873769, J=1.797727446
    L  =F74-J74   <- as written in L74  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01085367624
    N  =H74/D74   <- as written in N74  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8625464887
    O  =IFERROR((('AMF monitoring data (copied fro'!X54)-N74)/N74,"-")   <- as written in O74  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1928591609
    P  =('AMF monitoring data (copied fro'!I54-H74)/H74   <- as written in P74  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N54-E74)/E74   <- as written in Q74  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[75] B="Togo 2020"
    C  entered values: C=18
    D:E,H:I  entered values: D=43747, E=74887, H=38659, I=66352  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E75/D75   <- as written in F75  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.711820239, J=1.716340309
    L  =F75-J75   <- as written in L75  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004520069752
    N  =H75/D75   <- as written in N75  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8836948819
    O  =IFERROR((('AMF monitoring data (copied fro'!X55)-N75)/N75,"-")   <- as written in O75  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1559448389
    P  =('AMF monitoring data (copied fro'!I55-H75)/H75   <- as written in P75  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.01249385654
    Q  =('AMF monitoring data (copied fro'!N55-E75)/E75   <- as written in Q75  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=-0.01164421061
    G,K,M  EMPTY (no value, no formula)
[76] B="Togo TOTAL"
    D:E,H:I  =SUM(D72:D75)   <- as written in D76  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=155611, E=281929, H=143212, I=260952
    F,J  =E76/D76   <- as written in F76  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.811754953, J=1.82213781
    L  =F76-J76   <- as written in L76  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=-0.01038285662
    N:Q  =AVERAGE(N72:N75)   <- as written in N76  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.9288023247, O=-0.1173057134, P=-0.007994366604, Q=-0.002911052653
    G,K,M  EMPTY (no value, no formula)
[78] B="Zambia 2018"
    C  entered values: C=12
    D:E,H:I  entered values: D=27247, E=56175, H=26716, I=55200  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E78/D78   <- as written in F78  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.061694865, J=2.066177571
    L  =F78-J78   <- as written in L78  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.004482706003
    N  =H78/D78   <- as written in N78  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.980511616
    O  =IFERROR((('AMF monitoring data (copied fro'!X64)-N78)/N78,"-")   <- as written in O78  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.03952049581
    P  =('AMF monitoring data (copied fro'!I64-H78)/H78   <- as written in P78  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.05333882318
    Q  =('AMF monitoring data (copied fro'!N64-E78)/E78   <- as written in Q78  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[79] B="Zambia 2018"
    C  entered values: C=18
    D:E,H:I  entered values: D=20375, E=42732, H=20081, I=42364  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E79/D79   <- as written in F79  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.097276074, J=2.109655894
    L  =F79-J79   <- as written in L79  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01237982001
    N  =H79/D79   <- as written in N79  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9855705521
    O  =IFERROR((('AMF monitoring data (copied fro'!X65)-N79)/N79,"-")   <- as written in O79  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.0575036252
    P  =('AMF monitoring data (copied fro'!I65-H79)/H79   <- as written in P79  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.07554404661
    Q  =('AMF monitoring data (copied fro'!N65-E79)/E79   <- as written in Q79  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[80] B="Zambia 2018"
    C  entered values: C=27
    D:E,H:I  entered values: D=4042, E=9421, H=3808, I=8919  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E80/D80   <- as written in F80  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.330776843, J=2.34217437
    L  =F80-J80   <- as written in L80  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.0113975266
    N  =H80/D80   <- as written in N80  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9421078674
    O  =IFERROR((('AMF monitoring data (copied fro'!X66)-N80)/N80,"-")   <- as written in O80  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.004389198947
    P  =('AMF monitoring data (copied fro'!I66-H80)/H80   <- as written in P80  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.0231092437
    Q  =('AMF monitoring data (copied fro'!N66-E80)/E80   <- as written in Q80  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[81] B="Zambia TOTAL"
    D:E,H:I  =SUM(D78:D80)   <- as written in D81  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=51664, E=108328, H=50605, I=106483
    F,J  =E81/D81   <- as written in F81  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.096779189, J=2.10419919
    L  =F81-J81   <- as written in L81  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=-0.0074200012
    N:Q  =AVERAGE(N78:N80)   <- as written in N81  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.9693966785, O=-0.03380443999, P=-0.05066403783, Q=0
    G,K,M  EMPTY (no value, no formula)
[83] B="Guinea 2019"
    C  entered values: C=9
    D:E,H:I  entered values: D=55557, E=119018, H=54493, I=116906  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E83/D83   <- as written in F83  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.142268301, J=2.145339768
    L  =F83-J83   <- as written in L83  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.003071467386
    N  =H83/D83   <- as written in N83  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9808484979
    O  =IFERROR((('AMF monitoring data (copied fro'!X35)-N83)/N83,"-")   <- as written in O83  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.03175596242
    P  =('AMF monitoring data (copied fro'!I35-H83)/H83   <- as written in P83  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=5.505294258e-05
    Q  =('AMF monitoring data (copied fro'!N35-E83)/E83   <- as written in Q83  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[84] B="Guinea 2019"
    C  entered values: C=18
    D:E,H:I  entered values: D=61584, E=127579, H=60860, I=126136  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E84/D84   <- as written in F84  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.071625747, J=2.072559974
    L  =F84-J84   <- as written in L84  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.0009342267629
    N  =H84/D84   <- as written in N84  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9882436997
    O  =IFERROR((('AMF monitoring data (copied fro'!X36)-N84)/N84,"-")   <- as written in O84  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.02729006149
    P  =('AMF monitoring data (copied fro'!I36-H84)/H84   <- as written in P84  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=1.643115347e-05
    Q  =('AMF monitoring data (copied fro'!N36-E84)/E84   <- as written in Q84  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[85] B="Guinea 2019"
    C  entered values: C=27
    D:E,H:I  entered values: D=38990, E=83271, H=38278, I=81769  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E85/D85   <- as written in F85  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.135701462, J=2.136187889
    L  =F85-J85   <- as written in L85  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.0004864266911
    N  =H85/D85   <- as written in N85  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9817389074
    O  =IFERROR((('AMF monitoring data (copied fro'!X37)-N85)/N85,"-")   <- as written in O85  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.003706945374
    P  =('AMF monitoring data (copied fro'!I37-H85)/H85   <- as written in P85  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N37-E85)/E85   <- as written in Q85  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[86] B="Guinea TOTAL"
    D:E  =SUM(D68:D85)   <- as written in D86  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=614788, E=1199285
    F,J  =E86/D86   <- as written in F86  (pattern 2 of 5 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.950729357, J=2.114228248
    H:I  =SUM(H83:H85)   <- as written in H86  (pattern 3 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: H=153631, I=324811
    L  =F86-J86   <- as written in L86  (pattern 4 of 5 in this row)  fmt 0.0
        values: L=-0.1634988911
    N:Q  =AVERAGE(N83:N85)   <- as written in N86  (pattern 5 of 5 in this row)  fmt 0%
        values: N=0.9836103683, O=0.02091765643, P=2.382803202e-05, Q=0
    G,K,M  EMPTY (no value, no formula)
[88] B="Uganda 2017"
    C  entered values: C=6
    D:E,H:I  entered values: D=49351, E=86869, H=42732, I=75337  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E88/D88   <- as written in F88  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.760227756, J=1.763011326
    L  =F88-J88   <- as written in L88  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.00278357013
    N  =H88/D88   <- as written in N88  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.8658791109
    O  =IFERROR((('AMF monitoring data (copied fro'!X56)-N88)/N88,"-")   <- as written in O88  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.1250567005
    P  =('AMF monitoring data (copied fro'!I56-H88)/H88   <- as written in P88  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.101165403
    Q  =('AMF monitoring data (copied fro'!N56-E88)/E88   <- as written in Q88  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[89] B="Uganda 2017"
    C  entered values: C=9
    D:E,H:I  entered values: D=83161, E=150486, H=77360, I=141232  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E89/D89   <- as written in F89  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.809574199, J=1.825646329
    L  =F89-J89   <- as written in L89  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01607212941
    N  =H89/D89   <- as written in N89  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9302437441
    O  =IFERROR((('AMF monitoring data (copied fro'!X57)-N89)/N89,"-")   <- as written in O89  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.0625821048
    P  =('AMF monitoring data (copied fro'!I57-H89)/H89   <- as written in P89  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0.03861168563
    Q  =('AMF monitoring data (copied fro'!N57-E89)/E89   <- as written in Q89  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[90] B="Uganda 2017"
    C  entered values: C=12
    D:E,H:I  entered values: D=144104, E=263347, H=139219, I=255898  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E90/D90   <- as written in F90  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.827478765, J=1.838096811
    L  =F90-J90   <- as written in L90  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01061804616
    N  =H90/D90   <- as written in N90  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9661008716
    O  =IFERROR((('AMF monitoring data (copied fro'!X58)-N90)/N90,"-")   <- as written in O90  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.008545629263
    P  =('AMF monitoring data (copied fro'!I58-H90)/H90   <- as written in P90  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.004360037064
    Q  =('AMF monitoring data (copied fro'!N58-E90)/E90   <- as written in Q90  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[91] B="Uganda 2017"
    C  entered values: C=18
    D:E,H:I  entered values: D=270229, E=488633, H=261596, I=475527  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E91/D91   <- as written in F91  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.808218215, J=1.817791556
    L  =F91-J91   <- as written in L91  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.009573341524
    N  =H91/D91   <- as written in N91  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9680530217
    O  =IFERROR((('AMF monitoring data (copied fro'!X59)-N91)/N91,"-")   <- as written in O91  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.007581920909
    P  =('AMF monitoring data (copied fro'!I59-H91)/H91   <- as written in P91  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.005237083136
    Q  =('AMF monitoring data (copied fro'!N59-E91)/E91   <- as written in Q91  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[92] B="Uganda 2017"
    C  entered values: C=24
    D:E,H:I  entered values: D=131037, E=262492, H=125745, I=253489  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E92/D92   <- as written in F92  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=2.003189939, J=2.015897252
    L  =F92-J92   <- as written in L92  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01270731366
    N  =H92/D92   <- as written in N92  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.95961446
    O  =IFERROR((('AMF monitoring data (copied fro'!X60)-N92)/N92,"-")   <- as written in O92  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.004875574362
    P  =('AMF monitoring data (copied fro'!I60-H92)/H92   <- as written in P92  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.003053799356
    Q  =('AMF monitoring data (copied fro'!N60-E92)/E92   <- as written in Q92  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[93] B="Uganda 2017"
    C  entered values: C=30
    D:E,H:I  entered values: D=213887, E=390870, H=204743, I=375778  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E93/D93   <- as written in F93  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.827460294, J=1.835364335
    L  =F93-J93   <- as written in L93  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.007904040346
    N  =H93/D93   <- as written in N93  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9572484536
    O  =IFERROR((('AMF monitoring data (copied fro'!X61)-N93)/N93,"-")   <- as written in O93  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=0.00319369207
    P  =('AMF monitoring data (copied fro'!I61-H93)/H93   <- as written in P93  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=-0.00733602614
    Q  =('AMF monitoring data (copied fro'!N61-E93)/E93   <- as written in Q93  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[94] B="Uganda 2020"
    C  entered values: C=9
    D:E,H:I  entered values: D=120951, E=237816, H=115184, I=228127  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E94/D94   <- as written in F94  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.966217725, J=1.980544173
    L  =F94-J94   <- as written in L94  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01432644827
    N  =H94/D94   <- as written in N94  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9523195344
    O  =IFERROR((('AMF monitoring data (copied fro'!X62)-N94)/N94,"-")   <- as written in O94  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.1265751486
    P  =('AMF monitoring data (copied fro'!I62-H94)/H94   <- as written in P94  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=0
    Q  =('AMF monitoring data (copied fro'!N62-E94)/E94   <- as written in Q94  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=0
    G,K,M  EMPTY (no value, no formula)
[95] B="Uganda 2020"
    C  entered values: C=18
    D:E,H:I  entered values: D=41540, E=80319, H=38560, I=75012  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F,J  =E95/D95   <- as written in F95  (pattern 1 of 6 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.933533943, J=1.94533195
    L  =F95-J95   <- as written in L95  (pattern 2 of 6 in this row)  fmt 0.0
        values: L=-0.01179800702
    N  =H95/D95   <- as written in N95  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.9282619162
    O  =IFERROR((('AMF monitoring data (copied fro'!X63)-N95)/N95,"-")   <- as written in O95  (pattern 4 of 6 in this row)  fmt 0.0%
        values: O=-0.09001799255
    P  =('AMF monitoring data (copied fro'!I63-H95)/H95   <- as written in P95  (pattern 5 of 6 in this row)  fmt 0.0%
        values: P=1.73498444
    Q  =('AMF monitoring data (copied fro'!N63-E95)/E95   <- as written in Q95  (pattern 6 of 6 in this row)  fmt 0.0%
        values: Q=1.729516055
    G,K,M  EMPTY (no value, no formula)
[96] B="Uganda TOTAL"
    D:E,H:I  =SUM(D88:D95)   <- as written in D96  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=1054260, E=1960832, H=1005139, I=1880400
    F,J  =E96/D96   <- as written in F96  (pattern 2 of 4 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.859913114, J=1.870786031
    L  =F96-J96   <- as written in L96  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=-0.01087291618
    N:Q  =average(N88:N95)   <- as written in N96  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.9409651391, O=-0.0005946899081, P=0.2318468228, Q=0.2161895068
    G,K,M  EMPTY (no value, no formula)
[98] B="Overall"
    F,J  =(E23+E39+E62+E70+E76+E81+E86+E96) / (D23+D39+D62+D70+D76+D81+D86+D96)   <- as written in F98  (pattern 1 of 3 in this row)  fmt _-* #,##0.0_-;\-* #,##0.0_-;_-* "-"??_-;_-@
        values: F=1.957488617, J=1.972627241
    L  =F98-J98   <- as written in L98  (pattern 2 of 3 in this row)  fmt 0.0
        values: L=-0.01513862437
    N:Q  =AVERAGE(N6:N95)   <- as written in N98  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.92794993, O=0.01394250363, P=0.06931649709, Q=0.03815604446
    G:I,K,M  EMPTY (no value, no formula)
[102] B="*for the reasons communicated previously, we have excluded Sud Ubangi PDM-09 from this calculation"
```
