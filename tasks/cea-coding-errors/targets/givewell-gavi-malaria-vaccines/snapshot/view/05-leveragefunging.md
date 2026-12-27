# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    I:AK  =Inputs!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3]
    I:AK  =Inputs!I3   <- as written in I3
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[4] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall"
[5] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:AK  =CEA!I5   <- as written in I5  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[6] A="Costs"
[8] C="GiveWell costs"
[9]
    E:AK  =Inputs!E59   <- as written in E9
        values: E=Grant budget including indirect costs, F=$, G=calc, H=214493627.1, I=23023409.28, J=5770401.994, K=6507234.82, L=4111591.091, M=7065703.701, N=1407711.809, O=4926282.442, P=3455203.07, Q=31414668.35, R=2298520.44, S=556271.0949, T=6600770.202, U=4752808.644, V=298461.3357, W=2308290.183, X=756810.5484, Y=4636706.685, Z=6570148.194, AA=11586571.43, AB=6765345.275, AC=11405792.79, AD=11213262.98, AE=170153.6705, AF=5005194.659, AG=3385529.815, AH=13854348.53, AI=2204684.14, AJ=12945664.08, AK=19496085.86
[10]
    E:AK  =Inputs!E61   <- as written in E10
        values: E=Grant budget including indirect costs an…, F=$, G=calc, H=229493627.1, I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AD=11997430.54, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
[12] C="Total costs (excluding research)"
[13] E="Total additional children vaccinated if we make the grant" | F="#" | G="feed" | H="-"
    I:AK  ='Children vaccinated'!I66   <- as written in I13  fmt #,##0
        values: I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AD=963759.9968, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
[14] E="Total costs of vaccination per child vaccinated, covered by grant" | F="$" | G="calc" | H="-"
    I:AK  =I9/I13   <- as written in I14  fmt "$"#,##0.00
        values: I=7.900554849, J=10.51709129, K=12.16926864, L=13.00577494, M=11.00595241, N=11.62730105, O=10.84783375, P=2.173140296, Q=11.19115589, R=10.89393054, S=12.67710396, T=3.392840415, U=10.4557403, V=12.2872059, W=2.91058591, X=11.61310478, Y=12.31562918, Z=11.79509423, AA=10.92463015, AB=11.98500867, AC=2.982536111, AD=11.63491224, AE=11.79372777, AF=12.53546496, AG=9.619950531, AH=11.34691411, AI=11.69589783, AJ=11.99056127, AK=10.69322871
[15] E="Total co-financing costs per dose, domestic government, not covered by grant" | F="$" | G="feed" | H="-"
    I:AK  =Inputs!I$54   <- as written in I15
        values: I=1.262375693, J=0.55031818, K=0.2704488813, L=0.1336886138, M=0.552770784, N=0.2479297483, O=0.2512586551, P=3.41615935, Q=0.2512635326, R=0.3079804638, S=0.1212857582, T=3.111521615, U=0.4035135024, V=0.1441590249, W=3.246649643, X=0.1336624179, Y=0.1214835671, Z=0.3085167758, AA=0.2480711092, AB=0.1338557116, AC=3.25, AD=0.2732101007, AE=0.385546416, AF=0.1335606634, AG=0.2479047091, AH=0.2513095295, AI=0.3722646635, AJ=0.2703438288, AK=0.7178833141
[16] E="Total costs of vaccination per child vaccinated, domestic government, not covered by grant" | F="$" | G="calc" | H="-"
    I:AK  =((Inputs!I$44*I15)+(Inputs!I$48*Inputs!I$44*(1-Inputs!I45)))/I13   <- as written in I16
        values: I=4.540045046, J=2.898875845, K=2.287317704, L=1.944762283, M=3.04273741, N=2.109740441, O=1.978698013, P=10.6276587, Q=2.041336565, R=2.167669346, S=1.853058184, T=10.92345575, U=2.38414176, V=1.87394539, W=11.13454149, X=1.736430323, Y=1.800880747, Z=2.348859383, AA=1.982684537, AB=1.792670655, AC=10.46411571, AD=2.190890412, AE=2.623481195, AF=1.874001657, AG=1.745440342, AH=2.069897878, AI=2.585520618, AJ=2.253362236, AK=3.581385814
