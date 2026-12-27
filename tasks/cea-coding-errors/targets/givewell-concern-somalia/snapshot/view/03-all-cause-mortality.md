# All-cause mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Somalia Banadir, Gedo, Lower Shabelle"
[3] A="GBD 2021 national, all-cause mortality among children under 5 (annual deaths per under-5 child)"
    B  =filter('Mortality data'!$C:$C,'Mortality data'!$B:$B = 2021, 'Mortality data'!$A:$A = "Somalia")/100000   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  fmt 0.00%
        values: B=0.02082436
[5] A="GBD 2021 national (probability of death under 5)"
    B  =filter('Mortality data'!$G:$G,'Mortality data'!$E:$E = "Somalia")   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  fmt 0.00%
        values: B=0.092288
[6] A="UN IGME 2023 national (probability of death under 5)"
    B  =filter('Mortality data'!$L:$L,'Mortality data'!$I:$I = "Somalia")/1000   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt 0.00%
        values: B=0.1040192
[7] A="DHS/MICS surveys" | B="No data"
[9] A="Weight on GBD, national estimate" | C="We put equal weight on GBD and IGME because we don't see a strong reason to think that one is more accurate than the other"
    B  entered values: B=0.5  fmt 0%
[10] A="Weight on IGME, national estimate"
    B  entered values: B=0.5  fmt 0%
[11] A="Weight on DHS/MICS surveys, national estimate"
    B  entered values: B=0  fmt 0%
[13] A="Best guess, national probability of death under 5"
    B  =average.weighted(B5:B6,B9:B10)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  fmt 0.00%
        values: B=0.0981536
[14] A="Best guess, national annual mortality rate under 5"
    B  =(B13/B5)*B3   <- as written in B14  fmt 0.00%
        values: B=0.02214790549
[16] A="2023 regional mortality rate, estimate based on SMART surveys" | C="This paper projects under-5 mortality rates based on regional SMART surveys. We have not reviewed it in depth. We calculate a simple average across the regions where Concern operates."
    B  =(average(0.93,0.59,0.73)/10000)*365   <- as written in B16  fmt 0.00%
        values: B=0.027375
[17] A="2024 district mortality rate, Concern SMART survey, Bardhere district (Gedo region)" | C="Integrated Nutrition SMART Survey, Bardhere District, Gedo Region, August 2024 (ReliefWeb)"
    B  =1.78*365/10000   <- as written in B17  fmt 0.0%
        values: B=0.06497
[19] A="Weight on national all-cause mortality rate, regional estimate"
    B  entered values: B=0.8  fmt 0%
[20] A="Weight on regional SMART surveys, regional estimate" | C="We put limited weight on mortality data based on SMART surveys because they are not powered to detect mortality"
    B  entered values: B=0.15  fmt 0%
[21] A="Weight on Concern SMART survey, Gedo region" | C="We put limited weight on mortality data based on SMART surveys because they are not powered to detect mortality"
    B  entered values: B=0.05  fmt 0.0%
[23] A="EV adjustment to national mortality rate to account for regional burden"
    B  entered values: B=0.1  fmt 0.0%
[24] A="EV adjustment for aid freeze" | C="We expect that child mortality rates will be higher with reduced aid. This is a rough guess"
    B  entered values: B=0.1  fmt 0.0%
[26] A="Under-5 all-cause mortality, best guess"
    B  =average.weighted(B14*(1+B23),B19,B16,B20,B17,B21)*(1+B24)   <- Google-only formula recovered from the export wrapper, as in B26; the stored result is all the export keeps  fmt 0.0%
        values: B=0.02952939751
```
