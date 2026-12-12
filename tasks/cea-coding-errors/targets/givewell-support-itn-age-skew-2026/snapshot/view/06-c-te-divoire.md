# Côte dIvoire

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Côte d'Ivoire" | F="unit" | G="type" | H="People under age 5 overall" | I="<1-year-olds" | J="1-year-olds" | K="2-year-olds" | L="3-year-olds" | M="4-year-olds"
[2] A="Inputs taken from the ITNs CEA" [note]
[4] C="ITN usage"
[5] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H6:M6,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  fmt 0%
        values: H=0.7609371142
[7] C="ITN coverage lost to attrition"
[8] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H9:M9,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  fmt 0%
        values: H=0.8680376144
[9] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H10:M10,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  fmt 0%
        values: H=0.7150553857
[10] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H11:M11,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  fmt 0%
        values: H=0.5778753664
[12] C="ITN coverage lost to physical and chemical decay"
[13] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H14:M14,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  fmt 0%
        values: H=0.8697121032
[14] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H15:M15,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  fmt 0%
        values: H=0.6908110992
[15] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H16:M16,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  fmt 0%
        values: H=0.5226892202
[17] C="ITN coverage from routine channels"
[18] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H19:M19,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  fmt 0%
        values: H=0.74755
[19] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H20:M20,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  fmt 0%
        values: H=0.645514
[20] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H21:M21,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  fmt 0%
        values: H=0
[22] C="Coverage provided by ITNs from other sources"
[23] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H24:M24,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  fmt 0%
        values: H=0.0454
[25] A="ITN coverage provided by ITNs from mass distribution only"
[27] C="Disaggregating ITN use by age"
[28] E="Adjustment to ITN usage rates for each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.1, J=0.05, K=0, L=-0.05, M=-0.1  fmt 0%
[29] E="Proportion of people in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:M  =$H5*(1+I28)   <- as written in I29  fmt 0%
        values: I=0.8370308256, J=0.7989839699, K=0.7609371142, L=0.7228902585, M=0.6848434028
[31] C="Proportion of people sleeping under ITNs from a mass distribution"
[32] E="Proportion of people sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H8   <- as written in I32  fmt 0%
        values: I=0.726574241, J=0.6935481391, K=0.6605220373, L=0.6274959354, M=0.5944698336
[33] E="Proportion of people sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H9   <- as written in I33  fmt 0%
        values: I=0.5985233998, J=0.5713177907, K=0.5441121817, L=0.5169065726, M=0.4897009635
[34] E="Proportion of people sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H10   <- as written in I34  fmt 0%
        values: I=0.4836994951, J=0.4617131544, K=0.4397268137, L=0.417740473, M=0.3957541323
[36] C="Effective coverage provided by ITNs from mass distribution only"
[37] E="Effective coverage rate provided by ITNs from a distribution in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*$H13   <- as written in I37  fmt 0%
        values: I=0.6319104113, J=0.6031872108, K=0.5744640102, L=0.5457408097, M=0.5170176092
[38] E="Effective coverage rate provided by ITNs from a distribution in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*$H14   <- as written in I38  fmt 0%
        values: I=0.4134666077, J=0.394672671, K=0.3758787343, L=0.3570847976, M=0.3382908609
[39] E="Effective coverage rate provided by ITNs from a distribution in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*$H15   <- as written in I39  fmt 0%
        values: I=0.2528245119, J=0.2413324886, K=0.2298404653, L=0.2183484421, M=0.2068564188
[43] C="Proportion of people sleeping under ITNs from other sources"
[44] E="Proportion of people sleeping under ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =$H18*$H19*$H8*(1+$H20)   <- as written in I44  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.4188750149
    J  =$H18*$H19*$H9*(1+$H20)   <- as written in J44  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.3450528299
    K  =$H18*$H19*$H10*(1+$H20)   <- as written in K44  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.2788560642
    L:M  entered values: L=0, M=0  fmt 0%
[45] E="Proportion of people sleeping under ITNs from other sources" [note] | F="%" | G="calc" | H="-"
    I:M  =$H23   <- as written in I45  fmt 0%
        values: I=0.0454, J=0.0454, K=0.0454, L=0.0454, M=0.0454
[46] E="Total proportion of people sleeping under ITNs from non-mass-distribution sources" | F="%" | G="calc" | H="-"
    I:M  =SUM(I44:I45)   <- as written in I46  fmt 0%
        values: I=0.4642750149, J=0.3904528299, K=0.3242560642, L=0.0454, M=0.0454
[48] C="Effective coverage provided by ITNs from other sources"
[49] E="Effective coverage rate provided by ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =I44*$H13   <- as written in I49  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.3643006702
    J  =J44*$H14   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.2383663247
    K  =K44*$H15   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.1457550587
    L:M  =L44   <- as written in L49  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0, M=0
