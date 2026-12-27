# GHO_LifeTables

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:"
    B  =hyperlink("http://apps.who.int/gho/data/view.main.60850?lang=en","Global Health Observatory, October 2018")   <- as written in B1
        values: B=Global Health Observatory, October 2018
[2] A="PUBLISH STATES (string)" | B="Year (string)" | C="WHO region (string)" | D="Country (string)" | E="Age Group (string)" | F="Sex (string)" | G="nMx - age-specific death rate between ages x and x+n (string)" | H="nMx - age-specific death rate between ages x and x+n (numeric)" | I="nMx - age-specific death rate between ages x and x+n (comment)" | J="nqx - probability of dying between ages x and x+n (string)" | K="nqx - probability of dying between ages x and x+n (numeric)" | L="nqx - probability of dying between ages x and x+n (comment)" | M="lx - number of people left alive at age x (string)" | N="lx - number of people left alive at age x (numeric)" | O="lx - number of people left alive at age x (comment)" | P="ndx - number of people dying between ages x and x+n (string)" | Q="ndx - number of people dying between ages x and x+n (numeric)" | R="ndx - number of people dying between ages x and x+n (comment)" | S="nLx - person-years lived between ages x and x+n (string)" | T="nLx - person-years lived between ages x and x+n (numeric)" | U="nLx - person-years lived between ages x and x+n (comment)" | V="Tx - person-years lived above age x (string)" | W="Tx - person-years lived above age x (numeric)" | X="Tx - person-years lived above age x (comment)" | Y="ex - expectation of life at age x (string)" | Z="ex - expectation of life at age x (numeric)" | AA="ex - expectation of life at age x (comment)"
[3] A="Published" | C="Africa" | D="Kenya" | E="<1 year" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.041, H=0.04109, J=0.04, K=0.03971, M=100000, N=100000, P=3970.681, Q=3970.681, S=96639.06, T=96639.06, V=6442656, W=6442656, Y=64.4, Z=64.42656
    I,L,O,R,U,X  EMPTY (no value, no formula)
[4] A="Published" | C="Africa" | D="Kenya" | E="<1 year" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.034, H=0.03417, J=0.033, K=0.0332, M=100000, N=100000, P=3319.581, Q=3319.581, S=97158.7, T=97158.7, V=6893168, W=6893168, Y=68.9, Z=68.93168
    I,L,O,R,U,X  EMPTY (no value, no formula)
[5] A="Published" | C="Africa" | D="Kenya" | E="5-9 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.002, H=0.00172, J=0.009, K=0.00854, M=94615.5, N=94615.5, P=808.131, Q=808.131, S=470873.8, T=470873.8, V=5965357, W=5965357, Y=63, Z=63.04841
    I,L,O,R,U,X  EMPTY (no value, no formula)
[6] A="Published" | C="Africa" | D="Kenya" | E="5-9 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.001, H=0.00104, J=0.005, K=0.00519, M=95363.11, N=95363.11, P=494.691, Q=494.6912, S=475471.2, T=475471.2, V=6412599, W=6412599, Y=67.2, Z=67.24402
    I,L,O,R,U,X  EMPTY (no value, no formula)
[7] A="Published" | C="Africa" | D="Kenya" | E="10-14 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.001, H=0.00128, J=0.006, K=0.00637, M=93807.37, N=93807.37, P=597.287, Q=597.2872, S=467598, T=467598, V=5494483, W=5494483, Y=58.6, Z=58.57198
    I,L,O,R,U,X  EMPTY (no value, no formula)
[8] A="Published" | C="Africa" | D="Kenya" | E="10-14 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.001, H=0.00096, J=0.005, K=0.00481, M=94868.42, N=94868.42, P=456.355, Q=456.3551, S=473231.2, T=473231.2, V=5937128, W=5937128, Y=62.6, Z=62.58276
    I,L,O,R,U,X  EMPTY (no value, no formula)
[9] A="Published" | C="Africa" | D="Kenya" | E="15-19 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.002, H=0.00235, J=0.012, K=0.01171, M=93210.08, N=93210.08, P=1091.327, Q=1091.327, S=463536.7, T=463536.7, V=5026885, W=5026885, Y=53.9, Z=53.9307
    I,L,O,R,U,X  EMPTY (no value, no formula)
[10] A="Published" | C="Africa" | D="Kenya" | E="15-19 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.001, H=0.00142, J=0.007, K=0.00707, M=94412.07, N=94412.07, P=667.146, Q=667.1459, S=470492.1, T=470492.1, V=5463897, W=5463897, Y=57.9, Z=57.87286
    I,L,O,R,U,X  EMPTY (no value, no formula)
