# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="main"
    F,H:AC  =F239   <- as written in F4
        values: F=xbenchmark, H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | G="input"
    F,I:AC  =Inputs!F8   <- as written in F8
        values: F=$, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | G="input"
    F,H:AC  =Inputs!F11   <- as written in F11
        values: F=%, H=-, I=0.957403, J=0.956397, K=0.944143, L=0.944143, M=0.944143, N=0.9613383, O=0.962933, P=0.95396, Q=0.958677, R=0.962056, S=0.957101, T=0.959273, U=0.957101, V=0.957101, W=0.957101, X=0.95754, Y=0.957101, Z=0.957205, AA=0.962523, AB=0.957101, AC=0.957101
[12] E="Percentage of total costs covered by other philanthropic actors" | G="input"
    F,H:AC  =Inputs!F12   <- as written in F12
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[13] E="Percentage of total costs covered by domestic governments" | G="input"
    F,H:AC  =Inputs!F13   <- as written in F13
        values: F=%, H=-, I=0.042597, J=0.043603, K=0.0560289, L=0.0560289, M=0.0560289, N=0.0386617, O=0.0386617, P=0.04604, Q=0.041323, R=0.037944, S=0.042899, T=0.040727, U=0.042899, V=0.042899, W=0.042899, X=0.04246, Y=0.042899, Z=0.042795, AA=0.037477, AB=0.042899, AC=0.042899
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AC  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=1044492.236, J=1045590.9, K=1059161.589, L=1059161.589, M=1059161.589, N=1040216.54, O=1038493.852, P=1048261.982, Q=1043104.195, R=1039440.532, S=1044821.811, T=1042456.11, U=1044821.811, V=1044821.811, W=1044821.811, X=1044342.795, Y=1044821.811, Z=1044708.291, AA=1038936.212, AB=1044821.811, AC=1044821.811
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AC  =I11*I$16   <- as written in I19  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AC  =I12*I$16   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:AC  =I13*I$16   <- as written in I21  fmt "$"#,##0
        values: I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AC  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AC  =I21   <- as written in I25  fmt "$"#,##0
        values: I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[27] C="Cost per net"
[28] E="Total cost per insecticide-treated net (ITN) distributed" | G="input"
    F,H:AC  =Inputs!F16   <- as written in F28
        values: F=$, H=-, I=4.89, J=4.79932, K=4.95, L=4.85, M=4.44, N=4.34117, O=4.82, P=3.85, Q=4.84, R=5.27, S=4.18, T=4.91, U=4.18, V=4.18, W=4.18, X=4.71, Y=4.18, Z=4.67, AA=5.34, AB=4.91, AC=4.18
[29] E="Upstream costs per ITN distributed" | F="$" | G="calc" | H="-"
    I:AC  =(I24/I16)*I28   <- as written in I29  fmt "$"#,##0.00
        values: I=4.68170067, J=4.59005525, K=4.67350785, L=4.57909355, M=4.19199492, N=4.173332988, O=4.64133706, P=3.672746, Q=4.63999668, R=5.07003512, S=4.00068218, T=4.71003043, U=4.00068218, V=4.00068218, W=4.00068218, X=4.5100134, Y=4.00068218, Z=4.47014735, AA=5.13987282, AB=4.69936591, AC=4.00068218
[30] E="Cost per under-5 targeted"
    I:AC  =I28/I40/I50   <- as written in I30  fmt "$"#,##0.00
        values: I=13.5775618, J=17.33046259, K=17.27293144, L=17.2905138, M=15.49329608, N=14.35530066, O=17.49098714, P=14.11196714, Q=21.67017687, R=26.30744423, S=18.41674323, T=15.43126172, U=19.58864075, V=19.20176521, W=21.56481104, X=21.81038189, Y=19.17695913, Z=21.53686215, AA=28.74875837, AB=22.85776229, AC=22.19525666
[31] A="Outputs"
[33] C="Target population"
[34] E="Number of ITNs distributed" | F="#" | G="calc" | H="-"
    I:AC  =I19/I29   <- as written in I34  fmt #,##0
        values: I=213597.5942, J=217862.3013, K=213972.0382, L=218383.8328, M=238549.9074, N=239616.6333, O=215455.1559, P=272275.8394, Q=215517.3956, R=197237.2925, S=249957.371, T=212312.8534, U=249957.371, V=249957.371, W=249957.371, X=221728.8312, Y=249957.371, Z=223706.2722, AA=194557.3432, AB=212794.6662, AC=249957.371
[35] E="People in the population per ITN distributed"
    F:AC  =Inputs!F21   <- as written in F35
        values: F=#, G=input, H=1.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[36] E="People in the target population" | F="#" | G="calc" | H="-"
    I:AC  =I34*$H35   <- as written in I36  fmt #,##0
        values: I=384475.6696, J=392152.1424, K=385149.6687, L=393090.899, M=429389.8333, N=431309.9399, O=387819.2807, P=490096.5109, Q=387931.3121, R=355027.1265, S=449923.2678, T=382163.136, U=449923.2678, V=449923.2678, W=449923.2678, X=399111.8962, Y=449923.2678, Z=402671.29, AA=350203.2177, AB=383030.3991, AC=449923.2678
[38] C="ITN usage"
[39] E="Proportion of distributed ITNs that are used"
    F:AC  =Inputs!F24   <- as written in F39
        values: F=%, G=input, H=-, I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.72508, O=0.72508, P=0.7, Q=0.6018, R=0.4737, S=0.7564, T=0.8273, U=0.4538, V=0.5391, W=0.4584, X=0.7485, Y=0.2807, Z=0.7289, AA=0.576, AB=0.5384, AC=0.5676
[40] E="People sleeping under each used ITN" | G="input"
    F,H:AC  =Inputs!F25   <- as written in F40
        values: F=#, H=-, I=1.738, J=1.88525, K=1.8492, L=1.81, M=1.8492, N=1.7129, O=1.7129, P=1.77, Q=1.7129, R=1.7129, S=1.7129, T=1.7129, U=1.7129, V=1.7129, W=1.7129, X=1.7129, Y=1.7129, Z=1.7129, AA=1.7129, AB=1.7129, AC=1.7129
[41] E="People sleeping under distributed ITNs immediately following a distribution" | F="#" | G="calc" | H="-"
    I:AC  =I34*I39*I40   <- as written in I41  fmt #,##0
        values: I=252479.0163, J=265128.6754, K=298352.3984, L=245070.3371, M=332622.6063, N=297601.3502, O=267593.0483, P=337349.765, Q=222160.3357, R=160038.4831, S=323854.1583, T=300864.759, U=194295.3689, V=230816.7329, W=196264.868, X=284279.7873, Y=120182.261, Z=279304.6207, AA=191956.1893, AB=196244.6376, AC=243019.0643
[42] E="Proportion of target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I41/I36   <- as written in I42  fmt 0%
        values: I=0.6566839889, J=0.6760862603, K=0.7746401533, L=0.6234444444, M=0.7746401533, N=0.6899941844, O=0.6899941844, P=0.6883333333, Q=0.5726795667, R=0.4507781833, S=0.7197986444, T=0.7872678722, U=0.4318411222, V=0.51301355, W=0.4362185333, X=0.7122809167, Y=0.2671172389, Z=0.6936293389, AA=0.548128, AB=0.5123474222, AC=0.5401344667
[43] E="Adjustment for higher ITN use among people under age 5"
    F:AC  =Inputs!F26   <- as written in F43  fmt 0%
        values: F=%, G=input, H=-%, I=0.12381, J=0.125503, K=0.12381, L=0.12381, M=0.12381, N=0.12381, O=0.12381, P=0.12381, Q=0.12381, R=0.12381, S=0.12381, T=0.12381, U=0.12381, V=0.12381, W=0.12381, X=0.12381, Y=0.12381, Z=0.12381, AA=0.12381, AB=0.12381, AC=0.12381
[44] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I42*(1+I43)   <- as written in I44  fmt 0%
        values: I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7754223644, O=0.7754223644, P=0.7735558833, Q=0.6435830238, R=0.5065890302, S=0.8089169146, T=0.8847395075, U=0.4853073716, V=0.5765297576, W=0.4902267499, X=0.800468417, Y=0.3001890242, Z=0.7795075873, AA=0.6159917277, AB=0.5757811566, AC=0.607008515
