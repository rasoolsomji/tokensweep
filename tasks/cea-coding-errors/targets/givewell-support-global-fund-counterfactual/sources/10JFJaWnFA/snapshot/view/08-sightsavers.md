# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Senegal" | C="Chad, Priority 1 areas" | D="Chad, Priority 2 areas" | E="DRC" | F="West, Cameroon" | G="North, Cameroon" | H="Far-North, Cameroon" | I="East, Cameroon" | J="Adamoua, Cameroon" | K="Littoral, Cameroon" | L="South, Cameroon" | M="Benue State" [note] | N="Kebbi State" [note] | O="Kogi State" [note] | P="Kwara State" [note] | Q="Sokoto State" [note] | R="Taraba State" [note] | S="Yobe State" [note] | T="Kaduna State" [note] | U="Kano State" [note] | V="Katsina State" [note] | W="Niger State" [note] | X="Adamawa State" [note] | Y="Zamfara State" [note] | Z="Guinea-Bissau"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by Sightsavers" [note]
    B:Z  entered values: B=0.5983684, C=0.4287292, D=0.5182276, E=0.4511091, F=0.466908, G=0.466908, H=0.466908, I=0.466908, J=0.466908, K=0.466908, L=0.466908, M=0.3969397, N=0.3396181, O=0.3396181, P=0.3396181, Q=0.3396181, R=0.4020451, S=0.4577311, T=0.4257635, U=0.4257635, V=0.4257635, W=0.4257635, X=0.4257635, Y=0.4257635, Z=0.6650286  fmt 0%
[8] A="Percentage of total costs covered by domestic governments" [note]
    B:Z  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3  fmt 0%
[9] A="Percentage of total costs covered by drug donations" [note]
    B:Z  entered values: B=0.1016316, C=0.2712708, D=0.1817724, E=0.2488909, F=0.233092, G=0.233092, H=0.233092, I=0.233092, J=0.233092, K=0.233092, L=0.233092, M=0.3030603, N=0.3603819, O=0.3603819, P=0.3603819, Q=0.3603819, R=0.2979549, S=0.2422689, T=0.2742365, U=0.2742365, V=0.2742365, W=0.2742365, X=0.2742365, Y=0.2742365, Z=0.0349714  fmt 0%
[11] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[13] A="Donation to Sightsavers (arbitrary size)" [note]
    B:Z  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000, Z=100000  fmt "$"#,##0
[14] A="Total amount spent on the program by all contributors" [note]
    B:Z  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=167121.1247, C=233247.4672, D=192965.4075, E=221675.8651, F=214174.9552, G=214174.9552, H=214174.9552, I=214174.9552, J=214174.9552, K=214174.9552, L=214174.9552, M=251927.4338, N=294448.3819, O=294448.3819, P=294448.3819, Q=294448.3819, R=248728.3143, S=218468.8783, T=234872.1767, U=234872.1767, V=234872.1767, W=234872.1767, X=234872.1767, Y=234872.1767, Z=150369.4728
[15] A="Proportion of deworming going to children — Sightsavers" [note]
    B:Z  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1  fmt 0%
[16] A="Worm burden adjustment — Sightsavers" [note]
    B:Z  entered values: B=0.0503918, C=0.1790904, D=0.1793355, E=0.01651459477, F=0.0382545, G=0.1189598, H=0.093283, I=0.050537, J=0.05922, K=0.0122405, L=0.067867, M=0.0827056, N=0.0861491, O=0.0732903, P=0.1063387, Q=0.1069378, R=0.0379111, S=0.0499738, T=0.1794266, U=0.0927923, V=0.0535485, W=0.1946866, X=0.1230215, Y=0.1946866, Z=0.013708  fmt 0.0%
[17] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:Z  ='Deworm the World'!$B$27   <- as written in B17  fmt #,##0.00
        values: B=0.2062707248, C=0.2062707248, D=0.2062707248, E=0.2062707248, F=0.2062707248, G=0.2062707248, H=0.2062707248, I=0.2062707248, J=0.2062707248, K=0.2062707248, L=0.2062707248, M=0.2062707248, N=0.2062707248, O=0.2062707248, P=0.2062707248, Q=0.2062707248, R=0.2062707248, S=0.2062707248, T=0.2062707248, U=0.2062707248, V=0.2062707248, W=0.2062707248, X=0.2062707248, Y=0.2062707248, Z=0.2062707248
[18] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B:Z  =B16*B15*B17   <- as written in B18  fmt #,##0.00000
        values: B=0.01039435311, C=0.03694110662, D=0.03699166357, E=0.003406477434, F=0.007890783443, G=0.02453792417, H=0.01924155202, I=0.01042430362, J=0.01221535232, K=0.002524856807, L=0.01399897528, M=0.01705974406, N=0.0177700373, O=0.0151176433, P=0.02193456073, Q=0.02205813752, R=0.007819950076, S=0.01030813195, T=0.03701045484, U=0.01914033498, V=0.01104548791, W=0.0401581461, X=0.02537573398, Y=0.0401581461, Z=0.002827559096
[19] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:Z  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A19,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B19  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041, V=1.442695041, W=1.442695041, X=1.442695041, Y=1.442695041, Z=1.442695041
[20] A="Units of value from each year of deworming — Sightsavers"
    B:Z  =(B18*B19)   <- as written in B20  fmt #,##0.0000
        values: B=0.01499588169, C=0.05329475132, D=0.05336768959, E=0.004914508101, F=0.01138399414, G=0.03540074152, H=0.02775969169, I=0.01503909114, J=0.01762302822, K=0.003642598395, L=0.02019625222, M=0.02461200815, N=0.02563674469, O=0.02181014903, P=0.03164488198, Q=0.03182316561, R=0.0112818032, S=0.01487149084, T=0.05339479965, U=0.02761366636, V=0.01593527063, W=0.05793595823, X=0.03660944557, Y=0.05793595823, Z=0.004079305486
