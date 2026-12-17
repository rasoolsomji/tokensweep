# CP4. Vaccination Benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Benefit" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="10B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=10, E=327, F=235, G=92, H=0.7438271605, I=0.9007782101, J=0.3495460441
[3] B="Baseline" | C="19B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=19, E=281, F=193, G=88, H=0.6754385965, I=0.8169642857, J=0.3861607143
[4] B="Baseline" | C="22B" | D="Prevent child from dying"
    A,E:J  entered values: A=22, E=80, F=78, G=2, H=0.0864978903, I=0.08988764045, J=0.002247191011
[5] B="Baseline" | C="29B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=29, E=575, F=553, G=22, H=0.8697996918, I=0.8849918434, J=0.03588907015
[6] B="Baseline" | C="2B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=2, E=310, F=186, G=124, H=0.7224842767, I=0.8456221198, J=0.5660522273
[7] B="Baseline" | C="30B" | D="Don't know of any benefits"
    A,E:J  entered values: A=30, E=173, F=40, G=133, H=0.3014059754, I=0.1371527778, J=0.4583333333
[8] B="Baseline" | C="11B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=11, E=362, F=290, G=72, H=0.7517580872, I=0.8123809524, J=0.2057142857
[9] B="Baseline" | C="20B" | D="Don't know of any benefits"
    A,E:J  entered values: A=20, E=236, F=58, G=178, H=0.595959596, I=0.4360902256, J=1.338345865
[10] B="Baseline" | C="10B" | D="Don't know of any benefits"
    A,E:J  entered values: A=10, E=106, F=23, G=83, H=0.244212963, I=0.08754863813, J=0.3229571984
[11] B="Baseline" | C="14B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=14, E=292, F=206, G=86, H=0.7046568627, I=0.812, J=0.338
[12] B="Baseline" | C="22B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=22, E=442, F=424, G=18, H=0.8312236287, I=0.8471910112, J=0.03820224719
[13] B="Baseline" | C="23B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=23, E=503, F=476, G=27, H=0.6666666667, I=0.6716943188, J=0.03921568627
[14] B="Baseline" | C="24B" | D="Don't know of any benefits"
    A,E:J  entered values: A=24, E=320, F=129, G=191, H=0.584095064, I=0.4622302158, J=0.6870503597
[15] B="Baseline" | C="4B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=4, E=298, F=132, G=166, H=0.6772300469, I=0.8333333333, J=1.09
[16] B="Baseline" | C="6B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=6, E=194, F=73, G=121, H=0.5303030303, I=0.7688172043, J=1.301075269
[17] B="Baseline" | C="12B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=12, E=253, F=206, G=47, H=0.7008426966, I=0.84375, J=0.1958333333
[18] B="Baseline" | C="3B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=3, E=320, F=215, G=105, H=0.6437246964, I=0.8411764706, J=0.4058823529
[19] B="Baseline" | C="5B" | D="Don't know of any benefits"
    A,E:J  entered values: A=5, E=121, F=21, G=100, H=0.2835294118, I=0.1102150538, J=0.5376344086
[20] B="Baseline" | C="8B" | D="Prevent child from dying"
    A,E:J  entered values: A=8, E=7, F=4, G=3, H=0.008045977011, I=0.01047120419, J=0.007853403141
[21] B="Baseline" | C="17B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=17, E=341, F=252, G=89, H=0.8152173913, I=0.9120879121, J=0.3241758242
[22] B="Control" | C="24A" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=24, E=175, F=93, G=82, H=0.3552361396, I=0.4299065421, J=0.3785046729
[23] B="Baseline" | C="28B" | D="Prevent child from dying"
    A,E:J  entered values: A=28, E=19, F=15, G=4, H=0.01468315301, I=0.01479289941, J=0.003944773176
[24] B="Baseline" | C="6B" | D="Don't know of any benefits"
    A,E:J  entered values: A=6, E=166, F=20, G=146, H=0.455922865, I=0.2096774194, J=1.569892473
