# External validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AO  ='Main CEA'!F153   <- as written in F4
        values: F=xcash, H=-, I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[5] A="Vitamin A deficiency prevalence (national-level)"
[7] C="Vitamin A deficiency prevalence according to the latest national survey"
[8] E="Vitamin A deficiency prevalence according to the latest survey"
    F:AO  =Inputs!F43   <- as written in F8  fmt 0%
        values: F=%, G=input, H=-, I=0.502, J=0.35, K=0.24, L=0.61, M=-, N=0.42, O=0.927, P=-, Q=0.135, R=0.135, S=0.135, T=0.135, U=0.135, V=0.135, W=0.135, X=0.135, Y=0.135, Z=0.135, AA=0.135, AB=0.135, AC=0.135, AD=0.135, AE=0.135, AF=0.135, AG=0.135, AH=0.135, AI=0.135, AJ=0.135, AK=0.135, AL=0.64, AM=0.28, AN=-, AO=0.38
[9] E="Year of latest vitamin A deficiency survey"
    F:AK,AN:AO  =Inputs!F44   <- as written in F9
        values: F=year, G=input, H=-, I=2020, J=2009, K=2007, L=1999, M=-, N=2000, O=1997, P=-, Q=2021, R=2021, S=2021, T=2021, U=2021, V=2021, W=2021, X=2021, Y=2021, Z=2021, AA=2021, AB=2021, AC=2021, AD=2021, AE=2021, AF=2021, AG=2021, AH=2021, AI=2021, AJ=2021, AK=2021, AN=-, AO=2011
    AL:AM  entered values: AL=1999, AM=2008
[11] C="National data on health proxies for vitamin A deficiency according to DHS surveys"
[12] E="National proportion of people under age 5 who were experiencing stunting in DHS timed closest to most recent VAD survey"
    F:AO  =Inputs!F47   <- as written in F12  fmt 0%
        values: F=%, G=input, H=-, I=0.226, J=0.325, K=0.298, L=0.455, M=-, N=0.55, O=-, P=-, Q=0.368, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368, AG=0.368, AH=0.368, AI=0.368, AJ=0.368, AK=0.368, AL=-, AM=-, AN=-, AO=0.334
[13] E="National proportion of people under age 5 who were experiencing wasting in in DHS timed closest to most recent VAD survey"
    F:AO  =Inputs!F48   <- as written in F13  fmt 0%
        values: F=%, G=input, H=-, I=0.106, J=0.056, K=0.075, L=0.1, M=-, N=0.098, O=-, P=-, Q=0.068, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=0.068, AH=0.068, AI=0.068, AJ=0.068, AK=0.068, AL=-, AM=-, AN=-, AO=0.047
[14] E="Year of DHS timed closest to the most recent VAD survey" | F="year" | G="input"
    I:AO  =Inputs!I49   <- as written in I14  fmt 0
        values: I=2021, J=2011, K=2011, L=2007, M=-, N=1997, O=-, P=-, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AL=n/a, AM=n/a, AN=n/a, AO=2011
[15] E="National proportion of people under age 5 who were experiencing stunting in most recent DHS survey"
    F:AO  =Inputs!F50   <- as written in F15  fmt 0%
        values: F=%, G=input, H=-, I=0.226, J=0.289, K=0.234, L=0.427, M=-, N=0.398, O=-, P=-, Q=0.368, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368, AG=0.368, AH=0.368, AI=0.368, AJ=0.368, AK=0.368, AL=-, AM=-, AN=-, AO=0.289
[16] E="National proportion of people under age 5 who were experiencing wasting in most recent DHS survey"
    F:AO  =Inputs!F51   <- as written in F16  fmt 0%
        values: F=%, G=input, H=-, I=0.106, J=0.043, K=0.084, L=0.079, M=-, N=0.077, O=-, P=-, Q=0.068, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=0.068, AH=0.068, AI=0.068, AJ=0.068, AK=0.068, AL=-, AM=-, AN=-, AO=0.035
[17] E="Year of most recent DHS" | F="year" | G="input"
    I:AO  =Inputs!I52   <- as written in I17  fmt 0
        values: I=2021, J=2018, K=2021, L=2013, M=n/a, N=2021, O=n/a, P=n/a, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AL=n/a, AM=n/a, AN=n/a, AO=2016
[18] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018 (Nigeria only)"
    F:AO  =Inputs!F53   <- as written in F18  fmt 0%
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.679, R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679, AG=0.679, AH=0.679, AI=0.679, AJ=0.679, AK=0.679, AL=-, AM=-, AN=-, AO=-
[20] C="National data on economic proxies for vitamin A deficiency according to the World Bank"
[21] E="National proportion of the population below the international poverty line - World Bank estimate closest to year of VAD survey"
    F:AO  =Inputs!F56   <- as written in F21
        values: F=%, G=input, H=-, I=0.253, J=0.314, K=0.344, L=0.915, M=-, N=0.694, O=-, P=-, Q=0.309, R=0.309, S=0.309, T=0.309, U=0.309, V=0.309, W=0.309, X=0.309, Y=0.309, Z=0.309, AA=0.309, AB=0.309, AC=0.309, AD=0.309, AE=0.309, AF=0.309, AG=0.309, AH=0.309, AI=0.309, AJ=0.309, AK=0.309, AL=-, AM=-, AN=-, AO=0.375
[22] E="National proportion of the population below the international poverty line - most recent World Bank estimate"
    F:AO  =Inputs!F57   <- as written in F22
        values: F=%, G=input, H=-, I=0.253, J=0.23, K=0.097, L=0.789, M=-, N=0.807, O=-, P=-, Q=0.309, R=0.309, S=0.309, T=0.309, U=0.309, V=0.309, W=0.309, X=0.309, Y=0.309, Z=0.309, AA=0.309, AB=0.309, AC=0.309, AD=0.309, AE=0.309, AF=0.309, AG=0.309, AH=0.309, AI=0.309, AJ=0.309, AK=0.309, AL=-, AM=-, AN=-, AO=0.421
[23] E="Year of World Bank estimate closest to year of VAD survey" | F="year" | G="input"
    I:AO  =Inputs!I58   <- as written in I23  fmt 0
        values: I=2021, J=2007, K=2008, L=2004, M=-, N=1997, O=-, P=-, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AL=-, AM=-, AN=-, AO=2012
[24] E="Year of most recent World Bank estimate" | F="year" | G="input"
    I:AO  =Inputs!I59   <- as written in I24  fmt 0
        values: I=2021, J=2021, K=2021, L=2020, M=-, N=2012, O=-, P=-, Q=2018, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=2018, AH=2018, AI=2018, AJ=2018, AK=2018, AL=-, AM=-, AN=-, AO=2019
[26] C="National data on economic proxies for vitamin A deficiency according to a 2019 NBS survey"
[27] E="National proportion of the population below Nigeria's poverty line in 2019"
    F:AO  =Inputs!F62   <- as written in F27
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.4009, R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009, AG=0.4009, AH=0.4009, AI=0.4009, AJ=0.4009, AK=0.4009, AL=-, AM=-, AN=-, AO=-
[29] C="Change in proxies for vitamin A deficiency over time"
[30] E="Change in rates of stunting among people under age 5" | F="%" | G="calc" | H="-"
    I:AO  =iferror((I15-I12)/I12,"-")   <- as written in I30  fmt 0%
        values: I=0, J=-0.1107692308, K=-0.2147651007, L=-0.06153846154, M=-, N=-0.2763636364, O=-, P=-, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=-, AM=-, AN=-, AO=-0.1347305389
