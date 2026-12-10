# Insecticide resistance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda"
[3] A="Supplemental calculations for the insecticide resistance adjustment" | F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:P  ='Main CEA'!F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Insecticide resistance for standard nets"
[7] C="Resistance to pyrethroid insecticides"
[8] E="Average mosquito mortality rate found in pyrethroid bioassays (2015-2019)"
    F:P  =Inputs!F106   <- as written in F8
        values: F=%, G=input, H=-, I=0.2369133, J=0.5206558, K=0.7017647, L=0.7498112, M=0.7498112, N=0.517, O=0.2285474, P=0.4379605
[9] E="Average year pyrethroid bioassays were conducted"
    F:P  =Inputs!F107   <- as written in F9
        values: F=year, G=input, H=-, I=2014.93, J=2016.56, K=2016.97, L=2017.41, M=2017.41, N=2020, O=2015.47, P=2016.11
[10] E="Expected year of ITN distribution"
    F:P  =Inputs!F108   <- as written in F10
        values: F=year, G=input, H=-, I=2026, J=2024, K=2025, L=2023, M=2023, N=2023, O=2023, P=2023
[11] E="Number of years between bioassay data collection and the expected year of ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =I10-I9   <- as written in I11  fmt 0
        values: I=11.07, J=7.44, K=8.03, L=5.59, M=5.59, N=3, O=7.53, P=6.89
[12] E="Expected annual change in mosquito mortality rates over time"
    F:P  =Inputs!F109   <- as written in F12
        values: F=ppt, G=input, H=-0.008333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[13] E="Estimated change in mosquito mortality rates between bioassay data collection and the expected year of ITN distribution" | F="%" | G="calc" | H="-"
    I:P  =$H12*I11   <- as written in I13  fmt 0%
        values: I=-0.09225, J=-0.062, K=-0.06691666667, L=-0.04658333333, M=-0.04658333333, N=-0.025, O=-0.06275, P=-0.05741666667
[14] E="Estimated mosquito mortality rate in the year of ITN distribution" | F="%" | G="calc" | H="-"
    I:P  =MAX(I8+I13,0)   <- as written in I14  fmt 0%
        values: I=0.1446633, J=0.4586558, K=0.6348480333, L=0.7032278667, M=0.7032278667, N=0.492, O=0.1657974, P=0.3805438333
[16] C="Role of insecticide in the protective effect of nets"
[17] E="Proportion of the protective effect of ITNs that is due to the physical barrier of the net"
    F:P  =Inputs!F112   <- as written in F17
        values: F=%, G=input, H=0.2702179, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[18] E="Proportion of the protective effect of ITNs that is due to pyrethroid insecticide" | F="%" | G="calc" | I:P="-"
    H  =1-H17   <- as written in H18  fmt 0%
        values: H=0.7297821
[20] C="ITN effectiveness compared to trial contexts"
[21] E="Effectiveness of ITNs in upcoming distributions relative to nets in studies included in Cochrane reviews" | F="%" | G="calc" | H="-"
    I:P  =$H17+(I14*$H18)   <- as written in I21  fmt 0%
        values: I=0.3757905869, J=0.6049366929, K=0.7335186309, L=0.7834210093, M=0.7834210093, N=0.6292706932, O=0.3912138747, P=0.5479319778
[22] E="Reduction in effectiveness caused by resistance to pyrethroid insecticide" | F="%" | G="calc" | H="-"
    I:P  =1-I21   <- as written in I22  fmt 0%
        values: I=0.6242094131, J=0.3950633071, K=0.2664813691, L=0.2165789907, M=0.2165789907, N=0.3707293068, O=0.6087861253, P=0.4520680222
[24] A="Insecticide resistance for PBO nets"
[26] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[27] E="Average mosquito mortality rate found in bioassays of pyrethroid plus PBO (2015-2019)"
    F:P  =Inputs!F115   <- as written in F27
        values: F=%, G=input, H=-, I=0.54575, J=0.9597, K=0.8975, L=0.9255039, M=0.9255039, N=0.9563198, O=0.928, P=0.9541395
