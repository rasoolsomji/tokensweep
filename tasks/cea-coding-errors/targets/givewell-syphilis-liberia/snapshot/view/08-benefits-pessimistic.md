# Benefits - pessimistic

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Trend"
    C  entered values: C=2020
    D:L  =C1+1   <- as written in D1
        values: D=2021, E=2022, F=2023, G=2024, H=2025, I=2026, J=2027, K=2028, L=2029
[2] A="Screening"
[3] A="Counterfactual"
[4] A="Number of pregnant women attending at least 1 ANC visit" [note]
    C:L  =Assumptions!$B$6*Assumptions!$B$10*(1+Assumptions!$B$7)^(C1-2019)   <- as written in C4  fmt #,###
        values: C=218605.7178, D=223196.4379, E=227883.5631, F=232669.1179, G=237555.1694, H=242543.8279, I=247637.2483, J=252837.6306, K=258147.2208, L=263568.3124
[5] A="Percent of ANC attendants who are screened for syphilis - counterfactual" [note]
    C:L  =IF(C1<2020+Assumptions!$B29, Assumptions!$B19+Assumptions!$B20*(C1-2020), indirect(address(11,column()-Assumptions!$B29)))   <- as written in C5  fmt 0.0%
        values: C=0.076, D=0.096, E=0.116, F=0.2352341604, G=0.4099924156, H=0.7145806569, I=0.7145806569, J=0.7145806569, K=0.7145806569, L=0.7145806569
[6] A="Number of pregnant women getting screened for syphilis - counterfactual"
    C:L  =C4*C5   <- as written in C6  fmt #,##0
        values: C=16614.03455, D=21426.85804, E=26434.49332, F=54731.7246, G=97395.81774, H=173317.1279, I=176956.7876, J=180672.8801, K=184467.0106, L=188340.8178
[8] A="Intervention"
[9] A="Number of pregnant women getting screened for HIV" [note]
    C  =Assumptions!$B15*(1+Assumptions!$B$16)^(C1-2019)   <- as written in C9  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=164433.071
    D:L  =C9*(1+Assumptions!$B$16)   <- as written in D9  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=167886.1655, E=171411.775, F=175011.4222, G=178686.6621, H=182439.082, I=186270.3027, J=190181.9791, K=194175.8007, L=198253.4925
[10] A="Number of women getting screened for syphilis - intervention" [note]
    C:L  =IF(C1<2019+Assumptions!$B$24, D10/(1+Assumptions!$B$27), C9*Assumptions!$B25)   <- as written in C10  fmt #,##0
        values: C=51423.53249, D=91508.84673, E=162841.1862, F=166260.8511, G=169752.329, H=173317.1279, I=176956.7876, J=180672.8801, K=184467.0106, L=188340.8178
[11] A="Percent of ANC attendants who are screened for syphilis - intervention" [note]
    C:L  =C10/C4   <- as written in C11  fmt 0%
        values: C=0.2352341604, D=0.4099924156, E=0.7145806569, F=0.7145806569, G=0.7145806569, H=0.7145806569, I=0.7145806569, J=0.7145806569, K=0.7145806569, L=0.7145806569
[12] A="Additional women screened for syphilis"
    C:L  =C10-C6   <- as written in C12  fmt #,##0
        values: C=34809.49794, D=70081.98869, E=136406.6929, F=111529.1265, G=72356.51126, H=0, I=0, J=0, K=0, L=0
[14] A="Treatment"
[15] A="Treatment rate among women who test positive - counterfactual" [note]
    C:L  =Assumptions!$B$32 + Assumptions!$B$33*(C1-2020)   <- as written in C15  fmt 0%
        values: C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3
[16] A="Treatment rate among women who test positive - intervention" [note]
    C  =IF(C1<2020+Assumptions!$B$35, Assumptions!$B$32 + Assumptions!$B$34*(C1-2020), A16)   <- as written in C16  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3
    D:L  =IF(D1<2020+Assumptions!$B$35, Assumptions!$B$32 + Assumptions!$B$34*(D1-2020), C16)   <- as written in D16  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3
[17] A="Additional women treated for syphilis" [note]
    C:L  =(C10*C16-C6*C15)*Assumptions!$B42   <- as written in C17  fmt #,##0
        values: C=434.4692933, D=874.7173589, E=1702.53876, F=1392.033314, G=903.1064558, H=0, I=0, J=0, K=0, L=0
[18] A="Additional women who are treated before the 3rd trimester and had active infections" [note]
    C:L  =C17*Assumptions!$B39*Assumptions!$B11   <- as written in C18  fmt #,##0
        values: C=217.5263809, D=437.9460283, E=852.4125884, F=696.9513695, G=452.1596392, H=0, I=0, J=0, K=0, L=0
[20] A="Impact - current pregnancy" [note]
[21] A="Stillbirths averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C30*'Treatment effects'!$C36   <- as written in C21  fmt #,##0
        values: C=48.18331106, D=97.00749684, E=188.8141601, F=154.3786298, G=100.1558912, H=0, I=0, J=0, K=0, L=0
