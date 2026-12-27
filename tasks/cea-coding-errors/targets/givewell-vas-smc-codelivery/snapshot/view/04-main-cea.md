# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[2] A="Main calculations" | F="unit" | G="type" | H="All locations" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba"
[3] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AJ  =F147   <- as written in F3
        values: F=xcash, H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[4] A="Costs"
[6] C="GiveWell costs"
[7] E="Grant size" | H="-"
    F:G,I:AJ  =Inputs!F8   <- as written in F7
        values: F=$, G=input, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[9] C="Cost breakdown"
[10] E="Percentage of total costs covered by the grantee" | F="%" | G="input"
    H:W,Y:AJ  =Inputs!H11   <- as written in H10  (pattern 1 of 2 in this row)
        values: H=-, I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, R=, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
    X  =90%   <- as written in X10  (pattern 2 of 2 in this row)  fmt 0%
        values: X=0.9
[11] E="Percentage of costs covered by VAS donor" | F="%" | G="input"
    H:AJ  =Inputs!H12   <- as written in H11
        values: H=-, I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, R=, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0
[12] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input"
    H:AJ  =Inputs!H13   <- as written in H12
        values: H=-, I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0
[13] E="Percentage of total costs covered by domestic governments (financial contributions)" | F="%" | G="input"
    H:AJ  =Inputs!H14   <- as written in H13
        values: H=-, I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0
[14] E="Percentage of total costs covered by domestic governments (in-kind contributions)" | F="%" | G="input"
    H:AJ  =Inputs!H15   <- as written in H14
        values: H=-, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
[16] C="Total costs"
[17] E="Total spending by all contributors" | F="%" | G="calc" | H="-"
    I:AJ  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I17
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=665275.3333, T=642757.6667, U=1037540.333, V=437230.6667, W=473557.6667, X=922034.4444, Y=308742.6667, Z=318059.3333, AA=375350.3333, AB=98021.66667, AC=435002.6667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[19] C="Total spending attributable to different actors"
[20] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AJ  =I$17*I10   <- as written in I20  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[21] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | F="$" | G="calc" | H="-"
    I:AJ  =I$17*I11   <- as written in I21  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[22] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AJ  =I$17*I12   <- as written in I22  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[23] E="Total spending contributed by domestic governments (financial contributions)" | F="$" | G="calc" | H="-"
    I:AJ  =I$17*I13   <- as written in I23  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[24] E="Total spending contributed by domestic governments (in-kind contributions)" | F="$" | G="calc" | H="-"
    I:AJ  =I$17*I14   <- as written in I24  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[26] C="Upstream / downstream spending"
[27] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AJ  =SUM(I20,I22:I23)   <- as written in I27  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[28] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AJ  =SUM(I21,I24)   <- as written in I28  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=66527.53333, T=64275.76667, U=103754.0333, V=43723.06667, W=47355.76667, X=92203.44444, Y=30874.26667, Z=31805.93333, AA=37535.03333, AB=9802.166667, AC=43500.26667, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[30] C="Cost per child covered"
[31] E="Cost per vitamin A supplement delivered" | F="$" | G="input"
    H:AJ  =Inputs!H18   <- as written in H31
        values: H=-, I=1.05602, J=1.13658, K=1.01732, L=1.01732, M=1.39344, N=1.01732, O=1.01732, P=0.80168, Q=0.85963, R=0.4477277815, S=0.4974753128, T=0.4974753128, U=0.4974753128, V=0.4974753128, W=0.4974753128, X=0.4974753128, Y=0.4974753128, Z=0.4974753128, AA=0.4974753128, AB=0.4974753128, AC=0.4974753128, AD=1.01732, AE=1.01732, AF=1.01732, AG=1.52598, AH=1.52598, AI=1.0895, AJ=1.01732
