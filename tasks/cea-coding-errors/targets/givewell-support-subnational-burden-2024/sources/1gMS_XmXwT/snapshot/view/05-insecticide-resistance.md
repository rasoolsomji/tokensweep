# Insecticide resistance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Supplemental calculations for the insecticide resistance adjustment" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:N  ='Main CEA'!F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Insecticide resistance for standard nets"
[7] C="Resistance to pyrethroid insecticides"
[8] E="Average mosquito mortality rate found in pyrethroid bioassays (2015-2019)"
    F:N  =Inputs!F74   <- as written in F8
        values: F=%, G=input, H=-, I=0.2369133, J=0.5206558, K=0.5206558, L=0.5206558, M=0.7498112, N=0.64
[9] E="Average year pyrethroid bioassays were conducted"
    F:N  =Inputs!F75   <- as written in F9
        values: F=year, G=input, H=-, I=2014.93, J=2016.56, K=2016.56, L=2016.56, M=2017.41, N=2016
[10] E="Expected year of ITN distribution"
    F:N  =Inputs!F76   <- as written in F10
        values: F=year, G=input, H=-, I=2026, J=2026, K=2026, L=2026, M=2026, N=2026
[11] E="Number of years between bioassay data collection and the expected year of ITN distribution" | F="#" | G="calc" | H="-"
    I:N  =I10-I9   <- as written in I11  fmt 0
        values: I=11.07, J=9.44, K=9.44, L=9.44, M=8.59, N=10
[12] E="Expected annual change in mosquito mortality rates over time"
    F:N  =Inputs!F77   <- as written in F12
        values: F=ppt, G=input, H=-0.008333333333, I=-, J=-, K=-, L=-, M=-, N=-
[13] E="Estimated change in mosquito mortality rates between bioassay data collection and the expected year of ITN distribution" | F="%" | G="calc" | H="-"
    I:N  =$H12*I11   <- as written in I13  fmt 0%
        values: I=-0.09225, J=-0.07866666667, K=-0.07866666667, L=-0.07866666667, M=-0.07158333333, N=-0.08333333333
[14] E="Estimated mosquito mortality rate in the year of ITN distribution" | F="%" | G="calc" | H="-"
    I:N  =MAX(I8+I13,0)   <- as written in I14  fmt 0%
        values: I=0.1446633, J=0.4419891333, K=0.4419891333, L=0.4419891333, M=0.6782278667, N=0.5566666667
[15] E="Percentage loss in mosquito mortality as measured in pyrethroid bioassays" | F="%" | G="calc"
    I:N  =I14-1   <- as written in I15  fmt 0%
        values: I=-0.8553367, J=-0.5580108667, K=-0.5580108667, L=-0.5580108667, M=-0.3217721333, N=-0.4433333333
[17] C="Proportion of protection provided by each preventive mechanism by year"
[18] D="Proportion of protection provided by each preventive mechanism in the 1st year"
[19] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 1st year following a distribution" | G="supp"
    F,H:N  =Durability!F72   <- as written in F19
        values: F=%, H=-, I=0.2652890991, J=0.2655985218, K=0.2655985218, L=0.2655985218, M=0.2664845602, N=0.2653325027
[20] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 1st year following a distribution" | G="supp"
    F,H:N  =Durability!F73   <- as written in F20
        values: F=%, H=-, I=0.1743979396, J=0.1734349901, K=0.1734349901, L=0.1734349901, M=0.1706775638, N=0.1742628639
[21] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 1st year following a distribution" | G="supp"
    F,H:N  =Durability!F74   <- as written in F21
        values: F=%, H=-, I=0.5603129613, J=0.5609664882, K=0.5609664882, L=0.5609664882, M=0.562837876, N=0.5604046334
[22] D="Proportion of protection provided by each preventive mechanism in the 2nd year"
[23] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 2nd year following a distribution" | G="supp"
    F,H:N  =Durability!F76   <- as written in F23
        values: F=%, H=-, I=0.2820824776, J=0.2800375758, K=0.2800375758, L=0.2800375758, M=0.2858954956, N=0.2820539685
