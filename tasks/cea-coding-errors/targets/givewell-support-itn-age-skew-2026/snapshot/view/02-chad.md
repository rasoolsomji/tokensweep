# Chad

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Chad" | F="unit" | G="type" | H="People under age 5 overall" | I="<1-year-olds" | J="1-year-olds" | K="2-year-olds" | L="3-year-olds" | M="4-year-olds"
[2] A="Inputs taken from the ITNs CEA" [note]
[4] C="ITN usage"
[5] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H6:M6,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  fmt 0%
        values: H=0.7379880336
[7] C="ITN coverage lost to attrition"
[8] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H9:M9,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  fmt 0%
        values: H=0.8567165176
[9] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H10:M10,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  fmt 0%
        values: H=0.7011394415
[10] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H11:M11,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  fmt 0%
        values: H=0.5623015013
[12] C="ITN coverage lost to physical and chemical decay"
[13] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H14:M14,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  fmt 0%
        values: H=0.8426859975
[14] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H15:M15,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  fmt 0%
        values: H=0.6615466802
[15] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H16:M16,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  fmt 0%
        values: H=0.5034589878
[17] C="ITN coverage from routine channels"
[18] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H19:M19,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  fmt 0%
        values: H=0.521864075
[19] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H20:M20,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  fmt 0%
        values: H=0.68011
[20] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H21:M21,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  fmt 0%
        values: H=0
[22] C="Coverage provided by ITNs from other sources"
[23] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H24:M24,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  fmt 0%
        values: H=0.13
[25] A="ITN coverage provided by ITNs from mass distribution only"
[27] C="Disaggregating ITN use by age"
[28] E="Adjustment to ITN usage rates for each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.1, J=0.05, K=0, L=-0.05, M=-0.1  fmt 0%
[29] E="Proportion of people in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:M  =$H5*(1+I28)   <- as written in I29  fmt 0%
        values: I=0.8117868369, J=0.7748874352, K=0.7379880336, L=0.7010886319, M=0.6641892302
[31] C="Proportion of people sleeping under ITNs from a mass distribution"
[32] E="Proportion of people sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H8   <- as written in I32  fmt 0%
        values: I=0.6954711919, J=0.663858865, K=0.6322465381, L=0.6006342112, M=0.5690218843
[33] E="Proportion of people sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H9   <- as written in I33  fmt 0%
        values: I=0.5691757694, J=0.5433041435, K=0.5174325177, L=0.4915608918, M=0.4656892659
[34] E="Proportion of people sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H10   <- as written in I34  fmt 0%
        values: I=0.4564689571, J=0.4357203682, K=0.4149717792, L=0.3942231903, M=0.3734746013
[36] C="Effective coverage provided by ITNs from mass distribution only"
[37] E="Effective coverage rate provided by ITNs from a distribution in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*$H13   <- as written in I37  fmt 0%
        values: I=0.5860638351, J=0.5594245699, K=0.5327853046, L=0.5061460394, M=0.4795067742
[38] E="Effective coverage rate provided by ITNs from a distribution in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*$H14   <- as written in I38  fmt 0%
        values: I=0.3765363407, J=0.3594210525, K=0.3423057643, L=0.3251904761, M=0.3080751879
[39] E="Effective coverage rate provided by ITNs from a distribution in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*$H15   <- as written in I39  fmt 0%
        values: I=0.2298133991, J=0.2193673355, K=0.2089212719, L=0.1984752083, M=0.1880291447
[43] C="Proportion of people sleeping under ITNs from other sources"
[44] E="Proportion of people sleeping under ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =$H18*$H19*$H8*(1+$H20)   <- as written in I44  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.3040700895
    J  =$H18*$H19*$H9*(1+$H20)   <- as written in J44  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.2488518995
    K  =$H18*$H19*$H10*(1+$H20)   <- as written in K44  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.1995748469
    L:M  entered values: L=0, M=0  fmt 0%