[32] E="Supplementation rounds delivered per year" | F="#" | G="input"
    H:AJ  =Inputs!H19   <- as written in H32
        values: H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[33] E="Total cost per child receiving a year of vitamin A supplementation (VAS)" | F="$" | G="calc" | H="-"
    I:AJ  =I31*$H32   <- as written in I33  fmt "$"#,##0.00
        values: I=1.05602, J=1.13658, K=1.01732, L=1.01732, M=1.39344, N=1.01732, O=1.01732, P=0.80168, Q=0.85963, R=0.4477277815, S=0.4974753128, T=0.4974753128, U=0.4974753128, V=0.4974753128, W=0.4974753128, X=0.4974753128, Y=0.4974753128, Z=0.4974753128, AA=0.4974753128, AB=0.4974753128, AC=0.4974753128, AD=1.01732, AE=1.01732, AF=1.01732, AG=1.52598, AH=1.52598, AI=1.0895, AJ=1.01732
[34] E="Upstream costs per child receiving a year of VAS" | F="$" | G="calc" | H="-"
    I:AJ  =(I27/I17)*I33   <- as written in I34
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0.4477277815, T=0.4477277815, U=0.4477277815, V=0.4477277815, W=0.4477277815, X=0.4477277815, Y=0.4477277815, Z=0.4477277815, AA=0.4477277815, AB=0.4477277815, AC=0.4477277815, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[36] A="Outputs"
[38] C="Total children covered"
[39] E="Target population" | F="#" | G="input" | H="-"
    S  ='Cost per child calculations'!B3   <- as written in S39  (pattern 1 of 11 in this row)  fmt #,##0
        values: S=1995826
    T  ='Cost per child calculations'!B6   <- as written in T39  (pattern 2 of 11 in this row)  fmt #,##0
        values: T=1928273
    U  ='Cost per child calculations'!B8   <- as written in U39  (pattern 3 of 11 in this row)  fmt #,##0
        values: U=3112621
    V  ='Cost per child calculations'!B5   <- as written in V39  (pattern 4 of 11 in this row)  fmt #,##0
        values: V=1311692
    W  ='Cost per child calculations'!B9   <- as written in W39  (pattern 5 of 11 in this row)  fmt #,##0
        values: W=1420673
    X  ='Cost per child calculations'!B7   <- as written in X39  (pattern 6 of 11 in this row)  fmt #,##0
        values: X=1400970
    Y  ='Cost per child calculations'!B10   <- as written in Y39  (pattern 7 of 11 in this row)  fmt #,##0
        values: Y=926228
    Z  ='Cost per child calculations'!B13   <- as written in Z39  (pattern 8 of 11 in this row)  fmt #,##0
        values: Z=954178
    AA  ='Cost per child calculations'!B11   <- as written in AA39  (pattern 9 of 11 in this row)  fmt #,##0
        values: AA=1126051
    AB  ='Cost per child calculations'!B12   <- as written in AB39  (pattern 10 of 11 in this row)  fmt #,##0
        values: AB=294065
    AC  ='Cost per child calculations'!B4   <- as written in AC39  (pattern 11 of 11 in this row)  fmt #,##0
        values: AC=1305008
[40] E="Proportion of children in the target population who will receive VAS from Malaria Consortium's program" | F="%" | G="input" | S:AC="-"
    H  =Inputs!H200   <- as written in H40  fmt 0%
        values: H=0.67005
[41] E="Number of children reached by Malaria Consortium's program" | F="#" | G="calc" | H="-"
    R  =Inputs!R58   <- as written in R41  (pattern 1 of 2 in this row)  fmt 0%
        values: R=0.39045
    S:AC  =sum(S39*$H$40)   <- as written in S41  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=1337303.211, T=1292039.324, U=2085611.701, V=878899.2246, W=951921.9437, X=938719.9485, Y=620619.0714, Z=639346.9689, AA=754510.4726, AB=197038.2533, AC=874420.6104
[42] E="Proportion of children reached by Malaria Consortium who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    S:AC  =Inputs!S201   <- as written in S42  fmt 0%
        values: S=0.4302, T=0.4267, U=0.4191, V=0.4288, W=0.5901, X=0.4024, Y=0.5663, Z=0.5304, AA=0.5714, AB=0.4295, AC=0.383
