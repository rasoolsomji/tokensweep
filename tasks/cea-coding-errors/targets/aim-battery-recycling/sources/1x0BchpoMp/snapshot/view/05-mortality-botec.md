# Mortality BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: IHME, Global Burden of Disease, GBD Results Tool, 2019 deaths for ages 25-80 plus due to lead exposure in Mexico, Peru, Bangladesh, India, the Philippines, and globally" | L="Added by GiveWell"
[2] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="rei" | G="metric" | H="year" | I="val" | J="upper" | K="lower" | L="Units of value from averting one death" [note] | M="Units of value from averting deaths attributed to lead exposure" | P="Country" | Q="Units of value from averting 5% of mortality attributed to lead exposure" | R="Units of value from averting 15% of mortality attributed to lead exposure" | S="Units of value from averting 30% of mortality attributed to lead exposure"
[3] A="Deaths" | B="Mexico" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number" | P="Global"
    H:J,L  entered values: H=2019, I=9.87480474, J=38.3147168, L=113
    K  entered values: K=-2.58e-13  fmt 0.00E+00
    M  =L3*I3   <- as written in M3  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=1115.852936
    Q  =sumif($B$2:$B$74,$P3,$M$2:$M$74)*0.05   <- as written in Q3  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=1234731.806
    R  =sumif($B$2:$B$74,$P3,$M$2:$M$74)*0.15   <- as written in R3  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=3704195.419
    S  =sumif($B$2:$B$74,$P3,$M$2:$M$74)*0.3   <- as written in S3  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=7408390.839
    N:O  EMPTY (no value, no formula)
[4] A="Deaths" | B="Mexico" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number" | P="Mexico"
    H:L  entered values: H=2019, I=21.2423414, J=65.9623805, K=0.25906595, L=106
    M  =L4*I4   <- as written in M4  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=2251.688188
    Q  =sumif($B$2:$B$74,$P4,$M$2:$M$74)*0.05   <- as written in Q4  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=14946.81841
    R  =sumif($B$2:$B$74,$P4,$M$2:$M$74)*0.15   <- as written in R4  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=44840.45522
    S  =sumif($B$2:$B$74,$P4,$M$2:$M$74)*0.3   <- as written in S4  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=89680.91044
    N:O  EMPTY (no value, no formula)
[5] A="Deaths" | B="Mexico" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number" | P="Peru"
    H:L  entered values: H=2019, I=43.908364, J=108.616241, K=2.16461705, L=100
    M  =L5*I5   <- as written in M5  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=4390.8364
    Q  =sumif($B$2:$B$74,$P5,$M$2:$M$74)*0.05   <- as written in Q5  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=1523.583485
    R  =sumif($B$2:$B$74,$P5,$M$2:$M$74)*0.15   <- as written in R5  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=4570.750456
    S  =sumif($B$2:$B$74,$P5,$M$2:$M$74)*0.3   <- as written in S5  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=9141.500912
    N:O  EMPTY (no value, no formula)
[6] A="Deaths" | B="Mexico" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number" | P="Bangladesh"
    H:L  entered values: H=2019, I=100.290108, J=206.878004, K=14.8638613, L=86
    M  =L6*I6   <- as written in M6  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=8624.949288
    Q  =sumif($B$2:$B$74,$P6,$M$2:$M$74)*0.05   <- as written in Q6  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=44751.79436
    R  =sumif($B$2:$B$74,$P6,$M$2:$M$74)*0.15   <- as written in R6  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=134255.3831
    S  =sumif($B$2:$B$74,$P6,$M$2:$M$74)*0.3   <- as written in S6  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=268510.7662
    N:O  EMPTY (no value, no formula)
