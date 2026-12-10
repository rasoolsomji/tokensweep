# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Net usage"
[3] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Papua New Guinea" | I="Togo" | J="Uganda" | K="Zambia"
[4] B="Reported net usage rate (DES)" [note]
    C  =AVERAGE('AMF monitoring data (copied fro'!V$3:V$66)   <- as written in C4  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.6933531067
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$V$3:$V$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.6979387427, E=0.803720131, F=0.693389788, G=0.4871422957, H=0.6293223051, I=0.7609149763, J=0.7548041654, K=0.5747616126
[5] B="Adjustment for self-report bias" [note] | D:K="-"
    C  ='Self-report adjustment'!G7   <- as written in C5  fmt 0%
        values: C=1.032026766
[6] B="Adjustment for non-response" [note] | D:K="-"
    C  entered values: C=0.98  fmt 0%
[7] B="Adjusted net usage rate"
    C:K  =C4*(1/$C5)*(1/$C6)   <- as written in C7  fmt 0%
        values: C=0.6855473072, D=0.6900813179, E=0.7946718147, F=0.6855835756, G=0.4816580266, H=0.6222373672, I=0.7523485623, J=0.7463065472, K=0.5682909214
[9] B="People per net"
[10] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Papua New Guinea" | I="Togo" | J="Uganda" | K="Zambia"
[11] B="Average number of people sleeping under a used net (AMF spreadsheet)"
    C  =AVERAGE('AMF monitoring data (AMF spread'!J6:J22,'AMF monitoring data (AMF spread'!J25:J38,'AMF monitoring data (AMF spread'!J41:J61,'AMF monitoring data (AMF spread'!J64:J69,'AMF monitoring data (AMF spread'!J72:J75,'AMF monitoring data (AMF spread'!J78:J80,'AMF monitoring data (AMF spread'!J83:J85,'AMF monitoring data (AMF spread'!J88:J95)   <- as written in C11  (pattern 1 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: C=2.060057122
    D  =AVERAGE('AMF monitoring data (AMF spread'!J6:J22)   <- as written in D11  (pattern 2 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: D=2.288447361
    E  =AVERAGE('AMF monitoring data (AMF spread'!J25:J38)   <- as written in E11  (pattern 3 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: E=1.858390825
    F  =AVERAGE('AMF monitoring data (AMF spread'!J83:J85)   <- as written in F11  (pattern 4 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: F=2.11802921
    G  =AVERAGE('AMF monitoring data (AMF spread'!J41:J61)   <- as written in G11  (pattern 5 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: G=2.116384354
    H  =AVERAGE('AMF monitoring data (AMF spread'!J64:J69)   <- as written in H11  (pattern 6 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: H=1.99655593
    I  =AVERAGE('AMF monitoring data (AMF spread'!J72:J75)   <- as written in I11  (pattern 7 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: I=1.831519587
    J  =AVERAGE('AMF monitoring data (AMF spread'!J88:J95)   <- as written in J11  (pattern 8 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: J=1.877710467
    K  =AVERAGE('AMF monitoring data (AMF spread'!J78:J80)   <- as written in K11  (pattern 9 of 9 in this row)  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??.0_-;_-@
        values: K=2.172669278
[12] B="Adjustment for social desirability bias (rounded to nearest %)"
    C  =ROUND(C29,2)   <- as written in C12  fmt 0%
        values: C=-0.06
[13] B="Adjusted average number of people sleeping under a used net"
    C:K  =C11*(1+$C12)   <- as written in C13  fmt #,##0.00
        values: C=1.936453694, D=2.151140519, E=1.746887375, F=1.990947458, G=1.989401293, H=1.876762574, I=1.721628412, J=1.765047839, K=2.042309122
[15] B="Age distribution of net use"
[16] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Papua New Guinea" | I="Togo" | J="Uganda" | K="Zambia"
[17] B="Proportion of people sleeping under nets that are under age five in CEA (IHME pop estimates)" | C="-" | E="-" | G:H="-" | K="-"
    D,F,I:J  entered values: D=0.1554625, F=0.1695301, I=0.1407374, J=0.1724251  fmt 0%
[18] B="Proportion of people sleeping under nets that are under age five implied by DES data"
    C  =AVERAGE('AMF monitoring data (copied fro'!AC$3:AC$66)   <- as written in C18  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.1970708144
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AC$3:$AC$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D16))   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2128529231, E=0.1808474265, F=0.2563700894, G=0.1744553889, H=0.1816961591, I=0.1685247358, J=0.2198759176, K=0.1870929727
[19] B="Difference between DES data and CEA assumption"
    C:K  =IFERROR((C18-C17)/C17,"-")   <- as written in C19  fmt 0%
        values: C=-, D=0.3691592706, E=-, F=0.5122393567, G=-, H=-, I=0.1974410197, J=0.2751966949, K=-
[21] B="Metrics for sense checks" | Q="Implied bias categories" | T="Confidence categories"
[22] C="Overall" | D="DRC" | E="Ghana" | F="Guinea" | G="Malawi" | H="Papua New Guinea" | I="Togo" | J="Uganda" | K="Zambia" | L="Implied bias rating" | M="Confidence rating" | N="Implied bias" | O="Weight" | Q="Amount of bias" | R="Self-report adjustment" [note] | T="Confidence level" | U="Weight discount"
[23] B="Number of people per household (DES)" | L="Low" [note] | M="High" [note] | Q="Very low" | T="High"
    C  =AVERAGE('AMF monitoring data (copied fro'!$R$3:R$66)   <- as written in C23  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=5.263237766
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$R$3:$R$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=5.815181785, E=4.77195893, F=7.678745947, G=4.418726919, H=5.32040953, I=4.450460022, J=5.115929992, K=5.442909824
    N  =INDEX(R$23:R$27,MATCH(L23,Q$23:Q$27,0))   <- as written in N23  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.06
    O  =1+INDEX(U$23:U$27,MATCH(M23,T$23:T$27,0))   <- as written in O23  (pattern 4 of 4 in this row)  fmt 0%
        values: O=1
    R  entered values: R=-0.03  fmt 0.0%
    U  entered values: U=0  fmt 0%
    P,S  EMPTY (no value, no formula)
[24] B="Proportion of people sleeping under nets under age 5 (DES)" | L="Very low" [note] | M="Medium" [note] | Q="Low" | T="Medium"
    C  =AVERAGE('AMF monitoring data (copied fro'!$AC$3:AC$66)   <- as written in C24  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.1970708144
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AC$3:$AC$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2128529231, E=0.1808474265, F=0.2563700894, G=0.1744553889, H=0.1816961591, I=0.1685247358, J=0.2198759176, K=0.1870929727
    N  =INDEX(R$23:R$27,MATCH(L24,Q$23:Q$27,0))   <- as written in N24  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.03
    O  =1+INDEX(U$23:U$27,MATCH(M24,T$23:T$27,0))   <- as written in O24  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.75
    R  entered values: R=-0.06  fmt 0.0%
    U  entered values: U=-0.25  fmt 0%
    P,S  EMPTY (no value, no formula)
[25] B="Proportion of people sleeping under nets age 5-14 (DES)" | L:M="Medium" [note] | Q="Medium" | T="Low"
    C  =AVERAGE('AMF monitoring data (copied fro'!$AE$3:AE$66)   <- as written in C25  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.2526977224
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AE$3:$AE$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D25; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2411554456, E=0.2551394643, F=0.2336208023, G=0.2660895911, H=0.2604972089, I=0.2711776611, J=0.2594358368, K=0.235714661
    N  =INDEX(R$23:R$27,MATCH(L25,Q$23:Q$27,0))   <- as written in N25  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.09
    O  =1+INDEX(U$23:U$27,MATCH(M25,T$23:T$27,0))   <- as written in O25  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.75
    R  entered values: R=-0.09  fmt 0.0%
    U  entered values: U=-0.5  fmt 0%
    P,S  EMPTY (no value, no formula)
[26] B="People per sleeping space (DES)" | L="Low" [note] | M="High" [note] | Q="High" | T="Very low"
    C  =AVERAGE('AMF monitoring data (copied fro'!$S$3:S$66)   <- as written in C26  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=1.951309809
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$S$3:$S$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=2.193228079, E=1.803417854, F=1.982123258, G=1.909640957, H=1.827949412, I=1.767007665, J=1.86524438, K=1.992230932
    N  =INDEX(R$23:R$27,MATCH(L26,Q$23:Q$27,0))   <- as written in N26  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.06
    O  =1+INDEX(U$23:U$27,MATCH(M26,T$23:T$27,0))   <- as written in O26  (pattern 4 of 4 in this row)  fmt 0%
        values: O=1
    R  entered values: R=-0.12  fmt 0.0%
    U  entered values: U=-0.75  fmt 0%
    P,S  EMPTY (no value, no formula)
[27] B="Number of people per AMF net received (DES adjusted for self-report bias)" | L="Very low" [note] | M="Medium" [note] | Q="Very high" | T="Almost none"
    C  =AVERAGE('AMF monitoring data (copied fro'!$U$3:U$66)   <- as written in C27  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=1.972118358
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$U$3:$U$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0
        values: D=2.113029826, E=1.976290497, F=2.010374475, G=1.826866411, H=1.821484031, I=1.679860031, J=1.778900621, K=2.662455696
    N  =INDEX(R$23:R$27,MATCH(L27,Q$23:Q$27,0))   <- as written in N27  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.03
    O  =1+INDEX(U$23:U$27,MATCH(M27,T$23:T$27,0))   <- as written in O27  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.75
    R  entered values: R=-0.15  fmt 0.0%
    U  entered values: U=-1  fmt 0%
    P,S  EMPTY (no value, no formula)
[28] B="Average number of people sleeping under a used AMF net (inferred from DES)" | L="Medium" [note] | M="Very low" [note]
    C  =AVERAGE('AMF monitoring data (copied fro'!$AB$3:AB$66)   <- as written in C28  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: C=1.948481299
    D:K  =AVERAGE(FILTER('AMF monitoring data (copied fro'!$AB$3:$AB$66,'AMF monitoring data (copied fro'!$B$3:$B$66=D$3))   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: D=2.119751919, E=1.817351565, F=2.14127696, G=2.052625315, H=1.818297642, I=1.689414638, J=1.833964655, K=2.201811381
    N  =INDEX(R$23:R$27,MATCH(L28,Q$23:Q$27,0))   <- as written in N28  (pattern 3 of 4 in this row)  fmt 0.0%
        values: N=-0.09
    O  =1+INDEX(U$23:U$27,MATCH(M28,T$23:T$27,0))   <- as written in O28  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.25
[29] B="Overall suggested self-report adjustment"
    C  =AVERAGE.WEIGHTED(N23:N29,O23:O29)   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  fmt 0.0%
        values: C=-0.05666666667
```
