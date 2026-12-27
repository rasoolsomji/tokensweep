# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Helen Keller International" | Y="Helen Keller International" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] F="unit" | G="type" | H="Overall" | R="Adamawa" | S="Akwa Ibom" | T="Anambra" | U="Benue" | V="Delta" | W="Ebonyi" | X="Edo" | Y="Ekiti" | Z="Imo" | AA="Kogi" | AB="Nasarawa" | AC="Ogun" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:AJ  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AJ  ='Main CEA'!I35   <- as written in I10  fmt "$"#,##0.00
        values: I=1.342811377, J=1.455595956, K=1.282417722, L=1.282417722, M=1.815199452, N=1.282417722, O=1.282417722, P=0.9867351615, Q=1.06786488, R=1.282417722, S=1.282417722, T=1.282417722, U=1.282417722, V=1.282417722, W=1.282417722, X=1.282417722, Y=1.282417722, Z=1.282417722, AA=1.282417722, AB=1.282417722, AC=1.282417722, AD=1.282417722, AE=1.282417722, AF=1.282417722, AG=2.136372, AH=2.136372, AI=1.5253, AJ=1.424248
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AJ  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=744706.2313, J=687003.8321, K=779777.1218, L=779777.1218, M=550903.648, N=779777.1218, O=779777.1218, P=1013443.16, Q=936448.0645, R=779777.1218, S=779777.1218, T=779777.1218, U=779777.1218, V=779777.1218, W=779777.1218, X=779777.1218, Y=779777.1218, Z=779777.1218, AA=779777.1218, AB=779777.1218, AC=779777.1218, AD=779777.1218, AE=779777.1218, AF=779777.1218, AG=468083.2739, AH=468083.2739, AI=655608.7327, AJ=702124.9108
[12] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input"
    H:AJ  ='Main CEA'!H41   <- as written in H12  fmt 0%
        values: H=-, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.44, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25
[13] E="Number of additional children receiving VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AJ  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=558529.6735, J=515252.8741, K=584832.8413, L=584832.8413, M=413177.736, N=584832.8413, O=436675.1882, P=760082.3699, Q=702336.0483, R=584832.8413, S=584832.8413, T=584832.8413, U=584832.8413, V=584832.8413, W=584832.8413, X=584832.8413, Y=584832.8413, Z=584832.8413, AA=584832.8413, AB=584832.8413, AC=584832.8413, AD=584832.8413, AE=584832.8413, AF=584832.8413, AG=351062.4554, AH=351062.4554, AI=491706.5495, AJ=526593.6831
[14] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I55   <- as written in I14  fmt 0.00%
        values: I=0.01543581269, J=0.007588106664, K=0.007795854829, L=0.006520100368, M=0.01278698548, N=0.003466406111, O=0.006879944324, P=0.01588123004, Q=0.01761109049, R=0.01411382925, S=0.00559969822, T=0.003966311828, U=0.008786834442, V=0.007377865941, W=0.009159672463, X=0.005616928291, Y=0.006577533704, Z=0.003893455107, AA=0.004793341674, AB=0.008795466362, AC=0.005790887862, AD=0.0035747515, AE=0.007691314662, AF=0.01541046111, AG=0.005588155257, AH=0.01587165981, AI=0.007467940526, AJ=0.005978099296
[15] E="Effect of VAS on under-five mortality" | F="%" | G="input"
    H  ='Main CEA'!H$56   <- as written in H15  (pattern 1 of 2 in this row)
        values: H=-
    I:AJ  ='Main CEA'!I52   <- as written in I15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.06418487839, J=0.1084006136, K=0.05252285309, L=0.09733968501, M=0.05933184692, N=0.06335750418, O=0.1214627135, P=0.07269667889, Q=0.1192188434, R=0.06094937633, S=0.0331203195, T=0.02574976582, U=0.04412402664, V=0.02934105639, W=0.05955477798, X=0.028786826, Y=0.0371011226, Z=0.03486095153, AA=0.03683074522, AB=0.05508425133, AC=0.03485718392, AD=0.02881675545, AE=0.04093717916, AF=0.07501954197, AG=0.07193930445, AH=0.1202372686, AI=0.1132996133, AJ=0.05693112903
[16] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AJ  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=669.9553111, AI=416.0401757, AJ=179.2208638
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AJ  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=1807.138866, J=2359.469728, K=4175.9587, L=2694.164007, M=3190.120214, N=7785.575937, O=2740.397617, P=1139.569018, Q=678.1470666, R=1987.715034, S=9219.53691, T=16742.02973, U=4410.224177, V=7898.811357, W=3134.524678, X=10574.88335, Y=7006.774081, Z=12597.77476, AA=9685.439982, AB=3529.245945, AC=8470.92418, AD=16598.82359, AE=5430.624251, AF=1479.034163, AG=7085.669895, AH=1492.636872, AI=2403.614022, AJ=5579.707512
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AJ  ='Main CEA'!H$69   <- as written in H20  fmt 0
        values: H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[21] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$94,((I16*$H20)/I7)/'Main CEA'!$H$94)   <- as written in I21  fmt #,##0.0
        values: I=19.73032239, J=15.11162954, K=8.538262706, L=13.23432142, M=11.17683035, N=4.579678205, O=13.01104344, P=31.28852387, Q=52.57772862, R=17.93789946, S=3.867377807, T=2.129695922, U=8.084721093, V=4.514025063, W=11.37506834, X=3.371709291, Y=5.08870873, Z=2.830296074, AA=3.681343594, AB=10.10284718, AC=4.209154949, AD=2.148069846, AE=6.565623174, AF=24.10724061, AG=5.032048199, AH=23.88754633, AI=14.83409237, AJ=6.390197399
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I88/'Main CEA'!I87   <- as written in I24  fmt 0%
        values: I=0.245176, J=0.245176, K=0.245176, L=0.245176, M=0.245176, N=0.245176, O=0.245176, P=0.245176, Q=0.245176, R=0.245176, S=0.245176, T=0.245176, U=0.245176, V=0.245176, W=0.245176, X=0.245176, Y=0.245176, Z=0.245176, AA=0.245176, AB=0.245176, AC=0.245176, AD=0.245176, AE=0.245176, AF=0.245176, AG=0.245176, AH=0.245176, AI=0.245176, AJ=0.245176
[26] C="Percentage of program impact coming from different benefits"
[27] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I:AJ  =1-I28   <- as written in I27  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209
[28] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  =I24/(1*(1+I24))   <- as written in I28  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791
[30] C="Supplemental adjustments"
[31] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I135   <- as written in I31  fmt 0%
        values: I=0.665, J=0.665, K=0.665, L=0.665, M=0.665, N=0.665, O=0.665, P=0.665, Q=0.665, R=0.665, S=0.665, T=0.665, U=0.665, V=0.665, W=0.665, X=0.665, Y=0.665, Z=0.665, AA=0.665, AB=0.665, AC=0.665, AD=0.665, AE=0.665, AF=0.665, AG=0.665, AH=0.665, AI=0.665, AJ=0.665
[32] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I121   <- as written in I32  fmt 0%
        values: I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[33] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I138   <- as written in I33  fmt 0%
        values: I=-0.01947325914, J=-0.02205386241, K=-0.03625298958, L=-0.0340203642, M=-0.02513471842, N=-0.07987834229, O=-0.03244141483, P=-0.01250016135, Q=-0.007809414554, R=-0.02353099696, S=-0.1091428556, T=-0.1981957392, U=-0.05220917985, V=-0.09350782321, W=-0.03710717552, X=-0.1251877375, Y=-0.08294769458, Z=-0.1491351599, AA=-0.1146583161, AB=-0.04177997056, AC=-0.1002806175, AD=-0.1965004343, AE=-0.0642888948, AF=-0.01750912369, AG=-0.04925154078, AH=-0.008645932197, AI=-0.01670719858, AJ=-0.03878379831
[34] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$141   <- as written in H34  (pattern 1 of 2 in this row)
        values: H=-
    I:AJ  ='Main CEA'!I139   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.2720680022, J=-0.3269725451, K=-0.3452941854, L=-0.1756309101, M=-0.3700125864, N=-0.2723292123, O=-0.2112519459, P=-0.338631384, Q=-0.2942304915, R=-0.236007944, S=-0.1851012218, T=-0.1321483894, U=-0.2189552563, V=-0.1943981611, W=-0.2279352451, X=-0.1755605769, Y=-0.2006774493, Z=-0.161320905, AA=-0.1818216059, AB=-0.2251566969, AC=-0.1903709064, AD=-0.1331564555, AE=-0.2117723881, AF=-0.2395886842, AG=-0.2409743249, AH=-0.4566786993, AI=-0.3460550169, AJ=-0.3344612777
[36] C="Final cost-effectiveness estimate"
[37] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =I21/I27*(1+I32)*(1+I31)*(1+SUM(I33:I34))   <- as written in I37  fmt #,##0.0
        values: I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[38] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AJ  =I19*('Main CEA'!I56/SUM('Main CEA'!I56))/(1+'Main CEA'!I162)   <- as written in I38  fmt "$"#,##0
        values: I=3221.931626, J=4578.153959, K=8528.820462, L=4305.708531, M=6661.879667, N=15180.7847, O=4576.727166, P=2218.31557, Q=1227.248896, R=3390.714736, S=16500.37943, T=31578.81164, U=7643.116243, V=14010.82669, W=5387.022326, X=19102.11337, Y=12354.27134, Z=23076.56966, AA=17389.30452, AB=6081.066919, AC=15083.79111, AD=31276.59846, AE=9475.176441, AF=2514.698488, AG=12941.39558, AH=3618.964756, AI=4889.715322, AJ=11540.7503