[7] A="Deaths" | B="Mexico" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number" | P="India"
    H:L  entered values: H=2019, I=218.069607, J=388.906651, K=65.3181565, L=76
    M  =L7*I7   <- as written in M7  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=16573.29013
    Q  =sumif($B$2:$B$74,$P7,$M$2:$M$74)*0.05   <- as written in Q7  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=375495.5323
    R  =sumif($B$2:$B$74,$P7,$M$2:$M$74)*0.15   <- as written in R7  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=1126486.597
    S  =sumif($B$2:$B$74,$P7,$M$2:$M$74)*0.3   <- as written in S7  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=2252973.194
    N:O  EMPTY (no value, no formula)
[8] A="Deaths" | B="Mexico" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number" | P="Philippines"
    H:L  entered values: H=2019, I=432.010463, J=695.930622, K=187.857953, L=65
    M  =L8*I8   <- as written in M8  (pattern 1 of 4 in this row)  fmt #,##0
        values: M=28080.6801
    Q  =sumif($B$2:$B$74,$P8,$M$2:$M$74)*0.05   <- as written in Q8  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=9883.493116
    R  =sumif($B$2:$B$74,$P8,$M$2:$M$74)*0.15   <- as written in R8  (pattern 3 of 4 in this row)  fmt #,##0
        values: R=29650.47935
    S  =sumif($B$2:$B$74,$P8,$M$2:$M$74)*0.3   <- as written in S8  (pattern 4 of 4 in this row)  fmt #,##0
        values: S=59300.95869
    N:O  EMPTY (no value, no formula)
[9] A="Deaths" | B="Mexico" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=699.050037, J=1053.50363, K=367.668591, L=55
    M  =L9*I9   <- as written in M9  fmt #,##0
        values: M=38447.75204
[10] A="Deaths" | B="Mexico" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1000.14415, J=1449.51322, K=579.515489, L=40
    M  =L10*I10   <- as written in M10  fmt #,##0
        values: M=40005.766
[11] A="Deaths" | B="Mexico" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1219.47277, J=1731.50341, K=745.200459, L=31
    M  =L11*I11   <- as written in M11  fmt #,##0
        values: M=37803.65587
[12] A="Deaths" | B="Mexico" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1459.94011, J=2041.29456, K=928.228678, L=21
    M  =L12*I12   <- as written in M12  fmt #,##0
        values: M=30658.74231
[13] A="Deaths" | B="Mexico" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1723.04683, J=2377.39819, K=1136.38693, L=16
    M  =L13*I13   <- as written in M13  fmt #,##0
        values: M=27568.74928
[14] A="Deaths" | B="Mexico" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=5284.5338, J=7571.59197, K=3388.49162, L=12
    M  =L14*I14   <- as written in M14  fmt #,##0
        values: M=63414.4056
[15] A="Deaths" | B="Global" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1088.51339, J=3171.33788, K=63.6121969, L=113
    M  =L15*I15   <- as written in M15  fmt #,##0
        values: M=123002.0131
[16] A="Deaths" | B="Global" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=2663.16571, J=6385.10203, K=392.760066, L=106
    M  =L16*I16   <- as written in M16  fmt #,##0
        values: M=282295.5653
[17] A="Deaths" | B="Global" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=5451.17108, J=10723.028, K=1494.30704, L=100
    M  =L17*I17   <- as written in M17  fmt #,##0
        values: M=545117.108
[18] A="Deaths" | B="Global" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=11074.1058, J=19529.1328, K=4109.0163, L=86
    M  =L18*I18   <- as written in M18  fmt #,##0
        values: M=952373.0988
[19] A="Deaths" | B="Global" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=22006.5146, J=35198.9697, K=10341.3304, L=76
    M  =L19*I19   <- as written in M19  fmt #,##0
        values: M=1672495.11
[20] A="Deaths" | B="Global" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=41590.1825, J=62169.4568, K=22918.3962, L=65
    M  =L20*I20   <- as written in M20  fmt #,##0
        values: M=2703361.863
[21] A="Deaths" | B="Global" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=60498.431, J=86535.5524, K=35736.1526, L=55
    M  =L21*I21   <- as written in M21  fmt #,##0
        values: M=3327413.705
