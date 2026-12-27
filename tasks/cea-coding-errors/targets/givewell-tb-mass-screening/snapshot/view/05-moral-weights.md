# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="-1 month" | D="0-6 days" | E="7-27 days" | F="28-364 days" | G="1-4 years" | H="5-9 years" | I="10-14 years" | J="15-19 years" | K="20-24 years" | L="25-29 years" | M="30-34 years" | N="35-39 years" | O="40-44 years" | P="45-49 years" | Q="50-54 years" | R="55-59 years" | S="60-64 years" | T="65-69 years" | U="70-74 years" | V="75-79 years" | W="80-84" | X="85+ years"
[2] A="Moral weights" [note]
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[3] A="Age midpoint (years)" [note]
    D  =AVERAGE(0,6)/365   <- as written in D3  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.008219178082
    E  =AVERAGE(7,27)/365   <- as written in E3  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.04657534247
    F  =AVERAGE(28,364)/365   <- as written in F3  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.5369863014
    G  =AVERAGE(1,4)   <- as written in G3  (pattern 4 of 4 in this row)  fmt 0.0
        values: G=2.5
    H:X  entered values: H=7, I=12, J=17, K=22, L=27, M=32, N=37, O=42, P=47, Q=52, R=57, S=62, T=67, U=72, V=77, W=82, X=87  fmt 0
[5] A="Tuberculosis" | B="India"
    D:X  =sumifs($H$16:$H$69,$D$16:$D$69,D$1,$B$16:$B$69,$B5, $E$16:$E$69, $A5)   <- as written in D5  fmt #,##0
        values: D=0, E=0, F=3071.955612, G=1961.274883, H=1261.758039, I=1705.831814, J=4494.026668, K=8818.315721, L=13091.35164, M=19028.07065, N=24650.36087, O=27868.17102, P=31101.13713, Q=37921.09, R=42515.53552, S=42238.10128, T=43135.00333, U=41493.35564, V=33823.69028, W=28699.94128, X=15754.79095
[7] A="% in each age bracket - TB" | B="India"
    C:X  =C5/sum($C5:$X5)   <- as written in C7  fmt 0%
        values: C=0, D=0, E=0, F=0.007268599638, G=0.004640601528, H=0.002985464369, I=0.004036193901, J=0.01063338301, K=0.02086514734, L=0.03097564087, M=0.04502259958, N=0.05832558368, O=0.06593929191, P=0.07358886085, Q=0.08972565228, R=0.1005966378, S=0.09994019655, T=0.1020623698, U=0.09817804289, V=0.08003073415, W=0.06790735582, X=0.03727764403
[9] A="Value of preventing death - India - TB"
    B  =SUMPRODUCT(C$2:X$2,C7:X7)   <- as written in B9  fmt #,##0
        values: B=54.65706893
[10] A="Mean age of death - India - TB"
    B  =SUMPRODUCT(C$3:X$3,C7:X7)   <- as written in B10  fmt #,##0
        values: B=56.86483384
[11] A="Value of preventing death - children aged under 10"
    B  =(SUM(F5)/SUM($F$5:$H$5)*F2)+(SUM(G5)/SUM($F$5:$H$5)*G2)+(SUM(H5)/SUM($F$5:$H$5)*H2)   <- as written in B11  fmt #,##0
        values: B=115.7222644
