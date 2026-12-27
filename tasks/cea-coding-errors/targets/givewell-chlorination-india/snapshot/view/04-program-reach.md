# Program reach

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="unit" | G="type" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chhattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[2] A="Conditional on program success, expected number of additional people reached due to initial grant in Andhra Pradesh and Madhya Pradesh" | F="#" | G="feed" | K:AJ="-"
    H  =sum(I2:AJ2)   <- as written in H2  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=64170441.33
    I  =sum(I72:AK72)   <- as written in I2  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=23831051.15
    J  =sum(I73:AK73)   <- as written in J2  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=40339390.19
[3] A="Conditional on program success, expected number of additional people reached due to follow-up grant in Andhra Pradesh and Madhya Pradesh" | F="#" | G="feed" | K:AJ="-"
    H  =sum(I3:AJ3)   <- as written in H3  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=272828001.5
    I  =sum(I121:AK121)   <- as written in I3  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=116699825
    J  =sum(I122:AJ122)   <- as written in J3  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=156128176.6
[4] A="Conditional on program success, expected number of additional people reached due to policy impact from initial and follow-up grant in Andhra Pradesh and Madhya Pradesh" | F="#" | G="feed" | I:J="-"
    H  =sum(I4:AJ4)   <- as written in H4  (pattern 1 of 27 in this row)  fmt #,##0
        values: H=130350402
    K  =sum(I210:AJ210,I236:Y236)   <- as written in K4  (pattern 2 of 27 in this row)  fmt #,##0
        values: K=5505173.998
    L  =sum(I211:AJ211,I237:Y237)   <- as written in L4  (pattern 3 of 27 in this row)  fmt #,##0
        values: L=4141840.404
    M  =sum(I212:AJ212,I238:Y238)   <- as written in M4  (pattern 4 of 27 in this row)  fmt #,##0
        values: M=2621884.745
    N  =sum(I213:AJ213,I239:Y239)   <- as written in N4  (pattern 5 of 27 in this row)  fmt #,##0
        values: N=4230582.916
    O  =sum(I214:AJ214,I240:Y240)   <- as written in O4  (pattern 6 of 27 in this row)  fmt #,##0
        values: O=2603569.996
    P  =sum(I215:AJ215,I241:Y241)   <- as written in P4  (pattern 7 of 27 in this row)  fmt #,##0
        values: P=3397453.137
    Q  =sum(I216:AJ216,I242:Y242)   <- as written in Q4  (pattern 8 of 27 in this row)  fmt #,##0
        values: Q=6639542.01
    R  =sum(I217:AJ217,I243:Y243)   <- as written in R4  (pattern 9 of 27 in this row)  fmt #,##0
        values: R=6082307.002
    S  =sum(I218:AJ218,I244:Y244)   <- as written in S4  (pattern 10 of 27 in this row)  fmt #,##0
        values: S=3171266.271
    T  =sum(I219:AJ219,I245:Y245)   <- as written in T4  (pattern 11 of 27 in this row)  fmt #,##0
        values: T=37539612.72
    U  =sum(I220:AJ220,I246:Y246)   <- as written in U4  (pattern 12 of 27 in this row)  fmt #,##0
        values: U=1605886.976
    V  =sum(I221:AJ221,I247:Y247)   <- as written in V4  (pattern 13 of 27 in this row)  fmt #,##0
        values: V=191629.9199
    W  =sum(I222:AJ222,I248:Y248)   <- as written in W4  (pattern 14 of 27 in this row)  fmt #,##0
        values: W=9776921.031
    X  =sum(I223:AJ223,I249:Y249)   <- as written in X4  (pattern 15 of 27 in this row)  fmt #,##0
        values: X=3105574.957
    Y  =sum(I224:AJ224,I250:Y250)   <- as written in Y4  (pattern 16 of 27 in this row)  fmt #,##0
        values: Y=88348.0645
    Z  =sum(I225:AJ225,I251:Y251)   <- as written in Z4  (pattern 17 of 27 in this row)  fmt #,##0
        values: Z=2590842.837
    AA  =sum(I226:AJ226,I252:Y252)   <- as written in AA4  (pattern 18 of 27 in this row)  fmt #,##0
        values: AA=6107607.987
    AB  =sum(I227:AJ227,I253:Y253)   <- as written in AB4  (pattern 19 of 27 in this row)  fmt #,##0
        values: AB=329608.326
    AC  =sum(I228:AJ228,I254:Y254)   <- as written in AC4  (pattern 20 of 27 in this row)  fmt #,##0
        values: AC=433001.489
    AD  =sum(I229:AJ229,I255:Y255)   <- as written in AD4  (pattern 21 of 27 in this row)  fmt #,##0
        values: AD=97995.79108
    AE  =sum(I230:AJ230,I256:Y256)   <- as written in AE4  (pattern 22 of 27 in this row)  fmt #,##0
        values: AE=313278.5972
    AF  =sum(I231:AJ231,I257:Y257)   <- as written in AF4  (pattern 23 of 27 in this row)  fmt #,##0
        values: AF=7462171.926
    AG  =sum(I232:AJ232,I258:Y258)   <- as written in AG4  (pattern 24 of 27 in this row)  fmt #,##0
        values: AG=84499.12095
    AH  =sum(I233:AJ233,I259:Y259)   <- as written in AH4  (pattern 25 of 27 in this row)  fmt #,##0
        values: AH=1853867.018
    AI  =sum(I234:AJ234,I260:Y260)   <- as written in AI4  (pattern 26 of 27 in this row)  fmt #,##0
        values: AI=15655750.29
    AJ  =sum(I235:AJ235,I261:Y261)   <- as written in AJ4  (pattern 27 of 27 in this row)  fmt #,##0
        values: AJ=4720184.511
[5] A="Conditional on program success, expected number of additional people reached via additional funding opportunities in other states" | F="#" | G="feed" | I:J="-"
    H  =sum(I5:AJ5)   <- as written in H5  (pattern 1 of 27 in this row)  fmt #,##0
        values: H=1080914733
    K  =sum(I366:AJ366)   <- as written in K5  (pattern 2 of 27 in this row)  fmt #,##0
        values: K=98268559.8
    L  =sum(I367:AJ367)   <- as written in L5  (pattern 3 of 27 in this row)  fmt #,##0
        values: L=45779369.73
    M  =sum(I368:AJ368)   <- as written in M5  (pattern 4 of 27 in this row)  fmt #,##0
        values: M=38756235.75
    N  =sum(I369:AJ369)   <- as written in N5  (pattern 5 of 27 in this row)  fmt #,##0
        values: N=65595066.41
    O  =sum(I370:AJ370)   <- as written in O5  (pattern 6 of 27 in this row)  fmt #,##0
        values: O=39318018.3
    P  =sum(I371:AJ371)   <- as written in P5  (pattern 7 of 27 in this row)  fmt #,##0
        values: P=13104.58301
    Q  =sum(I372:AJ372)   <- as written in Q5  (pattern 8 of 27 in this row)  fmt #,##0
        values: Q=111001845
    R  =sum(I373:AJ373)   <- as written in R5  (pattern 9 of 27 in this row)  fmt #,##0
        values: R=7774027.848
    S  =sum(I374:AJ374)   <- as written in S5  (pattern 10 of 27 in this row)  fmt #,##0
        values: S=7993529.134
    T  =sum(I375:AJ375)   <- as written in T5  (pattern 11 of 27 in this row)  fmt #,##0
        values: T=109807487.8
    U  =sum(I376:AJ376)   <- as written in U5  (pattern 12 of 27 in this row)  fmt #,##0
        values: U=463192.8053
    V  =sum(I377:AJ377)   <- as written in V5  (pattern 13 of 27 in this row)  fmt #,##0
        values: V=3474203.697
    W  =sum(I378:AJ378)   <- as written in W5  (pattern 14 of 27 in this row)  fmt #,##0
        values: W=94443184.13
    X  =sum(I379:AJ379)   <- as written in X5  (pattern 15 of 27 in this row)  fmt #,##0
        values: X=59265988.06
    Y  =sum(I380:AJ380)   <- as written in Y5  (pattern 16 of 27 in this row)  fmt #,##0
        values: Y=0
    Z  =sum(I381:AJ381)   <- as written in Z5  (pattern 17 of 27 in this row)  fmt #,##0
        values: Z=47754028.01
    AA  =sum(I382:AJ382)   <- as written in AA5  (pattern 18 of 27 in this row)  fmt #,##0
        values: AA=104626547.5
    AB  =sum(I383:AJ383)   <- as written in AB5  (pattern 19 of 27 in this row)  fmt #,##0
        values: AB=5578748.409
    AC  =sum(I384:AJ384)   <- as written in AC5  (pattern 20 of 27 in this row)  fmt #,##0
        values: AC=6113431.237
    AD  =sum(I385:AJ385)   <- as written in AD5  (pattern 21 of 27 in this row)  fmt #,##0
        values: AD=1826899.272
    AE  =sum(I386:AJ386)   <- as written in AE5  (pattern 22 of 27 in this row)  fmt #,##0
        values: AE=6184833.065
    AF  =sum(I387:AJ387)   <- as written in AF5  (pattern 23 of 27 in this row)  fmt #,##0
        values: AF=17625036.27
    AG  =sum(I388:AJ388)   <- as written in AG5  (pattern 24 of 27 in this row)  fmt #,##0
        values: AG=1655761.95
    AH  =sum(I389:AJ389)   <- as written in AH5  (pattern 25 of 27 in this row)  fmt #,##0
        values: AH=5544150.56
    AI  =sum(I390:AJ390)   <- as written in AI5  (pattern 26 of 27 in this row)  fmt #,##0
        values: AI=190893409.4
    AJ  =sum(I391:AJ391)   <- as written in AJ5  (pattern 27 of 27 in this row)  fmt #,##0
        values: AJ=11158074.49
[6] A="Reach per ILC device and target population, by state" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chhattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[7] C="Calculation breakdown" | I="-Rows 10-13 calculate the expected number of people that will be reached per ILC device installed, assuming one device reaches one village. This figure is used in the calculations below to convert number of ILC device installations into an estimated number of people reached. -Row 14 is the yearly discount rate we apply to future benefits to account for "intertemporal" uncertainty (e.g., due to unf…"
[9] C="Expected number of people reached per ILC device by state"
[10]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E35)), Inputs!E35)   <- as written in E10  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F35   <- as written in F10  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=9554758, J=11978200, K=10799458, L=8866298, M=6120293, N=6801534, O=5398219, P=9118449, Q=12552782, R=7078787, S=1494278, T=14673332, U=1708721, V=230275, W=16630102, X=5009644, Y=263013, Z=3041314, AA=10116656, AB=451566, AC=651566, AD=133060, AE=369295, AF=3425723, AG=131880, AH=742498, AI=26622323, AJ=18420636
[11]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E36)), Inputs!E36)   <- as written in E11  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F36   <- as written in F11  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=18357, J=51416, K=43249, L=47274, M=29595, N=25243, O=10452, P=18152, Q=12525, R=1578, S=15030, T=40327, U=18066, V=5509, W=38903, X=19678, Y=378, Z=6713, AA=28333, AB=2551, AC=6493, AD=677, AE=1548, AF=11900, AG=439, AH=1176, AI=98455, AJ=39158
[12]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E37)), Inputs!E37)   <- as written in E12  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F37   <- as written in F12  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=3.5, J=4.6, K=5.1, L=4, M=4.5, N=4.4, O=3.5, P=4.6, Q=3.4, R=3.7, S=4.4, T=4.4, U=3.9, V=4, W=4.8, X=4.4, Y=3.9, Z=5, AA=4.4, AB=4.3, AC=4.9, AD=4, AE=3.6, AF=4.7, AG=3.5, AH=3.7, AI=5.2, AJ=4
[13] E="Number of people reached per ILC device" | F="#" | G="calc" | H="-"
    I:AJ  =(I10*I12)/I11   <- as written in I13  fmt #,##0
        values: I=1821.738465, J=1071.645402, K=1273.491544, L=750.2050176, M=930.6071465, N=1185.546472, O=1807.669967, P=2310.757239, Q=3407.541621, R=16597.91629, S=437.4466534, T=1600.978521, U=368.8703587, V=167.1991287, W=2051.885191, X=1120.156195, Y=2713.62619, Z=2265.242068, AA=1571.07565, AB=761.1657389, AC=491.710057, AD=786.1742984, AE=858.8255814, AF=1353.016647, AG=1051.43508, AH=2336.090646, AI=1406.084806, AJ=1881.672813
[14]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!C151)), Inputs!C151)   <- as written in E14  (pattern 1 of 3 in this row)
        values: E=#NAME?
    F:H  =Inputs!F151   <- as written in F14  (pattern 2 of 3 in this row)
        values: F=%, G=input, H=0.005
    I:AJ  =Inputs!I43   <- as written in I14  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[16] C="Expected program target population by state"
[17]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E38)), Inputs!E38)   <- as written in E17  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F38   <- as written in F17  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=38059344, J=60276827, K=58850320, L=38404882, M=31599953, N=33104480, O=20696907, P=43729964, Q=49290143, R=28895631, S=7198769, T=68633797, U=7559615, V=1334171, W=95065781, X=22630061, Y=1137274, Z=17782877, AA=44516534, AB=2424223, AC=3584484, AD=665884, AE=1880620, AF=18232210, AG=547938, AH=3256608, AI=168704222, AJ=80381657
[18]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E39)), Inputs!E39)   <- as written in E18  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F39   <- as written in F18  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.8998980563, J=0.7220294997, K=0.6648703855, L=0.35, M=0.5408156625, N=0.5841292533, O=0.5573853186, P=8.792521506e-05, Q=0.6611251301, R=0.179471569, S=0.5656947515, T=0.8150715888, U=0.03121504403, V=0.7640347905, W=0.2914846931, X=0.8464166469, Y=0, Z=0.7879113167, AA=0.6898064822, AB=0.6752017538, AC=0.5024662732, AD=0.8049805297, AE=0.9650107983, AF=0.4924844586, AG=0.886616544, AH=0.8675485681, AI=0.4035315297, AJ=0.05750035126
[19]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E40)), Inputs!E40)   <- as written in E19  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F40   <- as written in F19  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.0001019437425, J=0.1779705003, K=0.2351296145, L=0.55, M=0.3591843375, N=0.3158707467, O=0.3426146814, P=0.8999120748, Q=0.2388748699, R=0.720528431, S=0.3343052485, T=0.08492841115, U=0.868784956, V=0.1359652095, W=0.6085153069, X=0.05358335315, Y=0.9, Z=0.1120886833, AA=0.2101935178, AB=0.2247982462, AC=0.3975337268, AD=0.09501947026, AE=0, AF=0.4075155414, AG=0.013383456, AH=0.03245143194, AI=0.4964684703, AJ=0.8424996487
[20]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E41)), Inputs!E41)   <- as written in E20  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F41   <- as written in F20  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.698, J=0.4966, K=0.3902, L=0.6108, M=0.366, N=0.5041, O=1, P=1, Q=0.6768, R=0.4927, S=0.7762, T=0.7663, U=0.99, V=0.8104, W=0.9634, X=0.4781, Y=1, Z=1, AA=0.6857, AB=0.766, AC=0.5137, AD=0.8747, AE=0.7018, AF=1, AG=0.8538, AH=0.6369, AI=0.4763, AJ=0.3375
[21]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E42)), Inputs!E42)   <- as written in E21  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F42   <- as written in F21  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.8, J=0.85, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AD=0.9, AE=0.9, AF=0.9, AG=0.9, AH=0.9, AI=0.9, AJ=0.9
[22]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E43)), Inputs!E43)   <- as written in E22  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F43   <- as written in F22  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[23]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E47)), Inputs!E47)   <- as written in E23  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F47   <- as written in F23  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=2172035.524, J=2810967.631, K=2008176.143, L=1422852.795, M=873634.8313, N=1757015.203, O=798719.3175, P=227.1996332, Q=2910964.518, R=238731.163, S=521341.4319, T=4516146.5, U=20762.47568, V=96934.69834, W=3996312.297, X=1405483.45, Y=0, Z=1010260.481, AA=2916145.28, AB=205663.8142, AC=166927.4987, AD=61940.35383, AE=177378.6927, AF=870261.1891, AG=26249.92303, AH=280303.4198, AI=4026957.36, AJ=292653.0058
[24]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E48)), Inputs!E48)   <- as written in E24  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F48   <- as written in F24  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=-, I=246.0561267, J=692865.4793, K=710186.0642, L=2235911.535, M=580227.1825, N=950114.5524, O=490958.3288, P=2325381.782, Q=1051777.098, R=958439.2182, S=308094.0321, T=470571.1154, U=577866.4448, V=17250.19166, W=8342864.175, X=88975.70284, Y=25925.12325, Z=143720.1938, AA=888589.5546, AB=68472.66682, AC=132067.1938, AD=7311.406167, AE=0, AF=720114.0126, AG=396.2419742, AH=10485.00071, AI=4954401.858, AJ=4287974.754
[25] E="Maximum plausible target population for ILC devices installed at SVS sites" | F="#" | G="calc" | H="-"
    I:AJ  =I17*I18*I21*(1+$H$22)   <- as written in I25  fmt #,##0
        values: I=20549717.81, J=27745050.12, K=26411288.59, L=9073153.373, M=11535580.92, N=13052674.25, O=7786902.669, P=2595.35238, Q=21996192.74, R=3500512.358, S=2748806.442, T=37760484.13, U=159282.2577, V=688063.3158, W=18704398.5, X=12929260.74, Y=0, Z=9457647.772, AA=20727760.76, AB=1104866.744, AC=1215730.564, AD=361815.9672, AE=1225002.56, AF=6060879.048, AG=327922.3547, AH=1907054.285, AI=45952294.12, AJ=3119832.121
[26] E="Maximum plausible target population for ILC devices installed at MVS sites" | F="#" | G="calc" | H="-"
    I:AJ  =I17*I19*I21*(1+$H$22)   <- as written in I26  fmt #,##0
        values: I=2327.947179, J=6838779.372, K=9340280.811, L=14257812.44, M=7661390.524, N=7058297.352, O=4786468.334, P=26563357.78, Q=7947569.136, R=14053583.47, S=1624445.725, T=3934547.548, U=4433183.855, V=122445.5667, W=39048063.46, X=818501.3215, Y=690893.955, Z=1345450.006, AA=6316033.644, AB=367848.7281, AC=961843.4662, AD=42708.56283, AE=0, AF=5015188.527, AG=4949.980276, AH=71335.07518, AI=56535520.74, AJ=45712024.51
[27] E="Expected target population for ILC devices installed at SVS sites in Year 1" | F="#" | G="calc" | H="-"
    I:AJ  =min(I$17*I$18*I$20*I$21*(1+$H$22),I$25)   <- as written in I27  fmt #,##0
        values: I=14343703.03, J=13778191.89, K=10305684.81, L=5541882.08, M=4222022.618, N=6579853.089, O=7786902.669, P=2595.35238, Q=14887023.24, R=1724702.439, S=2133623.561, T=28935858.99, U=157689.4351, V=557606.5111, W=18019817.52, X=6181479.558, Y=0, Z=9457647.772, AA=14213025.55, AB=846327.9262, AC=624520.7906, AD=316480.4265, AE=859706.7967, AF=6060879.048, AG=279980.1065, AH=1214602.874, AI=21887077.69, AJ=1052943.341
[28] E="Expected target population for ILC devices installed at SVS sites in Year 2" | F="#" | G="calc" | H="-"
    I:AJ  =min(I27+I$23,I$25)   <- as written in I28  fmt #,##0
        values: I=16515738.56, J=16589159.52, K=12313860.95, L=6964734.875, M=5095657.449, N=8336868.291, O=7786902.669, P=2595.35238, Q=17797987.76, R=1963433.602, S=2654964.992, T=33452005.49, U=159282.2577, V=654541.2095, W=18704398.5, X=7586963.008, Y=0, Z=9457647.772, AA=17129170.83, AB=1051991.74, AC=791448.2893, AD=361815.9672, AE=1037085.489, AF=6060879.048, AG=306230.0295, AH=1494906.294, AI=25914035.05, AJ=1345596.347
[29] E="Expected target population for ILC devices installed at SVS sites in Year 3" | F="#" | G="calc" | H="-"
    I:AJ  =min(I28+I$23,I$25)   <- as written in I29  fmt #,##0
        values: I=18687774.08, J=19400127.15, K=14322037.09, L=8387587.67, M=5969292.281, N=10093883.49, O=7786902.669, P=2595.35238, Q=20708952.28, R=2202164.765, S=2748806.442, T=37760484.13, U=159282.2577, V=688063.3158, W=18704398.5, X=8992446.458, Y=0, Z=9457647.772, AA=20045316.11, AB=1104866.744, AC=958375.788, AD=361815.9672, AE=1214464.182, AF=6060879.048, AG=327922.3547, AH=1775209.714, AI=29940992.41, AJ=1638249.352
[30] E="Expected target population for ILC devices installed at SVS sites in Year 4" | F="#" | G="calc" | H="-"
    I:AJ  =min(I29+I$23,I$25)   <- as written in I30  fmt #,##0
        values: I=20549717.81, J=22211094.78, K=16330213.24, L=9073153.373, M=6842927.112, N=11850898.7, O=7786902.669, P=2595.35238, Q=21996192.74, R=2440895.928, S=2748806.442, T=37760484.13, U=159282.2577, V=688063.3158, W=18704398.5, X=10397929.91, Y=0, Z=9457647.772, AA=20727760.76, AB=1104866.744, AC=1125303.287, AD=361815.9672, AE=1225002.56, AF=6060879.048, AG=327922.3547, AH=1907054.285, AI=33967949.77, AJ=1930902.358
