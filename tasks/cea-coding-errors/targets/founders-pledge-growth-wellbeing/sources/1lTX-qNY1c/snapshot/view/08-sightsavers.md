# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Senegal" | C="Chad" | D="DRC" | E="West, Cameroon" | F="North, Cameroon" | G="Far-North, Cameroon" | H="East, Cameroon" | I="Adamoua, Cameroon" | J="Littoral, Cameroon" | K="South, Cameroon" | L="Benue State" [note] | M="Kebbi State" [note] | N="Kogi State" [note] | O="Kwara State" [note] | P="Sokoto State" [note] | Q="Taraba State" [note] | R="Yobe State" [note] | S="Kaduna State" [note] | T="Kano State" [note] | U="Katsina State" [note] | V="Niger State" [note] | W="Adamawa State" [note] | X="Zamfara State" [note] | Y="Guinea-Bissau"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by Sightsavers" [note]
    B:Y  entered values: B=0.6056855549, C=0.5203942856, D=0.4305498061, E=0.3937507649, F=0.3937507649, G=0.3937507649, H=0.3937507649, I=0.3937507649, J=0.3937507649, K=0.3937507649, L=0.427845648, M=0.2539625171, N=0.2539625171, O=0.2539625171, P=0.2539625171, Q=0.3523982404, R=0.3723770008, S=0.268643119, T=0.268643119, U=0.268643119, V=0.268643119, W=0.268643119, X=0.268643119, Y=0.6146113876  fmt 0%
[8] A="Percentage of total costs covered by domestic governments" [note]
    B:Y  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3  fmt 0%
[9] A="Percentage of total costs covered by drug donations" [note]
    B:Y  entered values: B=0.09431444506, C=0.1796057144, D=0.2694501939, E=0.3062492351, F=0.3062492351, G=0.3062492351, H=0.3062492351, I=0.3062492351, J=0.3062492351, K=0.3062492351, L=0.272154352, M=0.4460374829, N=0.4460374829, O=0.4460374829, P=0.4460374829, Q=0.3476017596, R=0.3276229992, S=0.431356881, T=0.431356881, U=0.431356881, V=0.431356881, W=0.431356881, X=0.431356881, Y=0.08538861242  fmt 0%
[11] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[13] A="Donation to Sightsavers (arbitrary size)" [note]
    B:Y  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000  fmt "$"#,##0
[14] A="Total amount spent on the program by all contributors" [note]
    B:Y  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=165102.1709, C=192161.9871, D=232261.1661, E=253967.7606, F=253967.7606, G=253967.7606, H=253967.7606, I=253967.7606, J=253967.7606, K=253967.7606, L=233729.1509, M=393758.8946, N=393758.8946, O=393758.8946, P=393758.8946, Q=283769.8618, R=268545.0492, S=372241.0623, T=372241.0623, U=372241.0623, V=372241.0623, W=372241.0623, X=372241.0623, Y=162704.4373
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
    B:Y  entered values: B=1.5164831, C=1.713718175, D=1.062102269, E=0.8716020816, F=0.8716020816, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.8716020816, K=0.8716020816, L=0.998650175, M=0.6383728159, N=0.6383728159, O=0.6383728159, P=0.6383728159, Q=0.8891333213, R=0.9285667364, S=0.9152340901, T=0.9152340901, U=0.9152340901, V=0.9152340901, W=0.9152340901, X=0.9152340901, Y=3.199343036  fmt "$"#,##0.00