[24] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 2nd year following a distribution" | G="supp"
    F,H:N  =Durability!F77   <- as written in F24
        values: F=%, H=-, I=0.1977903852, J=0.203605847, K=0.203605847, L=0.203605847, M=0.1869466073, N=0.1978714617
[25] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 2nd year following a distribution" | G="supp"
    F,H:N  =Durability!F78   <- as written in F25
        values: F=%, H=-, I=0.5201271373, J=0.5163565772, K=0.5163565772, L=0.5163565772, M=0.5271578971, N=0.5200745698
[26] D="Proportion of protection provided by each preventive mechanism in the 3rd year"
[27] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 3rd year following a distribution" | G="supp"
    F,H:N  =Durability!F80   <- as written in F27
        values: F=%, H=-, I=0.3338933124, J=0.3277051341, K=0.3277051341, L=0.3277051341, M=0.338943673, N=0.3345704272
[28] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 3rd year following a distribution" | G="supp"
    F,H:N  =Durability!F81   <- as written in F28
        values: F=%, H=-, I=0.2076076979, J=0.2222934214, K=0.2222934214, L=0.2222934214, M=0.1956222321, N=0.2060007759
[29] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 3rd year following a distribution" | G="supp"
    F,H:N  =Durability!F82   <- as written in F29
        values: F=%, H=-, I=0.4584989897, J=0.4500014445, K=0.4500014445, L=0.4500014445, M=0.4654340949, N=0.4594287969
[31] C="Proportion of net effectiveness lost due to insecticide resistance for standard ITNs"
[32] E="Insecticide resistance adjustment for standard ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I19+(I20*(1+I15))+(I21*(1+I15)))-1   <- as written in I32  fmt 0%
        values: I=-0.6284251974, J=-0.4098040053, K=-0.4098040053, L=-0.4098040053, M=-0.2360248279, N=-0.3257025905
[33] E="Insecticide resistance adjustment for standard ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I23+(I24*(1+I15))+(I25*(1+I15)))-1   <- as written in I33  fmt 0%
        values: I=-0.6140612045, J=-0.4017468563, K=-0.4017468563, L=-0.4017468563, M=-0.2297789298, N=-0.3182894073
[34] E="Insecticide resistance adjustment for standard ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I27+(I28*(1+I15))+(I29*(1+I15)))-1   <- as written in I34  fmt 0%
        values: I=-0.569745496, J=-0.3751478408, K=-0.3751478408, L=-0.3751478408, M=-0.2127095046, N=-0.2950071106
[36] A="Insecticide resistance for PBO nets"
[38] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[39] E="Average mosquito mortality rate found in bioassays of pyrethroid plus PBO (2015-2019)"
    F:N  =Inputs!F80   <- as written in F39
        values: F=%, G=input, H=-, I=0.7534879875, J=0.9597, K=0.9597, L=0.9597, M=0.9255039, N=1
[40] E="Average mosquito mortality rate found in the same bioassays of pyrethroid only"
    F:N  =Inputs!F81   <- as written in F40
        values: F=%, G=input, H=-, I=0.4787725417, J=0.5559, K=0.5559, L=0.5559, M=0.691197, N=0.3103333333
[41] E="Initial proportion of resistance that remains when using PBO" | F="%" | G="calc" | H="-"
    I:N  =(1-I39)/(1-I40)   <- as written in I41  fmt 0%
        values: I=0.4729451769, J=0.09074532763, K=0.09074532763, L=0.09074532763, M=0.2412415035, N=0
[42]
    E:N  =Inputs!E82   <- as written in E42
        values: E=Adjustment for PBO washout in the 1st ye…, F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[43]
    E:N  =Inputs!E83   <- as written in E43
        values: E=Adjustment for PBO washout in the 2nd ye…, F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-
[44]
    E:N  =Inputs!E84   <- as written in E44
        values: E=Adjustment for PBO washout in the 3rd ye…, F=%, G=input, H=-0.4, I=-, J=-, K=-, L=-, M=-, N=-
