# Summary All-cause Mortality Rat

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Overall" | C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Madagascar" | I="Mali" | J="Niger" | K="Adamawa" | L="Akwa Ibom" | M="Anambra" | N="Benue" | O="Delta" | P="Ebonyi" | Q="Edo" | R="Ekiti" | S="Imo" | T="Kogi" | U="Nasarawa" | V="Ogun" | W="Osun" | X="Rivers" | Y="Taraba" | Z="Kaduna" | AA="Niger" | AB="Plateau" | AC="Sokoto" | AD="Kebbi" | AE="FCT (Abuja)" | AF="Angola" | AG="Chad" | AH="Togo" | AI="Uganda" | AK="Kenya" [note]
[2] A="All-cause mortality"
[3] A="Probability of death under 5, GBD 2021"
    C:J,AF:AI,AK  =filter('GBD 2021 (2021) Probability of '!$G$4:$G$16,'GBD 2021 (2021) Probability of '!$B$4:$B$16 = C$1)/1000   <- Google-only formula recovered from the export wrapper, as in C3; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=0.095538, D=0.065501, E=0.068546, F=0.057826, G=0.086781, H=0.057589, I=0.097718, J=0.088725, AF=0.054703, AG=0.111836, AH=0.056661, AI=0.064587, AK=0.036602
    K:AE  =filter('Estimated ACM in Nigeria'!$D$7:$D$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = K$1)   <- Google-only formula recovered from the export wrapper, as in K3; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.118841297, L=0.06013788, M=0.054148055, N=0.085483012, O=0.07191419, P=0.088568103, Q=0.063369596, R=0.070656955, S=0.051662426, T=0.054692493, U=0.074437746, V=0.06218455, W=0.046340817, X=0.072072748, Y=0.11497779, Z=0.095868046, AA=0.087941889, AB=0.066384868, AC=0.158421519, AD=0.1281887, AE=0.064340544
    AJ  EMPTY (no value, no formula)
[4] A="Probability of death under 5, IGME 2021"
    C:J,AF:AI,AK  =filter('UN IGME 2021'!$H$4:$H$216,'UN IGME 2021'!$B$4:$B$216 = C$1,'UN IGME 2021'!$C$4:$C$216 = "Under-five mortality rate",'UN IGME 2021'!$G$4:$G$216 = 2021)/1000   <- Google-only formula recovered from the export wrapper, as in C4; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=0.08140612, D=0.07217524, E=0.07150552, F=0.07815375, G=0.09866227, H=0.06628965, I=0.09666583, J=0.1192955, AF=0.06912662, AG=0.1063822, AH=0.0623857, AI=0.04198585, AK=0.04188902
    K:AE  =filter('Estimated ACM in Nigeria'!$F$7:$F$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = K$1)   <- Google-only formula recovered from the export wrapper, as in K4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.12259, L=0.11696, M=0.06851, N=0.08209, O=0.06488, P=0.09584, Q=0.0716, R=0.10206, S=0.10384, T=0.15019, U=0.14083, V=0.05534, W=0.07278, X=0.08421, Y=0.15086, Z=0.19395, AA=0.13653, AB=0.11959, AC=0.16726, AD=0.25254, AE=0.09957
    AJ  EMPTY (no value, no formula)
[5] A="Probability of death under 5, DHS/MICS surveys, countries" | AA="-" [note]
    C:Z,AB:AI,AK  =iferror(if(filter('Other mortality estimates'!$E$4:$E$37,'Other mortality estimates'!$B$4:$B$37 = C$1,'Other mortality estimates'!$C$4:$C$37 = "Country") = 0, "-", (filter('Other mortality estimates'!$E$4:$E$37,'Other mortality estimates'!$B$4:$B$37 = C$1,'Other mortality estimates'!$C$4:$C$37 = "Country")/1000)),"-")   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  fmt 0.0%
        values: C=0.048, D=0.08, E=0.074, F=0.0832, G=0.111, H=-, I=0.101, J=0.11821, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AK=-
    AJ  EMPTY (no value, no formula)
[6] A="Probability of death under 5, DHS/MICS surveys, Nigerian states"
    C:AI,AK  =iferror(filter('Estimated ACM in Nigeria'!$K$7:$K$43,'Estimated ACM in Nigeria'!$A$7:$A$43 = C$1),"-")   <- Google-only formula recovered from the export wrapper, as in C6; the stored result is all the export keeps  fmt 0.00%
        values: C=-, D=-, E=-, F=-, G=-, H=-, I=-, J=0.08097797798, K=0.07618048618, L=0.0840813, M=0.03241092241, N=0.03931131131, O=0.0790813, P=0.04707758908, Q=0.07206463333, R=0.08003770437, S=0.06807758908, T=0.07497797798, U=0.08031131131, V=0.05270437104, W=0.0573710377, X=0.08974796667, Y=0.09818048618, Z=0.1217835498, AA=0.08097797798, AB=0.07531131131, AC=0.1624502165, AD=0.1914502165, AE=0.04064464464, AF=-, AG=-, AH=-, AI=-, AK=-
    AJ  EMPTY (no value, no formula)
