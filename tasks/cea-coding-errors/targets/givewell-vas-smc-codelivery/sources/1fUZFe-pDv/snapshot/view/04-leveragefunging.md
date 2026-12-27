# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | R="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K:N="DRC" | O="Mozambique" | P:X="Nigeria" | Y="Togo" | Z="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall" | K="Haut-Katanga" | L="Haut-Lomami" | M="Lualaba" | N="Tanganyika" | O="Nampula" | P="Bauchi" | Q="Borno" | R="FCT (Abuja)" | S="Kebbi" | T="Kogi" | U="Nasarawa" | V="Oyo" | W="Plateau" | X="Sokoto" | Z="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:Z  ='Main CEA'!F191   <- as written in F4
        values: F=xbenchmark, H=-, I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:Z  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:Z  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.8872139, J=0.8943595, K=0.8943595, L=0.8943595, M=0.8943595, N=0.8943595, O=0.8943595, P=0.8604484, Q=0.8604484, R=0.8604484, S=0.8604484, T=0.8604484, U=0.8604484, V=0.8604484, W=0.8604484, X=0.8604484, Y=0.874083, Z=0.8943595
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:Z  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0.0081278, J=0, K=0, L=0, M=0, N=0, O=0, P=0.0384031, Q=0.0384031, R=0.0384031, S=0.0384031, T=0.0384031, U=0.0384031, V=0.0384031, W=0.0384031, X=0.0384031, Y=0.0244652, Z=0
[13] E="Percentage of total costs covered by domestic governments"
    F:Z  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.1046583, J=0.1056405, K=0.1056405, L=0.1056405, M=0.1056405, N=0.1056405, O=0.1056405, P=0.1011485, Q=0.1011485, R=0.1011485, S=0.1011485, T=0.1011485, U=0.1011485, V=0.1011485, W=0.1011485, X=0.1011485, Y=0.1014518, Z=0.1056405
[15] C="Total costs"
[16] E="Total spending by all contributors" | G="main"
    F,H:Z  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=1127123.91, J=1118118.609, K=1118118.609, L=1118118.609, M=1118118.609, N=1118118.609, O=1118118.609, P=1162184.74, Q=1162184.74, R=1162184.74, S=1162184.74, T=1162184.74, U=1162184.74, V=1162184.74, W=1162184.74, X=1162184.74, Y=1144056.114, Z=1118118.609
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:Z  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:Z  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=9161.037716, J=0, K=0, L=0, M=0, N=0, O=0, P=44631.49679, Q=44631.49679, R=44631.49679, S=44631.49679, T=44631.49679, U=44631.49679, V=44631.49679, W=44631.49679, X=44631.49679, Y=27989.56163, Z=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:Z  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=117962.8723, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=117553.2432, Q=117553.2432, R=117553.2432, S=117553.2432, T=117553.2432, U=117553.2432, V=117553.2432, W=117553.2432, X=117553.2432, Y=116066.552, Z=118118.6089
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | G="main"
    F,H:Z  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=1009161.038, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1044631.497, Q=1044631.497, R=1044631.497, S=1044631.497, T=1044631.497, U=1044631.497, V=1044631.497, W=1044631.497, X=1044631.497, Y=1027989.562, Z=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | G="main"
    F,H:Z  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=117962.8723, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=117553.2432, Q=117553.2432, R=117553.2432, S=117553.2432, T=117553.2432, U=117553.2432, V=117553.2432, W=117553.2432, X=117553.2432, Y=116066.552, Z=118118.6089
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:Z  =Inputs!F113   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[31] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:Z  =Inputs!F114   <- as written in F31
        values: F=%, G=input, H=-, I=0.5, J=0.45, K=0.15, L=0.15, M=0.15, N=0.15, O=0.2, P=0.2, Q=0.1, R=0.1, S=0.2, T=0.1, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.65, Z=0.3
