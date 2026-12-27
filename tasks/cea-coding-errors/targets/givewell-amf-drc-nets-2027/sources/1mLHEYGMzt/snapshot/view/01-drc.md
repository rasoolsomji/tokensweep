# DRC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="unit" | G="type" | H="People under age 5 overall" | I="<1-year-olds" | J="1-year-olds" | K="2-year-olds" | L="3-year-olds" | M="4-year-olds"
[2] A="Inputs taken from a snapshot of the ITNs CEA for DRC" [note]
[4] C="ITN usage"
[5] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.87055  fmt 0%
[7] C="ITN coverage lost to attrition"
[8] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.92662  fmt 0%
[9] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.71244  fmt 0%
[10] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.53752  fmt 0%
[12] C="ITN coverage lost to physical and chemical decay"
[13] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.85136  fmt 0%
[14] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.63312  fmt 0%
[15] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.43186  fmt 0%
[17] C="ITN coverage from routine channels"
[18] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.61396  fmt 0%
[19] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.75403  fmt 0%
[20] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=-0.24  fmt 0%
[22] C="Coverage provided by ITNs from other sources"
[23] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.1  fmt 0%
[25] A="ITN coverage provided by ITNs from mass distribution only"
[27] C="Disaggregating ITN use by age"
[28] E="Adjustment to ITN usage rates for each age group" [note] | F="%" | G="input" | H="-"
    I:M  entered values: I=0.1, J=0.05, K=0, L=-0.05, M=-0.1  fmt 0%
[29] E="Proportion of people in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:M  =$H5*(1+I28)   <- as written in I29  fmt 0%
        values: I=0.957605, J=0.9140775, K=0.87055, L=0.8270225, M=0.783495
[31] C="Proportion of people sleeping under ITNs from a mass distribution"
[32] E="Proportion of people sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H8   <- as written in I32  fmt 0%
        values: I=0.8873359451, J=0.8470024931, K=0.806669041, L=0.766335589, M=0.7260021369
[33] E="Proportion of people sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H9   <- as written in I33  fmt 0%
        values: I=0.6822361062, J=0.6512253741, K=0.620214642, L=0.5892039099, M=0.5581931778
[34] E="Proportion of people sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I$29*$H10   <- as written in I34  fmt 0%
        values: I=0.5147318396, J=0.4913349378, K=0.467938036, L=0.4445411342, M=0.4211442324
[36] C="Effective coverage provided by ITNs from mass distribution only"
[37] E="Effective coverage rate provided by ITNs from a distribution in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*$H13   <- as written in I37  fmt 0%
        values: I=0.7554423302, J=0.7211040425, K=0.6867657547, L=0.652427467, M=0.6180891793
[38] E="Effective coverage rate provided by ITNs from a distribution in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*$H14   <- as written in I38  fmt 0%
        values: I=0.4319373236, J=0.4123038089, K=0.3926702941, L=0.3730367794, M=0.3534032647
[39] E="Effective coverage rate provided by ITNs from a distribution in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*$H15   <- as written in I39  fmt 0%
        values: I=0.2222920922, J=0.2121879062, K=0.2020837202, L=0.1919795342, M=0.1818753482
[43] C="Proportion of people sleeping under ITNs from other sources"
[44] E="Proportion of people sleeping under ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =$H18*$H19*$H8*(1+$H20)   <- as written in I44  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.3260197909
    J  =$H18*$H19*$H9*(1+$H20)   <- as written in J44  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.2506632059
    K  =$H18*$H19*$H10*(1+$H20)   <- as written in K44  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.1891197665
    L:M  entered values: L=0, M=0  fmt 0%
[45] E="Proportion of people sleeping under ITNs from other sources" [note] | F="%" | G="calc" | H="-"
    I:M  =$H23   <- as written in I45  fmt 0%
        values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1
[46] E="Total proportion of people sleeping under ITNs from non-mass-distribution sources" | F="%" | G="calc" | H="-"
    I:M  =SUM(I44:I45)   <- as written in I46  fmt 0%
        values: I=0.4260197909, J=0.3506632059, K=0.2891197665, L=0.1, M=0.1
[48] C="Effective coverage provided by ITNs from other sources"
[49] E="Effective coverage rate provided by ITNs from routine channels" [note] | F="%" | G="calc" | H="-"
    I  =I44*$H13   <- as written in I49  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.2775602092
    J  =J44*$H14   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.1586998889
    K  =K44*$H15   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.08167326235
    L:M  =L44   <- as written in L49  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0, M=0
[50] E="Effective coverage rate provided by ITNs from other sources" | F="%" | G="calc" | H="-"
    I:M  =I45*AVERAGE($H13:$H15)   <- as written in I50  fmt 0%
        values: I=0.063878, J=0.063878, K=0.063878, L=0.063878, M=0.063878