[46] C="Age distribution of population"
[47] E="Total population"
    F:AC  =Inputs!F29   <- as written in F47
        values: F=#, G=input, H=-, I=19287347.33, J=33836061.83, K=94250310.8, L=94250310.8, M=94250310.8, N=107233073, O=71474961, P=20949918.4, Q=5414750, R=7506871, S=729838, T=4613820, U=3861890, V=1692628, W=5224428, X=8034359, Y=12623922, Z=3011449, AA=5598175, AB=3884494, AC=3928741
[48] E="Population under age 5"
    F:AC  =Inputs!F30   <- as written in F48
        values: F=#, G=input, H=-, I=3996775.92, J=4970274.94, K=14606227.34, L=14606227.34, M=14606227.34, N=18931771, O=11498856, P=3229105.56, Q=706040, R=877928, S=96707, T=857055, U=481105, V=215112, W=591204, X=1012924, Y=1606419, Z=381222, AA=607067, AB=487136, AC=431954
[49] E="Population age 5-14"
    F:AC  =Inputs!F31   <- as written in F49
        values: F=#, G=input, H=-, I=5865073.64, J=8202821.68, K=25596507.3, L=25596507.3, M=25596507.3, N=30997641, O=19899387, P=5961078.94, Q=1375589, R=1889964, S=183821, T=1568098, U=873743, V=398408, W=1351272, X=1939847, Y=3185924, Z=764359, AA=1290540, AB=945810, AC=911227
[50] E="Proportion of population under age 5" | F="#" | G="calc" | H="-"
    I:AC  =I48/I47   <- as written in I50  fmt 0%
        values: I=0.207222686, J=0.1468928318, K=0.1549727233, L=0.1549727233, M=0.1549727233, N=0.1765478734, O=0.1608795002, P=0.1541345173, Q=0.1303919849, R=0.1169499249, S=0.1325047476, T=0.185758222, U=0.1245776032, V=0.1270875822, W=0.1131614791, X=0.1260740278, Y=0.1272519745, Z=0.126590887, AA=0.1084401613, AB=0.1254052651, AC=0.1099471816
[51] E="Proportion of population age 5-14" | F="#" | G="calc" | H="-"
    I:AC  =I49/I47   <- as written in I51  fmt 0%
        values: I=0.3040891803, J=0.2424283807, K=0.2715800837, L=0.2715800837, M=0.2715800837, N=0.2890679166, O=0.2784106031, P=0.2845394825, Q=0.2540447851, R=0.2517645501, S=0.2518654825, T=0.3398697825, U=0.2262475109, V=0.2353783584, W=0.2586449655, X=0.2414439036, Y=0.2523719649, Z=0.2538176805, AA=0.2305286991, AB=0.2434834498, AC=0.2319386796
[52] E="Proportion of population over age 14" | F="#" | G="calc" | H="-"
    I:AC  =1-SUM(I50:I51)   <- as written in I52  fmt 0%
        values: I=0.4886881337, J=0.6106787874, K=0.5734471929, L=0.5734471929, M=0.5734471929, N=0.53438421, O=0.5607098967, P=0.5613260002, Q=0.6155632301, R=0.631285525, S=0.6156297699, T=0.4743719954, U=0.6491748859, V=0.6375340595, W=0.6281935554, X=0.6324820686, Y=0.6203760606, Z=0.6195914326, AA=0.6610311396, AB=0.631111285, AC=0.6581141389
[54] C="Age breakdown of target population"
[55] E="People under age 5 in the target population" | F="#" | G="calc" | H="-"
    I:AC  =I$36*I50   <- as written in I55  fmt #,##0
        values: I=79672.08097, J=57604.3387, K=59687.69305, L=60918.36713, M=66543.71184, N=76146.85267, O=62392.17203, P=75540.78914, Q=50583.13377, R=41520.3958, S=59616.96906, T=70989.94468, U=56050.36233, V=57179.66026, W=50913.98248, X=50317.6443, Y=57253.62419, Z=50974.51576, AA=37976.09341, AB=48034.02875, AC=49467.79521
[56] E="People age 5-14 in the target population" | F="#" | G="calc" | H="-"
    I:AC  =I$36*I51   <- as written in I56  fmt #,##0
        values: I=116914.8912, J=95068.80888, K=104598.9793, L=106755.6593, M=116613.7269, N=124677.8657, O=107972.9998, P=139451.8076, Q=98551.9268, R=89383.24478, S=113320.1409, T=129885.7019, U=101794.0195, V=105902.2002, W=116370.3881, X=96363.1342, Y=113548.0192, Z=102205.0928, AA=80731.89219, AB=93261.56296, AC=104354.6087
[57] E="People over age 14 in the target population" | F="#" | G="calc" | H="-"
    I:AC  =I$36*I52   <- as written in I57  fmt #,##0
        values: I=187888.6974, J=239478.9948, K=220862.9964, L=225416.8726, M=246232.3946, N=230485.2215, O=217454.1088, P=275103.9142, Q=238796.2515, R=224123.4859, S=276986.1578, T=181287.4894, U=292078.886, V=286841.4074, W=282638.8973, X=252431.1177, Y=279121.6245, Z=249491.6814, AA=231495.2321, AB=241734.8074, AC=296100.864
[59] C="Effective coverage for people under age 5"
[60] D="In the absence of a distribution"
[61] G="supp"
    E:F,H:AC  =Coverage!E71   <- as written in E61
        values: E=Effective ITN coverage rate among people…, F=%, H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.1787645699, O=0.1575049929, P=0.1904878743, Q=0.1867400086, R=0.1551776327, S=0.1691387505, T=0.3400405029, U=0.1207251813, V=0.1388320014, W=0.1347062057, X=0.2425611795, Y=0.08112221742, Z=0.1713089017, AA=0.1721681872, AB=0.1604160402, AC=0.1527422991
[62] E="Adjustment for ITNs from routine channels disproportionally covering very young children"
    F:AC  =Inputs!F34   <- as written in F62
        values: F=%, G=input, H=-, I=-0.099322, J=-0.15, K=-0.2076579462, L=-0.205166, M=-0.205166, N=0, O=-0.144614, P=-0.204316, Q=-0.1, R=-0.22854, S=-0.15413, T=-0.1, U=-0.20925, V=-0.21595, W=-0.22424, X=-0.05, Y=-0.21678, Z=-0.05, AA=-0.22537, AB=-0.20408, AC=-0.20948
[63] E="Adjustment for the effect of the grant being to speed up campaigns"
    F:P  =Inputs!F35   <- as written in F63
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=-0.3366667, P=0
[64] D="1st year following a distribution"
[65] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | G="supp"
    F,H:AC  =Coverage!F80   <- as written in F65  fmt 0%
        values: F=%, H=-, I=0.5987328839, J=0.6359692913, K=0.7118339743, L=0.603862608, M=0.7155082739, N=0.6592673137, O=0.652565943, P=0.6465703733, Q=0.5810135393, R=0.4796494758, S=0.6772792366, T=0.7622813725, U=0.4463316849, V=0.516423301, W=0.4575605352, X=0.6934920879, Y=0.2930263083, Z=0.6594813034, AA=0.5574701288, AB=0.5265420383, AC=0.5428386071
[66] E="Increase in effective coverage achieved for people under age 5 in the 1st year following a distribution" | F="ppt" | G="calc" | H="-"
    I:P  =(I65-I61)*(1+I62)*(1+I63)   <- as written in I66  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.3777509894, J=0.3865742433, K=0.4310950909, L=0.3508289823, M=0.4230597235, N=0.4805027438, O=0.2809005624, P=0.3628975472
    Q:AC  =(Q65-Q61)*(1+Q62)   <- as written in Q66  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.3548461776, R=0.2503170481, S=0.429820793, T=0.3800167827, U=0.2574733427, V=0.2960504585, W=0.2504574746, X=0.4283843629, Y=0.1659675221, Z=0.4637637816, AA=0.298466443, AB=0.2914070044, AC=0.3083789334