[11] A="Published" | C="Africa" | D="Kenya" | E="20-24 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.003, H=0.00332, J=0.016, K=0.01648, M=92118.75, N=92118.75, P=1518.123, Q=1518.123, S=456904.5, T=456904.5, V=4563349, W=4563349, Y=49.5, Z=49.53767
    I,L,O,R,U,X  EMPTY (no value, no formula)
[12] A="Published" | C="Africa" | D="Kenya" | E="20-24 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.002, H=0.00207, J=0.01, K=0.01031, M=93744.92, N=93744.92, P=966.172, Q=966.1722, S=466424.6, T=466424.6, V=4993405, W=4993405, Y=53.3, Z=53.26587
    I,L,O,R,U,X  EMPTY (no value, no formula)
[13] A="Published" | C="Africa" | D="Kenya" | E="25-29 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.004, H=0.00366, J=0.018, K=0.01815, M=90600.63, N=90600.63, P=1644.344, Q=1644.344, S=448995.6, T=448995.6, V=4106444, W=4106444, Y=45.3, Z=45.32467
    I,L,O,R,U,X  EMPTY (no value, no formula)
[14] A="Published" | C="Africa" | D="Kenya" | E="25-29 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.003, H=0.00257, J=0.013, K=0.01275, M=92778.75, N=92778.75, P=1182.627, Q=1182.627, S=461026, T=461026, V=4526980, W=4526980, Y=48.8, Z=48.79329
    I,L,O,R,U,X  EMPTY (no value, no formula)
[15] A="Published" | C="Africa" | D="Kenya" | E="30-34 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.004, H=0.00429, J=0.021, K=0.02123, M=88956.28, N=88956.28, P=1888.838, Q=1888.838, S=440211.3, T=440211.3, V=3657448, W=3657448, Y=41.1, Z=41.11512
    I,L,O,R,U,X  EMPTY (no value, no formula)
[16] A="Published" | C="Africa" | D="Kenya" | E="30-34 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.003, H=0.00301, J=0.015, K=0.01495, M=91596.13, N=91596.13, P=1369.761, Q=1369.761, S=454638.8, T=454638.8, V=4065954, W=4065954, Y=44.4, Z=44.39002
    I,L,O,R,U,X  EMPTY (no value, no formula)
[17] A="Published" | C="Africa" | D="Kenya" | E="35-39 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.006, H=0.00563, J=0.028, K=0.02776, M=87067.45, N=87067.45, P=2416.619, Q=2416.619, S=429551.4, T=429551.4, V=3217237, W=3217237, Y=37, Z=36.95109
    I,L,O,R,U,X  EMPTY (no value, no formula)
[18] A="Published" | C="Africa" | D="Kenya" | E="35-39 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.004, H=0.00408, J=0.02, K=0.02018, M=90226.37, N=90226.37, P=1820.881, Q=1820.881, S=446769.8, T=446769.8, V=3611315, W=3611315, Y=40, Z=40.02505
    I,L,O,R,U,X  EMPTY (no value, no formula)
[19] A="Published" | C="Africa" | D="Kenya" | E="40-44 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.007, H=0.00697, J=0.034, K=0.03425, M=84650.83, N=84650.83, P=2899.087, Q=2899.087, S=416196.6, T=416196.6, V=2787686, W=2787686, Y=32.9, Z=32.93158
    I,L,O,R,U,X  EMPTY (no value, no formula)
[20] A="Published" | C="Africa" | D="Kenya" | E="40-44 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.005, H=0.00512, J=0.025, K=0.0253, M=88405.48, N=88405.48, P=2236.596, Q=2236.596, S=436624.7, T=436624.7, V=3164546, W=3164546, Y=35.8, Z=35.79581
    I,L,O,R,U,X  EMPTY (no value, no formula)
[21] A="Published" | C="Africa" | D="Kenya" | E="45-49 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.008, H=0.00835, J=0.041, K=0.04093, M=81751.74, N=81751.74, P=3345.892, Q=3345.892, S=400707.3, T=400707.3, V=2371489, W=2371489, Y=29, Z=29.00842
    I,L,O,R,U,X  EMPTY (no value, no formula)
[22] A="Published" | C="Africa" | D="Kenya" | E="45-49 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.006, H=0.00573, J=0.028, K=0.02828, M=86168.89, N=86168.89, P=2436.728, Q=2436.728, S=424947.3, T=424947.3, V=2727921, W=2727921, Y=31.7, Z=31.65784
    I,L,O,R,U,X  EMPTY (no value, no formula)