[22] A="Deaths" | B="Global" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=83693.0376, J=117425.395, K=52024.2421, L=40
    M  =L22*I22   <- as written in M22  fmt #,##0
        values: M=3347721.504
[23] A="Deaths" | B="Global" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=106511.482, J=149051.123, K=67278.4353, L=31
    M  =L23*I23   <- as written in M23  fmt #,##0
        values: M=3301855.942
[24] A="Deaths" | B="Global" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=122235.569, J=171921.363, K=78615.8288, L=21
    M  =L24*I24   <- as written in M24  fmt #,##0
        values: M=2566946.949
[25] A="Deaths" | B="Global" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=133302.209, J=186131.394, K=85397.443, L=16
    M  =L25*I25   <- as written in M25  fmt #,##0
        values: M=2132835.344
[26] A="Deaths" | B="Global" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=311601.494, J=472719.252, K=177982.87, L=12
    M  =L26*I26   <- as written in M26  fmt #,##0
        values: M=3739217.928
[27] A="Deaths" | B="Peru" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number"
    H:J,L  entered values: H=2019, I=3.26013772, J=12.3762056, L=113
    K  entered values: K=-4.8e-13  fmt 0.00E+00
    M  =L27*I27   <- as written in M27  fmt #,##0
        values: M=368.3955624
[28] A="Deaths" | B="Peru" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number"
    H:J,L  entered values: H=2019, I=5.17660551, J=16.371194, L=106
    K  entered values: K=-5.04e-13  fmt 0.00E+00
    M  =L28*I28   <- as written in M28  fmt #,##0
        values: M=548.7201841
[29] A="Deaths" | B="Peru" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number"
    H:J,L  entered values: H=2019, I=7.92083481, J=22.3352123, L=100
    K  entered values: K=-3.82e-13  fmt 0.00E+00
    M  =L29*I29   <- as written in M29  fmt #,##0
        values: M=792.083481
[30] A="Deaths" | B="Peru" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number"
    H:J,L  entered values: H=2019, I=13.9662347, J=33.6225329, L=86
    K  entered values: K=1.76e-13  fmt 0.00E+00
    M  =L30*I30   <- as written in M30  fmt #,##0
        values: M=1201.096184
[31] A="Deaths" | B="Peru" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=24.0169759, J=53.14704, K=4.06368581, L=76
    M  =L31*I31   <- as written in M31  fmt #,##0
        values: M=1825.290168
[32] A="Deaths" | B="Peru" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=41.3331305, J=83.2712689, K=12.432799, L=65
    M  =L32*I32   <- as written in M32  fmt #,##0
        values: M=2686.653483
[33] A="Deaths" | B="Peru" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=59.5524136, J=110.970827, K=23.0768939, L=55
    M  =L33*I33   <- as written in M33  fmt #,##0
        values: M=3275.382748
[34] A="Deaths" | B="Peru" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=80.2495965, J=140.893692, K=34.9661713, L=40
    M  =L34*I34   <- as written in M34  fmt #,##0
        values: M=3209.98386
[35] A="Deaths" | B="Peru" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=104.222183, J=179.698868, K=48.6522951, L=31
    M  =L35*I35   <- as written in M35  fmt #,##0
        values: M=3230.887673
[36] A="Deaths" | B="Peru" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=127.672739, J=215.595859, K=62.1981999, L=21
    M  =L36*I36   <- as written in M36  fmt #,##0
        values: M=2681.127519
[37] A="Deaths" | B="Peru" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=167.712588, J=273.215188, K=85.5796818, L=16
    M  =L37*I37   <- as written in M37  fmt #,##0
        values: M=2683.401408
[38] A="Deaths" | B="Peru" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=664.053953, J=1083.86991, K=346.449359, L=12
    M  =L38*I38   <- as written in M38  fmt #,##0
        values: M=7968.647436
