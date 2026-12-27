# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Malaria Consortium" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F147   <- as written in F4
        values: F=xcash, H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | F="$" | G="input"
    H:AJ  =Inputs!H8   <- as written in H8  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input"
    H:AJ  =Inputs!H11   <- as written in H11
        values: H=-, I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, R=, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | F="%" | G="input" | H="-"
    I:AJ  =Inputs!I12   <- as written in I12  fmt 0%
        values: I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, R=, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0
[13] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-"
    I:X,AB:AJ  =Inputs!I13   <- as written in I13  fmt 0%
        values: I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0, S=0, T=0, U=0, V=0, W=0, X=0, AB=0, AC=0, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0
    Y:AA  entered values: Y=0, Z=0, AA=0  fmt 0%
[14] E="Percentage of total costs covered by domestic governments (financial contributions)" | F="%" | G="input" | H="-"
    I:X,AB:AJ  =Inputs!I14   <- as written in I14  fmt 0%
        values: I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, AB=0, AC=0, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0
    Y:AA  entered values: Y=0, Z=0, AA=0  fmt 0%
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)" | F="%" | G="input" | H="-"
    I:X,AB:AJ  =Inputs!I15   <- as written in I15  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, AB=0.1, AC=0.1, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
    Y:AA  ='Cost per child calculations'!$B$54   <- as written in Y15  (pattern 2 of 2 in this row)
        values: Y=, Z=, AA=
[17] C="Total costs"
[18] E="Total spending by all contributors" | F="%" | G="main"
    H:AJ  ='Main CEA'!H17   <- as written in H18  fmt #,##0.0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=665275.3333, T=642757.6667, U=1037540.333, V=437230.6667, W=473557.6667, X=922034.4444, Y=308742.6667, Z=318059.3333, AA=375350.3333, AB=98021.66667, AC=435002.6667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[20] C="Total spending attributable to different actors"
[21] E="Total spending contributed by grantee" | F="$" | G="main"
    H:AJ  ='Main CEA'!H20   <- as written in H21
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[22] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | F="$" | G="main"
    H:AJ  ='Main CEA'!H21   <- as written in H22
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[23] E="Total spending contributed by other philanthropic actors" | F="$" | G="main"
    H:AJ  ='Main CEA'!H22   <- as written in H23  fmt #,##0.0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[24] E="Total spending contributed by domestic governments (financial contributions)" | F="$" | G="main"
    H:AJ  ='Main CEA'!H23   <- as written in H24  fmt #,##0.0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[25] E="Total spending contributed by domestic governments (in-kind contributions)" | F="$" | G="main"
    H:AJ  ='Main CEA'!H24   <- as written in H25  fmt #,##0.0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[27] C="Upstream / downstream spending"
[28] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="main"
    H:AJ  ='Main CEA'!H27   <- as written in H28  fmt "$"#,##0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[29] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="main"
    H:AJ  ='Main CEA'!H28   <- as written in H29  fmt "$"#,##0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[31] A="Counterfactual funding scenarios"
[33] C="Probability of scenarios in the absence of philanthropic funding"
[34] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input"
    H:Q,AD:AJ  =Inputs!H256   <- as written in H34  fmt 0%
        values: H=-, I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1
    R:AC  entered values: R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05  fmt 0%
[35] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input"
    H:Q,T:U,Y:AB,AD:AJ  =Inputs!H257   <- as written in H35  fmt 0%
        values: H=-, I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, T=0.15, U=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3
    R:S,V:X,AC  entered values: R=0.1, S=0.1, V=0.1, W=0.1, X=0, AC=0.1  fmt 0%
[36] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="input"
    H:W,Y:AJ  =Inputs!H258   <- as written in H36  fmt 0%
        values: H=-, I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.85, T=0.8, U=0.8, V=0.85, W=0.85, Y=0.8, Z=0.8, AA=0.8, AB=0.8, AC=0.85, AD=0.75, AE=0.75, AF=0.75, AG=0.6, AH=0.5, AI=0.6, AJ=0.6
    X  entered values: X=0.0005  fmt 0%
[37] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:W,Y:AJ  =1-SUM(I34:I36)   <- as written in I37  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0.1, S=0, T=0, U=0, V=0, W=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    X  entered values: X=0.95  fmt 0%
[39] C="Proportion of the program that would still occur in each scenario"
[40] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input"
    H:AJ  =Inputs!H261   <- as written in H40  fmt 0%
        values: H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[41] E="Scenario 2: Other philanthropic actors would replace the grantee's costs" | F="%" | G="input"
    H:AJ  =Inputs!H262   <- as written in H41  fmt 0%
        values: H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[42] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AJ  =SUM(I23:I24)/I28   <- as written in I42  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[43] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input"
    H:AJ  =Inputs!H263   <- as written in H43  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[45] A="Value of spending"