[67] D="2nd year following a distribution"
[68] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | G="supp"
    F,H:AC  =Coverage!F85   <- as written in F68
        values: F=%, H=-, I=0.428842427, J=0.4584746949, K=0.4218270827, L=0.3964267448, M=0.4616900501, N=0.5181013291, O=0.5097356472, P=0.4672343117, Q=0.4643671689, R=0.3862114441, S=0.5292183679, T=0.6156074807, U=0.3551309338, V=0.4091336176, W=0.366127271, X=0.5529111471, Y=0.2354134508, Z=0.5169741844, AA=0.4449099021, AB=0.4206463428, AC=0.430729417
[69] E="Increase in effective coverage achieved for people under age 5 in the 2nd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:P  =(I68-I61)*(1+I62)*(1+I63)   <- as written in I69  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.2247343924, J=0.2357038362, K=0.2013104348, L=0.1859519054, M=0.2213163694, N=0.3393367592, O=0.199857793, P=0.2202027123
    Q:AC  =(Q68-Q61)*(1+Q62)   <- as written in Q69  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.2498644443, R=0.1782333441, S=0.3045805459, T=0.24801028, U=0.1853563488, V=0.2119299822, W=0.1795272056, X=0.2948324692, Y=0.1208439798, Z=0.3283820186, AA=0.2112739146, AB=0.2071225024, AC=0.2197543764
[70] D="3rd year following a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | G="supp"
    F,H:AC  =Coverage!F90   <- as written in F71  fmt 0%
        values: F=%, H=-, I=0.3138317595, J=0.331348556, K=0.2532815334, L=0.2704367434, M=0.3083078722, N=0.4024083276, O=0.3923475113, P=0.338988151, Q=0.3688723957, R=0.309380504, S=0.4076966731, T=0.4982430852, U=0.279808353, V=0.3207262151, W=0.2907459432, X=0.4387020894, Y=0.1875998776, Z=0.4000445329, AA=0.3525627947, AB=0.3336316471, AC=0.3385165239
[72] E="Increase in effective coverage achieved for people under age 5 in the 3rd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:P  =(I71-I61)*(1+I62)*(1+I63)   <- as written in I72  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1211468144, J=0.1276466182, K=0.06776470806, L=0.0858107687, M=0.09940299941, N=0.2236437578, O=0.1332510583, P=0.1181592942
    Q:AC  =(Q71-Q61)*(1+Q62)   <- as written in Q72  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.1639191484, R=0.1189613471, S=0.20178899, T=0.142382324, U=0.125795018, V=0.1426141583, W=0.1210493867, X=0.1863338643, Y=0.08339543298, Z=0.2172988496, AA=0.1397390748, AB=0.1378657658, AC=0.1468582402
[74] A="Outcomes"
[76] C="Mortality reduction among people under age 5"
[77] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis"
    F:AC  =Inputs!F158   <- as written in F77
        values: F=%, G=input, H=0.45, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[78] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | G="supp"
    F,H:AC  =Coverage!F18   <- as written in F78
        values: F=ppt, H=0.6005833053, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[79] E="Implied reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AC="-"
    H  =H77/H78   <- as written in H79  fmt 0%
        values: H=0.7492715765
[80] E="Internal validity adjustment"
    F:AC  =Inputs!F159   <- as written in F80
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[81] E="External validity adjustment"
    F:AC  =Inputs!F160   <- as written in F81
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[82] E="Expected reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AC="-"
    H  =H79*(1+H80)*(1+H81)   <- as written in H82  fmt 0%
        values: H=0.6762175978
[83] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="input"
    F,H:AC  =Inputs!F161   <- as written in F83
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[84] E="Expected reduction in malaria mortality for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AC="-"
    H  =H82*H83   <- as written in H84  fmt 0%
        values: H=0.6762175978
[85] D="1st year following a distribution"
[86] G="feed"
    E:F,H:AC  =E66   <- as written in E86
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.3777509894, J=0.3865742433, K=0.4310950909, L=0.3508289823, M=0.4230597235, N=0.4805027438, O=0.2809005624, P=0.3628975472, Q=0.3548461776, R=0.2503170481, S=0.429820793, T=0.3800167827, U=0.2574733427, V=0.2960504585, W=0.2504574746, X=0.4283843629, Y=0.1659675221, Z=0.4637637816, AA=0.298466443, AB=0.2914070044, AC=0.3083789334
[87] E="Insecticide resistance adjustment for distributed ITNs in the 1st year following a distribution"
    F:AC  ='Insecticide resistance'!F67   <- as written in F87
        values: F=%, G=calc, H=-, I=-0.06050548858, J=-0.05, K=-0.05305406083, L=-0.08050270768, M=-0.08050270768, N=-0.04072260029, O=-0.04777342407, P=-0.04051240731, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05
[88] E="Expected reduction in malaria mortality for people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H$84*I86*(1+I87)   <- as written in I88  fmt 0%
        values: I=0.2399862317, J=0.2483378908, K=0.2760480807, L=0.2181385324, M=0.2630501807, N=0.3116926442, O=0.1808753463, P=0.2354560557, Q=0.2279555683, R=0.1608053533, S=0.2761197649, T=0.2441253341, U=0.165402605, V=0.1901848033, W=0.1608955643, X=0.2751969926, Y=0.1066186511, Z=0.2979249688, AA=0.1917368481, AB=0.1872018173, AC=0.1981046985
[89] D="2nd year following a distribution"
[90] G="feed"
    E:F,H:AC  =E69   <- as written in E90
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.2247343924, J=0.2357038362, K=0.2013104348, L=0.1859519054, M=0.2213163694, N=0.3393367592, O=0.199857793, P=0.2202027123, Q=0.2498644443, R=0.1782333441, S=0.3045805459, T=0.24801028, U=0.1853563488, V=0.2119299822, W=0.1795272056, X=0.2948324692, Y=0.1208439798, Z=0.3283820186, AA=0.2112739146, AB=0.2071225024, AC=0.2197543764
[91] E="Insecticide resistance adjustment for distributed ITNs in the 2nd year following a distribution"
    F:AC  ='Insecticide resistance'!F68   <- as written in F91
        values: F=%, G=calc, H=-, I=-0.07920150614, J=-0.05, K=-0.05782763848, L=-0.1270096676, M=-0.1270096676, N=-0.06712475538, O=-0.05410994129, P=-0.06719973429, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05
[92] E="Expected reduction in malaria mortality for people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H$84*I90*(1+I91)   <- as written in I92  fmt 0%
        values: I=0.1399331495, J=0.1514177278, K=0.1282576019, L=0.1097732534, M=0.1306500078, N=0.2140626734, O=0.1278345412, P=0.1388985761, Q=0.1605145976, R=0.1144982976, S=0.1956645888, T=0.15932347, U=0.1190741637, V=0.1361452443, W=0.1153294829, X=0.1894023588, Y=0.07763098447, Z=0.2109548148, AA=0.1357237821, AB=0.133056887, AC=0.1411716877
[93] D="3rd year following a distribution"
[94] G="feed"
    E:F,H:AC  =E72   <- as written in E94
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.1211468144, J=0.1276466182, K=0.06776470806, L=0.0858107687, M=0.09940299941, N=0.2236437578, O=0.1332510583, P=0.1181592942, Q=0.1639191484, R=0.1189613471, S=0.20178899, T=0.142382324, U=0.125795018, V=0.1426141583, W=0.1210493867, X=0.1863338643, Y=0.08339543298, Z=0.2172988496, AA=0.1397390748, AB=0.1378657658, AC=0.1468582402
[95] E="Insecticide resistance adjustment for distributed ITNs in the 3rd year following a distribution"
    F:AC  ='Insecticide resistance'!F69   <- as written in F95
        values: F=%, G=calc, H=-, I=-0.09948883299, J=-0.05, K=-0.06354602926, L=-0.1788230618, M=-0.1788230618, N=-0.09493214116, O=-0.06078371388, P=-0.09615210614, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05
[96] E="Expected reduction in malaria mortality for people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H$84*I94*(1+I95)   <- as written in I96  fmt 0%
        values: I=0.07377132265, J=0.08200104505, K=0.04291177467, L=0.04765023044, M=0.05519791863, N=0.1368750818, O=0.08462969002, P=0.07221870675, Q=0.1053027621, R=0.07642156855, S=0.1296306027, T=0.09146736148, U=0.08081156463, V=0.09161629333, W=0.07776293923, X=0.1197021262, Y=0.05357378639, Z=0.1395942408, AA=0.0897693204, AB=0.08856589412, AC=0.09434272009
