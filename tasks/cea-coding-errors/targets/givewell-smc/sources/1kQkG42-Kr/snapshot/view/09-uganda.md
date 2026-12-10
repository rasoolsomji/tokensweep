# Uganda

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | H="Subnational burden analysis"
[4] A="Location" | B="Uganda" | H="Karamoja"
[5] A="Data source" [note] | B="UN IGME (2021)" | C="GBD (2022)" [note] | D="DHS (2022)" [note] | E="MAP (2022)" | F="LBD (2017/2019)" | H="UN IGME (2021)" | I="DHS (2022)" [note] | J="MAP (2019)" [note] | K="LBD (2017/2019)" [note]
[8] A="Malaria deaths per year, all-ages" [note] | B="-" | D="-" | F="-" | H:I="-" | K="-"
    C  entered values: C=22579.69234  fmt #,##0
    E  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="",'Source MAP estimates'!$AE$4:$AE975="2022")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=22800.41885
    J  =filter('Source MAP estimates'!$AF$4:$AF975,'Source MAP estimates'!$Z$4:$Z975=$B$4,'Source MAP estimates'!$AA$4:$AA975="Northern",'Source MAP estimates'!$AE$4:$AE975="2019")   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=6280.272202
    G  EMPTY (no value, no formula)
[9] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:F="-" | H:I="-" | K="-"
    C  entered values: C=0  fmt #,##0
    J  =$C9/$C$8*J$8   <- as written in J9  fmt #,##0
        values: J=0
[10] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:F="-" | H:I="-" | K="-"
    C  entered values: C=1011.268041  fmt #,##0
    J  =$C10/$C$8*J$8   <- as written in J10  fmt #,##0
        values: J=281.2721481
[11] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:F="-" | H:I="-" | K="-"
    C  entered values: C=7391.615439  fmt #,##0
    J  =$C11/$C$8*J$8   <- as written in J11  fmt #,##0
        values: J=2055.889702
[12] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:F="-" | H:I="-" | K="-"
    C  =16857.3561325323-sum(C9:C11)   <- as written in C12  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=8454.472652
    J  =$C12/$C$8*J$8   <- as written in J12  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=2351.510763
[14] A="Malaria deaths per year, under 5 years of age" [note] | D:F="-" | H:I="-" | K="-"
    B  =filter('Source IGME estimates'!$AF$4:$AF975,'Source IGME estimates'!$X$4:$X975=$B$4,'Source IGME estimates'!$AE$4:$AE975="2021")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7481.69029
    C,J  =sum(C9:C12)   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=16857.35613, J=4688.672614
    G  EMPTY (no value, no formula)
[15] A="Malaria deaths per year, 5 years of age and older" [note] | B="-" | D:F="-" | H:I="-" | K="-"
    C,J  =C8-C14   <- as written in C15  fmt #,##0
        values: C=5722.336211, J=1591.599588
