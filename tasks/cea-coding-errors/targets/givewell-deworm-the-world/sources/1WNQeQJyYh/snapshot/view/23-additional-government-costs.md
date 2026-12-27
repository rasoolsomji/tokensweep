# Additional government costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="From Bihar 2012" | G="From Rajasthan 2012"
[3] A="Unpublished source"
[5] A="Cost Category" | B="Government" | C="DtWI" | D="Total" | E="%" | G="Cost Category" | H="Government" | I="Partners" | J="DtWI" | K="Total" | L="%"
[6] A="Prevalence Survey" | G="Prevalence Survey"
    B:D,I  entered values: B=0, C=0, D=0, I=0
    E,L  entered values: E=0, L=0.02  fmt 0%
    H,J  entered values: H=2835, J=65453  fmt #,##0
    K  entered values: K=68288  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[7] A="Drugs" | G="Drugs"
    B,D,H:J  entered values: B=266300, D=266921, H=442907, I=184834, J=4776  fmt #,##0
    C  entered values: C=621
    E,L  entered values: E=0.04, L=0.2  fmt 0%
    K  entered values: K=632517  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[8] A="Training" | G="Training"
    B:D,H:J  entered values: B=470816, C=4011, D=474827, H=1053066, I=69331, J=31437  fmt #,##0
    E,L  entered values: E=0.08, L=0.37  fmt 0%
    K  entered values: K=1153834  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[9] A="Awareness and Mobilization" | G="Public Awareness and Mobilization"
    B:D,H:J  entered values: B=30471, C=8057, D=38528, H=32830, I=2399, J=1458  fmt #,##0
    E,L  entered values: E=0.01, L=0.01  fmt 0%
    K  entered values: K=36688  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[10] A="Monitoring and Evaluation" | G="Monitoring and Evaluation"
    B,I  entered values: B=0, I=0
    C:D,H,J  entered values: C=18950, D=18950, H=2349, J=12191  fmt #,##0
    E,L  entered values: E=0, L=0  fmt 0%
    K  entered values: K=14540  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[11] A="Deworming Day Support" | G="Deworming Day Support"
    B,D,H  entered values: B=4958150, D=4958150, H=994538  fmt #,##0
    C,I:J  entered values: C=0, I=0, J=0
    E,L  entered values: E=0.84, L=0.32  fmt 0%
    K  entered values: K=994538  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[12] A="Program Management" | G="Program Management"
    B,H:I  entered values: B=0, H=0, I=0
    C:D,J  entered values: C=179857, D=179857, J=204697  fmt #,##0
    E,L  entered values: E=0.03, L=0.07  fmt 0%
    K  entered values: K=204697  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[13] A="Total" | G="Total"
    B:D,H:J  entered values: B=5725737, C=211495, D=5937233, H=2528525, I=256564, J=320012  fmt #,##0
    E,L  entered values: E=1, L=1  fmt 0%
    K  entered values: K=3105102  fmt "$"#,##0
    F  EMPTY (no value, no formula)
[14] A="Cost per child" | G="Cost per child"
    B:D,H:K  entered values: B=0.35, C=0.01, D=0.37, H=0.23, I=0.02, J=0.03, K=0.29  fmt "$"#,##0.00
    E:F  EMPTY (no value, no formula)
[16] A="Exchange Rate USD = INR" | G="Exchange Rate USD = INR"
    C,J  entered values: C=53, J=53
[17] A="Total children treated" | G="Total children treated"
    C,J  entered values: C=16265432, J=10816419  fmt #,##0
[19] A="Imputed costs" | G="Imputed costs"
[20] B="INR" | C="USD" | D="Portion of government costs that are imputed" | E="Cost per treatment, imputed" | H="INR" | I="USD" | J="Portion of government costs that are imputed" | K="Cost per treatment, imputed" | N="Average cost per treatment, imputed, two distributions"
[21] A="Prevalence Survey" | G="Prevalence Survey"
    B  entered values: B=0
    C  =B21*C16   <- as written in C21  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: C=0
    D,J  =iferror(C21/B6,0)   <- as written in D21  (pattern 2 of 6 in this row)  fmt 0%
        values: D=0, J=1.000033277
    E  =C21/C$17   <- as written in E21  (pattern 3 of 6 in this row)  fmt "$"#,##0.00
        values: E=0
    H  entered values: H=150260  fmt #,##0
    I  =H21/J$16   <- as written in I21  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: I=2835.09434
    K  =I21/J$17   <- as written in K21  (pattern 5 of 6 in this row)  fmt "$"#,##0.00
        values: K=0.0002621102548
    N  =average(E21,K21)   <- as written in N21  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: N=0.0001310551274
    F,L:M  EMPTY (no value, no formula)