[40] A="25th percentile values (from sensitivity analysis)"
[42] C="Under-five mortality benefits"
[43] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I  ='Confidence intervals'!F8   <- as written in I43  (pattern 1 of 28 in this row)  fmt "$"#,##0.00
        values: I=0.77
    J  ='Confidence intervals'!I8   <- as written in J43  (pattern 2 of 28 in this row)  fmt "$"#,##0.00
        values: J=0.85
    K  ='Confidence intervals'!L8   <- as written in K43  (pattern 3 of 28 in this row)  fmt "$"#,##0.00
        values: K=0.73
    L  ='Confidence intervals'!O8   <- as written in L43  (pattern 4 of 28 in this row)  fmt "$"#,##0.00
        values: L=0.73
    M  ='Confidence intervals'!R8   <- as written in M43  (pattern 5 of 28 in this row)  fmt "$"#,##0.00
        values: M=1.1
    N  ='Confidence intervals'!U8   <- as written in N43  (pattern 6 of 28 in this row)  fmt "$"#,##0.00
        values: N=0.73
    O  ='Confidence intervals'!X8   <- as written in O43  (pattern 7 of 28 in this row)  fmt "$"#,##0.00
        values: O=0.73
    P  ='Confidence intervals'!AA8   <- as written in P43  (pattern 8 of 28 in this row)  fmt "$"#,##0.00
        values: P=0.54
    Q  ='Confidence intervals'!AD8   <- as written in Q43  (pattern 9 of 28 in this row)  fmt "$"#,##0.00
        values: Q=0.59
    R  ='Confidence intervals'!AG8   <- as written in R43  (pattern 10 of 28 in this row)  fmt "$"#,##0.00
        values: R=0.73
    S  ='Confidence intervals'!AJ8   <- as written in S43  (pattern 11 of 28 in this row)  fmt "$"#,##0.00
        values: S=0.73
    T  ='Confidence intervals'!AM8   <- as written in T43  (pattern 12 of 28 in this row)  fmt "$"#,##0.00
        values: T=0.73
    U  ='Confidence intervals'!AP8   <- as written in U43  (pattern 13 of 28 in this row)  fmt "$"#,##0.00
        values: U=0.73
    V  ='Confidence intervals'!AS8   <- as written in V43  (pattern 14 of 28 in this row)  fmt "$"#,##0.00
        values: V=0.73
    W  ='Confidence intervals'!AV8   <- as written in W43  (pattern 15 of 28 in this row)  fmt "$"#,##0.00
        values: W=0.73
    X  ='Confidence intervals'!AY8   <- as written in X43  (pattern 16 of 28 in this row)  fmt "$"#,##0.00
        values: X=0.73
    Y  ='Confidence intervals'!BB8   <- as written in Y43  (pattern 17 of 28 in this row)  fmt "$"#,##0.00
        values: Y=0.73
    Z  ='Confidence intervals'!BE8   <- as written in Z43  (pattern 18 of 28 in this row)  fmt "$"#,##0.00
        values: Z=0.73
    AA  ='Confidence intervals'!BH8   <- as written in AA43  (pattern 19 of 28 in this row)  fmt "$"#,##0.00
        values: AA=0.73
    AB  ='Confidence intervals'!BK8   <- as written in AB43  (pattern 20 of 28 in this row)  fmt "$"#,##0.00
        values: AB=0.73
    AC  ='Confidence intervals'!BN8   <- as written in AC43  (pattern 21 of 28 in this row)  fmt "$"#,##0.00
        values: AC=0.73
    AD  ='Confidence intervals'!BQ8   <- as written in AD43  (pattern 22 of 28 in this row)  fmt "$"#,##0.00
        values: AD=0.73
    AE  ='Confidence intervals'!BT8   <- as written in AE43  (pattern 23 of 28 in this row)  fmt "$"#,##0.00
        values: AE=0.73
    AF  ='Confidence intervals'!BW8   <- as written in AF43  (pattern 24 of 28 in this row)  fmt "$"#,##0.00
        values: AF=0.73
    AG  ='Confidence intervals'!BZ8   <- as written in AG43  (pattern 25 of 28 in this row)  fmt "$"#,##0.00
        values: AG=1.33
    AH  ='Confidence intervals'!CC8   <- as written in AH43  (pattern 26 of 28 in this row)  fmt "$"#,##0.00
        values: AH=1.33
    AI  ='Confidence intervals'!CF8   <- as written in AI43  (pattern 27 of 28 in this row)  fmt "$"#,##0.00
        values: AI=0.9
    AJ  ='Confidence intervals'!CI8   <- as written in AJ43  (pattern 28 of 28 in this row)  fmt "$"#,##0.00
        values: AJ=0.82
[44] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F9   <- as written in I44  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.15
    J  ='Confidence intervals'!I9   <- as written in J44  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.15
    K  ='Confidence intervals'!L9   <- as written in K44  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.15
    L  ='Confidence intervals'!O9   <- as written in L44  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.15
    M  ='Confidence intervals'!R9   <- as written in M44  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.15
    N  ='Confidence intervals'!U9   <- as written in N44  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.15
    O  ='Confidence intervals'!X9   <- as written in O44  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.3
    P  ='Confidence intervals'!AA9   <- as written in P44  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.15
    Q  ='Confidence intervals'!AD9   <- as written in Q44  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.15
    R  ='Confidence intervals'!AG9   <- as written in R44  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.15
    S  ='Confidence intervals'!AJ9   <- as written in S44  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.15
    T  ='Confidence intervals'!AM9   <- as written in T44  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.15
    U  ='Confidence intervals'!AP9   <- as written in U44  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.15
    V  ='Confidence intervals'!AS9   <- as written in V44  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.15
    W  ='Confidence intervals'!AV9   <- as written in W44  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.15
    X  ='Confidence intervals'!AY9   <- as written in X44  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.15
    Y  ='Confidence intervals'!BB9   <- as written in Y44  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.15
    Z  ='Confidence intervals'!BE9   <- as written in Z44  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.15
    AA  ='Confidence intervals'!BH9   <- as written in AA44  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.15
    AB  ='Confidence intervals'!BK9   <- as written in AB44  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.15
    AC  ='Confidence intervals'!BN9   <- as written in AC44  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.15
    AD  ='Confidence intervals'!BQ9   <- as written in AD44  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.15
    AE  ='Confidence intervals'!BT9   <- as written in AE44  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.15
    AF  ='Confidence intervals'!BW9   <- as written in AF44  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.15
    AG  ='Confidence intervals'!BZ9   <- as written in AG44  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.15
    AH  ='Confidence intervals'!CC9   <- as written in AH44  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.15
    AI  ='Confidence intervals'!CF9   <- as written in AI44  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.15
    AJ  ='Confidence intervals'!CI9   <- as written in AJ44  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.15
[45] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F10   <- as written in I45  (pattern 1 of 28 in this row)  fmt 0.00%
        values: I=0.0122
    J  ='Confidence intervals'!I10   <- as written in J45  (pattern 2 of 28 in this row)  fmt 0.00%
        values: J=0.0057
    K  ='Confidence intervals'!L10   <- as written in K45  (pattern 3 of 28 in this row)  fmt 0.00%
        values: K=0.0059
    L  ='Confidence intervals'!O10   <- as written in L45  (pattern 4 of 28 in this row)  fmt 0.00%
        values: L=0.0048
    M  ='Confidence intervals'!R10   <- as written in M45  (pattern 5 of 28 in this row)  fmt 0.00%
        values: M=0.01
    N  ='Confidence intervals'!U10   <- as written in N45  (pattern 6 of 28 in this row)  fmt 0.00%
        values: N=0.0025
    O  ='Confidence intervals'!X10   <- as written in O45  (pattern 7 of 28 in this row)  fmt 0.00%
        values: O=0.0052
    P  ='Confidence intervals'!AA10   <- as written in P45  (pattern 8 of 28 in this row)  fmt 0.00%
        values: P=0.0126
    Q  ='Confidence intervals'!AD10   <- as written in Q45  (pattern 9 of 28 in this row)  fmt 0.00%
        values: Q=0.0141
    R  ='Confidence intervals'!AG10   <- as written in R45  (pattern 10 of 28 in this row)  fmt 0.00%
        values: R=0.0111
    S  ='Confidence intervals'!AJ10   <- as written in S45  (pattern 11 of 28 in this row)  fmt 0.00%
        values: S=0.0041
    T  ='Confidence intervals'!AM10   <- as written in T45  (pattern 12 of 28 in this row)  fmt 0.00%
        values: T=0.0029
    U  ='Confidence intervals'!AP10   <- as written in U45  (pattern 13 of 28 in this row)  fmt 0.00%
        values: U=0.0067
    V  ='Confidence intervals'!AS10   <- as written in V45  (pattern 14 of 28 in this row)  fmt 0.00%
        values: V=0.0056
    W  ='Confidence intervals'!AV10   <- as written in W45  (pattern 15 of 28 in this row)  fmt 0.00%
        values: W=0.007
    X  ='Confidence intervals'!AY10   <- as written in X45  (pattern 16 of 28 in this row)  fmt 0.00%
        values: X=0.0041
    Y  ='Confidence intervals'!BB10   <- as written in Y45  (pattern 17 of 28 in this row)  fmt 0.00%
        values: Y=0.0049
    Z  ='Confidence intervals'!BE10   <- as written in Z45  (pattern 18 of 28 in this row)  fmt 0.00%
        values: Z=0.0028
    AA  ='Confidence intervals'!BH10   <- as written in AA45  (pattern 19 of 28 in this row)  fmt 0.00%
        values: AA=0.0035
    AB  ='Confidence intervals'!BK10   <- as written in AB45  (pattern 20 of 28 in this row)  fmt 0.00%
        values: AB=0.0067
    AC  ='Confidence intervals'!BN10   <- as written in AC45  (pattern 21 of 28 in this row)  fmt 0.00%
        values: AC=0.0043
    AD  ='Confidence intervals'!BQ10   <- as written in AD45  (pattern 22 of 28 in this row)  fmt 0.00%
        values: AD=0.0026
    AE  ='Confidence intervals'!BT10   <- as written in AE45  (pattern 23 of 28 in this row)  fmt 0.00%
        values: AE=0.0058
    AF  ='Confidence intervals'!BW10   <- as written in AF45  (pattern 24 of 28 in this row)  fmt 0.00%
        values: AF=0.0122
    AG  ='Confidence intervals'!BZ10   <- as written in AG45  (pattern 25 of 28 in this row)  fmt 0.00%
        values: AG=0.0041
    AH  ='Confidence intervals'!CC10   <- as written in AH45  (pattern 26 of 28 in this row)  fmt 0.00%
        values: AH=0.0126
    AI  ='Confidence intervals'!CF10   <- as written in AI45  (pattern 27 of 28 in this row)  fmt 0.00%
        values: AI=0.0056
    AJ  ='Confidence intervals'!CI10   <- as written in AJ45  (pattern 28 of 28 in this row)  fmt 0.00%
        values: AJ=0.0045
