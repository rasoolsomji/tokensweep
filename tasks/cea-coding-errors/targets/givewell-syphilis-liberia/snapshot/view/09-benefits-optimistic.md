# Benefits - optimistic

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Trend"
    C  entered values: C=2020
    D:L  =C1+1   <- as written in D1
        values: D=2021, E=2022, F=2023, G=2024, H=2025, I=2026, J=2027, K=2028, L=2029
[2] A="Screening"
[3] A="Counterfactual"
[4] A="Number of pregnant women attending at least 1 ANC visit" [note]
    C:L  =Assumptions!$D$6*Assumptions!$D$10*(1+Assumptions!$D$7)^(C1-2019)   <- as written in C4  fmt #,###
        values: C=218605.7178, D=223196.4379, E=227883.5631, F=232669.1179, G=237555.1694, H=242543.8279, I=247637.2483, J=252837.6306, K=258147.2208, L=263568.3124
[5] A="Percent of ANC attendants who are screened for syphilis - counterfactual" [note]
    C:J  =Assumptions!$D19+Assumptions!$D20*(C1-2020)   <- as written in C5  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.076, D=0.096, E=0.116, F=0.136, G=0.156, H=0.176, I=0.196, J=0.216
    K:L  =D11   <- as written in K5  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.4099924156, L=0.7145806569
[6] A="Number of pregnant women getting screened for syphilis - counterfactual"
    C:L  =C4*C5   <- as written in C6  fmt #,##0
        values: C=16614.03455, D=21426.85804, E=26434.49332, F=31643.00004, G=37058.60643, H=42687.71372, I=48536.90067, J=54612.9282, K=105838.4026, L=188340.8178
[8] A="Intervention"
[9] A="Number of pregnant women getting screened for HIV" [note]
    C  =Assumptions!$D15*(1+Assumptions!$D$16)^(C1-2019)   <- as written in C9  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=164433.071
    D:L  =C9*(1+Assumptions!$D$16)   <- as written in D9  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=167886.1655, E=171411.775, F=175011.4222, G=178686.6621, H=182439.082, I=186270.3027, J=190181.9791, K=194175.8007, L=198253.4925
[10] A="Number of women getting screened for syphilis - intervention" [note]
    C:L  =IF(C1<2019+Assumptions!$D$24, D10/(1+Assumptions!$D$27), C9*Assumptions!$D25)   <- as written in C10  fmt #,##0
        values: C=51423.53249, D=91508.84673, E=162841.1862, F=166260.8511, G=169752.329, H=173317.1279, I=176956.7876, J=180672.8801, K=184467.0106, L=188340.8178
[11] A="Percent of ANC attendants who are screened for syphilis - intervention" [note]
    C:L  =C10/C4   <- as written in C11  fmt 0%
        values: C=0.2352341604, D=0.4099924156, E=0.7145806569, F=0.7145806569, G=0.7145806569, H=0.7145806569, I=0.7145806569, J=0.7145806569, K=0.7145806569, L=0.7145806569
[12] A="Additional women screened for syphilis"
    C:L  =C10-C6   <- as written in C12  fmt #,##0
        values: C=34809.49794, D=70081.98869, E=136406.6929, F=134617.8511, G=132693.7226, H=130629.4142, I=128419.8869, J=126059.9519, K=78628.60798, L=0
[14] A="Treatment"
[15] A="Treatment rate among women who test positive - counterfactual" [note]
    C:L  =Assumptions!$D$32 + Assumptions!$D$33*(C1-2020)   <- as written in C15  fmt 0%
        values: C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6, L=0.6
[16] A="Treatment rate among women who test positive - intervention" [note]
    C  =IF(C1<2020+Assumptions!$D$35, Assumptions!$D$32 + Assumptions!$D$34*(C1-2020), A16)   <- as written in C16  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.6
    D:L  =IF(D1<2020+Assumptions!$D$35, Assumptions!$D$32 + Assumptions!$D$34*(D1-2020), C16)   <- as written in D16  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.67, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74, K=0.74, L=0.74
[17] A="Additional women treated for syphilis" [note]
    C:L  =(C10*C16-C6*C15)*Assumptions!$D42   <- as written in C17  fmt #,##0
        values: C=868.9385865, D=2015.937161, E=4353.566669, F=4328.830643, G=4301.135782, H=4270.368722, I=4236.412645, J=4199.14718, K=3037.232802, L=1097.014988
[18] A="Additional women who are treated before the 3rd trimester and had active infections" [note]
    C:L  =C17*Assumptions!$D39*Assumptions!$D11   <- as written in C18  fmt #,##0
        values: C=435.0527618, D=1009.322227, E=2179.706636, F=2167.322013, G=2153.455986, H=2138.051797, I=2121.050958, J=2102.393203, K=1520.65582, L=549.2441094
[20] A="Impact - current pregnancy" [note]
[21] A="Stillbirths averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C30*'Treatment effects'!$C36   <- as written in C21  fmt #,##0
        values: C=96.36662212, D=223.5705235, E=482.8172215, F=480.0739584, G=477.0025558, H=473.5904417, I=469.8246607, J=465.6918634, K=336.8337766, L=121.6606448
[22] A="Neonatal deaths averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C31*'Treatment effects'!$C37   <- as written in C22  fmt #,##0
        values: C=45.17185412, D=104.7986829, E=226.3205726, F=225.034668, G=223.594948, H=221.9955195, I=220.2303097, J=218.293061, K=157.8908328, L=57.02842727