[23] A="Published" | C="Africa" | D="Kenya" | E="50-54 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.011, H=0.01102, J=0.054, K=0.05368, M=78405.85, N=78405.85, P=4208.654, Q=4208.654, S=381751.4, T=381751.4, V=1970782, W=1970782, Y=25.1, Z=25.13565
    I,L,O,R,U,X  EMPTY (no value, no formula)
[24] A="Published" | C="Africa" | D="Kenya" | E="50-54 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.007, H=0.0074, J=0.036, K=0.03636, M=83732.16, N=83732.16, P=3044.187, Q=3044.187, S=411313.4, T=411313.4, V=2302974, W=2302974, Y=27.5, Z=27.50405
    I,L,O,R,U,X  EMPTY (no value, no formula)
[25] A="Published" | C="Africa" | D="Kenya" | E="55-59 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.013, H=0.01339, J=0.065, K=0.06485, M=74197.2, N=74197.2, P=4811.632, Q=4811.632, S=359361, T=359361, V=1589030, W=1589030, Y=21.4, Z=21.41631
    I,L,O,R,U,X  EMPTY (no value, no formula)
[26] A="Published" | C="Africa" | D="Kenya" | E="55-59 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.009, H=0.00921, J=0.045, K=0.04505, M=80687.98, N=80687.98, P=3634.96, Q=3634.96, S=394759.8, T=394759.8, V=1891660, W=1891660, Y=23.4, Z=23.44414
    I,L,O,R,U,X  EMPTY (no value, no formula)
[27] A="Published" | C="Africa" | D="Kenya" | E="60-64 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.02, H=0.0196, J=0.094, K=0.09363, M=69385.56, N=69385.56, P=6496.64, Q=6496.64, S=331505.4, T=331505.4, V=1229669, W=1229669, Y=17.7, Z=17.72226
    I,L,O,R,U,X  EMPTY (no value, no formula)
[28] A="Published" | C="Africa" | D="Kenya" | E="60-64 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.014, H=0.01395, J=0.068, K=0.06753, M=77053.02, N=77053.02, P=5203.553, Q=5203.553, S=373101.7, T=373101.7, V=1496901, W=1496901, Y=19.4, Z=19.42689
    I,L,O,R,U,X  EMPTY (no value, no formula)
[29] A="Published" | C="Africa" | D="Kenya" | E="65-69 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.03, H=0.02981, J=0.139, K=0.13915, M=62888.92, N=62888.92, P=8750.74, Q=8750.74, S=293593, T=293593, V=898163.8, W=898163.8, Y=14.3, Z=14.28175
    I,L,O,R,U,X  EMPTY (no value, no formula)
[30] A="Published" | C="Africa" | D="Kenya" | E="65-69 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.023, H=0.02267, J=0.108, K=0.10763, M=71849.46, N=71849.46, P=7733.066, Q=7733.066, S=341176.8, T=341176.8, V=1123799, W=1123799, Y=15.6, Z=15.64102
    I,L,O,R,U,X  EMPTY (no value, no formula)
[31] A="Published" | C="Africa" | D="Kenya" | E="70-74 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.047, H=0.04661, J=0.21, K=0.2096, M=54138.18, N=54138.18, P=11347.27, Q=11347.27, S=243470.2, T=243470.2, V=604570.7, W=604570.7, Y=11.2, Z=11.16718
    I,L,O,R,U,X  EMPTY (no value, no formula)
[32] A="Published" | C="Africa" | D="Kenya" | E="70-74 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.038, H=0.0379, J=0.174, K=0.17394, M=64116.39, N=64116.39, P=11152.43, Q=11152.43, S=294241.2, T=294241.2, V=782622, W=782622, Y=12.2, Z=12.20627
    I,L,O,R,U,X  EMPTY (no value, no formula)
[33] A="Published" | C="Africa" | D="Kenya" | E="75-79 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.075, H=0.07538, J=0.318, K=0.31797, M=42790.91, N=42790.91, P=13606.25, Q=13606.25, S=180504.8, T=180504.8, V=361100.5, W=361100.5, Y=8.4, Z=8.43872
    I,L,O,R,U,X  EMPTY (no value, no formula)
[34] A="Published" | C="Africa" | D="Kenya" | E="75-79 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.064, H=0.06359, J=0.276, K=0.27559, M=52963.97, N=52963.97, P=14596.53, Q=14596.53, S=229540.8, T=229540.8, V=488380.9, W=488380.9, Y=9.2, Z=9.221
    I,L,O,R,U,X  EMPTY (no value, no formula)
