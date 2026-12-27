# Routine coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Routine ITN coverage" | F="unit" | G="type" | H="Overall" | I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda" | Q:AD="Nigeria"
[2] L="GF states" | M="PMI states" | Q="Abia" | R="Akwa Ibom" | S="Anambra" | T="Bayelsa" | U="Borno" | V="Edo" | W="Ekiti" | X="Enugu" | Y="FCT" | Z="Imo" | AA="Kogi" | AB="Lagos" | AC="Ondo" | AD="Rivers"
[3] A="ITN coverage achieved via antenatal care (ANC) visits"
[5] C="Antenatal care (ANC) attendance"
[6] E="Proportion of infants whose mothers attended at least one ANC visit during pregnancy" | F="%" | G="input" | H:I="-" | K:P="-"
    J  =AVERAGE(88.4%,88.6%)   <- as written in J6  (pattern 1 of 15 in this row)  fmt 0%
        values: J=0.885
    Q  =1-0.059   <- as written in Q6  (pattern 2 of 15 in this row)  fmt 0%
        values: Q=0.941
    R  =1-0.242   <- as written in R6  (pattern 3 of 15 in this row)  fmt 0%
        values: R=0.758
    S  =1-0.015   <- as written in S6  (pattern 4 of 15 in this row)  fmt 0%
        values: S=0.985
    T  =1-0.466   <- as written in T6  (pattern 5 of 15 in this row)  fmt 0%
        values: T=0.534
    U  =1-0.067   <- as written in U6  (pattern 6 of 15 in this row)  fmt 0%
        values: U=0.933
    V  =1-0.107   <- as written in V6  (pattern 7 of 15 in this row)  fmt 0%
        values: V=0.893
    W  =1-0.068   <- as written in W6  (pattern 8 of 15 in this row)  fmt 0%
        values: W=0.932
    X  =1-0.007   <- as written in X6  (pattern 9 of 15 in this row)  fmt 0%
        values: X=0.993
    Y  =1-0.064   <- as written in Y6  (pattern 10 of 15 in this row)  fmt 0%
        values: Y=0.936
    Z  =1-0.048   <- as written in Z6  (pattern 11 of 15 in this row)  fmt 0%
        values: Z=0.952
    AA  =1-0.159   <- as written in AA6  (pattern 12 of 15 in this row)  fmt 0%
        values: AA=0.841
    AB  =1-0.029   <- as written in AB6  (pattern 13 of 15 in this row)  fmt 0%
        values: AB=0.971
    AC  =1-0.148   <- as written in AC6  (pattern 14 of 15 in this row)  fmt 0%
        values: AC=0.852
    AD  =1-0.108   <- as written in AD6  (pattern 15 of 15 in this row)  fmt 0%
        values: AD=0.892
[7] E="Proportion of infants whose mothers attended only one ANC visit during pregnancy" | F="%" | G="input" | H:P="-"
    Q:AD  entered values: Q=0, R=0.04, S=0, T=0, U=0.054, V=0, W=0, X=0.021, Y=0, Z=0.014, AA=0.08, AB=0, AC=0, AD=0.002  fmt 0%
[8] E="Among mothers who attended at least one ANC visit, proportion who attended only one ANC visit" | F="%" | G="input" | H:I="-" | K:P="-"
    J  =AVERAGE(4.1%,6.1%)   <- as written in J8  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.051
    Q:AD  =Q7/Q6   <- as written in Q8  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0, R=0.05277044855, S=0, T=0, U=0.0578778135, V=0, W=0, X=0.02114803625, Y=0, Z=0.01470588235, AA=0.09512485137, AB=0, AC=0, AD=0.002242152466
[9] E="Proportion of infants whose mothers attended more than one ANC visit during pregnancy" [note] | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J6*(1-J8)   <- as written in J9  fmt 0%
        values: J=0.839865, Q=0.941, R=0.718, S=0.985, T=0.534, U=0.879, V=0.893, W=0.932, X=0.972, Y=0.936, Z=0.938, AA=0.761, AB=0.971, AC=0.852, AD=0.89
[10] E="Adjustment for lower ANC attendance in rural areas" | F="%" | G="input" | H:I="-" | K:P="-"
    J  =(87.7%-89.9%)/89.9%   <- as written in J10  fmt 0%
        values: J=-0.02447163515
    Q:AD  entered values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0  fmt 0%
[11] E="Proportion of infants in targeted areas whose mothers attended more than one ANC visit during pregnancy" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J9*(1+J10)   <- as written in J11  fmt 0%
        values: J=0.8193121301, Q=0.941, R=0.718, S=0.985, T=0.534, U=0.879, V=0.893, W=0.932, X=0.972, Y=0.936, Z=0.938, AA=0.761, AB=0.971, AC=0.852, AD=0.89
[13] C="ITN distribution at antenatal care (ANC) visits"
[14] E="Proportion of pregnant people attending ANC visits who receive an ITN according to past data" | F="%" | G="input" | H:I="-" | K:P="-"
    J  =AVERAGE(54.7%,58%)   <- as written in J14  fmt 0%
        values: J=0.5635
    Q:AD  entered values: Q=0.64, R=0.64, S=0.64, T=0.64, U=0.64, V=0.64, W=0.64, X=0.64, Y=0.64, Z=0.64, AA=0.64, AB=0.64, AC=0.64, AD=0.64  fmt 0%
[15] E="Adjustment for improvement in routine ITN distribution over time" | F="%" | G="input" | H:I="-" | K:P="-"
    J,Q:AD  entered values: J=0.15, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0  fmt 0%
