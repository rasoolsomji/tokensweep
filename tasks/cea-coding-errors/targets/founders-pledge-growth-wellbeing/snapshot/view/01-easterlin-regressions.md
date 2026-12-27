# Easterlin Regressions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Using actual coefficients from Easterlin and O'Connor 2020"
[2] B="Easterlin WVS non-transition (2019 Data)" | C="Easterlin Gallup non-transition (2019 Data)"
[3] A="Years to double income by increasing from 2% to 3% growth"
    B:C  =log(2,(1.03/1.02))   <- as written in B3  fmt 0.000
        values: B=71.04702247, C=71.04702247
[4] A="Average coefficient of annual LS change on annual GDPpc growth"
    B:C  entered values: B=0.001, C=0.0024
[5] A="Increase in Life satisfaction per income doubling from Easterlin Data"
    B:C  =B3*B4   <- as written in B5  fmt 0.00
        values: B=0.07104702247, C=0.1705128539
[7] A="Replicating above using alternative specifications"
[8] B="Counting India as transition economy" | C="Newer data (2020 Data)" | D="Easterlin Full dataset"
[9] A="Years to double income by increasing from 2% to 3% growth"
    B  =B3   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=71.04702247
    C:D  =B9   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=71.04702247, D=71.04702247
[10] A="Average coefficient of annual LS change on annual GDPpc growth"
    B:D  entered values: B=0.00353, C=0.0042, D=0.005
[11] A="Increase in Life satisfaction per income doubling from Easterlin Data"
    B:D  =B9*B10   <- as written in B11  fmt 0.0
        values: B=0.2507959893, C=0.2983974944, D=0.3552351123
[14] A="Estimating individual cross sectional regression from a graph"
[15] B="Figure 1 in Michael Plant EA Forum Post"
[16] A="Cantril Ladder score at 10,000 income"
    B  entered values: B=5.6
[17] A="Cantril Ladder score at 160,000 income"
    B  entered values: B=7.5
[18] A="Number of income doublings"
    B  entered values: B=4
[19] A="Increase in Cantril score per income doubling"
    B  =(B17-B16)/B18   <- as written in B19  fmt 0.0
        values: B=0.475
[22] A="Country level cross section regression"
[23] B="Figure 4 in Sacks et al. 2010"
[24] A="Regression on ln(income)"
    B  entered values: B=0.342
[25] A="Increase in Cantril score per income doubling"
    B  =B24/ln(2)   <- as written in B25  fmt 0.0
        values: B=0.493401704
[29] A="At the magnitude of the coefficients in the tables, if the GDP of a country were increased by one percentage point, it would take 1000 years to raise happiness 10 by one point according to the WVS/EVS coefficient (Table 2, column 1), and 500 years, by the GWP coefficient (Table 3, column 1)."
[30] E="ratio" | F="doublings" | G="LS change per doubling"
    B,D  entered values: B=2, D=3
[31]
    A  entered values: A=500
    B,D  =(1+B$30/100)^$A31   <- as written in B31  (pattern 1 of 4 in this row)
        values: B=19956.56914, D=2621877.234
    E  =D31/B31   <- as written in E31  (pattern 2 of 4 in this row)
        values: E=131.3791572
    F  =log(E31,2)   <- as written in F31  (pattern 3 of 4 in this row)
        values: F=7.037592606
    G  =1/F31   <- as written in G31  (pattern 4 of 4 in this row)
        values: G=0.1420940449
    C  EMPTY (no value, no formula)
[32]
    A  entered values: A=1000
    B,D  =(1+B$30/100)^$A32   <- as written in B32  (pattern 1 of 4 in this row)
        values: B=398264651.7, D=6.874240231e+12
    E  =D32/B32   <- as written in E32  (pattern 2 of 4 in this row)
        values: E=17260.48295
    F  =log(E32,2)   <- as written in F32  (pattern 3 of 4 in this row)
        values: F=14.07518521
    G  =1/F32   <- as written in G32  (pattern 4 of 4 in this row)
        values: G=0.07104702247
    C  EMPTY (no value, no formula)
[34] E="ratio" | F="doublings" | G="per doubling"
    B,D  entered values: B=4, D=5
[35]
    A  entered values: A=500
    B,D  =(1+B$34/100)^$A35   <- as written in B35  (pattern 1 of 4 in this row)
        values: B=328601581.6, D=3.932326183e+10
    E  =D35/B35   <- as written in E35  (pattern 2 of 4 in this row)
        values: E=119.6685105
    F  =log(E35,2)   <- as written in F35  (pattern 3 of 4 in this row)
        values: F=6.902899763
    G  =1/F35   <- as written in G35  (pattern 4 of 4 in this row)
        values: G=0.1448666552
    C  EMPTY (no value, no formula)
[36]
    A  entered values: A=1000
    B,D  =(1+B$34/100)^$A36   <- as written in B36  (pattern 1 of 4 in this row)
        values: B=1.07979e+17, D=1.54632e+21
    E  =D36/B36   <- as written in E36  (pattern 2 of 4 in this row)
        values: E=14320.55241
    F  =log(E36,2)   <- as written in F36  (pattern 3 of 4 in this row)
        values: F=13.80579953
    G  =1/F36   <- as written in G36  (pattern 4 of 4 in this row)
        values: G=0.07243332762
    C  EMPTY (no value, no formula)
[38] A="https://forum.effectivealtruism.org/posts/gCDsAj3K5gcZvGgbg/will-faster-economic-growth-make-us-happier-the-relevance-of"
[40] A="Stevenson and wolfers 2008"
[41] A="https://www.nber.org/system/files/working_papers/w14282/w14282.pdf"
[43] A="Easterlin 2020"
[44] A="https://docs.iza.org/dp13923.pdf"
```
