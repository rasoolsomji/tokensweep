# Durability

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:N  ='Main CEA'!F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Net durability for distributed ITNs"
[7] C="Effective coverage lost to physical decay"
[8] D="Condition of surviving ITNs in the 1st year following a distribution"
[9] E="Average proportion of surviving ITNs that are severely damaged in the 1st year following a distribution" | H="-"
    F:G,I:N  =Inputs!F40   <- as written in F9
        values: F=%, G=input, I=0.049732, J=0.042116, K=0.042116, L=0.042116, M=0.02981, N=0.05
[10] E="Average proportion of surviving ITNs that are moderately damaged in the 1st year following a distribution" | H="-"
    F:G,I:N  =Inputs!F41   <- as written in F10
        values: F=%, G=input, I=0.072487, J=0.073744, K=0.073744, L=0.073744, M=0.057466, N=0.07
[11] E="Average proportion of surviving ITNs that are in good condition in the 1st year following a distribution" | H="-"
    F:G,I:N  =Inputs!F42   <- as written in F11
        values: F=%, G=input, I=0.877781, J=0.88414, K=0.88414, L=0.88414, M=0.912724, N=0.88
[12] D="Condition of surviving ITNs in the 2nd year following a distribution"
[13] E="Average proportion of surviving ITNs that are severely damaged in the 2nd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F43   <- as written in F13
        values: F=%, G=input, I=0.179904, J=0.202952, K=0.202952, L=0.202952, M=0.121202, N=0.18
[14] E="Average proportion of surviving ITNs that are moderately damaged in the 2nd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F44   <- as written in F14
        values: F=%, G=input, I=0.189321, J=0.203786, K=0.203786, L=0.203786, M=0.183744, N=0.19
[15] E="Average proportion of surviving ITNs that are in good condition in the 2nd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F45   <- as written in F15
        values: F=%, G=input, I=0.630774, J=0.593262, K=0.593262, L=0.593262, M=0.695054, N=0.63
[16] D="Condition of surviving ITNs in the 3rd year following a distribution"
[17] E="Average proportion of surviving ITNs that are severely damaged in the 3rd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F46   <- as written in F17
        values: F=%, G=input, I=0.286744, J=0.342997, K=0.342997, L=0.342997, M=0.20808, N=0.29
[18] E="Average proportion of surviving ITNs that are moderately damaged in the 3rd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F47   <- as written in F18
        values: F=%, G=input, I=0.248074, J=0.254662, K=0.254662, L=0.254662, M=0.294954, N=0.25
[19] E="Average proportion of surviving ITNs that are in good condition in the 3rd year following a distribution" | H="-"
    F:G,I:N  =Inputs!F48   <- as written in F19
        values: F=%, G=input, I=0.465182, J=0.402341, K=0.402341, L=0.402341, M=0.496966, N=0.47
[21] C="Effective coverage retained by damaged nets"
[22] E="Proportion of physical protective effect retained by severely damaged ITNs"
    F:N  =Inputs!F51   <- as written in F22  fmt 0%
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-
[23] E="Proportion of physical protective effect retained by moderately damaged ITNs"
    F:N  =Inputs!F52   <- as written in F23  fmt 0%
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-
[24] E="Proportion of physical protective effect retained by ITNs in good condition"
    F:N  =Inputs!F53   <- as written in F24  fmt 0%
        values: F=%, G=input, H=0.9, I=-, J=-, K=-, L=-, M=-, N=-
[25] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT(I9:I11,$H22:$H24)   <- as written in I25  fmt 0%
        values: I=0.8312196, J=0.8368096, K=0.8368096, L=0.8368096, M=0.8531656, N=0.832
[26] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT(I13:I15,$H22:$H24)   <- as written in I26  fmt 0%
        values: I=0.6803475, J=0.656124, K=0.656124, L=0.656124, M=0.7295408, N=0.68
[27] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUMPRODUCT(I17:I19,$H22:$H24)   <- as written in I27  fmt 0%
        values: I=0.5713752, J=0.5237376, K=0.5237376, L=0.5237376, M=0.6155544, N=0.577
