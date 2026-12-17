# CP4. Vaccination Benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Benefit" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="10B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=10, E=327, F=235, G=92, H=0.7438271605, I=0.9007782101, J=0.3495460441
[3] B="Baseline" | C="12B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=12, E=253, F=206, G=47, H=0.7008426966, I=0.84375, J=0.1958333333
[4] B="Baseline" | C="14B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=14, E=292, F=206, G=86, H=0.7046568627, I=0.812, J=0.338
[5] B="Baseline" | C="17B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=17, E=341, F=252, G=89, H=0.8152173913, I=0.9120879121, J=0.3241758242
[6] B="Baseline" | C="19B" | D="Prevent child from dying"
    A,E:J  entered values: A=19, E=19, F=18, G=1, H=0.02380952381, I=0.04017857143, J=0.002232142857
[7] B="Baseline" | C="3B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=3, E=320, F=215, G=105, H=0.6437246964, I=0.8411764706, J=0.4058823529
[8] B="Baseline" | C="25B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=25, E=350, F=202, G=148, H=0.4985167206, I=0.5929054054, J=0.4479166667
[9] B="Baseline" | C="15B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=15, E=249, F=217, G=32, H=0.839527027, I=0.9393939394, J=0.1363636364
[10] B="Control" | C="24A" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=24, E=175, F=93, G=82, H=0.3552361396, I=0.4299065421, J=0.3785046729
[11] B="Baseline" | C="8B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=8, E=287, F=160, G=127, H=0.6448275862, I=0.8167539267, J=0.6518324607
[12] B="Baseline" | C="9B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=9, E=283, F=109, G=174, H=0.5804123711, I=0.7570422535, J=1.225352113
[13] B="Baseline" | C="1B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=1, E=336, F=239, G=97, H=0.646494709, I=0.81678487, J=0.3386524823
[14] B="Baseline" | C="20B" | D="Don't know of any benefits"
    A,E:J  entered values: A=20, E=236, F=58, G=178, H=0.595959596, I=0.4360902256, J=1.338345865
[15] B="Baseline" | C="14B" | D="Don't know of any benefits"
    A,E:J  entered values: A=14, E=106, F=38, G=68, H=0.2585784314, I=0.152, J=0.27
[16] B="Baseline" | C="16B" | D="Don't know of any benefits"
    A,E:J  entered values: A=16, E=74, F=18, G=56, H=0.1735436893, I=0.06324110672, J=0.2193675889
[17] B="Baseline" | C="26B" | D="Don't know of any benefits"
    A,E:J  entered values: A=26, E=77, F=40, G=37, H=0.1237541528, I=0.07480314961, J=0.0718503937
[18] B="Baseline" | C="9B" | D="Don't know of any benefits"
    A,E:J  entered values: A=9, E=203, F=34, G=169, H=0.4175257732, I=0.235915493, J=1.190140845
[19] B="Baseline" | C="26B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=26, E=524, F=467, G=57, H=0.8139534884, I=0.8661417323, J=0.09842519685
[20] B="Baseline" | C="19B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=19, E=281, F=193, G=88, H=0.6754385965, I=0.8169642857, J=0.3861607143
[21] B="Baseline" | C="25B" | D="Don't know of any benefits"
    A,E:J  entered values: A=25, E=262, F=92, G=170, H=0.4173408846, I=0.3012387387, J=0.5701013514
[22] B="Baseline" | C="5B" | D="Don't know of any benefits"
    A,E:J  entered values: A=5, E=121, F=21, G=100, H=0.2835294118, I=0.1102150538, J=0.5376344086
[23] B="Baseline" | C="6B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=6, E=194, F=73, G=121, H=0.5303030303, I=0.7688172043, J=1.301075269
[24] B="Baseline" | C="17B" | D="Don't know of any benefits"
    A,E:J  entered values: A=17, E=73, F=21, G=52, H=0.1751207729, I=0.07509157509, J=0.1904761905
[25] B="Baseline" | C="4B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=4, E=298, F=132, G=166, H=0.6740654206, I=0.8333333333, J=1.09
[26] B="Baseline" | C="11B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=11, E=362, F=290, G=72, H=0.7517580872, I=0.8123809524, J=0.2057142857
[27] B="Baseline" | C="19B" | D="Don't know of any benefits"
    A,E:J  entered values: A=19, E=107, F=28, G=79, H=0.2669172932, I=0.1227678571, J=0.3526785714
