# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Senegal" | C="Chad" | D="DRC" | E="West, Cameroon" | F="North, Cameroon" | G="Far-North, Cameroon" | H="East, Cameroon" | I="Adamoua, Cameroon" | J="Littoral, Cameroon" | K="South, Cameroon" | L="Benue State" [note] | M="Kebbi State" [note] | N="Kogi State" [note] | O="Kwara State" [note] | P="Sokoto State" [note] | Q="Taraba State" [note] | R="Yobe State" [note] | S="Kaduna State" [note] | T="Kano State" [note] | U="Katsina State" [note] | V="Niger State" [note] | W="Adamawa State" [note] | X="Zamfara State" [note] | Y="Guinea-Bissau"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by Sightsavers" [note]
    B:Y  entered values: B=0.6005372, C=0.5120349, D=0.4411934, E=0.4319444, F=0.4319444, G=0.4319444, H=0.4319444, I=0.4319444, J=0.4319444, K=0.4319444, L=0.3939262, M=0.269998, N=0.269998, O=0.269998, P=0.269998, Q=0.3996872, R=0.4043454, S=0.2880241, T=0.2880241, U=0.2880241, V=0.2880241, W=0.2880241, X=0.2880241, Y=0.6161361  fmt 0%
[8] A="Percentage of total costs covered by domestic governments" [note]
    B:Y  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3  fmt 0%
[9] A="Percentage of total costs covered by drug donations" [note]
    B:Y  entered values: B=0.0994628, C=0.1879651, D=0.2588066, E=0.2680556, F=0.2680556, G=0.2680556, H=0.2680556, I=0.2680556, J=0.2680556, K=0.2680556, L=0.3060738, M=0.430002, N=0.430002, O=0.430002, P=0.430002, Q=0.3003128, R=0.2956546, S=0.4119759, T=0.4119759, U=0.4119759, V=0.4119759, W=0.4119759, X=0.4119759, Y=0.0838639  fmt 0%
[11] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[13] A="Donation to Sightsavers (arbitrary size)" [note]
    B:Y  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000  fmt "$"#,##0
[14] A="Total amount spent on the program by all contributors" [note]
    B:Y  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=166517.5779, C=195299.1876, D=226657.969, E=231511.2778, F=231511.2778, G=231511.2778, H=231511.2778, I=231511.2778, J=231511.2778, K=231511.2778, L=253854.656, M=370373.1139, N=370373.1139, O=370373.1139, P=370373.1139, Q=250195.653, R=247313.3118, S=347193.1689, T=347193.1689, U=347193.1689, V=347193.1689, W=347193.1689, X=347193.1689, Y=162301.8031
[15] A="Proportion of deworming going to children — Sightsavers" [note]
    B:Y  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1  fmt 0%
[16] A="Worm burden adjustment — Sightsavers" [note]
    B,D:Y  entered values: B=0.05022112906, D=0.01651459477, E=0.0606915592, F=0.1185850001, G=0.09297904844, H=0.04959218249, I=0.05869907264, J=0.0119324686, K=0.06459160102, L=0.08185707093, M=0.1273786107, N=0.0285248432, O=0.106079314, P=0.10668042, Q=0.03787270943, R=0.07566329991, S=0.1488656808, T=0.06499427137, U=0.03920590313, V=0.205235143, W=0.1108010196, X=0.1879291299, Y=0.01368061459  fmt 0.0%
    C  =average(0.20523514303046,0.185453027518201)   <- as written in C16  fmt 0.0%
        values: C=0.1953440853
[17] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:Y  ='Deworm the World'!$B$25   <- as written in B17  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943, P=0.2291896943, Q=0.2291896943, R=0.2291896943, S=0.2291896943, T=0.2291896943, U=0.2291896943, V=0.2291896943, W=0.2291896943, X=0.2291896943, Y=0.2291896943
[18] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B:Y  =B16*B15*B17   <- as written in B18  fmt #,##0.00000
        values: B=0.01151016521, C=0.04477085118, D=0.003784974927, E=0.0139098799, F=0.02717845991, G=0.02130983968, H=0.01136601714, I=0.01345322251, J=0.00273479883, K=0.01480372929, L=0.01876079706, M=0.02919386483, N=0.006537600091, O=0.02431228555, P=0.02445005284, Q=0.008680034694, R=0.01734124857, S=0.03411847986, T=0.01489601718, U=0.008985588952, V=0.04703777968, W=0.0253944518, X=0.04307141983, Y=0.003135455876
[19] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:Y  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A19,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B19  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041, V=1.442695041, W=1.442695041, X=1.442695041, Y=1.442695041
[20] A="Units of value from each year of deworming — Sightsavers"
    B:Y  =(B18*B19)   <- as written in B20  fmt #,##0.0000
        values: B=0.01660565828, C=0.06459068497, D=0.005460564557, E=0.02006771475, F=0.03921022934, G=0.03074360004, H=0.01639769657, I=0.0194088974, J=0.00394548071, K=0.02135726683, L=0.02706610888, M=0.04211784402, N=0.009431763231, O=0.03507521379, P=0.03527396998, Q=0.01252264301, R=0.02501813332, S=0.04922256169, T=0.02149041012, U=0.01296346462, V=0.06786117148, W=0.03663644968, X=0.06213892379, Y=0.004523506643
