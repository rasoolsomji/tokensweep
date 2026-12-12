# Malaria mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:N  ='Main CEA'!F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Counterfactual malaria mortality among 1-59-month-olds"
[7] C="Population estimates"
[8] E="Population age 1-5 months"
    F:N  =Inputs!F124   <- as written in F8
        values: F=#, G=input, H=-, I=348179.8928, J=1176114.68, K=1176114.68, L=1176114.68, M=-, N=250468.0602
[9] E="Population age 6-11 months"
    F:N  =Inputs!F125   <- as written in F9
        values: F=#, G=input, H=-, I=394608.2, J=1363017.038, K=1363017.038, L=1363017.038, M=-, N=292466.3823
[10] E="Population under age 5"
    F:N  =Inputs!F126   <- as written in F10
        values: F=#, G=input, H=-, I=3635515.155, J=13560740.34, K=13560740.34, L=13560740.34, M=-, N=2925037.659
[11] E="Population under age 1"
    F:N  =Inputs!F127   <- as written in F11
        values: F=#, G=input, H=-, I=807490.1309, J=2753987.711, K=2753987.711, L=2753987.711, M=-, N=588502.3523
[12] E="Population age 12-59 months" | F="#" | G="calc" | H="-" | M="-"
    I:L,N  =I10-I11   <- as written in I12  fmt #,##0
        values: I=2828025.024, J=10806752.62, K=10806752.62, L=10806752.62, N=2336535.307
[13] E="Total population age 1-59-months" | F="#" | G="calc" | H="-" | M="-"
    I:L,N  =SUM(I8:I9,I12)   <- as written in I13  fmt #,##0
        values: I=3570813.117, J=13345884.34, K=13345884.34, L=13345884.34, N=2879469.749
[15] C="Baseline malaria mortality for people under age 5"
[16] E="Annual malaria mortalities among 1-5-month-olds"
    F:N  =Inputs!F130   <- as written in F16
        values: F=#, G=input, H=-, I=650.3517367, J=8484.531616, K=8484.531616, L=8484.531616, M=-, N=450.1029591
[17] E="Annual malaria mortalities among 6-11-month-olds"
    F:N  =Inputs!F131   <- as written in F17
        values: F=#, G=input, H=-, I=978.1746059, J=11070.35108, K=11070.35108, L=11070.35108, M=-, N=733.0507259
[18] E="Annual malaria mortalities among people under age 5"
    F:N  =Inputs!F132   <- as written in F18
        values: F=#, G=input, H=-, I=5530.913131, J=47816.38361, K=47816.38361, L=47816.38361, M=-, N=3223.687175
[19] E="Annual malaria mortalities among people under age 1"
    F:N  =Inputs!F133   <- as written in F19
        values: F=#, G=input, H=-, I=1860.809084, J=22403.93795, K=22403.93795, L=22403.93795, M=-, N=1399.70808
[20] E="Annual malaria mortalities among 12-59-month-olds" | F="#" | G="calc" | H="-" | M="-"
    I:L,N  =I18-I19   <- as written in I20  fmt #,##0
        values: I=3670.104047, J=25412.44567, K=25412.44567, L=25412.44567, N=1823.979095
[21] E="Annual malaria mortalities among 1-59-month-olds" | F="#" | G="calc" | H="-" | M="-"
    I:L,N  =SUM(I16:I17,I20)   <- as written in I21  fmt #,##0
        values: I=5298.63039, J=44967.32836, K=44967.32836, L=44967.32836, N=3007.13278
[22] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)"
    F:N  =Inputs!F134   <- as written in F22
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=0.0031619, N=-
[23] E="Annual malaria mortality rate among 1-59-month-olds (other countries)" | F="%" | G="calc" | M="-"
    I:L,N  =I21/I13   <- as written in I23  fmt 0.00%
        values: I=0.001483872221, J=0.003369377945, K=0.003369377945, L=0.003369377945, N=0.001044335604
[24] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD 2021 and other sources"
    F:N  =Inputs!F135   <- as written in F24  fmt 0%
        values: F=%, G=input, H=-, I=-0.02439, J=0.31415, K=0.31415, L=0.31415, M=0.067341, N=0.1206
[25] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD 2021 and other sources"
    F:N  =Inputs!F136   <- as written in F25  fmt 0%
        values: F=%, G=input, H=-, I=0.75998, J=-0.16079, K=-0.16079, L=-0.16079, M=0.09, N=-0.10936
[26] E="Adjustment for malaria mortality in targeted subnational areas"
    F:N  =Inputs!F137   <- as written in F26  fmt 0%
        values: F=%, G=input, H=-, I=0.0343, J=-0.4, K=0.2637, L=-0.3384, M=0, N=-0.0756
[27] E="Annual malaria mortality rate among 1-59-month-olds" | F="%" | G="calc" | H="-"
    I:N  =IF(I22="-",I23*(1+I24)*(1+I25)*(1+I26),I22*(1+I24)*(1+I25)*(1+I26))   <- as written in I27  fmt 0.00%
        values: I=0.00263528145, J=0.002229546676, K=0.004695796891, L=0.002458446801, M=0.003678559804, N=0.0009635024768
