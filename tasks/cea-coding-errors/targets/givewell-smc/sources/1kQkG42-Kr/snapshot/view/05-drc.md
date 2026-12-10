# DRC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | H="Subnational burden analysis"
[4] A="Location" | B="Democratic Republic of the Congo" | H="Haut-Katanga" | K="Haut-Lomami" | N="Lualaba" | Q="Tanganyika" | T="Weighted average"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="DHS (2023)" [note] | E="MAP (2021)" | F="LBD (2017/2019)" | H="DHS (2023)" [note] | I="MAP (2021)" | J="LBD (2017/2019)" | K="DHS (2023)" [note] | L="MAP (2021)" | M="LBD (2017/2019)" | N="DHS (2023)" [note] | O="MAP (2021)" | P="LBD (2017/2019)" | Q="DHS (2023)" [note] | R="MAP (2021)" | S="LBD (2017/2019)" | T="DHS (2023)" [note] | U="MAP (2021)" | V="LBD (2017/2019)"
[6] A="Population, 2019 estimate" [note] | B:F="-" | T:V="-"
    H,K,N,Q  entered values: H=5378000, K=3444000, N=2993000, Q=3570000  fmt #,##0
    I:J,L:M,O:P  EMPTY (no value, no formula)
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=62358.60893
    E  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="",'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=63039.51762
    I,L,O,R  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975=H$4,'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=3606.861328, L=3139.898451, O=2286.275665, R=3272.299487
    U  =sum(R8,O8,L8,I8)   <- as written in U8  (pattern 4 of 4 in this row)  fmt #,##0
        values: U=12305.33493
    G  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0
    I,L,O,R  =$C9/$C$8*I$8   <- as written in I9  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=0, L=0, O=0, R=0
    U  =sum(R9,O9,L9,I9)   <- as written in U9  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=0
    G  EMPTY (no value, no formula)
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=2849.055252
    I,L,O,R  =$C10/$C$8*I$8   <- as written in I10  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=164.7911553, L=143.4564421, O=104.4559172, R=149.5056128
    U  =sum(R10,O10,L10,I10)   <- as written in U10  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=562.2091274
    G  EMPTY (no value, no formula)
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<1 year",'Source GBD estimates'!$AY$4:$AY975="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=19554.8827
    I,L,O,R  =$C11/$C$8*I$8   <- as written in I11  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=1131.066767, L=984.6330274, O=716.9475588, R=1026.152342
    U  =sum(R11,O11,L11,I11)   <- as written in U11  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=3858.799695
    G  EMPTY (no value, no formula)
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=25412.44566
    I,L,O,R  =$C12/$C$8*I$8   <- as written in I12  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=1469.871908, L=1279.574707, O=931.7054549, R=1333.530916
    U  =sum(R12,O12,L12,I12)   <- as written in U12  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=5014.682986
    G  EMPTY (no value, no formula)
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=68831.09435
    C,I,L,O,R,U  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=47816.38361, I=2765.72983, L=2407.664177, O=1753.108931, R=2509.188871, U=9435.691809
    G  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C,I,L,O,R,U  =C8-C14   <- as written in C15  fmt #,##0
        values: C=14542.22532, I=841.1314978, L=732.2342743, O=533.1667341, R=763.1106157, U=2869.643122
    G  EMPTY (no value, no formula)
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D="-" | H="-" | K="-" | N="-" | Q="-" | T="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="All ages",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=29724.03347
    E  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="",'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=30189.85108
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: F=31709.9409
    I,L,O,R  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975=H$4,'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: I=27139.29675, L=32507.6757, O=34327.35528, R=33359.51768
    J,M,P,S  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=30763.8873, M=35675.5699, P=32294.8284, S=35583.0934
    U:V  =average.weighted(I17,$H$6,L17,$K$6,O17,$N$6,R17,$Q$6)   <- Google-only formula recovered from the export wrapper, as in U17; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: U=31182.76409, V=33279.48739
    G  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="<5 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=83305.67948
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=87613.9147
    I,L,O,R,U  =($C18/$C$17)*I$17   <- as written in I18  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=76061.60041, L=91107.21852, O=96207.12005, R=93494.62247, U=87393.97206
    J,M,P,S  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=84999.988, M=98570.8658, P=89229.9466, S=98315.3551
    V  =average.weighted(J18,$H$6,M18,$K$6,P18,$N$6,S18,$Q$6)   <- Google-only formula recovered from the export wrapper, as in V18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: V=91950.53917
    G  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | H="-" | K="-" | N="-" | Q="-" | T="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="5-14 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=34167.68785
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=35739.4879
    I,L,O,R,U  =($C19/$C$17)*I$17   <- as written in I19  (pattern 3 of 5 in this row)  fmt #,##0
        values: I=31196.5407, L=37367.47629, O=39459.19255, R=38346.66611, U=35844.49435
    J,M,P,S  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=H$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=34673.2144, M=40209.0499, P=36398.7, S=40104.822
    V  =average.weighted(J19,$H$6,M19,$K$6,P19,$N$6,S19,$Q$6)   <- Google-only formula recovered from the export wrapper, as in V19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: V=37508.48479
    G  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:F="-" | H:V="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="All ages",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.256061128
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="<5 years",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.2993242893
    D,H,K,N,Q  entered values: D=0.328, H=0.205, K=0.442, N=0.502, Q=0.448  fmt 0%
    T  =average.weighted(H22,$H$6,K22,$K$6,N22,$N$6,Q22,$Q$6)   <- Google-only formula recovered from the export wrapper, as in T22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.3722186545
    G  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:F="-" | H:V="-"