[31] E="Change in rates of wasting among people under age 5" | F="%" | G="calc" | H="-"
    I:AO  =iferror((I16-I13)/I13,"-")   <- as written in I31  fmt 0%
        values: I=0, J=-0.2321428571, K=0.12, L=-0.21, M=-, N=-0.2142857143, O=-, P=-, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=-, AM=-, AN=-, AO=-0.2553191489
[32] E="Change in poverty rates according to World Bank data" | F="%" | G="calc" | H="-"
    I:AO  =iferror((I22-I21)/I21,"-")   <- as written in I32  fmt 0%
        values: I=0, J=-0.2675159236, K=-0.7180232558, L=-0.137704918, M=-, N=0.1628242075, O=-, P=-, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=-, AM=-, AN=-, AO=0.1226666667
[33] E="Change in rates of stunting per year" | F="%" | G="calc"
    I:AO  =iferror((I15/I12)^(1/(I17-I14))-1,"-")   <- as written in I33  fmt 0%
        values: I=-, J=-0.01663135959, K=-0.02388730897, L=-0.01052973767, M=-, N=-0.01338734301, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-0.02852802816
[34] E="Change in rates of wasting per year" | F="%" | G="calc"
    I:AO  =iferror((I16/I13)^(1/(I17-I14))-1,"-")   <- as written in I34  fmt 0%
        values: I=-, J=-0.03703281088, K=0.01139732876, L=-0.03852532715, M=-, N=-0.009998102347, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-0.05725543513
[35] E="Change in poverty rates per year" | F="%" | G="calc"
    I:AO  =iferror((I22/I21)^(1/(I24-I23))-1,"-")   <- as written in I35  fmt 0%
        values: I=-, J=-0.02199127842, K=-0.09278814915, L=-0.009217118558, M=-, N=0.01010751988, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=0.01666691271
[36] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F65   <- as written in F36
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[37] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F66   <- as written in F37
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[38] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F67   <- as written in F38
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[40] C="Approximated change in vitamin A deficiency prevalence over time"
[41] E="Estimated change per year in vitamin A deficiency prevalence" [note] | F="%" | G="calc" | H="-"
    I,M,O:P  =average($J$41:$L$41,$N$41,$AO$41)   <- as written in I41  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=-0.02144001585, M=-0.02144001585, O=-0.02144001585, P=-0.02144001585
    J:L,N,Q:AK,AO  =iferror(AVERAGE.WEIGHTED(J33:J35,$H$36:$H$38),"-")   <- Google-only formula recovered from the export wrapper, as in J41; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: J=-0.02521848296, K=-0.03509270979, L=-0.01942406112, N=-0.004425975159, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AO=-0.02303885019
    AL:AN  =average($I$41:$L$41,$N$41,$Q$41,$AO$41)   <- as written in AL41  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AL=-0.02144001585, AM=-0.02144001585, AN=-0.02144001585
[42] E="Year for VAD prevalence estimate" [note] | F="year" | G="input" | H="-"
    I:AO  entered values: I=2021, J=2021, K=2021, L=2021, M=2021, N=2021, O=2021, P=2021, Q=2021, R=2021, S=2021, T=2021, U=2021, V=2021, W=2021, X=2021, Y=2021, Z=2021, AA=2021, AB=2021, AC=2021, AD=2021, AE=2021, AF=2021, AG=2021, AH=2021, AI=2021, AJ=2021, AK=2021, AL=2021, AM=2021, AN=2021, AO=2021
[43] E="Years between the latest national vitamin A deficiency survey and the year for the VAD prevalence estimate" | F="#" | G="calc" | H="-"
    I:AO  =iferror(I42-I9,"-")   <- as written in I43  fmt #,##0
        values: I=1, J=12, K=14, L=22, M=-, N=21, O=24, P=-, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=22, AM=13, AN=-, AO=10
[45] C="National vitamin A deficiency prevalence at the time of upcoming campaigns"
[46] E="Estimated national vitamin A deficiency prevalence (2021)" [note] | F="%" | G="calc" | H="-"
    I,Q:AK  =iferror(I8*power(1+I41,I43),I8)   <- as written in I46  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.491237112, Q=0.135, R=0.135, S=0.135, T=0.135, U=0.135, V=0.135, W=0.135, X=0.135, Y=0.135, Z=0.135, AA=0.135, AB=0.135, AC=0.135, AD=0.135, AE=0.135, AF=0.135, AG=0.135, AH=0.135, AI=0.135, AJ=0.135, AK=0.135
    J:P,AL:AN  =iferror(J8*power(1+J41,J43),"-")   <- as written in J46  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.2576057039, K=0.1455490814, L=0.39620226, M=-, N=0.3826431902, O=0.5510342465, P=-, AL=0.3972866082, AM=0.2112491217, AN=-
    AO  =(AO8*power(1+AO41,AO43))   <- as written in AO46  (pattern 3 of 3 in this row)  fmt 0%
        values: AO=0.300993096
[48] A="Vitamin A deficiency prevalence for Nigerian states" [note]
[50] C="Nigerian state-level data on health proxies for vitamin A deficiency according to DHS surveys"
[51] E="State-level proportion of people under age 5 who were experiencing stunting in 2018"
    F:AO  =Inputs!F70   <- as written in F51
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.397, R=0.196, S=0.14, T=0.208, U=0.237, V=0.252, W=0.16, X=0.221, Y=0.176, Z=0.2, AA=0.314, AB=0.266, AC=0.237, AD=0.168, AE=0.419, AF=0.481, AG=0.282, AH=0.447, AI=0.548, AJ=0.661, AK=0.212, AL=-, AM=-, AN=-, AO=-
[52] E="State-level proportion of people under age 5 who were experiencing wasting in 2018"
    F:AO  =Inputs!F71   <- as written in F52
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.042, R=0.042, S=0.023, T=0.08, U=0.02, V=0.045, W=0.033, X=0.033, Y=0.069, Z=0.039, AA=0.056, AB=0.057, AC=0.045, AD=0.064, AE=0.053, AF=0.048, AG=0.047, AH=0.024, AI=0.179, AJ=0.123, AK=0.03, AL=-, AM=-, AN=-, AO=-
[53] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018"
    F:AO  =Inputs!F72   <- as written in F53
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.56, R=0.747, S=0.752, T=0.62, U=0.698, V=0.793, W=0.659, X=0.719, Y=0.592, Z=0.636, AA=0.679, AB=0.595, AC=0.576, AD=0.789, AE=0.709, AF=0.484, AG=0.75, AH=0.553, AI=0.796, AJ=0.808, AK=0.588, AL=-, AM=-, AN=-, AO=-
[55] C="Nigerian state-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey"
[56] E="State-level proportion of the population below Nigeria's poverty line in 2019"
    F:AO  =Inputs!F75   <- as written in F56
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.754, R=0.268, S=0.148, T=0.329, U=0.06, V=0.798, W=0.12, X=0.28, Y=0.289, Z=0.285, AA=0.573, AB=0.093, AC=0.085, AD=0.239, AE=0.877, AF=0.4348, AG=0.6611, AH=0.5505, AI=0.8773, AJ=0.5017, AK=0.3866, AL=-, AM=-, AN=-, AO=-
[58] C="Adjustment for variation in vitamin A deficiency prevalence across Nigerian states"
[59] E="Ratio of state-level rates of stunting to the national rate of stunting" | F="#" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =Q51/Q15   <- as written in Q59  fmt #,##0.00
        values: Q=1.078804348, R=0.5326086957, S=0.3804347826, T=0.5652173913, U=0.6440217391, V=0.6847826087, W=0.4347826087, X=0.6005434783, Y=0.4782608696, Z=0.5434782609, AA=0.8532608696, AB=0.722826087, AC=0.6440217391, AD=0.4565217391, AE=1.138586957, AF=1.307065217, AG=0.7663043478, AH=1.214673913, AI=1.489130435, AJ=1.796195652, AK=0.5760869565