[16] E="Proportion of pregnant people attending ANC visits who receive an ITN during the grant period" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J14*(1+J15)   <- as written in J16  fmt 0%
        values: J=0.648025, Q=0.64, R=0.64, S=0.64, T=0.64, U=0.64, V=0.64, W=0.64, X=0.64, Y=0.64, Z=0.64, AA=0.64, AB=0.64, AC=0.64, AD=0.64
[17] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J11*J16   <- as written in J17  fmt 0%
        values: J=0.5309347431, Q=0.60224, R=0.45952, S=0.6304, T=0.34176, U=0.56256, V=0.57152, W=0.59648, X=0.62208, Y=0.59904, Z=0.60032, AA=0.48704, AB=0.62144, AC=0.54528, AD=0.5696
[19] A="ITN coverage achieved via infant immunization (EPI) visits"
[21] C="Infant vaccination (EPI) attendance"
[22] E="Proportion of infants who attend a relevant EPI visit" | F="%" | G="input" | H:I="-" | K:P="-"
    J  entered values: J=0.56  fmt 0%
    Q:AD  =AVERAGE(0.38,0.6)   <- as written in Q22  fmt 0%
        values: Q=0.49, R=0.49, S=0.49, T=0.49, U=0.49, V=0.49, W=0.49, X=0.49, Y=0.49, Z=0.49, AA=0.49, AB=0.49, AC=0.49, AD=0.49
[23] E="Adjustment for lower EPI attendance in rural areas" | F="%" | G="input" | H:I="-" | K:P="-"
    J  =J10   <- as written in J23  fmt 0%
        values: J=-0.02447163515
    Q:AD  entered values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0  fmt 0%
[24] E="Proportion of infants in targeted areas who attend a relevant EPI visit" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J22*(1+J23)   <- as written in J24  fmt 0%
        values: J=0.5462958843, Q=0.49, R=0.49, S=0.49, T=0.49, U=0.49, V=0.49, W=0.49, X=0.49, Y=0.49, Z=0.49, AA=0.49, AB=0.49, AC=0.49, AD=0.49
[26] C="ITN distribution at infant vaccination (EPI) visits"
[27] E="Proportion of infants attending a relevant EPI visit who receive an ITN according to past data" | F="%" | G="calc" | H:I="-" | K:P="-"
    J  =J14   <- as written in J27  fmt 0%
        values: J=0.5635
    Q:AD  entered values: Q=0.78, R=0.78, S=0.78, T=0.78, U=0.78, V=0.78, W=0.78, X=0.78, Y=0.78, Z=0.78, AA=0.78, AB=0.78, AC=0.78, AD=0.78  fmt 0%
[28] E="Adjustment for improvement in routine ITN distribution over time" | F="%" | G="input" | H:I="-" | K:P="-"
    J,Q:AD  =J15   <- as written in J28  fmt 0%
        values: J=0.15, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0
[29] E="Proportion of infants attending a relevant EPI visit who receive an ITN during the grant period" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J27*(1+J28)   <- as written in J29  fmt 0%
        values: J=0.648025, Q=0.78, R=0.78, S=0.78, T=0.78, U=0.78, V=0.78, W=0.78, X=0.78, Y=0.78, Z=0.78, AA=0.78, AB=0.78, AC=0.78, AD=0.78
[30] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit" | F="%" | G="calc" | H:I="-" | K:P="-"
    J,Q:AD  =J24*J29   <- as written in J30  fmt 0%
        values: J=0.3540133904, Q=0.3822, R=0.3822, S=0.3822, T=0.3822, U=0.3822, V=0.3822, W=0.3822, X=0.3822, Y=0.3822, Z=0.3822, AA=0.3822, AB=0.3822, AC=0.3822, AD=0.3822
[32] A="Funding gaps for routine distribution channels"
[34] C="Routine distribution covered by the Global Fund"
[35] E="Proportion of population living in areas where the Global Fund funds routine ITN distribution" | F="%" | G="input" | H:I="-" | K:AD="-"
    J  entered values: J=0.6  fmt 0%
[36] E="Years the Global Fund will fund routine ITN distribution in the 3-year period following a distribution" | F="#" | G="input" | H:I="-" | K:AD="-"
    J  entered values: J=2
[38] C="Routine distribution covered by PMI"
[39] E="Proportion of population living in areas where PMI funds routine ITN distribution" | F="%" | G="calc" | H:I="-" | K:AD="-"
    J  =1-J35   <- as written in J39  fmt 0%
        values: J=0.4
[40] E="Years PMI will fund routine ITN distribution in the 3-year period following a distribution" | F="%" | G="input" | H:I="-" | K:AD="-"
    J  =3*0.9   <- as written in J40
        values: J=2.7
[42] C="Expected ITNs distributed through routine channels"
[43] E="Total population according to program budget" | F="#" | G="input" | H:AD="-"
[44] E="National birth rate" | F="%" | G="input" | H:AD="-"
[45] E="Live births per year" | F="#" | G="calc" | H:AD="-"
[46] E="Expected ITNs distributed through routine channels over the 3-year period following a distribution" | F="#" | G="calc" | H:AD="-"
[48] C="Government procurement of ITNs"
[49] E="ITNs procured for routine channels by the government over the 3-year-period following a distribution" | F="#" | G="input" | H:AD="-"
[51] C="Overall funding for routine distribution"
[52] E="Number of years of routine coverage provided by the Global Fund and PMI in the 3-year period following a distribution" | F="#" | G="calc" | H:I="-" | K:AD="-"
    J  =SUMPRODUCT({J36,J40},{J35,J39})   <- as written in J52  fmt 0.00
        values: J=2.28
[53] E="Adjustment for funding gaps for routine ITN distribution" | F="%" | G="calc" | H:I="-" | K:P="-"
    J  =(J52/3)-1   <- as written in J53  fmt 0%
        values: J=-0.24
    Q:AD  entered values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0  fmt 0%
```