[35] A="Published" | C="Africa" | D="Kenya" | E="80-84 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.122, H=0.12162, J=0.464, K=0.46416, M=29184.66, N=29184.66, P=13546.23, Q=13546.23, S=111379, T=111379, V=180595.7, W=180595.7, Y=6.2, Z=6.18804
    I,L,O,R,U,X  EMPTY (no value, no formula)
[36] A="Published" | C="Africa" | D="Kenya" | E="80-84 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.108, H=0.1076, J=0.423, K=0.42324, M=38367.43, N=38367.43, P=16238.5, Q=16238.5, S=150919.5, T=150919.5, V=258840.1, W=258840.1, Y=6.7, Z=6.74635
    I,L,O,R,U,X  EMPTY (no value, no formula)
[37] A="Published" | C="Africa" | D="Kenya" | E="1-4 years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.004, H=0.00371, J=0.015, K=0.01472, M=96029.32, N=96029.32, P=1413.819, Q=1413.819, S=380660.3, T=380660.3, V=6346017, W=6346017, Y=66.1, Z=66.08416
    I,L,O,R,U,X  EMPTY (no value, no formula)
[38] A="Published" | C="Africa" | D="Kenya" | E="1-4 years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.003, H=0.00344, J=0.014, K=0.01363, M=96680.42, N=96680.42, P=1317.309, Q=1317.309, S=383410.8, T=383410.8, V=6796010, W=6796010, Y=70.3, Z=70.29354
    I,L,O,R,U,X  EMPTY (no value, no formula)
[39] A="Published" | C="Africa" | D="Kenya" | E="85+ years" | F="Male"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.226, H=0.22593, J=1, K=1, M=15638.43, N=15638.43, P=15638.43, Q=15638.43, S=69216.72, T=69216.72, V=69216.72, W=69216.72, Y=4.4, Z=4.42606
    I,L,O,R,U,X  EMPTY (no value, no formula)
[40] A="Published" | C="Africa" | D="Kenya" | E="85+ years" | F="Female"
    B,G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  entered values: B=2016, G=0.205, H=0.20505, J=1, K=1, M=22128.94, N=22128.94, P=22128.94, Q=22128.94, S=107920.5, T=107920.5, V=107920.5, W=107920.5, Y=4.9, Z=4.8769
    I,L,O,R,U,X  EMPTY (no value, no formula)
[43]
    C:E  entered values: C=2016, D=2016, E=2016
[44] A="Indicator" | B="Age Group" | C="Male" | D="Female" | E="Average"
[45] A="nMx - age-specific death rate between ages x and x+n" | B="&lt;1 year"
    C:D  entered values: C=0.041, D=0.034
    E  entered values: E=0.0375  fmt 0.00%
[46] A="nMx - age-specific death rate between ages x and x+n" | B="1-4 years"
    C:D  entered values: C=0.004, D=0.003
    E  entered values: E=0.0035  fmt 0.00%
[47] A="nMx - age-specific death rate between ages x and x+n" | B="5-9 years"
    C:D  entered values: C=0.002, D=0.001
    E  entered values: E=0.0015  fmt 0.00%
[48] A="nMx - age-specific death rate between ages x and x+n" | B="10-14 years"
    C:D  entered values: C=0.001, D=0.001
    E  entered values: E=0.001  fmt 0.00%
[49] A="nMx - age-specific death rate between ages x and x+n" | B="15-19 years"
    C:D  entered values: C=0.002, D=0.001
    E  entered values: E=0.0015  fmt 0.00%
[50] A="nMx - age-specific death rate between ages x and x+n" | B="20-24 years"
    C:D  entered values: C=0.003, D=0.002
    E  entered values: E=0.0025  fmt 0.00%
[51] A="nMx - age-specific death rate between ages x and x+n" | B="25-29 years"
    C:D  entered values: C=0.004, D=0.003
    E  entered values: E=0.0035  fmt 0.00%
[52] A="nMx - age-specific death rate between ages x and x+n" | B="30-34 years"
    C:D  entered values: C=0.004, D=0.003
    E  entered values: E=0.0035  fmt 0.00%
[53] A="nMx - age-specific death rate between ages x and x+n" | B="35-39 years"
    C:D  entered values: C=0.006, D=0.004
    E  entered values: E=0.005  fmt 0.00%