[46] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F11   <- as written in I46  (pattern 1 of 28 in this row)  fmt 0.00%
        values: I=0.012
    J  ='Confidence intervals'!I11   <- as written in J46  (pattern 2 of 28 in this row)  fmt 0.00%
        values: J=0.033
    K  ='Confidence intervals'!L11   <- as written in K46  (pattern 3 of 28 in this row)  fmt 0.00%
        values: K=0.008
    L  ='Confidence intervals'!O11   <- as written in L46  (pattern 4 of 28 in this row)  fmt 0.00%
        values: L=0.027
    M  ='Confidence intervals'!R11   <- as written in M46  (pattern 5 of 28 in this row)  fmt 0.00%
        values: M=0.01
    N  ='Confidence intervals'!U11   <- as written in N46  (pattern 6 of 28 in this row)  fmt 0.00%
        values: N=0.012
    O  ='Confidence intervals'!X11   <- as written in O46  (pattern 7 of 28 in this row)  fmt 0.00%
        values: O=0.04
    P  ='Confidence intervals'!AA11   <- as written in P46  (pattern 8 of 28 in this row)  fmt 0.00%
        values: P=0.016
    Q  ='Confidence intervals'!AD11   <- as written in Q46  (pattern 9 of 28 in this row)  fmt 0.00%
        values: Q=0.038
    R  ='Confidence intervals'!AG11   <- as written in R46  (pattern 10 of 28 in this row)  fmt 0.00%
        values: R=0.011
    S  ='Confidence intervals'!AJ11   <- as written in S46  (pattern 11 of 28 in this row)  fmt 0.00%
        values: S=0.002
    T  ='Confidence intervals'!AM11   <- as written in T46  (pattern 12 of 28 in this row)  fmt 0.00%
        values: T=0
    U  ='Confidence intervals'!AP11   <- as written in U46  (pattern 13 of 28 in this row)  fmt 0.00%
        values: U=0.005
    V  ='Confidence intervals'!AS11   <- as written in V46  (pattern 14 of 28 in this row)  fmt 0.00%
        values: V=0.001
    W  ='Confidence intervals'!AV11   <- as written in W46  (pattern 15 of 28 in this row)  fmt 0.00%
        values: W=0.01
    X  ='Confidence intervals'!AY11   <- as written in X46  (pattern 16 of 28 in this row)  fmt 0.00%
        values: X=0.001
    Y  ='Confidence intervals'!BB11   <- as written in Y46  (pattern 17 of 28 in this row)  fmt 0.00%
        values: Y=0.003
    Z  ='Confidence intervals'!BE11   <- as written in Z46  (pattern 18 of 28 in this row)  fmt 0.00%
        values: Z=0.002
    AA  ='Confidence intervals'!BH11   <- as written in AA46  (pattern 19 of 28 in this row)  fmt 0.00%
        values: AA=0.003
    AB  ='Confidence intervals'!BK11   <- as written in AB46  (pattern 20 of 28 in this row)  fmt 0.00%
        values: AB=0.008
    AC  ='Confidence intervals'!BN11   <- as written in AC46  (pattern 21 of 28 in this row)  fmt 0.00%
        values: AC=0.002
    AD  ='Confidence intervals'!BQ11   <- as written in AD46  (pattern 22 of 28 in this row)  fmt 0.00%
        values: AD=0.001
    AE  ='Confidence intervals'!BT11   <- as written in AE46  (pattern 23 of 28 in this row)  fmt 0.00%
        values: AE=0.004
    AF  ='Confidence intervals'!BW11   <- as written in AF46  (pattern 24 of 28 in this row)  fmt 0.00%
        values: AF=0.017
    AG  ='Confidence intervals'!BZ11   <- as written in AG46  (pattern 25 of 28 in this row)  fmt 0.00%
        values: AG=0.016
    AH  ='Confidence intervals'!CC11   <- as written in AH46  (pattern 26 of 28 in this row)  fmt 0.00%
        values: AH=0.043
    AI  ='Confidence intervals'!CF11   <- as written in AI46  (pattern 27 of 28 in this row)  fmt 0.00%
        values: AI=0.035
    AJ  ='Confidence intervals'!CI11   <- as written in AJ46  (pattern 28 of 28 in this row)  fmt 0.00%
        values: AJ=0.009
[48] C="Adjustments for other benefits"
[49] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F14   <- as written in I49  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.05
    J  ='Confidence intervals'!I14   <- as written in J49  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.05
    K  ='Confidence intervals'!L14   <- as written in K49  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.05
    L  ='Confidence intervals'!O14   <- as written in L49  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.05
    M  ='Confidence intervals'!R14   <- as written in M49  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.05
    N  ='Confidence intervals'!U14   <- as written in N49  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.05
    O  ='Confidence intervals'!X14   <- as written in O49  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.05
    P  ='Confidence intervals'!AA14   <- as written in P49  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.05
    Q  ='Confidence intervals'!AD14   <- as written in Q49  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.05
    R  ='Confidence intervals'!AG14   <- as written in R49  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.05
    S  ='Confidence intervals'!AJ14   <- as written in S49  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.05
    T  ='Confidence intervals'!AM14   <- as written in T49  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.05
    U  ='Confidence intervals'!AP14   <- as written in U49  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.05
    V  ='Confidence intervals'!AS14   <- as written in V49  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.05
    W  ='Confidence intervals'!AV14   <- as written in W49  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.05
    X  ='Confidence intervals'!AY14   <- as written in X49  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.05
    Y  ='Confidence intervals'!BB14   <- as written in Y49  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.05
    Z  ='Confidence intervals'!BE14   <- as written in Z49  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.05
    AA  ='Confidence intervals'!BH14   <- as written in AA49  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.05
    AB  ='Confidence intervals'!BK14   <- as written in AB49  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.05
    AC  ='Confidence intervals'!BN14   <- as written in AC49  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.05
    AD  ='Confidence intervals'!BQ14   <- as written in AD49  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.05
    AE  ='Confidence intervals'!BT14   <- as written in AE49  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.05
    AF  ='Confidence intervals'!BW14   <- as written in AF49  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.05
    AG  ='Confidence intervals'!BZ14   <- as written in AG49  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.05
    AH  ='Confidence intervals'!CC14   <- as written in AH49  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.05
    AI  ='Confidence intervals'!CF14   <- as written in AI49  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.05
    AJ  ='Confidence intervals'!CI14   <- as written in AJ49  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.05
[51] C="Supplemental adjustments"
[52] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F17   <- as written in I52  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.51
    J  ='Confidence intervals'!I17   <- as written in J52  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.49
    K  ='Confidence intervals'!L17   <- as written in K52  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.49
    L  ='Confidence intervals'!O17   <- as written in L52  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.49
    M  ='Confidence intervals'!R17   <- as written in M52  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.48
    N  ='Confidence intervals'!U17   <- as written in N52  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.49
    O  ='Confidence intervals'!X17   <- as written in O52  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.49
    P  ='Confidence intervals'!AA17   <- as written in P52  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.5
    Q  ='Confidence intervals'!AD17   <- as written in Q52  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.48
    R  ='Confidence intervals'!AG17   <- as written in R52  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.5
    S  ='Confidence intervals'!AJ17   <- as written in S52  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.47
    T  ='Confidence intervals'!AM17   <- as written in T52  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.49
    U  ='Confidence intervals'!AP17   <- as written in U52  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.51
    V  ='Confidence intervals'!AS17   <- as written in V52  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.5
    W  ='Confidence intervals'!AV17   <- as written in W52  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.49
    X  ='Confidence intervals'!AY17   <- as written in X52  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.48
    Y  ='Confidence intervals'!BB17   <- as written in Y52  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.48
    Z  ='Confidence intervals'!BE17   <- as written in Z52  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.48
    AA  ='Confidence intervals'!BH17   <- as written in AA52  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.49
    AB  ='Confidence intervals'!BK17   <- as written in AB52  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.62
    AC  ='Confidence intervals'!BN17   <- as written in AC52  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.62
    AD  ='Confidence intervals'!BQ17   <- as written in AD52  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.63
    AE  ='Confidence intervals'!BT17   <- as written in AE52  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.61
    AF  ='Confidence intervals'!BW17   <- as written in AF52  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.61
    AG  ='Confidence intervals'!BZ17   <- as written in AG52  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.61
    AH  ='Confidence intervals'!CC17   <- as written in AH52  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.62
    AI  ='Confidence intervals'!CF17   <- as written in AI52  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.63
    AJ  ='Confidence intervals'!CI17   <- as written in AJ52  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.49