[25] B="Baseline" | C="21B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=21, E=280, F=242, G=38, H=0.597826087, I=0.7071005917, J=0.1065088757
[26] B="Baseline" | C="9B" | D="Don't know of any benefits"
    A,E:J  entered values: A=9, E=203, F=34, G=169, H=0.4175257732, I=0.235915493, J=1.190140845
[27] B="Baseline" | C="28B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=28, E=575, F=479, G=96, H=0.8655332303, I=0.9220907298, J=0.1824457594
[28] B="Baseline" | C="8B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=8, E=287, F=160, G=127, H=0.6448275862, I=0.8167539267, J=0.6518324607
[29] B="Baseline" | C="10B" | D="Other"
    A,E:J  entered values: A=10, E=2, F=1, G=1, H=0.001929012346, I=0.001945525292, J=0.001297016861
[30] B="Baseline" | C="23B" | D="Don't know of any benefits"
    A,E:J  entered values: A=23, E=197, F=183, G=14, H=0.2727487034, I=0.2697335344, J=0.02111613876
[31] B="Baseline" | C="25B" | D="Don't know of any benefits"
    A,E:J  entered values: A=25, E=262, F=92, G=170, H=0.4173408846, I=0.3012387387, J=0.5701013514
[32] B="Baseline" | C="25B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=25, E=350, F=202, G=148, H=0.4985167206, I=0.5929054054, J=0.4479166667
[33] B="Baseline" | C="7B" | D="Don't know of any benefits"
    A,E:J  entered values: A=7, E=62, F=27, G=35, H=0.144549763, I=0.08412698413, J=0.1095238095
[34] B="Baseline" | C="26B" | D="Don't know of any benefits"
    A,E:J  entered values: A=26, E=77, F=40, G=37, H=0.1237541528, I=0.07480314961, J=0.0718503937
[35] B="Baseline" | C="9B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=9, E=283, F=109, G=174, H=0.5804123711, I=0.7570422535, J=1.225352113
[36] B="Baseline" | C="19B" | D="Don't know of any benefits"
    A,E:J  entered values: A=19, E=107, F=28, G=79, H=0.2669172932, I=0.1227678571, J=0.3526785714
[37] B="Baseline" | C="11B" | D="Don't know of any benefits"
    A,E:J  entered values: A=11, E=112, F=61, G=51, H=0.2296061885, I=0.1652380952, J=0.1457142857
[38] B="Baseline" | C="16B" | D="Don't know of any benefits"
    A,E:J  entered values: A=16, E=74, F=18, G=56, H=0.1735436893, I=0.06324110672, J=0.2193675889
[39] B="Baseline" | C="30B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=30, E=393, F=247, G=146, H=0.6818980668, I=0.8454861111, J=0.5017361111
[40] B="Baseline" | C="31B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=31, E=393, F=215, G=178, H=0.644499179, I=0.802238806, J=0.6623134328
[41] B="Baseline" | C="12B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:I  entered values: A=12, E=13, F=5, G=8, H=0.03651685393, I=0.02083333333
    J  entered values: J=0.03333333333  fmt 0.00E+00
[42] B="Baseline" | C="15B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=15, E=249, F=217, G=32, H=0.839527027, I=0.9393939394, J=0.1363636364
[43] B="Baseline" | C="20B" | D="Prevent child from dying"
    A,E:J  entered values: A=20, E=19, F=11, G=8, H=0.02314814815, I=0.04010025063, J=0.02882205514
[44] B="Baseline" | C="26B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=26, E=524, F=467, G=57, H=0.8139534884, I=0.8661417323, J=0.09842519685
[45] B="Baseline" | C="20B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=20, E=159, F=75, G=84, H=0.3766835017, I=0.5213032581, J=0.6002506266
[46] B="Baseline" | C="21B" | D="Don't know of any benefits"
    A,E:J  entered values: A=21, E=183, F=96, G=87, H=0.3923913043, I=0.2810650888, J=0.2529585799
[47] B="Baseline" | C="1B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=1, E=15, F=13, G=2, H=0.01653439153, I=0.02423167849, J=0.005319148936
[48] B="Baseline" | C="1B" | D="Don't know of any benefits"
    A,E:J  entered values: A=1, E=165, F=43, G=122, H=0.3253968254, I=0.1507092199, J=0.4308510638
