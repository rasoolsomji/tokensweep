# Adjusted reference data for LLI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Durability monitoring data for reference LLIN (Vestergaard's PermaNet 2.0)"
[3] A="Cause of Loss 1: Attrition"
[4] A="Percent of LLINs surviving, 6 mos" [note] | C="***Data smoothed due to limited data points"
    B  =average(1,'24 to 36 mos reference data com'!B5,B5)   <- as written in B4  fmt 0.00
        values: B=0.9125455859
[5] A="Percent of LLINs surviving, 12 mos"
    B  ='24 to 36 mos reference data com'!B6   <- as written in B5  fmt 0.00
        values: B=0.8362478689
[6] A="Percent of LLINs surviving, 18 mos" | C="***Data smoothed due to limited data points"
    B  =average(B5,'24 to 36 mos reference data com'!B7,B7)   <- as written in B6  fmt 0.00
        values: B=0.748260698
[7] A="Percent of LLINs surviving, 24 mos"
    B  ='24 to 36 mos reference data com'!B8   <- as written in B7  fmt 0.00
        values: B=0.6868125035
[8] A="Percent of LLINs surviving, 30 mos" | C="***Data smoothed due to limited data points"
    B  =average(B7,'24 to 36 mos reference data com'!B9,B9)   <- as written in B8  fmt 0.00
        values: B=0.5962278664
[9] A="Percent of LLINs surviving, 36 mos" | C="***Data corrected for our best guess of 36-month results for studies that drop out after 24 months. Fewer monitoring studies contribute results at 36 months than at 12 and 24 months post-distribution, and these 36-month long studies show substantially more nets surviving at 24 months than the studies that subsequently drop out before 36 months of monitoring. We therefore expect that these distribu…"
    B  ='24 to 36 mos reference data com'!B32   <- as written in B9  fmt 0.00
        values: B=0.5652084329
[11] A="Average use years during year 1 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (0, 6, 12 mos) that assumes each state persists for 1/3 of the year to approximate use over the entire year. This would need to be an integral to be fully accurate."
    B  =average(1,B4,B5)   <- as written in B11  fmt 0.00
        values: B=0.9162644849
[12] A="Average use years during year 2 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (12, 18, 24 mos)"
    B  =average(B5,B6,B7)   <- as written in B12  fmt 0.00
        values: B=0.7571070235
[13] A="Average use years during year 3 after attrition" | C="Rolling average of nets present at the beginning, middle, and end of the year (24, 30, 36 mos)"
    B  =average(B7,B8,B9)   <- as written in B13  fmt 0.00
        values: B=0.6160829343
[15] A="Adjustments for nets not present that may be used elsewhere"
[16] A="Of nets lost, % given away (year 1)" [note] | C="Guess based on limited data (see cell note). A lot of people report giving nets away as the reason for loss in year 1, and this seems more likely soon after distribution."
    B  entered values: B=0.9
[17] A="Of nets lost, % given away (year 2)" | C="Guess based on limited data (see cell note)"
    B  entered values: B=0.5
[18] A="Of nets lost, % given away (year 3)" | C="Rough assumption. Attrition is more likely to be due to net decay as time goes on."
    B  entered values: B=0
[19] A="Percent of nets given away that are used elsewhere" [note] | C="Estimate - used to eliminate over-allocation and inaccurate self-reports from the count."
    B  entered values: B=0.5
[21] A="Adjusted average use years during year 1 after attrition"
    B  =B11+B16*B19*(1-B11)   <- as written in B21  fmt 0.00
        values: B=0.9539454667
[22] A="Adjusted average use years during year 2 after attrition"
    B  =B12+B17*B19*(B11-B12)+(B21-B11)   <- as written in B22  fmt 0.00
        values: B=0.8345773706
[23] A="Adjusted average use years during year 3 after attrition"
    B  =B13+B18*B19*(B12-B13)+(B22-B12)   <- as written in B23  fmt 0.00
        values: B=0.6935532814
[25] A="Cause of Loss 2: Physical damage (holes)"
[26] A="Percent too torn, 6 mos" [note] | C="***Data smoothed due to limited data points"
    B  =average(0,'24 to 36 mos reference data com'!C5,B27)   <- as written in B26  fmt 0.00
        values: B=0.02792608533
[27] A="Percent too torn, 12 mos"
    B  ='24 to 36 mos reference data com'!C6   <- as written in B27  fmt 0.00
        values: B=0.07590325599
[28] A="Percent too torn, 18 mos" | C="***Data smoothed due to limited data points"
    B  =average(B27,'24 to 36 mos reference data com'!C7,B29)   <- as written in B28  fmt 0.00
        values: B=0.1620193393
[29] A="Percent too torn, 24 mos"
    B  ='24 to 36 mos reference data com'!C8   <- as written in B29  fmt 0.00
        values: B=0.2231547619
[30] A="Percent too torn, 30 mos" | C="***Data smoothed due to limited data points"
    B  =average(B29,'24 to 36 mos reference data com'!C9,B31)   <- as written in B30  fmt 0.00
        values: B=0.3396159215
[31] A="Percent too torn, 36 mos" | C="***Data corrected for our best guess of 36-month results for studies that drop out after 24 months. Fewer monitoring studies contribute results at 36 months than at 12 and 24 months post-distribution, and these 36-month long studies show substantially more nets surviving at 24 months than the studies that subsequently drop out before 36 months of monitoring. We therefore expect that these distribu…"
    B  ='24 to 36 mos reference data com'!C32   <- as written in B31  fmt 0.00
        values: B=0.4731930025
[33] A="Percent of remaining net years lost due to physical damage during year 1" | C="Calculation. Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (0, 6, 12 mos). Calculation assumes each state persists for 1/3 of the year to approximate use over the entire year. This would need to be an integral to be fully accurate."
    B  =average(0,B26,B27)   <- as written in B33  fmt 0.00
        values: B=0.03460978044
[34] A="Percent of remaining net years lost due to physical damage during year 2" | C="Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (12, 18, 24 mos)"
    B  =average(B27,B28,B29)   <- as written in B34  fmt 0.00
        values: B=0.1536924524
[35] A="Percent of remaining net years lost due to physical damage during year 3" | C="Rolling average of proportion of nets that are too torn at the beginning, middle, and end of the year (24, 30, 36 mos)"
    B  =average(B29,B30,B31)   <- as written in B35  fmt 0.00
        values: B=0.3453212286
```
