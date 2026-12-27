# Equivalence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adult equivalence reported in government consumption surveys"
[2] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[3] B="See page 35" | C:D="Does not report in adult equivalents" | E="See page 10; take the average of male and female" | F="Does not report what adult equivalence scale they use; assume same as Rwanda"
[4] A="0-1 years"
    B,E  entered values: B=0.24, E=0.41
    F  =E4   <- as written in F4
        values: F=0.41
    C:D  EMPTY (no value, no formula)
[5] A="1-3 years"
    B,E  entered values: B=0.24, E=0.56
    F  =E5   <- as written in F5
        values: F=0.56
    C:D  EMPTY (no value, no formula)
[6] A="4-6 years"
    B,E  entered values: B=0.65, E=0.76
    F  =E6   <- as written in F6
        values: F=0.76
    C:D  EMPTY (no value, no formula)
[7] A="7-9 years"
    B,E  entered values: B=0.65, E=0.91
    F  =E7   <- as written in F7
        values: F=0.91
    C:D  EMPTY (no value, no formula)
[8] A="10-12 years"
    B,E  entered values: B=0.65, E=1.03
    F  =E8   <- as written in F8
        values: F=1.03
    C:D  EMPTY (no value, no formula)
[9] A="13-15 years"
    B,E  entered values: B=1, E=1.05
    F  =E9   <- as written in F9
        values: F=1.05
    C:D  EMPTY (no value, no formula)
[10] A="16-19 years"
    B,E  entered values: B=1, E=1.03
    F  =E10   <- as written in F10
        values: F=1.03
    C:D  EMPTY (no value, no formula)
[11] A="20-39 years"
    B,E  entered values: B=1, E=1
    F  =E11   <- as written in F11
        values: F=1
    C:D  EMPTY (no value, no formula)
[12] A="40-49 years"
    B,E  entered values: B=1, E=0.95
    F  =E12   <- as written in F12
        values: F=0.95
    C:D  EMPTY (no value, no formula)
[13] A="50-59 years"
    B,E  entered values: B=1, E=0.9
    F  =E13   <- as written in F13
        values: F=0.9
    C:D  EMPTY (no value, no formula)
[14] A="60-69 years"
    B,E  entered values: B=1, E=0.85
    F  =E14   <- as written in F14
        values: F=0.85
    C:D  EMPTY (no value, no formula)
[15] A="70+ years"
    B,E  entered values: B=1, E=0.7
    F  =E15   <- as written in F15
        values: F=0.7
    C:D  EMPTY (no value, no formula)
[17] A="Population pyramids"
[18] A="Source: Population pyramids"
[19] B="Kenya (2022)" | C="Malawi" | D="Mozambique (2023)" | E="Rwanda (2023)" | F="Uganda"
[20] A="0-4"
    B:F  entered values: B=6958267, C=3086308, D=5468526, E=1935500, F=7868837  fmt #,##0
[21] A="5-9"
    B:F  entered values: B=6707809, C=2868379, D=4848905, E=1781999, F=6969764  fmt #,##0
[22] A="10-14"
    B:F  entered values: B=6762490, C=2736479, D=4357090, E=1647846, F=6320416  fmt #,##0
[23] A="15-19"
    B:F  entered values: B=6153117, C=2435364, D=3680377, E=1567486, F=5599896  fmt #,##0
[24] A="20-24"
    B:F  entered values: B=5205957, C=1959474, D=3185810, E=1331799, F=4806951  fmt #,##0
[25] A="25-29"
    B:F  entered values: B=4398474, C=1587884, D=2663864, E=1132559, F=4011450  fmt #,##0
[26] A="30-34"
    B:F  entered values: B=3976138, C=1334932, D=2212567, E=1027836, F=3115028  fmt #,##0
[27] A="35-39"
    B:F  entered values: B=3432045, C=1179103, D=1795101, E=949682, F=2268319  fmt #,##0
[28] A="40-44"
    B:F  entered values: B=2757060, C=977902, D=1426843, E=756672, F=1685295  fmt #,##0
[29] A="45-49"
    B:F  entered values: B=2175625, C=661392, D=1202675, E=510029, F=1355288  fmt #,##0
[30] A="50-54"
    B:F  entered values: B=1717850, C=452845, D=955689, E=392198, F=1088896  fmt #,##0
[31] A="55-59"
    B:F  entered values: B=1305188, C=342181, D=692230, E=316827, F=795674  fmt #,##0
[32] A="60-64"
    B:F  entered values: B=925224, C=250762, D=536006, E=283288, F=563327  fmt #,##0
[33] A="65-69"
    B:F  entered values: B=609383, C=173820, D=396865, E=206307, F=391831  fmt #,##0
[34] A="70-74"
    B:F  entered values: B=405663, C=136219, D=255836, E=128110, F=243801  fmt #,##0
