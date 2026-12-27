# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AO  =F153   <- as written in F4
        values: F=xcash, H=-, I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[6] A="Costs"
[8] C="GiveWell costs"
[9] E="Grant size" | AK="-"
    F:AJ,AL:AO  =Inputs!F8   <- as written in F9
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AL=-, AM=-, AN=-, AO=-
[11] C="Cost breakdown"
[12] E="Percentage of total costs covered by the grantee"
    F:AO  =Inputs!F11   <- as written in F12
        values: F=%, G=input, H=-, I=0.53, J=0.74, K=0.71, L=0.68, M=0.75, N=0.71, O=0.71, P=0.63, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.71, W=0.7, X=0.72, Y=0.7, Z=0.7, AA=0.67, AB=0.7, AC=0.7, AD=0.7, AE=0.71, AF=0.7, AG=0.7, AH=0.7, AI=0.7, AJ=0.7, AK=0.68, AL=0.7, AM=0.7, AN=0.7, AO=0.7
[13] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    F:AO  =Inputs!F12   <- as written in F13
        values: F=%, G=input, H=-, I=0.05, J=0.06, K=0.09, L=0.12, M=0.05, N=0.09, O=0.09, P=0.17, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.09, W=0.1, X=0.08, Y=0.1, Z=0.1, AA=0.13, AB=0.1, AC=0.1, AD=0.1, AE=0.09, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.12, AL=0, AM=0, AN=0, AO=0
[14] E="Percentage of total costs covered by other philanthropic actors"
    F:AO  =Inputs!F13   <- as written in F14
        values: F=%, G=input, H=-, I=0.08, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[15] E="Percentage of total costs covered by domestic governments (financial contributions)"
    F:AO  =Inputs!F14   <- as written in F15
        values: F=%, G=input, H=-, I=0.15, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[16] E="Percentage of total costs covered by domestic governments (in-kind contributions)"
    F:AO  =Inputs!F15   <- as written in F16
        values: F=%, G=input, H=-, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.2, AG=0.2, AH=0.2, AI=0.2, AJ=0.2, AK=0.2, AL=0.3, AM=0.3, AN=0.3, AO=0.3
[18] C="Total costs"
[19] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AO  =IF(I9="-",$H9/I12,I9/I12)   <- as written in I19  fmt "$"#,##0
        values: I=1886792.453, J=1351351.351, K=1408450.704, L=1470588.235, M=1333333.333, N=1408450.704, O=1408450.704, P=1587301.587, Q=1428571.429, R=1428571.429, S=1428571.429, T=1428571.429, U=1428571.429, V=1408450.704, W=1428571.429, X=1388888.889, Y=1428571.429, Z=1428571.429, AA=1492537.313, AB=1428571.429, AC=1428571.429, AD=1428571.429, AE=1408450.704, AF=1428571.429, AG=1428571.429, AH=1428571.429, AI=1428571.429, AJ=1428571.429, AK=1470588.235, AL=1428571.429, AM=1428571.429, AN=1428571.429, AO=1428571.429
[21] C="Total spending attributable to different actors"
[22] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AO  =I$19*I12   <- as written in I22  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[23] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | F="$" | G="calc" | H="-"
    I:AO  =I$19*I13   <- as written in I23  fmt "$"#,##0
        values: I=94339.62264, J=81081.08108, K=126760.5634, L=176470.5882, M=66666.66667, N=126760.5634, O=126760.5634, P=269841.2698, Q=142857.1429, R=142857.1429, S=142857.1429, T=142857.1429, U=142857.1429, V=126760.5634, W=142857.1429, X=111111.1111, Y=142857.1429, Z=142857.1429, AA=194029.8507, AB=142857.1429, AC=142857.1429, AD=142857.1429, AE=126760.5634, AF=142857.1429, AG=142857.1429, AH=142857.1429, AI=142857.1429, AJ=142857.1429, AK=176470.5882, AL=0, AM=0, AN=0, AO=0
[24] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AO  =I$19*I14   <- as written in I24  fmt "$"#,##0
        values: I=150943.3962, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[25] E="Total spending contributed by domestic governments (financial contributions)" | F="$" | G="calc" | H="-"
    I:AO  =I$19*I15   <- as written in I25  fmt "$"#,##0
        values: I=283018.8679, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[26] E="Total spending contributed by domestic governments (in-kind contributions)" | F="$" | G="calc" | H="-"
    I:AO  =I$19*I16   <- as written in I26  fmt "$"#,##0
        values: I=377358.4906, J=270270.2703, K=281690.1408, L=294117.6471, M=266666.6667, N=281690.1408, O=281690.1408, P=317460.3175, Q=285714.2857, R=285714.2857, S=285714.2857, T=285714.2857, U=285714.2857, V=281690.1408, W=285714.2857, X=277777.7778, Y=285714.2857, Z=285714.2857, AA=298507.4627, AB=285714.2857, AC=285714.2857, AD=285714.2857, AE=281690.1408, AF=285714.2857, AG=285714.2857, AH=285714.2857, AI=285714.2857, AJ=285714.2857, AK=294117.6471, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[28] C="Upstream / downstream spending"
[29] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AO  =SUM(I22,I24:I25)   <- as written in I29  fmt "$"#,##0
        values: I=1433962.264, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[30] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AO  =SUM(I23,I26)   <- as written in I30  fmt "$"#,##0
        values: I=471698.1132, J=351351.3514, K=408450.7042, L=470588.2353, M=333333.3333, N=408450.7042, O=408450.7042, P=587301.5873, Q=428571.4286, R=428571.4286, S=428571.4286, T=428571.4286, U=428571.4286, V=408450.7042, W=428571.4286, X=388888.8889, Y=428571.4286, Z=428571.4286, AA=492537.3134, AB=428571.4286, AC=428571.4286, AD=428571.4286, AE=408450.7042, AF=428571.4286, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286, AK=470588.2353, AL=428571.4286, AM=428571.4286, AN=428571.4286, AO=428571.4286
