# Calculation Nigeria 2021 post-c

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, 2021 SMC coverage report, Burkina Faso, Chad, Mozambique, Nigeria, Togo, and Uganda" [note]
[2] A="Note: percent signs added by GiveWell for all tables"
[3] A="Nigeria post-cycle coverage, total, weighted by target population (added by GiveWell)"
[4] A="State" | B="Target population, 3-59 months" [note] | C="EoC cycle 1" | D="EoC cycle 2" | E="EoC cycle 3" | F="EoC cycle 4" | G="EoR cycle 5"
[5] A="Kogi"
    B  entered values: B=384155  fmt #,##0
    C  =C19   <- as written in C5  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.812
    D  =C20   <- as written in D5  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.965
    E  =C21   <- as written in E5  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.956
    F  =C22   <- as written in F5  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.957
    G  =C23   <- as written in G5  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.959
[6] A="Nasarawa"
    B  entered values: B=595133  fmt #,##0
    C  =C25   <- as written in C6  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.893
    D  =C26   <- as written in D6  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.901
    E  =C27   <- as written in E6  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.91
    F  =C28   <- as written in F6  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.922
    G  =C29   <- as written in G6  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.97
[7] A="Plateau"
    B  entered values: B=787803  fmt #,##0
    C  =C31   <- as written in C7  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.888
    D  =C32   <- as written in D7  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.851
    E  =C33   <- as written in E7  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.899
    F  =C28   <- as written in F7  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.922
    G  =C35   <- as written in G7  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.958
[8] A="5-cycle states"
    B  =SUM(B5:B7)   <- as written in B8  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1767091
    C  =AVERAGE.WEIGHTED(C5:C7,B$5:B$7)   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.8731619894
    D  =AVERAGE.WEIGHTED(D5:D7,B$5:B$7)   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.8926222594
    E  =AVERAGE.WEIGHTED(E5:E7,B$5:B$7)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.9150961139
    F:G  =AVERAGE.WEIGHTED(F5:F7,B$5:B$7)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.9296087904, G=0.9624458157
[9] A="Bauchi" | C="No cycle 1"
    B  entered values: B=1794778  fmt #,##0
    D  =C41   <- as written in D9  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.914
    E  =C42   <- as written in E9  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.914
    F  =C43   <- as written in F9  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.921
    G  =C44   <- as written in G9  (pattern 4 of 4 in this row)  fmt 0.0%
        values: G=0.956
[10] A="Borno" | C="No cycle 1" | D="-" [note]
    B  entered values: B=2051770  fmt #,##0
    E  =C46   <- as written in E10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: E=0.958
    F  =C47   <- as written in F10  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.94
    G  =C48   <- as written in G10  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.954
[11] A="Kebbi" | C="No cycle 1"
    B  entered values: B=1230326  fmt #,##0
    D  =C50   <- as written in D11  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.886
    E  =C51   <- as written in E11  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.897
    F  =C52   <- as written in F11  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.937
    G  =C53   <- as written in G11  (pattern 4 of 4 in this row)  fmt 0.0%
        values: G=0.992
[12] A="Sokoto" | C="No cycle 1"
    B  entered values: B=1197839  fmt #,##0
    D  =C55   <- as written in D12  (pattern 1 of 4 in this row)  fmt 0.0%
        values: D=0.948
    E  =C56   <- as written in E12  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.972
    F  =C57   <- as written in F12  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.979
    G  =C58   <- as written in G12  (pattern 4 of 4 in this row)  fmt 0.0%
        values: G=0.979
