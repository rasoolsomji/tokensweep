# External validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Helen Keller International" | Y="Helen Keller International" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] H="Overall" | R="Adamawa" | S="Akwa Ibom" | T="Anambra" | U="Benue" | V="Delta" | W="Ebonyi" | X="Edo" | Y="Ekiti" | Z="Imo" | AA="Kogi" | AB="Nasarawa" | AC="Ogun" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F149   <- as written in F4
        values: F=xbenchmark, H=-, I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[5] A="Vitamin A deficiency prevalence for Nigerian states"
[7] C="Vitamin A deficiency prevalence in Nigeria according to the latest national survey" [note]
[8] E="Vitamin A deficiency prevalence in Nigeria according to the latest national survey"
    F:AJ  =Inputs!F42   <- as written in F8
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.295, S=0.295, T=0.295, U=0.295, V=0.295, W=0.295, X=0.295, Y=0.295, Z=0.295, AA=0.295, AB=0.295, AC=0.295, AD=0.295, AE=0.295, AF=0.295, AG=-, AH=-, AI=-, AJ=-
[9] E="Year of latest national vitamin A deficiency survey in Nigeria"
    F:AJ  =Inputs!F43   <- as written in F9
        values: F=year, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2001, S=2001, T=2001, U=2001, V=2001, W=2001, X=2001, Y=2001, Z=2001, AA=2001, AB=2001, AC=2001, AD=2001, AE=2001, AF=2001, AG=-, AH=-, AI=-, AJ=-
[11] C="National data on health proxies for vitamin A deficiency according to DHS surveys"
[12] E="National proportion of people under age 5 who were experiencing stunting in 2003"
    F:AJ  =Inputs!F46   <- as written in F12
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.383, S=0.383, T=0.383, U=0.383, V=0.383, W=0.383, X=0.383, Y=0.383, Z=0.383, AA=0.383, AB=0.383, AC=0.383, AD=0.383, AE=0.383, AF=0.383, AG=-, AH=-, AI=-, AJ=-
[13] E="National proportion of people under age 5 who were experiencing wasting in 2003"
    F:AJ  =Inputs!F47   <- as written in F13
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.092, S=0.092, T=0.092, U=0.092, V=0.092, W=0.092, X=0.092, Y=0.092, Z=0.092, AA=0.092, AB=0.092, AC=0.092, AD=0.092, AE=0.092, AF=0.092, AG=-, AH=-, AI=-, AJ=-
[14] E="National proportion of people under age 5 who were experiencing stunting in 2018"
    F:AJ  =Inputs!F48   <- as written in F14
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368, AG=-, AH=-, AI=-, AJ=-
[15] E="National proportion of people under age 5 who were experiencing wasting in 2018"
    F:AJ  =Inputs!F49   <- as written in F15
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=-, AH=-, AI=-, AJ=-
[16] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018"
    F:AJ  =Inputs!F50   <- as written in F16
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679, AG=-, AH=-, AI=-, AJ=-
[18] C="National data on economic proxies for vitamin A deficiency according to the World Bank"
[19] E="National proportion of the population below the international poverty line in 2003"
    F:AJ  =Inputs!F53   <- as written in F19
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.559, S=0.559, T=0.559, U=0.559, V=0.559, W=0.559, X=0.559, Y=0.559, Z=0.559, AA=0.559, AB=0.559, AC=0.559, AD=0.559, AE=0.559, AF=0.559, AG=-, AH=-, AI=-, AJ=-
[20] E="National proportion of the population below the international poverty line in 2018"
    F:AJ  =Inputs!F54   <- as written in F20
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.391, S=0.391, T=0.391, U=0.391, V=0.391, W=0.391, X=0.391, Y=0.391, Z=0.391, AA=0.391, AB=0.391, AC=0.391, AD=0.391, AE=0.391, AF=0.391, AG=-, AH=-, AI=-, AJ=-
[22] C="National data on economic proxies for vitamin A deficiency according to a 2019 NBS survey"
[23] E="National proportion of the population below Nigeria's poverty line in 2019"
    F:AJ  =Inputs!F57   <- as written in F23
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009, AG=-, AH=-, AI=-, AJ=-
[25] C="Change in proxies for vitamin A deficiency over time"
[26] E="Change in rates of stunting among people under age 5 between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =(R14-R12)/R12   <- as written in R26  fmt 0%
        values: R=-0.03916449086, S=-0.03916449086, T=-0.03916449086, U=-0.03916449086, V=-0.03916449086, W=-0.03916449086, X=-0.03916449086, Y=-0.03916449086, Z=-0.03916449086, AA=-0.03916449086, AB=-0.03916449086, AC=-0.03916449086, AD=-0.03916449086, AE=-0.03916449086, AF=-0.03916449086
[27] E="Change in rates of wasting among people under age 5 between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =(R15-R13)/R13   <- as written in R27  fmt 0%
        values: R=-0.2608695652, S=-0.2608695652, T=-0.2608695652, U=-0.2608695652, V=-0.2608695652, W=-0.2608695652, X=-0.2608695652, Y=-0.2608695652, Z=-0.2608695652, AA=-0.2608695652, AB=-0.2608695652, AC=-0.2608695652, AD=-0.2608695652, AE=-0.2608695652, AF=-0.2608695652
[28] E="Change in poverty rates between 2003 and 2018 according to World Bank data" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =(R20-R19)/R19   <- as written in R28  fmt 0%
        values: R=-0.3005366726, S=-0.3005366726, T=-0.3005366726, U=-0.3005366726, V=-0.3005366726, W=-0.3005366726, X=-0.3005366726, Y=-0.3005366726, Z=-0.3005366726, AA=-0.3005366726, AB=-0.3005366726, AC=-0.3005366726, AD=-0.3005366726, AE=-0.3005366726, AF=-0.3005366726
[29] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency"
    F:AK  =Inputs!F60   <- as written in F29
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[30] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency"
    F:AK  =Inputs!F61   <- as written in F30
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[31] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency"
    F:AK  =Inputs!F62   <- as written in F31
        values: F=%, G=input, H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[33] C="Approximated change in vitamin A deficiency prevalence over time"
[34] E="Estimated change in vitamin A deficiency prevalence between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =SUMPRODUCT(R26:R28,$H29:$H31)   <- as written in R34  fmt 0%
        values: R=-0.2001902429, S=-0.2001902429, T=-0.2001902429, U=-0.2001902429, V=-0.2001902429, W=-0.2001902429, X=-0.2001902429, Y=-0.2001902429, Z=-0.2001902429, AA=-0.2001902429, AB=-0.2001902429, AC=-0.2001902429, AD=-0.2001902429, AE=-0.2001902429, AF=-0.2001902429