[22] A="Total number of children dewormed (per year)"
    B:Y  =B14/B21   <- as written in B22  fmt #,##0
        values: B=108871.7513, C=112131.6153, D=218680.6044, E=291380.3971, F=291380.3971, G=291380.3971, H=291380.3971, I=291380.3971, J=291380.3971, K=291380.3971, L=234045.0707, M=616816.5135, N=616816.5135, O=616816.5135, P=616816.5135, Q=319153.3317, R=289203.822, S=406716.7802, T=406716.7802, U=406716.7802, V=406716.7802, W=406716.7802, X=406716.7802, Y=50855.57739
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
        values: A=Total number of children dewormed (per y…, B=108871.7513, C=112131.6153, D=218680.6044, E=291380.3971, F=291380.3971, G=291380.3971, H=291380.3971, I=291380.3971, J=291380.3971, K=291380.3971, L=234045.0707, M=616816.5135, N=616816.5135, O=616816.5135, P=616816.5135, Q=319153.3317, R=289203.822, S=406716.7802, T=406716.7802, U=406716.7802, V=406716.7802, W=406716.7802, X=406716.7802, Y=50855.57739
[33] A="Total units of value generated"
    B:Y  =product(B30:B32)   <- as written in B33  fmt #,##0
        values: B=1807.887098, C=7242.657838, D=1194.119558, E=5847.338691, F=11425.09219, G=8958.082385, H=4777.967337, I=5655.372231, J=1149.635736, K=6223.08889, L=6334.689368, M=25978.9817, N=5817.667312, O=21634.97108, P=21757.56718, Q=3996.643238, R=7235.339775, S=20019.64181, T=8740.510409, U=5272.458591, V=27600.27717, W=14900.65885, X=25272.94301, Y=230.0455422
[34] A="Units of value generated per dollar spent"
    B:Y  =B33/B14   <- as written in B34  fmt #,##0.00
        values: B=0.010950111, C=0.03769037751, D=0.005141279441, E=0.02302394082, F=0.0449863879, G=0.03527251791, H=0.01881328293, I=0.02226807142, J=0.004526699504, K=0.0245034601, L=0.02710269277, M=0.06597687585, N=0.01477469434, O=0.05494471713, P=0.05525606527, Q=0.01408410045, R=0.02694274126, S=0.05378139017, T=0.02348077978, U=0.01416409721, V=0.07414624545, W=0.0400295947, X=0.06789402237, Y=0.001413886099
[36] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:Y  =B34/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B36  fmt #,##0.0
        values: B=3.264271937, C=11.23565246, D=1.532635988, E=6.863528953, F=13.41062237, G=10.51487883, H=5.608314977, I=6.638201257, J=1.349427248, K=7.304579576, L=8.079421243, M=19.66797088, N=4.404395546, O=16.37924019, P=16.47205432, Q=4.19852674, R=8.031739055, S=16.03244777, T=6.999714478, U=4.222374095, V=22.10329267, W=11.93298247, X=20.23947994, Y=0.4214851077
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
        values: B=1410.151936, C=5649.273114, D=931.4132551, E=4560.924179, F=8911.57191, G=6987.304261, H=3726.814523, I=4411.19034, J=896.715874, K=4854.009334, L=4941.057707, M=20263.60573, N=4537.780504, O=16875.27744, P=16970.9024, Q=3117.381726, R=5643.565025, S=15615.32061, T=6817.598119, U=4112.517701, V=21528.21619, W=11622.5139, X=19712.89555, Y=179.4355229
[61] A="Units of value per dollar spent"
    B:Y  =B60/B14   <- as written in B61  fmt #,##0.00
        values: B=0.00854108658, C=0.02939849446, D=0.004010197964, E=0.01795867384, F=0.03508938256, G=0.02751256397, H=0.01467436069, I=0.01736909571, J=0.003530825613, K=0.01911269888, L=0.02114010036, M=0.05146196316, N=0.01152426159, O=0.04285687936, P=0.04309973091, Q=0.01098559835, R=0.02101533818, S=0.04194948433, T=0.01831500823, U=0.01104799582, V=0.05783407145, W=0.03122308386, X=0.05295733745, Y=0.001102831157
[62] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:Y  =B61/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B62  fmt #,##0.0
        values: B=2.546132111, C=8.763808919, D=1.195456071, E=5.353552583, F=10.46028545, G=8.201605488, H=4.374485682, I=5.177796981, J=1.052553254, K=5.697572069, L=6.301948569, M=15.34101729, N=3.435428526, O=12.77580735, P=12.84820237, Q=3.274850857, R=6.264756463, S=12.50530926, T=5.459777293, U=3.293451794, V=17.24056828, W=9.307726326, X=15.78679435, Y=0.328758384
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
        values: B=1710.514299, C=6852.568287, D=1129.804278, E=5532.401029, F=10809.73673, G=8475.600068, H=4520.626016, I=5350.773883, J=1087.716355, K=5887.913322, L=5993.502999, M=24579.75375, N=5504.327751, O=20469.71154, P=20585.70461, Q=3781.384033, R=6845.644375, S=18941.3839, T=8269.746519, U=4988.483971, V=26113.72624, W=14098.10937, X=23911.7423, Y=217.6552893
[86] A="Units of value generated per dollar spent"
    B:Y  =B85/B14   <- as written in B86  fmt #,##0.00
        values: B=0.01036033802, C=0.03566037378, D=0.00486437013, E=0.02178387137, F=0.04256342104, G=0.0333727401, H=0.01779999952, I=0.02106871309, J=0.004282891468, K=0.02318370374, L=0.02564294174, M=0.06242336131, N=0.0139789293, O=0.05198539467, P=0.0522799736, Q=0.0133255308, R=0.02549160521, S=0.05088472449, T=0.02221610499, U=0.01340121893, V=0.07015272867, W=0.03787360073, X=0.06423725033, Y=0.001337734193
[87] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:Y  =B86/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B87  fmt #,##0.0
        values: B=3.08845825, C=10.63050022, D=1.450088214, E=6.493859284, F=12.68832625, G=9.948547457, H=5.306251132, I=6.280667738, J=1.276747097, K=6.91115492, L=7.644263615, M=18.60865397, N=4.167174801, O=15.49705431, P=15.58486947, Q=3.97239409, R=7.59914959, S=15.16894013, T=6.622709856, U=3.994957026, V=20.91280933, W=11.29027203, X=19.14938155, Y=0.3987839198
[89] A="Leverage/Funging adjustment" [note]
[91] A="Cost per child dewormed breakdown"
[92] A="Philanthropic actors"
    B:Y  =B7*B21   <- as written in B92  fmt "$"#,##0.00
        values: B=0.9185119079, C=0.8918091455, D=0.4572879257, E=0.3431939863, F=0.3431939863, G=0.3431939863, H=0.3431939863, I=0.3431939863, J=0.3431939863, K=0.3431939863, L=0.4272681312, M=0.1621227672, N=0.1621227672, O=0.1621227672, P=0.1621227672, Q=0.3133290179, R=0.3457768964, S=0.2458713406, T=0.2458713406, U=0.2458713406, V=0.2458713406, W=0.2458713406, X=0.2458713406, Y=1.966352662
[93] A="Government financial costs"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0.00
[94] A="Government in-kind costs"
    B:Y  =B8*B21   <- as written in B94  fmt "$"#,##0.00
        values: B=0.45494493, C=0.5141154525, D=0.3186306806, E=0.2614806245, F=0.2614806245, G=0.2614806245, H=0.2614806245, I=0.2614806245, J=0.2614806245, K=0.2614806245, L=0.2995950525, M=0.1915118448, N=0.1915118448, O=0.1915118448, P=0.1915118448, Q=0.2667399964, R=0.2785700209, S=0.274570227, T=0.274570227, U=0.274570227, V=0.274570227, W=0.274570227, X=0.274570227, Y=0.9598029107
[95] A="Donated drug costs"
    B:Y  =B9*B21   <- as written in B95  fmt "$"#,##0.00
        values: B=0.143026262, C=0.3077935771, D=0.2861836622, E=0.2669274708, F=0.2669274708, G=0.2669274708, H=0.2669274708, I=0.2669274708, J=0.2669274708, K=0.2669274708, L=0.2717869913, M=0.284738204, N=0.284738204, O=0.284738204, P=0.284738204, Q=0.309064307, R=0.3042198191, S=0.3947925224, T=0.3947925224, U=0.3947925224, V=0.3947925224, W=0.3947925224, X=0.3947925224, Y=0.2731874625
[96] A="Total costs"
    B:Y  =sum(B92:B95)   <- as written in B96  fmt "$"#,##0.00
        values: B=1.5164831, C=1.713718175, D=1.062102269, E=0.8716020816, F=0.8716020816, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.8716020816, K=0.8716020816, L=0.998650175, M=0.6383728159, N=0.6383728159, O=0.6383728159, P=0.6383728159, Q=0.8891333213, R=0.9285667364, S=0.9152340901, T=0.9152340901, U=0.9152340901, V=0.9152340901, W=0.9152340901, X=0.9152340901, Y=3.199343036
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
        values: B=49530.65127, C=57648.59613, D=69678.34982, E=76190.32819, F=76190.32819, G=76190.32819, H=76190.32819, I=76190.32819, J=76190.32819, K=76190.32819, L=70118.74526, M=118127.6684, N=118127.6684, O=118127.6684, P=118127.6684, Q=85130.95855, R=80563.51475, S=111672.3187, T=111672.3187, U=111672.3187, V=111672.3187, W=111672.3187, X=111672.3187, Y=48811.3312
[103] A="Donated drug costs"
    B:Y  =(B95/B92)*B100   <- as written in B103  fmt "$"#,##0
        values: B=15571.51963, C=34513.39097, D=62582.81624, E=77777.43243, F=77777.43243, G=77777.43243, H=77777.43243, I=77777.43243, J=77777.43243, K=77777.43243, L=63610.4056, M=175631.2262, N=175631.2262, O=175631.2262, P=175631.2262, Q=98638.90328, R=87981.53442, S=160568.7436, T=160568.7436, U=160568.7436, V=160568.7436, W=160568.7436, X=160568.7436, Y=13893.10614
[104] A="Total expenditure"
    B:Y  =sum(B100:B103)   <- as written in B104  fmt "$"#,##0
        values: B=165102.1709, C=192161.9871, D=232261.1661, E=253967.7606, F=253967.7606, G=253967.7606, H=253967.7606, I=253967.7606, J=253967.7606, K=253967.7606, L=233729.1509, M=393758.8946, N=393758.8946, O=393758.8946, P=393758.8946, Q=283769.8618, R=268545.0492, S=372241.0623, T=372241.0623, U=372241.0623, V=372241.0623, W=372241.0623, X=372241.0623, Y=162704.4373
[106] A="Upstream / downstream expenditure"
[107] A="Expenditure causally upstream of our donation" [note]
    B:Y  =B100+B101   <- as written in B107  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[108] A="Expenditure causally downstream of our donation" [note]
    B:Y  =B102+B103   <- as written in B108  fmt "$"#,##0
        values: B=65102.1709, C=92161.98711, D=132261.1661, E=153967.7606, F=153967.7606, G=153967.7606, H=153967.7606, I=153967.7606, J=153967.7606, K=153967.7606, L=133729.1509, M=293758.8946, N=293758.8946, O=293758.8946, P=293758.8946, Q=183769.8618, R=168545.0492, S=272241.0623, T=272241.0623, U=272241.0623, V=272241.0623, W=272241.0623, X=272241.0623, Y=62704.43734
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
        values: B=-49530.65127, C=-57648.59613, D=-69678.34982, E=-76190.32819, F=-76190.32819, G=-76190.32819, H=-76190.32819, I=-76190.32819, J=-76190.32819, K=-76190.32819, L=-70118.74526, M=-118127.6684, N=-118127.6684, O=-118127.6684, P=-118127.6684, Q=-85130.95855, R=-80563.51475, S=-111672.3187, T=-111672.3187, U=-111672.3187, V=-111672.3187, W=-111672.3187, X=-111672.3187, Y=-48811.3312
[134] A="Donated drugs" [note]
    B:Y  =(B103-B103*B122)*-1   <- as written in B134  fmt "$"#,##0
        values: B=-15571.51963, C=-34513.39097, D=-62582.81624, E=-77777.43243, F=-77777.43243, G=-77777.43243, H=-77777.43243, I=-77777.43243, J=-77777.43243, K=-77777.43243, L=-63610.4056, M=-175631.2262, N=-175631.2262, O=-175631.2262, P=-175631.2262, Q=-98638.90328, R=-87981.53442, S=-160568.7436, T=-160568.7436, U=-160568.7436, V=-160568.7436, W=-160568.7436, X=-160568.7436, Y=-13893.10614
[136] A="Scenario 4: Distributions would go unfunded"
[137] A="Government financial"
    B:Y  =-B101   <- as written in B137  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[138] A="Government in-kind" [note]
    B:Y  =-B102   <- as written in B138  fmt "$"#,##0
        values: B=-49530.65127, C=-57648.59613, D=-69678.34982, E=-76190.32819, F=-76190.32819, G=-76190.32819, H=-76190.32819, I=-76190.32819, J=-76190.32819, K=-76190.32819, L=-70118.74526, M=-118127.6684, N=-118127.6684, O=-118127.6684, P=-118127.6684, Q=-85130.95855, R=-80563.51475, S=-111672.3187, T=-111672.3187, U=-111672.3187, V=-111672.3187, W=-111672.3187, X=-111672.3187, Y=-48811.3312
[139] A="Donated drugs" [note]
    B:Y  =-B103   <- as written in B139  fmt "$"#,##0
        values: B=-15571.51963, C=-34513.39097, D=-62582.81624, E=-77777.43243, F=-77777.43243, G=-77777.43243, H=-77777.43243, I=-77777.43243, J=-77777.43243, K=-77777.43243, L=-63610.4056, M=-175631.2262, N=-175631.2262, O=-175631.2262, P=-175631.2262, Q=-98638.90328, R=-87981.53442, S=-160568.7436, T=-160568.7436, U=-160568.7436, V=-160568.7436, W=-160568.7436, X=-160568.7436, Y=-13893.10614
[141] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[142] A="Scenario 1: Government costs would replace philanthropic costs"
[143] A="Government financial"
    B:Y  =B127*B$34   <- as written in B143  fmt #,##0
        values: B=1095.0111, C=3769.037751, D=514.1279441, E=2302.394082, F=4498.63879, G=3527.251791, H=1881.328293, I=2226.807142, J=452.6699504, K=2450.34601, L=2710.269277, M=6597.687585, N=1477.469434, O=5494.471713, P=5525.606527, Q=1408.410045, R=2694.274126, S=5378.139017, T=2348.077978, U=1416.409721, V=7414.624545, W=4002.95947, X=6789.402237, Y=141.3886099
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
        values: B=-542.3661293, C=-2172.797351, D=-358.2358674, E=-1754.201607, F=-3427.527658, G=-2687.424716, H=-1433.390201, I=-1696.611669, J=-344.8907208, K=-1866.926667, L=-1900.40681, M=-7793.694511, N=-1745.300194, O=-6490.491325, P=-6527.270154, Q=-1198.992971, R=-2170.601933, S=-6005.892542, T=-2622.153123, U=-1581.737577, V=-8280.08315, W=-4470.197655, X=-7581.882903, Y=-69.01366265
[150] A="Donated drugs"
    B:Y  =B134*B$34   <- as written in B150  fmt #,##0
        values: B=-170.5098684, C=-1300.822735, D=-321.7557465, E=-1790.743002, F=-3498.925745, G=-2743.405879, H=-1463.248842, I=-1731.95342, J=-352.0750648, K=-1905.816213, L=-1724.01328, M=-11587.59961, N=-2594.897684, O=-9650.008044, P=-9704.6905, Q=-1389.240222, R=-2370.463717, S=-8635.610247, T=-3770.279308, U=-2274.311293, V=-11905.56947, W=-6427.501726, X=-10901.65787, Y=-19.64326964
[152] A="Scenario 4: Distributions would go unfunded"
[153] A="Government financial"
    B:Y  =B137*B$34   <- as written in B153  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[154] A="Government in-kind"
    B:Y  =B138*B$34   <- as written in B154  fmt #,##0
        values: B=-542.3661293, C=-2172.797351, D=-358.2358674, E=-1754.201607, F=-3427.527658, G=-2687.424716, H=-1433.390201, I=-1696.611669, J=-344.8907208, K=-1866.926667, L=-1900.40681, M=-7793.694511, N=-1745.300194, O=-6490.491325, P=-6527.270154, Q=-1198.992971, R=-2170.601933, S=-6005.892542, T=-2622.153123, U=-1581.737577, V=-8280.08315, W=-4470.197655, X=-7581.882903, Y=-69.01366265
[155] A="Donated drugs"
    B:Y  =B139*B$34   <- as written in B155  fmt #,##0
        values: B=-170.5098684, C=-1300.822735, D=-321.7557465, E=-1790.743002, F=-3498.925745, G=-2743.405879, H=-1463.248842, I=-1731.95342, J=-352.0750648, K=-1905.816213, L=-1724.01328, M=-11587.59961, N=-2594.897684, O=-9650.008044, P=-9704.6905, Q=-1389.240222, R=-2370.463717, S=-8635.610247, T=-3770.279308, U=-2274.311293, V=-11905.56947, W=-6427.501726, X=-10901.65787, Y=-19.64326964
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
        values: B=177.2559448, C=206.3077329, D=249.3587589, E=272.6632552, F=272.6632552, G=272.6632552, H=272.6632552, I=272.6632552, J=272.6632552, K=272.6632552, L=250.9348074, M=422.7449251, N=422.7449251, O=422.7449251, P=422.7449251, Q=304.6591979, R=288.3136312, S=399.6430865, T=399.6430865, U=399.6430865, V=399.6430865, W=399.6430865, X=399.6430865, Y=174.6817053
[167] A="Donated drugs"
    B:Y  =-B134*B113   <- as written in B167  fmt #,##0
        values: B=71.62479717, C=158.7523047, D=287.8641023, E=357.7552452, F=357.7552452, G=357.7552452, H=357.7552452, I=357.7552452, J=357.7552452, K=357.7552452, L=292.5907367, M=807.8563465, N=807.8563465, O=807.8563465, P=807.8563465, Q=453.7123935, R=404.6913665, S=738.5729823, T=738.5729823, U=738.5729823, V=738.5729823, W=738.5729823, X=738.5729823, Y=63.90454709
[169] A="Scenario 4: Distributions would go unfunded"
[170] A="Government financial"
    B:Y  =-B137*B111   <- as written in B170  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[171] A="Government in-kind"
    B:Y  =-B138*B112   <- as written in B171  fmt #,##0
        values: B=177.2559448, C=206.3077329, D=249.3587589, E=272.6632552, F=272.6632552, G=272.6632552, H=272.6632552, I=272.6632552, J=272.6632552, K=272.6632552, L=250.9348074, M=422.7449251, N=422.7449251, O=422.7449251, P=422.7449251, Q=304.6591979, R=288.3136312, S=399.6430865, T=399.6430865, U=399.6430865, V=399.6430865, W=399.6430865, X=399.6430865, Y=174.6817053
[172] A="Donated drugs"
    B:Y  =-B139*B113   <- as written in B172  fmt #,##0
        values: B=71.62479717, C=158.7523047, D=287.8641023, E=357.7552452, F=357.7552452, G=357.7552452, H=357.7552452, I=357.7552452, J=357.7552452, K=357.7552452, L=292.5907367, M=807.8563465, N=807.8563465, O=807.8563465, P=807.8563465, Q=453.7123935, R=404.6913665, S=738.5729823, T=738.5729823, U=738.5729823, V=738.5729823, W=738.5729823, X=738.5729823, Y=63.90454709
[175] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[176] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Y  =sum(B143:B145,B160:B162)   <- as written in B176  fmt #,##0
        values: B=737.1398825, C=3411.166534, D=156.2567265, E=1944.522864, F=4140.767572, G=3169.380574, H=1523.457076, I=1868.935924, J=94.79873279, K=2092.474793, L=2352.39806, M=6239.816367, N=1119.598217, O=5136.600495, P=5167.735309, Q=1050.538827, R=2336.402908, S=5020.267799, T=1990.206761, U=1058.538503, V=7056.753327, W=3645.088252, X=6431.53102, Y=-216.4826077
[177] A="Scenario 3: Government financial costs would stay the same"
    B:Y  =sum(B148:B150,B165:B167)   <- as written in B177  fmt #,##0
        values: B=-463.9952558, C=-3108.560049, D=-142.7687526, E=-2914.526108, F=-6296.034902, G=-4800.412094, H=-2266.220543, I=-2798.146589, J=-66.54728521, K=-3142.324379, L=-3080.894547, M=-18150.69285, N=-3109.596606, O=-14909.8981, P=-15001.35938, Q=-1829.861602, R=-3848.060652, S=-13503.28672, T=-5254.216362, U=-2717.832801, V=-19047.43655, W=-9759.483313, X=-17345.3247, Y=149.9293201
[178] A="Scenario 4: Distributions would go unfunded"
    B:Y  =sum(B153:B155,B170:B172)   <- as written in B178  fmt #,##0
        values: B=-463.9952558, C=-3108.560049, D=-142.7687526, E=-2914.526108, F=-6296.034902, G=-4800.412094, H=-2266.220543, I=-2798.146589, J=-66.54728521, K=-3142.324379, L=-3080.894547, M=-18150.69285, N=-3109.596606, O=-14909.8981, P=-15001.35938, Q=-1829.861602, R=-3848.060652, S=-13503.28672, T=-5254.216362, U=-2717.832801, V=-19047.43655, W=-9759.483313, X=-17345.3247, Y=149.9293201
[180] A="Net units of value created by philanthropic spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
    B:Y  =B$7*B$85-B176   <- as written in B181  fmt #,##0
        values: B=298.8939197, C=154.8708443, D=330.1802865, E=233.8642723, F=115.5745324, G=167.8934361, H=256.5428757, I=237.9353849, J=333.490414, K=225.8955815, L=211.8961143, M=2.519764264, N=278.2947138, O=61.93897111, P=60.26205002, Q=282.0142526, R=212.7576132, S=68.20465013, T=231.4037377, U=281.58339, V=-41.4804604, W=142.2718205, X=-7.805986931, Y=350.256027
[182] A="Scenario 3: Government financial costs would stay the same"
    B:Y  =B$7*B$85-B177   <- as written in B182  fmt #,##0
        values: B=1500.029058, C=6674.597427, D=629.2057656, E=5092.913245, F=10552.37701, G=8137.686104, H=4046.220494, I=4905.017898, J=494.836432, K=5460.694753, L=5645.188721, M=24393.02898, N=4507.489537, O=20108.43756, P=20229.35674, Q=3162.414681, R=6397.221173, S=18591.75917, T=7475.826861, U=4057.954694, V=26062.70942, W=13546.84339, X=23769.04974, Y=-16.15590074
[183] A="Scenario 4: Distributions would go unfunded"
    B:Y  =B$7*B$85-B178   <- as written in B183  fmt #,##0
        values: B=1500.029058, C=6674.597427, D=629.2057656, E=5092.913245, F=10552.37701, G=8137.686104, H=4046.220494, I=4905.017898, J=494.836432, K=5460.694753, L=5645.188721, M=24393.02898, N=4507.489537, O=20108.43756, P=20229.35674, Q=3162.414681, R=6397.221173, S=18591.75917, T=7475.826861, U=4057.954694, V=26062.70942, W=13546.84339, X=23769.04974, Y=-16.15590074
[184] A="Overall"
    B:Y  =SUMPRODUCT(B181:B183,B116:B118)   <- as written in B184  fmt #,##0
        values: B=1259.80203, C=5370.652111, D=569.4006698, E=4121.103451, F=8465.016512, G=6543.72757, H=3288.284971, I=3971.601396, J=462.5672284, K=4413.734919, L=4558.530199, M=19514.92714, N=3661.650572, O=16099.13785, P=16195.5378, Q=2586.334596, R=5160.328461, S=14887.04827, T=6026.942236, U=3302.680433, V=20841.87144, W=10865.92907, X=19013.67859, Y=57.12648481
[186] A="Results after leverage / funging"
[188] A="Total units of value generated, after accounting for leverage/funging"
    B:Y  =B184   <- as written in B188  fmt #,##0
        values: B=1259.80203, C=5370.652111, D=569.4006698, E=4121.103451, F=8465.016512, G=6543.72757, H=3288.284971, I=3971.601396, J=462.5672284, K=4413.734919, L=4558.530199, M=19514.92714, N=3661.650572, O=16099.13785, P=16195.5378, Q=2586.334596, R=5160.328461, S=14887.04827, T=6026.942236, U=3302.680433, V=20841.87144, W=10865.92907, X=19013.67859, Y=57.12648481
[189] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:Y  =B188/B100   <- as written in B189  fmt 0.000
        values: B=0.0125980203, C=0.05370652111, D=0.005694006698, E=0.04121103451, F=0.08465016512, G=0.0654372757, H=0.03288284971, I=0.03971601396, J=0.004625672284, K=0.04413734919, L=0.04558530199, M=0.1951492714, N=0.03661650572, O=0.1609913785, P=0.161955378, Q=0.02586334596, R=0.05160328461, S=0.1488704827, T=0.06026942236, U=0.03302680433, V=0.2084187144, W=0.1086592907, X=0.1901367859, Y=0.0005712648481
[191] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:Y  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=3.755520298, C=16.010129, D=1.697406197, E=12.28517441, F=25.23455319, G=19.50711392, H=9.80250917, I=11.83950279, J=1.378931431, K=13.15752053, L=13.58916106, M=58.17477922, N=10.91552698, O=47.99217457, P=48.27954671, Q=7.709966994, R=15.38314578, S=44.378887, T=17.96655614, U=9.845422621, V=62.13045334, W=32.39176967, X=56.68053724, Y=0.1702963387
[192] A="% change in cost-effectiveness from leverage and funging"
    B:Y  =(B191-B87)/B87   <- as written in B192  fmt 0%
        values: B=0.2159854511, C=0.5060560339, D=0.1705537502, E=0.8918140771, F=0.9888007835, G=0.9608002073, H=0.8473511574, I=0.8850707105, J=0.080034906, K=0.9038092309, L=0.7776939345, M=2.126221774, N=1.619407032, O=2.096857867, P=2.097847357, Q=0.9408867347, R=1.024324643, S=1.925641912, T=1.712870794, U=1.46446271, V=1.970928122, W=1.868998158, X=1.959914768, Y=-0.5729608685
```
