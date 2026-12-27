# Benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Trend"
    C  entered values: C=2021
    D:L  =C1+1   <- as written in D1
        values: D=2022, E=2023, F=2024, G=2025, H=2026, I=2027, J=2028, K=2029, L=2030
[2] A="Screening"
[3] A="Counterfactual"
[4] A="Number of pregnant women attending at least one ANC visit" [note]
    C:L  =Assumptions!$C$12*(1+Assumptions!$C$7)^(C1-2019)   <- as written in C4  fmt #,###
        values: C=223196.4379, D=227883.5631, E=232669.1179, F=237555.1694, G=242543.8279, H=247637.2483, I=252837.6306, J=258147.2208, K=263568.3124, L=269103.247
[5] A="Percent of ANC attendees who are screened for syphilis - counterfactual" [note]
    C:G  =Assumptions!$C19+Assumptions!$C20*(C1-2019)   <- as written in C5  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.116, D=0.136, E=0.156, F=0.176, G=0.196
    H:L  =C12   <- as written in H5  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2352341604, I=0.4099924156, J=0.7145806569, K=0.7145806569, L=0.7145806569
[6] A="Number of pregnant women getting screened for syphilis - counterfactual"
    C:L  =C4*C5   <- as written in C6  fmt #,##0
        values: C=25890.7868, D=30992.16458, E=36296.38239, F=41809.70981, G=47538.59028, H=58252.7402, I=103661.5109, J=184467.0106, K=188340.8178, L=192295.975
[8] A="Intervention"
[9] A="Number of pregnant women getting screened for HIV" [note]
    C:L  =Assumptions!$C15*(1+Assumptions!$C$16)^(C1-2019)   <- as written in C9  fmt #,##0
        values: C=167886.1655, D=171411.775, E=175011.4222, F=178686.6621, G=182439.082, H=186270.3027, I=190181.9791, J=194175.8007, K=198253.4925, L=202416.8158
[10] A="Expected number of syphilis screenings if program were fully scaled up" [note]
    C:L  =C9*Assumptions!$C25   <- as written in C10  fmt #,##0
        values: C=159491.8572, D=162841.1862, E=166260.8511, F=169752.329, G=173317.1279, H=176956.7876, I=180672.8801, J=184467.0106, K=188340.8178, L=192295.975
[11] A="Number of women getting screened for syphilis - intervention" [note]
    C:L  =IF(C1<2020+Assumptions!$C$24, D11/(1+Assumptions!$C$27), C10)   <- as written in C11  fmt #,##0
        values: C=52503.42667, D=93430.53251, E=166260.8511, F=169752.329, G=173317.1279, H=176956.7876, I=180672.8801, J=184467.0106, K=188340.8178, L=192295.975
[12] A="Percent of ANC attendees who are screened for syphilis - intervention" [note]
    C:L  =C11/C4   <- as written in C12  fmt 0%
        values: C=0.2352341604, D=0.4099924156, E=0.7145806569, F=0.7145806569, G=0.7145806569, H=0.7145806569, I=0.7145806569, J=0.7145806569, K=0.7145806569, L=0.7145806569
[13] A="Additional women screened for syphilis"
    C:L  =C11-C6   <- as written in C13  fmt #,##0
        values: C=26612.63988, D=62438.36793, E=129964.4687, F=127942.6192, G=125778.5376, H=118704.0474, I=77011.36923, J=0, K=0, L=0
[15] A="Treatment"
[16] A="Treatment rate among women who test positive - counterfactual" [note]
    C:L  =Assumptions!$C$32+Assumptions!$C$33*(C1-2020)   <- as written in C16  fmt 0%
        values: C=0.4, D=0.4, E=0.4, F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.4
[17] A="Treatment rate among women who test positive - intervention" [note]
    C:L  =IF(C1<2021+Assumptions!$C$35,Assumptions!$C$32+Assumptions!$C$34*(C1-2020),B17)   <- as written in C17  fmt 0%
        values: C=0.43, D=0.46, E=0.49, F=0.52, G=0.55, H=0.55, I=0.55, J=0.55, K=0.55, L=0.55