[49] B="Baseline" | C="1B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=1, E=336, F=239, G=97, H=0.646494709, I=0.81678487, J=0.3386524823
[50] B="Baseline" | C="24B" | D="Prevent child from dying"
    A,E:J  entered values: A=24, E=70, F=38, G=32, H=0.0761730652, I=0.08273381295, J=0.06714628297
[51] B="Baseline" | C="7B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=7, E=361, F=288, G=73, H=0.8530805687, I=0.9126984127, J=0.2301587302
[52] B="Baseline" | C="24B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=24, E=209, F=140, G=69, H=0.3284582572, I=0.4442446043, J=0.2020383693
[53] B="Baseline" | C="22B" | D="Other"
    A,E:J  entered values: A=22, E=24, F=19, G=5, H=0.04535864979, I=0.03707865169, J=0.01123595506
[54] B="Baseline" | C="17B" | D="Don't know of any benefits"
    A,E:J  entered values: A=17, E=73, F=21, G=52, H=0.1751207729, I=0.07509157509, J=0.1904761905
[55] B="Baseline" | C="14B" | D="Don't know of any benefits"
    A,E:J  entered values: A=14, E=106, F=38, G=68, H=0.2585784314, I=0.152, J=0.27
[56] B="Baseline" | C="1B" | D="Prevent child from dying"
    A,E:G,I:J  entered values: A=1, E=8, F=5, G=3, I=0.008274231678, J=0.005319148936
    H  entered values: H=0.007605820106  fmt 0.00E+00
[57] B="Baseline" | C="31B" | D="Don't know of any benefits"
    A,E:J  entered values: A=31, E=213, F=53, G=160, H=0.3497536946, I=0.197761194, J=0.5970149254
[58] B="Baseline" | C="26B" | D="Prevent child from dying"
    A,E:J  entered values: A=26, E=54, F=43, G=11, H=0.04485049834, I=0.04232283465, J=0.01082677165
[59] B="Baseline" | C="4B" | D="Don't know of any benefits"
    A,E:I  entered values: A=4, E=127, F=18, G=109, H=0.2981220657, I=0.12
    J  entered values: J=0.7266666667  fmt 0.00E+00
[60] B="Baseline" | C="16B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=16, E=18, F=9, G=9, H=0.02548543689, I=0.01976284585, J=0.02173913043
[61] B="Baseline" | C="23B" | D="Other"
    A,E:J  entered values: A=23, E=4, F=1, G=3, H=0.005657708628, I=0.001508295626, J=0.004524886878
[62] B="Baseline" | C="28B" | D="Other"
    A,E:I  entered values: A=28, E=16, F=16, G=0, H=0.02086553323, I=0.02662721893
[63] B="Baseline" | C="14B" | D="Prevent child from dying"
    A,E:I  entered values: A=14, E=4, F=4, G=0, H=0.004901960784, I=0.008
[64] B="Baseline" | C="4B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:H,J  entered values: A=4, E=1, F=0, G=1, H=0.00117370892, J=0.003333333333
    I  EMPTY (no value, no formula)
[65] B="Control" | C="24A" | D="Other"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.004106776181, I=0.004672897196, J=0.004672897196
[66] B="Baseline" | C="24B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=24, E=7, F=3, G=4, H=0.006703229738, I=0.005395683453, J=0.007793764988
[67] B="Baseline" | C="27B" | D="Don't know of any benefits"
    A,E:J  entered values: A=27, E=83, F=42, G=41, H=0.1698113208, I=0.1015037594, J=0.1015037594
[68] B="Baseline" | C="26B" | D="Other"
    A,E:J  entered values: A=26, E=13, F=10, G=3, H=0.01495016611, I=0.01377952756, J=0.003937007874
[69] B="Baseline" | C="29B" | D="Don't know of any benefits"
    A,E:J  entered values: A=29, E=64, F=51, G=13, H=0.09784283513, I=0.0823817292, J=0.02120717781
