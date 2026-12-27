# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AO  ='Main CEA'!F153   <- as written in F4
        values: F=xcash, H=-, I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AO  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AO  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.53, J=0.74, K=0.71, L=0.68, M=0.75, N=0.71, O=0.71, P=0.63, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.71, W=0.7, X=0.72, Y=0.7, Z=0.7, AA=0.67, AB=0.7, AC=0.7, AD=0.7, AE=0.71, AF=0.7, AG=0.7, AH=0.7, AI=0.7, AJ=0.7, AK=0.68, AL=0.7, AM=0.7, AN=0.7, AO=0.7
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    F:AO  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0.05, J=0.06, K=0.09, L=0.12, M=0.05, N=0.09, O=0.09, P=0.17, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.09, W=0.1, X=0.08, Y=0.1, Z=0.1, AA=0.13, AB=0.1, AC=0.1, AD=0.1, AE=0.09, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.12, AL=0, AM=0, AN=0, AO=0
[13] E="Percentage of total costs covered by other philanthropic actors"
    F:AO  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.08, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[14] E="Percentage of total costs covered by domestic governments (financial contributions)"
    F:AO  =Inputs!F14   <- as written in F14
        values: F=%, G=input, H=-, I=0.15, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)"
    F:AO  =Inputs!F15   <- as written in F15
        values: F=%, G=input, H=-, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.2, AG=0.2, AH=0.2, AI=0.2, AJ=0.2, AK=0.2, AL=0.3, AM=0.3, AN=0.3, AO=0.3
[17] C="Total costs"
[18] E="Total spending by all contributors" | G="main"
    F,H:AO  ='Main CEA'!F19   <- as written in F18
        values: F=$, H=-, I=1886792.453, J=1351351.351, K=1408450.704, L=1470588.235, M=1333333.333, N=1408450.704, O=1408450.704, P=1587301.587, Q=1428571.429, R=1428571.429, S=1428571.429, T=1428571.429, U=1428571.429, V=1408450.704, W=1428571.429, X=1388888.889, Y=1428571.429, Z=1428571.429, AA=1492537.313, AB=1428571.429, AC=1428571.429, AD=1428571.429, AE=1408450.704, AF=1428571.429, AG=1428571.429, AH=1428571.429, AI=1428571.429, AJ=1428571.429, AK=1470588.235, AL=1428571.429, AM=1428571.429, AN=1428571.429, AO=1428571.429
[20] C="Total spending attributable to different actors"
[21] E="Total spending contributed by grantee" | G="main"
    F,H:AO  ='Main CEA'!F22   <- as written in F21
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[22] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | G="main"
    F,H:AO  ='Main CEA'!F23   <- as written in F22
        values: F=$, H=-, I=94339.62264, J=81081.08108, K=126760.5634, L=176470.5882, M=66666.66667, N=126760.5634, O=126760.5634, P=269841.2698, Q=142857.1429, R=142857.1429, S=142857.1429, T=142857.1429, U=142857.1429, V=126760.5634, W=142857.1429, X=111111.1111, Y=142857.1429, Z=142857.1429, AA=194029.8507, AB=142857.1429, AC=142857.1429, AD=142857.1429, AE=126760.5634, AF=142857.1429, AG=142857.1429, AH=142857.1429, AI=142857.1429, AJ=142857.1429, AK=176470.5882, AL=0, AM=0, AN=0, AO=0
[23] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AO  ='Main CEA'!F24   <- as written in F23
        values: F=$, H=-, I=150943.3962, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[24] E="Total spending contributed by domestic governments (financial contributions)" | G="main"
    F,H:AO  ='Main CEA'!F25   <- as written in F24
        values: F=$, H=-, I=283018.8679, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[25] E="Total spending contributed by domestic governments (in-kind contributions)" | G="main"
    F,H:AO  ='Main CEA'!F26   <- as written in F25
        values: F=$, H=-, I=377358.4906, J=270270.2703, K=281690.1408, L=294117.6471, M=266666.6667, N=281690.1408, O=281690.1408, P=317460.3175, Q=285714.2857, R=285714.2857, S=285714.2857, T=285714.2857, U=285714.2857, V=281690.1408, W=285714.2857, X=277777.7778, Y=285714.2857, Z=285714.2857, AA=298507.4627, AB=285714.2857, AC=285714.2857, AD=285714.2857, AE=281690.1408, AF=285714.2857, AG=285714.2857, AH=285714.2857, AI=285714.2857, AJ=285714.2857, AK=294117.6471, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[27] C="Upstream / downstream spending"
[28] G="main"
    E:F,H:AO  ='Main CEA'!E29   <- as written in E28
        values: E=Total spending causally upstream of dona…, F=$, H=-, I=1433962.264, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[29] G="main"
    E:F,H:AO  ='Main CEA'!E30   <- as written in E29
        values: E=Total spending causally downstream of do…, F=$, H=-, I=471698.1132, J=351351.3514, K=408450.7042, L=470588.2353, M=333333.3333, N=408450.7042, O=408450.7042, P=587301.5873, Q=428571.4286, R=428571.4286, S=428571.4286, T=428571.4286, U=428571.4286, V=408450.7042, W=428571.4286, X=388888.8889, Y=428571.4286, Z=428571.4286, AA=492537.3134, AB=428571.4286, AC=428571.4286, AD=428571.4286, AE=408450.7042, AF=428571.4286, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286, AK=470588.2353, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[31] A="Counterfactual funding scenarios"
[33] C="Probability of scenarios in the absence of philanthropic funding"
[34] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AO  =Inputs!F217   <- as written in F34
        values: F=%, G=input, H=-, I=0.25, J=0.1, K=0.1, L=0.1, M=0.1, N=0.05, O=0.1, P=0.1, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AF=0.05, AG=0.05, AH=0.05, AI=0.05, AJ=0.05, AK=0.05, AL=0.1, AM=0.1, AN=0.1, AO=0.1
[35] E="Scenario 2: Other philanthropic actors would replace the grantee's costs"
    F:AO  =Inputs!F218   <- as written in F35
        values: F=%, G=input, H=-, I=0.3, J=0.2, K=0.15, L=0.25, M=0.2, N=0.305, O=0.3, P=0.3, Q=0.15, R=0.2, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.2, AA=0.2, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.2, AG=0.2, AH=0.2, AI=0.15, AJ=0.15, AK=0.2, AL=0.405, AM=0.65, AN=0.405, AO=0.405