[18] A="Total prevalence of active and latent maternal syphilis among women attending ANC"
    C:L  =Assumptions!$C$42   <- as written in C18  fmt 0.00%
        values: C=0.04160447761, D=0.04160447761, E=0.04160447761, F=0.04160447761, G=0.04160447761, H=0.04160447761, I=0.04160447761, J=0.04160447761, K=0.04160447761, L=0.04160447761
[19] A="Additional women treated for syphilis" [note]
    C:L  =(C11*C17-C6*C16)*C18   <- as written in C19  fmt #,##0
        values: C=508.4133212, D=1272.313982, E=2785.389159, F=2976.689171, G=3174.795426, H=3079.777159, I=2409.127234, J=1151.198042, K=1175.373201, L=1200.056038
[20] A="Additional women who are treated before the 3rd trimester and have active infections" [note]
    C:L  =C19*Assumptions!$C39*Assumptions!$C11   <- as written in C20  fmt #,##0
        values: C=254.5480462, D=637.0113152, E=1394.564892, F=1490.343351, G=1589.529502, H=1541.956566, I=1206.18128, J=576.3720191, K=588.4758315, L=600.8338239
[22] A="Impact on current pregnancy among women treated before the 3rd trimester with active infections" [note]
[23] A="Stillbirths and miscarriages averted due to treatment"
    C:L  =C$20*'Treatment effects'!$C30*'Treatment effects'!$C36   <- as written in C23  fmt #,##0
        values: C=56.38381718, D=141.1015722, E=308.9039303, F=330.119395, G=352.0896826, H=341.5520111, I=267.1759057, J=127.6696287, K=130.3506909, L=133.0880554
[24] A="Neonatal deaths averted due to treatment"
    C:L  =C$20*'Treatment effects'!$C31*'Treatment effects'!$C37   <- as written in C24  fmt #,##0
        values: C=26.4299143, D=66.14136199, E=144.7987173, F=154.7434664, G=165.0420387, H=160.1025052, I=125.2387058, J=59.84513845, K=61.10188636, L=62.38502597
[25] A="Congenital syphilis averted due to treatment"
    C:L  =C$20*'Treatment effects'!$C32*'Treatment effects'!$C38   <- as written in C25  fmt #,##0
        values: C=66.38385592, D=166.1268589, E=363.6900626, F=388.6682288, G=414.5350906, H=402.1284941, I=314.5612999, J=150.3126723, K=153.4692385, L=156.6920925
[26] A="Low birth weights averted due to treatment"
    C:L  =C$20*'Treatment effects'!$C33*'Treatment effects'!$C39   <- as written in C26  fmt #,##0
        values: C=20.80012768, D=52.05271415, E=113.9554133, F=121.78185, G=129.8867427, H=125.9993699, I=98.56184325, J=47.09763742, K=48.0866878, L=49.09650825
[28] A="Impact on future pregnancies among women treated before the 3rd trimester with active infections" [note]
[29] A="Effective average number of subsequent counterfactually impacted pregnancies among women treated in clinic where current infection is active"
    B:L  =Assumptions!$C$53   <- as written in B29  fmt #,###
        values: B=0.330462963, C=0.330462963, D=0.330462963, E=0.330462963, F=0.330462963, G=0.330462963, H=0.330462963, I=0.330462963, J=0.330462963, K=0.330462963, L=0.330462963
[30] A="Stillbirths and miscarriages averted due to treatment"
    C:L  =C23*C$29*(1-'Treatment effects'!$C$16)   <- as written in C30  fmt #,##0
        values: C=12.65201299, D=31.66190254, E=69.31521726, F=74.07577355, G=79.00570519, H=76.64114805, I=59.95183011, J=28.64789724, K=29.24950308, L=29.86374264
[31] A="Neonatal deaths averted due to treatment"
    C:L  =C24*C$29*(1-'Treatment effects'!$C$16)   <- as written in C31  fmt #,##0
        values: C=5.930631088, D=14.84151682, E=32.49150809, F=34.72301885, G=37.03392431, H=35.92553815, I=28.10242036, J=13.42870183, K=13.71070457, L=13.99862936
