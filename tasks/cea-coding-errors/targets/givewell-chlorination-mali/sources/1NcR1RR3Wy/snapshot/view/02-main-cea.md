# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Helen Keller International" | Y="Helen Keller International" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | R="Adamawa" | S="Akwa Ibom" | T="Anambra" | U="Benue" | V="Delta" | W="Ebonyi" | X="Edo" | Y="Ekiti" | Z="Imo" | AA="Kogi" | AB="Nasarawa" | AC="Ogun" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AJ  =F149   <- as written in F4
        values: F=xbenchmark, H=-, I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AJ  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AJ  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, R=0.4659904, S=0.4659904, T=0.4659904, U=0.4659904, V=0.4659904, W=0.4659904, X=0.4659904, Y=0.4659904, Z=0.4659904, AA=0.4659904, AB=0.4659904, AC=0.4659904, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    F:AJ  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, R=0.0697078, S=0.0697078, T=0.0697078, U=0.0697078, V=0.0697078, W=0.0697078, X=0.0697078, Y=0.0697078, Z=0.0697078, AA=0.0697078, AB=0.0697078, AC=0.0697078, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0
[13] E="Percentage of total costs covered by other philanthropic actors"
    F:AJ  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0.1323195, S=0.1323195, T=0.1323195, U=0.1323195, V=0.1323195, W=0.1323195, X=0.1323195, Y=0.1323195, Z=0.1323195, AA=0.1323195, AB=0.1323195, AC=0.1323195, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0
[14] E="Percentage of total costs covered by domestic governments (financial contributions)"
    F:AJ  =Inputs!F14   <- as written in F14
        values: F=%, G=input, H=-, I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0.0319823, S=0.0319823, T=0.0319823, U=0.0319823, V=0.0319823, W=0.0319823, X=0.0319823, Y=0.0319823, Z=0.0319823, AA=0.0319823, AB=0.0319823, AC=0.0319823, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)"
    F:AJ  =Inputs!F15   <- as written in F15
        values: F=%, G=input, H=-, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
[17] C="Total costs"
[18] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AJ  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I18  fmt "$"#,##0
        values: I=2319842.214, J=1561669.631, K=2145966.956, L=2145966.956, M=1809082.135, N=2145966.956, O=1671374.65, P=2312316.763, Q=2764819.988, R=2145966.956, S=2145966.956, T=2145966.956, U=2145966.956, V=2145966.956, W=2145966.956, X=2145966.956, Y=2145966.956, Z=2145966.956, AA=2145966.956, AB=2145966.956, AC=2145966.956, AD=2145966.956, AE=2145966.956, AF=2145966.956, AG=1428571.429, AH=1428571.429, AI=1428571.429, AJ=1428571.429
[20] C="Total spending attributable to different actors"
[21] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AJ  =I$18*I11   <- as written in I21  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[22] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | F="$" | G="calc" | H="-"
    I:AJ  =I$18*I12   <- as written in I22  fmt "$"#,##0
        values: I=148959.8523, J=93168.74168, K=149590.6353, L=149590.6353, M=88034.4594, N=149590.6353, O=116507.8499, P=195582.4576, Q=218091.7655, R=149590.6353, S=149590.6353, T=149590.6353, U=149590.6353, V=149590.6353, W=149590.6353, X=149590.6353, Y=149590.6353, Z=149590.6353, AA=149590.6353, AB=149590.6353, AC=149590.6353, AD=149590.6353, AE=149590.6353, AF=149590.6353, AG=0, AH=0, AI=0, AJ=0
[23] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AJ  =I$18*I13   <- as written in I23  fmt "$"#,##0
        values: I=131161.7909, J=0, K=283953.2746, L=283953.2746, M=178323.0351, N=283953.2746, O=0, P=423039.2768, Q=717281.9497, R=283953.2746, S=283953.2746, T=283953.2746, U=283953.2746, V=283953.2746, W=283953.2746, X=283953.2746, Y=283953.2746, Z=283953.2746, AA=283953.2746, AB=283953.2746, AC=283953.2746, AD=283953.2746, AE=283953.2746, AF=283953.2746, AG=0, AH=0, AI=0, AJ=0
[24] E="Total spending contributed by domestic governments (financial contributions)" | F="$" | G="calc" | H="-"
    I:AJ  =I$18*I14   <- as written in I24  fmt "$"#,##0
        values: I=343767.9063, J=0, K=68632.95896, L=68632.95896, M=0, N=68632.95896, O=53454.40548, P=0, Q=0, R=68632.95896, S=68632.95896, T=68632.95896, U=68632.95896, V=68632.95896, W=68632.95896, X=68632.95896, Y=68632.95896, Z=68632.95896, AA=68632.95896, AB=68632.95896, AC=68632.95896, AD=68632.95896, AE=68632.95896, AF=68632.95896, AG=0, AH=0, AI=0, AJ=0
[25] E="Total spending contributed by domestic governments (in-kind contributions)" | F="$" | G="calc" | H="-"
    I:AJ  =I$18*I15   <- as written in I25  fmt "$"#,##0
        values: I=695952.6641, J=468500.8893, K=643790.0867, L=643790.0867, M=542724.6405, N=643790.0867, O=501412.3951, P=693695.029, Q=829445.9964, R=643790.0867, S=643790.0867, T=643790.0867, U=643790.0867, V=643790.0867, W=643790.0867, X=643790.0867, Y=643790.0867, Z=643790.0867, AA=643790.0867, AB=643790.0867, AC=643790.0867, AD=643790.0867, AE=643790.0867, AF=643790.0867, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[27] C="Upstream / downstream spending"