[22] A="Neonatal deaths averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C31*'Treatment effects'!$C37   <- as written in C22  fmt #,##0
        values: C=22.58592706, D=45.47226414, E=88.50663753, F=72.36498272, G=46.94807402, H=0, I=0, J=0, K=0, L=0
[23] A="Congenital syphilis averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C32*'Treatment effects'!$C38   <- as written in C23  fmt #,##0
        values: C=56.72893641, D=114.2124109, E=222.3015862, F=181.7586895, G=117.9191936, H=0, I=0, J=0, K=0, L=0
[24] A="Low birth weights averted due to treatment"
    C:L  =C$18*'Treatment effects'!$C33*'Treatment effects'!$C39   <- as written in C24  fmt #,##0
        values: C=17.77494097, D=35.78630219, E=69.65400417, F=56.95065307, G=36.94775256, H=0, I=0, J=0, K=0, L=0
[26] A="Impact - future pregancies" [note]
[27] A="Stillbirths averted due to treatment"
    C:L  =C21*Assumptions!$B$53*(1-'Treatment effects'!$C$16)   <- as written in C27  fmt #,##0
        values: C=10.8118944, D=21.76759523, E=42.36817095, F=34.64115285, G=22.47406614, H=0, I=0, J=0, K=0, L=0
[28] A="Neonatal deaths averted due to treatment"
    C:L  =C22*Assumptions!$B$53*(1-'Treatment effects'!$C$16)   <- as written in C28  fmt #,##0
        values: C=5.068075501, D=10.20356026, E=19.86008013, F=16.2380404, G=10.5347185, H=0, I=0, J=0, K=0, L=0
[29] A="Congenital syphilis averted due to treatment"
    C:L  =C23*Assumptions!$B$53*(1-'Treatment effects'!$C$16)   <- as written in C29  fmt #,##0
        values: C=12.72945459, D=25.62822061, E=49.88244317, F=40.78498787, G=26.45998876, H=0, I=0, J=0, K=0, L=0
[30] A="Low birth weights averted due to treatment"
    C:L  =C24*Assumptions!$B$53*(1-'Treatment effects'!$C$16)   <- as written in C30  fmt #,##0
        values: C=3.988534215, D=8.030118972, E=15.6297216, F=12.77920578, G=8.290737815, H=0, I=0, J=0, K=0, L=0
[32] A="Total impact" [note]
[33] A="Stillbirths averted"
    C:L  =C21 + C27/(1+Assumptions!$C$56)   <- as written in C33  fmt #,##0
        values: C=58.99520546, D=118.7750921, E=231.182331, F=189.0197827, G=122.6299574, H=0, I=0, J=0, K=0, L=0
[34] A="Neonatal deaths averted"
    C:L  =C22 + C28/(1+Assumptions!$C$56)   <- as written in C34  fmt #,##0
        values: C=27.65400256, D=55.67582441, E=108.3667177, F=88.60302312, G=57.48279252, H=0, I=0, J=0, K=0, L=0
[35] A="Congenital syphilis averted"
    C:L  =C23 + C29/(1+Assumptions!$C$56)   <- as written in C35  fmt #,##0
        values: C=69.458391, D=139.8406315, E=272.1840294, F=222.5436774, G=144.3791824, H=0, I=0, J=0, K=0, L=0
[36] A="Low birth weights averted"
    C:L  =C24 + C30/(1+Assumptions!$C$56)   <- as written in C36  fmt #,##0
        values: C=21.76347519, D=43.81642116, E=85.28372577, F=69.72985885, G=45.23849038, H=0, I=0, J=0, K=0, L=0
[38] A="Present value of impact for first ten years of benefits" [note]
[39] A="Discount factor" [note]
    C:L  =1/(1+Assumptions!$C$56)^(C$1-2020)   <- as written in C39  fmt #,##0.00
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[40] A="Stillbirths averted"
    C  =C33*C$39   <- as written in C40  (pattern 1 of 2 in this row)  fmt 0
        values: C=58.99520546
    D:L  =D33*D39   <- as written in D40  (pattern 2 of 2 in this row)  fmt 0
        values: D=118.7750921, E=231.182331, F=189.0197827, G=122.6299574, H=0, I=0, J=0, K=0, L=0
[41] A="Neonatal deaths averted"
    C:L  =C34*C$39   <- as written in C41  fmt 0
        values: C=27.65400256, D=55.67582441, E=108.3667177, F=88.60302312, G=57.48279252, H=0, I=0, J=0, K=0, L=0
[42] A="Congenital syphilis averted"
    C:L  =C35*C$39   <- as written in C42  fmt 0
        values: C=69.458391, D=139.8406315, E=272.1840294, F=222.5436774, G=144.3791824, H=0, I=0, J=0, K=0, L=0
[43] A="Low birth weights averted"
    C:L  =C36*C$39   <- as written in C43  fmt 0
        values: C=21.76347519, D=43.81642116, E=85.28372577, F=69.72985885, G=45.23849038, H=0, I=0, J=0, K=0, L=0
```