[31] E="Expected target population for ILC devices installed at SVS sites in Year 5 and beyond" | F="#" | G="calc" | H="-"
    I:AJ  =min(I30+I$23,I$25)   <- as written in I31  fmt #,##0
        values: I=20549717.81, J=25022062.41, K=18338389.38, L=9073153.373, M=7716561.943, N=13052674.25, O=7786902.669, P=2595.35238, Q=21996192.74, R=2679627.091, S=2748806.442, T=37760484.13, U=159282.2577, V=688063.3158, W=18704398.5, X=11803413.36, Y=0, Z=9457647.772, AA=20727760.76, AB=1104866.744, AC=1215730.564, AD=361815.9672, AE=1225002.56, AF=6060879.048, AG=327922.3547, AH=1907054.285, AI=37994907.13, AJ=2223555.364
[32] E="Expected target population for ILC devices installed at MVS sites in Year 1" | F="#" | G="calc" | H="-"
    I:AJ  =min(I$17*I19*I$20*I$21*(1+$H$22),I$26)   <- as written in I32  fmt #,##0
        values: I=1624.907131, J=3396137.836, K=3644577.573, L=8708671.84, M=2804068.932, N=3558087.695, O=4786468.334, P=26563357.78, Q=5378914.791, R=6924200.578, S=1260894.772, T=3015043.786, U=4388852.016, V=99229.88726, W=37618904.33, X=391325.4818, Y=690893.955, Z=1345450.006, AA=4330904.27, AB=281772.1258, AC=494098.9886, AD=37357.17991, AE=0, AF=5015188.527, AG=4226.29316, AH=45433.30938, AI=26927868.53, AJ=15427808.27
[33] E="Expected target population for ILC devices installed at MVS sites in Year 2" | F="#" | G="calc" | H="-"
    I:AJ  =min(I32+I$24,I$26)   <- as written in I33  fmt #,##0
        values: I=1870.963257, J=4089003.316, K=4354763.637, L=10944583.37, M=3384296.114, N=4508202.247, O=4786468.334, P=26563357.78, Q=6430691.889, R=7882639.796, S=1568988.804, T=3485614.902, U=4433183.855, V=116480.0789, W=39048063.46, X=480301.1846, Y=690893.955, Z=1345450.006, AA=5219493.824, AB=350244.7926, AC=626166.1824, AD=42708.56283, AE=0, AF=5015188.527, AG=4622.535134, AH=55918.31009, AI=31882270.39, AJ=19715783.03
[34] E="Expected target population for ILC devices installed at MVS sites in Year 3" | F="#" | G="calc" | H="-"
    I:AJ  =min(I33+I$24,I$26)   <- as written in I34  fmt #,##0
        values: I=2117.019384, J=4781868.795, K=5064949.701, L=13180494.91, M=3964523.297, N=5458316.8, O=4786468.334, P=26563357.78, Q=7482468.987, R=8841079.014, S=1624445.725, T=3934547.548, U=4433183.855, V=122445.5667, W=39048063.46, X=569276.8875, Y=690893.955, Z=1345450.006, AA=6108083.379, AB=367848.7281, AC=758233.3762, AD=42708.56283, AE=0, AF=5015188.527, AG=4949.980276, AH=66403.31079, AI=36836672.24, AJ=24003757.78
[35] E="Expected target population for ILC devices installed at MVS sites in Year 4" | F="#" | G="calc" | H="-"
    I:AJ  =min(I34+I$24,I$26)   <- as written in I35  fmt #,##0
        values: I=2327.947179, J=5474734.274, K=5775135.765, L=14257812.44, M=4544750.479, N=6408431.352, O=4786468.334, P=26563357.78, Q=7947569.136, R=9799518.233, S=1624445.725, T=3934547.548, U=4433183.855, V=122445.5667, W=39048063.46, X=658252.5903, Y=690893.955, Z=1345450.006, AA=6316033.644, AB=367848.7281, AC=890300.57, AD=42708.56283, AE=0, AF=5015188.527, AG=4949.980276, AH=71335.07518, AI=41791074.1, AJ=28291732.53
[36] E="Expected target population for ILC devices installed at MVS sites in Year 5 and beyond" | F="#" | G="calc" | H="-"
    I:AJ  =min(I35+I$24,I$26)   <- as written in I36  fmt #,##0
        values: I=2327.947179, J=6167599.754, K=6485321.829, L=14257812.44, M=5124977.662, N=7058297.352, O=4786468.334, P=26563357.78, Q=7947569.136, R=10757957.45, S=1624445.725, T=3934547.548, U=4433183.855, V=122445.5667, W=39048063.46, X=747228.2932, Y=690893.955, Z=1345450.006, AA=6316033.644, AB=367848.7281, AC=961843.4662, AD=42708.56283, AE=0, AF=5015188.527, AG=4949.980276, AH=71335.07518, AI=46745475.96, AJ=32579707.29
[38] A="Number of people reached in states where Evidence Action's program will operate during initial grant period, by year" | H="Year:"
    I:AJ  entered values: I=1, J=2, K=3, L=4, M=5, N=6, O=7, P=8, Q=9, R=10, S=11, T=12, U=13, V=14, W=15, X=16, Y=17, Z=18, AA=19, AB=20, AC=21, AD=22, AE=23, AF=24, AG=25, AH=26, AI=27, AJ=28
[39] C="Calculation breakdown" | I="-Rows 42-52 take the expected number of ILC devices Evidence Action told us it plans to install and maintain over the five-year grant period, adjust downwards for our expectation that the pace of scale-up may be slower than estimated by Evidence Action, and multiply device installations by number of people reached per device to calculate the expected number of people reached per year. We apply a p…"
[41] C="Expected reach with Evidence Action's support during and after grant period"
[42] E="Expected coverage of water treatment with Evidence Action support by end of year, Andhra Pradesh and Madhya Pradesh" | F="%" | G="input" | H="-" | S:AJ="-"
    I  =transpose(Inputs!H58:H61)   <- as written in I42  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.01
    J:L  entered values: J=0.05, K=0.15, L=0.3  fmt 0%
    M:R  =L42   <- as written in M42  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3
[43] E="Maximum plausible number of people reached by end of year, Andhra Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I  =max($I$42:$R$42)*I27   <- as written in I43  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=4303110.91
    J  =max($I$42:$R$42)*I28   <- as written in J43  (pattern 2 of 5 in this row)  fmt #,##0
        values: J=4954721.567
    K  =max($I$42:$R$42)*I29   <- as written in K43  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=5606332.224
    L  =max($I$42:$R$42)*I30   <- as written in L43  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=6164915.344
    M:R  =max($I$42:$R$42)*$I$31   <- as written in M43  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=6164915.344, N=6164915.344, O=6164915.344, P=6164915.344, Q=6164915.344, R=6164915.344
[44] E="Maximum plausible number of people reached by end of year, Madhya Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I  =max($I$42:$R$42)*J27   <- as written in I44  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=4133457.567
    J  =max($I$42:$R$42)*J28   <- as written in J44  (pattern 2 of 5 in this row)  fmt #,##0
        values: J=4976747.856
    K  =max($I$42:$R$42)*J29   <- as written in K44  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=5820038.145
    L  =max($I$42:$R$42)*J30   <- as written in L44  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=6663328.434
    M:R  =max($I$42:$R$42)*$J$31   <- as written in M44  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=7506618.724, N=7506618.724, O=7506618.724, P=7506618.724, Q=7506618.724, R=7506618.724
[45] E="Cumulative number of ILC device installations by end of year, Andhra Pradesh" | F="#" | G="input" | H="-" | N:AJ="-"
    I  =transpose(Inputs!I51:I55)   <- as written in I45  fmt #,##0
        values: I=98
    J:M  entered values: J=655, K=2136, L=4272, M=4272  fmt #,##0
[46] E="Cumulative number of ILC device installations by end of year, Madhya Pradesh" | F="#" | G="input" | H="-" | N:AJ="-"
    I  =transpose(Inputs!J51:J55)   <- as written in I46  fmt #,##0
        values: I=145
    J:M  entered values: J=1113, K=4612, L=9224, M=9224  fmt #,##0
[47]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E80)), Inputs!E80)   <- as written in E47  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F80   <- as written in F47  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[48]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E81)), Inputs!E81)   <- as written in E48  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H,J:AJ  =Inputs!F81   <- as written in F48  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.1, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
    I  EMPTY (no value, no formula)
[49] E="Cumulative number of ILC device installations by end of year, Andhra Pradesh, adjusted for slower scale-up than estimated by Evidence Action and persisting benefits after grant period" [note] | F="#" | G="calc" | H="-" | S:AJ="-"
    I:J  =I45   <- as written in I49  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=98, J=655
    K:L  =average(J45:K45)   <- as written in K49  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1395.5, L=3204
    M  =L49   <- as written in M49  (pattern 3 of 4 in this row)  fmt #,##0
        values: M=3204
    N:R  =($H$48/$H$47*$M49)+M49   <- as written in N49  (pattern 4 of 4 in this row)  fmt #,##0
        values: N=3139.92, O=3075.84, P=3011.76, Q=2947.68, R=2883.6
[50] E="Cumulative number of ILC device installations by end of year, Madhya Pradesh, adjusted for slower scale-up than estimated by Evidence Action and persisting benefits after grant period" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:J  =I46   <- as written in I50  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=145, J=1113
    K:L  =average(J46:K46)   <- as written in K50  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=2862.5, L=6918
    M  =L50   <- as written in M50  (pattern 3 of 4 in this row)  fmt #,##0
        values: M=6918
    N:R  =($H$48/$H$47*$M50)+M50   <- as written in N50  (pattern 4 of 4 in this row)  fmt #,##0
        values: N=6779.64, O=6641.28, P=6502.92, Q=6364.56, R=6226.2
[51] E="Number of people reached by end of year with Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =min(I49*$I$13,I43)   <- as written in I51  fmt #,##0
        values: I=178530.3696, J=1193238.695, K=2542236.028, L=5836850.042, M=5836850.042, N=5720113.041, O=5603376.04, P=5486639.039, Q=5369902.038, R=5253165.037
[52] E="Number of people reached by end of year with Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =min(I50*$J$13,I44)   <- as written in I52  fmt #,##0
        values: I=155388.5833, J=1192741.333, K=3067584.964, L=6663328.434, M=7413642.892, N=7265370.035, O=7117097.177, P=6968824.319, Q=6820551.461, R=6672278.603
[54] C="Expected reach without Evidence Action's support during and after grant period"
[55] E="Implied coverage of water treatment with Evidence Action support by end of year, Andhra Pradesh" | F="%" | G="calc" | H="-" | S:AJ="-"
    I  =I51/I27   <- as written in I55  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.01244660247
    J  =J51/I28   <- as written in J55  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.07224858219
    K  =K51/I29   <- as written in K55  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.1360373909
    L  =L51/I30   <- as written in L55  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.2840355325
    M  =M51/I31   <- as written in M55  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.2840355325
    N:R  =N51/$I$31   <- as written in N55  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.2783548218, O=0.2726741112, P=0.2669934005, Q=0.2613126899, R=0.2556319792
[56] E="Implied coverage of water treatment with Evidence Action support by end of year, Madhya Pradesh" | F="%" | G="calc" | H="-" | S:AJ="-"
    I  =I52/J27   <- as written in I56  (pattern 1 of 6 in this row)  fmt 0%
        values: I=0.01127786466
    J  =J52/J28   <- as written in J56  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.0718988404
    K  =K52/J29   <- as written in K56  (pattern 3 of 6 in this row)  fmt 0%
        values: K=0.1581218999
    L  =L52/J30   <- as written in L56  (pattern 4 of 6 in this row)  fmt 0%
        values: L=0.3
    M  =M52/J31   <- as written in M56  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0.2962842459
    N:R  =N52/$J$31   <- as written in N56  (pattern 6 of 6 in this row)  fmt 0%
        values: N=0.290358561, O=0.2844328761, P=0.2785071911, Q=0.2725815062, R=0.2666558213
[57] E="Expected coverage of water treatment without Evidence Action support by end of year, Andhra Pradesh" [note] | F="%" | G="input" | H="-"
    I  =transpose(Inputs!I124:I133)   <- as written in I57  fmt 0%
        values: I=0
    J:R  entered values: J=0, K=0.03, L=0.06, M=0.1, N=0.14, O=0.18, P=0.2, Q=0.22, R=0.24  fmt 0%
[58] E="Expected coverage of water treatment without Evidence Action support by end of year, Madhya Pradesh" [note] | F="%" | G="input" | H="-"
    I  =transpose(Inputs!J124:J133)   <- as written in I58  fmt 0%
        values: I=0
    J:R  entered values: J=0, K=0, L=0.01, M=0.06, N=0.11, O=0.17, P=0.2, Q=0.23, R=0.26  fmt 0%
[59] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E141)), Inputs!E141)   <- as written in E59  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H141   <- as written in H59  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2
[60] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E142)), Inputs!E142)   <- as written in E60  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H142   <- as written in H60  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5
[61] I:AJ="-"
    E:H  =Inputs!E123   <- as written in E61
        values: E=Maximum plausible coverage of water chlo…, F=%, G=input, H=0.8
[62] E="Expected coverage of water treatment without Evidence Action support by end of year, Andhra Pradesh, as a percentage of coverage with Evidence Action support" | F="%" | G="calc" | H="-" | S:AJ="-"
    I:R  =min($H$61,I57*(1+$H$59)/I55)   <- as written in I62  fmt 0%
        values: I=0, J=0, K=0.176422084, L=0.1689929411, M=0.2816549018, N=0.4023641454, O=0.5281029408, P=0.5992657484, Q=0.6735225912, R=0.751079738
[63] E="Expected coverage of water treatment without Evidence Action support by end of year, Madhya Pradesh, as a percentage of coverage with Evidence Action support" | F="%" | G="calc" | H="-" | S:AJ="-"
    I:R  =min($H$61,I58*(1+$H$60)/I56)   <- as written in I63  fmt 0%
        values: I=0, J=0, K=0, L=0.01666666667, M=0.101254118, N=0.1894209691, O=0.2988402789, P=0.3590571561, Q=0.4218921584, R=0.4875198275
[64] E="Number of people reached by end of year without Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I62*I51   <- as written in I64  fmt #,##0
        values: I=0, J=0, K=448506.5779, L=986386.455, M=1643977.425, N=2301568.395, O=2959159.365, P=3287954.85, Q=3616750.335, R=3945545.82
[65] E="Number of people reached by end of year without Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I63*I52   <- as written in I65  fmt #,##0
        values: I=0, J=0, K=0, L=111055.4739, M=750661.8724, N=1376213.433, O=2126875.305, P=2502206.241, Q=2877537.177, R=3252868.114
[67] C="Expected additional reach due to Evidence Action, contingent on success of Evidence Action's program"
[68] F="#" | G="feed" | H="-" | S:AJ="-"
    E,I:R  =E51   <- as written in E68
        values: E=Number of people reached by end of year …, I=178530.3696, J=1193238.695, K=2542236.028, L=5836850.042, M=5836850.042, N=5720113.041, O=5603376.04, P=5486639.039, Q=5369902.038, R=5253165.037
[69] E="Number of people reached by end of year with Evidence Action's support, Madhya Pradesh" | F="#" | G="feed" | H="-" | S:AJ="-"
    I:R  =I52   <- as written in I69  fmt #,##0
        values: I=155388.5833, J=1192741.333, K=3067584.964, L=6663328.434, M=7413642.892, N=7265370.035, O=7117097.177, P=6968824.319, Q=6820551.461, R=6672278.603
[70] F="#" | G="feed" | H="-" | S:AJ="-"
    E,I:R  =E64   <- as written in E70
        values: E=Number of people reached by end of year …, I=0, J=0, K=448506.5779, L=986386.455, M=1643977.425, N=2301568.395, O=2959159.365, P=3287954.85, Q=3616750.335, R=3945545.82
[71] F="#" | G="feed" | H="-" | S:AJ="-"
    E,I:R  =E65   <- as written in E71
        values: E=Number of people reached by end of year …, I=0, J=0, K=0, L=111055.4739, M=750661.8724, N=1376213.433, O=2126875.305, P=2502206.241, Q=2877537.177, R=3252868.114
[72] E="Number of additional people reached by end of year due to Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I68-I70   <- as written in I72  fmt #,##0
        values: I=178530.3696, J=1193238.695, K=2093729.45, L=4850463.586, M=4192872.616, N=3418544.646, O=2644216.675, P=2198684.189, Q=1753151.703, R=1307619.217
[73] E="Number of additional people reached by end of year due to Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I69-I71   <- as written in I73  fmt #,##0
        values: I=155388.5833, J=1192741.333, K=3067584.964, L=6552272.96, M=6662981.02, N=5889156.602, O=4990221.872, P=4466618.078, Q=3943014.284, R=3419410.49
[75] C="Expected additional reach due to Evidence Action, adjusted for success of Evidence Action's program and discount rate"
[76] E="Cumulative probability of program success by end of year, Andhra Pradesh" | F="#" | G="input" | H="-"
    I:J  =Inputs!$I$69   <- as written in I76  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.7, J=0.7
    K:O  =Inputs!$I$71   <- as written in K76  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.65, L=0.65, M=0.65, N=0.65, O=0.65
    P:R  =Inputs!$I$73   <- as written in P76  (pattern 3 of 3 in this row)  fmt 0%
        values: P=0.45, Q=0.45, R=0.45
[77] E="Cumulative probability of program success by end of year, Madhya Pradesh" | F="#" | G="input" | H="-"
    I:J  =Inputs!$J$69   <- as written in I77  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.6, J=0.6
    K:O  =Inputs!$J$71   <- as written in K77  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.55, L=0.55, M=0.55, N=0.55, O=0.55
    P:R  =Inputs!$J$73   <- as written in P77  (pattern 3 of 3 in this row)  fmt 0%
        values: P=0.3, Q=0.3, R=0.3
[78] E="Yearly adjustment factor for intertemporal uncertainty in people reached" | F="%" | G="calc" | H="-"
    I:R  =(1/(1+$H$14))^I38   <- as written in I78  fmt 0.0%
        values: I=0.9950248756, J=0.9900745031, K=0.9851487593, L=0.9802475217, M=0.9753706684, N=0.970518078, O=0.9656896298, P=0.9608852038, Q=0.9561046804, R=0.9513479407
[79] E="Adjusted number of additional people reached by end of year due to Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I72*I76*I$78   <- as written in I79  fmt #,##0
        values: I=124349.5111, J=826976.6453, K=1340712.73, L=3090525.691, M=2658243.228, N=2156543.596, O=1659770.204, P=950707.3973, Q=754288.447, R=559800.3823
[80] E="Adjusted number of additional people reached by end of year due to Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =I73*I77*I$78   <- as written in I80  fmt #,##0
        values: I=92769.30347, J=708541.6694, K=1662115.137, L=3532567.132, M=3574381.938, N=3143543.12, O=2650453.032, P=1287572.167, Q=1130980.323, R=975914.7383
[81] E="Adjusted number of additional people reached by end of year due to Evidence Action's support" | F="#" | G="calc" | H="-" | S:AJ="-"
    I:R  =sum(I79:I80)   <- as written in I81  fmt #,##0
        values: I=217118.8146, J=1535518.315, K=3002827.867, L=6623092.823, M=6232625.166, N=5300086.717, O=4310223.236, P=2238279.564, Q=1885268.77, R=1535715.121
[82] E="Adjustment factor for intertemporal uncertainty during and 5 years after grant period" | F="%" | G="calc" | I:AJ="-"
    H  =(sumproduct(I72:R72,I76:R76,I78:R78)+sumproduct(I73:R73,I77:R77,I78:R78))/(sumproduct(I72:R72,I76:R76)+sumproduct(I73:R73,I77:R77))   <- as written in H82  fmt 0%
        values: H=0.9726972221
[83] E="Probability of program success during grant period, Andhra Pradesh (prior to adjusting for intertemporal uncertainty)" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(I76:M76,I72:M72)   <- Google-only formula recovered from the export wrapper, as in H83; the stored result is all the export keeps  fmt 0%
        values: H=0.6554832009
[84] E="Probability of program success during grant period, Madhya Pradesh (prior to adjusting for intertemporal uncertainty)" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(I77:M77,I73:M73)   <- Google-only formula recovered from the export wrapper, as in H84; the stored result is all the export keeps  fmt 0%
        values: H=0.5538231873
[85] E="Probability of program success during grant period, Andhra Pradesh and Madhya Pradesh (prior to adjusting for intertemporal uncertainty)" | F="%" | G="calc" | I:AJ="-"
    H  =(sumproduct(I76:M76,I72:M72)+sumproduct(I77:M77,I73:M73))/sum(I72:M73)   <- as written in H85  fmt 0%
        values: H=0.596014846
[86] E="Probability of program success during and 5 years after grant period, Andhra Pradesh (prior to adjusting for intertemporal uncertainty)" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(I76:R76,I72:R72)   <- Google-only formula recovered from the export wrapper, as in H86; the stored result is all the export keeps  fmt 0%
        values: H=0.6087385985
[87] E="Probability of program success during and 5 years after grant period, Madhya Pradesh (prior to adjusting for intertemporal uncertainty)" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(I77:R77,I73:R73)   <- Google-only formula recovered from the export wrapper, as in H87; the stored result is all the export keeps  fmt 0%
        values: H=0.4783614798