[28] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AJ  =SUM(I21,I23:I24)   <- as written in I28  fmt "$"#,##0
        values: I=1474929.697, J=1000000, K=1352586.234, L=1352586.234, M=1178323.035, N=1352586.234, O=1053454.405, P=1423039.277, Q=1717281.95, R=1352586.234, S=1352586.234, T=1352586.234, U=1352586.234, V=1352586.234, W=1352586.234, X=1352586.234, Y=1352586.234, Z=1352586.234, AA=1352586.234, AB=1352586.234, AC=1352586.234, AD=1352586.234, AE=1352586.234, AF=1352586.234, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[29] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AJ  =SUM(I22,I25)   <- as written in I29  fmt "$"#,##0
        values: I=844912.5164, J=561669.631, K=793380.722, L=793380.722, M=630759.0999, N=793380.722, O=617920.245, P=889277.4866, Q=1047537.762, R=793380.722, S=793380.722, T=793380.722, U=793380.722, V=793380.722, W=793380.722, X=793380.722, Y=793380.722, Z=793380.722, AA=793380.722, AB=793380.722, AC=793380.722, AD=793380.722, AE=793380.722, AF=793380.722, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[31] C="Cost per child covered"
[32] E="Cost per vitamin A supplement delivered"
    F:AJ  =Inputs!F18   <- as written in F32
        values: F=$, G=input, H=-, I=1.05602, J=1.13658, K=1.01732, L=1.01732, M=1.39344, N=1.01732, O=1.01732, P=0.80168, Q=0.85963, R=1.01732, S=1.01732, T=1.01732, U=1.01732, V=1.01732, W=1.01732, X=1.01732, Y=1.01732, Z=1.01732, AA=1.01732, AB=1.01732, AC=1.01732, AD=1.01732, AE=1.01732, AF=1.01732, AG=1.52598, AH=1.52598, AI=1.0895, AJ=1.01732
[33] E="Supplementation rounds delivered per year"
    F:AJ  =Inputs!F19   <- as written in F33
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[34] E="Total cost per child receiving a year of vitamin A supplementation (VAS)" | F="$" | G="calc" | H="-"
    I:AJ  =I32*$H33   <- as written in I34  fmt "$"#,##0.00
        values: I=2.11204, J=2.27316, K=2.03464, L=2.03464, M=2.78688, N=2.03464, O=2.03464, P=1.60336, Q=1.71926, R=2.03464, S=2.03464, T=2.03464, U=2.03464, V=2.03464, W=2.03464, X=2.03464, Y=2.03464, Z=2.03464, AA=2.03464, AB=2.03464, AC=2.03464, AD=2.03464, AE=2.03464, AF=2.03464, AG=3.05196, AH=3.05196, AI=2.179, AJ=2.03464
[35] E="Upstream costs per child receiving a year of VAS" | F="$" | G="calc" | H="-"
    I:AJ  =(I28/I18)*I34   <- as written in I35  fmt "$"#,##0.00
        values: I=1.342811377, J=1.455595956, K=1.282417722, L=1.282417722, M=1.815199452, N=1.282417722, O=1.282417722, P=0.9867351615, Q=1.06786488, R=1.282417722, S=1.282417722, T=1.282417722, U=1.282417722, V=1.282417722, W=1.282417722, X=1.282417722, Y=1.282417722, Z=1.282417722, AA=1.282417722, AB=1.282417722, AC=1.282417722, AD=1.282417722, AE=1.282417722, AF=1.282417722, AG=2.136372, AH=2.136372, AI=1.5253, AJ=1.424248
[37] A="Outputs"
[39] C="Total children covered"
[40] E="Total people under age 5 receiving a year of VAS" | F="#" | G="calc" | H="-"
    I:AJ  =I21/I35   <- as written in I40  fmt #,##0
        values: I=744706.2313, J=687003.8321, K=779777.1218, L=779777.1218, M=550903.648, N=779777.1218, O=779777.1218, P=1013443.16, Q=936448.0645, R=779777.1218, S=779777.1218, T=779777.1218, U=779777.1218, V=779777.1218, W=779777.1218, X=779777.1218, Y=779777.1218, Z=779777.1218, AA=779777.1218, AB=779777.1218, AC=779777.1218, AD=779777.1218, AE=779777.1218, AF=779777.1218, AG=468083.2739, AH=468083.2739, AI=655608.7327, AJ=702124.9108
[41] E="Baseline proportion of people under age 5 who receive VAS from non-campaign sources"
    F:AJ  =Inputs!F139   <- as written in F41  fmt 0%
        values: F=%, G=input, H=-, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.44, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25
[42] E="Additional people under age 5 receiving a year of VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AJ  =I40*(1-I41)   <- as written in I42  fmt #,##0
        values: I=558529.6735, J=515252.8741, K=584832.8413, L=584832.8413, M=413177.736, N=584832.8413, O=436675.1882, P=760082.3699, Q=702336.0483, R=584832.8413, S=584832.8413, T=584832.8413, U=584832.8413, V=584832.8413, W=584832.8413, X=584832.8413, Y=584832.8413, Z=584832.8413, AA=584832.8413, AB=584832.8413, AC=584832.8413, AD=584832.8413, AE=584832.8413, AF=584832.8413, AG=351062.4554, AH=351062.4554, AI=491706.5495, AJ=526593.6831
