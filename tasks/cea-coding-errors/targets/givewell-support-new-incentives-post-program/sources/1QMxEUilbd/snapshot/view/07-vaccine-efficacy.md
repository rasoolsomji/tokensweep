# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AV  ='Main CEA'!F242   <- as written in F4
        values: F=xcash, G=calc, H=-, I=21.39114891, J=10.77619826, K=19.52561827, L=9.693123654, M=13.30715077, N=17.80064461, O=31.36997896, P=41.54799237, Q=32.68178926, R=1.785172416, S=4.131099056, T=1.658439343, U=1.878061499, V=2.678268296, W=3.14602545, X=5.132451214, Y=1.471267389, Z=2.212361064, AA=1.056305042, AB=1.612482185, AC=1.242582399, AD=1.066346268, AE=1.465675873, AF=1.188054144, AG=5.48021291, AH=2.169610875, AI=2.088129924, AJ=1.135485463, AK=3.43473097, AL=7.815409297, AM=9.477277401, AN=5.541521515, AO=2.568215017, AP=2.36596712, AQ=1.17499937, AR=1.775570235, AS=2.325215401, AT=1.607487976, AU=6.646152192, AV=11.50633892
[5] A="Vaccine efficacy"
[7] C="Vaccine efficacy rates from meta-analyses"
[8] E="BCG vaccine efficacy rate from Mangtani et al. 2014"
    F:AV  =Inputs!F17   <- as written in F8
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[9] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)"
    F:AV  =Inputs!F18   <- as written in F9
        values: F=%, G=input, H=0.84, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[10] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)"
    F:AV  =Inputs!F19   <- as written in F10
        values: F=%, G=input, H=0.82, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[11] E="PCV vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F20   <- as written in F11
        values: F=%, G=input, H=0.58, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[12] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F21   <- as written in F12
        values: F=%, G=input, H=0.46, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[13] E="Measles vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F22   <- as written in F13
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[15] A="Adjustments for geography-specific vaccine efficacy"
[17] C="Measles vaccine efficacy implied by different data sources"
[18] E="Measles vaccine efficacy rate from the LiST meta-analysis" | G="feed"
    F,H:AV  =F13   <- as written in F18
        values: F=%, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[19] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy"
    F:AV  =Inputs!F25   <- as written in F19
        values: F=%, G=input, H=0.2572674, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[20] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AV  =Inputs!F26   <- as written in F20
        values: F=%, G=input, H=0.686, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[21] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AV  =Inputs!F27   <- as written in F21
        values: F=%, G=input, H=0.73, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[23] C="Weights assigned to data sources for measles vaccine efficacy"
[24] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F28   <- as written in F24
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[25] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot"
    F:AV  =Inputs!F29   <- as written in F25
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[26] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AV  =Inputs!F30   <- as written in F26
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[27] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AV  =Inputs!F31   <- as written in F27
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[29] C="Adjustment for geography-specific vaccine efficacy"
[30] E="Estimated measles vaccine efficacy rate in New Incentives' program areas" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H18:H21,H24:H27)   <- as written in H30  fmt 0%
        values: H=0.63205348
[31] E="Adjustment for geography-specific measles vaccine efficacy" | F="%" | G="calc" | I:AV="-"
    H  =(H30/H18)-1   <- as written in H31  fmt 0%
        values: H=-0.2564076706
[32] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines"
    F:J,M:AV  =Inputs!F32   <- as written in F32  (pattern 1 of 2 in this row)
        values: F=%, G=input, H=0.75, I=-, J=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
    K:L  =Inputs!K31   <- as written in K32  (pattern 2 of 2 in this row)  fmt 0
        values: K=-, L=-
[33] E="Adjustment for geography-specific vaccine efficacy for non-measles vaccines" | F="%" | G="calc" | I:AV="-"
    H  =H31*H32   <- as written in H33  fmt 0%
        values: H=-0.1923057529
[35] C="Adjusted vaccine efficacy in program areas"
[36] E="BCG vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H8*(1+H$33)   <- as written in H36  fmt 0%
        values: H=0.68654011
[37] E="DTP vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H9*(1+H$33)   <- as written in H37  fmt 0%
        values: H=0.6784631675
[38] E="Hib vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H10*(1+H$33)   <- as written in H38  fmt 0%
        values: H=0.6623092826
[39] E="PCV vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H11*(1+H$33)   <- as written in H39  fmt 0%
        values: H=0.4684626633
