# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AT="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Ogun" | AN="Ondo" | AO="Osun" | AP="Oyo" | AQ="Plateau" | AR="Rivers" | AS="Taraba" | AT="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AT  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[5] A="Vaccine efficacy"
[7] C="Vaccine efficacy rates from meta-analyses"
[8]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E17)), Inputs!E17)   <- as written in E8  (pattern 1 of 2 in this row)
        values: E=#ERROR!
    F:AT  =Inputs!F17   <- as written in F8  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[9] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)"
    F:AT  =Inputs!F18   <- as written in F9
        values: F=%, G=input, H=0.84, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[10] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)"
    F:AT  =Inputs!F19   <- as written in F10
        values: F=%, G=input, H=0.82, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[11] E="PCV vaccine efficacy rate from the LiST meta-analysis"
    F:AT  =Inputs!F20   <- as written in F11
        values: F=%, G=input, H=0.58, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[12] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis"
    F:AT  =Inputs!F21   <- as written in F12
        values: F=%, G=input, H=0.46, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[13] E="Measles vaccine efficacy rate from the LiST meta-analysis"
    F:AT  =Inputs!F22   <- as written in F13
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[15] A="Adjustments for geography-specific vaccine efficacy"
[17] C="Measles vaccine efficacy implied by different data sources"
[18] E="Measles vaccine efficacy rate from the LiST meta-analysis" | G="feed"
    F,H:AT  =F13   <- as written in F18
        values: F=%, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[19] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy"
    F:AT  =Inputs!F25   <- as written in F19
        values: F=%, G=input, H=0.2572674, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[20] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AT  =Inputs!F26   <- as written in F20
        values: F=%, G=input, H=0.686, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[21] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AT  =Inputs!F27   <- as written in F21
        values: F=%, G=input, H=0.73, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[23] C="Weights assigned to data sources for measles vaccine efficacy"
[24] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis"
    F:AT  =Inputs!F28   <- as written in F24
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[25] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot"
    F:AT  =Inputs!F29   <- as written in F25
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[26] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AT  =Inputs!F30   <- as written in F26
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[27] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AT  =Inputs!F31   <- as written in F27
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[29] C="Adjustment for geography-specific vaccine efficacy"
[30] E="Estimated measles vaccine efficacy rate in New Incentives' program areas" | F="%" | G="calc" | I:AT="-"
    H  =SUMPRODUCT(H18:H21,H24:H27)   <- as written in H30  fmt 0%
        values: H=0.63205348
[31] E="Adjustment for geography-specific measles vaccine efficacy" | F="%" | G="calc" | I:AT="-"
    H  =(H30/H18)-1   <- as written in H31  fmt 0%
        values: H=-0.2564076706
[32] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines"
    F:J,M:AT  =Inputs!F32   <- as written in F32  (pattern 1 of 2 in this row)
        values: F=%, G=input, H=0.75, I=-, J=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    K:L  =Inputs!K31   <- as written in K32  (pattern 2 of 2 in this row)  fmt 0
        values: K=-, L=-
[33] E="Adjustment for geography-specific vaccine efficacy for non-measles vaccines" | F="%" | G="calc" | I:AT="-"
    H  =H31*H32   <- as written in H33  fmt 0%
        values: H=-0.1923057529
[35] C="Adjusted vaccine efficacy in program areas"
[36] E="BCG vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AT="-"
    H  =H8*(1+H$33)   <- as written in H36  fmt 0%
        values: H=0.68654011
[37] E="DTP vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AT="-"
    H  =H9*(1+H$33)   <- as written in H37  fmt 0%
        values: H=0.6784631675
[38] E="Hib vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AT="-"
    H  =H10*(1+H$33)   <- as written in H38  fmt 0%
        values: H=0.6623092826
[39] E="PCV vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AT="-"
    H  =H11*(1+H$33)   <- as written in H39  fmt 0%
        values: H=0.4684626633
[40] E="Rotavirus vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AT="-"
    H  =H12*(1+H$33)   <- as written in H40  fmt 0%
        values: H=0.3715393536
[41] E="Measles vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AT="-"
    H  =H13*(1+H31)   <- as written in H41  fmt 0%
        values: H=0.63205348
