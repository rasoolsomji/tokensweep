# Health effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Phys"
[2] A="I used three approaches; I took the estimate of the buden of IPV per woman effected according to IHME, a landmark study from 2022, and my own derivation."
[3] A="I have take the average of the three"
[5] A="Health burden of a year affected by IPV"
    B  =B12   <- as written in B5  fmt 0.00
        values: B=0.8638317414
[7] A="Method" | B="DALY burden/women affected" | C="Akhil's weights" | D="Sam's weights" | E="Avg weights"
[8] A="Method 1- IHME"
    B  =B24   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.04464285714
    C  entered values: C=0.4  fmt 0%
    D  entered values: D=0.2222222222  fmt 0.00%
    E  =AVERAGE(C8:D8)   <- as written in E8  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.3111111111
[9] A="Method 2- Ferrari et al 2022"
    B  =B32   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.6
    C  entered values: C=0.2  fmt 0%
    D  entered values: D=0.1111111111  fmt 0.00%
    E  =AVERAGE(C9:D9)   <- as written in E9  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1555555556
[10] A="Method 3- Self-derivation"
    B  =F49   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.126976182
    C  entered values: C=0.4  fmt 0%
    D  entered values: D=0.6666666667  fmt 0.00%
    E  =AVERAGE(C10:D10)   <- as written in E10  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.5333333333
[12] A="Average"
    B  =AVERAGE.WEIGHTED(B8:B10,E8:E10)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt 0.00
        values: B=0.8638317414
[15] A="Method 1- IHME"
[16] A="What does data source include" | B="Looks at the relative risk of depression + anxiety, interpersonal violence and HIV/AIDS. No other health effects included due to lack of strong causal data."
[17] A="Limitation of data source" | B="Very limited conditions that are included, due to IHME having quite a high burden of causal relationship required for RR to be calculated."
[18] A="My calculation approach" | B="Take the data for yearly prevalence and total DALY burden to calculate DALY burden/person"
[20] A="Calculation"
[21] A="Yearly prevalence ( per 100 000)" | C="Global SDG" [note]
    B  entered values: B=8500  fmt 0.00
[22] A="Total number affected yearly" | C="World Bank"
    B  =B21*0.64*3500000000/100000   <- as written in B22  fmt #,##0.00
        values: B=190400000
[23] A="Total global DALY burden" | C="IHME Data source" | E="← I don’t get why this is not 85million. the DALY figure should include deaths"
    B  entered values: B=8500000  fmt #,##0.00
[24] A="DALY burden/person" | E="↑ changed from "8500000+86500*30 = 11,095,000" to 8,500,000. Note the effect of this change on the final result was very minimal as this is effectively a zero weighting of the final result either way"
    B  =B23/B22   <- as written in B24  fmt 0.00
        values: B=0.04464285714
[27] A="Method 2- Ferrari et al 2022" | B="Ferrari et al 2022, supplementary material" | E="§§"
[28] A="What does data source include" | B="Uses IHME data and several other sources, tries to include some more health impact of VAWG in its estimate for the CEA it conducts"
[29] A="Limitation of data source" | B="Slightly difficult to follow the exact methodology the used, which is in the supplementary material of their paper"
[30] A="My calculation approach" | B="Take the estimate they use for DALY burden/person"
[32] A="DALY burden/person"
    B  entered values: B=1.6  fmt 0.00
[34] A="Method 3- Self derivation"
[36] B="Baseline Rate" | C="Relative risk" | D="Risk attributable to VAWG" | E="DALY Burden per person affected" | F="Burden attributable to VAWG" | G="Sources"
[37] A="Major depression" | G="IHME meta analysis"
    B  entered values: B=0.05  fmt #,##0.00
    C  entered values: C=1.54
    D  =(C37-1)*B37   <- as written in D37  (pattern 1 of 3 in this row)
        values: D=0.027
    E  =23/115*15   <- as written in E37  (pattern 2 of 3 in this row)
        values: E=3
    F  =D37*E37   <- as written in F37  (pattern 3 of 3 in this row)
        values: F=0.081
[38] A="PTSD"
    B  entered values: B=0.035  fmt #,##0.00
    C,E  entered values: C=2.1, E=2.5
    D  =(C38-1)*B38   <- as written in D38  (pattern 1 of 2 in this row)
        values: D=0.0385
    F  =D38*E38   <- as written in F38  (pattern 2 of 2 in this row)
        values: F=0.09625