[46] C="Proportion of net effectiveness lost due to insecticide resistance for PBO nets"
[47] E="Insecticide resistance adjustment for PBO nets in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I32*(1-((1-I$41)*(1+$H42)))   <- as written in I47  fmt 0%
        values: I=-0.2972106662, J=-0.03718779873, K=-0.03718779873, L=-0.03718779873, M=-0.05693898434, N=0
[48] E="Insecticide resistance adjustment for PBO nets in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I33*(1-((1-I$41)*(1+$H43)))   <- as written in I48  fmt 0%
        values: I=-0.3551460689, J=-0.1095146913, K=-0.1095146913, L=-0.1095146913, M=-0.09030155755, N=-0.06365788146
[49] E="Insecticide resistance adjustment for PBO nets in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I34*(1-((1-I$41)*(1+$H44)))   <- as written in I49  fmt 0%
        values: I=-0.3895732291, J=-0.1704848845, K=-0.1704848845, L=-0.1704848845, M=-0.1158724182, N=-0.1180028443
[51] A="Insecticide resistance for Dual AI nets"
[53] C="Proportion of net effectiveness lost due to insecticide resistance for chlorfenapyr nets"
[54]
    E:N  =Inputs!E87   <- as written in E54
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-
[55]
    E:N  =Inputs!E88   <- as written in E55
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-
[56]
    E:N  =Inputs!E89   <- as written in E56
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-
[58] C="Proportion of net effectiveness lost due to insecticide resistance for other dual AI nets"
[59] E="Insecticide resistance adjustment for other dual AI nets in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I32   <- as written in I59  fmt 0%
        values: I=-0.6284251974, J=-0.4098040053, K=-0.4098040053, L=-0.4098040053, M=-0.2360248279, N=-0.3257025905
[60] E="Insecticide resistance adjustment for other dual AI nets in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I33   <- as written in I60  fmt 0%
        values: I=-0.6140612045, J=-0.4017468563, K=-0.4017468563, L=-0.4017468563, M=-0.2297789298, N=-0.3182894073
[61] E="Insecticide resistance adjustment for other dual AI nets in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I34   <- as written in I61  fmt 0%
        values: I=-0.569745496, J=-0.3751478408, K=-0.3751478408, L=-0.3751478408, M=-0.2127095046, N=-0.2950071106
[63] A="Insecticide resistance adjustment"
[65] C="Breakdown of nets purchased"
[66] E="Expected proportion of standard ITNs purchased for distributions"
    F:N  =Inputs!F95   <- as written in F66
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[67] E="Expected proportion of PBO nets purchased for distributions"
    F:N  =Inputs!F92   <- as written in F67
        values: F=%, G=input, H=-, I=0.42, J=1, K=1, L=1, M=0.24, N=1
[68] E="Expected proportion of chlorfenapyr nets purchased for distributions"
    F:N  =Inputs!F93   <- as written in F68
        values: F=%, G=input, H=-, I=0.58, J=0, K=0, L=0, M=0.76, N=0
[69] E="Expected proportion of other Dual AI nets purchased for distributions"
    F:N  =Inputs!F94   <- as written in F69
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[71] C="Final insecticide resistance adjustment"
[72] E="Insecticide resistance adjustment for distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT({I32,I47,$H54,I59},{I$66,I$67,I$68,I$69})   <- as written in I72  fmt 0%
        values: I=-0.1538284798, J=-0.03718779873, K=-0.03718779873, L=-0.03718779873, M=-0.05166535624, N=0
[73] E="Insecticide resistance adjustment for distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT({I33,I48,$H55,I60},{I$66,I$67,I$68,I$69})   <- as written in I73  fmt 0%
        values: I=-0.1781613489, J=-0.1095146913, K=-0.1095146913, L=-0.1095146913, M=-0.05967237381, N=-0.06365788146
[74] E="Insecticide resistance adjustment for distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT({I34,I49,$H56,I61},{I$66,I$67,I$68,I$69})   <- as written in I74  fmt 0%
        values: I=-0.1926207562, J=-0.1704848845, K=-0.1704848845, L=-0.1704848845, M=-0.06580938038, N=-0.1180028443
```