[89] A="Number of people reached in states where Evidence Action's program would operate during follow-up grant period, by year" | H="Year:"
    I:AJ  entered values: I=1, J=2, K=3, L=4, M=5, N=6, O=7, P=8, Q=9, R=10, S=11, T=12, U=13, V=14, W=15, X=16, Y=17, Z=18, AA=19, AB=20, AC=21, AD=22, AE=23, AF=24, AG=25, AH=26, AI=27, AJ=28
[90] C="Calculation breakdown" | I="-Rows 93-105 take the expected number of ILC devices Evidence Action told us it plans to install and maintain over the 8-year grant period, adjust downwards for our expectation that the pace of scale-up may be slower than estimated by Evidence Action, and multiply device installations by number of people reached per device to calculate the expected number of people reached per year. We apply a pla…"
[92] C="Expected reach with Evidence Action's support during and after grant period"
[93] E="Expected coverage of water treatment with Evidence Action support by end of year, Andhra Pradesh and Madhya Pradesh" | F="%" | G="input" | H:L="-" | Z:AJ="-"
    M  =transpose(Inputs!H62:H63)   <- as written in M93  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.5
    N  entered values: N=0.72  fmt 0%
    O:Y  =N93   <- as written in O93  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.72, P=0.72, Q=0.72, R=0.72, S=0.72, T=0.72, U=0.72, V=0.72, W=0.72, X=0.72, Y=0.72
[94] E="Maximum plausible number of people reached by end of year, Andhra Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =max($M$93:$Y$93)*$I$31   <- as written in M94  fmt #,##0
        values: M=14795796.83, N=14795796.83, O=14795796.83, P=14795796.83, Q=14795796.83, R=14795796.83, S=14795796.83, T=14795796.83, U=14795796.83, V=14795796.83, W=14795796.83, X=14795796.83, Y=14795796.83
[95] E="Maximum plausible number of people reached by end of year, Madhya Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =max($M$93:$Y$93)*$J$31   <- as written in M95  fmt #,##0
        values: M=18015884.94, N=18015884.94, O=18015884.94, P=18015884.94, Q=18015884.94, R=18015884.94, S=18015884.94, T=18015884.94, U=18015884.94, V=18015884.94, W=18015884.94, X=18015884.94, Y=18015884.94
[96] E="Cumulative number of ILC device installations by end of year, Andhra Pradesh" | F="#" | G="input" | H:L="-" | U:AJ="-"
    M  =transpose(Inputs!I56:I57)   <- as written in M96  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=7120
    N  entered values: N=10253  fmt #,##0
    O:T  =N96   <- as written in O96  (pattern 2 of 2 in this row)  fmt #,##0
        values: O=10253, P=10253, Q=10253, R=10253, S=10253, T=10253
[97] E="Cumulative number of ILC device installations by end of year, Madhya Pradesh" | F="#" | G="input" | H:L="-" | U:AJ="-"
    M  =transpose(Inputs!J56:J57)   <- as written in M97  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=15373
    N  entered values: N=22138  fmt #,##0
    O:T  =N97   <- as written in O97  (pattern 2 of 2 in this row)  fmt #,##0
        values: O=22138, P=22138, Q=22138, R=22138, S=22138, T=22138
[98]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E80)), Inputs!E80)   <- as written in E98  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F80   <- as written in F98  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[99]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E82)), Inputs!E82)   <- as written in E99  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F82   <- as written in F99  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[100] E="Cumulative number of ILC device installations by end of year, Andhra Pradesh, adjusted for slower scale-up than estimated by Evidence Action and persisting benefits after grant period" [note] | F="#" | G="calc" | H="-" | Z:AJ="-"
    I:L  =I96   <- as written in I100  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-
    M  =M45   <- as written in M100  (pattern 2 of 4 in this row)  fmt #,##0
        values: M=4272
    N:T  =M96   <- as written in N100  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=7120, O=10253, P=10253, Q=10253, R=10253, S=10253, T=10253
    U:Y  =($H$99/$H$98*$T100)+T100   <- as written in U100  (pattern 4 of 4 in this row)  fmt #,##0
        values: U=9842.88, V=9432.76, W=9022.64, X=8612.52, Y=8202.4
[101] E="Cumulative number of ILC device installations by end of year, Madhya Pradesh, adjusted for slower scale-up than estimated by Evidence Action and persisting benefits after grant period" | F="#" | G="calc" | H="-" | Z:AJ="-"
    I:L  =I97   <- as written in I101  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-
    M  =M46   <- as written in M101  (pattern 2 of 4 in this row)  fmt #,##0
        values: M=9224
    N:T  =M97   <- as written in N101  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=15373, O=22138, P=22138, Q=22138, R=22138, S=22138, T=22138
    U:Y  =($H$99/$H$98*$T101)+T101   <- as written in U101  (pattern 4 of 4 in this row)  fmt #,##0
        values: U=21252.48, V=20366.96, W=19481.44, X=18595.92, Y=17710.4
[102] E="Number of people reached by end of year with Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H="-" | Z:AJ="-"
    I:L  =I100   <- as written in I102  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-
    M:Y  =min(M100*$I$13,M94)   <- as written in M102  (pattern 2 of 2 in this row)  fmt #,##0
        values: M=7782466.722, N=12970777.87, O=14795796.83, P=14795796.83, Q=14795796.83, R=14795796.83, S=14795796.83, T=14795796.83, U=14795796.83, V=14795796.83, W=14795796.83, X=14795796.83, Y=14795796.83
[103] E="Number of people reached by end of year with Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H="-" | Z:AJ="-"
    I:L  =I101   <- as written in I103  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-
    M:Y  =min(M101*$J$13,M95)   <- as written in M103  (pattern 2 of 2 in this row)  fmt #,##0
        values: M=9884857.19, N=16474404.77, O=18015884.94, P=18015884.94, Q=18015884.94, R=18015884.94, S=18015884.94, T=18015884.94, U=18015884.94, V=18015884.94, W=18015884.94, X=18015884.94, Y=18015884.94
[105] C="Expected reach without Evidence Action's support during and after grant period"
[106] E="Implied coverage of water treatment with Evidence Action support by end of year, Andhra Pradesh" | F="%" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M102/$I$31   <- as written in M106  fmt 0%
        values: M=0.3787140433, N=0.6311900722, O=0.72, P=0.72, Q=0.72, R=0.72, S=0.72, T=0.72, U=0.72, V=0.72, W=0.72, X=0.72, Y=0.72
[107] E="Implied coverage of water treatment with Evidence Action support by end of year, Madhya Pradesh" | F="%" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M103/$J$31   <- as written in M107  fmt 0%
        values: M=0.3950456612, N=0.6583951593, O=0.72, P=0.72, Q=0.72, R=0.72, S=0.72, T=0.72, U=0.72, V=0.72, W=0.72, X=0.72, Y=0.72
[108] E="Expected coverage of water treatment without Evidence Action support by end of year, Andhra Pradesh" | F="%" | G="feed" | H="-"
    M  =transpose(Inputs!I128:I140)   <- as written in M108  fmt 0%
        values: M=0.1
    N:Y  entered values: N=0.14, O=0.18, P=0.2, Q=0.22, R=0.24, S=0.26, T=0.28, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3  fmt 0%
[109] E="Expected coverage of water treatment without Evidence Action support by end of year, Madhya Pradesh" | F="%" | G="feed" | H="-"
    M  =transpose(Inputs!J128:J140)   <- as written in M109  fmt 0%
        values: M=0.06
    N:Y  entered values: N=0.11, O=0.17, P=0.2, Q=0.23, R=0.26, S=0.29, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3  fmt 0%
[110] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E141)), Inputs!E141)   <- as written in E110  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H141   <- as written in H110  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2
[111] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E142)), Inputs!E142)   <- as written in E111  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H142   <- as written in H111  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5
[112] I:AK="-"
    E:H  =Inputs!E123   <- as written in E112
        values: E=Maximum plausible coverage of water chlo…, F=%, G=input, H=0.8
[113] E="Expected coverage of water treatment without Evidence Action support by end of year, Andhra Pradesh, as a percentage of coverage with Evidence Action support" | F="%" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =min($H$112,M108*(1+$H$110)/M106)   <- as written in M113  fmt 0%
        values: M=0.2112411763, N=0.1774425881, O=0.2, P=0.2222222222, Q=0.2444444444, R=0.2666666667, S=0.2888888889, T=0.3111111111, U=0.3333333333, V=0.3333333333, W=0.3333333333, X=0.3333333333, Y=0.3333333333
[114] E="Expected coverage of water treatment without Evidence Action support by end of year, Madhya Pradesh, as a percentage of coverage with Evidence Action support" | F="%" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =min($H$112,M109*(1+$H$111)/M107)   <- as written in M114  fmt 0%
        values: M=0.07594058851, N=0.08353645865, O=0.1180555556, P=0.1388888889, Q=0.1597222222, R=0.1805555556, S=0.2013888889, T=0.2083333333, U=0.2083333333, V=0.2083333333, W=0.2083333333, X=0.2083333333, Y=0.2083333333
[115] E="Number of people reached by end of year without Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M113*M102   <- as written in M115  fmt #,##0
        values: M=1643977.425, N=2301568.395, O=2959159.365, P=3287954.85, Q=3616750.335, R=3945545.82, S=4274341.305, T=4603136.79, U=4931932.275, V=4931932.275, W=4931932.275, X=4931932.275, Y=4931932.275
[116] E="Number of people reached by end of year without Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M114*M103   <- as written in M116  fmt #,##0
        values: M=750661.8724, N=1376213.433, O=2126875.305, P=2502206.241, Q=2877537.177, R=3252868.114, S=3628199.05, T=3753309.362, U=3753309.362, V=3753309.362, W=3753309.362, X=3753309.362, Y=3753309.362
[118] C="Expected additional reach due to Evidence Action"
[119] E="Number of additional people reached by end of year with Evidence Action's support due to initial grant, Andhra Pradesh" | F="#" | G="feed" | H:L="-" | W:AJ="-"
    M:R  =M72   <- as written in M119  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=4192872.616, N=3418544.646, O=2644216.675, P=2198684.189, Q=1753151.703, R=1307619.217
    S:V  =S68   <- as written in S119  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=-, T=-, U=-, V=-
[120] E="Number of additional people reached by end of year with Evidence Action's support due to initial grant, Madhya Pradesh" | F="#" | G="feed" | H:L="-" | W:AJ="-"
    M:R  =M73   <- as written in M120  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=6662981.02, N=5889156.602, O=4990221.872, P=4466618.078, Q=3943014.284, R=3419410.49
    S:V  =S69   <- as written in S120  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=-, T=-, U=-, V=-
[121] E="Number of additional people reached by end of year due to Evidence Action's support, Andhra Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:R  =M102-M119-M115   <- as written in M121  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=1945616.681, N=7250664.829, O=9192420.785, P=9309157.786, Q=9425894.787, R=9542631.788
    S:Y  =S102-S115   <- as written in S121  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=10521455.52, T=10192660.04, U=9863864.55, V=9863864.55, W=9863864.55, X=9863864.55, Y=9863864.55
[122] E="Number of additional people reached by end of year due to Evidence Action's support, Madhya Pradesh" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:R  =M103-M120-M116   <- as written in M122  (pattern 1 of 2 in this row)  fmt #,##0
        values: M=2471214.297, N=9209034.734, O=10898787.76, P=11047060.62, Q=11195333.48, R=11343606.33
    S:Y  =S103-S116   <- as written in S122  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=14387685.89, T=14262575.57, U=14262575.57, V=14262575.57, W=14262575.57, X=14262575.57, Y=14262575.57
[124] C="Expected additional reach due to Evidence Action, adjusted for success of Evidence Action's program and discount rate"
[125] E="Cumulative probability of program success by end of year, Andhra Pradesh" | F="#" | G="input" | H:L="-" | Z:AJ="-"
    M:O  =Inputs!$I$70   <- as written in M125  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.95, N=0.95, O=0.95
    P:Y  =Inputs!$I$74   <- as written in P125  (pattern 2 of 2 in this row)  fmt 0%
        values: P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75
[126] E="Cumulative probability of program success by end of year, Madhya Pradesh" | F="#" | G="input" | H:L="-" | Z:AJ="-"
    M:O  =Inputs!$J$70   <- as written in M126  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.95, N=0.95, O=0.95
    P:Y  =Inputs!$J$74   <- as written in P126  (pattern 2 of 2 in this row)  fmt 0%
        values: P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7
[127] E="Yearly adjustment factor for intertemporal uncertainty in people reached" | F="%" | G="feed" | H:L="-" | Z:AJ="-"
    M:Y  =(1/(1+$H$14))^M38   <- as written in M127  fmt 0.0%
        values: M=0.9753706684, N=0.970518078, O=0.9656896298, P=0.9608852038, Q=0.9561046804, R=0.9513479407, S=0.9466148664, T=0.9419053397, U=0.9372192434, V=0.9325564611, W=0.9279168768, X=0.9233003749, Y=0.9187068407
[128] E="Number of additional people reached by end of year due to Evidence Action's support, Andhra Pradesh, adjusted for risk that Evidence Action's program is discontinued" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M121*M125*M$127   <- as written in M128  fmt #,##0
        values: M=1802812.57, N=6685056.229, O=8433174.154, P=6708773.982, Q=6759106.592, R=6808772.325, S=7469824.658, T=7200390.684, U=6933452.753, V=6898957.964, W=6864634.79, X=6830482.378, Y=6796499.878
[129] E="Number of additional people reached by end of year due to Evidence Action's support, Madhya Pradesh, adjusted for risk that Evidence Action's program is discontinued" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =M122*M126*M$127   <- as written in M129  fmt #,##0
        values: M=2289832.444, N=8490657.955, O=9998604.001, P=7430469.965, Q=7492737.514, R=7554201.568, S=9533718.147, T=9403797.264, U=9357012.203, V=9310459.903, W=9264139.207, X=9218048.962, Y=9172188.022
[130] E="Total number of additional people reached by end of year due to Evidence Action's support, adjusted for risk that Evidence Action's program is discontinued" | F="#" | G="calc" | H:L="-" | Z:AJ="-"
    M:Y  =sum(M128:M129)   <- as written in M130  fmt #,##0
        values: M=4092645.014, N=15175714.18, O=18431778.16, P=14139243.95, Q=14251844.11, R=14362973.89, S=17003542.81, T=16604187.95, U=16290464.96, V=16209417.87, W=16128774, X=16048531.34, Y=15968687.9
[131] E="Adjustment factor for intertemporal uncertainty during and 5 years after grant period" | F="%" | G="calc" | Z:AJ="-"
    H  =(sumproduct(M125:Y125,M121:Y121,M127:Y127)+sumproduct(M126:Y126,M122:Y122,M127:Y127))/(sumproduct(M125:Y125,M121:Y121)+sumproduct(M126:Y126,M122:Y122))   <- as written in H131  fmt 0%
        values: H=0.9445549283
[132] E="Probability of program success during and 5 years after grant period, Andhra Pradesh" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(M125:Y125,M121:Y121)   <- Google-only formula recovered from the export wrapper, as in H132; the stored result is all the export keeps  fmt 0%
        values: H=0.7815145328
[133] E="Probability of program success during and 5 years after grant period, Madhya Pradesh" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(M126:Y126,M122:Y122)   <- Google-only formula recovered from the export wrapper, as in H133; the stored result is all the export keeps  fmt 0%
        values: H=0.7361546476
[135] A="Number of people reached in states where Evidence Action's program will have an indirect impact on coverage of water treatment, by year" | H="Year:"
    I:AJ  entered values: I=1, J=2, K=3, L=4, M=5, N=6, O=7, P=8, Q=9, R=10, S=11, T=12, U=13, V=14, W=15, X=16, Y=17, Z=18, AA=19, AB=20, AC=21, AD=22, AE=23, AF=24, AG=25, AH=26, AI=27, AJ=28
[136] C="Calculation breakdown" | I="-Rows 139-190 present the expected target population per year for ILC devices installed at SVS sites and MVS sites (calculated in rows 27-36) in the 26 Indian states beyond Andhra Pradesh and Madhya Pradesh where we expect Evidence Action's program could have an indirect impact. -Rows 193-209 present the estimated percentage point increase in ILC coverage that we would expect per year due to the i…"
[138] C="Expected target population for Evidence Action's indirect impact during and after grant period"
[139] E="Expected target population for ILC devices installed at SVS sites, Rajasthan" | U:AJ="-"
    I  =transpose(K27:K31)   <- as written in I139  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=10305684.81
    J:M  entered values: J=12313860.95, K=14322037.09, L=16330213.24, M=18338389.38  fmt #,##0
    N:T  =M139   <- as written in N139  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=18338389.38, O=18338389.38, P=18338389.38, Q=18338389.38, R=18338389.38, S=18338389.38, T=18338389.38
[140] E="Expected target population for ILC devices installed at SVS sites, Odisha" | U:AJ="-"
    I  =transpose(L27:L31)   <- as written in I140  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5541882.08
    J:M  entered values: J=6964734.875, K=8387587.67, L=9073153.373, M=9073153.373  fmt #,##0
    N:T  =M140   <- as written in N140  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=9073153.373, O=9073153.373, P=9073153.373, Q=9073153.373, R=9073153.373, S=9073153.373, T=9073153.373
[141] E="Expected target population for ILC devices installed at SVS sites, Jharkhand" | U:AJ="-"
    I  =transpose(M27:M31)   <- as written in I141  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4222022.618
    J:M  entered values: J=5095657.449, K=5969292.281, L=6842927.112, M=7716561.943  fmt #,##0
    N:T  =M141   <- as written in N141  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=7716561.943, O=7716561.943, P=7716561.943, Q=7716561.943, R=7716561.943, S=7716561.943, T=7716561.943
[142] E="Expected target population for ILC devices installed at SVS sites, Assam" | U:AJ="-"
    I  =transpose(N27:N31)   <- as written in I142  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6579853.089
    J:M  entered values: J=8336868.291, K=10093883.49, L=11850898.7, M=13052674.25  fmt #,##0
    N:T  =M142   <- as written in N142  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=13052674.25, O=13052674.25, P=13052674.25, Q=13052674.25, R=13052674.25, S=13052674.25, T=13052674.25
[143] E="Expected target population for ILC devices installed at SVS sites, Telangana" | U:AJ="-"
    I  =transpose(O27:O31)   <- as written in I143  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=7786902.669
    J:M  entered values: J=7786902.669, K=7786902.669, L=7786902.669, M=7786902.669  fmt #,##0
    N:T  =M143   <- as written in N143  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=7786902.669, O=7786902.669, P=7786902.669, Q=7786902.669, R=7786902.669, S=7786902.669, T=7786902.669
[144] E="Expected target population for ILC devices installed at SVS sites, Gujarat" | U:AJ="-"
    I  =transpose(P27:P31)   <- as written in I144  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2595.35238
    J:M  entered values: J=2595.35238, K=2595.35238, L=2595.35238, M=2595.35238  fmt #,##0
    N:T  =M144   <- as written in N144  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=2595.35238, O=2595.35238, P=2595.35238, Q=2595.35238, R=2595.35238, S=2595.35238, T=2595.35238
[145] E="Expected target population for ILC devices installed at SVS sites, Tamil Nadu" | U:AJ="-"
    I  =transpose(Q27:Q31)   <- as written in I145  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=14887023.24
    J:M  entered values: J=17797987.76, K=20708952.28, L=21996192.74, M=21996192.74  fmt #,##0
    N:T  =M145   <- as written in N145  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=21996192.74, O=21996192.74, P=21996192.74, Q=21996192.74, R=21996192.74, S=21996192.74, T=21996192.74
[146] E="Expected target population for ILC devices installed at SVS sites, Kerala" | U:AJ="-"
    I  =transpose(R27:R31)   <- as written in I146  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1724702.439
    J:M  entered values: J=1963433.602, K=2202164.765, L=2440895.928, M=2679627.091  fmt #,##0
    N:T  =M146   <- as written in N146  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=2679627.091, O=2679627.091, P=2679627.091, Q=2679627.091, R=2679627.091, S=2679627.091, T=2679627.091
[147] E="Expected target population for ILC devices installed at SVS sites, Uttarakhand" | U:AJ="-"
    I  =transpose(S27:S31)   <- as written in I147  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2133623.561
    J:M  entered values: J=2654964.992, K=2748806.442, L=2748806.442, M=2748806.442  fmt #,##0
    N:T  =M147   <- as written in N147  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=2748806.442, O=2748806.442, P=2748806.442, Q=2748806.442, R=2748806.442, S=2748806.442, T=2748806.442
[148] E="Expected target population for ILC devices installed at SVS sites, Maharashtra" | U:AJ="-"
    I  =transpose(T27:T31)   <- as written in I148  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=28935858.99
    J:M  entered values: J=33452005.49, K=37760484.13, L=37760484.13, M=37760484.13  fmt #,##0
    N:T  =M148   <- as written in N148  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=37760484.13, O=37760484.13, P=37760484.13, Q=37760484.13, R=37760484.13, S=37760484.13, T=37760484.13
[149] E="Expected target population for ILC devices installed at SVS sites, Himachal Pradesh" | U:AJ="-"
    I  =transpose(U27:U31)   <- as written in I149  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=157689.4351
    J:M  entered values: J=159282.2577, K=159282.2577, L=159282.2577, M=159282.2577  fmt #,##0
    N:T  =M149   <- as written in N149  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=159282.2577, O=159282.2577, P=159282.2577, Q=159282.2577, R=159282.2577, S=159282.2577, T=159282.2577