[17] E="Total costs of vaccination per child vaccinated, Gavi, not covered by grant" | F="$" | G="calc" | H="-"
    I:AK  =(Inputs!I$44*Inputs!I47)/I13   <- as written in I17  fmt "$"#,##0.00
        values: I=0.1028104058, J=0.1099810627, K=0.1181391185, L=0.1219882081, M=0.1151711405, N=0.1122307208, O=0.1047957809, P=0.1084410887, Q=0.108112545, R=0.1067843103, S=0.1185415251, T=0.1208506756, U=0.1050845747, V=0.1156472605, W=0.1187478709, X=0.1089247398, Y=0.1151672621, Z=0.1156337668, AA=0.1054519719, AB=0.1124185688, AC=0.1114983027, AD=0.1127566618, AE=0.1179693897, AF=0.1175732297, AG=0.09285433756, AH=0.1096185231, AI=0.1180246437, AJ=0.1164011206, AK=0.1172415
[18] E="Total costs of vaccination per child vaccinated, other actors, not covered by grant" | F="$" | G="feed" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt "$"#,##0.00
[20] C="Cost breakdown"
[21] E="Percentage of total costs covered by grant" | F="%" | G="supp" | H="-"
    I:AK  =I14/SUM(I$14:I$18)   <- as written in I21  fmt 0%
        values: I=0.5722640386, J=0.7471506299, K=0.8197457543, L=0.8552934282, M=0.7478581106, N=0.8247949546, O=0.8228911677, P=0.1331140659, Q=0.823371405, R=0.8083730899, S=0.8583014918, T=0.1933389091, U=0.7832906961, V=0.8520381421, W=0.1671739322, X=0.8543996704, Y=0.8580430045, Z=0.8096519701, AA=0.8238265441, AB=0.8546098346, AC=0.1774458277, AD=0.8186814675, AE=0.7904259311, AF=0.8550444404, AG=0.8217860353, AH=0.8235686024, AI=0.791776958, AJ=0.8195497907, AK=0.70770438
[22] E="Percentage of total costs borne by domestic governments" | F="%" | G="supp" | H="-"
    I:AK  =I16/SUM(I$14:I$18)   <- as written in I22  fmt 0%
        values: I=0.3288508925, J=0.2059406782, K=0.1540781975, L=0.1278926022, M=0.2067550145, N=0.1496566799, O=0.1500993798, P=0.6509891989, Q=0.1501880746, R=0.1608497099, S=0.1254610367, T=0.6224663584, U=0.1786077319, V=0.1299459748, W=0.6395293389, X=0.1277527004, Y=0.1254692801, Z=0.1612330169, AA=0.1495142744, AB=0.1278291917, AC=0.6225620091, AD=0.1541602842, AE=0.175828, AF=0.1278257092, AG=0.1491045607, AH=0.1502349349, AI=0.1750319367, AJ=0.1540163556, AK=0.2370249899
[23] E="Percentage of total costs borne by Gavi" | F="%" | G="supp" | H="-"
    I:AK  =I17/SUM(I$14:I$18)   <- as written in I23  fmt 0%
        values: I=0.007446907106, J=0.007813226866, K=0.007958082255, L=0.008022260357, M=0.007825917127, N=0.007961205429, O=0.007949561586, P=0.006642476908, Q=0.007954207671, R=0.00792382167, S=0.008025836828, T=0.006886600881, U=0.007872399975, V=0.008019388442, W=0.006820464717, X=0.008013814007, Y=0.008023825834, Z=0.007937461559, AA=0.00795213498, AB=0.008016182307, AC=0.006633585605, AD=0.007934034005, AE=0.007906411486, AF=0.008019673518, AG=0.007932098785, AH=0.007956204923, AI=0.007989911908, AJ=0.007955967357, AK=0.007759333061
[24] E="Percentage of total costs borne by other actors" | F="%" | G="supp"
    I:AK  =I18/SUM(I$14:I$18)   <- as written in I24  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[26] C="Total costs"
[27] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AK  =SUM(I14:I18)*I13   <- as written in I27  fmt "$"#,##0
        values: I=40232144.13, J=7723211.041, K=7938113.477, L=4807228.672, M=9447920.135, N=1706741.538, O=5986554.037, P=25956708.98, Q=38153703.37, R=2843390.594, S=648106.8718, T=34140930.2, U=6067745.56, V=350291.0503, W=13807716.03, X=885780.4778, Y=5403816.197, Z=8114780.716, AA=14064333.7, AB=7916297.007, AC=64277604.81, AD=13696734.84, AE=215268.3304, AF=5853724.581, AG=4119721.764, AH=16822336.94, AI=2784476.257, AJ=15796067.83, AK=27548347.04