[28] E="Physical decay rate of CTNs from the Pryce et al. 2018 trials compared to distributed ITNs"
    F:N  =Inputs!F54   <- as written in F28
        values: F=%, G=input, H=0.6666666667, I=-, J=-, K=-, L=-, M=-, N=-
[29] E="Average proportion of the full physical protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="calc" | I:N="-"
    H  =I25   <- as written in H29  fmt 0%
        values: H=0.8312196
[30] E="Proportion of the full physical protection provided by newly distributed CTNs from the Pryce et al. 2018 trials remaining in the 1st year of the trials" | F="%" | G="calc" | I:N="-"
    H  =1-((1-H29)*H28)   <- as written in H30  fmt 0%
        values: H=0.8874797333
[32] C="Pyrethroid content lost due to insecticide decay"
[33] E="Proportion of pyrethroid insecticide remaining on CTNs in the 1st year following a distribution"
    F:N  =Inputs!F57   <- as written in F33
        values: F=%, G=input, H=0.6675, I=-, J=-, K=-, L=-, M=-, N=-
[34] E="Proportion of pyrethroid insecticide remaining on standard nets during the 1st year following a distribution"
    F:N  =Inputs!F58   <- as written in F34
        values: F=%, G=input, H=0.875, I=-, J=-, K=-, L=-, M=-, N=-
[35] E="Proportion of pyrethroid insecticide remaining on standard nets during the 2nd year following a distribution"
    F:N  =Inputs!F59   <- as written in F35
        values: F=%, G=input, H=0.625, I=-, J=-, K=-, L=-, M=-, N=-
[36] E="Proportion of pyrethroid insecticide remaining on standard nets during the 3rd year following a distribution"
    F:N  =Inputs!F60   <- as written in F36
        values: F=%, G=input, H=0.4, I=-, J=-, K=-, L=-, M=-, N=-
[38] C="Relationship between insecticide content and effectiveness"
[39] D="Formula for modeling the relationship between pyrethroid content and effectiveness"
[40] E="Coefficient for x squared"
    F:N  =Inputs!F67   <- as written in F40
        values: F=#, G=input, H=-1, I=-, J=-, K=-, L=-, M=-, N=-
[41] E="Coefficient for x"
    F:N  =Inputs!F68   <- as written in F41
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-
[42] E="Y-intercept"
    F:N  =Inputs!F69   <- as written in F42
        values: F=#, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[43] D="Results of formula"
[44] E="Proportion of the full chemical protection provided by newly distributed CTNs in trials from the Pryce et al. 2018 meta-analysis remaining in the 1st year of the trials" | F="%" | G="calc" | I:N="-"
    H  =(H$40*(H33^2))+(H$41*H33)+H$42   <- as written in H44  fmt 0%
        values: H=0.88944375
[45] E="Proportion of the full chemical protection provided by newly distributed ITNs remaining in the 1st year following a distribution" | F="%" | G="calc" | I:N="-"
    H  =(H$40*(H34^2))+(H$41*H34)+H$42   <- as written in H45  fmt 0%
        values: H=0.984375
[46] E="Proportion of the full chemical protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" | F="%" | G="calc" | I:N="-"
    H  =(H$40*(H35^2))+(H$41*H35)+H$42   <- as written in H46  fmt 0%
        values: H=0.859375
[47] E="Proportion of the full chemical protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" | F="%" | G="calc" | I:N="-"
    H  =(H$40*(H36^2))+(H$41*H36)+H$42   <- as written in H47  fmt 0%
        values: H=0.64
[49] A="Contributions of physical and chemical decay to net effectiveness"
[51] C="ITN effectiveness in the absence of the physical or chemical component"
[52] E="Proportion of the protective effect of ITNs that would remain in the absence of the chemical content of the net"
    F:N  =Inputs!F63   <- as written in F52
        values: F=%, G=input, H=0.2702179, I=-, J=-, K=-, L=-, M=-, N=-
[53] E="Proportion of the protective effect of ITNs that would remain in the absence of the physical barrier created by the net"
    F:N  =Inputs!F64   <- as written in F53
        values: F=%, G=input, H=0.15, I=-, J=-, K=-, L=-, M=-, N=-