[21] A="Cost per person dewormed (per year) — Sightsavers" [note]
    B:Y  entered values: B=1.51355, C=1.72355, D=1.16389, E=0.79596, F=0.79596, G=0.79596, H=0.79596, I=0.79596, J=0.79596, K=0.79596, L=0.95358, M=0.67989, N=0.67989, O=0.67989, P=0.67989, Q=0.98315, R=1.08304, S=0.84636, T=0.84636, U=0.84636, V=0.84636, W=0.84636, X=0.84636, Y=3.42869  fmt "$"#,##0.00
[22] A="Total number of children dewormed (per year)"
    B:Y  =B14/B21   <- as written in B22  fmt #,##0
        values: B=110017.8903, C=113312.1683, D=194741.7445, E=290857.9298, F=290857.9298, G=290857.9298, H=290857.9298, I=290857.9298, J=290857.9298, K=290857.9298, L=266212.2276, M=544754.466, N=544754.466, O=544754.466, P=544754.466, Q=254483.7034, R=228351.0414, S=410219.2553, T=410219.2553, U=410219.2553, V=410219.2553, W=410219.2553, X=410219.2553, Y=47336.38886
[24] A="Intuition check"
[26] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B:Y  =product('Deworm the World'!$B$11:$B$12,B16)   <- as written in B26  fmt 0.00%
        values: B=0.0058758721, C=0.02285525798, D=0.001932207588, E=0.007100912426, F=0.01387444501, G=0.01087854867, H=0.005802285352, I=0.006867791499, J=0.001396098826, K=0.007557217319, L=0.009577277299, M=0.01490329745, N=0.003337406654, O=0.01241127974, P=0.01248160914, Q=0.004431107003, R=0.008852606089, S=0.01741728465, T=0.00760432975, U=0.004587090666, V=0.02401251173, W=0.01296371929, X=0.0219877082, Y=0.001600631907
[28] A="Initial results"
[30]
    A:Y  =A18   <- as written in A30  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01151016521, C=0.04477085118, D=0.003784974927, E=0.0139098799, F=0.02717845991, G=0.02130983968, H=0.01136601714, I=0.01345322251, J=0.00273479883, K=0.01480372929, L=0.01876079706, M=0.02919386483, N=0.006537600091, O=0.02431228555, P=0.02445005284, Q=0.008680034694, R=0.01734124857, S=0.03411847986, T=0.01489601718, U=0.008985588952, V=0.04703777968, W=0.0253944518, X=0.04307141983, Y=0.003135455876
[31]
    A:Y  =A19   <- as written in A31  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041, V=1.442695041, W=1.442695041, X=1.442695041, Y=1.442695041
