# Chad

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Chad" | G="Weighted average of AMF regions" | H="Batha" | I="Chari Bagrumi" | J="Hadjer Lamis" | K="Mayo Kebbi Est" | L="Mayo Kebbi Ouest" | M="Salamat" | N="Sila" | P="Source"
[2] A="National counterfactual malaria mortality among 1-59-month-olds"
[4] C="Population estimates"
[5] E="Population age 1-11 months (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!H4:H2400,'GBD estimates'!B4:B2400=F$1,'GBD estimates'!D4:D2400="Post neonatal")   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  fmt #,##0
        values: F=679765.5845
[6] E="Population age 12-59 months (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!H5:H2401,'GBD estimates'!B5:B2401=F$1,'GBD estimates'!D5:D2401="1 to 4")   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  fmt #,##0
        values: F=2593740.178
[7] E="Population age 1-11 months (2004)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!R4:R2400,'GBD estimates'!L4:L2400=F$1,'GBD estimates'!N4:N2400="Post neonatal")   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  fmt #,##0
        values: F=422055.1111
[8] E="Population age 12-59 months (2004)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!R5:R2401,'GBD estimates'!L5:L2401=F$1,'GBD estimates'!N5:N2401="1 to 4")   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  fmt #,##0
        values: F=1557241.454
[10] C="Baseline all-cause mortality for upcoming distributions"
[11] E="Annual all-cause mortality rate among 1-11-month-olds (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!$AC$4:$AC$105,'GBD estimates'!$W$4:$W$105=F$1,'GBD estimates'!$Y$4:$Y$105="28-364 days")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  fmt #,##0
        values: F=4029.101182
[12] E="Annual all-cause mortality rate among 12-59-month-olds (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!$AC$4:$AC$105,'GBD estimates'!$W$4:$W$105=F$1,'GBD estimates'!$Y$4:$Y$105="1-4 years")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  fmt #,##0
        values: F=1263.835952
[13] E="Total number of deaths among children aged 1-59 months per year (2019)" | G:N="-" | P="Calculation"
    F  =(F11*F5+F12*F6)/100000   <- as written in F13  fmt #,##0
        values: F=60169.06407
[14] E="Annual all-cause mortality rate among 1-59-month-olds (2019)" | G:N="-" | P="Calculation"
    F  =F13/SUM(F5:F6)   <- as written in F14  fmt 0.00%
        values: F=0.01838061957
[16] C="Baseline malaria mortality for upcoming distributions"
[17] E="Annual malaria mortality rate among 1-11-month-olds (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!$AN$4:$AN$105,'GBD estimates'!$AH$4:$AH$105=F$1,'GBD estimates'!$AJ$4:$AJ$105="28-364 days")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  fmt #,##0
        values: F=206.3169556
[18] E="Annual malaria mortality rate among 12-59-month-olds (2019)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!$AN$4:$AN$105,'GBD estimates'!$AH$4:$AH$105=F$1,'GBD estimates'!$AJ$4:$AJ$105="1-4 years")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  fmt #,##0
        values: F=112.3965653
[19] E="Total number of malaria deaths among children aged 1-59 months per year (2019)" | G:N="-" | P="Calculation"
    F  =(F17*F5+F18*F6)/100000   <- as written in F19  fmt #,##0
        values: F=4317.746532
[20] E="Annual malaria mortality rate among 1-59-month-olds (2019)" | G:N="-" | P="Calculation"
    F  =F19/SUM(F5:F6)   <- as written in F20  fmt 0.00%
        values: F=0.001318997688
[22] C="Baseline all-cause mortality before mass distribution of nets"
[23] E="Number of deaths among 1-11-month-olds (2004)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!AY4:AY105,'GBD estimates'!AS4:AS105=F$1,'GBD estimates'!AU4:AU105="28-364 days")   <- Google-only formula recovered from the export wrapper, as in F23; the stored result is all the export keeps  fmt #,##0
        values: F=26733.32434