[97] D="Mortalities averted among people under age 5"
[98] E="Annual malaria mortality rate among 1-59-month-olds" | G="supp"
    F,H:AC  ='Malaria mortality'!F28   <- as written in F98
        values: F=%, H=-, I=0.002836437721, J=0.001879882039, K=0.003649272859, L=0.005837450775, M=0.003056150536, N=0.0031444, O=0.003694614747, P=0.0008611107088, Q=0.005825376483, R=0.003266761823, S=0.002366899844, T=0.003707773931, U=0.002872470478, V=0.004467252124, W=0.003506852289, X=0.003148660476, Y=0.005406623609, Z=0.003955648378, AA=0.002622965118, AB=0.003404729198, AC=0.004488076911
[99] E="Indirect malaria deaths per direct malaria death"
    F:AC  =Inputs!F162   <- as written in F99
        values: F=#, G=input, H=-, I=0.73149, J=0.6897116304, K=0.5686773177, L=0.573562193, M=0.573562193, N=0.63247, O=0.63857, P=0.7551462331, Q=0.51305, R=0.53133, S=0.63781, T=0.6326, U=0.5305, V=0.51189, W=0.54884, X=0.59379, Y=0.48128, Z=0.60157, AA=0.55457, AB=0.51858, AC=0.53329
[100] E="Total malaria-attributable mortality rate among 1-59-month-olds (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:AC  =I98*(1+I99)   <- as written in I100  fmt 0.00%
        values: I=0.00491126355, J=0.003176458546, K=0.00572453156, L=0.009185591842, M=0.00480904294, N=0.005133138668, O=0.006053884886, P=0.001511375217, Q=0.008814085888, R=0.005002490382, S=0.003876532234, T=0.006053311719, U=0.004396316067, V=0.006753993814, W=0.005431553099, X=0.005018303579, Y=0.008008723419, Z=0.006335247773, AA=0.004077582883, AB=0.005170353665, AC=0.006881523447
[101] G="supp"
    E:F,H:AC  ='Malaria mortality'!E42   <- as written in E101
        values: E=Malaria-attributable mortality reduction…, F=ppt, H=-, I=0.000390375, J=6.106257459e-05, K=0, L=0, M=0, N=0.0001364605967, O=0.0003771509019, P=0, Q=0, R=0, S=0, T=0.000575, U=0, V=0, W=0, X=0.000325, Y=0, Z=0.000525, AA=0, AB=0, AC=0
[102] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC)" | F="%" | G="calc" | H="-"
    I:AC  =I100-I101   <- as written in I102  fmt 0.00%
        values: I=0.00452088855, J=0.003115395971, K=0.00572453156, L=0.009185591842, M=0.00480904294, N=0.004996678071, O=0.005676733984, P=0.001511375217, Q=0.008814085888, R=0.005002490382, S=0.003876532234, T=0.005478311719, U=0.004396316067, V=0.006753993814, W=0.005431553099, X=0.004693303579, Y=0.008008723419, Z=0.005810247773, AA=0.004077582883, AB=0.005170353665, AC=0.006881523447
[103] E="Adjustment for malaria-attributable mortality averted by malaria vaccines"
    F:AC  =Inputs!F163   <- as written in F103
        values: F=%, G=input, H=-, I=-0.024504, J=-0.108555, K=-0.051488, L=-0.107855, M=-0.107855, N=0, O=-0.107855, P=0, Q=-0.029405, R=-0.07, S=-0.11, T=-0.065106, U=-0.07, V=-0.07, W=-0.07, X=-0.065106, Y=-0.07, Z=-0.029405, AA=-0.07, AB=-0.07, AC=-0.07
[104] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC and vaccines)" | F="%" | G="calc" | H="-"
    I:AC  =I102*(1+I103)   <- as written in I104  fmt 0.00%
        values: I=0.004410108697, J=0.002777204162, K=0.005429786879, L=0.008194879834, M=0.004290363613, N=0.004996678071, O=0.00506446984, P=0.001511375217, Q=0.008554907693, R=0.004652316055, S=0.003450113688, T=0.005121640756, U=0.004088573942, V=0.006281214247, W=0.005051344382, X=0.004387741356, Y=0.007448112779, Z=0.005639397437, AA=0.003792152082, AB=0.004808428909, AC=0.006399816806
[105] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets"
    F:AC  =Inputs!F164   <- as written in F105
        values: F=%, G=input, H=-, I=0.44971, J=0.6350548306, K=0.6475995611, L=0.67518, M=0.67518, N=0.4632, O=0.50267, P=0.53928, Q=0.21, R=0.15, S=0.28, T=0.5, U=0.28, V=0.21, W=0.18, X=0.32, Y=0.15, Z=0.33, AA=0.13, AB=0.32, AC=0.19
[106] E="Expected reduction in malaria-attributable mortality among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:AC  =$H84*(1+AVERAGE(I87,I91,I95))*I105   <- as written in I106  fmt 0%
        values: I=0.2798551874, J=0.4079634894, K=0.4124565261, L=0.3977723881, M=0.3977723881, N=0.2920521902, O=0.3214833444, P=0.3398895252, Q=0.1349054108, R=0.09636100768, S=0.179873881, T=0.3212033589, U=0.179873881, V=0.1349054108, W=0.1156332092, X=0.2055701497, Y=0.09636100768, Z=0.2119942169, AA=0.08351287333, AB=0.2055701497, AC=0.1220572764
[107] E="Total malaria-attributable mortality rate among 1-59-month-olds in the absence of ITNs" | F="%" | G="calc" | H="-"
    I:AC  =I104/(1-I106)   <- as written in I107  fmt 0.00%
        values: I=0.006123919272, J=0.004690933941, K=0.009241506578, L=0.01360761226, M=0.007124156264, N=0.007057975181, O=0.007464031721, P=0.002289579206, Q=0.009888985319, R=0.005148423314, S=0.004206808695, T=0.00754517693, U=0.004985299026, V=0.007260725388, W=0.00571182052, X=0.00552313254, Y=0.00824235435, Z=0.007156543211, AA=0.004137703598, AB=0.006052679047, AC=0.007289560735
[108] E="Expected annual malaria deaths among people under age 5 in the target population in the absence of an ITN distribution" | F="#" | G="calc" | H="-"
    I:AC  =I55*I107   <- as written in I108  fmt #,##0
        values: I=487.9053921, J=270.2181475, K=551.6042079, L=828.9535193, M=474.0678015, N=537.4425963, O=465.6971511, P=172.95662, Q=500.2158672, R=213.7645737, S=250.7971838, T=535.6316929, U=279.4278167, V=415.165811, W=290.8115298, X=277.9110186, Y=471.9046584, Z=364.8013247, AA=157.1338184, AB=290.7345594, AC=360.5984976
[109] E="Expected annual reduction in malaria mortality for people under age 5 in the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =AVERAGE(I88,I92,I96)   <- as written in I109  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.2208767998, O=0.1311131925, P=0.1488577795, Q=0.164590976, R=0.1172417398, S=0.2004716522, T=0.1649720552, U=0.1217627778, V=0.139315447, W=0.1179959955, X=0.1947671592, Y=0.079274474, Z=0.2161580081, AA=0.1390766502, AB=0.1362748661, AC=0.1445397021
[110] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AC  =I108*I109*3   <- as written in I110  fmt #,##0
        values: I=221.3581407, J=130.1793932, K=246.6870313, L=311.3234551, M=212.8081388, N=356.1258023, O=183.1771206, P=77.23781522, Q=246.9930534, R=75.18639161, S=150.8331774, T=265.0927836, U=102.0717214, V=173.5170316, W=102.9437879, X=162.3838188, Y=112.2299807, Z=236.5641831, AA=65.56093526, AB=118.8594395, AC=156.3623983
[112] C="Mortality reduction among people age 5 and older"
[113] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | G="supp"
    F,H:AC  ='Malaria mortality'!F54   <- as written in F113  fmt #,##0.00
        values: F=#, H=-, I=0.564330445, J=0.7314396309, K=0.356785069, L=0.356785069, M=0.356785069, N=0.6251245418, O=0.6220997579, P=0.63466468, Q=0.6166162594, R=0.8282312976, S=0.6305049098, T=0.5213615133, U=0.7721226846, V=0.686060883, W=0.820391383, X=0.7345772293, Y=0.8028229956, Z=0.8947291698, AA=0.9431365111, AB=0.6957000167, AC=0.7373495509