[60] E="Ratio of state-level rates of wasting to the national rate of wasting" | F="#" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =Q52/Q16   <- as written in Q60  fmt #,##0.00
        values: Q=0.6176470588, R=0.6176470588, S=0.3382352941, T=1.176470588, U=0.2941176471, V=0.6617647059, W=0.4852941176, X=0.4852941176, Y=1.014705882, Z=0.5735294118, AA=0.8235294118, AB=0.8382352941, AC=0.6617647059, AD=0.9411764706, AE=0.7794117647, AF=0.7058823529, AG=0.6911764706, AH=0.3529411765, AI=2.632352941, AJ=1.808823529, AK=0.4411764706
[61] E="Ratio of state-level anemia rates to the national anemia rate" | F="#" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =Q53/Q18   <- as written in Q61  fmt #,##0.00
        values: Q=0.824742268, R=1.100147275, S=1.107511046, T=0.913107511, U=1.027982327, V=1.167893962, W=0.970544919, X=1.058910162, Y=0.8718703976, Z=0.9366715758, AA=1, AB=0.8762886598, AC=0.8483063328, AD=1.162002946, AE=1.044182622, AF=0.7128129602, AG=1.104565538, AH=0.8144329897, AI=1.172312224, AJ=1.189985272, AK=0.8659793814
[62] E="Ratio of state-level poverty rates to the national poverty rate" | F="#" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =Q56/Q27   <- as written in Q62  fmt #,##0.00
        values: Q=1.880768271, R=0.6684958843, S=0.3691693689, T=0.8206535296, U=0.1496632577, V=1.990521327, W=0.2993265153, X=0.6984285358, Y=0.7208780244, Z=0.7109004739, AA=1.429284111, AB=0.2319780494, AC=0.2120229484, AD=0.5961586431, AE=2.18757795, AF=1.084559741, AG=1.649039661, AH=1.373160389, AI=2.188326266, AJ=1.251434273, AK=0.9643302569
[63] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F78   <- as written in F63
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25, AL=-, AM=-, AN=-, AO=-
[64] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F79   <- as written in F64
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25, AL=-, AM=-, AN=-, AO=-
[65] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F80   <- as written in F65
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25, AL=-, AM=-, AN=-, AO=-
[66] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency"
    F:AO  =Inputs!F81   <- as written in F66
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25, AL=-, AM=-, AN=-, AO=-
[67] E="Overall adjustment for variation in vitaman A deficiency prevalence across states" | F="%" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =SUMPRODUCT(Q59:Q62,Q63:Q66)-1   <- as written in Q67  fmt 0%
        values: Q=0.1004904865, R=-0.2702752715, S=-0.4511623772, T=-0.131137745, U=-0.4710537573, V=0.1262406508, W=-0.4525129598, X=-0.2892059266, Y=-0.2285712065, Z=-0.3088550694, AA=0.02651859802, AB=-0.3326679774, AC=-0.4084710684, AD=-0.2110350504, AE=0.2874398231, AF=-0.04741993221, AG=0.05277150418, AH=-0.06119788292, AI=0.8705304664, AJ=0.5116096817, AK=-0.2881067336
[69] C="Estimated Nigerian state-level vitamin A deficiency prevalence"
[70] E="Final estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H:P="-" | AL:AO="-"
    Q:AK  =Q46*(1+Q67)   <- as written in Q70  fmt 0%
        values: Q=0.1485662157, R=0.09851283835, S=0.07409307908, T=0.1172964044, U=0.07140774276, V=0.1520424879, W=0.07391075042, X=0.09595719991, Y=0.1041428871, Z=0.09330456563, AA=0.1385800107, AB=0.09008982305, AC=0.07985640576, AD=0.1065102682, AE=0.1738043761, AF=0.1285983092, AG=0.1421241531, AH=0.1267382858, AI=0.252521613, AJ=0.204067307, AK=0.09610559096
[72] A="Vitamin A deficiency prevalence (final estimates)"
[74] C="Vitamin A deficiency prevalence based on the latest in-country surveys"
[75] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, average of GBD 2017, 2019, 2021"
    F:H  =Inputs!F81   <- as written in F75  (pattern 1 of 2 in this row)
        values: F=%, G=input, H=-
    I:AO  =Inputs!I93   <- as written in I75  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.3455715243, J=0.2722738558, K=0.2707430567, L=0.4320830714, M=0.3473042824, N=0.3224180778, O=0.4103146906, P=0.5780851807, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=0.278249069, AM=0.4747175124, AN=0.2630359094, AO=0.2067556847
[76] E="Year for GBD estimate" [note] | F="year" | G="input" | Q:AK="-"
    I:P,AL:AO  entered values: I=2019, J=2019, K=2019, L=2019, M=2019, N=2019, O=2019, P=2019, AL=2019, AM=2019, AN=2019, AO=2019
[77] E="Year for VAD prevalence estimate" | F="year" | G="input"
    I:AO  =I42   <- as written in I77
        values: I=2021, J=2021, K=2021, L=2021, M=2021, N=2021, O=2021, P=2021, Q=2021, R=2021, S=2021, T=2021, U=2021, V=2021, W=2021, X=2021, Y=2021, Z=2021, AA=2021, AB=2021, AC=2021, AD=2021, AE=2021, AF=2021, AG=2021, AH=2021, AI=2021, AJ=2021, AK=2021, AL=2021, AM=2021, AN=2021, AO=2021
[78] E="Updated VAD prevalence estimate" [note] | F="%" | G="calc"
    I:L,N:AO  =iferror(I75*power(1+I41,I77-I76),"-")   <- as written in I78  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.3309122567, J=0.2587143471, K=0.2520742612, L=0.4154604779, N=0.319570365, O=0.3929089948, P=0.5535626007, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=0.2664456441, AM=0.4545798259, AN=0.2518778321, AO=0.1973386017
    M  =M75*power(1+M41,M77-M76)   <- as written in M78  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.3325715106
[80] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[81] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys" [note]
    F:P,AL:AO  =Inputs!F97   <- as written in F81
        values: F=%, G=input, H=-, I=0.75, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.25, P=0, AL=0, AM=0.25, AN=0, AO=0.5
    Q:AK  entered values: Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1  fmt 0%
[82] E="Weight assigned to vitamin A deficiency rates from GBD"
    F:P,AL:AO  =Inputs!F98   <- as written in F82
        values: F=%, G=input, H=-, I=0.25, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.75, P=1, AL=1, AM=0.75, AN=1, AO=0.5
    Q:AK  entered values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[84] C="Adjustment for the impact of VAS on VAD prevalence"
[85] E="Change in VAD prevalence 1-2 months following VAS" | F="%" | G="input"
    H  =Inputs!H104   <- as written in H85  fmt 0.0%
        values: H=-0.2139423077
[86] E="Change in VAD prevalence 3-4 months following VAS" | F="%" | G="input"
    H  =Inputs!H105   <- as written in H86  fmt 0.0%
        values: H=-0.1370192308
[87] E="Change in VAD prevalence 5-6 months following VAS" | F="%" | G="input"
    H  =Inputs!H106   <- as written in H87  fmt 0.0%
        values: H=-0.01442307692