[28] B="Baseline" | C="20B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=20, E=159, F=75, G=84, H=0.3766835017, I=0.5213032581, J=0.6002506266
[29] B="Baseline" | C="7B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=7, E=361, F=288, G=73, H=0.8530805687, I=0.9126984127, J=0.2301587302
[30] B="Baseline" | C="2B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=2, E=310, F=186, G=124, H=0.7224842767, I=0.8456221198, J=0.5660522273
[31] B="Baseline" | C="4B" | D="Don't know of any benefits"
    A,E:J  entered values: A=4, E=129, F=18, G=111, H=0.3014018692, I=0.12, J=0.74
[32] B="Baseline" | C="7B" | D="Don't know of any benefits"
    A,E:J  entered values: A=7, E=62, F=27, G=35, H=0.144549763, I=0.08412698413, J=0.1095238095
[33] B="Baseline" | C="26B" | D="Prevent child from dying"
    A,E:J  entered values: A=26, E=54, F=43, G=11, H=0.04485049834, I=0.04232283465, J=0.01082677165
[34] B="Baseline" | C="10B" | D="Prevent child from dying"
    A,E:J  entered values: A=10, E=3, F=2, G=1, H=0.003086419753, I=0.003891050584, J=0.001297016861
[35] B="Baseline" | C="6B" | D="Don't know of any benefits"
    A,E:J  entered values: A=6, E=166, F=20, G=146, H=0.455922865, I=0.2096774194, J=1.569892473
[36] B="Baseline" | C="1B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=1, E=15, F=13, G=2, H=0.01653439153, I=0.02423167849, J=0.005319148936
[37] B="Baseline" | C="15B" | D="Don't know of any benefits"
    A,E:J  entered values: A=15, E=47, F=14, G=33, H=0.1587837838, I=0.06060606061, J=0.1428571429
[38] B="Baseline" | C="10B" | D="Don't know of any benefits"
    A,E:J  entered values: A=10, E=106, F=23, G=83, H=0.244212963, I=0.08754863813, J=0.3229571984
[39] B="Baseline" | C="11B" | D="Don't know of any benefits"
    A,E:J  entered values: A=11, E=112, F=61, G=51, H=0.2296061885, I=0.1652380952, J=0.1457142857
[40] B="Baseline" | C="1B" | D="Don't know of any benefits"
    A,E:J  entered values: A=1, E=165, F=43, G=122, H=0.3253968254, I=0.1507092199, J=0.4308510638
[41] B="Baseline" | C="20B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=20, E=2, F=1, G=1, H=0.001683501684, I=0.002506265664, J=0.002506265664
[42] B="Baseline" | C="19B" | D="Other"
    A,E:J  entered values: A=19, E=14, F=5, G=9, H=0.0313283208, I=0.02008928571, J=0.03571428571
[43] B="Baseline" | C="8B" | D="Prevent child from dying"
    A,E:J  entered values: A=8, E=7, F=4, G=3, H=0.008045977011, I=0.01047120419, J=0.007853403141
[44] B="Baseline" | C="16B" | D="Other"
    A,E:J  entered values: A=16, E=22, F=13, G=9, H=0.05097087379, I=0.04743083004, J=0.03557312253
[45] B="Baseline" | C="16B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=16, E=18, F=9, G=9, H=0.02548543689, I=0.01976284585, J=0.02173913043
[46] B="Baseline" | C="4B" | D="Prevent child from dying"
    A,E:J  entered values: A=4, E=18, F=14, G=4, H=0.02102803738, I=0.04666666667, J=0.01333333333
[47] B="Baseline" | C="12B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:J  entered values: A=12, E=13, F=5, G=8, H=0.03651685393, I=0.02083333333, J=0.03333333333
[48] B="Baseline" | C="18B" | D="Don't know of any benefits"
    A,E:J  entered values: A=18, E=99, F=59, G=40, H=0.1954365079, I=0.140625, J=0.09615384615
[49] B="Baseline" | C="10B" | D="Other"
    A,E:J  entered values: A=10, E=2, F=1, G=1, H=0.001929012346, I=0.001945525292, J=0.001297016861
[50] B="Baseline" | C="17B" | D="Other"
    A,E:H,J  entered values: A=17, E=1, F=0, G=1, H=0.001207729469, J=0.001831501832
    I  EMPTY (no value, no formula)
[51] B="Baseline" | C="8B" | D="Other"
    A,E:I  entered values: A=8, E=1, F=1, G=0, H=0.002298850575, I=0.005235602094
[52] B="Baseline" | C="25B" | D="Other"
    A,E:J  entered values: A=25, E=5, F=2, G=3, H=0.007281553398, I=0.006756756757, J=0.008445945946
[53] B="Baseline" | C="9B" | D="Prevent child from dying"
    A,E:I  entered values: A=9, E=1, F=1, G=0, H=0.001030927835, I=0.003521126761
[54] B="Baseline" | C="14B" | D="Other"
    A,E:J  entered values: A=14, E=10, F=5, G=5, H=0.02450980392, I=0.02, J=0.02