[150] E="Expected target population for ILC devices installed at SVS sites, Arunachal Pradesh" | U:AJ="-"
    I  =transpose(V27:V31)   <- as written in I150  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=557606.5111
    J:M  entered values: J=654541.2095, K=688063.3158, L=688063.3158, M=688063.3158  fmt #,##0
    N:T  =M150   <- as written in N150  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=688063.3158, O=688063.3158, P=688063.3158, Q=688063.3158, R=688063.3158, S=688063.3158, T=688063.3158
[151] E="Expected target population for ILC devices installed at SVS sites, Bihar" | U:AJ="-"
    I  =transpose(W27:W31)   <- as written in I151  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=18019817.52
    J:M  entered values: J=18704398.5, K=18704398.5, L=18704398.5, M=18704398.5  fmt #,##0
    N:T  =M151   <- as written in N151  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=18704398.5, O=18704398.5, P=18704398.5, Q=18704398.5, R=18704398.5, S=18704398.5, T=18704398.5
[152] E="Expected target population for ILC devices installed at SVS sites, Chhattisgarh" | U:AJ="-"
    I  =transpose(X27:X31)   <- as written in I152  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6181479.558
    J:M  entered values: J=7586963.008, K=8992446.458, L=10397929.91, M=11803413.36  fmt #,##0
    N:T  =M152   <- as written in N152  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=11803413.36, O=11803413.36, P=11803413.36, Q=11803413.36, R=11803413.36, S=11803413.36, T=11803413.36
[153] E="Expected target population for ILC devices installed at SVS sites, Goa" | U:AJ="-"
    I  =transpose(Y27:Y31)   <- as written in I153  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0
    J:M  entered values: J=0, K=0, L=0, M=0  fmt #,##0
    N:T  =M153   <- as written in N153  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[154] E="Expected target population for ILC devices installed at SVS sites, Haryana" | U:AJ="-"
    I  =transpose(Z27:Z31)   <- as written in I154  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=9457647.772
    J:M  entered values: J=9457647.772, K=9457647.772, L=9457647.772, M=9457647.772  fmt #,##0
    N:T  =M154   <- as written in N154  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=9457647.772, O=9457647.772, P=9457647.772, Q=9457647.772, R=9457647.772, S=9457647.772, T=9457647.772
[155] E="Expected target population for ILC devices installed at SVS sites, Karnataka" | U:AJ="-"
    I  =transpose(AA27:AA31)   <- as written in I155  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=14213025.55
    J:M  entered values: J=17129170.83, K=20045316.11, L=20727760.76, M=20727760.76  fmt #,##0
    N:T  =M155   <- as written in N155  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=20727760.76, O=20727760.76, P=20727760.76, Q=20727760.76, R=20727760.76, S=20727760.76, T=20727760.76
[156] E="Expected target population for ILC devices installed at SVS sites, Manipur" | U:AJ="-"
    I  =transpose(AB27:AB31)   <- as written in I156  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=846327.9262
    J:M  entered values: J=1051991.74, K=1104866.744, L=1104866.744, M=1104866.744  fmt #,##0
    N:T  =M156   <- as written in N156  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1104866.744, O=1104866.744, P=1104866.744, Q=1104866.744, R=1104866.744, S=1104866.744, T=1104866.744
[157] E="Expected target population for ILC devices installed at SVS sites, Meghalaya" | U:AJ="-"
    I  =transpose(AC27:AC31)   <- as written in I157  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=624520.7906
    J:M  entered values: J=791448.2893, K=958375.788, L=1125303.287, M=1215730.564  fmt #,##0
    N:T  =M157   <- as written in N157  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1215730.564, O=1215730.564, P=1215730.564, Q=1215730.564, R=1215730.564, S=1215730.564, T=1215730.564
[158] E="Expected target population for ILC devices installed at SVS sites, Mizoram" | U:AJ="-"
    I  =transpose(AD27:AD31)   <- as written in I158  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=316480.4265
    J:M  entered values: J=361815.9672, K=361815.9672, L=361815.9672, M=361815.9672  fmt #,##0
    N:T  =M158   <- as written in N158  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=361815.9672, O=361815.9672, P=361815.9672, Q=361815.9672, R=361815.9672, S=361815.9672, T=361815.9672
[159] E="Expected target population for ILC devices installed at SVS sites, Nagaland" | U:AJ="-"
    I  =transpose(AE27:AE31)   <- as written in I159  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=859706.7967
    J:M  entered values: J=1037085.489, K=1214464.182, L=1225002.56, M=1225002.56  fmt #,##0
    N:T  =M159   <- as written in N159  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1225002.56, O=1225002.56, P=1225002.56, Q=1225002.56, R=1225002.56, S=1225002.56, T=1225002.56
[160] E="Expected target population for ILC devices installed at SVS sites, Punjab" | U:AJ="-"
    I  =transpose(AF27:AF31)   <- as written in I160  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6060879.048
    J:M  entered values: J=6060879.048, K=6060879.048, L=6060879.048, M=6060879.048  fmt #,##0
    N:T  =M160   <- as written in N160  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=6060879.048, O=6060879.048, P=6060879.048, Q=6060879.048, R=6060879.048, S=6060879.048, T=6060879.048
[161] E="Expected target population for ILC devices installed at SVS sites, Sikkim" | U:AJ="-"
    I  =transpose(AG27:AG31)   <- as written in I161  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=279980.1065
    J:M  entered values: J=306230.0295, K=327922.3547, L=327922.3547, M=327922.3547  fmt #,##0
    N:T  =M161   <- as written in N161  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=327922.3547, O=327922.3547, P=327922.3547, Q=327922.3547, R=327922.3547, S=327922.3547, T=327922.3547
[162] E="Expected target population for ILC devices installed at SVS sites, Tripura" | U:AJ="-"
    I  =transpose(AH27:AH31)   <- as written in I162  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1214602.874
    J:M  entered values: J=1494906.294, K=1775209.714, L=1907054.285, M=1907054.285  fmt #,##0
    N:T  =M162   <- as written in N162  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1907054.285, O=1907054.285, P=1907054.285, Q=1907054.285, R=1907054.285, S=1907054.285, T=1907054.285
[163] E="Expected target population for ILC devices installed at SVS sites, Uttar Pradesh" | U:AJ="-"
    I  =transpose(AI27:AI31)   <- as written in I163  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=21887077.69
    J:M  entered values: J=25914035.05, K=29940992.41, L=33967949.77, M=37994907.13  fmt #,##0
    N:T  =M163   <- as written in N163  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=37994907.13, O=37994907.13, P=37994907.13, Q=37994907.13, R=37994907.13, S=37994907.13, T=37994907.13
[164] E="Expected target population for ILC devices installed at SVS sites, West Bengal" | U:AJ="-"
    I  =transpose(AJ27:AJ31)   <- as written in I164  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1052943.341
    J:M  entered values: J=1345596.347, K=1638249.352, L=1930902.358, M=2223555.364  fmt #,##0
    N:T  =M164   <- as written in N164  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=2223555.364, O=2223555.364, P=2223555.364, Q=2223555.364, R=2223555.364, S=2223555.364, T=2223555.364
[165] E="Expected target population for ILC devices installed at MVS sites, Rajasthan" | U:AJ="-"
    I  =transpose(K32:K36)   <- as written in I165  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=3644577.573
    J:M  entered values: J=4354763.637, K=5064949.701, L=5775135.765, M=6485321.829  fmt #,##0
    N:T  =M165   <- as written in N165  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=6485321.829, O=6485321.829, P=6485321.829, Q=6485321.829, R=6485321.829, S=6485321.829, T=6485321.829
[166] E="Expected target population for ILC devices installed at MVS sites, Odisha" | U:AJ="-"
    I  =transpose(L32:L36)   <- as written in I166  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=8708671.84
    J:M  entered values: J=10944583.37, K=13180494.91, L=14257812.44, M=14257812.44  fmt #,##0
    N:T  =M166   <- as written in N166  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=14257812.44, O=14257812.44, P=14257812.44, Q=14257812.44, R=14257812.44, S=14257812.44, T=14257812.44
[167] E="Expected target population for ILC devices installed at MVS sites, Jharkhand" | U:AJ="-"
    I  =transpose(M32:M36)   <- as written in I167  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2804068.932
    J:M  entered values: J=3384296.114, K=3964523.297, L=4544750.479, M=5124977.662  fmt #,##0
    N:T  =M167   <- as written in N167  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=5124977.662, O=5124977.662, P=5124977.662, Q=5124977.662, R=5124977.662, S=5124977.662, T=5124977.662
[168] E="Expected target population for ILC devices installed at MVS sites, Assam" | U:AJ="-"
    I  =transpose(N32:N36)   <- as written in I168  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=3558087.695
    J:M  entered values: J=4508202.247, K=5458316.8, L=6408431.352, M=7058297.352  fmt #,##0
    N:T  =M168   <- as written in N168  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=7058297.352, O=7058297.352, P=7058297.352, Q=7058297.352, R=7058297.352, S=7058297.352, T=7058297.352
[169] E="Expected target population for ILC devices installed at MVS sites, Telangana" | U:AJ="-"
    I  =transpose(O32:O36)   <- as written in I169  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4786468.334
    J:M  entered values: J=4786468.334, K=4786468.334, L=4786468.334, M=4786468.334  fmt #,##0
    N:T  =M169   <- as written in N169  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=4786468.334, O=4786468.334, P=4786468.334, Q=4786468.334, R=4786468.334, S=4786468.334, T=4786468.334
[170] E="Expected target population for ILC devices installed at MVS sites, Gujarat" | U:AJ="-"
    I  =transpose(P32:P36)   <- as written in I170  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=26563357.78
    J:M  entered values: J=26563357.78, K=26563357.78, L=26563357.78, M=26563357.78  fmt #,##0
    N:T  =M170   <- as written in N170  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=26563357.78, O=26563357.78, P=26563357.78, Q=26563357.78, R=26563357.78, S=26563357.78, T=26563357.78
[171] E="Expected target population for ILC devices installed at MVS sites, Tamil Nadu" | U:AJ="-"
    I  =transpose(Q32:Q36)   <- as written in I171  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5378914.791
    J:M  entered values: J=6430691.889, K=7482468.987, L=7947569.136, M=7947569.136  fmt #,##0
    N:T  =M171   <- as written in N171  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=7947569.136, O=7947569.136, P=7947569.136, Q=7947569.136, R=7947569.136, S=7947569.136, T=7947569.136
[172] E="Expected target population for ILC devices installed at MVS sites, Kerala" | U:AJ="-"
    I  =transpose(R32:R36)   <- as written in I172  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=6924200.578
    J:M  entered values: J=7882639.796, K=8841079.014, L=9799518.233, M=10757957.45  fmt #,##0
    N:T  =M172   <- as written in N172  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=10757957.45, O=10757957.45, P=10757957.45, Q=10757957.45, R=10757957.45, S=10757957.45, T=10757957.45
[173] E="Expected target population for ILC devices installed at MVS sites, Uttarakhand" | U:AJ="-"
    I  =transpose(S32:S36)   <- as written in I173  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1260894.772
    J:M  entered values: J=1568988.804, K=1624445.725, L=1624445.725, M=1624445.725  fmt #,##0
    N:T  =M173   <- as written in N173  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1624445.725, O=1624445.725, P=1624445.725, Q=1624445.725, R=1624445.725, S=1624445.725, T=1624445.725
[174] E="Expected target population for ILC devices installed at MVS sites, Maharashtra" | U:AJ="-"
    I  =transpose(T32:T36)   <- as written in I174  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=3015043.786
    J:M  entered values: J=3485614.902, K=3934547.548, L=3934547.548, M=3934547.548  fmt #,##0
    N:T  =M174   <- as written in N174  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=3934547.548, O=3934547.548, P=3934547.548, Q=3934547.548, R=3934547.548, S=3934547.548, T=3934547.548
[175] E="Expected target population for ILC devices installed at MVS sites, Himachal Pradesh" | U:AJ="-"
    I  =transpose(U32:U36)   <- as written in I175  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4388852.016
    J:M  entered values: J=4433183.855, K=4433183.855, L=4433183.855, M=4433183.855  fmt #,##0
    N:T  =M175   <- as written in N175  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=4433183.855, O=4433183.855, P=4433183.855, Q=4433183.855, R=4433183.855, S=4433183.855, T=4433183.855
[176] E="Expected target population for ILC devices installed at MVS sites, Arunachal Pradesh" | U:AJ="-"
    I  =transpose(V32:V36)   <- as written in I176  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=99229.88726
    J:M  entered values: J=116480.0789, K=122445.5667, L=122445.5667, M=122445.5667  fmt #,##0
    N:T  =M176   <- as written in N176  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=122445.5667, O=122445.5667, P=122445.5667, Q=122445.5667, R=122445.5667, S=122445.5667, T=122445.5667
[177] E="Expected target population for ILC devices installed at MVS sites, Bihar" | U:AJ="-"
    I  =transpose(W32:W36)   <- as written in I177  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=37618904.33
    J:M  entered values: J=39048063.46, K=39048063.46, L=39048063.46, M=39048063.46  fmt #,##0
    N:T  =M177   <- as written in N177  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=39048063.46, O=39048063.46, P=39048063.46, Q=39048063.46, R=39048063.46, S=39048063.46, T=39048063.46
[178] E="Expected target population for ILC devices installed at MVS sites, Chhattisgarh" | U:AJ="-"
    I  =transpose(X32:X36)   <- as written in I178  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=391325.4818
    J:M  entered values: J=480301.1846, K=569276.8875, L=658252.5903, M=747228.2932  fmt #,##0
    N:T  =M178   <- as written in N178  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=747228.2932, O=747228.2932, P=747228.2932, Q=747228.2932, R=747228.2932, S=747228.2932, T=747228.2932
[179] E="Expected target population for ILC devices installed at MVS sites, Goa" | U:AJ="-"
    I  =transpose(Y32:Y36)   <- as written in I179  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=690893.955
    J:M  entered values: J=690893.955, K=690893.955, L=690893.955, M=690893.955  fmt #,##0
    N:T  =M179   <- as written in N179  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=690893.955, O=690893.955, P=690893.955, Q=690893.955, R=690893.955, S=690893.955, T=690893.955
[180] E="Expected target population for ILC devices installed at MVS sites, Haryana" | U:AJ="-"
    I  =transpose(Z32:Z36)   <- as written in I180  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=1345450.006
    J:M  entered values: J=1345450.006, K=1345450.006, L=1345450.006, M=1345450.006  fmt #,##0
    N:T  =M180   <- as written in N180  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1345450.006, O=1345450.006, P=1345450.006, Q=1345450.006, R=1345450.006, S=1345450.006, T=1345450.006
[181] E="Expected target population for ILC devices installed at MVS sites, Karnataka" | U:AJ="-"
    I  =transpose(AA32:AA36)   <- as written in I181  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4330904.27
    J:M  entered values: J=5219493.824, K=6108083.379, L=6316033.644, M=6316033.644  fmt #,##0
    N:T  =M181   <- as written in N181  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=6316033.644, O=6316033.644, P=6316033.644, Q=6316033.644, R=6316033.644, S=6316033.644, T=6316033.644
[182] E="Expected target population for ILC devices installed at MVS sites, Manipur" | U:AJ="-"
    I  =transpose(AB32:AB36)   <- as written in I182  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=281772.1258
    J:M  entered values: J=350244.7926, K=367848.7281, L=367848.7281, M=367848.7281  fmt #,##0
    N:T  =M182   <- as written in N182  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=367848.7281, O=367848.7281, P=367848.7281, Q=367848.7281, R=367848.7281, S=367848.7281, T=367848.7281
[183] E="Expected target population for ILC devices installed at MVS sites, Meghalaya" | U:AJ="-"
    I  =transpose(AC32:AC36)   <- as written in I183  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=494098.9886
    J:M  entered values: J=626166.1824, K=758233.3762, L=890300.57, M=961843.4662  fmt #,##0
    N:T  =M183   <- as written in N183  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=961843.4662, O=961843.4662, P=961843.4662, Q=961843.4662, R=961843.4662, S=961843.4662, T=961843.4662
[184] E="Expected target population for ILC devices installed at MVS sites, Mizoram" | U:AJ="-"
    I  =transpose(AD32:AD36)   <- as written in I184  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=37357.17991
    J:M  entered values: J=42708.56283, K=42708.56283, L=42708.56283, M=42708.56283  fmt #,##0
    N:T  =M184   <- as written in N184  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=42708.56283, O=42708.56283, P=42708.56283, Q=42708.56283, R=42708.56283, S=42708.56283, T=42708.56283
[185] E="Expected target population for ILC devices installed at MVS sites, Nagaland" | U:AJ="-"
    I  =transpose(AE32:AE36)   <- as written in I185  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=0
    J:M  entered values: J=0, K=0, L=0, M=0  fmt #,##0
    N:T  =M185   <- as written in N185  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[186] E="Expected target population for ILC devices installed at MVS sites, Punjab" | U:AJ="-"
    I  =transpose(AF32:AF36)   <- as written in I186  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5015188.527
    J:M  entered values: J=5015188.527, K=5015188.527, L=5015188.527, M=5015188.527  fmt #,##0
    N:T  =M186   <- as written in N186  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=5015188.527, O=5015188.527, P=5015188.527, Q=5015188.527, R=5015188.527, S=5015188.527, T=5015188.527
[187] E="Expected target population for ILC devices installed at MVS sites, Sikkim" | U:AJ="-"
    I  =transpose(AG32:AG36)   <- as written in I187  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=4226.29316
    J:M  entered values: J=4622.535134, K=4949.980276, L=4949.980276, M=4949.980276  fmt #,##0
    N:T  =M187   <- as written in N187  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=4949.980276, O=4949.980276, P=4949.980276, Q=4949.980276, R=4949.980276, S=4949.980276, T=4949.980276
[188] E="Expected target population for ILC devices installed at MVS sites, Tripura" | U:AJ="-"
    I  =transpose(AH32:AH36)   <- as written in I188  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=45433.30938
    J:M  entered values: J=55918.31009, K=66403.31079, L=71335.07518, M=71335.07518  fmt #,##0
    N:T  =M188   <- as written in N188  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=71335.07518, O=71335.07518, P=71335.07518, Q=71335.07518, R=71335.07518, S=71335.07518, T=71335.07518
[189] E="Expected target population for ILC devices installed at MVS sites, Uttar Pradesh" | U:AJ="-"
    I  =transpose(AI32:AI36)   <- as written in I189  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=26927868.53
    J:M  entered values: J=31882270.39, K=36836672.24, L=41791074.1, M=46745475.96  fmt #,##0
    N:T  =M189   <- as written in N189  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=46745475.96, O=46745475.96, P=46745475.96, Q=46745475.96, R=46745475.96, S=46745475.96, T=46745475.96
[190] E="Expected target population for ILC devices installed at MVS sites, West Bengal" | U:AJ="-"
    I  =transpose(AJ32:AJ36)   <- as written in I190  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=15427808.27
    J:M  entered values: J=19715783.03, K=24003757.78, L=28291732.53, M=32579707.29  fmt #,##0
    N:T  =M190   <- as written in N190  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=32579707.29, O=32579707.29, P=32579707.29, Q=32579707.29, R=32579707.29, S=32579707.29, T=32579707.29
[192] C="Expected additional reach due to Evidence Action's indirect impact during and after grant period, adjusted for success of Evidence Action's program and discount rate"
[193] E="Under Scenario 1 (zero indirect impact), expected increase in ILC coverage in non-focal states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | I:AJ="-"
    H  =Inputs!H85   <- as written in H193  fmt 0%
        values: H=0
[194] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage in adjustment group 1 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | H="-" | U:AJ="-"
    I  =transpose(Inputs!R86:R94)   <- as written in I194  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.07214285714, L=0.1442857143, M=0.2164285714, N=0.2885714286, O=0.3607142857, P=0.4178571429, Q=0.475  fmt 0%
    R:T  =Q194   <- as written in R194  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.475, S=0.475, T=0.475
[195] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage in adjustment group 2 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | H="-" | U:AJ="-"
    I  =transpose(Inputs!Q86:Q94)   <- as written in I195  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.015, L=0.03, M=0.045, N=0.06, O=0.075, P=0.075, Q=0.075  fmt 0%
    R:T  =Q195   <- as written in R195  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.075, S=0.075, T=0.075
[196] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage in adjustment group 1 states compared to coverage in the absence of Evidence Action's program, adjusted for slower scale-up than estimated by Evidence Action" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I:J  entered values: I=0, J=0  fmt 0%
    K:T  =J194   <- as written in K196  fmt 0%
        values: K=0, L=0.07214285714, M=0.1442857143, N=0.2164285714, O=0.2885714286, P=0.3607142857, Q=0.4178571429, R=0.475, S=0.475, T=0.475
[197] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage in adjustment group 2 states compared to coverage in the absence of Evidence Action's program, adjusted for slower scale-up than estimated by Evidence Action" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
    O:T  =K195   <- as written in O197  fmt 0%
        values: O=0.015, P=0.03, Q=0.045, R=0.06, S=0.075, T=0.075
[198] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage in adjustment group 1 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | H="-" | U:AJ="-"
    I  =transpose(Inputs!R95:R103)   <- as written in I198  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.05714285714, L=0.1142857143, M=0.1714285714, N=0.2285714286, O=0.2857142857, P=0.3428571429, Q=0.4  fmt 0%
    R:T  =Q198   <- as written in R198  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.4, S=0.4, T=0.4
[199] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage in adjustment group 2 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | H="-" | U:AJ="-"
    I  =transpose(Inputs!Q95:Q103)   <- as written in I199  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.025, L=0.05, M=0.075, N=0.1, O=0.125, P=0.15, Q=0.15  fmt 0%
    R:T  =Q199   <- as written in R199  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.15, S=0.15, T=0.15