[32] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:Z  =Inputs!F115   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:Z  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.5, J=0.55, K=0.85, L=0.85, M=0.85, N=0.85, O=0.8, P=0.8, Q=0.9, R=0.9, S=0.8, T=0.9, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.35, Z=0.7
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:Z  =Inputs!F118   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[37] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:Z  =Inputs!F119   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[38] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:Z  =I20/I24   <- as written in I38  fmt 0%
        values: I=0.009077874961, J=0, K=0, L=0, M=0, N=0, O=0, P=0.04272463249, Q=0.04272463249, R=0.04272463249, S=0.04272463249, T=0.04272463249, U=0.04272463249, V=0.04272463249, W=0.04272463249, X=0.04272463249, Y=0.0272274765, Z=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:Z  =Inputs!F120   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar (before final adjustments)" | G="main"
    F,H:Z  ='Main CEA'!F132   <- as written in F44
        values: F=UoV, H=-, I=0.09597330624, J=0.03198901947, K=0.02429802787, L=0.02893165693, M=0.02845045142, N=0.03999223143, O=0.03783600824, P=0.06899402471, Q=0.05315468732, R=0.04736698846, S=0.09664345995, T=0.06221571105, U=0.07269256903, V=0.07944297059, W=0.05149250531, X=0.09800923403, Y=0.06101563079, Z=0.0367163101
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:Z  ='Main CEA'!F161   <- as written in F45
        values: F=%, H=-0.08, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:Z  ='Main CEA'!F177   <- as written in F46
        values: F=%, H=-, I=0.191, J=0.241, K=0.281, L=0.281, M=0.281, N=0.281, O=0.281, P=0.341, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.291, Z=0.281
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =I44*(1+$H45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.1051598711, J=0.03652250331, K=0.02863571181, L=0.03409653632, M=0.03352942601, N=0.04713164459, O=0.04459049244, P=0.08511930817, Q=0.06557800084, R=0.058437601, S=0.1192309694, T=0.07675676704, U=0.08968227626, V=0.09801038168, W=0.06352733365, X=0.1209159522, Y=0.072469485, Z=0.04327090578
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:Z  ='Main CEA'!F143   <- as written in F50
        values: F=#, H=-, I=716.2636138, J=209.6057451, K=171.0531914, L=202.5186024, M=201.1195133, N=302.4089157, O=295.9174655, P=486.9231603, Q=353.9994316, R=322.9014666, S=643.4445646, T=429.6770769, U=478.8297788, V=494.4046191, W=341.4290564, X=687.3314607, Y=370.6204436, Z=276.6114652
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:Z  ='Main CEA'!F161   <- as written in F51
        values: F=%, H=-0.08, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:Z  ='Main CEA'!F202   <- as written in F52
        values: F=%, H=-, I=-0.198, J=-0.148, K=-0.108, L=-0.108, M=-0.108, N=-0.108, O=-0.108, P=-0.048, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.098, Z=-0.108
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:Z  =I50*(1+$H51)*(1+I52)   <- as written in I53  fmt 0
        values: I=528.4879448, J=164.2973672, K=140.373091, L=166.1948659, M=165.0467174, N=248.1688526, O=242.8417089, P=426.4667807, Q=310.0468622, R=282.8100205, S=563.5544875, T=376.3283711, U=419.3782735, V=433.0193416, W=299.0372247, X=601.9923865, Y=307.555669, Z=226.9984328
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments"
    F:Z  =Inputs!F123   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:Z  =Inputs!F124   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:Z  =I19   <- as written in I63  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I63*I47   <- as written in I64  fmt #,##0
        values: I=105159.8711, J=36522.50331, K=28635.71181, L=34096.53632, M=33529.42601, N=47131.64459, O=44590.49244, P=85119.30817, Q=65578.00084, R=58437.601, S=119230.9694, T=76756.76704, U=89682.27626, V=98010.38168, W=63527.33365, X=120915.9522, Y=72469.485, Z=43270.90578
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:Z  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=5057, Q=5057, R=5057, S=5057, T=5057, U=5057, V=5057, W=5057, X=5057, Y=5057, Z=5057
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I64-I65   <- as written in I66  fmt #,##0
        values: I=100102.8711, J=31465.50331, K=23578.71181, L=29039.53632, M=28472.42601, N=42074.64459, O=39533.49244, P=80062.30817, Q=60521.00084, R=53380.601, S=114173.9694, T=71699.76704, U=84625.27626, V=92953.38168, W=58470.33365, X=115858.9522, Y=67412.485, Z=38213.90578
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:Z  =-I66   <- as written in I67  fmt #,##0
        values: I=-100102.8711, J=-31465.50331, K=-23578.71181, L=-29039.53632, M=-28472.42601, N=-42074.64459, O=-39533.49244, P=-80062.30817, Q=-60521.00084, R=-53380.601, S=-114173.9694, T=-71699.76704, U=-84625.27626, V=-92953.38168, W=-58470.33365, X=-115858.9522, Y=-67412.485, Z=-38213.90578
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:Z  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:Z  =I19   <- as written in I73  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I73*I47   <- as written in I74  fmt #,##0
        values: I=105159.8711, J=36522.50331, K=28635.71181, L=34096.53632, M=33529.42601, N=47131.64459, O=44590.49244, P=85119.30817, Q=65578.00084, R=58437.601, S=119230.9694, T=76756.76704, U=89682.27626, V=98010.38168, W=63527.33365, X=120915.9522, Y=72469.485, Z=43270.90578
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:Z  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=15433, J=15433, K=15433, L=15433, M=15433, N=15433, O=15433, P=15433, Q=15433, R=15433, S=15433, T=15433, U=15433, V=15433, W=15433, X=15433, Y=15433, Z=15433
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I74-I75   <- as written in I76  fmt #,##0
        values: I=89726.87111, J=21089.50331, K=13202.71181, L=18663.53632, M=18096.42601, N=31698.64459, O=29157.49244, P=69686.30817, Q=50145.00084, R=43004.601, S=103797.9694, T=61323.76704, U=74249.27626, V=82577.38168, W=48094.33365, X=105482.9522, Y=57036.485, Z=27837.90578
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:Z  =-I76   <- as written in I77  fmt #,##0
        values: I=-89726.87111, J=-21089.50331, K=-13202.71181, L=-18663.53632, M=-18096.42601, N=-31698.64459, O=-29157.49244, P=-69686.30817, Q=-50145.00084, R=-43004.601, S=-103797.9694, T=-61323.76704, U=-74249.27626, V=-82577.38168, W=-48094.33365, X=-105482.9522, Y=-57036.485, Z=-27837.90578
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:Z  =F31   <- as written in F78
        values: F=%, H=-, I=0.5, J=0.45, K=0.15, L=0.15, M=0.15, N=0.15, O=0.2, P=0.2, Q=0.1, R=0.1, S=0.2, T=0.1, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.65, Z=0.3
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-44863.43555, J=-9490.27649, K=-1980.406771, L=-2799.530448, M=-2714.463902, N=-4754.796688, O=-5831.498487, P=-13937.26163, Q=-5014.500084, R=-4300.4601, S=-20759.59388, T=-6132.376704, U=-14849.85525, V=-16515.47634, W=-9618.866729, X=-21096.59044, Y=-37073.71525, Z=-8351.371733
[81] C="Scenario 3: The government would spend the same amount and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:Z  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=116892.0201, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=112530.8241, Q=112530.8241, R=112530.8241, S=112530.8241, T=112530.8241, U=112530.8241, V=112530.8241, W=112530.8241, X=112530.8241, Y=112906.3527, Z=118118.6089
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:Z  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=591.1229457, J=597.3258052, K=597.3258052, L=597.3258052, M=597.3258052, N=597.3258052, O=597.3258052, P=569.0683773, Q=569.0683773, R=569.0683773, S=569.0683773, T=569.0683773, U=569.0683773, V=569.0683773, W=569.0683773, X=569.0683773, Y=570.9674257, Z=597.3258052
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I84-I85   <- as written in I86  fmt #,##0
        values: I=591.1229457, J=597.3258052, K=597.3258052, L=597.3258052, M=597.3258052, N=597.3258052, O=597.3258052, P=569.0683773, Q=569.0683773, R=569.0683773, S=569.0683773, T=569.0683773, U=569.0683773, V=569.0683773, W=569.0683773, X=569.0683773, Y=570.9674257, Z=597.3258052
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:Z  =-I86   <- as written in I87  fmt #,##0
        values: I=-591.1229457, J=-597.3258052, K=-597.3258052, L=-597.3258052, M=-597.3258052, N=-597.3258052, O=-597.3258052, P=-569.0683773, Q=-569.0683773, R=-569.0683773, S=-569.0683773, T=-569.0683773, U=-569.0683773, V=-569.0683773, W=-569.0683773, X=-569.0683773, Y=-570.9674257, Z=-597.3258052
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:Z  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:Z  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:Z  =I21   <- as written in I93  fmt "$"#,##0
        values: I=117962.8723, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=117553.2432, Q=117553.2432, R=117553.2432, S=117553.2432, T=117553.2432, U=117553.2432, V=117553.2432, W=117553.2432, X=117553.2432, Y=116066.552, Z=118118.6089
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:Z  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=596.5382453, J=597.3258052, K=597.3258052, L=597.3258052, M=597.3258052, N=597.3258052, O=597.3258052, P=594.4667507, Q=594.4667507, R=594.4667507, S=594.4667507, T=594.4667507, U=594.4667507, V=594.4667507, W=594.4667507, X=594.4667507, Y=586.9485536, Z=597.3258052
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:Z  =I94-I95   <- as written in I96  fmt #,##0
        values: I=596.5382453, J=597.3258052, K=597.3258052, L=597.3258052, M=597.3258052, N=597.3258052, O=597.3258052, P=594.4667507, Q=594.4667507, R=594.4667507, S=594.4667507, T=594.4667507, U=594.4667507, V=594.4667507, W=594.4667507, X=594.4667507, Y=586.9485536, Z=597.3258052
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:Z  =-I96   <- as written in I97  fmt #,##0
        values: I=-596.5382453, J=-597.3258052, K=-597.3258052, L=-597.3258052, M=-597.3258052, N=-597.3258052, O=-597.3258052, P=-594.4667507, Q=-594.4667507, R=-594.4667507, S=-594.4667507, T=-594.4667507, U=-594.4667507, V=-594.4667507, W=-594.4667507, X=-594.4667507, Y=-586.9485536, Z=-597.3258052
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:Z  =F33   <- as written in F98
        values: F=%, H=-, I=0.5, J=0.55, K=0.85, L=0.85, M=0.85, N=0.85, O=0.8, P=0.8, Q=0.9, R=0.9, S=0.8, T=0.9, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.35, Z=0.7
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:Z  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-298.2691226, J=-328.5291929, K=-507.7269344, L=-507.7269344, M=-507.7269344, N=-507.7269344, O=-477.8606442, P=-475.5734006, Q=-535.0200756, R=-535.0200756, S=-475.5734006, T=-535.0200756, U=-475.5734006, V=-475.5734006, W=-475.5734006, X=-475.5734006, Y=-205.4319938, Z=-418.1280637
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:Z  =I19*I47   <- as written in I104  fmt #,##0
        values: I=105159.8711, J=36522.50331, K=28635.71181, L=34096.53632, M=33529.42601, N=47131.64459, O=44590.49244, P=85119.30817, Q=65578.00084, R=58437.601, S=119230.9694, T=76756.76704, U=89682.27626, V=98010.38168, W=63527.33365, X=120915.9522, Y=72469.485, Z=43270.90578
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:Z  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-298.2691226, J=-328.5291929, K=-507.7269344, L=-507.7269344, M=-507.7269344, N=-507.7269344, O=-477.8606442, P=-475.5734006, Q=-535.0200756, R=-535.0200756, S=-475.5734006, T=-535.0200756, U=-475.5734006, V=-475.5734006, W=-475.5734006, X=-475.5734006, Y=-205.4319938, Z=-418.1280637
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:Z  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-44863.43555, J=-9490.27649, K=-1980.406771, L=-2799.530448, M=-2714.463902, N=-4754.796688, O=-5831.498487, P=-13937.26163, Q=-5014.500084, R=-4300.4601, S=-20759.59388, T=-6132.376704, U=-14849.85525, V=-16515.47634, W=-9618.866729, X=-21096.59044, Y=-37073.71525, Z=-8351.371733
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:Z  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-45161.70468, J=-9818.805683, K=-2488.133706, L=-3307.257383, M=-3222.190836, N=-5262.523622, O=-6309.359131, P=-14412.83503, Q=-5549.52016, R=-4835.480175, S=-21235.16728, T=-6667.396779, U=-15325.42865, V=-16991.04974, W=-10094.44013, X=-21572.16384, Y=-37279.14725, Z=-8769.499797
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:Z  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=59998.16643, J=26703.69763, K=26147.5781, L=30789.27894, M=30307.23517, N=41869.12096, O=38281.1333, P=70706.47313, Q=60028.48068, R=53602.12082, S=97995.80213, T=70089.37026, U=74356.84761, V=81019.33194, W=53432.89352, X=99343.78837, Y=35190.33776, Z=34501.40598
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:Z  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.002836339751, J=-0.008995253969, K=-0.0177305505, L=-0.01489086544, M=-0.0151427267, N=-0.01077252744, O=-0.01071664873, P=-0.005587138932, Q=-0.008158529823, R=-0.009155407931, S=-0.003988673437, T=-0.006970331038, U=-0.005302869423, V=-0.004852275773, W=-0.007486122481, X=-0.003933090646, Y=-0.002834737873, Z=-0.009663030069
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:Z  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.426621249, J=-0.2598473716, K=-0.06915863606, L=-0.08210600695, M=-0.08095766091, N=-0.100883318, O=-0.1307789658, P=-0.1637379572, Q=-0.07646619323, R=-0.07359063388, S=-0.1741124306, T=-0.07989362945, U=-0.1655829432, V=-0.1685074178, W=-0.1514130403, X=-0.1744731779, Y=-0.5115769106, Z=-0.1930020087
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:Z  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.4294575887, J=-0.2688426256, K=-0.08688918656, L=-0.0969968724, M=-0.09610038761, N=-0.1116558454, O=-0.1414956146, P=-0.1693250961, Q=-0.08462472306, R=-0.08274604181, S=-0.178101104, T=-0.08686396049, U=-0.1708858126, V=-0.1733596936, W=-0.1588991628, X=-0.1784062686, Y=-0.5144116485, Z=-0.2026650388
[115] A="Leverage and funging adjustment for counterfactual impact estimates"
[117] C="Leverage and funging adjustment for counterfactual output estimates"
[118] E="Leverage and funging adjustment for counterfactual output estimates" | F="%" | G="calc" | H="-"
    I:Z  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I118  fmt 0%
        values: I=-0.4294575887, J=-0.2688426256, K=-0.08688918656, L=-0.0969968724, M=-0.09610038761, N=-0.1116558454, O=-0.1414956146, P=-0.1693250961, Q=-0.08462472306, R=-0.08274604181, S=-0.178101104, T=-0.08686396049, U=-0.1708858126, V=-0.1733596936, W=-0.1588991628, X=-0.1784062686, Y=-0.5144116485, Z=-0.2026650388
[120] C="Leverage and funging adjustment for counterfactual outcome estimates (lives saved)"
[121]
    E:Z  =Inputs!E73   <- as written in E121
        values: E=Value assigned to averting a malaria-att…, F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[122] E="Mortalities averted among people under age 5 by the counterfactual usage of leveraged funds, assuming they would have been spent on exclusively life-saving programs" | F="#" | G="calc" | H="-"
    I:Z  =-(I105/$H121)   <- as written in I122  fmt #,##0
        values: I=2.565698069, J=2.825993882, K=4.36744509, L=4.36744509, M=4.36744509, N=4.36744509, O=4.110536555, P=4.090861785, Q=4.602219508, R=4.602219508, S=4.090861785, T=4.602219508, U=4.090861785, V=4.090861785, W=4.090861785, X=4.090861785, Y=1.767117109, Z=3.596719486
[123] G="feed"
    E:F,H:Z  =E53   <- as written in E123
        values: E=Total lives saved (after supplemental ad…, F=#, H=-, I=528.4879448, J=164.2973672, K=140.373091, L=166.1948659, M=165.0467174, N=248.1688526, O=242.8417089, P=426.4667807, Q=310.0468622, R=282.8100205, S=563.5544875, T=376.3283711, U=419.3782735, V=433.0193416, W=299.0372247, X=601.9923865, Y=307.555669, Z=226.9984328
[124] E="Leverage adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:Z  =((I123-I122)/I123)-1   <- as written in I124  fmt 0%
        values: I=-0.00485479015, J=-0.01720048184, K=-0.03111312189, L=-0.02627906143, M=-0.02646187188, N=-0.0175986835, O=-0.01692681449, P=-0.009592451207, Q=-0.0148436255, R=-0.01627318403, S=-0.007259035064, T=-0.01222926535, U=-0.009754586835, V=-0.009447295749, W=-0.01368010885, X=-0.006795537413, Y=-0.005745682123, Z=-0.01584468862
[125] E="Funging adjustment for counterfactual outcome estimates" | G="feed"
    F,H  =F118   <- as written in F125  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:Z  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78))/I104   <- as written in I125  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.426621249, J=-0.2598473716, K=-0.06915863606, L=-0.08210600695, M=-0.08095766091, N=-0.100883318, O=-0.1307789658, P=-0.1637379572, Q=-0.07646619323, R=-0.07359063388, S=-0.1741124306, T=-0.07989362945, U=-0.1655829432, V=-0.1685074178, W=-0.1514130403, X=-0.1744731779, Y=-0.5115769106, Z=-0.1930020087
[126] E="Leverage and funging adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:Z  =SUM(I124:I125)   <- as written in I126  fmt 0%
        values: I=-0.4314760391, J=-0.2770478534, K=-0.1002717579, L=-0.1083850684, M=-0.1074195328, N=-0.1184820015, O=-0.1477057803, P=-0.1733304084, Q=-0.09130981873, R=-0.0898638179, S=-0.1813714656, T=-0.0921228948, U=-0.17533753, V=-0.1779547136, W=-0.1650931491, X=-0.1812687153, Y=-0.5173225927, Z=-0.2088466973
```