[40] E="Rotavirus vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H12*(1+H$33)   <- as written in H40  fmt 0%
        values: H=0.3715393536
[41] E="Measles vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H13*(1+H31)   <- as written in H41  fmt 0%
        values: H=0.63205348
[43] A="Vaccine efficacy assuming perfect coverage"
[45] C="Vaccine coverage in trials"
[46] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates"
    F:AV  =Inputs!F35   <- as written in F46
        values: F=%, G=input, H=0.95, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[48] C="Vaccine efficacy with universal coverage"
[49] E="BCG vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H36/H$46   <- as written in H49  fmt 0%
        values: H=0.7226738
[50] E="DTP vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H37/H$46   <- as written in H50  fmt 0%
        values: H=0.7141717553
[51] E="Hib vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H38/H$46   <- as written in H51  fmt 0%
        values: H=0.6971676659
[52] E="PCV vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H39/H$46   <- as written in H52  fmt 0%
        values: H=0.4931185929
[53] E="Rotavirus vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H40/H$46   <- as written in H53  fmt 0%
        values: H=0.3910940565
[54] E="Measles vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H41/H$46   <- as written in H54  fmt 0%
        values: H=0.6653194526
[56] A="Aggregated vaccine efficacy estimates for the intervention report" [note]
[58] C="Vaccine efficacy with universal coverage before adjusting for lower efficacy in program areas"
[59] E="Overall vaccine efficacy rate with universal coverage before adjusting for lower efficacy in program areas, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:K,M:AV  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!I51:I56)   <- as written in I59  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.6263184146, J=0.6211107946, K=0.6563234693, M=0.6163541982, N=0.644421966, O=0.6497737352, P=0.6316623763, Q=0.6460303058, R=0.5881940015, S=0.615654885, T=0.6303643094, U=0.6371958398, V=0.6227646462, W=0.607644791, X=0.6215971804, Y=0.6384233817, Z=0.6282873336, AA=0.6308142668, AB=0.6296432095, AC=0.6325378619, AD=0.6423942368, AE=0.6295589911, AF=0.6291162736, AG=0.6340043915, AH=0.6707854452, AI=0.6418054809, AJ=0.6263749389, AK=0.6336818596, AL=0.6228587727, AM=0.6228587727, AN=0.6228587727, AO=0.6266844912, AP=0.621478494, AQ=0.6372491972, AR=0.6420996029, AS=0.6251632236, AT=0.6287705019, AU=0.6124161542, AV=0.6612913451
    L  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!AG51:AG56)   <- as written in L59  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.6340043915
[61] C="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines"
[62] E="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:K,M:AV  =SUMPRODUCT({$H33,$H33,$H33,$H33,$H33,$H31},{'Aggregation across vaccines'!I51,'Aggregation across vaccines'!I52,'Aggregation across vaccines'!I53,'Aggregation across vaccines'!I54,'Aggregation across vaccines'!I55,'Aggregation across vaccines'!I56})   <- as written in I62  (pattern 1 of 2 in this row)  fmt 0%
        values: I=-0.1953777923, J=-0.194644286, K=-0.1960266591, M=-0.1940469871, N=-0.1965966937, O=-0.196499346, P=-0.1956255385, Q=-0.1962220205, R=-0.1901284623, S=-0.1940060519, T=-0.1949564981, U=-0.1941093708, V=-0.1952374749, W=-0.1941350186, X=-0.1961098747, Y=-0.1950848612, Z=-0.1945060753, AA=-0.1944452469, AB=-0.1943184471, AC=-0.1951423564, AD=-0.1945838022, AE=-0.1941296294, AF=-0.1940772868, AG=-0.194975314, AH=-0.1951702224, AI=-0.1968298255, AJ=-0.1946288006, AK=-0.1948121247, AL=-0.19496701, AM=-0.19496701, AN=-0.19496701, AO=-0.1947003495, AP=-0.1946257044, AQ=-0.1952034814, AR=-0.1954561923, AS=-0.1946676821, AT=-0.1944629823, AU=-0.1941694374, AV=-0.1968509459
    L  =SUMPRODUCT({$H33,$H33,$H33,$H33,$H33,$H31},{'Aggregation across vaccines'!AG51,'Aggregation across vaccines'!AG52,'Aggregation across vaccines'!AG53,'Aggregation across vaccines'!AG54,'Aggregation across vaccines'!AG55,'Aggregation across vaccines'!AG56})   <- as written in L62  (pattern 2 of 2 in this row)  fmt 0%
        values: L=-0.194975314
```