[17] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | D="-" | H:I="-"
    C  entered values: C=23784.676  fmt #,##0
    E  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="",'Source MAP estimates'!$O$4:$O975="2022")*100   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=25765.97594
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 99 years")*100000   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=26131.0981
    J  =filter('Source MAP estimates'!$P$4:$P975,'Source MAP estimates'!$J$4:$J975=$B$4,'Source MAP estimates'!$K$4:$K975="Northern",'Source MAP estimates'!$O$4:$O975="2019")*100   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=35901.83105
    K  =average(filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Amudat",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Kotido",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Moroto",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 99 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Nakapiripirit",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0…   <- Google-only formula recovered from the export wrapper, as in K17; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=39827.50867
    G  EMPTY (no value, no formula)
[18] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D:E="-" | H:I="-"
    C  entered values: C=59835.017  fmt #,##0
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="0 to 4 years")*100000   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=65696.9269
    J  =($C18/$C$17)*J$17   <- as written in J18  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=90318.09688
    K  =average(filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Amudat",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Kotido",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Moroto",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to 4 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Nakapiripirit",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="0 to…   <- Google-only formula recovered from the export wrapper, as in K18; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=100131.4571
    G  EMPTY (no value, no formula)
[19] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | H:I="-"
    C  entered values: C=25465.65  fmt #,##0
    F  =filter('Source LBD estimates'!$AX$4:$AX975,'Source LBD estimates'!$AR$4:$AR975=B$4,'Source LBD estimates'!$AS$4:$AS975="2019",'Source LBD estimates'!$AT$4:$AT975="5 to 14 years")*100000   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=27460.9957
    J  =($C19/$C$17)*J$17   <- as written in J19  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=38439.18092
    K  =average(filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Amudat",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Kotido",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Moroto",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5 to 14 years"),filter('Source LBD estimates'!$BJ$4:$BJ975,'Source LBD estimates'!$BC$4:$BC975=$B$4,'Source LBD estimates'!$BD$4:$BD975="Nakapiripirit",'Source LBD estimates'!$BE$4:$BE975="2019",'Source LBD estimates'!$BF$4:$BF975="5…   <- Google-only formula recovered from the export wrapper, as in K19; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=41854.46177
    G  EMPTY (no value, no formula)
[21] A="All-ages malaria prevalence rate" | B="-" | D:F="-" | H:K="-"
    C  =18998.401/100000   <- as written in C21  fmt 0%
        values: C=0.18998401
[22] A="Under-5 malaria prevalence rate according to RDT" | B="-" | E:F="-" | H="-" | J:K="-"
    C  =21822.408/100000   <- as written in C22  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.21822408
    D  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.182
    I  =array_constrain(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search("Groups of Admin1 : Karamoja (L1)",'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.457
    G  EMPTY (no value, no formula)
[23] A="Under-5 malaria prevalence rate according to microscopy" | B:C="-" | E:F="-" | H="-" | J:K="-"
    D  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.098
    I  =array_constrain(filter('Source DHS estimates'!$S$4:$S975,'Source DHS estimates'!$S$4:$S975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search("Groups of Admin1 : Karamoja (L1)",'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1,1)/100   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.379
[24] A="2-10 malaria prevalence rate" | B:D="-" | H:I="-"
    E  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="",'Source MAP estimates'!$W$4:$W975="2022")/100   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: E=0.2217961069
    F  =filter('Source LBD estimates'!$BU$4:$BU975,'Source LBD estimates'!$BO$4:$BO975=B$4,'Source LBD estimates'!$BP$4:$BP975="2019")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.223530148
    J  =filter('Source MAP estimates'!$X$4:$X975,'Source MAP estimates'!$R$4:$R975=$B$4,'Source MAP estimates'!$S$4:$S975="Northern",'Source MAP estimates'!$W$4:$W975="2019")/100   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: J=0.3441538614
    K  =average(filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975="Amudat",'Source LBD estimates'!$CA$4:$CA975="2019"),filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975="Kotido",'Source LBD estimates'!$CA$4:$CA975="2019"),filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975="Moroto",'Source LBD estimates'!$CA$4:$CA975="2019"),filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975="Nakapiripirit",'Source LBD estimates'!$CA$4:$CA975="2019"),filter('Source LBD estimates'!$CF$4:$CF975,'Source LBD estimates'!$BY$4:$BY975=$B$4,'Source LBD estimates'!$BZ$4:$BZ975="Abim",'Source LBD estimates'!$CA$4:$CA975="2019"),filter('Source LBD est…   <- Google-only formula recovered from the export wrapper, as in K24; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.3936083759
    G  EMPTY (no value, no formula)
[26] A="1-59 month all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:J="-"
    C  =(82588.3376522997-28240.1805378281-6204.95968775565)/((82588.3376522997/(1119.98446509771/100000))-(28240.1805378281/(92196.9758827273/100000))-(6204.95968775565/(6832.20424472745/100000)))*100000   <- as written in C26  fmt #,##0
        values: C=663.8050009
[27] A="1-59 month all-cause probability of death, per 1,000 livebirths" | E="-" | H="-" | J="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")-filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Neonatal mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=23.14167213
    C  =(1+((C26-906)/906))*(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C27; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=30.66039541
    D  =52-22   <- as written in D27  (pattern 3 of 6 in this row)  fmt #,##0
        values: D=30
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")-filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Neonatal"))*1000   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: F=35.636713
    I  =56-7   <- as written in I27  (pattern 5 of 6 in this row)  fmt #,##0
        values: I=49
    K  =average(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Kotido",'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Kotido",'Source LBD estimates'!$N$4:$N975="Neonatal"),filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Moroto",'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Moroto",'Source LBD estimates'!$N$4:$N975="Neonatal"),filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Nakapiripirit",'Source LBD estimates'!$N$4:$N975="Under 5")-filter('Source LBD estimates'!$Q$4:$Q975,'S…   <- Google-only formula recovered from the export wrapper, as in K27; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: K=42.836788
    G  EMPTY (no value, no formula)
[28] A="1-59 month malaria mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:K="-"
    C  =(16857.3561325323-1011.26804119276)/((16857.3561325323/(228.603426679209/100000))-(1011.26804119276/(1113.49471250045/100000)))*100000   <- as written in C28  fmt #,##0
        values: C=217.569164
[29] A="1-59 month malaria probability of death, per 1,000 livebirths" | E:F="-" | H="-" | J:K="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")-filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Neonatal",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=4.54118
    C  =(1+((C28-434)/434))*(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))*1000   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9.828574188
    D,I  =D30*D27   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9.054801585, I=24.95160406
    G  EMPTY (no value, no formula)