[39] A="drug abuse disorder"
    B  entered values: B=0.05  fmt #,##0.00
    C,E  entered values: C=1.9, E=6
    D  =(C39-1)*B39   <- as written in D39  (pattern 1 of 2 in this row)
        values: D=0.045
    F  =D39*E39   <- as written in F39  (pattern 2 of 2 in this row)
        values: F=0.27
[40] A="alcohol abuse disorder"
    B  entered values: B=0.02  fmt #,##0.00
    C  entered values: C=1.9
    D  =(C40-1)*B40   <- as written in D40  (pattern 1 of 3 in this row)
        values: D=0.018
    E  =0.13*5   <- as written in E40  (pattern 2 of 3 in this row)
        values: E=0.65
    F  =D40*E40   <- as written in F40  (pattern 3 of 3 in this row)
        values: F=0.0117
[41] A="Anxiety- mild" | G="IHME meta analysis"
    B  entered values: B=0.17  fmt #,##0.00
    C  entered values: C=1.54
    D  =(C41-1)*B41   <- as written in D41  (pattern 1 of 3 in this row)
        values: D=0.0918
    E  =17.7/188*5   <- as written in E41  (pattern 2 of 3 in this row)
        values: E=0.4707446809
    F  =D41*E41   <- as written in F41  (pattern 3 of 3 in this row)
        values: F=0.0432143617
[42] A="Interpersonal violence (i.e. physical effects)" | G="IHME meta analysis"
    B  =4444.8/100000   <- as written in B42  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.044448
    C  entered values: C=8
    D  =(C42-1)*B42   <- as written in D42  (pattern 2 of 4 in this row)
        values: D=0.311136
    E  =5.93/178*18   <- as written in E42  (pattern 3 of 4 in this row)
        values: E=0.5996629213
    F  =D42*E42   <- as written in F42  (pattern 4 of 4 in this row)
        values: F=0.1865767227
[43] A="Abortion" | G="Goemans et al 2021"
    B  =9/100000   <- as written in B43  (pattern 1 of 4 in this row)  fmt #,##0.0000
        values: B=9e-05
    C  entered values: C=2.9
    D  =(C43-1)*B43   <- as written in D43  (pattern 2 of 4 in this row)
        values: D=0.000171
    E  =1.13/0.349   <- as written in E43  (pattern 3 of 4 in this row)
        values: E=3.23782235
    F  =D43*E43   <- as written in F43  (pattern 4 of 4 in this row)
        values: F=0.0005536676218
[44] A="Unwanted pregnancy and resultant complications" | G="DHS, Silverman and Raj (2014)"
    B  entered values: B=0.064  fmt #,##0.0000
    C,E  entered values: C=2.9, E=2.6
    D  =(C44-1)*B44   <- as written in D44  (pattern 1 of 2 in this row)
        values: D=0.1216
    F  =D44*E44   <- as written in F44  (pattern 2 of 2 in this row)
        values: F=0.31616
[45] A="HIV" | G="IHME meta analysis"
    B  =497.9/100000   <- as written in B45  (pattern 1 of 4 in this row)  fmt #,##0.0000
        values: B=0.004979
    C  entered values: C=1.6
    D  =(C45-1)*B45   <- as written in D45  (pattern 2 of 4 in this row)
        values: D=0.0029874
    E  =24.3/20.1*7   <- as written in E45  (pattern 3 of 4 in this row)
        values: E=8.462686567
    F  =D45*E45   <- as written in F45  (pattern 4 of 4 in this row)
        values: F=0.02528142985
[46] A="Suicide" | G="Rosenberg et al 2021"
    B  =800000/7000000000   <- as written in B46  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.0001142857143
    C,E  entered values: C=2.82, E=30
    D  =(C46-1)*B46   <- as written in D46  (pattern 2 of 3 in this row)
        values: D=0.000208
    F  =D46*E46   <- as written in F46  (pattern 3 of 3 in this row)
        values: F=0.00624
[47] A="Chronic pain conditions"
    B  entered values: B=0.1  fmt #,##0.00
    C,E  entered values: C=1.3, E=3
    D  =(C47-1)*B47   <- as written in D47  (pattern 1 of 2 in this row)
        values: D=0.03
    F  =D47*E47   <- as written in F47  (pattern 2 of 2 in this row)
        values: F=0.09
[49] D="Total"
    F  =SUM(F37:F47)   <- as written in F49
        values: F=1.126976182
```