[114] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older"
    F:AC  =Inputs!F167   <- as written in F114
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=, R=, S=, T=, U=, V=, W=, X=, Y=, Z=, AA=, AB=-, AC=
[115] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AC  =I110*I113*$H114   <- as written in I115  fmt 0
        values: I=124.9191381, J=95.21836734, K=88.01424949, L=111.0755604, M=75.92676649, N=222.622979, O=113.9544424, P=49.02011328, Q=152.2999327, R=62.27172269, S=95.10105889, T=138.2091748, U=78.81189158, V=119.0432479, W=84.45419651, X=119.2834557, Y=90.10080932, Z=211.6608752, AA=61.83291174, AB=82.69051402, AC=115.2937441
[117] C="Malaria incidence reduction among people under age 15"
[118] E="Malaria incidence among people under age 5"
    F:AC  =Inputs!F170   <- as written in F118
        values: F=per 100k, G=input, H=-, I=22099.69987, J=81455.54, K=83147.28, L=83147.28, M=83147.28, N=86224.4, O=80815.34, P=43308.24, Q=91693, R=66619, S=74316, T=68970, U=76803, V=92254, W=67632, X=72808, Y=93639, Z=79021, AA=38700, AB=90712, AC=79056
[119] E="Malaria incidence among people age 5 to 14"
    F:AC  =Inputs!F171   <- as written in F119
        values: F=per 100k, G=input, H=-, I=22099.69987, J=33601.84, K=34122.31, L=34122.31, M=34122.31, N=36257.98, O=34001.63, P=19302.99, Q=38179, R=29044, S=30774, T=30319, U=32471, V=39200, W=29309, X=30408, Y=39112, Z=33286, AA=17508, AB=37787, AC=32540
[120] E="Expected reduction in malaria incidence among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:AC  =I106/$H83   <- as written in I120  fmt 0%
        values: I=0.2798551874, J=0.4079634894, K=0.4124565261, L=0.3977723881, M=0.3977723881, N=0.2920521902, O=0.3214833444, P=0.3398895252, Q=0.1349054108, R=0.09636100768, S=0.179873881, T=0.3212033589, U=0.179873881, V=0.1349054108, W=0.1156332092, X=0.2055701497, Y=0.09636100768, Z=0.2119942169, AA=0.08351287333, AB=0.2055701497, AC=0.1220572764
[121] E="Adjustment for malaria incidence in targeted subnational areas (DRC)"
    F:AC  =Inputs!F172   <- as written in F121
        values: F=%, G=input, H=-, I=0, J=-0.09, K=-0.25, L=-0.25, M=-0.25, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[122] E="Malaria incidence among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I118/100000)/(1-I$120)*(1+I$121)   <- as written in I122  fmt 0%
        values: I=0.3068785539, J=1.252026523, K=1.061376098, L=1.035496526, M=1.035496526, N=1.217948538, O=1.191059045, P=0.6560756366, Q=1.059918778, R=0.7372302498, S=0.9061533132, T=1.016062777, U=0.9364779175, V=1.066403618, W=0.7647505617, X=0.9164811717, Y=1.036243464, Z=1.002797209, AA=0.4222645237, AB=1.141850347, AC=0.9004687649
[123] E="Malaria incidence among people age 5 to 14 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I119/100000)/(1-I$120)*(1+I$121)   <- as written in I123  fmt 0%
        values: I=0.3068785539, J=0.5164829171, K=0.4355717259, L=0.4249511645, M=0.4249511645, N=0.5121561151, O=0.5011171019, P=0.2924205983, Q=0.4413274626, R=0.3214115399, S=0.3752349704, T=0.4466580735, U=0.3959269099, V=0.4531296402, W=0.3314122636, X=0.3827650735, Y=0.4328277147, Z=0.4224080675, AA=0.1910337799, AB=0.4756492973, AC=0.3706392128
[124] E="Expected annual malaria cases among people under age 5 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:AC  =I55*I122   <- as written in I124  fmt #,##0
        values: I=24449.65299, J=72122.15991, K=63351.09077, L=63080.75753, M=68905.78244, N=92742.94789, O=74312.76085, P=49560.47132, Q=53614.01334, R=30610.09176, S=54022.11404, T=72130.24032, U=52489.92659, V=60976.59659, W=38936.4967, X=46115.17361, Y=59328.69388, Z=51117.10214, AA=16035.957, AB=54847.67239, AC=44544.20446
[125] E="Expected annual malaria cases among people age 5-14 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:AC  =I56*I123   <- as written in I125  fmt #,##0
        values: I=35878.67275, J=49101.41573, K=45560.35793, L=45365.94172, M=49555.13905, N=63854.53135, O=54107.11676, P=40778.58101, Q=43493.67179, R=28728.80634, S=42521.67973, T=58014.4974, U=40302.99157, V=47987.42587, W=38566.57374, X=36884.44214, Y=49146.72965, Z=43172.25574, AA=15422.51852, AB=44359.79688, AC=38677.91001
[126] E="Reduction in malaria incidence among people under age 5" | F="%" | G="calc" | H="-"
    I:AC  =AVERAGE(I$88,I$92,I$96)/$H83   <- as written in I126  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.2208767998, O=0.1311131925, P=0.1488577795, Q=0.164590976, R=0.1172417398, S=0.2004716522, T=0.1649720552, U=0.1217627778, V=0.139315447, W=0.1179959955, X=0.1947671592, Y=0.079274474, Z=0.2161580081, AA=0.1390766502, AB=0.1362748661, AC=0.1445397021
[127] E="Reduction in malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:AC  =AVERAGE(I$88,I$92,I$96)/$H83*$H114   <- as written in I127  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.2208767998, O=0.1311131925, P=0.1488577795, Q=0.164590976, R=0.1172417398, S=0.2004716522, T=0.1649720552, U=0.1217627778, V=0.139315447, W=0.1179959955, X=0.1947671592, Y=0.079274474, Z=0.2161580081, AA=0.1390766502, AB=0.1362748661, AC=0.1445397021
[128] E="Malaria cases averted among people under age 5 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:AC  =I124*I$126*3   <- as written in I128  fmt #,##0
        values: I=11092.58027, J=34745.33114, K=28331.71373, L=23690.73649, M=30931.67531, N=61454.29661, O=29230.14995, P=22132.38514, Q=26473.14835, R=10766.34124, S=32489.70736, T=35698.42196, U=19173.9578, V=25484.94543, W=13783.05206, X=26945.16408, Y=14109.753, Z=33148.11294, AA=6690.681544, AB=22423.07764, AC=19315.21813
[129] E="Malaria cases averted among people age 5 to 14 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:AC  =I125*I$127*3   <- as written in I129  fmt #,##0
        values: I=16277.82029, J=23654.93423, K=20375.38743, L=17037.72454, M=22245.20812, N=42311.95361, O=21282.47044, P=18210.62706, Q=21475.99767, R=10104.64572, S=25573.17416, T=28712.3126, U=14722.21262, V=20056.16905, W=13652.10378, X=21551.63404, Y=11688.24342, Z=27996.08642, AA=6434.736639, AB=18135.37615, AC=16771.48077
[131] C="Long-term income increases for people under age 15"
[132] E="Increase in annual income per malaria case averted among people under age 15"
    F:AC  =Inputs!F175   <- as written in F132
        values: F=%, G=input, H=0.0058088, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[133] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AC="-"
    H  =(ln(1+H132)-ln(1))   <- as written in H133  fmt 0.000
        values: H=0.005791993972
[134] E="Average number of years between nets being distributed and the beginning of long term benefits"
    F:AC  =Inputs!F176   <- as written in F134
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[135] E="Discount rate for future benefits"
    F:AC  =Inputs!F177   <- as written in F135
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[136] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AC="-"
    H  =H133/(1+H135)^H134   <- as written in H136  fmt 0.00
        values: H=0.003912863593
[137] E="Expected number of years the long-term benefits of receiving nets will last"
    F:AC  =Inputs!F178   <- as written in F137
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[138] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AC="-"
    H  =pv(H135,H137,-H136,,1)   <- as written in H138  fmt #,##0.00
        values: H=0.08054428131