[30] A="Fraction of 1-59 month all-cause mortality due to malaria" | E:F="-" | H="-" | J:K="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="1 to 59 months",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.17575
    C  =(16857.3561325323-1011.26804119276)/(82588.3376522997-28240.1805378281-6204.95968775565)   <- as written in C30  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.3291449039
    D  =(((D$22/$C$22-1)*0.5)+1)*$C30   <- as written in D30  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.3018267195
    I  =(((I22/$C$22-1)*0.5)+1)*$C$30   <- as written in I30  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.5092164094
    G  EMPTY (no value, no formula)
[32] A="Under-5 all-cause mortality rate, per 100,000 people per year" | B="-" | D:F="-" | H:K="-"
    C  =(82588.3376522997)/(82588.3376522997/(1119.98446509771/100000))*100000   <- as written in C32  fmt #,##0
        values: C=1119.984465
[33] A="Under-5 all-cause probability of death, per 1,000 livebirths" | E="-" | J="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Under-five mortality rate",'Source IGME estimates'!$I$4:$I975="2021-06")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=41.98585305
    C  =(1+((C32-1379)/1379))*filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=52.47817565
    D,I  entered values: D=52, I=56  fmt #,##0
    F  =(filter('Source LBD estimates'!$G$4:$G975,'Source LBD estimates'!$B$4:$B975=B$4,'Source LBD estimates'!$D$4:$D975="Under 5")*1000)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=60.07914
    H  =average(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Amudat",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Kotido",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Moroto",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Nakapiripirit",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality …   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: H=50.15326041
    K  =average(filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Kotido",'Source LBD estimates'!$N$4:$N975="Under 5"),filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Moroto",'Source LBD estimates'!$N$4:$N975="Under 5"),filter('Source LBD estimates'!$Q$4:$Q975,'Source LBD estimates'!$K$4:$K975=$B$4,'Source LBD estimates'!$L$4:$L975="Nakapiripirit",'Source LBD estimates'!$N$4:$N975="Under 5"))*1000   <- Google-only formula recovered from the export wrapper, as in K33; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0
        values: K=71.40670633
    G  EMPTY (no value, no formula)