[44] A="Outcomes"
[46] C="Mortality reduction among people under age 5"
[47] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in the Imdad et al. 2017 meta-analysis"
    F:AJ  =Inputs!F144   <- as written in F47
        values: F=%, G=input, H=0.24, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[48] E="Proportion of participating children that received VAS in the trials from the Imdad et al. 2017 meta-analysis"
    F:AJ  =Inputs!F145   <- as written in F48
        values: F=%, G=input, H=0.8729567, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[49] E="Implied reduction in all-cause mortality for children under age 5 receiving vitamin A supplementation" | F="%" | G="calc" | I:AJ="-"
    H  =H47/H48   <- as written in H49  fmt 0%
        values: H=0.2749277255
[50] E="Internal validity adjustment"
    F:AJ  =Inputs!F146   <- as written in F50
        values: F=%, G=input, H=-0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[51] E="External validity adjustment" | G="supp"
    F,H:AJ  ='External validity'!F182   <- as written in F51
        values: F=%, H=-, I=-0.6887187799, J=-0.4742831007, K=-0.7452767972, L=-0.5279259433, M=-0.712254815, N=-0.6927313457, O=-0.4109350582, P=-0.647438595, Q=-0.4218172882, R=-0.7044101865, S=-0.8393744177, T=-0.87511983, U=-0.7860090851, V=-0.8577029347, W=-0.711173653, X=-0.8603908187, Y=-0.8200684803, Z=-0.8309327711, AA=-0.8213797455, AB=-0.7328546319, AC=-0.8309510431, AD=-0.8602456681, AE=-0.8014645287, AF=-0.6361732678, AG=-0.6511116788, AH=-0.4168781709, AI=-0.4505241306, AJ=-0.7238977193
[52] E="Expected reduction in all-cause mortality among 6-59-month-olds receiving vitamin A supplementation" | F="%" | G="calc" | H="-"
    I:AJ  =$H49*(1+$H50)*(1+I51)   <- as written in I52  fmt 0.0%
        values: I=0.06418487839, J=0.1084006136, K=0.05252285309, L=0.09733968501, M=0.05933184692, N=0.06335750418, O=0.1214627135, P=0.07269667889, Q=0.1192188434, R=0.06094937633, S=0.0331203195, T=0.02574976582, U=0.04412402664, V=0.02934105639, W=0.05955477798, X=0.028786826, Y=0.0371011226, Z=0.03486095153, AA=0.03683074522, AB=0.05508425133, AC=0.03485718392, AD=0.02881675545, AE=0.04093717916, AF=0.07501954197, AG=0.07193930445, AH=0.1202372686, AI=0.1132996133, AJ=0.05693112903
[53] G="supp"
    E:F,H:AJ  ='Counterfactual mortality'!E26   <- as written in E53
        values: E=Annual all-cause mortality rate among 6-…, F=%, H=-, I=0.01503852364, J=0.007162022958, K=0.007604227297, L=0.006176746865, M=0.01244709887, N=0.003332875424, O=0.006538160731, P=0.01520122207, Q=0.01656130357, R=0.01370952158, S=0.005512530237, T=0.003918309975, U=0.008604610499, V=0.007276122982, W=0.008903286401, X=0.005540932329, Y=0.006462837779, Z=0.003829662218, AA=0.004710366771, AB=0.008567755272, AC=0.005696016461, AD=0.003526335513, AE=0.00754333012, AF=0.01486710081, AG=0.005458306673, AH=0.01496709479, AI=0.006987347335, AJ=0.005794996407
[54] E="Proportion of people under age 5 represented in GBD 2019 disease burden estimates who received VAS"
    F:AJ  =Inputs!F147   <- as written in F54
        values: F=%, G=input, H=-, I=0.401, J=0.518, K=0.468, L=0.541, M=0.448, N=0.608, O=0.409, P=0.589, Q=0.5, R=0.47, S=0.47, T=0.47, U=0.47, V=0.47, W=0.47, X=0.47, Y=0.47, Z=0.47, AA=0.47, AB=0.47, AC=0.47, AD=0.47, AE=0.47, AF=0.47, AG=0.323, AH=0.474, AI=0.568, AJ=0.538
[55] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS" | F="%" | G="calc" | H="-"
    I:AJ  =I53/((1-I52)*I54+(1-I54))   <- as written in I55  fmt 0.00%
        values: I=0.01543581269, J=0.007588106664, K=0.007795854829, L=0.006520100368, M=0.01278698548, N=0.003466406111, O=0.006879944324, P=0.01588123004, Q=0.01761109049, R=0.01411382925, S=0.00559969822, T=0.003966311828, U=0.008786834442, V=0.007377865941, W=0.009159672463, X=0.005616928291, Y=0.006577533704, Z=0.003893455107, AA=0.004793341674, AB=0.008795466362, AC=0.005790887862, AD=0.0035747515, AE=0.007691314662, AF=0.01541046111, AG=0.005588155257, AH=0.01587165981, AI=0.007467940526, AJ=0.005978099296
[56] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AJ  =I42*I52*I55   <- as written in I56  fmt #,##0
        values: I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=669.9553111, AI=416.0401757, AJ=179.2208638
