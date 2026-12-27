# Mortality effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Under-five mortality effect: reduction in relative risk of mortality with chlorination in randomized controlled trials"
[2] A="We began with all 13 trials of water quality interventions reporting under-5 all-cause mortality included in the Kremer et al. meta-analysis. We excluded trials in which the intervention did not involve chlorination. We excluded trials with follow-up of less than one year, which excludes shorter trials that tend to be less robust and may have greater publication bias. This also limits excess uncer…"
[4] A="Trial" | B="Intervention type" | C="Addl interventions?" | D="Type" | E="Control n" | F="Control deaths" | G="Control nondeaths" | H="Treatment n" | I="Treatment deaths" | J="Treatment nondeaths" | K="Mortality RR" | L="ln(Mortality RR)" | M="SE of ln(RR)" | N="1/variance weight" | O="Similarity weight" [note] | P="Total weight" | Q="% weight"
[5] A="Reller 2003" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F,H:I  entered values: E=187, F=2, H=739, I=3
    G,J  =E5-F5   <- as written in G5  (pattern 1 of 7 in this row)
        values: G=185, J=736
    K  =(I5/H5)/(F5/E5)   <- as written in K5  (pattern 2 of 7 in this row)  fmt 0.00
        values: K=0.3795669824
    L  =LN(K5)   <- as written in L5  (pattern 3 of 7 in this row)  fmt 0.00
        values: L=-0.968724196
    M  =SQRT((1/F5)+(1/I5)-(1/E5)-(1/H5))   <- as written in M5  (pattern 4 of 7 in this row)  fmt 0.00
        values: M=0.9091933567
    N  =1/(M5^2)   <- as written in N5  (pattern 5 of 7 in this row)  fmt 0.0
        values: N=1.209727331
    O  entered values: O=0.875  fmt #,##0.00
    P  =N5*O5   <- as written in P5  (pattern 6 of 7 in this row)  fmt 0.0
        values: P=1.058511414
    Q  =P5/SUM(P$5:P$9)   <- as written in Q5  (pattern 7 of 7 in this row)  fmt 0%
        values: Q=0.02053813472
[6] A="Boisson 2013" | B="Chlorination" | C="no"
    E:F,H:I  entered values: E=1484, F=1, H=1507, I=2
    G,J  =E6-F6   <- as written in G6  (pattern 1 of 7 in this row)
        values: G=1483, J=1505
    K  =(I6/H6)/(F6/E6)   <- as written in K6  (pattern 2 of 7 in this row)  fmt 0.00
        values: K=1.96947578
    L  =LN(K6)   <- as written in L6  (pattern 3 of 7 in this row)  fmt 0.00
        values: L=0.6777674057
    M  =SQRT((1/F6)+(1/I6)-(1/E6)-(1/H6))   <- as written in M6  (pattern 4 of 7 in this row)  fmt 0.00
        values: M=1.224198748
    N  =1/(M6^2)   <- as written in N6  (pattern 5 of 7 in this row)  fmt 0.0
        values: N=0.667261608
    O  entered values: O=1  fmt #,##0.00
    P  =N6*O6   <- as written in P6  (pattern 6 of 7 in this row)  fmt 0.0
        values: P=0.667261608
    Q  =P6/SUM(P$5:P$9)   <- as written in Q6  (pattern 7 of 7 in this row)  fmt 0%
        values: Q=0.0129467747
[7] A="Luby 2018" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F,H:I  entered values: E=1306, F=62, H=656, I=27
    G,J  =E7-F7   <- as written in G7  (pattern 1 of 7 in this row)
        values: G=1244, J=629
    K  =(I7/H7)/(F7/E7)   <- as written in K7  (pattern 2 of 7 in this row)  fmt 0.00
        values: K=0.8669846577
    L  =LN(K7)   <- as written in L7  (pattern 3 of 7 in this row)  fmt 0.00
        values: L=-0.1427339981
    M  =SQRT((1/F7)+(1/I7)-(1/E7)-(1/H7))   <- as written in M7  (pattern 4 of 7 in this row)  fmt 0.00
        values: M=0.2255570488
    N  =1/(M7^2)   <- as written in N7  (pattern 5 of 7 in this row)  fmt 0.0
        values: N=19.65564016
    O  entered values: O=0.75  fmt #,##0.00
    P  =N7*O7   <- as written in P7  (pattern 6 of 7 in this row)  fmt 0.0
        values: P=14.74173012
    Q  =P7/SUM(P$5:P$9)   <- as written in Q7  (pattern 7 of 7 in this row)  fmt 0%
        values: Q=0.2860315298
