# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | R="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K:N="DRC" | O="Mozambique" | P:X="Nigeria" | Y="Togo" | Z="Uganda"
[3] F="unit" | G="type" | H="Overall" | K="Haut-Katanga" | L="Haut-Lomami" | M="Lualaba" | N="Tanganyika" | O="Nampula" | P="Bauchi" | Q="Borno" | R="FCT (Abuja)" | S="Kebbi" | T="Kogi" | U="Nasarawa" | V="Oyo" | W="Plateau" | X="Sokoto" | Z="Karamoja"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input" | H="-"
    I:Z  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000  fmt "$"#,##0
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:Z  ='Main CEA'!I31   <- as written in I10  fmt "$"#,##0.00
        values: I=5.688830152, J=6.475448975, K=6.475448975, L=6.475448975, M=6.475448975, N=6.475448975, O=6.475448975, P=5.042736685, Q=5.042736685, R=6.303420857, S=5.042736685, T=6.303420857, U=6.303420857, V=6.303420857, W=6.303420857, X=5.042736685, Y=5.373569829, Z=8.094311219
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:Z  =I7/I10   <- as written in I11  fmt #,##0
        values: I=175783.0649, J=154429.4463, K=154429.4463, L=154429.4463, M=154429.4463, N=154429.4463, O=154429.4463, P=198305.0202, Q=198305.0202, R=158644.0161, S=198305.0202, T=158644.0161, U=158644.0161, V=158644.0161, W=158644.0161, X=198305.0202, Y=186096.0277, Z=123543.5571
[12] E="Proportion of reached children who would have received SMC in the absence of the program" | F="%" | G="input" | H="-"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[13] E="Number of additional children receiving SMC as a result of the program" | F="#" | G="calc" | H="-"
    I:Z  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=175783.0649, J=154429.4463, K=154429.4463, L=154429.4463, M=154429.4463, N=154429.4463, O=154429.4463, P=198305.0202, Q=198305.0202, R=158644.0161, S=198305.0202, T=158644.0161, U=158644.0161, V=158644.0161, W=158644.0161, X=198305.0202, Y=186096.0277, Z=123543.5571
[14] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I52   <- as written in I14  fmt 0.00%
        values: I=0.006730294518, J=0.002245654081, K=0.003219623787, L=0.003811876904, M=0.003785542753, N=0.005692047779, O=0.00485782338, P=0.004261027438, Q=0.002874568801, R=0.003042403195, S=0.005477765772, T=0.003703092873, U=0.004754051306, V=0.00390283285, W=0.003299604583, X=0.006010187767, Y=0.002798551529, Z=0.005405976778
[15] E="Proportion of malaria mortality occurring during the SMC season" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I54   <- as written in I15  fmt 0%
        values: I=0.7, J=0.7, K=0.515, L=0.515, M=0.515, N=0.515, O=0.515, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.62
[16] E="Effect of SMC on under-five deaths related to malaria" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I49   <- as written in I16  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.638457146, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.7936949983, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.638457146
[17] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:Z  =I11*I14*I15*I16   <- as written in I17  fmt #,##0
        values: I=657.2987183, J=192.6746845, K=163.4836115, L=193.5565905, M=192.2194149, N=289.0264792, O=246.6668663, P=469.4612198, Q=316.7073189, R=268.1588581, S=603.516086, T=326.3923592, U=419.0243331, V=343.9975353, W=290.8287103, X=662.1759943, Y=289.3490724, Z=264.3733772
[19] C="Initial cost-effectiveness estimate"
[20] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:Z  =I7/I17   <- as written in I20  fmt "$"#,##0
        values: I=1521.37829, J=5190.095432, K=6116.821075, L=5166.447691, M=5202.388116, N=3459.890605, O=4054.050774, P=2130.101397, Q=3157.489392, R=3729.132825, S=1656.956663, T=3063.797212, U=2386.496251, V=2906.997572, W=3438.450073, X=1510.172535, Y=3456.033198, Z=3782.529128
[21] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:Z  ='Main CEA'!H$100   <- as written in H21  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[22] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:Z  =((I17*$H21)/I7)/'Main CEA'!$H$133   <- as written in I22  fmt #,##0.0
        values: I=22.94675619, J=6.726407472, K=5.707326775, L=6.757195424, M=6.710513694, N=10.09011575, O=8.611312153, P=16.38921826, Q=11.05647315, R=9.361612562, S=21.06916703, T=11.39458466, U=14.6284314, V=12.00919362, W=10.1530329, X=23.1170253, Y=10.10137771, Z=9.229458787
