# Effect size - ZM

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Notes"
    A:C  ='CEA Main'!A1   <- as written in A1
        values: A=Main calculations, B=High coverage districts, C=Low coverage districts
[2] A="Increase in vaccination rates due to ZM" | D="See calculation below"
    B:C  =B9   <- as written in B2  fmt 0.000
        values: B=0.03109990004, C=0.03945898105
[4] A="Benchmark 1: Effect size to match % decrease in unvaccinated from SMS in Korangi trial" [note]
[5] A="Implied effect" | D="See referenced cells"
    B:C  =B56   <- as written in B5  fmt 0.000
        values: B=0.03031179341, C=0.03845904585
[6] A="External validity: Effect of other ZM components" | D="Guess" [note]
    B  entered values: B=1.2  fmt #,##0.00
    C  =$B6   <- as written in C6  fmt 0.00
        values: C=1.2
[7] A="External validity: Lower quality implementation at scale" | D="Guess" [note]
    B  entered values: B=0.95  fmt 0.00
    C  =$B7   <- as written in C7  fmt 0.00
        values: C=0.95
[8] A="Internal validity" | D="Guess" [note]
    B  entered values: B=0.9  fmt 0.00
    C  =$B8   <- as written in C8  fmt 0.00
        values: C=0.9
[9] A="pp effect from trial (after adjustments)" | D="Calculation"
    B:C  =B5*B6*B7*B8   <- as written in B9  fmt 0.000
        values: B=0.03109990004, C=0.03945898105
[11] A="Best guesses across sequence"
[12] A="Baseline"
[13] A="BCG" | D="Calculations"
    B:C  =B36   <- as written in B13  fmt #,##0.00
        values: B=0.867714, C=0.836848
[14] A="Penta-1" | D="Calculations"
    B:C  =B37   <- as written in B14  fmt #,##0.00
        values: B=0.8184477087, C=0.7642373796
[15] A="Penta-2" | D="Calculations"
    B:C  =B38   <- as written in B15  fmt #,##0.00
        values: B=0.6985204367, C=0.6085825466
[16] A="Penta-3" | D="Calculations"
    B:C  =B39   <- as written in B16  fmt #,##0.00
        values: B=0.6115845945, C=0.5097045445
[17] A="Measles 1" | D="Calculations"
    B:C  =B40   <- as written in B17  fmt #,##0.00
        values: B=0.4274558078, C=0.3357917855
[18] A="Measles 2" | D="Calculations"
    B:C  =B41   <- as written in B18  fmt #,##0.00
        values: B=0.04846712174, C=0.01186986823
[19] A="Best guess for effect size"
[20] A="BCG" | D="Calculations"
    B:C  =B$6*B$7*B$8*B43   <- as written in B20  fmt 0.00
        values: B=0, C=0
[21] A="Penta-1" | D="Calculations"
    B:C  =B$6*B$7*B$8*B44   <- as written in B21  fmt 0.00
        values: B=0.02550050285, C=0.03311478655
[22] A="Penta-2" | D="Calculations"
    B:C  =B$6*B$7*B$8*B45   <- as written in B22  fmt 0.00
        values: B=0.05470074194, C=0.07101915924
[23] A="Penta-3" | D="Calculations"
    B:C  =B$6*B$7*B$8*B46   <- as written in B23  fmt 0.00
        values: B=0.060633938, C=0.0765380153
[24] A="Measles 1" | D="Calculations"
    B:C  =B$6*B$7*B$8*B47   <- as written in B24  fmt 0.00
        values: B=0.04942261723, C=0.0573351521
[25] A="Measles 2" | D="Calculations"
    B:C  =B$6*B$7*B$8*B48   <- as written in B25  fmt 0.00
        values: B=0.0653632571, C=0.0678772172
[26] A="Implied vaccination rates with incentives"
[27] A="BCG" | D="Calculations"
    B:C  =B13+B20   <- as written in B27  fmt 0.00
        values: B=0.867714, C=0.836848
[28] A="Penta-1" | D="Calculations"
    B:C  =B14+B21   <- as written in B28  fmt 0.00
        values: B=0.8439482116, C=0.7973521661
