# South Sudan

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | G="Subnational burden analysis"
[4] A="Location" | B="South Sudan" | G="Northern Bahr El Ghazal"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2021)" | D="MAP (2021)" | E="LBD (2017/2019)" | G="MAP (2021)" | H="LBD (2017/2019)"
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=7457.541571
    D  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="",'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=7559.198528
    G  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975=G$4,'Source MAP estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=135.1060122
    F  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0
    G  =$C9/$C$8*G$8   <- as written in G9  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=0
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=404.4213834
    G  =$C10/$C$8*G$8   <- as written in G10  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=7.326779186
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<1 year",'Source GBD estimates'!$AY$4:$AY975="2021")-C10   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2652.199751
    G  =$C11/$C$8*G$8   <- as written in G11  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=48.04909613
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-sum(C9:C11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2433.31595
    G  =$C12/$C$8*G$8   <- as written in G12  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=44.0836449
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:E="-" | H="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4928.763138
    C,G  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5489.937084, G=99.45952022
    F  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:E="-" | H="-"
    C,G  =C8-C14   <- as written in C15  fmt #,##0
        values: C=1967.604487, G=35.64649198
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="All ages",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=26572.09989
    D  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="",'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in D17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: D=26698.46783
    E  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=23557.4188
    G  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975=G$4,'Source MAP estimates'!$O$4:$O975="2021")*100   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: G=17641.04819
    H  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=G$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: H=17455.8959
    F  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="<5 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=70024.86165
    E  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=59115.4381
    G  =($C18/$C$17)*G$17   <- as written in G18  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=46489.06048
    H  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=G$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: H=43804.1596
    F  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D="-"
    C  =filter('Source GBD estimates'!$BV$4:$BV975,'Source GBD estimates'!$BP$4:$BP975=$B$4,'Source GBD estimates'!$BR$4:$BR975="5-14 years",'Source GBD estimates'!$BU$4:$BU975="2021")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=29369.73005
    E  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=25049.5246
    G  =($C19/$C$17)*G$17   <- as written in G19  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19498.37707
    H  =filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975=G$4,'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: H=18561.5367
    F  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:E="-" | G:H="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="All ages",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C21; the stored result is all the export keeps  fmt 0%
        values: C=0.2035568521
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | D:E="-" | G:H="-"
    C  =filter('Source GBD estimates'!$CG$4:$CG975,'Source GBD estimates'!$CA$4:$CA975=$B$4,'Source GBD estimates'!$CC$4:$CC975="<5 years",'Source GBD estimates'!$CF$4:$CF975="2021")/100000   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  fmt 0%
        values: C=0.2346713437
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:E="-" | G:H="-"
[24] A="2-10 malaria prevalence rate" | B:C="-"
    D  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="",'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.2508103095
    E  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.202328785
    G  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975=G$4,'Source MAP estimates'!$W$4:$W975="2021")/100   <- Google-only formula recovered from the export wrapper, as in G24; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.131689119
    H  =filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975=G$4,'Source LBD estimates'!$CA$4:$CA975="2019")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.127800943
    F  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:E="-" | G="-"
    C  =(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<28 days",'Source GBD estimates'!$R$4:$R975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C26; the stored result is all the export keeps  fmt #,##0
        values: C=2083.015632
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | D="-" | G="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=59.26505161
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=87.505217
    E  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=70.570309
    H  =(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=G$4,'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=G$4,'Source LBD estimates'!$N$4:$N975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: H=101.620755
    F  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | G:H="-"
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<28 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")-filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<28 days",'Source GBD estimates'!$G$4:$G975="2021"))*100000   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  fmt #,##0
        values: C=331.5711376
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=12.70518
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=14.002626
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="1 to 59 months",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.25462
    C  =(filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="0-6 days",'Source GBD estimates'!$AY$4:$AY975="2021")-filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="7-27 days",'Source GBD estimates'!$AY$4:$AY975="2021"))/(filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="0-6 days",'Source GBD estimates'!$R$4:$R975="2021")-filter('Source GBD estimates'!$S$4:$S…   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1591784202
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:E="-" | G:H="-"
    C  =filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  fmt #,##0
        values: C=3057.196835
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | D="-" | G="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=98.7726034
    C  =filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=128.645205
    E  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=104.787277
    H  =filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975=G$4,'Source LBD estimates'!$N$4:$N975="Under 5")*1000   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: H=150.732211
    F  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D="-" | G="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=351.3933146
    E  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in E34; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=234.5571
    H  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=G$4,'Source LBD estimates'!$AH$4:$AH975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in H34; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=148.8568
    F  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=12.70518
    C  =filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15.056693
