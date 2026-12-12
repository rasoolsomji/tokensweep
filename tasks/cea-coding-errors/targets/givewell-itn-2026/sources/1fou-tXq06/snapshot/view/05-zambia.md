# Zambia

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Zambia" | F="unit" | G="type" | H="People under age 5 overall" | I="<1-year-olds" | J="1-year-olds" | K="2-year-olds" | L="3-year-olds" | M="4-year-olds"
[2] A="Inputs taken from the ITNs CEA" [note]
[4] C="ITN usage"
[5] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H6:M6,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  fmt 0%
        values: H=0.7735558833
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
        values: H=0.7367492824
[19] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H20:M20,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  fmt 0%
        values: H=0.7
[20] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H21:M21,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  fmt 0%
        values: H=0
[22] C="Coverage provided by ITNs from other sources"
[23] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H24:M24,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  fmt 0%
        values: H=0.07
[25] A="ITN coverage provided by ITNs from mass distribution only"
[27] C="Disaggregating ITN use by age"
[28] E="Adjustment to ITN usage rates for each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.1, J=0.05, K=0, L=-0.05, M=-0.1  fmt 0%
[29] E="Proportion of people in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:M  =$H5*(1+I28)   <- as written in I29  fmt 0%
        values: I=0.8509114717, J=0.8122336775, K=0.7735558833, L=0.7348780892, M=0.696200295
[31] C="Proportion of people sleeping under ITNs from a mass distribution"
[32] E="Proportion of people sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H8   <- as written in I32  fmt 0%
        values: I=0.7386231639, J=0.7050493837, K=0.6714756035, L=0.6379018234, M=0.6043280432
[33] E="Proportion of people sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H9   <- as written in I33  fmt 0%
        values: I=0.6084488305, J=0.5807920655, K=0.5531353005, L=0.5254785355, M=0.4978217704
[34] E="Proportion of people sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H10   <- as written in I34  fmt 0%
        values: I=0.4917207785, J=0.469369834, K=0.4470188895, L=0.4246679451, M=0.4023170006
[36] C="Effective coverage provided by ITNs from mass distribution only"
[37] E="Effective coverage rate provided by ITNs from a distribution in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*$H13   <- as written in I37  fmt 0%
        values: I=0.6423895053, J=0.6131899824, K=0.5839904594, L=0.5547909364, M=0.5255914134
[38] E="Effective coverage rate provided by ITNs from a distribution in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*$H14   <- as written in I38  fmt 0%
        values: I=0.4203232054, J=0.4012176052, K=0.3821120049, L=0.3630064047, M=0.3439008045
[39] E="Effective coverage rate provided by ITNs from a distribution in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*$H15   <- as written in I39  fmt 0%
        values: I=0.2570171502, J=0.2453345525, K=0.2336519548, L=0.221969357, M=0.2102867593
[43] C="Proportion of people sleeping under ITNs from other sources"
[44] E="Proportion of people sleeping under ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =$H18*$H19*$H8*(1+$H20)   <- as written in I44  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.4476682626
    J  =$H18*$H19*$H9*(1+$H20)   <- as written in J44  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.3687715796
    K  =$H18*$H19*$H10*(1+$H20)   <- as written in K44  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.2980244831
    L:M  entered values: L=0, M=0  fmt 0%
[45] E="Proportion of people sleeping under ITNs from other sources" [note] | F="%" | G="calc" | H="-"
    I:M  =$H23   <- as written in I45  fmt 0%
        values: I=0.07, J=0.07, K=0.07, L=0.07, M=0.07
[46] E="Total proportion of people sleeping under ITNs from non-mass-distribution sources" | F="%" | G="calc" | H="-"
    I:M  =SUM(I44:I45)   <- as written in I46  fmt 0%
        values: I=0.5176682626, J=0.4387715796, K=0.3680244831, L=0.07, M=0.07
[48] C="Effective coverage provided by ITNs from other sources"
[49] E="Effective coverage rate provided by ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =I44*$H13   <- as written in I49  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.3893425062
    J  =J44*$H14   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.2547515003
    K  =K44*$H15   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.1557741847
    L:M  =L44   <- as written in L49  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0, M=0
[50] E="Effective coverage rate provided by ITNs from other sources" | F="%" | G="calc" | H="-"
    I:M  =I45*AVERAGE($H13:$H15)   <- as written in I50  fmt 0%
        values: I=0.04860828986, J=0.04860828986, K=0.04860828986, L=0.04860828986, M=0.04860828986
[51] E="Effective coverage rate provided by ITNs from sources other than mass distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I49:I50)   <- as written in I51  fmt 0%
        values: I=0.4379507961, J=0.3033597901, K=0.2043824745, L=0.04860828986, M=0.04860828986