[28] E="Average mosquito mortality rate found in the same bioassays of pyrethroid only"
    F:P  =Inputs!F116   <- as written in F28
        values: F=%, G=input, H=-, I=0.4292125, J=0.5559, K=0.6, L=0.691197, M=0.691197, N=0.5614558, O=0.1115, P=0.5084116
[29] E="Initial proportion of resistance that remains when using PBO" | F="%" | G="calc" | H="-"
    I:P  =(1-I27)/(1-I28)   <- as written in I29  fmt 0%
        values: I=0.7958303221, J=0.09074532763, K=0.25625, L=0.2412415035, M=0.2412415035, N=0.09960273104, O=0.08103545301, P=0.09329044379
[30] E="Reduction in effectiveness due to insecticide resistance in areas where PBO nets are effective" | F="%" | G="calc" | H="-"
    I:P  =I22*I29   <- as written in I30  fmt 0%
        values: I=0.4967647783, J=0.03585014924, K=0.06828585082, L=0.05224784134, M=0.05224784134, N=0.03692565143, O=0.04933325945, P=0.04217362641
[32] C="External validity adjustments for country representativeness" [note]
[33] E="Proportion of bioassay test sites with confirmed pyrethroid insecticide resistance (2015-2019)"
    F:P  =Inputs!F117   <- as written in F33
        values: F=%, G=input, H=-, I=1, J=0.8051948, K=0.7647059, L=0.6246787, M=0.6246787, N=0.8873604, O=1, P=0.9868421
[34] E="Proportion of test sites detected to have relevant resistance mechanism (2015-2019)"
    F:P  =Inputs!F118   <- as written in F34
        values: F=%, G=input, H=-, I=0.7142857, J=1, K=0.7916667, L=0.7916667, M=0.7916667, N=0.9166667, O=0.7916667, P=0.8333333
[35] E="Estimated proportion of country where PBO nets are more effective than standard ITNs" | F="%" | G="calc" | H="-"
    I:P  =I33*I34   <- as written in I35  fmt 0%
        values: I=0.7142857, J=0.8051948, K=0.6053921963, L=0.494537325, M=0.494537325, N=0.8134137296, O=0.7916667, P=0.8223683838
[37] A="Insecticide resistance for Dual AI nets"
[39] C="Resistance to insecticides used in Dual AI nets"
[40] E="Reduction in effectiveness due to insecticide resistance with chlorfenapyr nets"
    F:P  =Inputs!F121   <- as written in F40
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[41] E="Reduction in effectiveness due to insecticide resistance with other Dual AI nets" [note] | F="%" | G="calc"
    H:P  =H22   <- as written in H41  fmt "$"#,##0
        values: H=-, I=0.6242094131, J=0.3950633071, K=0.2664813691, L=0.2165789907, M=0.2165789907, N=0.3707293068, O=0.6087861253, P=0.4520680222
[43] A="Insecticide resistance adjustment"
[45] C="Breakdown of nets purchased"
[46] E="Expected proportion of standard ITNs purchased for distributions"
    F:P  =Inputs!F127   <- as written in F46
        values: F=%, G=input, H=-, I=0.7, J=0, K=0.7, L=0, M=0, N=0.81, O=0.5, P=0
[47] E="Expected proportion of PBO nets purchased for distributions"
    F:P  =Inputs!F124   <- as written in F47
        values: F=%, G=input, H=-, I=0.3, J=0.5, K=0.3, L=1, M=1, N=0.19, O=0.5, P=1
[48] E="Expected proportion of chlorfenapyr nets purchased for distributions"
    F:P  =Inputs!F125   <- as written in F48
        values: F=%, G=input, H=-, I=0, J=0.45, K=0, L=0, M=0, N=0, O=0, P=0
