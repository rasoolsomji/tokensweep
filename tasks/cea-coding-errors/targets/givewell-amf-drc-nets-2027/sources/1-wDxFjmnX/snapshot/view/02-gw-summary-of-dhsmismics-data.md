# GW summary of DHSMISMICS data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DHS/MIS data" | K="MICS data"
[3] B="Country" | C="In the nets CEA?" | D="Survey" | E="Number of surveys" | F="Average or most recent survey year" | G="Existing ITNs used last night" | H="Implied number of people sleeping under each used ITN" | I="Implied adjustment for net usage among children under 5" | K="Country" | L="In the nets CEA?" | M="Survey" | N="Number of surveys" | O="Survey year" | P="Existing ITNs used last night" | Q="Implied number of people sleeping under each used ITN" | R="Implied adjustment for net usage among children under 5"
[4] B="Overall average" | C="-" | D="Average" | K="Overall average" | L="-" | M="Average"
    E  =SUM(FILTER(E8:E77,D8:D77="Average"))   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=133
    F  =IF(D4="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B4)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B4)))   <- Google-only formula recovered from the export wrapper, as in F4; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2012.913534
    G  =IF($D4="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B4)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B4,'DHSMIS data'!$D$3:$D$137=$F4))/100   <- Google-only formula recovered from the export wrapper, as in G4; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.708751938
    H  =IFERROR(IF($D4="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B4)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B4,'DHSMIS data'!$D$3:$D$137=$F4)),"-")   <- Google-only formula recovered from the export wrapper, as in H4; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=2.074380826
    I  =IFERROR(IF($D4="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B4)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B4,'DHSMIS data'!$D$3:$D$137=$F4)),"-")   <- Google-only formula recovered from the export wrapper, as in I4; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1694503051
    O  =AVERAGE(O6:O19)   <- as written in O4  (pattern 6 of 9 in this row)  fmt 0.0
        values: O=2018.714286
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K4)/100   <- Google-only formula recovered from the export wrapper, as in P4; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.7342142857
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K4)   <- Google-only formula recovered from the export wrapper, as in Q4; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.573244122
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K4)   <- Google-only formula recovered from the export wrapper, as in R4; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1025082546
    J,N  EMPTY (no value, no formula)
[5] B="Overall average" | C="-" | D="Latest surveys" | K="CEA country average" | L="-" | M="Average"
    E  =COUNTA(FILTER(B8:B77,D8:D77="Latest survey"))   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt 0
        values: E=35
    F:I  =AVERAGE(FILTER(F8:F77,$D8:$D77="Latest survey"))   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt 0.0
        values: F=2017.514286, G=0.6853428571, H=2.003511375, I=0.1346897423
    O  =AVERAGE(FILTER(O6:O19,L6:L19="Yes"))   <- Google-only formula recovered from the export wrapper, as in O5; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt 0.0
        values: O=2017.833333
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K5)/100   <- Google-only formula recovered from the export wrapper, as in P5; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt 0%
        values: P=0.7956666667
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K5)   <- Google-only formula recovered from the export wrapper, as in Q5; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: Q=1.534124405
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K5)   <- Google-only formula recovered from the export wrapper, as in R5; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt 0%
        values: R=0.08937126006
    J,N  EMPTY (no value, no formula)
[6] B="CEA country average" | C="-" | D="Average" | K="Chad" | L="Yes" | M="Only survey"
    E  =SUM(FILTER(E8:E77,D8:D77="Average",C8:C77="Yes"))   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=22
    F  =IF(D6="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B6)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B6)))   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2013.477273
    G  =IF($D6="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B6)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B6,'DHSMIS data'!$D$3:$D$137=$F6))/100   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.6855454545
    H  =IFERROR(IF($D6="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B6)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B6,'DHSMIS data'!$D$3:$D$137=$F6)),"-")   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=2.000646739
    I  =IFERROR(IF($D6="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B6)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B6,'DHSMIS data'!$D$3:$D$137=$F6)),"-")   <- Google-only formula recovered from the export wrapper, as in I6; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1659482072
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K6)   <- Google-only formula recovered from the export wrapper, as in O6; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2019
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K6)/100   <- Google-only formula recovered from the export wrapper, as in P6; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.835
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K6)   <- Google-only formula recovered from the export wrapper, as in Q6; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.596459255
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K6)   <- Google-only formula recovered from the export wrapper, as in R6; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.05893186004
    J  EMPTY (no value, no formula)
[7] B="CEA country average" | C="-" | D="Latest surveys" | K="DRC" | L="Yes" | M="Only survey"
    E  =COUNTA(FILTER(B8:B77,C8:C77="Yes",D8:D77="Latest survey"))   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  (pattern 1 of 8 in this row)
        values: E=6
    F  =AVERAGE(FILTER(F8:F77,$D8:$D77="Latest survey",C8:C77="Yes"))   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt 0.0
        values: F=2017.583333
    G  =AVERAGE(FILTER(G8:G77,$D8:$D77="Latest survey",C8:C77="Yes"))   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: G=0.6751666667
    H:I  =AVERAGE(FILTER(H8:H77,$D8:$D77="Latest survey",$C8:$C77="Yes"))   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt #,##0.00
        values: H=1.994273313, I=0.09153742366
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K7)   <- Google-only formula recovered from the export wrapper, as in O7; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0
        values: O=2017.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K7)/100   <- Google-only formula recovered from the export wrapper, as in P7; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: P=0.83
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K7)   <- Google-only formula recovered from the export wrapper, as in Q7; the stored result is all the export keeps  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: Q=1.595941661
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K7)   <- Google-only formula recovered from the export wrapper, as in R7; the stored result is all the export keeps  (pattern 8 of 8 in this row)  fmt 0%
        values: R=0.04911591356
    J  EMPTY (no value, no formula)