[58] C="Long-term income increases for people under age 5"
[59] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)"
    F:AJ  =Inputs!F150   <- as written in F59
        values: F=#, G=input, H=0.30647, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[60] E="Adjustment for income increases generated by VAS compared to SMC"
    F:AJ  =Inputs!F151   <- as written in F60
        values: F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[61] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by VAS" | F="#" | G="calc" | I:AJ="-"
    H  =H59*(1+H60)   <- as written in H61  fmt 0.00
        values: H=0.245176
[62] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation"
    F:AJ  =Inputs!F156   <- as written in F62
        values: F=UoV, G=input, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[63] E="Units of value generated from deaths averted among people under age 15" | F="UoV" | G="calc" | H="-"
    I:AJ  =I56*$H62   <- as written in I63  fmt #,##0
        values: I=65701.97357, J=50321.72636, K=28432.41481, L=44070.29033, M=37218.84507, N=15250.32842, O=43326.77464, P=104190.7845, Q=175083.8363, R=59733.20519, S=12878.3681, T=7091.88742, U=26922.12124, V=15031.70346, W=37878.97758, X=11227.79194, Y=16945.40007, Z=9424.885925, AA=12258.87417, AB=33642.4811, AC=14016.48598, AD=7153.072586, AE=21863.52517, AF=80277.11123, AG=16756.7205, AH=79545.52927, AI=49397.52761, AJ=21279.35734
[64] E="Units of value generated from long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AJ  =I63*$H61   <- as written in I64  fmt #,##0
        values: I=16108.54707, J=12337.67958, K=6970.945734, L=10804.9775, M=9125.16756, N=3739.014521, O=10622.6853, P=25545.07978, Q=42926.35465, R=14645.14832, S=3157.466776, T=1738.76059, U=6600.657997, V=3685.412928, W=9287.016207, X=2752.785117, Y=4154.605408, Z=2310.755832, AA=3005.581733, AB=8248.328945, AC=3436.505967, AD=1753.761724, AE=5360.411647, AF=19682.02102, AG=4108.345706, AH=19502.65468, AI=12111.08823, AJ=5217.187715
[65]
    M  =M64/SUM(M63:M64)   <- as written in M65  fmt 0%
        values: M=0.1969006791
[66] A="Value of outcomes"
[68] C="Units of value from mortality reduction among people under age 5"
[69] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation"
    F:AJ  =Inputs!F156   <- as written in F69
        values: F=UoV, G=input, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[70] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I56*$H69   <- as written in I70  fmt #,##0
        values: I=65701.97357, J=50321.72636, K=28432.41481, L=44070.29033, M=37218.84507, N=15250.32842, O=43326.77464, P=104190.7845, Q=175083.8363, R=59733.20519, S=12878.3681, T=7091.88742, U=26922.12124, V=15031.70346, W=37878.97758, X=11227.79194, Y=16945.40007, Z=9424.885925, AA=12258.87417, AB=33642.4811, AC=14016.48598, AD=7153.072586, AE=21863.52517, AF=80277.11123, AG=16756.7205, AH=79545.52927, AI=49397.52761, AJ=21279.35734
[72] C="Units of value from long-term income increases for children age 14 and under"
[73] E="Units of value generated from long-term income increases per person receiving a year of VAS" | F="UoV" | G="calc"
    H  =H42   <- as written in H73  (pattern 1 of 2 in this row)
        values: H=-
    I:AJ  =I64/I42   <- as written in I73  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: I=0.02884098703, J=0.02394490201, K=0.01191955246, L=0.01847532618, M=0.02208533221, N=0.006393304645, O=0.0243262855, P=0.03360830456, Q=0.06111939541, R=0.02504159698, S=0.0053989218, T=0.002973089859, U=0.01128640105, V=0.006301651801, W=0.01587977889, X=0.004706960557, Y=0.007103919469, Z=0.003951138972, AA=0.005139215039, AB=0.01410373762, AC=0.005876048204, AD=0.002998740153, AE=0.009165715857, AF=0.03365409675, AG=0.01170260631, AH=0.05555323386, AI=0.02463072383, AJ=0.009907425558
[74] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I42*I73   <- as written in I74  fmt #,##0
        values: I=16108.54707, J=12337.67958, K=6970.945734, L=10804.9775, M=9125.16756, N=3739.014521, O=10622.6853, P=25545.07978, Q=42926.35465, R=14645.14832, S=3157.466776, T=1738.76059, U=6600.657997, V=3685.412928, W=9287.016207, X=2752.785117, Y=4154.605408, Z=2310.755832, AA=3005.581733, AB=8248.328945, AC=3436.505967, AD=1753.761724, AE=5360.411647, AF=19682.02102, AG=4108.345706, AH=19502.65468, AI=12111.08823, AJ=5217.187715
[76] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[78] C="Summary of outcomes"
[79] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AJ  =F56   <- as written in F79
        values: F=#, H=-, I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=669.9553111, AI=416.0401757, AJ=179.2208638
[80] E="Additional people under age 5 receiving a year of VAS as a result of the program" | G="feed"
    F,H:AJ  =F42   <- as written in F80
        values: F=#, H=-, I=558529.6735, J=515252.8741, K=584832.8413, L=584832.8413, M=413177.736, N=584832.8413, O=436675.1882, P=760082.3699, Q=702336.0483, R=584832.8413, S=584832.8413, T=584832.8413, U=584832.8413, V=584832.8413, W=584832.8413, X=584832.8413, Y=584832.8413, Z=584832.8413, AA=584832.8413, AB=584832.8413, AC=584832.8413, AD=584832.8413, AE=584832.8413, AF=584832.8413, AG=351062.4554, AH=351062.4554, AI=491706.5495, AJ=526593.6831