[139] E="Multiplier for resource sharing within households"
    F:AC  =Inputs!F179   <- as written in F139
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[140] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AC="-"
    H  =H138*H139   <- as written in H140  fmt 0.00
        values: H=0.1610885626
[141] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:AC  =I128*$H140   <- as written in I141  fmt #,##0
        values: I=1786.887812, J=5597.075451, K=4563.915042, L=3816.306688, M=4982.739116, N=9899.584308, O=4708.642841, P=3565.274109, Q=4264.521416, R=1734.334436, S=5233.720259, T=5750.607481, U=3088.705302, V=4105.333227, W=2220.292046, X=4340.557751, Y=2272.91983, Z=5339.781867, AA=1077.792273, AB=3612.101346, AC=3111.460725
[142] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:AC  =I129*$H140   <- as written in I142  fmt #,##0
        values: I=2622.170673, J=3810.539354, K=3282.241874, L=2744.582557, M=3583.448601, N=6815.97179, O=3428.362572, P=2933.523738, Q=3459.537596, R=1627.742854, S=4119.545868, T=4625.225167, U=2371.580069, V=3230.819445, W=2199.197775, X=3471.72175, Y=1882.842333, Z=4509.849321, AA=1036.562476, AB=2921.401676, AC=2701.693731
[143] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AC  =SUM(I141:I142)   <- as written in I143  fmt #,##0
        values: I=4409.058486, J=9407.614805, K=7846.156915, L=6560.889245, M=8566.187717, N=16715.5561, O=8137.005413, P=6498.797848, Q=7724.059011, R=3362.07729, S=9353.266127, T=10375.83265, U=5460.285371, V=7336.152672, W=4419.489821, X=7812.279502, Y=4155.762163, Z=9849.631189, AA=2114.354749, AB=6533.503023, AC=5813.154456
[145] A="Value of outcomes"
[147] C="Units of value from mortality reduction among people under age 5"
[148] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AC  =Inputs!F184   <- as written in F148
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[149] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AC  =I110*$H148   <- as written in I149  fmt #,##0
        values: I=25733.46382, J=15133.69553, K=28678.01371, L=36192.16732, M=24739.50369, N=41400.55756, O=21294.8202, P=8979.098382, Q=28713.58958, R=8740.615013, S=17534.75205, T=30817.73064, U=11866.10505, V=20171.80953, W=11967.48505, X=18877.54438, Y=13047.0293, Z=27501.20609, AA=7621.630493, AB=13817.72125, AC=18177.53847
[151] C="Units of value from mortality reduction among people age 5 and older"
[152] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AC  =Inputs!F185   <- as written in F152
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[153] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AC  =I115*$H152   <- as written in I153  fmt #,##0
        values: I=9143.006601, J=6969.165611, K=6441.88614, L=8129.775773, M=5557.186337, N=16294.0875, O=8340.485176, P=3587.850719, Q=11147.04529, R=4557.754564, S=6960.579642, T=10115.723, U=5768.352681, V=8712.941974, W=6181.320878, X=8730.523119, Y=6594.604375, Z=15491.75578, AA=4525.637377, AB=6052.234488, AC=8438.510545
[155] C="Units of value from long-term income increases for people under age 15"
[156] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AC  =Inputs!F187   <- as written in F156
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[157] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AC  =I143*$H156   <- as written in I157  fmt #,##0
        values: I=6360.926812, J=13572.31923, K=11319.61167, L=9465.362378, M=12358.39654, N=24115.44989, O=11739.21736, P=9375.783426, Q=11143.46163, R=4850.452234, S=13493.91066, T=14969.16231, U=7877.526626, V=10583.83108, W=6375.976048, X=11270.7369, Y=5995.497464, Z=14210.01407, AA=3050.369111, AB=9425.85241, AC=8386.609105
[159] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[161] C="Summary of outcomes"
[162] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AC  =F110   <- as written in F162
        values: F=#, H=-, I=221.3581407, J=130.1793932, K=246.6870313, L=311.3234551, M=212.8081388, N=356.1258023, O=183.1771206, P=77.23781522, Q=246.9930534, R=75.18639161, S=150.8331774, T=265.0927836, U=102.0717214, V=173.5170316, W=102.9437879, X=162.3838188, Y=112.2299807, Z=236.5641831, AA=65.56093526, AB=118.8594395, AC=156.3623983
[163] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:AC  =F115   <- as written in F163
        values: F=#, H=-, I=124.9191381, J=95.21836734, K=88.01424949, L=111.0755604, M=75.92676649, N=222.622979, O=113.9544424, P=49.02011328, Q=152.2999327, R=62.27172269, S=95.10105889, T=138.2091748, U=78.81189158, V=119.0432479, W=84.45419651, X=119.2834557, Y=90.10080932, Z=211.6608752, AA=61.83291174, AB=82.69051402, AC=115.2937441
[164] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:AC  =SUM(I128:I129)   <- as written in I164  fmt #,##0
        values: I=27370.40057, J=58400.26537, K=48707.10116, L=40728.46103, M=53176.88343, N=103766.2502, O=50512.62039, P=40343.0122, Q=47949.14602, R=20870.98696, S=58062.88152, T=64410.73456, U=33896.17042, V=45541.11448, W=27435.15585, X=48496.79812, Y=25797.99643, Z=61144.19936, AA=13125.41818, AB=40558.45378, AC=36086.6989
[166] C="Value of individual outcomes"
[167] E="Value assigned to averting a malaria-attributable death of a person under age 5" | G="feed"
    F,H:AC  =F148   <- as written in F167
        values: F=UoV, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[168] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | G="feed"
    F,H:AC  =F152   <- as written in F168
        values: F=UoV, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[169] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc" | I:AC="-"
    H  =H140*H156   <- as written in H169  fmt 0.00
        values: H=0.2324016704
[171] C="Total value of outcomes"
[172] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =I162*$H167   <- as written in I172  fmt #,##0
        values: I=25733.46382, J=15133.69553, K=28678.01371, L=36192.16732, M=24739.50369, N=41400.55756, O=21294.8202, P=8979.098382, Q=28713.58958, R=8740.615013, S=17534.75205, T=30817.73064, U=11866.10505, V=20171.80953, W=11967.48505, X=18877.54438, Y=13047.0293, Z=27501.20609, AA=7621.630493, AB=13817.72125, AC=18177.53847
[173] E="Units of value from 5-and-over deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =I163*$H168   <- as written in I173  fmt #,##0
        values: I=9143.006601, J=6969.165611, K=6441.88614, L=8129.775773, M=5557.186337, N=16294.0875, O=8340.485176, P=3587.850719, Q=11147.04529, R=4557.754564, S=6960.579642, T=10115.723, U=5768.352681, V=8712.941974, W=6181.320878, X=8730.523119, Y=6594.604375, Z=15491.75578, AA=4525.637377, AB=6052.234488, AC=8438.510545
[174] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =I164*$H169   <- as written in I174  fmt #,##0
        values: I=6360.926812, J=13572.31923, K=11319.61167, L=9465.362378, M=12358.39654, N=24115.44989, O=11739.21736, P=9375.783426, Q=11143.46163, R=4850.452234, S=13493.91066, T=14969.16231, U=7877.526626, V=10583.83108, W=6375.976048, X=11270.7369, Y=5995.497464, Z=14210.01407, AA=3050.369111, AB=9425.85241, AC=8386.609105
[176] C="Initial cost-effectiveness (before final adjustments)"
[177] E="Total spending contributed by grantee" | G="feed"
    F,H:AC  =F19   <- as written in F177
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[178] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =SUM(I172:I174)   <- as written in I178  fmt #,##0
        values: I=41237.39723, J=35675.18037, K=46439.51152, L=53787.30547, M=42655.08657, N=81810.09495, O=41374.52273, P=21942.73253, Q=51004.0965, R=18148.82181, S=37989.24235, T=55902.61594, U=25511.98435, V=39468.58259, W=24524.78198, X=38878.80439, Y=25637.13114, Z=57202.97594, AA=15197.63698, AB=29295.80815, AC=35002.65812