[34] A="Under-5 malaria mortality rate, per 100,000 people per year" | B="-" | D:E="-" | H:J="-"
    C  =(16857.3561325323)/(16857.3561325323/(228.603426679209/100000))*100000   <- as written in C34  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=228.6034267
    F  =filter('Source LBD estimates'!$AA$4:$AA975,'Source LBD estimates'!$U$4:$U975=B$4,'Source LBD estimates'!$V$4:$V975="2019")*100000   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=243.3428
    K  =average(filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975="Amudat",'Source LBD estimates'!$AH$4:$AH975="2019"),filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975="Kotido",'Source LBD estimates'!$AH$4:$AH975="2019"),filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975="Moroto",'Source LBD estimates'!$AH$4:$AH975="2019"),filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975="Nakapiripirit",'Source LBD estimates'!$AH$4:$AH975="2019"),filter('Source LBD estimates'!$AM$4:$AM975,'Source LBD estimates'!$AF$4:$AF975=$B$4,'Source LBD estimates'!$AG$4:$AG975="Abim",'Source LBD estimates'!$AH$4:$AH975="2019"),filter('Source LBD est…   <- Google-only formula recovered from the export wrapper, as in K34; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=436.8398
    G  EMPTY (no value, no formula)
[35] A="Under-5 malaria probability of death, per 1,000 livebirths" | E:F="-" | H="-" | J:K="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="Under 5 years",'Source IGME estimates'!$AQ$4:$AQ975="2021")   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4.54118
    C  =(1+((C34-455)/455))*filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")*1000   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10.49683529
    D,I  =D36*D33   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9.732953062, I=17.68373585
    G  EMPTY (no value, no formula)
[36] A="Fraction of under-5 all-cause mortality due to malaria" | E:F="-" | H="-" | J:K="-"
    B  =filter('Source IGME estimates'!$BD$4:$BD975,'Source IGME estimates'!$AV$4:$AV975=$B$4,'Source IGME estimates'!$AZ$4:$AZ975="Under 5 years",'Source IGME estimates'!$BC$4:$BC975="2021")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.10028
    C  =16857.3561325323/82588.3376522997   <- as written in C36  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.2041130335
    D,I  =(((D$22/$C$22-1)*0.5)+1)*$C36   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.1871721743, I=0.3157809974
    G  EMPTY (no value, no formula)
[38] A="All-ages malaria mortality rate per 100,000 people per year" | B="-" | D="-" | F="-" | H:I="-" | K="-"
    C  =(22579.6923433953)/(22579.6923433953/(50.89135437956/100000))*100000   <- as written in C38  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=50.89135438
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=51.29206065
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2019")   <- Google-only formula recovered from the export wrapper, as in J38; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=73.8005
    G  EMPTY (no value, no formula)
[40] A="Final calculations"
[42] A="Weight assigned to each data source" [note]
    B:F,H:K  entered values: B=0.4, C=0.4, D=0.2, E=0, F=0, H=0.2, I=0.2, J=0.5, K=0.1  fmt 0%
    G  EMPTY (no value, no formula)
[44] A="Under-5 malaria mortality rate per 100,000 people per year, GBD 2022" [note] | B="-" | D:F="-" | H:K="-"
    C  =(16857.3561325323)/(16857.3561325323/(228.603426679209/100000))*100000   <- as written in C44  fmt #,##0
        values: C=228.6034267
[45] A="Percentage difference in national malaria burden between GBD 2022 and data source (by data source)" | H:K="-"
    B:F  =iferror(B29/$C$29-1, "-")   <- as written in B45  fmt "+"0%;"-"0%;
        values: B=-0.5379614669, C=0, D=-0.07872684164, E=-, F=-
[46] A="Percent adjustment to GBD 2022 data to account for other sources of national malaria burden (weighted average of data sources)" | B="-" | D:F="-" | H:K="-"
    C  =sumproduct(B45:F45,B42:F42)   <- as written in C46  fmt "+"0%;"-"0%;
        values: C=-0.2309299551
[47] A="Under-5 malaria mortality rate per 100,000 people per year, adjusted for non-GBD sources of national malaria burden data" | B="-" | D:F="-" | H:K="-"
    C  =C44*(1+C46)   <- as written in C47  fmt #,##0
        values: C=175.8120476
[49] A="Percentage difference between subnational and national malaria burden (by data source)" | B:F="-"
    H  =H33/$B$33-1   <- as written in H49  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: H=0.1945276032
    I  =iferror(I29/$D$29-1, "-")   <- as written in I49  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: I=1.755621294
    J  =J38/$E$38-1   <- as written in J49  (pattern 3 of 4 in this row)  fmt "+"0%;"-"0%;
        values: J=0.4388289155
    K  =K34/$F$34-1   <- as written in K49  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: K=0.7951622156
[50] A="Percent adjustment to national malaria burden data to account for differences between subnational and national malaria burden (weighted average of data sources)" | E:F="-"
    H  =sumproduct(H49:K49,H42:K42)   <- as written in H50  fmt "+"0%;"-"0%;
        values: H=0.6889604588
[51] A="Regression towards national malaria burden data to account for noisy subnational data" [note] | B:F="-"
    H  entered values: H=-0.4  fmt 0%
[52] A="Adjusted under-5 malaria mortality rate per 100,000 people per year" | B:F="-"
    H  =$C$47*(1+H50*(1+H51))   <- as written in H52  fmt #,##0
        values: H=248.488577
[54] A="Sense-checks/data triangulation"
[55] A="Time trend abnormalities"
[56] A="Percentage change in under-5 malaria mortality rate per 100,000 people per year for the year 2019, GBD 2021 vs. GBD 2019" | B="-" | D:F="-" | H:K="-"
    C  =filter('Source GBD estimates'!$BK$4:$BK975,'Source GBD estimates'!$BE$4:$BE975=B$4,'Source GBD estimates'!$BJ$4:$BJ975="2019")/filter('Source GBD estimates'!$FS$4:$FS975,'Source GBD estimates'!$FM$4:$FM975=B$4)-1   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  fmt "+"0%;"-"0%;
        values: C=-0.09012029957
[57] A="Percentage change in all-cause mortality, 2020 vs. 2019" | E:F="-" | J:K="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2019-06")-1   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.05702814992
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2019")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=0.06203148356
    D  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source D…   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.4126984127
    H  =iferror(average(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Amudat",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Kotido",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Moroto",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Nakapiripirit",'Source IGME estimates'!$Q$4:$Q975="Under-five mo…   <- Google-only formula recovered from the export wrapper, as in H57; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: H=-0.04242356608
    I  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),3)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: I=-
    G  EMPTY (no value, no formula)