[32] C="Cost per child covered"
[33] E="Cost per vitamin A supplement delivered"
    F:AO  =Inputs!F18   <- as written in F33
        values: F=$, G=input, H=-, I=1.541092847, J=1.16628269, K=0.8605225188, L=0.5681609661, M=1.361168893, N=0.8289748553, O=0.8722898502, P=0.4866138955, Q=0.7576535162, R=0.73, S=0.7041515304, T=0.7874537914, U=0.7041515304, V=0.9389156587, W=0.7041515304, X=0.91, Y=0.7041515304, Z=0.7041515304, AA=0.5853970504, AB=0.7041515304, AC=0.7041515304, AD=0.7041515304, AE=0.8405199189, AF=0.5868021311, AG=0.6454783936, AH=0.7077697363, AI=0.7230544151, AJ=0.7428691424, AK=0.6130206367, AL=1.52598, AM=0.97, AN=1.0895, AO=1.01732
[34] E="Supplementation rounds delivered per year"
    F:AO  =Inputs!F19   <- as written in F34
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=, AL=-, AM=-, AN=-, AO=-
[35] E="Total cost per child receiving a year of vitamin A supplementation (VAS)" | F="$" | G="calc" | H="-"
    I:AO  =I33*$H34   <- as written in I35  fmt "$"#,##0.00
        values: I=3.082185694, J=2.332565381, K=1.721045038, L=1.136321932, M=2.722337786, N=1.657949711, O=1.7445797, P=0.9732277909, Q=1.515307032, R=1.46, S=1.408303061, T=1.574907583, U=1.408303061, V=1.877831317, W=1.408303061, X=1.82, Y=1.408303061, Z=1.408303061, AA=1.170794101, AB=1.408303061, AC=1.408303061, AD=1.408303061, AE=1.681039838, AF=1.173604262, AG=1.290956787, AH=1.415539473, AI=1.44610883, AJ=1.485738285, AK=1.226041273, AL=3.05196, AM=1.94, AN=2.179, AO=2.03464
[36] E="Upstream costs per child receiving a year of VAS" | F="$" | G="calc" | H="-"
    I:AO  =(I29/I19)*I35   <- as written in I36  fmt "$"#,##0.00
        values: I=2.342461127, J=1.726098382, K=1.221941977, L=0.7726989139, M=2.041753339, N=1.177144295, O=1.238651587, P=0.6131335083, Q=1.060714923, R=1.022, S=0.9858121425, T=1.102435308, U=0.9858121425, V=1.333260235, W=0.9858121425, X=1.3104, Y=0.9858121425, Z=0.9858121425, AA=0.7844320475, AB=0.9858121425, AC=0.9858121425, AD=0.9858121425, AE=1.193538285, AF=0.8215229835, AG=0.9036697511, AH=0.9908776309, AI=1.012276181, AJ=1.040016799, AK=0.8337080659, AL=2.136372, AM=1.358, AN=1.5253, AO=1.424248
[38] A="Outputs"
[40] C="Total children covered"
[41] E="Total people under age 5 receiving a year of VAS" | F="#" | G="calc" | H="-"
    I:AO  =I22/I36   <- as written in I41  fmt #,##0
        values: I=426901.4279, J=579341.2534, K=818369.4636, L=1294165.143, M=489775.1265, N=849513.5258, O=807329.527, P=1630966.154, Q=942760.3766, R=978473.5812, S=1014392.05, T=907082.7039, U=1014392.05, V=750041.1199, W=1014392.05, X=763125.7631, Y=1014392.05, Z=1014392.05, AA=1274807.682, AB=1014392.05, AC=1014392.05, AD=1014392.05, AE=837844.9294, AF=1217251.398, AG=1106598.953, AH=1009206.353, AI=987872.6959, AJ=961522.9298, AK=1199460.628, AL=468083.2739, AM=736377.025, AN=655608.7327, AO=702124.9108
[42] E="Best guess of the proportion of people under age 5 who receive VAS in the absence of campaigns"
    F:AO  =Inputs!F161   <- as written in F42  fmt 0%
        values: F=%, G=input, H=-, I=0.29, J=0.225, K=0.4, L=0.2, M=0.183, N=0.33, O=0.214, P=0.15, Q=0.4566666667, R=0.4566666667, S=0.4566666667, T=0.4566666667, U=0.4566666667, V=0.4566666667, W=0.4566666667, X=0.4566666667, Y=0.4566666667, Z=0.4566666667, AA=0.4566666667, AB=0.4566666667, AC=0.4566666667, AD=0.4566666667, AE=0.4566666667, AF=0.43, AG=0.4, AH=0.53, AI=0.38, AJ=0.43, AK=0.57, AL=0.3, AM=0.1, AN=0.3, AO=0.3
[43] E="Additional people under age 5 receiving a year of VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AO  =I41*(1-I42)   <- as written in I43  fmt #,##0
        values: I=303100.0138, J=448989.4714, K=491021.6782, L=1035332.114, M=400146.2784, N=569174.0623, O=634561.0082, P=1386321.231, Q=512233.138, R=531637.3125, S=551153.0137, T=492848.2691, U=551153.0137, V=407522.3418, W=551153.0137, X=414631.6646, Y=551153.0137, Z=551153.0137, AA=692645.5071, AB=551153.0137, AC=551153.0137, AD=551153.0137, AE=455229.0783, AF=693833.2968, AG=663959.3715, AH=474326.9859, AI=612481.0714, AJ=548068.07, AK=515768.0699, AL=327658.2917, AM=662739.3225, AN=458926.1129, AO=491487.4376
[45] A="Outcomes"
[47] C="Mortality reduction among people under age 5"
[48] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in GiveWell's meta-analysis"
    F:AO  =Inputs!F166   <- as written in F48
        values: F=%, G=input, H=0.19, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[49] E="Proportion of participating children that received VAS in the trials from GiveWell's meta-analysis"
    F:AO  =Inputs!F167   <- as written in F49
        values: F=%, G=input, H=0.8817054658, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[50] E="Implied reduction in all-cause mortality for children under age 5 receiving vitamin A supplementation" | F="%" | G="calc" | I:AO="-"
    H  =H48/H49   <- as written in H50  fmt 0%
        values: H=0.2154914621