[70] B="Baseline" | C="18B" | D="Don't know of any benefits"
    A,E:J  entered values: A=18, E=99, F=59, G=40, H=0.1954365079, I=0.140625, J=0.09615384615
[71] B="Baseline" | C="30B" | D="Prevent child from dying"
    A,E:I  entered values: A=30, E=7, F=7, G=0, H=0.007029876977, I=0.01388888889
[72] B="Baseline" | C="27B" | D="Prevent child from dying"
    A,E:J  entered values: A=27, E=50, F=46, G=4, H=0.05241090147, I=0.05764411028, J=0.005012531328
[73] B="Baseline" | C="28B" | D="Don't know of any benefits"
    A,E:J  entered values: A=28, E=64, F=18, G=46, H=0.09582689335, I=0.03353057199, J=0.08875739645
[74] B="Baseline" | C="27B" | D="Other"
    A,E:J  entered values: A=27, E=6, F=5, G=1, H=0.006289308176, I=0.00626566416, J=0.001253132832
[75] B="Baseline" | C="29B" | D="Prevent child from dying"
    A,E:I  entered values: A=29, E=28, F=28, G=0, H=0.02619414484, I=0.0277324633
[76] B="Baseline" | C="2B" | D="Prevent child from dying"
    A,E:G,J  entered values: A=2, E=1, F=0, G=1, J=0.00153609831
    H  entered values: H=0.000786163522  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[77] B="Baseline" | C="23B" | D="Prevent child from dying"
    A,E:I  entered values: A=23, E=68, F=67, G=1, H=0.05421970769, I=0.05706385118
    J  entered values: J=0.000754147813  fmt 0.00E+00
[78] B="Baseline" | C="12B" | D="Prevent child from dying"
    A,E:J  entered values: A=12, E=10, F=9, G=1, H=0.01825842697, I=0.02291666667, J=0.004166666667
[79] B="Baseline" | C="13B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=13, E=261, F=211, G=50, H=0.7330508475, I=0.8729166667, J=0.2083333333
[80] B="Baseline" | C="14B" | D="Other"
    A,E:J  entered values: A=14, E=10, F=5, G=5, H=0.02450980392, I=0.02, J=0.02
[81] B="Baseline" | C="5B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=5, E=304, F=166, G=138, H=0.7094117647, I=0.8817204301, J=0.7392473118
[82] B="Baseline" | C="16B" | D="Other"
    A,E:J  entered values: A=16, E=22, F=13, G=9, H=0.05097087379, I=0.04743083004, J=0.03557312253
[83] B="Baseline" | C="4B" | D="Prevent child from dying"
    A,E:J  entered values: A=4, E=18, F=14, G=4, H=0.02112676056, I=0.04666666667, J=0.01333333333
[84] B="Baseline" | C="13B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=13, E=2, F=2, G=0, H=0.002824858757, I=0.004166666667
[85] B="Baseline" | C="10B" | D="Protect other people from getting sick / getting disease"
    A,E:G,I:J  entered values: A=10, E=6, F=3, G=3, I=0.005836575875, J=0.005836575875
    H  entered values: H=0.006944444444  fmt 0.00E+00
[86] B="Baseline" | C="22B" | D="Don't know of any benefits"
    A,E:J  entered values: A=22, E=21, F=15, G=6, H=0.03375527426, I=0.02247191011, J=0.01348314607
[87] B="Baseline" | C="15B" | D="Don't know of any benefits"
    A,E:G,I:J  entered values: A=15, E=47, F=14, G=33, I=0.06060606061, J=0.1428571429
    H  entered values: H=0.1587837838  fmt 0.00E+00
[88] B="Baseline" | C="19B" | D="Prevent child from dying"
    A,E:J  entered values: A=19, E=19, F=18, G=1, H=0.02380952381, I=0.04017857143, J=0.002232142857
[89] B="Baseline" | C="29B" | D="Other"
    A,E:J  entered values: A=29, E=4, F=3, G=1, H=0.006163328197, I=0.004893964111, J=0.00163132137
