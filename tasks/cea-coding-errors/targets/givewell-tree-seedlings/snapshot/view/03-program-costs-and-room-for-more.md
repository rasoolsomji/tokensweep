# Program costs and room for more

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary for value of information - using "blue sky" costs at scale" [note] | F="Cost per adopter" [note] | I="Base Case: Cost Per Adopter" [note] | O="Blue Sky: Cost per Adopter" [note] | U="Blue Sky: Cost per Adopter (at scale) - used for value of information (VOI)" [note]
[2] B="Current best guess cost-effectiveness (at scale costs)" | C="Annual room for more funding ($M, Blue Sky)" | F="Base case 3 year average" | G="Blue Sky 3 year average" | M="Average (weighted)" [note] | S="Average (weighted)" [note] | Y="Average (weighted)" [note]
    J:L,P:R,V:X  entered values: J=2022, K=2023, L=2024, P=2022, Q=2023, R=2024, V=2025, W=2026, X=2027
    N:O,T:U  EMPTY (no value, no formula)
[3] A="Kenya" | E="Kenya" | I="Kenya" | O="Kenya" | U="Kenya"
    B  ='Cost-effectiveness analysis at '!B132   <- as written in B3  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=9.089286182
    C  =average(P16:U16)*-0.001   <- as written in C3  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=5.690100107
    F  =-M3   <- as written in F3  (pattern 3 of 4 in this row)  fmt 0.0
        values: F=4.587709961
    G  =-S3   <- as written in G3  (pattern 4 of 4 in this row)  fmt 0.0
        values: G=4.55971054
    J:M,P:S  entered values: J=-4.825402045, K=-4.616188341, L=-4.465922264, M=-4.587709961, P=-4.825402045, Q=-4.648026906, R=-4.385922264, S=-4.55971054  fmt 0.0
    V:Y  entered values: V=-4.233170196, W=-4.183170196, X=-3.972077178, Y=-4.12454624  fmt 0.00
    D,H,N,T  EMPTY (no value, no formula)
[4] A="Burundi" | E="Rwanda" | I="Rwanda" | O="Rwanda" | U="Rwanda"
    B  ='Cost-effectiveness analysis at '!C132   <- as written in B4  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=10.26022997
    C  =average(P18:U18)*-0.001   <- as written in C4  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=2.184760727
    F  =-M4   <- as written in F4  (pattern 3 of 4 in this row)  fmt 0.0
        values: F=1.826458597
    G  =-S4   <- as written in G4  (pattern 4 of 4 in this row)  fmt 0.0
        values: G=1.810678961
    J:M,P:S  entered values: J=-1.822637034, K=-1.82605657, L=-1.830682187, M=-1.826458597, P=-1.814746398, Q=-1.816575285, R=-1.801412035, S=-1.810678961  fmt 0.0
    V:Y  entered values: V=-1.775588114, W=-1.775588114, X=-1.775588114, Y=-1.775588114  fmt 0.00
    D,H,N,T  EMPTY (no value, no formula)
[5] A="Rwanda" | E="Burundi" | I="Burundi" | O="Burundi" | U="Burundi"
    B  ='Cost-effectiveness analysis at '!D132   <- as written in B5  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=10.31661784
    C  =average(P17:U17)*-0.001   <- as written in C5  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=2.833216317
    F  =-M5   <- as written in F5  (pattern 3 of 4 in this row)  fmt 0.0
        values: F=9.084448057
    G  =-S5   <- as written in G5  (pattern 4 of 4 in this row)  fmt 0.0
        values: G=7.845105972
    J:M,P:S  entered values: J=-9.510309089, K=-8.978032794, L=-8.710406693, M=-9.084448057, P=-9.510309089, Q=-7.806799223, R=-7.01657569, S=-7.845105972  fmt 0.0
    V:Y  entered values: V=-6.85, W=-6.6, X=-6.37, Y=-6.572380952  fmt 0.00
    D,H,N,T  EMPTY (no value, no formula)
[6] A="Other countries of unknown CE" | E="Tanzania" | I="Tanzania" | O="Tanzania" | U="Tanzania"
    B  entered values: B=2
    C  =sum(average(P20:U20),average(P22:U22),average(P24:U24))*-0.001   <- as written in C6  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=6.229126181
    F  =-M6   <- as written in F6  (pattern 2 of 3 in this row)  fmt 0.0
        values: F=20.2313243
    G  =-S6   <- as written in G6  (pattern 3 of 3 in this row)  fmt 0.0
        values: G=18.556977
    J:M,P:S  entered values: J=-23.91168057, K=-18.82738984, L=-18.73428126, M=-20.2313243, P=-22.91168057, Q=-18.01339279, R=-16.87140437, S=-18.556977  fmt 0.0
    V:Y  entered values: V=-16.38715513, W=-15.73715513, X=-14.98715513, Y=-15.59401787  fmt 0.00
    D,H,N,T  EMPTY (no value, no formula)