[51] E="Internal validity adjustment"
    F:AO  =Inputs!F168   <- as written in F51
        values: F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[52] E="External validity adjustment" | G="supp"
    F,H:AO  ='External validity'!F193   <- as written in F52
        values: F=%, H=-, I=-0.452207812, J=-0.6440103784, K=-0.7630016053, L=-0.4257636826, M=-0.6166356372, N=-0.4363038563, O=-0.5576328985, P=-0.2240822599, Q=-0.8094366473, R=-0.8774092405, S=-0.908825293, T=-0.832404872, U=-0.9058883793, V=-0.7945845424, W=-0.9035115356, X=-0.8752241528, Y=-0.8732476484, Z=-0.8756727956, AA=-0.8142692794, AB=-0.8836186697, AC=-0.8992223101, AD=-0.8612509469, AE=-0.7424322192, AF=-0.8400523402, AG=-0.7926932824, AH=-0.8275731116, AI=-0.6195538263, AJ=-0.7058322732, AK=-0.8752012453, AL=-0.6562360452, AM=-0.3497619563, AN=-0.6482479105, AO=-0.6720663837
[53] E="Adjustment for supplementation frequency in VAS trials vs. current contexts" | F="%" | G="input" | I:AO="-"
    H  =Inputs!$H$154   <- as written in H53  fmt 0%
        values: H=-0.17
[54] E="Expected reduction in all-cause mortality among 6-59-month-olds receiving vitamin A supplementation" | F="%" | G="calc" | H="-"
    I:AO  =$H50*(1+$H51)*(1+I52)*(1+$H53)   <- as written in I54  fmt 0.0%
        values: I=0.07838157426, J=0.05093724878, K=0.03391123072, L=0.0821653677, M=0.05485420005, N=0.08065721292, O=0.06329668544, P=0.1110232225, Q=0.02726701094, R=0.01754106198, S=0.0130458543, T=0.02398057193, U=0.0134660865, V=0.02939214414, W=0.01380618035, X=0.01785371815, Y=0.01813652892, Z=0.01778952351, AA=0.02657552733, AB=0.01665257754, AC=0.01441990987, AD=0.01985309291, AE=0.0368544287, AF=0.02288632376, AG=0.02966275758, AH=0.0246719308, AI=0.05443664709, AJ=0.04209138069, AK=0.01785699591, AL=0.04918792297, AM=0.09304017585, AN=0.05033091586, AO=0.04692281792
[55] G="supp"
    E:F,H:AO  ='Counterfactual mortality'!E27   <- as written in E55
        values: E=Annual all-cause mortality rate among 6-…, F=%, H=-, I=0.00768056853, J=0.007760641772, K=0.006878675197, L=0.007638451922, M=0.01077486656, N=0.005417604289, O=0.01094252387, P=0.01362766939, Q=0.01195042916, R=0.007928145573, S=0.004601330576, T=0.006013056348, U=0.006520131961, V=0.006272774062, W=0.007450087834, X=0.007166262519, Y=0.006228973904, Z=0.008121068993, AA=0.008329894109, AB=0.004960983213, AC=0.004491957727, AD=0.007658186902, AE=0.01384932008, AF=0.01413848944, AG=0.0106942287, AH=0.006998095299, AI=0.02369001162, AJ=0.02294391144, AK=0.005355243255, AL=0.006324333487, AM=0.01422891006, AN=0.006114477618, AO=0.006269979515
[56] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received VAS"
    F:AO  =Inputs!F169   <- as written in F56
        values: F=%, G=input, H=-, I=0.37594444, J=0.5262963, K=0.46144444, L=0.5510321, M=0.43696296, N=0.38544444, O=0.61562963, P=0.4996, Q=0.46496296, R=0.46496296, S=0.46496296, T=0.46496296, U=0.46496296, V=0.46496296, W=0.46496296, X=0.46496296, Y=0.46496296, Z=0.46496296, AA=0.46496296, AB=0.46496296, AC=0.46496296, AD=0.46496296, AE=0.46496296, AF=0.46496296, AG=0.46496296, AH=0.46496296, AI=0.46496296, AJ=0.46496296, AK=0.46496296, AL=0.28254198, AM=0.47053148, AN=0.58367654, AO=0.54961975
[57] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS" | F="%" | G="calc" | H="-"
    I:AO  =I55/((1-I54)*I56+(1-I56))   <- as written in I57  fmt 0.00%
        values: I=0.00791376435, J=0.007974420725, K=0.00698802485, L=0.008000689165, M=0.01103947453, N=0.005591435732, O=0.01138621406, P=0.01442794725, Q=0.01210388402, R=0.007993338797, S=0.004629411843, T=0.006080858391, U=0.006561213236, V=0.00635968719, W=0.007498221637, X=0.007226249914, Y=0.006281948408, Z=0.008188802422, AA=0.008434111352, AB=0.00499969501, AC=0.004522278355, AD=0.007729537902, AE=0.01409077888, AF=0.01429055947, AG=0.01084378712, AH=0.007079305796, AI=0.02430520116, AJ=0.02340190862, AK=0.005400079258, AL=0.006413465607, AM=0.01488034682, AN=0.006299539017, AO=0.006435961068
[58] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AO  =I43*I54*I57   <- as written in I58  fmt #,##0
        values: I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[60] C="Long-term income increases for people under age 5"
[61] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)"
    F:AO  =Inputs!F172   <- as written in F61
        values: F=#, G=input, H=0.30647, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[62] E="Adjustment for income increases generated by VAS compared to SMC"
    F:AO  =Inputs!F173   <- as written in F62
        values: F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[63] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by VAS" | F="#" | G="calc" | I:AO="-"
    H  =H61*(1+H62)   <- as written in H63  fmt 0.00
        values: H=0.245176
[64] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation"
    F:AO  =Inputs!F178   <- as written in F64
        values: F=UoV, G=input, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[65] E="Units of value generated from deaths averted among people under age 15" | F="UoV" | G="calc" | H="-"
    I:AO  =I58*$H64   <- as written in I65  fmt #,##0
        values: I=22323.02232, J=21654.1294, K=13815.5634, L=80810.13416, M=28770.47361, N=30477.65795, O=54300.47603, P=263664.8221, Q=20072.42751, R=8850.534501, S=3952.214163, T=8533.1151, U=5781.861446, V=9044.579662, W=6774.448468, X=6351.467182, Y=7455.738478, Z=9532.939488, AA=18433.26151, AB=5448.376423, AC=4267.386358, AD=10042.08364, AE=28068.85003, AF=26943.27278, AG=25357.35509, AH=9836.522413, AI=96217.30774, AJ=64098.65159, AK=5905.177103, AL=12272.76331, AM=108942.2291, AN=17276.52188, AO=17623.00064