[43] E="Children who receive VAS as a result of Malaria Consortium's program" | F="#" | G="calc" | H="-"
    R  =sum(#REF!*(1-R41))   <- as written in R43  (pattern 1 of 2 in this row)  fmt #,##0
        values: R=#REF!
    S:AC  =sum(S41*(1-S42))   <- as written in S43  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=761995.3698, T=740726.1442, U=1211531.837, V=502027.2371, W=390192.8047, X=560979.0412, Y=269162.4913, Z=300237.3366, AA=323383.1885, AB=112410.3235, AC=539517.5166
[45] A="Outcomes"
[47] C="Mortality reduction among people under age 5"
[48] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in the Imdad et al. 2017 meta-analysis" | F="%" | G="input"
    H:AJ  =Inputs!H206   <- as written in H48  fmt 0%
        values: H=0.24, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[49] E="Proportion of participating children that received VAS in the trials from the Imdad et al. 2017 meta-analysis" | F="%" | G="input"
    H:AJ  =Inputs!H208   <- as written in H49  fmt 0%
        values: H=0.8729567, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[50] E="Reduced effect on all-cause mortality due to lower number of supplementation rounds delivered" | F="%" | G="input" | R:AC="-"
    H  =Inputs!H207   <- as written in H50  fmt 0%
        values: H=0.5263431
[51] E="Implied reduction in all-cause mortality for children under age 5 receiving vitamin A supplementation" | F="%" | G="calc" | I:AJ="-"
    H  =H48/H49*H50   <- as written in H51  fmt 0%
        values: H=0.1447063113
[52] E="Internal validity adjustment" | F="%" | G="input"
    H:AJ  =Inputs!H209   <- as written in H52  fmt 0%
        values: H=-0.203417, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[53] E="External validity adjustment" | F="%" | G="supp"
    H:AJ  ='External validity'!H227   <- as written in H53
        values: H=-, I=-0.689323108, J=-0.4792661185, K=-0.7472745484, L=-0.5368555174, M=-0.7122408781, N=-0.6925175169, O=-0.4262845386, P=-0.652781165, Q=-0.4214884414, R=-0.5814333939, S=-0.5697535709, T=-0.7454844957, U=-0.5975685166, V=-0.5484906578, W=-0.4629839437, X=-0.7242612878, Y=-0.8275615599, Z=-0.7695180999, AA=-0.834107987, AB=-0.8561681834, AC=-0.4156069509, AD=-0.8593353151, AE=-0.8002648669, AF=-0.6343932974, AG=-0.6502166573, AH=-0.3828951294, AI=-0.4491529488, AJ=-0.725170198
[54] E="Expected reduction in all-cause mortality among 6-59-month-olds receiving vitamin A supplementation" | F="%" | G="calc" | H="-"
    I:AJ  =$H51*(1+$H52)*(1+I53)   <- as written in I54  fmt 0.0%
        values: I=0.03581190789, J=0.0600253005, K=0.02913181131, L=0.05338693665, M=0.03317016307, N=0.03544368651, O=0.06613251834, P=0.04002411913, Q=0.06668536729, R=0.04824841863, S=0.0495947587, T=0.02933815173, U=0.04638851356, V=0.05204574718, W=0.06190215636, X=0.03178456338, Y=0.01987708032, Z=0.02656778406, AA=0.01912246982, AB=0.01657957801, AC=0.06736333015, AD=0.01621450088, AE=0.02302358616, AF=0.04214369944, AG=0.04031973145, AH=0.07113404104, AI=0.06349646327, AJ=0.03167979276
[55] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS" | F="%" | G="supp"
    H:Q,AD:AJ  ='Counterfactual mortality'!H75   <- as written in H55  (pattern 1 of 2 in this row)
        values: H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
    R:AC  ='Counterfactual mortality'!R69   <- as written in R55  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.007687113763, S=0.02090644034, T=0.00881532259, U=0.01948251437, V=0.01837152435, W=0.02532440086, X=0.009466240368, Y=0.004940855814, Z=0.004292456761, AA=0.003240522285, AB=0.001778755839, AC=0.02313487904
[56] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:Q,AD:AJ  =#REF!*I54*I55   <- as written in I56  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
    R:AC  =R43*R54*R55   <- as written in R56  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=#REF!, S=790.0747955, T=191.5705003, U=1094.939928, V=480.0182184, W=611.679906, X=168.7875517, Y=26.43439116, Z=34.23938541, AA=20.039018, AB=3.315095234, AC=840.8070244
[58] C="Long-term income increases for people under age 5"
[59] E="Units of value generated from long-term income increases per treatment year for people under age 15 receiving seasonal malaria chemoprevention (SMC)" | F="UoV" | G="input"
    H:AJ  =Inputs!H212   <- as written in H59  fmt 0.00
        values: H=0.11695, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[60] E="Reduced effect on long-term income due to lower number of supplementation rounds delivered" | F="%" | G="calc"
    H  =Inputs!H213   <- as written in H60  fmt 0%
        values: H=0.5263431
[61] E="Ratio of units of value generated from long-term income increases among people receiving VAS compared to those receiving SMC" | F="%" | G="input"
    H:AJ  =Inputs!H214   <- as written in H61  fmt 0%
        values: H=0.4651163, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[62] E="Internal validity adjustment" | F="%" | G="feed"
    H:AJ  =H52   <- as written in H62  fmt 0%
        values: H=-0.203417, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[63] E="External validity adjustment" | F="%" | G="feed"
    H:AJ  =H53   <- as written in H63  fmt 0.00
        values: H=-, I=-0.689323108, J=-0.4792661185, K=-0.7472745484, L=-0.5368555174, M=-0.7122408781, N=-0.6925175169, O=-0.4262845386, P=-0.652781165, Q=-0.4214884414, R=-0.5814333939, S=-0.5697535709, T=-0.7454844957, U=-0.5975685166, V=-0.5484906578, W=-0.4629839437, X=-0.7242612878, Y=-0.8275615599, Z=-0.7695180999, AA=-0.834107987, AB=-0.8561681834, AC=-0.4156069509, AD=-0.8593353151, AE=-0.8002648669, AF=-0.6343932974, AG=-0.6502166573, AH=-0.3828951294, AI=-0.4491529488, AJ=-0.725170198
[64] E="Value assigned to long-term income increases per person receiving a year of VAS" | F="UoV" | G="calc" | H="-"
    I:Q,AD:AJ  =$H59*$H61*(1+$H62)*(1+I63)   <- as written in I64  (pattern 1 of 2 in this row)  fmt 0.000
        values: I=0.01346175776, J=0.02256361369, K=0.01095069797, L=0.0200682413, M=0.01246872134, N=0.01332334271, O=0.02485932738, P=0.01504513521, Q=0.02506714425, AD=0.006095058765, AE=0.008654605632, AF=0.0158418891, AG=0.01515625639, AH=0.02673940836, AI=0.02386842974, AJ=0.01190848858
    R:AC  =$H59*$H$60*$H61*(1+$H62)*(1+R63)   <- as written in R64  (pattern 2 of 2 in this row)  fmt 0.000
        values: R=0.009546107711, S=0.009812485504, T=0.005804649446, U=0.009178119399, V=0.01029742161, W=0.01224754446, X=0.006288680005, Y=0.003932745467, Z=0.005256523125, AA=0.003783443308, AB=0.003280323833, AC=0.01332805558
[66] A="Value of outcomes"
[68] C="Units of value from mortality reduction among people under age 5"
[69] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | F="UoV" | G="input"
    H:AJ  =Inputs!H219   <- as written in H69  fmt 0
        values: H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[70] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I56*$H69   <- as written in I70  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=93807.62676, T=22745.66167, U=130005.0535, V=56993.80631, W=72626.33949, X=20040.58317, Y=3138.623728, Z=4065.33091, AA=2379.284508, AB=393.6098432, AC=99831.1957, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[72] C="Units of value from long-term income increases for children age 14 and under"
[73] E="Children who receive VAS as a result of Malaria Consortium's program" | F="#" | G="feed"
    H,R:AC  =H43   <- as written in H73  (pattern 1 of 2 in this row)
        values: H=-, R=#REF!, S=761995.3698, T=740726.1442, U=1211531.837, V=502027.2371, W=390192.8047, X=560979.0412, Y=269162.4913, Z=300237.3366, AA=323383.1885, AB=112410.3235, AC=539517.5166
    I:Q,AD:AJ  =#REF!   <- as written in I73  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[74] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I64*I73   <- as written in I74  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=7477.06852, T=4299.655603, U=11119.58386, V=5169.586118, W=4778.903722, X=3527.81768, Y=1058.547567, Z=1578.204503, AA=1223.501961, AB=368.7422631, AC=7190.71945, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[76] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[78] C="Summary of outcomes"
[79] E="Total deaths averted among people under age 5" | F="#" | G="feed"
    H:AJ  =H56   <- as written in H79
        values: H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=790.0747955, T=191.5705003, U=1094.939928, V=480.0182184, W=611.679906, X=168.7875517, Y=26.43439116, Z=34.23938541, AA=20.039018, AB=3.315095234, AC=840.8070244, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[80] E="Children who receive VAS as a result of Malaria Consortium's program" | F="#" | G="feed"
    H:AJ  =H73   <- as written in H80
        values: H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=761995.3698, T=740726.1442, U=1211531.837, V=502027.2371, W=390192.8047, X=560979.0412, Y=269162.4913, Z=300237.3366, AA=323383.1885, AB=112410.3235, AC=539517.5166, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[82] C="Value of individual outcomes"
[83] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | F="UoV" | G="feed"
    H:AJ  =H69   <- as written in H83  fmt 0
        values: H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[84] E="Value assigned to long-term income increases per person receiving a year of VAS" | F="UoV" | G="feed"
    H:AJ  =H64   <- as written in H84  fmt 0.00
        values: H=-, I=0.01346175776, J=0.02256361369, K=0.01095069797, L=0.0200682413, M=0.01246872134, N=0.01332334271, O=0.02485932738, P=0.01504513521, Q=0.02506714425, R=0.009546107711, S=0.009812485504, T=0.005804649446, U=0.009178119399, V=0.01029742161, W=0.01224754446, X=0.006288680005, Y=0.003932745467, Z=0.005256523125, AA=0.003783443308, AB=0.003280323833, AC=0.01332805558, AD=0.006095058765, AE=0.008654605632, AF=0.0158418891, AG=0.01515625639, AH=0.02673940836, AI=0.02386842974, AJ=0.01190848858
[86] C="Total value of outcomes"
[87] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I79*$H83   <- as written in I87  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=93807.62676, T=22745.66167, U=130005.0535, V=56993.80631, W=72626.33949, X=20040.58317, Y=3138.623728, Z=4065.33091, AA=2379.284508, AB=393.6098432, AC=99831.1957, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[88] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I80*I84   <- as written in I88  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=7477.06852, T=4299.655603, U=11119.58386, V=5169.586118, W=4778.903722, X=3527.81768, Y=1058.547567, Z=1578.204503, AA=1223.501961, AB=368.7422631, AC=7190.71945, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[90] C="Initial cost-effectiveness (before final adjustments)"
[91] E="Total spending causally upstream of donations to grantee" | F="$" | G="feed"
    H:AJ  =LeverageFunging!H28   <- as written in H91  fmt "$"#,##0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[92] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I87:I88)   <- as written in I92
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=101284.6953, T=27045.31727, U=141124.6374, V=62163.39243, W=77405.24321, X=23568.40085, Y=4197.171295, Z=5643.535413, AA=3602.786468, AB=762.3521063, AC=107021.9152, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[93] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I92/I91   <- as written in I93  fmt #,##0.000
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.1691608642, T=0.04675222729, U=0.1511316212, V=0.1579725333, W=0.1816163729, X=0.02840144662, Y=0.01510488884, Z=0.01971517338, AA=0.01066495943, AB=0.008641537374, AC=0.2733620922, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[94] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input"
    H:AJ  =Inputs!H226   <- as written in H94  fmt 0.000
        values: H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[95] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AJ  =I93/$H94   <- as written in I95  fmt 0.0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=50.42804119, T=13.93716718, U=45.05339729, V=47.0927212, W=54.14111579, X=8.466670628, Y=4.502873407, Z=5.877231595, AA=3.179299278, AB=2.576102958, AC=81.49115879, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[97] C="Proportion of impact attributed to different outcomes"
[98] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AJ  =I87/I92   <- as written in I98  fmt 0%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.9261777063, T=0.8410203305, U=0.9212073521, V=0.9168387388, W=0.9382612401, X=0.8503157808, Y=0.7477950045, Z=0.720351803, AA=0.6604012002, AB=0.5163097733, AC=0.9328107758, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[99] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AJ  =I88/I92   <- as written in I99  fmt 0%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.07382229368, T=0.1589796695, U=0.07879264786, V=0.08316126125, W=0.06173875986, X=0.1496842192, Y=0.2522049955, Z=0.279648197, AA=0.3395987998, AB=0.4836902267, AC=0.06718922419, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[101] C="Cost per life saved (before final adjustments)"
[102] E="Total spending causally upstream of donations to grantee" | F="$" | G="feed" | H="-"
    I:AJ  =I27   <- as written in I102  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[103] E="Total lives saved" | F="#" | G="calc" | H="-"
    I:AJ  =I79   <- as written in I103  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=790.0747955, T=191.5705003, U=1094.939928, V=480.0182184, W=611.679906, X=168.7875517, Y=26.43439116, Z=34.23938541, AA=20.039018, AB=3.315095234, AC=840.8070244, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[104] E="Cost per life saved" | F="$" | G="calc" | H="-"
    I:AJ  =I102/I103   <- as written in I104
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=757.8368573, T=3019.681522, U=852.8196628, V=819.7763854, W=696.772766, X=4916.422992, Y=10511.62474, Z=8360.354503, AA=16857.87697, AB=26611.4527, AC=465.6269377, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[106] A="Adjustments"
[108] C="Supplemental charity-level adjustments"
[109] D="Risk of wastage"
[110] E="Double treatment" [note] | F="%" | G="input"
    H:Q,AD:AJ  =Inputs!H232   <- as written in H110  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-, I=-0.25, J=-0.25, K=-0.25, L=-0.25, M=-0.25, N=-0.25, O=-0.44, P=-0.25, Q=-0.25, AD=-0.25, AE=-0.25, AF=-0.25, AG=-0.25, AH=-0.25, AI=-0.25, AJ=-0.25
    R:AC  =-Inputs!R232   <- as written in R110  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[111] E="Ineffective goods" | F="%" | G="input"
    H:AJ  =Inputs!H233   <- as written in H111  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[112] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" | F="%" | G="input"
    H:AJ  =Inputs!H234   <- as written in H112  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[113] D="Quality of monitoring and evaluation" [note]
[114] E="Misappropriation without monitoring results" | F="%" | G="input"
    H:AJ  =Inputs!H236   <- as written in H114  fmt 0%
        values: H=-, I=-0.15, J=-0.15, K=-0.15, L=-0.15, M=-0.15, N=-0.15, O=-0.15, P=-0.15, Q=-0.15, R=, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.15, AE=-0.15, AF=-0.15, AG=-0.15, AH=-0.15, AI=-0.15, AJ=-0.15
[115] E="False monitoring results" | F="%" | G="input"
    H:AJ  =Inputs!H237   <- as written in H115  fmt 0%
        values: H=-, I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02
[116] D="Confidence in funds being used for intended purpose"
[117] E="Change of priorities" | F="%" | G="input"
    H:AJ  =Inputs!H239   <- as written in H117  fmt 0%
        values: H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05
[118] E="Non-funding bottlenecks" | F="%" | G="input"
    H:AJ  =Inputs!H240   <- as written in H118  fmt 0%
        values: H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[119] E="Within-org fungibility" [note] | F="%" | G="input"
    H:AJ  =Inputs!H241   <- as written in H119  fmt 0%
        values: H=-, I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02
[121] D="Total supplemental charity-level adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H110:$H119,I110:I119)   <- as written in I121  fmt 0%
        values: I=-0.47, J=-0.47, K=-0.47, L=-0.47, M=-0.47, N=-0.47, O=-0.66, P=-0.47, Q=-0.47, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.47, AE=-0.47, AF=-0.47, AG=-0.49, AH=-0.49, AI=-0.49, AJ=-0.49
[123] C="Supplemental intervention-level adjustments"
[124] E="Short-term consequences of reduced infectious disease morbidity"
    F:AJ  =Inputs!F244   <- as written in F124
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[125] E="Short-term anemia effects"
    F:AJ  =Inputs!F245   <- as written in F125
        values: F=%, G=input, H=0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[126] E="Investment of income increases"
    F:AJ  =Inputs!F246   <- as written in F126
        values: F=%, G=input, H=0.03, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[127] E="Vision benefits"
    F:AJ  =Inputs!F247   <- as written in F127
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[128] E="Negative impacts on other programs normally co-delivered with VAS (e.g. deworming, immunizations)"
    F:AJ  =Inputs!F248   <- as written in F128
        values: F=%, G=input, H=-0.15, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[129] E="Interaction between VAS and vaccines"
    F:AJ  =Inputs!F249   <- as written in F129
        values: F=%, G=input, H=0.015, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[130] E="Treatment costs averted from prevention"
    F:AJ  =Inputs!F250   <- as written in F130
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[131] E="Marginal funding going to lower priority areas"
    F:AJ  =Inputs!F251   <- as written in F131
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[133] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H124:$H132,I124:I132)   <- as written in I133  fmt 0%
        values: I=0.265, J=0.265, K=0.265, L=0.265, M=0.265, N=0.265, O=0.265, P=0.265, Q=0.265, R=0.265, S=0.265, T=0.265, U=0.265, V=0.265, W=0.265, X=0.265, Y=0.265, Z=0.265, AA=0.265, AB=0.265, AC=0.265, AD=0.265, AE=0.265, AF=0.265, AG=0.265, AH=0.265, AI=0.265, AJ=0.265