[13] A="4-cycle states" | C="No cycle 1"
    B  =SUM(B9:B12)   <- as written in B13  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=6274713
    D  =AVERAGE.WEIGHTED(D9,B9,D11:D12,B11:B12)   <- Google-only formula recovered from the export wrapper, as in D13; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.9154864984
    E  =AVERAGE.WEIGHTED(E9:E12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.9361264303
    F  =AVERAGE.WEIGHTED(F9:F12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.9414222102
    G  =AVERAGE.WEIGHTED(G9:G12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.9667954727
[14] A="TOTAL"
    B  =SUM(B8,B13)   <- as written in B14  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=8041804
    C  =AVERAGE.WEIGHTED(C5:C7,B5:B7)   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt 0.0%
        values: C=0.8731619894
    D  =AVERAGE.WEIGHTED(D5:D7,B5:B7,D9,B9,D11:D12,B11:B12)   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt 0.0%
        values: D=0.9087414297
    E  =AVERAGE.WEIGHTED(E5:E7,B5:B7,E9:E12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt 0.0%
        values: E=0.9315052678
    F  =AVERAGE.WEIGHTED(F5:F7,B5:B7,F9:F12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt 0.0%
        values: F=0.9388263514
    G  =AVERAGE.WEIGHTED(G5:G7,B5:B7,G9:G12,B9:B12)   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt 0.0%
        values: G=0.9657986007
[16] A="Table 15: Proportions of eligible who received day 1 SPAQ, by Nigerian state and survey (states with four cycles)"
[17] A="Data source" | B="Number of households sampled" | C="Proportion of children covered" | D="95% CI" | E="Added by GiveWell: these are states with 5 cycles, the title appears to be a typo"
[18] A="Kogi"
[19] A="EoC: cycle 1" | D="79.3-82.9"
    B  entered values: B=1753  fmt #,##0
    C  entered values: C=0.812  fmt 0.0%
[20] A="EoC: cycle 2" | D="95.5-97.2"
    B  entered values: B=1731  fmt #,##0
    C  entered values: C=0.965  fmt 0.0%
[21] A="EoC: cycle 3" | D="94.6-96.4"
    B  entered values: B=2019  fmt #,##0
    C  entered values: C=0.956  fmt 0.0%
[22] A="EoC: cycle 4" | D="94.8-96.5"
    B  entered values: B=2279  fmt #,##0
    C  entered values: C=0.957  fmt 0.0%
[23] A="EoR: cycle 5" | D="94.7-96.9"
    B  entered values: B=1321  fmt #,##0
    C  entered values: C=0.959  fmt 0.0%
[24] A="Nasarawa"
[25] A="EoC: cycle 1" | D="88.1-90.4"
    B  entered values: B=2727  fmt #,##0
    C  entered values: C=0.893  fmt 0.0%
[26] A="EoC: cycle 2" | D="88.9-91.1"
    B  entered values: B=3010  fmt #,##0
    C  entered values: C=0.901  fmt 0.0%
[27] A="EoC: cycle 3" | D="90.0-92.0"
    B  entered values: B=3169  fmt #,##0
    C  entered values: C=0.91  fmt 0.0%
[28] A="EoC: cycle 4" | D="91.2-93.1"
    B  entered values: B=3222  fmt #,##0
    C  entered values: C=0.922  fmt 0.0%
[29] A="EoR: cycle 5" | D="95.9-97.8"
    B  entered values: B=1323  fmt #,##0
    C  entered values: C=0.97  fmt 0.0%
[30] A="Plateau"
[31] A="EoC: cycle 1" | D="87.6-89.9"
    B  entered values: B=2895  fmt #,##0
    C  entered values: C=0.888  fmt 0.0%
[32] A="EoC: cycle 2" | D="84.1-86.1"
    B  entered values: B=4975  fmt #,##0
    C  entered values: C=0.851  fmt 0.0%
[33] A="EoC: cycle 3" | D="89.1-90.8"
    B  entered values: B=4865  fmt #,##0
    C  entered values: C=0.899  fmt 0.0%
[34] A="EoC: cycle 4" | D="89.5-91.2"
    B  entered values: B=5024  fmt #,##0
    C  entered values: C=0.904  fmt 0.0%
[35] A="EoR: cycle 5" | D="95.6-96.8"
    B  entered values: B=1332  fmt #,##0
    C  entered values: C=0.958  fmt 0.0%
[38] A="Table 16: Proportions of eligible who received day 1 SPAQ, by Nigerian state and survey (states with five cycles)"
[39] A="Data source" | B="Number of households sampled" | C="Proportion of children covered" | D="95% CI" | E="Added by GiveWell: these are states with 4 cycles, the title above appears to be a typo"
[40] A="Bauchi"
[41] A="EoC: cycle 2" | D="90.8-92.1"
    B  entered values: B=7365  fmt #,##0
    C  entered values: C=0.914  fmt 0.0%
[42] A="EoC: cycle 3" | D="90.8-92.1"
    B  entered values: B=7120  fmt #,##0
    C  entered values: C=0.914  fmt 0.0%
[43] A="EoC: cycle 4" | D="91.5-92.7"
    B  entered values: B=7245  fmt #,##0
    C  entered values: C=0.921  fmt 0.0%
[44] A="EoR: cycle 5" | D="94.4-96.4"
    B  entered values: B=1360  fmt #,##0
    C  entered values: C=0.956  fmt 0.0%
[45] A="Borno"
[46] A="EoC: cycle 3" | D="94.8-96.6"
    B  entered values: B=1908  fmt #,##0
    C  entered values: C=0.958  fmt 0.0%
[47] A="EoC: cycle 4" | D="92.5-95.2"
    B  entered values: B=1196  fmt #,##0
    C  entered values: C=0.94  fmt 0.0%
[48] A="EoR: cycle 5" | D="94.2-96.4"
    B  entered values: B=1370  fmt #,##0
    C  entered values: C=0.954  fmt 0.0%
[49] A="Kebbi"
[50] A="EoC: cycle 2" | D="87.6-89.5"
    B  entered values: B=4272  fmt #,##0
    C  entered values: C=0.886  fmt 0.0%
[51] A="EoC: cycle 3" | D="88.8-90.6"
    B  entered values: B=4245  fmt #,##0
    C  entered values: C=0.897  fmt 0.0%
[52] A="EoC: cycle 4" | D="93.0-94.4"
    B  entered values: B=4332  fmt #,##0
    C  entered values: C=0.937  fmt 0.0%
[53] A="EoR: cycle 5" | D="98.5-99.5"
    B  entered values: B=1352  fmt #,##0
    C  entered values: C=0.992  fmt 0.0%
[54] A="Sokoto"
[55] A="EoC: cycle 2" | D="94.1-95.5"
    B  entered values: B=4144  fmt #,##0
    C  entered values: C=0.948  fmt 0.0%
[56] A="EoC: cycle 3" | D="96.6-97.6"
    B  entered values: B=3945  fmt #,##0
    C  entered values: C=0.972  fmt 0.0%
[57] A="EoC: cycle 4" | D="97.1-98.5"
    B  entered values: B=1690  fmt #,##0
    C  entered values: C=0.979  fmt 0.0%
[58] A="EoR: cycle 5" | D="97.0-98.6"
    B  entered values: B=1398  fmt #,##0
    C  entered values: C=0.979  fmt 0.0%
```