[45] E="Proportion of people sleeping under ITNs from other sources" [note] | F="%" | G="calc" | H="-"
    I:M  =$H23   <- as written in I45  fmt 0%
        values: I=0.13, J=0.13, K=0.13, L=0.13, M=0.13
[46] E="Total proportion of people sleeping under ITNs from non-mass-distribution sources" | F="%" | G="calc" | H="-"
    I:M  =SUM(I44:I45)   <- as written in I46  fmt 0%
        values: I=0.4340700895, J=0.3788518995, K=0.3295748469, L=0.13, M=0.13
[48] C="Effective coverage provided by ITNs from other sources"
[49] E="Effective coverage rate provided by ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =I44*$H13   <- as written in I49  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.2562356067
    J  =J44*$H14   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.164627148
    K  =K44*$H15   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.1004777504
    L:M  =L44   <- as written in L49  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0, M=0
[50] E="Effective coverage rate provided by ITNs from other sources" | F="%" | G="calc" | H="-"
    I:M  =I45*AVERAGE($H13:$H15)   <- as written in I50  fmt 0%
        values: I=0.08699997217, J=0.08699997217, K=0.08699997217, L=0.08699997217, M=0.08699997217
[51] E="Effective coverage rate provided by ITNs from sources other than mass distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I49:I50)   <- as written in I51  fmt 0%
        values: I=0.3432355789, J=0.2516271201, K=0.1874777226, L=0.08699997217, M=0.08699997217
[53] A="Total ITN coverage provided by ITNs from all sources"
[55] C="Effective coverage rate among people who wouldn't use a routine ITN"
[56] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I37   <- as written in I56  fmt 0%
        values: I=0.3316710537, J=0.347485509, K=0.3571926694, L=0.4403470543, M=0.4171708935
[57] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I38   <- as written in I57  fmt 0%
        values: I=0.2130931776, J=0.223253704, K=0.2294903944, L=0.2829157142, M=0.2680254134
[58] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I39   <- as written in I58  fmt 0%
        values: I=0.1300582764, J=0.1362596038, K=0.1400660757, L=0.1726734313, M=0.1635853559
[60] C="Effective coverage rate among people who wouldn't use a distributed ITN"
[61] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I32)*I$51   <- as written in I61  fmt 0%
        values: I=0.1045251217, J=0.08458222575, K=0.06894558151, L=0.03474481251, M=0.03749508407
[62] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I33)*I$51   <- as written in I62  fmt 0%
        values: I=0.1478742042, J=0.1149170631, K=0.09047065258, L=0.04423418827, M=0.046485019
[63] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I34)*I$51   <- as written in I63  fmt 0%
        values: I=0.1865591921, J=0.1419880587, K=0.1096797585, L=0.05270256559, M=0.05450769225
[65] C="Effective coverage rate among people who would use ITNs from both sources" [note]
[66] E="Effective coverage rate among people who would use ITNs from both sources in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*I$46*MAX((I37/I32),(I$51/I$46))   <- as written in I66  fmt 0%
        values: I=0.2543927814, J=0.2119390609, K=0.1755926352, L=0.06579898512, M=0.06233588064
[67] E="Effective coverage rate among people who would use ITNs from both sources in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*I$46*MAX((I38/I33),(I$51/I$46))   <- as written in I67  fmt 0%
        values: I=0.1953613747, J=0.136710057, K=0.1128153699, L=0.04276578391, M=0.04051495317
[68] E="Effective coverage rate among people who would use ITNs from both sources in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*I$46*MAX((I39/I34),(I$51/I$46))   <- as written in I68  fmt 0%
        values: I=0.1566763867, J=0.1096390614, K=0.07779796411, L=0.03429740658, M=0.03249227992
[70] C="Overall effective coverage rate following a distribution"
[71] E="Overall effective coverage rate in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I56,I61,I66)   <- as written in I71  fmt 0%
        values: I=0.6905889568, J=0.6440067956, K=0.6017308862, L=0.5408908519, M=0.5170018583