[200] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage in adjustment group 1 states compared to coverage in the absence of Evidence Action's program, adjusted for slower scale-up than estimated by Evidence Action" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I:J  entered values: I=0, J=0  fmt 0%
    K:T  =J198   <- as written in K200  fmt 0%
        values: K=0, L=0.05714285714, M=0.1142857143, N=0.1714285714, O=0.2285714286, P=0.2857142857, Q=0.3428571429, R=0.4, S=0.4, T=0.4
[201] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage in adjustment group 2 states compared to coverage in the absence of Evidence Action's program, adjusted for slower scale-up than estimated by Evidence Action" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
    O:T  =K199   <- as written in O201  fmt 0%
        values: O=0.025, P=0.05, Q=0.075, R=0.1, S=0.125, T=0.15
[202] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage in adjustment group 1 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I  =transpose(Inputs!R104:R112)   <- as written in I202  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.07142857143, L=0.1428571429, M=0.2142857143, N=0.2857142857, O=0.3571428571, P=0.4285714286, Q=0.5  fmt 0%
    R:T  =Q202   <- as written in R202  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.5, S=0.5, T=0.5
[203] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage in adjustment group 2 states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="calc" | H="-" | U:AJ="-"
    I  =transpose(Inputs!Q104:Q112)   <- as written in I203  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0
    J:Q  entered values: J=0, K=0.05, L=0.1, M=0.15, N=0.2, O=0.25, P=0.3, Q=0.35  fmt 0%
    R:T  =Q203   <- as written in R203  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.35, S=0.35, T=0.35
[204] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E117)), Inputs!E117)   <- as written in E204  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F117   <- as written in F204  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.5
[205] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E118)), Inputs!E118)   <- as written in E205  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F118   <- as written in F205  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.6
[206] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E113)), Inputs!E113)   <- as written in E206  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F113   <- as written in F206  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.2
[207] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E114)), Inputs!E114)   <- as written in E207  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F114   <- as written in F207  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.4
[208] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E115)), Inputs!E115)   <- as written in E208  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F115   <- as written in F208  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.35
[209] I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E116)), Inputs!E116)   <- as written in E209  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F116   <- as written in F209  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.05
[210] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Rajasthan" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I210:AJ210)   <- as written in H210  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4677994.027
    I:T  =(product(I139,$H$193,$H$206)+product(I139,I$197,$H$207)+product(I139,I$201,$H$208)+product(I139,I$203,$H$209))*$H$205   <- as written in I210  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=21483.05564, L=48990.63971, M=82522.75221, N=110030.3363, O=299832.6664, P=489634.9964, Q=679437.3265, R=841732.0725, S=1004026.819, T=1100303.363
[211] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Odisha" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I211:AJ211)   <- as written in H211  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2319430.626
    I:T  =(product(I140,$H$193,$H$206)+product(I140,I$197,$H$207)+product(I140,I$201,$H$208)+product(I140,I$203,$H$209))*$H$205   <- as written in I211  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=12581.3815, L=27219.46012, M=40829.19018, N=54438.92024, O=148346.0576, P=242253.195, Q=336160.3325, R=416457.7398, S=496755.1471, T=544389.2024
[212] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Jharkhand" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I212:AJ212)   <- as written in H212  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1968268.908
    I:T  =(product(I141,$H$193,$H$206)+product(I141,I$197,$H$207)+product(I141,I$201,$H$208)+product(I141,I$203,$H$209))*$H$205   <- as written in I212  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=8953.938421, L=20528.78134, M=34724.52874, N=46299.37166, O=126165.7878, P=206032.2039, Q=285898.62, R=354190.1932, S=422481.7664, T=462993.7166
[213] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Assam" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I213:AJ213)   <- as written in H213  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3330177.926
    I:T  =(product(I142,$H$193,$H$206)+product(I142,I$197,$H$207)+product(I142,I$201,$H$208)+product(I142,I$203,$H$209))*$H$205   <- as written in I213  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=15140.82524, L=35552.69609, M=58737.03412, N=78316.04549, O=213411.224, P=348506.4024, Q=483601.5809, R=599117.748, S=714633.9151, T=783160.4549
[214] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Telangana" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I214:AJ214)   <- as written in H214  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1991500.358
    I:T  =(product(I143,$H$193,$H$206)+product(I143,I$197,$H$207)+product(I143,I$201,$H$208)+product(I143,I$203,$H$209))*$H$205   <- as written in I214  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=11680.354, L=23360.70801, M=35041.06201, N=46721.41601, O=127315.8586, P=207910.3013, Q=288504.7439, R=357418.8325, S=426332.9211, T=467214.1601
[215] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Gujarat" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I215:AJ215)   <- as written in H215  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=663.7613712
    I:T  =(product(I144,$H$193,$H$206)+product(I144,I$197,$H$207)+product(I144,I$201,$H$208)+product(I144,I$203,$H$209))*$H$205   <- as written in I215  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=3.89302857, L=7.78605714, M=11.67908571, N=15.57211428, O=42.43401142, P=69.29590855, Q=96.15780568, R=119.1266742, S=142.0955428, T=155.7211428
[216] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Tamil Nadu" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I216:AJ216)   <- as written in H216  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5623595.432
    I:T  =(product(I145,$H$193,$H$206)+product(I145,I$197,$H$207)+product(I145,I$201,$H$208)+product(I145,I$203,$H$209))*$H$205   <- as written in I216  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=31063.42842, L=65988.57821, M=98982.86731, N=131977.1564, O=359637.7512, P=587298.3461, Q=814958.9409, R=1009625.247, S=1204291.552, T=1319771.564
[217] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Kerala" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I217:AJ217)   <- as written in H217  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2565464.236
    I:T  =(product(I146,$H$193,$H$206)+product(I146/2,I$196,$H$207)+product(I146,I$200,$H$208)+product(I146,I$202,$H$209))*$H$205   <- as written in I217  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=4718.924496, L=60882.91843, M=127933.0534, N=189028.5511, O=250124.0487, P=311219.5464, Q=367491.7153, R=418021.8262, S=418021.8262, T=418021.8262
[218] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Uttarakhand" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I218:AJ218)   <- as written in H218  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2638854.185
    I:T  =(product(I147,$H$193,$H$206)+product(I147/2,I$196,$H$207)+product(I147,I$200,$H$208)+product(I147,I$202,$H$209))*$H$205   <- as written in I218  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=5890.299519, L=68563.0864, M=131235.8733, N=193908.6602, O=256581.4471, P=319254.2339, Q=376979.1692, R=428813.805, S=428813.805, T=428813.805
[219] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Maharashtra" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I219:AJ219)   <- as written in H219  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=36250064.76
    I:T  =(product(I148,$H$193,$H$206)+product(I148/2,I$196,$H$207)+product(I148,I$200,$H$208)+product(I148,I$202,$H$209))*$H$205   <- as written in I219  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=80915.32313, L=941854.3613, M=1802793.399, N=2663732.438, O=3524671.476, P=4385610.514, Q=5178580.681, R=5890635.524, S=5890635.524, T=5890635.524
[220] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Himachal Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I220:AJ220)   <- as written in H220  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=152910.9674
    I:T  =(product(I149,$H$193,$H$206)+product(I149/2,I$196,$H$207)+product(I149,I$200,$H$208)+product(I149,I$202,$H$209))*$H$205   <- as written in I220  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=341.3191236, L=3972.954598, M=7604.590073, N=11236.22555, O=14867.86102, P=18499.4965, Q=21844.42391, R=24848.0322, S=24848.0322, T=24848.0322
[221] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Arunachal Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I221:AJ221)   <- as written in H221  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=175972.193
    I:T  =(product(I150,$H$193,$H$206)+product(I150,I$197,$H$207)+product(I150,I$201,$H$208)+product(I150,I$203,$H$209))*$H$205   <- as written in I221  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=1032.094974, L=2064.189947, M=3096.284921, N=4128.379895, O=11249.83521, P=18371.29053, Q=25492.74585, R=31582.10619, S=37671.46654, T=41283.79895
[222] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Bihar" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I222:AJ222)   <- as written in H222  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4783649.917
    I:T  =(product(I151,$H$193,$H$206)+product(I151,I$197,$H$207)+product(I151,I$201,$H$208)+product(I151,I$203,$H$209))*$H$205   <- as written in I222  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=28056.59775, L=56113.1955, M=84169.79325, N=112226.391, O=305816.9155, P=499407.44, Q=692997.9645, R=858531.8912, S=1024065.818, T=1122263.91
[223] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Chhattisgarh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I223:AJ223)   <- as written in H223  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3010290.066
    I:T  =(product(I152,$H$193,$H$206)+product(I152,I$197,$H$207)+product(I152,I$201,$H$208)+product(I152,I$203,$H$209))*$H$205   <- as written in I223  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=13488.66969, L=31193.78973, M=53115.36011, N=70820.48015, O=192985.8084, P=315151.1367, Q=437316.4649, R=541776.6732, S=646236.8814, T=708204.8015
[224] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Goa" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I224:AJ224)   <- as written in H224  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    I:T  =(product(I153,$H$193,$H$206)+product(I153,I$197,$H$207)+product(I153,I$201,$H$208)+product(I153,I$203,$H$209))*$H$205   <- as written in I224  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[225] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Haryana" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I225:AJ225)   <- as written in H225  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2418793.418
    I:T  =(product(I154,$H$193,$H$206)+product(I154,I$197,$H$207)+product(I154,I$201,$H$208)+product(I154,I$203,$H$209))*$H$205   <- as written in I225  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=14186.47166, L=28372.94331, M=42559.41497, N=56745.88663, O=154632.5411, P=252519.1955, Q=350405.8499, R=434106.0327, S=517806.2155, T=567458.8663
[226] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Karnataka" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I226:AJ226)   <- as written in H226  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5300101.148
    I:T  =(product(I155,$H$193,$H$206)+product(I155,I$197,$H$207)+product(I155,I$201,$H$208)+product(I155,I$203,$H$209))*$H$205   <- as written in I226  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=30067.97417, L=62183.28228, M=93274.92342, N=124366.5646, O=338898.8884, P=553431.2123, Q=767963.5362, R=951404.2189, S=1134844.902, T=1243665.646
[227] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Manipur" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I227:AJ227)   <- as written in H227  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=282569.6699
    I:T  =(product(I156,$H$193,$H$206)+product(I156,I$197,$H$207)+product(I156,I$201,$H$208)+product(I156,I$203,$H$209))*$H$205   <- as written in I227  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=1657.300117, L=3314.600233, M=4971.90035, N=6629.200466, O=18064.57127, P=29499.94207, Q=40935.31288, R=50713.38357, S=60491.45425, T=66292.00466
[228] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Meghalaya" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I228:AJ228)   <- as written in H228  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=310265.7777
    I:T  =(product(I157,$H$193,$H$206)+product(I157,I$197,$H$207)+product(I157,I$201,$H$208)+product(I157,I$203,$H$209))*$H$205   <- as written in I228  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=1437.563682, L=3375.90986, M=5470.787537, N=7294.383383, O=19877.19472, P=32460.00605, Q=45042.81739, R=55802.03288, S=66561.24837, T=72943.83383
[229] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Mizoram" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I229:AJ229)   <- as written in H229  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=92534.4336
    I:T  =(product(I158,$H$193,$H$206)+product(I158,I$197,$H$207)+product(I158,I$201,$H$208)+product(I158,I$203,$H$209))*$H$205   <- as written in I229  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=542.7239508, L=1085.447902, M=1628.171852, N=2170.895803, O=5915.691063, P=9660.486323, Q=13405.28158, R=16607.35289, S=19809.4242, T=21708.95803
[230] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Nagaland" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I230:AJ230)   <- as written in H230  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=313278.5972
    I:T  =(product(I159,$H$193,$H$206)+product(I159,I$197,$H$207)+product(I159,I$201,$H$208)+product(I159,I$203,$H$209))*$H$205   <- as written in I230  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=1821.696273, L=3675.00768, M=5512.511521, N=7350.015361, O=20028.79186, P=32707.56836, Q=45386.34485, R=56227.61751, S=67068.89017, T=73500.15361
[231] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Punjab" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I231:AJ231)   <- as written in H231  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5818443.886
    I:T  =(product(I160,$H$193,$H$206)+product(I160/2,I$196,$H$207)+product(I160,I$200,$H$208)+product(I160,I$202,$H$209))*$H$205   <- as written in I231  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=12987.59796, L=151175.6403, M=289363.6825, N=427551.7248, O=565739.7671, P=703927.8094, Q=831206.2694, R=945497.1315, S=945497.1315, T=945497.1315
[232] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Sikkim" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I232:AJ232)   <- as written in H232  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=83866.14222
    I:T  =(product(I161,$H$193,$H$206)+product(I161,I$197,$H$207)+product(I161,I$201,$H$208)+product(I161,I$203,$H$209))*$H$205   <- as written in I232  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=491.8835321, L=983.7670642, M=1475.650596, N=1967.534128, O=5361.5305, P=8755.526871, Q=12149.52324, R=15051.63608, S=17953.74892, T=19675.34128
[233] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Tripura" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I233:AJ233)   <- as written in H233  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1830489.589
    I:T  =(product(I162,$H$193,$H$206)+product(I162/2,I$196,$H$207)+product(I162,I$200,$H$208)+product(I162,I$202,$H$209))*$H$205   <- as written in I233  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=3804.020815, L=47567.38259, M=91048.22028, N=134529.058, O=178009.8957, P=221490.7334, Q=261538.8733, R=297500.4684, S=297500.4684, T=297500.4684
[234] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Uttar Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I234:AJ234)   <- as written in H234  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=9693035.755
    I:T  =(product(I163,$H$193,$H$206)+product(I163,I$197,$H$207)+product(I163,I$201,$H$208)+product(I163,I$203,$H$209))*$H$205   <- as written in I234  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=44911.48862, L=101903.8493, M=170977.0821, N=227969.4428, O=621216.7316, P=1014464.02, Q=1407711.309, R=1743966.237, S=2080221.166, T=2279694.428
[235] E="Number of additional people reached by ILC devices installed at SVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, West Bengal" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I235:AJ235)   <- as written in H235  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=566918.3663
    I:T  =(product(I164,$H$193,$H$206)+product(I164,I$197,$H$207)+product(I164,I$201,$H$208)+product(I164,I$203,$H$209))*$H$205   <- as written in I235  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=2457.374029, L=5792.707075, M=10005.99914, N=13341.33218, O=36355.1302, P=59368.92822, Q=82382.72624, R=102061.1912, S=121739.6562, T=133413.3218
[236] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Rajasthan" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I236:AJ236)   <- as written in H236  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=827179.9708
    I:T  =(product(I165*$H$204,$H$193,$H$206)+product(I165*$H$204,I$197,$H$207)+product(I165*$H$204,I$201,$H$208)+product(I165*$H$204,I$203,$H$209))*$H$205   <- as written in I236  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=3798.712276, L=8662.703648, M=14591.97412, N=19455.96549, O=53017.50596, P=86579.04642, Q=120140.5869, R=148838.136, S=177535.6851, T=194559.6549
[237] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Odisha" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I237:AJ237)   <- as written in H237  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1822409.778
    I:T  =(product(I166*$H$204,$H$193,$H$206)+product(I166*$H$204,I$197,$H$207)+product(I166*$H$204,I$201,$H$208)+product(I166*$H$204,I$203,$H$209))*$H$205   <- as written in I237  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=9885.371182, L=21386.71866, M=32080.078, N=42773.43733, O=116557.6167, P=190341.7961, Q=264125.9755, R=327216.7956, S=390307.6156, T=427734.3733
[238] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Jharkhand" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I238:AJ238)   <- as written in H238  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=653615.8369
    I:T  =(product(I167*$H$204,$H$193,$H$206)+product(I167*$H$204,I$197,$H$207)+product(I167*$H$204,I$201,$H$208)+product(I167*$H$204,I$203,$H$209))*$H$205   <- as written in I238  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=2973.392473, L=6817.125719, M=11531.19974, N=15374.93299, O=41896.69238, P=68418.45178, Q=94940.21118, R=117618.2373, S=140296.2635, T=153749.3299
[239] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Assam" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I239:AJ239)   <- as written in H239  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=900404.9894
    I:T  =(product(I168*$H$204,$H$193,$H$206)+product(I168*$H$204,I$197,$H$207)+product(I168*$H$204,I$201,$H$208)+product(I168*$H$204,I$203,$H$209))*$H$205   <- as written in I239  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=4093.7376, L=9612.647028, M=15881.16904, N=21174.89206, O=57701.58085, P=94228.26965, Q=130754.9584, R=161987.9242, S=193220.89, T=211748.9206
[240] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Telangana" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I240:AJ240)   <- as written in H240  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=612069.6382
    I:T  =(product(I169*$H$204,$H$193,$H$206)+product(I169*$H$204,I$197,$H$207)+product(I169*$H$204,I$201,$H$208)+product(I169*$H$204,I$203,$H$209))*$H$205   <- as written in I240  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=3589.85125, L=7179.7025, M=10769.55375, N=14359.405, O=39129.37863, P=63899.35225, Q=88669.32588, R=109849.4483, S=131029.5706, T=143594.05
[241] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Gujarat" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I241:AJ241)   <- as written in H241  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3396789.376
    I:T  =(product(I170*$H$204,$H$193,$H$206)+product(I170*$H$204,I$197,$H$207)+product(I170*$H$204,I$201,$H$208)+product(I170*$H$204,I$203,$H$209))*$H$205   <- as written in I241  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=19922.51833, L=39845.03667, M=59767.555, N=79690.07333, O=217155.4498, P=354620.8263, Q=492086.2028, R=609629.061, S=727171.9192, T=796900.7333
[242] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Tamil Nadu" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I242:AJ242)   <- as written in H242  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1015946.578
    I:T  =(product(I171*$H$204,$H$193,$H$206)+product(I171*$H$204,I$197,$H$207)+product(I171*$H$204,I$201,$H$208)+product(I171*$H$204,I$203,$H$209))*$H$205   <- as written in I242  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=5611.85174, L=11921.3537, M=17882.03056, N=23842.70741, O=64971.37769, P=106100.048, Q=147228.7182, R=182396.7117, S=217564.7051, T=238427.0741
[243] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Kerala" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I243:AJ243)   <- as written in H243  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3516842.766
    I:T  =(product(I172/2*$H$204,$H$193,$H$206)+product(I172/2*$H$204,I$196,$H$207)+product(I172/2*$H$204,I$200,$H$208)+product(I172/2*$H$204,I$202,$H$209))*$H$205   <- as written in I243  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=4736.292329, L=82315.95315, M=174970.4937, N=259574.1448, O=344177.7959, P=428781.447, Q=503702.9364, R=572861.2343, S=572861.2343, T=572861.2343
[244] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Uttarakhand" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I244:AJ244)   <- as written in H244  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=532412.0864
    I:T  =(product(I173/2*$H$204,$H$193,$H$206)+product(I173/2*$H$204,I$196,$H$207)+product(I173/2*$H$204,I$200,$H$208)+product(I173/2*$H$204,I$202,$H$209))*$H$205   <- as written in I244  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=870.2387814, L=13645.34409, M=26420.4494, N=39195.55471, O=51970.66002, P=64745.76533, Q=76058.86949, R=86501.73487, S=86501.73487, T=86501.73487
[245] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Maharashtra" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I245:AJ245)   <- as written in H245  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1289547.959
    I:T  =(product(I174/2*$H$204,$H$193,$H$206)+product(I174/2*$H$204,I$196,$H$207)+product(I174/2*$H$204,I$200,$H$208)+product(I174/2*$H$204,I$202,$H$209))*$H$205   <- as written in I245  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=2107.793329, L=33050.1994, M=63992.60548, N=94935.01155, O=125877.4176, P=156819.8237, Q=184221.137, R=209514.6569, S=209514.6569, T=209514.6569
[246] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Himachal Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I246:AJ246)   <- as written in H246  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1452976.008
    I:T  =(product(I175/2*$H$204,$H$193,$H$206)+product(I175/2*$H$204,I$196,$H$207)+product(I175/2*$H$204,I$200,$H$208)+product(I175/2*$H$204,I$202,$H$209))*$H$205   <- as written in I246  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=2374.919922, L=37238.74438, M=72102.56884, N=106966.3933, O=141830.2178, P=176694.0422, Q=207568.0012, R=236067.0403, S=236067.0403, T=236067.0403
[247] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Arunachal Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I247:AJ247)   <- as written in H247  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=15657.72684
    I:T  =(product(I176*$H$204,$H$193,$H$206)+product(I176*$H$204,I$197,$H$207)+product(I176*$H$204,I$201,$H$208)+product(I176*$H$204,I$203,$H$209))*$H$205   <- as written in I247  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=91.83417503, L=183.6683501, M=275.5025251, N=367.3367001, O=1000.992508, P=1634.648316, Q=2268.304123, R=2810.125756, S=3351.947389, T=3673.367001
[248] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Bihar" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I248:AJ248)   <- as written in H248  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4993271.115
    I:T  =(product(I177*$H$204,$H$193,$H$206)+product(I177*$H$204,I$197,$H$207)+product(I177*$H$204,I$201,$H$208)+product(I177*$H$204,I$203,$H$209))*$H$205   <- as written in I248  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=29286.04759, L=58572.09518, M=87858.14278, N=117144.1904, O=319217.9188, P=521291.6471, Q=723365.3755, R=896153.0563, S=1068940.737, T=1171441.904