[53] A="Total ITN coverage provided by ITNs from all sources"
[55] C="Effective coverage rate among people who wouldn't use a routine ITN"
[56] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I37   <- as written in I56  fmt 0%
        values: I=0.3098448462, J=0.3441396452, K=0.3690676724, L=0.5159555709, M=0.4888000145
[57] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I38   <- as written in I57  fmt 0%
        values: I=0.2027352219, J=0.2251747228, K=0.2414854318, L=0.3375959564, M=0.3198277481
[58] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I39   <- as written in I58  fmt 0%
        values: I=0.1239675286, J=0.1376887234, K=0.1476623149, L=0.206431502, M=0.1955666861
[60] C="Effective coverage rate among people who wouldn't use a distributed ITN"
[61] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I32)*I$51   <- as written in I61  fmt 0%
        values: I=0.1144701935, J=0.08947615705, K=0.06714462909, L=0.01760097313, M=0.01923293717
[62] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I33)*I$51   <- as written in I62  fmt 0%
        values: I=0.1714801464, J=0.127170831, K=0.09133131306, L=0.02306567689, M=0.02441002494
[63] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I34)*I$51   <- as written in I63  fmt 0%
        values: I=0.2226012897, J=0.1609718558, K=0.1130196477, L=0.02796590729, M=0.02905234848
[65] C="Effective coverage rate among people who would use ITNs from both sources" [note]
[66] E="Effective coverage rate among people who would use ITNs from both sources in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*I$46*MAX((I37/I32),(I$51/I$46))   <- as written in I66  fmt 0%
        values: I=0.3325446592, J=0.2690503372, K=0.2149227869, L=0.03883536555, M=0.03679139894
[67] E="Effective coverage rate among people who would use ITNs from both sources in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*I$46*MAX((I38/I33),(I$51/I$46))   <- as written in I67  fmt 0%
        values: I=0.2664706497, J=0.1761889591, K=0.1406265731, L=0.02554261297, M=0.02419826492
[68] E="Effective coverage rate among people who would use ITNs from both sources in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*I$46*MAX((I39/I34),(I$51/I$46))   <- as written in I68  fmt 0%
        values: I=0.2153495064, J=0.1423879343, K=0.0913628268, L=0.02064238257, M=0.01955594138
[70] C="Overall effective coverage rate following a distribution"
[71] E="Overall effective coverage rate in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I56,I61,I66)   <- as written in I71  fmt 0%
        values: I=0.7568596988, J=0.7026661394, K=0.6511350885, L=0.5723919095, M=0.5448243506
[72] E="Overall effective coverage rate in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I57,I62,I67)   <- as written in I72  fmt 0%
        values: I=0.640686018, J=0.5285345129, K=0.473443318, L=0.3862042462, M=0.368436038
[73] E="Overall effective coverage rate in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I58,I63,I68)   <- as written in I73  fmt 0%
        values: I=0.5619183247, J=0.4410485135, K=0.3520447894, L=0.2550397919, M=0.244174976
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
        values: H=0.3122327198
[86] E="Mortality-weighted ITN coverage with ITNs routine channels only" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I51:M51,I78:M78,I82:M82)*3   <- as written in H86  fmt 0.00
        values: H=0.1701854818
[87] E="Reduction in mortalities averted as a result of ITNs from counterfactual coverage according to this analysis" | F="%" | G="calc" | I:M="-"
    H  =H86/H85   <- as written in H87  fmt 0%
        values: H=0.5450597295
[88] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input" | I:M="-"
    H  =FILTER('Inputs from CEA'!H27:M27,'Inputs from CEA'!H$2:M$2=A$1)   <- Google-only formula recovered from the export wrapper, as in H88; the stored result is all the export keeps  fmt 0%
        values: H=0.3933552043
[89] E="Additional adjustment needed to adjust ITN coverage achieved to account for the age skew of ITNs from non-campaign sources" | F="%" | G="calc" | I:M="-"
    H  =(1-H87)/(1-H88)-1   <- as written in H89  fmt 0%
        values: H=-0.2500714195
[90] E="Countervailing adjustment to account for recipients of non-campaign ITNs being at lower risk of malaria mortality" [note] | F="%" | G="input" | I:M="-"
    H  =DRC!H90   <- as written in H90  fmt 0%
        values: H=-0.1
[91] E="Subjective adjustment for over-conservative assumptions in age skew calculation" [note] | F="%"
    H  ='Côte dIvoire'!H91   <- as written in H91  fmt 0%
        values: H=-0.15
[92] E="Final adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="calc" | I:M="-"
    H  =H89*(1+H90)*(1+H91)   <- as written in H92  fmt 0%
        values: H=-0.1913046359
```