[36] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | H="-"
    F:G,I:AO  =Inputs!F219   <- as written in F36
        values: F=%, G=input, I=0.45, J=0.7, K=0.75, L=0.65, M=0.7, N=0.645, O=0.6, P=0.6, Q=0.8, R=0.75, S=0.8, T=0.8, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.75, AA=0.75, AB=0.8, AC=0.8, AD=0.8, AE=0.8, AF=0.75, AG=0.75, AH=0.75, AI=0.8, AJ=0.8, AK=0.75, AL=0.495, AM=0.25, AN=0.495, AO=0.495
[37] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AO  =1-SUM(I34:I36)   <- as written in I37  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[39] C="Proportion of the program that would still occur in each scenario"
[40] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AO  =Inputs!F222   <- as written in F40
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[41] E="Scenario 2: Other philanthropic actors would replace the grantee's costs"
    F:AO  =Inputs!F223   <- as written in F41
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[42] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AO  =IF($H8="-",((I28-I8)/I28),(I28-$H8)/I28)   <- as written in I42  fmt 0%
        values: I=0.3026315789, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[43] E="Scenario 4: Distributions would go unfunded"
    F:AJ,AL:AO  =Inputs!F224   <- as written in F43
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AL=-, AM=-, AN=-, AO=-
    AK  EMPTY (no value, no formula)
[45] A="Value of spending"
[47] C="Cost-effectiveness of the program (before leverage and funging)"
[48] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:AO  ='Main CEA'!F95   <- as written in F48
        values: F=UoV, H=-, I=0.02779609164, J=0.02696320223, K=0.01720280797, L=0.1006228396, M=0.03582430325, N=0.03795004822, O=0.06761364954, P=0.3283091085, Q=0.024993705, R=0.01102047315, S=0.004921202223, T=0.01062523013, U=0.007199435108, V=0.01126209353, W=0.008435380646, X=0.0079086945, Y=0.009283706615, Z=0.01187018746, AA=0.02295265483, AB=0.006784187561, AC=0.005313647076, AD=0.01250416154, AE=0.0349506584, AF=0.03354911662, AG=0.03157436998, AH=0.01224820163, AI=0.1198074824, AJ=0.07981410259, AK=0.007352984805, AL=0.01528175033, AM=0.135652249, AN=0.02151231041, AO=0.02194373745
[49] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AO  ='Main CEA'!F124   <- as written in F49
        values: F=%, H=-, I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[50] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AO  ='Main CEA'!F139   <- as written in F50
        values: F=%, H=-, I=0.565, J=0.565, K=0.565, L=0.565, M=0.565, N=0.565, O=0.565, P=0.565, Q=0.565, R=0.565, S=0.565, T=0.565, U=0.565, V=0.565, W=0.565, X=0.565, Y=0.565, Z=0.565, AA=0.565, AB=0.565, AC=0.565, AD=0.565, AE=0.565, AF=0.565, AG=0.565, AH=0.565, AI=0.565, AJ=0.565, AK=0.565, AL=0.385, AM=0.385, AN=0.385, AO=0.385
[51] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AO  =I48*(1+I49)*(1+I50)   <- as written in I51  fmt #,##0.000
        values: I=0.04176084808, J=0.03628977389, K=0.02449937897, L=0.1511757542, M=0.05214048217, N=0.05701615244, O=0.09311751814, P=0.4418712291, Q=0.03363902756, R=0.01483245481, S=0.006623446072, T=0.01430049723, U=0.009689719712, V=0.01515765168, W=0.01135317881, X=0.01064431193, Y=0.01249494073, Z=0.0159760853, AA=0.03089197814, AB=0.009130838038, AC=0.007151637599, AD=0.01682935101, AE=0.04704009114, AF=0.04515375607, AG=0.04249594455, AH=0.01648485458, AI=0.1612488905, AJ=0.1074218007, AK=0.009896382249, AL=0.01608557039, AM=0.1427875573, AN=0.02264385794, AO=0.02309797804
[53] C="Lives saved by the program (before leverage and funging)"
[54] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AO  ='Main CEA'!F105   <- as written in F54
        values: F=#, H=-, I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[55]
    E  ='Main CEA'!D124   <- as written in E55  (pattern 1 of 2 in this row)
        values: E=Total supplemental grantee-level adjustm…
    F:AO  ='Main CEA'!F124   <- as written in F55  (pattern 2 of 2 in this row)
        values: F=%, G=calc, H=-, I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[56] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AO  ='Main CEA'!F164   <- as written in F56
        values: F=%, H=-, I=-0.085, J=-0.085, K=-0.085, L=-0.085, M=-0.085, N=-0.085, O=-0.085, P=-0.085, Q=-0.085, R=-0.085, S=-0.085, T=-0.085, U=-0.085, V=-0.085, W=-0.085, X=-0.085, Y=-0.085, Z=-0.085, AA=-0.085, AB=-0.085, AC=-0.085, AD=-0.085, AE=-0.085, AF=-0.085, AG=-0.085, AH=-0.085, AI=-0.085, AJ=-0.085, AK=-0.085, AL=-0.085, AM=-0.085, AN=-0.085, AO=-0.085
[57] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AO  =I54*(1+I55)*(1+I56)   <- as written in I57  fmt 0
        values: I=165.1487836, J=143.5126988, K=96.88602652, L=597.8444658, M=206.196416, N=225.4778974, O=368.2455112, P=1747.438075, Q=133.0299727, R=58.6568995, S=26.19329137, T=56.55320306, U=38.31927504, V=59.94293341, W=44.89764352, X=42.0943359, Y=49.41289168, Z=63.17953717, AA=122.1664034, AB=36.10910372, AC=28.28209445, AD=66.55388899, AE=186.0262468, AF=178.5664858, AG=168.0558195, AH=65.19153239, AI=637.6800123, AJ=424.8136837, AK=39.13654931, AL=71.87984028, AM=638.0592396, AN=101.1861471, AO=103.2154242
