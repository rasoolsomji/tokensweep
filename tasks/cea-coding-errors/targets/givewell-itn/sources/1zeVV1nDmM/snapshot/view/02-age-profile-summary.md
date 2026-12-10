# Age profile summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Reference values for age profile of malaria deaths"
[3] C="Reference 1: Historical US Census data"
[4] C="% of malaria deaths in under-5 children, United States, 1860" [note]
    D  entered values: D=0.365
[5] C="Under-5 children as a percentage of total population, United States, 1860" [note]
    D  entered values: D=0.154
[6] C="Under-5 malaria deaths relative to population proportionate deaths" [note]
    D  =D4/D5   <- as written in D6  fmt 0.00
        values: D=2.37012987
[8] C="Reference 2: Cutler 2010 (India)"
[9] C="Basis value: percentage point change in malaria incidence" [note]
    D  entered values: D=10
[10] C="Corresponding percentage point change in child spleen rate (splenomelagy, a symptom of malaria infection)" [note]
    D  entered values: D=28.8
[11] C="Ratio of childhood splenomelagy (age range unspecified) to malaria incidence at all ages"
    D  =D10/D9   <- as written in D11
        values: D=2.88
[13] C="Reference 3: IHME data"
[14] D="Sub-Saharan Africa" | E="South Asia" | F="Southeast Asia" | G="Latin America and Caribbean"
[15] A="<5 years" | B="Incidence" | C="Malaria incidence rate, under-5"
    D:G  =index('IHME malaria age profile data'!$H$3:$H$85,match(1,('IHME malaria age profile data'!$A$3:$A$85=$B15)*('IHME malaria age profile data'!$D$3:$D$85=$A15)*('IHME malaria age profile data'!$B$3:$B$85=D$14),0))/100000   <- as written in D15  fmt 0.00%
        values: D=0.5023809166, E=0.004324033837, F=0.0009002005212, G=0.004182111357
[16] A="All ages" | B="Incidence" | C="Malaria incidence rate, all ages"
    D:G  =index('IHME malaria age profile data'!$H$3:$H$85,match(1,('IHME malaria age profile data'!$A$3:$A$85=$B16)*('IHME malaria age profile data'!$D$3:$D$85=$A16)*('IHME malaria age profile data'!$B$3:$B$85=D$14),0))/100000   <- as written in D16  fmt 0.00%
        values: D=0.195283921, E=0.006777449072, F=0.001379139388, G=0.003992820477
[17] A="5-14 years" | B="Incidence" | C="Malaria incidence rate, ages 5-14"
    D:G  =index('IHME malaria age profile data'!$H$3:$H$85,match(1,('IHME malaria age profile data'!$A$3:$A$85=$B17)*('IHME malaria age profile data'!$D$3:$D$85=$A17)*('IHME malaria age profile data'!$B$3:$B$85=D$14),0))/100000   <- as written in D17  fmt 0.00%
        values: D=0.2185716887, E=0.005015766062, F=0.001125091903, G=0.003661822662
[18] A="5-9 years" | B="Incidence" | C="Malaria incidence rate, ages 5-9"
    D:G  =index('IHME malaria age profile data'!$H$3:$H$85,match(1,('IHME malaria age profile data'!$A$3:$A$85=$B18)*('IHME malaria age profile data'!$D$3:$D$85=$A18)*('IHME malaria age profile data'!$B$3:$B$85=D$14),0))/100000   <- as written in D18  fmt 0.00%
        values: D=0.231718724, E=0.004444423638, F=0.0009809734326, G=0.003464644219
[19] A="0-14 years" | B="Incidence" | C="Malaria incidence rate, ages 0-14"
    D:G  =index('IHME malaria age profile data'!$H$3:$H$85,match(1,('IHME malaria age profile data'!$A$3:$A$85=$B19)*('IHME malaria age profile data'!$D$3:$D$85=$A19)*('IHME malaria age profile data'!$B$3:$B$85=D$14),0))/100000   <- as written in D19  fmt 0.00%
        values: D=0.3217883578, E=0.004795695189, F=0.001052490756, G=0.003834470195
[20] C="Ratio of under-5 malaria incidence to incidence at all ages"
    D:G  =D15/D16   <- as written in D20  fmt #,##0.00
        values: D=2.572566722, E=0.6380031471, F=0.6527262793, G=1.047407811
[21] C="Ratio of malaria incidence at 5-14 to incidence at all ages"
    D:G  =D17/D16   <- as written in D21  fmt #,##0.00
        values: D=1.11925082, E=0.7400669498, F=0.8157927419, G=0.9171017539
[22] C="Ratio of malaria incidence at 5-9 to incidence at all ages"
    D:G  =D18/D16   <- as written in D22  fmt #,##0.00
        values: D=1.186573491, E=0.6557664381, F=0.7112938992, G=0.8677185061
[23] C="Ratio of malaria incidence at ages 0-14 to incidence at all ages"
    D:G  =D19/D16   <- as written in D23  fmt 0%
        values: D=1.647797505, E=0.707595902, F=0.7631503859, G=0.9603412468
```