[29] C="Total spending attributable to different actors"
[30] E="Total spending by grant" | F="$" | G="calc" | H="-"
    I:AK  =I14*I13   <- as written in I30  fmt "$"#,##0
        values: I=23023409.28, J=5770401.994, K=6507234.82, L=4111591.091, M=7065703.701, N=1407711.809, O=4926282.442, P=3455203.07, Q=31414668.35, R=2298520.44, S=556271.0949, T=6600770.202, U=4752808.644, V=298461.3357, W=2308290.183, X=756810.5484, Y=4636706.685, Z=6570148.194, AA=11586571.43, AB=6765345.275, AC=11405792.79, AD=11213262.98, AE=170153.6705, AF=5005194.659, AG=3385529.815, AH=13854348.53, AI=2204684.14, AJ=12945664.08, AK=19496085.86
[31] E="Total spending by domestic governments" | F="$" | G="calc" | H="-"
    I:AK  =I22*I27   <- as written in I31  fmt "$"#,##0
        values: I=13230376.5, J=1590523.32, K=1223090.216, L=614808.984, M=1953404.864, N=255425.272, O=898578.048, P=16897537.18, Q=5730231.248, R=457358.552, S=81312.16, T=21251580.5, U=1083746.272, V=45518.912, W=8830439.504, X=113160.848, Y=678012.928, Z=1308370.576, AA=2102818.648, AB=1011933.848, AC=40016794.79, AD=2111492.536, AE=37850.2, AF=748256.496, AG=614269.304, AH=2527302.696, AI=487372.272, AJ=2432852.8, AK=6529646.68
[32] E="Total spending by Gavi" | F="$" | G="calc" | H="-"
    I:AK  =I27*I23   <- as written in I32  fmt "$"#,##0
        values: I=299605.04, J=60343.2, K=63172.16, L=38564.84, M=73938.64, N=13587.72, O=47590.48, P=172416.84, Q=303482.48, R=22530.52, S=5201.6, T=235114.96, U=47767.72, V=2809.12, W=94175.04, X=7098.48, Y=43359.28, Z=64410.76, AA=111841.48, AB=63458.48, AC=426390.994, AD=108670.36, AE=1702, AF=46944.96, AG=32678.04, AH=133841.96, AI=22247.72, AJ=125673, AK=213756.8
[33] E="Total spending by other actors" | F="$" | G="calc"
    I:AK  =I24*I27   <- as written in I33  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[35] A="Counterfactual funding scenarios"
[37] C="Probability of scenarios in the absence of philanthropic funding"
[38] E="Scenario 1: Domestic government funding would otherwise support this" | F="%" | G="calc" | H="-"
    I:AK  =Inputs!I200   <- as written in I38  fmt 0%
        values: I=0.15, J=0.15, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.25, Q=0.1, R=0.1, S=0.1, T=0.25, U=0.15, V=0.1, W=0.25, X=0.1, Y=0.1, Z=0.1, AA=0.25, AB=0.1, AC=0.05, AD=0.18, AE=0.15, AF=0.1, AG=0.1, AH=0.05, AI=0.1, AJ=0.25, AK=0.25
[39] E="Scenario 2: USG funds would otherwise support this" | F="%" | G="calc" | H="-"
    I:AK  =Inputs!I201   <- as written in I39  fmt 0%
        values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1
[40] E="Scenario 3: Other orgs would otherwise support this" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I202   <- as written in I40  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[41] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AK  =Inputs!I203   <- as written in I41  fmt 0%
        values: I=0.75, J=0.75, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.65, Q=0.8, R=0.8, S=0.8, T=0.65, U=0.75, V=0.8, W=0.65, X=0.8, Y=0.8, Z=0.8, AA=0.65, AB=0.8, AC=0.85, AD=0.72, AE=0.75, AF=0.8, AG=0.8, AH=0.85, AI=0.8, AJ=0.65, AK=0.65