[24] E="Number of deaths among 12-59-month-olds (2004)" | G:N="-" | P="GBD 2019"
    F  =FILTER('GBD estimates'!AY5:AY106,'GBD estimates'!AS5:AS106=F$1,'GBD estimates'!AU5:AU106="1-4 years")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  fmt #,##0
        values: F=35567.00817
[25] E="Annual all-cause mortality rate among 1-59-month-olds (2004)" | G:N="-" | P="Calculation"
    F  =SUM(F23:F24)/SUM(F7:F8)   <- as written in F25  fmt 0.00%
        values: F=0.03147599688
[27] A="Region weights"
[29] E="Number of bed nets to be distributed" | F:G="-" | P="AMF" [note]
    H:N  entered values: H=443900, I=550200, J=582350, K=742150, L=524950, M=281550, N=453250  fmt #,##0
[30] E="Proportion of total bed nets distributed" | F:G="-" | P="Calculation"
    H:N  =H29/SUM($H29:$N29)   <- as written in H30  fmt 0%
        values: H=0.124051588, I=0.153758017, J=0.1627426048, K=0.2074000587, L=0.1467016921, M=0.07868151522, N=0.1266645242
[32] A="All-cause under-five mortality rate"
[34] E="Mortalities among children under 5 per 1,000 live births (2004)" | P="IHME's Vizhub tool"
    F,H:N  entered values: F=172.7, H=125.3, I=188.9, J=172.3, K=179.1, L=182.9, M=181.2, N=141.4  fmt 0
    G  =SUMPRODUCT(H34:N34,H$30:N$30)   <- as written in G34  fmt 0
        values: G=168.7736485
[35] E="Mortalities among children under 5 per 1,000 live births (2017)" | P="IHME's Vizhub tool"
    F,H:N  entered values: F=117.1, H=90.9, I=136, J=120.4, K=126.1, L=124.5, M=109.8, N=97.6  fmt 0
    G  =SUMPRODUCT(H35:N35,H$30:N$30)   <- as written in G35  fmt 0
        values: G=117.2007853
[37] A="Mortality among 1-59-month-olds"
[39] E="Annual all-cause mortality rate among 1-59-month-olds (2004)" | F="-" | P="Calculation"
    G  =SUMPRODUCT(H39:N39,H29:N29)/SUM(H29:N29)   <- as written in G39  (pattern 1 of 2 in this row)  fmt 0.00%
        values: G=0.03076038699
    H:N  =$F25*(H34/$F34)   <- as written in H39  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.02283695663, I=0.03442858026, J=0.03140309359, K=0.03264244957, L=0.03333503086, M=0.03302519186, N=0.02577131418
[40] E="Annual all-cause mortality rate among 1-59-month-olds (2019)" | F="-" | P="Calculation"
    G  =SUMPRODUCT(H40:N40,H30:N30)   <- as written in G40  (pattern 1 of 2 in this row)  fmt 0.00%
        values: G=0.01839643934
    H:N  =$F14*(H35/$F35)   <- as written in H40  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.01426813252, I=0.02134726098, J=0.01889860458, K=0.01979330596, L=0.01954216171, M=0.01723477394, N=0.01531979906
[42] A="Malaria incidence rate"
[44] E="Malaria incidence among 2-10-year-olds (2019)" | P="Malaria Atlas Project"
    F,H:N  entered values: F=0.2032612, H=0.1970746, I=0.1870769, J=0.2282309, K=0.1901281, L=0.295283, M=0.2634277, N=0.2144573  fmt 0%
    G  =SUMPRODUCT(H44:N44,H$30:N$30)   <- as written in G44  fmt 0%
        values: G=0.2209969987
[45] E="Estimated malaria incidence among people under age 15 (rate per 100,000)" | F="-" | P="Calculation"
    G  =SUMPRODUCT(H45:N45,H$30:N$30)   <- as written in G45  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=22099.69987
    H:N  =H44*100000   <- as written in H45  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=19707.46, I=18707.69, J=22823.09, K=19012.81, L=29528.3, M=26342.77, N=21445.73
```