[21] A="Cost per person dewormed (per year) — Sightsavers" [note]
    B:Z  entered values: B=1.51904, C=1.26664, D=1.7252, E=1.27013, F=0.8544, G=0.8544, H=0.8544, I=0.8544, J=0.8544, K=0.8544, L=0.8544, M=0.93964, N=0.81978, O=0.81978, P=0.81978, Q=0.81978, R=1.05855, S=1.41189, T=0.96164, U=0.96164, V=0.96164, W=0.96164, X=0.96164, Y=0.96164, Z=5.32065  fmt "$"#,##0.00
[22] A="Total number of children dewormed (per year)"
    B:Z  =B14/B21   <- as written in B22  fmt #,##0
        values: B=110017.5932, C=184146.614, D=111851.0361, E=174530.06, F=250672.9345, G=250672.9345, H=250672.9345, I=250672.9345, J=250672.9345, K=250672.9345, L=250672.9345, M=268110.589, N=359179.7578, O=359179.7578, P=359179.7578, Q=359179.7578, R=234970.7754, S=154735.0561, T=244241.2719, U=244241.2719, V=244241.2719, W=244241.2719, X=244241.2719, Y=244241.2719, Z=28261.4855
[24] A="Intuition check"
[26] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B:Z  =product('Deworm the World'!$B$11:$B$12,B16)   <- as written in B26  fmt 0.00%
        values: B=0.0058958406, C=0.0209535768, D=0.0209822535, E=0.001932207588, F=0.0044757765, G=0.0139182966, H=0.010914111, I=0.005912829, J=0.00692874, K=0.0014321385, L=0.007940439, M=0.0096765552, N=0.0100794447, O=0.0085749651, P=0.0124416279, Q=0.0125117226, R=0.0044355987, S=0.0058469346, T=0.0209929122, U=0.0108566991, V=0.0062651745, W=0.0227783322, X=0.0143935155, Y=0.0227783322, Z=0.001603836
[28] A="Initial results"
[30]
    A:Z  =A18   <- as written in A30  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01039435311, C=0.03694110662, D=0.03699166357, E=0.003406477434, F=0.007890783443, G=0.02453792417, H=0.01924155202, I=0.01042430362, J=0.01221535232, K=0.002524856807, L=0.01399897528, M=0.01705974406, N=0.0177700373, O=0.0151176433, P=0.02193456073, Q=0.02205813752, R=0.007819950076, S=0.01030813195, T=0.03701045484, U=0.01914033498, V=0.01104548791, W=0.0401581461, X=0.02537573398, Y=0.0401581461, Z=0.002827559096
[31]
    A:Z  =A19   <- as written in A31  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041, V=1.442695041, W=1.442695041, X=1.442695041, Y=1.442695041, Z=1.442695041