[32]
    A:Y  =A22   <- as written in A32
        values: A=Total number of children dewormed (per y…, B=110017.8903, C=113312.1683, D=194741.7445, E=290857.9298, F=290857.9298, G=290857.9298, H=290857.9298, I=290857.9298, J=290857.9298, K=290857.9298, L=266212.2276, M=544754.466, N=544754.466, O=544754.466, P=544754.466, Q=254483.7034, R=228351.0414, S=410219.2553, T=410219.2553, U=410219.2553, V=410219.2553, W=410219.2553, X=410219.2553, Y=47336.38886
[33] A="Total units of value generated"
    B:Y  =product(B30:B32)   <- as written in B33  fmt #,##0
        values: B=1826.919491, C=7318.910564, D=1063.399868, E=5836.853968, F=11404.60613, G=8942.019862, H=4769.400078, I=5645.231719, J=1147.574352, K=6211.930418, L=7205.329139, M=22943.88363, N=5137.995142, O=19107.37936, P=19215.65268, Q=3186.808569, R=5712.916796, S=20192.0426, T=8815.780035, U=5317.862803, V=27837.95923, W=15028.9771, X=25490.58304, Y=214.1264695
[34] A="Units of value generated per dollar spent"
    B:Y  =B33/B14   <- as written in B34  fmt #,##0.00
        values: B=0.01097133116, C=0.03747537639, D=0.004691650033, E=0.02521196385, F=0.04926155753, G=0.03862455404, H=0.02060115655, I=0.02438426228, J=0.004956883148, K=0.02683208557, L=0.02838367927, M=0.06194802691, N=0.01387248412, O=0.05158954212, P=0.05188187792, Q=0.01273726594, R=0.02309991627, S=0.05815794897, T=0.0253915711, U=0.01531672648, V=0.08018003153, W=0.04328707604, X=0.07341902239, Y=0.001319310478
[36] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:Y  =B34/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B36  fmt #,##0.0
        values: B=3.270597751, C=11.17155976, D=1.398599662, E=7.51578738, F=14.68506756, G=11.51413422, H=6.141287261, I=7.269046226, J=1.477666715, K=7.998752153, L=8.461288448, M=18.46695488, N=4.135443067, O=15.37904909, P=15.46619556, Q=3.79702998, R=6.886177539, S=17.33711747, T=7.569329022, U=4.565977495, V=23.90198846, W=12.9040507, X=21.88650457, Y=0.3932917364
[38] A="Supplemental charity-level adjustments — Sightsavers" [note]
[40] A="Risk of wastage"
[41] A="Double treatment" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[42] A="Ineffective goods" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[43] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[44] A="Total adjustment for risk of wastage"
    B:Y  =SUM(B41:B43)   <- as written in B44  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[46] A="Quality of monitoring and evaluation"
[47] A="Misappropriation without monitoring results" [note]
    B:Y  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1  fmt 0%
[48] A="False monitoring results" [note]
    B:Y  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05  fmt 0%
[49] A="Total adjustment for quality of monitoring and evaluation"
    B:Y  =sum(B46:B48)   <- as written in B49  fmt 0%
        values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15
[51] A="Confidence in funds being used for intended purpose"
[52] A="Change of priorities" [note]
    B:Y  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02, S=0.02, T=0.02, U=0.02, V=0.02, W=0.02, X=0.02, Y=0.02  fmt 0%
[53] A="Non-funding bottlenecks" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[54] A="Within-org fungibility" [note]
    B:Y  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05  fmt 0%
[55] A="Total adjustment for confidence in funds being used for intended purpose"
    B:Y  =sum(B52:B54)   <- as written in B55  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07, O=0.07, P=0.07, Q=0.07, R=0.07, S=0.07, T=0.07, U=0.07, V=0.07, W=0.07, X=0.07, Y=0.07
[57] A="Total adjustment factor"
    B:Y  =1-sum(B44,B49,B55)   <- as written in B57  fmt 0%
        values: B=0.78, C=0.78, D=0.78, E=0.78, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.78, N=0.78, O=0.78, P=0.78, Q=0.78, R=0.78, S=0.78, T=0.78, U=0.78, V=0.78, W=0.78, X=0.78, Y=0.78
[59] A="Results after supplemental charity-level adjustments"
[60] A="Total units of value generated"
    B:Y  =B33*B57   <- as written in B60  fmt 0
        values: B=1424.997203, C=5708.75024, D=829.451897, E=4552.746095, F=8895.592784, G=6974.775493, H=3720.132061, I=4403.280741, J=895.1079943, K=4845.305726, L=5620.156728, M=17896.22923, N=4007.636211, O=14903.7559, P=14988.20909, Q=2485.710684, R=4456.075101, S=15749.79323, T=6876.308428, U=4147.932986, V=21713.6082, W=11722.60214, X=19882.65477, Y=167.0186462
[61] A="Units of value per dollar spent"
    B:Y  =B60/B14   <- as written in B61  fmt #,##0.00
        values: B=0.008557638304, C=0.02923079358, D=0.003659487026, E=0.0196653318, F=0.03842401488, G=0.03012715215, H=0.01606890211, I=0.01901972458, J=0.003866368855, K=0.02092902675, L=0.02213926983, M=0.04831946099, N=0.01082053762, O=0.04023984286, P=0.04046786478, Q=0.009935067433, R=0.01801793469, S=0.0453632002, T=0.01980542546, U=0.01194704665, V=0.06254042459, W=0.03376391931, X=0.05726683746, Y=0.001029062173
[62] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:Y  =B61/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B62  fmt #,##0.0
        values: B=2.551066246, C=8.713816616, D=1.090907736, E=5.862314156, F=11.4543527, G=8.981024695, H=4.790204063, I=5.669856056, J=1.152580038, K=6.239026679, L=6.599804989, M=14.40422481, N=3.225645592, O=11.99565829, P=12.06363254, Q=2.961683385, R=5.371218481, S=13.52295163, T=5.904076637, U=3.561462446, V=18.643551, W=10.06515955, X=17.07147356, Y=0.3067675544
[64] A="Supplemental intervention-level adjustments — Deworming" [note]
[65] A="Outcomes included in our core model (above)"
[66]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A66; the stored result is all the export keeps
        values: A=Developmental effects
[68] A="Supplemental intervention-level adjustments"
[69]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A69; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:Y  =iferror(if(isblank($A69),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A69)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B69  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008, R=0.008, S=0.008, T=0.008, U=0.008, V=0.008, W=0.008, X=0.008, Y=0.008
[70] A="HIV reduction"
    B:Y  =iferror(if(isblank($A70),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A70)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B70  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06, V=0.06, W=0.06, X=0.06, Y=0.06
[71] A="Possible increases in diseases of affluence (harms of deworming)"
    B:Y  =iferror(if(isblank($A71),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A71)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B71  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025, S=-0.025, T=-0.025, U=-0.025, V=-0.025, W=-0.025, X=-0.025, Y=-0.025
[72] A="Averted mortality"
    B:Y  =iferror(if(isblank($A72),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A72)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B72  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035, R=0.035, S=0.035, T=0.035, U=0.035, V=0.035, W=0.035, X=0.035, Y=0.035
[73] A="Short-term anemia effects"
    B:Y  =iferror(if(isblank($A73),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A73)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B73  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09, S=0.09, T=0.09, U=0.09, V=0.09, W=0.09, X=0.09, Y=0.09
[74] A="Investment of income increases"
    B:Y  =iferror(if(isblank($A74),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A74)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1
[75] A="Non-income long-run benefits of deworming"
    B:Y  =iferror(if(isblank($A75),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A75)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04, V=0.04, W=0.04, X=0.04, Y=0.04
[76] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B:Y  =iferror(if(isblank($A76),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A76)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  fmt 0%
        values: B=0.14, C=0.14, D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14, S=0.14, T=0.14, U=0.14, V=0.14, W=0.14, X=0.14, Y=0.14
[77] A="Drug resistance"
    B:Y  =iferror(if(isblank($A77),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A77)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04
[78] A="Unprogrammed deworming"
    B:Y  =iferror(if(isblank($A78),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A78)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14
[79] A="Marginal funding goes to lower priority areas"
    B:Y  =iferror(if(isblank($A79),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A79)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025, S=-0.025, T=-0.025, U=-0.025, V=-0.025, W=-0.025, X=-0.025, Y=-0.025
[80] A="General equilibrium effects"
    B:Y  =iferror(if(isblank($A80),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A80)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03, R=-0.03, S=-0.03, T=-0.03, U=-0.03, V=-0.03, W=-0.03, X=-0.03, Y=-0.03
[81]
    B:Y  =iferror(if(isblank($A81),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A81)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=, V=, W=, X=, Y=
[82] A="Total adjustment factor"
    B:Y  =1+sum(B68:B81)   <- as written in B82  fmt 0%
        values: B=1.213, C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213, P=1.213, Q=1.213, R=1.213, S=1.213, T=1.213, U=1.213, V=1.213, W=1.213, X=1.213, Y=1.213
[84] A="Results after supplemental intervention-level adjustments"
[85] A="Total units of value generated"
    B:Y  =B60*B82   <- as written in B85  fmt #,##0
        values: B=1728.521607, C=6924.714041, D=1006.125151, E=5522.481013, F=10790.35405, G=8460.402673, H=4512.52019, I=5341.179538, J=1085.765997, K=5877.355846, L=6817.250111, M=21708.12605, N=4861.262724, O=18078.25591, P=18180.69763, Q=3015.16706, R=5405.219098, S=19104.49919, T=8340.962123, U=5031.442712, V=26338.60674, W=14219.5164, X=24117.66024, Y=202.5936178
[86] A="Units of value generated per dollar spent"
    B:Y  =B85/B14   <- as written in B86  fmt #,##0.00
        values: B=0.01038041526, C=0.03545695262, D=0.004438957762, E=0.02385404748, F=0.04660833005, G=0.03654423556, H=0.01949157826, I=0.02307092591, J=0.004689905421, K=0.02538690944, L=0.02685493431, M=0.05861150618, N=0.01312531213, O=0.04881092938, P=0.04908751998, Q=0.0120512368, R=0.02185575478, S=0.05502556184, T=0.02402398109, U=0.01449176759, V=0.07586153503, W=0.04095563412, X=0.06946467384, Y=0.001248252416
[87] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:Y  =B86/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B87  fmt #,##0.0
        values: B=3.094443356, C=10.56985955, D=1.323271084, E=7.110987071, F=13.89412982, G=10.89398295, H=5.810517529, I=6.877535396, J=1.398079586, K=7.567939362, L=8.005563452, M=17.47232469, N=3.912708103, O=14.5507335, P=14.63318627, Q=3.592521945, R=6.515288017, S=16.40334032, T=7.161644961, U=4.320053947, V=22.61462736, W=12.20903853, X=20.70769743, Y=0.3721090435
[89] A="Leverage/Funging adjustment" [note]
[91] A="Cost per child dewormed breakdown"
[92] A="Philanthropic actors"
    B:Y  =B7*B21   <- as written in B92  fmt "$"#,##0.00
        values: B=0.9089430791, C=0.8825177519, D=0.5135005863, E=0.3438104646, F=0.3438104646, G=0.3438104646, H=0.3438104646, I=0.3438104646, J=0.3438104646, K=0.3438104646, L=0.3756401458, M=0.1835689402, N=0.1835689402, O=0.1835689402, P=0.1835689402, Q=0.3929524707, R=0.437922242, S=0.2437720773, T=0.2437720773, U=0.2437720773, V=0.2437720773, W=0.2437720773, X=0.2437720773, Y=2.112539685
[93] A="Government financial costs"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0.00
[94] A="Government in-kind costs"
    B:Y  =B8*B21   <- as written in B94  fmt "$"#,##0.00
        values: B=0.454065, C=0.517065, D=0.349167, E=0.238788, F=0.238788, G=0.238788, H=0.238788, I=0.238788, J=0.238788, K=0.238788, L=0.286074, M=0.203967, N=0.203967, O=0.203967, P=0.203967, Q=0.294945, R=0.324912, S=0.253908, T=0.253908, U=0.253908, V=0.253908, W=0.253908, X=0.253908, Y=1.028607
[95] A="Donated drug costs"
    B:Y  =B9*B21   <- as written in B95  fmt "$"#,##0.00
        values: B=0.1505419209, C=0.3239672481, D=0.3012224137, E=0.2133615354, F=0.2133615354, G=0.2133615354, H=0.2133615354, I=0.2133615354, J=0.2133615354, K=0.2133615354, L=0.2918658542, M=0.2923540598, N=0.2923540598, O=0.2923540598, P=0.2923540598, Q=0.2952525293, R=0.320205758, S=0.3486799227, T=0.3486799227, U=0.3486799227, V=0.3486799227, W=0.3486799227, X=0.3486799227, Y=0.2875433153
[96] A="Total costs"
    B:Y  =sum(B92:B95)   <- as written in B96  fmt "$"#,##0.00
        values: B=1.51355, C=1.72355, D=1.16389, E=0.79596, F=0.79596, G=0.79596, H=0.79596, I=0.79596, J=0.79596, K=0.79596, L=0.95358, M=0.67989, N=0.67989, O=0.67989, P=0.67989, Q=0.98315, R=1.08304, S=0.84636, T=0.84636, U=0.84636, V=0.84636, W=0.84636, X=0.84636, Y=3.42869
[97] A="CHECKSUM"
    B:Y  =(B96-B21)/B96   <- as written in B97  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[99] A="Total expenditure attributable to different actors:"
[100] A="Philanthropic actors"
    B:Y  =B13   <- as written in B100  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[101] A="Government financial costs"
    B:Y  =(B93/B92)*B100   <- as written in B101  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[102] A="Government in-kind costs"
    B:Y  =(B94/B92)*B100   <- as written in B102  fmt "$"#,##0
        values: B=49955.27338, C=58589.75628, D=67997.39071, E=69453.38335, F=69453.38335, G=69453.38335, H=69453.38335, I=69453.38335, J=69453.38335, K=69453.38335, L=76156.39681, M=111111.9342, N=111111.9342, O=111111.9342, P=111111.9342, Q=75058.6959, R=74193.99355, S=104157.9507, T=104157.9507, U=104157.9507, V=104157.9507, W=104157.9507, X=104157.9507, Y=48690.54094
[103] A="Donated drug costs"
    B:Y  =(B95/B92)*B100   <- as written in B103  fmt "$"#,##0
        values: B=16562.30455, C=36709.43133, D=58660.57833, E=62057.89449, F=62057.89449, G=62057.89449, H=62057.89449, I=62057.89449, J=62057.89449, K=62057.89449, L=77698.25922, M=159261.1797, N=159261.1797, O=159261.1797, P=159261.1797, Q=75136.9571, R=73119.31829, S=143035.2182, T=143035.2182, U=143035.2182, V=143035.2182, W=143035.2182, X=143035.2182, Y=13611.26219
[104] A="Total expenditure"
    B:Y  =sum(B100:B103)   <- as written in B104  fmt "$"#,##0
        values: B=166517.5779, C=195299.1876, D=226657.969, E=231511.2778, F=231511.2778, G=231511.2778, H=231511.2778, I=231511.2778, J=231511.2778, K=231511.2778, L=253854.656, M=370373.1139, N=370373.1139, O=370373.1139, P=370373.1139, Q=250195.653, R=247313.3118, S=347193.1689, T=347193.1689, U=347193.1689, V=347193.1689, W=347193.1689, X=347193.1689, Y=162301.8031
[106] A="Upstream / downstream expenditure"
[107] A="Expenditure causally upstream of our donation" [note]
    B:Y  =B100+B101   <- as written in B107  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[108] A="Expenditure causally downstream of our donation" [note]
    B:Y  =B102+B103   <- as written in B108  fmt "$"#,##0
        values: B=66517.57793, C=95299.18761, D=126657.969, E=131511.2778, F=131511.2778, G=131511.2778, H=131511.2778, I=131511.2778, J=131511.2778, K=131511.2778, L=153854.656, M=270373.1139, N=270373.1139, O=270373.1139, P=270373.1139, Q=150195.653, R=147313.3118, S=247193.1689, T=247193.1689, U=247193.1689, V=247193.1689, W=247193.1689, X=247193.1689, Y=62301.80312
[110] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[111] A="Domestic government financial costs"
    B:Y  ='Value of counterfactual spendin'!$B$41   <- as written in B111  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176, Q=0.003578712176, R=0.003578712176, S=0.003578712176, T=0.003578712176, U=0.003578712176, V=0.003578712176, W=0.003578712176, X=0.003578712176, Y=0.003578712176
[112] A="Domestic government in-kind costs"
    B:Y  ='Value of counterfactual spendin'!$B$41   <- as written in B112  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176, Q=0.003578712176, R=0.003578712176, S=0.003578712176, T=0.003578712176, U=0.003578712176, V=0.003578712176, W=0.003578712176, X=0.003578712176, Y=0.003578712176
[113] A="Donated drug costs"
    B:Y  ='Value of counterfactual spendin'!$B$43   <- as written in B113  fmt 0.000
        values: B=0.004599730719, C=0.004599730719, D=0.004599730719, E=0.004599730719, F=0.004599730719, G=0.004599730719, H=0.004599730719, I=0.004599730719, J=0.004599730719, K=0.004599730719, L=0.004599730719, M=0.004599730719, N=0.004599730719, O=0.004599730719, P=0.004599730719, Q=0.004599730719, R=0.004599730719, S=0.004599730719, T=0.004599730719, U=0.004599730719, V=0.004599730719, W=0.004599730719, X=0.004599730719, Y=0.004599730719
[115] A="Probability of scenarios in absence of philanthropic spending"
[116] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:Y  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2  fmt 0%
[117] A="Scenario 3: Government financial costs would stay the same" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[118] A="Scenario 4: Distributions would go unfunded" [note]
    B:Y  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8, S=0.8, T=0.8, U=0.8, V=0.8, W=0.8, X=0.8, Y=0.8  fmt 0%
[120] A="What fraction of the program would still happen?"
[121] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Y  =1   <- as written in B121  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1
[122] A="Scenario 3: Government financial costs would stay the same"
    B:Y  =B101/B107   <- as written in B122  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[123] A="Scenario 4: Distributions would go unfunded"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[125] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[126] A="Scenario 1: Government costs would replace philanthropic costs"
[127] A="Government financial"
    B:Y  =B100   <- as written in B127  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[128] A="Government in-kind"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[129] A="Donated drugs"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[131] A="Scenario 3: Government financial costs would stay the same"
[132] A="Government financial"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[133] A="Government in-kind" [note]
    B:Y  =(B102-B122*B102)*-1   <- as written in B133  fmt "$"#,##0
        values: B=-49955.27338, C=-58589.75628, D=-67997.39071, E=-69453.38335, F=-69453.38335, G=-69453.38335, H=-69453.38335, I=-69453.38335, J=-69453.38335, K=-69453.38335, L=-76156.39681, M=-111111.9342, N=-111111.9342, O=-111111.9342, P=-111111.9342, Q=-75058.6959, R=-74193.99355, S=-104157.9507, T=-104157.9507, U=-104157.9507, V=-104157.9507, W=-104157.9507, X=-104157.9507, Y=-48690.54094
[134] A="Donated drugs" [note]
    B:Y  =(B103-B103*B122)*-1   <- as written in B134  fmt "$"#,##0
        values: B=-16562.30455, C=-36709.43133, D=-58660.57833, E=-62057.89449, F=-62057.89449, G=-62057.89449, H=-62057.89449, I=-62057.89449, J=-62057.89449, K=-62057.89449, L=-77698.25922, M=-159261.1797, N=-159261.1797, O=-159261.1797, P=-159261.1797, Q=-75136.9571, R=-73119.31829, S=-143035.2182, T=-143035.2182, U=-143035.2182, V=-143035.2182, W=-143035.2182, X=-143035.2182, Y=-13611.26219
[136] A="Scenario 4: Distributions would go unfunded"
[137] A="Government financial"
    B:Y  =-B101   <- as written in B137  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[138] A="Government in-kind" [note]
    B:Y  =-B102   <- as written in B138  fmt "$"#,##0
        values: B=-49955.27338, C=-58589.75628, D=-67997.39071, E=-69453.38335, F=-69453.38335, G=-69453.38335, H=-69453.38335, I=-69453.38335, J=-69453.38335, K=-69453.38335, L=-76156.39681, M=-111111.9342, N=-111111.9342, O=-111111.9342, P=-111111.9342, Q=-75058.6959, R=-74193.99355, S=-104157.9507, T=-104157.9507, U=-104157.9507, V=-104157.9507, W=-104157.9507, X=-104157.9507, Y=-48690.54094
[139] A="Donated drugs" [note]
    B:Y  =-B103   <- as written in B139  fmt "$"#,##0
        values: B=-16562.30455, C=-36709.43133, D=-58660.57833, E=-62057.89449, F=-62057.89449, G=-62057.89449, H=-62057.89449, I=-62057.89449, J=-62057.89449, K=-62057.89449, L=-77698.25922, M=-159261.1797, N=-159261.1797, O=-159261.1797, P=-159261.1797, Q=-75136.9571, R=-73119.31829, S=-143035.2182, T=-143035.2182, U=-143035.2182, V=-143035.2182, W=-143035.2182, X=-143035.2182, Y=-13611.26219
[141] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[142] A="Scenario 1: Government costs would replace philanthropic costs"
[143] A="Government financial"
    B:Y  =B127*B$34   <- as written in B143  fmt #,##0
        values: B=1097.133116, C=3747.537639, D=469.1650033, E=2521.196385, F=4926.155753, G=3862.455404, H=2060.115655, I=2438.426228, J=495.6883148, K=2683.208557, L=2838.367927, M=6194.802691, N=1387.248412, O=5158.954212, P=5188.187792, Q=1273.726594, R=2309.991627, S=5815.794897, T=2539.15711, U=1531.672648, V=8018.003153, W=4328.707604, X=7341.902239, Y=131.9310478
[144] A="Government in-kind"
    B:Y  =B128*B$34   <- as written in B144  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[145] A="Donated drugs"
    B:Y  =B129*B$34   <- as written in B145  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[147] A="Scenario 3: Government financial costs would stay the same"
[148] A="Government financial"
    B:Y  =B132*B$34   <- as written in B148  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[149] A="Government in-kind"
    B:Y  =B133*B$34   <- as written in B149  fmt #,##0
        values: B=-548.0758474, C=-2195.673169, D=-319.0199604, E=-1751.05619, F=-3421.38184, G=-2682.605959, H=-1430.820023, I=-1693.569516, J=-344.2723055, K=-1863.579125, L=-2161.598742, M=-6883.165088, N=-1541.398543, O=-5732.213808, P=-5764.695804, Q=-956.0425707, R=-1713.875039, S=-6057.61278, T=-2644.734011, U=-1595.358841, V=-8351.387769, W=-4508.693131, X=-7647.174912, Y=-64.23794084
[150] A="Donated drugs"
    B:Y  =B134*B$34   <- as written in B150  fmt #,##0
        values: B=-181.710528, C=-1375.699756, D=-275.2149043, E=-1564.601392, F=-3057.06854, G=-2396.958499, H=-1278.4644, I=-1513.235975, J=-307.6137314, K=-1665.142735, L=-2205.36247, M=-9865.915847, N=-2209.348187, O=-8216.211339, P=-8262.769084, Q=-957.0394044, R=-1689.05013, S=-8318.634923, T=-3631.888914, U=-2190.831314, V=-11468.56831, W=-6191.576368, X=-10501.50589, Y=-17.95748082
[152] A="Scenario 4: Distributions would go unfunded"
[153] A="Government financial"
    B:Y  =B137*B$34   <- as written in B153  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[154] A="Government in-kind"
    B:Y  =B138*B$34   <- as written in B154  fmt #,##0
        values: B=-548.0758474, C=-2195.673169, D=-319.0199604, E=-1751.05619, F=-3421.38184, G=-2682.605959, H=-1430.820023, I=-1693.569516, J=-344.2723055, K=-1863.579125, L=-2161.598742, M=-6883.165088, N=-1541.398543, O=-5732.213808, P=-5764.695804, Q=-956.0425707, R=-1713.875039, S=-6057.61278, T=-2644.734011, U=-1595.358841, V=-8351.387769, W=-4508.693131, X=-7647.174912, Y=-64.23794084
[155] A="Donated drugs"
    B:Y  =B139*B$34   <- as written in B155  fmt #,##0
        values: B=-181.710528, C=-1375.699756, D=-275.2149043, E=-1564.601392, F=-3057.06854, G=-2396.958499, H=-1278.4644, I=-1513.235975, J=-307.6137314, K=-1665.142735, L=-2205.36247, M=-9865.915847, N=-2209.348187, O=-8216.211339, P=-8262.769084, Q=-957.0394044, R=-1689.05013, S=-8318.634923, T=-3631.888914, U=-2190.831314, V=-11468.56831, W=-6191.576368, X=-10501.50589, Y=-17.95748082
[158] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[159] A="Scenario 1: Government costs would replace philanthropic costs"
[160] A="Government financial"
    B:Y  =-B127*B111   <- as written in B160  fmt #,##0
        values: B=-357.8712176, C=-357.8712176, D=-357.8712176, E=-357.8712176, F=-357.8712176, G=-357.8712176, H=-357.8712176, I=-357.8712176, J=-357.8712176, K=-357.8712176, L=-357.8712176, M=-357.8712176, N=-357.8712176, O=-357.8712176, P=-357.8712176, Q=-357.8712176, R=-357.8712176, S=-357.8712176, T=-357.8712176, U=-357.8712176, V=-357.8712176, W=-357.8712176, X=-357.8712176, Y=-357.8712176
[161] A="Government in-kind"
    B:Y  =-B128*B112   <- as written in B161  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[162] A="Donated drugs"
    B:Y  =-B129*B113   <- as written in B162  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[164] A="Scenario 3: Government financial costs would stay the same"
[165] A="Government financial"
    B:Y  =-B132*B111   <- as written in B165  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[166] A="Government in-kind"
    B:Y  =-B133*B112   <- as written in B166  fmt #,##0
        values: B=178.7755451, C=209.6758742, D=243.3430901, E=248.5536686, F=248.5536686, G=248.5536686, H=248.5536686, I=248.5536686, J=248.5536686, K=248.5536686, L=272.5418245, M=397.6376317, N=397.6376317, O=397.6376317, P=397.6376317, Q=268.6134689, R=265.5189481, S=372.7513263, T=372.7513263, U=372.7513263, V=372.7513263, W=372.7513263, X=372.7513263, Y=174.2494317
[167] A="Donated drugs"
    B:Y  =-B134*B113   <- as written in B167  fmt #,##0
        values: B=76.18214101, C=168.853499, D=269.8228641, E=285.4496036, F=285.4496036, G=285.4496036, H=285.4496036, I=285.4496036, J=285.4496036, K=285.4496036, L=357.3910697, M=732.5585407, N=732.5585407, O=732.5585407, P=732.5585407, Q=345.6097697, R=336.3291745, S=657.9234872, T=657.9234872, U=657.9234872, V=657.9234872, W=657.9234872, X=657.9234872, Y=62.6081408
[169] A="Scenario 4: Distributions would go unfunded"
[170] A="Government financial"
    B:Y  =-B137*B111   <- as written in B170  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[171] A="Government in-kind"
    B:Y  =-B138*B112   <- as written in B171  fmt #,##0
        values: B=178.7755451, C=209.6758742, D=243.3430901, E=248.5536686, F=248.5536686, G=248.5536686, H=248.5536686, I=248.5536686, J=248.5536686, K=248.5536686, L=272.5418245, M=397.6376317, N=397.6376317, O=397.6376317, P=397.6376317, Q=268.6134689, R=265.5189481, S=372.7513263, T=372.7513263, U=372.7513263, V=372.7513263, W=372.7513263, X=372.7513263, Y=174.2494317
[172] A="Donated drugs"
    B:Y  =-B139*B113   <- as written in B172  fmt #,##0
        values: B=76.18214101, C=168.853499, D=269.8228641, E=285.4496036, F=285.4496036, G=285.4496036, H=285.4496036, I=285.4496036, J=285.4496036, K=285.4496036, L=357.3910697, M=732.5585407, N=732.5585407, O=732.5585407, P=732.5585407, Q=345.6097697, R=336.3291745, S=657.9234872, T=657.9234872, U=657.9234872, V=657.9234872, W=657.9234872, X=657.9234872, Y=62.6081408
[175] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[176] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Y  =sum(B143:B145,B160:B162)   <- as written in B176  fmt #,##0
        values: B=739.2618983, C=3389.666421, D=111.2937857, E=2163.325167, F=4568.284536, G=3504.584187, H=1702.244437, I=2080.55501, J=137.8170972, K=2325.33734, L=2480.49671, M=5836.931474, N=1029.377195, O=4801.082995, P=4830.316575, Q=915.8553763, R=1952.12041, S=5457.92368, T=2181.285893, U=1173.80143, V=7660.131935, W=3970.836386, X=6984.031021, Y=-225.9401698
[177] A="Scenario 3: Government financial costs would stay the same"
    B:Y  =sum(B148:B150,B165:B167)   <- as written in B177  fmt #,##0
        values: B=-474.8286892, C=-3192.843552, D=-81.06891045, E=-2781.65431, F=-5944.447107, G=-4545.561186, H=-2175.281151, I=-2672.802219, J=-117.8827646, K=-2994.718589, L=-3737.028317, M=-15618.88476, N=-2620.550558, O=-12818.22897, P=-12897.26872, Q=-1298.858737, R=-2801.077047, S=-13345.57289, T=-5245.948111, U=-2755.515341, V=-18789.28126, W=-9669.594686, X=-17118.00599, Y=154.6621508
[178] A="Scenario 4: Distributions would go unfunded"
    B:Y  =sum(B153:B155,B170:B172)   <- as written in B178  fmt #,##0
        values: B=-474.8286892, C=-3192.843552, D=-81.06891045, E=-2781.65431, F=-5944.447107, G=-4545.561186, H=-2175.281151, I=-2672.802219, J=-117.8827646, K=-2994.718589, L=-3737.028317, M=-15618.88476, N=-2620.550558, O=-12818.22897, P=-12897.26872, Q=-1298.858737, R=-2801.077047, S=-13345.57289, T=-5245.948111, U=-2755.515341, V=-18789.28126, W=-9669.594686, X=-17118.00599, Y=154.6621508
[180] A="Net units of value created by philanthropic spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Y  =B$7*B$85-B176   <- as written in B181  fmt #,##0
        values: B=298.779628, C=156.0288403, D=332.6019905, E=222.0795803, F=92.54846869, G=149.8393695, H=246.9133884, I=226.537581, J=331.1734449, K=213.3536047, L=204.996721, M=24.21914461, N=283.1540181, O=80.0099437, P=78.43542307, Q=289.2683032, R=233.4550685, S=44.6325044, T=221.1122156, U=275.3753288, V=-73.97843223, W=124.727026, X=-37.56363701, Y=350.7654113
[182] A="Scenario 3: Government financial costs would stay the same"
    B:Y  =B$7*B$85-B177   <- as written in B182  fmt #,##0
        values: B=1512.870215, C=6738.538814, D=524.9646867, E=5167.059058, F=10605.28011, G=8199.984742, H=4124.438976, I=4979.89481, J=586.8733067, K=5533.409533, L=6422.521748, M=21480.03538, N=3933.08177, O=17699.32191, P=17806.02071, Q=2503.982416, R=4986.652525, S=18848.12907, T=7648.34622, U=4204.6921, V=26375.43477, W=13765.1581, X=24064.47337, Y=-29.83690926
[183] A="Scenario 4: Distributions would go unfunded"
    B:Y  =B$7*B$85-B178   <- as written in B183  fmt #,##0
        values: B=1512.870215, C=6738.538814, D=524.9646867, E=5167.059058, F=10605.28011, G=8199.984742, H=4124.438976, I=4979.89481, J=586.8733067, K=5533.409533, L=6422.521748, M=21480.03538, N=3933.08177, O=17699.32191, P=17806.02071, Q=2503.982416, R=4986.652525, S=18848.12907, T=7648.34622, U=4204.6921, V=26375.43477, W=13765.1581, X=24064.47337, Y=-29.83690926
[184] A="Overall"
    B:Y  =SUMPRODUCT(B181:B183,B116:B118)   <- as written in B184  fmt #,##0
        values: B=1270.052098, C=5422.036819, D=486.4921474, E=4178.063163, F=8502.733783, G=6589.955668, H=3348.933859, I=4029.223364, J=535.7333344, K=4469.398347, L=5179.016743, M=17188.87213, N=3203.09622, O=14175.45952, P=14260.50366, Q=2061.039594, R=4036.013033, S=15087.42976, T=6162.899419, U=3418.828746, V=21085.55213, W=11037.07188, X=19244.06597, Y=46.28355486
[186] A="Results after leverage / funging"
[188] A="Total units of value generated, after accounting for leverage/funging"
    B:Y  =B184   <- as written in B188  fmt #,##0
        values: B=1270.052098, C=5422.036819, D=486.4921474, E=4178.063163, F=8502.733783, G=6589.955668, H=3348.933859, I=4029.223364, J=535.7333344, K=4469.398347, L=5179.016743, M=17188.87213, N=3203.09622, O=14175.45952, P=14260.50366, Q=2061.039594, R=4036.013033, S=15087.42976, T=6162.899419, U=3418.828746, V=21085.55213, W=11037.07188, X=19244.06597, Y=46.28355486
[189] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:Y  =B188/B100   <- as written in B189  fmt 0.000
        values: B=0.01270052098, C=0.05422036819, D=0.004864921474, E=0.04178063163, F=0.08502733783, G=0.06589955668, H=0.03348933859, I=0.04029223364, J=0.005357333344, K=0.04469398347, L=0.05179016743, M=0.1718887213, N=0.0320309622, O=0.1417545952, P=0.1426050366, Q=0.02061039594, R=0.04036013033, S=0.1508742976, T=0.06162899419, U=0.03418828746, V=0.2108555213, W=0.1103707188, X=0.1924406597, Y=0.0004628355486
[191] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:Y  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=3.786076161, C=16.16330887, D=1.450252572, E=12.45497359, F=25.34698988, G=19.64492173, H=9.983305934, I=12.01127619, J=1.597042522, K=13.32345544, L=15.43885629, M=51.24071612, N=9.548558093, O=42.25761245, P=42.51113243, Q=6.144041558, R=12.03151647, S=44.97623226, T=18.37184995, U=10.19166539, V=62.85687521, W=32.90195324, X=57.36733125, Y=0.1379731304
[192] A="% change in cost-effectiveness from leverage and funging"
    B:Y  =(B191-B87)/B87   <- as written in B192  fmt 0%
        values: B=0.2235079868, C=0.529188613, D=0.09596029855, E=0.7515112128, F=0.8242948793, G=0.803281849, H=0.7181440181, I=0.7464506539, J=0.1423115953, K=0.7605129751, L=0.9285158858, M=1.932678795, N=1.440396227, O=1.904156855, P=1.905117973, Q=0.7102307659, R=0.846659186, S=1.741894722, T=1.565311468, U=1.359152343, V=1.779478707, W=1.694884872, X=1.770338491, Y=-0.6292131761
```