[135] C="Leverage and funging adjustment"
[136] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="supp"
    H:AJ  =LeverageFunging!H127   <- as written in H136
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.002238100613, T=-0.007621636937, U=-0.002357736254, V=-0.002396613044, W=-0.002084608495, X=-0.01490638162, Y=-0.02359027637, Z=-0.01807382038, AA=-0.03341114468, AB=-0.0412343877, AC=-0.001384972696, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[137] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="supp"
    H:AJ  =LeverageFunging!H128   <- as written in H137
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1461798881, T=-0.1814104521, U=-0.1942493652, V=-0.1459093304, W=-0.1464418768, X=-0.04294279671, Y=-0.1424621541, Z=-0.155917062, AA=-0.1185085726, AB=-0.09942729757, AC=-0.1476360532, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[139] D="Overall adjustment for leverage and funging" | F="%" | G="supp"
    H:AJ  =LeverageFunging!H129   <- as written in H139
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[141] A="Cost-effectiveness (after final adustments)"
[143] C="Cost-effectiveness after all adjustments"
[144] E="Units of value generated by upstream spending, after accounting for all adjustments" | F="UoV" | G="calc"
    H  =LeverageFunging!H124   <- as written in H144  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AJ  =I92*(1+I121)*(1+I133)*(1+I139)   <- as written in I144  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=109109.064, T=27745.09883, U=143423.8423, V=66974.40272, W=83374.27084, X=28089.31011, Y=4427.779313, Z=5896.938809, AA=3865.146991, AB=828.7247435, AC=115207.8504, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[145] E="Total spending causally upstream of donations to grantee" | F="$" | G="feed"
    H:AJ  =H27   <- as written in H145  fmt #,##0
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=598747.8, T=578481.9, U=933786.3, V=393507.6, W=426201.9, X=829831, Y=277868.4, Z=286253.4, AA=337815.3, AB=88219.5, AC=391502.4, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[146] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AJ  =I144/I145   <- as written in I146  fmt #,##0.000
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.1822287514, T=0.04796191347, U=0.1535938601, V=0.1701984986, W=0.1956215372, X=0.03384943453, Y=0.01593480695, Z=0.02060041491, AA=0.01144159838, AB=0.009393895267, AC=0.2942711218, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[147] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc" | H="-"
    I:AJ  =I146/$H94   <- as written in I147  fmt #,##0.0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[149] A="Counterfactual impact"