[32]
    A:Z  =A22   <- as written in A32
        values: A=Total number of children dewormed (per y…, B=110017.5932, C=184146.614, D=111851.0361, E=174530.06, F=250672.9345, G=250672.9345, H=250672.9345, I=250672.9345, J=250672.9345, K=250672.9345, L=250672.9345, M=268110.589, N=359179.7578, O=359179.7578, P=359179.7578, Q=359179.7578, R=234970.7754, S=154735.0561, T=244241.2719, U=244241.2719, V=244241.2719, W=244241.2719, X=244241.2719, Y=244241.2719, Z=28261.4855
[33] A="Total units of value generated"
    B:Z  =product(B30:B32)   <- as written in B33  fmt #,##0
        values: B=1649.810811, C=9814.048001, D=5969.231375, E=857.7293938, F=2853.659218, G=8874.00776, H=6958.603376, I=3769.893108, J=4417.616199, K=913.1008289, L=5062.653809, M=6598.740002, N=9208.199749, O=7833.764045, P=11366.20105, Q=11430.23692, R=2650.894045, S=2301.14097, T=13041.21378, U=6744.396992, V=3892.050766, W=14150.35212, X=8941.537548, Y=14150.35212, Z=115.2872328
[34] A="Units of value generated per dollar spent"
    B:Z  =B33/B14   <- as written in B34  fmt #,##0.000
        values: B=0.00987194655, C=0.04207568948, D=0.03093420449, E=0.003869295349, F=0.01332396318, G=0.04143345215, H=0.03249027585, I=0.01760193251, J=0.02062620344, K=0.004263340818, L=0.02363793565, M=0.02619301877, N=0.03127271303, O=0.02660488061, P=0.03860167604, Q=0.03881915344, R=0.01065778961, S=0.01053303787, T=0.05552472823, U=0.02871518069, V=0.01657093157, W=0.06024703447, X=0.03806980322, Y=0.06024703447, Z=0.0007666930705
[36] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:Z  =B34/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B36  fmt #,##0.0
        values: B=2.942866797, C=12.54293152, D=9.221610229, E=1.153452437, F=3.971926777, G=12.351478, H=9.685481331, I=5.247206565, J=6.14875384, K=1.27091897, L=7.04656327, M=7.808243779, N=9.32252098, O=7.931021443, P=11.5073142, Q=11.57214508, R=3.177129761, S=3.139940767, T=16.55214382, U=8.560110347, V=4.939861054, W=17.95988222, X=11.34876078, Y=17.95988222, Z=0.2285542744
[38] A="Supplemental charity-level adjustments — Sightsavers" [note]
[40] A="Risk of wastage"
[41] A="Double treatment" [note]
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[42] A="Ineffective goods" [note]
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[43] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[44] A="Total adjustment for risk of wastage"
    B:Z  =SUM(B41:B43)   <- as written in B44  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[46] A="Quality of monitoring and evaluation"
[47] A="Misappropriation without monitoring results" [note]
    B:Z  entered values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03, M=0.03, N=0.03, O=0.03, P=0.03, Q=0.03, R=0.03, S=0.03, T=0.03, U=0.03, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03  fmt 0%
[48] A="False monitoring results" [note]
    B:Z  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05  fmt 0%
[49] A="Total adjustment for quality of monitoring and evaluation"
    B:Z  =sum(B46:B48)   <- as written in B49  fmt 0%
        values: B=0.08, C=0.08, D=0.08, E=0.08, F=0.08, G=0.08, H=0.08, I=0.08, J=0.08, K=0.08, L=0.08, M=0.08, N=0.08, O=0.08, P=0.08, Q=0.08, R=0.08, S=0.08, T=0.08, U=0.08, V=0.08, W=0.08, X=0.08, Y=0.08, Z=0.08
[51] A="Confidence in funds being used for intended purpose"
[52] A="Change of priorities" [note]
    B:Z  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02, S=0.02, T=0.02, U=0.02, V=0.02, W=0.02, X=0.02, Y=0.02, Z=0.02  fmt 0%
[53] A="Non-funding bottlenecks" [note]
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[54] A="Within-org fungibility" [note]
    B:Z  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05  fmt 0%
[55] A="Total adjustment for confidence in funds being used for intended purpose"
    B:Z  =sum(B52:B54)   <- as written in B55  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07, O=0.07, P=0.07, Q=0.07, R=0.07, S=0.07, T=0.07, U=0.07, V=0.07, W=0.07, X=0.07, Y=0.07, Z=0.07
[57] A="Total adjustment factor"
    B:Z  =1-sum(B44,B49,B55)   <- as written in B57  fmt 0%
        values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85, U=0.85, V=0.85, W=0.85, X=0.85, Y=0.85, Z=0.85
[59] A="Results after supplemental charity-level adjustments"
[60] A="Total units of value generated"
    B:Z  =B33*B57   <- as written in B60  fmt 0
        values: B=1402.339189, C=8341.940801, D=5073.846669, E=729.0699847, F=2425.610335, G=7542.906596, H=5914.812869, I=3204.409142, J=3754.973769, K=776.1357045, L=4303.255738, M=5608.929002, N=7826.969787, O=6658.699438, P=9661.270891, Q=9715.701379, R=2253.259938, S=1955.969824, T=11085.03171, U=5732.737443, V=3308.243152, W=12027.79931, X=7600.306915, Y=12027.79931, Z=97.99414791
[61] A="Units of value per dollar spent"
    B:Z  =B60/B14   <- as written in B61  fmt #,##0.000
        values: B=0.008391154568, C=0.03576433606, D=0.02629407382, E=0.003288901046, F=0.0113253687, G=0.03521843433, H=0.02761673447, I=0.01496164264, J=0.01753227293, K=0.003623839695, L=0.0200922453, M=0.02226406595, N=0.02658180608, O=0.02261414852, P=0.03281142463, Q=0.03299628043, R=0.009059121171, S=0.008953082193, T=0.04719601899, U=0.02440790358, V=0.01408529183, W=0.0512099793, X=0.03235933273, Y=0.0512099793, Z=0.0006516891099
[62] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:Z  =B61/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B62  fmt #,##0.0
        values: B=2.501436777, C=10.66149179, D=7.838368695, E=0.9804345717, F=3.376137761, G=10.4987563, H=8.232659131, I=4.46012558, J=5.226440764, K=1.080281124, L=5.989578779, M=6.637007212, N=7.924142833, O=6.741368227, P=9.78121707, Q=9.836323322, R=2.700560297, S=2.668949652, T=14.06932225, U=7.276093795, V=4.198881896, W=15.26589989, X=9.646446664, Y=15.26589989, Z=0.1942711332
[64] A="Supplemental intervention-level adjustments — Deworming" [note]
[65] A="Outcomes included in our core model (above)"
[66]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A66; the stored result is all the export keeps
        values: A=Developmental effects
[68] A="Supplemental intervention-level adjustments"
[69]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A69; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:Z  =iferror(if(isblank($A69),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A69)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B69  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008, R=0.008, S=0.008, T=0.008, U=0.008, V=0.008, W=0.008, X=0.008, Y=0.008, Z=0.008
[70]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A70; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=HIV reduction
    B:Z  =iferror(if(isblank($A70),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A70)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B70  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06, V=0.06, W=0.06, X=0.06, Y=0.06, Z=0.06
[71]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Possible increases in diseases of afflue…
    B:Z  =iferror(if(isblank($A71),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A71)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B71  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025, S=-0.025, T=-0.025, U=-0.025, V=-0.025, W=-0.025, X=-0.025, Y=-0.025, Z=-0.025
[72]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A72; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Averted mortality
    B:Z  =iferror(if(isblank($A72),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A72)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B72  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035, R=0.035, S=0.035, T=0.035, U=0.035, V=0.035, W=0.035, X=0.035, Y=0.035, Z=0.035
[73]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A73; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:Z  =iferror(if(isblank($A73),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A73)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B73  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09, S=0.09, T=0.09, U=0.09, V=0.09, W=0.09, X=0.09, Y=0.09, Z=0.09
[74]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:Z  =iferror(if(isblank($A74),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A74)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B:Z  =iferror(if(isblank($A75),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A75)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04, V=0.04, W=0.04, X=0.04, Y=0.04, Z=0.04
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B:Z  =iferror(if(isblank($A76),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A76)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.14, C=0.14, D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14, S=0.14, T=0.14, U=0.14, V=0.14, W=0.14, X=0.14, Y=0.14, Z=0.14
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Drug resistance
    B:Z  =iferror(if(isblank($A77),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A77)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.04
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Unprogrammed deworming
    B:Z  =iferror(if(isblank($A78),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A78)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Marginal funding goes to lower priority …
    B:Z  =iferror(if(isblank($A79),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A79)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025, S=-0.025, T=-0.025, U=-0.025, V=-0.025, W=-0.025, X=-0.025, Y=-0.025, Z=-0.025
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=General equilibrium effects
    B:Z  =iferror(if(isblank($A80),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A80)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03, R=-0.03, S=-0.03, T=-0.03, U=-0.03, V=-0.03, W=-0.03, X=-0.03, Y=-0.03, Z=-0.03
[81]
    B:Z  =iferror(if(isblank($A81),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A81)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=, V=, W=, X=, Y=, Z=
[82] A="Total adjustment factor"
    B:Z  =1+sum(B68:B81)   <- as written in B82  fmt 0%
        values: B=1.213, C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213, P=1.213, Q=1.213, R=1.213, S=1.213, T=1.213, U=1.213, V=1.213, W=1.213, X=1.213, Y=1.213, Z=1.213
[84] A="Results after supplemental intervention-level adjustments"
[85] A="Total units of value generated"
    B:Z  =B60*B82   <- as written in B85  fmt #,##0
        values: B=1701.037436, C=10118.77419, D=6154.576009, E=884.3618915, F=2942.265337, G=9149.545701, H=7174.66801, I=3886.948289, J=4554.783182, K=941.4526096, L=5219.84921, M=6803.630879, N=9494.114352, O=8077.002419, P=11719.12159, Q=11785.14577, R=2733.204305, S=2372.591397, T=13446.14347, U=6953.810519, V=4012.898943, W=14589.72056, X=9219.172288, Y=14589.72056, Z=118.8669014
[86] A="Units of value generated per dollar spent"
    B:Z  =B85/B14   <- as written in B86  fmt #,##0.000
        values: B=0.01017847049, C=0.04338213964, D=0.03189471154, E=0.003989436969, F=0.01373767224, G=0.04271996084, H=0.03349909891, I=0.01814847252, J=0.02126664706, K=0.00439571755, L=0.02437189355, M=0.027006312, N=0.03224373077, O=0.02743096215, P=0.03980025808, Q=0.04002448816, R=0.01098871398, S=0.0108600887, T=0.05724877104, U=0.02960678705, V=0.01708545899, W=0.06211770489, X=0.03925187061, Y=0.06211770489, Z=0.0007904988904
[87] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:Z  =B86/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B87  fmt #,##0.0
        values: B=3.034242811, C=12.93238954, D=9.507941227, E=1.189267135, F=4.095255104, G=12.73499139, H=9.986215526, I=5.410132329, J=6.339672646, K=1.310381004, L=7.265359059, M=8.050689748, N=9.611985257, O=8.177279659, P=11.86461631, Q=11.93146019, R=3.27577964, S=3.237435928, T=17.06608789, U=8.825901773, V=5.09324374, W=18.51753656, X=11.7011398, Y=18.51753656, Z=0.2356508846
[89] A="Leverage/Funging adjustment" [note]
[91] A="Cost per child dewormed breakdown"
[92] A="Philanthropic actors"
    B:Z  =B7*B21   <- as written in B92  fmt "$"#,##0.00
        values: B=0.9089455343, C=0.5430455539, D=0.8940462555, E=0.5729672012, F=0.3989261952, G=0.3989261952, H=0.3989261952, I=0.3989261952, J=0.3989261952, K=0.3989261952, L=0.3989261952, M=0.3729804197, N=0.278412126, O=0.278412126, P=0.278412126, Q=0.278412126, R=0.4255848406, S=0.6462659628, T=0.4094312121, U=0.4094312121, V=0.4094312121, W=0.4094312121, X=0.4094312121, Y=0.4094312121, Z=3.538384421
[93] A="Government financial costs"
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt "$"#,##0.00
[94] A="Government in-kind costs"
    B:Z  =B8*B21   <- as written in B94  fmt "$"#,##0.00
        values: B=0.455712, C=0.379992, D=0.51756, E=0.381039, F=0.25632, G=0.25632, H=0.25632, I=0.25632, J=0.25632, K=0.25632, L=0.25632, M=0.281892, N=0.245934, O=0.245934, P=0.245934, Q=0.245934, R=0.317565, S=0.423567, T=0.288492, U=0.288492, V=0.288492, W=0.288492, X=0.288492, Y=0.288492, Z=1.596195
[95] A="Donated drug costs"
    B:Z  =B9*B21   <- as written in B95  fmt "$"#,##0.00
        values: B=0.1543824657, C=0.3436024461, D=0.3135937445, E=0.3161237988, F=0.1991538048, G=0.1991538048, H=0.1991538048, I=0.1991538048, J=0.1991538048, K=0.1991538048, L=0.1991538048, M=0.2847675803, N=0.295433874, O=0.295433874, P=0.295433874, Q=0.295433874, R=0.3154001594, S=0.3420570372, T=0.2637167879, U=0.2637167879, V=0.2637167879, W=0.2637167879, X=0.2637167879, Y=0.2637167879, Z=0.1860705794
[96] A="Total costs"
    B:Z  =sum(B92:B95)   <- as written in B96  fmt "$"#,##0.00
        values: B=1.51904, C=1.26664, D=1.7252, E=1.27013, F=0.8544, G=0.8544, H=0.8544, I=0.8544, J=0.8544, K=0.8544, L=0.8544, M=0.93964, N=0.81978, O=0.81978, P=0.81978, Q=0.81978, R=1.05855, S=1.41189, T=0.96164, U=0.96164, V=0.96164, W=0.96164, X=0.96164, Y=0.96164, Z=5.32065
[97] A="CHECKSUM"
    B:Z  =(B96-B21)/B96   <- as written in B97  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[99] A="Total expenditure attributable to different actors:"
[100] A="Philanthropic actors"
    B:Z  =B13   <- as written in B100  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000, Z=100000
[101] A="Government financial costs"
    B:Z  =(B93/B92)*B100   <- as written in B101  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[102] A="Government in-kind costs"
    B:Z  =(B94/B92)*B100   <- as written in B102  fmt "$"#,##0
        values: B=50136.33741, C=69974.24015, D=57889.62224, E=66502.75953, F=64252.48657, G=64252.48657, H=64252.48657, I=64252.48657, J=64252.48657, K=64252.48657, L=64252.48657, M=75578.23014, N=88334.51456, O=88334.51456, P=88334.51456, Q=88334.51456, R=74618.49429, S=65540.6635, T=70461.65301, U=70461.65301, V=70461.65301, W=70461.65301, X=70461.65301, Y=70461.65301, Z=45110.84185
[103] A="Donated drug costs"
    B:Z  =(B95/B92)*B100   <- as written in B103  fmt "$"#,##0
        values: B=16984.7873, C=63273.22702, D=35075.78523, E=55173.10557, F=49922.46867, G=49922.46867, H=49922.46867, I=49922.46867, J=49922.46867, K=49922.46867, L=49922.46867, M=76349.20367, N=106113.8673, O=106113.8673, P=106113.8673, Q=106113.8673, R=74109.82002, S=52928.21484, T=64410.52368, U=64410.52368, V=64410.52368, W=64410.52368, X=64410.52368, Y=64410.52368, Z=5258.630982
[104] A="Total expenditure"
    B:Z  =sum(B100:B103)   <- as written in B104  fmt "$"#,##0
        values: B=167121.1247, C=233247.4672, D=192965.4075, E=221675.8651, F=214174.9552, G=214174.9552, H=214174.9552, I=214174.9552, J=214174.9552, K=214174.9552, L=214174.9552, M=251927.4338, N=294448.3819, O=294448.3819, P=294448.3819, Q=294448.3819, R=248728.3143, S=218468.8783, T=234872.1767, U=234872.1767, V=234872.1767, W=234872.1767, X=234872.1767, Y=234872.1767, Z=150369.4728
[106] A="Upstream / downstream expenditure"
[107] A="Expenditure causally upstream of our donation" [note]
    B:Z  =B100+B101   <- as written in B107  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000, Z=100000
[108] A="Expenditure causally downstream of our donation" [note]
    B:Z  =B102+B103   <- as written in B108  fmt "$"#,##0
        values: B=67121.12471, C=133247.4672, D=92965.40748, E=121675.8651, F=114174.9552, G=114174.9552, H=114174.9552, I=114174.9552, J=114174.9552, K=114174.9552, L=114174.9552, M=151927.4338, N=194448.3819, O=194448.3819, P=194448.3819, Q=194448.3819, R=148728.3143, S=118468.8783, T=134872.1767, U=134872.1767, V=134872.1767, W=134872.1767, X=134872.1767, Y=134872.1767, Z=50369.47283
[110] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[111] A="Domestic government financial costs"
    B:Z  ='Value of counterfactual spendin'!$B$41   <- as written in B111  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176, Q=0.003578712176, R=0.003578712176, S=0.003578712176, T=0.003578712176, U=0.003578712176, V=0.003578712176, W=0.003578712176, X=0.003578712176, Y=0.003578712176, Z=0.003578712176
[112] A="Domestic government in-kind costs"
    B:Z  ='Value of counterfactual spendin'!$B$41   <- as written in B112  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176, Q=0.003578712176, R=0.003578712176, S=0.003578712176, T=0.003578712176, U=0.003578712176, V=0.003578712176, W=0.003578712176, X=0.003578712176, Y=0.003578712176, Z=0.003578712176
[113] A="Donated drug costs"
    B:Z  ='Value of counterfactual spendin'!$B$43   <- as written in B113  fmt 0.000
        values: B=0.00433715893, C=0.00433715893, D=0.00433715893, E=0.00433715893, F=0.00433715893, G=0.00433715893, H=0.00433715893, I=0.00433715893, J=0.00433715893, K=0.00433715893, L=0.00433715893, M=0.00433715893, N=0.00433715893, O=0.00433715893, P=0.00433715893, Q=0.00433715893, R=0.00433715893, S=0.00433715893, T=0.00433715893, U=0.00433715893, V=0.00433715893, W=0.00433715893, X=0.00433715893, Y=0.00433715893, Z=0.00433715893
[115] A="Probability of scenarios in absence of philanthropic spending"
[116] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:Z  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2  fmt 0%
[117] A="Scenario 3: Government financial costs would stay the same" [note]
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[118] A="Scenario 4: Distributions would go unfunded" [note]
    B:Z  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8, S=0.8, T=0.8, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.8  fmt 0%
[120] A="What fraction of the program would still happen?"
[121] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Z  =1   <- as written in B121  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1
[122] A="Scenario 3: Government financial costs would stay the same"
    B:Z  =B101/B107   <- as written in B122  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[123] A="Scenario 4: Distributions would go unfunded"
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[125] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[126] A="Scenario 1: Government costs would replace philanthropic costs"
[127] A="Government financial"
    B:Z  =B100   <- as written in B127  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000, Z=100000
[128] A="Government in-kind"
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt "$"#,##0
[129] A="Donated drugs"
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt "$"#,##0
[131] A="Scenario 3: Government financial costs would stay the same"
[132] A="Government financial"
    B:Z  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt "$"#,##0
[133] A="Government in-kind" [note]
    B:Z  =(B102-B122*B102)*-1   <- as written in B133  fmt "$"#,##0
        values: B=-50136.33741, C=-69974.24015, D=-57889.62224, E=-66502.75953, F=-64252.48657, G=-64252.48657, H=-64252.48657, I=-64252.48657, J=-64252.48657, K=-64252.48657, L=-64252.48657, M=-75578.23014, N=-88334.51456, O=-88334.51456, P=-88334.51456, Q=-88334.51456, R=-74618.49429, S=-65540.6635, T=-70461.65301, U=-70461.65301, V=-70461.65301, W=-70461.65301, X=-70461.65301, Y=-70461.65301, Z=-45110.84185
[134] A="Donated drugs" [note]
    B:Z  =(B103-B103*B122)*-1   <- as written in B134  fmt "$"#,##0
        values: B=-16984.7873, C=-63273.22702, D=-35075.78523, E=-55173.10557, F=-49922.46867, G=-49922.46867, H=-49922.46867, I=-49922.46867, J=-49922.46867, K=-49922.46867, L=-49922.46867, M=-76349.20367, N=-106113.8673, O=-106113.8673, P=-106113.8673, Q=-106113.8673, R=-74109.82002, S=-52928.21484, T=-64410.52368, U=-64410.52368, V=-64410.52368, W=-64410.52368, X=-64410.52368, Y=-64410.52368, Z=-5258.630982
[136] A="Scenario 4: Distributions would go unfunded"
[137] A="Government financial"
    B:Z  =-B101   <- as written in B137  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[138] A="Government in-kind" [note]
    B:Z  =-B102   <- as written in B138  fmt "$"#,##0
        values: B=-50136.33741, C=-69974.24015, D=-57889.62224, E=-66502.75953, F=-64252.48657, G=-64252.48657, H=-64252.48657, I=-64252.48657, J=-64252.48657, K=-64252.48657, L=-64252.48657, M=-75578.23014, N=-88334.51456, O=-88334.51456, P=-88334.51456, Q=-88334.51456, R=-74618.49429, S=-65540.6635, T=-70461.65301, U=-70461.65301, V=-70461.65301, W=-70461.65301, X=-70461.65301, Y=-70461.65301, Z=-45110.84185
[139] A="Donated drugs" [note]
    B:Z  =-B103   <- as written in B139  fmt "$"#,##0
        values: B=-16984.7873, C=-63273.22702, D=-35075.78523, E=-55173.10557, F=-49922.46867, G=-49922.46867, H=-49922.46867, I=-49922.46867, J=-49922.46867, K=-49922.46867, L=-49922.46867, M=-76349.20367, N=-106113.8673, O=-106113.8673, P=-106113.8673, Q=-106113.8673, R=-74109.82002, S=-52928.21484, T=-64410.52368, U=-64410.52368, V=-64410.52368, W=-64410.52368, X=-64410.52368, Y=-64410.52368, Z=-5258.630982
[141] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[142] A="Scenario 1: Government costs would replace philanthropic costs"
[143] A="Government financial"
    B:Z  =B127*B$34   <- as written in B143  fmt #,##0
        values: B=987.194655, C=4207.568948, D=3093.420449, E=386.9295349, F=1332.396318, G=4143.345215, H=3249.027585, I=1760.193251, J=2062.620344, K=426.3340818, L=2363.793565, M=2619.301877, N=3127.271303, O=2660.488061, P=3860.167604, Q=3881.915344, R=1065.778961, S=1053.303787, T=5552.472823, U=2871.518069, V=1657.093157, W=6024.703447, X=3806.980322, Y=6024.703447, Z=76.66930705
[144] A="Government in-kind"
    B:Z  =B128*B$34   <- as written in B144  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[145] A="Donated drugs"
    B:Z  =B129*B$34   <- as written in B145  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[147] A="Scenario 3: Government financial costs would stay the same"
[148] A="Government financial"
    B:Z  =B132*B$34   <- as written in B148  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[149] A="Government in-kind"
    B:Z  =B133*B$34   <- as written in B149  fmt #,##0
        values: B=-494.9432432, C=-2944.2144, D=-1790.769413, E=-257.3188181, F=-856.0977654, G=-2662.202328, H=-2087.581013, I=-1130.967932, J=-1325.28486, K=-273.9302487, L=-1518.796143, M=-1979.622001, N=-2762.459925, O=-2350.129214, P=-3409.860314, Q=-3429.071075, R=-795.2682134, S=-690.3422909, T=-3912.364134, U=-2023.319098, V=-1167.61523, W=-4245.105637, X=-2682.461264, Y=-4245.105637, Z=-34.58616985
[150] A="Donated drugs"
    B:Z  =B134*B$34   <- as written in B150  fmt #,##0
        values: B=-167.6729124, C=-2662.264652, D=-1085.041513, E=-213.4810408, F=-665.1651344, G=-2068.460217, H=-1621.994778, I=-878.7319243, J=-1029.710995, K=-212.8364984, L=-1180.064102, M=-1999.816125, N=-3318.468521, O=-2823.146771, P=-4096.173129, Q=-4119.250498, R=-789.84687, S=-557.4948915, T=-3576.376823, U=-1849.559826, V=-1067.34238, W=-3880.54304, X=-2452.095962, Y=-3880.54304, Z=-4.031755934
[152] A="Scenario 4: Distributions would go unfunded"
[153] A="Government financial"
    B:Z  =B137*B$34   <- as written in B153  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[154] A="Government in-kind"
    B:Z  =B138*B$34   <- as written in B154  fmt #,##0
        values: B=-494.9432432, C=-2944.2144, D=-1790.769413, E=-257.3188181, F=-856.0977654, G=-2662.202328, H=-2087.581013, I=-1130.967932, J=-1325.28486, K=-273.9302487, L=-1518.796143, M=-1979.622001, N=-2762.459925, O=-2350.129214, P=-3409.860314, Q=-3429.071075, R=-795.2682134, S=-690.3422909, T=-3912.364134, U=-2023.319098, V=-1167.61523, W=-4245.105637, X=-2682.461264, Y=-4245.105637, Z=-34.58616985
[155] A="Donated drugs"
    B:Z  =B139*B$34   <- as written in B155  fmt #,##0
        values: B=-167.6729124, C=-2662.264652, D=-1085.041513, E=-213.4810408, F=-665.1651344, G=-2068.460217, H=-1621.994778, I=-878.7319243, J=-1029.710995, K=-212.8364984, L=-1180.064102, M=-1999.816125, N=-3318.468521, O=-2823.146771, P=-4096.173129, Q=-4119.250498, R=-789.84687, S=-557.4948915, T=-3576.376823, U=-1849.559826, V=-1067.34238, W=-3880.54304, X=-2452.095962, Y=-3880.54304, Z=-4.031755934
[158] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[159] A="Scenario 1: Government costs would replace philanthropic costs"
[160] A="Government financial"
    B:Z  =-B127*B111   <- as written in B160  fmt #,##0
        values: B=-357.8712176, C=-357.8712176, D=-357.8712176, E=-357.8712176, F=-357.8712176, G=-357.8712176, H=-357.8712176, I=-357.8712176, J=-357.8712176, K=-357.8712176, L=-357.8712176, M=-357.8712176, N=-357.8712176, O=-357.8712176, P=-357.8712176, Q=-357.8712176, R=-357.8712176, S=-357.8712176, T=-357.8712176, U=-357.8712176, V=-357.8712176, W=-357.8712176, X=-357.8712176, Y=-357.8712176, Z=-357.8712176
[161] A="Government in-kind"
    B:Z  =-B128*B112   <- as written in B161  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[162] A="Donated drugs"
    B:Z  =-B129*B113   <- as written in B162  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[164] A="Scenario 3: Government financial costs would stay the same"
[165] A="Government financial"
    B:Z  =-B132*B111   <- as written in B165  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[166] A="Government in-kind"
    B:Z  =-B133*B112   <- as written in B166  fmt #,##0
        values: B=179.4235211, C=250.4176652, D=207.170296, E=237.9942353, F=229.941156, G=229.941156, H=229.941156, I=229.941156, J=229.941156, K=229.941156, L=229.941156, M=270.4727324, N=316.1238028, O=316.1238028, P=316.1238028, Q=316.1238028, R=267.0381141, S=234.5511705, T=252.1619755, U=252.1619755, V=252.1619755, W=252.1619755, X=252.1619755, Y=252.1619755, Z=161.438719
[167] A="Donated drugs"
    B:Z  =-B134*B113   <- as written in B167  fmt #,##0
        values: B=73.66572191, C=274.4260416, D=152.1292552, E=239.2945275, F=216.5216808, G=216.5216808, H=216.5216808, I=216.5216808, J=216.5216808, K=216.5216808, L=216.5216808, M=331.1386305, N=460.2327072, O=460.2327072, P=460.2327072, Q=460.2327072, R=321.4260677, S=229.5580796, T=279.358678, U=279.358678, V=279.358678, W=279.358678, X=279.358678, Y=279.358678, Z=22.80751832
[169] A="Scenario 4: Distributions would go unfunded"
[170] A="Government financial"
    B:Z  =-B137*B111   <- as written in B170  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[171] A="Government in-kind"
    B:Z  =-B138*B112   <- as written in B171  fmt #,##0
        values: B=179.4235211, C=250.4176652, D=207.170296, E=237.9942353, F=229.941156, G=229.941156, H=229.941156, I=229.941156, J=229.941156, K=229.941156, L=229.941156, M=270.4727324, N=316.1238028, O=316.1238028, P=316.1238028, Q=316.1238028, R=267.0381141, S=234.5511705, T=252.1619755, U=252.1619755, V=252.1619755, W=252.1619755, X=252.1619755, Y=252.1619755, Z=161.438719
[172] A="Donated drugs"
    B:Z  =-B139*B113   <- as written in B172  fmt #,##0
        values: B=73.66572191, C=274.4260416, D=152.1292552, E=239.2945275, F=216.5216808, G=216.5216808, H=216.5216808, I=216.5216808, J=216.5216808, K=216.5216808, L=216.5216808, M=331.1386305, N=460.2327072, O=460.2327072, P=460.2327072, Q=460.2327072, R=321.4260677, S=229.5580796, T=279.358678, U=279.358678, V=279.358678, W=279.358678, X=279.358678, Y=279.358678, Z=22.80751832
[175] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[176] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Z  =sum(B143:B145,B160:B162)   <- as written in B176  fmt #,##0
        values: B=629.3234374, C=3849.697731, D=2735.549232, E=29.0583173, F=974.5251006, G=3785.473997, H=2891.156367, I=1402.322034, J=1704.749127, K=68.46286423, L=2005.922347, M=2261.430659, N=2769.400086, O=2302.616843, P=3502.296387, Q=3524.044127, R=707.9077438, S=695.4325698, T=5194.601605, U=2513.646851, V=1299.221939, W=5666.832229, X=3449.109104, Y=5666.832229, Z=-281.2019105
[177] A="Scenario 3: Government financial costs would stay the same"
    B:Z  =sum(B148:B150,B165:B167)   <- as written in B177  fmt #,##0
        values: B=-409.5269125, C=-5081.635346, D=-2516.511375, E=6.48890389, F=-1074.800063, G=-4284.199708, H=-3263.112954, I=-1563.23702, J=-1908.533018, K=-40.30391026, L=-2252.397408, M=-3377.826762, N=-5304.571936, O=-4396.919474, P=-6729.676934, Q=-6771.965063, R=-996.6509017, S=-783.7279323, T=-6957.220303, U=-3341.35827, V=-1703.436956, W=-7594.128024, X=-4603.036572, Y=-7594.128024, Z=145.6283115
[178] A="Scenario 4: Distributions would go unfunded"
    B:Z  =sum(B153:B155,B170:B172)   <- as written in B178  fmt #,##0
        values: B=-409.5269125, C=-5081.635346, D=-2516.511375, E=6.48890389, F=-1074.800063, G=-4284.199708, H=-3263.112954, I=-1563.23702, J=-1908.533018, K=-40.30391026, L=-2252.397408, M=-3377.826762, N=-5304.571936, O=-4396.919474, P=-6729.676934, Q=-6771.965063, R=-996.6509017, S=-783.7279323, T=-6957.220303, U=-3341.35827, V=-1703.436956, W=-7594.128024, X=-4603.036572, Y=-7594.128024, Z=145.6283115
[180] A="Net units of value created by philanthropic spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Z  =B$7*B$85-B176   <- as written in B181  fmt #,##0
        values: B=388.5236116, C=488.5162334, D=453.9219225, E=369.8853796, F=399.2421232, G=486.5220865, H=458.7535241, I=412.525218, J=421.9155793, K=371.1088908, L=431.2670078, M=439.2005408, N=454.9729915, O=440.4793719, P=477.7294217, Q=478.404689, R=390.9636543, S=390.5763002, T=530.2754987, U=447.0318536, V=409.3239601, W=544.9382596, X=476.0779566, Y=544.9382596, Z=360.2517996
[182] A="Scenario 3: Government financial costs would stay the same"
    B:Z  =B$7*B$85-B177   <- as written in B182  fmt #,##0
        values: B=1427.373962, C=9419.84931, D=5705.982529, E=392.454793, F=2448.567287, G=8556.195792, H=6613.022845, I=3378.084272, J=4035.197724, K=479.8756653, L=4689.586763, M=6078.457962, N=8528.945013, O=7140.015689, P=10709.70274, Q=10774.41388, R=2095.5223, S=1869.736802, T=12682.09741, U=6302.036975, V=3411.982855, W=13805.89851, X=8528.223633, Y=13805.89851, Z=-66.57842248
[183] A="Scenario 4: Distributions would go unfunded"
    B:Z  =B$7*B$85-B178   <- as written in B183  fmt #,##0
        values: B=1427.373962, C=9419.84931, D=5705.982529, E=392.454793, F=2448.567287, G=8556.195792, H=6613.022845, I=3378.084272, J=4035.197724, K=479.8756653, L=4689.586763, M=6078.457962, N=8528.945013, O=7140.015689, P=10709.70274, Q=10774.41388, R=2095.5223, S=1869.736802, T=12682.09741, U=6302.036975, V=3411.982855, W=13805.89851, X=8528.223633, Y=13805.89851, Z=-66.57842248
[184] A="Overall"
    B:Z  =SUMPRODUCT(B181:B183,B116:B118)   <- as written in B184  fmt #,##0
        values: B=1219.603892, C=7633.582694, D=4655.570408, E=387.9409104, F=2038.702254, G=6942.261051, H=5382.168981, I=2784.972461, J=3312.541295, K=458.1223104, L=3837.922812, M=4950.606478, N=6914.150609, O=5800.108426, P=8663.308078, Q=8715.21204, R=1754.610571, S=1573.904702, T=10251.73303, U=5131.035951, V=2811.451076, W=11153.70646, X=6917.794498, Y=11153.70646, Z=18.78762192
[186] A="Results after leverage / funging"
[188] A="Total units of value generated, after accounting for leverage/funging"
    B:Z  =B184   <- as written in B188  fmt #,##0
        values: B=1219.603892, C=7633.582694, D=4655.570408, E=387.9409104, F=2038.702254, G=6942.261051, H=5382.168981, I=2784.972461, J=3312.541295, K=458.1223104, L=3837.922812, M=4950.606478, N=6914.150609, O=5800.108426, P=8663.308078, Q=8715.21204, R=1754.610571, S=1573.904702, T=10251.73303, U=5131.035951, V=2811.451076, W=11153.70646, X=6917.794498, Y=11153.70646, Z=18.78762192
[189] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:Z  =B188/B100   <- as written in B189  fmt 0.000
        values: B=0.01219603892, C=0.07633582694, D=0.04655570408, E=0.003879409104, F=0.02038702254, G=0.06942261051, H=0.05382168981, I=0.02784972461, J=0.03312541295, K=0.004581223104, L=0.03837922812, M=0.04950606478, N=0.06914150609, O=0.05800108426, P=0.08663308078, Q=0.0871521204, R=0.01754610571, S=0.01573904702, T=0.1025173303, U=0.05131035951, V=0.02811451076, W=0.1115370646, X=0.06917794498, Y=0.1115370646, Z=0.0001878762192
[191] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:Z  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=3.635688037, C=22.75601568, D=13.87844181, E=1.156467388, F=6.077453055, G=20.69515818, H=16.04446125, I=8.302114424, J=9.874818244, K=1.365680952, L=11.44100158, M=14.75795615, N=20.61135983, O=17.29035547, P=25.82566828, Q=25.98039607, R=5.230564371, S=4.69187294, T=30.56082666, U=15.29582363, V=8.381048237, W=33.24964559, X=20.62222241, Y=33.24964559, Z=0.05600665326
[192] A="% change in cost-effectiveness from leverage and funging"
    B:Z  =(B191-B87)/B87   <- as written in B192  fmt 0%
        values: B=0.1982192145, C=0.7596141541, D=0.4596684473, E=-0.02757979799, F=0.4840230709, G=0.625062597, H=0.6066608224, I=0.5345492345, J=0.5576227347, K=0.04220142707, L=0.574733126, M=0.8331294099, N=1.144339518, O=1.114438565, P=1.176696458, Q=1.177469954, R=0.5967387756, S=0.4492558444, T=0.7907341658, U=0.7330607141, V=0.6455227091, W=0.7955760733, X=0.7624114191, Y=0.7955760733, Z=-0.7623320899
```