[50] E="Effective coverage rate provided by ITNs from other sources" | F="%" | G="calc" | H="-"
    I:M  =I45*AVERAGE($H13:$H15)   <- as written in I50  fmt 0%
        values: I=0.03152594799, J=0.03152594799, K=0.03152594799, L=0.03152594799, M=0.03152594799
[51] E="Effective coverage rate provided by ITNs from sources other than mass distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I49:I50)   <- as written in I51  fmt 0%
        values: I=0.3958266182, J=0.2698922727, K=0.1772810067, L=0.03152594799, M=0.03152594799
[53] A="Total ITN coverage provided by ITNs from all sources"
[55] C="Effective coverage rate among people who wouldn't use a routine ITN"
[56] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I37   <- as written in I56  fmt 0%
        values: I=0.3385301957, J=0.3676710573, K=0.3881905713, L=0.520964177, M=0.4935450098
[57] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I38   <- as written in I57  fmt 0%
        values: I=0.2215043923, J=0.2405716097, K=0.2539977753, L=0.3408731478, M=0.3229324558
[58] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I39   <- as written in I58  fmt 0%
        values: I=0.1354444079, J=0.1471035355, K=0.1553133007, L=0.2084354228, M=0.1974651374
[60] C="Effective coverage rate among people who wouldn't use a distributed ITN"
[61] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I32)*I$51   <- as written in I61  fmt 0%
        values: I=0.1082291935, J=0.08270898921, K=0.06018299499, L=0.01174354377, M=0.01278472294
[62] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I33)*I$51   <- as written in I62  fmt 0%
        values: I=0.1589151249, J=0.1156980157, K=0.08082025139, L=0.01522997827, M=0.01608766089
[63] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I34)*I$51   <- as written in I63  fmt 0%
        values: I=0.2043654828, J=0.1452794601, K=0.09932579451, L=0.01835628357, M=0.0190494238
[65] C="Effective coverage rate among people who would use ITNs from both sources" [note]
[66] E="Effective coverage rate among people who would use ITNs from both sources in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*I$46*MAX((I37/I32),(I$51/I$46))   <- as written in I66  fmt 0%
        values: I=0.2933802156, J=0.2355161534, K=0.186273439, L=0.02477663276, M=0.02347259946
[67] E="Effective coverage rate among people who would use ITNs from both sources in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*I$46*MAX((I38/I33),(I$51/I$46))   <- as written in I67  fmt 0%
        values: I=0.2369114932, J=0.154194257, K=0.121880959, L=0.01629596973, M=0.01543828711
[68] E="Effective coverage rate among people who would use ITNs from both sources in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*I$46*MAX((I39/I34),(I$51/I$46))   <- as written in I68  fmt 0%
        values: I=0.1914611353, J=0.1246128126, K=0.07795521222, L=0.01316966443, M=0.01247652419
[70] C="Overall effective coverage rate following a distribution"
[71] E="Overall effective coverage rate in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I56,I61,I66)   <- as written in I71  fmt 0%
        values: I=0.7401396048, J=0.6858962, K=0.6346470052, L=0.5574843535, M=0.5298023322
[72] E="Overall effective coverage rate in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I57,I62,I67)   <- as written in I72  fmt 0%
        values: I=0.6173310104, J=0.5104638825, K=0.4566989857, L=0.3723990958, M=0.3544584038
[73] E="Overall effective coverage rate in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I58,I63,I68)   <- as written in I73  fmt 0%
        values: I=0.531271026, J=0.4169958082, K=0.3325943074, L=0.2399613708, M=0.2289910854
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
        values: H=0.3010406885
[86] E="Mortality-weighted ITN coverage with ITNs routine channels only" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I51:M51,I78:M78,I82:M82)*3   <- as written in H86  fmt 0.00
        values: H=0.1515136151
[87] E="Reduction in mortalities averted as a result of ITNs from counterfactual coverage according to this analysis" | F="%" | G="calc" | I:M="-"
    H  =H86/H85   <- as written in H87  fmt 0%
        values: H=0.5032994571
[88] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H27:M27,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H88; the stored result is all the export keeps  fmt 0%
        values: H=0.3812112743
[89] E="Additional adjustment needed to adjust ITN coverage achieved to account for the age skew of ITNs from non-campaign sources" | F="%" | G="calc" | I:M="-"
    H  =(1-H87)/(1-H88)-1   <- as written in H89  fmt 0%
        values: H=-0.1973018863
[90] E="Countervailing adjustment to account for recipients of non-campaign ITNs being at lower risk of malaria mortality" [note] | F="%" | G="input" | I:M="-"
    H  =DRC!H90   <- as written in H90  fmt 0%
        values: H=-0.1
[91] E="Subjective adjustment for over-conservative assumptions in age skew calculation" [note] | F="%"
    H  entered values: H=-0.15  fmt 0%
[92] E="Final adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="calc" | I:M="-"
    H  =H89*(1+H90)*(1+H91)   <- as written in H92  fmt 0%
        values: H=-0.150935943
```