[59] C="Counterfactual value of spending from other actors"
[60] E="Counterfactual value per dollar spent by domestic governments on VAS programs"
    F:AO  =Inputs!F227   <- as written in F60
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=, AL=-, AM=-, AN=-, AO=-
[61] E="Counterfactual value per dollar spent by Nutrition International"
    F:AO  =Inputs!F228   <- as written in F61
        values: F=UoV, G=input, H=0.0056391, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=, AL=-, AM=-, AN=-, AO=-
[62] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns"
    F:AO  =Inputs!F229   <- as written in F62
        values: F=UoV, G=input, H=-, I=0.01231, J=0.01231, K=0.01231, L=0.01231, M=0.01231, N=0.01231, O=0.0056391, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391, AG=0.0056391, AH=0.0056391, AI=0.0056391, AJ=0.0056391, AK=0.0056391, AL=0.01231, AM=0.01231, AN=0.01231, AO=0.0056391
[64] A="Value generated across different counterfactual scenarios" [note]
[66] C="Scenario 1: Domestic governments would replace the grantee's spending"
[67] D="Hypothetical impact of shifting government spending"
[68] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I21   <- as written in I68  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[69] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I68*I51   <- as written in I69  fmt #,##0
        values: I=41760.84808, J=36289.77389, K=24499.37897, L=151175.7542, M=52140.48217, N=57016.15244, O=93117.51814, P=441871.2291, Q=33639.02756, R=14832.45481, S=6623.446072, T=14300.49723, U=9689.719712, V=15157.65168, W=11353.17881, X=10644.31193, Y=12494.94073, Z=15976.0853, AA=30891.97814, AB=9130.838038, AC=7151.637599, AD=16829.35101, AE=47040.09114, AF=45153.75607, AG=42495.94455, AH=16484.85458, AI=161248.8905, AJ=107421.8007, AK=9896.382249, AL=16085.57039, AM=142787.5573, AN=22643.85794, AO=23097.97804
[70] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AO  =I68*$H60   <- as written in I70  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=5057, Q=5057, R=5057, S=5057, T=5057, U=5057, V=5057, W=5057, X=5057, Y=5057, Z=5057, AA=5057, AB=5057, AC=5057, AD=5057, AE=5057, AF=5057, AG=5057, AH=5057, AI=5057, AJ=5057, AK=5057, AL=5057, AM=5057, AN=5057, AO=5057
[71] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I69-I70   <- as written in I71  fmt #,##0
        values: I=36703.84808, J=31232.77389, K=19442.37897, L=146118.7542, M=47083.48217, N=51959.15244, O=88060.51814, P=436814.2291, Q=28582.02756, R=9775.454809, S=1566.446072, T=9243.49723, U=4632.719712, V=10100.65168, W=6296.178811, X=5587.311928, Y=7437.940733, Z=10919.0853, AA=25834.97814, AB=4073.838038, AC=2094.637599, AD=11772.35101, AE=41983.09114, AF=40096.75607, AG=37438.94455, AH=11427.85458, AI=156191.8905, AJ=102364.8007, AK=4839.382249, AL=11028.57039, AM=137730.5573, AN=17586.85794, AO=18040.97804
[72] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AO  =-I71   <- as written in I72  fmt #,##0
        values: I=-36703.84808, J=-31232.77389, K=-19442.37897, L=-146118.7542, M=-47083.48217, N=-51959.15244, O=-88060.51814, P=-436814.2291, Q=-28582.02756, R=-9775.454809, S=-1566.446072, T=-9243.49723, U=-4632.719712, V=-10100.65168, W=-6296.178811, X=-5587.311928, Y=-7437.940733, Z=-10919.0853, AA=-25834.97814, AB=-4073.838038, AC=-2094.637599, AD=-11772.35101, AE=-41983.09114, AF=-40096.75607, AG=-37438.94455, AH=-11427.85458, AI=-156191.8905, AJ=-102364.8007, AK=-4839.382249, AL=-11028.57039, AM=-137730.5573, AN=-17586.85794, AO=-18040.97804
[73] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AO  =F34   <- as written in F73
        values: F=%, H=-, I=0.25, J=0.1, K=0.1, L=0.1, M=0.1, N=0.05, O=0.1, P=0.1, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AF=0.05, AG=0.05, AH=0.05, AI=0.05, AJ=0.05, AK=0.05, AL=0.1, AM=0.1, AN=0.1, AO=0.1
[74] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I72*I73   <- as written in I74  fmt #,##0
        values: I=-9175.962021, J=-3123.277389, K=-1944.237897, L=-14611.87542, M=-4708.348217, N=-2597.957622, O=-8806.051814, P=-43681.42291, Q=-1429.101378, R=-488.7727405, S=-78.32230358, T=-462.1748615, U=-231.6359856, V=-505.0325838, W=-314.8089406, X=-279.3655964, Y=-371.8970367, Z=-545.9542651, AA=-1291.748907, AB=-203.6919019, AC=-104.73188, AD=-588.6175505, AE=-2099.154557, AF=-2004.837803, AG=-1871.947228, AH=-571.3927288, AI=-7809.594527, AJ=-5118.240034, AK=-241.9691125, AL=-1102.857039, AM=-13773.05573, AN=-1758.685794, AO=-1804.097804
[76] C="Scenario 2: Other philanthropic actors would replace the grantee's spending"
[77] D="Hypothetical impact of shifting other philanthropic actors' spending"
[78] E="Amount of spending other philanthropic actors would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I21   <- as written in I78  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[79] E="Value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I78*I51   <- as written in I79  fmt #,##0
        values: I=41760.84808, J=36289.77389, K=24499.37897, L=151175.7542, M=52140.48217, N=57016.15244, O=93117.51814, P=441871.2291, Q=33639.02756, R=14832.45481, S=6623.446072, T=14300.49723, U=9689.719712, V=15157.65168, W=11353.17881, X=10644.31193, Y=12494.94073, Z=15976.0853, AA=30891.97814, AB=9130.838038, AC=7151.637599, AD=16829.35101, AE=47040.09114, AF=45153.75607, AG=42495.94455, AH=16484.85458, AI=161248.8905, AJ=107421.8007, AK=9896.382249, AL=16085.57039, AM=142787.5573, AN=22643.85794, AO=23097.97804