[66] E="Units of value generated from long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AO  =I65*$H63   <- as written in I66  fmt #,##0
        values: I=5473.069321, J=5309.072831, K=3387.244572, L=19812.70545, M=7053.829639, N=7472.390266, O=13313.17351, P=64644.28641, Q=4921.277487, R=2169.938647, S=968.9880596, T=2092.115028, U=1417.573662, V=2217.513863, W=1660.932178, X=1557.227318, Y=1827.968137, Z=2337.247972, AA=4519.393324, AB=1335.811138, AC=1046.260718, AD=2462.077898, AE=6881.808374, AF=6605.843847, AG=6217.014891, AH=2411.679219, AI=23590.17464, AJ=15715.451, AK=1447.807702, AL=3008.987017, AM=26710.01995, AN=4235.788529, AO=4320.736806
[68] A="Value of outcomes"
[70] C="Units of value from mortality reduction among people under age 5"
[71] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation"
    F:AO  =Inputs!F178   <- as written in F71
        values: F=UoV, G=input, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[72] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AO  =I58*$H71   <- as written in I72  fmt #,##0
        values: I=22323.02232, J=21654.1294, K=13815.5634, L=80810.13416, M=28770.47361, N=30477.65795, O=54300.47603, P=263664.8221, Q=20072.42751, R=8850.534501, S=3952.214163, T=8533.1151, U=5781.861446, V=9044.579662, W=6774.448468, X=6351.467182, Y=7455.738478, Z=9532.939488, AA=18433.26151, AB=5448.376423, AC=4267.386358, AD=10042.08364, AE=28068.85003, AF=26943.27278, AG=25357.35509, AH=9836.522413, AI=96217.30774, AJ=64098.65159, AK=5905.177103, AL=12272.76331, AM=108942.2291, AN=17276.52188, AO=17623.00064
[74] C="Units of value from long-term income increases for children age 14 and under"
[75] E="Units of value generated from long-term income increases per person receiving a year of VAS" | F="UoV" | G="calc"
    H  =H43   <- as written in H75  (pattern 1 of 2 in this row)
        values: H=-
    I:AO  =I66/I43   <- as written in I75  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: I=0.01805697483, J=0.01182449293, K=0.006898360545, L=0.01913656998, M=0.01762812756, N=0.01312847995, O=0.02098013168, P=0.0466300919, Q=0.009607495342, R=0.004081614657, S=0.001758110789, T=0.0042449475, U=0.002572014716, V=0.005441453476, W=0.003013559096, X=0.003755688363, Y=0.003316625495, Z=0.004240651713, AA=0.006524828758, AB=0.002423666576, AC=0.001898312613, AD=0.004467140407, AE=0.01511724251, AF=0.009520793939, AG=0.009363547165, AH=0.005084423385, AI=0.03851576113, AJ=0.02867426851, AK=0.002807090601, AL=0.009183308017, AM=0.04030245233, AN=0.009229783204, AO=0.008791143935
[76] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AO  =I43*I75   <- as written in I76  fmt #,##0
        values: I=5473.069321, J=5309.072831, K=3387.244572, L=19812.70545, M=7053.829639, N=7472.390266, O=13313.17351, P=64644.28641, Q=4921.277487, R=2169.938647, S=968.9880596, T=2092.115028, U=1417.573662, V=2217.513863, W=1660.932178, X=1557.227318, Y=1827.968137, Z=2337.247972, AA=4519.393324, AB=1335.811138, AC=1046.260718, AD=2462.077898, AE=6881.808374, AF=6605.843847, AG=6217.014891, AH=2411.679219, AI=23590.17464, AJ=15715.451, AK=1447.807702, AL=3008.987017, AM=26710.01995, AN=4235.788529, AO=4320.736806
[78] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[80] C="Summary of outcomes"
[81] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AO  =F58   <- as written in F81
        values: F=#, H=-, I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[82] E="Additional people under age 5 receiving a year of VAS as a result of the program" | G="feed"
    F,H:AO  =F43   <- as written in F82
        values: F=#, H=-, I=303100.0138, J=448989.4714, K=491021.6782, L=1035332.114, M=400146.2784, N=569174.0623, O=634561.0082, P=1386321.231, Q=512233.138, R=531637.3125, S=551153.0137, T=492848.2691, U=551153.0137, V=407522.3418, W=551153.0137, X=414631.6646, Y=551153.0137, Z=551153.0137, AA=692645.5071, AB=551153.0137, AC=551153.0137, AD=551153.0137, AE=455229.0783, AF=693833.2968, AG=663959.3715, AH=474326.9859, AI=612481.0714, AJ=548068.07, AK=515768.0699, AL=327658.2917, AM=662739.3225, AN=458926.1129, AO=491487.4376
[84] C="Value of individual outcomes"
[85] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | G="feed"
    F,H:AO  =F71   <- as written in F85
        values: F=UoV, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[86] E="Units of value generated from long-term income increases per person receiving a year of VAS" | G="feed"
    F,H:AO  =F75   <- as written in F86
        values: F=UoV, H=-, I=0.01805697483, J=0.01182449293, K=0.006898360545, L=0.01913656998, M=0.01762812756, N=0.01312847995, O=0.02098013168, P=0.0466300919, Q=0.009607495342, R=0.004081614657, S=0.001758110789, T=0.0042449475, U=0.002572014716, V=0.005441453476, W=0.003013559096, X=0.003755688363, Y=0.003316625495, Z=0.004240651713, AA=0.006524828758, AB=0.002423666576, AC=0.001898312613, AD=0.004467140407, AE=0.01511724251, AF=0.009520793939, AG=0.009363547165, AH=0.005084423385, AI=0.03851576113, AJ=0.02867426851, AK=0.002807090601, AL=0.009183308017, AM=0.04030245233, AN=0.009229783204, AO=0.008791143935
