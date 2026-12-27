# AMF PDMs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Net usage"
[3] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Togo" | I="Uganda" | J="Zambia"
[4] B="Reported net usage rate from PDMs 12 months or less since distribution (DES)" [note]
    C  =AVERAGE(FILTER('AMF monitoring data (copied fro'!V$3:V$66,'AMF monitoring data (copied fro'!$D$3:$D$66<=12))   <- Google-only formula recovered from the export wrapper, as in C4; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.7985638773
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$V$3:$V$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3,'AMF monitoring data (copied fro'!$D$3:$D$66<=12))   <- Google-only formula recovered from the export wrapper, as in D4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7946942395, E=0.8378619341, F=0.8164806353, G=0.6930459737, H=0.6871808279, I=0.7873502603, J=0.809882157
[5] B="Adjustment for self-report bias" [note] | D:J="-"
    C  ='Self-report adjustment'!G7-1   <- as written in C5  fmt 0%
        values: C=0.03202676551
[6] B="Adjustment for non-response" [note] | D:J="-"
    C  entered values: C=-0.02  fmt 0%
[7] B="Adjustment for attrition during the 1st year following a distribution" | D:J="-"
    C  entered values: C=-0.1  fmt 0%
[8] B="Adjusted net usage rate"
    C:J  =C4*(1/(1+$C5))*(1/(1+$C6))*(1/(1+$C7))   <- as written in C8  fmt 0%
        values: C=0.8773040115, D=0.8730528191, E=0.9204769422, F=0.8969874008, G=0.7613818133, H=0.7549383514, I=0.8649847076, J=0.8897382983
