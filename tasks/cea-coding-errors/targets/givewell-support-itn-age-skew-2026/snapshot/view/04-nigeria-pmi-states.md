# Nigeria - PMI states

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="PMI states" | F="unit" | G="type" | H="People under age 5 overall" | I="<1-year-olds" | J="1-year-olds" | K="2-year-olds" | L="3-year-olds" | M="4-year-olds"
[2] A="Inputs taken from the ITNs CEA" [note]
[4] C="ITN usage"
[5] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H6:M6,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  fmt 0%
        values: H=0.7754223644
[7] C="ITN coverage lost to attrition"
[8] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H9:M9,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  fmt 0%
        values: H=0.8831102534
[9] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H10:M10,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  fmt 0%
        values: H=0.7821520528
[10] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H11:M11,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  fmt 0%
        values: H=0.6793240985
[12] C="ITN coverage lost to physical and chemical decay"
[13] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H14:M14,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  fmt 0%
        values: H=0.8804502639
[14] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H15:M15,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  fmt 0%
        values: H=0.738266251
[15] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H16:M16,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  fmt 0%
        values: H=0.6033268794
[17] C="ITN coverage from routine channels"
[18] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H19:M19,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  fmt 0%
        values: H=0.521864075
[19] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H20:M20,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  fmt 0%
        values: H=0.72508
[20] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H21:M21,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  fmt 0%
        values: H=0
[22] C="Coverage provided by ITNs from other sources"
[23] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H24:M24,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  fmt 0%
        values: H=0.05
[25] A="ITN coverage provided by ITNs from mass distribution only"
[27] C="Disaggregating ITN use by age"
[28] E="Adjustment to ITN usage rates for each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.1, J=0.05, K=0, L=-0.05, M=-0.1  fmt 0%
[29] E="Proportion of people in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:M  =$H5*(1+I28)   <- as written in I29  fmt 0%
        values: I=0.8529646009, J=0.8141934826, K=0.7754223644, L=0.7366512462, M=0.697880128
[31] C="Proportion of people sleeping under ITNs from a mass distribution"
[32] E="Proportion of people sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H8   <- as written in I32  fmt 0%
        values: I=0.7532617848, J=0.7190226127, K=0.6847834407, L=0.6505442687, M=0.6163050966
[33] E="Proportion of people sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H9   <- as written in I33  fmt 0%
        values: I=0.6671480135, J=0.6368231038, K=0.6064981941, L=0.5761732844, M=0.5458483747
[34] E="Proportion of people sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H10   <- as written in I34  fmt 0%
        values: I=0.5794394085, J=0.5531012536, K=0.5267630987, L=0.5004249437, M=0.4740867888
[36] C="Effective coverage provided by ITNs from mass distribution only"
[37] E="Effective coverage rate provided by ITNs from a distribution in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*$H13   <- as written in I37  fmt 0%
        values: I=0.6632095372, J=0.6330636491, K=0.6029177611, L=0.572771873, M=0.542625985
[38] E="Effective coverage rate provided by ITNs from a distribution in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*$H14   <- as written in I38  fmt 0%
        values: I=0.4925328628, J=0.4701450054, K=0.447757148, L=0.4253692906, M=0.4029814332
[39] E="Effective coverage rate provided by ITNs from a distribution in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*$H15   <- as written in I39  fmt 0%
        values: I=0.3495913702, J=0.3337008534, K=0.3178103365, L=0.3019198197, M=0.2860293029
[43] C="Proportion of people sleeping under ITNs from other sources"
[44] E="Proportion of people sleeping under ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =$H18*$H19*$H8*(1+$H20)   <- as written in I44  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.3341629178
    J  =$H18*$H19*$H9*(1+$H20)   <- as written in J44  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.2959610209
    K  =$H18*$H19*$H10*(1+$H20)   <- as written in K44  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.2570516219
    L:M  entered values: L=0, M=0  fmt 0%
[45] E="Proportion of people sleeping under ITNs from other sources" [note] | F="%" | G="calc" | H="-"
    I:M  =$H23   <- as written in I45  fmt 0%
        values: I=0.05, J=0.05, K=0.05, L=0.05, M=0.05
[46] E="Total proportion of people sleeping under ITNs from non-mass-distribution sources" | F="%" | G="calc" | H="-"
    I:M  =SUM(I44:I45)   <- as written in I46  fmt 0%
        values: I=0.3841629178, J=0.3459610209, K=0.3070516219, L=0.05, M=0.05
[48] C="Effective coverage provided by ITNs from other sources"
[49] E="Effective coverage rate provided by ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =I44*$H13   <- as written in I49  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.2942138292
    J  =J44*$H14   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.2184980334
    K  =K44*$H15   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.1550861529
    L:M  =L44   <- as written in L49  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0, M=0