[8] A="Null 2018" | B="Chlorination" | C="no"
    E:F,H:I  entered values: E=1895, F=73, H=888, I=30
    G,J  =E8-F8   <- as written in G8  (pattern 1 of 7 in this row)
        values: G=1822, J=858
    K  =(I8/H8)/(F8/E8)   <- as written in K8  (pattern 2 of 7 in this row)  fmt 0.00
        values: K=0.8769900037
    L  =LN(K8)   <- as written in L8  (pattern 3 of 7 in this row)  fmt 0.00
        values: L=-0.131259685
    M  =SQRT((1/F8)+(1/I8)-(1/E8)-(1/H8))   <- as written in M8  (pattern 4 of 7 in this row)  fmt 0.00
        values: M=0.2130214376
    N  =1/(M8^2)   <- as written in N8  (pattern 5 of 7 in this row)  fmt 0.0
        values: N=22.03704597
    O  entered values: O=1  fmt #,##0.00
    P  =N8*O8   <- as written in P8  (pattern 6 of 7 in this row)  fmt 0.0
        values: P=22.03704597
    Q  =P8/SUM(P$5:P$9)   <- as written in Q8  (pattern 7 of 7 in this row)  fmt 0%
        values: Q=0.4275814251
[9] A="Humphrey 2019" | B="Chlorination" | C="yes" | D="Handwashing, infant play space and education to prevent geophagia, education on hygienic prep of complementary food, education on safe disposal of feces" [note]
    E:F,H:I  entered values: E=959, F=50, H=995, I=49
    G,J  =E9-F9   <- as written in G9  (pattern 1 of 7 in this row)
        values: G=909, J=946
    K  =(I9/H9)/(F9/E9)   <- as written in K9  (pattern 2 of 7 in this row)  fmt 0.00
        values: K=0.9445427136
    L  =LN(K9)   <- as written in L9  (pattern 3 of 7 in this row)  fmt 0.00
        values: L=-0.05705436959
    M  =SQRT((1/F9)+(1/I9)-(1/E9)-(1/H9))   <- as written in M9  (pattern 4 of 7 in this row)  fmt 0.00
        values: M=0.1958580743
    N  =1/(M9^2)   <- as written in N9  (pattern 5 of 7 in this row)  fmt 0.0
        values: N=26.06855987
    O  entered values: O=0.5  fmt #,##0.00
    P  =N9*O9   <- as written in P9  (pattern 6 of 7 in this row)  fmt 0.0
        values: P=13.03427993
    Q  =P9/SUM(P$5:P$9)   <- as written in Q9  (pattern 7 of 7 in this row)  fmt 0%
        values: Q=0.2529021356
[11] A="Pooled ln(RR)"
    B  =AVERAGE.WEIGHTED(L5:L9,Q5:Q9)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.00
        values: B=-0.1225006851
[12] A="Pooled relative risk"
    B  =EXP(B11)   <- as written in B12  fmt 0.00
        values: B=0.8847052989
[13] A="SE of ln(RR)"
    B  =SQRT((M5*$Q5)^2+(M6*$Q6)^2+(M7*$Q7)^2+(M8*$Q8)^2+(M9*$Q9)^2)   <- as written in B13  fmt 0.00
        values: B=0.1245474499
[14] A="95% CI lower bound"
    B  =exp(B11-1.96*B13)   <- as written in B14  fmt 0.00
        values: B=0.6930773383
[15] A="95% CI upper bound"
    B  =exp(B11+1.96*B13)   <- as written in B15  fmt 0.00
        values: B=1.1293162
```
