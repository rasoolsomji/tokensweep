# Mozambique

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | I="Subnational burden analysis"
[4] A="Location" | B="Mozambique" | I="Nampula"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="DHS (2022-23)" | E="MAP (2021)" | F="LBD (2017/2019)" | G="COMSA (2019-20)" | I="DHS (2022-23)" | J="MAP (2021)" | K="LBD (2017/2019)" | L="COMSA (2019-20)"
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D="-" | F:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=27422.79487
    E  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="",'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=27854.07256
    J  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975=I$4,'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=9444.324858
    H  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0
    J  =$C9/$C$8*J$8   <- as written in J9  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=0
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=474.7722155
    J  =$C10/$C$8*J$8   <- as written in J10  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=163.5100674
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<1 year",'Source GBD estimates'!$AY$4:$AY975="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5055.623232
    J  =$C11/$C$8*J$8   <- as written in J11  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=1741.140842
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5287.689743
    J  =$C12/$C$8*J$8   <- as written in J12  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=1821.063824
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:G="-" | I="-" | K:L="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16130.51322
    C,J  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=10818.08519, J=3725.714733
    H  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:G="-" | I="-" | K:L="-"
    C,J  =C8-C14   <- as written in C15  fmt #,##0
        values: C=16604.70968, J=5718.610125
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D="-" | G="-" | I="-" | L="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="All ages",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=32050.39793
    E  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="",'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: E=31247.86678
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=30409.3613
    J  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975=I$4,'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=31689.09019
    K  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in K17; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: K=38521.6285
    H  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:E="-" | G="-" | I="-" | L="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="<5 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=83207.62432
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=77590.1687
    J  =($C18/$C$17)*J$17   <- as written in J18  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=82269.61541
    K  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in K18; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=98288.8007
    H  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | G="-" | I="-" | L="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="5-14 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=34974.13668
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=32643.2266
    J  =($C19/$C$17)*J$17   <- as written in J19  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=34579.8693
    K  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=I$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in K19; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=41351.4192
    H  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:G="-" | I:L="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="All ages",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.2305329049
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | E:G="-" | J:L="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="<5 years",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.2651045703
    D  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.323
    I  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.547
    H  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:C="-" | E:F="-" | J:K="-"
    D  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.351
    I  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.422