[35] E="Year of early data points for vitamin A deficiency proxies"
    F:AJ  =Inputs!F65   <- as written in F35
        values: F=year, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2003, S=2003, T=2003, U=2003, V=2003, W=2003, X=2003, Y=2003, Z=2003, AA=2003, AB=2003, AC=2003, AD=2003, AE=2003, AF=2003, AG=-, AH=-, AI=-, AJ=-
[36] E="Year of late data points for vitamin A deficiency proxies"
    F:AJ  =Inputs!F66   <- as written in F36
        values: F=year, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=-, AH=-, AI=-, AJ=-
[37] E="Years between early and late data points for vitamin A deficiency proxies" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R36-R35   <- as written in R37  fmt #,##0
        values: R=15, S=15, T=15, U=15, V=15, W=15, X=15, Y=15, Z=15, AA=15, AB=15, AC=15, AD=15, AE=15, AF=15
[38] E="Approximated average change in vitamin A deficiency per year" | F="ppt" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R34/R37   <- as written in R38  fmt 0.00%
        values: R=-0.01334601619, S=-0.01334601619, T=-0.01334601619, U=-0.01334601619, V=-0.01334601619, W=-0.01334601619, X=-0.01334601619, Y=-0.01334601619, Z=-0.01334601619, AA=-0.01334601619, AB=-0.01334601619, AC=-0.01334601619, AD=-0.01334601619, AE=-0.01334601619, AF=-0.01334601619
[39] E="Expected year of the grantee's VAS campaign"
    F:AJ  =Inputs!F67   <- as written in F39
        values: F=year, G=input, H=-, I=2022, J=2022, K=2022, L=2022, M=-, N=2022, O=2022, P=2022, Q=-, R=2022, S=2022, T=2022, U=2022, V=2022, W=2022, X=2022, Y=2022, Z=2022, AA=2022, AB=2022, AC=2022, AD=2022, AE=2022, AF=2022, AG=2022, AH=2022, AI=2022, AJ=2022
[40] E="Years between the latest national vitamin A deficiency survey in Nigeria and the grantee's VAS campaign" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R39-R9   <- as written in R40  fmt #,##0
        values: R=21, S=21, T=21, U=21, V=21, W=21, X=21, Y=21, Z=21, AA=21, AB=21, AC=21, AD=21, AE=21, AF=21
[41] E="Approximated change in vitamin A deficiency since the latest national survey in Nigeria" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R38*R40   <- as written in R41  fmt 0%
        values: R=-0.2802663401, S=-0.2802663401, T=-0.2802663401, U=-0.2802663401, V=-0.2802663401, W=-0.2802663401, X=-0.2802663401, Y=-0.2802663401, Z=-0.2802663401, AA=-0.2802663401, AB=-0.2802663401, AC=-0.2802663401, AD=-0.2802663401, AE=-0.2802663401, AF=-0.2802663401
[43] C="National vitamin A deficiency prevalence at the time of upcoming campaigns"
[44] E="Estimated national vitamin A deficiency prevalence at the time of a grantee campaign" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R8*(1+R41)   <- as written in R44  fmt 0%
        values: R=0.2123214297, S=0.2123214297, T=0.2123214297, U=0.2123214297, V=0.2123214297, W=0.2123214297, X=0.2123214297, Y=0.2123214297, Z=0.2123214297, AA=0.2123214297, AB=0.2123214297, AC=0.2123214297, AD=0.2123214297, AE=0.2123214297, AF=0.2123214297
[46] C="State-level data on health proxies for vitamin A deficiency according to DHS surveys"
[47] E="State-level proportion of people under age 5 who were experiencing stunting in 2018"
    F:AJ  =Inputs!F70   <- as written in F47
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.397, S=0.196, T=0.14, U=0.208, V=0.237, W=0.252, X=0.16, Y=0.221, Z=0.176, AA=0.2, AB=0.314, AC=0.266, AD=0.237, AE=0.168, AF=0.419, AG=-, AH=-, AI=-, AJ=-
[48] E="State-level proportion of people under age 5 who were experiencing wasting in 2018"
    F:AJ  =Inputs!F71   <- as written in F48
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.042, S=0.042, T=0.023, U=0.08, V=0.02, W=0.045, X=0.033, Y=0.033, Z=0.069, AA=0.039, AB=0.056, AC=0.057, AD=0.045, AE=0.064, AF=0.053, AG=-, AH=-, AI=-, AJ=-
[49] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018"
    F:AJ  =Inputs!F72   <- as written in F49
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.56, S=0.747, T=0.752, U=0.62, V=0.698, W=0.793, X=0.659, Y=0.719, Z=0.592, AA=0.636, AB=0.679, AC=0.595, AD=0.576, AE=0.789, AF=0.709, AG=-, AH=-, AI=-, AJ=-
[51] C="State-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[52] E="State-level proportion of the population below Nigeria's poverty line in 2019"
    F:AJ  =Inputs!F75   <- as written in F52
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.754, S=0.268, T=0.148, U=0.329, V=0.06, W=0.798, X=0.12, Y=0.28, Z=0.289, AA=0.285, AB=0.573, AC=0.093, AD=0.085, AE=0.239, AF=0.877, AG=-, AH=-, AI=-, AJ=-
[54] C="Adjustment for variation in vitamin A deficiency prevalence across states"
[55] E="Ratio of state-level rates of stunting to the national rate of stunting" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R47/R14   <- as written in R55  fmt #,##0.00
        values: R=1.078804348, S=0.5326086957, T=0.3804347826, U=0.5652173913, V=0.6440217391, W=0.6847826087, X=0.4347826087, Y=0.6005434783, Z=0.4782608696, AA=0.5434782609, AB=0.8532608696, AC=0.722826087, AD=0.6440217391, AE=0.4565217391, AF=1.138586957
[56] E="Ratio of state-level rates of wasting to the national rate of wasting" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R48/R15   <- as written in R56  fmt #,##0.00
        values: R=0.6176470588, S=0.6176470588, T=0.3382352941, U=1.176470588, V=0.2941176471, W=0.6617647059, X=0.4852941176, Y=0.4852941176, Z=1.014705882, AA=0.5735294118, AB=0.8235294118, AC=0.8382352941, AD=0.6617647059, AE=0.9411764706, AF=0.7794117647
[57] E="Ratio of state-level anemia rates to the national anemia rate" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R49/R16   <- as written in R57  fmt #,##0.00
        values: R=0.824742268, S=1.100147275, T=1.107511046, U=0.913107511, V=1.027982327, W=1.167893962, X=0.970544919, Y=1.058910162, Z=0.8718703976, AA=0.9366715758, AB=1, AC=0.8762886598, AD=0.8483063328, AE=1.162002946, AF=1.044182622
[58] E="Ratio of state-level poverty rates to the national poverty rate" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R52/R23   <- as written in R58  fmt #,##0.00
        values: R=1.880768271, S=0.6684958843, T=0.3691693689, U=0.8206535296, V=0.1496632577, W=1.990521327, X=0.2993265153, Y=0.6984285358, Z=0.7208780244, AA=0.7109004739, AB=1.429284111, AC=0.2319780494, AD=0.2120229484, AE=0.5961586431, AF=2.18757795