[53] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F18   <- as written in I53  (pattern 1 of 28 in this row)  fmt 0%
        values: I=-0.4
    J  ='Confidence intervals'!I18   <- as written in J53  (pattern 2 of 28 in this row)  fmt 0%
        values: J=-0.4
    K  ='Confidence intervals'!L18   <- as written in K53  (pattern 3 of 28 in this row)  fmt 0%
        values: K=-0.4
    L  ='Confidence intervals'!O18   <- as written in L53  (pattern 4 of 28 in this row)  fmt 0%
        values: L=-0.4
    M  ='Confidence intervals'!R18   <- as written in M53  (pattern 5 of 28 in this row)  fmt 0%
        values: M=-0.4
    N  ='Confidence intervals'!U18   <- as written in N53  (pattern 6 of 28 in this row)  fmt 0%
        values: N=-0.4
    O  ='Confidence intervals'!X18   <- as written in O53  (pattern 7 of 28 in this row)  fmt 0%
        values: O=-0.4
    P  ='Confidence intervals'!AA18   <- as written in P53  (pattern 8 of 28 in this row)  fmt 0%
        values: P=-0.4
    Q  ='Confidence intervals'!AD18   <- as written in Q53  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=-0.4
    R  ='Confidence intervals'!AG18   <- as written in R53  (pattern 10 of 28 in this row)  fmt 0%
        values: R=-0.4
    S  ='Confidence intervals'!AJ18   <- as written in S53  (pattern 11 of 28 in this row)  fmt 0%
        values: S=-0.4
    T  ='Confidence intervals'!AM18   <- as written in T53  (pattern 12 of 28 in this row)  fmt 0%
        values: T=-0.4
    U  ='Confidence intervals'!AP18   <- as written in U53  (pattern 13 of 28 in this row)  fmt 0%
        values: U=-0.4
    V  ='Confidence intervals'!AS18   <- as written in V53  (pattern 14 of 28 in this row)  fmt 0%
        values: V=-0.4
    W  ='Confidence intervals'!AV18   <- as written in W53  (pattern 15 of 28 in this row)  fmt 0%
        values: W=-0.4
    X  ='Confidence intervals'!AY18   <- as written in X53  (pattern 16 of 28 in this row)  fmt 0%
        values: X=-0.4
    Y  ='Confidence intervals'!BB18   <- as written in Y53  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=-0.4
    Z  ='Confidence intervals'!BE18   <- as written in Z53  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=-0.4
    AA  ='Confidence intervals'!BH18   <- as written in AA53  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=-0.4
    AB  ='Confidence intervals'!BK18   <- as written in AB53  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=-0.4
    AC  ='Confidence intervals'!BN18   <- as written in AC53  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=-0.4
    AD  ='Confidence intervals'!BQ18   <- as written in AD53  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=-0.4
    AE  ='Confidence intervals'!BT18   <- as written in AE53  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=-0.4
    AF  ='Confidence intervals'!BW18   <- as written in AF53  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=-0.4
    AG  ='Confidence intervals'!BZ18   <- as written in AG53  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=-0.43
    AH  ='Confidence intervals'!CC18   <- as written in AH53  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=-0.43
    AI  ='Confidence intervals'!CF18   <- as written in AI53  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=-0.43
    AJ  ='Confidence intervals'!CI18   <- as written in AJ53  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=-0.43
