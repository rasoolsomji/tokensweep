# Burkina Faso

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | H="Subnational burden analysis"
[4] A="Location" | B="Burkina Faso" | H="Cascades" | K="Hauts-Bassins" | N="Centre-Sud" | Q="Centre" | T="Plateau Central" | W="Centre-Nord" | Z="Weighted average"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="DHS (2021)" | E="MAP (2021)" | F="LBD (2017/2019)" | H="DHS (2021)" | I="MAP (2021)" | J="LBD (2017/2019)" | K="DHS (2021)" | L="MAP (2021)" | M="LBD (2017/2019)" | N="DHS (2021)" | O="MAP (2021)" | P="LBD (2017/2019)" | Q="DHS (2021)" | R="MAP (2021)" | S="LBD (2017/2019)" | T="DHS (2021)" | U="MAP (2021)" | V="LBD (2017/2019)" | W="DHS (2021)" | X="MAP (2021)" | Y="LBD (2017/2019)" | Z="DHS (2021)" | AA="MAP (2021)" | AB="LBD (2017/2019)"
[6] A="Population, 2024 estimate" [note] | B:F="-" | Z:AB="-"
    H,K,N,Q,T,W  entered values: H=944950, K=2572566, N=872845, Q=3623784, T=1096483, W=2134352  fmt #,##0
    I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="All ages",'Source GBD estimates'!$AY$4:$AY983="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=35962.56024
    E  =filter('Source MAP estimates'!$AF$4:$AF983,'Source MAP estimates'!$Z$4:$Z983=$B$4,'Source MAP estimates'!$AA$4:$AA983="",'Source MAP estimates'!$AE$4:$AE983="2021")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=36324.3433
    I,L,O,R,U,X  =filter('Source MAP estimates'!$AF$4:$AF983,'Source MAP estimates'!$Z$4:$Z983=$B$4,'Source MAP estimates'!$AA$4:$AA983=H$4,'Source MAP estimates'!$AE$4:$AE983="2021")   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=1320.644564, L=4094.80403, O=1620.914827, R=1684.988246, U=1137.872637, X=2083.97627
    AA  =X8+U8+R8+O8+L8+I8   <- as written in AA8  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=11943.20057
    G  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="0-6 days",'Source GBD estimates'!$AY$4:$AY983="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0
    I,L,O,R,U,X  =$C9/$C$8*I$8   <- as written in I9  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=0, L=0, O=0, R=0, U=0, X=0
    AA  =X9+U9+R9+O9+L9+I9   <- as written in AA9  (pattern 3 of 3 in this row)  fmt #,##0
        values: AA=0
    G  EMPTY (no value, no formula)
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="7-27 days",'Source GBD estimates'!$AY$4:$AY983="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=948.4930113
    I,L,O,R,U,X  =$C10/$C$8*I$8   <- as written in I10  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=34.83128373, L=107.9982343, O=42.75074898, R=44.44065063, U=30.01077334, X=54.96374325
    AA  =X10+U10+R10+O10+L10+I10   <- as written in AA10  (pattern 3 of 3 in this row)  fmt #,##0
        values: AA=314.9954342
    G  EMPTY (no value, no formula)
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="<1 year",'Source GBD estimates'!$AY$4:$AY983="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=6831.516516
    I,L,O,R,U,X  =$C11/$C$8*I$8   <- as written in I11  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=250.8721595, L=777.8567814, O=307.9120713, R=320.0835801, U=216.1524558, X=395.8761059
    AA  =X11+U11+R11+O11+L11+I11   <- as written in AA11  (pattern 3 of 3 in this row)  fmt #,##0
        values: AA=2268.753154
    G  EMPTY (no value, no formula)
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=13027.13703
    I,L,O,R,U,X  =$C12/$C$8*I$8   <- as written in I12  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=478.3924613, L=1483.308554, O=587.1628557, R=610.3729165, U=412.1848575, X=754.9029953
    AA  =X12+U12+R12+O12+L12+I12   <- as written in AA12  (pattern 3 of 3 in this row)  fmt #,##0
        values: AA=4326.32464
    G  EMPTY (no value, no formula)
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF983,'Source IGME estimates'!$X$4:$X983=$B$4,'Source IGME estimates'!$AE$4:$AE983="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=15391.61377
    C,I,L,O,R,U,X,AA  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=20807.14656, I=764.0959046, L=2369.16357, O=937.825676, R=974.8971473, U=658.3480866, X=1205.742844, AA=6910.073228
    G  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C,I,L,O,R,U,X,AA  =C8-C14   <- as written in C15  fmt #,##0
        values: C=15155.41368, I=556.5486594, L=1725.64046, O=683.089151, R=710.0910987, U=479.5245504, X=878.2334256, AA=5033.127346
    G  EMPTY (no value, no formula)
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-" | Z="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV983,'Source GBD estimates'!$BP$4:$BP983=$B$4,'Source GBD estimates'!$BR$4:$BR983="All ages",'Source GBD estimates'!$BU$4:$BU983="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=37758.0656
    E  =filter('Source MAP estimates'!$P$4:$P983,'Source MAP estimates'!$J$4:$J983=$B$4,'Source MAP estimates'!$K$4:$K983="",'Source MAP estimates'!$O$4:$O983="2021")*100   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=29300.33402
    F  =filter('Source LBD estimates'!$AX$4:$AX983,'Source LBD estimates'!$AR$4:$AR983=B$4,'Source LBD estimates'!$AS$4:$AS983="2019",'Source LBD estimates'!$AT$4:$AT983="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: F=23616.819
    I,L,O,R,U,X  =filter('Source MAP estimates'!$P$4:$P983,'Source MAP estimates'!$J$4:$J983=$B$4,'Source MAP estimates'!$K$4:$K983=H$4,'Source MAP estimates'!$O$4:$O983="2021")*100   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: I=27417.70756, L=25612.56424, O=32608.65462, R=25195.06218, U=31167.62665, X=31666.16626
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$BJ$4:$BJ983,'Source LBD estimates'!$BC$4:$BC983=$B$4,'Source LBD estimates'!$BD$4:$BD983=H$4,'Source LBD estimates'!$BE$4:$BE983="2019",'Source LBD estimates'!$BF$4:$BF983="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=24801.4208, M=22984.0715, P=18921.5465, S=12133.6745, V=20200.5587, Y=24694.3448
    AA:AB  =average.weighted(I17,$H$6,L17,$K$6,O17,$N$6,R17,$Q$6,U17,$T$6,X17,$W$6)   <- Google-only formula recovered from the export wrapper, as in AA17; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: AA=27863.42502, AB=19378.02732
    G  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-" | Z="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV983,'Source GBD estimates'!$BP$4:$BP983=$B$4,'Source GBD estimates'!$BR$4:$BR983="<5 years",'Source GBD estimates'!$BU$4:$BU983="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=98651.77857
    F  =filter('Source LBD estimates'!$AX$4:$AX983,'Source LBD estimates'!$AR$4:$AR983=B$4,'Source LBD estimates'!$AS$4:$AS983="2019",'Source LBD estimates'!$AT$4:$AT983="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=55592.3264
    I,L,O,R,U,X,AA  =($C18/$C$17)*I$17   <- as written in I18  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=71635.17442, L=66918.81525, O=85197.73786, R=65827.99346, U=81432.71521, X=82735.26656, AA=72799.71555
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$BJ$4:$BJ983,'Source LBD estimates'!$BC$4:$BC983=$B$4,'Source LBD estimates'!$BD$4:$BD983=H$4,'Source LBD estimates'!$BE$4:$BE983="2019",'Source LBD estimates'!$BF$4:$BF983="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=58380.7956, M=54102.8835, P=44539.9861, S=28561.8141, V=47550.6906, Y=58128.7462
    AB  =average.weighted(J18,$H$6,M18,$K$6,P18,$N$6,S18,$Q$6,V18,$T$6,Y18,$W$6)   <- Google-only formula recovered from the export wrapper, as in AB18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: AB=45614.50977
    G  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-" | Z="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV983,'Source GBD estimates'!$BP$4:$BP983=$B$4,'Source GBD estimates'!$BR$4:$BR983="5-14 years",'Source GBD estimates'!$BU$4:$BU983="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=40895.62741
    F  =filter('Source LBD estimates'!$AX$4:$AX983,'Source LBD estimates'!$AR$4:$AR983=B$4,'Source LBD estimates'!$AS$4:$AS983="2019",'Source LBD estimates'!$AT$4:$AT983="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=24739.5093
    I,L,O,R,U,X,AA  =($C19/$C$17)*I$17   <- as written in I19  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=29696.02216, L=27740.87781, O=35318.31858, R=27288.6828, U=33757.54627, X=34297.51276, AA=30178.77717
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$BJ$4:$BJ983,'Source LBD estimates'!$BC$4:$BC983=$B$4,'Source LBD estimates'!$BD$4:$BD983=H$4,'Source LBD estimates'!$BE$4:$BE983="2019",'Source LBD estimates'!$BF$4:$BF983="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=25980.4244, M=24076.6824, P=19821.0341, S=12710.482, V=21160.8477, Y=25868.2582
    AB  =average.weighted(J19,$H$6,M19,$K$6,P19,$N$6,S19,$Q$6,V19,$T$6,Y19,$W$6)   <- Google-only formula recovered from the export wrapper, as in AB19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: AB=20299.21501
    G  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:F="-" | H:AB="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG983,'Source GBD estimates'!$CA$4:$CA983=$B$4,'Source GBD estimates'!$CC$4:$CC983="All ages",'Source GBD estimates'!$CF$4:$CF983="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.274554949
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG983,'Source GBD estimates'!$CA$4:$CA983=$B$4,'Source GBD estimates'!$CC$4:$CC983="<5 years",'Source GBD estimates'!$CF$4:$CF983="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: C=0.3160646641
    D  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.28
    H,K,N,T,W  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: H=0.122, K=0.145, N=0.412, T=0.445, W=0.235
    Q  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search("Regions : Centre (including Ouagadougou) (L1)",'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in Q22; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: Q=0.121
    Z  =average.weighted(H22,$H$6,K22,$K$6,N22,$N$6,Q22,$Q$6,T22,$T$6,W22,$W$6)   <- Google-only formula recovered from the export wrapper, as in Z22; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: Z=0.202392857
    G  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:C="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    D  =array_constrain(filter('Source DHS estimates'!$S$4:$S983,'Source DHS estimates'!$S$4:$S983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.14
    H,K,N,T,W  =array_constrain(filter('Source DHS estimates'!$S$4:$S983,'Source DHS estimates'!$S$4:$S983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: H=0.055, K=0.066, N=0.147, T=0.199, W=0.129
    Q  =array_constrain(filter('Source DHS estimates'!$S$4:$S983,'Source DHS estimates'!$S$4:$S983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search("Regions : Centre (including Ouagadougou) (L1)",'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in Q23; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: Q=0.049
    Z  =average.weighted(H23,$H$6,K23,$K$6,N23,$N$6,Q23,$Q$6,T23,$T$6,W23,$W$6)   <- Google-only formula recovered from the export wrapper, as in Z23; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.09081090069
    G  EMPTY (no value, no formula)
[24] A="2-10 malaria prevalence rate" | B:D="-" | H="-" | K="-" | N="-" | Q="-" | T="-" | W="-" | Z="-"
    E  =filter('Source MAP estimates'!$X$4:$X983,'Source MAP estimates'!$R$4:$R983=$B$4,'Source MAP estimates'!$S$4:$S983="",'Source MAP estimates'!$W$4:$W983="2021")/100   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: E=0.2311823884
    F  =filter('Source LBD estimates'!$BU$4:$BU983,'Source LBD estimates'!$BO$4:$BO983=B$4,'Source LBD estimates'!$BP$4:$BP983="2019")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.175682091
    I,L,O,R,U,X  =filter('Source MAP estimates'!$X$4:$X983,'Source MAP estimates'!$R$4:$R983=$B$4,'Source MAP estimates'!$S$4:$S983=H$4,'Source MAP estimates'!$W$4:$W983="2021")/100   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: I=0.2150636248, L=0.1902231388, O=0.268385375, R=0.1835478525, U=0.2486739503, X=0.2524863551
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$CF$4:$CF983,'Source LBD estimates'!$BY$4:$BY983=$B$4,'Source LBD estimates'!$BZ$4:$BZ983=H$4,'Source LBD estimates'!$CA$4:$CA983="2019")   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: J=0.190943426, M=0.168017869, P=0.12335837, S=0.06976151, V=0.13550224, Y=0.178624479
    AA:AB  =average.weighted(I24,$H$6,L24,$K$6,O24,$N$6,R24,$Q$6,U24,$T$6,X24,$W$6)   <- Google-only formula recovered from the export wrapper, as in AA24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: AA=0.2137437391, AB=0.1336566045
    G  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-"
    C  =(filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="<5 years",'Source GBD estimates'!$R$4:$R983="2021")-filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="<28 days",'Source GBD estimates'!$R$4:$R983="2021"))/(filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=$B$4,'Source GBD estimates'!$E$4:$E983="<5 years",'Source GBD estimates'!$G$4:$G983="2021")-filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=$B$4,'Source GBD estimates'!$E$4:$E983="<28 days",'Source GBD estimates'!$G$4:$G983="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=1517.121493
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-" | X="-" | AA="-"
    B  =filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Under-five mortality rate",'Source IGME estimates'!$I$4:$I983="2021-06")-filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I983="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt #,##0
        values: B=56.29355309
    C  =(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2021")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt #,##0
        values: C=67.618516
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt #,##0
        values: D=30
    F  =(filter('Source LBD estimates'!$G$4:$G983,'Source LBD estimates'!$B$4:$B983=B$4,'Source LBD estimates'!$D$4:$D983="Under 5")-filter('Source LBD estimates'!$G$4:$G983,'Source LBD estimates'!$B$4:$B983=B$4,'Source LBD estimates'!$D$4:$D983="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt #,##0
        values: F=79.566474
    H,K,N,T,W  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt #,##0
        values: H=36, K=40, N=32, T=27, W=37
    J,M,P,S,V,Y  =(filter('Source LBD estimates'!$Q$4:$Q983,'Source LBD estimates'!$K$4:$K983=$B$4,'Source LBD estimates'!$L$4:$L983=H$4,'Source LBD estimates'!$N$4:$N983="Under 5")-filter('Source LBD estimates'!$Q$4:$Q983,'Source LBD estimates'!$K$4:$K983=$B$4,'Source LBD estimates'!$L$4:$L983=H$4,'Source LBD estimates'!$N$4:$N983="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt #,##0
        values: J=94.389734, M=78.404372, P=64.554605, S=52.060243, V=70.06538, Y=84.145877
    Q  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search("Regions : Centre (including Ouagadougou) (L1)",'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search("Regions : Centre (including Ouagadougou) (L1)",'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in Q27; the stored result is all the export keeps  (pattern 7 of 8 in this row)  fmt #,##0
        values: Q=21
    Z,AB  =average.weighted(H27,$H$6,K27,$K$6,N27,$N$6,Q27,$Q$6,T27,$T$6,W27,$W$6)   <- Google-only formula recovered from the export wrapper, as in Z27; the stored result is all the export keeps  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=31.08297294, AB=70.45967708
    G  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:AB="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")-filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=B$4,'Source GBD estimates'!$AV$4:$AV983="<28 days",'Source GBD estimates'!$AY$4:$AY983="2021"))/(filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=B$4,'Source GBD estimates'!$E$4:$E983="<5 years",'Source GBD estimates'!$G$4:$G983="2021")-filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=B$4,'Source GBD estimates'!$E$4:$E983="<28 days",'Source GBD estimates'!$G$4:$G983="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=492.1448398
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ983="2021")-filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="Neonatal",'Source IGME estimates'!$AQ$4:$AQ983="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20.20148
    C  =(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2021")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=22.177791
    D,H,K,N,Q,T,W,Z  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9.176588683, H=8.092959334, K=9.464299281, N=11.95601817, Q=4.710116241, T=10.54513046, W=10.46335408, Z=8.269940098
    G  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD983,'Source IGME estimates'!$AV$4:$AV983=$B$4,'Source IGME estimates'!$AZ$4:$AZ983="1 to 59 months",'Source IGME estimates'!$BC$4:$BC983="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.35167
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")-filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="0-6 days",'Source GBD estimates'!$AY$4:$AY983="2021")-filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="7-27 days",'Source GBD estimates'!$AY$4:$AY983="2021"))/(filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="<5 years",'Source GBD estimates'!$R$4:$R983="2021")-filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="0-6 days",'Source GBD estimates'!$R$4:$R983="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.3243938222
    D  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.3058862894
    H,K,N,Q,T,W,Z  =(((H22/$C$22-1)*0.5)+1)*$C$30   <- as written in H30  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2248044259, K=0.236607482, N=0.3736255678, Q=0.2242912496, T=0.3905603874, W=0.2827933536, Z=0.266060139
    G  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:AB="-"
    C  =filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="<5 years",'Source GBD estimates'!$R$4:$R983="2021")/filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=$B$4,'Source GBD estimates'!$E$4:$E983="<5 years",'Source GBD estimates'!$G$4:$G983="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=2137.912133
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-" | X="-" | AA="-"
    B  =filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Under-five mortality rate",'Source IGME estimates'!$I$4:$I983="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt #,##0
        values: B=81.40611685
    C  =filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt #,##0
        values: C=95.580322
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt #,##0
        values: D=48
    F  =(filter('Source LBD estimates'!$G$4:$G983,'Source LBD estimates'!$B$4:$B983=B$4,'Source LBD estimates'!$D$4:$D983="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt #,##0
        values: F=105.99645
    H,K,N,T,W  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt #,##0
        values: H=78, K=61, N=52, T=47, W=59
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$Q$4:$Q983,'Source LBD estimates'!$K$4:$K983=$B$4,'Source LBD estimates'!$L$4:$L983=H$4,'Source LBD estimates'!$N$4:$N983="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt #,##0
        values: J=129.844228, M=104.965046, P=89.101896, S=69.046664, V=92.587867, Y=109.906782
    Q  =array_constrain(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search("Regions : Centre (including Ouagadougou) (L1)",'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in Q33; the stored result is all the export keeps  (pattern 7 of 8 in this row)  fmt #,##0
        values: Q=39
    Z,AB  =average.weighted(H33,$H$6,K33,$K$6,N33,$N$6,Q33,$Q$6,T33,$T$6,W33,$W$6)   <- Google-only formula recovered from the export wrapper, as in Z33; the stored result is all the export keeps  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=52.8955686, AB=93.98050816
    G  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")/filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=B$4,'Source GBD estimates'!$E$4:$E983="<5 years",'Source GBD estimates'!$G$4:$G983="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=506.6924117
    F  =filter('Source LBD estimates'!$AA$4:$AA983,'Source LBD estimates'!$U$4:$U983=B$4,'Source LBD estimates'!$V$4:$V983="2019")*100000   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=419.9202
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$AM$4:$AM983,'Source LBD estimates'!$AF$4:$AF983=$B$4,'Source LBD estimates'!$AG$4:$AG983=H$4,'Source LBD estimates'!$AH$4:$AH983="2019")*100000   <- Google-only formula recovered from the export wrapper, as in J34; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=313.181, M=409.4655, P=492.1278, S=80.3808, V=299.2228, Y=287.2698
    AB  =average.weighted(J34,$H$6,M34,$K$6,P34,$N$6,S34,$Q$6,V34,$T$6,Y34,$W$6)   <- Google-only formula recovered from the export wrapper, as in AB34; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: AB=267.7976254
    G  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ983="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20.20148
    C  =filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=23.177464
    D,H,K,N,Q,T,W,Z  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt 0
        values: D=10.72712206, H=12.81095287, K=10.54484699, N=14.19455903, Q=6.390854219, T=13.41121189, W=12.18998534, Z=10.28208233
    G  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:Y="-" | AA:AB="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD983,'Source IGME estimates'!$AV$4:$AV983=$B$4,'Source IGME estimates'!$AZ$4:$AZ983="Under 5 years",'Source IGME estimates'!$BC$4:$BC983="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.24201
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")/filter('Source GBD estimates'!$S$4:$S983,'Source GBD estimates'!$M$4:$M983=$B$4,'Source GBD estimates'!$O$4:$O983="<5 years",'Source GBD estimates'!$R$4:$R983="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.2370033847
    D,H,K,N,Q,T,W,Z  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.2234817095, H=0.1642429855, K=0.1728663441, N=0.272972289, Q=0.1638680569, T=0.2853449339, W=0.206609921, Z=0.1943845695
    G  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:Z="-" | AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!AV$4:AV983="All ages",'Source GBD estimates'!$AY$4:$AY983="2021")/filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=$B$4,'Source GBD estimates'!$E$4:$E983="All ages",'Source GBD estimates'!$G$4:$G983="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=157.999889
    E  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2021")   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=150.0572173
    I,L,O,R,U,X  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2021")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=108.7602, L=155.8363, O=173.7576, R=37.7046, U=117.3515, X=112.3483
    AA  =average.weighted(I38,$H$6,L38,$K$6,O38,$N$6,R38,$Q$6,U38,$T$6,X38,$W$6)   <- Google-only formula recovered from the export wrapper, as in AA38; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=103.1957051
    G  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:F,H:AB  entered values: B=0.4, C=0.4, D=0.2, E=0, F=0, H=0.2, I=0.7, J=0.1, K=0.2, L=0.7, M=0.1, N=0.2, O=0.7, P=0.1, Q=0.2, R=0.7, S=0.1, T=0.2, U=0.7, V=0.1, W=0.2, X=0.7, Y=0.1, Z=0.2, AA=0.7, AB=0.1  fmt 0%
    G  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D:F="-" | H:AB="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ983,'Source GBD estimates'!$AT$4:$AT983=$B$4,'Source GBD estimates'!$AV$4:$AV983="<5 years",'Source GBD estimates'!$AY$4:$AY983="2021")/filter('Source GBD estimates'!$H$4:$H983,'Source GBD estimates'!$C$4:$C983=$B$4,'Source GBD estimates'!$E$4:$E983="<5 years",'Source GBD estimates'!$G$4:$G983="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=506.6924117
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | E:F="-" | H:AB="-"
    B:D  =B29/$C$29-1   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=-0.08911216631, C=0, D=-0.5862262079
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:F="-" | H:AB="-"
    C  =sumproduct(B45:F45,B42:F42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=-0.1528901081
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:F="-" | H:AB="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=429.2241541
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:F="-"
    H,K,N,Q,T,W,Z  =H29/$D$29-1   <- as written in H49  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.118086294, K=0.03135267445, N=0.3028826487, Q=-0.4867247074, T=0.1491340436, W=0.1402226302, Z=-0.09880017685
    I,L,O,R,U,X,AA  =I38/$E$38-1   <- as written in I49  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.2752084708, L=0.03851252745, O=0.1579423045, R=-0.7487318459, U=-0.2179549767, X=-0.2512969251, AA=-0.3122909583
    J,M,P,S,V,Y,AB  =J34/$F$34-1   <- as written in J49  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.2541892483, M=-0.02489687326, P=0.1719555287, S=-0.8085807732, V=-0.2874293735, Y=-0.3158943056, AB=-0.3622654367
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:F="-"
    H,K,N,Q,T,W,Z  =sumproduct(H49:J49,H42:J42)   <- as written in H50  fmt "+"0%;"-"0%;
        values: H=-0.2416821132, K=0.03073961678, N=0.1883316957, Q=-0.7023153109, T=-0.1514846123, W=-0.1794527521, Z=-0.2745902498
    I:J,L:M,O:P,R:S,U:V,X:Y  EMPTY (no value, no formula)
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:F="-"
    H,K,N,Q,T,W  entered values: H=-0.2, K=-0.2, N=-0.2, Q=-0.2, T=-0.2, W=-0.2  fmt "+"0%;"-"0%;
    Z  =average.weighted(H51,$H$6,K51,$K$6,N51,$N$6,Q51,$Q$6,T51,$T$6,W51,$W$6)   <- Google-only formula recovered from the export wrapper, as in Z51; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: Z=-0.2
    I:J,L:M,O:P,R:S,U:V,X:Y  EMPTY (no value, no formula)
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:F="-"
    H,K,N,Q,T,W,Z  =$C$47*(1+H50*(1+H51))   <- as written in H52  fmt #,##0
        values: H=346.2355136, K=439.7795029, N=493.8933644, Q=188.0635979, T=377.2074704, W=367.6037895, Z=334.9355399
    I:J,L:M,O:P,R:S,U:V,X:Y  EMPTY (no value, no formula)
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:F="-" | H:AB="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK983,'Source GBD estimates'!$BE$4:$BE983=B$4,'Source GBD estimates'!$BJ$4:$BJ983="2019")/filter('Source GBD estimates'!$FS$4:$FS983,'Source GBD estimates'!$FM$4:$FM983=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=0.2291311502
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:AB="-"
    B  =filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2020-06")/filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04188509418
    C  =(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2020")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2020"))/(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2019")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=0.007192856889
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.339869281
    H,K,N,Q,T,W  =iferror((index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in H57; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.2173913043, K=-0.2866242038, N=-0.1308411215, Q=-0.05882352941, T=-0.1416666667, W=-0.4294478528
    G  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:AB="-"
    B  =filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2021-06")/filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04209886258
    C  =(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2021")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2021"))/(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2020")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.08995380896
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source DHS estimates'!$D$4:$D983="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,'Source DHS estimates'!$E$4:$E983="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.702970297
    H,K,N,Q,T,W  =iferror((index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H983,'Source DHS estimates'!$H$4:$H983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E983)),'Source DHS estimates'!$D$4:$D983="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F983,'Source DHS estimates'!$F$4:$F983<>"",'Source DHS estimates'!$B$4:$B983=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in H58; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.7142857143, K=-0.6428571429, N=-0.6559139785, Q=-0.34375, T=-0.7378640777, W=-0.6021505376
    G  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:F="-" | H:AB="-"
    B  =filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2022-06")/filter('Source IGME estimates'!$J$4:$J983,'Source IGME estimates'!$B$4:$B983=$B$4,'Source IGME estimates'!$C$4:$C983="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I983="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03875521864
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2022")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2022"))/(filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<5 years",'Source GBD estimates'!$AC$4:$AC983="2021")-filter('Source GBD estimates'!$AD$4:$AD983,'Source GBD estimates'!$X$4:$X983=$B$4,'Source GBD estimates'!$Z$4:$Z983="<28 days",'Source GBD estimates'!$AC$4:$AC983="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | F="-" | Z:AB="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2020")/filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=0.0193224336
    C  =(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2020")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2020"))/(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2019")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=0.1843482202
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),2)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.671009772
    E  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2020")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2019")-1   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt "+"0%;"-"0%;
        values: E=0.1847440084
    H,K,N,Q,T,W  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),2))/(index(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.8064516129, K=-0.7379576108, N=-0.624600639, Q=1.091370558, T=-0.7781456954, W=-0.6706081081
    I,L,O,R,U,X  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2020")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2019")-1   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=0.1906162777, L=0.1882907268, O=0.1895572914, R=0.1861132667, U=0.1906400503, X=0.1927445179
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$AM$4:$AM983,'Source LBD estimates'!$AF$4:$AF983=$B$4,'Source LBD estimates'!$AG$4:$AG983=H$4,'Source LBD estimates'!$AH$4:$AH983="2018")/filter('Source LBD estimates'!$AM$4:$AM983,'Source LBD estimates'!$AF$4:$AF983=$B$4,'Source LBD estimates'!$AG$4:$AG983=H$4,'Source LBD estimates'!$AH$4:$AH983="2017")-1   <- Google-only formula recovered from the export wrapper, as in J60; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.08602458299, M=-0.08665469261, P=-0.08709023805, S=-0.08772855923, V=-0.0863205339, Y=-0.0871598138
    G  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | F="-" | Z:AB="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2021")/filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.008673590162
    C  =(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2021")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2021"))/(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2020")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.1358191567
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),1)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,'Source DHS estimates'!$O$4:$O983="Total",'Source DHS estimates'!$N$4:$N983=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=0.3861386139
    E  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2021")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2020")-1   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt "+"0%;"-"0%;
        values: E=-0.1453472659
    H,K,N,Q,T,W  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),1))/(index(filter('Source DHS estimates'!$Q$4:$Q983,'Source DHS estimates'!$Q$4:$Q983<>"",'Source DHS estimates'!$L$4:$L983=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O983)),'Source DHS estimates'!$N$4:$N983=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.115942029, K=0.06617647059, N=0.7531914894, Q=-0.7063106796, T=2.320895522, W=0.2051282051
    I,L,O,R,U,X  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2021")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2020")-1   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.144989163, L=-0.1454595704, O=-0.1459843359, R=-0.1464217475, U=-0.1444089462, X=-0.1445747631
    J,M,P,S,V,Y  =filter('Source LBD estimates'!$AM$4:$AM983,'Source LBD estimates'!$AF$4:$AF983=$B$4,'Source LBD estimates'!$AG$4:$AG983=H$4,'Source LBD estimates'!$AH$4:$AH983="2019")/filter('Source LBD estimates'!$AM$4:$AM983,'Source LBD estimates'!$AF$4:$AF983=$B$4,'Source LBD estimates'!$AG$4:$AG983=H$4,'Source LBD estimates'!$AH$4:$AH983="2018")-1   <- Google-only formula recovered from the export wrapper, as in J61; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.01034367364, M=-0.01042058131, P=-0.01025905775, S=-0.0103933518, V=-0.0102758745, Y=-0.01026224434
    G  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:AB="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2022")/filter('Source IGME estimates'!$AR$4:$AR983,'Source IGME estimates'!$AJ$4:$AJ983=$B$4,'Source IGME estimates'!$AN$4:$AN983="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ983="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2022")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2022"))/(filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<5 years",'Source GBD estimates'!$AN$4:$AN983="2021")-filter('Source GBD estimates'!$AO$4:$AO983,'Source GBD estimates'!$AI$4:$AI983=$B$4,'Source GBD estimates'!$AK$4:$AK983="<28 days",'Source GBD estimates'!$AN$4:$AN983="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    E  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2022")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983="",'Source MAP estimates'!$G$4:$G983="2021")-1   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: E=-0.01867012497
    I,L,O,R,U,X  =filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2022")/filter('Source MAP estimates'!$H$4:$H983,'Source MAP estimates'!$B$4:$B983=$B$4,'Source MAP estimates'!$C$4:$C983=H$4,'Source MAP estimates'!$G$4:$G983="2021")-1   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.01847826687, L=-0.01843216247, O=-0.01756585036, R=-0.01833463291, U=-0.01907176304, X=-0.01952054459
    G  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate" | D:F="-" | H:AB="-"
    B:C  entered values: B=2013, C=2013
[66] A="Year of most recent input into malaria mortality estimate" | D:F="-" | H:AB="-"
    B:C  entered values: B=2015, C=2013
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note] | C="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:AB="-"
    B,D  =B29/$C$29-1   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.08911216631, D=-0.5862262079
    H,K,N,Q,T,W  =H29/$D$29-1   <- as written in H69  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.118086294, K=0.03135267445, N=0.3028826487, Q=-0.4867247074, T=0.1491340436, W=0.1402226302
    G  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note] | C="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-" | X:AB="-"
    B,D  =B35/$C$35-1   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1283998974, D=-0.5371744702
    H,K,N,Q,T,W  =H35/$D$35-1   <- as written in H70  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=0.1942581435, K=-0.01699198216, N=0.3232401901, Q=-0.4042340354, T=0.2502152789, W=0.1363705267
    G  EMPTY (no value, no formula)
[71] A="Difference"
    B:F,H:AB  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.03928773111, C=-, D=0.0490517377, E=-, F=-, H=0.3123444375, I=-, J=-, K=-0.04834465662, L=-, M=-, N=0.02035754139, O=-, P=-, Q=0.08249067202, R=-, S=-, T=0.1010812353, U=-, V=-, W=-0.00385210348, X=-, Y=-, Z=-, AA=-, AB=-
    G  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:F29,B42:F42)/sumproduct(B27:F27,B42:F42)   <- as written in B74  fmt 0.00%
        values: B=0.3381100408
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  =0.75   <- as written in B75  fmt #,##0.00
        values: B=0.75
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0.00%
        values: B=0.5916925713
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78  fmt #,##0.00
        values: B=0.75
```