[88] E="Simple average change in VAD prevalence following VAS" | F="%" | G="calc"
    H  =average(H85:H87)   <- as written in H88  fmt 0%
        values: H=-0.1217948718
[89] E="Rough guess at VAD coverage reflected in GBD estimates and VAD surveys" | F="%" | G="input"
    H  =Inputs!H107   <- as written in H89  fmt 0%
        values: H=0.5
[90] E="Adjustment to VAD prevalence estimates for VAS" | F="%" | G="calc"
    H  =-H88*H89   <- as written in H90  fmt 0%
        values: H=0.0608974359
[92] C="Estimated vitamin A deficiency prevalence"
[93] E="Estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H="-"
    I:P,AL:AO  =IFERROR(SUMPRODUCT({I46,I78},{I81,I82})*(1+$H$90),"-")   <- as written in I93  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.4786301356, J=0.2738813091, K=0.2109187924, L=0.4305454587, M=0.3528242629, N=0.3724882801, O=0.4587748136, P=0.5872731437, AL=0.2826715006, AM=0.4177253417, AN=0.2672165463, AO=0.2643394102
    Q:AK  =IFERROR(SUMPRODUCT({Q70,Q78},{Q81,Q82})*(1+$H$90),"-")   <- as written in Q93  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.1576135173, R=0.1045120176, S=0.07860515762, T=0.1244394547, U=0.0757562912, V=0.1613014855, W=0.07841172561, X=0.1018007473, Y=0.1104849219, Z=0.09898657444, AA=0.1470191781, AB=0.09557606227, AC=0.08471945611, AD=0.1129964704, AE=0.184388617, AF=0.1364296164, AG=0.1507791496, AH=0.1344563224, AI=0.2678995317, AJ=0.2164944828, AK=0.101958175
[95] A="External validity adjustment implied by vitamin A deficiency prevalence"
[97] C="Final vitamin A deficiency prevalence estimate"
[98] E="Vitamin A deficiency prevalence among people under age 5" | F="%" | G="feed"
    H  =IF(H93<>"-",H93,H70)   <- as written in H98  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AO  =I93   <- as written in I98  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.4786301356, J=0.2738813091, K=0.2109187924, L=0.4305454587, M=0.3528242629, N=0.3724882801, O=0.4587748136, P=0.5872731437, Q=0.1576135173, R=0.1045120176, S=0.07860515762, T=0.1244394547, U=0.0757562912, V=0.1613014855, W=0.07841172561, X=0.1018007473, Y=0.1104849219, Z=0.09898657444, AA=0.1470191781, AB=0.09557606227, AC=0.08471945611, AD=0.1129964704, AE=0.184388617, AF=0.1364296164, AG=0.1507791496, AH=0.1344563224, AI=0.2678995317, AJ=0.2164944828, AK=0.101958175, AL=0.2826715006, AM=0.4177253417, AN=0.2672165463, AO=0.2643394102
[100] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[101] E="Vitamin A deficiency prevalence in the populations studied by trials from GiveWell's meta-analysis"
    F:AO  =Inputs!F101   <- as written in F101
        values: F=%, G=input, H=0.5906511505, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[102] E="External validity adjustment based on vitamin A deficiency prevalence" | F="%" | G="calc" | H="-"
    I:AO  =(I98/$H101)-1   <- as written in I102  fmt 0%
        values: I=-0.1896568131, J=-0.5363061447, K=-0.6429046279, L=-0.2710664182, M=-0.4026520348, N=-0.3693599347, O=-0.2232728011, P=-0.00571912329, Q=-0.7331529497, R=-0.8230562701, S=-0.8669177948, T=-0.7893181879, U=-0.8717410588, V=-0.7269090471, W=-0.8672452842, X=-0.8276465774, Y=-0.812943864, Z=-0.8324111036, AA=-0.7510896611, AB=-0.8381852601, AC=-0.8565660017, AD=-0.808691695, AE=-0.6878214546, AF=-0.7690182838, AG=-0.7447238536, AH=-0.7723591627, AI=-0.5464335734, AJ=-0.6334647234, AK=-0.827380045, AL=-0.5214239397, AM=-0.2927714754, AN=-0.5475898996, AO=-0.5524610255
[104] A="Proportion of mortalities that are susceptible to prevention through VAS"
[106] C="Total mortalities among the VAS-eligible population"
[107] E="Total mortalities per year among 6-59-month-olds" | G="supp"
    F,H:AO  ='Counterfactual mortality'!F16   <- as written in F107
        values: F=#, H=-, I=46559.2, J=33530.44, K=27143.98, L=75816.51, M=21139.01, N=20756.04, O=45872.57, P=57267.88, Q=7142.08, R=1611.19, S=4464.84, T=10682.28, U=3505.7, V=3594.25, W=3197.55, X=1302.08, Y=6607.76, Z=2073.43, AA=6146.45, AB=8505.99, AC=1919.52, AD=2989.81, AE=18722.23, AF=19277.71, AG=19106.35, AH=10258.63, AI=31547.74, AJ=15051.8, AK=4726.91, AL=29920.66, AM=48319.06, AN=6370.19, AO=47727.93
[109] C="Proportion of post-neo-natal mortalities that are among 1-5-month-olds"
[110] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" | G="supp"
    F,H:AO  ='Counterfactual mortality'!F14   <- as written in F110
        values: F=%, H=0.53, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[112] C="Measles mortalities per year among people under five"
[113] E="Measles mortalities per year among people under age 5"
    F:AO  =Inputs!F110   <- as written in F113
        values: F=#, G=input, H=-, I=985, J=855, K=699, L=370, M=1713, N=83, O=5821, P=2477, Q=57, R=11, S=28, T=86, U=25, V=27, W=18, X=8, Y=31, Z=21, AA=68, AB=63, AC=12, AD=17, AE=167, AF=243, AG=231, AH=90, AI=659, AJ=309, AK=25, AL=292, AM=3107, AN=178, AO=324
[114] E="Early neonatal measles mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F111   <- as written in F114
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[115] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F112   <- as written in F115
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[116] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F113   <- as written in F116
        values: F=#, G=input, H=-, I=313, J=257, K=211, L=90, M=517, N=15, O=1802, P=691, Q=17, R=3, S=8, T=29, U=7, V=9, W=5, X=2, Y=9, Z=5, AA=21, AB=19, AC=3, AD=5, AE=48, AF=75, AG=69, AH=30, AI=176, AJ=86, AK=8, AL=88, AM=826, AN=49, AO=89
[117] E="Estimated measles mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I116*$H$110   <- as written in I117  fmt #,##0
        values: I=165.89, J=136.21, K=111.83, L=47.7, M=274.01, N=7.95, O=955.06, P=366.23, Q=9.01, R=1.59, S=4.24, T=15.37, U=3.71, V=4.77, W=2.65, X=1.06, Y=4.77, Z=2.65, AA=11.13, AB=10.07, AC=1.59, AD=2.65, AE=25.44, AF=39.75, AG=36.57, AH=15.9, AI=93.28, AJ=45.58, AK=4.24, AL=46.64, AM=437.78, AN=25.97, AO=47.17
[118] E="Measles mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I113-SUM(I114:I115,I117)   <- as written in I118  fmt #,##0
        values: I=819.11, J=718.79, K=587.17, L=322.3, M=1438.99, N=75.05, O=4865.94, P=2110.77, Q=47.99, R=9.41, S=23.76, T=70.63, U=21.29, V=22.23, W=15.35, X=6.94, Y=26.23, Z=18.35, AA=56.87, AB=52.93, AC=10.41, AD=14.35, AE=141.56, AF=203.25, AG=194.43, AH=74.1, AI=565.72, AJ=263.42, AK=20.76, AL=245.36, AM=2669.22, AN=152.03, AO=276.83