[54] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!F19   <- as written in I54  (pattern 1 of 28 in this row)  fmt 0%
        values: I=-
    J  ='Confidence intervals'!I19   <- as written in J54  (pattern 2 of 28 in this row)  fmt 0%
        values: J=-
    K  ='Confidence intervals'!L19   <- as written in K54  (pattern 3 of 28 in this row)  fmt 0%
        values: K=-
    L  ='Confidence intervals'!O19   <- as written in L54  (pattern 4 of 28 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R19   <- as written in M54  (pattern 5 of 28 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U19   <- as written in N54  (pattern 6 of 28 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X19   <- as written in O54  (pattern 7 of 28 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA19   <- as written in P54  (pattern 8 of 28 in this row)  fmt 0%
        values: P=-
    Q  ='Confidence intervals'!AD19   <- as written in Q54  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=-
    R  ='Confidence intervals'!AG19   <- as written in R54  (pattern 10 of 28 in this row)  fmt 0%
        values: R=-
    S  ='Confidence intervals'!AJ19   <- as written in S54  (pattern 11 of 28 in this row)  fmt 0%
        values: S=-
    T  ='Confidence intervals'!AM19   <- as written in T54  (pattern 12 of 28 in this row)  fmt 0%
        values: T=-
    U  ='Confidence intervals'!AP19   <- as written in U54  (pattern 13 of 28 in this row)  fmt 0%
        values: U=-
    V  ='Confidence intervals'!AS19   <- as written in V54  (pattern 14 of 28 in this row)  fmt 0%
        values: V=-
    W  ='Confidence intervals'!AV19   <- as written in W54  (pattern 15 of 28 in this row)  fmt 0%
        values: W=-
    X  ='Confidence intervals'!AY19   <- as written in X54  (pattern 16 of 28 in this row)  fmt 0%
        values: X=-
    Y  ='Confidence intervals'!BB19   <- as written in Y54  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=-
    Z  ='Confidence intervals'!BE19   <- as written in Z54  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=-
    AA  ='Confidence intervals'!BH19   <- as written in AA54  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=-
    AB  ='Confidence intervals'!BK19   <- as written in AB54  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=-
    AC  ='Confidence intervals'!BN19   <- as written in AC54  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=-
    AD  ='Confidence intervals'!BQ19   <- as written in AD54  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=-
    AE  ='Confidence intervals'!BT19   <- as written in AE54  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=-
    AF  ='Confidence intervals'!BW19   <- as written in AF54  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=-
    AG  ='Confidence intervals'!BZ19   <- as written in AG54  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=-
    AH  ='Confidence intervals'!CC19   <- as written in AH54  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=-
    AI  ='Confidence intervals'!CF19   <- as written in AI54  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=-
    AJ  ='Confidence intervals'!CI19   <- as written in AJ54  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=-
[56] A="75th percentile values (from sensitivity analysis)"
[58] C="Under-five mortality benefits"
[59] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I  ='Confidence intervals'!H8   <- as written in I59  (pattern 1 of 28 in this row)  fmt "$"#,##0.00
        values: I=2.68
    J  ='Confidence intervals'!K8   <- as written in J59  (pattern 2 of 28 in this row)  fmt "$"#,##0.00
        values: J=2.89
    K  ='Confidence intervals'!N8   <- as written in K59  (pattern 3 of 28 in this row)  fmt "$"#,##0.00
        values: K=2.57
    L  ='Confidence intervals'!Q8   <- as written in L59  (pattern 4 of 28 in this row)  fmt "$"#,##0.00
        values: L=2.57
    M  ='Confidence intervals'!T8   <- as written in M59  (pattern 5 of 28 in this row)  fmt "$"#,##0.00
        values: M=3.5
    N  ='Confidence intervals'!W8   <- as written in N59  (pattern 6 of 28 in this row)  fmt "$"#,##0.00
        values: N=2.57
    O  ='Confidence intervals'!Z8   <- as written in O59  (pattern 7 of 28 in this row)  fmt "$"#,##0.00
        values: O=2.57
    P  ='Confidence intervals'!AC8   <- as written in P59  (pattern 8 of 28 in this row)  fmt "$"#,##0.00
        values: P=2.04
    Q  ='Confidence intervals'!AF8   <- as written in Q59  (pattern 9 of 28 in this row)  fmt "$"#,##0.00
        values: Q=2.19
    R  ='Confidence intervals'!AI8   <- as written in R59  (pattern 10 of 28 in this row)  fmt "$"#,##0.00
        values: R=2.57
    S  ='Confidence intervals'!AL8   <- as written in S59  (pattern 11 of 28 in this row)  fmt "$"#,##0.00
        values: S=2.57
    T  ='Confidence intervals'!AO8   <- as written in T59  (pattern 12 of 28 in this row)  fmt "$"#,##0.00
        values: T=2.57
    U  ='Confidence intervals'!AR8   <- as written in U59  (pattern 13 of 28 in this row)  fmt "$"#,##0.00
        values: U=2.57
    V  ='Confidence intervals'!AU8   <- as written in V59  (pattern 14 of 28 in this row)  fmt "$"#,##0.00
        values: V=2.57
    W  ='Confidence intervals'!AX8   <- as written in W59  (pattern 15 of 28 in this row)  fmt "$"#,##0.00
        values: W=2.57
    X  ='Confidence intervals'!BA8   <- as written in X59  (pattern 16 of 28 in this row)  fmt "$"#,##0.00
        values: X=2.57
    Y  ='Confidence intervals'!BD8   <- as written in Y59  (pattern 17 of 28 in this row)  fmt "$"#,##0.00
        values: Y=2.57
    Z  ='Confidence intervals'!BG8   <- as written in Z59  (pattern 18 of 28 in this row)  fmt "$"#,##0.00
        values: Z=2.57
    AA  ='Confidence intervals'!BJ8   <- as written in AA59  (pattern 19 of 28 in this row)  fmt "$"#,##0.00
        values: AA=2.57
    AB  ='Confidence intervals'!BM8   <- as written in AB59  (pattern 20 of 28 in this row)  fmt "$"#,##0.00
        values: AB=2.57
    AC  ='Confidence intervals'!BP8   <- as written in AC59  (pattern 21 of 28 in this row)  fmt "$"#,##0.00
        values: AC=2.57
    AD  ='Confidence intervals'!BS8   <- as written in AD59  (pattern 22 of 28 in this row)  fmt "$"#,##0.00
        values: AD=2.57
    AE  ='Confidence intervals'!BV8   <- as written in AE59  (pattern 23 of 28 in this row)  fmt "$"#,##0.00
        values: AE=2.57
    AF  ='Confidence intervals'!BY8   <- as written in AF59  (pattern 24 of 28 in this row)  fmt "$"#,##0.00
        values: AF=2.57
    AG  ='Confidence intervals'!CB8   <- as written in AG59  (pattern 25 of 28 in this row)  fmt "$"#,##0.00
        values: AG=4.02
    AH  ='Confidence intervals'!CE8   <- as written in AH59  (pattern 26 of 28 in this row)  fmt "$"#,##0.00
        values: AH=4.02
    AI  ='Confidence intervals'!CH8   <- as written in AI59  (pattern 27 of 28 in this row)  fmt "$"#,##0.00
        values: AI=3.01
    AJ  ='Confidence intervals'!CK8   <- as written in AJ59  (pattern 28 of 28 in this row)  fmt "$"#,##0.00
        values: AJ=2.82
[60] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H9   <- as written in I60  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.45
    J  ='Confidence intervals'!K9   <- as written in J60  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.45
    K  ='Confidence intervals'!N9   <- as written in K60  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.45
    L  ='Confidence intervals'!Q9   <- as written in L60  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.45
    M  ='Confidence intervals'!T9   <- as written in M60  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.45
    N  ='Confidence intervals'!W9   <- as written in N60  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.45
    O  ='Confidence intervals'!Z9   <- as written in O60  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.55
    P  ='Confidence intervals'!AC9   <- as written in P60  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.45
    Q  ='Confidence intervals'!AF9   <- as written in Q60  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.45
    R  ='Confidence intervals'!AI9   <- as written in R60  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.45
    S  ='Confidence intervals'!AL9   <- as written in S60  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.45
    T  ='Confidence intervals'!AO9   <- as written in T60  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.45
    U  ='Confidence intervals'!AR9   <- as written in U60  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.45
    V  ='Confidence intervals'!AU9   <- as written in V60  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.45
    W  ='Confidence intervals'!AX9   <- as written in W60  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.45
    X  ='Confidence intervals'!BA9   <- as written in X60  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.45
    Y  ='Confidence intervals'!BD9   <- as written in Y60  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.45
    Z  ='Confidence intervals'!BG9   <- as written in Z60  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.45
    AA  ='Confidence intervals'!BJ9   <- as written in AA60  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.45
    AB  ='Confidence intervals'!BM9   <- as written in AB60  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.45
    AC  ='Confidence intervals'!BP9   <- as written in AC60  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.45
    AD  ='Confidence intervals'!BS9   <- as written in AD60  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.45
    AE  ='Confidence intervals'!BV9   <- as written in AE60  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.45
    AF  ='Confidence intervals'!BY9   <- as written in AF60  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.45
    AG  ='Confidence intervals'!CB9   <- as written in AG60  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.45
    AH  ='Confidence intervals'!CE9   <- as written in AH60  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.45
    AI  ='Confidence intervals'!CH9   <- as written in AI60  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.45
    AJ  ='Confidence intervals'!CK9   <- as written in AJ60  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.45
[61] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H10   <- as written in I61  (pattern 1 of 28 in this row)  fmt 0.00%
        values: I=0.019
    J  ='Confidence intervals'!K10   <- as written in J61  (pattern 2 of 28 in this row)  fmt 0.00%
        values: J=0.0097
    K  ='Confidence intervals'!N10   <- as written in K61  (pattern 3 of 28 in this row)  fmt 0.00%
        values: K=0.01
    L  ='Confidence intervals'!Q10   <- as written in L61  (pattern 4 of 28 in this row)  fmt 0.00%
        values: L=0.0084
    M  ='Confidence intervals'!T10   <- as written in M61  (pattern 5 of 28 in this row)  fmt 0.00%
        values: M=0.016
    N  ='Confidence intervals'!W10   <- as written in N61  (pattern 6 of 28 in this row)  fmt 0.00%
        values: N=0.0046
    O  ='Confidence intervals'!Z10   <- as written in O61  (pattern 7 of 28 in this row)  fmt 0.00%
        values: O=0.0089
    P  ='Confidence intervals'!AC10   <- as written in P61  (pattern 8 of 28 in this row)  fmt 0.00%
        values: P=0.0196
    Q  ='Confidence intervals'!AF10   <- as written in Q61  (pattern 9 of 28 in this row)  fmt 0.00%
        values: Q=0.0216
    R  ='Confidence intervals'!AI10   <- as written in R61  (pattern 10 of 28 in this row)  fmt 0.00%
        values: R=0.0175
    S  ='Confidence intervals'!AL10   <- as written in S61  (pattern 11 of 28 in this row)  fmt 0.00%
        values: S=0.0073
    T  ='Confidence intervals'!AO10   <- as written in T61  (pattern 12 of 28 in this row)  fmt 0.00%
        values: T=0.0053
    U  ='Confidence intervals'!AR10   <- as written in U61  (pattern 13 of 28 in this row)  fmt 0.00%
        values: U=0.0112
    V  ='Confidence intervals'!AU10   <- as written in V61  (pattern 14 of 28 in this row)  fmt 0.00%
        values: V=0.0095
    W  ='Confidence intervals'!AX10   <- as written in W61  (pattern 15 of 28 in this row)  fmt 0.00%
        values: W=0.0117
    X  ='Confidence intervals'!BA10   <- as written in X61  (pattern 16 of 28 in this row)  fmt 0.00%
        values: X=0.0073
    Y  ='Confidence intervals'!BD10   <- as written in Y61  (pattern 17 of 28 in this row)  fmt 0.00%
        values: Y=0.0085
    Z  ='Confidence intervals'!BG10   <- as written in Z61  (pattern 18 of 28 in this row)  fmt 0.00%
        values: Z=0.0051
    AA  ='Confidence intervals'!BJ10   <- as written in AA61  (pattern 19 of 28 in this row)  fmt 0.00%
        values: AA=0.0063
    AB  ='Confidence intervals'!BM10   <- as written in AB61  (pattern 20 of 28 in this row)  fmt 0.00%
        values: AB=0.0112
    AC  ='Confidence intervals'!BP10   <- as written in AC61  (pattern 21 of 28 in this row)  fmt 0.00%
        values: AC=0.0075
    AD  ='Confidence intervals'!BS10   <- as written in AD61  (pattern 22 of 28 in this row)  fmt 0.00%
        values: AD=0.0047
    AE  ='Confidence intervals'!BV10   <- as written in AE61  (pattern 23 of 28 in this row)  fmt 0.00%
        values: AE=0.0099
    AF  ='Confidence intervals'!BY10   <- as written in AF61  (pattern 24 of 28 in this row)  fmt 0.00%
        values: AF=0.019
    AG  ='Confidence intervals'!CB10   <- as written in AG61  (pattern 25 of 28 in this row)  fmt 0.00%
        values: AG=0.0073
    AH  ='Confidence intervals'!CE10   <- as written in AH61  (pattern 26 of 28 in this row)  fmt 0.00%
        values: AH=0.0196
    AI  ='Confidence intervals'!CH10   <- as written in AI61  (pattern 27 of 28 in this row)  fmt 0.00%
        values: AI=0.0096
    AJ  ='Confidence intervals'!CK10   <- as written in AJ61  (pattern 28 of 28 in this row)  fmt 0.00%
        values: AJ=0.0078
[62] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H11   <- as written in I62  (pattern 1 of 28 in this row)  fmt 0.00%
        values: I=0.097
    J  ='Confidence intervals'!K11   <- as written in J62  (pattern 2 of 28 in this row)  fmt 0.00%
        values: J=0.15
    K  ='Confidence intervals'!N11   <- as written in K62  (pattern 3 of 28 in this row)  fmt 0.00%
        values: K=0.082
    L  ='Confidence intervals'!Q11   <- as written in L62  (pattern 4 of 28 in this row)  fmt 0.00%
        values: L=0.15
    M  ='Confidence intervals'!T11   <- as written in M62  (pattern 5 of 28 in this row)  fmt 0.00%
        values: M=0.09
    N  ='Confidence intervals'!W11   <- as written in N62  (pattern 6 of 28 in this row)  fmt 0.00%
        values: N=0.095
    O  ='Confidence intervals'!Z11   <- as written in O62  (pattern 7 of 28 in this row)  fmt 0.00%
        values: O=0.15
    P  ='Confidence intervals'!AC11   <- as written in P62  (pattern 8 of 28 in this row)  fmt 0.00%
        values: P=0.109
    Q  ='Confidence intervals'!AF11   <- as written in Q62  (pattern 9 of 28 in this row)  fmt 0.00%
        values: Q=0.15
    R  ='Confidence intervals'!AI11   <- as written in R62  (pattern 10 of 28 in this row)  fmt 0.00%
        values: R=0.093
    S  ='Confidence intervals'!AL11   <- as written in S62  (pattern 11 of 28 in this row)  fmt 0.00%
        values: S=0.053
    T  ='Confidence intervals'!AO11   <- as written in T62  (pattern 12 of 28 in this row)  fmt 0.00%
        values: T=0.042
    U  ='Confidence intervals'!AR11   <- as written in U62  (pattern 13 of 28 in this row)  fmt 0.00%
        values: U=0.069
    V  ='Confidence intervals'!AU11   <- as written in V62  (pattern 14 of 28 in this row)  fmt 0.00%
        values: V=0.047
    W  ='Confidence intervals'!AX11   <- as written in W62  (pattern 15 of 28 in this row)  fmt 0.00%
        values: W=0.091
    X  ='Confidence intervals'!BA11   <- as written in X62  (pattern 16 of 28 in this row)  fmt 0.00%
        values: X=0.047
    Y  ='Confidence intervals'!BD11   <- as written in Y62  (pattern 17 of 28 in this row)  fmt 0.00%
        values: Y=0.059
    Z  ='Confidence intervals'!BG11   <- as written in Z62  (pattern 18 of 28 in this row)  fmt 0.00%
        values: Z=0.056
    AA  ='Confidence intervals'!BJ11   <- as written in AA62  (pattern 19 of 28 in this row)  fmt 0.00%
        values: AA=0.059
    AB  ='Confidence intervals'!BM11   <- as written in AB62  (pattern 20 of 28 in this row)  fmt 0.00%
        values: AB=0.084
    AC  ='Confidence intervals'!BP11   <- as written in AC62  (pattern 21 of 28 in this row)  fmt 0.00%
        values: AC=0.056
    AD  ='Confidence intervals'!BS11   <- as written in AD62  (pattern 22 of 28 in this row)  fmt 0.00%
        values: AD=0.047
    AE  ='Confidence intervals'!BV11   <- as written in AE62  (pattern 23 of 28 in this row)  fmt 0.00%
        values: AE=0.065
    AF  ='Confidence intervals'!BY11   <- as written in AF62  (pattern 24 of 28 in this row)  fmt 0.00%
        values: AF=0.112
    AG  ='Confidence intervals'!CB11   <- as written in AG62  (pattern 25 of 28 in this row)  fmt 0.00%
        values: AG=0.108
    AH  ='Confidence intervals'!CE11   <- as written in AH62  (pattern 26 of 28 in this row)  fmt 0.00%
        values: AH=0.15
    AI  ='Confidence intervals'!CH11   <- as written in AI62  (pattern 27 of 28 in this row)  fmt 0.00%
        values: AI=0.15
    AJ  ='Confidence intervals'!CK11   <- as written in AJ62  (pattern 28 of 28 in this row)  fmt 0.00%
        values: AJ=0.087
[64] C="Adjustments for other benefits"
[65] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H14   <- as written in I65  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.6
    J  ='Confidence intervals'!K14   <- as written in J65  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.6
    K  ='Confidence intervals'!N14   <- as written in K65  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.6
    L  ='Confidence intervals'!Q14   <- as written in L65  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.6
    M  ='Confidence intervals'!T14   <- as written in M65  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.6
    N  ='Confidence intervals'!W14   <- as written in N65  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.6
    O  ='Confidence intervals'!Z14   <- as written in O65  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.6
    P  ='Confidence intervals'!AC14   <- as written in P65  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.6
    Q  ='Confidence intervals'!AF14   <- as written in Q65  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.6
    R  ='Confidence intervals'!AI14   <- as written in R65  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.6
    S  ='Confidence intervals'!AL14   <- as written in S65  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.6
    T  ='Confidence intervals'!AO14   <- as written in T65  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.6
    U  ='Confidence intervals'!AR14   <- as written in U65  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.6
    V  ='Confidence intervals'!AU14   <- as written in V65  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.6
    W  ='Confidence intervals'!AX14   <- as written in W65  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.6
    X  ='Confidence intervals'!BA14   <- as written in X65  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.6
    Y  ='Confidence intervals'!BD14   <- as written in Y65  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.6
    Z  ='Confidence intervals'!BG14   <- as written in Z65  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.6
    AA  ='Confidence intervals'!BJ14   <- as written in AA65  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.6
    AB  ='Confidence intervals'!BM14   <- as written in AB65  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.6
    AC  ='Confidence intervals'!BP14   <- as written in AC65  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.6
    AD  ='Confidence intervals'!BS14   <- as written in AD65  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.6
    AE  ='Confidence intervals'!BV14   <- as written in AE65  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.6
    AF  ='Confidence intervals'!BY14   <- as written in AF65  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.6
    AG  ='Confidence intervals'!CB14   <- as written in AG65  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.6
    AH  ='Confidence intervals'!CE14   <- as written in AH65  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.6
    AI  ='Confidence intervals'!CH14   <- as written in AI65  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.6
    AJ  ='Confidence intervals'!CK14   <- as written in AJ65  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.6
[67] C="Supplemental adjustments"
[68] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H17   <- as written in I68  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.84
    J  ='Confidence intervals'!K17   <- as written in J68  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.86
    K  ='Confidence intervals'!N17   <- as written in K68  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.85
    L  ='Confidence intervals'!Q17   <- as written in L68  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.85
    M  ='Confidence intervals'!T17   <- as written in M68  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.84
    N  ='Confidence intervals'!W17   <- as written in N68  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.84
    O  ='Confidence intervals'!Z17   <- as written in O68  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.85
    P  ='Confidence intervals'!AC17   <- as written in P68  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.84
    Q  ='Confidence intervals'!AF17   <- as written in Q68  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.85
    R  ='Confidence intervals'!AI17   <- as written in R68  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.85
    S  ='Confidence intervals'!AL17   <- as written in S68  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.85
    T  ='Confidence intervals'!AO17   <- as written in T68  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.85
    U  ='Confidence intervals'!AR17   <- as written in U68  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.84
    V  ='Confidence intervals'!AU17   <- as written in V68  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.85
    W  ='Confidence intervals'!AX17   <- as written in W68  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.84
    X  ='Confidence intervals'!BA17   <- as written in X68  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.84
    Y  ='Confidence intervals'!BD17   <- as written in Y68  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.84
    Z  ='Confidence intervals'!BG17   <- as written in Z68  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.84
    AA  ='Confidence intervals'!BJ17   <- as written in AA68  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.84
    AB  ='Confidence intervals'!BM17   <- as written in AB68  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.94
    AC  ='Confidence intervals'!BP17   <- as written in AC68  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.93
    AD  ='Confidence intervals'!BS17   <- as written in AD68  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.93
    AE  ='Confidence intervals'!BV17   <- as written in AE68  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.93
    AF  ='Confidence intervals'!BY17   <- as written in AF68  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.93
    AG  ='Confidence intervals'!CB17   <- as written in AG68  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.93
    AH  ='Confidence intervals'!CE17   <- as written in AH68  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.94
    AI  ='Confidence intervals'!CH17   <- as written in AI68  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.94
    AJ  ='Confidence intervals'!CK17   <- as written in AJ68  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.84
[69] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H18   <- as written in I69  (pattern 1 of 28 in this row)  fmt 0%
        values: I=-0.1
    J  ='Confidence intervals'!K18   <- as written in J69  (pattern 2 of 28 in this row)  fmt 0%
        values: J=-0.1
    K  ='Confidence intervals'!N18   <- as written in K69  (pattern 3 of 28 in this row)  fmt 0%
        values: K=-0.1
    L  ='Confidence intervals'!Q18   <- as written in L69  (pattern 4 of 28 in this row)  fmt 0%
        values: L=-0.1
    M  ='Confidence intervals'!T18   <- as written in M69  (pattern 5 of 28 in this row)  fmt 0%
        values: M=-0.1
    N  ='Confidence intervals'!W18   <- as written in N69  (pattern 6 of 28 in this row)  fmt 0%
        values: N=-0.1
    O  ='Confidence intervals'!Z18   <- as written in O69  (pattern 7 of 28 in this row)  fmt 0%
        values: O=-0.1
    P  ='Confidence intervals'!AC18   <- as written in P69  (pattern 8 of 28 in this row)  fmt 0%
        values: P=-0.1
    Q  ='Confidence intervals'!AF18   <- as written in Q69  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=-0.1
    R  ='Confidence intervals'!AI18   <- as written in R69  (pattern 10 of 28 in this row)  fmt 0%
        values: R=-0.1
    S  ='Confidence intervals'!AL18   <- as written in S69  (pattern 11 of 28 in this row)  fmt 0%
        values: S=-0.1
    T  ='Confidence intervals'!AO18   <- as written in T69  (pattern 12 of 28 in this row)  fmt 0%
        values: T=-0.1
    U  ='Confidence intervals'!AR18   <- as written in U69  (pattern 13 of 28 in this row)  fmt 0%
        values: U=-0.1
    V  ='Confidence intervals'!AU18   <- as written in V69  (pattern 14 of 28 in this row)  fmt 0%
        values: V=-0.1
    W  ='Confidence intervals'!AX18   <- as written in W69  (pattern 15 of 28 in this row)  fmt 0%
        values: W=-0.1
    X  ='Confidence intervals'!BA18   <- as written in X69  (pattern 16 of 28 in this row)  fmt 0%
        values: X=-0.1
    Y  ='Confidence intervals'!BD18   <- as written in Y69  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=-0.1
    Z  ='Confidence intervals'!BG18   <- as written in Z69  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=-0.1
    AA  ='Confidence intervals'!BJ18   <- as written in AA69  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=-0.1
    AB  ='Confidence intervals'!BM18   <- as written in AB69  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=-0.1
    AC  ='Confidence intervals'!BP18   <- as written in AC69  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=-0.1
    AD  ='Confidence intervals'!BS18   <- as written in AD69  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=-0.1
    AE  ='Confidence intervals'!BV18   <- as written in AE69  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=-0.1
    AF  ='Confidence intervals'!BY18   <- as written in AF69  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=-0.1
    AG  ='Confidence intervals'!CB18   <- as written in AG69  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=-0.11
    AH  ='Confidence intervals'!CE18   <- as written in AH69  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=-0.11
    AI  ='Confidence intervals'!CH18   <- as written in AI69  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=-0.11
    AJ  ='Confidence intervals'!CK18   <- as written in AJ69  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=-0.11
[70] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I  ='Confidence intervals'!H19   <- as written in I70  (pattern 1 of 28 in this row)  fmt 0%
        values: I=-
    J  ='Confidence intervals'!K19   <- as written in J70  (pattern 2 of 28 in this row)  fmt 0%
        values: J=-
    K  ='Confidence intervals'!N19   <- as written in K70  (pattern 3 of 28 in this row)  fmt 0%
        values: K=-
    L  ='Confidence intervals'!Q19   <- as written in L70  (pattern 4 of 28 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T19   <- as written in M70  (pattern 5 of 28 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W19   <- as written in N70  (pattern 6 of 28 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z19   <- as written in O70  (pattern 7 of 28 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC19   <- as written in P70  (pattern 8 of 28 in this row)  fmt 0%
        values: P=-
    Q  ='Confidence intervals'!AF19   <- as written in Q70  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=-
    R  ='Confidence intervals'!AI19   <- as written in R70  (pattern 10 of 28 in this row)  fmt 0%
        values: R=-
    S  ='Confidence intervals'!AL19   <- as written in S70  (pattern 11 of 28 in this row)  fmt 0%
        values: S=-
    T  ='Confidence intervals'!AO19   <- as written in T70  (pattern 12 of 28 in this row)  fmt 0%
        values: T=-
    U  ='Confidence intervals'!AR19   <- as written in U70  (pattern 13 of 28 in this row)  fmt 0%
        values: U=-
    V  ='Confidence intervals'!AU19   <- as written in V70  (pattern 14 of 28 in this row)  fmt 0%
        values: V=-
    W  ='Confidence intervals'!AX19   <- as written in W70  (pattern 15 of 28 in this row)  fmt 0%
        values: W=-
    X  ='Confidence intervals'!BA19   <- as written in X70  (pattern 16 of 28 in this row)  fmt 0%
        values: X=-
    Y  ='Confidence intervals'!BD19   <- as written in Y70  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=-
    Z  ='Confidence intervals'!BG19   <- as written in Z70  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=-
    AA  ='Confidence intervals'!BJ19   <- as written in AA70  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=-
    AB  ='Confidence intervals'!BM19   <- as written in AB70  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=-
    AC  ='Confidence intervals'!BP19   <- as written in AC70  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=-
    AD  ='Confidence intervals'!BS19   <- as written in AD70  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=-
    AE  ='Confidence intervals'!BV19   <- as written in AE70  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=-
    AF  ='Confidence intervals'!BY19   <- as written in AF70  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=-
    AG  ='Confidence intervals'!CB19   <- as written in AG70  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=-
    AH  ='Confidence intervals'!CE19   <- as written in AH70  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=-
    AI  ='Confidence intervals'!CH19   <- as written in AI70  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=-
    AJ  ='Confidence intervals'!CK19   <- as written in AJ70  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=-
[72] A="Copy of simple CEA (for sensitivity analysis)"
[74] C="Grant"
[75] E="Grant size" | F="$" | G="input" | H="-"
    I:AJ  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000  fmt "$"#,##0
[77] C="Under-five mortality benefits"
[78] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AJ  entered values: I=1.342811377, J=1.455595956, K=1.282417722, L=1.282417722, M=1.815199452, N=1.282417722, O=1.282417722, P=0.9867351615, Q=1.06786488, R=1.282417722, S=1.282417722, T=1.282417722, U=1.282417722, V=1.282417722, W=1.282417722, X=1.282417722, Y=1.282417722, Z=1.282417722, AA=1.282417722, AB=1.282417722, AC=1.282417722, AD=1.282417722, AE=1.282417722, AF=1.282417722, AG=2.136372, AH=2.136372, AI=1.5253, AJ=1.424248  fmt "$"#,##0.00
[79] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AJ  =I75/I78   <- as written in I79  fmt #,##0
        values: I=744706.2313, J=687003.8321, K=779777.1218, L=779777.1218, M=550903.648, N=779777.1218, O=779777.1218, P=1013443.16, Q=936448.0645, R=779777.1218, S=779777.1218, T=779777.1218, U=779777.1218, V=779777.1218, W=779777.1218, X=779777.1218, Y=779777.1218, Z=779777.1218, AA=779777.1218, AB=779777.1218, AC=779777.1218, AD=779777.1218, AE=779777.1218, AF=779777.1218, AG=468083.2739, AH=468083.2739, AI=655608.7327, AJ=702124.9108
[80] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.44, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25  fmt 0%
[81] E="Number of additional children receiving VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AJ  =I79*(1-I80)   <- as written in I81  fmt #,##0
        values: I=558529.6735, J=515252.8741, K=584832.8413, L=584832.8413, M=413177.736, N=584832.8413, O=436675.1882, P=760082.3699, Q=702336.0483, R=584832.8413, S=584832.8413, T=584832.8413, U=584832.8413, V=584832.8413, W=584832.8413, X=584832.8413, Y=584832.8413, Z=584832.8413, AA=584832.8413, AB=584832.8413, AC=584832.8413, AD=584832.8413, AE=584832.8413, AF=584832.8413, AG=351062.4554, AH=351062.4554, AI=491706.5495, AJ=526593.6831
[82] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=0.01543581269, J=0.007588106664, K=0.007795854829, L=0.006520100368, M=0.01278698548, N=0.003466406111, O=0.006879944324, P=0.01588123004, Q=0.01761109049, R=0.01411382925, S=0.00559969822, T=0.003966311828, U=0.008786834442, V=0.007377865941, W=0.009159672463, X=0.005616928291, Y=0.006577533704, Z=0.003893455107, AA=0.004793341674, AB=0.008795466362, AC=0.005790887862, AD=0.0035747515, AE=0.007691314662, AF=0.01541046111, AG=0.005588155257, AH=0.01592836593, AI=0.007467940526, AJ=0.005978099296  fmt 0.00%
[83] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=0.06418487839, J=0.1084006136, K=0.05252285309, L=0.09733968501, M=0.05933184692, N=0.06335750418, O=0.1214627135, P=0.07269667889, Q=0.1192188434, R=0.06094937633, S=0.0331203195, T=0.02574976582, U=0.04412402664, V=0.02934105639, W=0.05955477798, X=0.028786826, Y=0.0371011226, Z=0.03486095153, AA=0.03683074522, AB=0.05508425133, AC=0.03485718392, AD=0.02881675545, AE=0.04093717916, AF=0.07501954197, AG=0.07193930445, AH=0.1273199152, AI=0.1132996133, AJ=0.05693112903  fmt 0.0%
[84] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AJ  =I81*I82*I83   <- as written in I84  fmt #,##0
        values: I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=711.9540274, AI=416.0401757, AJ=179.2208638
[86] C="Initial cost-effectiveness estimate"
[87] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AJ  =I75/I84   <- as written in I87  fmt "$"#,##0
        values: I=1807.138866, J=2359.469728, K=4175.9587, L=2694.164007, M=3190.120214, N=7785.575937, O=2740.397617, P=1139.569018, Q=678.1470666, R=1987.715034, S=9219.53691, T=16742.02973, U=4410.224177, V=7898.811357, W=3134.524678, X=10574.88335, Y=7006.774081, Z=12597.77476, AA=9685.439982, AB=3529.245945, AC=8470.92418, AD=16598.82359, AE=5430.624251, AF=1479.034163, AG=7085.669895, AH=1404.585074, AI=2403.614022, AJ=5579.707512
[88] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AJ="-"
    H  entered values: H=118.73259  fmt 0
[89] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =((I84*$H88)/I75)/'Main CEA'!$H$94   <- as written in I89  fmt #,##0.0
        values: I=19.73032239, J=15.11162954, K=8.538262706, L=13.23432142, M=11.17683035, N=4.579678205, O=13.01104344, P=31.28852387, Q=52.57772862, R=17.93789946, S=3.867377807, T=2.129695922, U=8.084721093, V=4.514025063, W=11.37506834, X=3.371709291, Y=5.08870873, Z=2.830296074, AA=3.681343594, AB=10.10284718, AC=4.209154949, AD=2.148069846, AE=6.565623174, AF=24.10724061, AG=5.032048199, AH=25.38502872, AI=14.83409237, AJ=6.390197399
[91] C="Adjustments for other benefits"
[92] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=0.245176, J=0.245176, K=0.245176, L=0.245176, M=0.245176, N=0.245176, O=0.245176, P=0.245176, Q=0.245176, R=0.245176, S=0.245176, T=0.245176, U=0.245176, V=0.245176, W=0.245176, X=0.245176, Y=0.245176, Z=0.245176, AA=0.245176, AB=0.245176, AC=0.245176, AD=0.245176, AE=0.245176, AF=0.245176, AG=0.245176, AH=0.245176, AI=0.245176, AJ=0.245176  fmt 0%
[94] C="Percentage of program impact coming from different benefits"
[95] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I:AJ  =1-I96   <- as written in I95  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209
[96] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  =I92/(1*(1+I92))   <- as written in I96  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791
[98] C="Supplemental adjustments"
[99] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=0.665, J=0.665, K=0.665, L=0.665, M=0.665, N=0.665, O=0.665, P=0.665, Q=0.665, R=0.665, S=0.665, T=0.665, U=0.665, V=0.665, W=0.665, X=0.665, Y=0.665, Z=0.665, AA=0.665, AB=0.665, AC=0.665, AD=0.665, AE=0.665, AF=0.665, AG=0.665, AH=0.665, AI=0.665, AJ=0.665  fmt 0%
[100] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24  fmt 0%
[101] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=-0.01947325914, J=-0.02205386241, K=-0.03625298958, L=-0.0340203642, M=-0.02513471842, N=-0.07987834229, O=-0.03244141483, P=-0.01250016135, Q=-0.007809414554, R=-0.02353099696, S=-0.1091428556, T=-0.1981957392, U=-0.05220917985, V=-0.09350782321, W=-0.03710717552, X=-0.1251877375, Y=-0.08294769458, Z=-0.1491351599, AA=-0.1146583161, AB=-0.04177997056, AC=-0.1002806175, AD=-0.1965004343, AE=-0.0642888948, AF=-0.01750912369, AG=-0.04925154078, AH=-0.008135901999, AI=-0.01670719858, AJ=-0.03878379831  fmt 0%
[102] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=-0.2720680022, J=-0.3269725451, K=-0.3452941854, L=-0.1756309101, M=-0.3700125864, N=-0.2723292123, O=-0.2112519459, P=-0.338631384, Q=-0.2942304915, R=-0.236007944, S=-0.1851012218, T=-0.1321483894, U=-0.2189552563, V=-0.1943981611, W=-0.2279352451, X=-0.1755605769, Y=-0.2006774493, Z=-0.161320905, AA=-0.1818216059, AB=-0.2251566969, AC=-0.1903709064, AD=-0.1331564555, AE=-0.2117723881, AF=-0.2395886842, AG=-0.2409743249, AH=-0.4592342562, AI=-0.3460550169, AJ=-0.3344612777  fmt 0%
[104] C="Final cost-effectiveness estimate"
[105] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =I89/I95*(1+I100)*(1+I99)*(1+SUM(I101:I102))   <- as written in I105  fmt #,##0.0
        values: I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=21.30402807, AI=14.89433335, AJ=6.31059923
[107] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[109] C="Under-five mortality benefits"
[110] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AJ  entered values: I=39.1317301, J=27.04285898, K=14.8915108, L=29.49735708, M=17.90836614, N=8.36630151, O=27.75062122, P=59.55313095, Q=106.6234484, R=37.45730086, S=7.69721827, T=4.021906316, U=16.61717786, V=9.064919925, W=23.5764796, X=6.648846623, Y=10.28041384, Z=5.503721909, AA=7.303743623, AB=20.88564781, AC=8.420099498, AD=4.060768379, AE=13.40418543, AF=50.50586486, AG=8.97356899, AH=33.97061421, AI=25.05822288, AJ=10.88074928  fmt #,##0.0
[111] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=25.43094067, J=17.89733433, K=9.607043834, L=19.02979532, M=12.29934435, N=5.39739899, O=19.74586083, P=36.93647248, Q=66.76457587, R=24.16503846, S=4.965749568, T=2.594674966, U=10.7203331, V=5.848102604, W=15.21002644, X=4.289407691, Y=6.632261004, Z=3.550646966, AA=4.711905064, AB=13.47407505, AC=5.432105987, AD=2.619746266, AE=8.647517282, AF=32.5831317, AG=6.331369095, AH=23.96822237, AI=16.75695754, AJ=7.099776866  fmt #,##0.0
[112] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=17.73515928, J=11.86238779, K=6.415350344, L=12.36127906, M=8.487037605, N=3.434689071, O=11.93945433, P=25.85735889, Q=47.16515828, R=16.76903025, S=3.208088832, T=1.673926722, U=7.212618749, V=3.916648421, W=10.25629261, X=2.762642198, Y=4.359502635, Z=2.253059655, AA=3.035767636, AB=9.056434079, AC=3.559048229, AD=1.681237462, AE=5.753885172, AF=22.76037213, AG=4.098787119, AH=16.729289, AI=11.08727152, AJ=4.715594221  fmt #,##0.0
[113] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=4.195205948, J=4.807429103, K=1.291141343, L=4.657472318, M=1.829095709, N=0.9020072873, O=5.202152402, P=7.173038577, Q=18.7770397, R=3.848161122, S=0.264583422, T=0, U=1.071878312, V=0.1758658742, W=2.253490319, X=0.1314758179, Y=0.4731928249, Z=0.1797382834, AA=0.3386488598, AB=1.726648101, AC=0.2750098634, AD=0.08021516603, AE=0.7455484197, AF=6.514928813, AG=1.242492334, AH=7.142500475, AI=4.567484938, AJ=0.9903295781  fmt #,##0.0
[115] C="Adjustments for other benefits"
[116] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=18.92183801, J=13.31647403, K=7.148100792, L=14.15907925, M=9.151301336, N=4.015923385, O=13.32062544, P=27.48250479, Q=49.67604248, R=17.97994613, S=3.694755539, T=1.93056246, U=7.976441331, V=4.351268463, W=11.31698824, X=3.191524786, Y=4.934719874, Z=2.641851419, AA=3.505883069, AB=10.02535725, AC=4.041747054, AD=1.949216709, AE=6.434167076, AF=24.24341073, AG=4.710841881, AH=17.83350553, AI=12.46797907, AJ=5.282574069  fmt #,##0.0
[118] C="Supplemental adjustments"
[119] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=20.35014331, J=14.1319704, K=7.585848072, L=15.02617648, M=9.646544586, N=4.261857178, O=14.13637604, P=29.36126589, Q=52.36437323, R=19.20909258, S=3.868389966, T=2.048789454, U=8.578538939, V=4.64873021, W=12.01003678, X=3.364241326, Y=5.201773336, Z=2.78482115, AA=3.720582165, AB=11.5675684, AC=4.663493217, AD=2.262949875, AE=7.378114904, AF=27.80012827, AG=5.401963033, AH=20.57685227, AI=14.4747434, AJ=5.606077122  fmt #,##0.0
[120] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=17.26081946, J=12.14751199, K=6.520617987, L=12.91615067, M=8.347971277, N=3.663392979, O=12.15129897, P=25.07000395, Q=45.31532299, R=16.40160982, S=3.370418259, T=1.761091606, U=7.276244184, V=3.96930041, W=10.32354736, X=2.911362686, Y=4.501534618, Z=2.409941379, AA=3.198125609, AB=9.145299805, AC=3.686949765, AD=1.778108326, AE=5.869355621, AF=22.11524776, AG=4.189876607, AH=15.86132363, AI=11.08916308, AJ=4.698381749  fmt #,##0.0
[121] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=19.65398872, J=13.29245465, K=6.904591893, L=15.42347152, M=8.8789511, N=4.117876786, O=14.36077425, P=27.49951847, Q=51.67071678, R=18.90348291, S=3.916549732, T=2.12582403, U=8.537070536, V=4.684715904, W=11.92207719, X=3.435986503, Y=5.285705976, Z=2.866316948, AA=3.81374886, AB=10.51289311, AC=4.322554144, AD=2.150010461, AE=6.911057582, AF=25.6379575, AG=2.209719675, AH=12.77983375, AI=7.26919642, AJ=7.208663567  fmt #,##0.0
[123] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[125] C="Under-five mortality benefits"
[126] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AJ  entered values: I=11.24307171, J=7.953782052, K=4.22988439, L=8.378626718, M=5.628343644, N=2.376420273, O=7.882472175, P=15.76406407, Q=28.7250386, R=10.63962242, S=2.186369392, T=1.142409187, U=4.720054411, V=2.574860523, W=6.696821055, X=1.888582893, Y=2.920117549, Z=1.563314005, AA=2.07460422, AB=5.932499184, AC=2.391701414, AD=1.153447827, AE=3.807414538, AF=14.34602387, AG=2.968867352, AH=11.23903406, AI=7.49249189, AJ=3.16390582  fmt #,##0.0
[127] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=16.45531455, J=11.5806281, K=6.216322481, L=12.31339697, M=7.958399284, N=3.49243464, O=12.69376768, P=23.90007043, Q=43.20060791, R=15.63620136, S=3.213132074, T=1.678907331, U=6.936686122, V=3.784066391, W=9.841781815, X=2.775499094, Y=4.291463002, Z=2.297477448, AA=3.048879747, AB=8.718519147, AC=3.514892109, AD=1.695129937, AE=5.595452359, AF=21.08320287, AG=4.096768238, AH=15.50884977, AI=10.84273723, AJ=4.593973266  fmt #,##0.0
[128] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=27.62033003, J=20.18687045, K=10.87347516, L=21.63223836, M=13.57926017, N=6.31982789, O=20.4348353, P=40.22255827, Q=72.25300843, R=26.43766031, S=5.711963042, T=3.059245388, U=12.05691492, V=6.644314285, W=17.1426605, X=4.918850742, Y=7.56240253, Z=4.103787229, AA=5.464381745, AB=15.13911368, AC=6.207642259, AD=3.039160028, AE=9.821286759, AF=35.44648118, AG=7.297840479, AH=26.02333844, AI=19.00675118, AJ=8.17369665  fmt #,##0.0
[129] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=33.91124808, J=21.85195047, K=13.23419876, L=25.87484621, M=16.46186138, N=7.140891025, O=19.50807151, P=48.86632531, Q=74.11989355, R=32.53445312, S=7.011460684, T=3.734232084, U=14.79192071, V=8.265696089, W=20.50676191, X=6.179363439, Y=9.306125557, Z=5.032671936, AA=6.660094243, AB=18.12980506, AC=7.700276176, AD=3.770112803, AE=12.11516182, AF=42.92188394, AG=8.386823254, AH=24.91569933, AI=19.57493545, AJ=9.573185922  fmt #,##0.0
[131] C="Adjustments for other benefits"
[132] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=28.83327697, J=20.29176995, K=10.89234406, L=21.5757398, M=13.94484013, N=6.119502301, O=20.2980959, P=41.87810254, Q=75.69682664, R=27.39801315, S=5.630103679, T=2.941809464, U=12.15457727, V=6.630504324, W=17.24493446, X=4.863275864, Y=7.519573141, Z=4.025678353, AA=5.34229801, AB=15.27673485, AC=6.158852653, AD=2.970234985, AE=9.804445069, AF=36.94234015, AG=7.178425724, AH=27.17486556, AI=18.99882525, AJ=8.049636677  fmt #,##0.0
[134] C="Supplemental adjustments"
[135] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=24.79752562, J=17.64125165, K=9.418670425, L=18.65666207, M=11.99300138, N=5.262964569, O=17.55187629, P=36.01648615, Q=65.45546654, R=23.69121418, S=4.86838193, T=2.543798987, U=10.45331897, V=5.733433925, W=14.83118636, X=4.182570298, Y=6.467069553, Z=3.462210078, AA=4.594544419, AB=13.85252018, AC=5.555890067, AD=2.679443717, AE=8.844572525, AF=33.3256196, AG=6.475645127, AH=24.64141568, AI=17.22760871, AJ=6.922940876  fmt #,##0.0
[136] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=25.89122919, J=18.22126798, K=9.78092698, L=19.374226, M=12.52195691, N=5.495089469, O=18.22694846, P=37.60500592, Q=67.97298448, R=24.60241473, S=5.055627388, T=2.641637409, U=10.91436628, V=5.953950615, W=15.48532104, X=4.367044029, Y=6.752301927, Z=3.614912069, AA=4.797188414, AB=13.71794971, AC=5.530424648, AD=2.667162488, AE=8.804033432, AF=33.17287164, AG=6.542088036, AH=24.76592636, AI=17.31465814, AJ=7.336069749  fmt #,##0.0
[137] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AJ  entered values: I=29.1559106, J=21.78299562, K=11.97598477, L=19.8849314, M=15.69697116, N=6.323403065, O=19.37356282, P=45.07912449, Q=78.67967406, R=26.67832127, S=5.344458485, T=2.707019928, U=11.78166984, V=6.351379008, W=16.85238232, X=4.572633049, Y=7.246242124, Z=3.775011415, AA=5.05477711, AB=14.89177839, AC=5.876653458, AD=2.736220618, AE=9.440607267, AF=36.08677842, AG=6.066419881, AH=32.23561828, AI=18.638453, AJ=9.307644906  fmt #,##0.0
```