[80] E="Value lost by shifting spending away from programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AO  =I78*I62   <- as written in I80  fmt #,##0
        values: I=12310, J=12310, K=12310, L=12310, M=12310, N=12310, O=5639.1, P=5639.1, Q=5639.1, R=5639.1, S=5639.1, T=5639.1, U=5639.1, V=5639.1, W=5639.1, X=5639.1, Y=5639.1, Z=5639.1, AA=5639.1, AB=5639.1, AC=5639.1, AD=5639.1, AE=5639.1, AF=5639.1, AG=5639.1, AH=5639.1, AI=5639.1, AJ=5639.1, AK=5639.1, AL=12310, AM=12310, AN=12310, AO=5639.1
[81] E="Net value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I79-I80   <- as written in I81  fmt #,##0
        values: I=29450.84808, J=23979.77389, K=12189.37897, L=138865.7542, M=39830.48217, N=44706.15244, O=87478.41814, P=436232.1291, Q=27999.92756, R=9193.354809, S=984.3460716, T=8661.39723, U=4050.619712, V=9518.551675, W=5714.078811, X=5005.211928, Y=6855.840733, Z=10336.9853, AA=25252.87814, AB=3491.738038, AC=1512.537599, AD=11190.25101, AE=41400.99114, AF=39514.65607, AG=36856.84455, AH=10845.75458, AI=155609.7905, AJ=101782.7007, AK=4257.282249, AL=3775.570393, AM=130477.5573, AN=10333.85794, AO=17458.87804
[82] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AO  =-I81   <- as written in I82  fmt #,##0
        values: I=-29450.84808, J=-23979.77389, K=-12189.37897, L=-138865.7542, M=-39830.48217, N=-44706.15244, O=-87478.41814, P=-436232.1291, Q=-27999.92756, R=-9193.354809, S=-984.3460716, T=-8661.39723, U=-4050.619712, V=-9518.551675, W=-5714.078811, X=-5005.211928, Y=-6855.840733, Z=-10336.9853, AA=-25252.87814, AB=-3491.738038, AC=-1512.537599, AD=-11190.25101, AE=-41400.99114, AF=-39514.65607, AG=-36856.84455, AH=-10845.75458, AI=-155609.7905, AJ=-101782.7007, AK=-4257.282249, AL=-3775.570393, AM=-130477.5573, AN=-10333.85794, AO=-17458.87804
[83] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AO  =F35   <- as written in F83
        values: F=%, H=-, I=0.3, J=0.2, K=0.15, L=0.25, M=0.2, N=0.305, O=0.3, P=0.3, Q=0.15, R=0.2, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.2, AA=0.2, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.2, AG=0.2, AH=0.2, AI=0.15, AJ=0.15, AK=0.2, AL=0.405, AM=0.65, AN=0.405, AO=0.405
[84] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I82*I83   <- as written in I84  fmt #,##0
        values: I=-8835.254425, J=-4795.954777, K=-1828.406845, L=-34716.43856, M=-7966.096434, N=-13635.3765, O=-26243.52544, P=-130869.6387, Q=-4199.989133, R=-1838.670962, S=-147.6519107, T=-1299.209584, U=-607.5929569, V=-1427.782751, W=-857.1118217, X=-750.7817892, Y=-1028.37611, Z=-2067.39706, AA=-5050.575628, AB=-523.7607057, AC=-226.8806399, AD=-1678.537652, AE=-6210.148671, AF=-7902.931213, AG=-7371.368911, AH=-2169.150915, AI=-23341.46858, AJ=-15267.4051, AK=-851.4564498, AL=-1529.106009, AM=-84810.41225, AN=-4185.212465, AO=-7070.845606
[86] C="Scenario 3: Other actors would spend the same amount and the program would be smaller"
[87] D="Hypothetical impact of shifting government spending"
[88] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I25*(1-I42)   <- as written in I88  fmt "$"#,##0
        values: I=263157.8947, J=270270.2703, K=281690.1408, L=294117.6471, M=266666.6667, N=281690.1408, O=281690.1408, P=317460.3175, Q=285714.2857, R=285714.2857, S=285714.2857, T=285714.2857, U=285714.2857, V=281690.1408, W=285714.2857, X=277777.7778, Y=285714.2857, Z=285714.2857, AA=298507.4627, AB=285714.2857, AC=285714.2857, AD=285714.2857, AE=281690.1408, AF=285714.2857, AG=285714.2857, AH=285714.2857, AI=285714.2857, AJ=285714.2857, AK=294117.6471, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[89] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AO  =I88*$H60   <- as written in I89  fmt #,##0
        values: I=1330.789474, J=1366.756757, K=1424.507042, L=1487.352941, M=1348.533333, N=1424.507042, O=1424.507042, P=1605.396825, Q=1444.857143, R=1444.857143, S=1444.857143, T=1444.857143, U=1444.857143, V=1424.507042, W=1444.857143, X=1404.722222, Y=1444.857143, Z=1444.857143, AA=1509.552239, AB=1444.857143, AC=1444.857143, AD=1444.857143, AE=1424.507042, AF=1444.857143, AG=1444.857143, AH=1444.857143, AI=1444.857143, AJ=1444.857143, AK=1487.352941, AL=2167.285714, AM=2167.285714, AN=2167.285714, AO=2167.285714
[90] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt #,##0
[91] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I89-I90   <- as written in I91  fmt #,##0
        values: I=1330.789474, J=1366.756757, K=1424.507042, L=1487.352941, M=1348.533333, N=1424.507042, O=1424.507042, P=1605.396825, Q=1444.857143, R=1444.857143, S=1444.857143, T=1444.857143, U=1444.857143, V=1424.507042, W=1444.857143, X=1404.722222, Y=1444.857143, Z=1444.857143, AA=1509.552239, AB=1444.857143, AC=1444.857143, AD=1444.857143, AE=1424.507042, AF=1444.857143, AG=1444.857143, AH=1444.857143, AI=1444.857143, AJ=1444.857143, AK=1487.352941, AL=2167.285714, AM=2167.285714, AN=2167.285714, AO=2167.285714