[7] A="Probability of death under 5, DHS/MICS surveys, compiled"
    C:AI,AK  =IF(ISNUMBER(C5),C5,IF(ISNUMBER(C6),C6,0))   <- as written in C7  fmt 0.0%
        values: C=0.048, D=0.08, E=0.074, F=0.0832, G=0.111, H=0, I=0.101, J=0.11821, K=0.07618048618, L=0.0840813, M=0.03241092241, N=0.03931131131, O=0.0790813, P=0.04707758908, Q=0.07206463333, R=0.08003770437, S=0.06807758908, T=0.07497797798, U=0.08031131131, V=0.05270437104, W=0.0573710377, X=0.08974796667, Y=0.09818048618, Z=0.1217835498, AA=0.08097797798, AB=0.07531131131, AC=0.1624502165, AD=0.1914502165, AE=0.04064464464, AF=0, AG=0, AH=0, AI=0, AK=0
    AJ  EMPTY (no value, no formula)
[9] A="Weight on GBD 2021"
    B:AI,AK  =(1-B11)*2/3   <- as written in B9  fmt 0%
        values: B=0.4, C=0.4, D=0.6666666667, E=0.6666666667, F=0.4, G=0.6666666667, H=0.6666666667, I=0.6666666667, J=0.6666666667, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4, V=0.4, W=0.4, X=0.4, Y=0.4, Z=0.4, AA=0.4, AB=0.4, AC=0.4, AD=0.4, AE=0.4, AF=0.6666666667, AG=0.6666666667, AH=0.6666666667, AI=0.6666666667, AK=0.6666666667
    AJ  EMPTY (no value, no formula)
[10] A="Weight on IGME 2021"
    B:AI,AK  =(1-B11)*1/3   <- as written in B10  fmt 0%
        values: B=0.2, C=0.2, D=0.3333333333, E=0.3333333333, F=0.2, G=0.3333333333, H=0.3333333333, I=0.3333333333, J=0.3333333333, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.3333333333, AG=0.3333333333, AH=0.3333333333, AI=0.3333333333, AK=0.3333333333
    AJ  EMPTY (no value, no formula)
[11] A="Weight on recent DHS or MICS, if available"
    B  entered values: B=0.4  fmt 0%
    C:J,AF:AI,AK  =if(filter('Other mortality estimates'!$G$4:$G$37,'Other mortality estimates'!$B$4:$B$37 = C$1,'Other mortality estimates'!$C$4:$C$37 = "Country") = "Yes", $B$11,0%)   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.4, D=0, E=0, F=0.4, G=0, H=0, I=0, J=0, AF=0, AG=0, AH=0, AI=0, AK=0
    K:AE  =if(filter('Other mortality estimates'!$G$4:$G$37,'Other mortality estimates'!$B$4:$B$37 = K$1,'Other mortality estimates'!$C$4:$C$37 = "State") = "Yes", $B$11,0%)   <- Google-only formula recovered from the export wrapper, as in K11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4, V=0.4, W=0.4, X=0.4, Y=0.4, Z=0.4, AA=0.4, AB=0.4, AC=0.4, AD=0.4, AE=0.4
    AJ  EMPTY (no value, no formula)
[13] A="Adjustment factor for all-cause mortality rate"
    C:AI,AK  =average.weighted(C3,C9,C4,C10,C7,C11)/C3-1   <- Google-only formula recovered from the export wrapper, as in C13; the stored result is all the export keeps  fmt 0.0%
        values: C=-0.2286166342, D=0.03396507941, E=0.01439189255, F=0.2458262719, G=0.04563698659, H=0.05036060127, I=-0.00358913745, J=0.1148511318, K=-0.1372804247, L=0.348229635, M=-0.1075285906, N=-0.2239893311, O=0.02030205722, P=-0.170962521, Q=0.08086047658, R=0.141994638, S=0.3290898502, T=0.4975764296, U=0.2099455957, V=-0.08299459568, W=0.2093170883, X=0.131777102, Y=0.003979207395, Z=0.3127485493, AA=0.07882543655, AB=0.2140789634, AC=0.02133027888, AD=0.3914141151, AE=-0.03780615442, AF=0.08789048742, AG=-0.0162553501, AH=0.03367807369, AI=-0.1166444744, AK=0.04814873504
    AJ  EMPTY (no value, no formula)
```