[249] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Chhattisgarh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I249:AJ249)   <- as written in H249  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=95284.89088
    I:T  =(product(I178*$H$204,$H$193,$H$206)+product(I178*$H$204,I$197,$H$207)+product(I178*$H$204,I$201,$H$208)+product(I178*$H$204,I$203,$H$209))*$H$205   <- as written in I249  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=426.9576656, L=987.3788855, M=1681.26366, N=2241.684879, O=6108.591297, P=9975.497714, Q=13842.40413, R=17148.88933, S=20455.37453, T=22416.84879
[250] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Goa" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I250:AJ250)   <- as written in H250  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=88348.0645
    I:T  =(product(I179*$H$204,$H$193,$H$206)+product(I179*$H$204,I$197,$H$207)+product(I179*$H$204,I$201,$H$208)+product(I179*$H$204,I$203,$H$209))*$H$205   <- as written in I250  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=518.1704663, L=1036.340933, M=1554.511399, N=2072.681865, O=5648.058082, P=9223.434299, Q=12798.81052, R=15856.01627, S=18913.22202, T=20726.81865
[251] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Haryana" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I251:AJ251)   <- as written in H251  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=172049.4195
    I:T  =(product(I180*$H$204,$H$193,$H$206)+product(I180*$H$204,I$197,$H$207)+product(I180*$H$204,I$201,$H$208)+product(I180*$H$204,I$203,$H$209))*$H$205   <- as written in I251  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=1009.087504, L=2018.175009, M=3027.262513, N=4036.350018, O=10999.0538, P=17961.75758, Q=24924.46136, R=30878.07764, S=36831.69391, T=40363.50018
[252] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Karnataka" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I252:AJ252)   <- as written in H252  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=807506.8395
    I:T  =(product(I181*$H$204,$H$193,$H$206)+product(I181*$H$204,I$197,$H$207)+product(I181*$H$204,I$201,$H$208)+product(I181*$H$204,I$203,$H$209))*$H$205   <- as written in I252  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=4581.062534, L=9474.050466, M=14211.0757, N=18948.10093, O=51633.57504, P=84319.04915, Q=117004.5233, R=144952.9721, S=172901.421, T=189481.0093
[253] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Manipur" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I253:AJ253)   <- as written in H253  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=47038.65611
    I:T  =(product(I182*$H$204,$H$193,$H$206)+product(I182*$H$204,I$197,$H$207)+product(I182*$H$204,I$201,$H$208)+product(I182*$H$204,I$203,$H$209))*$H$205   <- as written in I253  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=275.8865461, L=551.7730922, M=827.6596383, N=1103.546184, O=3007.163353, P=4910.780521, Q=6814.397689, R=8442.128311, S=10069.85893, T=11035.46184
[254] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Meghalaya" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I254:AJ254)   <- as written in H254  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=122735.7113
    I:T  =(product(I183*$H$204,$H$193,$H$206)+product(I183*$H$204,I$197,$H$207)+product(I183*$H$204,I$201,$H$208)+product(I183*$H$204,I$203,$H$209))*$H$205   <- as written in I254  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=568.6750321, L=1335.450855, M=2164.147799, N=2885.530399, O=7863.070336, P=12840.61027, Q=17818.15021, R=22074.30755, S=26330.46489, T=28855.30399
[255] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Mizoram" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I255:AJ255)   <- as written in H255  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5461.357472
    I:T  =(product(I184*$H$204,$H$193,$H$206)+product(I184*$H$204,I$197,$H$207)+product(I184*$H$204,I$201,$H$208)+product(I184*$H$204,I$203,$H$209))*$H$205   <- as written in I255  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=32.03142212, L=64.06284425, M=96.09426637, N=128.1256885, O=349.1425011, P=570.1593138, Q=791.1761265, R=980.161517, S=1169.146908, T=1281.256885
[256] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Nagaland" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I256:AJ256)   <- as written in H256  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    I:T  =(product(I185*$H$204,$H$193,$H$206)+product(I185*$H$204,I$197,$H$207)+product(I185*$H$204,I$201,$H$208)+product(I185*$H$204,I$203,$H$209))*$H$205   <- as written in I256  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[257] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Punjab" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I257:AJ257)   <- as written in H257  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1643728.04
    I:T  =(product(I186/2*$H$204,$H$193,$H$206)+product(I186/2*$H$204,I$196,$H$207)+product(I186/2*$H$204,I$200,$H$208)+product(I186/2*$H$204,I$202,$H$209))*$H$205   <- as written in I257  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=2686.70814, L=42127.58363, M=81568.45912, N=121009.3346, O=160450.2101, P=199891.0856, Q=234818.2914, R=267058.7891, S=267058.7891, T=267058.7891
[258] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Sikkim" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I258:AJ258)   <- as written in H258  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=632.9787278
    I:T  =(product(I187*$H$204,$H$193,$H$206)+product(I187*$H$204,I$197,$H$207)+product(I187*$H$204,I$201,$H$208)+product(I187*$H$204,I$203,$H$209))*$H$205   <- as written in I258  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=3.712485207, L=7.424970415, M=11.13745562, N=14.84994083, O=40.46608876, P=66.08223669, Q=91.69838462, R=113.6020473, S=135.5057101, T=148.4994083
[259] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Tripura" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I259:AJ259)   <- as written in H259  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=23377.42887
    I:T  =(product(I188/2*$H$204,$H$193,$H$206)+product(I188/2*$H$204,I$196,$H$207)+product(I188/2*$H$204,I$200,$H$208)+product(I188/2*$H$204,I$202,$H$209))*$H$205   <- as written in I259  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=35.57320221, L=599.2146315, M=1160.214044, N=1721.213457, O=2282.212869, P=2843.212282, Q=3340.010127, R=3798.592753, S=3798.592753, T=3798.592753
[260] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, Uttar Pradesh" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I260:AJ260)   <- as written in H260  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5962714.533
    I:T  =(product(I189*$H$204,$H$193,$H$206)+product(I189*$H$204,I$197,$H$207)+product(I189*$H$204,I$201,$H$208)+product(I189*$H$204,I$203,$H$209))*$H$205   <- as written in I260  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=27627.50418, L=62686.61115, M=105177.3209, N=140236.4279, O=382144.266, P=624052.104, Q=865959.9421, R=1072808.673, S=1279657.404, T=1402364.279
[261] E="Number of additional people reached by ILC devices installed at MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh, West Bengal" | F="#" | G="calc" | U:AJ="-"
    H  =sum(I261:AJ261)   <- as written in H261  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4153266.145
    I:T  =(product(I190*$H$204,$H$193,$H$206)+product(I190*$H$204,I$197,$H$207)+product(I190*$H$204,I$201,$H$208)+product(I190*$H$204,I$203,$H$209))*$H$205   <- as written in I261  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0, J=0, K=18002.81833, L=42437.5988, M=73304.3414, N=97739.12186, O=266339.1071, P=434939.0923, Q=603539.0775, R=747704.2823, S=891869.487, T=977391.2186
[262] E="Number of additional people reached by ILC devices installed at SVS and MVS sites by end of year due to the indirect impact of Evidence Action's support in Andhra Pradesh and Madhya Pradesh" | F="#" | G="calc" | U:AJ="-"
    H:T  =sum(H210:H261)   <- as written in H262  fmt #,##0
        values: H=130350402, I=0, J=0, K=494826.9482, L=2289480.641, M=4149992.623, N=5949786.994, O=10266519.43, P=14583251.86, Q=18784362.26, R=22435068.78, S=24952006.84, T=26445105.68
[264] C="Expected additional reach due to Evidence Action, adjusted for success of Evidence Action's program and discount rate"
[265] E="Cumulative probability of program success by end of year" | H:J="-" | U:AJ="-"
    K:O  =Inputs!$L$70   <- as written in K265  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.95, L=0.95, M=0.95, N=0.95, O=0.95
    P:T  =Inputs!$L$74   <- as written in P265  (pattern 2 of 2 in this row)  fmt 0%
        values: P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7
[266] E="Yearly adjustment factor for intertemporal uncertainty in people reached" | F="%" | G="feed" | H="-" | U:AJ="-"
    I:J  =I127   <- as written in I266  (pattern 1 of 2 in this row)  fmt 0.0%
        values: I=-, J=-
    K:T  =(1/(1+$H$14))^K38   <- as written in K266  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.9851487593, L=0.9802475217, M=0.9753706684, N=0.970518078, O=0.9656896298, P=0.9608852038, Q=0.9561046804, R=0.9513479407, S=0.9466148664, T=0.9419053397
[267] E="Number of additional people reached by end of year due to Evidence Action's support, adjusted for risk that Evidence Action's program is discontinued" | F="#" | G="calc" | H:J="-" | U:AJ="-"
    K:T  =K262*K$265*K$266   <- as written in K267  fmt #,##0
        values: K=463104.2464, L=2132044.838, M=3845392.025, N=5485657.046, O=9418557.777, P=9808981.653, Q=12571871.67, R=14940489.53, S=16533958.43, T=17436150.38
[268] E="Adjustment factor for intertemporal uncertainty" | F="%" | G="calc" | I:AJ="-"
    H  =sumproduct(K265:T265,K262:T262,K266:T266)/sumproduct(K265:T265,K262:T262)   <- as written in H268  fmt 0%
        values: H=0.9546883172
[269] E="Probability of program success" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(K265:T265,K262:T262)   <- Google-only formula recovered from the export wrapper, as in H269; the stored result is all the export keeps  fmt 0%
        values: H=0.7444007197
[271] A="Number of people reached in states where Evidence Action's program could open additional funding opportunities, by year" | H="Year:"
    I:AJ  entered values: I=1, J=2, K=3, L=4, M=5, N=6, O=7, P=8, Q=9, R=10, S=11, T=12, U=13, V=14, W=15, X=16, Y=17, Z=18, AA=19, AB=20, AC=21, AD=22, AE=23, AF=24, AG=25, AH=26, AI=27, AJ=28
[272] C="Calculation breakdown:" | I="-Rows 275-304 take the expected coverage rate per year of ILC devices in adjustment group 1 and adjustment group 2 states with Evidence Action support, as estimated by Evidence Action, adjust downwards for our expectation that the pace of scale-up may be slower than estimated by Evidence Action, and multiply by expected target population per year to calculate the expected number of people reached …"
[274] C="Expected reach with Evidence Action's support during and after grant period"
[275] E="Expected coverage of ILC by end of year with continued Evidence Action support" | F="%" | G="input" | H="-" | W:AJ="-"
    I  =transpose(Inputs!H58:H63)   <- as written in I275  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.01
    J:N  entered values: J=0.05, K=0.15, L=0.3, M=0.5, N=0.72  fmt 0%
    O:V  =N275   <- as written in O275  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.72, P=0.72, Q=0.72, R=0.72, S=0.72, T=0.72, U=0.72, V=0.72
[276]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E80)), Inputs!E80)   <- as written in E276  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F80   <- as written in F276  (pattern 2 of 2 in this row)
        values: F=#, G=input, H=5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[277]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E82)), Inputs!E82)   <- as written in E277  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F82   <- as written in F277  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[278] E="Expected coverage of ILC by end of year with continued Evidence Action support, adjusted for slower scale-up than estimated by Evidence Action and decline in coverage after grant period" [note] | F="%" | G="calc" | H:J="-" | W:AJ="-"
    K:Q  =J275   <- as written in K278  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.05, L=0.15, M=0.3, N=0.5, O=0.72, P=0.72, Q=0.72
    R:V  =Q278+($H$277/$H$276)   <- as written in R278  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.68, S=0.64, T=0.6, U=0.56, V=0.52
[279] E="Number of people reached by end of year with Evidence Action's support, Rajasthan" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I279:AJ279)   <- as written in H279  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=112462434.5
    K  =$K$29*K278   <- as written in K279  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=716101.8547
    L  =$K$30*L$278   <- as written in L279  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=2449531.985
    M:V  =$K$31*M$278   <- as written in M279  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=5501516.814, N=9169194.69, O=13203640.35, P=13203640.35, Q=13203640.35, R=12470104.78, S=11736569.2, T=11003033.63, U=10269498.05, V=9535962.477
[280] E="Number of people reached by end of year with Evidence Action's support, Odisha" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I280:AJ280)   <- as written in H280  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=55856346.49
    K  =$L$29*K$278   <- as written in K280  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=419379.3835
    L  =$L$30*L$278   <- as written in L280  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1360973.006
    M:V  =$L$31*M$278   <- as written in M280  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=2721946.012, N=4536576.686, O=6532670.428, P=6532670.428, Q=6532670.428, R=6169744.293, S=5806818.158, T=5443892.024, U=5080965.889, V=4718039.754
[281] E="Number of people reached by end of year with Evidence Action's support, Jharkhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I281:AJ281)   <- as written in H281  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=47315612.86
    K  =$M$29*K$278   <- as written in K281  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=298464.614
    L  =$M$30*L$278   <- as written in L281  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1026439.067
    M:V  =$M$31*M$278   <- as written in M281  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=2314968.583, N=3858280.972, O=5555924.599, P=5555924.599, Q=5555924.599, R=5247262.121, S=4938599.644, T=4629937.166, U=4321274.688, V=4012612.21
[282] E="Number of people reached by end of year with Evidence Action's support, Assam" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I282:AJ282)   <- as written in H282  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=80076267.5
    K  =$N$29*K$278   <- as written in K282  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=504694.1747
    L  =$N$30*L$278   <- as written in L282  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1777634.804
    M:V  =$N$31*M$278   <- as written in M282  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=3915802.274, N=6526337.124, O=9397925.459, P=9397925.459, Q=9397925.459, R=8875818.489, S=8353711.519, T=7831604.549, U=7309497.579, V=6787390.609
[283] E="Number of people reached by end of year with Evidence Action's support, Telangana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I283:AJ283)   <- as written in H283  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=47967320.44
    K  =$O$29*K$278   <- as written in K283  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=389345.1334
    L  =$O$30*L$278   <- as written in L283  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1168035.4
    M:V  =$O$31*M$278   <- as written in M283  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=2336070.801, N=3893451.334, O=5606569.922, P=5606569.922, Q=5606569.922, R=5295093.815, S=4983617.708, T=4672141.601, U=4360665.495, V=4049189.388
[284] E="Number of people reached by end of year with Evidence Action's support, Gujarat" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I284:AJ284)   <- as written in H284  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=15987.37066
    K  =$P$29*K$278   <- as written in K284  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=129.767619
    L  =$P$30*L$278   <- as written in L284  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=389.302857
    M:V  =$P$31*M$278   <- as written in M284  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=778.605714, N=1297.67619, O=1868.653714, P=1868.653714, Q=1868.653714, R=1764.839619, S=1661.025523, T=1557.211428, U=1453.397333, V=1349.583238
[285] E="Number of people reached by end of year with Evidence Action's support, Tamil Nadu" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I285:AJ285)   <- as written in H285  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=135432185.2
    K  =$Q$29*K$278   <- as written in K285  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1035447.614
    L  =$Q$30*L$278   <- as written in L285  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=3299428.91
    M:V  =$Q$31*M$278   <- as written in M285  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=6598857.821, N=10998096.37, O=15837258.77, P=15837258.77, Q=15837258.77, R=14957411.06, S=14077563.35, T=13197715.64, U=12317867.93, V=11438020.22
[286] E="Number of people reached by end of year with Evidence Action's support, Kerala" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I286:AJ286)   <- as written in H286  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=16446820.09
    K  =$R$29*K$278   <- as written in K286  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=110108.2382
    L  =$R$30*L$278   <- as written in L286  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=366134.3892
    M:V  =$R$31*M$278   <- as written in M286  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=803888.1273, N=1339813.545, O=1929331.505, P=1929331.505, Q=1929331.505, R=1822146.422, S=1714961.338, T=1607776.255, U=1500591.171, V=1393406.087
[287] E="Number of people reached by end of year with Evidence Action's support, Uttarakhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I287:AJ287)   <- as written in H287  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=16932647.68
    K  =$S$29*K$278   <- as written in K287  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=137440.3221
    L  =$S$30*L$278   <- as written in L287  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=412320.9663
    M:V  =$S$31*M$278   <- as written in M287  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=824641.9327, N=1374403.221, O=1979140.638, P=1979140.638, Q=1979140.638, R=1869188.381, S=1759236.123, T=1649283.865, U=1539331.608, V=1429379.35
[288] E="Number of people reached by end of year with Evidence Action's support, Maharashtra" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I288:AJ288)   <- as written in H288  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=232604582.2
    K  =$T$29*K$278   <- as written in K288  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1888024.206
    L  =$T$30*L$278   <- as written in L288  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=5664072.619
    M:V  =$T$31*M$278   <- as written in M288  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=11328145.24, N=18880242.06, O=27187548.57, P=27187548.57, Q=27187548.57, R=25677129.21, S=24166709.84, T=22656290.48, U=21145871.11, V=19635451.75
[289] E="Number of people reached by end of year with Evidence Action's support, Himachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I289:AJ289)   <- as written in H289  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=981178.7072
    K  =$U$29*K$278   <- as written in K289  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=7964.112883
    L  =$U$30*L$278   <- as written in L289  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=23892.33865
    M:V  =$U$31*M$278   <- as written in M289  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=47784.6773, N=79641.12883, O=114683.2255, P=114683.2255, Q=114683.2255, R=108311.9352, S=101940.6449, T=95569.3546, U=89198.06429, V=82826.77399
[290] E="Number of people reached by end of year with Evidence Action's support, Arunachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I290:AJ290)   <- as written in H290  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=4238470.025
    K  =$V$29*K$278   <- as written in K290  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=34403.16579
    L  =$V$30*L$278   <- as written in L290  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=103209.4974
    M:V  =$V$31*M$278   <- as written in M290  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=206418.9947, N=344031.6579, O=495405.5874, P=495405.5874, Q=495405.5874, R=467883.0547, S=440360.5221, T=412837.9895, U=385315.4568, V=357792.9242
[291] E="Number of people reached by end of year with Evidence Action's support, Bihar" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I291:AJ291)   <- as written in H291  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=115219094.8
    K  =$W$29*K$278   <- as written in K291  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=935219.925
    L  =$W$30*L$278   <- as written in L291  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=2805659.775
    M:V  =$W$31*M$278   <- as written in M291  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=5611319.55, N=9352199.25, O=13467166.92, P=13467166.92, Q=13467166.92, R=12718990.98, S=11970815.04, T=11222639.1, U=10474463.16, V=9726287.22
[292] E="Number of people reached by end of year with Evidence Action's support, Chhattisgarh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I292:AJ292)   <- as written in H292  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=72357655.43
    K  =$X$29*K$278   <- as written in K292  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=449622.3229
    L  =$X$30*L$278   <- as written in L292  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1559689.486
    M:V  =$X$31*M$278   <- as written in M292  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=3541024.008, N=5901706.679, O=8498457.618, P=8498457.618, Q=8498457.618, R=8026321.084, S=7554184.549, T=7082048.015, U=6609911.481, V=6137774.946
[293] E="Number of people reached by end of year with Evidence Action's support, Goa" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I293:AJ293)   <- as written in H293  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=0
    K  =$Y$29*K$278   <- as written in K293  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$Y$30*L$278   <- as written in L293  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=0
    M:V  =$Y$31*M$278   <- as written in M293  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0
[294] E="Number of people reached by end of year with Evidence Action's support, Haryana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I294:AJ294)   <- as written in H294  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=58259110.27
    K  =$Z$29*K$278   <- as written in K294  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=472882.3886
    L  =$Z$30*L$278   <- as written in L294  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=1418647.166
    M:V  =$Z$31*M$278   <- as written in M294  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=2837294.331, N=4728823.886, O=6809506.396, P=6809506.396, Q=6809506.396, R=6431200.485, S=6052894.574, T=5674588.663, U=5296282.752, V=4917976.841
[295] E="Number of people reached by end of year with Evidence Action's support, Karnataka" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I295:AJ295)   <- as written in H295  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=127648884.1
    K  =$AA$29*K$278   <- as written in K295  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1002265.806
    L  =$AA$30*L$278   <- as written in L295  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=3109164.114
    M:V  =$AA$31*M$278   <- as written in M295  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=6218328.228, N=10363880.38, O=14923987.75, P=14923987.75, Q=14923987.75, R=14094877.32, S=13265766.89, T=12436656.46, U=11607546.03, V=10778435.6
[296] E="Number of people reached by end of year with Evidence Action's support, Manipur" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I296:AJ296)   <- as written in H296  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=6805979.145
    K  =$AB$29*K$278   <- as written in K296  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=55243.33722
    L  =$AB$30*L$278   <- as written in L296  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=165730.0117
    M:V  =$AB$31*M$278   <- as written in M296  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=331460.0233, N=552433.3722, O=795504.0559, P=795504.0559, Q=795504.0559, R=751309.3862, S=707114.7164, T=662920.0466, U=618725.3768, V=574530.7071
[297] E="Number of people reached by end of year with Evidence Action's support, Meghalaya" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I297:AJ297)   <- as written in H297  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=7462468.442
    K  =$AC$29*K$278   <- as written in K297  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=47918.7894
    L  =$AC$30*L$278   <- as written in L297  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=168795.493
    M:V  =$AC$31*M$278   <- as written in M297  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=364719.1691, N=607865.2819, O=875326.0059, P=875326.0059, Q=875326.0059, R=826696.7834, S=778067.5608, T=729438.3383, U=680809.1157, V=632179.8932