[55] B="Baseline" | C="14B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=14, E=6, F=4, G=2, H=0.007352941176, I=0.008, J=0.004
[56] B="Baseline" | C="6B" | D="Prevent child from dying"
    A,E:J  entered values: A=6, E=5, F=2, G=3, H=0.01239669421, I=0.01612903226, J=0.03225806452
[57] B="Baseline" | C="13B" | D="Don't know of any benefits"
    A,E:J  entered values: A=13, E=82, F=20, G=62, H=0.2316384181, I=0.08333333333, J=0.2583333333
[58] B="Baseline" | C="7B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=7, E=1, F=1, G=0, H=0.002369668246, I=0.003174603175
[59] B="Baseline" | C="11B" | D="Prevent child from dying"
    A,E:J  entered values: A=11, E=13, F=12, G=1, H=0.01863572433, I=0.02238095238, J=0.002857142857
[60] B="Baseline" | C="16B" | D="Other people see you as good mother / caregiver"
    A,E:I  entered values: A=16, E=1, F=1, G=0, H=0.001213592233, I=0.001976284585
[61] B="Baseline" | C="13B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=13, E=2, F=2, G=0, H=0.002824858757, I=0.004166666667
[62] B="Baseline" | C="9B" | D="Other"
    A,E:I  entered values: A=9, E=1, F=1, G=0, H=0.001030927835, I=0.003521126761
[63] B="Baseline" | C="2B" | D="Prevent child from dying"
    A,E:H,J  entered values: A=2, E=1, F=0, G=1, H=0.000786163522, J=0.00153609831
    I  EMPTY (no value, no formula)
[64] B="Baseline" | C="18B" | D="Other"
    A,E:J  entered values: A=18, E=2, F=1, G=1, H=0.002976190476, I=0.001201923077, J=0.002403846154
[65] B="Baseline" | C="15B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=15, E=1, F=0, G=1, H=0.001689189189, J=0.002164502165
    I  EMPTY (no value, no formula)
[66] B="Baseline" | C="16B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=16, E=319, F=226, G=93, H=0.7487864078, I=0.8675889328, J=0.3517786561
[67] B="Baseline" | C="18B" | D="Prevent child from dying"
    A,E:I  entered values: A=18, E=2, F=2, G=0, H=0.001984126984, I=0.002403846154
[68] B="Baseline" | C="14B" | D="Prevent child from dying"
    A,E:I  entered values: A=14, E=4, F=4, G=0, H=0.004901960784, I=0.008
[69] B="Baseline" | C="5B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=5, E=3, F=3, G=0, H=0.003529411765, I=0.008064516129
[70] B="Baseline" | C="20B" | D="Prevent child from dying"
    A,E:J  entered values: A=20, E=19, F=11, G=8, H=0.02314814815, I=0.04010025063, J=0.02882205514
[71] B="Baseline" | C="1B" | D="Prevent child from dying"
    A,E:J  entered values: A=1, E=8, F=5, G=3, H=0.007605820106, I=0.008274231678, J=0.005319148936
[72] B="Baseline" | C="13B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:J  entered values: A=13, E=10, F=8, G=2, H=0.02824858757, I=0.03333333333, J=0.008333333333
[73] B="Baseline" | C="3B" | D="Other"
    A,E:J  entered values: A=3, E=3, F=1, G=2, H=0.006072874494, I=0.003921568627, J=0.007843137255
[74] B="Baseline" | C="8B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=8, E=4, F=3, G=1, H=0.004597701149, I=0.007853403141, J=0.002617801047
[75] B="Baseline" | C="10B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=10, E=6, F=3, G=3, H=0.006944444444, I=0.005836575875, J=0.005836575875
[76] B="Baseline" | C="2B" | D="Other"
    A,E:I  entered values: A=2, E=1, F=1, G=0, H=0.002358490566, I=0.004608294931
[77] B="Baseline" | C="19B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=19, E=1, F=0, G=1, H=0.002506265664, J=0.004464285714
    I  EMPTY (no value, no formula)
[78] B="Control" | C="24A" | D="Other"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.004106776181, I=0.004672897196, J=0.004672897196
[79] B="Baseline" | C="20B" | D="Other"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.002525252525, J=0.007518796992
    I  EMPTY (no value, no formula)
[80] B="Baseline" | C="3B" | D="Prevent child from dying"
    A,E:I  entered values: A=3, E=1, F=1, G=0, H=0.001012145749, I=0.001960784314
[81] B="Control" | C="24A" | D="Prevent child from dying"
    A,E:I  entered values: A=24, E=3, F=3, G=0, H=0.005133470226, I=0.01168224299