[82] C="Value of individual outcomes"
[83] E="Value assigned to averting a death of a person under age 5 with vitamin A supplementation" | G="feed"
    F,H:AJ  =F69   <- as written in F83
        values: F=UoV, H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[84] E="Units of value generated from long-term income increases per person receiving a year of VAS" | G="feed"
    F,H:AJ  =F73   <- as written in F84
        values: F=UoV, H=-, I=0.02884098703, J=0.02394490201, K=0.01191955246, L=0.01847532618, M=0.02208533221, N=0.006393304645, O=0.0243262855, P=0.03360830456, Q=0.06111939541, R=0.02504159698, S=0.0053989218, T=0.002973089859, U=0.01128640105, V=0.006301651801, W=0.01587977889, X=0.004706960557, Y=0.007103919469, Z=0.003951138972, AA=0.005139215039, AB=0.01410373762, AC=0.005876048204, AD=0.002998740153, AE=0.009165715857, AF=0.03365409675, AG=0.01170260631, AH=0.05555323386, AI=0.02463072383, AJ=0.009907425558
[86] C="Total value of outcomes"
[87] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I79*$H83   <- as written in I87  fmt #,##0
        values: I=65701.97357, J=50321.72636, K=28432.41481, L=44070.29033, M=37218.84507, N=15250.32842, O=43326.77464, P=104190.7845, Q=175083.8363, R=59733.20519, S=12878.3681, T=7091.88742, U=26922.12124, V=15031.70346, W=37878.97758, X=11227.79194, Y=16945.40007, Z=9424.885925, AA=12258.87417, AB=33642.4811, AC=14016.48598, AD=7153.072586, AE=21863.52517, AF=80277.11123, AG=16756.7205, AH=79545.52927, AI=49397.52761, AJ=21279.35734
[88] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I80*I84   <- as written in I88  fmt #,##0
        values: I=16108.54707, J=12337.67958, K=6970.945734, L=10804.9775, M=9125.16756, N=3739.014521, O=10622.6853, P=25545.07978, Q=42926.35465, R=14645.14832, S=3157.466776, T=1738.76059, U=6600.657997, V=3685.412928, W=9287.016207, X=2752.785117, Y=4154.605408, Z=2310.755832, AA=3005.581733, AB=8248.328945, AC=3436.505967, AD=1753.761724, AE=5360.411647, AF=19682.02102, AG=4108.345706, AH=19502.65468, AI=12111.08823, AJ=5217.187715
[90] C="Initial cost-effectiveness (before final adjustments)"
[91] E="Total spending contributed by grantee" | G="feed"
    F,H:AJ  =F21   <- as written in F91
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[92] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I87:I88)   <- as written in I92  fmt #,##0
        values: I=81810.52064, J=62659.40594, K=35403.36054, L=54875.26784, M=46344.01264, N=18989.34294, O=53949.45995, P=129735.8643, Q=218010.191, R=74378.3535, S=16035.83487, T=8830.64801, U=33522.77924, V=18717.11639, W=47165.99379, X=13980.57706, Y=21100.00548, Z=11735.64176, AA=15264.4559, AB=41890.81004, AC=17452.99195, AD=8906.83431, AE=27223.93682, AF=99959.13225, AG=20865.06621, AH=99048.18395, AI=61508.61584, AJ=26496.54505
[93] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I92/I91   <- as written in I93  fmt #,##0.000
        values: I=0.08181052064, J=0.06265940594, K=0.03540336054, L=0.05487526784, M=0.04634401264, N=0.01898934294, O=0.05394945995, P=0.1297358643, Q=0.218010191, R=0.0743783535, S=0.01603583487, T=0.00883064801, U=0.03352277924, V=0.01871711639, W=0.04716599379, X=0.01398057706, Y=0.02110000548, Z=0.01173564176, AA=0.0152644559, AB=0.04189081004, AC=0.01745299195, AD=0.00890683431, AE=0.02722393682, AF=0.09995913225, AG=0.02086506621, AH=0.09904818395, AI=0.06150861584, AJ=0.02649654505
[94] E="Units of value per dollar spent, benchmark"
    F:AJ  =Inputs!F163   <- as written in F94
        values: F=UoV, G=input, H=0.00333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[95] E="Cost-effectiveness in terms of multiples of our benchmark (before final adjustments)" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =I93/$H94   <- as written in I95  fmt 0.0
        values: I=24.56772391, J=18.81663842, K=10.6316398, L=16.47905941, M=13.91712091, N=5.702505388, O=16.20103902, P=38.959719, Q=65.46852581, R=22.33584189, S=4.815566028, T=2.651846249, U=10.06690067, V=5.620755672, W=14.1639621, X=4.198371489, Y=6.336337981, Z=3.524216744, AA=4.583920691, AB=12.57982284, AC=5.241138723, AD=2.674725018, AE=8.175356402, AF=30.01775743, AG=6.265785648, AH=29.74419939, AI=18.47105581, AJ=7.956920436
