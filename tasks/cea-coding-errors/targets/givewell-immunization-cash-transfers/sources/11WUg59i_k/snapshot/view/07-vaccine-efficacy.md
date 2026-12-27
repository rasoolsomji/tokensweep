# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AS  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[5] A="Vaccine efficacy"
[7] C="Vaccine efficacy rates from meta-analyses"
[8] E="BCG vaccine efficacy rate from Mangtani et al. 2014"
    F:AS  =Inputs!F16   <- as written in F8
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[9] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)"
    F:AS  =Inputs!F17   <- as written in F9
        values: F=%, G=input, H=0.84, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[10] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)"
    F:AS  =Inputs!F18   <- as written in F10
        values: F=%, G=input, H=0.82, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[11] E="PCV vaccine efficacy rate from the LiST meta-analysis"
    F:AS  =Inputs!F19   <- as written in F11
        values: F=%, G=input, H=0.58, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[12] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis"
    F:AS  =Inputs!F20   <- as written in F12
        values: F=%, G=input, H=0.46, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[13] E="Measles vaccine efficacy rate from the LiST meta-analysis"
    F:AS  =Inputs!F21   <- as written in F13
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[15] A="Adjustments for geography-specific vaccine efficacy"
[17] C="Measles vaccine efficacy implied by different data sources"
[18] E="Measles vaccine efficacy rate from the LiST meta-analysis" | G="feed"
    F,H:AS  =F13   <- as written in F18
        values: F=%, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[19] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy"
    F:AS  =Inputs!F24   <- as written in F19
        values: F=%, G=input, H=0.2572674, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[20] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AS  =Inputs!F25   <- as written in F20
        values: F=%, G=input, H=0.686, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[21] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AS  =Inputs!F26   <- as written in F21
        values: F=%, G=input, H=0.73, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[23] C="Weights assigned to data sources for measles vaccine efficacy"
[24] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis"
    F:AS  =Inputs!F27   <- as written in F24
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[25] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot"
    F:AS  =Inputs!F28   <- as written in F25
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[26] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AS  =Inputs!F29   <- as written in F26
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[27] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AS  =Inputs!F30   <- as written in F27
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[29] C="Adjustment for geography-specific vaccine efficacy"
[30] E="Estimated measles vaccine efficacy rate in New Incentives' program areas" | F="%" | G="calc" | I:AS="-"
    H  =SUMPRODUCT(H18:H21,H24:H27)   <- as written in H30  fmt 0%
        values: H=0.63205348
[31] E="Adjustment for geography-specific measles vaccine efficacy" | F="%" | G="calc" | I:AS="-"
    H  =(H30/H18)-1   <- as written in H31  fmt 0%
        values: H=-0.2564076706
[32] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines"
    F:AS  =Inputs!F31   <- as written in F32
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[33] E="Adjustment for geography-specific vaccine efficacy for non-measles vaccines" | F="%" | G="calc" | I:AS="-"
    H  =H31*H32   <- as written in H33  fmt 0%
        values: H=-0.1923057529
[35] C="Adjusted vaccine efficacy in program areas"
[36] E="BCG vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AS="-"
    H  =H8*(1+H$33)   <- as written in H36  fmt 0%
        values: H=0.68654011
[37] E="DTP vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AS="-"
    H  =H9*(1+H$33)   <- as written in H37  fmt 0%
        values: H=0.6784631675
[38] E="Hib vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AS="-"
    H  =H10*(1+H$33)   <- as written in H38  fmt 0%
        values: H=0.6623092826
[39] E="PCV vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AS="-"
    H  =H11*(1+H$33)   <- as written in H39  fmt 0%
        values: H=0.4684626633
[40] E="Rotavirus vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AS="-"
    H  =H12*(1+H$33)   <- as written in H40  fmt 0%
        values: H=0.3715393536
[41] E="Measles vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AS="-"
    H  =H13*(1+H31)   <- as written in H41  fmt 0%
        values: H=0.63205348
[43] A="Vaccine efficacy assuming perfect coverage"
[45] C="Vaccine coverage in trials"
[46] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates"
    F:AS  =Inputs!F34   <- as written in F46
        values: F=%, G=input, H=0.95, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[48] C="Vaccine efficacy with universal coverage"
[49] E="BCG vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AS="-"
    H  =H36/H$46   <- as written in H49  fmt 0%
        values: H=0.7226738
[50] E="DTP vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AS="-"
    H  =H37/H$46   <- as written in H50  fmt 0%
        values: H=0.7141717553
[51] E="Hib vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AS="-"
    H  =H38/H$46   <- as written in H51  fmt 0%
        values: H=0.6971676659
[52] E="PCV vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AS="-"
    H  =H39/H$46   <- as written in H52  fmt 0%
        values: H=0.4931185929
[53] E="Rotavirus vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AS="-"
    H  =H40/H$46   <- as written in H53  fmt 0%
        values: H=0.3910940565
[54] E="Measles vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AS="-"
    H  =H41/H$46   <- as written in H54  fmt 0%
        values: H=0.6653194526
[56] A="Aggregated vaccine efficacy estimates for the intervention report" [note]
[58] C="Vaccine efficacy with universal coverage before adjusting for lower efficacy in program areas"
[59] E="Overall vaccine efficacy rate with universal coverage before adjusting for lower efficacy in program areas, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!I45:I50)   <- as written in I59  fmt 0%
        values: I=0.6250664506, J=0.619713325, K=0.6451833087, L=0.6272082296, M=0.6107107919, N=0.6373908607, O=0.6379797073, P=0.6281716892, Q=0.6376113954, R=0.5894068172, S=0.6125133274, T=0.6312491418, U=0.6420367878, V=0.6184266351, W=0.60504429, X=0.6301972398, Y=0.6385435456, Z=0.6289189855, AA=0.6243823837, AB=0.6337688718, AC=0.6311827891, AD=0.6417529672, AE=0.6295163022, AF=0.6303499986, AG=0.6652752254, AH=0.6442158814, AI=0.6297924441, AJ=0.6306729688, AK=0.6170080835, AL=0.6301972974, AM=0.625550706, AN=0.6360400751, AO=0.6433215504, AP=0.6240472214, AQ=0.6281736807, AR=0.6034350024, AS=0.6423663361
[61] C="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines"
[62] E="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT({$H33,$H33,$H33,$H33,$H33,$H31},{'Aggregation across vaccines'!I45,'Aggregation across vaccines'!I46,'Aggregation across vaccines'!I47,'Aggregation across vaccines'!I48,'Aggregation across vaccines'!I49,'Aggregation across vaccines'!I50})   <- as written in I62  fmt 0%
        values: I=-0.1953522431, J=-0.1946754996, K=-0.1957730228, L=-0.1950605688, M=-0.1940490915, N=-0.1965214918, O=-0.1962790534, P=-0.1956195334, Q=-0.1960401702, R=-0.1903799621, S=-0.1940011743, T=-0.1949164855, U=-0.1941559728, V=-0.1952266932, W=-0.1940914171, X=-0.1962774568, Y=-0.1951182693, Z=-0.1944756156, AA=-0.1942399961, AB=-0.1944424205, AC=-0.195069729, AD=-0.1947570226, AE=-0.1940816513, AF=-0.194154286, AG=-0.1953505843, AH=-0.1969625645, AI=-0.1947295525, AJ=-0.1948783652, AK=-0.1948750137, AL=-0.1947098057, AM=-0.1946965149, AN=-0.1951589421, AO=-0.1953878138, AP=-0.1947351216, AQ=-0.1944032431, AR=-0.1940491444, AS=-0.1964723892
```