[24] C="Adjustments for other benefits"
[25] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I126/'Main CEA'!I125   <- as written in I25  fmt 0%
        values: I=0.05647913709, J=0.05532441274, K=0.02915109423, L=0.02915109414, M=0.02915109411, N=0.02915109424, O=0.1257065789, P=0.02341801524, Q=0.07413378817, R=0.1285258975, S=0.04165347302, T=0.1992293824, U=0.08985842305, V=0.2752772144, W=0.1095401963, X=0.02391752554, Y=0.1768368614, Z=0.02914426838
[26] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I127/SUM('Main CEA'!I125:I126)   <- as written in I26  fmt 0%
        values: I=0.1888416074, J=0.3532796077, K=0.2422668991, L=0.24934808, M=0.2371148531, N=0.1565279019, O=0.1721050614, P=0.235253093, Q=0.3440714016, R=0.3463852551, S=0.3223840552, T=0.3672724892, U=0.3692348349, V=0.5577321908, W=0.3726536057, X=0.2434428711, Y=0.541345499, Z=0.1608131015
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:Z  =1-SUM(I30:I31)   <- as written in I29  fmt 0%
        values: I=0.7961869933, J=0.7002070477, K=0.7821786303, L=0.7777453195, M=0.7854360646, N=0.8401653086, O=0.7578936257, P=0.7910264262, Q=0.6926586808, R=0.6581412677, S=0.7259707614, T=0.6098775737, U=0.6701190674, V=0.5033877064, W=0.6565926311, X=0.7854330768, Y=0.5512945998, Z=0.8370693482
[30] E="Mortalities averted for people over age five" | F="%" | G="calc" | H="-"
    I:Z  =I25/(1*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.04496795434, J=0.03873854371, K=0.02280136296, L=0.02267212703, M=0.02289632064, N=0.02449173809, O=0.09527221486, P=0.01852426891, Q=0.05134941192, R=0.08458819712, S=0.03023920352, T=0.1215055323, U=0.06021584265, V=0.1385711656, W=0.07192328569, X=0.01878561567, Y=0.09748920671, Z=0.02439577374
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:Z  =I26/(1*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.1588450524, J=0.2610544086, K=0.1950200068, L=0.1995825535, M=0.1916676148, N=0.1353429533, O=0.1468341594, P=0.1904493049, Q=0.2559919073, R=0.2572705351, S=0.2437900351, T=0.2686168939, U=0.26966509, V=0.358041128, W=0.2714840832, X=0.1957813075, Y=0.3512161935, Z=0.1385348781
[33] C="Supplemental adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I177   <- as written in I34  fmt 0%
        values: I=0.191, J=0.241, K=0.281, L=0.281, M=0.281, N=0.281, O=0.281, P=0.341, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.291, Z=0.281
[35] E="Adjustment for grantee-level factors" | F="%" | G="input"
    H:Z  ='Main CEA'!H161   <- as written in H35  fmt 0%
        values: H=-0.08, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[36] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:Z  ='Main CEA'!I180   <- as written in I36  fmt 0%
        values: I=-0.002836339751, J=-0.008995253969, K=-0.0177305505, L=-0.01489086544, M=-0.0151427267, N=-0.01077252744, O=-0.01071664873, P=-0.005587138932, Q=-0.008158529823, R=-0.009155407931, S=-0.003988673437, T=-0.006970331038, U=-0.005302869423, V=-0.004852275773, W=-0.007486122481, X=-0.003933090646, Y=-0.002834737873, Z=-0.009663030069
[37] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$183   <- as written in H37  (pattern 1 of 2 in this row)
        values: H=-
    I:Z  ='Main CEA'!I181   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.426621249, J=-0.2598473716, K=-0.06915863606, L=-0.08210600695, M=-0.08095766091, N=-0.100883318, O=-0.1307789658, P=-0.1637379572, Q=-0.07646619323, R=-0.07359063388, S=-0.1741124306, T=-0.07989362945, U=-0.1655829432, V=-0.1685074178, W=-0.1514130403, X=-0.1744731779, Y=-0.5115769106, Z=-0.1930020087
[39] C="Final cost-effectiveness estimate"
[40] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:Z  =I22/I29*(1+I34)*(1+$H35)*(1+SUM(I36:I37))   <- as written in I40  fmt #,##0.0
        values: I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[41] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:Z  =I20*('Main CEA'!I56/SUM('Main CEA'!I56,'Main CEA'!I69))/(1+'Main CEA'!I204)   <- as written in I41  fmt "$"#,##0
        values: I=3328.251541, J=8418.987103, K=7917.804675, L=6748.465993, M=6788.060904, N=4571.108642, O=4831.55777, P=2836.500272, Q=3549.415359, R=3885.069808, S=2167.590351, T=2926.887131, U=2891.46435, V=2809.292509, W=4005.315413, X=2028.932579, Y=6736.266995, Z=5568.221408
```