[47] C="Cost-effectiveness of the program (before leverage and funging)"
[48] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="main"
    H:AJ  ='Main CEA'!H93   <- as written in H48
        values: H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.1691608642, T=0.04675222729, U=0.1511316212, V=0.1579725333, W=0.1816163729, X=0.02840144662, Y=0.01510488884, Z=0.01971517338, AA=0.01066495943, AB=0.008641537374, AC=0.2733620922, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[49] E="Total supplemental charity-level adjustment" | F="%" | G="main"
    H:AJ  ='Main CEA'!H121   <- as written in H49
        values: H=-, I=-0.47, J=-0.47, K=-0.47, L=-0.47, M=-0.47, N=-0.47, O=-0.66, P=-0.47, Q=-0.47, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.47, AE=-0.47, AF=-0.47, AG=-0.49, AH=-0.49, AI=-0.49, AJ=-0.49
[50] E="Total supplemental intervention-level adjustment" | F="%" | G="main"
    H:AJ  ='Main CEA'!H133   <- as written in H50
        values: H=-, I=0.265, J=0.265, K=0.265, L=0.265, M=0.265, N=0.265, O=0.265, P=0.265, Q=0.265, R=0.265, S=0.265, T=0.265, U=0.265, V=0.265, W=0.265, X=0.265, Y=0.265, Z=0.265, AA=0.265, AB=0.265, AC=0.265, AD=0.265, AE=0.265, AF=0.265, AG=0.265, AH=0.265, AI=0.265, AJ=0.265
[51] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I48*(1+I49)*(1+I50)   <- as written in I51  fmt #,##0.000
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.2139884932, T=0.05914156753, U=0.1911815008, V=0.1998352546, W=0.2297447117, X=0.03592782998, Y=0.01910768439, Z=0.02493969433, AA=0.01349117368, AB=0.01093154478, AC=0.3458030466, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[53] C="Counterfactual value of spending from non-philanthropic actors"
[54] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input"
    H:AJ  =Inputs!H266   <- as written in H54  fmt 0.000
        values: H=0.005071, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[55] E="Counterfactual value per dollar spent by Nutrition International" | F="UoV" | G="input"
    H:AJ  =Inputs!H267   <- as written in H55  fmt 0.000
        values: H=0.0056391, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[56] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns" | F="UoV" | G="input"
    H:AJ  =Inputs!H268   <- as written in H56  fmt 0.000
        values: H=-, I=0.0110901, J=0.0110901, K=0.0110901, L=0.0110901, M=0.0110901, N=0.0056391, O=0.0056391, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391, AG=0.0056391, AH=0.0056391, AI=0.0056391, AJ=0.0056391
[58] A="Value generated across different counterfactual scenarios" [note]
[60] C="Scenario 1: Domestic governments would replace the grantee's spending"
[61] D="Hypothetical impact of shifting government spending"
[62] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I21   <- as written in I62  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[63] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I62*I51   <- as written in I63  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=128125.1395, T=34212.32635, U=178522.6663, V=78636.69143, W=97917.63266, X=29814.02708, Y=5309.421689, Z=7139.072297, AA=4557.524883, AB=964.3754145, AC=135382.7227, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[64] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I62*$H54   <- as written in I64  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=3036.250094, T=2933.481715, U=4735.230327, V=1995.47704, W=2161.269835, X=4208.073001, Y=1409.070656, Z=1451.590991, AA=1713.061386, AB=447.3610845, AC=1985.30867, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[65] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I63-I64   <- as written in I65  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=125088.8894, T=31278.84464, U=173787.436, V=76641.21439, W=95756.36283, X=25605.95408, Y=3900.351032, Z=5687.481306, AA=2844.463496, AB=517.01433, AC=133397.414, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[66] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-I65   <- as written in I66  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-125088.8894, T=-31278.84464, U=-173787.436, V=-76641.21439, W=-95756.36283, X=-25605.95408, Y=-3900.351032, Z=-5687.481306, AA=-2844.463496, AB=-517.01433, AC=-133397.414, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[67] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H:AJ  =H34   <- as written in H67  fmt 0%
        values: H=-, I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1