[58] A="Percentage change in all-cause mortality, 2021 vs. 2020" | E:F="-" | J:K="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2020-06")-1   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04495197368
    C  =(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2020")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt "+"0%;"-"0%;
        values: C=0.09758096098
    D  =iferror(D27/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,'Source DHS estimates'!$E$4:$E975="Total",'Source DHS estimates'!$D$4:$D975="Five years preceding the survey"),1))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.1891891892
    H  =iferror(H33/average(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Amudat",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Kotido",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Moroto",'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2020.5"),filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975="Nakapiripirit",'Source IGME estimates'!$Q$4:$Q975="Under-fiv…   <- Google-only formula recovered from the export wrapper, as in H58; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: H=-0.1134666378
    I  =iferror((index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),1))/(index(filter('Source DHS estimates'!$H$4:$H975,'Source DHS estimates'!$H$4:$H975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$E$4:$E975)),'Source DHS estimates'!$D$4:$D975="Ten years preceding the survey"),2)-index(filter('Source DHS estimates'!$F$4:$F975,'Source DHS estimates'!$F$4:$F975<>"",'Source DHS estimates'!$B$4:$B975=$B$4,isnumber(sea…   <- Google-only formula recovered from the export wrapper, as in I58; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.4193548387
    G  EMPTY (no value, no formula)
[59] A="Percentage change in all-cause mortality, 2022 vs. 2021" | D:F="-" | J:K="-"
    B  =filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2022-06")/filter('Source IGME estimates'!$J$4:$J975,'Source IGME estimates'!$B$4:$B975=$B$4,'Source IGME estimates'!$C$4:$C975="Mortality rate 1-59 months",'Source IGME estimates'!$I$4:$I975="2021-06")-1   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.04397242007
    C  =iferror((filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2022")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2022"))/(filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<5 years",'Source GBD estimates'!$AC$4:$AC975="2021")-filter('Source GBD estimates'!$AD$4:$AD975,'Source GBD estimates'!$X$4:$X975=$B$4,'Source GBD estimates'!$Z$4:$Z975="<28 days",'Source GBD estimates'!$AC$4:$AC975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    H:I  =iferror((filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=H$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2022.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=H$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates'!$S$4:$S975="2022.5"))/(filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=H$4,'Source IGME estimates'!$Q$4:$Q975="Under-five mortality rate",'Source IGME estimates'!$S$4:$S975="2021.5")-filter('Source IGME estimates'!$T$4:$T975,'Source IGME estimates'!$N$4:$N975=$B$4,'Source IGME estimates'!$O$4:$O975=H$4,'Source IGME estimates'!$Q$4:$Q975="Neonatal mortality rate",'Source IGME estimates…   <- Google-only formula recovered from the export wrapper, as in H59; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-, I=-
    G  EMPTY (no value, no formula)
[60] A="Percentage change in malaria mortality, 2020 vs. 2019" | F="-" | H="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2019")-1   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=-0.07761075784
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2019")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2019"))-1   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=0.4261073984
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),3))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt "+"0%;"-"0%;
        values: D=-0.04100946372
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in E60; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.4384361702
    I  =iferror(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2)/index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),3)-1,"-")   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2020")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2019")-1   <- Google-only formula recovered from the export wrapper, as in J60; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=0.4330810767
    K  =LET( data2018, FILTER('Source LBD estimates'!$AM$4:$AM975, ('Source LBD estimates'!$AF$4:$AF975=$B$4)* ( ('Source LBD estimates'!$AG$4:$AG975="Amudat")+ ('Source LBD estimates'!$AG$4:$AG975="Kotido")+ ('Source LBD estimates'!$AG$4:$AG975="Moroto")+ ('Source LBD estimates'!$AG$4:$AG975="Nakapiripirit") )* ('Source LBD estimates'!$AH$4:$AH975="2018") ), data2017, FILTER('Source LBD estimates'!$AM$4:$AM975, ('Source LBD estimates'!$AF$4:$AF975=$B$4)* ( ('Source LBD estimates'!$AG$4:$AG975="Amudat")+ ('Source LBD estimates'!$AG$4:$AG975="Kotido")+ ('Source LBD estimates'!$AG$4:$AG975="Moroto")+ ('Source LBD estimates'!$AG$4:$AG975="Nakapiripirit") )* ('Source LBD estimates'!$AH$4:$AH975="2017") ), IFERROR(AVERAGE(data2018)/AVERAGE(data2017)-1, 0) )   <- Google-only formula recovered from the export wrapper, as in K60; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.09617622276
    G  EMPTY (no value, no formula)