[92] D="Hypothetical impact of shifting Nutrition International's spending"
[93] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I22*(1-I42)   <- as written in I93  fmt "$"#,##0
        values: I=65789.47368, J=81081.08108, K=126760.5634, L=176470.5882, M=66666.66667, N=126760.5634, O=126760.5634, P=269841.2698, Q=142857.1429, R=142857.1429, S=142857.1429, T=142857.1429, U=142857.1429, V=126760.5634, W=142857.1429, X=111111.1111, Y=142857.1429, Z=142857.1429, AA=194029.8507, AB=142857.1429, AC=142857.1429, AD=142857.1429, AE=126760.5634, AF=142857.1429, AG=142857.1429, AH=142857.1429, AI=142857.1429, AJ=142857.1429, AK=176470.5882, AL=0, AM=0, AN=0, AO=0
[94] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AO  =I93*$H61   <- as written in I94  fmt #,##0
        values: I=370.9934211, J=457.2243243, K=714.815493, L=995.1352941, M=375.94, N=714.815493, O=714.815493, P=1521.661905, Q=805.5857143, R=805.5857143, S=805.5857143, T=805.5857143, U=805.5857143, V=714.815493, W=805.5857143, X=626.5666667, Y=805.5857143, Z=805.5857143, AA=1094.153731, AB=805.5857143, AC=805.5857143, AD=805.5857143, AE=714.815493, AF=805.5857143, AG=805.5857143, AH=805.5857143, AI=805.5857143, AJ=805.5857143, AK=995.1352941, AL=0, AM=0, AN=0, AO=0
[95] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt #,##0
[96] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I94-I95   <- as written in I96  fmt #,##0
        values: I=370.9934211, J=457.2243243, K=714.815493, L=995.1352941, M=375.94, N=714.815493, O=714.815493, P=1521.661905, Q=805.5857143, R=805.5857143, S=805.5857143, T=805.5857143, U=805.5857143, V=714.815493, W=805.5857143, X=626.5666667, Y=805.5857143, Z=805.5857143, AA=1094.153731, AB=805.5857143, AC=805.5857143, AD=805.5857143, AE=714.815493, AF=805.5857143, AG=805.5857143, AH=805.5857143, AI=805.5857143, AJ=805.5857143, AK=995.1352941, AL=0, AM=0, AN=0, AO=0
[97] D="Overall impact of shifting spending"
[98] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AO  =-SUM(I91,I96)   <- as written in I98  fmt #,##0
        values: I=-1701.782895, J=-1823.981081, K=-2139.322535, L=-2482.488235, M=-1724.473333, N=-2139.322535, O=-2139.322535, P=-3127.05873, Q=-2250.442857, R=-2250.442857, S=-2250.442857, T=-2250.442857, U=-2250.442857, V=-2139.322535, W=-2250.442857, X=-2031.288889, Y=-2250.442857, Z=-2250.442857, AA=-2603.70597, AB=-2250.442857, AC=-2250.442857, AD=-2250.442857, AE=-2139.322535, AF=-2250.442857, AG=-2250.442857, AH=-2250.442857, AI=-2250.442857, AJ=-2250.442857, AK=-2482.488235, AL=-2167.285714, AM=-2167.285714, AN=-2167.285714, AO=-2167.285714
[99] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AO  =F36   <- as written in F99
        values: F=%, H=-, I=0.45, J=0.7, K=0.75, L=0.65, M=0.7, N=0.645, O=0.6, P=0.6, Q=0.8, R=0.75, S=0.8, T=0.8, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.75, AA=0.75, AB=0.8, AC=0.8, AD=0.8, AE=0.8, AF=0.75, AG=0.75, AH=0.75, AI=0.8, AJ=0.8, AK=0.75, AL=0.495, AM=0.25, AN=0.495, AO=0.495
[100] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AO  =I98*I99   <- as written in I100  fmt #,##0
        values: I=-765.8023026, J=-1276.786757, K=-1604.491901, L=-1613.617353, M=-1207.131333, N=-1379.863035, O=-1283.593521, P=-1876.235238, Q=-1800.354286, R=-1687.832143, S=-1800.354286, T=-1800.354286, U=-1800.354286, V=-1711.458028, W=-1800.354286, X=-1625.031111, Y=-1800.354286, Z=-1687.832143, AA=-1952.779478, AB=-1800.354286, AC=-1800.354286, AD=-1800.354286, AE=-1711.458028, AF=-1687.832143, AG=-1687.832143, AH=-1687.832143, AI=-1800.354286, AJ=-1800.354286, AK=-1861.866176, AL=-1072.806429, AM=-541.8214286, AN=-1072.806429, AO=-1072.806429
[102] C="Scenario 4: The grantee program would go unfunded"
[103] D="Hypothetical impact of shifting government spending"
[104] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I25   <- as written in I104  fmt "$"#,##0
        values: I=377358.4906, J=270270.2703, K=281690.1408, L=294117.6471, M=266666.6667, N=281690.1408, O=281690.1408, P=317460.3175, Q=285714.2857, R=285714.2857, S=285714.2857, T=285714.2857, U=285714.2857, V=281690.1408, W=285714.2857, X=277777.7778, Y=285714.2857, Z=285714.2857, AA=298507.4627, AB=285714.2857, AC=285714.2857, AD=285714.2857, AE=281690.1408, AF=285714.2857, AG=285714.2857, AH=285714.2857, AI=285714.2857, AJ=285714.2857, AK=294117.6471, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[105] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AO  =I104*$H60   <- as written in I105  fmt #,##0
        values: I=1908.301887, J=1366.756757, K=1424.507042, L=1487.352941, M=1348.533333, N=1424.507042, O=1424.507042, P=1605.396825, Q=1444.857143, R=1444.857143, S=1444.857143, T=1444.857143, U=1444.857143, V=1424.507042, W=1444.857143, X=1404.722222, Y=1444.857143, Z=1444.857143, AA=1509.552239, AB=1444.857143, AC=1444.857143, AD=1444.857143, AE=1424.507042, AF=1444.857143, AG=1444.857143, AH=1444.857143, AI=1444.857143, AJ=1444.857143, AK=1487.352941, AL=2167.285714, AM=2167.285714, AN=2167.285714, AO=2167.285714