[59] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency"
    F:AJ  =Inputs!F78   <- as written in F59
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[60] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency"
    F:AJ  =Inputs!F79   <- as written in F60
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[61] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency"
    F:AJ  =Inputs!F80   <- as written in F61
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[62] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency"
    F:AJ  =Inputs!F81   <- as written in F62
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[63] E="Overall adjustment for variation in vitaman A deficiency prevalence across states" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =SUMPRODUCT(R55:R58,R59:R62)-1   <- as written in R63  fmt 0%
        values: R=0.1004904865, S=-0.2702752715, T=-0.4511623772, U=-0.131137745, V=-0.4710537573, W=0.1262406508, X=-0.4525129598, Y=-0.2892059266, Z=-0.2285712065, AA=-0.3088550694, AB=0.02651859802, AC=-0.3326679774, AD=-0.4084710684, AE=-0.2110350504, AF=0.2874398231
[65] C="Estimated state-level vitamin A deficiency prevalence"
[66] E="Final estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R44*(1+R63)   <- as written in R66  fmt 0%
        values: R=0.2336577134, S=0.1549361976, T=0.1165299887, U=0.1844780762, V=0.1123066225, W=0.2391250251, X=0.1162432311, Y=0.1509168139, Z=0.1637908643, AA=0.1467448798, AB=0.2179518963, AC=0.1416888891, AD=0.1255942684, AE=0.1675141661, AF=0.2733510639
[68] A="Vitamin A deficiency prevalence for countries other than Nigeria"
[70] C="Vitamin A deficiency prevalence based on the latest in-country surveys"
[71] E="Vitamin A deficiency prevalence found in most recent survey of people under age 5"
    F:AJ  =Inputs!F84   <- as written in F71
        values: F=%, G=input, H=-, I=0.245, J=0.35, K=0.24, L=0.61, M=-, N=0.09, O=0.42, P=0.771, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=0.28, AI=-, AJ=-
[72] E="Year of most recent vitamin A deficiency survey of people under age 5"
    F:AJ  =Inputs!F85   <- as written in F72
        values: F=year, G=input, H=-, I=2010, J=2009, K=2007, L=1999, M=-, N=2011, O=2000, P=1997, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=2008, AI=-, AJ=-
[73] E="Expected year of the grantee's VAS campaign"
    F:AJ  =Inputs!F67   <- as written in F73
        values: F=year, G=input, H=-, I=2022, J=2022, K=2022, L=2022, M=-, N=2022, O=2022, P=2022, Q=-, R=2022, S=2022, T=2022, U=2022, V=2022, W=2022, X=2022, Y=2022, Z=2022, AA=2022, AB=2022, AC=2022, AD=2022, AE=2022, AF=2022, AG=2022, AH=2022, AI=2022, AJ=2022
[74] E="Years between the most recent vitamin A deficiency survey and the grantee's VAS campaign" | F="year" | G="calc" | H="-"
    I:AJ  =IFERROR(I73-I72,"-")   <- as written in I74
        values: I=12, J=13, K=15, L=23, M=-, N=11, O=22, P=25, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=14, AI=-, AJ=-
[75] E="Expected change in vitamin A deficiency per year" [note] | F="ppt" | G="feed" | I:AJ="-"
    H  =R38   <- as written in H75  fmt 0.00%
        values: H=-0.01334601619
[76] E="Estimated change in baseline vitamin A deficiency since the most recent survey" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(I74*$H75,"-")   <- as written in I76  fmt 0%
        values: I=-0.1601521943, J=-0.1734982105, K=-0.2001902429, L=-0.3069583725, M=-, N=-0.1468061781, O=-0.2936123563, P=-0.3336504048, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-0.1868442267, AI=-, AJ=-
[77] E="Estimated vitamin A deficiency prevalence at the time of the grantee's VAS campaign" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(I71*(1+I76),"-")   <- as written in I77  fmt 0%
        values: I=0.2057627124, J=0.2892756263, K=0.1919543417, L=0.4227553928, M=-, N=0.07678744397, O=0.2966828104, P=0.5137555379, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=0.2276836165, AI=-, AJ=-
[79] C="Vitamin A deficiency prevalence based on estimates from GBD 2017"
[80] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2017"
    F:AJ  =Inputs!F86   <- as written in F80
        values: F=%, G=input, H=-, I=0.3068667, J=0.3083889, K=0.3005, L=0.328, M=0.2774778, N=0.3636778, O=0.2654, P=0.3055222, Q=0.3227778, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924
[82] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[83] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys"
    F:AJ  =Inputs!F89   <- as written in F83
        values: F=%, G=input, H=-, I=0.25, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.5, P=0.25, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0.25, AI=0, AJ=0
[84] E="Weight assigned to vitamin A deficiency rates from GBD 2017"
    F:AJ  =Inputs!F90   <- as written in F84
        values: F=%, G=input, H=-, I=0.75, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.5, P=0.75, Q=1, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=1, AH=0.75, AI=1, AJ=1
[86] C="Estimated vitamin A deficiency prevalence"
[87] E="Estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(SUMPRODUCT({I77,I80},{I83,I84}),"-")   <- as written in I87  fmt 0%
        values: I=0.2815907031, J=0.2988322632, K=0.2462271709, L=0.3753776964, M=0.2774778, N=0.220232622, O=0.2810414052, P=0.3575805345, Q=0.3227778, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0.2644151, AH=0.2765556291, AI=0.2635964, AJ=0.2343924
[89] A="External validity adjustment implied by vitamin A deficiency prevalence"
[91] C="Final vitamin A deficiency prevalence estimate"
[92] E="Vitamin A deficiency prevalence among people under age 5" | F="%" | G="feed"
    H  =IF(H87<>"-",H87,H66)   <- as written in H92  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AJ  =IF(I66<>"-",I66,I87)   <- as written in I92  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2815907031, J=0.2988322632, K=0.2462271709, L=0.3753776964, M=0.2774778, N=0.220232622, O=0.2810414052, P=0.3575805345, Q=0.3227778, R=0.2336577134, S=0.1549361976, T=0.1165299887, U=0.1844780762, V=0.1123066225, W=0.2391250251, X=0.1162432311, Y=0.1509168139, Z=0.1637908643, AA=0.1467448798, AB=0.2179518963, AC=0.1416888891, AD=0.1255942684, AE=0.1675141661, AF=0.2733510639, AG=0.2644151, AH=0.2765556291, AI=0.2635964, AJ=0.2343924