[72] E="Overall effective coverage rate in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I57,I62,I67)   <- as written in I72  fmt 0%
        values: I=0.5563287565, J=0.4748808242, K=0.4327764169, L=0.3699156864, M=0.3550253856
[73] E="Overall effective coverage rate in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I58,I63,I68)   <- as written in I73  fmt 0%
        values: I=0.4732938553, J=0.3878867239, K=0.3275437983, L=0.2596734034, M=0.2505853281
[75] A="Mortalities averted after accounting for age skew"
[77] C="Age breakdown of malaria mortalities among children under age 5"
[78] E="Proportion of malaria mortalities among children under age 5 occurring in each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.452, J=0.292, K=0.142, L=0.072, M=0.042  fmt 0%
[80] C="Moral weight assigned to mortalities averted in each age group" [note]
[81] E="Value assigned to averting a malaria-attributable death" | F="UoV" | G="input" | H="-"
    I  =SUMPRODUCT({84.5,100.7},{0.05,0.33})/SUM(0.05,0.33)   <- as written in I81  (pattern 1 of 4 in this row)  fmt 0.0
        values: I=98.56842105
    J  =I81+((K81-I81)*((1.5-0.5)/(2.5-0.5)))   <- as written in J81  (pattern 2 of 4 in this row)  fmt 0.0
        values: J=112.9342105
    K  entered values: K=127.3
    L  =K81+(134.3-K81)*((3.5-2.5)/(7-2.5))   <- as written in L81  (pattern 3 of 4 in this row)  fmt 0.0
        values: L=128.8555556
    M  =K81+(134.3-K81)*((4.5-2.5)/(7-2.5))   <- as written in M81  (pattern 4 of 4 in this row)  fmt 0.0
        values: M=130.4111111
[82] E="Relative weight assigned to deaths attributed at each age" | F="%" | G="calc" | H="-"
    I:M  =I81/SUM($I81:$M81)   <- as written in I82  fmt 0%
        values: I=0.1648110367, J=0.1888313125, K=0.2128515882, L=0.2154525503, M=0.2180535123
[84] C="Reduction in mortalities averted as a result of counterfactual coverage"
[85] E="Mortality-weighted ITN coverage with ITNs from both sources" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I71:M71,I78:M78,I82:M82)+SUMPRODUCT(I72:M72,I78:M78,I82:M82)+SUMPRODUCT(I73:M73,I78:M78,I82:M82)   <- as written in H85  fmt 0.00
        values: H=0.2808343216
[86] E="Mortality-weighted ITN coverage with ITNs routine channels only" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I51:M51,I78:M78,I82:M82)*3   <- as written in H86  fmt 0.00
        values: H=0.1417693747
[87] E="Reduction in mortalities averted as a result of ITNs from counterfactual coverage according to this analysis" | F="%" | G="calc" | I:M="-"
    H  =H86/H85   <- as written in H87  fmt 0%
        values: H=0.504814988
[88] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H27:M27,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H88; the stored result is all the export keeps  fmt 0%
        values: H=0.4010539081
[89] E="Additional adjustment needed to adjust ITN coverage achieved to account for the age skew of ITNs from non-campaign sources" | F="%" | G="calc" | I:M="-"
    H  =(1-H87)/(1-H88)-1   <- as written in H89  fmt 0%
        values: H=-0.1732394306
[90] E="Countervailing adjustment to account for recipients of non-campaign ITNs being at lower risk of malaria mortality" [note] | F="%" | G="input" | I:M="-"
    H  =DRC!H90   <- as written in H90  fmt 0%
        values: H=-0.1
[91] E="Subjective adjustment for over-conservative assumptions in age skew calculation" [note] | F="%"
    H  ='Côte dIvoire'!H91   <- as written in H91  fmt 0%
        values: H=-0.15
[92] E="Final adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="calc" | I:M="-"
    H  =H89*(1+H90)*(1+H91)   <- as written in H92  fmt 0%
        values: H=-0.1325281644
```