[88] C="Total value of outcomes"
[89] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AO  =I81*$H85   <- as written in I89  fmt #,##0
        values: I=22323.02232, J=21654.1294, K=13815.5634, L=80810.13416, M=28770.47361, N=30477.65795, O=54300.47603, P=263664.8221, Q=20072.42751, R=8850.534501, S=3952.214163, T=8533.1151, U=5781.861446, V=9044.579662, W=6774.448468, X=6351.467182, Y=7455.738478, Z=9532.939488, AA=18433.26151, AB=5448.376423, AC=4267.386358, AD=10042.08364, AE=28068.85003, AF=26943.27278, AG=25357.35509, AH=9836.522413, AI=96217.30774, AJ=64098.65159, AK=5905.177103, AL=12272.76331, AM=108942.2291, AN=17276.52188, AO=17623.00064
[90] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AO  =I82*I86   <- as written in I90  fmt #,##0
        values: I=5473.069321, J=5309.072831, K=3387.244572, L=19812.70545, M=7053.829639, N=7472.390266, O=13313.17351, P=64644.28641, Q=4921.277487, R=2169.938647, S=968.9880596, T=2092.115028, U=1417.573662, V=2217.513863, W=1660.932178, X=1557.227318, Y=1827.968137, Z=2337.247972, AA=4519.393324, AB=1335.811138, AC=1046.260718, AD=2462.077898, AE=6881.808374, AF=6605.843847, AG=6217.014891, AH=2411.679219, AI=23590.17464, AJ=15715.451, AK=1447.807702, AL=3008.987017, AM=26710.01995, AN=4235.788529, AO=4320.736806
[92] C="Initial cost-effectiveness (before final adjustments)"
[93] E="Total spending contributed by grantee" | G="feed"
    F,H:AO  =F22   <- as written in F93
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[94] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AO  =SUM(I89:I90)   <- as written in I94  fmt #,##0
        values: I=27796.09164, J=26963.20223, K=17202.80797, L=100622.8396, M=35824.30325, N=37950.04822, O=67613.64954, P=328309.1085, Q=24993.705, R=11020.47315, S=4921.202223, T=10625.23013, U=7199.435108, V=11262.09353, W=8435.380646, X=7908.6945, Y=9283.706615, Z=11870.18746, AA=22952.65483, AB=6784.187561, AC=5313.647076, AD=12504.16154, AE=34950.6584, AF=33549.11662, AG=31574.36998, AH=12248.20163, AI=119807.4824, AJ=79814.10259, AK=7352.984805, AL=15281.75033, AM=135652.249, AN=21512.31041, AO=21943.73745
[95] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AO  =I94/I93   <- as written in I95  fmt #,##0.000
        values: I=0.02779609164, J=0.02696320223, K=0.01720280797, L=0.1006228396, M=0.03582430325, N=0.03795004822, O=0.06761364954, P=0.3283091085, Q=0.024993705, R=0.01102047315, S=0.004921202223, T=0.01062523013, U=0.007199435108, V=0.01126209353, W=0.008435380646, X=0.0079086945, Y=0.009283706615, Z=0.01187018746, AA=0.02295265483, AB=0.006784187561, AC=0.005313647076, AD=0.01250416154, AE=0.0349506584, AF=0.03354911662, AG=0.03157436998, AH=0.01224820163, AI=0.1198074824, AJ=0.07981410259, AK=0.007352984805, AL=0.01528175033, AM=0.135652249, AN=0.02151231041, AO=0.02194373745
[96] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note]
    F:AO  =Inputs!F185   <- as written in F96
        values: F=UoV, G=input, H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[97] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AO  =I95/$H96   <- as written in I97  fmt 0.0
        values: I=8.286210059, J=8.037919879, K=5.128277827, L=29.9963749, M=10.6794763, N=11.3131758, O=20.1561036, P=97.8712501, Q=7.450798926, R=3.285280414, S=1.467044932, T=3.167455695, U=2.146202149, V=3.357309144, W=2.51464619, X=2.357637353, Y=2.767538117, Z=3.538586216, AA=6.842347543, AB=2.02241394, AC=1.584035497, AD=3.727578338, AE=10.41903664, AF=10.00122719, AG=9.412541356, AH=3.651274894, AI=35.7154516, AJ=23.79314431, AK=2.191976391, AL=4.555597057, AM=40.43888777, AN=6.412970759, AO=6.541582188
[99] C="Proportion of impact attributed to different outcomes"
[100] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AO  =I89/I94   <- as written in I100  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209, AK=0.8030993209, AL=0.8030993209, AM=0.8030993209, AN=0.8030993209, AO=0.8030993209
[101] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AO  =I90/I94   <- as written in I101  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791, AK=0.1969006791, AL=0.1969006791, AM=0.1969006791, AN=0.1969006791, AO=0.1969006791
[103] C="Cost per life saved (before final adjustments)"
[104] E="Total spending contributed by grantee" | G="feed"
    F,H:AO  =F22   <- as written in F104
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[105] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AO  =I81   <- as written in I105  fmt #,##0
        values: I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[106] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AO  =I104/I105   <- as written in I106  fmt "$"#,##0
        values: I=5318.840267, J=5483.138472, K=8594.118574, L=1469.278467, M=4126.890353, N=3895.725524, O=2186.584699, P=450.3163868, Q=5915.20831, R=13415.30164, S=30042.04355, T=13914.33124, U=20535.35719, V=13127.48568, W=17526.53232, X=18693.72644, Y=15924.99393, Z=12454.98203, AA=6441.214428, AB=21792.28834, AC=27823.25762, AD=11823.5014, AE=4230.048252, AF=4406.761976, AG=4682.37281, AH=12070.58603, AI=1234.004492, AJ=1852.341462, AK=20106.52482, AL=9674.478926, AM=1089.867456, AN=6872.482252, AO=6737.365129
[108] A="Adjustments"
[110] C="Supplemental grantee-level adjustments"
[111] D="Coverage benefits outside of areas supported by Helen Keller" | F="%" | G="input"
    I:AO  =Inputs!I190   <- as written in I111  fmt 0%
        values: I=0.1, J=-, K=0.05, L=0.1, M=0.05, N=0.1, O=0.1, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[112] D="Risk of wastage"