[94] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[95] E="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
    F:AJ  =Inputs!F93   <- as written in F95
        values: F=%, G=input, H=0.5891852, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[96] E="External validity adjustment based on vitamin A deficiency prevalence" | F="%" | G="calc" | H="-"
    I:AJ  =(I92/$H95)-1   <- as written in I96  fmt 0%
        values: I=-0.5220675891, J=-0.4928041927, K=-0.5820886695, L=-0.3628867521, M=-0.5290482517, N=-0.6262081566, O=-0.52299989, P=-0.3930931489, Q=-0.4521624101, R=-0.6034222967, S=-0.7370331135, T=-0.8022184048, U=-0.6868928884, V=-0.809386552, W=-0.5941428516, X=-0.8027051068, Y=-0.7438550495, Z=-0.722004449, AA=-0.750935903, AB=-0.6300791392, AC=-0.7595172297, AD=-0.7868339727, AE=-0.7156850409, AF=-0.5360523926, AG=-0.5512190394, AH=-0.5306134147, AI=-0.5526085856, AJ=-0.6021753432
[98] A="Proportion of mortalities that are susceptible to prevention through VAS"
[100] C="Total mortalities among the VAS-eligible population"
[101] E="Total mortalities per year among 6-59-month-olds" | G="supp"
    F,H:AJ  ='Counterfactual mortality'!F16   <- as written in F101
        values: F=#, H=-, I=55675.08561, J=32099.53363, K=27922.71235, L=77051.37004, M=24418.11168, N=19571.67883, O=20147.32874, P=56546.9829, Q=73558.75196, R=7100.560343, S=1427.143455, T=2803.469832, U=11950.05806, V=3385.821759, W=3565.593546, X=2132.709734, Y=1107.794252, Z=3961.586308, AA=1438.580512, AB=5929.299402, AC=7872.921309, AD=1569.419843, AE=2966.728892, AF=17156.61137, AG=25713.81574, AH=45653.18917, AI=7129.721192, AJ=37603.28873
[103] C="Proportion of post-neo-natal mortalities that are among 1-5-month-olds"
[104] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" | G="supp"
    F,H:AJ  ='Counterfactual mortality'!F14   <- as written in F104
        values: F=%, H=0.53, I=, J=, K=, L=, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[106] C="Measles mortalities per year among people under five"
[107] E="Measles mortalities per year among people under age 5"
    F:AJ  =Inputs!F96   <- as written in F107
        values: F=#, G=input, H=-, I=2083.452176, J=1942.618027, K=188.8174766, L=3123.420902, M=995.7713051, N=369.2190891, O=1935.712929, P=2443.818724, Q=9653.753707, R=73.24455414, S=5.309874607, T=17.85969748, U=125.4070902, V=18.72352073, W=25.16038522, X=11.55855753, Y=4.157590193, Z=15.49645298, AA=12.10947664, AB=50.87708862, AC=55.7358234, AD=6.787061154, AE=9.668580475, AF=168.8162065, AG=931.9152524, AH=2382.051646, AI=48.89229568, AJ=3759.250822
[108] E="Early neonatal measles mortalities per year (babies under 7 days old)"
    F:AJ  =Inputs!F97   <- as written in F108
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=213.1905408, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[109] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)"
    F:AJ  =Inputs!F98   <- as written in F109
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=43.47452123, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[110] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)"
    F:AJ  =Inputs!F99   <- as written in F110
        values: F=#, G=input, H=-, I=615.9703476, J=528.3430129, K=51.67506087, L=940.0679784, M=252.3160467, N=111.3914527, O=606.3633556, P=674.5752946, Q=2535.959019, R=13.73704183, S=1.406138079, T=4.423358327, U=27.96352296, V=3.76375812, W=5.388017886, X=2.585096967, Y=0.8928297742, Z=4.272886535, AA=2.477968916, AB=10.62345897, AC=13.68694176, AD=1.659767365, AE=2.107528809, AF=32.08340466, AG=258.3427183, AH=624.7785238, AI=12.52153691, AJ=1053.356701
[111] E="Estimated measles mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I110*$H$104   <- as written in I111  fmt #,##0
        values: I=326.4642842, J=280.0217968, K=27.38778226, L=498.2360286, M=133.7275048, N=59.03746993, O=321.3725785, P=357.5249061, Q=1344.05828, R=7.28063217, S=0.7452531819, T=2.344379913, U=14.82066717, V=1.994791804, W=2.85564948, X=1.370101393, Y=0.4731997803, Z=2.264629864, AA=1.313323525, AB=5.630433254, AC=7.254079133, AD=0.8796767035, AE=1.116990269, AF=17.00420447, AG=136.9216407, AH=331.1326176, AI=6.636414562, AJ=558.2790515
[112] E="Measles mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I107-SUM(I108:I109,I111)   <- as written in I112  fmt #,##0
        values: I=1756.987892, J=1662.59623, K=161.4296943, L=2368.519811, M=862.0438003, N=310.1816192, O=1614.340351, P=2086.293818, Q=8309.695427, R=65.96392197, S=4.564621425, T=15.51531757, U=110.586423, V=16.72872893, W=22.30473574, X=10.18845614, Y=3.684390413, Z=13.23182312, AA=10.79615311, AB=45.24665537, AC=48.48174427, AD=5.907384451, AE=8.551590206, AF=151.812002, AG=794.9936117, AH=2050.919028, AI=42.25588112, AJ=3200.97177
[114] C="Diarrheal disease mortalities per year among people under five"
[115] E="Diarrheal disease mortalities per year among people under age 5"
    F:AJ  =Inputs!F102   <- as written in F115
        values: F=#, G=input, H=-, I=9151.731106, J=13471.72799, K=3977.855075, L=18979.54673, M=2792.805045, N=7847.490696, O=10970.43312, P=6474.097551, Q=22975.32483, R=1792.518985, S=235.8614688, T=527.3843021, U=2598.681099, V=932.7184668, W=863.7292974, X=531.9093041, Y=261.3046733, Z=684.6036095, AA=358.9317813, AB=1488.494934, AC=1961.576696, AD=331.6713724, AE=698.5771604, AF=4971.836451, AG=7087.81383, AH=25058.80896, AI=4191.828969, AJ=4492.678036
[116] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)"
    F:AJ  =Inputs!F103   <- as written in F116
        values: F=#, G=input, H=-, I=138.9292767, J=290.1973452, K=108.5208194, L=725.0958856, M=61.52402053, N=637.9846233, O=315.1634272, P=196.5409199, Q=284.0441729, R=27.40055133, S=11.54580852, T=24.09495771, U=56.43793913, V=22.96305318, W=19.58391461, X=17.45744143, Y=8.35399898, Z=38.53956214, AA=11.53787961, AB=32.05425906, AC=58.34086374, AD=17.17300355, AE=20.83510073, AF=70.61424279, AG=127.5268529, AH=584.7971654, AI=141.5992773, AJ=149.9941463
