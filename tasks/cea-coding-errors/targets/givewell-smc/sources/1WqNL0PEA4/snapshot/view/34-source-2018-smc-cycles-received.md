# Source 2018 SMC cycles received

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Table 16, pgs. 29-30, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_SMC_Coverage_Report.pdf"
[2] A="Number of Day 1 treatments received per child"
[3] A="Number of treatments received" | B="Number of children surveyed" | C="Coverage" [note] | D="Check (added by GiveWell)" | E="Number of children surveyed (recalculation added by GiveWell)" | F="Coverage (recalculation added by GiveWell)" | H="Location (added by GiveWell)" | I="Total children surveyed (added by GiveWell)"
[4] A="Burkina Faso (n=1,828)" | H="Burkina Faso"
    I  =SUM(E5:E9)   <- as written in I4  fmt #,##0
        values: I=1828
[5] A="None" | H="Nigeria"
    B  entered values: B=111
    C  entered values: C=0.061  fmt 0.0%
    D  =B5/$I$4   <- as written in D5  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.06072210066
    E  =B5   <- as written in E5  (pattern 2 of 4 in this row)
        values: E=111
    F  =E5/$I$4   <- as written in F5  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.06072210066
    I  =SUM(B35:B39)   <- as written in I5  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=7766
    G  EMPTY (no value, no formula)
[6] A="One" | H="Jigawa"
    B  entered values: B=1717  fmt #,##0
    C  entered values: C=0.939  fmt 0.0%
    D  =B6/$I$4   <- as written in D6  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.9392778993
    E  =B6-B7   <- as written in E6  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=59
    F  =E6/$I$4   <- as written in F6  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.03227571116
    I  =SUM(B11:B15)   <- as written in I6  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=1074
    G  EMPTY (no value, no formula)
[7] A="Two" | H="Katsina"
    B  entered values: B=1658  fmt #,##0
    C  entered values: C=0.907  fmt 0.0%
    D  =B7/$I$4   <- as written in D7  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.9070021882
    E  =B7-B8   <- as written in E7  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=48
    F  =E7/$I$4   <- as written in F7  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.02625820569
    I  =SUM(B17:B21)   <- as written in I7  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=1615
    G  EMPTY (no value, no formula)
[8] A="Three" | H="Sokoto"
    B  entered values: B=1610  fmt #,##0
    C  entered values: C=0.881  fmt 0.0%
    D  =B8/$I$4   <- as written in D8  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.8807439825
    E  =B8-B9   <- as written in E8  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=97
    F  =E8/$I$4   <- as written in F8  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.05306345733
    I  =SUM(B23:B27)   <- as written in I8  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=2453
    G  EMPTY (no value, no formula)
[9] A="Four" | H="Zamfara"
    B  entered values: B=1513  fmt #,##0
    C  entered values: C=0.828  fmt 0.0%
    D  =B9/$I$4   <- as written in D9  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.8276805252
    E  =B9   <- as written in E9  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=1513
    F  =E9/$I$4   <- as written in F9  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.8276805252
    I  =SUM(B29:B33)   <- as written in I9  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=2624
    G  EMPTY (no value, no formula)
[10] A="Jigawa (n=1,074)"
[11] A="None"
    B  entered values: B=32
    C  entered values: C=0.03  fmt 0.0%
    D  =B11/$I$6   <- as written in D11  fmt 0.0%
        values: D=0.02979515829
[12] A="One"
    B  entered values: B=82
    C  entered values: C=0.076  fmt 0.0%
    D  =B12/$I$6   <- as written in D12  fmt 0.0%
        values: D=0.07635009311
[13] A="Two"
    B  entered values: B=248
    C  entered values: C=0.231  fmt 0.0%
    D  =B13/$I$6   <- as written in D13  fmt 0.0%
        values: D=0.2309124767
[14] A="Three"
    B  entered values: B=297
    C  entered values: C=0.277  fmt 0.0%
    D  =B14/$I$6   <- as written in D14  fmt 0.0%
        values: D=0.2765363128
[15] A="Four"
    B  entered values: B=415
    C  entered values: C=0.386  fmt 0.0%
    D  =B15/$I$6   <- as written in D15  fmt 0.0%
        values: D=0.386405959