[113] E="Double treatment"
    F:AO  =Inputs!F192   <- as written in F113
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[114] E="Ineffective goods" | AK="-%"
    F:AJ,AL:AO  =Inputs!F193   <- as written in F114
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AL=-, AM=-, AN=-, AO=-
[115] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:AO  =Inputs!F194   <- as written in F115
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-%, AL=-, AM=-, AN=-, AO=-
[116] D="Quality of monitoring and evaluation"
[117] E="Incomplete or unrepresentative monitoring results"
    F:AO  =Inputs!F196   <- as written in F117
        values: F=%, G=input, H=-, I=-0.07, J=-0.07, K=-0.07, L=-0.07, M=-0.05, N=-0.07, O=-0.15, P=-0.07, Q=-0.07, R=-0.07, S=-0.07, T=-0.07, U=-0.07, V=-0.07, W=-0.07, X=-0.07, Y=-0.07, Z=-0.07, AA=-0.07, AB=-0.07, AC=-0.07, AD=-0.07, AE=-0.07, AF=-0.07, AG=-0.07, AH=-0.07, AI=-0.07, AJ=-0.07, AK=-0.07, AL=-0.15, AM=-0.15, AN=-0.15, AO=-0.15
[118] E="Biased monitoring results"
    F:AO  =Inputs!F197   <- as written in F118
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02, AK=-0.02, AL=-0.02, AM=-0.02, AN=-0.02, AO=-0.02
[119] D="Confidence in funds being used for intended purpose"
[120] E="Change of priorities"
    F:AO  =Inputs!F199   <- as written in F120
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=-0.05, AM=-0.05, AN=-0.05, AO=-0.05
[121] E="Non-funding bottlenecks"
    F:AO  =Inputs!F200   <- as written in F121
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[122] E="Within-org fungibility"
    F:AO  =Inputs!F201   <- as written in F122
        values: F=%, G=input, H=-, I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05, AK=-0.05, AL=-0.02, AM=-0.02, AN=-0.02, AO=-0.02
[124] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | H="-"
    I:AO  =SUM($H111:$H122,I111:I122)   <- as written in I124  fmt 0%
        values: I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[126] C="Supplemental intervention-level adjustments"
[127] D="Adjustments not affecting cost per life saved"
[128] E="Short-term consequences of reduced infectious disease morbidity"
    F:AO  =Inputs!F204   <- as written in F128
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[129] E="Short-term anemia effects"
    F:AO  =Inputs!F205   <- as written in F129
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[130] E="Investment of income increases"
    F:AO  =Inputs!F206   <- as written in F130
        values: F=%, G=input, H=0.03, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[131] E="Vision benefits"
    F:AO  =Inputs!F207   <- as written in F131
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[132] E="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    F:AO  =Inputs!F208   <- as written in F132
        values: F=%, G=input, H=-, I=0.18, J=0.18, K=0.18, L=0.18, M=0.18, N=0.18, O=0.18, P=0.18, Q=0.18, R=0.18, S=0.18, T=0.18, U=0.18, V=0.18, W=0.18, X=0.18, Y=0.18, Z=0.18, AA=0.18, AB=0.18, AC=0.18, AD=0.18, AE=0.18, AF=0.18, AG=0.18, AH=0.18, AI=0.18, AJ=0.18, AK=0.18, AL=0, AM=0, AN=0, AO=0
[133] E="Treatment costs averted from prevention"
    F:AO  =Inputs!F209   <- as written in F133
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[134] D="Adjustments affecting cost per life saved"
[135] E="Interaction between VAS and vaccines"
    F:AO  =Inputs!F210   <- as written in F135
        values: F=%, G=input, H=0.015, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[136] E="Children reached by VAS campaigns may have lower than average baseline mortality rates"
    F:I  =Inputs!F211   <- as written in F136
        values: F=%, G=input, H=-0.1, I=
[137] E="Marginal funding going to lower priority areas"
    F:AO  =Inputs!F212   <- as written in F137
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[139] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AO  =SUM($H128:$H138,I128:I138)   <- as written in I139  fmt 0%
        values: I=0.565, J=0.565, K=0.565, L=0.565, M=0.565, N=0.565, O=0.565, P=0.565, Q=0.565, R=0.565, S=0.565, T=0.565, U=0.565, V=0.565, W=0.565, X=0.565, Y=0.565, Z=0.565, AA=0.565, AB=0.565, AC=0.565, AD=0.565, AE=0.565, AF=0.565, AG=0.565, AH=0.565, AI=0.565, AJ=0.565, AK=0.565, AL=0.385, AM=0.385, AN=0.385, AO=0.385
[141] C="Leverage and funging adjustment"
[142] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AO  =LeverageFunging!F133   <- as written in F142
        values: F=%, H=-, I=-0.01833780533, J=-0.03518310036, K=-0.06549112545, L=-0.01067378404, M=-0.02315151842, N=-0.02420126536, O=-0.01378466208, P=-0.004246113154, Q=-0.05351980769, R=-0.1137931762, S=-0.271815346, T=-0.1258945236, U=-0.1858004503, V=-0.1129104999, W=-0.15857711, X=-0.1526666188, Y=-0.1440866607, Z=-0.1056474168, AA=-0.06321315743, AB=-0.1971729515, AC=-0.2517401449, AD=-0.1069770477, AE=-0.03638296582, AF=-0.03737966207, AG=-0.03971748741, AH=-0.1023868385, AI=-0.01116506464, AJ=-0.01675967331, AK=-0.188136041, AL=-0.06669371383, AM=-0.003794598344, AN=-0.04737736968, AO=-0.04644590218
[143] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AO  =LeverageFunging!F134   <- as written in F143
        values: F=%, H=-, I=-0.4312943169, J=-0.2182221413, K=-0.153989403, L=-0.3262977865, M=-0.243082613, N=-0.284714654, O=-0.3764015403, P=-0.3950269901, Q=-0.1673380867, R=-0.1569156105, S=-0.03411731776, T=-0.1231694547, U=-0.08661023924, V=-0.1275141675, W=-0.1032240205, X=-0.09677914294, Y=-0.11206721, Z=-0.1635789542, AA=-0.2053065202, AB=-0.07966986212, AC=-0.04636875334, AD=-0.1347143571, AE=-0.1766430087, AF=-0.2194229203, AG=-0.2175105468, AH=-0.1662461523, AI=-0.1931862167, AJ=-0.1897719551, AK=-0.1104874018, AL=-0.1636226123, AM=-0.6904205789, AN=-0.2624949456, AO=-0.3842303164