[36] A="Fraction of under-5 all-cause mortality due to malaria" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="Under 5 years",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15516
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$S$4:$S975,'Source GBD estimates'!$M$4:$M975=$B$4,'Source GBD estimates'!$O$4:$O975="<5 years",'Source GBD estimates'!$R$4:$R975="2021")   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.114939709
[38] A="All-ages malaria mortality rate per 100,000 people per year" [note] | B="-" | E="-" | H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!AV$4:AV975="All ages",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="All ages",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=77.10027722
    D  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=82.26331117
    G  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2021")   <- Google-only formula recovered from the export wrapper, as in G38; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=35.1173
    F  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:E,G:H  entered values: B=0.5, C=0.5, D=0, E=0, G=0.9, H=0.1  fmt 0%
    F  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2021" [note] | B="-" | D:E="-" | G:H="-"
    C  =filter('Source GBD estimates'!$AZ$4:$AZ975,'Source GBD estimates'!$AT$4:$AT975=$B$4,'Source GBD estimates'!$AV$4:$AV975="<5 years",'Source GBD estimates'!$AY$4:$AY975="2021")/filter('Source GBD estimates'!$H$4:$H975,'Source GBD estimates'!$C$4:$C975=$B$4,'Source GBD estimates'!$E$4:$E975="<5 years",'Source GBD estimates'!$G$4:$G975="2021")*100000   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt #,##0
        values: C=351.3933146
[45] A="Percentage difference in national malaria burden between GBD 2021 and data source (by data source)" | G:H="-"
    B:E  =iferror(B29/$C$29-1, "-")   <- as written in B45  fmt 0%
        values: B=-0.09265733442, C=0, D=-, E=-
[46] A="Percent adjustment to GBD 2021 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:E="-" | G:H="-"
    C  =sumproduct(B45:E45,B42:E42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=-0.04632866721
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:E="-" | G:H="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=335.1137307
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:E="-"
    G  =G38/D38-1   <- as written in G49  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: G=-0.5731110321
    H  =H34/E34-1   <- as written in H49  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.3653707349
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | B:E="-"
    G  =sumproduct(G49:H49,G42:H42)   <- as written in G50  fmt "+"0%;"-"0%;
        values: G=-0.5523370024
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:E="-"
    G  entered values: G=-0.7  fmt 0%
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:E="-"
    G  =$C$47*(1+G50*(1+G51))   <- as written in G52  fmt #,##0
        values: G=279.5850166
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:E="-" | G:H="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=0.5336704963
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=0.001135294963
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.06216451781
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=0.001026242576
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.03689934815
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:E="-" | G:H="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "+"0%;"-"0%;
        values: B=0.001334690813
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: C=-
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | E="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.1544116224
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.08232905702
    D  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: D=-0.02840478216
    G  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in G60; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt "+"0%;"-"0%;
        values: G=-0.05597644324
    H  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=G$4,'Source LBD estimates'!$AH$4:$AH975="2018")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=G$4,'Source LBD estimates'!$AH$4:$AH975="2017")-1   <- Google-only formula recovered from the export wrapper, as in H60; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: H=-0.03611926555
    F  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | E="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.07633934492
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=-0.07068306718
    D  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: D=-0.01450304215
    G  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in G61; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt "+"0%;"-"0%;
        values: G=-0.01494802273
    H  =filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=G$4,'Source LBD estimates'!$AH$4:$AH975="2019")/filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975=G$4,'Source LBD estimates'!$AH$4:$AH975="2018")-1   <- Google-only formula recovered from the export wrapper, as in H61; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: H=0.03200204103
    F  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | E="-" | H="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    D  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in D62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: D=-0.1128874826
    G  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975=G$4,'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in G62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: G=-0.1114635806
    F  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate"
    B:C  entered values: B=2006, C=2010
[66] A="Year of most recent input into malaria mortality estimate" | B:C="Unknown" [note]
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note]
    B  =B29/$C$29-1   <- as written in B69  fmt 0%
        values: B=-0.09265733442
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note]
    B  =B35/$C$35-1   <- as written in B70  fmt 0%
        values: B=-0.1561772562
[71] A="Difference"
    B  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.06351992177
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:E29,B42:E42)/sumproduct(B27:E27,B42:E42)   <- as written in B74  fmt 0%
        values: B=0.1819701378
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  =0.75   <- as written in B75
        values: B=0.75
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0%
        values: B=0.3184477411
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78
        values: B=0.75
```