[7] A="Total" | E="Uganda" | I="Uganda" | O="Uganda" | U="Uganda"
    C  =SUM(C3:C6)   <- as written in C7  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=16.93720333
    F  =-M7   <- as written in F7  (pattern 2 of 3 in this row)  fmt 0.0
        values: F=30.1222795
    G  =-S7   <- as written in G7  (pattern 3 of 3 in this row)  fmt 0.0
        values: G=24.1027149
    J:M,P:S  entered values: J=-56.77614379, K=-31.36111111, L=-20.31666667, M=-30.1222795, P=-56.77614379, Q=-28.55555556, R=-18.98888889, S=-24.1027149  fmt 0.0
    V:Y  entered values: V=-14.5, W=-12.05, X=-10.5, Y=-11.80375  fmt 0.00
    D,H,N,T  EMPTY (no value, no formula)
[8] E="Malawi" | I="Malawi" | O="Malawi" | U="Malawi"
    F  =-M8   <- as written in F8  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=9.31287119
    G  =-S8   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=7.560060543
    J:M,P:S  entered values: J=-9.681446013, K=-9.34642917, L=-8.987809149, M=-9.31287119, P=-9.331446013, Q=-7.64642917, R=-6.737809149, S=-7.560060543  fmt 0.0
    V:Y  entered values: V=-6.292580645, W=-5.952580645, X=-5.562580645, Y=-5.887247312  fmt 0.00
    H,N,T  EMPTY (no value, no formula)
[9] E="Zambia" | I="Zambia" | O="Zambia" | U="Zambia"
    F  =-M9   <- as written in F9  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=0
    G  =-S9   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=20.89942055
    J:M,P:S  entered values: J=0, K=0, L=0, M=0, P=0, Q=-28.29550606, R=-17.44791398, S=-20.89942055  fmt 0.0
    V:Y  entered values: V=-11.79791398, W=-9.647913978, X=-7.377913978, Y=-8.825561037  fmt 0.00
    H,N,T  EMPTY (no value, no formula)
[10] E="Ethiopia" | I="Ethiopia" | O="Ethiopia" | U="Ethiopia"
    F  =-M10   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=20.65876964
    G  =-S10   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=17.48735455
    J:M,P:S  entered values: J=-22.80750353, K=-20.83875466, L=-19.079636, M=-20.65876964, P=-20.73015504, Q=-18.80465147, R=-15.26113625, S=-17.48735455  fmt 0.0
    V:Y  entered values: V=-13.55310335, W=-12.60310335, X=-11.75310335, Y=-12.48643668  fmt 0.00
    H,N,T  EMPTY (no value, no formula)
[11] E="Nigeria" | I="Nigeria" | O="Nigeria" | U="Nigeria"
    F  =-M11   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=18.99842925
    G  =-S11   <- as written in G11  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=12.79397452
    J:M,P:S  entered values: J=-26.74674978, K=-19.75565784, L=-15.26967123, M=-18.99842925, P=-21.24674978, Q=-15.20565784, R=-10.36967123, S=-12.79397452  fmt 0.0
    V:Y  entered values: V=-7.993807775, W=-6.573807775, X=-5.943807775, Y=-6.563807775  fmt 0.00
    H,N,T  EMPTY (no value, no formula)
[12]
    F  =M12   <- as written in F12
        values: F=
[13]
    F  =M13   <- as written in F13
        values: F=
[14] J="Room for more funding, Base Case" [note] | O="Room for more funding, Blue Sky" [note]
[15] M="Total 3 year" | V="Total, 6 year"
    J:L,P:U  entered values: J=2022, K=2023, L=2024, P=2022, Q=2023, R=2024, S=2025, T=2026, U=2027
    N:O  EMPTY (no value, no formula)
[16] I="Kenya" | O="Kenya"
    J:L,P:U  entered values: J=-2501.48842, K=-5459.658274, L=-5753.536971, P=-2513.069385, Q=-5497.314382, R=-6128.229883, S=-6455.584549, T=-6762.094622, U=-6784.307821  fmt "$"#,##0
    M  =-SUM(J16:L16)   <- as written in M16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=13714.68367
    V  =-sum(P16:U16)   <- as written in V16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=34140.60064
    N  EMPTY (no value, no formula)
[17] I="Rwanda" | O="Rwanda"
    J:L,P:U  entered values: J=-2640.041626, K=-2644.994734, L=-2651.694818, P=-2633.012826, Q=-2635.666356, R=-2810.202775, S=-2885.330685, T=-2956.628121, U=-3078.45714  fmt "$"#,##0
    M  =-SUM(J17:L17)   <- as written in M17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=7936.731178
    V  =-sum(P17:U17)   <- as written in V17  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=16999.2979
    N  EMPTY (no value, no formula)
