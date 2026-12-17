# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AV  ='Main CEA'!F242   <- as written in F4
        values: F=xbenchmark, G=calc, H=-, I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
[5] A="Vaccine efficacy"
[7] C="Vaccine efficacy rates from meta-analyses"
[8] E="BCG vaccine efficacy rate from Abubakar et al. 2013"
    F:AV  =Inputs!F17   <- as written in F8
        values: F=%, G=input, H=0.66, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[9] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)"
    F:AV  =Inputs!F18   <- as written in F9
        values: F=%, G=input, H=0.94, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[10] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)"
    F:AV  =Inputs!F19   <- as written in F10
        values: F=%, G=input, H=0.82, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[11] E="PCV vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F20   <- as written in F11
        values: F=%, G=input, H=0.475, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[12] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F21   <- as written in F12
        values: F=%, G=input, H=0.46, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[13] E="Measles two-dose vaccine efficacy rate, adjusted from the LiST meta-analysis"
    F:AV  =Inputs!F23   <- as written in F13
        values: F=%, G=input, H=0.9, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[14] E="Measles single dose vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F22   <- as written in F14
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[16] A="Adjustments for geography-specific vaccine efficacy"
[18] C="Measles vaccine efficacy implied by different data sources"
[19] E="Measles single dose vaccine efficacy rate from the LiST meta-analysis" [note] | G="feed"
    F  =F13   <- as written in F19  (pattern 1 of 2 in this row)
        values: F=%
    H:AV  =H14   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[20] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy"
    F:AV  =Inputs!F26   <- as written in F20
        values: F=%, G=input, H=0.2572674, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[21] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AV  =Inputs!F27   <- as written in F21
        values: F=%, G=input, H=0.686, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[22] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AV  =Inputs!F28   <- as written in F22
        values: F=%, G=input, H=0.73, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[24] C="Weights assigned to data sources for measles vaccine efficacy"
[25] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis"
    F:AV  =Inputs!F29   <- as written in F25
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[26] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot"
    F:AV  =Inputs!F30   <- as written in F26
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[27] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015"
    F:AV  =Inputs!F31   <- as written in F27
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[28] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011"
    F:AV  =Inputs!F32   <- as written in F28
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[30] C="Adjustment for geography-specific vaccine efficacy"
[31] E="Estimated single dose measles vaccine efficacy rate in New Incentives' program areas" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H19:H22,H25:H28)   <- as written in H31  fmt 0%
        values: H=0.69132674
[32] E="Adjustment for geography-specific measles vaccine efficacy" | F="%" | G="calc" | I:AV="-"
    H  =(H31/H19)-1   <- as written in H32  fmt 0%
        values: H=-0.1866744235
[33] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines"
    F:J,M:AV  =Inputs!F33   <- as written in F33  (pattern 1 of 2 in this row)
        values: F=%, G=input, H=0.75, I=-, J=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
    K:L  =Inputs!K32   <- as written in K33  (pattern 2 of 2 in this row)  fmt 0
        values: K=-, L=-
[34] E="Adjustment for geography-specific vaccine efficacy for non-measles vaccines" | F="%" | G="calc" | I:AV="-"
    H  =H32*H33   <- as written in H34  fmt 0%
        values: H=-0.1400058176
[36] C="Adjusted vaccine efficacy in program areas"
[37] E="BCG vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H8*(1+H$34)   <- as written in H37  fmt 0%
        values: H=0.5675961604
[38] E="DTP vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H9*(1+H$34)   <- as written in H38  fmt 0%
        values: H=0.8083945314
[39] E="Hib vaccine efficacy rate in program areas (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H10*(1+H$34)   <- as written in H39  fmt 0%
        values: H=0.7051952295
[40] E="PCV vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H11*(1+H$34)   <- as written in H40  fmt 0%
        values: H=0.4084972366
[41] E="Rotavirus vaccine efficacy rate in program areas" | F="%" | G="calc" | I:AV="-"
    H  =H12*(1+H$34)   <- as written in H41  fmt 0%
        values: H=0.3955973239
[42] E="Measles vaccine efficacy rate in program areas (two doses)" | F="%" | G="calc" | I:AV="-"
    H  =H13*(1+H32)   <- as written in H42  fmt 0%
        values: H=0.7319930188
[44] A="Vaccine efficacy assuming perfect coverage"
[46] C="Vaccine coverage in trials"
[47] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates"
    F:AV  =Inputs!F36   <- as written in F47
        values: F=%, G=input, H=0.95, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[49] C="Vaccine efficacy with universal coverage"
