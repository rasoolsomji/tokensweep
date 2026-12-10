# Chad (currently funded areas)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | I="Subnational burden analysis"
[4] A="Location" | B="Chad" | I="Bahr El Ghazal" | N="Mayo-Kebbi Est" | S="Logone Occidental" | X="Mayo-Kebbi Ouest" | AC="Tandjile" | AH="Weighted average"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="DHS (2014-15)" | E="MICS (2019)" | F="MAP (2021)" | G="LBD (2017/2019)" | I="UN IGME (2021)" | J="DHS (2014-15)" | K="MICS (2019)" | L="MAP (2021)" | M="LBD (2017/2019)" | N="UN IGME (2021)" | O="DHS (2014-15)" | P="MICS (2019)" | Q="MAP (2021)" | R="LBD (2017/2019)" | S="UN IGME (2021)" | T="DHS (2014-15)" | U="MICS (2019)" | V="MAP (2021)" | W="LBD (2017/2019)" | X="UN IGME (2021)" | Y="DHS (2014-15)" | Z="MICS (2019)" | AA="MAP (2021)" | AB="LBD (2017/2019)" | AC="UN IGME (2021)" | AD="DHS (2014-15)" | AE="MICS (2019)" | AF="MAP (2021)" | AG="LBD (2017/2019)" | AH="UN IGME (2021)" | AI="DHS (2014-15)" | AJ="MICS (2019)" | AK="MAP (2021)" | AL="LBD (2017/2019)"
[6] A="Population, Malaria Consortium 2027 SMC target population estimate" [note] | B:G="-" | AH:AI="-" | AK:AL="-"
    I,N,S,X,AC  entered values: I=100319, N=329791, S=225704, X=170018, AC=191727  fmt #,##0
    J:M,O:R,T:W,Y:AB  EMPTY (no value, no formula)
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D:E="-" | G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=8798.15584
    F  =filter('Source MAP estimates'!$AF$4:$AF$7787,'Source MAP estimates'!$Z$4:$Z$7787=$B$4,'Source MAP estimates'!$AA$4:$AA$7787="",'Source MAP estimates'!$AE$4:$AE$7787="2021")   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=8934.512371
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975=I$4,'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in L8; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=163.6818759, Q=762.8167997, V=443.638889, AA=660.2473597, AF=358.8359501
    AK  =SUM(Q8,L8,V8,AA8,AF8)   <- as written in AK8  (pattern 4 of 4 in this row)  fmt #,##0
        values: AK=2389.220874
    H  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0
    L,Q,V,AA,AF  =$C9/$C$8*L$8   <- as written in L9  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=0, Q=0, V=0, AA=0, AF=0
    AK  =SUM(Q9,L9,V9,AA9,AF9)   <- as written in AK9  (pattern 3 of 3 in this row)  fmt #,##0
        values: AK=0
    H  EMPTY (no value, no formula)
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=232.2827413
    L,Q,V,AA,AF  =$C10/$C$8*L$8   <- as written in L10  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=4.321414115, Q=20.13935427, V=11.71264287, AA=17.43138783, AF=9.473735142
    AK  =SUM(Q10,L10,V10,AA10,AF10)   <- as written in AK10  (pattern 3 of 3 in this row)  fmt #,##0
        values: AK=63.07853423
    H  EMPTY (no value, no formula)
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ$921,'Source GBD estimates'!$AT$4:$AT$921=$B$4,'Source GBD estimates'!$AV$4:$AV$921="<1 year",'Source GBD estimates'!$AY$4:$AY$921="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=1628.526343
    L,Q,V,AA,AF  =$C11/$C$8*L$8   <- as written in L11  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=30.29728634, Q=141.1963229, V=82.11693797, AA=122.210863, AF=66.42003257
    AK  =SUM(Q11,L11,V11,AA11,AF11)   <- as written in AK11  (pattern 3 of 3 in this row)  fmt #,##0
        values: AK=442.2414428
    H  EMPTY (no value, no formula)
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=3670.104047
    L,Q,V,AA,AF  =$C12/$C$8*L$8   <- as written in L12  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=68.27902643, Q=318.2049823, V=185.0616097, AA=275.4186844, AF=149.6865135
    AK  =SUM(Q12,L12,V12,AA12,AF12)   <- as written in AK12  (pattern 3 of 3 in this row)  fmt #,##0
        values: AK=996.6508164
    H  EMPTY (no value, no formula)
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10920.91179
    C,L,Q,V,AA,AF,AK  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5530.913131, L=102.8977269, Q=479.5406595, V=278.8911905, AA=415.0609353, AF=225.5802812, AK=1501.970793
    H  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C,L,Q,V,AA,AF,AK  =C8-C14   <- as written in C15  fmt #,##0
        values: C=3267.242709, L=60.78414901, Q=283.2761402, V=164.7476985, AA=245.1864244, AF=133.2556689, AK=887.250081
    H  EMPTY (no value, no formula)
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D:E="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AJ="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="All ages",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=20403.07572
    F  =filter('Source MAP estimates'!$P$4:$P$7787,'Source MAP estimates'!$J$4:$J$7787=$B$4,'Source MAP estimates'!$K$4:$K$7787="",'Source MAP estimates'!$O$4:$O$7787="2021")*100   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: F=20121.71668
    G  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=16450.4554
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975=I$4,'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in L17; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: L=17889.0388, Q=24315.86423, V=16893.97139, AA=27964.23156, AF=16970.35135
    M,R,W,AB,AG  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in M17; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=14922.9734, R=14280.5741, W=13893.7563, AB=18908.1282, AG=11510.5999
    AK:AL  =average.weighted(L17,$I$6,Q17,$N$6,V17,$S$6,AA17,$X$6,AF17,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AK17; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: AK=21261.56602, AL=14509.38361
    H  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:F="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AJ="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="<5 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=44073.43006
    G  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in G18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=34574.7395
    L,Q,V,AA,AF,AK  =($C18/$C$17)*L$17   <- as written in L18  (pattern 3 of 5 in this row)  fmt #,##0
        values: L=38642.76696, Q=52525.58762, V=36493.28546, AA=60406.55932, AF=36658.2766, AK=45927.88635
    M,R,W,AB,AG  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in M18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: M=31364.3548, R=30014.1922, W=29201.198, AB=39740.1526, AG=24192.3997
    AL  =average.weighted(M18,$I$6,R18,$N$6,W18,$S$6,AB18,$X$6,AG18,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AL18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: AL=30495.09251
    H  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:F="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AJ="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="5-14 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=20074.65275
    G  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in G19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=16227.4621
    L,Q,V,AA,AF,AK  =($C19/$C$17)*L$17   <- as written in L19  (pattern 3 of 5 in this row)  fmt #,##0
        values: L=17601.08362, Q=23924.45813, V=16622.03355, AA=27514.09864, AF=16697.18405, AK=20919.32416
    M,R,W,AB,AG  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in M19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: M=14720.6859, R=14086.9946, W=13705.4202, AB=18651.8201, AG=11354.5686
    AL  =average.weighted(M19,$I$6,R19,$N$6,W19,$S$6,AB19,$X$6,AG19,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AL19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: AL=14312.70247
    H  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:G="-" | I:AL="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="All ages",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.1161239417
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | F:G="-" | I="-" | L:N="-" | Q:S="-" | V:X="-" | AA:AC="-" | AF:AH="-" | AK:AL="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="<5 years",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.1301963701
    D:E,J:K,O:P,T:U,Y:Z,AD:AE  entered values: D=0.409, E=0.409, J=0.013, K=0.013, O=0.509, P=0.509, T=0.83, U=0.83, Y=0.509, Z=0.509, AD=0.83, AE=0.83  fmt 0%
    AI:AJ  =average.weighted(J22,$I$6,O22,$N$6,T22,$S$6,Y22,$X$6,AD22,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AI22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: AI=0.591783531, AJ=0.591783531
    H  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:C="-" | E:G="-" | I="-" | K:N="-" | P:S="-" | U:X="-" | Z:AC="-" | AE:AL="-"
    D  =iferror(array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100,"-")   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: D=-
    J,O,T,Y,AD  =iferror(array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100,"-")   <- Google-only formula recovered from the export wrapper, as in J23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: J=-, O=-, T=-, Y=-, AD=-
    H  EMPTY (no value, no formula)
[24] A="2-10 malaria prevalence rate" | B:E="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AJ="-"
    F  =filter('Source MAP estimates'!$X$4:$X$7787,'Source MAP estimates'!$R$4:$R$7787=$B$4,'Source MAP estimates'!$S$4:$S$7787="",'Source MAP estimates'!$W$4:$W$7787="2021")/100   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: F=0.1398079827
    G  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in G24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: G=0.106505548
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975=I$4,'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in L24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: L=0.1240025822, Q=0.172579155, V=0.1129299452, AA=0.2112323814, AF=0.1111767415
    M,R,W,AB,AG  =filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975=I$4,'Source LBD estimates'!$CA$4:$CA975="2019")   <- Google-only formula recovered from the export wrapper, as in M24; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: M=0.093283416, R=0.086010947, W=0.087456851, AB=0.127515171, AG=0.067868938
    AK:AL  =average.weighted(L24,$I$6,Q24,$N$6,V24,$S$6,AA24,$X$6,AF24,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AK24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: AK=0.1494483343, AL=0.09056504689
    H  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:L="-" | N:Q="-" | S:V="-" | X:AA="-" | AC:AF="-" | AH:AK="-"
    C  =(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<28 days",'Source GBD estimates'!$R$4:$R975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=1798.298327
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | F="-" | L="-" | Q="-" | V="-" | AA="-" | AF="-" | AK="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 14 in this row)  fmt #,##0
        values: B=74.21625135
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 14 in this row)  fmt #,##0
        values: C=78.796635
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 3 of 14 in this row)  fmt #,##0
        values: D=99
    E  =122-33   <- as written in E27  (pattern 4 of 14 in this row)  fmt #,##0
        values: E=89
    G  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in G27; the stored result is all the export keeps  (pattern 5 of 14 in this row)  fmt #,##0
        values: G=85.545474
    I,N,S,X,AC  =filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 6 of 14 in this row)  fmt #,##0
        values: I=57.8368289, N=98.53956834, S=95.61021892, X=69.98069362, AC=99.03006848
    J,O,T,Y,AD  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 7 of 14 in this row)  fmt #,##0
        values: J=50, O=101, T=150, Y=112, AD=168
    K  =73-20   <- as written in K27  (pattern 8 of 14 in this row)  fmt #,##0
        values: K=53
    M,R,W,AB,AG  =(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in M27; the stored result is all the export keeps  (pattern 9 of 14 in this row)  fmt #,##0
        values: M=62.632207, R=92.283645, W=109.867009, AB=91.034976, AG=103.138777
    P  =130-30   <- as written in P27  (pattern 10 of 14 in this row)  fmt #,##0
        values: P=100
    U  =197-43   <- as written in U27  (pattern 11 of 14 in this row)  fmt #,##0
        values: U=154
    Z  =104-22   <- as written in Z27  (pattern 12 of 14 in this row)  fmt #,##0
        values: Z=82
    AE  =157-56   <- as written in AE27  (pattern 13 of 14 in this row)  fmt #,##0
        values: AE=101
    AH:AJ,AL  =average.weighted(I27,$I$6,N27,$N$6,S27,$S$6,X27,$X$6,AC27,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AH27; the stored result is all the export keeps  (pattern 14 of 14 in this row)  fmt #,##0
        values: AH=89.19769761, AI=121.3026399, AJ=104.524972, AL=95.09720045
    H  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:AL="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<28 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=148.3872221
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | F:G="-" | I="-" | L:N="-" | Q:S="-" | V:X="-" | AA:AC="-" | AF:AH="-" | AK:AL="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=16.41863
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6.632192
    D:E,J:K,O:P,T:U,Y:Z,AD:AE,AI:AJ  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=16.91562493, E=15.20697595, J=2.268861084, K=2.404992749, O=20.45792426, P=20.25537055, T=45.64121651, U=46.85831561, Y=22.68601502, Z=16.60940385, AD=51.11816249, AE=30.73175245, AI=27.75244514, AJ=23.91393586
    H  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | F:G="-" | I="-" | L:N="-" | Q:S="-" | V:X="-" | AA:AC="-" | AF:AH="-" | AK:AL="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD$1227,'Source IGME estimates'!$AV$4:$AV$1227=$B$4,'Source IGME estimates'!$AZ$4:$AZ$1227="1 to 59 months",'Source IGME estimates'!$BC$4:$BC$1227="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.20827
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="0-6 days",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.08251535347
    D:E,J:K,O:P,T:U,Y:Z,AD:AE,AI:AJ  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.1708648983, E=0.1708648983, J=0.04537722168, K=0.04537722168, O=0.2025537055, P=0.2025537055, T=0.3042747767, U=0.3042747767, Y=0.2025537055, Z=0.2025537055, AD=0.3042747767, AE=0.3042747767, AI=0.2287868191, AJ=0.2287868191
    H  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:AL="-"
    C  =filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=2554.217963
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | F="-" | L="-" | Q="-" | V="-" | AA="-" | AF="-" | AK="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt #,##0
        values: B=106.3821677
    C  =filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt #,##0
        values: C=111.879739
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt #,##0
        values: D=133
    E,K,P,U,Z,AE  entered values: E=122, K=73, P=130, U=197, Z=104, AE=157  fmt #,##0
    G  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in G33; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=117.084227
    I,N,S,X,AC  =filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=79.36717441, N=139.6433062, S=136.0994021, X=101.6495683, AC=132.9379324
    J,O,T,Y,AD  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt #,##0
        values: J=69, O=149, T=194, Y=144, AD=203
    M,R,W,AB,AG  =filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in M33; the stored result is all the export keeps  (pattern 7 of 8 in this row)  fmt #,##0
        values: M=86.084911, R=126.129777, W=146.391702, AB=124.515502, AG=136.773858
    AH:AJ,AL  =average.weighted(I33,$I$6,N33,$N$6,S33,$S$6,X33,$X$6,AC33,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AH33; the stored result is all the export keeps  (pattern 8 of 8 in this row)  fmt #,##0
        values: AH=125.3031695, AI=160.433566, AJ=139.9848225, AL=128.411943
    H  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:F="-" | I:L="-" | N:Q="-" | S:V="-" | X:AA="-" | AC:AF="-" | AH:AK="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=152.1356093
    G  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in G34; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=135.018
    M,R,W,AB,AG  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in M34; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: M=82.1968, R=195.7311, W=155.3118, AB=236.0135, AG=128.5
    AL  =average.weighted(M34,$I$6,R34,$N$6,W34,$S$6,AB34,$X$6,AG34,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AL34; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: AL=169.635582
    H  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | F:G="-" | I="-" | L:N="-" | Q:S="-" | V:X="-" | AA:AC="-" | AF:AH="-" | AK:AL="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR$1214,'Source IGME estimates'!$AJ$4:$AJ$1214=$B$4,'Source IGME estimates'!$AN$4:$AN$1214="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ$1214="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=16.41863
    C  =filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6.901305
    D:E,J:K,O:P,T:U,Y:Z,AD:AE,AI:AJ  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=16.40373151, E=15.04703191, J=2.260086969, K=2.391106504, O=21.78535393, P=19.00735577, T=42.60944145, U=43.26835034, Y=21.05430178, Z=15.20588462, AD=44.58616812, AE=34.48289849, AI=26.4950288, AJ=23.11799205
    H  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | F:G="-" | I="-" | L:N="-" | Q:S="-" | V:X="-" | AA:AC="-" | AF:AH="-" | AK:AL="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD$1227,'Source IGME estimates'!$AV$4:$AV$1227=$B$4,'Source IGME estimates'!$AZ$4:$AZ$1227="Under 5 years",'Source IGME estimates'!$BC$4:$BC$1227="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14275
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.05956250073
    D:E,J:K,O:P,T:U,Y:Z,AD:AE,AI:AJ  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.1233363271, E=0.1233363271, J=0.03275488361, K=0.03275488361, O=0.146210429, P=0.146210429, T=0.2196362961, U=0.2196362961, Y=0.146210429, Z=0.146210429, AD=0.2196362961, AE=0.2196362961, AI=0.1651464183, AJ=0.1651464183
    H  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" [note] | B="-" | D:E="-" | G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AJ="-" | AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!AV$4:AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="All ages",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=49.56886625
    F  =filter('Source MAP estimates'!$H$4:$H$7787,'Source MAP estimates'!$B$4:$B$7787=$B$4,'Source MAP estimates'!$C$4:$C$7787="",'Source MAP estimates'!$G$4:$G$7787="2021")   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=50.97210534
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in L38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=34.6583, Q=66.8041, V=49.15, AA=80.8304, AF=39.0917
    AK  =average.weighted(L38,$I$6,Q38,$N$6,V38,$S$6,AA38,$X$6,AF38,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AK38; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: AK=56.84111276
    H  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:G,I:AG  entered values: B=0.45, C=0.45, D=0, E=0.1, F=0, G=0, I=0.3, J=0, K=0.1, L=0.5, M=0.1, N=0.3, O=0, P=0.1, Q=0.5, R=0.1, S=0.3, T=0, U=0.1, V=0.5, W=0.1, X=0.3, Y=0, Z=0.1, AA=0.5, AB=0.1, AC=0.3, AD=0, AE=0.1, AF=0.5, AG=0.1  fmt 0%
    AH:AL  =average.weighted(I42,$I$6,N42,$N$6,S42,$S$6,X42,$X$6,AC42,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AH42; the stored result is all the export keeps  fmt 0%
        values: AH=0.3, AI=0, AJ=0.1, AK=0.5, AL=0.1
    H  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D="-" | F:G="-" | I:J="-" | L:O="-" | Q:R="-" | AH:AI="-" | AK:AL="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=152.1356093
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | I:J="-" | L:O="-" | Q:R="-" | AH:AI="-" | AK:AL="-"
    B:G  =iferror(B29/$C$29-1,"-")   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=1.475596304, C=0, D=1.550533056, E=1.292903455, F=-, G=-
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D="-" | F:G="-" | I:J="-" | L:O="-" | Q:R="-" | AH:AI="-" | AK:AL="-"
    C  =sumproduct(B45:G45,B42:G42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=0.7933086821
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D="-" | F:G="-" | I:J="-" | L:O="-" | Q:R="-" | AH:AI="-" | AK:AL="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=272.8261089
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:D="-" | F:G="-"
    I,N,S,X,AC,AH  =I27/$B$27-1   <- as written in I49  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.2206985957, N=0.3277357256, S=0.2882652678, X=-0.05707048865, AC=0.3343447921, AH=0.2018620718
    J,O,T,Y,AD,AI  =iferror(J29/$D$29-1,"-")   <- as written in J49  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.8658718733, O=0.2094099001, T=1.698169101, Y=0.34112781, AD=2.021949393, AI=0.6406396601
    K,P,U,Z,AE,AJ  =iferror(K29/$E$29-1,"-")   <- as written in K49  (pattern 3 of 5 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.8418493751, P=0.3319788642, U=2.081369746, Z=0.09222266868, AE=1.02089834, AJ=0.5725635355
    L,Q,V,AA,AF,AK  =L38/$F$38-1   <- as written in L49  (pattern 4 of 5 in this row)  fmt "+"0%;"-"0%;
        values: L=-0.3200535907, Q=0.3106011524, V=-0.03574710771, AA=0.5857771513, AF=-0.2330766065, AK=0.1151415539
    M,R,W,AB,AG,AL  =M34/$G$34-1   <- as written in M49  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: M=-0.391215986, R=0.4496667111, W=0.1503044039, AB=0.7480150795, AG=-0.04827504481, AL=0.256392348
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:D="-" | F:G="-"
    I,N,S,X,AC,AH  =sumproduct(I49:M49,I42:M42)   <- as written in I50  fmt "+"0%;"-"0%;
        values: I=-0.3495429102, N=0.3317858514, S=0.2917734415, X=0.3597912039, AC=0.08102746389, AH=0.2010249868
    J:M,O:R,T:W,Y:AB,AD:AG  EMPTY (no value, no formula)
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:D="-" | F:G="-"
    I,N,S,X,AC  entered values: I=-0.2, N=-0.2, S=-0.4, X=-0.5, AC=-0.5  fmt 0%
    AH  =average.weighted(I51,$I$6,N51,$N$6,S51,$S$6,X51,$X$6,AC51,$AC$6)   <- Google-only formula recovered from the export wrapper, as in AH51; the stored result is all the export keeps  fmt 0%
        values: AH=-0.3510126686
    J:M,O:R,T:W,Y:AB,AD:AG  EMPTY (no value, no formula)
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:D="-" | F:G="-"
    I,N,S,X,AC,AH  =$C$47*(1+I50*(1+I51))   <- as written in I52  fmt #,##0
        values: I=196.5345633, N=345.2419832, S=320.5881566, X=321.906326, AC=283.8793128, AH=308.4197315
    J:M,O:R,T:W,Y:AB,AD:AG  EMPTY (no value, no formula)
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:G="-" | I:AL="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=0.2111986131
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:G="-" | K:M="-" | P:R="-" | U:W="-" | Z:AB="-" | AE:AL="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03864185504
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.02234084658
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt "+"0%;"-"0%;
        values: D=0.01333333333
    I,N,S,X,AC  =(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"))/(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2019.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$…   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: I=-0.02252766116, N=0.003052293431, S=-0.02817090916, X=-0.05199176769, AC=-0.05464854335
    J,O,T,Y,AD  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-INDEX(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),3)-INDEX(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in J57; the stored result is all the export keeps  (pattern 5 of 5 in this row)
        values: J=-, O=-, T=-, Y=-, AD=-
    H  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:G="-" | K:M="-" | P:R="-" | U:W="-" | Z:AB="-" | AE:AL="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.0384862435
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.03525912406
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.3486842105
    I,N,S,X,AC  =(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5"))/(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$…   <- Google-only formula recovered from the export wrapper, as in I58; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: I=-0.02400342767, N=-0.02923232571, S=-0.04884552217, X=-0.042459523, AC=-0.04756649618
    J,O,T,Y,AD  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-INDEX(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-INDEX(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in J58; the stored result is all the export keeps  (pattern 5 of 5 in this row)
        values: J=-, O=-, T=-, Y=-, AD=-
    H  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:G="-" | K:M="-" | P:R="-" | U:W="-" | Z:AB="-" | AE:AL="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04088393199
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    I:J,N:O,S:T,X:Y,AC:AD  =iferror((filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2022.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$S975="2022.5"))/(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=I$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates…   <- Google-only formula recovered from the export wrapper, as in I59; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: I=-, J=-, N=-, O=-, S=-, T=-, X=-, Y=-, AC=-, AD=-
    H  EMPTY (no value, no formula)
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | D:E="-" | G="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AL="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03871371695
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=0.02083158206
    F  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in F60; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: F=0.02895079455
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in L60; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt "+"0%;"-"0%;
        values: L=0.02587568672, Q=0.02533234128, V=0.03595114371, AA=0.03103777226, AF=0.02575410671
    M,R,W,AB,AG  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2018")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2017")-1   <- Google-only formula recovered from the export wrapper, as in M60; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: M=-0.04383457829, R=-0.04749692987, W=-0.04202167955, AB=-0.04296451132, AG=-0.04640741922
    H  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | D:E="-" | G="-" | I:K="-" | N:P="-" | S:U="-" | X:Z="-" | AC:AE="-" | AH:AL="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.01754141686
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.08977993267
    F  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in F61; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: F=-0.09202880836
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in L61; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt "+"0%;"-"0%;
        values: L=-0.08929355038, Q=-0.09048691362, V=-0.09426632808, AA=-0.09128274311, AF=-0.09297264187
    M,R,W,AB,AG  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2019")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2018")-1   <- Google-only formula recovered from the export wrapper, as in M61; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: M=0.02758074074, R=0.02624504851, W=0.02519761443, AB=0.02645046333, AG=0.02569587678
    H  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D:E="-" | G="-" | I:K="-" | M:P="-" | R:U="-" | W:Z="-" | AB:AE="-" | AG:AL="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    F  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in F62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.033142005
    L,Q,V,AA,AF  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in L62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: L=0.0350103727, Q=0.03199953296, V=0.0322543235, AA=0.03301233199, AF=0.03160773259
    H  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate" | D:F="-" | H:R="-" | AH:AL="-"
    B:C  entered values: B=2013, C=2019
[66] A="Year of most recent input into malaria mortality estimate" | B:C="Unknown" [note] | D:F="-" | H:R="-" | AH:AL="-"
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note] | C="-" | I="-" | L:N="-" | Q:R="-" | AH="-" | AK:AL="-"
    B,D:E  =B29/$C$29-1   <- as written in B69  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1.475596304, D=1.550533056, E=1.292903455
    J,O,T,Y,AD,AI  =J29/$D$29-1   <- as written in J69  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.8658718733, O=0.2094099001, T=1.698169101, Y=0.34112781, AD=2.021949393, AI=0.6406396601
    K,P,U,Z,AE,AJ  =K29/$E$29-1   <- as written in K69  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.8418493751, P=0.3319788642, U=2.081369746, Z=0.09222266868, AE=1.02089834, AJ=0.5725635355
    F:H,S,V:X,AA:AC,AF:AG  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note] | C="-" | I="-" | L:N="-" | Q:R="-" | AH="-" | AK:AL="-"
    B,D:E  =B35/$C$35-1   <- as written in B70  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1.379061641, D=1.376902848, E=1.180316898
    J,O,T,Y,AD,AI  =J35/$D$35-1   <- as written in J70  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.8622211679, O=0.3280730616, T=1.597545652, Y=0.2835068514, AD=1.718050347, AI=0.6151830321
    K,P,U,Z,AE,AJ  =K35/$E$35-1   <- as written in K70  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.8410911522, P=0.2631963491, U=1.875540545, Z=0.0105570793, AE=1.291674444, AJ=0.5363822038
    F:H,S,V:X,AA:AC,AF:AG  EMPTY (no value, no formula)
[71] A="Difference" | I="-" | L:N="-" | Q:R="-" | AK:AL="-"
    B:F,J:K,O:P,T:U,Y:Z,AD:AE,AH:AJ  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.09653466236, C=-, D=-0.1736302082, E=-0.1125865564, F=0, J=0.003650705403, K=0.0007582229155, O=0.1186631615, P=-0.06878251512, T=-0.1006234492, U=-0.2058292012, Y=-0.05762095854, Z=-0.08166558938, AD=-0.3038990461, AE=0.2707761045, AH=-, AI=-0.02545662798, AJ=-0.03618133163
    G:H,S,V:X,AA:AC,AF:AG  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:G29,B42:G42)/sumproduct(B27:G27,B42:G42)   <- as written in B74  fmt 0.00%
        values: B=0.1529605209
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  entered values: B=0.75  fmt #,##0.00
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0.00%
        values: B=0.2676809115
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78  fmt #,##0.00
        values: B=0.75
```