[117] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)"
    F:AJ  =Inputs!F104   <- as written in F117
        values: F=#, G=input, H=-, I=420.1399361, J=626.5421438, K=245.0759705, L=1156.690402, M=145.2444333, N=865.1332422, O=772.3839288, P=337.493752, Q=846.965731, R=66.87657355, S=14.23559134, T=32.27285513, U=116.4531636, V=43.09390723, W=38.95461712, X=26.97215714, Y=12.47435059, Z=45.10719646, AA=17.78068877, AB=67.02773261, AC=98.09492995, AD=20.56695412, AE=33.96682009, AF=182.2070996, AG=245.947013, AH=1175.762003, AI=203.8362527, AJ=257.4193881
[118] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)"
    F:AJ  =Inputs!F105   <- as written in F118
        values: F=#, G=input, H=-, I=4166.392215, J=6046.204418, K=1429.618315, L=10035.0135, M=1141.932824, N=3915.73998, O=5187.831972, P=2834.217454, Q=8339.273184, R=864.7450087, S=139.4161985, T=315.2501924, U=1457.282354, V=491.3626913, W=459.6910012, X=295.2342368, Y=136.2337778, Z=426.6946491, AA=190.850842, AB=796.09716, AC=1165.234307, AD=189.1959992, AE=381.2421014, AF=2509.647553, AG=3774.418903, AH=10890.02466, AI=1665.837634, AJ=2144.982486
[119] E="Estimated diarrheal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I118*$H$104   <- as written in I119  fmt #,##0
        values: I=2208.187874, J=3204.488342, K=757.697707, L=5318.557155, M=605.2243967, N=2075.342189, O=2749.550945, P=1502.135251, Q=4419.814788, R=458.3148546, S=73.89058521, T=167.082602, U=772.3596476, V=260.4222264, W=243.6362306, X=156.4741455, Y=72.20390223, Z=226.148164, AA=101.1509463, AB=421.9314948, AC=617.5741827, AD=100.2738796, AE=202.0583137, AF=1330.113203, AG=2000.442019, AH=5771.71307, AI=882.893946, AJ=1136.840718
[120] E="Diarrheal disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I115-SUM(I116:I117,I119)   <- as written in I120  fmt #,##0
        values: I=6384.474019, J=9350.500159, K=2866.560578, L=11779.20329, M=1980.812194, N=4269.030641, O=7133.334819, P=4437.927628, Q=17424.50014, R=1239.927006, S=136.1894837, T=303.9338873, U=1653.430349, V=606.23928, W=561.554535, X=331.00556, Y=168.2724215, Z=374.8086869, AA=228.4622667, AB=967.4814475, AC=1187.56672, AD=193.6575352, AE=441.7169258, AF=3388.901906, AG=4713.897946, AH=17526.53672, AI=2963.499493, AJ=2948.423784
[122] C="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[123] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under age 5"
    F:AJ  =Inputs!F108   <- as written in F123
        values: F=#, G=input, H=-, I=78851.1003, J=55800.17046, K=57297.85472, L=146985.756, M=38803.1646, N=47856.04109, O=42879.61451, P=94761.37082, Q=106319.1525, R=12131.5791, S=3191.557343, T=7142.110275, U=23702.07949, V=6913.635617, W=6993.988801, X=4812.805935, Y=2368.286167, Z=10489.90213, AA=3246.562606, AB=11638.50733, AC=18287.14449, AD=4113.554881, AE=6066.608993, AF=29686.59996, AG=49719.73799, AH=76345.82075, AI=13360.25023, AJ=79959.29327
[124] E="Early neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)"
    F:AJ  =Inputs!F109   <- as written in F124
        values: F=#, G=input, H=-, I=17929.3449, J=15658.22488, K=23250.27761, L=47864.25272, M=10088.26102, N=18877.20305, O=14513.51656, P=29206.62819, Q=21199.59032, R=3535.385867, S=1223.261877, T=3189.001908, U=8320.314551, V=2568.288103, W=2433.354076, X=1971.471576, Y=897.8366006, Z=4660.979503, AA=1368.3101, AB=4091.97616, AC=7540.901279, AD=1899.627952, AE=2126.167861, AF=8648.943249, AG=18925.60143, AH=18123.89347, AI=4718.378935, AJ=31086.85527
[125] E="Late neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)"
    F:AJ  =Inputs!F110   <- as written in F125
        values: F=#, G=input, H=-, I=5905.479894, J=4182.320652, K=4753.388392, L=9506.047935, M=3198.653959, N=4696.948493, O=3458.453559, P=6125.073722, Q=6872.931093, R=848.9223243, S=207.8687477, T=509.2620502, U=1672.997698, V=492.2771106, W=508.7455817, X=340.4576432, Y=166.8130442, Z=773.7757722, AA=226.9085233, AB=840.6320517, AC=1358.278824, AD=297.0060283, AE=414.2474273, AF=2181.283881, AG=2795.793939, AH=5382.394896, AI=736.6961144, AJ=6358.738547
[126] E="Post-neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)"
    F:AJ  =Inputs!F111   <- as written in F126
        values: F=#, G=input, H=-, I=24032.13734, J=16398.31882, K=10424.87457, L=44514.11916, M=10131.7027, N=13397.36514, O=13528.25622, P=23752.01117, Q=26673.13569, R=3201.40251, S=811.9118308, T=1731.97017, U=6376.165976, V=1799.650355, W=1849.39778, X=1202.263105, Y=599.6632835, Z=2617.713561, AA=767.0200692, AB=3116.060354, AC=4685.581409, AD=939.8690807, AE=1620.889213, AF=8194.253746, AG=14268.30019, AH=24356.01256, AI=3250.455847, AJ=21122.08707
[127] E="Estimated communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I126*$H$104   <- as written in I127  fmt #,##0
        values: I=12737.03279, J=8691.108975, K=5525.183522, L=23592.48315, M=5369.802431, N=7100.603524, O=7169.975797, P=12588.56592, Q=14136.76192, R=1696.74333, S=430.3132703, T=917.9441901, U=3379.367967, V=953.8146882, W=980.1808234, X=637.1994457, Y=317.8215403, Z=1387.388187, AA=406.5206367, AB=1651.511988, AC=2483.358147, AD=498.1306128, AE=859.0712829, AF=4342.954485, AG=7562.199101, AH=12908.68666, AI=1722.741599, AJ=11194.70615
[128] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I123-SUM(I124:I125,I127)   <- as written in I128  fmt #,##0
        values: I=42279.24272, J=27268.51595, K=23769.0052, L=66022.97219, M=20146.44719, N=17181.28602, O=17737.66859, P=46841.10299, Q=64109.86917, R=6050.527578, S=1330.113448, T=2525.902127, U=10329.39927, V=2899.255715, W=3071.70832, X=1863.67727, Y=985.8149819, Z=3667.758667, AA=1244.823346, AB=5054.387131, AC=6904.60624, AD=1418.790288, AE=2667.122422, AF=14513.41834, AG=20436.14352, AH=39930.84573, AI=6182.433582, AJ=31318.99331