[106] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt #,##0
[107] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I105-I106   <- as written in I107  fmt #,##0
        values: I=1908.301887, J=1366.756757, K=1424.507042, L=1487.352941, M=1348.533333, N=1424.507042, O=1424.507042, P=1605.396825, Q=1444.857143, R=1444.857143, S=1444.857143, T=1444.857143, U=1444.857143, V=1424.507042, W=1444.857143, X=1404.722222, Y=1444.857143, Z=1444.857143, AA=1509.552239, AB=1444.857143, AC=1444.857143, AD=1444.857143, AE=1424.507042, AF=1444.857143, AG=1444.857143, AH=1444.857143, AI=1444.857143, AJ=1444.857143, AK=1487.352941, AL=2167.285714, AM=2167.285714, AN=2167.285714, AO=2167.285714
[108] D="Hypothetical impact of shifting Nutrition International's spending"
[109] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I22   <- as written in I109  fmt "$"#,##0
        values: I=94339.62264, J=81081.08108, K=126760.5634, L=176470.5882, M=66666.66667, N=126760.5634, O=126760.5634, P=269841.2698, Q=142857.1429, R=142857.1429, S=142857.1429, T=142857.1429, U=142857.1429, V=126760.5634, W=142857.1429, X=111111.1111, Y=142857.1429, Z=142857.1429, AA=194029.8507, AB=142857.1429, AC=142857.1429, AD=142857.1429, AE=126760.5634, AF=142857.1429, AG=142857.1429, AH=142857.1429, AI=142857.1429, AJ=142857.1429, AK=176470.5882, AL=0, AM=0, AN=0, AO=0
[110] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AO  =I109*$H61   <- as written in I110  fmt #,##0
        values: I=531.990566, J=457.2243243, K=714.815493, L=995.1352941, M=375.94, N=714.815493, O=714.815493, P=1521.661905, Q=805.5857143, R=805.5857143, S=805.5857143, T=805.5857143, U=805.5857143, V=714.815493, W=805.5857143, X=626.5666667, Y=805.5857143, Z=805.5857143, AA=1094.153731, AB=805.5857143, AC=805.5857143, AD=805.5857143, AE=714.815493, AF=805.5857143, AG=805.5857143, AH=805.5857143, AI=805.5857143, AJ=805.5857143, AK=995.1352941, AL=0, AM=0, AN=0, AO=0
[111] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt #,##0
[112] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I110-I111   <- as written in I112  fmt #,##0
        values: I=531.990566, J=457.2243243, K=714.815493, L=995.1352941, M=375.94, N=714.815493, O=714.815493, P=1521.661905, Q=805.5857143, R=805.5857143, S=805.5857143, T=805.5857143, U=805.5857143, V=714.815493, W=805.5857143, X=626.5666667, Y=805.5857143, Z=805.5857143, AA=1094.153731, AB=805.5857143, AC=805.5857143, AD=805.5857143, AE=714.815493, AF=805.5857143, AG=805.5857143, AH=805.5857143, AI=805.5857143, AJ=805.5857143, AK=995.1352941, AL=0, AM=0, AN=0, AO=0
[113] D="Hypothetical impact of shifting other philanthropic actors' spending"
[114] E="Amount of spending other philanthropic actors would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AO  =I23   <- as written in I114  fmt "$"#,##0
        values: I=150943.3962, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[115] E="Value generated by shifting spending toward programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AO  =I114*I62   <- as written in I115  fmt #,##0
        values: I=1858.113208, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[116] E="Value lost by shifting other philanthropic actors' spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AO  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt #,##0
[117] E="Net value generated by shifting other philanthropic actors' spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AO  =I115-I116   <- as written in I117  fmt #,##0
        values: I=1858.113208, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[118] D="Overall impact of shifting spending"
[119] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AO  =-SUM(I107,I112,I117)   <- as written in I119  fmt #,##0
        values: I=-4298.40566, J=-1823.981081, K=-2139.322535, L=-2482.488235, M=-1724.473333, N=-2139.322535, O=-2139.322535, P=-3127.05873, Q=-2250.442857, R=-2250.442857, S=-2250.442857, T=-2250.442857, U=-2250.442857, V=-2139.322535, W=-2250.442857, X=-2031.288889, Y=-2250.442857, Z=-2250.442857, AA=-2603.70597, AB=-2250.442857, AC=-2250.442857, AD=-2250.442857, AE=-2139.322535, AF=-2250.442857, AG=-2250.442857, AH=-2250.442857, AI=-2250.442857, AJ=-2250.442857, AK=-2482.488235, AL=-2167.285714, AM=-2167.285714, AN=-2167.285714, AO=-2167.285714
[120] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AO  =F37   <- as written in F120
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[121] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AO  =I119*I120   <- as written in I121  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[123] A="Final leverage and funging adjustment"
[125] C="Change in value generated as a result of leverage and funging"
[126] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AO  =I21*I51   <- as written in I126  fmt #,##0
        values: I=41760.84808, J=36289.77389, K=24499.37897, L=151175.7542, M=52140.48217, N=57016.15244, O=93117.51814, P=441871.2291, Q=33639.02756, R=14832.45481, S=6623.446072, T=14300.49723, U=9689.719712, V=15157.65168, W=11353.17881, X=10644.31193, Y=12494.94073, Z=15976.0853, AA=30891.97814, AB=9130.838038, AC=7151.637599, AD=16829.35101, AE=47040.09114, AF=45153.75607, AG=42495.94455, AH=16484.85458, AI=161248.8905, AJ=107421.8007, AK=9896.382249, AL=16085.57039, AM=142787.5573, AN=22643.85794, AO=23097.97804
[127] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AO  =SUM(I100,I121)   <- as written in I127  fmt #,##0
        values: I=-765.8023026, J=-1276.786757, K=-1604.491901, L=-1613.617353, M=-1207.131333, N=-1379.863035, O=-1283.593521, P=-1876.235238, Q=-1800.354286, R=-1687.832143, S=-1800.354286, T=-1800.354286, U=-1800.354286, V=-1711.458028, W=-1800.354286, X=-1625.031111, Y=-1800.354286, Z=-1687.832143, AA=-1952.779478, AB=-1800.354286, AC=-1800.354286, AD=-1800.354286, AE=-1711.458028, AF=-1687.832143, AG=-1687.832143, AH=-1687.832143, AI=-1800.354286, AJ=-1800.354286, AK=-1861.866176, AL=-1072.806429, AM=-541.8214286, AN=-1072.806429, AO=-1072.806429