[18] I="Burundi" | O="Burundi"
    J:L,P:U  entered values: J=-1311.841004, K=-1146.315227, L=-1051.55296, P=-1322.736585, Q=-1610.15234, R=-1894.475436, S=-2260.5, T=-2772, U=-3248.7  fmt "$"#,##0
    M  =-SUM(J18:L18)   <- as written in M18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=3509.709191
    V  =-sum(P18:U18)   <- as written in V18  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=13108.56436
    N  EMPTY (no value, no formula)
[19] I="Tanzania" | O="Tanzania"
    J:L,P:U  entered values: J=-1566.693311, K=-1473.167945, L=-1642.921529, P=-1476.0585, Q=-1677.947539, R=-2277.639591, S=-3195.49525, T=-4012.974557, U=-4720.953865  fmt "$"#,##0
    M  =-SUM(J19:L19)   <- as written in M19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=4682.782786
    V  =-sum(P19:U19)   <- as written in V19  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=17361.0693
    N  EMPTY (no value, no formula)
[20] I="Uganda" | O="Uganda"
    J:L,P:U  entered values: J=-434.3375, K=-423.375, L=-457.125, P=-434.3375, Q=-856.6666667, R=-1424.166667, S=-2610, T=-3524.625, U=-4488.75  fmt "$"#,##0
    M  =-SUM(J20:L20)   <- as written in M20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=1314.8375
    V  =-sum(P20:U20)   <- as written in V20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=13338.54583
    N  EMPTY (no value, no formula)
[21] I="Malawi" | O="Malawi"
    J:L,P:U  entered values: J=-1936.289203, K=-2102.946563, L=-2246.952287, P=-1867.117, Q=-2485.08948, R=-3133.081254, S=-3775.548387, T=-4464.435484, U=-5006.322581  fmt "$"#,##0
    M  =-SUM(J21:L21)   <- as written in M21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=6286.188053
    V  =-sum(P21:U21)   <- as written in V21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=20731.59419
    N  EMPTY (no value, no formula)
[22] I="Zambia" | O="Zambia"
    J:L,P:U  entered values: J=0, K=0, L=0, P=0, Q=-544.6884917, R=-719.7264516, S=-973.3279032, T=-1326.588172, U=-1826.03371  fmt "$"#,##0
    M  =-SUM(J22:L22)   <- as written in M22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=0
    V  =-sum(P22:U22)   <- as written in V22  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=5390.364728
    N  EMPTY (no value, no formula)
[23] I="Ethiopia" | O="Ethiopia"
    J:L,P:U  entered values: J=-3264.988414, K=-3856.018174, L=-4118.927855, P=-2920.1851, Q=-4012.755082, R=-5109.308682, S=-6687.669351, T=-8291.866035, U=-9665.789823  fmt "$"#,##0
    M  =-SUM(J23:L23)   <- as written in M23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=11239.93444
    V  =-sum(P23:U23)   <- as written in V23  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=36687.57407
    N  EMPTY (no value, no formula)
[24] I="Nigeria" | O="Nigeria"
    J:L,P:U  entered values: J=-1059.171291, K=-1358.201476, L=-1469.705856, P=-868.877, Q=-1672.622362, R=-2566.49363, S=-3297.445707, T=-4519.492845, U=-5720.914983  fmt "$"#,##0
    M  =-SUM(J24:L24)   <- as written in M24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=3887.078624
    V  =-sum(P24:U24)   <- as written in V24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=18645.84653
    N  EMPTY (no value, no formula)
[25] I="Global" | O="Global"
    J:L,P:U  entered values: J=-2835.133525, K=-2767.950462, L=-2793.481777, P=-2335.133525, Q=-2342, R=-2350, S=-2359, T=-2369, U=-2381  fmt "$"#,##0
    M  =-SUM(J25:L25)   <- as written in M25  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=8396.565764
    V  =-sum(P25:U25)   <- as written in V25  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=14136.13353
    N  EMPTY (no value, no formula)
[26] I="Total" | O="Total"
    J:L,P:U  entered values: J=-17549.98429, K=-21232.62786, L=-22185.89905, P=-16370.52742, Q=-23334.9027, R=-28413.32437, S=-34499.90183, T=-40999.70484, U=-46921.22992  fmt "$"#,##0
    M  =-SUM(J26:L26)   <- as written in M26  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=60968.5112
    V  =-sum(P26:U26)   <- as written in V26  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: V=190539.5911
    N  EMPTY (no value, no formula)
[28] I="Rwanda + Burundi + Kenya" | O="Rwanda + Burundi + Kenya"
    J:M,V  =sum(J16:J18)   <- as written in J28  fmt "$"#,##0
        values: J=-6453.37105, K=-9250.968235, L=-9456.784749, M=25161.12403, V=64248.4629
    N,P:U  EMPTY (no value, no formula)
```