[49] E="Expected proportion of other Dual AI nets purchased for distributions"
    F:P  =Inputs!F126   <- as written in F49
        values: F=%, G=input, H=-, I=0, J=0.05, K=0, L=0, M=0, N=0, O=0, P=0
[51] C="Final net breakdown"
[52] E="Proportion of nets that are standard nets" | F="%" | G="calc" | H="-"
    I:P  =I46   <- as written in I52  fmt 0%
        values: I=0.7, J=0, K=0.7, L=0, M=0, N=0.81, O=0.5, P=0
[53] E="Proportion of nets that are PBO nets distributed to areas where PBO nets are effective" | F="%" | G="calc" | H="-"
    I:P  =MIN(I35,I47)   <- as written in I53  fmt 0%
        values: I=0.3, J=0.5, K=0.3, L=0.494537325, M=0.494537325, N=0.19, O=0.5, P=0.8223683838
[54] E="Proportion of nets that are PBO nets distributed to areas where PBO nets are not effective" | F="%" | G="calc" | H="-"
    I:P  =I47-I53   <- as written in I54  fmt 0%
        values: I=0, J=0, K=0, L=0.505462675, M=0.505462675, N=0, O=0, P=0.1776316162
[55] E="Proportion of nets that are chlorfenapyr nets" | F="%" | G="calc" | H="-"
    I:P  =I48   <- as written in I55  fmt 0%
        values: I=0, J=0.45, K=0, L=0, M=0, N=0, O=0, P=0
[56] E="Proportion of nets that are other Dual AI nets" | F="%" | G="calc" | H="-"
    I:P  =I49   <- as written in I56  fmt 0%
        values: I=0, J=0.05, K=0, L=0, M=0, N=0, O=0, P=0
[58] C="Insecticide resistance adjustment by net type"
[59] E="Adjustment for standard nets" | F="%" | G="calc" | H="-"
    I:P  =-I22   <- as written in I59  fmt 0%
        values: I=-0.6242094131, J=-0.3950633071, K=-0.2664813691, L=-0.2165789907, M=-0.2165789907, N=-0.3707293068, O=-0.6087861253, P=-0.4520680222
[60] E="Adjustment for PBO nets distributed to areas where PBO nets are effective" | F="%" | G="calc" | H="-"
    I:P  =-I30   <- as written in I60  fmt 0%
        values: I=-0.4967647783, J=-0.03585014924, K=-0.06828585082, L=-0.05224784134, M=-0.05224784134, N=-0.03692565143, O=-0.04933325945, P=-0.04217362641
[61] E="Adjustment for PBO nets distributed to areas where PBO nets are not effective" | F="%" | G="calc" | H="-"
    I:P  =-I22   <- as written in I61  fmt 0%
        values: I=-0.6242094131, J=-0.3950633071, K=-0.2664813691, L=-0.2165789907, M=-0.2165789907, N=-0.3707293068, O=-0.6087861253, P=-0.4520680222
[62] E="Adjustment for chlorfenapyr nets" | F="%" | G="calc" | H="-"
    I:P  =-$H40   <- as written in I62  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[63] E="Adjustment for other Dual AI nets" | F="%" | G="calc" | H="-"
    I:P  =-I41   <- as written in I63  fmt 0%
        values: I=-0.6242094131, J=-0.3950633071, K=-0.2664813691, L=-0.2165789907, M=-0.2165789907, N=-0.3707293068, O=-0.6087861253, P=-0.4520680222
[65] C="Final insecticide resistance adjustment incorporating Dual AI nets"
[66] E="Adjustment for insecticide resistance" | F="%" | G="calc" | H="-"
    I:P  =SUMPRODUCT(I52:I56,I59:I63)   <- as written in I66  fmt 0%
        values: I=-0.5859760227, J=-0.03767823997, K=-0.2070227136, L=-0.1353111037, M=-0.1353111037, N=-0.3073066123, O=-0.3290596923, P=-0.1149838304
```