[151] C="Adjustments affecting program outputs (people covered)"
[152] E="Total supplemental charity-level adjustment" | F="%" | G="feed"
    H:AJ  =H121   <- as written in H152
        values: H=-, I=-0.47, J=-0.47, K=-0.47, L=-0.47, M=-0.47, N=-0.47, O=-0.66, P=-0.47, Q=-0.47, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.47, AE=-0.47, AF=-0.47, AG=-0.49, AH=-0.49, AI=-0.49, AJ=-0.49
[153] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="supp"
    H:AJ  =LeverageFunging!H132   <- as written in H153
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[154] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I152)*(1+I153))-1   <- as written in I154
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[156] C="Adjustments affecting program outcomes (lives saved)"
[157] E="Total supplemental charity-level adjustment" | F="%" | G="feed"
    H:AJ  =H121   <- as written in H157
        values: H=-, I=-0.47, J=-0.47, K=-0.47, L=-0.47, M=-0.47, N=-0.47, O=-0.66, P=-0.47, Q=-0.47, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.47, AE=-0.47, AF=-0.47, AG=-0.49, AH=-0.49, AI=-0.49, AJ=-0.49
[158] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H129,I131)   <- as written in I158  fmt 0%
        values: I=0.015, J=0.015, K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, R=0.015, S=0.015, T=0.015, U=0.015, V=0.015, W=0.015, X=0.015, Y=0.015, Z=0.015, AA=0.015, AB=0.015, AC=0.015, AD=0.015, AE=0.015, AF=0.015, AG=0.015, AH=0.015, AI=0.015, AJ=0.015