[90] B="Baseline" | C="14B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=14, E=6, F=4, G=2, H=0.007352941176, I=0.008, J=0.004
[91] B="Baseline" | C="19B" | D="Other"
    A,E:J  entered values: A=19, E=14, F=5, G=9, H=0.0313283208, I=0.02008928571, J=0.03571428571
[92] B="Baseline" | C="20B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=20, E=2, F=1, G=1, H=0.001683501684, I=0.002506265664, J=0.002506265664
[93] B="Baseline" | C="18B" | D="Other"
    A,E:J  entered values: A=18, E=2, F=1, G=1, H=0.002976190476, I=0.001201923077, J=0.002403846154
[94] B="Baseline" | C="25B" | D="Other"
    A,E:J  entered values: A=25, E=5, F=2, G=3, H=0.007281553398, I=0.006756756757, J=0.008445945946
[95] B="Baseline" | C="23B" | D="Protect other people from getting sick / getting disease"
    A,E:G  entered values: A=23, E=1, F=0, G=1
    H,J  entered values: H=0.0007072135785, J=0.000754147813  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[96] B="Baseline" | C="22B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=22, E=3, F=3, G=0, H=0.003164556962, I=0.003370786517
[97] B="Baseline" | C="13B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:I  entered values: A=13, E=10, F=8, G=2, H=0.02824858757, I=0.03333333333
    J  entered values: J=0.008333333333  fmt 0.00E+00
[98] B="Baseline" | C="13B" | D="Don't know of any benefits"
    A,E:J  entered values: A=13, E=82, F=20, G=62, H=0.2316384181, I=0.08333333333, J=0.2583333333
[99] B="Baseline" | C="28B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=28, E=3, F=2, G=1, H=0.003091190108, I=0.002958579882
    J  entered values: J=0.0009861932939  fmt 0.00E+00
[100] B="Baseline" | C="18B" | D="Prevent child from dying"
    A,E:I  entered values: A=18, E=2, F=2, G=0, H=0.001984126984, I=0.002403846154
[101] B="Baseline" | C="24B" | D="Other"
    A,E:J  entered values: A=24, E=3, F=2, G=1, H=0.004570383912, I=0.005395683453, J=0.003597122302
[102] B="Baseline" | C="26B" | D="Other people see you as good mother / caregiver"
    A,E:G  entered values: A=26, E=1, F=1, G=0
    H:I  entered values: H=0.001661129568, I=0.001968503937  fmt 0.00E+00
[103] B="Control" | C="24A" | D="Prevent child from dying"
    A,E:I  entered values: A=24, E=3, F=3, G=0, H=0.005133470226, I=0.01168224299
[104] B="Baseline" | C="2B" | D="Other"
    A,E:I  entered values: A=2, E=1, F=1, G=0, H=0.002358490566, I=0.004608294931
[105] B="Baseline" | C="2B" | D="Don't know of any benefits"
    A,E:J  entered values: A=2, E=120, F=35, G=85, H=0.2743710692, I=0.1497695853, J=0.386328725
[106] B="Baseline" | C="6B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:I  entered values: A=6, E=1, F=1, G=0, H=0.001377410468, I=0.005376344086
[107] B="Baseline" | C="3B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=3, E=3, F=0, G=3, H=0.003036437247, J=0.005882352941
    I  EMPTY (no value, no formula)
[108] B="Baseline" | C="27B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=27, E=397, F=360, G=37, H=0.7714884696, I=0.8345864662, J=0.08771929825
[109] B="Baseline" | C="31B" | D="Other people see you as good mother / caregiver"
    A,E:G,J  entered values: A=31, E=1, F=0, G=1, J=0.001865671642
    H  entered values: H=0.0008210180624  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[110] B="Baseline" | C="5B" | D="Prevent child from dying"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.001176470588, J=0.002688172043
    I  EMPTY (no value, no formula)
[111] B="Baseline" | C="10B" | D="Prevent child from dying"
    A,E:J  entered values: A=10, E=3, F=2, G=1, H=0.003086419753, I=0.003891050584, J=0.001297016861