[82] B="Baseline" | C="26B" | D="Other"
    A,E:J  entered values: A=26, E=13, F=10, G=3, H=0.01495016611, I=0.01377952756, J=0.003937007874
[83] B="Baseline" | C="12B" | D="Prevent child from dying"
    A,E:J  entered values: A=12, E=10, F=9, G=1, H=0.01825842697, I=0.02291666667, J=0.004166666667
[84] B="Baseline" | C="4B" | D="Other"
    A,E:H,J  entered values: A=4, E=1, F=0, G=1, H=0.002336448598, J=0.006666666667
    I  EMPTY (no value, no formula)
[85] B="Baseline" | C="26B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=26, E=1, F=1, G=0, H=0.0008305647841, I=0.0009842519685
[86] B="Baseline" | C="5B" | D="Prevent child from dying"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.001176470588, J=0.002688172043
    I  EMPTY (no value, no formula)
[87] B="Baseline" | C="13B" | D="Prevent child from dying"
    A,E:I  entered values: A=13, E=2, F=2, G=0, H=0.004237288136, I=0.00625
[88] B="Baseline" | C="2B" | D="Don't know of any benefits"
    A,E:J  entered values: A=2, E=120, F=35, G=85, H=0.2743710692, I=0.1497695853, J=0.386328725
[89] B="Baseline" | C="3B" | D="Protect other people from getting sick / getting disease"
    A,E:H,J  entered values: A=3, E=3, F=0, G=3, H=0.003036437247, J=0.005882352941
    I  EMPTY (no value, no formula)
[90] B="Baseline" | C="6B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:I  entered values: A=6, E=1, F=1, G=0, H=0.001377410468, I=0.005376344086
[91] B="Baseline" | C="25B" | D="Prevent child from dying"
    A,E:J  entered values: A=25, E=80, F=51, G=29, H=0.06647788565, I=0.08783783784, J=0.05095720721
[92] B="Baseline" | C="5B" | D="Other"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.002352941176, J=0.005376344086
    I  EMPTY (no value, no formula)
[93] B="Baseline" | C="26B" | D="Other people see you as good mother / caregiver"
    A,E:I  entered values: A=26, E=1, F=1, G=0, H=0.001661129568, I=0.001968503937
[94] B="Baseline" | C="1B" | D="Other"
    A,E:H,J  entered values: A=1, E=2, F=0, G=2, H=0.003968253968, J=0.007092198582
    I  EMPTY (no value, no formula)
[95] B="Baseline" | C="4B" | D="Caregivers get an incentive if they bring their child for vaccination"
    A,E:H,J  entered values: A=4, E=1, F=0, G=1, H=0.001168224299, J=0.003333333333
    I  EMPTY (no value, no formula)
[96] B="Baseline" | C="13B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=13, E=261, F=211, G=50, H=0.7330508475, I=0.8729166667, J=0.2083333333
[97] B="Baseline" | C="5B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=5, E=304, F=166, G=138, H=0.7094117647, I=0.8817204301, J=0.7392473118
[98] B="Control" | C="24A" | D="Don't know of any benefits"
    A,E:J  entered values: A=24, E=311, F=119, G=192, H=0.635523614, I=0.5537383178, J=0.8925233645
[99] B="Baseline" | C="12B" | D="Don't know of any benefits"
    A,E:J  entered values: A=12, E=87, F=27, G=60, H=0.2443820225, I=0.1125, J=0.25
[100] B="Baseline" | C="18B" | D="Prevent child from getting sick / getting disease"
    A,E:J  entered values: A=18, E=404, F=357, G=47, H=0.7996031746, I=0.8557692308, J=0.1129807692
[101] B="Baseline" | C="3B" | D="Don't know of any benefits"
    A,E:J  entered values: A=3, E=171, F=39, G=132, H=0.3461538462, I=0.1529411765, J=0.5176470588
[102] B="Baseline" | C="8B" | D="Don't know of any benefits"
    A,E:J  entered values: A=8, E=149, F=31, G=118, H=0.3402298851, I=0.1596858639, J=0.6151832461
[103] B="Baseline" | C="25B" | D="Protect other people from getting sick / getting disease"
    A,E:J  entered values: A=25, E=15, F=9, G=6, H=0.01038295577, I=0.01126126126, J=0.01041666667
[104] B="Baseline" | C="17B" | D="Protect other people from getting sick / getting disease"
    A,E:I  entered values: A=17, E=1, F=1, G=0, H=0.002415458937, I=0.003663003663
[105] B="Baseline" | C="17B" | D="Prevent child from dying"
    A,E:I  entered values: A=17, E=5, F=5, G=0, H=0.006038647343, I=0.009157509158
```
