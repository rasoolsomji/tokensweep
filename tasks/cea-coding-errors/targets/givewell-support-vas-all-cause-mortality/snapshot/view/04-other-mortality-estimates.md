# Other mortality estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Mortality rates from other sources"
[3] B="Location" | D="Indicator" | E="Value" | F="Source" | G="Put weight on it?" | H="Reason"
[4] B="Burkina Faso" | C="Country" | D="Probability of death under 5" | F="DHS 2021" | G="Yes" | H="Not included in IGME"
    E  entered values: E=48
[5] B="Cameroon" | C="Country" | D="Probability of death under 5" | F="DHS 2018" | G="No" | H="Already included in IGME"
    E  entered values: E=80
[6] B="Cote d'Ivoire" | C="Country" | D="Probability of death under 5" | F="DHS 2021" | G="No" | H="Already included in IGME"
    E  entered values: E=74
[7] B="DRC" | C="Country" | D="Probability of death under 5" | F="DHS 2023/4 and MICS 2018" | G="Yes" | H="Not included in IGME"
    E  =average.weighted(70,2,92,3)   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps
        values: E=83.2
[8] B="Guinea" | C="Country" | D="Probability of death under 5" | F="DHS 2018" | G="No" | H="Already included in IGME"
    E  entered values: E=111
[9] B="Kenya" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
[10] B="Madagascar" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
[11] B="Mali" | C="Country" | D="Probability of death under 5" | F="DHS 2018" | G="No" | H="Already included in IGME"
    E  entered values: E=101
[12] B="Niger" | C="Country" | D="Probability of death under 5" | F="ENAFEME 2021" | G="No" | H="Already included in IGME"
    E  entered values: E=118.21  fmt 0
[13] B="Adamawa" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B13)*1000   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  fmt 0
        values: E=76.18048618
[14] B="Akwa Ibom" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B14)*1000   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  fmt 0
        values: E=84.0813
[15] B="Anambra" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B15)*1000   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  fmt 0
        values: E=32.41092241
[16] B="Benue" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B16)*1000   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  fmt 0
        values: E=39.31131131
[17] B="Delta" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B17)*1000   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  fmt 0
        values: E=79.0813
[18] B="Ebonyi" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B18)*1000   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  fmt 0
        values: E=47.07758908
[19] B="Edo" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B19)*1000   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  fmt 0
        values: E=72.06463333
[20] B="Ekiti" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B20)*1000   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  fmt 0
        values: E=80.03770437
[21] B="Imo" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B21)*1000   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  fmt 0
        values: E=68.07758908
[22] B="Kogi" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B22)*1000   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  fmt 0
        values: E=74.97797798
[23] B="Nasarawa" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B23)*1000   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  fmt 0
        values: E=80.31131131
[24] B="Ogun" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B24)*1000   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  fmt 0
        values: E=52.70437104
[25] B="Osun" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B25)*1000   <- Google-only formula recovered from the export wrapper, as in E25; the stored result is all the export keeps  fmt 0
        values: E=57.3710377
[26] B="Rivers" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B26)*1000   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  fmt 0
        values: E=89.74796667
[27] B="Taraba" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B27)*1000   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  fmt 0
        values: E=98.18048618
[28] B="Kaduna" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B28)*1000   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  fmt 0
        values: E=121.7835498
[29] B="Niger" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B29)*1000   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  fmt 0
        values: E=80.97797798
[30] B="Plateau" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B30)*1000   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  fmt 0
        values: E=75.31131131
[31] B="Sokoto" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B31)*1000   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  fmt 0
        values: E=162.4502165
[32] B="Kebbi" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B32)*1000   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  fmt 0
        values: E=191.4502165
[33] B="FCT (Abuja)" | C="State" | D="Probability of death under 5" | F="MICS 2021" | G="Yes" | H="Probably not included in GBD/IGME"
    E  =filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = $B33)*1000   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  fmt 0
        values: E=40.64464464
[34] B="Angola" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
[35] B="Chad" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
[36] B="Togo" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
[37] B="Uganda" | C="Country" | D="Probability of death under 5" | G="No" | H="No data" [note]
    E  entered values: E=0
```