[61] A="Percentage change in malaria mortality, 2021 vs. 2020" | F="-" | H="-"
    B  =filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2020")-1   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt "+"0%;"-"0%;
        values: B=0.003315823735
    C  =(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2020")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2020"))-1   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt "+"0%;"-"0%;
        values: C=0.3964628239
    D  =iferror((INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),1)/INDEX(FILTER('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,'Source DHS estimates'!$O$4:$O975="Total",'Source DHS estimates'!$N$4:$N975=""),2))-1,"-")   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: D=-0.4013157895
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in E61; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.3851932166
    I  =iferror(index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),1)/ index(filter('Source DHS estimates'!$Q$4:$Q975,'Source DHS estimates'!$Q$4:$Q975<>"",'Source DHS estimates'!$L$4:$L975=$B$4,isnumber(search(H$4,'Source DHS estimates'!$O$4:$O975)),'Source DHS estimates'!$N$4:$N975=""),2)-1,"-")   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.3499288762
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2021")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2020")-1   <- Google-only formula recovered from the export wrapper, as in J61; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt "+"0%;"-"0%;
        values: J=0.3894778943
    K  =LET( data2019, FILTER('Source LBD estimates'!$AM$4:$AM975, ('Source LBD estimates'!$AF$4:$AF975=$B$4)* ( ('Source LBD estimates'!$AG$4:$AG975="Amudat")+ ('Source LBD estimates'!$AG$4:$AG975="Kotido")+ ('Source LBD estimates'!$AG$4:$AG975="Moroto")+ ('Source LBD estimates'!$AG$4:$AG975="Nakapiripirit") )* ('Source LBD estimates'!$AH$4:$AH975="2019") ), data2018, FILTER('Source LBD estimates'!$AM$4:$AM975, ('Source LBD estimates'!$AF$4:$AF975=$B$4)* ( ('Source LBD estimates'!$AG$4:$AG975="Amudat")+ ('Source LBD estimates'!$AG$4:$AG975="Kotido")+ ('Source LBD estimates'!$AG$4:$AG975="Moroto")+ ('Source LBD estimates'!$AG$4:$AG975="Nakapiripirit") )* ('Source LBD estimates'!$AH$4:$AH975="2018") ), IFERROR(AVERAGE(data2019)/AVERAGE(data2018)-1, 0) )   <- Google-only formula recovered from the export wrapper, as in K61; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt "+"0%;"-"0%;
        values: K=-0.1427110616
    G  EMPTY (no value, no formula)