[145] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:AO  =LeverageFunging!H135   <- as written in H145
        values: H=-, I=-0.4496321222, J=-0.2534052417, K=-0.2194805285, L=-0.3369715706, M=-0.2662341315, N=-0.3089159194, O=-0.3901862024, P=-0.3992731032, Q=-0.2208578944, R=-0.2707087867, S=-0.3059326638, T=-0.2490639783, U=-0.2724106895, V=-0.2404246674, W=-0.2618011305, X=-0.2494457617, Y=-0.2561538706, Z=-0.269226371, AA=-0.2685196777, AB=-0.2768428136, AC=-0.2981088983, AD=-0.2416914048, AE=-0.2130259745, AF=-0.2568025823, AG=-0.2572280343, AH=-0.2686329908, AI=-0.2043512813, AJ=-0.2065316284, AK=-0.2986234428, AL=-0.2303163262, AM=-0.6942151773, AN=-0.3098723153, AO=-0.4306762186
[147] A="Cost-effectiveness (after final adustments)"
[149] C="Cost-effectiveness after all adjustments"
[150] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F130   <- as written in F150  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:AO  =I94*(1+I124)*(1+I139)*(1+I145)   <- as written in I150  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=22983.82933, J=27093.75496, K=19122.24233, L=100233.8229, M=38258.90618, N=39402.95529, O=56784.34736, P=265443.9322, Q=26209.58276, R=10817.17896, S=4597.117572, T=10738.7585, U=7050.136484, V=11513.37831, W=8380.903763, X=7989.133431, Y=9294.313301, Z=11674.90183, AA=22596.87413, AB=6603.031144, AC=5019.670794, AD=12761.84152, AE=37019.32989, AF=33558.15491, AG=31564.79627, AH=12056.47879, AI=128297.4731, AJ=85235.80126, AK=6941.09051, AL=12380.80092, AM=43662.2679, AN=15627.15325, AO=13150.2282
[151] E="Total spending contributed by grantee" | G="feed"
    F,H:AO  =F22   <- as written in F151
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000
[152] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AO  =I150/I151   <- as written in I152  fmt #,##0.000
        values: I=0.02298382933, J=0.02709375496, K=0.01912224233, L=0.1002338229, M=0.03825890618, N=0.03940295529, O=0.05678434736, P=0.2654439322, Q=0.02620958276, R=0.01081717896, S=0.004597117572, T=0.0107387585, U=0.007050136484, V=0.01151337831, W=0.008380903763, X=0.007989133431, Y=0.009294313301, Z=0.01167490183, AA=0.02259687413, AB=0.006603031144, AC=0.005019670794, AD=0.01276184152, AE=0.03701932989, AF=0.03355815491, AG=0.03156479627, AH=0.01205647879, AI=0.1282974731, AJ=0.08523580126, AK=0.00694109051, AL=0.01238080092, AM=0.0436622679, AN=0.01562715325, AO=0.0131502282
[153] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc" | H="-"
    I:AO  =I152/$H96   <- as written in I153  fmt #,##0.0
        values: I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[155] A="Counterfactual impact"
[157] C="Adjustments affecting program outputs (people covered)"
[158] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AO  =F124   <- as written in F158
        values: F=%, H=-, I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[159] E="Leverage and funging adjustment for counterfactual output estimates" | G="supp"
    F,H  =LeverageFunging!F138   <- as written in F159  (pattern 1 of 2 in this row)
        values: F=, H=
    I:AP  =LeverageFunging!I140   <- as written in I159  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.4496321222, J=-0.2534052417, K=-0.2194805285, L=-0.3369715706, M=-0.2662341315, N=-0.3089159194, O=-0.3901862024, P=-0.3992731032, Q=-0.2208578944, R=-0.2707087867, S=-0.3059326638, T=-0.2490639783, U=-0.2724106895, V=-0.2404246674, W=-0.2618011305, X=-0.2494457617, Y=-0.2561538706, Z=-0.269226371, AA=-0.2685196777, AB=-0.2768428136, AC=-0.2981088983, AD=-0.2416914048, AE=-0.2130259745, AF=-0.2568025823, AG=-0.2572280343, AH=-0.2686329908, AI=-0.2043512813, AJ=-0.2065316284, AK=-0.2986234428, AL=-0.2303163262, AM=-0.6942151773, AN=-0.3098723153, AO=-0.4306762186, AP=
[160] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AO  =((1+I158)*(1+I159))-1   <- as written in I160  fmt 0%
        values: I=-0.4716468373, J=-0.3579285079, K=-0.2897272809, L=-0.3634927077, M=-0.3175977423, N=-0.3365592826, O=-0.4633638581, P=-0.4833748688, Q=-0.3299377892, R=-0.3728095566, S=-0.4031020908, T=-0.3541950213, U=-0.374273193, V=-0.346765214, W=-0.3651489723, X=-0.3545233551, Y=-0.3602923288, Z=-0.371534679, AA=-0.3709269228, AB=-0.3780848197, AC=-0.3963736525, AD=-0.3478546081, AE=-0.3232023381, AF=-0.3608502208, AG=-0.3612161095, AH=-0.371024372, AI=-0.3157421019, AJ=-0.3176172004, AK=-0.3968161608, AL=-0.4150404079, AM=-0.7676035347, AN=-0.4755029597, AO=-0.5673139261
[162] C="Adjustments affecting program outcomes (lives saved)"
[163] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AO  =F124   <- as written in F163
        values: F=%, H=-, I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[164] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AO  =SUM($H135:$H138,I135:I138)   <- as written in I164  fmt 0%
        values: I=-0.085, J=-0.085, K=-0.085, L=-0.085, M=-0.085, N=-0.085, O=-0.085, P=-0.085, Q=-0.085, R=-0.085, S=-0.085, T=-0.085, U=-0.085, V=-0.085, W=-0.085, X=-0.085, Y=-0.085, Z=-0.085, AA=-0.085, AB=-0.085, AC=-0.085, AD=-0.085, AE=-0.085, AF=-0.085, AG=-0.085, AH=-0.085, AI=-0.085, AJ=-0.085, AK=-0.085, AL=-0.085, AM=-0.085, AN=-0.085, AO=-0.085