[29] A="Penta-2" | D="Calculations"
    B:C  =B15+B22   <- as written in B29  fmt 0.00
        values: B=0.7532211786, C=0.6796017058
[30] A="Penta-3" | D="Calculations"
    B:C  =B16+B23   <- as written in B30  fmt 0.00
        values: B=0.6722185325, C=0.5862425598
[31] A="Measles 1" | D="Calculations"
    B:C  =B17+B24   <- as written in B31  fmt 0.00
        values: B=0.476878425, C=0.3931269376
[32] A="Measles 2" | D="Calculations"
    B:C  =B18+B25   <- as written in B32  fmt 0.00
        values: B=0.1138303788, C=0.07974708543
[34] A="Benchmark 1: Effect size to match % decrease in unvaccinated from SMS in Korangi trial"
[35] A="Baseline (without SMS)" [note]
[36] A="BCG" [note]
    B:C  ='Baseline vaccination coverage i'!B20   <- as written in B36  fmt #,##0.00
        values: B=0.867714, C=0.836848
[37] A="Penta-1"
    B:C  =(average('Baseline vaccination coverage i'!B21,'Baseline vaccination coverage i'!B24,'Baseline vaccination coverage i'!B27)-$B75)/(1-$B75)   <- as written in B37  fmt #,##0.00
        values: B=0.8184477087, C=0.7642373796
[38] A="Penta-2"
    B:C  =(average('Baseline vaccination coverage i'!B22,'Baseline vaccination coverage i'!B25,'Baseline vaccination coverage i'!B28)-$B76)/(1-$B76)   <- as written in B38  fmt #,##0.00
        values: B=0.6985204367, C=0.6085825466
[39] A="Penta-3"
    B:C  =(average('Baseline vaccination coverage i'!B23,'Baseline vaccination coverage i'!B26,'Baseline vaccination coverage i'!B29)-$B77)/(1-$B77)   <- as written in B39  fmt #,##0.00
        values: B=0.6115845945, C=0.5097045445
[40] A="Measles 1"
    B:C  =('Baseline vaccination coverage i'!B32-$B78)/(1-$B78)   <- as written in B40  fmt #,##0.00
        values: B=0.4274558078, C=0.3357917855
[41] A="Measles 2" | F="Checks"
    B:C  =('Baseline vaccination coverage i'!B33-$B79)/(1-$B79)   <- as written in B41  fmt #,##0.00
        values: B=0.04846712174, C=0.01186986823
[42] A="Implied effect size" | F="Not "high risk"" | G=""High risk""
[43] A="BCG" [note]
    B:C  entered values: B=0, C=0  fmt #,##0.00
    F:G  =B36+B43   <- as written in F43  fmt #,##0.00
        values: F=0.867714, G=0.836848
    D:E  EMPTY (no value, no formula)
[44] A="Penta-1"
    B:C  =(1-B37)*$B75   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02485429127, C=0.03227562042
    F:G  =B37+B44   <- as written in F44  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.843302, G=0.796513
    D:E  EMPTY (no value, no formula)
[45] A="Penta-2"
    B:C  =(1-B38)*$B76   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05331456329, C=0.06921945345
    F:G  =B38+B45   <- as written in F45  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.751835, G=0.677802
    D:E  EMPTY (no value, no formula)
[46] A="Penta-3"
    B:C  =(1-B39)*$B77   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05909740546, C=0.07459845546
    F:G  =B39+B46   <- as written in F46  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.670682, G=0.584303
    D:E  EMPTY (no value, no formula)
[47] A="Measles 1"
    B:C  =(1-B40)*$B78   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04817019223, C=0.05588221452
    F:G  =B40+B47   <- as written in F47  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.475626, G=0.391674
    D:E  EMPTY (no value, no formula)
[48] A="Measles 2"
    B:C  =(1-B41)*$B79   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06370687826, C=0.06615713177
    F:G  =B41+B48   <- as written in F48  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.112174, G=0.078027
    D:E  EMPTY (no value, no formula)
