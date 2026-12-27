# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="High coverage districts" | H="Low coverage districts"
[2] D="unit" | E="type" | F="Overall" | G="ZM" | H="ZM + mCCTs"
[3] A="Simple CEA"
[5] B="Population"
[6] C="Full cohort of those eligible for the program" | D="number" | E="input"
    F  ='CEA Main'!B4   <- as written in F6  fmt #,##0
        values: F=1000
[7] C="Percent of cohort in each group" | D="%" | E="calc"
    G:H  ='CEA Main'!B5   <- as written in G7  fmt 0%
        values: G=0.5216718776, H=0.4783281224
[8] C="Cohort in each group" | D="number" | E="calc"
    G  =G7*F6   <- as written in G8  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=521.6718776
    H  =H7*F6   <- as written in H8  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=478.3281224
[9] B="Cost"
[10] C="Cost per child reached for org" | D="$" | E="input"
    G:H  ='CEA Main'!B50   <- as written in G10  fmt "$"#,##0.00
        values: G=2.824339887, H=11.16482418
[11] C="Cost per cohort for org" | D="$" | E="calc"
    F  =SUM(G11:H11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=6813.828081
    G:H  =G10*G8   <- as written in G11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=1473.378692, H=5340.449389
[12] B="Under-five mortality benefits"
[13] C="Total increase in vaccination rates due to SMS reminders, weighted by vaccines' contribution to deaths (percentage points)" | D="%" | E="input" | F="-"
    G  ='CEA Main'!B26   <- as written in G13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: G=0.03109990004
    H  ='CEA Main'!C24   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: H=0.03945898105
[14] C="Total increase in vaccination rates due to mCCTs, weighted by vaccines' contribution to deaths (percentage points)" | D="%" | E="input" | F="-"
    G  ='CEA Main'!B27   <- as written in G14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: G=
    H  ='CEA Main'!C25   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: H=0.09702022412
[15] C="Number of additional children vaccinated as a result of the program" | D="%" | E="calc"
    F  =SUM(G15:H15)   <- as written in F15  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=81.5057852
    G  =G13*G8   <- as written in G15  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=16.22394324
    H  =(H13+H14)*H8   <- as written in H15  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=65.28184196
[16] C="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | D="%" | E="input"
    G:H  ='CEA Main'!B21   <- as written in G16  fmt 0.0%
        values: G=0.01632017787, H=0.02398212074
[17] C="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | D="%" | E="input"
    G:H  ='CEA Main'!B13   <- as written in G17  fmt 0%
        values: G=0.669616753, H=0.669616753
[18] C="Number of deaths averted before age five" | D="#" | E="calc"
    F  =SUM(G18:H18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=1.225649534
    G:H  =G15*G16*G17   <- as written in G18  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=0.1772995432, H=1.04834999
[19] B="Initial cost-effectiveness estimate"
[20] C="Cost per under-five death averted" | D="$" | E="calc"
    G:H  =G10*G8/G18   <- as written in G20  fmt "$"#,##0
        values: G=8310.109915, H=5094.147411
[21] C="Moral value of averting the death of a person under age five" | D="UoV" | E="input"
    F  ='Moral weights'!B2   <- as written in F21  (pattern 1 of 3 in this row)  fmt 0
        values: F=116
    G  =F21   <- as written in G21  (pattern 2 of 3 in this row)  fmt 0
        values: G=116
    H  =F21   <- as written in H21  (pattern 3 of 3 in this row)  fmt 0
        values: H=116
[22] C="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | D="xcash" | E="calc"
    F  =(G22*G11+H22*H11)/F11   <- as written in F22  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=6.228569499
    G:H  =(G18*$F21)/G11/'CEA Main'!B63   <- as written in G22  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=4.166836062, H=6.797381952
[23] B="Adjustments for other benefits (as a % of under 5 deaths)"
[24] C="Adjustment to account for mortalities averted after age 5" | D="%" | E="input"
    G:H  ='CEA Main'!B34/'CEA Main'!B31   <- as written in G24  fmt 0%
        values: G=0.2237168096, H=0.2237168096
[25] C="Adjustment to account for developmental benefits (long-term income increases)" | D="%" | E="input"
    G:H  ='CEA Main'!B36/'CEA Main'!B31   <- as written in G25  fmt 0%
        values: G=0.2651394585, H=0.2651394585
[26] C="Adjustment to account for consumption benefits" | D="%" | E="input"
    G:H  ='CEA Main'!B38/'CEA Main'!B31   <- as written in G26  fmt 0%
        values: G=0, H=0.04223823367
[27] B="Percentage of program impact coming from different benefits"
[28] C="Mortalities averted before age five" | D="%" | E="input"
    G:H  =1-SUM(G29:G31)   <- as written in G28  fmt 0%
        values: G=0.6716565067, H=0.6531275495
[29] C="Mortalities averted after age five" | D="%" | E="input"
    G:H  =(G24)/(1+G24+G25+G26)   <- as written in G29  fmt 0%
        values: G=0.1502608508, H=0.1461156116
[30] C="Developmental benefits (long-term income increases)" | D="%" | E="input"
    G:H  =G25/(1+G24+G25+G26)   <- as written in G30  fmt 0%
        values: G=0.1780826425, H=0.1731698848
[31] C="Consumption benefits" | D="%" | E="input"
    G:H  =G26/(1+G24+G25+G26)   <- as written in G31  fmt 0%
        values: G=0, H=0.02758695406
[32] B="Additional adjustments"
[33] C="Adjustment for additional program benefits and downsides" | D="%" | E="input"
    F  ='CEA Main'!B42   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.223
    G  =F33   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.223
    H  =F33   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.223
[34] C="Adjustment for grantee-level factors" | D="%" | E="input"
    F  ='CEA Main'!B43   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.07
    G  =F34   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.07
    H  =F34   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.07
[35] C="Adjustment for leverage" | D="%" | E="input"
    G:H  =LeverageFunging!B115/LeverageFunging!B111   <- as written in G35  fmt 0%
        values: G=-0.120371285, H=-0.05594824187
[36] C="Adjustment for funging" | D="%" | E="input"
    G:H  =SUM(LeverageFunging!B112:B113)/LeverageFunging!B111   <- as written in G36  fmt 0%
        values: G=-0.1178274253, H=-0.07072493664
[37] B="Final cost-effectiveness estimate"
[38] C="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | D="xcash" | E="calc"
    F  =((G38*G11)+(H11*H38))/F11   <- as written in F38  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=9.264793619
    G:H  =G22/G28*(1+$F33)*(1+$F34)*(1+SUM(G35:G36))   <- as written in G38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=5.375393934, H=10.33784163
[39] C="Final cost per under 5 life saved" | D="$" | E="calc"
    G:H  =G11/(G18*(1+G24)*(1+G33)*(1+G34)*(1+SUM(G35:G36)))   <- as written in G39  fmt "$"#,##0
        values: G=7837.449097, H=4190.871825
[40] C="Difference compared to final estimates from main CEA"
[42] F="Best Guess for 25th / 75th percentiles for key inputs" [note] | N="Implied overall CE from 25/75th" [note]
[43] F="25th" | G="Best Guess" | H="75th" | J="25th" | K="Best Guess" | L="75th" | N="25th" | O="Best Guess" | P="75th" | R="25th" | S="Best Guess" | T="75th"
[44] F:H="High coverage districts" | J:L="Low coverage districts" | N:P="High coverage districts" | R:T="Low coverage districts"
[45] D="unit" | E="type" | F:H="ZM only" | J:L="ZM + mCCTs" | N:P="ZM only" | R:T="ZM + mCCTs"
[46] B="Cost"
[47] C="Cost per child reached for org" | D="$" | E="input"
    F,H,J,L  entered values: F=3.8, H=1.8, J=14, L=8  fmt "$"#,##0.00
    G  =G10   <- as written in G47  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: G=2.824339887
    K  =H10   <- as written in K47  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: K=11.16482418
    N,P,R,T  entered values: N=8.546971621, P=9.967325138, R=7.659515101, T=11.80716687  fmt #,##0.0
    O,S  =$F$38   <- as written in O47  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=9.264793619, S=9.264793619
    I,M,Q  EMPTY (no value, no formula)
[48] B="Under-five mortality benefits"
[49] C="Total increase in vaccination rates due to SMS reminders, weighted by vaccines' contribution to deaths (percentage points)" | D="%" | E="input"
    F,H,J,L  entered values: F=0.015, H=0.045, J=0.02, L=0.06  fmt 0.0%
    G  =G13   <- as written in G49  (pattern 1 of 3 in this row)  fmt 0.0%
        values: G=0.03109990004
    K  =H13   <- as written in K49  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.03945898105
    N,P,R,T  entered values: N=8.586925018, P=9.702315925, R=8.037837871, T=10.39700878  fmt #,##0.0
    O,S  =$F$38   <- as written in O49  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=9.264793619, S=9.264793619
    I,M,Q  EMPTY (no value, no formula)
[50] C="Total increase in vaccination rates due to mCCTs, weighted by vaccines' contribution to deaths (percentage points)" | D="%" | E="input"
    J,L  entered values: J=0.07, L=0.12  fmt 0.0%
    K  =H14   <- as written in K50  (pattern 1 of 2 in this row)  fmt 0.0%
        values: K=0.09702022412
    O,S  =$F$38   <- as written in O50  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: O=9.264793619, S=9.264793619
    R  entered values: R=7.649142616  fmt 0.0
    T  entered values: T=10.56105959  fmt #,##0.0
    M:N,P:Q  EMPTY (no value, no formula)
[51] C="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | D="%" | E="input"
    F,H,J,L  entered values: F=0.006, H=0.026, J=0.012, L=0.036  fmt 0.0%
    G  =G16   <- as written in G51  (pattern 1 of 3 in this row)  fmt 0.0%
        values: G=0.01632017787
    K  =H16   <- as written in K51  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.02398212074
    N,P,R,T  entered values: N=8.454329658, P=9.871329971, R=5.173892633, T=13.20910818  fmt #,##0.0
    O,S  =$F$38   <- as written in O51  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=9.264793619, S=9.264793619
    I,M,Q  EMPTY (no value, no formula)
[52] C="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | D="%" | E="input"
    F,H  entered values: F=0.55, H=0.79  fmt 0%
    G  =G17   <- as written in G52  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.669616753
    J,L  =F52   <- as written in J52  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.55, L=0.79
    K  =H17   <- as written in K52  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.669616753
    N,P,R,T  entered values: N=8.978961883, P=9.393390531, R=7.751215825, T=10.62900388  fmt #,##0.0
    O,S  =$F$38   <- as written in O52  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: O=9.264793619, S=9.264793619
    I,M,Q  EMPTY (no value, no formula)
```