[165] E="Leverage and funging adjustment for counterfactual output estimates" | G="supp"
    F,H  =LeverageFunging!F138   <- as written in F165  (pattern 1 of 2 in this row)
        values: F=, H=
    I:AP  =LeverageFunging!I140   <- as written in I165  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.4496321222, J=-0.2534052417, K=-0.2194805285, L=-0.3369715706, M=-0.2662341315, N=-0.3089159194, O=-0.3901862024, P=-0.3992731032, Q=-0.2208578944, R=-0.2707087867, S=-0.3059326638, T=-0.2490639783, U=-0.2724106895, V=-0.2404246674, W=-0.2618011305, X=-0.2494457617, Y=-0.2561538706, Z=-0.269226371, AA=-0.2685196777, AB=-0.2768428136, AC=-0.2981088983, AD=-0.2416914048, AE=-0.2130259745, AF=-0.2568025823, AG=-0.2572280343, AH=-0.2686329908, AI=-0.2043512813, AJ=-0.2065316284, AK=-0.2986234428, AL=-0.2303163262, AM=-0.6942151773, AN=-0.3098723153, AO=-0.4306762186, AP=
[166] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AO  =((1+I163)*(1+I164)*(1+I165))-1   <- as written in I166  fmt 0%
        values: I=-0.5165568561, J=-0.4125045847, K=-0.350100462, L=-0.4175958276, M=-0.3756019342, N=-0.3929517436, O=-0.5089779301, P=-0.5272880049, Q=-0.3868930771, R=-0.4261207443, S=-0.4538384131, T=-0.4090884445, U=-0.4274599716, V=-0.4022901708, W=-0.4191113096, X=-0.4093888699, Y=-0.4146674808, Z=-0.4249542313, AA=-0.4243981344, AB=-0.4309476101, AC=-0.4476818921, AD=-0.4032869664, AE=-0.3807301393, AF=-0.415177952, AG=-0.4155127402, AH=-0.4244873004, AI=-0.3739040233, AJ=-0.3756197384, AK=-0.4480867872, AL=-0.4647619732, AM=-0.7873572343, AN=-0.5200852081, AO=-0.6040922424
[168] C="Counterfactual program outputs"
[169] E="Total people receiving vitamin A supplements who wouldn't have received VAS otherwise" | F="#" | G="calc" | H="-"
    I:AM  =I43*(1+I$160)   <- as written in I169  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=160143.8509, J=288283.3399, K=348759.3025, L=658996.4405, M=273060.7238, N=377613.2482, O=340528.3712, P=716208.3879, Q=343228.0689, R=333437.8418, S=328982.0815, T=318283.8659, U=344871.2155, V=266207.7697, W=349900.0572, X=267635.0558, Y=352576.8109, Z=346380.5557, AA=435724.6406, AB=342770.4259, AC=332690.4806, AD=359431.8981, AE=308097.9758, AF=443463.3984, AG=424126.5505, AH=298340.1138, AI=419095.0105, AJ=373992.224, AK=311102.9645, AL=191666.8607, AM=154018.276
    AN:AO  =AN41*(1+AN$160)   <- as written in AN169  (pattern 2 of 2 in this row)  fmt #,##0
        values: AN=343864.8399, AO=303799.671
[170] E="Cost per person counterfactually receiving VAS" | F="$" | G="calc" | H="-"
    I:AO  =I22/I169   <- as written in I170  fmt "$"#,##0.00
        values: I=6.244385871, J=3.468809542, K=2.867307031, L=1.517458879, M=3.662189077, N=2.648212172, O=2.936612877, P=1.396241676, Q=2.91351463, R=2.999059719, S=3.039679229, T=3.141849484, U=2.899633124, V=3.756464362, W=2.85795895, X=3.736431302, Y=2.836261402, Z=2.886998082, AA=2.295027425, AB=2.91740455, AC=3.005796854, AD=2.782168208, AE=3.245720772, AF=2.254977533, AG=2.357786842, AH=3.351879127, AI=2.386093785, AJ=2.673852385, AK=3.214369884, AL=5.217386023, AM=6.492735968, AN=2.908119365, AO=3.2916428
[172] C="Counterfactual program outcomes"
[173] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AO  =I105*(1+I$166)   <- as written in I173  fmt #,##0
        values: I=90.89258553, J=107.1458287, K=75.62143021, L=396.3878772, M=151.2998923, N=155.8241854, O=224.5611936, P=1049.733052, Q=103.649253, R=42.7779614, S=18.17990797, T=42.46783732, U=27.8806949, V=45.53117358, W=33.14338969, X=31.59408222, Y=36.75558822, Z=46.16993966, AA=89.36232011, AB=26.11255785, AC=19.85095043, AD=50.46838607, AE=146.3978243, AF=132.7101511, AG=124.8271514, AH=47.67893607, AI=507.3692848, AJ=337.0762218, AK=27.44945821, AL=55.32473954, AM=195.1088315, AN=69.83136141, AO=58.76299563
[174] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AO  =I22/I173   <- as written in I174  fmt "$"#,##0
        values: I=11001.99751, J=9333.074486, K=13223.76471, L=2522.781491, M=6609.390033, N=6417.489027, O=4453.129162, P=952.6231438, Q=9647.922881, R=23376.52303, S=55005.779, T=23547.23158, U=35867.11176, V=21962.97441, W=30171.92899, X=31651.49705, Y=27206.74729, Z=21659.11429, AA=11190.3988, AB=38295.75049, AC=50375.42174, AD=19814.38437, AE=6830.702608, AF=7535.218605, AG=8011.077626, AH=20973.62237, AI=1970.951002, AJ=2966.688052, AK=36430.59154, AL=18075.09639, AM=5125.344622, AN=14320.21344, AO=17017.51228
```