[128] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AO  =SUM(I74,I84)   <- as written in I128  fmt #,##0
        values: I=-18011.21645, J=-7919.232166, K=-3772.644742, L=-49328.31398, M=-12674.44465, N=-16233.33412, O=-35049.57726, P=-174551.0616, Q=-5629.090511, R=-2327.443702, S=-225.9742143, T=-1761.384446, U=-839.2289425, V=-1932.815335, W=-1171.920762, X=-1030.147386, Y=-1400.273147, Z=-2613.351326, AA=-6342.324535, AB=-727.4526075, AC=-331.6125198, AD=-2267.155202, AE=-8309.303228, AF=-9907.769016, AG=-9243.316139, AH=-2740.543644, AI=-31151.06311, AJ=-20385.64514, AK=-1093.425562, AL=-2631.963049, AM=-98583.46798, AN=-5943.898259, AO=-8874.94341
[129] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AO  =SUM(I74,I84,I100,I121)   <- as written in I129  fmt #,##0
        values: I=-18777.01875, J=-9196.018923, K=-5377.136644, L=-50941.93133, M=-13881.57598, N=-17613.19715, O=-36333.17078, P=-176427.2969, Q=-7429.444797, R=-4015.275845, S=-2026.3285, T=-3561.738732, U=-2639.583228, V=-3644.273363, W=-2972.275048, X=-2655.178497, Y=-3200.627432, Z=-4301.183468, AA=-8295.104013, AB=-2527.806893, AC=-2131.966806, AD=-4067.509488, AE=-10020.76126, AF=-11595.60116, AG=-10931.14828, AH=-4428.375787, AI=-32951.41739, AJ=-22185.99942, AK=-2955.291739, AL=-3704.769477, AM=-99125.28941, AN=-7016.704687, AO=-9947.749838
[130] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AO  =SUM(I126,I129)   <- as written in I130  fmt #,##0
        values: I=22983.82933, J=27093.75496, K=19122.24233, L=100233.8229, M=38258.90618, N=39402.95529, O=56784.34736, P=265443.9322, Q=26209.58276, R=10817.17896, S=4597.117572, T=10738.7585, U=7050.136484, V=11513.37831, W=8380.903763, X=7989.133431, Y=9294.313301, Z=11674.90183, AA=22596.87413, AB=6603.031144, AC=5019.670794, AD=12761.84152, AE=37019.32989, AF=33558.15491, AG=31564.79627, AH=12056.47879, AI=128297.4731, AJ=85235.80126, AK=6941.09051, AL=12380.80092, AM=43662.2679, AN=15627.15325, AO=13150.2282
[132] C="Final leverage and funging adjustment"
[133] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AO  =I127/I126   <- as written in I133  fmt 0%
        values: I=-0.01833780533, J=-0.03518310036, K=-0.06549112545, L=-0.01067378404, M=-0.02315151842, N=-0.02420126536, O=-0.01378466208, P=-0.004246113154, Q=-0.05351980769, R=-0.1137931762, S=-0.271815346, T=-0.1258945236, U=-0.1858004503, V=-0.1129104999, W=-0.15857711, X=-0.1526666188, Y=-0.1440866607, Z=-0.1056474168, AA=-0.06321315743, AB=-0.1971729515, AC=-0.2517401449, AD=-0.1069770477, AE=-0.03638296582, AF=-0.03737966207, AG=-0.03971748741, AH=-0.1023868385, AI=-0.01116506464, AJ=-0.01675967331, AK=-0.188136041, AL=-0.06669371383, AM=-0.003794598344, AN=-0.04737736968, AO=-0.04644590218
[134] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AO  =I128/I126   <- as written in I134  fmt 0%
        values: I=-0.4312943169, J=-0.2182221413, K=-0.153989403, L=-0.3262977865, M=-0.243082613, N=-0.284714654, O=-0.3764015403, P=-0.3950269901, Q=-0.1673380867, R=-0.1569156105, S=-0.03411731776, T=-0.1231694547, U=-0.08661023924, V=-0.1275141675, W=-0.1032240205, X=-0.09677914294, Y=-0.11206721, Z=-0.1635789542, AA=-0.2053065202, AB=-0.07966986212, AC=-0.04636875334, AD=-0.1347143571, AE=-0.1766430087, AF=-0.2194229203, AG=-0.2175105468, AH=-0.1662461523, AI=-0.1931862167, AJ=-0.1897719551, AK=-0.1104874018, AL=-0.1636226123, AM=-0.6904205789, AN=-0.2624949456, AO=-0.3842303164
[135] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AO  =I129/I126   <- as written in I135  fmt 0%
        values: I=-0.4496321222, J=-0.2534052417, K=-0.2194805285, L=-0.3369715706, M=-0.2662341315, N=-0.3089159194, O=-0.3901862024, P=-0.3992731032, Q=-0.2208578944, R=-0.2707087867, S=-0.3059326638, T=-0.2490639783, U=-0.2724106895, V=-0.2404246674, W=-0.2618011305, X=-0.2494457617, Y=-0.2561538706, Z=-0.269226371, AA=-0.2685196777, AB=-0.2768428136, AC=-0.2981088983, AD=-0.2416914048, AE=-0.2130259745, AF=-0.2568025823, AG=-0.2572280343, AH=-0.2686329908, AI=-0.2043512813, AJ=-0.2065316284, AK=-0.2986234428, AL=-0.2303163262, AM=-0.6942151773, AN=-0.3098723153, AO=-0.4306762186