[120] C="Diarrheal disease mortalities per year among people under five"
[121] E="Diarrheal disease mortalities per year among people under age 5"
    F:AO  =Inputs!F116   <- as written in F121
        values: F=#, G=input, H=-, I=7406, J=4274, K=3372, L=6965, M=1391, N=8673, O=4080, P=10246, Q=2039, R=227, S=568, T=3570, U=596, V=828, W=443, X=187, Y=805, Z=301, AA=1287, AB=1353, AC=253, AD=447, AE=5843, AF=4193, AG=5074, AH=2314, AI=9780, AJ=4483, AK=805, AL=3387, AM=20371, AN=1425, AO=3907
[122] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F117   <- as written in F122
        values: F=#, G=input, H=-, I=147, J=88, K=90, L=175, M=36, N=272, O=124, P=213, Q=39, R=8, S=18, T=105, U=19, V=28, W=12, X=7, Y=33, Z=11, AA=40, AB=54, AC=12, AD=14, AE=104, AF=81, AG=117, AH=73, AI=195, AJ=121, AK=28, AL=65, AM=546, AN=43, AO=106
[123] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F118   <- as written in F123
        values: F=#, G=input, H=-, I=225, J=103, K=107, L=216, M=51, N=394, O=90, P=286, Q=53, R=7, S=16, T=136, U=21, V=25, W=12, X=5, Y=18, Z=9, AA=42, AB=66, AC=13, AD=12, AE=109, AF=98, AG=167, AH=90, AI=242, AJ=103, AK=24, AL=92, AM=648, AN=40, AO=122
[124] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F119   <- as written in F124
        values: F=#, G=input, H=-, I=4155, J=2334, K=1977, L=4505, M=803, N=4607, O=2305, P=4829, Q=1217, R=127, S=341, T=2405, U=363, V=539, W=185, X=100, Y=464, Z=150, AA=756, AB=794, AC=145, AD=238, AE=3647, AF=2681, AG=2960, AH=1540, AI=4269, AJ=2319, AK=503, AL=2132, AM=10350, AN=723, AO=2043
[125] E="Estimated diarrheal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I124*$H$110   <- as written in I125  fmt #,##0
        values: I=2202.15, J=1237.02, K=1047.81, L=2387.65, M=425.59, N=2441.71, O=1221.65, P=2559.37, Q=645.01, R=67.31, S=180.73, T=1274.65, U=192.39, V=285.67, W=98.05, X=53, Y=245.92, Z=79.5, AA=400.68, AB=420.82, AC=76.85, AD=126.14, AE=1932.91, AF=1420.93, AG=1568.8, AH=816.2, AI=2262.57, AJ=1229.07, AK=266.59, AL=1129.96, AM=5485.5, AN=383.19, AO=1082.79
[126] E="Diarrheal disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I121-SUM(I122:I123,I125)   <- as written in I126  fmt #,##0
        values: I=4831.85, J=2845.98, K=2127.19, L=4186.35, M=878.41, N=5565.29, O=2644.35, P=7187.63, Q=1301.99, R=144.69, S=353.27, T=2054.35, U=363.61, V=489.33, W=320.95, X=122, Y=508.08, Z=201.5, AA=804.32, AB=812.18, AC=151.15, AD=294.86, AE=3697.09, AF=2593.07, AG=3221.2, AH=1334.8, AI=7080.43, AJ=3029.93, AK=486.41, AL=2100.04, AM=13691.5, AN=958.81, AO=2596.21
[128] C="Communicable, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[129] E="Communicable, maternal, neonatal, and nutritional disease mortalities per year among people under age 5"
    F:AO  =Inputs!F122   <- as written in F129
        values: F=#, G=input, H=-, I=71023, J=54000, K=54290, L=137636, M=34374, N=38921, O=86790, P=83146, Q=12174, R=3226, S=9446, T=24053, U=7790, V=8738, W=5946, X=2975, Y=15019, Z=4127, AA=13520, AB=20110, AC=4877, AD=6272, AE=31826, AF=35007, AG=34328, AH=23525, AI=45918, AJ=24548, AK=11484, AL=52510, AM=78632, AN=11634, AO=86421
[130] E="Early neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F123   <- as written in F130
        values: F=#, G=input, H=-, I=18407, J=17702, K=20992, L=47020, M=10467, N=14275, O=31789, P=20871, Q=3828, R=1164, S=3646, T=9884, U=3218, V=3903, W=2279, X=1320, Y=6692, Z=1577, AA=5903, AB=8575, AC=2121, AD=2568, AE=9890, AF=11359, AG=10984, AH=9586, AI=11280, AJ=7584, AK=5375, AL=18745, AM=20571, AN=4513, AO=25880
[131] E="Late neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F124   <- as written in F131
        values: F=#, G=input, H=-, I=5221, J=3848, K=4155, L=9462, M=2789, N=3234, O=5165, P=5683, Q=763, R=256, S=702, T=1793, U=693, V=670, W=458, X=206, Y=812, Z=315, AA=1136, AB=2196, AC=528, AD=427, AE=1739, AF=2633, AG=3098, AH=2143, AI=3264, AJ=1476, AK=814, AL=3359, AM=5973, AN=657, AO=6646
[132] E="Post-neonatal communicable, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F125   <- as written in F132
        values: F=#, G=input, H=-, I=20906, J=14603, K=14060, L=41470, M=9229, N=11791, O=23011, P=20599, Q=3543, R=808, S=2407, T=6978, U=1917, V=2294, W=1128, X=641, Y=3455, Z=901, AA=3100, AB=4321, AC=1044, AD=1427, AE=10332, AF=10611, AG=9563, AH=6294, AI=11216, AJ=6277, AK=2681, AL=15786, AM=24913, AN=2695, AO=27433
[133] E="Estimated communicable, maternal, neonatal, and nutritional disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I132*$H$110   <- as written in I133  fmt #,##0
        values: I=11080.18, J=7739.59, K=7451.8, L=21979.1, M=4891.37, N=6249.23, O=12195.83, P=10917.47, Q=1877.79, R=428.24, S=1275.71, T=3698.34, U=1016.01, V=1215.82, W=597.84, X=339.73, Y=1831.15, Z=477.53, AA=1643, AB=2290.13, AC=553.32, AD=756.31, AE=5475.96, AF=5623.83, AG=5068.39, AH=3335.82, AI=5944.48, AJ=3326.81, AK=1420.93, AL=8366.58, AM=13203.89, AN=1428.35, AO=14539.49
[134] E="Communicable, maternal, neonatal, and nutritional disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I129-SUM(I130:I131,I133)   <- as written in I134  fmt #,##0
        values: I=36314.82, J=24710.41, K=21691.2, L=59174.9, M=16226.63, N=15162.77, O=37640.17, P=45674.53, Q=5705.21, R=1377.76, S=3822.29, T=8677.66, U=2862.99, V=2949.18, W=2611.16, X=1109.27, Y=5683.85, Z=1757.47, AA=4838, AB=7048.87, AC=1674.68, AD=2520.69, AE=14721.04, AF=15391.17, AG=15177.61, AH=8460.18, AI=25429.52, AJ=12161.19, AK=3874.07, AL=22039.42, AM=38884.11, AN=5035.65, AO=39355.51