[43] A="Value of spending"
[45] C="Cost-effectiveness of the program (before leverage and funging)"
[46] G="main"
    E:F,H:AK  =CEA!E39   <- as written in E46
        values: E=Units of value generated per dollar (bef…, F=UoV, H=-, I=0.01789521298, J=0.03196821915, K=0.02398901771, L=0.02255700391, M=0.023616549, N=0.03360158716, O=0.01960509624, P=0.103856214, Q=0.03128718268, R=0.007792158416, S=0.008450621493, T=0.03513358489, U=0.02968966427, V=0.007163499113, W=0.04286140937, X=0.02429972698, Y=0.01151850469, Z=0.01904211295, AA=0.01547991663, AB=0.03326543949, AC=0.1450592504, AD=0.01110890363, AE=0.009549651901, AF=0.04156616972, AG=0.02032861615, AH=0.009546282588, AI=0.01788682908, AJ=0.0178656208, AK=0.01566952846
[47] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="main" | H="-"
    I:AK  =CEA!I46   <- as written in I47  fmt 0%
        values: I=0.3450933106, J=0.3012871753, K=0.2788886013, L=0.2560029631, M=0.3017578198, N=0.2298066287, O=0.1774077761, P=0.3642820061, Q=0.2143412019, R=0.4462283574, S=0.4382251288, T=0.4295953132, U=0.2012513813, V=0.4823104262, W=0.3974176644, X=0.3208303819, Y=0.424234397, Z=0.2500893498, AA=0.4292413669, AB=0.1281622868, AC=0.1938655564, AD=0.4364332062, AE=0.4341539417, AF=0.1771348007, AG=0.2243889337, AH=0.3921007126, AI=0.3270715613, AJ=0.3238856714, AK=0.3026173943
[48] E="Total additional benefits adjustment" | F="%" | G="calc" | H="-"
    I:AK  =(1+I47)-1   <- as written in I48  fmt 0%
        values: I=0.3450933106, J=0.3012871753, K=0.2788886013, L=0.2560029631, M=0.3017578198, N=0.2298066287, O=0.1774077761, P=0.3642820061, Q=0.2143412019, R=0.4462283574, S=0.4382251288, T=0.4295953132, U=0.2012513813, V=0.4823104262, W=0.3974176644, X=0.3208303819, Y=0.424234397, Z=0.2500893498, AA=0.4292413669, AB=0.1281622868, AC=0.1938655564, AD=0.4364332062, AE=0.4341539417, AF=0.1771348007, AG=0.2243889337, AH=0.3921007126, AI=0.3270715613, AJ=0.3238856714, AK=0.3026173943
[49] E="Total supplemental grantee-level adjustment" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H178   <- as written in H49  fmt 0%
        values: H=0
[50] E="Total supplemental intervention-level adjustment" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H189   <- as written in H50  fmt 0%
        values: H=0.4
[51] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AK  =I46*(1+I48)*(1+$H49)*(1+$H50)   <- as written in I51  fmt #,##0.00000
        values: I=0.03369902378, J=0.05823976704, K=0.04295099382, L=0.03966432925, M=0.04304023827, N=0.05785283648, O=0.03231646987, P=0.1983648295, Q=0.05319064103, R=0.01577693665, S=0.01701545466, T=0.07031753161, U=0.0499306503, V=0.01486594119, W=0.08385340682, X=0.04493414473, Y=0.0229670708, Z=0.03332607963, AA=0.03097435209, AB=0.05254034, AC=0.2424537398, AD=0.02234007729, AE=0.01917393928, AF=0.06850057887, AG=0.03484618571, AH=0.01860514151, AI=0.03323194307, AJ=0.03311285515, AK=0.02857596047
[53] C="Counterfactual value of spending from non-philanthropic actors"
[54] E="Counterfactual value per dollar spent by domestic governments" [note] | F="UoV" | G="input"
    H:AK  =Inputs!H194   <- as written in H54  fmt 0.000
        values: H=0.0051, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[55]
    E:AK  =Inputs!E195   <- as written in E55
        values: E=Counterfactual value per dollar spent by…, F=UoV, G=input, H=0.00999, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[56] E="Counterfactual value per dollar spent by Gavi" [note] | F="UoV" | G="input"
    H  =Inputs!H197   <- as written in H56  (pattern 1 of 2 in this row)  fmt 0.000
        values: H=0.01665
    I:AK  =Inputs!I196   <- as written in I56  (pattern 2 of 2 in this row)
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[57] E="Counterfactual value per dollar spent by the Global Fund" [note] | F="UoV" | G="input"
    H  =Inputs!H196   <- as written in H57  (pattern 1 of 2 in this row)  fmt 0.000
        values: H=0.01665
    I:AK  =Inputs!I197   <- as written in I57  (pattern 2 of 2 in this row)
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] D="Change in value under different scenarios"
[62] E="Domestic governments would fund the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AC,AE:AK  =-I$30*((I$10/I$9)*I51-$H$54)*I38   <- as written in I62  fmt #,##0
        values: I=-106905.7552, J=-49520.95433, K=-26585.07949, L=-15351.91678, M=-28934.15174, N=-7995.607346, O=-14520.92196, P=-178925.0201, Q=-162760.5804, R=-2707.714936, S=-729.0145164, T=-115736.2341, U=-34450.0737, V=-322.5038405, W=-48830.41054, X=-3252.505792, Y=-9029.155089, Z=-20076.16791, AA=-81223.18383, AB=-34580.79096, AC=-145029.8168, AE=-393.4330782, AF=-34130.90862, AG=-10895.66899, AH=-10256.53978, AI=-6714.569309, AJ=-98155.66989, AK=-124162.4739
    AD  entered values: AD=-40265.72599  fmt #,##0