[51] E="Effective coverage rate provided by ITNs from sources other than mass distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I49:I50)   <- as written in I51  fmt 0%
        values: I=0.3414382092, J=0.2225778889, K=0.1455512623, L=0.063878, M=0.063878
[53] A="Total ITN coverage provided by ITNs from all sources"
[55] C="Effective coverage rate among people who wouldn't use a routine ITN"
[56] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I37   <- as written in I56  fmt 0%
        values: I=0.4336089467, J=0.4682393872, K=0.4882082001, L=0.5871847203, M=0.5562802613
[57] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I38   <- as written in I57  fmt 0%
        values: I=0.2479234753, J=0.2677240334, K=0.2791415504, L=0.3357331015, M=0.3180629383
[58] E="Effective coverage rate among people who wouldn't use an ITN from a routine channel in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I$46)*I39   <- as written in I58  fmt 0%
        values: I=0.1275912616, J=0.1377814148, K=0.1436573222, L=0.1727815808, M=0.1636878134
[60] C="Effective coverage rate among people who wouldn't use a distributed ITN"
[61] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I32)*I$51   <- as written in I61  fmt 0%
        values: I=0.03846781314, J=0.03405386211, K=0.02813956513, L=0.01492601525, M=0.0175024355
[62] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I33)*I$51   <- as written in I62  fmt 0%
        values: I=0.1084967348, J=0.07762951994, K=0.05527823828, L=0.02624083264, M=0.02822173619
[63] E="Effective coverage rate among people who wouldn't use a distributed ITN in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:M  =(1-I34)*I$51   <- as written in I63  fmt 0%
        values: I=0.1656890917, J=0.1132175957, K=0.07744229051, L=0.03548160143, M=0.03697614872
[65] C="Effective coverage rate among people who would use ITNs from both sources" [note]
[66] E="Effective coverage rate among people who would use ITNs from both sources in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I32*I$46*MAX((I37/I32),(I$51/I$46))   <- as written in I66  fmt 0%
        values: I=0.3218333836, J=0.2528646553, K=0.1985575546, L=0.0652427467, M=0.06180891793
[67] E="Effective coverage rate among people who would use ITNs from both sources in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I33*I$46*MAX((I38/I33),(I$51/I$46))   <- as written in I67  fmt 0%
        values: I=0.2329414743, J=0.144948369, K=0.1135287437, L=0.03763716736, M=0.03565626381
[68] E="Effective coverage rate among people who would use ITNs from both sources in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =I34*I$46*MAX((I39/I34),(I$51/I$46))   <- as written in I68  fmt 0%
        values: I=0.1757491175, J=0.1093602932, K=0.06810897184, L=0.02839639857, M=0.02690185128
[70] C="Overall effective coverage rate following a distribution"
[71] E="Overall effective coverage rate in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I56,I61,I66)   <- as written in I71  fmt 0%
        values: I=0.7939101434, J=0.7551579046, K=0.7149053199, L=0.6673534823, M=0.6355916148
[72] E="Overall effective coverage rate in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I57,I62,I67)   <- as written in I72  fmt 0%
        values: I=0.5893616845, J=0.4903019223, K=0.4479485324, L=0.3996111015, M=0.3819409383
[73] E="Overall effective coverage rate in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:M  =SUM(I58,I63,I68)   <- as written in I73  fmt 0%
        values: I=0.4690294708, J=0.3603593037, K=0.2892085846, L=0.2366595808, M=0.2275658134
[75] A="Mortalities averted after accounting for age skew"
[77] C="Age breakdown of malaria mortalities among children under age 5"
[78] E="Proportion of malaria mortalities among children under age 5 occuring in each age group" [note] | F="%" | G="input" | H="-"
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
        values: H=0.3020432488
[86] E="Mortality-weighted ITN coverage with ITNs routine channels only" | F="arbitrary" | G="calc" | I:M="-"
    H  =SUMPRODUCT(I51:M51,I78:M78,I82:M82)*3   <- as written in H86  fmt 0.00
        values: H=0.1310494902
[87] E="Reduction in mortalities averted as a result of ITNs from counterfactual coverage according to this analysis" | F="%" | G="calc" | I:M="-"
    H  =H86/H85   <- as written in H87  fmt 0%
        values: H=0.4338765747
[88] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=0.31744  fmt 0%
[89] E="Additional adjustment needed to adjust ITN coverage achieved to account for the age skew of ITNs from non-campaign sources" | F="%" | G="calc" | I:M="-"
    H  =(1-H87)/(1-H88)-1   <- as written in H89  fmt 0%
        values: H=-0.1705880431
[90] E="Countervailing adjustment to account for recipients of non-campaign ITNs being at lower risk of malaria mortality" [note] | F="%" | G="input" | I:M="-"
    H  entered values: H=-0.1  fmt 0%
[91] E="Final adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="calc" | I:M="-"
    H  =H89*(1+H90)   <- as written in H91  fmt 0%
        values: H=-0.1535292388
```