[97] C="Proportion of impact attributed to different outcomes"
[98] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AJ  =I87/I92   <- as written in I98  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209
[99] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AJ  =I88/I92   <- as written in I99  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791
[101] C="Cost per life saved (before final adjustments)"
[102] E="Total spending contributed by grantee" | G="feed"
    F,H:AJ  =F21   <- as written in F102
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[103] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AJ  =I79   <- as written in I103  fmt #,##0
        values: I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=669.9553111, AI=416.0401757, AJ=179.2208638
[104] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AJ  =I102/I103   <- as written in I104  fmt "$"#,##0
        values: I=1807.138866, J=2359.469728, K=4175.9587, L=2694.164007, M=3190.120214, N=7785.575937, O=2740.397617, P=1139.569018, Q=678.1470666, R=1987.715034, S=9219.53691, T=16742.02973, U=4410.224177, V=7898.811357, W=3134.524678, X=10574.88335, Y=7006.774081, Z=12597.77476, AA=9685.439982, AB=3529.245945, AC=8470.92418, AD=16598.82359, AE=5430.624251, AF=1479.034163, AG=7085.669895, AH=1492.636872, AI=2403.614022, AJ=5579.707512
[106] A="Adjustments"
[108] C="Supplemental grantee-level adjustments"
[109] D="Risk of wastage"
[110] E="Double treatment"
    F:AJ  =Inputs!F169   <- as written in F110
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[111] E="Ineffective goods"
    F:AJ  =Inputs!F170   <- as written in F111
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[112] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:AJ  =Inputs!F171   <- as written in F112
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[113] D="Quality of monitoring and evaluation"
[114] E="Misappropriation without monitoring results"
    F:AJ  =Inputs!F173   <- as written in F114
        values: F=%, G=input, H=-, I=-0.15, J=-0.15, K=-0.15, L=-0.15, M=-0.15, N=-0.15, O=-0.15, P=-0.15, Q=-0.15, R=-0.15, S=-0.15, T=-0.15, U=-0.15, V=-0.15, W=-0.15, X=-0.15, Y=-0.15, Z=-0.15, AA=-0.15, AB=-0.15, AC=-0.15, AD=-0.15, AE=-0.15, AF=-0.15, AG=-0.15, AH=-0.15, AI=-0.15, AJ=-0.15
[115] E="False monitoring results"
    F:AJ  =Inputs!F174   <- as written in F115
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02
[116] D="Confidence in funds being used for intended purpose"
[117] E="Change of priorities"
    F:AJ  =Inputs!F176   <- as written in F117
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05
[118] E="Non-funding bottlenecks"
    F:AJ  =Inputs!F177   <- as written in F118
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[119] E="Within-org fungibility"
    F:AJ  =Inputs!F178   <- as written in F119
        values: F=%, G=input, H=-, I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.02, AH=-0.02, AI=-0.02, AJ=-0.02
[121] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H110:$H119,I110:I119)   <- as written in I121  fmt 0%
        values: I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[123] C="Supplemental intervention-level adjustments"
[124] D="Adjustments not affecting cost per life saved"
[125] E="Short-term consequences of reduced infectious disease morbidity"
    F:AJ  =Inputs!F181   <- as written in F125
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[126] E="Short-term anemia effects"
    F:AJ  =Inputs!F182   <- as written in F126
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[127] E="Investment of income increases"
    F:AJ  =Inputs!F183   <- as written in F127
        values: F=%, G=input, H=0.03, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[128] E="Vision benefits"
    F:AJ  =Inputs!F184   <- as written in F128
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[129] E="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    F:AJ  =Inputs!F185   <- as written in F129
        values: F=%, G=input, H=0.18, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[130] E="Treatment costs averted from prevention"
    F:AJ  =Inputs!F186   <- as written in F130
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[131] D="Adjustments affecting cost per life saved"
[132] E="Interaction between VAS and vaccines"
    F:AJ  =Inputs!F187   <- as written in F132
        values: F=%, G=input, H=0.015, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[133] E="Marginal funding going to lower priority areas"
    F:AJ  =Inputs!F188   <- as written in F133
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[135] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H125:$H134,I125:I134)   <- as written in I135  fmt 0%
        values: I=0.665, J=0.665, K=0.665, L=0.665, M=0.665, N=0.665, O=0.665, P=0.665, Q=0.665, R=0.665, S=0.665, T=0.665, U=0.665, V=0.665, W=0.665, X=0.665, Y=0.665, Z=0.665, AA=0.665, AB=0.665, AC=0.665, AD=0.665, AE=0.665, AF=0.665, AG=0.665, AH=0.665, AI=0.665, AJ=0.665
[137] C="Leverage and funging adjustment"
[138] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AJ  =LeverageFunging!F133   <- as written in F138
        values: F=%, H=-, I=-0.01947325914, J=-0.02205386241, K=-0.03625298958, L=-0.0340203642, M=-0.02513471842, N=-0.07987834229, O=-0.03244141483, P=-0.01250016135, Q=-0.007809414554, R=-0.02353099696, S=-0.1091428556, T=-0.1981957392, U=-0.05220917985, V=-0.09350782321, W=-0.03710717552, X=-0.1251877375, Y=-0.08294769458, Z=-0.1491351599, AA=-0.1146583161, AB=-0.04177997056, AC=-0.1002806175, AD=-0.1965004343, AE=-0.0642888948, AF=-0.01750912369, AG=-0.04925154078, AH=-0.008645932197, AI=-0.01670719858, AJ=-0.03878379831
