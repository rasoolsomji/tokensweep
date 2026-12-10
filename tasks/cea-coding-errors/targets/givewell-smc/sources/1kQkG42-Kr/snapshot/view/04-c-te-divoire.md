# Côte dIvoire

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | H="Subnational burden analysis"
[4] A="Location" | B="Cote d'Ivoire" | H="Denguele" | K="Savanes" | N="Valle Du Bandama" | Q="Woroba" | T="Zanzan" | W="Weighted average"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="DHS (2021)" | E="MAP (2021)" | F="LBD (2017/2019)" | H="DHS (2021)" | I="MAP (2021)" | J="LBD (2017/2019)" | K="DHS (2021)" | L="MAP (2021)" | M="LBD (2017/2019)" | N="DHS (2021)" | O="MAP (2021)" | P="LBD (2017/2019)" | Q="DHS (2021)" | R="MAP (2021)" | S="LBD (2017/2019)" | T="DHS (2021)" | U="MAP (2021)" | V="LBD (2017/2019)" | W="DHS (2021)" | X="MAP (2021)" | Y="LBD (2017/2019)"
[6] A="Population, 2021 census" [note] | B:F="-" | W:Y="-"
    H,K,N,Q,T  entered values: H=436015, K=2159434, N=1964929, Q=1184813, T=1344865  fmt #,##0
    I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=27762.9321
    E  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="",'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=28113.32889
    I,L,O,R,U  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975=H$4,'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=312.3143726, L=1334.555763, O=1470.865586, R=1348.884839, U=1362.542873
    X  =SUM(U8,R8,O8,L8,I8)   <- as written in X8  (pattern 4 of 4 in this row)  fmt #,##0
        values: X=5829.163434
    G  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0
    I,L,O,R,U  =$C9/$C$8*I$8   <- as written in I9  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=0, L=0, O=0, R=0, U=0
    X  =SUM(U9,R9,O9,L9,I9)   <- as written in X9  (pattern 3 of 3 in this row)  fmt #,##0
        values: X=0
    G  EMPTY (no value, no formula)
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=645.2021212
    I,L,O,R,U  =$C10/$C$8*I$8   <- as written in I10  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=7.258091291, L=31.01467115, O=34.18247009, R=31.34767453, U=31.66508309
    X  =SUM(U10,R10,O10,L10,I10)   <- as written in X10  (pattern 3 of 3 in this row)  fmt #,##0
        values: X=135.4679901
    G  EMPTY (no value, no formula)
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<1 year",'Source GBD estimates'!$AY$4:$AY975="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=4993.697936
    I,L,O,R,U  =$C11/$C$8*I$8   <- as written in I11  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=56.17575378, L=240.0455519, O=264.5634983, R=242.6229122, U=245.0795726
    X  =SUM(U11,R11,O11,L11,I11)   <- as written in X11  (pattern 3 of 3 in this row)  fmt #,##0
        values: X=1048.487289
    G  EMPTY (no value, no formula)
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=7599.218873
    I,L,O,R,U  =$C12/$C$8*I$8   <- as written in I12  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=85.48611746, L=365.2921566, O=402.6026315, R=369.214285, U=372.9527371
    X  =SUM(U12,R12,O12,L12,I12)   <- as written in X12  (pattern 3 of 3 in this row)  fmt #,##0
        values: X=1595.547928
    G  EMPTY (no value, no formula)
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9630.923269
    C,I,L,O,R,U,X  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=13238.11893, I=148.9199625, L=636.3523797, O=701.3485999, R=643.1848717, U=649.6973927, X=2779.503207
    G  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C,I,L,O,R,U,X  =C8-C14   <- as written in C15  fmt #,##0
        values: C=14524.81317, I=163.3944101, L=698.2033833, O=769.5169861, R=705.6999673, U=712.8454803, X=3049.660227
    G  EMPTY (no value, no formula)
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="All ages",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=27178.92702
    E  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="",'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=28509.887
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: F=32875.0334
    I,L,O,R,U  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975=H$4,'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: I=30705.42281, L=23548.93842, O=25201.75453, R=37160.57088, U=36298.58125
    J,M,P,S,V  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=27133.4804, M=25098.1971, P=48964.7198, S=41219.2937, V=35876.1395
    X:Y  =average.weighted(I17,$H$6,L17,$K$6,O17,$N$6,R17,$Q$6,U17,$T$6)   <- Google-only formula recovered from the export wrapper, as in X17; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: X=29140.11969, Y=36576.07527
    G  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="<5 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=73308.84105
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=92819.0573
    I,L,O,R,U,X  =($C18/$C$17)*I$17   <- as written in I18  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=82820.74412, L=63517.79017, O=67975.87762, R=100232.0063, U=97906.98953, X=78598.70264
    J,M,P,S,V  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=76608.4111, M=70862.0117, P=138246.5253, S=116378.1626, V=101292.352
    Y  =average.weighted(J18,$H$6,M18,$K$6,P18,$N$6,S18,$Q$6,V18,$T$6)   <- Google-only formula recovered from the export wrapper, as in Y18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: Y=103268.5439
    G  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="5-14 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=30710.08169
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=37678.9782
    I,L,O,R,U,X  =($C19/$C$17)*I$17   <- as written in I19  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=34694.7487, L=26608.47583, O=28476.02997, R=41988.56587, U=41014.58437, X=32926.07746
    J,M,P,S,V  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=31098.4268, M=28765.7327, P=56119.8095, S=47242.564, V=41118.6284
    Y  =average.weighted(J19,$H$6,M19,$K$6,P19,$N$6,S19,$Q$6,V19,$T$6)   <- Google-only formula recovered from the export wrapper, as in Y19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: Y=41920.84394
    G  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:F="-" | H:Y="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="All ages",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.2075253289
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="<5 years",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.2425503486
    D  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.373
    H,K,N,Q,T  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.378, K=0.304, N=0.236, Q=0.534, T=0.748
    W  =average.weighted(H22,$H$6,K22,$K$6,N22,$N$6,Q22,$Q$6,T22,$T$6)   <- Google-only formula recovered from the export wrapper, as in W22; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.4123597912
    G  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:C="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    D  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.26
    H,K,N,Q,T  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.304, K=0.2, N=0.188, Q=0.399, T=0.443
    W  =average.weighted(H23,$H$6,K23,$K$6,N23,$N$6,Q23,$Q$6,T23,$T$6)   <- Google-only formula recovered from the export wrapper, as in W23; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.2824177403
    G  EMPTY (no value, no formula)