[50] E="BCG vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H37/H$47   <- as written in H50  fmt 0%
        values: H=0.5974696425
[51] E="DTP vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H38/H$47   <- as written in H51  fmt 0%
        values: H=0.850941612
[52] E="Hib vaccine efficacy rate with universal coverage (part of the Penta vaccine)" | F="%" | G="calc" | I:AV="-"
    H  =H39/H$47   <- as written in H52  fmt 0%
        values: H=0.7423107679
[53] E="PCV vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H40/H$47   <- as written in H53  fmt 0%
        values: H=0.4299970912
[54] E="Rotavirus vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H41/H$47   <- as written in H54  fmt 0%
        values: H=0.4164182357
[55] E="Measles vaccine efficacy rate with universal coverage" | F="%" | G="calc" | I:AV="-"
    H  =H42/H$47   <- as written in H55  fmt 0%
        values: H=0.7705189672
[57] A="Aggregated vaccine efficacy estimates for the intervention report" [note]
[59] C="Vaccine efficacy with universal coverage before adjusting for lower efficacy in program areas"
[60] E="Overall vaccine efficacy rate with universal coverage before adjusting for lower efficacy in program areas, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:AV  =SUMPRODUCT($H8:$H13,'Aggregation across vaccines'!I55:I60)   <- as written in I60  fmt 0%
        values: I=0.5798625456, J=0.5846008681, K=0.6118228186, L=0.6030321329, M=0.571477473, N=0.6066515311, O=0.6204621402, P=0.5882541244, Q=0.6049794497, R=0.5431148317, S=0.5699416786, T=0.6054724965, U=0.6108941014, V=0.6112695848, W=0.5748032785, X=0.6014754029, Y=0.6213253557, Z=0.5944612943, AA=0.6106202537, AB=0.5949972136, AC=0.596490837, AD=0.63315004, AE=0.5946339697, AF=0.5958783227, AG=0.6030321329, AH=0.6808935875, AI=0.6215409567, AJ=0.5991377484, AK=0.6010746359, AL=0.5881582881, AM=0.5881582881, AN=0.5881582881, AO=0.5951995585, AP=0.5784060026, AQ=0.6175830342, AR=0.6263134539, AS=0.5891644356, AT=0.5965973664, AU=0.5721049563, AV=0.6362342141
[62] C="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines"
[63] E="Overall adjustment for geography-specific vaccine efficacy, aggregated across vaccines" | F="%" | G="calc" | H="-"
    I:K,M:AV  =SUMPRODUCT({$H34,$H34,$H34,$H34,$H34,$H32},{'Aggregation across vaccines'!I55,'Aggregation across vaccines'!I56,'Aggregation across vaccines'!I57,'Aggregation across vaccines'!I58,'Aggregation across vaccines'!I59,'Aggregation across vaccines'!I60})   <- as written in I63  (pattern 1 of 2 in this row)  fmt 0%
        values: I=-0.1425060052, J=-0.141937601, K=-0.1431876937, M=-0.1414634431, N=-0.1435456042, O=-0.1436303467, P=-0.142654377, Q=-0.1432197213, R=-0.1376935056, S=-0.1415157829, T=-0.1424115748, U=-0.1416741424, V=-0.1425629106, W=-0.1416195278, X=-0.143072935, Y=-0.1425719426, Z=-0.1420427098, AA=-0.1421328586, AB=-0.1419273339, AC=-0.1429498939, AD=-0.1421060269, AE=-0.1418061902, AF=-0.1416612456, AG=-0.1423143469, AH=-0.1424878959, AI=-0.1439415726, AJ=-0.1422868046, AK=-0.1421752733, AL=-0.1422656982, AM=-0.1422656982, AN=-0.1422656982, AO=-0.1420984991, AP=-0.1421427442, AQ=-0.1426900282, AR=-0.1427567416, AS=-0.1421137297, AT=-0.1420927381, AU=-0.1416623474, AV=-0.1439855293
    L  =SUMPRODUCT({$H34,$H34,$H34,$H34,$H34,$H32},{'Aggregation across vaccines'!AG55,'Aggregation across vaccines'!AG56,'Aggregation across vaccines'!AG57,'Aggregation across vaccines'!AG58,'Aggregation across vaccines'!AG59,'Aggregation across vaccines'!AG60})   <- as written in L63  (pattern 2 of 2 in this row)  fmt 0%
        values: L=-0.1423143469
```