[139] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AJ  =LeverageFunging!F134   <- as written in F139
        values: F=%, H=-, I=-0.2720680022, J=-0.3269725451, K=-0.3452941854, L=-0.1756309101, M=-0.3700125864, N=-0.2723292123, O=-0.2112519459, P=-0.338631384, Q=-0.2942304915, R=-0.236007944, S=-0.1851012218, T=-0.1321483894, U=-0.2189552563, V=-0.1943981611, W=-0.2279352451, X=-0.1755605769, Y=-0.2006774493, Z=-0.161320905, AA=-0.1818216059, AB=-0.2251566969, AC=-0.1903709064, AD=-0.1331564555, AE=-0.2117723881, AF=-0.2395886842, AG=-0.2409743249, AH=-0.4566786993, AI=-0.3460550169, AJ=-0.3344612777
[141] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:AJ  =LeverageFunging!H135   <- as written in H141
        values: H=-, I=-0.2915412613, J=-0.3490264075, K=-0.3815471749, L=-0.2096512743, M=-0.3951473048, N=-0.3522075546, O=-0.2436933608, P=-0.3511315453, Q=-0.302039906, R=-0.2595389409, S=-0.2942440774, T=-0.3303441286, U=-0.2711644361, V=-0.2879059843, W=-0.2650424207, X=-0.3007483144, Y=-0.2836251438, Z=-0.3104560649, AA=-0.296479922, AB=-0.2669366675, AC=-0.2906515239, AD=-0.3296568898, AE=-0.2760612829, AF=-0.2570978079, AG=-0.2902258657, AH=-0.4653246315, AI=-0.3627622155, AJ=-0.373245076
[143] A="Cost-effectiveness (after final adustments)"
[145] C="Cost-effectiveness after all adjustments"
[146] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F130   <- as written in F146  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:AJ  =I92*(1+I121)*(1+I135)*(1+I141)   <- as written in I146  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=75271.84455, J=52973.47766, K=28435.43695, L=56325.39564, M=36404.25054, N=15975.50727, O=52989.99213, P=109326.5267, Q=197613.3262, R=71524.96017, S=14697.88846, T=7679.85633, U=31730.60945, V=17309.52369, W=45019.4415, X=12696.01597, Y=19630.51724, Z=10509.39286, AA=13946.54606, AB=39881.28065, AC=16078.23488, AD=7754.063691, AE=25595.37946, AF=96441.2782, AG=18739.92144, AH=67013.84313, AI=49598.13006, AJ=21014.29544
[147] E="Total spending contributed by grantee" | G="feed"
    F,H:AJ  =F21   <- as written in F147
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[148] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AJ  =I146/I147   <- as written in I148  fmt #,##0.000
        values: I=0.07527184455, J=0.05297347766, K=0.02843543695, L=0.05632539564, M=0.03640425054, N=0.01597550727, O=0.05298999213, P=0.1093265267, Q=0.1976133262, R=0.07152496017, S=0.01469788846, T=0.00767985633, U=0.03173060945, V=0.01730952369, W=0.0450194415, X=0.01269601597, Y=0.01963051724, Z=0.01050939286, AA=0.01394654606, AB=0.03988128065, AC=0.01607823488, AD=0.007754063691, AE=0.02559537946, AF=0.0964412782, AG=0.01873992144, AH=0.06701384313, AI=0.04959813006, AJ=0.02101429544
[149] E="Cost-effectiveness in terms of multiples of our benchmark, after all adjustments" | F="xbenchmark" | G="calc" | H="-"
    I:AJ  =I148/$H94   <- as written in I149  fmt #,##0.0
        values: I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[151] A="Counterfactual impact"
[153] C="Adjustments affecting program outputs (people covered)"
[154] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AJ  =F121   <- as written in F154
        values: F=%, H=-, I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[155] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AJ  =LeverageFunging!F138   <- as written in F155
        values: F=%, H=-, I=-0.2915412613, J=-0.3490264075, K=-0.3815471749, L=-0.2096512743, M=-0.3951473048, N=-0.3522075546, O=-0.2436933608, P=-0.3511315453, Q=-0.302039906, R=-0.2595389409, S=-0.2942440774, T=-0.3303441286, U=-0.2711644361, V=-0.2879059843, W=-0.2650424207, X=-0.3007483144, Y=-0.2836251438, Z=-0.3104560649, AA=-0.296479922, AB=-0.2669366675, AC=-0.2906515239, AD=-0.3296568898, AE=-0.2760612829, AF=-0.2570978079, AG=-0.2902258657, AH=-0.4653246315, AI=-0.3627622155, AJ=-0.373245076
[156] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I154)*(1+I155))-1   <- as written in I156  fmt 0%
        values: I=-0.4474021838, J=-0.4922405979, K=-0.5176067964, L=-0.3835279939, M=-0.5282148978, N=-0.4947218926, O=-0.4100808214, P=-0.4938826054, Q=-0.4555911267, R=-0.4224403739, S=-0.4495103804, T=-0.4776684203, U=-0.4315082602, V=-0.4445666677, W=-0.4267330881, X=-0.4545836852, Y=-0.4412276122, Z=-0.4621557306, AA=-0.4512543391, AB=-0.4282106006, AC=-0.4467081886, AD=-0.4771323741, AE=-0.4353278007, AF=-0.4205362902, AG=-0.4605716579, AH=-0.5936467199, AI=-0.5156992838, AJ=-0.5236662578