[22] A="Drugs" | G="Drugs"
    B,H  entered values: B=0, H=0
    C  entered values: C=0  fmt "$"#,##0
    D,J  =iferror(C22/B7,0)   <- as written in D22  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0, J=0
    E  =C22/C$17   <- as written in E22  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0
    I  =H22/J$16   <- as written in I22  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=0
    K  =I22/J$17   <- as written in K22  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0
    N  =average(E22,K22)   <- as written in N22  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0
    F,L:M  EMPTY (no value, no formula)
[23] A="Training" | G="Training"
    B,H  entered values: B=13325900, H=55812500  fmt #,##0
    C  entered values: C=251432  fmt "$"#,##0
    D,J  =iferror(C23/B8,0)   <- as written in D23  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0.5340345273, J=1.000000036
    E  =C23/C$17   <- as written in E23  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0.01545805854
    I  =H23/J$16   <- as written in I23  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=1053066.038
    K  =I23/J$17   <- as written in K23  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0.09735810324
    N  =average(E23,K23)   <- as written in N23  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0.05640808089
    F,L:M  EMPTY (no value, no formula)
[24] A="Awareness and Mobilization" | G="Awareness and Mobilization"
    B,H  entered values: B=0, H=0
    C  entered values: C=0  fmt "$"#,##0
    D,J  =iferror(C24/B9,0)   <- as written in D24  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0, J=0
    E  =C24/C$17   <- as written in E24  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0
    I  =H24/J$16   <- as written in I24  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=0
    K  =I24/J$17   <- as written in K24  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0
    N  =average(E24,K24)   <- as written in N24  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0
    F,L:M  EMPTY (no value, no formula)
[25] A="Monitoring and Evaluation" | G="Monitoring and Evaluation"
    B,H  entered values: B=0, H=0
    C  entered values: C=0  fmt "$"#,##0
    D,J  =iferror(C25/B10,0)   <- as written in D25  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0, J=0
    E  =C25/C$17   <- as written in E25  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0
    I  =H25/J$16   <- as written in I25  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=0
    K  =I25/J$17   <- as written in K25  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0
    N  =average(E25,K25)   <- as written in N25  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0
    F,L:M  EMPTY (no value, no formula)
[26] A="Deworming Day Support" | G="Deworming Day Support"
    B,H  entered values: B=262781952, H=52710540  fmt #,##0
    C  entered values: C=4958150  fmt "$"#,##0
    D,J  =iferror(C26/B11,0)   <- as written in D26  (pattern 1 of 5 in this row)  fmt 0%
        values: D=1, J=1.000000493
    E  =C26/C$17   <- as written in E26  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0.3048274402
    I  =H26/J$16   <- as written in I26  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=994538.4906
    K  =I26/J$17   <- as written in K26  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0.09194711212
    N  =average(E26,K26)   <- as written in N26  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0.1983872762
    F,L:M  EMPTY (no value, no formula)
[27] A="Program Management" | G="Program Management"
    B,H  entered values: B=0, H=0
    C  entered values: C=0  fmt "$"#,##0
    D,J  =iferror(C27/B12,0)   <- as written in D27  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0, J=0
    E  =C27/C$17   <- as written in E27  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=0
    I  =H27/J$16   <- as written in I27  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: I=0
    K  =I27/J$17   <- as written in K27  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: K=0
    N  =average(E27,K27)   <- as written in N27  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: N=0
    F,L:M  EMPTY (no value, no formula)
[29] A="Total"
    E,K,N  =sum(E21:E27)   <- as written in E29  fmt "$"#,##0.00
        values: E=0.3202854987, K=0.1895673256, N=0.2549264122
    F:J,L:M  EMPTY (no value, no formula)
```