[112] B="Baseline" | C="6B" | D="Prevent child from dying"
    A,E:J  entered values: A=6, E=5, F=2, G=3, H=0.01239669421, I=0.01612903226, J=0.03225806452
[113] B="Baseline" | C="13B" | D="Prevent child from dying"
    A,E:I  entered values: A=13, E=2, F=2, G=0, H=0.004237288136, I=0.00625
[114] B="Baseline" | C="21B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=21, E=2, F=2, G=0, H=0.003260869565, I=0.004437869822
[115] B="Control" | C="24A" | D="Don't know of any benefits"
    A,E:I  entered values: A=24, E=311, F=119, G=192, H=0.635523614, I=0.5537383178
    J  entered values: J=0.8925233645  fmt 0.00E+00
[116] B="Baseline" | C="20B" | D="Other"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.002525252525, J=0.007518796992
    I  EMPTY (no value, no formula)
[117] B="Baseline" | C="4B" | D="Other"
    A,E:H,J  entered values: A=4, E=1, F=0, G=1, H=0.00234741784, J=0.006666666667
    I  EMPTY (no value, no formula)
[118] B="Baseline" | C="8B" | D="Other"
    A,E:I  entered values: A=8, E=1, F=1, G=0, H=0.002298850575, I=0.005235602094
[119] B="Baseline" | C="9B" | D="Prevent child from dying"
    A,E:I  entered values: A=9, E=1, F=1, G=0, H=0.001030927835, I=0.003521126761
[120] B="Baseline" | C="17B" | D="Other"
    A,E:H,J  entered values: A=17, E=1, F=0, G=1, H=0.001207729469, J=0.001831501832
    I  EMPTY (no value, no formula)
[121] B="Baseline" | C="7B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=7, E=1, F=1, G=0, H=0.002369668246, I=0.003174603175
[122] B="Baseline" | C="15B" | D="Protect other people from getting sick / getting disease"
    A,E:G,J  entered values: A=15, E=1, F=0, G=1, J=0.002164502165
    H  entered values: H=0.001689189189  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[123] B="Baseline" | C="16B" | D="Other people see you as good mother / caregiver"
    A,E:I  entered values: A=16, E=1, F=1, G=0, H=0.001213592233, I=0.001976284585
[124] B="Baseline" | C="11B" | D="Prevent child from dying"
    A,E:J  entered values: A=11, E=13, F=12, G=1, H=0.01863572433, I=0.02238095238, J=0.002857142857
[125] B="Baseline" | C="9B" | D="Other"
    A,E:G  entered values: A=9, E=1, F=1, G=0
    H:I  entered values: H=0.001030927835, I=0.003521126761  fmt 0.00E+00
[126] B="Baseline" | C="25B" | D="Prevent child from dying"
    A,E:J  entered values: A=25, E=80, F=51, G=29, H=0.06647788565, I=0.08783783784, J=0.05095720721
[127] B="Baseline" | C="5B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=5, E=3, F=3, G=0, H=0.003529411765, I=0.008064516129
[128] B="Baseline" | C="31B" | D="Other"
    A,E:H,J  entered values: A=31, E=3, F=0, G=3, H=0.004105090312, J=0.009328358209
    I  EMPTY (no value, no formula)
[129] B="Baseline" | C="30B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=30, E=1, F=0, G=1, H=0.001757469244, J=0.003472222222
    I  EMPTY (no value, no formula)
[130] B="Baseline" | C="8B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=8, E=4, F=3, G=1, H=0.004597701149, I=0.007853403141, J=0.002617801047
[131] B="Baseline" | C="5B" | D="Other"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.002352941176, J=0.005376344086
    I  EMPTY (no value, no formula)
[132] B="Baseline" | C="26B" | D="Protect other people from getting sick / getting disease"
    A,E:G  entered values: A=26, E=1, F=1, G=0
    H:I  entered values: H=0.0008305647841, I=0.0009842519685  fmt 0.00E+00
[133] B="Baseline" | C="30B" | D="Other"
    A,E:G,I:J  entered values: A=30, E=5, F=1, G=4, I=0.003472222222, J=0.01215277778
    H  entered values: H=0.007908611599  fmt 0.00E+00