[136] C="Maternal and neonatal disease mortalities per year among people under five"
[137] E="Maternal and neonatal disease mortalities per year among people under age 5"
    F:AO  =Inputs!F128   <- as written in F137
        values: F=#, G=input, H=-, I=20704, J=20858, K=23782, L=50290, M=10885, N=12784, O=38792, P=24654, Q=4404, R=1237, S=3879, T=10764, U=3553, V=4223, W=2358, X=1365, Y=6711, Z=1630, AA=6472, AB=9538, AC=2226, AD=2621, AE=11750, AF=13764, AG=13137, AH=10731, AI=13501, AJ=8312, AK=5630, AL=21959, AM=26039, AN=4846, AO=31003
[138] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F129   <- as written in F138
        values: F=#, G=input, H=-, I=16080, J=15640, K=18723, L=40489, M=8938, N=10949, O=29226, P=18365, Q=3375, R=1017, S=3177, T=8697, U=2851, V=3466, W=1969, X=1174, Y=5911, Z=1362, AA=5236, AB=7604, AC=1852, AD=2230, AE=8721, AF=10037, AG=9599, AH=8484, AI=9701, AJ=6543, AK=4766, AL=16619, AM=17328, AN=4026, AO=23323
[139] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F130   <- as written in F139
        values: F=#, G=input, H=-, I=2477, J=2215, K=2397, L=4159, M=1217, N=1186, O=3441, P=3056, Q=432, R=120, S=351, T=1001, U=389, V=381, W=233, X=102, Y=368, Z=152, AA=684, AB=1259, AC=258, AD=208, AE=1022, AF=1532, AG=1817, AH=1237, AI=1894, AJ=819, AK=442, AL=1919, AM=3489, AN=365, AO=3427
[140] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F131   <- as written in F140
        values: F=#, G=input, H=-, I=1867, J=2548, K=2324, L=5303, M=628, N=616, O=5551, P=2597, Q=488, R=85, S=300, T=952, U=271, V=331, W=106, X=73, Y=364, Z=92, AA=468, AB=576, AC=97, AD=146, AE=1734, AF=1928, AG=1461, AH=905, AI=1390, AJ=751, AK=366, AL=3196, AM=4257, AN=374, AO=3920
[141] E="Estimated maternal and neonatal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I140*$H$110   <- as written in I141  fmt #,##0
        values: I=989.51, J=1350.44, K=1231.72, L=2810.59, M=332.84, N=326.48, O=2942.03, P=1376.41, Q=258.64, R=45.05, S=159, T=504.56, U=143.63, V=175.43, W=56.18, X=38.69, Y=192.92, Z=48.76, AA=248.04, AB=305.28, AC=51.41, AD=77.38, AE=919.02, AF=1021.84, AG=774.33, AH=479.65, AI=736.7, AJ=398.03, AK=193.98, AL=1693.88, AM=2256.21, AN=198.22, AO=2077.6
[142] E="Maternal and neonatal mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I137-SUM(I138:I139,I141)   <- as written in I142  fmt #,##0
        values: I=1157.49, J=1652.56, K=1430.28, L=2831.41, M=397.16, N=322.52, O=3182.97, P=1856.59, Q=338.36, R=54.95, S=192, T=561.44, U=169.37, V=200.57, W=99.82, X=50.31, Y=239.08, Z=67.24, AA=303.96, AB=369.72, AC=64.59, AD=105.62, AE=1087.98, AF=1173.16, AG=946.67, AH=530.35, AI=1169.3, AJ=551.97, AK=228.02, AL=1727.12, AM=2965.79, AN=256.78, AO=2175.4
[144] C="Nutritional deficiency mortalities per year among people under five"
[145] E="Nutritional deficiency mortalities per year among people under age 5"
    F:AO  =Inputs!F134   <- as written in F145
        values: F=#, G=input, H=-, I=2227, J=507, K=455, L=2721, M=1026, N=2711, O=5924, P=1386, Q=87, R=14, S=50, T=132, U=41, V=47, W=36, X=13, Y=62, Z=17, AA=76, AB=73, AC=15, AD=34, AE=248, AF=195, AG=195, AH=115, AI=306, AJ=119, AK=62, AL=1802, AM=1412, AN=89, AO=2175
[146] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F135   <- as written in F146
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[147] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F136   <- as written in F147
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[148] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F137   <- as written in F148
        values: F=#, G=input, H=-, I=1036, J=239, K=241, L=1429, M=463, N=1087, O=2496, P=552, Q=48, R=8, S=30, T=93, U=27, V=31, W=13, X=7, Y=39, Z=8, AA=45, AB=43, AC=9, AD=18, AE=152, AF=124, AG=115, AH=81, AI=127, AJ=59, AK=40, AL=876, AM=630, AN=38, AO=968
[149] E="Estimated nutritional deficiency mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I148*$H$110   <- as written in I149  fmt #,##0
        values: I=549.08, J=126.67, K=127.73, L=757.37, M=245.39, N=576.11, O=1322.88, P=292.56, Q=25.44, R=4.24, S=15.9, T=49.29, U=14.31, V=16.43, W=6.89, X=3.71, Y=20.67, Z=4.24, AA=23.85, AB=22.79, AC=4.77, AD=9.54, AE=80.56, AF=65.72, AG=60.95, AH=42.93, AI=67.31, AJ=31.27, AK=21.2, AL=464.28, AM=333.9, AN=20.14, AO=513.04
[150] E="Nutritional deficiency mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I145-SUM(I146:I147,I149)   <- as written in I150  fmt #,##0
        values: I=1677.92, J=380.33, K=327.27, L=1963.63, M=780.61, N=2134.89, O=4601.12, P=1093.44, Q=61.56, R=9.76, S=34.1, T=82.71, U=26.69, V=30.57, W=29.11, X=9.29, Y=41.33, Z=12.76, AA=52.15, AB=50.21, AC=10.23, AD=24.46, AE=167.44, AF=129.28, AG=134.05, AH=72.07, AI=238.69, AJ=87.73, AK=40.8, AL=1337.72, AM=1078.1, AN=68.86, AO=1661.96
[152] C="Infectious disease mortalities per year among people under five"
[153] E="Infectious disease mortalities per year among people under age 5" | F="#" | G="calc" | H="-"
    I:AO  =I129-SUM(I137,I145)   <- as written in I153  fmt #,##0
        values: I=48092, J=32635, K=30053, L=84625, M=22463, N=23426, O=42074, P=57106, Q=7683, R=1975, S=5517, T=13157, U=4196, V=4468, W=3552, X=1597, Y=8246, Z=2480, AA=6972, AB=10499, AC=2636, AD=3617, AE=19828, AF=21048, AG=20996, AH=12679, AI=32111, AJ=16117, AK=5792, AL=28749, AM=51181, AN=6699, AO=53243
[154] E="Early neonatal infectious disease mortalities per year (babies under 7 days old)" | F="#" | G="calc" | H="-"
    I:AO  =I130-SUM(I138,I146)   <- as written in I154  fmt #,##0
        values: I=2327, J=2062, K=2269, L=6531, M=1529, N=3326, O=2563, P=2506, Q=453, R=147, S=469, T=1187, U=367, V=437, W=310, X=146, Y=781, Z=215, AA=667, AB=971, AC=269, AD=338, AE=1169, AF=1322, AG=1385, AH=1102, AI=1579, AJ=1041, AK=609, AL=2126, AM=3243, AN=487, AO=2557