[179] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =I178/I177   <- as written in I179  fmt #,##0.000
        values: I=0.04123739723, J=0.03567518037, K=0.04643951152, L=0.05378730547, M=0.04265508657, N=0.08181009495, O=0.04137452273, P=0.02194273253, Q=0.0510040965, R=0.01814882181, S=0.03798924235, T=0.05590261594, U=0.02551198435, V=0.03946858259, W=0.02452478198, X=0.03887880439, Y=0.02563713114, Z=0.05720297594, AA=0.01519763698, AB=0.02929580815, AC=0.03500265812
[180] E="Units of value per dollar spent, benchmark"
    F:AC  =Inputs!F192   <- as written in F180
        values: F=UoV, G=input, H=0.00333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[181] E="Cost-effectiveness in terms of multiples of our benchmark (before final adjustments)" | F="xbenchmark" | G="calc" | H="-"
    I:AC  =I179/$H180   <- as written in I181  fmt 0.0
        values: I=12.38360277, J=10.71326738, K=13.94579926, L=16.15234399, M=12.80933531, N=24.56759608, O=12.4247816, P=6.589409168, Q=15.3165455, R=5.45009664, S=11.40818089, T=16.78757235, U=7.661256563, V=11.8524272, W=7.364799393, X=11.67531663, Y=7.69883818, Z=17.17807085, AA=4.563854949, AB=8.797539985, AC=10.51130874
[183] C="Proportion of impact attributed to different outcomes"
[184] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AC  =I172/I$178   <- as written in I184  fmt 0%
        values: I=0.6240322024, J=0.4242079613, K=0.6175347838, L=0.6728756349, M=0.5799895319, N=0.506056833, O=0.5146843708, P=0.4092060262, Q=0.5629663409, R=0.4816078478, S=0.4615715125, T=0.5512752868, U=0.4651188587, V=0.5110852281, W=0.4879751862, X=0.4855484801, Y=0.508911439, Z=0.4807653035, AA=0.501501023, AB=0.471662061, AC=0.5193188016
[185] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:AC  =I173/I$178   <- as written in I185  fmt 0%
        values: I=0.221716384, J=0.1953505361, K=0.1387156309, L=0.1511467381, M=0.1302819144, N=0.1991696442, O=0.2015850486, P=0.1635097504, Q=0.2185519607, R=0.2511322559, S=0.1832250187, T=0.1809525874, U=0.2261036461, V=0.2207563941, W=0.2520438666, X=0.2245573971, Y=0.2572286399, Z=0.2708208013, AA=0.2977855954, AB=0.2065904602, AC=0.241081992
[186] E="Proportion of total units of value attributed to long-term income increases for people under age 15" | F="%" | G="calc" | H="-"
    I:AC  =I174/I$178   <- as written in I186  fmt 0%
        values: I=0.1542514135, J=0.3804415026, K=0.2437495852, L=0.175977627, M=0.2897285537, N=0.2947735228, O=0.2837305806, P=0.4272842234, Q=0.2184816984, R=0.2672598962, S=0.3552034687, T=0.2677721258, U=0.3087774952, V=0.2681583778, W=0.2599809471, X=0.2898941228, Y=0.233859921, Z=0.2484138952, AA=0.2007133816, AB=0.3217474788, AC=0.2395992063
[188] C="Cost per life saved (before final adjustments)"
[189] E="Total spending contributed by grantee" | G="feed"
    F,H:AC  =F19   <- as written in F189
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[190] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AC  =SUM(I162:I163)   <- as written in I190  fmt #,##0
        values: I=346.2772788, J=225.3977606, K=334.7012808, L=422.3990155, M=288.7349053, N=578.7487812, O=297.131563, P=126.2579285, Q=399.2929861, R=137.4581143, S=245.9342363, T=403.3019584, U=180.883613, V=292.5602795, W=187.3979844, X=281.6672745, Y=202.33079, Z=448.2250583, AA=127.393847, AB=201.5499535, AC=271.6561424
[191] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AC  =I189/I190   <- as written in I191  fmt "$"#,##0
        values: I=2887.859127, J=4436.601311, K=2987.738791, L=2367.42976, M=3463.384515, N=1727.86541, O=3365.512535, P=7920.294685, Q=2504.426661, R=7274.94339, S=4066.127657, T=2479.531723, U=5528.416772, V=3418.099004, W=5336.23669, X=3550.288197, Y=4942.401499, Z=2231.022076, AA=7849.672677, AB=4961.549148, AC=3681.1242
[193] A="Adjustments"
[195] C="Supplemental grantee-level adjustments"
[196] D="Risk of wastage"
[197] E="Double treatment"
    F:AC  =Inputs!F198   <- as written in F197
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[198] E="Ineffective goods"
    F:AC  =Inputs!F199   <- as written in F198
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[199] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:AC  =Inputs!F200   <- as written in F199
        values: F=%, G=input, H=, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=-0.15, U=0, V=0, W=0, X=0, Y=0, Z=-0.15, AA=0, AB=0, AC=0
[200] D="Quality of monitoring and evaluation"
[201] E="Incomplete or unrepresentative monitoring results"
    F:AC  =Inputs!F202   <- as written in F201
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.02, L=-0.1, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02
[202] E="Biased monitoring results"
    F:AC  =Inputs!F203   <- as written in F202
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.1, L=-0.15, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02
[203] D="Confidence in funds being used for intended purpose"
[204] E="Change of priorities"
    F:AC  =Inputs!F205   <- as written in F204
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[205] E="Non-funding bottlenecks"
    F:AC  =Inputs!F206   <- as written in F205
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[206] E="Within-org fungibility"
    F:AC  =Inputs!F207   <- as written in F206
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[208] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | H="-"
    I:AC  =SUM($H197:$H206,I197:I206)   <- as written in I208  fmt 0%
        values: I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[210] C="Supplemental intervention-level adjustments"
[211] D="Adjustments not affecting cost per life saved"
[212] E="Malaria morbidity"
    F:AC  =Inputs!F210   <- as written in F212
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[213] E="Short-term anemia effects"
    F:AC  =Inputs!F211   <- as written in F213
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[214] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    F:AC  =Inputs!F212   <- as written in F214
        values: F=%, G=input, H=0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[215] E="Prevention of stillbirths"
    F:AC  =Inputs!F213   <- as written in F215
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[216] E="Investment of income increases"
    F:AC  =Inputs!F214   <- as written in F216
        values: F=%, G=input, H=0.025, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[217] E="Treatment costs averted from prevention"
    F:AC  =Inputs!F215   <- as written in F217
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[218] D="Adjustments affecting cost per life saved"
[219] E="Rebound effects / decreased immunity development"
    F:AC  =Inputs!F216   <- as written in F219
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[220] E="Subnational adjustments"
    F:AC  =Inputs!F217   <- as written in F220
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[221] E="Marginal funding going to lower priority areas"
    F:AC  =Inputs!F218   <- as written in F221
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=-0.05, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[222] E="Mosquito insecticide resistance in trials underlying our estimates"
    F:AC  =Inputs!F219   <- as written in F222
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[223] E="Differences in mosquito species"
    F:AC  =Inputs!F220   <- as written in F223
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[225] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AC  =SUM($H212:$H224,I212:I224)   <- as written in I225  fmt 0%
        values: I=0.505, J=0.505, K=0.505, L=0.505, M=0.505, N=0.455, O=0.505, P=0.505, Q=0.505, R=0.505, S=0.505, T=0.505, U=0.505, V=0.505, W=0.505, X=0.505, Y=0.505, Z=0.505, AA=0.505, AB=0.505, AC=0.505
[227] C="Leverage and funging adjustment"
[228] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AC  =LeverageFunging!F111   <- as written in F228
        values: F=%, H=-, I=-0.002832301405, J=-0.004472982601, K=-0.004147433039, L=-0.004695840377, M=-0.004966939652, N=-0.001156830922, O=-0.002717234291, P=-0.005773789213, Q=-0.00257346905, R=-0.006617573838, S=-0.003592801636, T=-0.002740935124, U=-0.005349948878, V=-0.003458138172, W=-0.00556530175, X=-0.0034730788, Y=-0.005323833284, Z=-0.00282072103, AA=-0.007801571795, AB=-0.004658953641, AC=-0.003899355632