[298] E="Number of people reached by end of year with Evidence Action's support, Mizoram" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I298:AJ298)   <- as written in H298  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=2228786.358
    K  =$AD$29*K$278   <- as written in K298  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=18090.79836
    L  =$AD$30*L$278   <- as written in L298  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=54272.39508
    M:V  =$AD$31*M$278   <- as written in M298  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=108544.7902, N=180907.9836, O=260507.4964, P=260507.4964, Q=260507.4964, R=246034.8577, S=231562.219, T=217089.5803, U=202616.9416, V=188144.3029
[299] E="Number of people reached by end of year with Evidence Action's support, Nagaland" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I299:AJ299)   <- as written in H299  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=7545488.851
    K  =$AE$29*K$278   <- as written in K299  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=60723.20911
    L  =$AE$30*L$278   <- as written in L299  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=183750.384
    M:V  =$AE$31*M$278   <- as written in M299  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=367500.768, N=612501.2801, O=882001.8433, P=882001.8433, Q=882001.8433, R=833001.7409, S=784001.6385, T=735001.5361, U=686001.4337, V=637001.3313
[300] E="Number of people reached by end of year with Evidence Action's support, Punjab" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I300:AJ300)   <- as written in H300  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=37335014.94
    K  =$AF$29*K$278   <- as written in K300  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=303043.9524
    L  =$AF$30*L$278   <- as written in L300  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=909131.8572
    M:V  =$AF$31*M$278   <- as written in M300  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=1818263.714, N=3030439.524, O=4363832.914, P=4363832.914, Q=4363832.914, R=4121397.753, S=3878962.591, T=3636527.429, U=3394092.267, V=3151657.105
[301] E="Number of people reached by end of year with Evidence Action's support, Sikkim" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I301:AJ301)   <- as written in H301  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=2020001.705
    K  =$AG$29*K$278   <- as written in K301  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=16396.11774
    L  =$AG$30*L$278   <- as written in L301  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=49188.35321
    M:V  =$AG$31*M$278   <- as written in M301  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=98376.70642, N=163961.1774, O=236104.0954, P=236104.0954, Q=236104.0954, R=222987.2012, S=209870.307, T=196753.4128, U=183636.5186, V=170519.6245
[302] E="Number of people reached by end of year with Evidence Action's support, Tripura" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I302:AJ302)   <- as written in H302  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=11740862.17
    K  =$AH$29*K$278   <- as written in K302  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=88760.48568
    L  =$AH$30*L$278   <- as written in L302  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=286058.1427
    M:V  =$AH$31*M$278   <- as written in M302  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=572116.2854, N=953527.1424, O=1373079.085, P=1373079.085, Q=1373079.085, R=1296796.914, S=1220514.742, T=1144232.571, U=1067950.4, V=991668.2281
[303] E="Number of people reached by end of year with Evidence Action's support, Uttar Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I303:AJ303)   <- as written in H303  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=233041888.6
    K  =$AI$29*K$278   <- as written in K303  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1497049.621
    L  =$AI$30*L$278   <- as written in L303  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=5095192.466
    M:V  =$AI$31*M$278   <- as written in M303  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=11398472.14, N=18997453.57, O=27356333.14, P=27356333.14, Q=27356333.14, R=25836536.85, S=24316740.57, T=22796944.28, U=21277147.99, V=19757351.71
[304] E="Number of people reached by end of year with Evidence Action's support, West Bengal" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I304:AJ304)   <- as written in H304  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=13623937.79
    K  =$AJ$29*K$278   <- as written in K304  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=81912.46762
    L  =$AJ$30*L$278   <- as written in L304  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=289635.3537
    M:V  =$AJ$31*M$278   <- as written in M304  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=667066.6092, N=1111777.682, O=1600959.862, P=1600959.862, Q=1600959.862, R=1512017.647, S=1423075.433, T=1334133.218, U=1245191.004, V=1156248.789
[306] C="Expected reach without Evidence Action's support during and after grant period"
[307] E="Expected coverage of water treatment without Evidence Action support by end of year, adjustment group 1 states" | F="%" | G="input" | H:J="-" | W:AJ="-"
    K  =transpose(Inputs!R126:R137)   <- as written in K307  fmt 0%
        values: K=0.045
    L:V  entered values: L=0.09, M=0.15, N=0.21, O=0.27, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3  fmt 0%
[308] E="Expected coverage of water treatment without Evidence Action support by end of year, Rajasthan" | F="%" | G="input" | H:J="-" | W:AJ="-"
    K  =transpose(Inputs!K126:K137)   <- as written in K308  fmt 0%
        values: K=0
    L:V  entered values: L=0.02, M=0.04, N=0.06, O=0.08, P=0.09, Q=0.1, R=0.11, S=0.12, T=0.13, U=0.14, V=0.15  fmt 0%
[309] E="Expected coverage of water treatment without Evidence Action support by end of year, other adjustment group 2 states" | F="%" | G="input" | H:J="-" | W:AJ="-"
    K  =transpose(Inputs!L126:L137)   <- as written in K309  fmt 0%
        values: K=0
    L:V  entered values: L=0.015, M=0.05, N=0.085, O=0.125, P=0.145, Q=0.165, R=0.185, S=0.205, T=0.225, U=0.245, V=0.265  fmt 0%
[310] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E141)), Inputs!E141)   <- as written in E310  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H141   <- as written in H310  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2
[311] F="%" | G="input" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E142)), Inputs!E142)   <- as written in E311  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =Inputs!H142   <- as written in H311  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5
[312] E="Number of people reached by end of year without Evidence Action's support, Rajasthan" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I312:AJ312)   <- as written in H312  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=9515880.716
    K  =$K$29*K308*(1+$H$311)   <- as written in K312  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$K$30*L308*(1+$H$311)   <- as written in L312  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=163302.1324
    M:V  =$K$31*M308*(1+$H$311)   <- as written in M312  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=366767.7876, N=550151.6814, O=733535.5752, P=825227.5221, Q=916919.469, R=1008611.416, S=1100303.363, T=1191995.31, U=1283687.257, V=1375379.203
[313] E="Number of people reached by end of year without Evidence Action's support, Odisha" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I313:AJ313)   <- as written in H313  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=7757546.133
    K  =$L$29*K309*(1+$H$311)   <- as written in K313  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$L$30*L309*(1+$H$311)   <- as written in L313  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=68048.65029
    M:V  =$L$31*M309*(1+$H$311)   <- as written in M313  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=226828.8343, N=385609.0183, O=567072.0858, P=657803.6195, Q=748535.1532, R=839266.687, S=929998.2207, T=1020729.754, U=1111461.288, V=1202192.822
[314] E="Number of people reached by end of year without Evidence Action's support, Jharkhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I314:AJ314)   <- as written in H314  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=6591108.2
    K  =$M$29*K309*(1+$H$311)   <- as written in K314  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$M$30*L309*(1+$H$311)   <- as written in L314  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=51321.95334
    M:V  =$M$31*M309*(1+$H$311)   <- as written in M314  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=192914.0486, N=327953.8826, O=482285.1214, P=559450.7409, Q=636616.3603, R=713781.9797, S=790947.5992, T=868113.2186, U=945278.838, V=1022444.457
[315] E="Number of people reached by end of year without Evidence Action's support, Assam" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I315:AJ315)   <- as written in H315  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=11151023.17
    K  =$N$29*K309*(1+$H$311)   <- as written in K315  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$N$30*L309*(1+$H$311)   <- as written in L315  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=88881.74022
    M:V  =$N$31*M309*(1+$H$311)   <- as written in M315  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=326316.8562, N=554738.6556, O=815792.1405, P=946318.883, Q=1076845.625, R=1207372.368, S=1337899.11, T=1468425.853, U=1598952.595, V=1729479.338
[316] E="Number of people reached by end of year without Evidence Action's support, Telangana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I316:AJ316)   <- as written in H316  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=6657801.782
    K  =$O$29*K309*(1+$H$311)   <- as written in K316  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$O$30*L309*(1+$H$311)   <- as written in L316  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=58401.77002
    M:V  =$O$31*M309*(1+$H$311)   <- as written in M316  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=194672.5667, N=330943.3634, O=486681.4168, P=564550.4435, Q=642419.4702, R=720288.4969, S=798157.5236, T=876026.5503, U=953895.5769, V=1031764.604
[317] E="Number of people reached by end of year without Evidence Action's support, Gujarat" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I317:AJ317)   <- as written in H317  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=2219.026285
    K  =$P$29*K309*(1+$H$311)   <- as written in K317  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$P$30*L309*(1+$H$311)   <- as written in L317  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=19.46514285
    M:V  =$P$31*M309*(1+$H$311)   <- as written in M317  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=64.8838095, N=110.3024762, O=162.2095238, P=188.1630476, Q=214.1165714, R=240.0700952, S=266.023619, T=291.9771428, U=317.9306666, V=343.8841904
[318] E="Number of people reached by end of year without Evidence Action's support, Tamil Nadu" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I318:AJ318)   <- as written in H318  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=18806744.79
    K  =$Q$29*K309*(1+$H$311)   <- as written in K318  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$Q$30*L309*(1+$H$311)   <- as written in L318  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=164971.4455
    M:V  =$Q$31*M309*(1+$H$311)   <- as written in M318  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=549904.8184, N=934838.1913, O=1374762.046, P=1594723.973, Q=1814685.901, R=2034647.828, S=2254609.755, T=2474571.683, U=2694533.61, V=2914495.538
[319] E="Number of people reached by end of year without Evidence Action's support, Kerala" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I319:AJ319)   <- as written in H319  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=6107328.005
    K  =$R$29*K307*(1+$H$310)   <- as written in K319  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=79277.93153
    L  =$R$30*L307*(1+$H$310)   <- as written in L319  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=175744.5068
    M:V  =$R$31*M307*(1+$H$310)   <- as written in M319  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=321555.2509, N=450177.3513, O=578799.4516, P=643110.5018, Q=643110.5018, R=643110.5018, S=643110.5018, T=643110.5018, U=643110.5018, V=643110.5018
[320] E="Number of people reached by end of year without Evidence Action's support, Uttarakhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I320:AJ320)   <- as written in H320  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=6300264.366
    K  =$S$29*K307*(1+$H$310)   <- as written in K320  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=98957.03192
    L  =$S$30*L307*(1+$H$310)   <- as written in L320  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=197914.0638
    M:V  =$S$31*M307*(1+$H$310)   <- as written in M320  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=329856.7731, N=461799.4823, O=593742.1915, P=659713.5462, Q=659713.5462, R=659713.5462, S=659713.5462, T=659713.5462, U=659713.5462, V=659713.5462
[321] E="Number of people reached by end of year without Evidence Action's support, Maharashtra" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I321:AJ321)   <- as written in H321  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=86547029.62
    K  =$T$29*K307*(1+$H$310)   <- as written in K321  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=1359377.429
    L  =$T$30*L307*(1+$H$310)   <- as written in L321  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=2718754.857
    M:V  =$T$31*M307*(1+$H$310)   <- as written in M321  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=4531258.096, N=6343761.334, O=8156264.572, P=9062516.191, Q=9062516.191, R=9062516.191, S=9062516.191, T=9062516.191, U=9062516.191, V=9062516.191
[322] E="Number of people reached by end of year without Evidence Action's support, Himachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I322:AJ322)   <- as written in H322  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=365074.9346
    K  =$U$29*K307*(1+$H$310)   <- as written in K322  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=5734.161276
    L  =$U$30*L307*(1+$H$310)   <- as written in L322  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=11468.32255
    M:V  =$U$31*M307*(1+$H$310)   <- as written in M322  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=19113.87092, N=26759.41929, O=34404.96766, P=38227.74184, Q=38227.74184, R=38227.74184, S=38227.74184, T=38227.74184, U=38227.74184, V=38227.74184
[323] E="Number of people reached by end of year without Evidence Action's support, Arunachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I323:AJ323)   <- as written in H323  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=588294.135
    K  =$V$29*K309*(1+$H$311)   <- as written in K323  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$V$30*L309*(1+$H$311)   <- as written in L323  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=5160.474868
    M:V  =$V$31*M309*(1+$H$311)   <- as written in M323  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=17201.58289, N=29242.69092, O=43003.95724, P=49884.59039, Q=56765.22355, R=63645.85671, S=70526.48987, T=77407.12303, U=84287.75618, V=91168.38934
[324] E="Number of people reached by end of year without Evidence Action's support, Bihar" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I324:AJ324)   <- as written in H324  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=15992260.72
    K  =$W$29*K309*(1+$H$311)   <- as written in K324  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$W$30*L309*(1+$H$311)   <- as written in L324  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=140282.9888
    M:V  =$W$31*M309*(1+$H$311)   <- as written in M324  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=467609.9625, N=794936.9363, O=1169024.906, P=1356068.891, Q=1543112.876, R=1730156.861, S=1917200.846, T=2104244.831, U=2291288.816, V=2478332.801
[325] E="Number of people reached by end of year without Evidence Action's support, Chhattisgarh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I325:AJ325)   <- as written in H325  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=10081377.3
    K  =$X$29*K309*(1+$H$311)   <- as written in K325  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$X$30*L309*(1+$H$311)   <- as written in L325  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=77984.47431
    M:V  =$X$31*M309*(1+$H$311)   <- as written in M325  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=295085.334, N=501645.0677, O=737713.3349, P=855747.4685, Q=973781.6021, R=1091815.736, S=1209849.869, T=1327884.003, U=1445918.136, V=1563952.27
[326] E="Number of people reached by end of year without Evidence Action's support, Goa" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I326:AJ326)   <- as written in H326  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=0
    K  =$Y$29*K309*(1+$H$311)   <- as written in K326  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$Y$30*L309*(1+$H$311)   <- as written in L326  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=0
    M:V  =$Y$31*M309*(1+$H$311)   <- as written in M326  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0
[327] E="Number of people reached by end of year without Evidence Action's support, Haryana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I327:AJ327)   <- as written in H327  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=8086288.845
    K  =$Z$29*K309*(1+$H$311)   <- as written in K327  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$Z$30*L309*(1+$H$311)   <- as written in L327  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=70932.35829
    M:V  =$Z$31*M309*(1+$H$311)   <- as written in M327  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=236441.1943, N=401950.0303, O=591102.9857, P=685679.4634, Q=780255.9412, R=874832.4189, S=969408.8966, T=1063985.374, U=1158561.852, V=1253138.33
[328] E="Number of people reached by end of year without Evidence Action's support, Karnataka" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I328:AJ328)   <- as written in H328  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=17722235.45
    K  =$AA$29*K309*(1+$H$311)   <- as written in K328  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AA$30*L309*(1+$H$311)   <- as written in L328  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=155458.2057
    M:V  =$AA$31*M309*(1+$H$311)   <- as written in M328  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=518194.019, N=880929.8323, O=1295485.048, P=1502762.655, Q=1710040.263, R=1917317.87, S=2124595.478, T=2331873.086, U=2539150.693, V=2746428.301
[329] E="Number of people reached by end of year without Evidence Action's support, Manipur" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I329:AJ329)   <- as written in H329  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=944661.0664
    K  =$AB$29*K309*(1+$H$311)   <- as written in K329  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AB$30*L309*(1+$H$311)   <- as written in L329  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=8286.500583
    M:V  =$AB$31*M309*(1+$H$311)   <- as written in M329  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=27621.66861, N=46956.83664, O=69054.17152, P=80102.83897, Q=91151.50641, R=102200.1739, S=113248.8413, T=124297.5087, U=135346.1762, V=146394.8436
[330] E="Number of people reached by end of year without Evidence Action's support, Meghalaya" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I330:AJ330)   <- as written in H330  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=1038771.427
    K  =$AC$29*K309*(1+$H$311)   <- as written in K330  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AC$30*L309*(1+$H$311)   <- as written in L330  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=8439.77465
    M:V  =$AC$31*M309*(1+$H$311)   <- as written in M330  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=30393.26409, N=51668.54896, O=75983.16024, P=88140.46587, Q=100297.7715, R=112455.0771, S=124612.3828, T=136769.6884, U=148926.9941, V=161084.2997
[331] E="Number of people reached by end of year without Evidence Action's support, Mizoram" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I331:AJ331)   <- as written in H331  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=309352.6519
    K  =$AD$29*K309*(1+$H$311)   <- as written in K331  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AD$30*L309*(1+$H$311)   <- as written in L331  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=2713.619754
    M:V  =$AD$31*M309*(1+$H$311)   <- as written in M331  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=9045.399179, N=15377.1786, O=22613.49795, P=26231.65762, Q=29849.81729, R=33467.97696, S=37086.13663, T=40704.29631, U=44322.45598, V=47940.61565
[332] E="Number of people reached by end of year without Evidence Action's support, Nagaland" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I332:AJ332)   <- as written in H332  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=1047377.189
    K  =$AE$29*K309*(1+$H$311)   <- as written in K332  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AE$30*L309*(1+$H$311)   <- as written in L332  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=9187.519201
    M:V  =$AE$31*M309*(1+$H$311)   <- as written in M332  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=30625.064, N=52062.60881, O=76562.66001, P=88812.68561, Q=101062.7112, R=113312.7368, S=125562.7624, T=137812.788, U=150062.8136, V=162312.8392
[333] E="Number of people reached by end of year without Evidence Action's support, Punjab" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I333:AJ333)   <- as written in H333  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=13891534.78
    K  =$AF$29*K307*(1+$H$310)   <- as written in K333  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=218191.6457
    L  =$AF$30*L307*(1+$H$310)   <- as written in L333  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=436383.2914
    M:V  =$AF$31*M307*(1+$H$310)   <- as written in M333  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=727305.4857, N=1018227.68, O=1309149.874, P=1454610.971, Q=1454610.971, R=1454610.971, S=1454610.971, T=1454610.971, U=1454610.971, V=1454610.971
[334] E="Number of people reached by end of year without Evidence Action's support, Sikkim" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I334:AJ334)   <- as written in H334  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=280373.6133
    K  =$AG$29*K309*(1+$H$311)   <- as written in K334  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AG$30*L309*(1+$H$311)   <- as written in L334  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=2459.41766
    M:V  =$AG$31*M309*(1+$H$311)   <- as written in M334  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=8198.058868, N=13936.70008, O=20495.14717, P=23774.37072, Q=27053.59426, R=30332.81781, S=33612.04136, T=36891.26491, U=40170.48845, V=43449.712
[335] E="Number of people reached by end of year without Evidence Action's support, Tripura" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I335:AJ335)   <- as written in H335  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=4366222.016
    K  =$AH$29*K307*(1+$H$310)   <- as written in K335  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=63907.54969
    L  =$AH$30*L307*(1+$H$310)   <- as written in L335  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=137307.9085
    M:V  =$AH$31*M307*(1+$H$310)   <- as written in M335  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=228846.5142, N=320385.1199, O=411923.7255, P=457693.0284, Q=457693.0284, R=457693.0284, S=457693.0284, T=457693.0284, U=457693.0284, V=457693.0284
[336] E="Number of people reached by end of year without Evidence Action's support, Uttar Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I336:AJ336)   <- as written in H336  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=32455443.42
    K  =$AI$29*K309*(1+$H$311)   <- as written in K336  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AI$30*L309*(1+$H$311)   <- as written in L336  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=254759.6233
    M:V  =$AI$31*M309*(1+$H$311)   <- as written in M336  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=949872.6783, N=1614783.553, O=2374681.696, P=2754630.767, Q=3134579.839, R=3514528.91, S=3894477.981, T=4274427.053, U=4654376.124, V=5034325.195
[337] E="Number of people reached by end of year without Evidence Action's support, West Bengal" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    H  =sum(I337:AJ337)   <- as written in H337  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=1898944.939
    K  =$AJ$29*K309*(1+$H$311)   <- as written in K337  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=0
    L  =$AJ$30*L309*(1+$H$311)   <- as written in L337  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=14481.76769
    M:V  =$AJ$31*M309*(1+$H$311)   <- as written in M337  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=55588.8841, N=94501.10297, O=138972.2102, P=161207.7639, Q=183443.3175, R=205678.8712, S=227914.4248, T=250149.9784, U=272385.5321, V=294621.0857
[338] I:AJ="-"
[339] C="Expected additional reach due to Evidence Action" [note] | I:AJ="-"
[340] G="feed" | W:AJ="-"
    E:F,I:V  =E210   <- as written in E340  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=21483.05564, L=48990.63971, M=82522.75221, N=110030.3363, O=299832.6664, P=489634.9964, Q=679437.3265, R=841732.0725, S=1004026.819, T=1100303.363, U=-, V=-
    H  =sum(I340:AJ340)   <- as written in H340  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=4677994.027
[341] G="feed" | W:AJ="-"
    E:F,I:V  =E211   <- as written in E341  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=12581.3815, L=27219.46012, M=40829.19018, N=54438.92024, O=148346.0576, P=242253.195, Q=336160.3325, R=416457.7398, S=496755.1471, T=544389.2024, U=-, V=-
    H  =sum(I341:AJ341)   <- as written in H341  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2319430.626
[342] G="feed" | W:AJ="-"
    E:F,I:V  =E212   <- as written in E342  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=8953.938421, L=20528.78134, M=34724.52874, N=46299.37166, O=126165.7878, P=206032.2039, Q=285898.62, R=354190.1932, S=422481.7664, T=462993.7166, U=-, V=-
    H  =sum(I342:AJ342)   <- as written in H342  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1968268.908
[343] G="feed" | W:AJ="-"
    E:F,I:V  =E213   <- as written in E343  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=15140.82524, L=35552.69609, M=58737.03412, N=78316.04549, O=213411.224, P=348506.4024, Q=483601.5809, R=599117.748, S=714633.9151, T=783160.4549, U=-, V=-
    H  =sum(I343:AJ343)   <- as written in H343  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3330177.926