[155] E="Late neonatal infectious disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="calc" | H="-"
    I:AO  =I131-SUM(I139,I147)   <- as written in I155  fmt #,##0
        values: I=2744, J=1633, K=1758, L=5303, M=1572, N=2048, O=1724, P=2627, Q=331, R=136, S=351, T=792, U=304, V=289, W=225, X=104, Y=444, Z=163, AA=452, AB=937, AC=270, AD=219, AE=717, AF=1101, AG=1281, AH=906, AI=1370, AJ=657, AK=372, AL=1440, AM=2484, AN=292, AO=3219
[156] E="Post-neonatal infectious disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="calc" | H="-"
    I:AO  =I132-SUM(I140,I148)   <- as written in I156  fmt #,##0
        values: I=18003, J=11816, K=11495, L=34738, M=8138, N=10088, O=14964, P=17450, Q=3007, R=715, S=2077, T=5933, U=1619, V=1932, W=1009, X=561, Y=3052, Z=801, AA=2587, AB=3702, AC=938, AD=1263, AE=8446, AF=8559, AG=7987, AH=5308, AI=9699, AJ=5467, AK=2275, AL=11714, AM=20026, AN=2283, AO=22545
[157] E="Estimated infectious disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I156*$H$110   <- as written in I157  fmt #,##0
        values: I=9541.59, J=6262.48, K=6092.35, L=18411.14, M=4313.14, N=5346.64, O=7930.92, P=9248.5, Q=1593.71, R=378.95, S=1100.81, T=3144.49, U=858.07, V=1023.96, W=534.77, X=297.33, Y=1617.56, Z=424.53, AA=1371.11, AB=1962.06, AC=497.14, AD=669.39, AE=4476.38, AF=4536.27, AG=4233.11, AH=2813.24, AI=5140.47, AJ=2897.51, AK=1205.75, AL=6208.42, AM=10613.78, AN=1209.99, AO=11948.85
[158] E="Infectious disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I153-SUM(I154:I155,I157)   <- as written in I158  fmt #,##0
        values: I=33479.41, J=22677.52, K=19933.65, L=54379.86, M=15048.86, N=12705.36, O=29856.08, P=42724.5, Q=5305.29, R=1313.05, S=3596.19, T=8033.51, U=2666.93, V=2718.04, W=2482.23, X=1049.67, Y=5403.44, Z=1677.47, AA=4481.89, AB=6628.94, AC=1599.86, AD=2390.61, AE=13465.62, AF=14088.73, AG=14096.89, AH=7857.76, AI=24021.53, AJ=11521.49, AK=3605.25, AL=18974.58, AM=34840.22, AN=4710.01, AO=35518.15
[160] C="Proportion of mortalities that are susceptible to prevention through VAS under different assumptions"
[161] E="(unadjusted) Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AO  =SUM(I118,I126)/I107   <- as written in I161  fmt 0%
        values: I=0.1213715012, J=0.1063144414, K=0.09999860006, L=0.059467918, M=0.1096267044, N=0.2717445139, O=0.1637207159, P=0.1623667578, Q=0.1890177651, R=0.09564359262, S=0.0844442354, T=0.1989256975, U=0.1097926234, V=0.1423273284, W=0.1051742741, X=0.09902617351, Y=0.08086098769, Z=0.1060320339, AA=0.1401117718, AB=0.1017059743, AC=0.08416687505, AD=0.1034212876, AE=0.2050316656, AF=0.1450545734, AG=0.178769362, AH=0.1373380266, AI=0.2423675991, AJ=0.2188010736, AK=0.1072941943, AL=0.0783873083, AM=0.3385976466, AN=0.1743809839, AO=0.06019619958
[162] E="Adjustment to proportion of mortalities attributed to measles or diarrheal disease to account for other data sources" | F="%" | G="input"
    I:AO  =Inputs!I140   <- as written in I162  fmt 0%
        values: I=-0.05864810903, J=0.576877859, K=0.04548896237, L=1.724857185, M=-0.1298399662, N=0.01685407282, O=-0.2938425678, P=0.3708110281, Q=-0.0007214447, R=0.05309144205, S=0.1409229033, T=-0.06812703465, U=0.2283379071, V=0.06364173453, W=0.2122044751, X=0.2052970236, Y=0.1065994509, Z=0.2217256386, AA=0.0904828077, AB=0.2024692661, AC=0.1922904445, AD=0.1802544835, AE=0.01501413821, AF=0.1732223262, AG=0.0797242376, AH=0.1027106168, AI=0.1099766131, AJ=0.108373135, AK=0.1963100879, AL=0.8401695358, AM=-0.1670261814, AN=-0.00380583616, AO=1.130479213
[163] E="Adjusted proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease" | F="%" | G="calc"
    I:AO  =I161*(1+I162)   <- as written in I163  fmt 0%
        values: I=0.1142532922, J=0.1676448888, K=0.1045474326, L=0.1620415836, M=0.09539277678, N=0.2763245157, O=0.1156126003, P=0.2225741422, Q=0.1888813993, R=0.1007214489, S=0.09634436222, T=0.1853734796, U=0.1348624413, V=0.1513852864, W=0.1274927257, X=0.1193559522, Y=0.08948072457, Z=0.1295420543, AA=0.1527894783, AB=0.1222983082, AC=0.1003513609, AD=0.1220634384, AE=0.2081100393, AF=0.170181264, AG=0.1930216131, AH=0.1514441, AI=0.2690223667, AJ=0.2425132319, AK=0.128357127, AL=0.1442459367, AM=0.2820429746, AN=0.1737173185, AO=0.1282467519
[164] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease (excluding measles and diarrheal disease)" | F="%" | G="calc" | H="-"
    I:AO  =(I158-(I118+I126))/I107   <- as written in I164  fmt 0%
        values: I=0.5977003471, J=0.5700119056, K=0.6343686519, L=0.6577882575, M=0.602273238, N=0.3403838112, O=0.4871274925, P=0.5836797171, Q=0.5538036538, R=0.7193130543, S=0.7210023204, T=0.5531150653, U=0.6509484554, V=0.6138916325, W=0.6711169489, X=0.7071224502, Y=0.7368805768, Z=0.7029993778, AA=0.5890717406, AB=0.6776201242, AC=0.7493019088, AD=0.6961646392, AE=0.5141999644, AF=0.5857754889, AG=0.5590424126, AH=0.6286277992, AI=0.519066659, AJ=0.5466548851, AK=0.6554133673, AL=0.5557758418, AM=0.3824474234, AN=0.5650019858, AO=0.6839833615
[166] A="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[168] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017"
[169] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from GiveWell's meta-analysis"
    F:AO  =Inputs!F143   <- as written in F169
        values: F=%, G=input, H=0.31590438, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[170] E="Proportion of mortalities among 6-59-month-olds attributed to other infectious diseases for the populations studied by trials from GiveWell's meta-analysis"
    F:AO  =Inputs!F144   <- as written in F170
        values: F=%, G=input, H=0.42897576, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[172] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[173] E="External validity adjustment based on the proportion of mortalities attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AO  =(I163/$H169)-1   <- as written in I173  fmt 0%
        values: I=-0.6383295091, J=-0.4693176182, K=-0.6690535515, L=-0.4870549638, M=-0.6980327503, N=-0.1252906474, O=-0.634026599, P=-0.2954382521, Q=-0.4020931294, R=-0.6811647598, S=-0.6950204925, T=-0.413197501, U=-0.573090942, V=-0.5207876307, W=-0.5964198861, X=-0.6221769632, Y=-0.7167474393, Z=-0.5899327059, AA=-0.5163426403, AB=-0.6128628915, AC=-0.6823362789, AD=-0.6136063754, AE=-0.3412245841, AF=-0.4612886848, AG=-0.388987221, AH=-0.5206014553, AI=-0.1484057083, AJ=-0.2323207677, AK=-0.5936836108, AL=-0.543387348, AM=-0.1071887809, AN=-0.450095252, AO=-0.5940330048