[63] E="The USG would fund the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AC,AE:AK  =-I$30*((I$10/I$9)*I$51-$H$55)*I39   <- as written in I63  fmt #,##0
        values: I=-60012.05631, J=-30192.24298, K=-23403.04167, L=-13341.34874, M=-25479.02263, N=-7307.236272, O=-12111.96985, P=-69880.41375, Q=-147398.8076, R=-1583.738441, S=-456.997951, T=-43066.71701, U=-20642.59237, V=-176.5562473, W=-18403.41032, X=-2882.425433, Y=-6761.80552, Z=-16863.36544, AA=-26823.4401, AB=-31272.53712, AC=-284482.2008, AE=-179.0835739, AF=-31683.36843, AG=-9240.144912, AH=-13738.30314, AI=-5636.478764, AJ=-32931.83822, AK=-40131.40358
    AD  entered values: AD=-15600.30284  fmt #,##0
[64] E="Other orgs (e.g., the Global Fund) would fund the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AK  =-I30*(I51-$H57)*I40   <- as written in I64  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[65] E="Nobody would fund the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AC,AE:AK  =-(I31*$H54+I32*$H56+I33*$H57)*I41   <- as written in I65  fmt #,##0
        values: I=-54347.50806, J=-6837.287409, K=-5831.661252, L=-3022.104324, M=-8954.75453, N=-1223.12354, O=-4300.103629, P=-57881.31702, Q=-27421.73013, R=-2166.129419, S=-401.0389248, T=-72993.521, U=-4741.828894, V=-223.1346394, W=-30292.11633, X=-556.2480134, Y=-3343.838356, Z=-6196.103273, AA=-8181.248235, AB=-4973.957053, AC=-179507.3039, AE=-166.03074, AF=-3678.193371, AG=-2941.490253, AH=-12850.05553, AI=-2284.8185, AJ=-9425.003075, AK=-23959.16171
    AD  entered values: AD=-8973.065889  fmt #,##0
[66] E="Total change in value" | F="UoV" | G="calc" | H="-"
    I:AK  =SUM(I62:I65)   <- as written in I66  fmt #,##0
        values: I=-221265.3195, J=-86550.48471, K=-55819.78241, L=-31715.36984, M=-63367.9289, N=-16525.96716, O=-30932.99544, P=-306686.7509, Q=-337581.1181, R=-6457.582795, S=-1587.051392, T=-231796.4721, U=-59834.49497, V=-722.1947271, W=-97525.93718, X=-6691.179238, Y=-19134.79897, Z=-43135.63663, AA=-116227.8722, AB=-70827.28513, AC=-609019.3215, AD=-64839.09472, AE=-738.5473922, AF=-69492.47042, AG=-23077.30416, AH=-36844.89845, AI=-14635.86657, AJ=-140512.5112, AK=-188253.0392
[67] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AK  =I66/(I10*I51)   <- as written in I67  fmt 0%
        values: I=-0.2665447657, J=-0.2407063621, K=-0.1866647042, L=-0.1817621757, M=-0.1947525657, N=-0.1896584678, O=-0.1816027911, P=-0.418215888, Q=-0.1888227016, R=-0.1664342466, S=-0.1567128836, T=-0.4667586278, U=-0.2356556417, V=-0.1521309537, W=-0.4709261199, X=-0.1839004409, Y=-0.1679393369, Z=-0.1841283164, AA=-0.3026891657, AB=-0.1862350902, AC=-0.2058355904, AD=-0.2419156847, AE=-0.2115774909, AF=-0.1894376511, AG=-0.1828297846, AH=-0.1335986411, AI=-0.1867067812, AJ=-0.3063640455, AK=-0.3158184475
```