[137] A="Leverage and funging adjustment for counterfactual impact estimates"
[139] C="Leverage and funging adjustment for counterfactual output estimates"
[140] E="Leverage and funging adjustment for counterfactual output estimates" | F="%" | G="calc" | H="-"
    I:AO  =((MIN(I72,0)*I73)+(MIN(I82,0)*I83)+I127)/I126   <- as written in I140  fmt 0%
        values: I=-0.4496321222, J=-0.2534052417, K=-0.2194805285, L=-0.3369715706, M=-0.2662341315, N=-0.3089159194, O=-0.3901862024, P=-0.3992731032, Q=-0.2208578944, R=-0.2707087867, S=-0.3059326638, T=-0.2490639783, U=-0.2724106895, V=-0.2404246674, W=-0.2618011305, X=-0.2494457617, Y=-0.2561538706, Z=-0.269226371, AA=-0.2685196777, AB=-0.2768428136, AC=-0.2981088983, AD=-0.2416914048, AE=-0.2130259745, AF=-0.2568025823, AG=-0.2572280343, AH=-0.2686329908, AI=-0.2043512813, AJ=-0.2065316284, AK=-0.2986234428, AL=-0.2303163262, AM=-0.6942151773, AN=-0.3098723153, AO=-0.4306762186
[142] C="Leverage and funging adjustment for counterfactual outcome estimates (lives saved)"
[143] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation"
    F:AO  =Inputs!F178   <- as written in F143
        values: F=UoV, G=input, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[144] E="Mortalities averted among people under age 5 by the counterfactual usage of leveraged funds, assuming they would have been spent on exclusively life-saving programs" | F="#" | G="calc" | H="-"
    I:AO  =-(I127/$H143)   <- as written in I144  fmt #,##0
        values: I=6.449807105, J=10.75346505, K=13.51349197, L=13.59034914, M=10.16680705, N=11.62160309, O=10.81079358, P=15.80219246, Q=15.16310127, R=14.21540744, S=15.16310127, T=15.16310127, U=15.16310127, V=14.41439143, W=15.16310127, X=13.6864791, Y=15.16310127, Z=14.21540744, AA=16.44687004, AB=15.16310127, AC=15.16310127, AD=15.16310127, AE=14.41439143, AF=14.21540744, AG=14.21540744, AH=14.21540744, AI=15.16310127, AJ=15.16310127, AK=15.68117209, AL=9.035484096, AM=4.563375806, AN=9.035484096, AO=9.035484096
[145] G="feed"
    E:F,H:AO  =E57   <- as written in E145
        values: E=Total lives saved (after supplemental ad…, F=#, H=-, I=165.1487836, J=143.5126988, K=96.88602652, L=597.8444658, M=206.196416, N=225.4778974, O=368.2455112, P=1747.438075, Q=133.0299727, R=58.6568995, S=26.19329137, T=56.55320306, U=38.31927504, V=59.94293341, W=44.89764352, X=42.0943359, Y=49.41289168, Z=63.17953717, AA=122.1664034, AB=36.10910372, AC=28.28209445, AD=66.55388899, AE=186.0262468, AF=178.5664858, AG=168.0558195, AH=65.19153239, AI=637.6800123, AJ=424.8136837, AK=39.13654931, AL=71.87984028, AM=638.0592396, AN=101.1861471, AO=103.2154242
[146] E="Leverage adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:AO  =((I145-I144)/I145)-1   <- as written in I146  fmt 0%
        values: I=-0.03905452385, J=-0.07493040782, K=-0.1394782349, L=-0.02273224881, M=-0.04930641981, N=-0.05154209449, O=-0.02935757055, P=-0.009043062919, Q=-0.1139825932, R=-0.2423484289, S=-0.5788925512, T=-0.2681209984, U=-0.3957042833, V=-0.2404685692, W=-0.3377259936, X=-0.3251382592, Y=-0.3068652886, Z=-0.2250001832, AA=-0.1346267844, AB=-0.4199246092, AC=-0.5361378483, AD=-0.2278319343, AE=-0.07748579399, AF=-0.07960848516, AG=-0.08458741551, AH=-0.2180560407, AI=-0.02377854249, AJ=-0.03569353306, AK=-0.4006784545, AL=-0.1257026179, AM=-0.007151962581, AN=-0.08929566304, AO=-0.08754005675
[147] E="Funging adjustment for counterfactual outcome estimates" | F="%" | G="feed"
    H  =H140   <- as written in H147  (pattern 1 of 2 in this row)
        values: H=-
    I:AO  =((MIN(I72,0)*I73)+(MIN(I82,0)*I83))/I126   <- as written in I147  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.4312943169, J=-0.2182221413, K=-0.153989403, L=-0.3262977865, M=-0.243082613, N=-0.284714654, O=-0.3764015403, P=-0.3950269901, Q=-0.1673380867, R=-0.1569156105, S=-0.03411731776, T=-0.1231694547, U=-0.08661023924, V=-0.1275141675, W=-0.1032240205, X=-0.09677914294, Y=-0.11206721, Z=-0.1635789542, AA=-0.2053065202, AB=-0.07966986212, AC=-0.04636875334, AD=-0.1347143571, AE=-0.1766430087, AF=-0.2194229203, AG=-0.2175105468, AH=-0.1662461523, AI=-0.1931862167, AJ=-0.1897719551, AK=-0.1104874018, AL=-0.1636226123, AM=-0.6904205789, AN=-0.2624949456, AO=-0.3842303164
[148] E="Leverage and funging adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:AO  =SUM(I146:I147)   <- as written in I148  fmt 0%
        values: I=-0.4703488407, J=-0.2931525492, K=-0.293467638, L=-0.3490300353, M=-0.2923890329, N=-0.3362567485, O=-0.4057591108, P=-0.404070053, Q=-0.28132068, R=-0.3992640394, S=-0.613009869, T=-0.3912904531, U=-0.4823145225, V=-0.3679827368, W=-0.4409500141, X=-0.4219174021, Y=-0.4189324986, Z=-0.3885791374, AA=-0.3399333046, AB=-0.4995944713, AC=-0.5825066016, AD=-0.3625462914, AE=-0.2541288027, AF=-0.2990314054, AG=-0.3020979624, AH=-0.3843021929, AI=-0.2169647592, AJ=-0.2254654882, AK=-0.5111658563, AL=-0.2893252302, AM=-0.6975725415, AN=-0.3517906087, AO=-0.4717703731
```