[35] A="75-79"
    B:F  entered values: B=259098, C=109137, D=136078, E=67050, F=104004  fmt #,##0
[36] A="80-84"
    B:F  entered values: B=151648, C=65202, D=60232, E=37260, F=42338  fmt #,##0
[37] A="85-89"
    B:F  entered values: B=79863, C=31655, D=18184, E=15892, F=14368  fmt #,##0
[38] A="90-94"
    B:F  entered values: B=32637, C=12177, D=3914, E=5246, F=3409  fmt #,##0
[39] A="95-99"
    B:F  entered values: B=10550, C=3343, D=517, E=943, F=583  fmt #,##0
[40] A="100+"
    B:F  entered values: B=3389, C=748, D=36, E=145, F=99  fmt #,##0
[41] A="Total"
    B:F  =SUM(B20:B40)   <- as written in B41  fmt #,##0
        values: B=54027475, C=20405306, D=33897345, E=14094674, F=47249574
[43] A="Putting into same format as age equivalent scale"
[44] A="Note: assumes uniform distribution within age buckets"
[45] A="0-1 years"
    B:F  =B20/5   <- as written in B45  fmt #,##0
        values: B=1391653.4, C=617261.6, D=1093705.2, E=387100, F=1573767.4
[46] A="1-3 years"
    B:F  =B20*(4/5)   <- as written in B46  fmt #,##0
        values: B=5566613.6, C=2469046.4, D=4374820.8, E=1548400, F=6295069.6
[47] A="4-6 years"
    B:F  =(B20/5)+B21*(2/5)   <- as written in B47  fmt #,##0
        values: B=4074777, C=1764613.2, D=3033267.2, E=1099899.6, F=4361673
[48] A="7-9 years"
    B:F  =B21*(3/5)   <- as written in B48  fmt #,##0
        values: B=4024685.4, C=1721027.4, D=2909343, E=1069199.4, F=4181858.4
[49] A="10-12 years"
    B:F  =B22*(3/5)   <- as written in B49  fmt #,##0
        values: B=4057494, C=1641887.4, D=2614254, E=988707.6, F=3792249.6
[50] A="13-15 years"
    B:F  =B22*(2/5)+B23*(1/5)   <- as written in B50  fmt #,##0
        values: B=3935619.4, C=1581664.4, D=2478911.4, E=972635.6, F=3648145.6
[51] A="16-19 years"
    B:F  =B23*(4/5)   <- as written in B51  fmt #,##0
        values: B=4922493.6, C=1948291.2, D=2944301.6, E=1253988.8, F=4479916.8
[52] A="20-39 years"
    B:F  =SUM(B24:B27)   <- as written in B52  fmt #,##0
        values: B=17012614, C=6061393, D=9857342, E=4441876, F=14201748
[53] A="40-49 years"
    B:F  =SUM(B28:B29)   <- as written in B53  fmt #,##0
        values: B=4932685, C=1639294, D=2629518, E=1266701, F=3040583
[54] A="50-59 years"
    B:F  =SUM(B30:B31)   <- as written in B54  fmt #,##0
        values: B=3023038, C=795026, D=1647919, E=709025, F=1884570
[55] A="60-69 years"
    B:F  =SUM(B32:B33)   <- as written in B55  fmt #,##0
        values: B=1534607, C=424582, D=932871, E=489595, F=955158
[56] A="70+ years"
    B:F  =SUM(B34:B40)   <- as written in B56  fmt #,##0
        values: B=942848, C=358481, D=474797, E=254646, F=408602
[58] A="Expressed in % terms"
[59] A="0-1 years"
    B:F  =B45/B$41   <- as written in B59  fmt 0%
        values: B=0.02575825356, C=0.03025005359, D=0.03226521723, E=0.0274642748, F=0.03330754686
[60] A="1-3 years"
    B:F  =B46/B$41   <- as written in B60  fmt 0%
        values: B=0.1030330142, C=0.1210002144, D=0.1290608689, E=0.1098570992, F=0.1332301874
[61] A="4-6 years"
    B:F  =B47/B$41   <- as written in B61  fmt 0%
        values: B=0.07542045968, C=0.08647815426, D=0.08948391681, E=0.07803654061, F=0.09231137195
[62] A="7-9 years"
    B:F  =B48/B$41   <- as written in B62  fmt 0%
        values: B=0.07449330919, C=0.08434215101, D=0.08582804936, E=0.07585839871, F=0.08850573764
[63] A="10-12 years"
    B:F  =B49/B$41   <- as written in B63  fmt 0%
        values: B=0.07510056689, C=0.08046374801, D=0.07712267731, E=0.07014760327, F=0.08025997441