[130] C="Maternal and neonatal disease mortalities per year among people under five"
[131] E="Maternal and neonatal disease mortalities per year among people under age 5"
    F:AJ  =Inputs!F114   <- as written in F131
        values: F=#, G=input, H=-, I=19280.88532, J=15687.77267, K=23029.54205, L=42976.46898, M=10932.30342, N=18316.72304, O=12503.65652, P=32005.72789, Q=22545.62864, R=3362.015582, S=1038.480657, T=2861.377272, U=7866.124946, V=2316.256909, W=2261.482853, X=1748.086437, Y=800.3554528, Z=4131.503659, AA=1209.444206, AB=3849.674858, AC=6997.868826, AD=1641.275026, AE=1884.805775, AF=8412.074946, AG=18188.84425, AH=17347.00226, AI=4517.930813, AJ=30954.60232
[132] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)"
    F:AJ  =Inputs!F115   <- as written in F132
        values: F=#, G=input, H=-, I=15502.6788, J=13371.45288, K=20270.83575, L=39188.56776, M=8793.836189, N=15618.10382, O=10818.30135, P=26429.7996, Q=18489.44217, R=2948.295794, S=975.2040703, T=2662.141716, U=7017.417331, V=2098.355926, W=2033.510476, X=1609.344906, Y=738.4436004, Z=3883.983124, AA=1116.024653, AB=3435.724413, AC=6392.322875, AD=1541.522823, AE=1729.804881, AF=7301.674866, AG=16249.79464, AH=14735.82198, AI=4133.021645, AJ=26328.24175
[133] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)"
    F:AJ  =Inputs!F116   <- as written in F133
        values: F=#, G=input, H=-, I=2871.548327, J=1993.632276, K=2448.882897, L=2774.750799, M=1682.633262, N=2147.990078, O=1190.442477, P=3900.950649, Q=3507.607149, R=382.1643007, S=59.37587154, T=185.4924038, U=782.5246299, V=201.4449966, W=211.9590836, X=128.6627436, Y=57.53671422, Z=231.9343086, AA=86.7536971, AB=383.3115867, AC=566.2539728, AD=92.99284229, AE=144.3570176, AF=1030.86687, AG=1368.346182, AH=2253.178095, AI=318.3604065, AJ=3460.287761
[134] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)"
    F:AJ  =Inputs!F117   <- as written in F134
        values: F=#, G=input, H=-, I=795.514825, J=274.2068971, K=241.1186002, L=914.4215202, M=382.6165192, N=503.5382165, O=438.4947609, P=1466.084547, Q=421.2773139, R=23.93739897, S=3.470194986, T=12.40965662, U=56.5762361, V=13.55421143, W=13.08172858, X=8.62938334, Y=3.668498765, Z=14.27049462, AA=5.609303214, AB=25.34467223, AC=34.276653, AD=6.023461456, AE=8.99197252, AF=60.96617863, AG=517.050853, AH=297.4094461, AI=54.21432658, AJ=1067.196919
[135] E="Estimated maternal and neonatal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I134*$H$104   <- as written in I135  fmt #,##0
        values: I=421.6228573, J=145.3296555, K=127.7928581, L=484.6434057, M=202.7867552, N=266.8752547, O=232.4022233, P=777.0248099, Q=223.2769764, R=12.68682145, S=1.839203343, T=6.577118009, U=29.98540513, V=7.183732058, W=6.933316147, X=4.57357317, Y=1.944304345, Z=7.563362149, AA=2.972930703, AB=13.43267628, AC=18.16662609, AD=3.192434572, AE=4.765745436, AF=32.31207467, AG=274.0369521, AH=157.6270064, AI=28.73359309, AJ=565.6143671
[136] E="Maternal and neonatal mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I131-SUM(I132:I133,I135)   <- as written in I136  fmt #,##0
        values: I=485.0353358, J=177.3578585, K=182.0305449, L=528.5070153, M=253.0472138, N=283.7538873, O=262.5104697, P=897.9528311, Q=325.3023446, R=18.86866585, S=2.061511817, T=7.166034191, U=36.19757997, V=9.272254342, W=9.079977253, X=5.50521423, Y=2.430833835, Z=8.022864251, AA=3.692925197, AB=17.20618202, AC=21.12535211, AD=3.566926138, AE=5.878130964, AF=47.22113533, AG=296.6664759, AH=200.3751786, AI=37.81516841, AJ=600.4584419
[138] C="Nutritional deficiency mortalities per year among people under five"
[139] E="Nutritional deficiency mortalities per year among people under age 5"
    F:AJ  =Inputs!F120   <- as written in F139
        values: F=#, G=input, H=-, I=3240.766172, J=511.8589187, K=405.2707627, L=3209.696883, M=1366.196343, N=2228.863407, O=2713.235172, P=12360.99778, Q=2170.903038, R=93.41445483, S=7.981324951, T=22.19935276, U=137.2677538, V=42.083102, W=41.36376613, X=22.16163252, Y=10.94014326, Z=26.03646214, AA=14.90612651, AB=76.47365451, AC=81.16861838, AD=12.07559408, AE=27.24434138, AF=217.9004706, AG=1856.458748, AH=1797.586184, AI=94.18087009, AJ=2544.791322
[140] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)"
    F:AJ  =Inputs!F121   <- as written in F140
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0, AI=0, AJ=0
[141] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)"
    F:AJ  =Inputs!F122   <- as written in F141
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0, AI=0, AJ=0
[142] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)"
    F:AJ  =Inputs!F123   <- as written in F142
        values: F=#, G=input, H=-, I=1314.619861, J=227.6493195, K=142.2047, L=1750.771129, M=474.3186015, N=1018.345263, O=1197.536301, P=3615.922396, Q=666.9676364, R=45.85553736, S=5.57284467, T=15.29420849, U=83.94278256, V=23.99536706, W=23.76993056, X=13.79276453, Y=6.504526225, Z=18.98935739, AA=8.749991978, AB=44.7369121, AC=52.91201047, AD=8.016956106, AE=16.93959217, AF=108.4879973, AG=905.6977597, AH=756.7462721, AI=35.94181968, AJ=1087.170306
[143] E="Estimated nutritional deficiency mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I142*$H$104   <- as written in I143  fmt #,##0
        values: I=696.7485263, J=120.6541393, K=75.368491, L=927.9086984, M=251.3888588, N=539.7229894, O=634.6942395, P=1916.43887, Q=353.4928473, R=24.3034348, S=2.953607675, T=8.1059305, U=44.48967476, V=12.71754454, W=12.5980632, X=7.310165201, Y=3.447398899, Z=10.06435942, AA=4.637495748, AB=23.71056341, AC=28.04336555, AD=4.248986736, AE=8.97798385, AF=57.49863857, AG=480.0198126, AH=401.0755242, AI=19.04916443, AJ=576.2002622