[134] B="Baseline" | C="19B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=19, E=1, F=0, G=1, H=0.002506265664, J=0.004464285714
    I  EMPTY (no value, no formula)
[135] B="Baseline" | C="3B" | D="Prevent child from dying"
    A,E:I  entered values: A=3, E=1, F=1, G=0, H=0.001012145749, I=0.001960784314
[136] B="Baseline" | C="21B" | D="Prevent child from dying"
    A,E:G,I  entered values: A=21, E=5, F=4, G=1, I=0.007396449704
    H,J  entered values: H=0.00652173913, J=0.001479289941  fmt 0.00E+00
[137] B="Baseline" | C="1B" | D="Other"
    A,E:G,J  entered values: A=1, E=2, F=0, G=2, J=0.007092198582
    H  entered values: H=0.003968253968  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[138] B="Baseline" | C="3B" | D="Other"
    A,E:J  entered values: A=3, E=3, F=1, G=2, H=0.006072874494, I=0.003921568627, J=0.007843137255
[139] B="Baseline" | C="16B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=16, E=319, F=226, G=93, H=0.7487864078, I=0.8675889328, J=0.3517786561
[140] B="Baseline" | C="12B" | D="Don't know of any benefits"
    A,E:J  entered values: A=12, E=87, F=27, G=60, H=0.2443820225, I=0.1125, J=0.25
[141] B="Baseline" | C="18B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=18, E=404, F=357, G=47, H=0.7996031746, I=0.8557692308, J=0.1129807692
[142] B="Baseline" | C="3B" | D="Don't know of any benefits"
    A,E:G,I  entered values: A=3, E=171, F=39, G=132, I=0.1529411765
    H,J  entered values: H=0.3461538462, J=0.5176470588  fmt 0.00E+00
[143] B="Baseline" | C="8B" | D="Don't know of any benefits"
    A,E:G,I  entered values: A=8, E=149, F=31, G=118, I=0.1596858639
    H,J  entered values: H=0.3402298851, J=0.6151832461  fmt 0.00E+00
[144] B="Baseline" | C="25B" | D="Protect other people from getting sick / getting disease"
    A,E:G,I  entered values: A=25, E=15, F=9, G=6, I=0.01126126126
    H,J  entered values: H=0.01038295577, J=0.01041666667  fmt 0.00E+00
[145] B="Baseline" | C="31B" | D="Prevent child from dying"
    A,E:G  entered values: A=31, E=1, F=0, G=1
    H,J  entered values: H=0.0008210180624, J=0.001865671642  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[146] B="Baseline" | C="17B" | D="Prevent child from dying"
    A,E:G,I  entered values: A=17, E=5, F=5, G=0, I=0.009157509158
    H  entered values: H=0.006038647343  fmt 0.00E+00
[147] B="Baseline" | C="17B" | D="Protect other people from getting sick / getting disease"
    A,E:G,I  entered values: A=17, E=1, F=1, G=0, I=0.003663003663
    H  entered values: H=0.002415458937  fmt 0.00E+00
[148] B="Baseline" | C="32B" | D="Other"
    A,E:J  entered values: A=32, E=16, F=11, G=5, H=0.03340292276, I=0.0390070922, J=0.01773049645
[149] B="Baseline" | C="32B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=32, E=359, F=246, G=113, H=0.7407794015, I=0.8687943262, J=0.3894799054
[150] B="Baseline" | C="32B" | D="Don't know of any benefits"
    A,E:J  entered values: A=32, E=104, F=25, G=79, H=0.2157272095, I=0.08865248227, J=0.2777777778
[151] B="Baseline" | C="32B" | D="Prevent child from dying"
    A,E:J  entered values: A=32, E=7, F=1, G=6, H=0.006958942241, I=0.001773049645, J=0.01004728132
[152] B="Baseline" | C="32B" | D="Other people see you as good mother / caregiver"
    A,E:H,J  entered values: A=32, E=1, F=0, G=1, H=0.002087682672, J=0.003546099291
    I  EMPTY (no value, no formula)