[8] B="Chad" | C="Yes" | D="Average" | K="Togo" | L="Yes" | M="Only survey"
    E  =IF(D8="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B8)),1)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D8="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B8)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B8)))   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2014.5
    G  =IF($D8="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B8)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B8,'DHSMIS data'!$D$3:$D$137=$F8))/100   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.486
    H  =IFERROR(IF($D8="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B8)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B8,'DHSMIS data'!$D$3:$D$137=$F8)),"-")   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.987037037
    I  =IFERROR(IF($D8="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B8)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B8,'DHSMIS data'!$D$3:$D$137=$F8)),"-")   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.08516483516
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K8)   <- Google-only formula recovered from the export wrapper, as in O8; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2017
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K8)/100   <- Google-only formula recovered from the export wrapper, as in P8; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.722
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K8)   <- Google-only formula recovered from the export wrapper, as in Q8; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.409972299
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K8)   <- Google-only formula recovered from the export wrapper, as in R8; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1600660066
    J  EMPTY (no value, no formula)
[9] B="Chad" | C="Yes" | D="Latest survey" | K="Benin" | L="No" | M="Only survey"
    E  =IF(D9="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B9)),1)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D9="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B9)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B9)))   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2014.5
    G  =IF($D9="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B9)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B9,'DHSMIS data'!$D$3:$D$137=$F9))/100   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.486
    H  =IFERROR(IF($D9="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B9)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B9,'DHSMIS data'!$D$3:$D$137=$F9)),"-")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.987037037
    I  =IFERROR(IF($D9="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B9)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B9,'DHSMIS data'!$D$3:$D$137=$F9)),"-")   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.08516483516
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K9)   <- Google-only formula recovered from the export wrapper, as in O9; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2021.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K9)/100   <- Google-only formula recovered from the export wrapper, as in P9; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.876
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K9)   <- Google-only formula recovered from the export wrapper, as in Q9; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.634627093
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K9)   <- Google-only formula recovered from the export wrapper, as in R9; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.09145129225
    J  EMPTY (no value, no formula)
[10] B="DRC" | C="Yes" | D="Average" | K="Central African Republic" | L="No" | M="Only survey"
    E  =IF(D10="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B10)),1)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=2
    F  =IF(D10="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B10)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B10)))   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2010.25
    G  =IF($D10="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B10)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B10,'DHSMIS data'!$D$3:$D$137=$F10))/100   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.8175
    H  =IFERROR(IF($D10="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B10)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B10,'DHSMIS data'!$D$3:$D$137=$F10)),"-")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=2.674540565
    I  =IFERROR(IF($D10="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B10)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B10,'DHSMIS data'!$D$3:$D$137=$F10)),"-")   <- Google-only formula recovered from the export wrapper, as in I10; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1794895563
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K10)   <- Google-only formula recovered from the export wrapper, as in O10; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2018.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K10)/100   <- Google-only formula recovered from the export wrapper, as in P10; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.836
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K10)   <- Google-only formula recovered from the export wrapper, as in Q10; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.453297275
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K10)   <- Google-only formula recovered from the export wrapper, as in R10; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.01188118812
    J  EMPTY (no value, no formula)
[11] B="DRC" | C="Yes" | D="Latest survey" | K="Comoros" | L="No" | M="Only survey"
    E  =IF(D11="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B11)),1)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D11="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B11)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B11)))   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2013.5
    G  =IF($D11="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B11)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B11,'DHSMIS data'!$D$3:$D$137=$F11))/100   <- Google-only formula recovered from the export wrapper, as in G11; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.828
    H  =IFERROR(IF($D11="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B11)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B11,'DHSMIS data'!$D$3:$D$137=$F11)),"-")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=2.471757711
    I  =IFERROR(IF($D11="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B11)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B11,'DHSMIS data'!$D$3:$D$137=$F11)),"-")   <- Google-only formula recovered from the export wrapper, as in I11; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1003584229
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K11)   <- Google-only formula recovered from the export wrapper, as in O11; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2022
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K11)/100   <- Google-only formula recovered from the export wrapper, as in P11; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.908
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K11)   <- Google-only formula recovered from the export wrapper, as in Q11; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.324339207
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K11)   <- Google-only formula recovered from the export wrapper, as in R11; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1148325359
    J  EMPTY (no value, no formula)
[12] B="Guinea" | C="Yes" | D="Average" | K="Gambia" | L="No" | M="Only survey"
    E  =IF(D12="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B12)),1)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=4
    F  =IF(D12="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B12)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B12)))   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2014
    G  =IF($D12="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B12)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B12,'DHSMIS data'!$D$3:$D$137=$F12))/100   <- Google-only formula recovered from the export wrapper, as in G12; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.703
    H  =IFERROR(IF($D12="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B12)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B12,'DHSMIS data'!$D$3:$D$137=$F12)),"-")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=2.048297234
    I  =IFERROR(IF($D12="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B12)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B12,'DHSMIS data'!$D$3:$D$137=$F12)),"-")   <- Google-only formula recovered from the export wrapper, as in I12; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1899084072
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K12)   <- Google-only formula recovered from the export wrapper, as in O12; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2018
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K12)/100   <- Google-only formula recovered from the export wrapper, as in P12; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.538
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K12)   <- Google-only formula recovered from the export wrapper, as in Q12; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.71910418
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K12)   <- Google-only formula recovered from the export wrapper, as in R12; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1520572451
    J  EMPTY (no value, no formula)
[13] B="Guinea" | C="Yes" | D="Latest survey" | K="Ghana" | L="No" | M="Only survey"
    E  =IF(D13="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B13)),1)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D13="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B13)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B13)))   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D13="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B13)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B13,'DHSMIS data'!$D$3:$D$137=$F13))/100   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.72
    H  =IFERROR(IF($D13="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B13)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B13,'DHSMIS data'!$D$3:$D$137=$F13)),"-")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.979259259
    I  =IFERROR(IF($D13="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B13)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B13,'DHSMIS data'!$D$3:$D$137=$F13)),"-")   <- Google-only formula recovered from the export wrapper, as in I13; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1256544503
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K13)   <- Google-only formula recovered from the export wrapper, as in O13; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2017.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K13)/100   <- Google-only formula recovered from the export wrapper, as in P13; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.501
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K13)   <- Google-only formula recovered from the export wrapper, as in Q13; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.624126747
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K13)   <- Google-only formula recovered from the export wrapper, as in R13; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1900584795
    J  EMPTY (no value, no formula)
[14] B="Nigeria" | C="Yes" | D="Average" | K="Guinea-Bissau" | L="No" | M="Only survey"
    E  =IF(D14="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B14)),1)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=7
    F  =IF(D14="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B14)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B14)))   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2012.571429
    G  =IF($D14="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B14)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B14,'DHSMIS data'!$D$3:$D$137=$F14))/100   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.639
    H  =IFERROR(IF($D14="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B14)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B14,'DHSMIS data'!$D$3:$D$137=$F14)),"-")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.912384366
    I  =IFERROR(IF($D14="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B14)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B14,'DHSMIS data'!$D$3:$D$137=$F14)),"-")   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1831571288
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K14)   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2018.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K14)/100   <- Google-only formula recovered from the export wrapper, as in P14; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.925
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K14)   <- Google-only formula recovered from the export wrapper, as in Q14; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.856216216
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K14)   <- Google-only formula recovered from the export wrapper, as in R14; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.02884615385
    J  EMPTY (no value, no formula)
[15] B="Nigeria" | C="Yes" | D="Latest survey" | K="Madagascar" | L="No" | M="Only survey"
    E  =IF(D15="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B15)),1)   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D15="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B15)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B15)))   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D15="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B15)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B15,'DHSMIS data'!$D$3:$D$137=$F15))/100   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.751
    H  =IFERROR(IF($D15="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B15)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B15,'DHSMIS data'!$D$3:$D$137=$F15)),"-")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.976031957
    I  =IFERROR(IF($D15="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B15)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B15,'DHSMIS data'!$D$3:$D$137=$F15)),"-")   <- Google-only formula recovered from the export wrapper, as in I15; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1165048544
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K15)   <- Google-only formula recovered from the export wrapper, as in O15; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2018
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K15)/100   <- Google-only formula recovered from the export wrapper, as in P15; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.623
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K15)   <- Google-only formula recovered from the export wrapper, as in Q15; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=2.011637239
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K15)   <- Google-only formula recovered from the export wrapper, as in R15; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1030595813
    J  EMPTY (no value, no formula)
[16] B="Togo" | C="Yes" | D="Average" | K="Malawi" | L="No" | M="Only survey"
    E  =IF(D16="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B16)),1)   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=2
    F  =IF(D16="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B16)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B16)))   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2015.25
    G  =IF($D16="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B16)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B16,'DHSMIS data'!$D$3:$D$137=$F16))/100   <- Google-only formula recovered from the export wrapper, as in G16; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.5675
    H  =IFERROR(IF($D16="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B16)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B16,'DHSMIS data'!$D$3:$D$137=$F16)),"-")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.856799726
    I  =IFERROR(IF($D16="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B16)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B16,'DHSMIS data'!$D$3:$D$137=$F16)),"-")   <- Google-only formula recovered from the export wrapper, as in I16; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1591265638
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K16)   <- Google-only formula recovered from the export wrapper, as in O16; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2019.5
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K16)/100   <- Google-only formula recovered from the export wrapper, as in P16; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.83
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K16)   <- Google-only formula recovered from the export wrapper, as in Q16; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.675903614
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K16)   <- Google-only formula recovered from the export wrapper, as in R16; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1384388807
    J  EMPTY (no value, no formula)
[17] B="Togo" | C="Yes" | D="Latest survey" | K="Sao Tome and Principe" | L="No" | M="Only survey"
    E  =IF(D17="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B17)),1)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D17="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B17)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B17)))   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2017
    G  =IF($D17="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B17)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B17,'DHSMIS data'!$D$3:$D$137=$F17))/100   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.523
    H  =IFERROR(IF($D17="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B17)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B17,'DHSMIS data'!$D$3:$D$137=$F17)),"-")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.813146964
    I  =IFERROR(IF($D17="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B17)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B17,'DHSMIS data'!$D$3:$D$137=$F17)),"-")   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1032998565
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K17)   <- Google-only formula recovered from the export wrapper, as in O17; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2019
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K17)/100   <- Google-only formula recovered from the export wrapper, as in P17; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.731
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K17)   <- Google-only formula recovered from the export wrapper, as in Q17; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.453399155
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K17)   <- Google-only formula recovered from the export wrapper, as in R17; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.05095541401
    J  EMPTY (no value, no formula)
[18] B="Uganda" | C="Yes" | D="Average" | K="Sierra Leone" | L="No" | M="Only survey"
    E  =IF(D18="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B18)),1)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=6
    F  =IF(D18="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B18)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B18)))   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2012.5
    G  =IF($D18="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B18)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B18,'DHSMIS data'!$D$3:$D$137=$F18))/100   <- Google-only formula recovered from the export wrapper, as in G18; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.7568333333
    H  =IFERROR(IF($D18="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B18)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B18,'DHSMIS data'!$D$3:$D$137=$F18)),"-")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.890669877
    I  =IFERROR(IF($D18="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B18)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B18,'DHSMIS data'!$D$3:$D$137=$F18)),"-")   <- Google-only formula recovered from the export wrapper, as in I18; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.1411216588
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K18)   <- Google-only formula recovered from the export wrapper, as in O18; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2017
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K18)/100   <- Google-only formula recovered from the export wrapper, as in P18; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.759
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K18)   <- Google-only formula recovered from the export wrapper, as in Q18; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=1.707575758
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K18)   <- Google-only formula recovered from the export wrapper, as in R18; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1109243697
    J  EMPTY (no value, no formula)
[19] B="Uganda" | C="Yes" | D="Latest survey" | K="Zimbabwe" | L="No" | M="Only survey"
    E  =IF(D19="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B19)),1)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 1 of 9 in this row)
        values: E=1
    F  =IF(D19="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B19)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B19)))   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 9 in this row)  fmt 0.0
        values: F=2018.5
    G  =IF($D19="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B19)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B19,'DHSMIS data'!$D$3:$D$137=$F19))/100   <- Google-only formula recovered from the export wrapper, as in G19; the stored result is all the export keeps  (pattern 3 of 9 in this row)  fmt 0%
        values: G=0.743
    H  =IFERROR(IF($D19="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B19)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B19,'DHSMIS data'!$D$3:$D$137=$F19)),"-")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 4 of 9 in this row)  fmt #,##0.00
        values: H=1.73840695
    I  =IFERROR(IF($D19="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B19)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B19,'DHSMIS data'!$D$3:$D$137=$F19)),"-")   <- Google-only formula recovered from the export wrapper, as in I19; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: I=0.01824212272
    N  entered values: N=1
    O  =FILTER('MICS data'!$D$3:$D$18,'MICS data'!$A$3:$A$18=$K19)   <- Google-only formula recovered from the export wrapper, as in O19; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: O=2019
    P  =FILTER('MICS data'!$M$3:$M$18,'MICS data'!$A$3:$A$18=$K19)/100   <- Google-only formula recovered from the export wrapper, as in P19; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0%
        values: P=0.365
    Q  =FILTER('MICS data'!$P$3:$P$18,'MICS data'!$A$3:$A$18=$K19)   <- Google-only formula recovered from the export wrapper, as in Q19; the stored result is all the export keeps  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: Q=0.9628180039
    R  =FILTER('MICS data'!$Q$3:$Q$18,'MICS data'!$A$3:$A$18=$K19)   <- Google-only formula recovered from the export wrapper, as in R19; the stored result is all the export keeps  (pattern 9 of 9 in this row)  fmt 0%
        values: R=0.1744966443
    J  EMPTY (no value, no formula)
[20] B="Angola" | C="No" | D="Average"
    E  =IF(D20="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B20)),1)   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D20="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B20)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B20)))   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2011
    G  =IF($D20="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B20)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B20,'DHSMIS data'!$D$3:$D$137=$F20))/100   <- Google-only formula recovered from the export wrapper, as in G20; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7323333333
    H  =IFERROR(IF($D20="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B20)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B20,'DHSMIS data'!$D$3:$D$137=$F20)),"-")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.412625657
    I  =IFERROR(IF($D20="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B20)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B20,'DHSMIS data'!$D$3:$D$137=$F20)),"-")   <- Google-only formula recovered from the export wrapper, as in I20; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2622979928
[21] B="Angola" | C="No" | D="Latest survey"
    E  =IF(D21="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B21)),1)   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D21="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B21)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B21)))   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2015.5
    G  =IF($D21="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B21)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B21,'DHSMIS data'!$D$3:$D$137=$F21))/100   <- Google-only formula recovered from the export wrapper, as in G21; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.71
    H  =IFERROR(IF($D21="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B21)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B21,'DHSMIS data'!$D$3:$D$137=$F21)),"-")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.37971831
    I  =IFERROR(IF($D21="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B21)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B21,'DHSMIS data'!$D$3:$D$137=$F21)),"-")   <- Google-only formula recovered from the export wrapper, as in I21; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1889400922
[22] B="Benin" | C="No" | D="Average"
    E  =IF(D22="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B22)),1)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D22="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B22)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B22)))   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2011.666667
    G  =IF($D22="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B22)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B22,'DHSMIS data'!$D$3:$D$137=$F22))/100   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.828
    H  =IFERROR(IF($D22="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B22)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B22,'DHSMIS data'!$D$3:$D$137=$F22)),"-")   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.034879865
    I  =IFERROR(IF($D22="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B22)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B22,'DHSMIS data'!$D$3:$D$137=$F22)),"-")   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1481481722
[23] B="Benin" | C="No" | D="Latest survey"
    E  =IF(D23="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B23)),1)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D23="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B23)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B23)))   <- Google-only formula recovered from the export wrapper, as in F23; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2017.5
    G  =IF($D23="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B23)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B23,'DHSMIS data'!$D$3:$D$137=$F23))/100   <- Google-only formula recovered from the export wrapper, as in G23; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.734
    H  =IFERROR(IF($D23="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B23)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B23,'DHSMIS data'!$D$3:$D$137=$F23)),"-")   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.014822888
    I  =IFERROR(IF($D23="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B23)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B23,'DHSMIS data'!$D$3:$D$137=$F23)),"-")   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.06815203145
[24] B="Burkina Faso" | C="No" | D="Average"
    E  =IF(D24="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B24)),1)   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=5
    F  =IF(D24="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B24)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B24)))   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.1
    G  =IF($D24="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B24)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B24,'DHSMIS data'!$D$3:$D$137=$F24))/100   <- Google-only formula recovered from the export wrapper, as in G24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.829
    H  =IFERROR(IF($D24="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B24)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B24,'DHSMIS data'!$D$3:$D$137=$F24)),"-")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.863502427
    I  =IFERROR(IF($D24="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B24)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B24,'DHSMIS data'!$D$3:$D$137=$F24)),"-")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1345759818
[25] B="Burkina Faso" | C="No" | D="Latest survey"
    E  =IF(D25="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B25)),1)   <- Google-only formula recovered from the export wrapper, as in E25; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D25="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B25)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B25)))   <- Google-only formula recovered from the export wrapper, as in F25; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D25="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B25)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B25,'DHSMIS data'!$D$3:$D$137=$F25))/100   <- Google-only formula recovered from the export wrapper, as in G25; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.907
    H  =IFERROR(IF($D25="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B25)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B25,'DHSMIS data'!$D$3:$D$137=$F25)),"-")   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.821868559
    I  =IFERROR(IF($D25="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B25)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B25,'DHSMIS data'!$D$3:$D$137=$F25)),"-")   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.09050445104
[26] B="Burundi" | C="No" | D="Average"
    E  =IF(D26="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B26)),1)   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D26="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B26)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B26)))   <- Google-only formula recovered from the export wrapper, as in F26; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012.833333
    G  =IF($D26="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B26)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B26,'DHSMIS data'!$D$3:$D$137=$F26))/100   <- Google-only formula recovered from the export wrapper, as in G26; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.799
    H  =IFERROR(IF($D26="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B26)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B26,'DHSMIS data'!$D$3:$D$137=$F26)),"-")   <- Google-only formula recovered from the export wrapper, as in H26; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.425393554
    I  =IFERROR(IF($D26="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B26)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B26,'DHSMIS data'!$D$3:$D$137=$F26)),"-")   <- Google-only formula recovered from the export wrapper, as in I26; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1289933632
[27] B="Burundi" | C="No" | D="Latest survey"
    E  =IF(D27="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B27)),1)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D27="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B27)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B27)))   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2016.5
    G  =IF($D27="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B27)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B27,'DHSMIS data'!$D$3:$D$137=$F27))/100   <- Google-only formula recovered from the export wrapper, as in G27; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.869
    H  =IFERROR(IF($D27="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B27)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B27,'DHSMIS data'!$D$3:$D$137=$F27)),"-")   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.395857307
    I  =IFERROR(IF($D27="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B27)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B27,'DHSMIS data'!$D$3:$D$137=$F27)),"-")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1303258145
[28] B="Cameroon" | C="No" | D="Average"
    E  =IF(D28="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B28)),1)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=4
    F  =IF(D28="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B28)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B28)))   <- Google-only formula recovered from the export wrapper, as in F28; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.75
    G  =IF($D28="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B28)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B28,'DHSMIS data'!$D$3:$D$137=$F28))/100   <- Google-only formula recovered from the export wrapper, as in G28; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.6713333333
    H  =IFERROR(IF($D28="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B28)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B28,'DHSMIS data'!$D$3:$D$137=$F28)),"-")   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.977698747
    I  =IFERROR(IF($D28="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B28)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B28,'DHSMIS data'!$D$3:$D$137=$F28)),"-")   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1836134156
[29] B="Cameroon" | C="No" | D="Latest survey"
    E  =IF(D29="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B29)),1)   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D29="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B29)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B29)))   <- Google-only formula recovered from the export wrapper, as in F29; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2022
    G  =IF($D29="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B29)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B29,'DHSMIS data'!$D$3:$D$137=$F29))/100   <- Google-only formula recovered from the export wrapper, as in G29; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.633
    H  =IFERROR(IF($D29="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B29)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B29,'DHSMIS data'!$D$3:$D$137=$F29)),"-")   <- Google-only formula recovered from the export wrapper, as in H29; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.975776725
    I  =IFERROR(IF($D29="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B29)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B29,'DHSMIS data'!$D$3:$D$137=$F29)),"-")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.06782608696
[30] B="Comoros" | C="No" | D="Average"
    E  =IF(D30="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B30)),1)   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D30="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B30)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B30)))   <- Google-only formula recovered from the export wrapper, as in F30; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012
    G  =IF($D30="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B30)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B30,'DHSMIS data'!$D$3:$D$137=$F30))/100   <- Google-only formula recovered from the export wrapper, as in G30; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.92
    H  =IFERROR(IF($D30="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B30)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B30,'DHSMIS data'!$D$3:$D$137=$F30)),"-")   <- Google-only formula recovered from the export wrapper, as in H30; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.87826087
    I  =IFERROR(IF($D30="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B30)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B30,'DHSMIS data'!$D$3:$D$137=$F30)),"-")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.06569343066
[31] B="Comoros" | C="No" | D="Latest survey"
    E  =IF(D31="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B31)),1)   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D31="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B31)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B31)))   <- Google-only formula recovered from the export wrapper, as in F31; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012
    G  =IF($D31="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B31)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B31,'DHSMIS data'!$D$3:$D$137=$F31))/100   <- Google-only formula recovered from the export wrapper, as in G31; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.92
    H  =IFERROR(IF($D31="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B31)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B31,'DHSMIS data'!$D$3:$D$137=$F31)),"-")   <- Google-only formula recovered from the export wrapper, as in H31; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.87826087
    I  =IFERROR(IF($D31="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B31)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B31,'DHSMIS data'!$D$3:$D$137=$F31)),"-")   <- Google-only formula recovered from the export wrapper, as in I31; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.06569343066
[32] B="Congo" | C="No" | D="Average"
    E  =IF(D32="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B32)),1)   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=2
    F  =IF(D32="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B32)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B32)))   <- Google-only formula recovered from the export wrapper, as in F32; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2008.25
    G  =IF($D32="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B32)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B32,'DHSMIS data'!$D$3:$D$137=$F32))/100   <- Google-only formula recovered from the export wrapper, as in G32; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.916
    H  =IFERROR(IF($D32="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B32)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B32,'DHSMIS data'!$D$3:$D$137=$F32)),"-")   <- Google-only formula recovered from the export wrapper, as in H32; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.774639824
    I  =IFERROR(IF($D32="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B32)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B32,'DHSMIS data'!$D$3:$D$137=$F32)),"-")   <- Google-only formula recovered from the export wrapper, as in I32; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.128968254
[33] B="Congo" | C="No" | D="Latest survey"
    E  =IF(D33="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B33)),1)   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D33="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B33)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B33)))   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2011.5
    G  =IF($D33="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B33)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B33,'DHSMIS data'!$D$3:$D$137=$F33))/100   <- Google-only formula recovered from the export wrapper, as in G33; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.892
    H  =IFERROR(IF($D33="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B33)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B33,'DHSMIS data'!$D$3:$D$137=$F33)),"-")   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.506726457
    I  =IFERROR(IF($D33="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B33)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B33,'DHSMIS data'!$D$3:$D$137=$F33)),"-")   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1746031746
[34] B="Cote d'Ivoire" | C="No" | D="Average"
    E  =IF(D34="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B34)),1)   <- Google-only formula recovered from the export wrapper, as in E34; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D34="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B34)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B34)))   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012.5
    G  =IF($D34="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B34)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B34,'DHSMIS data'!$D$3:$D$137=$F34))/100   <- Google-only formula recovered from the export wrapper, as in G34; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.6796666667
    H  =IFERROR(IF($D34="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B34)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B34,'DHSMIS data'!$D$3:$D$137=$F34)),"-")   <- Google-only formula recovered from the export wrapper, as in H34; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.055462426
    I  =IFERROR(IF($D34="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B34)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B34,'DHSMIS data'!$D$3:$D$137=$F34)),"-")   <- Google-only formula recovered from the export wrapper, as in I34; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1253009834
[35] B="Cote d'Ivoire" | C="No" | D="Latest survey"
    E  =IF(D35="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B35)),1)   <- Google-only formula recovered from the export wrapper, as in E35; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D35="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B35)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B35)))   <- Google-only formula recovered from the export wrapper, as in F35; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D35="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B35)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B35,'DHSMIS data'!$D$3:$D$137=$F35))/100   <- Google-only formula recovered from the export wrapper, as in G35; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.584
    H  =IFERROR(IF($D35="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B35)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B35,'DHSMIS data'!$D$3:$D$137=$F35)),"-")   <- Google-only formula recovered from the export wrapper, as in H35; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.05407354
    I  =IFERROR(IF($D35="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B35)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B35,'DHSMIS data'!$D$3:$D$137=$F35)),"-")   <- Google-only formula recovered from the export wrapper, as in I35; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1145299145
[36] B="Eswatini" | C="No" | D="Average"
    E  =IF(D36="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B36)),1)   <- Google-only formula recovered from the export wrapper, as in E36; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D36="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B36)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B36)))   <- Google-only formula recovered from the export wrapper, as in F36; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2006.5
    G  =IF($D36="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B36)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B36,'DHSMIS data'!$D$3:$D$137=$F36))/100   <- Google-only formula recovered from the export wrapper, as in G36; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.15
    H  =IFERROR(IF($D36="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B36)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B36,'DHSMIS data'!$D$3:$D$137=$F36)),"-")   <- Google-only formula recovered from the export wrapper, as in H36; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=0.92
    I  =IFERROR(IF($D36="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B36)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B36,'DHSMIS data'!$D$3:$D$137=$F36)),"-")   <- Google-only formula recovered from the export wrapper, as in I36; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.5
[37] B="Eswatini" | C="No" | D="Latest survey"
    E  =IF(D37="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B37)),1)   <- Google-only formula recovered from the export wrapper, as in E37; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D37="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B37)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B37)))   <- Google-only formula recovered from the export wrapper, as in F37; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2006.5
    G  =IF($D37="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B37)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B37,'DHSMIS data'!$D$3:$D$137=$F37))/100   <- Google-only formula recovered from the export wrapper, as in G37; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.15
    H  =IFERROR(IF($D37="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B37)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B37,'DHSMIS data'!$D$3:$D$137=$F37)),"-")   <- Google-only formula recovered from the export wrapper, as in H37; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=0.92
    I  =IFERROR(IF($D37="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B37)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B37,'DHSMIS data'!$D$3:$D$137=$F37)),"-")   <- Google-only formula recovered from the export wrapper, as in I37; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.5
[38] B="Ethiopia" | C="No" | D="Average"
    E  =IF(D38="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B38)),1)   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D38="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B38)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B38)))   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2005
    G  =IF($D38="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B38)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B38,'DHSMIS data'!$D$3:$D$137=$F38))/100   <- Google-only formula recovered from the export wrapper, as in G38; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.612
    H  =IFERROR(IF($D38="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B38)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B38,'DHSMIS data'!$D$3:$D$137=$F38)),"-")   <- Google-only formula recovered from the export wrapper, as in H38; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=-
    I  =IFERROR(IF($D38="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B38)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B38,'DHSMIS data'!$D$3:$D$137=$F38)),"-")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2666666667
[39] B="Ethiopia" | C="No" | D="Latest survey"
    E  =IF(D39="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B39)),1)   <- Google-only formula recovered from the export wrapper, as in E39; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D39="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B39)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B39)))   <- Google-only formula recovered from the export wrapper, as in F39; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2005
    G  =IF($D39="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B39)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B39,'DHSMIS data'!$D$3:$D$137=$F39))/100   <- Google-only formula recovered from the export wrapper, as in G39; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.612
    H  =IFERROR(IF($D39="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B39)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B39,'DHSMIS data'!$D$3:$D$137=$F39)),"-")   <- Google-only formula recovered from the export wrapper, as in H39; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=-
    I  =IFERROR(IF($D39="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B39)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B39,'DHSMIS data'!$D$3:$D$137=$F39)),"-")   <- Google-only formula recovered from the export wrapper, as in I39; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2666666667
[40] B="Gabon" | C="No" | D="Average"
    E  =IF(D40="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B40)),1)   <- Google-only formula recovered from the export wrapper, as in E40; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=2
    F  =IF(D40="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B40)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B40)))   <- Google-only formula recovered from the export wrapper, as in F40; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2016
    G  =IF($D40="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B40)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B40,'DHSMIS data'!$D$3:$D$137=$F40))/100   <- Google-only formula recovered from the export wrapper, as in G40; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.842
    H  =IFERROR(IF($D40="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B40)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B40,'DHSMIS data'!$D$3:$D$137=$F40)),"-")   <- Google-only formula recovered from the export wrapper, as in H40; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.911597176
    I  =IFERROR(IF($D40="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B40)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B40,'DHSMIS data'!$D$3:$D$137=$F40)),"-")   <- Google-only formula recovered from the export wrapper, as in I40; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2769804666
[41] B="Gabon" | C="No" | D="Latest survey"
    E  =IF(D41="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B41)),1)   <- Google-only formula recovered from the export wrapper, as in E41; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D41="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B41)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B41)))   <- Google-only formula recovered from the export wrapper, as in F41; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2020
    G  =IF($D41="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B41)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B41,'DHSMIS data'!$D$3:$D$137=$F41))/100   <- Google-only formula recovered from the export wrapper, as in G41; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.818
    H  =IFERROR(IF($D41="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B41)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B41,'DHSMIS data'!$D$3:$D$137=$F41)),"-")   <- Google-only formula recovered from the export wrapper, as in H41; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.716381418
    I  =IFERROR(IF($D41="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B41)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B41,'DHSMIS data'!$D$3:$D$137=$F41)),"-")   <- Google-only formula recovered from the export wrapper, as in I41; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2421052632
[42] B="Gambia" | C="No" | D="Average"
    E  =IF(D42="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B42)),1)   <- Google-only formula recovered from the export wrapper, as in E42; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=2
    F  =IF(D42="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B42)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B42)))   <- Google-only formula recovered from the export wrapper, as in F42; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2016.25
    G  =IF($D42="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B42)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B42,'DHSMIS data'!$D$3:$D$137=$F42))/100   <- Google-only formula recovered from the export wrapper, as in G42; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.6465
    H  =IFERROR(IF($D42="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B42)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B42,'DHSMIS data'!$D$3:$D$137=$F42)),"-")   <- Google-only formula recovered from the export wrapper, as in H42; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.065777528
    I  =IFERROR(IF($D42="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B42)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B42,'DHSMIS data'!$D$3:$D$137=$F42)),"-")   <- Google-only formula recovered from the export wrapper, as in I42; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.177901354
[43] B="Gambia" | C="No" | D="Latest survey"
    E  =IF(D43="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B43)),1)   <- Google-only formula recovered from the export wrapper, as in E43; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D43="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B43)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B43)))   <- Google-only formula recovered from the export wrapper, as in F43; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2019.5
    G  =IF($D43="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B43)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B43,'DHSMIS data'!$D$3:$D$137=$F43))/100   <- Google-only formula recovered from the export wrapper, as in G43; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.55
    H  =IFERROR(IF($D43="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B43)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B43,'DHSMIS data'!$D$3:$D$137=$F43)),"-")   <- Google-only formula recovered from the export wrapper, as in H43; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.988181818
    I  =IFERROR(IF($D43="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B43)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B43,'DHSMIS data'!$D$3:$D$137=$F43)),"-")   <- Google-only formula recovered from the export wrapper, as in I43; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1409090909
[44] B="Ghana" | C="No" | D="Average"
    E  =IF(D44="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B44)),1)   <- Google-only formula recovered from the export wrapper, as in E44; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=6
    F  =IF(D44="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B44)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B44)))   <- Google-only formula recovered from the export wrapper, as in F44; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.666667
    G  =IF($D44="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B44)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B44,'DHSMIS data'!$D$3:$D$137=$F44))/100   <- Google-only formula recovered from the export wrapper, as in G44; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.5626666667
    H  =IFERROR(IF($D44="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B44)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B44,'DHSMIS data'!$D$3:$D$137=$F44)),"-")   <- Google-only formula recovered from the export wrapper, as in H44; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.91532758
    I  =IFERROR(IF($D44="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B44)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B44,'DHSMIS data'!$D$3:$D$137=$F44)),"-")   <- Google-only formula recovered from the export wrapper, as in I44; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2955762456
[45] B="Ghana" | C="No" | D="Latest survey"
    E  =IF(D45="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B45)),1)   <- Google-only formula recovered from the export wrapper, as in E45; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D45="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B45)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B45)))   <- Google-only formula recovered from the export wrapper, as in F45; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2022
    G  =IF($D45="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B45)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B45,'DHSMIS data'!$D$3:$D$137=$F45))/100   <- Google-only formula recovered from the export wrapper, as in G45; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.49
    H  =IFERROR(IF($D45="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B45)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B45,'DHSMIS data'!$D$3:$D$137=$F45)),"-")   <- Google-only formula recovered from the export wrapper, as in H45; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.772321429
    I  =IFERROR(IF($D45="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B45)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B45,'DHSMIS data'!$D$3:$D$137=$F45)),"-")   <- Google-only formula recovered from the export wrapper, as in I45; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1897959184
[46] B="Kenya" | C="No" | D="Average"
    E  =IF(D46="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B46)),1)   <- Google-only formula recovered from the export wrapper, as in E46; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=6
    F  =IF(D46="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B46)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B46)))   <- Google-only formula recovered from the export wrapper, as in F46; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.75
    G  =IF($D46="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B46)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B46,'DHSMIS data'!$D$3:$D$137=$F46))/100   <- Google-only formula recovered from the export wrapper, as in G46; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7818333333
    H  =IFERROR(IF($D46="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B46)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B46,'DHSMIS data'!$D$3:$D$137=$F46)),"-")   <- Google-only formula recovered from the export wrapper, as in H46; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.895482094
    I  =IFERROR(IF($D46="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B46)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B46,'DHSMIS data'!$D$3:$D$137=$F46)),"-")   <- Google-only formula recovered from the export wrapper, as in I46; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1945181133
[47] B="Kenya" | C="No" | D="Latest survey"
    E  =IF(D47="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B47)),1)   <- Google-only formula recovered from the export wrapper, as in E47; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D47="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B47)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B47)))   <- Google-only formula recovered from the export wrapper, as in F47; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2022
    G  =IF($D47="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B47)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B47,'DHSMIS data'!$D$3:$D$137=$F47))/100   <- Google-only formula recovered from the export wrapper, as in G47; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.714
    H  =IFERROR(IF($D47="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B47)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B47,'DHSMIS data'!$D$3:$D$137=$F47)),"-")   <- Google-only formula recovered from the export wrapper, as in H47; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.843954248
    I  =IFERROR(IF($D47="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B47)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B47,'DHSMIS data'!$D$3:$D$137=$F47)),"-")   <- Google-only formula recovered from the export wrapper, as in I47; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.166015625
[48] B="Liberia" | C="No" | D="Average"
    E  =IF(D48="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B48)),1)   <- Google-only formula recovered from the export wrapper, as in E48; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=6
    F  =IF(D48="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B48)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B48)))   <- Google-only formula recovered from the export wrapper, as in F48; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2015.083333
    G  =IF($D48="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B48)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B48,'DHSMIS data'!$D$3:$D$137=$F48))/100   <- Google-only formula recovered from the export wrapper, as in G48; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7266666667
    H  =IFERROR(IF($D48="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B48)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B48,'DHSMIS data'!$D$3:$D$137=$F48)),"-")   <- Google-only formula recovered from the export wrapper, as in H48; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.386803898
    I  =IFERROR(IF($D48="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B48)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B48,'DHSMIS data'!$D$3:$D$137=$F48)),"-")   <- Google-only formula recovered from the export wrapper, as in I48; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1311125723
[49] B="Liberia" | C="No" | D="Latest survey"
    E  =IF(D49="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B49)),1)   <- Google-only formula recovered from the export wrapper, as in E49; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D49="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B49)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B49)))   <- Google-only formula recovered from the export wrapper, as in F49; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2022
    G  =IF($D49="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B49)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B49,'DHSMIS data'!$D$3:$D$137=$F49))/100   <- Google-only formula recovered from the export wrapper, as in G49; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.654
    H  =IFERROR(IF($D49="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B49)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B49,'DHSMIS data'!$D$3:$D$137=$F49)),"-")   <- Google-only formula recovered from the export wrapper, as in H49; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.237512742
    I  =IFERROR(IF($D49="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B49)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B49,'DHSMIS data'!$D$3:$D$137=$F49)),"-")   <- Google-only formula recovered from the export wrapper, as in I49; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1272365805
[50] B="Madagascar" | C="No" | D="Average"
    E  =IF(D50="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B50)),1)   <- Google-only formula recovered from the export wrapper, as in E50; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=5
    F  =IF(D50="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B50)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B50)))   <- Google-only formula recovered from the export wrapper, as in F50; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.9
    G  =IF($D50="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B50)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B50,'DHSMIS data'!$D$3:$D$137=$F50))/100   <- Google-only formula recovered from the export wrapper, as in G50; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.8126
    H  =IFERROR(IF($D50="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B50)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B50,'DHSMIS data'!$D$3:$D$137=$F50)),"-")   <- Google-only formula recovered from the export wrapper, as in H50; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.435597299
    I  =IFERROR(IF($D50="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B50)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B50,'DHSMIS data'!$D$3:$D$137=$F50)),"-")   <- Google-only formula recovered from the export wrapper, as in I50; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1236489551
[51] B="Madagascar" | C="No" | D="Latest survey"
    E  =IF(D51="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B51)),1)   <- Google-only formula recovered from the export wrapper, as in E51; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D51="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B51)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B51)))   <- Google-only formula recovered from the export wrapper, as in F51; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D51="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B51)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B51,'DHSMIS data'!$D$3:$D$137=$F51))/100   <- Google-only formula recovered from the export wrapper, as in G51; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.773
    H  =IFERROR(IF($D51="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B51)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B51,'DHSMIS data'!$D$3:$D$137=$F51)),"-")   <- Google-only formula recovered from the export wrapper, as in H51; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.262181975
    I  =IFERROR(IF($D51="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B51)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B51,'DHSMIS data'!$D$3:$D$137=$F51)),"-")   <- Google-only formula recovered from the export wrapper, as in I51; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1223021583
[52] B="Malawi" | C="No" | D="Average"
    E  =IF(D52="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B52)),1)   <- Google-only formula recovered from the export wrapper, as in E52; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=6
    F  =IF(D52="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B52)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B52)))   <- Google-only formula recovered from the export wrapper, as in F52; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012.083333
    G  =IF($D52="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B52)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B52,'DHSMIS data'!$D$3:$D$137=$F52))/100   <- Google-only formula recovered from the export wrapper, as in G52; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7758
    H  =IFERROR(IF($D52="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B52)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B52,'DHSMIS data'!$D$3:$D$137=$F52)),"-")   <- Google-only formula recovered from the export wrapper, as in H52; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.120339686
    I  =IFERROR(IF($D52="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B52)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B52,'DHSMIS data'!$D$3:$D$137=$F52)),"-")   <- Google-only formula recovered from the export wrapper, as in I52; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.221564448
[53] B="Malawi" | C="No" | D="Latest survey"
    E  =IF(D53="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B53)),1)   <- Google-only formula recovered from the export wrapper, as in E53; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D53="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B53)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B53)))   <- Google-only formula recovered from the export wrapper, as in F53; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2017
    G  =IF($D53="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B53)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B53,'DHSMIS data'!$D$3:$D$137=$F53))/100   <- Google-only formula recovered from the export wrapper, as in G53; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.768
    H  =IFERROR(IF($D53="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B53)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B53,'DHSMIS data'!$D$3:$D$137=$F53)),"-")   <- Google-only formula recovered from the export wrapper, as in H53; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.909466912
    I  =IFERROR(IF($D53="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B53)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B53,'DHSMIS data'!$D$3:$D$137=$F53)),"-")   <- Google-only formula recovered from the export wrapper, as in I53; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1792592593
[54] B="Mali" | C="No" | D="Average"
    E  =IF(D54="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B54)),1)   <- Google-only formula recovered from the export wrapper, as in E54; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=5
    F  =IF(D54="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B54)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B54)))   <- Google-only formula recovered from the export wrapper, as in F54; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2014.5
    G  =IF($D54="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B54)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B54,'DHSMIS data'!$D$3:$D$137=$F54))/100   <- Google-only formula recovered from the export wrapper, as in G54; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.8628
    H  =IFERROR(IF($D54="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B54)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B54,'DHSMIS data'!$D$3:$D$137=$F54)),"-")   <- Google-only formula recovered from the export wrapper, as in H54; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.856408268
    I  =IFERROR(IF($D54="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B54)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B54,'DHSMIS data'!$D$3:$D$137=$F54)),"-")   <- Google-only formula recovered from the export wrapper, as in I54; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.118417414
[55] B="Mali" | C="No" | D="Latest survey"
    E  =IF(D55="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B55)),1)   <- Google-only formula recovered from the export wrapper, as in E55; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D55="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B55)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B55)))   <- Google-only formula recovered from the export wrapper, as in F55; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D55="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B55)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B55,'DHSMIS data'!$D$3:$D$137=$F55))/100   <- Google-only formula recovered from the export wrapper, as in G55; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.906
    H  =IFERROR(IF($D55="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B55)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B55,'DHSMIS data'!$D$3:$D$137=$F55)),"-")   <- Google-only formula recovered from the export wrapper, as in H55; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.868101545
    I  =IFERROR(IF($D55="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B55)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B55,'DHSMIS data'!$D$3:$D$137=$F55)),"-")   <- Google-only formula recovered from the export wrapper, as in I55; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.07765667575
[56] B="Mauritania" | C="No" | D="Average"
    E  =IF(D56="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B56)),1)   <- Google-only formula recovered from the export wrapper, as in E56; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D56="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B56)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B56)))   <- Google-only formula recovered from the export wrapper, as in F56; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2020
    G  =IF($D56="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B56)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B56,'DHSMIS data'!$D$3:$D$137=$F56))/100   <- Google-only formula recovered from the export wrapper, as in G56; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.42
    H  =IFERROR(IF($D56="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B56)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B56,'DHSMIS data'!$D$3:$D$137=$F56)),"-")   <- Google-only formula recovered from the export wrapper, as in H56; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.681746032
    I  =IFERROR(IF($D56="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B56)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B56,'DHSMIS data'!$D$3:$D$137=$F56)),"-")   <- Google-only formula recovered from the export wrapper, as in I56; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.08403361345
[57] B="Mauritania" | C="No" | D="Latest survey"
    E  =IF(D57="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B57)),1)   <- Google-only formula recovered from the export wrapper, as in E57; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D57="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B57)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B57)))   <- Google-only formula recovered from the export wrapper, as in F57; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2020
    G  =IF($D57="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B57)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B57,'DHSMIS data'!$D$3:$D$137=$F57))/100   <- Google-only formula recovered from the export wrapper, as in G57; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.42
    H  =IFERROR(IF($D57="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B57)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B57,'DHSMIS data'!$D$3:$D$137=$F57)),"-")   <- Google-only formula recovered from the export wrapper, as in H57; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.681746032
    I  =IFERROR(IF($D57="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B57)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B57,'DHSMIS data'!$D$3:$D$137=$F57)),"-")   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.08403361345
[58] B="Mozambique" | C="No" | D="Average"
    E  =IF(D58="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B58)),1)   <- Google-only formula recovered from the export wrapper, as in E58; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D58="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B58)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B58)))   <- Google-only formula recovered from the export wrapper, as in F58; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2014.666667
    G  =IF($D58="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B58)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B58,'DHSMIS data'!$D$3:$D$137=$F58))/100   <- Google-only formula recovered from the export wrapper, as in G58; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7486666667
    H  =IFERROR(IF($D58="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B58)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B58,'DHSMIS data'!$D$3:$D$137=$F58)),"-")   <- Google-only formula recovered from the export wrapper, as in H58; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.011652196
    I  =IFERROR(IF($D58="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B58)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B58,'DHSMIS data'!$D$3:$D$137=$F58)),"-")   <- Google-only formula recovered from the export wrapper, as in I58; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.09500290493
[59] B="Mozambique" | C="No" | D="Latest survey"
    E  =IF(D59="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B59)),1)   <- Google-only formula recovered from the export wrapper, as in E59; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D59="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B59)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B59)))   <- Google-only formula recovered from the export wrapper, as in F59; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2018
    G  =IF($D59="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B59)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B59,'DHSMIS data'!$D$3:$D$137=$F59))/100   <- Google-only formula recovered from the export wrapper, as in G59; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.854
    H  =IFERROR(IF($D59="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B59)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B59,'DHSMIS data'!$D$3:$D$137=$F59)),"-")   <- Google-only formula recovered from the export wrapper, as in H59; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.00234192
    I  =IFERROR(IF($D59="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B59)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B59,'DHSMIS data'!$D$3:$D$137=$F59)),"-")   <- Google-only formula recovered from the export wrapper, as in I59; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.05914718019
[60] B="Namibia" | C="No" | D="Average"
    E  =IF(D60="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B60)),1)   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=2
    F  =IF(D60="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B60)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B60)))   <- Google-only formula recovered from the export wrapper, as in F60; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2009.75
    G  =IF($D60="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B60)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B60,'DHSMIS data'!$D$3:$D$137=$F60))/100   <- Google-only formula recovered from the export wrapper, as in G60; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.3195
    H  =IFERROR(IF($D60="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B60)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B60,'DHSMIS data'!$D$3:$D$137=$F60)),"-")   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.740088364
    I  =IFERROR(IF($D60="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B60)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B60,'DHSMIS data'!$D$3:$D$137=$F60)),"-")   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.3898809524
[61] B="Namibia" | C="No" | D="Latest survey"
    E  =IF(D61="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B61)),1)   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D61="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B61)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B61)))   <- Google-only formula recovered from the export wrapper, as in F61; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013
    G  =IF($D61="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B61)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B61,'DHSMIS data'!$D$3:$D$137=$F61))/100   <- Google-only formula recovered from the export wrapper, as in G61; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.211
    H  =IFERROR(IF($D61="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B61)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B61,'DHSMIS data'!$D$3:$D$137=$F61)),"-")   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.552606635
    I  =IFERROR(IF($D61="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B61)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B61,'DHSMIS data'!$D$3:$D$137=$F61)),"-")   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.3035714286
[62] B="Niger" | C="No" | D="Average"
    E  =IF(D62="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B62)),1)   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D62="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B62)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B62)))   <- Google-only formula recovered from the export wrapper, as in F62; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013
    G  =IF($D62="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B62)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B62,'DHSMIS data'!$D$3:$D$137=$F62))/100   <- Google-only formula recovered from the export wrapper, as in G62; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.4423333333
    H  =IFERROR(IF($D62="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B62)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B62,'DHSMIS data'!$D$3:$D$137=$F62)),"-")   <- Google-only formula recovered from the export wrapper, as in H62; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.203625886
    I  =IFERROR(IF($D62="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B62)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B62,'DHSMIS data'!$D$3:$D$137=$F62)),"-")   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2687842757
[63] B="Niger" | C="No" | D="Latest survey"
    E  =IF(D63="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B63)),1)   <- Google-only formula recovered from the export wrapper, as in E63; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D63="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B63)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B63)))   <- Google-only formula recovered from the export wrapper, as in F63; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2021
    G  =IF($D63="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B63)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B63,'DHSMIS data'!$D$3:$D$137=$F63))/100   <- Google-only formula recovered from the export wrapper, as in G63; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.811
    H  =IFERROR(IF($D63="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B63)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B63,'DHSMIS data'!$D$3:$D$137=$F63)),"-")   <- Google-only formula recovered from the export wrapper, as in H63; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.057048911
    I  =IFERROR(IF($D63="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B63)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B63,'DHSMIS data'!$D$3:$D$137=$F63)),"-")   <- Google-only formula recovered from the export wrapper, as in I63; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.08751458576
[64] B="Rwanda" | C="No" | D="Average"
    E  =IF(D64="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B64)),1)   <- Google-only formula recovered from the export wrapper, as in E64; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=7
    F  =IF(D64="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B64)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B64)))   <- Google-only formula recovered from the export wrapper, as in F64; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012.357143
    G  =IF($D64="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B64)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B64,'DHSMIS data'!$D$3:$D$137=$F64))/100   <- Google-only formula recovered from the export wrapper, as in G64; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7592857143
    H  =IFERROR(IF($D64="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B64)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B64,'DHSMIS data'!$D$3:$D$137=$F64)),"-")   <- Google-only formula recovered from the export wrapper, as in H64; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.21136725
    I  =IFERROR(IF($D64="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B64)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B64,'DHSMIS data'!$D$3:$D$137=$F64)),"-")   <- Google-only formula recovered from the export wrapper, as in I64; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.178774523
[65] B="Rwanda" | C="No" | D="Latest survey"
    E  =IF(D65="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B65)),1)   <- Google-only formula recovered from the export wrapper, as in E65; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D65="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B65)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B65)))   <- Google-only formula recovered from the export wrapper, as in F65; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2019.5
    G  =IF($D65="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B65)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B65,'DHSMIS data'!$D$3:$D$137=$F65))/100   <- Google-only formula recovered from the export wrapper, as in G65; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.78
    H  =IFERROR(IF($D65="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B65)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B65,'DHSMIS data'!$D$3:$D$137=$F65)),"-")   <- Google-only formula recovered from the export wrapper, as in H65; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.022781065
    I  =IFERROR(IF($D65="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B65)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B65,'DHSMIS data'!$D$3:$D$137=$F65)),"-")   <- Google-only formula recovered from the export wrapper, as in I65; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1420863309
[66] B="Sao Tome and Principe" | C="No" | D="Average"
    E  =IF(D66="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B66)),1)   <- Google-only formula recovered from the export wrapper, as in E66; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D66="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B66)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B66)))   <- Google-only formula recovered from the export wrapper, as in F66; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2008.5
    G  =IF($D66="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B66)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B66,'DHSMIS data'!$D$3:$D$137=$F66))/100   <- Google-only formula recovered from the export wrapper, as in G66; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.82
    H  =IFERROR(IF($D66="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B66)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B66,'DHSMIS data'!$D$3:$D$137=$F66)),"-")   <- Google-only formula recovered from the export wrapper, as in H66; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.933702882
    I  =IFERROR(IF($D66="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B66)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B66,'DHSMIS data'!$D$3:$D$137=$F66)),"-")   <- Google-only formula recovered from the export wrapper, as in I66; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1803571429
[67] B="Sao Tome and Principe" | C="No" | D="Latest survey"
    E  =IF(D67="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B67)),1)   <- Google-only formula recovered from the export wrapper, as in E67; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D67="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B67)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B67)))   <- Google-only formula recovered from the export wrapper, as in F67; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2008.5
    G  =IF($D67="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B67)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B67,'DHSMIS data'!$D$3:$D$137=$F67))/100   <- Google-only formula recovered from the export wrapper, as in G67; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.82
    H  =IFERROR(IF($D67="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B67)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B67,'DHSMIS data'!$D$3:$D$137=$F67)),"-")   <- Google-only formula recovered from the export wrapper, as in H67; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.933702882
    I  =IFERROR(IF($D67="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B67)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B67,'DHSMIS data'!$D$3:$D$137=$F67)),"-")   <- Google-only formula recovered from the export wrapper, as in I67; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1803571429
[68] B="Senegal" | C="No" | D="Average"
    E  =IF(D68="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B68)),1)   <- Google-only formula recovered from the export wrapper, as in E68; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=12
    F  =IF(D68="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B68)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B68)))   <- Google-only formula recovered from the export wrapper, as in F68; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2013.5
    G  =IF($D68="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B68)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B68,'DHSMIS data'!$D$3:$D$137=$F68))/100   <- Google-only formula recovered from the export wrapper, as in G68; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.6790833333
    H  =IFERROR(IF($D68="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B68)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B68,'DHSMIS data'!$D$3:$D$137=$F68)),"-")   <- Google-only formula recovered from the export wrapper, as in H68; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.947105251
    I  =IFERROR(IF($D68="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B68)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B68,'DHSMIS data'!$D$3:$D$137=$F68)),"-")   <- Google-only formula recovered from the export wrapper, as in I68; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1104460052
[69] B="Senegal" | C="No" | D="Latest survey"
    E  =IF(D69="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B69)),1)   <- Google-only formula recovered from the export wrapper, as in E69; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D69="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B69)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B69)))   <- Google-only formula recovered from the export wrapper, as in F69; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2020.5
    G  =IF($D69="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B69)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B69,'DHSMIS data'!$D$3:$D$137=$F69))/100   <- Google-only formula recovered from the export wrapper, as in G69; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.814
    H  =IFERROR(IF($D69="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B69)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B69,'DHSMIS data'!$D$3:$D$137=$F69)),"-")   <- Google-only formula recovered from the export wrapper, as in H69; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=1.767076167
    I  =IFERROR(IF($D69="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B69)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B69,'DHSMIS data'!$D$3:$D$137=$F69)),"-")   <- Google-only formula recovered from the export wrapper, as in I69; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.002150537634
[70] B="Sierra Leone" | C="No" | D="Average"
    E  =IF(D70="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B70)),1)   <- Google-only formula recovered from the export wrapper, as in E70; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=4
    F  =IF(D70="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B70)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B70)))   <- Google-only formula recovered from the export wrapper, as in F70; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2014
    G  =IF($D70="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B70)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B70,'DHSMIS data'!$D$3:$D$137=$F70))/100   <- Google-only formula recovered from the export wrapper, as in G70; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.89775
    H  =IFERROR(IF($D70="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B70)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B70,'DHSMIS data'!$D$3:$D$137=$F70)),"-")   <- Google-only formula recovered from the export wrapper, as in H70; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.20054242
    I  =IFERROR(IF($D70="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B70)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B70,'DHSMIS data'!$D$3:$D$137=$F70)),"-")   <- Google-only formula recovered from the export wrapper, as in I70; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1678233273
[71] B="Sierra Leone" | C="No" | D="Latest survey"
    E  =IF(D71="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B71)),1)   <- Google-only formula recovered from the export wrapper, as in E71; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D71="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B71)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B71)))   <- Google-only formula recovered from the export wrapper, as in F71; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2019
    G  =IF($D71="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B71)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B71,'DHSMIS data'!$D$3:$D$137=$F71))/100   <- Google-only formula recovered from the export wrapper, as in G71; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.895
    H  =IFERROR(IF($D71="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B71)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B71,'DHSMIS data'!$D$3:$D$137=$F71)),"-")   <- Google-only formula recovered from the export wrapper, as in H71; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.304941985
    I  =IFERROR(IF($D71="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B71)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B71,'DHSMIS data'!$D$3:$D$137=$F71)),"-")   <- Google-only formula recovered from the export wrapper, as in I71; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1438240271
[72] B="Tanzania" | C="No" | D="Average"
    E  =IF(D72="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B72)),1)   <- Google-only formula recovered from the export wrapper, as in E72; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=7
    F  =IF(D72="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B72)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B72)))   <- Google-only formula recovered from the export wrapper, as in F72; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2012.571429
    G  =IF($D72="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B72)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B72,'DHSMIS data'!$D$3:$D$137=$F72))/100   <- Google-only formula recovered from the export wrapper, as in G72; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.7425
    H  =IFERROR(IF($D72="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B72)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B72,'DHSMIS data'!$D$3:$D$137=$F72)),"-")   <- Google-only formula recovered from the export wrapper, as in H72; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.114466121
    I  =IFERROR(IF($D72="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B72)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B72,'DHSMIS data'!$D$3:$D$137=$F72)),"-")   <- Google-only formula recovered from the export wrapper, as in I72; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.121554745
[73] B="Tanzania" | C="No" | D="Latest survey"
    E  =IF(D73="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B73)),1)   <- Google-only formula recovered from the export wrapper, as in E73; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D73="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B73)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B73)))   <- Google-only formula recovered from the export wrapper, as in F73; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2022
    G  =IF($D73="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B73)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B73,'DHSMIS data'!$D$3:$D$137=$F73))/100   <- Google-only formula recovered from the export wrapper, as in G73; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.817
    H  =IFERROR(IF($D73="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B73)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B73,'DHSMIS data'!$D$3:$D$137=$F73)),"-")   <- Google-only formula recovered from the export wrapper, as in H73; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.100891764
    I  =IFERROR(IF($D73="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B73)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B73,'DHSMIS data'!$D$3:$D$137=$F73)),"-")   <- Google-only formula recovered from the export wrapper, as in I73; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.09337860781
[74] B="Zambia" | C="No" | D="Average"
    E  =IF(D74="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B74)),1)   <- Google-only formula recovered from the export wrapper, as in E74; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=4
    F  =IF(D74="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B74)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B74)))   <- Google-only formula recovered from the export wrapper, as in F74; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2010
    G  =IF($D74="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B74)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B74,'DHSMIS data'!$D$3:$D$137=$F74))/100   <- Google-only formula recovered from the export wrapper, as in G74; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.6286666667
    H  =IFERROR(IF($D74="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B74)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B74,'DHSMIS data'!$D$3:$D$137=$F74)),"-")   <- Google-only formula recovered from the export wrapper, as in H74; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.112681247
    I  =IFERROR(IF($D74="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B74)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B74,'DHSMIS data'!$D$3:$D$137=$F74)),"-")   <- Google-only formula recovered from the export wrapper, as in I74; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1496338251
[75] B="Zambia" | C="No" | D="Latest survey"
    E  =IF(D75="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B75)),1)   <- Google-only formula recovered from the export wrapper, as in E75; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D75="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B75)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B75)))   <- Google-only formula recovered from the export wrapper, as in F75; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2018
    G  =IF($D75="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B75)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B75,'DHSMIS data'!$D$3:$D$137=$F75))/100   <- Google-only formula recovered from the export wrapper, as in G75; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.642
    H  =IFERROR(IF($D75="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B75)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B75,'DHSMIS data'!$D$3:$D$137=$F75)),"-")   <- Google-only formula recovered from the export wrapper, as in H75; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.125710097
    I  =IFERROR(IF($D75="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B75)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B75,'DHSMIS data'!$D$3:$D$137=$F75)),"-")   <- Google-only formula recovered from the export wrapper, as in I75; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1007751938
[76] B="Zimbabwe" | C="No" | D="Average"
    E  =IF(D76="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B76)),1)   <- Google-only formula recovered from the export wrapper, as in E76; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=3
    F  =IF(D76="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B76)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B76)))   <- Google-only formula recovered from the export wrapper, as in F76; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2010.333333
    G  =IF($D76="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B76)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B76,'DHSMIS data'!$D$3:$D$137=$F76))/100   <- Google-only formula recovered from the export wrapper, as in G76; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.3496666667
    H  =IFERROR(IF($D76="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B76)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B76,'DHSMIS data'!$D$3:$D$137=$F76)),"-")   <- Google-only formula recovered from the export wrapper, as in H76; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.060794446
    I  =IFERROR(IF($D76="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B76)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B76,'DHSMIS data'!$D$3:$D$137=$F76)),"-")   <- Google-only formula recovered from the export wrapper, as in I76; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1281515969
[77] B="Zimbabwe" | C="No" | D="Latest survey"
    E  =IF(D77="Average",COUNTA(FILTER('DHSMIS data'!$A$3:$A$137,'DHSMIS data'!$A$3:$A$137=$B77)),1)   <- Google-only formula recovered from the export wrapper, as in E77; the stored result is all the export keeps  (pattern 1 of 5 in this row)
        values: E=1
    F  =IF(D77="Average",AVERAGE(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B77)),MAX(FILTER('DHSMIS data'!$D$3:$D$137,'DHSMIS data'!$A$3:$A$137=$B77)))   <- Google-only formula recovered from the export wrapper, as in F77; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0
        values: F=2015
    G  =IF($D77="Average",AVERAGE(FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B77)),FILTER('DHSMIS data'!$M$3:$M$137,'DHSMIS data'!$A$3:$A$137=$B77,'DHSMIS data'!$D$3:$D$137=$F77))/100   <- Google-only formula recovered from the export wrapper, as in G77; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.188
    H  =IFERROR(IF($D77="Average",AVERAGE(FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B77)),FILTER('DHSMIS data'!$V$3:$V$137,'DHSMIS data'!$A$3:$A$137=$B77,'DHSMIS data'!$D$3:$D$137=$F77)),"-")   <- Google-only formula recovered from the export wrapper, as in H77; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: H=2.059692671
    I  =IFERROR(IF($D77="Average",AVERAGE(FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B77)),FILTER('DHSMIS data'!$W$3:$W$137,'DHSMIS data'!$A$3:$A$137=$B77,'DHSMIS data'!$D$3:$D$137=$F77)),"-")   <- Google-only formula recovered from the export wrapper, as in I77; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.05555555556
```