[68] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I66*I67   <- as written in I68  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-6254.444472, T=-1563.942232, U=-8689.371798, V=-3832.060719, W=-4787.818141, X=-1280.297704, Y=-195.0175516, Z=-284.3740653, AA=-142.2231748, AB=-25.8507165, AC=-6669.8707, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[70] C="Scenario 2: Other philanthropic actors would replace the grantee's spending"
[71] D="Hypothetical impact of shifting other philanthropic actors' spending"
[72] E="Amount of spending other philanthropic actors would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I21   <- as written in I72  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[73] E="Value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I72*I51   <- as written in I73  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=128125.1395, T=34212.32635, U=178522.6663, V=78636.69143, W=97917.63266, X=29814.02708, Y=5309.421689, Z=7139.072297, AA=4557.524883, AB=964.3754145, AC=135382.7227, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[74] E="Value lost by shifting spending away from programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I72*I56   <- as written in I74  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=3376.398719, T=3262.117282, U=5265.714324, V=2219.028707, W=2403.395134, X=4679.499992, Y=1566.927694, Z=1614.211548, AA=1904.974258, AB=497.4785825, AC=2207.721184, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[75] E="Net value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I73-I74   <- as written in I75  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=124748.7408, T=30950.20907, U=173256.952, V=76417.66272, W=95514.23753, X=25134.52709, Y=3742.493994, Z=5524.860749, AA=2652.550624, AB=466.8968321, AC=133175.0015, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[76] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-I75   <- as written in I76  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-124748.7408, T=-30950.20907, U=-173256.952, V=-76417.66272, W=-95514.23753, X=-25134.52709, Y=-3742.493994, Z=-5524.860749, AA=-2652.550624, AB=-466.8968321, AC=-133175.0015, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[77] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H:AJ  =H35   <- as written in H77  fmt 0%
        values: H=-, I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, R=0.1, S=0.1, T=0.15, U=0.15, V=0.1, W=0.1, X=0, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.1, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3
[78] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I76*I77   <- as written in I78  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-12474.87408, T=-4642.53136, U=-25988.54279, V=-7641.766272, W=-9551.423753, X=0, Y=-561.3740991, Z=-828.7291124, AA=-397.8825937, AB=-70.03452481, AC=-13317.50015, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[80] C="Scenario 3: Other actors would spend the same amount and the program would be smaller"
[81] D="Hypothetical impact of shifting government spending"
[82] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I25*(1-I42)   <- as written in I82  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[83] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I82*$H54   <- as written in I83  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=337.3611215, T=325.9424128, U=526.136703, V=221.7196711, W=240.1410928, X=467.5636668, Y=156.5634063, Z=161.2878879, AA=190.340154, AB=49.70678717, AC=220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[84] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[85] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I83-I84   <- as written in I85  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=337.3611215, T=325.9424128, U=526.136703, V=221.7196711, W=240.1410928, X=467.5636668, Y=156.5634063, Z=161.2878879, AA=190.340154, AB=49.70678717, AC=220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[86] D="Hypothetical impact of shifting Nutrition International's spending"
[87] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I22*(1-I42)   <- as written in I87  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[88] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I87*$H55   <- as written in I88  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[89] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[90] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I88-I89   <- as written in I90  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[91] D="Overall impact of shifting spending"
[92] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-SUM(I85,I90)   <- as written in I92  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-337.3611215, T=-325.9424128, U=-526.136703, V=-221.7196711, W=-240.1410928, X=-467.5636668, Y=-156.5634063, Z=-161.2878879, AA=-190.340154, AB=-49.70678717, AC=-220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[93] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H:AJ  =H36   <- as written in H93  fmt 0%
        values: H=-, I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.85, T=0.8, U=0.8, V=0.85, W=0.85, X=0.0005, Y=0.8, Z=0.8, AA=0.8, AB=0.8, AC=0.85, AD=0.75, AE=0.75, AF=0.75, AG=0.6, AH=0.5, AI=0.6, AJ=0.6