[10] B="People per net"
[11] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Togo" | I="Uganda" | J="Zambia"
[12] B="Average number of people sleeping under a used net (AMF spreadsheet)"
    C  =AVERAGE('AMF monitoring data (AMF spread'!J6:J22,'AMF monitoring data (AMF spread'!J25:J38,'AMF monitoring data (AMF spread'!J41:J61,'AMF monitoring data (AMF spread'!J64:J69,'AMF monitoring data (AMF spread'!J72:J75,'AMF monitoring data (AMF spread'!J78:J80,'AMF monitoring data (AMF spread'!J83:J85,'AMF monitoring data (AMF spread'!J88:J95)   <- as written in C12  (pattern 1 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: C=2.060057122
    D  =AVERAGE('AMF monitoring data (AMF spread'!J6:J22)   <- as written in D12  (pattern 2 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: D=2.288447361
    E  =AVERAGE('AMF monitoring data (AMF spread'!J25:J38)   <- as written in E12  (pattern 3 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: E=1.858390825
    F  =AVERAGE('AMF monitoring data (AMF spread'!J83:J85)   <- as written in F12  (pattern 4 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: F=2.11802921
    G  =AVERAGE('AMF monitoring data (AMF spread'!J41:J61)   <- as written in G12  (pattern 5 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: G=2.116384354
    H  =AVERAGE('AMF monitoring data (AMF spread'!J72:J75)   <- as written in H12  (pattern 6 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: H=1.831519587
    I  =AVERAGE('AMF monitoring data (AMF spread'!J88:J95)   <- as written in I12  (pattern 7 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: I=1.877710467
    J  =AVERAGE('AMF monitoring data (AMF spread'!J78:J80)   <- as written in J12  (pattern 8 of 8 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: J=2.172669278
[13] B="Adjustment for social desirability bias (rounded to nearest %)"
    C  =ROUND(C28,2)   <- as written in C13  fmt 0%
        values: C=-0.06
[14] B="Adjusted average number of people sleeping under a used net"
    C:J  =C12*(1+$C13)   <- as written in C14  fmt #,##0.00
        values: C=1.936453694, D=2.151140519, E=1.746887375, F=1.990947458, G=1.989401293, H=1.721628412, I=1.765047839, J=2.042309122
[16] B="Age distribution of net use"
[17] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Togo" | I="Uganda" | J="Zambia"
[18] B="Implied adjustment for net usage among children under age 5"
    C  =AVERAGE('AMF monitoring data (copied fro'!AG3:AG66)   <- as written in C18  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3425145537
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AG3:$AG66,'AMF monitoring data (copied fro'!$B3:$B66=D17))   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.3688290875, E=0.4364370654, F=0.5125079019, G=0.2443323035, H=0.1977593161, I=0.2753823529, J=0.2101744674
[20] B="Metrics for sense checks" | P="Implied bias categories" | S="Confidence categories"
[21] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Togo" | I="Uganda" | J="Zambia" | K="Implied bias rating" | L="Confidence rating" | M="Implied bias" | N="Weight" | P="Amount of bias" | Q="Self-report adjustment" [note] | S="Confidence level" | T="Weight discount"
[22] B="Number of people per household (DES)" | K="Low" [note] | L="High" [note] | P="Very low" | S="High"
    C  =AVERAGE('AMF monitoring data (copied fro'!$R$3:R$66)   <- as written in C22  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=5.263237766
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$R$3:$R$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=5.815181785, E=4.77195893, F=7.678745947, G=4.418726919, H=4.450460022, I=5.115929992, J=5.442909824
    M  =INDEX(Q$22:Q$26,MATCH(K22,P$22:P$26,0))   <- as written in M22  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.06
    N  =1+INDEX(T$22:T$26,MATCH(L22,S$22:S$26,0))   <- as written in N22  (pattern 4 of 4 in this row)  fmt 0%
        values: N=1
    Q  entered values: Q=-0.03  fmt 0.0%
    T  entered values: T=0  fmt 0%
    O,R  EMPTY (no value, no formula)
[23] B="Proportion of people sleeping under nets under age 5 (DES)" | K="Very low" [note] | L="Medium" [note] | P="Low" | S="Medium"
    C  =AVERAGE('AMF monitoring data (copied fro'!$AC$3:AC$66)   <- as written in C23  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.1970708144
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AC$3:$AC$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2128529231, E=0.1808474265, F=0.2563700894, G=0.1744553889, H=0.1685247358, I=0.2198759176, J=0.1870929727
    M  =INDEX(Q$22:Q$26,MATCH(K23,P$22:P$26,0))   <- as written in M23  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.03
    N  =1+INDEX(T$22:T$26,MATCH(L23,S$22:S$26,0))   <- as written in N23  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.75
    Q  entered values: Q=-0.06  fmt 0.0%
    T  entered values: T=-0.25  fmt 0%
    O,R  EMPTY (no value, no formula)
[24] B="Proportion of people sleeping under nets age 5-14 (DES)" | K:L="Medium" [note] | P="Medium" | S="Low"
    C  =AVERAGE('AMF monitoring data (copied fro'!$AE$3:AE$66)   <- as written in C24  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.2526977224
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AE$3:$AE$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2411554456, E=0.2551394643, F=0.2336208023, G=0.2660895911, H=0.2711776611, I=0.2594358368, J=0.235714661
    M  =INDEX(Q$22:Q$26,MATCH(K24,P$22:P$26,0))   <- as written in M24  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.09
    N  =1+INDEX(T$22:T$26,MATCH(L24,S$22:S$26,0))   <- as written in N24  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.75
    Q  entered values: Q=-0.09  fmt 0.0%
    T  entered values: T=-0.5  fmt 0%
    O,R  EMPTY (no value, no formula)
[25] B="People per sleeping space (DES)" | K="Low" [note] | L="High" [note] | P="High" | S="Very low"
    C  =AVERAGE('AMF monitoring data (copied fro'!$S$3:S$66)   <- as written in C25  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=1.951309809
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$S$3:$S$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D25; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=2.193228079, E=1.803417854, F=1.982123258, G=1.909640957, H=1.767007665, I=1.86524438, J=1.992230932
    M  =INDEX(Q$22:Q$26,MATCH(K25,P$22:P$26,0))   <- as written in M25  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.06
    N  =1+INDEX(T$22:T$26,MATCH(L25,S$22:S$26,0))   <- as written in N25  (pattern 4 of 4 in this row)  fmt 0%
        values: N=1
    Q  entered values: Q=-0.12  fmt 0.0%
    T  entered values: T=-0.75  fmt 0%
    O,R  EMPTY (no value, no formula)
[26] B="Number of people per AMF net received (DES adjusted for self-report bias)" | K="Very low" [note] | L="Medium" [note] | P="Very high" | S="Almost none"
    C  =AVERAGE('AMF monitoring data (copied fro'!$U$3:U$66)   <- as written in C26  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=63.54931252
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$U$3:$U$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=68.09002726, E=63.68375505, F=64.78207319, G=58.86873069, H=54.13161421, I=57.32308663, J=85.7946626
    M  =INDEX(Q$22:Q$26,MATCH(K26,P$22:P$26,0))   <- as written in M26  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.03
    N  =1+INDEX(T$22:T$26,MATCH(L26,S$22:S$26,0))   <- as written in N26  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.75
    Q  entered values: Q=-0.15  fmt 0.0%
    T  entered values: T=-1  fmt 0%
    O,R  EMPTY (no value, no formula)
[27] B="Average number of people sleeping under a used AMF net (inferred from DES)" | K="Medium" [note] | L="Very low" [note]
    C  =AVERAGE('AMF monitoring data (copied fro'!$AB$3:AB$66)   <- as written in C27  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: C=1.948481299
    D:J  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AB$3:$AB$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: D=2.119751919, E=1.817351565, F=2.14127696, G=2.052625315, H=1.689414638, I=1.833964655, J=2.201811381
    M  =INDEX(Q$22:Q$26,MATCH(K27,P$22:P$26,0))   <- as written in M27  (pattern 3 of 4 in this row)  fmt 0.0%
        values: M=-0.09
    N  =1+INDEX(T$22:T$26,MATCH(L27,S$22:S$26,0))   <- as written in N27  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.25
[28] B="Overall suggested self-report adjustment"
    C  =AVERAGE.WEIGHTED(M22:M28,N22:N28)   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt 0%
        values: C=-0.05666666667
```