[153] B="Baseline" | C="32B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=32, E=1, F=1, G=0, H=0.001043841336, I=0.001773049645
[154] B="Baseline" | C="33B" | D="Don't know of any benefits"
    A,E:J  entered values: A=33, E=117, F=30, G=87, H=0.1981292517, I=0.0695754717, J=0.2051886792
[155] B="Baseline" | C="33B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=33, E=470, F=393, G=77, H=0.7879818594, I=0.911163522, J=0.1816037736
[156] B="Baseline" | C="33B" | D="Prevent child from dying"
    A,E:I  entered values: A=33, E=13, F=13, G=0, H=0.01077097506, I=0.01493710692
[157] B="Baseline" | C="33B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=33, E=2, F=2, G=0, H=0.00141723356, I=0.001965408805
[158] B="Baseline" | C="33B" | D="Caregivers to spend time with friends / other women at the clinic"
    A,E:I  entered values: A=33, E=1, F=1, G=0, H=0.001700680272, I=0.002358490566
[159] B="Baseline" | C="34B" | D="Other"
    A,E:J  entered values: A=34, E=23, F=17, G=6, H=0.04308617234, I=0.03846153846, J=0.01488833747
[160] B="Baseline" | C="34B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=34, E=428, F=365, G=63, H=0.8476953908, I=0.8945409429, J=0.1550868486
[161] B="Baseline" | C="34B" | D="Don't know of any benefits"
    A,E:J  entered values: A=34, E=50, F=23, G=27, H=0.09919839679, I=0.05583126551, J=0.06699751861
[162] B="Baseline" | C="34B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=34, E=3, F=2, G=1, H=0.004008016032, I=0.003722084367, J=0.001240694789
[163] B="Baseline" | C="34B" | D="Prevent child from dying"
    A,E:I  entered values: A=34, E=4, F=4, G=0, H=0.004008016032, I=0.004962779156
[164] B="Baseline" | C="34B" | D="Caregivers to spend time with friends / other women at the clinic"
    A,E:I  entered values: A=34, E=1, F=1, G=0, H=0.001002004008, I=0.001240694789
[165] B="Baseline" | C="34B" | D="Caregivers feel like they are good mothers / caregivers"
    A,E:I  entered values: A=34, E=1, F=1, G=0, H=0.001002004008, I=0.001240694789
[166] B="Baseline" | C="35B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=35, E=368, F=283, G=85, H=0.6733333333, I=0.8405572755, J=0.253869969
[167] B="Baseline" | C="35B" | D="Don't know of any benefits"
    A,E:J  entered values: A=35, E=156, F=41, G=115, H=0.2961904762, I=0.1253869969, J=0.3560371517
[168] B="Baseline" | C="35B" | D="Prevent child from dying"
    A,E:J  entered values: A=35, E=27, F=21, G=6, H=0.02571428571, I=0.03250773994, J=0.009287925697
[169] B="Baseline" | C="35B" | D="Other"
    A,E:H,J  entered values: A=35, E=1, F=0, G=1, H=0.001904761905, J=0.003095975232
    I  EMPTY (no value, no formula)
[170] B="Baseline" | C="35B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=35, E=1, F=1, G=0, H=0.0009523809524, I=0.001547987616
[171] B="Baseline" | C="35B" | D="Caregivers feel like they are good mothers / caregivers"
    A,E:H,J  entered values: A=35, E=1, F=0, G=1, H=0.001904761905, J=0.003095975232
    I  EMPTY (no value, no formula)
[172] B="Baseline" | C="36B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=36, E=413, F=336, G=77, H=0.7951456311, I=0.8938172043, J=0.2069892473
[173] B="Baseline" | C="36B" | D="Other"
    A,E:J  entered values: A=36, E=8, F=7, G=1, H=0.009708737864, I=0.01075268817, J=0.002688172043
[174] B="Baseline" | C="36B" | D="Don't know of any benefits"
    A,E:J  entered values: A=36, E=101, F=36, G=65, H=0.1951456311, I=0.09543010753, J=0.1747311828
```