[62] A="Percentage change in malaria mortality, 2022 vs. 2021" | D="-" | F="-" | H:I="-" | K="-"
    B  =iferror(filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2022")/filter('Source IGME estimates'!$AR$4:$AR975,'Source IGME estimates'!$AJ$4:$AJ975=$B$4,'Source IGME estimates'!$AN$4:$AN975="1 to 59 months",'Source IGME estimates'!$AQ$4:$AQ975="2021")-1,"-")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "+"0%;"-"0%;
        values: B=-
    C  =iferror((filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2022")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2022"))/(filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<5 years",'Source GBD estimates'!$AN$4:$AN975="2021")-filter('Source GBD estimates'!$AO$4:$AO975,'Source GBD estimates'!$AI$4:$AI975=$B$4,'Source GBD estimates'!$AK$4:$AK975="<28 days",'Source GBD estimates'!$AN$4:$AN975="2021"))-1,"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "+"0%;"-"0%;
        values: C=-
    E  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.5153270152
    J  =filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2022")/filter('Source MAP estimates'!$H$4:$H975,'Source MAP estimates'!$B$4:$B975=$B$4,'Source MAP estimates'!$C$4:$C975="Northern",'Source MAP estimates'!$G$4:$G975="2021")-1   <- Google-only formula recovered from the export wrapper, as in J62; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.5148362652
    G  EMPTY (no value, no formula)
[64] A="Recency of inputs into modeled burden estimates" [note]
[65] A="Year of most recent input into all-cause mortality estimate"
    B:C  entered values: B=2014, C=2017
[66] A="Year of most recent input into malaria mortality estimate"
    B:C  entered values: B=2014, C=2014
[68] A="Comparison of under-5 vs. 1-59 month estimates"
[69] A="Implied national/subnational adjustments based on 1-59 month mortality burden" [note]
    B,D  =B29/$C$29-1   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.5379614669, D=-0.07872684164
    I  =I29/$D$29-1   <- as written in I69  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: I=1.755621294
    C,E:H  EMPTY (no value, no formula)
[70] A="Implied national/subnational adjustments based on under-5 mortality burden" [note]
    B,D  =B35/$C$35-1   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.5673762736, D=-0.07277262237
    I  =I35/$D$35-1   <- as written in I70  (pattern 2 of 2 in this row)  fmt "+"0%;"-"0%;
        values: I=0.8168931611
    C,E:H  EMPTY (no value, no formula)
[71] A="Difference"
    B,D,I  =iferror(B70-B69,"-")   <- as written in B71  fmt "+"0%;"-"0%;
        values: B=-0.02941480663, D=0.005954219273, I=-0.9387281332
    C,E:H  EMPTY (no value, no formula)
[73] A="Plausibility cap for indirect malaria deaths assumption"
[74] A="Percentage of 1-59 month all-cause mortality due to malaria (weighted average of data sources)"
    B  =sumproduct(B29:F29,B42:F42)/sumproduct(B27:F27,B42:F42)   <- as written in B74  fmt 0%
        values: B=0.2746596964
[75] A="Current standard assumption for indirect deaths per direct malaria death"
    B  =0.75   <- as written in B75
        values: B=0.75
[76] A="Implied percentage of 1-59 month all-cause mortality due to direct and indirect malaria death"
    B  =B74*(1+B75)   <- as written in B76  fmt 0%
        values: B=0.4806544687
[77] A="Plausibility cap for percentage of 1-59 month all-cause mortality due to direct and indirect malaria deaths"
    B  entered values: B=0.8  fmt 0%
[78] A="Adjusted assumption for indirect deaths per direct malaria death, accounting for plausibility cap"
    B  =if(B76>B77,B77/(B76/1.75)-1,B75)   <- as written in B78
        values: B=0.75
```