[43] A="Vaccine efficacy assuming perfect coverage"
[45] C="Vaccine coverage in trials"
[46] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates"
    F:AT  =Inputs!F35   <- as written in F46
        values: F=%, G=input, H=0.95, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[48] C="Vaccine efficacy with universal coverage"
[49] E="BCG vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AT="-"
    H  =H36/H$46   <- as written in H49  fmt 0%
        values: H=0.7226738
[50] E="DTP vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AT="-"
    H  =H37/H$46   <- as written in H50  fmt 0%
        values: H=0.7141717553
[51] E="Hib vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AT="-"
    H  =H38/H$46   <- as written in H51  fmt 0%
        values: H=0.6971676659
[52] E="PCV vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AT="-"
    H  =H39/H$46   <- as written in H52  fmt 0%
        values: H=0.4931185929
[53] E="Rotavirus vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AT="-"
    H  =H40/H$46   <- as written in H53  fmt 0%
        values: H=0.3910940565
[54] E="Measles vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AT="-"
    H  =H41/H$46   <- as written in H54  fmt 0%
        values: H=0.6653194526
[56] A="Aggregated vaccine efficacy estimates for the intervention report" [note]
[58] C="Vaccine efficacy with universal coverage before adjusting for lower efficacy in program areas"
[59] E="Overall vaccine efficacy rate with universal coverage before adjusting for lower efficacy in program areas, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:K,M:AT  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!I51:I56)   <- as written in I59  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.6264082862, J=0.6212217699, K=0.656471413, M=0.6164636518, N=0.644543704, O=0.6499330924, P=0.6317157517, Q=0.6461418862, R=0.5883583241, S=0.6158549782, T=0.6305784833, U=0.6373740178, V=0.6229718442, W=0.6078588498, X=0.6217270995, Y=0.6387043596, Z=0.6284830933, AA=0.6311707754, AB=0.6298907521, AC=0.6328616402, AD=0.6427261149, AE=0.62982901, AF=0.6293804191, AG=0.6341769923, AH=0.6710182095, AI=0.6419559134, AJ=0.6266465716, AK=0.6338547336, AL=0.6229921905, AM=0.6268189847, AN=0.6216234788, AO=0.6375330691, AP=0.6422639195, AQ=0.6254009031, AR=0.629014332, AS=0.6125752128, AT=0.6615090964
    L  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!AG51:AG56)   <- as written in L59  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.6341769923
[61] C="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines"
[62] E="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:K,M:AT  =SUMPRODUCT({$H33,$H33,$H33,$H33,$H33,$H31},{'Aggregation across vaccines'!I51,'Aggregation across vaccines'!I52,'Aggregation across vaccines'!I53,'Aggregation across vaccines'!I54,'Aggregation across vaccines'!I55,'Aggregation across vaccines'!I56})   <- as written in I62  (pattern 1 of 2 in this row)  fmt 0%
        values: I=-0.1953781225, J=-0.194644465, K=-0.1960285348, M=-0.1940473563, N=-0.1965980436, O=-0.1965033474, P=-0.1956259229, Q=-0.1962244222, R=-0.1901122485, S=-0.1940068971, T=-0.1949580413, U=-0.1941099228, V=-0.1952395056, W=-0.1941367132, X=-0.1961107938, Y=-0.195086487, Z=-0.1945081514, AA=-0.1944482345, AB=-0.1943200276, AC=-0.1951481187, AD=-0.1945838059, AE=-0.1941328162, AF=-0.1940775493, AG=-0.1949759351, AH=-0.1951713591, AI=-0.1968336251, AJ=-0.1946320367, AK=-0.1948127901, AL=-0.1949689229, AM=-0.1947016884, AN=-0.1946276309, AO=-0.1952060352, AP=-0.1954574959, AQ=-0.194669518, AR=-0.1944659753, AS=-0.1941713893, AT=-0.196855063
    L  =SUMPRODUCT({$H33,$H33,$H33,$H33,$H33,$H31},{'Aggregation across vaccines'!AG51,'Aggregation across vaccines'!AG52,'Aggregation across vaccines'!AG53,'Aggregation across vaccines'!AG54,'Aggregation across vaccines'!AG55,'Aggregation across vaccines'!AG56})   <- as written in L62  (pattern 2 of 2 in this row)  fmt 0%
        values: L=-0.1949759351
```