[24] A="2-10 malaria prevalence rate" | B:D="-" | H="-" | K="-" | N="-" | Q="-" | T="-"
    E  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="",'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: E=0.3159516161
    F  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.327982309
    I,L,O,R  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975=H$4,'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: I=0.2572834241, L=0.3371822017, O=0.3642485493, R=0.3429645831
    J,M,P,S  =filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975=H$4,'Source LBD estimates'!$CA$4:$CA975="2019")   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: J=0.299652305, M=0.36574187, P=0.348325299, S=0.355509435
    U:V  =average.weighted(I24,$H$6,L24,$K$6,O24,$N$6,R24,$Q$6)   <- Google-only formula recovered from the export wrapper, as in U24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: U=0.3158599433, V=0.336876919
    G  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-"
    C  =(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<28 days",'Source GBD estimates'!$R$4:$R975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=768.7541846
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=51.90908498
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=36.095833
    D  =92-24   <- as written in D27  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=68
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: F=56.491819
    H,K,N,Q  =(array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1))/(array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS est…   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: H=71.31707317, K=71.31707317, N=71.31707317, Q=71.31707317
    J,M,P,S  =(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: J=67.458108, M=68.948411, P=60.934531, S=71.164844
    T,V  =average.weighted(H27,$H$6,K27,$K$6,N27,$N$6,Q27,$Q$6)   <- Google-only formula recovered from the export wrapper, as in T27; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: T=71.31707317, V=67.38274791
    G  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:V="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<28 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=336.9377944
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19.50181
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15.768006
    D,H,K,N,Q,T  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=31.23138874, H=26.33259604, K=38.70722363, N=41.84004074, Q=39.02050534, T=35.06368708
    G  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | P="-" | R:S="-" | U:V="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="1 to 59 months",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.29771
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="0-6 days",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.4382906801
    D,H,K,N,Q,T  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.4592851285, H=0.3692327079, K=0.5427483477, N=0.5866763578, Q=0.5471411487, T=0.4916590869
    G,O  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:V="-"
    C  =filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=1213.516196
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | E="-" | I="-" | L="-" | O="-" | R="-" | U="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=78.15375365
    C  =filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=57.839462
    D  entered values: D=92  fmt #,##0
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: F=81.905943
    H,K,N,Q  =(array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1))/(array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1))*$D$33   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: H=99.39285714, K=99.39285714, N=99.39285714, Q=99.39285714
    J,M,P,S  =filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=H$4,'Source LBD estimates'!$N$4:$N975="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=97.549987, M=96.228258, P=92.199955, S=100.295292
    T,V  =average.weighted(H33,$H$6,K33,$K$6,N33,$N$6,Q33,$Q$6)   <- Google-only formula recovered from the export wrapper, as in T33; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: T=99.39285714, V=96.85034829
    G  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=352.6089462
    F  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=316.5966
    J,M,P,S  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in J34; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=242.9953, M=225.3141, P=292.2934, S=370.0466
    V  =average.weighted(J34,$H$6,M34,$K$6,P34,$N$6,S34,$Q$6)   <- Google-only formula recovered from the export wrapper, as in V34; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: V=278.1092617
    G  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19.50181
    C  =filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=16.764022
    D,H,K,N,Q,T  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=28.01274867, H=24.32992972, K=35.76343285, N=38.65799061, Q=36.05288863, T=32.39699728
    G  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:S="-" | U:V="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="Under 5 years",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.20368
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.2905679771
    D,H,K,N,Q,T  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.3044863986, H=0.2447854948, K=0.3598189436, N=0.3889413356, Q=0.3627311828, T=0.3259489485
    G  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" | B="-" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:T="-" | V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!AV$4:AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="All ages",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=69.27367043
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=67.23537314
    I,L,O,R  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=42.5279, L=49.9526, O=62.6749, R=74.678
    U  =average.weighted(I38,$H$6,L38,$K$6,O38,$N$6,R38,$Q$6)   <- Google-only formula recovered from the export wrapper, as in U38; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: U=55.56959612
    G  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:F,H:V  entered values: B=0.4, C=0.4, D=0.2, E=0, F=0, H=0.1, I=0.8, J=0.1, K=0.1, L=0.8, M=0.1, N=0.1, O=0.8, P=0.1, Q=0.1, R=0.8, S=0.1, T=0.1, U=0.8, V=0.1  fmt 0%
    G  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D:F="-" | H:M="-" | T:V="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=352.6089462
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | H:M="-" | T:V="-"
    B:F  =iferror(B29/$C$29-1,"-")   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=0.2367962062, C=0, D=0.980680927, E=-, F=-
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:F="-" | H:M="-" | T:V="-"
    C  =sumproduct(B45:F45,B42:F42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=0.2908546679
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:F="-" | H:M="-" | T:V="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=455.1669041
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:F="-"
    H,K,N,Q,T  =iferror(H29/$D$29-1,"-")   <- as written in H49  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.1568547828, K=0.2393692752, N=0.3396791633, Q=0.249400264, T=0.1227066259
    I,L,O,R,U  =I38/$E$38-1   <- as written in I49  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.3674772963, L=-0.2570488172, O=-0.06782847967, R=0.1106951075, U=-0.1735065409
    J,M,P,S,V  =J34/$F$34-1   <- as written in J49  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.2324765964, M=-0.2883243219, P=-0.0767639324, S=0.1688268288, V=-0.1215658609
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:F="-"
    H,K,N,Q,T  =sumproduct(H49:J49,H42:J42)   <- as written in H50  fmt "+"0%;"-"0%;
        values: H=-0.332914975, K=-0.2105345584, N=-0.02797126064, Q=0.1303787953, T=-0.1386911562
    I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:F="-"
    H,K,N,Q  entered values: H=-0.5, K=-0.5, N=-0.5, Q=-0.5  fmt "+"0%;"-"0%;
    T  =average.weighted(H51,$H$6,K51,$K$6,N51,$N$6,Q51,$Q$6)   <- Google-only formula recovered from the export wrapper, as in T51; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: T=-0.5
    I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:F="-"
    H,K,N,Q,T  =$C$47*(1+H50*(1+H51))   <- as written in H52  fmt #,##0
        values: H=379.4009649, K=407.2527226, N=448.8011081, Q=484.8389605, T=423.603092
    I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:F="-" | H:V="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=0.1725235794
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:V="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04414238238
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.09256759396
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.2830188679
    H,K,N,Q  =(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,is…   <- Google-only formula recovered from the export wrapper, as in H57; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.180952381, K=-0.180952381, N=-0.180952381, Q=-0.180952381
    G  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:F="-" | I:J="-" | L:M="-" | O:P="-" | R:V="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03941079055
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.07175116871
    D  =iferror(D27/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.1052631579
    H,K,N,Q  =iferror(H27/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))-1,"-")   <- Google-only formula recovered from the export wrapper, as in H58; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.1707317073, K=-0.1707317073, N=-0.1707317073, Q=-0.1707317073
    G  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:F="-" | H:V="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04100453951
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | F="-" | T:V="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.1158907597
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.03166105546
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=-0.05141757732
    H,K,N,Q  =iferror(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1)/index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2)-1,"-")   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-, K=-, N=-, Q=-
    I,L,O,R  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.05058646986, L=-0.05331845667, O=-0.04604085645, R=-0.05153692764
    J,M,P,S  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2018")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2017")-1   <- Google-only formula recovered from the export wrapper, as in J60; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.1010975452, M=-0.100984373, P=-0.1011109815, S=-0.1010834218
    G  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | F="-" | T:V="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03705992641
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.0352788149
    D  =iferror(D22/(INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1)/100)-1,"-")   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=0.06493506494
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=-0.05042290537
    H,K,N,Q  =iferror(H22/(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search("Katanga",'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1)/100)-1,"-")   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.4730077121, K=0.1362467866, N=0.2904884319, Q=0.1516709512
    I,L,O,R  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.05058724514, L=-0.05042467285, O=-0.0501557944, R=-0.05018461355
    J,M,P,S  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2019")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=H$4,'Source LBD estimates'!$AH$4:$AH975="2018")-1   <- Google-only formula recovered from the export wrapper, as in J61; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.0326585565, M=-0.03294021, P=-0.03271950615, S=-0.03281127401
    G  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D="-" | F="-" | H="-" | J:K="-" | M:N="-" | P:Q="-" | S:V="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.1210949183
    I,L,O,R  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=H$4,'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.1210146751, L=-0.121777445, O=-0.121594131, R=-0.1221711883
    G  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate" | D:F="-" | H:V="-"
    B:C  entered values: B=2010, C=2018
[66] A="Year of most recent input into malaria mortality estimate" | D:F="-" | H:V="-"
    B:C  entered values: B=1989, C=1993
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note] | C="-" | E:F="-"
    B,D  =B29/$C$29-1   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2367962062, D=0.980680927
    H,K,N,Q,T  =H29/$D$29-1   <- as written in H69  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.1568547828, K=0.2393692752, N=0.3396791633, Q=0.249400264, T=0.1227066259
    G,I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note] | C="-" | E:F="-"
    B,D  =B35/$C$35-1   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1633133147, D=0.6710040509
    H,K,N,Q,T  =H35/$D$35-1   <- as written in H70  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.131469389, K=0.2766841724, N=0.380014188, Q=0.287017174, T=0.1565090472
    G,I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[71] A="Difference"
    B:F,H,K,N,Q,T  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.07348289152, C=-, D=-0.3096768761, E=-, F=-, H=0.02538539379, K=0.0373148972, N=0.04033502464, Q=0.03761690994, T=0.03380242125
    G,I:J,L:M,O:P,R:S  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:F29,B42:F42)/sumproduct(B27:F27,B42:F42)   <- as written in B74  fmt 0.00%
        values: B=0.4170775344
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  =0.75   <- as written in B75  fmt #,##0.00
        values: B=0.75
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0.00%
        values: B=0.7298856851
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78  fmt #,##0.00
        values: B=0.75
```