[144] E="Nutritional deficiency mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I139-SUM(I140:I141,I143)   <- as written in I144  fmt #,##0
        values: I=2544.017646, J=391.2047794, K=329.9022717, L=2281.788185, M=1114.807484, N=1689.140418, O=2078.540932, P=10444.55891, Q=1817.410191, R=69.11102003, S=5.027717276, T=14.09342226, U=92.77807904, V=29.36555746, W=28.76570293, X=14.85146732, Y=7.492744361, Z=15.97210272, AA=10.26863076, AB=52.7630911, AC=53.12525283, AD=7.826607344, AE=18.26635753, AF=160.401832, AG=1376.438935, AH=1396.51066, AI=75.13170566, AJ=1968.59106
[146] C="Infectious disease mortalities per year among people under five"
[147] E="Infectious disease mortalities per year among people under age 5" | F="#" | G="calc" | H="-"
    I:AJ  =I123-SUM(I131,I139)   <- as written in I147  fmt #,##0
        values: I=56329.44881, J=39600.53887, K=33863.04191, L=100799.5901, M=26504.66484, N=27310.45464, O=27662.72282, P=50394.64515, Q=81602.62082, R=8676.149063, S=2145.095361, T=4258.53365, U=15698.68679, V=4555.295606, W=4691.142182, X=3042.557865, Y=1556.990571, Z=6332.362009, AA=2022.212273, AB=7712.358817, AC=11208.10705, AD=2460.204261, AE=4154.558877, AF=21056.62454, AG=29674.43499, AH=57201.23231, AI=8748.138547, AJ=46459.89963
[148] E="Early neonatal infectious disease mortalities per year (babies under 7 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I124-SUM(I132,I140)   <- as written in I148  fmt #,##0
        values: I=2426.6661, J=2286.772, K=2979.44186, L=8675.68496, M=1294.424831, N=3259.09923, O=3695.21521, P=2776.82859, Q=2710.14815, R=587.090073, S=248.0578067, T=526.860192, U=1302.89722, V=469.932177, W=399.8436, X=362.12667, Y=159.3930002, Z=776.996379, AA=252.285447, AB=656.251747, AC=1148.578404, AD=358.105129, AE=396.36298, AF=1347.268383, AG=2675.80679, AH=3388.07149, AI=585.35729, AJ=4758.61352
[149] E="Late neonatal infectious disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I125-SUM(I133,I141)   <- as written in I149  fmt #,##0
        values: I=3033.931567, J=2188.688376, K=2304.505495, L=6731.297136, M=1516.020697, N=2548.958415, O=2268.011082, P=2224.123073, Q=3365.323944, R=466.7580236, S=148.4928762, T=323.7696464, U=890.4730681, V=290.832114, W=296.7864981, X=211.7948996, Y=109.27633, Z=541.8414636, AA=140.1548262, AB=457.320465, AC=792.0248512, AD=204.013186, AE=269.8904097, AF=1150.417011, AG=1427.447757, AH=3129.216801, AI=418.3357079, AJ=2898.450786
[150] E="Post-neonatal infectious disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I126-SUM(I134,I142)   <- as written in I150  fmt #,##0
        values: I=21922.00265, J=15896.4626, K=10041.55127, L=41848.92651, M=9274.767579, N=11875.48166, O=11892.22516, P=18670.00423, Q=25584.89074, R=3131.609574, S=802.8687911, T=1704.266305, U=6235.646957, V=1762.100777, W=1812.546121, X=1179.840957, Y=589.4902585, Z=2584.453709, AA=752.660774, AB=3045.97877, AC=4598.392746, AD=925.8286631, AE=1594.957648, AF=8024.79957, AG=12845.55158, AH=23301.85684, AI=3160.299701, AJ=18967.71985
[151] E="Estimated infectious disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I150*$H$104   <- as written in I151  fmt #,##0
        values: I=11618.66141, J=8425.12518, K=5322.022173, L=22179.93105, M=4915.626817, N=6294.00528, O=6302.879334, P=9895.10224, Q=13559.99209, R=1659.753074, S=425.5204593, T=903.2611416, U=3304.892887, V=933.9134116, W=960.6494441, X=625.3157073, Y=312.429837, Z=1369.760466, AA=398.9102102, AB=1614.368748, AC=2437.148155, AD=490.6891915, AE=845.3275536, AF=4253.143772, AG=6808.142336, AH=12349.98413, AI=1674.958841, AJ=10052.89152
[152] E="Infectious disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I147-SUM(I148:I149,I151)   <- as written in I152  fmt #,##0
        values: I=39250.18973, J=26699.95332, K=23257.07238, L=63212.67699, M=18778.59249, N=15208.39172, O=15396.61719, P=35498.59125, Q=61967.15664, R=5962.547893, S=1323.024219, T=2504.64267, U=10200.42361, V=2860.617903, W=3033.86264, X=1843.320589, Y=975.8914037, Z=3643.7637, AA=1230.86179, AB=4984.417858, AC=6830.355635, AD=1407.396754, AE=2642.977933, AF=14305.79538, AG=18763.03811, AH=38333.95989, AI=6069.486708, AJ=28749.9438
[154] C="Proportion of mortalities that are susceptible to prevention through VAS under different assumptions"
[155] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AJ  =SUM(I112,I120)/I101   <- as written in I155  fmt 0%
        values: I=0.1462316909, J=0.3430920996, K=0.1084418388, L=0.1836141666, M=0.1164240721, N=0.2339713573, O=0.4341853594, P=0.1153770035, Q=0.349845462, R=0.1839137849, S=0.09862645879, T=0.1139477947, U=0.1476157491, V=0.1839931495, W=0.1637481287, X=0.1599814596, Y=0.1552245027, Z=0.09795079038, AA=0.1663156269, AB=0.170800635, AC=0.1569999769, AD=0.1271584022, AE=0.1517727209, AF=0.206376063, AG=0.2142385873, AH=0.4288299702, AI=0.4215810539, AJ=0.1635334504
[156] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease" | F="%" | G="calc" | H="-"
    I:AJ  =I152/I101   <- as written in I156  fmt 0%
        values: I=0.7049866077, J=0.8317863313, K=0.8329087836, L=0.8203965349, M=0.7690435991, N=0.7770611736, O=0.764201418, P=0.6277716233, Q=0.8424171834, R=0.8397292051, S=0.9270436088, T=0.893408105, U=0.8535877871, V=0.8448814223, W=0.8508716995, X=0.8643091742, Y=0.8809319976, Z=0.919773903, AA=0.8556085529, AB=0.8406419577, AC=0.8675757533, AD=0.8967624316, AE=0.8908727523, AF=0.8338357192, AG=0.7296870406, AH=0.8396775907, AI=0.8512936964, AJ=0.7645592919
