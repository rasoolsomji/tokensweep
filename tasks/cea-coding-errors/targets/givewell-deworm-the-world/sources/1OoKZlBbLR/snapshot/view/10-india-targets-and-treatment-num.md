# India targets and treatment num

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:"
    B  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2018.xlsx","Deworm the World target and treatment figures 2018")   <- as written in B1
        values: B=Deworm the World target and treatment fi…
[2] B="Summary" | D="Total (EA + Non-EA Coverage)" | G="Evidence Action-Supported States (PSAC + SAC)" | J="Non-Evidence Action Supported States PSAC + SAC" | M="Notes"
[3] B="NDD Year" | C="NDD Round" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Targeted for STH treatment" | H="Total Treated for STH" | I="Percentage Coverage for STH" | J="Total Targeted for STH treatment" | K="Total Treated for STH" | L="Percentage Coverage for STH"
[4] C="February" | M="Rough estimate of coverage, NDD program's first official round was Feb 2015"
    B  entered values: B=2014
    E  =D53   <- as written in E4  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=29480000
[5] C="February" | M="Launch of NDD program"
    B  entered values: B=2015
    D:E  =G5+J5   <- as written in D5  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=103129559, E=89841777
    F  =E5/D5   <- as written in F5  (pattern 2 of 4 in this row)  fmt 0.0%
        values: F=0.8711544767
    G:I  =E51   <- as written in G5  (pattern 3 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=55442148, H=49300417, I=0.8892227083
    J:L  =E52   <- as written in J5  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=47687411, K=40541360, L=0.8501480611
[6] C="February"
    B  entered values: B=2016
    D:F  =H53   <- as written in D6  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=204756073, E=178676163, F=0.8726293701
    G:I  =H51   <- as written in G6  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=96170369, H=86899182, I=0.903596221
    J:L  =H52   <- as written in J6  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=108585704, K=91776981, L=0.8452031678
[7] C="August"
    D:F  =K53   <- as written in D7  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=144675179, E=119696405, F=0.8273458227
    G:I  =K51   <- as written in G7  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=45326628, H=35550316, I=0.7843141563
    J:L  =K52   <- as written in J7  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=99348551, K=84146089, L=0.8469785231
[8] C="February"
    B  entered values: B=2017
    D:F  =N53   <- as written in D8  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=292979571, E=260463099, F=0.8890145416
    G:I  =N51   <- as written in G8  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=158982323, H=140449219, I=0.8834266373
    J:L  =N52   <- as written in J8  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=133997248, K=120013880, L=0.8956443643
[9] C="August"
    D:F  =Q53   <- as written in D9  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=254554464, E=227148275, F=0.8923366396
    G:I  =Q51   <- as written in G9  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=133366168, H=116692780, I=0.8749803773
    J:L  =Q52   <- as written in J9  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=121188296, K=110455495, L=0.911436984
[10] C="February"
    B  entered values: B=2018
    D:F  =T53   <- as written in D10  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=294942762, E=266780903, F=0.904517545
    G:I  =T51   <- as written in G10  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=182244092, H=162343605, I=0.8908031159
    J:L  =T52   <- as written in J10  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=112698670, K=104437298, L=0.9266950355
[11] C="August"
    D:F  =W53   <- as written in D11  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=249571542, E=226922278, F=0.9092474093
    G:I  =W51   <- as written in G11  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=140747401, H=126290720, I=0.8972863378
    J:L  =W52   <- as written in J11  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=108824141, K=100631558, L=0.924717228
[13] B="State" | D="February 2014 (rough coverage due to unavilability of data)" | E="February 2015 NDD" | H="February 2016 NDD" | K="August 2016 NDD" | N="February 2017 NDD" | Q="August 2017 NDD" | T="February 2018 NDD" | W="August 2018 NDD"
[14] D="Total Treated for STH" | E="Total Targeted for STH treatment" | F="Total Treated for STH" | G="Percentage Coverage for STH" | H="Total Targeted for STH treatment" | I="Total Treated for STH" | J="Percentage Coverage for STH" | K="Total Targeted for STH treatment" | L="Total Treated for STH" | M="Percentage Coverage for STH" | N="Total Targeted for STH treatment" | O="Total Treated for STH" | P="Percentage Coverage for STH" | Q="Total Targeted for STH treatment" | R="Total Treated for STH" | S="Percentage Coverage for STH" | T="Total Targeted for STH treatment" | U="Total Treated for STH" | V="Percentage Coverage for STH" | W="Total Targeted for STH treatment" | X="Total Treated for STH" | Y="Percentage Coverage for STH"
[15] B="Andaman & Nicobar Islands"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=90699, I=85273, K=90932, L=87415, N=97270, O=94041, Q=93945, R=92015, T=96903, U=94279, W=93939, X=92209  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.9401757461, M=0.9613227467  fmt 0.0%
    P,S,V,Y  =O15/N15   <- as written in P15  fmt 0.0%
        values: P=0.9668037422, S=0.9794560647, V=0.972921375, Y=0.9815837937
[16] B="Andhra Pradesh"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=7713883, I=7647404, K=7513149, L=7066739, N=7462014, O=7090570, Q=7328670, R=6896860, T=7767473, U=7486306, W=7575440, X=7394401  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.991381902, M=0.9405828368  fmt 0.0%
    P,S,V,Y  =O16/N16   <- as written in P16  fmt 0.0%
        values: P=0.9502220178, S=0.94107935, V=0.9638019984, Y=0.9761018502
[17] B="Arunachal Pradesh"
    H:I,N:O,Q:R,T:U,W:X  entered values: H=534530, I=471232, N=557821, O=498110, Q=359300, R=327559, T=482183, U=428734, W=451378, X=431195  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.8815819505  fmt 0.0%
    P,S,V,Y  =O17/N17   <- as written in P17  fmt 0.0%
        values: P=0.8929567012, S=0.911658781, V=0.8891520439, Y=0.9552858137
    K:M  EMPTY (no value, no formula)
[18] B="Assam"
    E:F,H:I,N:O,Q:R,T:U,W:X  entered values: E=7243398, F=4170211, H=6586932, I=4876771, N=9923230, O=8044860, Q=9916839, R=8553500, T=10759059, U=8711677, W=10180208, X=9110958  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.576, J=0.7403706308  fmt 0.0%
    P,S,V,Y  =O18/N18   <- as written in P18  fmt 0.0%
        values: P=0.8107098193, S=0.8625228261, V=0.8097062206, Y=0.8949677649
    K:M  EMPTY (no value, no formula)
[19] B="Bihar"
    D:F,H:I,N:O,Q:R,T:U,W:X  entered values: D=16300000, E=20438215, F=18718184, H=37988157, I=34644288, N=47379899, O=43274297, Q=47808801, R=41988268, T=52880800, U=45597769, W=19678690, X=17463905  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.92, J=0.911976014  fmt 0.0%
    P,S,V,Y  =O19/N19   <- as written in P19  fmt 0.0%
        values: P=0.913347177, S=0.8782539432, V=0.8622745685, Y=0.8874526201
    K:M  EMPTY (no value, no formula)
[20] B="Chandigarh"
    H:I,N:O,Q:R,T:U,W:X  entered values: H=283873, I=211947, N=287541, O=212784, Q=273714, R=207964, T=264563, U=211380, W=283803, X=205318  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.7466261321  fmt 0.0%
    P,S,V,Y  =O20/N20   <- as written in P20  fmt 0.0%
        values: P=0.7400127286, S=0.7597857618, V=0.7989779372, Y=0.7234525357
    K:M  EMPTY (no value, no formula)
[21] B="Chhattisgarh"
    E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: E=978008, F=916596, H=2514424, I=2321789, K=6425787, L=5574411, N=8716870, O=7535352, Q=10232051, R=9291697, T=10467522, U=9481720, W=10588433, X=9342416  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J,M  entered values: G=0.94, J=0.9233880205, M=0.8675063459  fmt 0.0%
    P,S,V,Y  =O21/N21   <- as written in P21  fmt 0.0%
        values: P=0.8644561637, S=0.9080972134, V=0.9058227917, Y=0.882322814
[22] B="Dadar and Nagar Haveli"
    E:F,H:I,N:O,Q:R,T:U,W:X  entered values: E=115097, F=109317, H=111068, I=107324, N=128311, O=124040, Q=123102, R=121396, T=124047, U=122027, W=129163, X=126836  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.95, J=0.9662909209  fmt 0.0%
    P,S,V,Y  =O22/N22   <- as written in P22  fmt 0.0%
        values: P=0.9667136878, S=0.9861415737, V=0.9837158496, Y=0.9819840047
    K:M  EMPTY (no value, no formula)
[23] B="Daman and Diu"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=38509, I=37269, K=40739, L=37344, N=46265, O=41291, Q=41830, R=39641, T=41830, U=39759, W=44231, X=42085  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.9677997351, M=0.9166646211  fmt 0.0%
    P,S,V,Y  =O23/N23   <- as written in P23  fmt 0.0%
        values: P=0.8924889225, S=0.947669137, V=0.9504900789, Y=0.9514819923
[24] B="Delhi"
    D,H:I,N:O,Q:R,T:U,W:X  entered values: D=2380000, H=4730532, I=3056474, N=3887437, O=3121586, Q=3728688, R=2924094, T=3689648, U=2977998, W=3886911, X=3054892  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.6461163353  fmt 0.0%
    P,S,V,Y  =O24/N24   <- as written in P24  fmt 0.0%
        values: P=0.8029933347, S=0.7842152521, V=0.8071225223, Y=0.7859433879
    E:G,K:M  EMPTY (no value, no formula)
[25] B="Goa"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=382544, I=341094, K=379990, L=333260, N=361682, O=331361, Q=387614, R=360124, T=386890, U=364458, W=388625, X=363241  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.8916464511, M=0.8770230796  fmt 0.0%
    P,S,V,Y  =O25/N25   <- as written in P25  fmt 0.0%
        values: P=0.9161666879, S=0.929078929, V=0.9420196955, Y=0.9346825346
[26] B="Gujarat"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=10742629, I=10099062, K=12764274, L=11156211, N=14896818, O=13915614, Q=14513023, R=13784226, T=15576720, U=15012669, W=15731997, X=14412996  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.9400922251, M=0.8740184518  fmt 0.0%
    P,S,V,Y  =O26/N26   <- as written in P26  fmt 0.0%
        values: P=0.9341333163, S=0.9497832395, V=0.9637888464, Y=0.9161580694
[27] B="Haryana"
    E:F,H:I,N:O,Q:R,T:U,W:X  entered values: E=2904534, F=2559886, H=6647779, I=5541480, N=6611173, O=5904602, Q=7612042, R=6785920, T=7687264, U=7404278, W=8075517, X=7781662  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.881, J=0.8335836676  fmt 0.0%
    P,S,V,Y  =O27/N27   <- as written in P27  fmt 0.0%
        values: P=0.8931247148, S=0.8914716971, V=0.9631876829, Y=0.9636116177
    K:M  EMPTY (no value, no formula)
[28] B="Himachal Pradesh"
    H:I,N:O,T:U  entered values: H=1252743, I=1211666, N=2043775, O=1965357, T=2049595, U=2020089  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.9672103536  fmt 0.0%
    P,V  =O28/N28   <- as written in P28  fmt 0.0%
        values: P=0.9616308057, V=0.9856039852
    K:M,Q:S  EMPTY (no value, no formula)
[29] B="J&K"
    K:L,Q:R,W:X  entered values: K=2268744, L=1160462, Q=3956058, R=3596879, W=4242372, X=3965053  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    M  entered values: M=0.5114997549  fmt 0.0%
    S,Y  =R29/Q29   <- as written in S29  fmt 0.0%
        values: S=0.9092078529, Y=0.934631145
    N:P,T:V  EMPTY (no value, no formula)
[30] B="Jharkhand"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=3305464, I=2560493, K=10073197, L=8914090, N=8404412, O=7710575, Q=12685000, R=10370851, T=9367261, U=8187371, W=13547861, X=11695267  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.7746243795, M=0.8849315664  fmt 0.0%
    P,S,V,Y  =O30/N30   <- as written in P30  fmt 0.0%
        values: P=0.9174437188, S=0.8175680725, V=0.8740410884, Y=0.8632556091
[31] B="Karnataka"
    E,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: E=8549700, H=9550555, I=8723675, K=14274869, L=10619915, N=14070536, O=12838006, Q=14236781, R=12915220, T=15682700, U=14793454, W=16352145, X=15643816  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F  entered values: F=7492685  fmt 0
    G,J,M  entered values: G=0.876, J=0.9134207384, M=0.7439588412  fmt 0.0%
    P,S,V,Y  =O31/N31   <- as written in P31  fmt 0.0%
        values: P=0.9124034792, S=0.9071727661, V=0.9432976465, Y=0.9566828083
[32] B="Kerala"
    K:L,N:O,Q:R,T:U  entered values: K=7266271, L=5695337, N=7289283, O=5979854, Q=6929959, R=5980342, T=6950535, U=6206037  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    M  entered values: M=0.7838046503  fmt 0.0%
    P,S,V  =O32/N32   <- as written in P32  fmt 0.0%
        values: P=0.8203624417, S=0.8629693192, V=0.8928862311
[33] B="Lakshadweep"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=18196, I=18936, K=18811, L=17044, N=17652, O=16783, Q=18368, R=17392, T=17912, U=17155, W=18057, X=17982  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=1.040668279, M=0.9060655999  fmt 0.0%
    P,S,V,Y  =O33/N33   <- as written in P33  fmt 0.0%
        values: P=0.9507704509, S=0.9468641115, V=0.9577378294, Y=0.9958464861
[34] B="Madya Pradesh"
    E:F,H:I,N:O,T:U  entered values: E=20851407, F=18490500, H=15271305, I=13888604, N=19873840, O=18119119, T=28505185, U=25752340  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.89, J=0.9094575742  fmt 0.0%
    P,V  =O34/N34   <- as written in P34  fmt 0.0%
        values: P=0.9117069977, V=0.903426517
    K:M,Q:S  EMPTY (no value, no formula)
[35] B="Maharashtra"
    E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: E=13186599, F=12459894, H=16004370, I=11374063, K=22117576, L=18209973, N=19578935, O=17575430, Q=21636816, R=19281186, T=22221497, U=20338702, W=22872218, X=20745629  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J,M  entered values: G=0.945, J=0.7106848317, M=0.8233258925  fmt 0.0%
    P,S,V,Y  =O35/N35   <- as written in P35  fmt 0.0%
        values: P=0.8976703789, S=0.8911286208, V=0.9152714599, Y=0.907023053
[36] B="Manipur"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=804724, I=821592, K=1025638, L=899477, N=923679, O=662935, Q=978245, R=907782, T=838983, U=763126, W=989705, X=816704  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=1.020961224, M=0.8769926621  fmt 0.0%
    P,S,V,Y  =O36/N36   <- as written in P36  fmt 0.0%
        values: P=0.717711456, S=0.9279699871, V=0.9095845804, Y=0.8251994281
[37] B="Meghalaya"
    H:I,N:O,Q:R,W:X  entered values: H=1076185, I=810273, N=2041171, O=1545384, Q=1035635, R=649228, W=1000318, X=711367  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.752912371  fmt 0.0%
    P,S,Y  =O37/N37   <- as written in P37  fmt 0.0%
        values: P=0.7571065824, S=0.626888817, Y=0.7111408572
    K:M,T:V  EMPTY (no value, no formula)
[38] B="Mizoram"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=417345, I=412375, K=361593, L=297906, N=368318, O=355090, Q=380628, R=346870, T=404680, U=374743, W=394268, X=376210  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.9880913872, M=0.8238710373  fmt 0.0%
    P,S,V,Y  =O38/N38   <- as written in P38  fmt 0.0%
        values: P=0.9640853827, S=0.9113097302, V=0.9260230305, Y=0.9541986669
[39] B="Nagaland"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=621062, I=548249, K=652493, L=588199, N=619171, O=588218, Q=640029, R=594537, T=635927, U=581430, W=636161, X=597739  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.8827604973, M=0.901464077  fmt 0.0%
    P,S,V,Y  =O39/N39   <- as written in P39  fmt 0.0%
        values: P=0.9500089636, S=0.9289219707, V=0.9143030568, Y=0.9396033394
[40] B="Odisha"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=7858514, I=6487472, K=9533349, L=7630534, N=9367461, O=8180251, Q=8912557, R=8069507, T=10173047, U=9401408, W=10182061, X=9504022  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.8255341913, M=0.800404349  fmt 0.0%
    P,S,V,Y  =O40/N40   <- as written in P40  fmt 0.0%
        values: P=0.8732623493, S=0.9054087396, V=0.9241486843, Y=0.933408472
[41] B="Puduchhery"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=312375, I=308577, K=312375, L=308577, N=336734, O=331489, Q=330437, R=327016, T=333085, U=329873, W=339759, X=336310  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.9878415366, M=0.9878415366  fmt 0.0%
    P,S,V,Y  =O41/N41   <- as written in P41  fmt 0.0%
        values: P=0.9844239073, S=0.9896470432, V=0.9903568158, Y=0.9898486869
[42] B="Punjab"
    N:O,Q:R,T:U,W:X  entered values: N=7119585, O=6509281, Q=6927214, R=6500489, T=6951247, U=6550174, W=6838117, X=6312469  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    P,S,V,Y  =O42/N42   <- as written in P42  fmt 0.0%
        values: P=0.9142781496, S=0.938398756, V=0.9423020071, Y=0.9231297154
[43] B="Rajasthan"
    D:F,H:I,N:O,T:U  entered values: D=10800000, E=13174518, F=11175137, H=19887134, I=17580936, N=22514022, O=18602480, T=24401110, U=21204139  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J  entered values: G=0.85, J=0.8840356785  fmt 0.0%
    P,V  =O43/N43   <- as written in P43  fmt 0.0%
        values: P=0.8262619624, V=0.8689825586
    K:M,Q:S  EMPTY (no value, no formula)
[44] B="Sikkim"
    K:L,N:O,Q:R,T:U,W:X  entered values: K=142828, L=146617, N=155741, O=141878, Q=164010, R=157243, T=108676, U=104998, W=156754, X=152658  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    M  entered values: M=1.026528412  fmt 0.0%
    P,S,V,Y  =O44/N44   <- as written in P44  fmt 0.0%
        values: P=0.9109868307, S=0.9587403207, V=0.9661562811, Y=0.9738698853
[45] B="Tamil Nadu"
    E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: E=14032770, F=12673933, H=20891943, I=20082488, K=20584920, L=19891079, N=23555612, O=21922150, Q=23021652, R=22232519, T=22824170, U=22300276, W=22388656, X=21861284  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J,M  entered values: G=0.903, J=0.9612551595, M=0.9662937238  fmt 0.0%
    P,S,V,Y  =O45/N45   <- as written in P45  fmt 0.0%
        values: P=0.9306550813, S=0.9657221384, V=0.9770465257, Y=0.9764446781
[46] B="Telangana"
    E:F,H:I,K:L,N:O,Q:R,T:U,W:X  entered values: E=1655313, F=1075434, H=9968994, I=9277057, K=7613809, L=7321703, N=9277614, O=8975022, Q=9209729, R=8894065, T=9846674, U=9609031, W=9855236, X=9592861  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G,J,M  entered values: G=0.65, J=0.9305910907, M=0.9616347087  fmt 0.0%
    P,S,V,Y  =O46/N46   <- as written in P46  fmt 0.0%
        values: P=0.9673847177, S=0.9657249415, V=0.9758656578, Y=0.9733770962
[47] B="Tripura"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=1183461, I=946472, K=1092834, L=916058, N=1172188, O=1048719, Q=1138238, R=1069319, T=1196299, U=1099099, W=1118234, X=1059433  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.7997492102, M=0.8382407575  fmt 0.0%
    P,S,V,Y  =O47/N47   <- as written in P47  fmt 0.0%
        values: P=0.8946679202, S=0.9394511517, V=0.9187494096, Y=0.9474161937
[48] B="Uttar Pradesh"
    H:I,K:L,N:O,Q:R,T:U,W:X  entered values: H=9356894, I=8240036, K=20121001, L=12824054, N=41643478, O=35183655, Q=38055568, R=32163360, T=19100670, U=16529303, W=58229046, X=50594442  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J,M  entered values: J=0.8806379553, M=0.6373467205  fmt 0.0%
    P,S,V,Y  =O48/N48   <- as written in P48  fmt 0.0%
        values: P=0.8448779182, S=0.8451683076, V=0.8653781778, Y=0.8688866721
[49] B="Uttarakhand"
    H:I,N:O,Q:R,T:U,W:X  entered values: H=2319617, I=2173587, N=2250033, O=2022915, Q=1877921, R=1701206, T=3108607, U=2685101, W=3302239, X=3116918  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.9370456416  fmt 0.0%
    P,S,V,Y  =O49/N49   <- as written in P49  fmt 0.0%
        values: P=0.8990601471, S=0.9058985974, V=0.8637634156, Y=0.9438801976
    K:M  EMPTY (no value, no formula)
[50] B="West Bengal"
    H:I  entered values: H=6289633, I=3768205  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    J  entered values: J=0.5991136526  fmt 0.0%
[51] B="Evidence-Action Supported States Total"
    E:F  =SUM(E19,E21,E34,E43)   <- as written in E51  (pattern 1 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=55442148, F=49300417
    G,J,M,P,S,V,Y  =F51/E51   <- as written in G51  (pattern 2 of 8 in this row)  fmt 0.0%
        values: G=0.8892227083, J=0.903596221, M=0.7843141563, P=0.8834266373, S=0.8749803773, V=0.8908031159, Y=0.8972863378
    H:I  =SUM(H19,H21,H34,H43,H46,H47,H48)   <- as written in H51  (pattern 3 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=96170369, I=86899182
    K:L  =SUM(K21,K30,K46,K47,K48)   <- as written in K51  (pattern 4 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=45326628, L=35550316
    N:O  =SUM(N19,N21,N30,N34,N43,N46:N48)   <- as written in N51  (pattern 5 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: N=158982323, O=140449219
    Q:R  =SUM(Q19,Q21,Q30:Q31,Q46:Q48)   <- as written in Q51  (pattern 6 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=133366168, R=116692780
    T:U  =SUM(T19,T21,T27,T30:T31,T34,T43,T46:T49)   <- as written in T51  (pattern 7 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: T=182244092, U=162343605
    W:X  =SUM(W19,W21,W27,W30:W31,W46:W49)   <- as written in W51  (pattern 8 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: W=140747401, X=126290720
[52] B="Non-Evidence Action Supported States Total"
    E:F  =SUM(E18,E22,E27,E31,E35,E45,E46)   <- as written in E52  (pattern 1 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=47687411, F=40541360
    G,J,M,P,S,V,Y  =F52/E52   <- as written in G52  (pattern 2 of 8 in this row)  fmt 0.0%
        values: G=0.8501480611, J=0.8452031678, M=0.8469785231, P=0.8956443643, S=0.911436984, V=0.9266950355, Y=0.924717228
    H:I  =SUM(H15:H18,H20,H22:H33,H35:H42,H45,H49:H50)   <- as written in H52  (pattern 3 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=108585704, I=91776981
    K:L  =SUM(K15:K16,K23,K25:K26,K29,K31:K33,K35:K36,K38:K41,K44:K45)   <- as written in K52  (pattern 4 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=99348551, L=84146089
    N:O  =SUM(N15:N18,N20,N22:N28,N31:N33,N35:N42,N44:N45,N49)   <- as written in N52  (pattern 5 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: N=133997248, O=120013880
    Q:R  =SUM(Q15:Q18,Q20,Q22:Q27,Q29,Q32:Q33,Q35:Q45,Q49)   <- as written in Q52  (pattern 6 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=121188296, R=110455495
    T:U  =SUM(T15:T18,T20,T22:T26,T28,T32:T33,T35:T42,T44:T45)   <- as written in T52  (pattern 7 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: T=112698670, U=104437298
    W:X  =SUM(W15:W18,W20,W22:W26,W29,W33,W35:W45)   <- as written in W52  (pattern 8 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: W=108824141, X=100631558
[53] B="Total (All States)"
    D  =SUM(D15:D50)   <- as written in D53  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=29480000
    E:F,H:I,K:L,N:O,Q:R,T:U,W:X  =SUM(E51:E52)   <- as written in E53  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=103129559, F=89841777, H=204756073, I=178676163, K=144675179, L=119696405, N=292979571, O=260463099, Q=254554464, R=227148275, T=294942762, U=266780903, W=249571542, X=226922278
    G,J,M,P,S,V,Y  =F53/E53   <- as written in G53  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.8711544767, J=0.8726293701, M=0.8273458227, P=0.8890145416, S=0.8923366396, V=0.904517545, Y=0.9092474093
[55] B="Red Text" | C="Supported by Evidence Action in 2019"
[56] C="Supported by Evidence Action"
```