[344] G="feed" | W:AJ="-"
    E:F,I:V  =E214   <- as written in E344  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=11680.354, L=23360.70801, M=35041.06201, N=46721.41601, O=127315.8586, P=207910.3013, Q=288504.7439, R=357418.8325, S=426332.9211, T=467214.1601, U=-, V=-
    H  =sum(I344:AJ344)   <- as written in H344  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1991500.358
[345] G="feed" | W:AJ="-"
    E:F,I:V  =E215   <- as written in E345  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=3.89302857, L=7.78605714, M=11.67908571, N=15.57211428, O=42.43401142, P=69.29590855, Q=96.15780568, R=119.1266742, S=142.0955428, T=155.7211428, U=-, V=-
    H  =sum(I345:AJ345)   <- as written in H345  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=663.7613712
[346] G="feed" | W:AJ="-"
    E:F,I:V  =E216   <- as written in E346  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=31063.42842, L=65988.57821, M=98982.86731, N=131977.1564, O=359637.7512, P=587298.3461, Q=814958.9409, R=1009625.247, S=1204291.552, T=1319771.564, U=-, V=-
    H  =sum(I346:AJ346)   <- as written in H346  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=5623595.432
[347] G="feed" | W:AJ="-"
    E:F,I:V  =E217   <- as written in E347  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=4718.924496, L=60882.91843, M=127933.0534, N=189028.5511, O=250124.0487, P=311219.5464, Q=367491.7153, R=418021.8262, S=418021.8262, T=418021.8262, U=-, V=-
    H  =sum(I347:AJ347)   <- as written in H347  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2565464.236
[348] G="feed" | W:AJ="-"
    E:F,I:V  =E218   <- as written in E348  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=5890.299519, L=68563.0864, M=131235.8733, N=193908.6602, O=256581.4471, P=319254.2339, Q=376979.1692, R=428813.805, S=428813.805, T=428813.805, U=-, V=-
    H  =sum(I348:AJ348)   <- as written in H348  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2638854.185
[349] G="feed" | W:AJ="-"
    E:F,I:V  =E219   <- as written in E349  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=80915.32313, L=941854.3613, M=1802793.399, N=2663732.438, O=3524671.476, P=4385610.514, Q=5178580.681, R=5890635.524, S=5890635.524, T=5890635.524, U=-, V=-
    H  =sum(I349:AJ349)   <- as written in H349  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=36250064.76
[350] G="feed" | W:AJ="-"
    E:F,I:V  =E220   <- as written in E350  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=341.3191236, L=3972.954598, M=7604.590073, N=11236.22555, O=14867.86102, P=18499.4965, Q=21844.42391, R=24848.0322, S=24848.0322, T=24848.0322, U=-, V=-
    H  =sum(I350:AJ350)   <- as written in H350  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=152910.9674
[351] G="feed" | W:AJ="-"
    E:F,I:V  =E221   <- as written in E351  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=1032.094974, L=2064.189947, M=3096.284921, N=4128.379895, O=11249.83521, P=18371.29053, Q=25492.74585, R=31582.10619, S=37671.46654, T=41283.79895, U=-, V=-
    H  =sum(I351:AJ351)   <- as written in H351  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=175972.193
[352] G="feed" | W:AJ="-"
    E:F,I:V  =E222   <- as written in E352  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=28056.59775, L=56113.1955, M=84169.79325, N=112226.391, O=305816.9155, P=499407.44, Q=692997.9645, R=858531.8912, S=1024065.818, T=1122263.91, U=-, V=-
    H  =sum(I352:AJ352)   <- as written in H352  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=4783649.917
[353] G="feed" | W:AJ="-"
    E:F,I:V  =E223   <- as written in E353  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=13488.66969, L=31193.78973, M=53115.36011, N=70820.48015, O=192985.8084, P=315151.1367, Q=437316.4649, R=541776.6732, S=646236.8814, T=708204.8015, U=-, V=-
    H  =sum(I353:AJ353)   <- as written in H353  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3010290.066
[354] G="feed" | W:AJ="-"
    E:F,I:V  =E224   <- as written in E354  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=-, V=-
    H  =sum(I354:AJ354)   <- as written in H354  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=0
[355] G="feed" | W:AJ="-"
    E:F,I:V  =E225   <- as written in E355  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=14186.47166, L=28372.94331, M=42559.41497, N=56745.88663, O=154632.5411, P=252519.1955, Q=350405.8499, R=434106.0327, S=517806.2155, T=567458.8663, U=-, V=-
    H  =sum(I355:AJ355)   <- as written in H355  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2418793.418
[356] G="feed" | W:AJ="-"
    E:F,I:V  =E226   <- as written in E356  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=30067.97417, L=62183.28228, M=93274.92342, N=124366.5646, O=338898.8884, P=553431.2123, Q=767963.5362, R=951404.2189, S=1134844.902, T=1243665.646, U=-, V=-
    H  =sum(I356:AJ356)   <- as written in H356  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=5300101.148
[357] G="feed" | W:AJ="-"
    E:F,I:V  =E227   <- as written in E357  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=1657.300117, L=3314.600233, M=4971.90035, N=6629.200466, O=18064.57127, P=29499.94207, Q=40935.31288, R=50713.38357, S=60491.45425, T=66292.00466, U=-, V=-
    H  =sum(I357:AJ357)   <- as written in H357  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=282569.6699
[358] G="feed" | W:AJ="-"
    E:F,I:V  =E228   <- as written in E358  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=1437.563682, L=3375.90986, M=5470.787537, N=7294.383383, O=19877.19472, P=32460.00605, Q=45042.81739, R=55802.03288, S=66561.24837, T=72943.83383, U=-, V=-
    H  =sum(I358:AJ358)   <- as written in H358  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=310265.7777
[359] G="feed" | W:AJ="-"
    E:F,I:V  =E229   <- as written in E359  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=542.7239508, L=1085.447902, M=1628.171852, N=2170.895803, O=5915.691063, P=9660.486323, Q=13405.28158, R=16607.35289, S=19809.4242, T=21708.95803, U=-, V=-
    H  =sum(I359:AJ359)   <- as written in H359  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=92534.4336
[360] G="feed" | W:AJ="-"
    E:F,I:V  =E230   <- as written in E360  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=1821.696273, L=3675.00768, M=5512.511521, N=7350.015361, O=20028.79186, P=32707.56836, Q=45386.34485, R=56227.61751, S=67068.89017, T=73500.15361, U=-, V=-
    H  =sum(I360:AJ360)   <- as written in H360  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=313278.5972
[361] G="feed" | W:AJ="-"
    E:F,I:V  =E231   <- as written in E361  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=12987.59796, L=151175.6403, M=289363.6825, N=427551.7248, O=565739.7671, P=703927.8094, Q=831206.2694, R=945497.1315, S=945497.1315, T=945497.1315, U=-, V=-
    H  =sum(I361:AJ361)   <- as written in H361  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=5818443.886
[362] G="feed" | W:AJ="-"
    E:F,I:V  =E232   <- as written in E362  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=491.8835321, L=983.7670642, M=1475.650596, N=1967.534128, O=5361.5305, P=8755.526871, Q=12149.52324, R=15051.63608, S=17953.74892, T=19675.34128, U=-, V=-
    H  =sum(I362:AJ362)   <- as written in H362  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=83866.14222
[363] G="feed" | W:AJ="-"
    E:F,I:V  =E233   <- as written in E363  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=3804.020815, L=47567.38259, M=91048.22028, N=134529.058, O=178009.8957, P=221490.7334, Q=261538.8733, R=297500.4684, S=297500.4684, T=297500.4684, U=-, V=-
    H  =sum(I363:AJ363)   <- as written in H363  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1830489.589
[364] G="feed" | W:AJ="-"
    E:F,I:V  =E234   <- as written in E364  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=44911.48862, L=101903.8493, M=170977.0821, N=227969.4428, O=621216.7316, P=1014464.02, Q=1407711.309, R=1743966.237, S=2080221.166, T=2279694.428, U=-, V=-
    H  =sum(I364:AJ364)   <- as written in H364  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=9693035.755
[365] G="feed" | W:AJ="-"
    E:F,I:V  =E235   <- as written in E365  (pattern 1 of 2 in this row)
        values: E=Number of additional people reached by I…, F=#, I=0, J=0, K=2457.374029, L=5792.707075, M=10005.99914, N=13341.33218, O=36355.1302, P=59368.92822, Q=82382.72624, R=102061.1912, S=121739.6562, T=133413.3218, U=-, V=-
    H  =sum(I365:AJ365)   <- as written in H365  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=566918.3663
[366] E="Number of additional people reached by end of year due to Evidence Action's support, Rajasthan" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K279-K312-K340   <- as written in K366  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=694618.799, L=2237239.213, M=5052226.274, N=8509012.672, O=12170272.11, P=11888777.83, Q=11607283.56, R=10619761.29, S=9632239.022, T=8710734.955
    U:V  =U279-U312   <- as written in U366  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=8985810.796, V=8160583.274
[367] E="Number of additional people reached by end of year due to Evidence Action's support, Odisha" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K280-K313-K341   <- as written in K367  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=406798.002, L=1265704.895, M=2454287.987, N=4096528.748, O=5817252.285, P=5632613.614, Q=5447974.943, R=4914019.867, S=4380064.791, T=3878773.067
    U:V  =U280-U313   <- as written in U367  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=3969504.6, V=3515846.932
[368] E="Number of additional people reached by end of year due to Evidence Action's support, Jharkhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K281-K314-K342   <- as written in K368  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=289510.6756, L=954588.3321, M=2087330.006, N=3484027.717, O=4947473.69, P=4790441.654, Q=4633409.619, R=4179289.948, S=3725170.278, T=3298830.231
    U:V  =U281-U314   <- as written in U368  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=3375995.85, V=2990167.753
[369] E="Number of additional people reached by end of year due to Evidence Action's support, Assam" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K282-K315-K343   <- as written in K369  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=489553.3494, L=1653200.368, M=3530748.384, N=5893282.423, O=8368722.094, P=8103100.173, Q=7837478.252, R=7069328.373, S=6301178.493, T=5580018.241
    U:V  =U282-U315   <- as written in U369  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=5710544.984, V=5057911.271
[370] E="Number of additional people reached by end of year due to Evidence Action's support, Telangana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K283-K316-K344   <- as written in K370  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=377664.7794, L=1086272.922, M=2106357.172, N=3515786.555, O=4992572.646, P=4834109.177, Q=4675645.708, R=4217386.486, S=3759127.263, T=3328900.891
    U:V  =U283-U316   <- as written in U370  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=3406769.918, V=3017424.784
[371] E="Number of additional people reached by end of year due to Evidence Action's support, Gujarat" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K284-K317-K345   <- as written in K371  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=125.8745904, L=362.051657, M=702.0428188, N=1171.8016, O=1664.010179, P=1611.194758, Q=1558.379337, R=1405.642849, S=1252.906362, T=1109.513143
    U:V  =U284-U317   <- as written in U371  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1135.466666, V=1005.699047
[372] E="Number of additional people reached by end of year due to Evidence Action's support, Tamil Nadu" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K285-K318-K346   <- as written in K372  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=1004384.186, L=3068468.887, M=5949970.135, N=9931281.02, O=14102858.97, P=13655236.45, Q=13207613.93, R=11913137.99, S=10618662.04, T=9403372.395
    U:V  =U285-U318   <- as written in U372  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=9623334.322, V=8523524.685
[373] E="Number of additional people reached by end of year due to Evidence Action's support, Kerala" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K286-K319-K347   <- as written in K373  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=26111.38221, L=129506.9639, M=354399.823, N=700607.6431, O=1100408.005, P=975001.4572, Q=918729.2883, R=761014.0938, S=653829.0102, T=546643.9265
    U:V  =U286-U319   <- as written in U373  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=857480.6691, V=750295.5854
[374] E="Number of additional people reached by end of year due to Evidence Action's support, Uttarakhand" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K287-K320-K348   <- as written in K374  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=32592.99067, L=145843.8161, M=363549.2863, N=718695.0787, O=1128817, P=1000172.858, Q=942447.9231, R=780661.0296, S=670708.7719, T=560756.5142
    U:V  =U287-U320   <- as written in U374  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=879618.0615, V=769665.8038
[375] E="Number of additional people reached by end of year due to Evidence Action's support, Maharashtra" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K288-K321-K349   <- as written in K375  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=447731.4547, L=2003463.401, M=4994093.744, N=9872748.293, O=15506612.53, P=13739421.87, Q=12946451.7, R=10723977.49, S=9213558.128, T=7703138.762
    U:V  =U288-U321   <- as written in U375  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=12083354.92, V=10572935.56
[376] E="Number of additional people reached by end of year due to Evidence Action's support, Himachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K289-K322-K350   <- as written in K376  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=1888.632484, L=8451.061499, M=21066.21631, N=41645.484, O=65410.39684, P=57955.98718, Q=54611.05977, R=45236.16118, S=38864.87087, T=32493.58056
    U:V  =U289-U322   <- as written in U376  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=50970.32245, V=44599.03215
[377] E="Number of additional people reached by end of year due to Evidence Action's support, Arunachal Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K290-K323-K351   <- as written in K377  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=33371.07082, L=95984.83255, M=186121.1269, N=310660.5871, O=441151.7949, P=427149.7064, Q=413147.618, R=372655.0918, S=332162.5657, T=294147.0675
    U:V  =U290-U323   <- as written in U377  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=301027.7007, V=266624.5349
[378] E="Number of additional people reached by end of year due to Evidence Action's support, Bihar" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K291-K324-K352   <- as written in K378  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=907163.3273, L=2609263.591, M=5059539.795, N=8445035.923, O=11992325.1, P=11611690.59, Q=11231056.08, R=10130302.23, S=9029548.376, T=7996130.359
    U:V  =U291-U324   <- as written in U378  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=8183174.344, V=7247954.419
[379] E="Number of additional people reached by end of year due to Evidence Action's support, Chhattisgarh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K292-K325-K353   <- as written in K379  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=436133.6532, L=1450511.222, M=3192823.313, N=5329241.131, O=7567758.475, P=7327559.013, Q=7087359.551, R=6392728.675, S=5698097.799, T=5045959.211
    U:V  =U292-U325   <- as written in U379  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=5163993.344, V=4573822.676
[380] E="Number of additional people reached by end of year due to Evidence Action's support, Goa" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K293-K326-K354   <- as written in K380  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
    U:V  =U293-U326   <- as written in U380  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=0, V=0
[381] E="Number of additional people reached by end of year due to Evidence Action's support, Haryana" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K294-K327-K355   <- as written in K381  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=458695.9169, L=1319341.864, M=2558293.722, N=4270127.969, O=6063770.869, P=5871307.737, Q=5678844.604, R=5122262.033, S=4565679.462, T=4043144.422
    U:V  =U294-U327   <- as written in U381  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=4137720.9, V=3664838.511
[382] E="Number of additional people reached by end of year due to Evidence Action's support, Karnataka" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K295-K328-K356   <- as written in K382  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=972197.8316, L=2891522.626, M=5606859.286, N=9358583.984, O=13289603.81, P=12867793.88, Q=12445983.95, R=11226155.23, S=10006326.51, T=8861117.725
    U:V  =U295-U328   <- as written in U382  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=9068395.333, V=8032007.295
[383] E="Number of additional people reached by end of year due to Evidence Action's support, Manipur" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K296-K329-K357   <- as written in K383  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=53586.0371, L=154128.9108, M=298866.4543, N=498847.3351, O=708385.3131, P=685901.2749, Q=663417.2366, R=598395.8287, S=533374.4208, T=472330.5332
    U:V  =U296-U329   <- as written in U383  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=483379.2007, V=428135.8634
[384] E="Number of additional people reached by end of year due to Evidence Action's support, Meghalaya" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K297-K330-K358   <- as written in K384  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=46481.22572, L=156979.8085, M=328855.1175, N=548902.3495, O=779465.651, P=754725.534, Q=729985.417, R=658439.6733, S=586893.9297, T=519724.816
    U:V  =U297-U330   <- as written in U384  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=531882.1216, V=471095.5935
[385] E="Number of additional people reached by end of year due to Evidence Action's support, Mizoram" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K298-K331-K359   <- as written in K385  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=17548.07441, L=50473.32742, M=97871.21912, N=163359.9092, O=231978.3073, P=224615.3524, Q=217252.3975, R=195959.5278, S=174666.6582, T=154676.326
    U:V  =U298-U331   <- as written in U385  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=158294.4856, V=140203.6873
[386] E="Number of additional people reached by end of year due to Evidence Action's support, Nagaland" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K299-K332-K360   <- as written in K386  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=58901.51284, L=170887.8571, M=331363.1925, N=553088.6559, O=785410.3914, P=760481.5893, Q=735552.7872, R=663461.3866, S=591369.9859, T=523688.5945
    U:V  =U299-U332   <- as written in U386  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=535938.6201, V=474688.492
[387] E="Number of additional people reached by end of year due to Evidence Action's support, Punjab" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K300-K333-K361   <- as written in K387  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=71864.70871, L=321572.9255, M=801594.5461, N=1584660.119, O=2488943.273, P=2205294.134, Q=2078015.674, R=1721289.65, S=1478854.488, T=1236419.326
    U:V  =U300-U333   <- as written in U387  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1939481.295, V=1697046.133
[388] E="Number of additional people reached by end of year due to Evidence Action's support, Sikkim" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K301-K334-K362   <- as written in K388  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=15904.2342, L=45745.16848, M=88702.99695, N=148056.9432, O=210247.4177, P=203574.1978, Q=196900.9779, R=177602.7473, S=158304.5167, T=140186.8066
    U:V  =U301-U334   <- as written in U388  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=143466.0302, V=127069.9125
[389] E="Number of additional people reached by end of year due to Evidence Action's support, Tripura" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K302-K335-K363   <- as written in K389  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=21048.91518, L=101182.8516, M=252221.551, N=498612.9646, O=783145.4639, P=693895.3233, Q=653847.1834, R=541603.4169, S=465321.2455, T=389039.0741
    U:V  =U302-U335   <- as written in U389  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=610257.3711, V=533975.1998
[390] E="Number of additional people reached by end of year due to Evidence Action's support, Uttar Pradesh" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K303-K336-K364   <- as written in K390  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=1452138.132, L=4738528.993, M=10277622.38, N=17154700.57, O=24360434.71, P=23587238.35, Q=22814041.99, R=20578041.7, S=18342041.42, T=16242822.8
    U:V  =U303-U336   <- as written in U390  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=16622771.87, V=14723026.51
[391] E="Number of additional people reached by end of year due to Evidence Action's support, West Bengal" | F="#" | G="calc" | I:J="-" | W:AJ="-"
    K:T  =K304-K337-K365   <- as written in K391  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=79455.09359, L=269360.879, M=601471.726, N=1003935.247, O=1425632.522, P=1380383.17, Q=1335133.818, R=1204277.585, S=1073421.352, T=950569.9181
    U:V  =U304-U337   <- as written in U391  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=972805.4717, V=861627.7035
[392] E="Number of additional people reached by end of year due to Evidence Action's support" | F="#" | G="calc" | H:J="-" | W:AJ="-"
    K:V  =sum(K366:K391)   <- as written in K392  fmt #,##0
        values: K=8395469.859, L=26928586.77, M=56596937.5, N=96632601.12, O=139330316.8, P=133280052.1, Q=128553743.6, R=114808393.1, S=102030718.3, T=89914729.06, U=97797108, V=86646076.91
[394] C="Expected additional reach due to Evidence Action, adjusted for success of Evidence Action's program and discount rate"
[395] E="Cumulative probability of program success by end of year" | H:J="-" | W:AJ="-"
    K:O  =Inputs!$L$70   <- as written in K395  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.95, L=0.95, M=0.95, N=0.95, O=0.95
    P:V  =Inputs!$L$74   <- as written in P395  (pattern 2 of 2 in this row)  fmt 0%
        values: P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7
[396] E="Yearly adjustment factor for intertemporal uncertainty in people reached" | F="%" | G="feed" | H="-" | W:AJ="-"
    I:J  =I127   <- as written in I396  (pattern 1 of 2 in this row)  fmt 0.0%
        values: I=-, J=-
    K:V  =(1/(1+$H$14))^K38   <- as written in K396  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.9851487593, L=0.9802475217, M=0.9753706684, N=0.970518078, O=0.9656896298, P=0.9608852038, Q=0.9561046804, R=0.9513479407, S=0.9466148664, T=0.9419053397, U=0.9372192434, V=0.9325564611
[397] E="Number of additional people reached by end of year due to Evidence Action's support, adjusted for risk that Evidence Action's program is discontinued" | F="#" | G="calc" | H:J="-" | W:AJ="-"
    K:V  =K392*K395*K396   <- as written in K397  fmt #,##0
        values: K=7857247.38, L=25076846.42, M=52442843.12, N=89094502, O=127822350, P=89646781.03, Q=86037585.18, R=76455909.87, S=67608656.34, T=59283814.39, U=64160132.1, V=56561651.2
[398] E="Adjustment factor for intertemporal uncertainty" | F="%" | G="calc" | I:AJ="-"
    H  =sumproduct(K395:V395,K392:V392,K396:V396)/sumproduct(K395:V395,K392:V392)   <- as written in H398  fmt 0%
        values: H=0.9564005724
[399] E="Probability of program success" | F="%" | G="calc" | I:AJ="-"
    H  =average.weighted(K395:V395,K392:V392)   <- Google-only formula recovered from the export wrapper, as in H399; the stored result is all the export keeps  fmt 0%
        values: H=0.7758348235
```