[50] E="Effective coverage rate provided by ITNs from other sources" | F="%" | G="calc" | H="-"
    I:M  =I45*AVERAGE($H13:$H15)   <- as written in I50  fmt 0%
        values: I=0.03703405657, J=0.03703405657, K=0.03703405657, L=0.03703405657, M=0.03703405657
[51] E="Effective coverage rate provided by ITNs from sources other than mass distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I49:I50)   <- as written in I51  fmt 0%
        values: I=0.3312478858, J=0.2555320899, K=0.1921202095, L=0.03703405657, M=0.03703405657
[53] A="Total ITN coverage provided by ITNs from all sources"
[55] C="Effective coverage rate among people who wouldn't use a routine ITN"
[56] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I37   <- as written in I56  fmt 0%
        values: I=0.4084290262, J=0.4140483028, K=0.4177908847, L=0.5441332794, M=0.5154946857
[57] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I38   <- as written in I57  fmt 0%
        values: I=0.3033200011, J=0.3074931594, K=0.3102725895, L=0.4041008261, M=0.3828323616
[58] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I39   <- as written in I58  fmt 0%
        values: I=0.2152913294, J=0.2182533654, K=0.2202261573, L=0.2868238287, M=0.2717278377
[60] C="Effective coverage rate among people who wouldn't use a distributed ITN"
[61] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I32)*I$51   <- as written in I61  fmt 0%
        values: I=0.08173151213, J=0.07179873899, K=0.06055947139, L=0.01294176332, M=0.01420977876
[62] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I33)*I$51   <- as written in I62  fmt 0%
        values: I=0.1102565168, J=0.09280335129, K=0.07559964936, L=0.01569602256, M=0.01681907698
[63] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I34)*I$51   <- as written in I63  fmt 0%
        values: I=0.1393098068, J=0.1141969707, K=0.0909183726, L=0.0185012909, M=0.01947669962
[65] C="Effective coverage rate among people who would use ITNs from both sources" [note]
[66] E="Effective coverage rate among people who would use ITNs from both sources in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*I$46*MAX((I37/I32),(I$51/I$46))   <- as written in I66  fmt 0%
        values: I=0.2547805109, J=0.2190153464, K=0.1851268764, L=0.02863859365, M=0.02713129925
[67] E="Effective coverage rate among people who would use ITNs from both sources in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*I$46*MAX((I38/I33),(I$51/I$46))   <- as written in I67  fmt 0%
        values: I=0.220991369, J=0.1627287386, K=0.1374845585, L=0.02133803401, M=0.02021497959
[68] E="Effective coverage rate among people who would use ITNs from both sources in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*I$46*MAX((I39/I34),(I$51/I$46))   <- as written in I68  fmt 0%
        values: I=0.191938079, J=0.1413351193, K=0.1012018368, L=0.01853276568, M=0.01755735696
[70] C="Overall effective coverage rate following a distribution"
[71] E="Overall effective coverage rate in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I56,I61,I66)   <- as written in I71  fmt 0%
        values: I=0.7449410493, J=0.7048623881, K=0.6634772325, L=0.5857136363, M=0.5568357637
[72] E="Overall effective coverage rate in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I57,I62,I67)   <- as written in I72  fmt 0%
        values: I=0.6345678869, J=0.5630252493, K=0.5233567974, L=0.4411348827, M=0.4198664181
[73] E="Overall effective coverage rate in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I58,I63,I68)   <- as written in I73  fmt 0%
        values: I=0.5465392151, J=0.4737854554, K=0.4123463667, L=0.3238578853, M=0.3087618943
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
        values: H=0.3205744827
[86] E="Mortality-weighted ITN coverage with ITNs routine channels only" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I51:M51,I78:M78,I82:M82)*3   <- as written in H86  fmt 0.00
        values: H=0.1364591197
[87] E="Reduction in mortalities averted as a result of ITNs from counterfactual coverage according to this analysis" | F="%" | G="calc" | I:M="-"
    H  =H86/H85   <- as written in H87  fmt 0%
        values: H=0.4256705605
[88] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H27:M27,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H88; the stored result is all the export keeps  fmt 0%
        values: H=0.3039367393
[89] E="Additional adjustment needed to adjust ITN coverage achieved to account for the age skew of ITNs from non-campaign sources" | F="%" | G="calc" | I:M="-"
    H  =(1-H87)/(1-H88)-1   <- as written in H89  fmt 0%
        values: H=-0.1748890195
[90] E="Countervailing adjustment to account for recipients of non-campaign ITNs being at lower risk of malaria mortality" [note] | F="%" | G="input" | I:M="-"
    H  =DRC!H90   <- as written in H90  fmt 0%
        values: H=-0.1
[91] E="Subjective adjustment for over-conservative assumptions in age skew calculation" [note] | F="%"
    H  ='Côte dIvoire'!H91   <- as written in H91  fmt 0%
        values: H=-0.15
[92] E="Final adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="calc" | I:M="-"
    H  =H89*(1+H90)*(1+H91)   <- as written in H92  fmt 0%
        values: H=-0.1337900999
```