[16] A="Katsina (n=1,615)"
[17] A="None"
    B  entered values: B=31
    C  entered values: C=0.019  fmt 0.0%
    D  =B17/$I$7   <- as written in D17  fmt 0.0%
        values: D=0.01919504644
[18] A="One"
    B  entered values: B=305
    C  entered values: C=0.189  fmt 0.0%
    D  =B18/$I$7   <- as written in D18  fmt 0.0%
        values: D=0.1888544892
[19] A="Two"
    B  entered values: B=447
    C  entered values: C=0.277  fmt 0.0%
    D  =B19/$I$7   <- as written in D19  fmt 0.0%
        values: D=0.2767801858
[20] A="Three"
    B  entered values: B=378
    C  entered values: C=0.234  fmt 0.0%
    D  =B20/$I$7   <- as written in D20  fmt 0.0%
        values: D=0.2340557276
[21] A="Four"
    B  entered values: B=454
    C  entered values: C=0.281  fmt 0.0%
    D  =B21/$I$7   <- as written in D21  fmt 0.0%
        values: D=0.2811145511
[22] A="Sokoto (2,453)"
[23] A="None"
    B  entered values: B=75
    C  entered values: C=0.031  fmt 0.0%
    D  =B23/$I$8   <- as written in D23  fmt 0.0%
        values: D=0.03057480636
[24] A="One"
    B  entered values: B=432
    C  entered values: C=0.176  fmt 0.0%
    D  =B24/$I$8   <- as written in D24  fmt 0.0%
        values: D=0.1761108846
[25] A="Two"
    B  entered values: B=704
    C  entered values: C=0.287  fmt 0.0%
    D  =B25/$I$8   <- as written in D25  fmt 0.0%
        values: D=0.2869955157
[26] A="Three"
    B  entered values: B=653
    C  entered values: C=0.266  fmt 0.0%
    D  =B26/$I$8   <- as written in D26  fmt 0.0%
        values: D=0.2662046474
[27] A="Four"
    B  entered values: B=589
    C  entered values: C=0.24  fmt 0.0%
    D  =B27/$I$8   <- as written in D27  fmt 0.0%
        values: D=0.2401141459
[28] A="Zamfara (n=2,624)"
[29] A="None"
    B  entered values: B=20
    C  entered values: C=0.008  fmt 0.0%
    D  =B29/$I$9   <- as written in D29  fmt 0.0%
        values: D=0.00762195122
[30] A="One"
    B  entered values: B=255
    C  entered values: C=0.097  fmt 0.0%
    D  =B30/$I$9   <- as written in D30  fmt 0.0%
        values: D=0.09717987805
[31] A="Two"
    B  entered values: B=430
    C  entered values: C=0.164  fmt 0.0%
    D  =B31/$I$9   <- as written in D31  fmt 0.0%
        values: D=0.1638719512
[32] A="Three"
    B  entered values: B=542
    C  entered values: C=0.207  fmt 0.0%
    D  =B32/$I$9   <- as written in D32  fmt 0.0%
        values: D=0.206554878
[33] A="Four"
    B  entered values: B=1377
    C  entered values: C=0.525  fmt 0.0%
    D  =B33/$I$9   <- as written in D33  fmt 0.0%
        values: D=0.5247713415
[34] A="Nigeria country-level (added by GiveWell)"
[35] A="None"
    B  =SUM(B11+B17+B23+B29)   <- as written in B35  (pattern 1 of 2 in this row)
        values: B=158
    C  =B35/$I$5   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.020345094
[36] A="One"
    B  =SUM(B12+B18+B24+B30)   <- as written in B36  (pattern 1 of 2 in this row)
        values: B=1074
    C  =B36/$I$5   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1382951326
[37] A="Two"
    B  =SUM(B13+B19+B25+B31)   <- as written in B37  (pattern 1 of 2 in this row)
        values: B=1829
    C  =B37/$I$5   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.235513778
[38] A="Three"
    B  =SUM(B14+B20+B26+B32)   <- as written in B38  (pattern 1 of 2 in this row)
        values: B=1870
    C  =B38/$I$5   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2407932011
[39] A="Four"
    B  =SUM(B15+B21+B27+B33)   <- as written in B39  (pattern 1 of 2 in this row)
        values: B=2835
    C  =B39/$I$5   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.3650527942
```