[23] A="Congenital syphilis averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C32*'Treatment effects'!$C38   <- as written in C23  fmt #,##0
        values: C=113.4578728, D=263.222218, E=568.4480135, F=565.2182147, G=561.6020788, H=557.5848039, I=553.151137, J=548.2853612, K=396.5734499, L=143.2379559
[24] A="Low birth weights averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C33*'Treatment effects'!$C39   <- as written in C24  fmt #,##0
        values: C=35.54988194, D=82.4757114, E=178.1124506, F=177.1004542, G=175.9674063, H=174.708669, I=173.3194632, J=171.7948643, K=124.2588017, L=44.88090861
[26] A="Impact - future pregancies" [note]
[27] A="Stillbirths averted due to treatment"
    C:L  =C21*Assumptions!$D$53*(1-'Treatment effects'!$C$16)   <- as written in C27  fmt #,##0
        values: C=21.6237888, D=50.16718108, E=108.3397695, F=107.7242063, G=107.0350117, H=106.2693645, I=105.4243577, J=104.4969958, K=75.58241938, L=27.29953621
[28] A="Neonatal deaths averted due to treatment"
    C:L  =C22*Assumptions!$D$53*(1-'Treatment effects'!$C$16)   <- as written in C28  fmt #,##0
        values: C=10.136151, D=23.51586613, E=50.78426696, F=50.49572173, G=50.17266173, H=49.8137646, I=49.41766765, J=48.98296676, K=35.42925908, L=12.7966576
[29] A="Congenital syphilis averted due to treatment"
    C:L  =C23*Assumptions!$D$53*(1-'Treatment effects'!$C$16)   <- as written in C29  fmt #,##0
        values: C=25.45890917, D=59.06465875, E=127.5545362, F=126.8297989, G=126.0183711, H=125.1169313, I=124.122057, J=123.0302214, K=88.98745578, L=32.1412875
[30] A="Low birth weights averted due to treatment"
    C:L  =C24*Assumptions!$D$53*(1-'Treatment effects'!$C$16)   <- as written in C30  fmt #,##0
        values: C=7.977068431, D=18.50679546, E=39.96680522, F=39.73972246, G=39.48547687, H=39.20302775, I=38.89130267, J=38.5491966, K=27.88253886, L=10.07086549
[32] A="Total impact" [note]
[33] A="Stillbirths averted"
    C:L  =C21 + C27/(1+Assumptions!$D$56)   <- as written in C33  fmt #,##0
        values: C=117.9904109, D=273.7377045, E=591.156991, F=587.7981647, G=584.0375675, H=579.8598062, I=575.2490183, J=570.1888592, K=412.416196, L=148.960181
[34] A="Neonatal deaths averted"
    C:L  =C22 + C28/(1+Assumptions!$D$56)   <- as written in C34  fmt #,##0
        values: C=55.30800512, D=128.314549, E=277.1048396, F=275.5303897, G=273.7676098, H=271.8092841, I=269.6479773, J=267.2760277, K=193.3200919, L=69.82508487
[35] A="Congenital syphilis averted"
    C:L  =C23 + C29/(1+Assumptions!$D$56)   <- as written in C35  fmt #,##0
        values: C=138.916782, D=322.2868768, E=696.0025497, F=692.0480136, G=687.6204499, H=682.7017352, I=677.273194, J=671.3155825, K=485.5609056, L=175.3792434
[36] A="Low birth weights averted"
    C:L  =C24 + C30/(1+Assumptions!$D$56)   <- as written in C36  fmt #,##0
        values: C=43.52695037, D=100.9825069, E=218.0792558, F=216.8401766, G=215.4528831, H=213.9116968, I=212.2107659, J=210.3440609, K=152.1413406, L=54.95177411
[38] A="Present value of impact for first ten years of benefits" [note]
[39] A="Discount factor" [note]
    C:L  =1/(1+Assumptions!$D$56)^(C$1-2020)   <- as written in C39  fmt #,##0.00
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[40] A="Stillbirths averted"
    C  =C33*C$39   <- as written in C40  (pattern 1 of 2 in this row)  fmt 0
        values: C=117.9904109
    D:L  =D33*D39   <- as written in D40  (pattern 2 of 2 in this row)  fmt 0
        values: D=273.7377045, E=591.156991, F=587.7981647, G=584.0375675, H=579.8598062, I=575.2490183, J=570.1888592, K=412.416196, L=148.960181
[41] A="Neonatal deaths averted"
    C:L  =C34*C$39   <- as written in C41  fmt 0
        values: C=55.30800512, D=128.314549, E=277.1048396, F=275.5303897, G=273.7676098, H=271.8092841, I=269.6479773, J=267.2760277, K=193.3200919, L=69.82508487
[42] A="Congenital syphilis averted"
    C:L  =C35*C$39   <- as written in C42  fmt 0
        values: C=138.916782, D=322.2868768, E=696.0025497, F=692.0480136, G=687.6204499, H=682.7017352, I=677.273194, J=671.3155825, K=485.5609056, L=175.3792434
[43] A="Low birth weights averted"
    C:L  =C36*C$39   <- as written in C43  fmt 0
        values: C=43.52695037, D=100.9825069, E=218.0792558, F=216.8401766, G=215.4528831, H=213.9116968, I=212.2107659, J=210.3440609, K=152.1413406, L=54.95177411
```