[158] C="Adjustments affecting program outcomes (lives saved)"
[159] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AJ  =F121   <- as written in F159
        values: F=%, H=-, I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[160] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AJ  =SUM($H132:$H134,I132:I134)   <- as written in I160  fmt 0%
        values: I=0.015, J=0.015, K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, R=0.015, S=0.015, T=0.015, U=0.015, V=0.015, W=0.015, X=0.015, Y=0.015, Z=0.015, AA=0.015, AB=0.015, AC=0.015, AD=0.015, AE=0.015, AF=0.015, AG=0.015, AH=0.015, AI=0.015, AJ=0.015
[161] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AJ  =LeverageFunging!F138   <- as written in F161
        values: F=%, H=-, I=-0.2915412613, J=-0.3490264075, K=-0.3815471749, L=-0.2096512743, M=-0.3951473048, N=-0.3522075546, O=-0.2436933608, P=-0.3511315453, Q=-0.302039906, R=-0.2595389409, S=-0.2942440774, T=-0.3303441286, U=-0.2711644361, V=-0.2879059843, W=-0.2650424207, X=-0.3007483144, Y=-0.2836251438, Z=-0.3104560649, AA=-0.296479922, AB=-0.2669366675, AC=-0.2906515239, AD=-0.3296568898, AE=-0.2760612829, AF=-0.2570978079, AG=-0.2902258657, AH=-0.4653246315, AI=-0.3627622155, AJ=-0.373245076
[162] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I159)*(1+I160)*(1+I161))-1   <- as written in I162  fmt 0%
        values: I=-0.4391132166, J=-0.4846242068, K=-0.5103708984, L=-0.3742809138, M=-0.5211381212, N=-0.4871427209, O=-0.4012320337, P=-0.4862908444, Q=-0.4474249936, R=-0.4137769795, S=-0.4412530361, T=-0.4698334466, U=-0.4229808841, V=-0.4362351677, W=-0.4181340844, X=-0.4464024405, Y=-0.4328460264, Z=-0.4540880666, AA=-0.4430231542, AB=-0.4196337596, AC=-0.4384088115, AD=-0.4692893597, AE=-0.4268577177, AF=-0.4118443345, AG=-0.4524802328, AH=-0.5875514207, AI=-0.5084347731, AJ=-0.5165212516
[164] C="Counterfactual program outputs"
[165] E="Total people receiving vitamin A supplements who wouldn't have received VAS otherwise" | F="#" | G="calc" | H="-"
    I:AJ  =I40*(1+I$156)   <- as written in I165  fmt #,##0
        values: I=411523.0371, J=348832.6551, K=376159.1838, L=480710.7665, M=259908.1339, N=394004.3083, O=460005.4792, P=512921.2117, Q=509810.6357, R=450367.7829, S=429259.2111, T=407302.2158, U=443296.8526, V=433114.2052, W=447020.4225, X=425303.1641, Y=435717.9243, Z=419398.6563, AA=427899.312, AB=445868.2921, AC=431444.2961, AD=407720.2124, AE=440318.4623, AF=451852.5438, AG=252497.3844, AH=190207.1737, AI=317511.7788, AJ=334445.7863
[166] E="Cost per person counterfactually receiving VAS" | F="$" | G="calc" | H="-"
    I:AJ  =I21/I165   <- as written in I166  fmt "$"#,##0.00
        values: I=2.429997618, J=2.866704093, K=2.658448984, L=2.08025297, M=3.847513292, N=2.538043313, O=2.17388715, P=1.949617168, Q=1.961512628, R=2.220407494, S=2.329594739, T=2.455179376, U=2.255824723, V=2.308859853, W=2.23703426, X=2.351263956, Y=2.295062802, Z=2.384366246, AA=2.336998382, AB=2.24281479, AC=2.317796316, AD=2.452662315, AE=2.271083512, AF=2.213111365, AG=3.960437065, AH=5.257425262, AI=3.149489458, AJ=2.990021226
[168] C="Counterfactual program outcomes"
[169] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AJ  =I103*(1+I$162)   <- as written in I169  fmt #,##0
        values: I=310.3728186, J=218.4286525, K=117.2495077, L=232.2498128, M=150.1077849, N=65.87274765, O=218.4967475, P=450.7924902, Q=814.8306372, R=294.9230701, S=60.60466696, T=31.66680277, U=130.836686, V=71.37337592, W=185.6313079, X=52.3502285, Y=80.94366496, Z=43.33399699, AA=57.50661269, AB=164.4448274, AC=66.29633044, AD=31.97278634, AE=105.5389318, AF=397.661988, AG=77.27141898, AH=276.3221162, AI=204.5108834, AJ=86.6494789
[170] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AJ  =I21/I169   <- as written in I170  fmt "$"#,##0
        values: I=3221.931626, J=4578.153959, K=8528.820462, L=4305.708531, M=6661.879667, N=15180.7847, O=4576.727166, P=2218.31557, Q=1227.248896, R=3390.714736, S=16500.37943, T=31578.81164, U=7643.116243, V=14010.82669, W=5387.022326, X=19102.11337, Y=12354.27134, Z=23076.56966, AA=17389.30452, AB=6081.066919, AC=15083.79111, AD=31276.59846, AE=9475.176441, AF=2514.698488, AG=12941.39558, AH=3618.964756, AI=4889.715322, AJ=11540.7503
```