[32] A="Congenital syphilis averted due to treatment"
    C:L  =C25*C$29*(1-'Treatment effects'!$C$16)   <- as written in C32  fmt #,##0
        values: C=14.89593024, D=37.27734804, E=81.60872439, F=87.21359646, G=93.01788372, H=90.23395691, I=70.58467928, J=33.72878918, K=34.43709375, L=35.16027272
[33] A="Low birth weights averted due to treatment"
    C:L  =C26*C$29*(1-'Treatment effects'!$C$16)   <- as written in C33  fmt #,##0
        values: C=4.66735845, D=11.68015307, E=25.57055271, F=27.32673354, G=29.14539734, H=28.27310644, I=22.11637635, J=10.56827916, K=10.79021303, L=11.0168075
[35] A="Total impact by year with future pregnancies discounted" [note]
[36] A="Discount rate for benefits in first 10 years" [note]
    C:L  =Assumptions!$C$56   <- as written in C36  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[37] A="Stillbirths and miscarriages averted due to treatment"
    C:L  =C23+C30/(1+C$36)   <- as written in C37  fmt #,##0
        values: C=69.03583017, D=172.7634748, E=378.2191476, F=404.1951686, G=431.0953878, H=418.1931591, I=327.1277358, J=156.3175259, K=159.600194, L=162.9517981
[38] A="Neonatal deaths averted due to treatment"
    C:L  =C24+C31/(1+C$36)   <- as written in C38  fmt #,##0
        values: C=32.36054539, D=80.98287881, E=177.2902254, F=189.4664853, G=202.075963, H=196.0280433, I=153.3411261, J=73.27384028, K=74.81259093, L=76.38365534
[39] A="Congenital syphilis averted due to treatment"
    C:L  =C25+C32/(1+C$36)   <- as written in C39  fmt #,##0
        values: C=81.27978616, D=203.404207, E=445.298787, F=475.8818253, G=507.5529743, H=492.362451, I=385.1459792, J=184.0414615, K=187.9063322, L=191.8523652
[40] A="Low birth weights averted due to treatment"
    C:L  =C26+C33/(1+C$36)   <- as written in C40  fmt #,##0
        values: C=25.46748613, D=63.73286722, E=139.525966, F=149.1085835, G=159.03214, H=154.2724764, I=120.6782196, J=57.66591658, K=58.87690083, L=60.11331574
[42] A="Present value of impact for first ten years of benefits" [note]
[43] A="Discount factor" [note]
    C:L  =1/(1+C$36)^(C$1-2020)   <- as written in C43  fmt #,##0.00
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[44] A="Stillbirths and miscarriages averted due to treatment"
    C:L  =C37*C$43   <- as written in C44  fmt 0
        values: C=69.03583017, D=172.7634748, E=378.2191476, F=404.1951686, G=431.0953878, H=418.1931591, I=327.1277358, J=156.3175259, K=159.600194, L=162.9517981
[45] A="Neonatal deaths averted due to treatment"
    C:L  =C38*C$43   <- as written in C45  fmt 0
        values: C=32.36054539, D=80.98287881, E=177.2902254, F=189.4664853, G=202.075963, H=196.0280433, I=153.3411261, J=73.27384028, K=74.81259093, L=76.38365534
[46] A="Congenital syphilis averted due to treatment"
    C:L  =C39*C$43   <- as written in C46  fmt 0
        values: C=81.27978616, D=203.404207, E=445.298787, F=475.8818253, G=507.5529743, H=492.362451, I=385.1459792, J=184.0414615, K=187.9063322, L=191.8523652
[47] A="Low birth weights averted due to treatment"
    C:L  =C40*C$43   <- as written in C47  fmt 0
        values: C=25.46748613, D=63.73286722, E=139.525966, F=149.1085835, G=159.03214, H=154.2724764, I=120.6782196, J=57.66591658, K=58.87690083, L=60.11331574
```