[159] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="supp"
    H:AJ  =LeverageFunging!H132   <- as written in H159
        values: H=-, I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1484179887, T=-0.1890320891, U=-0.1966071014, V=-0.1483059434, W=-0.1485264852, X=-0.05784917833, Y=-0.1660524305, Z=-0.1739908823, AA=-0.1519197173, AB=-0.1406616853, AC=-0.1490210259, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[160] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I157)*(1+I158)*(1+I159))-1   <- as written in I160  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1356442585, T=-0.1768675704, U=-0.1845562079, V=-0.1355305326, W=-0.1357543825, X=-0.043716916, Y=-0.1535432169, Z=-0.1616007456, AA=-0.139198513, AB=-0.1277716106, AC=-0.1362563413, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[162] C="Counterfactual program outputs"
[163] E="Total people receiving vitamin A supplements who wouldn't have received VAS otherwise" | F="#" | G="calc" | H="-"
    I:R,AD:AJ  =#REF!*(I20/I27)*(1+I$154)   <- as written in I163  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
    S:AC  =S43*(S20/S27)*(1+S$154)   <- as written in S163  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=648901.5496, T=600705.1338, U=973336.0744, V=427573.6141, W=332238.8389, X=528526.8646, Y=224467.4054, Z=247998.7775, AA=274254.906, AB=96598.49794, AC=459118.0628
[164] E="Cost per person counterfactually receiving VAS" | F="$" | G="calc" | H="-"
    I:AJ  =I20/I163   <- as written in I164  fmt "$"#,##0.00
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0.9227097706, T=0.9630047547, U=0.9593667846, V=0.9203271368, W=1.282817811, X=1.570082914, Y=1.237900886, Z=1.15425327, AA=1.231756635, AB=0.9132595422, AC=0.852727069, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[166] C="Counterfactual program outcomes"
[167] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AJ  =I103*(I20/I27)*(1+I$160)   <- as written in I167  fmt #,##0
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=682.9056857, T=157.6878914, U=892.8619668, V=414.9610936, W=528.641678, X=161.4086805, Y=22.37556971, Z=28.7062752, AA=17.24961649, AB=2.891520177, AC=726.2417355, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[168] E="Cost per life counterfactually saved" | F="$" | G="calc" | H="-"
    I:AJ  =I20/I167   <- as written in I168
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=876.7649949, T=3668.524545, U=1045.835006, V=948.2999878, W=806.2207686, X=5141.179505, Y=12418.38325, Z=9971.805746, AA=19583.93105, AB=30509.73004, AC=539.0800072, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
```