[174] E="External validity adjustment based on the proportion of mortalities attributed to any infectious disease" | F="%" | G="calc" | H="-"
    I:AO  =(I164/$H170)-1   <- as written in I174  fmt 0%
        values: I=0.3933196297, J=0.328774161, K=0.4787983636, L=0.5333926035, M=0.4039796513, N=-0.2065197083, O=0.1355594837, P=0.3606356619, Q=0.2909905535, R=0.6768151523, S=0.6807530578, T=0.2893853614, U=0.517448108, V=0.4310636864, W=0.56446357, X=0.64839722, Y=0.717767402, Z=0.6387857856, AA=0.3732051914, AB=0.5796233432, AC=0.746723192, AD=0.6228530937, AE=0.1986690447, AF=0.3655211868, AG=0.3032028024, AH=0.4654156664, AI=0.210013962, AJ=0.2743258154, AK=0.5278564162, AL=0.2955879881, AM=-0.1084637896, AN=0.3170953664, AO=0.5944569025
[175] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease"
    F:AO  =Inputs!F147   <- as written in F175
        values: F=%, G=input, H=0.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[176] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease"
    F:AO  =Inputs!F148   <- as written in F176
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[177] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | F="%" | G="calc" | H="-"
    I:AO  =SUMPRODUCT(I173:I174,$H175:$H176)   <- as written in I177  fmt 0%
        values: I=-0.4319996813, J=-0.3096992623, K=-0.4394831685, L=-0.2829654503, M=-0.47763027, N=-0.1415364596, O=-0.4801093825, P=-0.1642234693, Q=-0.2634763928, R=-0.4095687774, S=-0.4198657825, T=-0.2726809285, U=-0.354983132, V=-0.3304173673, W=-0.3642431949, X=-0.3680621266, Y=-0.429844471, Z=-0.3441890076, AA=-0.338433074, AB=-0.3743656446, AC=-0.3965243847, AD=-0.3663144815, AE=-0.2332458583, AF=-0.2959267105, AG=-0.2505492163, AH=-0.3233980309, AI=-0.0767217742, AJ=-0.1309914511, AK=-0.3693756054, AL=-0.3755922808, AM=-0.1074437826, AN=-0.2966571283, AO=-0.3563350233
[179] A="Final external validity adjustment"
[181] C="External validity adjustments attributed to different proxies"
[182] E="External validity adjustment based on vitamin A deficiency prevalence" | G="feed"
    F,H:AO  =F102   <- as written in F182
        values: F=%, H=-, I=-0.1896568131, J=-0.5363061447, K=-0.6429046279, L=-0.2710664182, M=-0.4026520348, N=-0.3693599347, O=-0.2232728011, P=-0.00571912329, Q=-0.7331529497, R=-0.8230562701, S=-0.8669177948, T=-0.7893181879, U=-0.8717410588, V=-0.7269090471, W=-0.8672452842, X=-0.8276465774, Y=-0.812943864, Z=-0.8324111036, AA=-0.7510896611, AB=-0.8381852601, AC=-0.8565660017, AD=-0.808691695, AE=-0.6878214546, AF=-0.7690182838, AG=-0.7447238536, AH=-0.7723591627, AI=-0.5464335734, AJ=-0.6334647234, AK=-0.827380045, AL=-0.5214239397, AM=-0.2927714754, AN=-0.5475898996, AO=-0.5524610255
[183] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | G="feed"
    F,H:AO  =F177   <- as written in F183
        values: F=%, H=-, I=-0.4319996813, J=-0.3096992623, K=-0.4394831685, L=-0.2829654503, M=-0.47763027, N=-0.1415364596, O=-0.4801093825, P=-0.1642234693, Q=-0.2634763928, R=-0.4095687774, S=-0.4198657825, T=-0.2726809285, U=-0.354983132, V=-0.3304173673, W=-0.3642431949, X=-0.3680621266, Y=-0.429844471, Z=-0.3441890076, AA=-0.338433074, AB=-0.3743656446, AC=-0.3965243847, AD=-0.3663144815, AE=-0.2332458583, AF=-0.2959267105, AG=-0.2505492163, AH=-0.3233980309, AI=-0.0767217742, AJ=-0.1309914511, AK=-0.3693756054, AL=-0.3755922808, AM=-0.1074437826, AN=-0.2966571283, AO=-0.3563350233
[185] C="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality"
[186] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality"
    F:AO  =Inputs!F151   <- as written in F186
        values: F=%, G=input, H=-0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[187] E="External validity adjustment to account for the proportion of mortalities that are susceptible to prevention through VAS, adjusted for non-independence of proxies" | F="%" | G="calc" | H="-"
    I:AO  =IF(I183<0,I183*(1+$H186),I183)   <- as written in I187  fmt 0%
        values: I=-0.323999761, J=-0.2322744468, K=-0.3296123764, L=-0.2122240878, M=-0.3582227025, N=-0.1061523447, O=-0.3600820369, P=-0.123167602, Q=-0.1976072946, R=-0.307176583, S=-0.3148993368, T=-0.2045106964, U=-0.266237349, V=-0.2478130254, W=-0.2731823962, X=-0.2760465949, Y=-0.3223833533, Z=-0.2581417557, AA=-0.2538248055, AB=-0.2807742334, AC=-0.2973932885, AD=-0.2747358612, AE=-0.1749343937, AF=-0.2219450329, AG=-0.1879119123, AH=-0.2425485232, AI=-0.05754133065, AJ=-0.09824358832, AK=-0.2770317041, AL=-0.2816942106, AM=-0.08058283698, AN=-0.2224928462, AO=-0.2672512675
[189] C="Additional location-specific adjustment to account for lower effectiveness of VAS when co-delivered with azithromycin"
[190] E="Adjustment" | F="%" | G="input" | H="-"
    I:AO  =Inputs!I157   <- as written in I190  fmt 0%
        values: I=, J=, K=-0.01, L=, M=, N=, O=-0.11, P=-0.11, Q=-0.11, R=, S=, T=, U=, V=, W=, X=, Y=, Z=, AA=, AB=, AC=, AD=, AE=, AF=-0.11, AG=, AH=, AI=-0.11, AJ=-0.11, AK=, AL=, AM=, AN=, AO=
[192] C="Final external validity adjustment"
[193] E="External validity adjustment" | F="%" | G="calc" | H="-"
    I:AO  =(1+I182)*(1+I187)*(1+I190)-1   <- as written in I193  fmt 0%
        values: I=-0.452207812, J=-0.6440103784, K=-0.7630016053, L=-0.4257636826, M=-0.6166356372, N=-0.4363038563, O=-0.5576328985, P=-0.2240822599, Q=-0.8094366473, R=-0.8774092405, S=-0.908825293, T=-0.832404872, U=-0.9058883793, V=-0.7945845424, W=-0.9035115356, X=-0.8752241528, Y=-0.8732476484, Z=-0.8756727956, AA=-0.8142692794, AB=-0.8836186697, AC=-0.8992223101, AD=-0.8612509469, AE=-0.7424322192, AF=-0.8400523402, AG=-0.7926932824, AH=-0.8275731116, AI=-0.6195538263, AJ=-0.7058322732, AK=-0.8752012453, AL=-0.6562360452, AM=-0.3497619563, AN=-0.6482479105, AO=-0.6720663837
```