[24] A="2-10 malaria prevalence rate" | B:D="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-"
    E  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="",'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: E=0.2676726726
    F  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.349493949
    I,L,O,R,U  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975=H$4,'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: I=0.2811347906, L=0.1923140854, O=0.2219371327, R=0.378468284, U=0.3687244104
    J,M,P,S,V  =filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975=H$4,'Source LBD estimates'!$CA$4:$CA975="2019")   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: J=0.244682935, M=0.221777686, P=0.662084098, S=0.48214559, V=0.360576214
    X:Y  =average.weighted(I24,$H$6,L24,$K$6,O24,$N$6,R24,$Q$6,U24,$T$6)   <- Google-only formula recovered from the export wrapper, as in X24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: X=0.2705561093, Y=0.4150498449
    G  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-"
    C  =(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<28 days",'Source GBD estimates'!$R$4:$R975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=856.7668471
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-" | X="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=42.30623971
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=39.370529
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=44
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: F=51.047234
    H,K,N,Q,T  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: H=92, K=49, N=43, Q=83, T=47
    J,M,P,S,V  =(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: J=71.242863, M=67.239676, P=47.149612, S=66.075337, V=51.248432
    W,Y  =average.weighted(H27,$H$6,K27,$K$6,N27,$N$6,Q27,$Q$6,T27,$T$6)   <- Google-only formula recovered from the export wrapper, as in W27; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: W=55.28386898, Y=58.69028117
    G  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:Y="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<28 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=294.0009711
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10.55328
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13.489655
    D,H,K,N,Q,T,W  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=19.15889561, H=40.38490488, K=18.94438315, N=14.5562768, Q=45.5933942, T=32.93279768, W=25.61146119
    G  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="1 to 59 months",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2537
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="0-6 days",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.3431516661
    D  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.4354294457
    H,K,N,Q,T,W  =(((H22/$C$22-1)*0.5)+1)*$C$30   <- as written in H30  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.4389663574, K=0.3866200643, N=0.3385180652, Q=0.5493180024, T=0.700697823, W=0.4632718669
    G  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:Y="-"
    C  =filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=1477.956533
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-" | X="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=71.5055237
    C  =filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=68.559583
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=74
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: F=83.169147
    H,K,N,Q,T  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: H=150, K=92, N=71, Q=128, T=60
    J,M,P,S,V  =filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: J=109.876644, M=110.871345, P=73.939106, S=103.996466, V=84.980266
    W,Y  =average.weighted(H33,$H$6,K33,$K$6,N33,$N$6,Q33,$Q$6,T33,$T$6)   <- Google-only formula recovered from the export wrapper, as in W33; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: W=89.69295884, Y=94.5148615
    G  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=304.0176705
    F  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=339.6636
    J,M,P,S,V  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in J34; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=322.3837, M=235.2149, P=245.1368, S=429.9499, V=533.5601
    Y  =average.weighted(J34,$H$6,M34,$K$6,P34,$N$6,S34,$Q$6,V34,$T$6)   <- Google-only formula recovered from the export wrapper, as in Y34; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: Y=332.4583224
    G  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10.55328
    C  =filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=14.16949
    D,H,K,N,Q,T,W  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=19.31526042, H=39.47058376, K=21.32177075, N=14.40758705, Q=42.14876513, T=25.20188771, W=24.90837137
    G  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="Under 5 years",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14151
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.2057013611
    D,H,K,N,Q,T,W  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.2610170327, H=0.2631372251, K=0.2317583777, N=0.2029237613, Q=0.3292872276, T=0.4200314618, W=0.2777070986
    G  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!AV$4:AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="All ages",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=99.64487875
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=102.9021471
    I,L,O,R,U  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=87.94, L=65.3508, O=88.4775, R=128.0516, U=124.0199
    X  =average.weighted(I38,$H$6,L38,$K$6,O38,$N$6,R38,$Q$6,U38,$T$6)   <- Google-only formula recovered from the export wrapper, as in X38; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: X=94.75568702
    G  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:F,H:Y  entered values: B=0.45, C=0.4, D=0.15, E=0, F=0, H=0.2, I=0.7, J=0.1, K=0.2, L=0.7, M=0.1, N=0.2, O=0.7, P=0.1, Q=0.2, R=0.7, S=0.1, T=0.2, U=0.7, V=0.1, W=0.2, X=0.7, Y=0.1  fmt 0%
    G  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D:F="-" | H:M="-" | W:Y="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=304.0176705
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | H:M="-" | W:Y="-"
    B:F  =iferror(B29/$C$29-1,"-")   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=-0.2176760636, C=0, D=0.4202657971, E=-, F=-
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:F="-" | H:M="-" | W:Y="-"
    C  =sumproduct(B45:F45,B42:F42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=-0.03491435907
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:F="-" | H:M="-" | W:Y="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=293.4030884
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:F="-"
    H,K,N,Q,T,W  =iferror(H29/$D$29-1,"-")   <- as written in H49  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: H=1.107893153, K=-0.01119649409, N=-0.2402340355, Q=1.379750645, T=0.7189298565, W=0.3367921468
    I,L,O,R,U,X  =I38/$E$38-1   <- as written in I49  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.1454016998, L=-0.3649228724, O=-0.1401782908, R=0.2444016341, U=0.2052216936, X=-0.07916705634
    J,M,P,S,V,Y  =J34/$F$34-1   <- as written in J49  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.0508735702, M=-0.3075063092, P=-0.2782953487, S=0.2658109376, V=0.5708486279, Y=-0.02121298136
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:F="-"
    H,K,N,Q,T,W  =sumproduct(H49:J49,H42:J42)   <- as written in H50  fmt "+"0%;"-"0%;
        values: H=0.1147100838, K=-0.2884359404, N=-0.1740011455, Q=0.4736123667, T=0.3445260196, W=0.00982019179
    I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:F="-"
    H,K,N,Q,T  entered values: H=-0.5, K=-0.5, N=-0.2, Q=-0.5, T=-0.5  fmt "+"0%;"-"0%;
    W  =average.weighted(H51,$H$6,K51,$K$6,N51,$N$6,Q51,$Q$6,T51,$T$6)   <- Google-only formula recovered from the export wrapper, as in W51; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: W=-0.4168583859
    I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:F="-"
    H,K,N,Q,T,W  =$C$47*(1+H50*(1+H51))   <- as written in H52  fmt #,##0
        values: H=310.2312348, K=251.0890905, N=252.5611096, Q=362.8827539, T=343.9455875, W=295.0832795
    I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:F="-" | H:Y="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=-0.1162790096
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:Y="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03975461633
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.03788985414
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.1666666667
    H,K,N,Q,T  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in H57; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-, K=0.3369565217, N=-0.03773584906, Q=-, T=-0.2252252252
    G  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:Y="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03872686021
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.0704559868
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.3714285714
    H,K,N,Q,T  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in H58; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-, K=-0.6016260163, N=-0.1568627451, Q=-, T=-0.4534883721
    G  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:F="-" | H:Y="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03849275014
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | F="-" | W:Y="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.02479002968
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=0.03870134584
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.04895106848
    H,K,N,Q,T  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2))/(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-, K=-, N=-, Q=-, T=-
    I,L,O,R,U  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=0.05389493114, L=0.05349734455, O=0.06387719676, R=0.05280351873, U=0.05190539293
    J,M,P,S,V  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2018")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2017")-1   <- Google-only formula recovered from the export wrapper, as in J60; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.1016408648, M=-0.103321511, P=-0.1014306066, S=-0.1021720312, V=-0.1009841294
    G  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | F="-" | W:Y="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.05364766182
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.05042472231
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.1012048193
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=-0.05252373159
    H,K,N,Q,T  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1))/(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-, K=-0.2225063939, N=-0.4340527578, Q=-, T=0.3501805054
    I,L,O,R,U  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.05159500065, L=-0.05140632553, O=-0.05210972611, R=-0.05213524133, U=-0.0519653656
    J,M,P,S,V  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2019")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2018")-1   <- Google-only formula recovered from the export wrapper, as in J61; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=0.02608272478, M=0.0262085436, P=0.02573192204, S=0.02608027222, V=0.02573566376
    G  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:Y="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.0955810029
    I,L,O,R,U  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.09820218331, L=-0.09669047663, O=-0.09700093244, R=-0.09679301157, U=-0.09776414914
    G  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate" | D:F="-" | H:Y="-"
    B:C  entered values: B=2020, C=2017