[24] A="2-10 malaria prevalence rate" | B:D="-" | G="-" | I="-" | L="-"
    E  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="",'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: E=0.2735483221
    F  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.263811302
    J  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975=I$4,'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: J=0.2835905431
    K  =filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975=I$4,'Source LBD estimates'!$CA$4:$CA975="2019")   <- Google-only formula recovered from the export wrapper, as in K24; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.348567407
    H  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:J="-" | L="-"
    C  =(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<28 days",'Source GBD estimates'!$R$4:$R975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=802.3442209
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | E="-" | J="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt #,##0
        values: B=41.91758108
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt #,##0
        values: C=37.304164
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt #,##0
        values: D=36
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt #,##0
        values: F=49.27123
    G  =80-23   <- as written in G27  (pattern 5 of 8 in this row)  fmt #,##0
        values: G=57
    I  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)-array_constrain(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt #,##0
        values: I=46
    K  =(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in K27; the stored result is all the export keeps  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=48.769022
    L  =85-15   <- as written in L27  (pattern 8 of 8 in this row)  fmt #,##0
        values: L=70
    H  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:L="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<28 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=202.9676363
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | E:F="-" | J:K="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=14.27384
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9.342638
    D,G,I,L  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10.10126838, G=12.54, I=17.8233215, L=12.32
    H  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | E:F="-" | J:K="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="1 to 59 months",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3423
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="0-6 days",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.2529682784
    D  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.2805907882
    G,L  entered values: G=0.22, L=0.176  fmt 0%
    I  =(((I22/$C$22-1)*0.5)+1)*$C$30   <- as written in I30  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.3874635108
    H  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:G="-" | I:L="-"
    C  =filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=1316.602727
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | E="-" | J="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=68.08371642
    C  =filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=62.21506
    D  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: D=60
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: F=73.780337
    G,L  entered values: G=80, L=85  fmt #,##0
    I  =array_constrain(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1,1)   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: I=72
    K  =filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=I$4,'Source LBD estimates'!$N$4:$N975="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in K33; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: K=72.76751
    H  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | G="-" | I:J="-" | L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=208.8749323
    F  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=173.492
    K  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in K34; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=301.2899
    H  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | E:G="-" | J:L="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=14.27384
    C  =filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9.774227
    D,I  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10.55820685, I=17.49559885
    H  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | E:G="-" | J:L="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="Under 5 years",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.20315
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.1586468932
    D,I  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.1759701141, I=0.2429944284
    H  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" | B="-" | D="-" | F:G="-" | I="-" | K:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!AV$4:AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="All ages",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=88.25378977
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=89.18712944
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in J38; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=154.4187
    H  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:G,I:L  entered values: B=0.35, C=0.35, D=0.2, E=0, F=0, G=0.1, I=0.2, J=0.4, K=0.1, L=0.3  fmt 0%
    H  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D:G="-" | I:L="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=208.8749323
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | I:L="-"
    B:G  =iferror(B29/$C$29-1,"-")   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=0.5278168757, C=0, D=0.08120087458, E=-, F=-, G=0.3422333178
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:G="-" | I:L="-"
    C  =sumproduct(B45:G45,B42:G42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=0.2351994132
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:G="-" | I:L="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=258.0021938
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:G="-"
    I,L  =I29/D29-1   <- as written in I49  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=0.764463712, L=-0.01754385965
    J  =J38/E38-1   <- as written in J49  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=0.7314011671
    K  =K34/F34-1   <- as written in K49  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: K=0.7366212851
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:G="-"
    I  =sumproduct(I49:L49,I42:L42)   <- as written in I50  fmt "+"0%;"-"0%;
        values: I=0.5138521798
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:G="-"
    I  entered values: I=-0.3  fmt 0%
[52] B:G="-"
    A  entered values: A=3
    I  =$C$47*(1+I50*(1+I51))   <- as written in I52  fmt #,##0
        values: I=350.8046866
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:G="-" | I:L="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=-0.0501885976
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:G="-" | J:L="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03096418927
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.02376558992
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.4173913043
    I  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.6438356164
    H  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:G="-" | J:L="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03299712918
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.0805091498
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.4626865672
    I  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in I58; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.1153846154
    H  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:G="-" | I:L="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.03390929004
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | F:G="-" | L="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.02618711056
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=0.327709663
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.03233830846
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.3547817972
    I  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2))/(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.2742424242
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in J60; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=0.3536778519
    K  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2018")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2017")-1   <- Google-only formula recovered from the export wrapper, as in K60; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.02625917434
    H  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | F:G="-" | L="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.01890906081
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.0638462929
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.1696658098
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=-0.08174133375
    I  =iferror((index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1))/(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(I$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=0.1419624217
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in J61; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.08146545622
    K  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2019")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=I$4,'Source LBD estimates'!$AH$4:$AH975="2018")-1   <- Google-only formula recovered from the export wrapper, as in K61; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: K=0.04238565895
    H  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D="-" | F:G="-" | I="-" | K:L="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.1675136627
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=I$4,'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in J62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.1666967796
    H  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate"
    B:C  entered values: B=2012, C=2015
[66] A="Year of most recent input into malaria mortality estimate"
    B:C  entered values: B=2020, C=2010
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note]
    B,D  =B29/$C$29-1   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5278168757, D=0.08120087458
    I  =I29/$D$29-1   <- as written in I69  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: I=0.764463712
    C,E:H  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note]
    B,D  =B35/$C$35-1   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.46035487, D=0.08020888474
    I  =I35/$D$35-1   <- as written in I70  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: I=0.657061573
    C,E:H  EMPTY (no value, no formula)
[71] A="Difference"
    B,D,I  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.0674620057, D=-0.0009919898417, I=-0.107402139
    C,E:H  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:G29,B42:G42)/sumproduct(B27:G27,B42:G42)   <- as written in B74  fmt 0.00%
        values: B=0.2840438006
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  entered values: B=0.75  fmt #,##0.00
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0.00%
        values: B=0.4970766511
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78  fmt #,##0.00
        values: B=0.75
```