[54] A="nMx - age-specific death rate between ages x and x+n" | B="40-44 years"
    C:D  entered values: C=0.007, D=0.005
    E  entered values: E=0.006  fmt 0.00%
[55] A="nMx - age-specific death rate between ages x and x+n" | B="45-49 years"
    C:D  entered values: C=0.008, D=0.006
    E  entered values: E=0.007  fmt 0.00%
[56] A="nMx - age-specific death rate between ages x and x+n" | B="50-54 years"
    C:D  entered values: C=0.011, D=0.007
    E  entered values: E=0.009  fmt 0.00%
[57] A="nMx - age-specific death rate between ages x and x+n" | B="55-59 years"
    C:D  entered values: C=0.013, D=0.009
    E  entered values: E=0.011  fmt 0.00%
[58] A="nMx - age-specific death rate between ages x and x+n" | B="60-64 years"
    C:D  entered values: C=0.02, D=0.014
    E  entered values: E=0.017  fmt 0.00%
[59] A="nMx - age-specific death rate between ages x and x+n" | B="65-69 years"
    C:D  entered values: C=0.03, D=0.023
    E  entered values: E=0.0265  fmt 0.00%
[60] A="nMx - age-specific death rate between ages x and x+n" | B="70-74 years"
    C:D  entered values: C=0.047, D=0.038
    E  entered values: E=0.0425  fmt 0.00%
[61] A="nMx - age-specific death rate between ages x and x+n" | B="75-79 years"
    C:D  entered values: C=0.075, D=0.064
    E  entered values: E=0.0695  fmt 0.00%
[62] A="nMx - age-specific death rate between ages x and x+n" | B="80-84 years"
    C:D  entered values: C=0.122, D=0.108
    E  entered values: E=0.115  fmt 0.00%
[63] A="nMx - age-specific death rate between ages x and x+n" | B="85+ years"
    C:D  entered values: C=0.226, D=0.205
    E  entered values: E=0.2155  fmt 0.00%
[66] A="Indicator" | B="Age Group" | C="Male" | D="Female"
[67] A="lx - number of people left alive at age x" | B="&lt;1 year"
    C:D  entered values: C=100000, D=100000
[68] A="lx - number of people left alive at age x" | B="1-4 years"
    C:D  entered values: C=96029.32, D=96680.42
[69] A="lx - number of people left alive at age x" | B="5-9 years"
    C:D  entered values: C=94615.5, D=95363.11
[70] A="lx - number of people left alive at age x" | B="10-14 years"
    C:D  entered values: C=93807.37, D=94868.42
[71] A="lx - number of people left alive at age x" | B="15-19 years"
    C:D  entered values: C=93210.08, D=94412.07
[72] A="lx - number of people left alive at age x" | B="20-24 years"
    C:D  entered values: C=92118.75, D=93744.92
[73] A="lx - number of people left alive at age x" | B="25-29 years"
    C:D  entered values: C=90600.63, D=92778.75
[74] A="lx - number of people left alive at age x" | B="30-34 years"
    C:D  entered values: C=88956.28, D=91596.13
[75] A="lx - number of people left alive at age x" | B="35-39 years"
    C:D  entered values: C=87067.45, D=90226.37
[76] A="lx - number of people left alive at age x" | B="40-44 years"
    C:D  entered values: C=84650.83, D=88405.48
[77] A="lx - number of people left alive at age x" | B="45-49 years"
    C:D  entered values: C=81751.74, D=86168.89
[78] A="lx - number of people left alive at age x" | B="50-54 years"
    C:D  entered values: C=78405.85, D=83732.16
[79] A="lx - number of people left alive at age x" | B="55-59 years"
    C:D  entered values: C=74197.2, D=80687.98
[80] A="lx - number of people left alive at age x" | B="60-64 years"
    C:D  entered values: C=69385.56, D=77053.02
[81] A="lx - number of people left alive at age x" | B="65-69 years"
    C:D  entered values: C=62888.92, D=71849.46
[82] A="lx - number of people left alive at age x" | B="70-74 years"
    C:D  entered values: C=54138.18, D=64116.39
[83] A="lx - number of people left alive at age x" | B="75-79 years"
    C:D  entered values: C=42790.91, D=52963.97
[84] A="lx - number of people left alive at age x" | B="80-84 years"
    C:D  entered values: C=29184.66, D=38367.43
[85] A="lx - number of people left alive at age x" | B="85+ years"
    C:D  entered values: C=15638.43, D=22128.94
[86] A="70-74 years"
[87] A="75-79 years"
[88] A="80-84 years"
[89] A="85+ years"
```