[66] A="Year of most recent input into malaria mortality estimate" | C="Unknown" [note] | D:F="-" | H:Y="-"
    B  entered values: B=2015
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note] | C="-" | X:Y="-"
    B,D  =B29/$C$29-1   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.2176760636, D=0.4202657971
    H,K,N,Q,T,W  =H29/$D$29-1   <- as written in H69  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=1.107893153, K=-0.01119649409, N=-0.2402340355, Q=1.379750645, T=0.7189298565, W=0.3367921468
    E:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note] | C="-" | X:Y="-"
    B,D  =B35/$C$35-1   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.2552110203, D=0.3631584777
    H,K,N,Q,T,W  =H35/$D$35-1   <- as written in H70  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=1.043492187, K=0.1038821268, N=-0.2540826923, Q=1.182148426, T=0.3047656185, W=0.2895695335
    E:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[71] A="Difference"
    B:D,H,K,N,Q,T,W:Y  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.03753495668, C=-, D=-0.05710731941, H=-0.0644009659, K=0.1150786209, N=-0.0138486568, Q=-0.197602219, T=-0.414164238, W=-0.04722261329, X=-, Y=-
    E:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:F29,B42:F42)/sumproduct(B27:F27,B42:F42)   <- as written in B74  fmt 0.00%
        values: B=0.3145669119
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  =0.75   <- as written in B75  fmt #,##0.00
        values: B=0.75
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0.00%
        values: B=0.5504920959
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78  fmt #,##0.00
        values: B=0.75
```