[39] A="Deaths" | B="Bangladesh" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number"
    H:J,L  entered values: H=2019, I=41.9085234, J=115.948522, L=113
    K  entered values: K=-1.23e-12  fmt 0.00E+00
    M  =L39*I39   <- as written in M39  fmt #,##0
        values: M=4735.663144
[40] A="Deaths" | B="Bangladesh" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=109.678673, J=231.241679, K=12.8197332, L=106
    M  =L40*I40   <- as written in M40  fmt #,##0
        values: M=11625.93934
[41] A="Deaths" | B="Bangladesh" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=195.426077, J=361.553288, K=58.1058887, L=100
    M  =L41*I41   <- as written in M41  fmt #,##0
        values: M=19542.6077
[42] A="Deaths" | B="Bangladesh" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=407.788415, J=678.409235, K=180.549343, L=86
    M  =L42*I42   <- as written in M42  fmt #,##0
        values: M=35069.80369
[43] A="Deaths" | B="Bangladesh" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=806.060598, J=1241.68454, K=436.692792, L=76
    M  =L43*I43   <- as written in M43  fmt #,##0
        values: M=61260.60545
[44] A="Deaths" | B="Bangladesh" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1692.89107, J=2503.0024, K=999.749701, L=65
    M  =L44*I44   <- as written in M44  fmt #,##0
        values: M=110037.9196
[45] A="Deaths" | B="Bangladesh" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=2253.15399, J=3206.57263, K=1442.40497, L=55
    M  =L45*I45   <- as written in M45  fmt #,##0
        values: M=123923.4695
[46] A="Deaths" | B="Bangladesh" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=3406.06508, J=4753.44135, K=2270.88463, L=40
    M  =L46*I46   <- as written in M46  fmt #,##0
        values: M=136242.6032
[47] A="Deaths" | B="Bangladesh" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=3886.30854, J=5344.95461, K=2622.77826, L=31
    M  =L47*I47   <- as written in M47  fmt #,##0
        values: M=120475.5647
[48] A="Deaths" | B="Bangladesh" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=4286.40359, J=5943.50241, K=2880.08047, L=21
    M  =L48*I48   <- as written in M48  fmt #,##0
        values: M=90014.47539
[49] A="Deaths" | B="Bangladesh" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=4454.11031, J=6058.57362, K=3026.17802, L=16
    M  =L49*I49   <- as written in M49  fmt #,##0
        values: M=71265.76496
[50] A="Deaths" | B="Bangladesh" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=9236.78922, J=13272.0999, K=5829.31957, L=12
    M  =L50*I50   <- as written in M50  fmt #,##0
        values: M=110841.4706
[51] A="Deaths" | B="India" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=453.361811, J=1166.17141, K=16.3518429, L=113
    M  =L51*I51   <- as written in M51  fmt #,##0
        values: M=51229.88464
[52] A="Deaths" | B="India" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1174.63652, J=2424.43916, K=220.628284, L=106
    M  =L52*I52   <- as written in M52  fmt #,##0
        values: M=124511.4711
[53] A="Deaths" | B="India" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=2397.10197, J=4170.47431, K=883.887599, L=100
    M  =L53*I53   <- as written in M53  fmt #,##0
        values: M=239710.197
[54] A="Deaths" | B="India" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=4336.37417, J=6902.80194, K=2139.55445, L=86
    M  =L54*I54   <- as written in M54  fmt #,##0
        values: M=372928.1786
[55] A="Deaths" | B="India" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=7990.55861, J=11884.8864, K=4674.80223, L=76
    M  =L55*I55   <- as written in M55  fmt #,##0
        values: M=607282.4544
[56] A="Deaths" | B="India" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=14296.6797, J=20223.9891, K=9276.22738, L=65
    M  =L56*I56   <- as written in M56  fmt #,##0
        values: M=929284.1805
[57] A="Deaths" | B="India" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=21135.9165, J=29105.4525, K=14412.9771, L=55
    M  =L57*I57   <- as written in M57  fmt #,##0
        values: M=1162475.408