[94] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I92*I93   <- as written in I94  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-286.7569533, T=-260.7539302, U=-420.9093624, V=-188.4617204, W=-204.1199289, X=-0.2337818334, Y=-125.250725, Z=-129.0303103, AA=-152.2721232, AB=-39.76542973, AC=-187.5013744, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[96] C="Scenario 4: The grantee program would go unfunded"
[97] D="Hypothetical impact of shifting government spending"
[98] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I25   <- as written in I98  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[99] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I98*$H54   <- as written in I99  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=337.3611215, T=325.9424128, U=526.136703, V=221.7196711, W=240.1410928, X=467.5636668, Y=156.5634063, Z=161.2878879, AA=190.340154, AB=49.70678717, AC=220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[100] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[101] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I99-I100   <- as written in I101  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=337.3611215, T=325.9424128, U=526.136703, V=221.7196711, W=240.1410928, X=467.5636668, Y=156.5634063, Z=161.2878879, AA=190.340154, AB=49.70678717, AC=220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[102] D="Hypothetical impact of shifting Nutrition International's spending"
[103] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I22   <- as written in I103  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[104] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I103*$H55   <- as written in I104  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[105] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[106] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I104-I105   <- as written in I106  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[107] D="Hypothetical impact of shifting other philanthropic actors' spending"
[108] E="Amount of spending other philanthropic actors would saway from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I23   <- as written in I108  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[109] E="Value generated by shifting spending toward programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I108*I51   <- as written in I109  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[110] E="Value lost by shifting other philanthropic actors' spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[111] E="Net value generated by shifting other philanthropic actors' spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I109-I110   <- as written in I111  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[112] D="Overall impact of shifting spending"
[113] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-SUM(I101,I106,I111)   <- as written in I113  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-337.3611215, T=-325.9424128, U=-526.136703, V=-221.7196711, W=-240.1410928, X=-467.5636668, Y=-156.5634063, Z=-161.2878879, AA=-190.340154, AB=-49.70678717, AC=-220.5898523, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[114] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H:AJ  =H37   <- as written in H114
        values: H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0.1, S=0, T=0, U=0, V=0, W=0, X=0.95, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[115] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I113*I114   <- as written in I115  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=-444.1854834, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[117] A="Final leverage and funging adjustment"
[119] C="Change in value generated as a result of leverage and funging"
[120] E="Units of value generated by upstream spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AJ  =I21*I51   <- as written in I120  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=128125.1395, T=34212.32635, U=178522.6663, V=78636.69143, W=97917.63266, X=29814.02708, Y=5309.421689, Z=7139.072297, AA=4557.524883, AB=964.3754145, AC=135382.7227, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[121] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I94,I115)   <- as written in I121  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-286.7569533, T=-260.7539302, U=-420.9093624, V=-188.4617204, W=-204.1199289, X=-444.4192653, Y=-125.250725, Z=-129.0303103, AA=-152.2721232, AB=-39.76542973, AC=-187.5013744, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[122] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I68,I78)   <- as written in I122  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-18729.31855, T=-6206.473592, U=-34677.91459, V=-11473.82699, W=-14339.24189, X=-1280.297704, Y=-756.3916507, Z=-1113.103178, AA=-540.1057685, AB=-95.88524131, AC=-19987.37085, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[123] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I68,I78,I94,I115)   <- as written in I123  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-19016.07551, T=-6467.227522, U=-35098.82395, V=-11662.28871, W=-14543.36182, X=-1724.716969, Y=-881.6423757, Z=-1242.133488, AA=-692.3778917, AB=-135.650671, AC=-20174.87222, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[124] E="Units of value generated by upstream spending after adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I120,I123)   <- as written in I124  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=109109.064, T=27745.09883, U=143423.8423, V=66974.40272, W=83374.27084, X=28089.31011, Y=4427.779313, Z=5896.938809, AA=3865.146991, AB=828.7247435, AC=115207.8504, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[126] C="Final leverage and funging adjustment"
[127] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AJ  =I121/I120   <- as written in I127  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.002238100613, T=-0.007621636937, U=-0.002357736254, V=-0.002396613044, W=-0.002084608495, X=-0.01490638162, Y=-0.02359027637, Z=-0.01807382038, AA=-0.03341114468, AB=-0.0412343877, AC=-0.001384972696, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[128] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AJ  =I122/I120   <- as written in I128  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1461798881, T=-0.1814104521, U=-0.1942493652, V=-0.1459093304, W=-0.1464418768, X=-0.04294279671, Y=-0.1424621541, Z=-0.155917062, AA=-0.1185085726, AB=-0.09942729757, AC=-0.1476360532, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[129] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AJ  =I123/I120   <- as written in I129  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[131] C="Leverage and funging adjustment for coutnerfactual impact estimates"
[132] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AJ  =((MIN(I66,0)*I67)+(MIN(I76,0)*I77)+I121)/I120   <- as written in I132  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
```