[158] A="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[160] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017"
[161] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from Imdad et al. 2017"
    F:AJ  =Inputs!F126   <- as written in F161
        values: F=%, G=input, H=0.3367407, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[162] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease for the populations studied by trials from Imdad et al. 2017"
    F:AJ  =Inputs!F127   <- as written in F162
        values: F=%, G=input, H=0.7512944, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[164] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[165] E="External validity adjustment based on the proportion of mortalities attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AJ  =(I155/$H161)-1   <- as written in I165  fmt 0%
        values: I=-0.5657439361, J=0.01886139574, K=-0.6779663437, L=-0.4547312913, M=-0.6542619526, N=-0.305188362, O=0.2893759483, P=-0.6573713735, Q=0.03891647801, R=-0.4538415318, S=-0.7071145282, T=-0.661615615, U=-0.5616337762, V=-0.4536058473, W=-0.5137263518, X=-0.5249120179, Y=-0.5390384866, Z=-0.7091210229, AA=-0.506101796, AB=-0.4927829188, AC=-0.5337659602, AD=-0.6223848136, AE=-0.5492890498, AF=-0.3871365625, AG=-0.3637876643, AH=0.2734723489, AI=0.2519456482, AJ=-0.5143638697
[166] E="External validity adjustment based on the proportion of mortalities attributed to any infectious disease" | F="%" | G="calc" | H="-"
    I:AJ  =(I156/$H162)-1   <- as written in I166  fmt 0%
        values: I=-0.06163734525, J=0.1071376698, K=0.1086316943, L=0.09197743909, M=0.0236248255, N=0.03429650696, O=0.01717970751, P=-0.1644132802, Q=0.1212877181, R=0.1177099218, S=0.2339285489, T=0.1891584777, U=0.1361561954, V=0.1245677092, W=0.1325409846, X=0.1504267491, Y=0.1725523279, Z=0.2242523078, AA=0.1388459076, AB=0.1189248286, AC=0.1547746839, AD=0.1936232077, AE=0.1857838316, AF=0.1098654791, AG=-0.02876017629, AH=0.1176412212, AI=0.1331026778, AJ=0.01765605049
[167] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease"
    F:AJ  =Inputs!F130   <- as written in F167
        values: F=%, G=input, H=0.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[168] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease"
    F:AJ  =Inputs!F131   <- as written in F168
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[169] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | F="%" | G="calc" | H="-"
    I:AJ  =SUMPRODUCT(I165:I166,$H167:$H168)   <- as written in I169  fmt 0%
        values: I=-0.4649226179, J=0.03651665055, K=-0.5206467361, L=-0.3453895452, M=-0.518684597, N=-0.2372913882, O=0.2349367001, P=-0.5587797548, Q=0.05539072602, R=-0.3395312411, S=-0.5189059128, T=-0.4914607964, U=-0.4220757819, V=-0.337971136, W=-0.3844728845, X=-0.3898442645, Y=-0.3967203237, Z=-0.5224463567, AA=-0.3771122553, AB=-0.3704413693, AC=-0.3960578314, AD=-0.4591832093, AE=-0.4022744735, AF=-0.2877361541, AG=-0.2967821667, AH=0.2423061234, AI=0.2281770541, AJ=-0.4079598857
[171] A="Final external validity adjustment"
[173] C="External validity adjustments attributed to different proxies"
[174] E="External validity adjustment based on vitamin A deficiency prevalence" | G="feed"
    F,H:AJ  =F96   <- as written in F174
        values: F=%, H=-, I=-0.5220675891, J=-0.4928041927, K=-0.5820886695, L=-0.3628867521, M=-0.5290482517, N=-0.6262081566, O=-0.52299989, P=-0.3930931489, Q=-0.4521624101, R=-0.6034222967, S=-0.7370331135, T=-0.8022184048, U=-0.6868928884, V=-0.809386552, W=-0.5941428516, X=-0.8027051068, Y=-0.7438550495, Z=-0.722004449, AA=-0.750935903, AB=-0.6300791392, AC=-0.7595172297, AD=-0.7868339727, AE=-0.7156850409, AF=-0.5360523926, AG=-0.5512190394, AH=-0.5306134147, AI=-0.5526085856, AJ=-0.6021753432
[175] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | G="feed"
    F,H:AJ  =F169   <- as written in F175
        values: F=%, H=-, I=-0.4649226179, J=0.03651665055, K=-0.5206467361, L=-0.3453895452, M=-0.518684597, N=-0.2372913882, O=0.2349367001, P=-0.5587797548, Q=0.05539072602, R=-0.3395312411, S=-0.5189059128, T=-0.4914607964, U=-0.4220757819, V=-0.337971136, W=-0.3844728845, X=-0.3898442645, Y=-0.3967203237, Z=-0.5224463567, AA=-0.3771122553, AB=-0.3704413693, AC=-0.3960578314, AD=-0.4591832093, AE=-0.4022744735, AF=-0.2877361541, AG=-0.2967821667, AH=0.2423061234, AI=0.2281770541, AJ=-0.4079598857
[177] C="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality"
[178] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality"
    F:AJ  =Inputs!F134   <- as written in F178
        values: F=%, G=input, H=-0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[179] E="External validity adjustment to account for the proportion of mortalities that are susceptible to prevention through VAS, adjusted for non-independence of proxies" | F="%" | G="calc" | H="-"
    I:AJ  =IF(I175<0,I175*(1+$H178),I175)   <- as written in I179  fmt 0%
        values: I=-0.3486919635, J=0.03651665055, K=-0.3904850521, L=-0.2590421589, M=-0.3890134478, N=-0.1779685412, O=0.2349367001, P=-0.4190848161, Q=0.05539072602, R=-0.2546484308, S=-0.3891794346, T=-0.3685955973, U=-0.3165568364, V=-0.253478352, W=-0.2883546634, X=-0.2923831984, Y=-0.2975402428, Z=-0.3918347676, AA=-0.2828341915, AB=-0.277831027, AC=-0.2970433735, AD=-0.344387407, AE=-0.3017058551, AF=-0.2158021156, AG=-0.222586625, AH=0.2423061234, AI=0.2281770541, AJ=-0.3059699143
[181] C="Final external validity adjustment"
[182] E="External validity adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =(1+I174)*(1+I179)-1   <- as written in I182  fmt 0%
        values: I=-0.6887187799, J=-0.4742831007, K=-0.7452767972, L=-0.5279259433, M=-0.712254815, N=-0.6927313457, O=-0.4109350582, P=-0.647438595, Q=-0.4218172882, R=-0.7044101865, S=-0.8393744177, T=-0.87511983, U=-0.7860090851, V=-0.8577029347, W=-0.711173653, X=-0.8603908187, Y=-0.8200684803, Z=-0.8309327711, AA=-0.8213797455, AB=-0.7328546319, AC=-0.8309510431, AD=-0.8602456681, AE=-0.8014645287, AF=-0.6361732678, AG=-0.6511116788, AH=-0.4168781709, AI=-0.4505241306, AJ=-0.7238977193
```