[49] A="% of vaccine-preventable deaths targeted by vaccines given at visit" [note]
[50] A="BCG"
    B:C  ='Vaccine efficacy and deaths amo'!$B57   <- as written in B50  fmt 0%
        values: B=0.2820944199, C=0.2820944199
[51] A="Penta-1"
    B:C  ='Vaccine efficacy and deaths amo'!$B58   <- as written in B51  fmt 0%
        values: B=0.2845484413, C=0.2845484413
[52] A="Penta-2"
    B:C  ='Vaccine efficacy and deaths amo'!$B59   <- as written in B52  fmt 0%
        values: B=0.321695868, C=0.321695868
[53] A="Penta-3"
    B:C  ='Vaccine efficacy and deaths amo'!$B60   <- as written in B53  fmt 0%
        values: B=0.02595481484, C=0.02595481484
[54] A="Measles 1"
    B:C  ='Vaccine efficacy and deaths amo'!$B61   <- as written in B54  fmt 0%
        values: B=0.05828039006, C=0.05828039006
[55] A="Measles 2"
    B:C  ='Vaccine efficacy and deaths amo'!$B62   <- as written in B55  fmt 0%
        values: B=0.02742606591, C=0.02742606591
[56] A="Weighted avg." [note]
    B:C  =sumproduct(B43:B48,B50:B55)   <- as written in B56  fmt 0.000
        values: B=0.03031179341, C=0.03845904585
[58] A="Reference: Effect size observed in mCCTs trial (SMS vs. control)" [note]
[59] A="Baseline" | B="SMS"
[60] A="BCG" [note]
    B  entered values: B=1  fmt 0.000
[61] A="Penta-1"
    B  entered values: B=0.9362101313  fmt 0.000
[62] A="Penta-2"
    B  entered values: B=0.823014384  fmt 0.000
[63] A="Penta-3"
    B  entered values: B=0.7166979362  fmt 0.000
[64] A="Measles 1"
    B  entered values: B=0.6072545341  fmt 0.000
[65] A="Measles 2"
    B  entered values: B=0.3939962477  fmt 0.000
[66] A="Effect size"
[67] A="BCG" [note]
    B  entered values: B=0  fmt 0.000
[68] A="Penta-1"
    B  entered values: B=0.008732756635  fmt 0.000
[69] A="Penta-2"
    B  entered values: B=0.03129867485  fmt 0.000
[70] A="Penta-3"
    B  entered values: B=0.04310441011  fmt 0.000
[71] A="Measles 1"
    B  entered values: B=0.03304308182  fmt 0.000
[72] A="Measles 2"
    B  entered values: B=0.04057306706  fmt 0.000
[73] A="% decrease in unvaccinated"
[74] A="BCG" | B="-"
[75] A="Penta-1"
    B  =B68/(1-B61)   <- as written in B75  fmt 0%
        values: B=0.1368988025
[76] A="Penta-2"
    B  =B69/(1-B62)   <- as written in B76  fmt 0%
        values: B=0.1768430427
[77] A="Penta-3"
    B  =B70/(1-B63)   <- as written in B77  fmt 0%
        values: B=0.1521500039
[78] A="Measles 1"
    B  =B71/(1-B64)   <- as written in B78  fmt 0%
        values: B=0.08413357935
[79] A="Measles 2"
    B  =B72/(1-B65)   <- as written in B79  fmt 0%
        values: B=0.0669518413
[80] A="% increase in vaccination rate (for illustration; not used in calculations)"
[81] A="BCG"
    B  =B67/B60   <- as written in B81  fmt 0.0%
        values: B=0
[82] A="Penta-1"
    B  =B68/B61   <- as written in B82  fmt 0.0%
        values: B=0.009327774121
[83] A="Penta-2"
    B  =B69/B62   <- as written in B83  fmt 0.0%
        values: B=0.03802931694
[84] A="Penta-3"
    B  =B70/B63   <- as written in B84  fmt 0.0%
        values: B=0.06014306437
[85] A="Measles 1"
    B  =B71/B64   <- as written in B85  fmt 0.0%
        values: B=0.05441389066
[86] A="Measles 2"
    B  =B72/B65   <- as written in B86  fmt 0.0%
        values: B=0.1029783083
```
