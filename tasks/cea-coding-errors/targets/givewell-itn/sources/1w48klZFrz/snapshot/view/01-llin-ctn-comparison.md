# LLIN - CTN comparison

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparing CTNs in trials with the PermaNet 2.0 LLIN"
[3] A="Cause of Loss 1: Attrition"
[4] A="CTNs"
[5] A="Attrition over two years in nets trials" | C="An assumption. It's likely that overall net coverage rates were higher in trials compared to AMF distributions. In the study that makes up the majority of the weight in the Cochrane review, attrition of originally distributed nets was low at 8% over 24 mos, but net coverage remained above AMF targets for the duration of the 2-year trial due to a high initial coverage rate and additional nets distr…"
    B  entered values: B=0
[7] A="LLINs"
[8] A="Average use years during year 1 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (0, 6, 12 mos) that assumes each state persists for 1/3 of the year to approximate use over the entire year. This would need to be an integral to be fully accurate."
    B  ='Adjusted reference data for LLI'!B21   <- as written in B8  fmt 0.00
        values: B=0.9539454667
[9] A="Average use years during year 2 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (12, 18, 24 mos)"
    B  ='Adjusted reference data for LLI'!B22   <- as written in B9  fmt 0.00
        values: B=0.8345773706
[10] A="Average use years during year 3 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (24, 30, 36 mos)"
    B  ='Adjusted reference data for LLI'!B23   <- as written in B10  fmt 0.00
        values: B=0.6935532814
[12] A="Cause of Loss 2: Physical damage (holes)"
[13] A="LLINs"
[14] A="Percent of remaining net years lost due to physical damage during year 1" [note] | C="Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (0, 6, 12 mos). Calculation assumes each state persists for 1/3 of the year to approximate use over the entire year. This would need to be an integral to be fully accurate."
    B  ='Adjusted reference data for LLI'!B33   <- as written in B14  fmt 0.00%
        values: B=0.03460978044
[15] A="Percent of remaining net years lost due to physical damage during year 2" [note] | C="Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (12, 18, 24 mos)"
    B  ='Adjusted reference data for LLI'!B34   <- as written in B15  fmt 0.00%
        values: B=0.1536924524
[16] A="Percent of remaining net years lost due to physical damage during year 3" [note] | C="Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (24, 30, 36 mos)"
    B  ='Adjusted reference data for LLI'!B35   <- as written in B16  fmt 0.00%
        values: B=0.3453212286
[17] A="Percent of remaining LLINs that are too torn during year 1 (after attrition)"
    B  =B8*B14   <- as written in B17  fmt 0.00%
        values: B=0.03301584315
[18] A="Percent of remaining LLINs that are too torn during year 2 (after attrition)"
    B  =B9*B15   <- as written in B18  fmt 0.00%
        values: B=0.1282682428
[19] A="Percent of remaining LLINs that are too torn during year 3 (after attrition)"
    B  =B10*B16   <- as written in B19  fmt 0.00%
        values: B=0.2394986712
[21] A="CTNs"
[22] A="Reduction in physical damage over LLINs in same timeframe due to intensive training, monitoring, and repair" | C="Assumption. None of the relevant RCTs of bednets reported data on holes in nets, so this input is highly uncertain. We expect that LLINs in AMF distributions likely have more holes on average than the CTNs used in trials, because trial nets spent less time in the field and likely deteriorated more slowly due to increased training, monitoring, and repair. We benchmark physical damage to CTNs on our…"
    B  entered values: B=0.33
[23] A="Percent of CTNs that are too torn during year 1 (on top of attrition)"
    B  =((1-B22)*B14)*(1-B5)   <- as written in B23  fmt 0.00
        values: B=0.02318855289
[24] A="Percent of CTNs that are too torn during year 2 (on top of attrition)"
    B  =((1-B22)*B15)*(1-B5)   <- as written in B24  fmt 0.00
        values: B=0.1029739431
[25] A="Implied average percent of CTNs that were too torn due to physical damage during a trial-year (on top of attrition)" | C="Calculation using LLINs as a reference point"
    B  =average(B23:B24)   <- as written in B25  fmt 0.00
        values: B=0.063081248
[27] A="Cause of Loss 3: Insecticide Decay"
[28] A="Average insecticide residual over 36 mos, LLINs"
    B  ='Insecticide Content Comparison'!B19   <- as written in B28  fmt 0.00%
        values: B=0.6333333333
[29] A="Average insecticide residual over 24 mos (study duration), CTNs"
    B  ='Insecticide Content Comparison'!B20   <- as written in B29  fmt 0.00%
        values: B=0.6675
[30] A="% difference in insecticide residual of LLIN from CTN"
    B  =(B28-B29)/B29   <- as written in B30  fmt 0.00%
        values: B=-0.05118601748
[32] A="Adjustment for insecticide loss" [note]
    B  entered values: B=0
[34] A="Comparison Calculation: PermaNet 2.0 Relative Coverage Years"
[35] A="Net coverage years provided by one year of participation in CTN RCT (arbitrary value)"
    B  entered values: B=1
[36] A="Relative net coverage years of a PermaNet 2.0, year 1" [note]
    B  =B35-(1-B8)-(B17-B25)-B32   <- as written in B36  fmt 0.00
        values: B=0.9840108716
[37] A="Relative net coverage years of a PermaNet 2.0, year 2" [note]
    B  =B35-(1-B9)-(B18-B25)   <- as written in B37  fmt 0.00
        values: B=0.7693903758
[38] A="Relative net coverage years of a PermaNet 2.0, year 3" [note]
    B  =B35-(1-B10)-(B19-B25)   <- as written in B38  fmt 0.00
        values: B=0.5171358582
[39] A="Total trial net equivalent coverage years over a 36-month PermaNet 2.0 distribution"
    B  =sum(B36:B38)   <- as written in B39  fmt 0.00
        values: B=2.270537106
```