[55] C="Proportion of protection provided by each preventive mechanism"
[56] E="Proportion of the protective effect of nets that is solely attributable to the physical barrier of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:N="-"
    H  =H52   <- as written in H56  fmt 0%
        values: H=0.2702179
[57] E="Proportion of the protective effect of nets that is solely attributable to the insecticide content of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:N="-"
    H  =H53   <- as written in H57  fmt 0%
        values: H=0.15
[58] E="Proportion of the protective effect of nets that is jointly attributable to the physical barrier and insecticide content of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:N="-"
    H  =1-SUM(H56:H57)   <- as written in H58  fmt 0%
        values: H=0.5797821
[60] A="Effective coverage provided by distributed ITNs after accounting for physical and chemical decay"
[62] C="Effective coverage provided for each year following a distribution"
[63] E="Effective coverage provided by CTNs in each year following a distribution" | F="%" | G="calc" | I:N="-"
    H  =(H30*H56)+(H44*H57)+(H30*H44*H58)   <- as written in H63  fmt 0%
        values: H=0.8308881853
[64] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I25*$H$56)+($H45*$H$57)+(I25*$H45*$H$58)   <- as written in I64  fmt 0%
        values: I=0.8466628124, J=0.8513636721, K=0.8513636721, L=0.8513636721, M=0.8651181015, N=0.8473190827
[65] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I26*$H$56)+($H46*$H$57)+(I26*$H46*$H$58)   <- as written in I65  fmt 0%
        values: I=0.6517316294, J=0.6331166413, K=0.6331166413, L=0.6331166413, M=0.6895351132, N=0.6514645867
[66] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I27*$H$56)+($H47*$H$57)+(I27*$H47*$H$58)   <- as written in I66  fmt 0%
        values: I=0.4624105992, J=0.4318616332, K=0.4318616332, L=0.4318616332, M=0.4907417678, N=0.4660176622
[68] A="Contributions of physical and chemical decay to net effectiveness"
[70] C="Proportion of protection provided by each preventive mechanism by year"
[71] D="Proportion of protection provided by each preventive mechanism in the 1st year"
[72] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I25*$H56)/I64   <- as written in I72  fmt 0%
        values: I=0.2652890991, J=0.2655985218, K=0.2655985218, L=0.2655985218, M=0.2664845602, N=0.2653325027
[73] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =($H45*$H57)/I64   <- as written in I73  fmt 0%
        values: I=0.1743979396, J=0.1734349901, K=0.1734349901, L=0.1734349901, M=0.1706775638, N=0.1742628639
[74] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I72:I73)   <- as written in I74  fmt 0%
        values: I=0.5603129613, J=0.5609664882, K=0.5609664882, L=0.5609664882, M=0.562837876, N=0.5604046334
[75] D="Proportion of protection provided by each preventive mechanism in the 2nd year"
[76] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I26*$H56)/I65   <- as written in I76  fmt 0%
        values: I=0.2820824776, J=0.2800375758, K=0.2800375758, L=0.2800375758, M=0.2858954956, N=0.2820539685
[77] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =($H46*$H57)/I65   <- as written in I77  fmt 0%
        values: I=0.1977903852, J=0.203605847, K=0.203605847, L=0.203605847, M=0.1869466073, N=0.1978714617
[78] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I76:I77)   <- as written in I78  fmt 0%
        values: I=0.5201271373, J=0.5163565772, K=0.5163565772, L=0.5163565772, M=0.5271578971, N=0.5200745698
[79] D="Proportion of protection provided by each preventive mechanism in the 3rd year"
[80] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I27*$H56)/I66   <- as written in I80  fmt 0%
        values: I=0.3338933124, J=0.3277051341, K=0.3277051341, L=0.3277051341, M=0.338943673, N=0.3345704272
[81] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =($H47*$H57)/I66   <- as written in I81  fmt 0%
        values: I=0.2076076979, J=0.2222934214, K=0.2222934214, L=0.2222934214, M=0.1956222321, N=0.2060007759
[82] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I80:I81)   <- as written in I82  fmt 0%
        values: I=0.4584989897, J=0.4500014445, K=0.4500014445, L=0.4500014445, M=0.4654340949, N=0.4594287969
```