[229] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AC  =LeverageFunging!F112   <- as written in F229
        values: F=%, H=-, I=-0.1852423045, J=0, K=-0.1123612839, L=-0.03729008024, M=-0.104924111, N=-0.3027309061, O=-0.1483655421, P=-0.1282996233, Q=-0.1168546539, R=-0.09305729884, S=-0.1123511484, T=-0.1157855138, U=-0.1037195472, V=-0.1130126532, W=-0.1026616734, X=-0.1127549609, Y=-0.1038478343, Z=-0.1161086429, AA=-0.08588350338, AB=-0.10711391, AC=-0.110845269
[231] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H  =LeverageFunging!H113   <- as written in H231  (pattern 1 of 2 in this row)
        values: H=-
    I:AC  =SUM(I228:I229)   <- as written in I231  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.1880746059, J=-0.004472982601, K=-0.116508717, L=-0.04198592062, M=-0.1098910507, N=-0.303887737, O=-0.1510827764, P=-0.1340734125, Q=-0.119428123, R=-0.09967487268, S=-0.11594395, T=-0.1185264489, U=-0.1090694961, V=-0.1164707914, W=-0.1082269751, X=-0.1162280397, Y=-0.1091716676, Z=-0.118929364, AA=-0.09368507517, AB=-0.1117728637, AC=-0.1147446246
[233] A="Cost-effectiveness (after final adustments)"
[235] C="Cost-effectiveness after all adjustments"
[236] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F236  (pattern 1 of 2 in this row)
        values: F=UoV, H=-
    I:AC  =I178*(1+I208)*(1+I225)*(1+I231)   <- as written in I236  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=48374.34571, J=51312.94742, K=54338.67995, L=58163.35416, M=45713.07984, N=79546.37763, O=50746.49777, P=27452.34934, Q=64889.97442, R=23607.80128, S=48523.0583, T=60070.73357, U=32839.44445, V=50382.55348, W=31598.55476, X=49643.32391, Y=32996.75096, Z=61439.95225, AA=19900.45157, AB=37595.62015, AC=44768.9936
[237] E="Total spending contributed by grantee" | G="feed"
    F,H:AC  =F19   <- as written in F237
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[238] E="Units of value generated per philanthropic dollar spent, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AC  =I236/I237   <- as written in I238  fmt #,##0.000
        values: I=0.04837434571, J=0.05131294742, K=0.05433867995, L=0.05816335416, M=0.04571307984, N=0.07954637763, O=0.05074649777, P=0.02745234934, Q=0.06488997442, R=0.02360780128, S=0.0485230583, T=0.06007073357, U=0.03283944445, V=0.05038255348, W=0.03159855476, X=0.04964332391, Y=0.03299675096, Z=0.06143995225, AA=0.01990045157, AB=0.03759562015, AC=0.0447689936
[239] E="Cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AC  =I238/$H180   <- as written in I239  fmt #,##0.0
        values: I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[241] A="Counterfactual impact"
[243] C="Adjustments affecting program outputs (nets distributed, people covered)"
[244] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AC  =F208   <- as written in F244
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[245] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AC  =LeverageFunging!F116   <- as written in F245
        values: F=%, H=-, I=-0.1880746059, J=-0.004472982601, K=-0.116508717, L=-0.04198592062, M=-0.1098910507, N=-0.303887737, O=-0.1510827764, P=-0.1340734125, Q=-0.119428123, R=-0.09967487268, S=-0.11594395, T=-0.1185264489, U=-0.1090694961, V=-0.1164707914, W=-0.1082269751, X=-0.1162280397, Y=-0.1091716676, Z=-0.118929364, AA=-0.09368507517, AB=-0.1117728637, AC=-0.1147446246
[246] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AC  =((1+I244)*(1+I245))-1   <- as written in I246  fmt 0%
        values: I=-0.2205516216, J=-0.0442940633, K=-0.2225276709, L=-0.2814894405, M=-0.2879128405, N=-0.3317322275, O=-0.1850394653, P=-0.168710476, Q=-0.154650998, R=-0.1356878778, S=-0.151306192, T=-0.2860064236, U=-0.1447067162, V=-0.1518119597, W=-0.1438978961, X=-0.1515789181, Y=-0.1448048009, Z=-0.2863327848, AA=-0.1299376722, AB=-0.1473019491, AC=-0.1501548396
[248] C="Adjustments affecting program outcomes (lives saved)"
[249] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AC  =F208   <- as written in F249
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[250] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AC  =SUM($H219:$H224,I219:I224)   <- as written in I250  fmt 0%
        values: I=-0.01, J=-0.01, K=-0.01, L=-0.01, M=-0.01, N=-0.06, O=-0.01, P=-0.01, Q=-0.01, R=-0.01, S=-0.01, T=-0.01, U=-0.01, V=-0.01, W=-0.01, X=-0.01, Y=-0.01, Z=-0.01, AA=-0.01, AB=-0.01, AC=-0.01
[251] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AC  =LeverageFunging!F116   <- as written in F251
        values: F=%, H=-, I=-0.1880746059, J=-0.004472982601, K=-0.116508717, L=-0.04198592062, M=-0.1098910507, N=-0.303887737, O=-0.1510827764, P=-0.1340734125, Q=-0.119428123, R=-0.09967487268, S=-0.11594395, T=-0.1185264489, U=-0.1090694961, V=-0.1164707914, W=-0.1082269751, X=-0.1162280397, Y=-0.1091716676, Z=-0.118929364, AA=-0.09368507517, AB=-0.1117728637, AC=-0.1147446246
[252] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AC  =((1+I249)*(1+I250)*(1+I251))-1   <- as written in I252  fmt 0%
        values: I=-0.2283461054, J=-0.05385112266, K=-0.2303023942, L=-0.2886745461, M=-0.2950337121, N=-0.3718282939, O=-0.1931890707, P=-0.1770233712, Q=-0.1631044881, R=-0.144330999, S=-0.1597931301, T=-0.2931463594, U=-0.1532596491, V=-0.1602938401, W=-0.1524589171, X=-0.160063129, Y=-0.1533567529, Z=-0.293469457, AA=-0.1386382954, AB=-0.1558289296, AC=-0.1586532912
[254] C="Counterfactual program outputs"
[255] E="Total nets distributed that wouldn't have been distributed otherwise" | F="#" | G="calc" | H="-"
    I:AC  =I34*(1+I$246)   <- as written in I255  fmt #,##0
        values: I=166488.2984, J=208212.2948, K=166357.3389, L=156911.0899, M=169868.326, N=160128.0738, O=175587.4491, P=226340.0529, Q=182187.4153, R=170474.5829, S=212137.273, T=151590.0135, U=213786.8607, V=212010.8527, W=213989.0312, X=188119.4149, Y=213762.3437, Z=159651.8323, AA=169277.0149, AB=181449.5971, AC=212425.0621
[256] E="Cost per net counterfactually distributed" | F="$" | G="calc" | H="-"
    I:AC  =I19/I255   <- as written in I256  fmt "$"#,##0.00
        values: I=6.006428135, J=4.80279035, K=6.011156507, L=6.373035844, M=5.886912668, N=6.24500112, O=5.695167879, P=4.418130981, Q=5.488853325, R=5.865977104, S=4.713928796, T=6.596740623, U=4.67755594, V=4.716739673, W=4.673136723, X=5.315772435, Y=4.678092422, Z=6.263629959, AA=5.907476574, AB=5.511172337, AC=4.707542464
[258] C="Counterfactual program outcomes"
[259] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AC  =I190*(1+I$252)   <- as written in I259  fmt #,##0
        values: I=267.2062108, J=213.2598381, K=257.6187745, L=300.4631715, M=203.5483744, N=363.5536093, O=239.7289925, P=103.9073244, Q=334.166508, R=117.6186473, S=206.6356349, T=285.0754576, U=153.161454, V=245.6646688, W=158.8274906, X=236.5827292, Y=171.3019971, Z=316.6846938, AA=109.7321812, AB=170.14264, AC=228.5570013
[260] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AC  =I19/I259   <- as written in I260  fmt "$"#,##0
        values: I=3742.427981, J=4689.115442, K=3881.70467, L=3328.194917, M=4912.837075, N=2750.625972, O=4171.376977, P=9623.960642, Q=2992.520124, R=8502.053225, S=4839.436338, T=3507.843181, U=6529.057893, V=4070.589413, W=6296.139265, X=4226.85123, Y=5837.64356, Z=3157.714975, AA=9113.096897, AB=5877.42144, AC=4375.276164
```