[58] A="Deaths" | B="India" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=27553.0644, J=36699.5404, K=19424.829, L=40
    M  =L58*I58   <- as written in M58  fmt #,##0
        values: M=1102122.576
[59] A="Deaths" | B="India" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=33559.119, J=44408.355, K=23819.16, L=31
    M  =L59*I59   <- as written in M59  fmt #,##0
        values: M=1040332.689
[60] A="Deaths" | B="India" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=34400.0124, J=45628.4556, K=24654.5208, L=21
    M  =L60*I60   <- as written in M60  fmt #,##0
        values: M=722400.2604
[61] A="Deaths" | B="India" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=33760.0615, J=44410.1693, K=24037.2593, L=16
    M  =L61*I61   <- as written in M61  fmt #,##0
        values: M=540160.984
[62] A="Deaths" | B="India" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=51456.0302, J=71457.551, K=33948.62, L=12
    M  =L62*I62   <- as written in M62  fmt #,##0
        values: M=617472.3624
[63] A="Deaths" | B="Philippines" | C="Both" | D="25 to 29" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=22.0002803, J=80.9925898, K=2.90431762, L=113
    M  =L63*I63   <- as written in M63  fmt #,##0
        values: M=2486.031674
[64] A="Deaths" | B="Philippines" | C="Both" | D="30 to 34" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=42.6085714, J=133.133979, K=7.29026271, L=106
    M  =L64*I64   <- as written in M64  fmt #,##0
        values: M=4516.508568
[65] A="Deaths" | B="Philippines" | C="Both" | D="35 to 39" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=79.1874036, J=213.949439, K=15.5861273, L=100
    M  =L65*I65   <- as written in M65  fmt #,##0
        values: M=7918.74036
[66] A="Deaths" | B="Philippines" | C="Both" | D="40 to 44" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=148.142982, J=355.724982, K=36.0243672, L=86
    M  =L66*I66   <- as written in M66  fmt #,##0
        values: M=12740.29645
[67] A="Deaths" | B="Philippines" | C="Both" | D="45 to 49" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=269.106703, J=586.496701, K=75.6288739, L=76
    M  =L67*I67   <- as written in M67  fmt #,##0
        values: M=20452.10943
[68] A="Deaths" | B="Philippines" | C="Both" | D="50 to 54" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=432.308893, J=862.506855, K=140.274125, L=65
    M  =L68*I68   <- as written in M68  fmt #,##0
        values: M=28100.07805
[69] A="Deaths" | B="Philippines" | C="Both" | D="55 to 59" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=600.113342, J=1140.1037, K=220.906721, L=55
    M  =L69*I69   <- as written in M69  fmt #,##0
        values: M=33006.23381
[70] A="Deaths" | B="Philippines" | C="Both" | D="60 to 64" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=724.646644, J=1355.56699, K=289.824823, L=40
    M  =L70*I70   <- as written in M70  fmt #,##0
        values: M=28985.86576
[71] A="Deaths" | B="Philippines" | C="Both" | D="65 to 69" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=743.091894, J=1381.42424, K=310.836825, L=31
    M  =L71*I71   <- as written in M71  fmt #,##0
        values: M=23035.84871
[72] A="Deaths" | B="Philippines" | C="Both" | D="70 to 74" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=671.163556, J=1260.38008, K=283.79467, L=21
    M  =L72*I72   <- as written in M72  fmt #,##0
        values: M=14094.43468
[73] A="Deaths" | B="Philippines" | C="Both" | D="75 to 79" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=609.085644, J=1128.68781, K=265.233778, L=16
    M  =L73*I73   <- as written in M73  fmt #,##0
        values: M=9745.370304
[74] A="Deaths" | B="Philippines" | C="Both" | D="80 plus" | E="All causes" | F="Lead exposure" | G="Number"
    H:L  entered values: H=2019, I=1049.02871, J=1972.98646, K=411.789447, L=12
    M  =L74*I74   <- as written in M74  fmt #,##0
        values: M=12588.34452
```