[64] A="13-15 years"
    B:F  =B50/B$41   <- as written in B64  fmt 0%
        values: B=0.07284477759, C=0.0775124078, D=0.07312995752, E=0.06900731439, F=0.0772101268
[65] A="16-19 years"
    B:F  =B51/B$41   <- as written in B65  fmt 0%
        values: B=0.09111093198, C=0.09547963652, D=0.08685935727, E=0.08896898218, F=0.0948139088
[66] A="20-39 years"
    B:F  =B52/B$41   <- as written in B66  fmt 0%
        values: B=0.3148881935, C=0.2970498458, D=0.2907998252, E=0.3151457068, F=0.3005688051
[67] A="40-49 years"
    B:F  =B53/B$41   <- as written in B67  fmt 0%
        values: B=0.09129956564, C=0.08033665361, D=0.07757297806, E=0.08987089733, F=0.06435154315
[68] A="50-59 years"
    B:F  =B54/B$41   <- as written in B68  fmt 0%
        values: B=0.05595371614, C=0.03896172888, D=0.0486149874, E=0.05030446252, F=0.03988543897
[69] A="60-69 years"
    B:F  =B55/B$41   <- as written in B69  fmt 0%
        values: B=0.0284041962, C=0.02080743117, D=0.02752047395, E=0.03473617056, F=0.02021516638
[70] A="70+ years"
    B:F  =B56/B$41   <- as written in B70  fmt 0%
        values: B=0.01745126901, C=0.01756802863, D=0.01400690821, E=0.01806682439, F=0.008647739343
[72] A="Backing out an adult equivalence conversion factor"
[74] A="Average household size"
    B:F  =Baseline!B4   <- as written in B74
        values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[75] A="Distribution of ages"
[76] A="0-1 years"
    B:F  =B$74*B59   <- as written in B76  fmt 0.00
        values: B=0.1081846649, C=0.1361252412, D=0.1419669558, E=0.1180963817, F=0.1598762249
[77] A="1-3 years"
    B:F  =B$74*B60   <- as written in B77  fmt 0.00
        values: B=0.4327386597, C=0.5445009646, D=0.5678678233, E=0.4723855266, F=0.6395048997
[78] A="4-6 years"
    B:F  =B$74*B61   <- as written in B78  fmt 0.00
        values: B=0.3167659307, C=0.3891516942, D=0.393729234, E=0.3355571246, F=0.4430945854
[79] A="7-9 years"
    B:F  =B$74*B62   <- as written in B79  fmt 0.00
        values: B=0.3128718986, C=0.3795396795, D=0.3776434172, E=0.3261911145, F=0.4248275407
[80] A="10-12 years"
    B:F  =B$74*B63   <- as written in B80  fmt 0.00
        values: B=0.3154223809, C=0.362086866, D=0.3393397802, E=0.3016346941, F=0.3852478772
[81] A="13-15 years"
    B:F  =B$74*B64   <- as written in B81  fmt 0.00
        values: B=0.3059480659, C=0.3488058351, D=0.3217718131, E=0.2967314519, F=0.3706086087
[82] A="16-19 years"
    B:F  =B$74*B65   <- as written in B82  fmt 0.00
        values: B=0.3826659143, C=0.4296583643, D=0.382181172, E=0.3825666234, F=0.4551067622
[83] A="20-39 years"
    B:F  =B$74*B66   <- as written in B83  fmt 0.00
        values: B=1.322530413, C=1.336724306, D=1.279519231, E=1.355126539, F=1.442730265
[84] A="40-49 years"
    B:F  =B$74*B67   <- as written in B84  fmt 0.00
        values: B=0.3834581757, C=0.3615149413, D=0.3413211035, E=0.3864448585, F=0.3088874071
[85] A="50-59 years"
    B:F  =B$74*B68   <- as written in B85  fmt 0.00
        values: B=0.2350056078, C=0.1753277799, D=0.2139059446, E=0.2163091888, F=0.191450107
[86] A="60-69 years"
    B:F  =B$74*B69   <- as written in B86  fmt 0.00
        values: B=0.119297624, C=0.09363344024, D=0.1210900854, E=0.1493655334, F=0.09703279864
[87] A="70+ years"
    B:F  =B$74*B70   <- as written in B87  fmt 0.00
        values: B=0.07329532983, C=0.07905612883, D=0.06163039613, E=0.07768734488, F=0.04150914884
[88] A="Implied per adult equivalent"
    B,E:F  =SUMPRODUCT(B4:B15,B76:B87)   <- as written in B88  fmt 0.0
        values: B=3.566311865, E=3.979377391, F=4.421733941
    C:D  EMPTY (no value, no formula)
[90] A="Implied adjustment to get things in per capita terms" | C:D="N/A"
    B,E:F  =B88/B74   <- as written in B90  fmt 0%
        values: B=0.8491218725, E=0.9254366026, F=0.9211945711
```