[29] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)"
[30] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)"
    F:N  =Inputs!F140   <- as written in F30
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=8960943, N=-
[31]
    E:N  =Inputs!E141   <- as written in E31
        values: E=Total population age 1-59-months (Nigeri…, F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=10853571, N=-
[32] E="Total population age 1-59 months (other countries)" | F="#" | G="calc" | H:N="-"
[33] E="Proportion of total population age 1-59 months living in areas where SMC is implemented (calculated)" | F="%" | G="calc"
    H  =IF(H30="-","-",H30/H32)   <- as written in H33  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=-
    I:N  =IF(I30="-",IF(I31="-","-"),IF(I31="-",MIN(1,I30/I32),MIN(1,I30/I31)))   <- as written in I33  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-, J=-, K=-, L=-, M=0.8256216318, N=-
[34] E="Proportion of total population age 1-59 months living in areas where SMC is implemented"
    F:O  =Inputs!F142   <- as written in F34
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=
[35] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support"
    F:N  =Inputs!F143   <- as written in F35
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-
[36] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support"
    F:N  =Inputs!F144   <- as written in F36
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-
[37] E="Proportion of counterfactually distributed nets distributed in areas where SMC is implemented" | F="%" | G="calc" | H="-"
    I  entered values: I=1  fmt 0%
    J:N  =IF(J35="-",IF(J33="-",IF(J34="-","-",J34),J33),(J33*J35)+J36)   <- as written in J37  fmt 0%
        values: J=-, K=-, L=-, M=0.8256216318, N=-
[38] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented"
    F:N  =Inputs!F145   <- as written in F38
        values: F=per 1k, G=input, H=-, I=1.5615, J=0, K=0, L=0, M=1.904, N=0
[39] E="Malaria-attributable mortality reduction as a result of seasonal malaria chemoprevention (SMC)" | F="ppt" | G="calc" | H="-"
    I:N  =IF(I37="-",0,(I37*I38/1000))   <- as written in I39  fmt 0.00%
        values: I=0.0015615, J=0, K=0, L=0, M=0.001571983587, N=0
[40] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates"
    F:N  =Inputs!F146   <- as written in F40
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-
[41] E="Malaria-attributable mortality reduction among children targeted with seasonal malaria chemoprevention (SMC) that is not already accounted for in our mortality estimates" | F="ppt" | G="calc" | H="-"
    I:N  =I39*(1-$H40)   <- as written in I41  fmt 0.00%
        values: I=0.00078075, J=0, K=0, L=0, M=0.0007859917935, N=0
[43] C="Baseline malaria mortality for people age 5 and older"
[44]
    E:N  =Inputs!E149   <- as written in E44
        values: E=Malaria deaths among people under age 5 …, F=#, G=input, H=-, I=5530.913131, J=47816.38361, K=47816.38361, L=47816.38361, M=35706.2, N=3223.687175
[45]
    E:N  =Inputs!E150   <- as written in E45
        values: E=Total malaria deaths per year across all…, F=#, G=input, H=-, I=8798.15584, J=62358.60893, K=62358.60893, L=62358.60893, M=63075.53, N=6521.253983
[46] E="Malaria deaths among people age 5 and older according to GBD 2021" | F="#" | G="calc" | H="-"
    I:N  =I45-I44   <- as written in I46  fmt #,##0
        values: I=3267.242709, J=14542.22531, K=14542.22531, L=14542.22531, M=27369.33, N=3297.566808
[47] E="Malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2021" | F="#" | G="calc" | H="-"
    I:N  =I46/I44   <- as written in I47  fmt #,##0.00
        values: I=0.5907239242, J=0.3041264147, K=0.3041264147, L=0.3041264147, M=0.7665147789, N=1.022917743
[48] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2021"
    F:N  =Inputs!F151   <- as written in F48  fmt #,##0.00
        values: F=#, G=input, H=0.76285, I=-, J=-, K=-, L=-, M=-, N=-
[49] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO"
    F:N  =Inputs!F152   <- as written in F49  fmt #,##0.00
        values: F=#, G=input, H=0.3157894737, I=-, J=-, K=-, L=-, M=-, N=-
[50] E="Weight placed on GBD 2021's location-specific estimates of malaria mortality for people age 5 and older"
    F:N  =Inputs!F153   <- as written in F50  fmt 0%
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=, N=-
[51] E="Weight placed on GBD 2021's global estimates of malaria mortality for people age 5 and older"
    F:N  =Inputs!F154   <- as written in F51  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=, N=-
[52] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older"
    F:N  =Inputs!F155   <- as written in F52  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=, N=-
[53] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | F="#" | G="calc" | H="-"
    I:N  =I47*$H$50+$H$48*$H$51+$H$49*$H$52   <- as written in I53  fmt #,##0.00
        values: I=0.5650218305, J=0.4217230758, K=0.4217230758, L=0.4217230758, M=0.6529172579, N=0.7811187398
```