[14] A="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/73b8cef251c6de75a310d6133a1395aa"
[15] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[16] A="Deaths" | B="India" | C="Both" | D="<5 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=5033.230495, I=6441.077953, J=3768.479956
[17] A="Deaths" | B="India" | C="Both" | D="28-364 days" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=3071.955612, I=4032.7545, J=2294.533111
[18] A="Deaths" | B="India" | C="Both" | D="1-4 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=1961.274883, I=2579.474998, J=1467.49838
[19] A="Deaths" | B="India" | C="Both" | D="5-9 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=1261.758039, I=1669.39534, J=935.7014061
[20] A="Deaths" | B="India" | C="Both" | D="10-14 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=1705.831814, I=2140.113768, J=1291.113878
[21] A="Deaths" | B="India" | C="Both" | D="15-19 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=4494.026668, I=5457.147983, J=3533.957614
[22] A="Deaths" | B="India" | C="Both" | D="20-24 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=8818.315721, I=10653.53827, J=7200.526271
[23] A="Deaths" | B="India" | C="Both" | D="25-29 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=13091.35164, I=15425.97658, J=11012.94347
[24] A="Deaths" | B="India" | C="Both" | D="30-34 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=19028.07065, I=22169.96589, J=16226.8334
[25] A="Deaths" | B="India" | C="Both" | D="35-39 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=24650.36087, I=29024.61116, J=20842.20848
[26] A="Deaths" | B="India" | C="Both" | D="40-44 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=27868.17102, I=33274.1605, J=23184.38084
[27] A="Deaths" | B="India" | C="Both" | D="45-49 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=31101.13713, I=37900.25309, J=25209.53399
[28] A="Deaths" | B="India" | C="Both" | D="50-54 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=37921.09, I=46501.24541, J=31051.13778
[29] A="Deaths" | B="India" | C="Both" | D="55-59 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=42515.53552, I=52222.44336, J=34082.7828
[30] A="Deaths" | B="India" | C="Both" | D="60-64 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=42238.10128, I=51137.55147, J=34495.03911
[31] A="Deaths" | B="India" | C="Both" | D="65-69 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=43135.00333, I=51261.56676, J=36132.78509
[32] A="Deaths" | B="India" | C="Both" | D="70-74 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=41493.35564, I=49356.76186, J=34400.50925
[33] A="Deaths" | B="India" | C="Both" | D="75-79 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=33823.69028, I=40705.47215, J=28285.3781
[34] A="Deaths" | B="India" | C="Both" | D="80+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=44454.73223, I=53307.98113, J=37342.53033
[35] A="Deaths" | B="India" | C="Both" | D="All ages" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=422633.7606, I=498664.9823, J=358351.3215
[36] A="Deaths" | B="India" | C="Both" | D="5-14 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=2967.589852, I=3746.544995, J=2250.564511
[37] A="Deaths" | B="India" | C="Both" | D="15-49 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=129051.4337, I=151316.1179, J=109094.8127
[38] A="Deaths" | B="India" | C="Both" | D="50-69 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=165809.7285, I=199503.0337, J=137696.3457
[39] A="Deaths" | B="India" | C="Both" | D="70+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=119771.7781, I=142359.2534, J=100801.1013
[40] A="Deaths" | B="India" | C="Both" | D="<1 year" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=3071.955612, I=4032.7545, J=2294.533111
[41] A="Deaths" | B="India" | C="Both" | D="80-84" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=28699.94128, I=35367.92377, J=23805.72646
[42] A="Deaths" | B="India" | C="Both" | D="85-89" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=11687.62623, I=14076.65721, J=9640.105
[43] A="Deaths" | B="India" | C="Both" | D="90-94" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=3508.418084, I=4239.638, J=2771.830513
[44] A="Deaths" | B="India" | C="Both" | D="20+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=410138.9136, I=484979.4873, J=347027.4707
[45] A="Deaths" | B="India" | C="Both" | D="0-14 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=8000.820347, I=9901.910666, J=6354.982198
[46] A="Deaths" | B="India" | C="Both" | D="50-74 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=207303.0841, I=247251.1088, J=172778.945
[47] A="Deaths" | B="India" | C="Both" | D="25+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=401320.5979, I=475428.1116, J=339977.8049
[48] A="Deaths" | B="India" | C="Both" | D="<20 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=12494.84702, I=15022.18568, J=10181.51602
[49] A="Deaths" | B="India" | C="Both" | D="10-24 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=15018.1742, I=17831.04418, J=12477.032
[50] A="Deaths" | B="India" | C="Both" | D="85+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=15754.79095, I=18971.5585, J=12950.1762
[51] A="Deaths" | B="India" | C="Both" | D="10-19 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=6199.858481, I=7420.743906, J=4952.282938
[52] A="Deaths" | B="India" | C="Both" | D="10 to 54 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=168678.3538, I=198545.3085, J=142118.9755
[53] A="Deaths" | B="India" | C="Both" | D="0-9 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=6294.988534, I=7934.35955, J=4868.804305
[54] A="Deaths" | B="India" | C="Both" | D="5-19 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=7461.61652, I=8994.371221, J=5993.68771
[55] A="Deaths" | B="India" | C="Both" | D="15-39 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=70082.12555, I=81109.2494, J=59688.24758
[56] A="Deaths" | B="India" | C="Both" | D="25-49 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=115739.0913, I=135946.8068, J=98309.5
[57] A="Deaths" | B="India" | C="Both" | D="55+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=247660.4183, I=294329.7696, J=208161.535
[58] A="Deaths" | B="India" | C="Both" | D="60-79 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=160690.1505, I=191241.8289, J=135510.7161
[59] A="Deaths" | B="India" | C="Both" | D="65-74 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=84628.36, I=100429.8531, J=71282.86815
[60] A="Deaths" | B="India" | C="Both" | D="75+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=78278.4225, I=92824.39696, J=65773.30553
[61] A="Deaths" | B="India" | C="Both" | D="95+ years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=558.7466289, I=684.3475317, J=434.306963
[62] A="Deaths" | B="India" | C="Both" | D="75-84 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=62523.63156, I=74603.51456, J=52415.43951
[63] A="Deaths" | B="India" | C="Both" | D="20-54 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=162478.4954, I=191012.5173, J=136891.4835
[64] A="Deaths" | B="India" | C="Both" | D="55-89 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=243593.2536, I=289736.1969, J=204823.9376
[65] A="Deaths" | B="India" | C="Both" | D="60-89 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=201077.718, I=238661.5131, J=169775.3185
[66] A="Deaths" | B="India" | C="Both" | D="65-89 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=158839.6168, I=188459.7705, J=134882.2962
[67] A="Deaths" | B="India" | C="Both" | D="70-89 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=115704.6134, I=137860.5949, J=97235.03
[68] A="Deaths" | B="India" | C="Both" | D="75-94 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=77719.67587, I=92156.67702, J=65300.75724
[69] A="Deaths" | B="India" | C="Both" | D="<70 years" | E="Tuberculosis" | F="Number"
    G:J  entered values: G=2019, H=302861.9825, I=357987.5135, J=254893.1406
```
