# CP3. Vaccination Risks

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Risk" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="10B" | D="Don't know of any risks"
    A,E:J  entered values: A=10, E=395, F=230, G=165, H=0.9143518519, I=0.8949416342, J=0.6420233463
[3] B="Baseline" | C="14B" | D="Don't know of any risks"
    A,E:J  entered values: A=14, E=347, F=206, G=141, H=0.8504901961, I=0.824, J=0.564
[4] B="Baseline" | C="16B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=16, E=4, F=3, G=1, H=0.008090614887, I=0.009222661397, J=0.00395256917
[5] B="Baseline" | C="17B" | D="Don't know of any risks"
    A,E:J  entered values: A=17, E=327, F=198, G=129, H=0.788647343, I=0.7234432234, J=0.4725274725
[6] B="Baseline" | C="22B" | D="Don't know of any risks"
    A,E:J  entered values: A=22, E=469, F=441, G=28, H=0.9894514768, I=0.991011236, J=0.06292134831
[7] B="Baseline" | C="28B" | D="Don't know of any risks"
    A,E:J  entered values: A=28, E=625, F=490, G=135, H=0.9652241113, I=0.9654832347, J=0.2662721893
[8] B="Baseline" | C="2B" | D="Don't know of any risks"
    A,E:J  entered values: A=2, E=382, F=183, G=199, H=0.8997641509, I=0.8410138249, J=0.9170506912
[9] B="Baseline" | C="5B" | D="Don't know of any risks"
    A,E:J  entered values: A=5, E=384, F=160, G=224, H=0.9023529412, I=0.8575268817, J=1.204301075
[10] B="Baseline" | C="13B" | D="Don't know of any risks"
    A,E:J  entered values: A=13, E=322, F=216, G=106, H=0.9096045198, I=0.9, J=0.4416666667
[11] B="Baseline" | C="17B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=17, E=10, F=8, G=2, H=0.01771336554, I=0.02136752137, J=0.005494505495
[12] B="Baseline" | C="21B" | D="Don't know of any risks"
    A,E:J  entered values: A=21, E=427, F=315, G=112, H=0.9239130435, I=0.9289940828, J=0.3284023669
[13] B="Baseline" | C="26B" | D="Don't know of any risks"
    A,E:J  entered values: A=26, E=545, F=460, G=85, H=0.9044850498, I=0.905511811, J=0.1663385827
[14] B="Baseline" | C="3B" | D="Don't know of any risks"
    A,E:J  entered values: A=3, E=461, F=247, G=214, H=0.9331983806, I=0.968627451, J=0.8392156863
[15] B="Baseline" | C="9B" | D="Fever"
    A,E:J  entered values: A=9, E=40, F=12, G=28, H=0.06426116838, I=0.06220657277, J=0.1572769953
[16] B="Baseline" | C="15B" | D="Don't know of any risks"
    A,E:J  entered values: A=15, E=261, F=197, G=64, H=0.8800675676, I=0.8506493506, J=0.2770562771
[17] B="Baseline" | C="1B" | D="Don't know of any risks"
    A,E:J  entered values: A=1, E=465, F=262, G=203, H=0.9203042328, I=0.9249408983, J=0.719858156
[18] B="Baseline" | C="20B" | D="Severe pain"
    A,E:J  entered values: A=20, E=6, F=2, G=4, H=0.01094276094, I=0.01002506266, J=0.02255639098
[19] B="Baseline" | C="29B" | D="Don't know of any risks"
    A,E:J  entered values: A=29, E=571, F=536, G=35, H=0.8767334361, I=0.8719412724, J=0.05628058728
[20] B="Baseline" | C="31B" | D="Don't know of any risks"
    A,E:J  entered values: A=31, E=567, F=247, G=320, H=0.9277504105, I=0.9179104478, J=1.190298507
[21] B="Baseline" | C="20B" | D="Don't know of any risks"
    A,E:G,J  entered values: A=20, E=380, F=128, G=252, J=1.890977444
    H:I  entered values: H=0.9583333333, I=0.962406015  fmt 0.00E+00
[22] B="Baseline" | C="23B" | D="Don't know of any risks"
    A,E:J  entered values: A=23, E=553, F=514, G=39, H=0.7800565771, I=0.7730015083, J=0.05882352941
[23] B="Baseline" | C="12B" | D="Don't know of any risks"
    A,E:J  entered values: A=12, E=304, F=192, G=112, H=0.8525280899, I=0.7979166667, J=0.4666666667
[24] B="Baseline" | C="23B" | D="Fever"
    A,E:J  entered values: A=23, E=143, F=140, G=3, H=0.198019802, I=0.2066365008, J=0.004524886878
[25] B="Baseline" | C="6B" | D="Don't know of any risks"
    A,E:J  entered values: A=6, E=335, F=86, G=249, H=0.9228650138, I=0.9247311828, J=2.677419355
[26] B="Baseline" | C="7B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=7, E=12, F=9, G=3, H=0.02369668246, I=0.02222222222, J=0.009523809524
[27] B="Baseline" | C="9B" | D="Don't know of any risks"
    A,E:J  entered values: A=9, E=414, F=116, G=298, H=0.8525773196, I=0.8169014085, J=2.095070423
[28] B="Baseline" | C="11B" | D="Don't know of any risks"
    A,E:J  entered values: A=11, E=431, F=311, G=120, H=0.9082278481, I=0.8871428571, J=0.3428571429
[29] B="Baseline" | C="14B" | D="Severe pain"
    A,E:J  entered values: A=14, E=16, F=9, G=7, H=0.0300245098, I=0.028, J=0.021
[30] B="Baseline" | C="20B" | D="Other medical side effects"
    A,E:G,I:J  entered values: A=20, E=2, F=1, G=1, I=0.007518796992, J=0.007518796992
    H  entered values: H=0.005050505051  fmt 0.00E+00
[31] B="Baseline" | C="24B" | D="Don't know of any risks"
    A,E:J  entered values: A=24, E=486, F=244, G=242, H=0.8875685558, I=0.8758992806, J=0.8705035971
[32] B="Baseline" | C="25B" | D="Don't know of any risks"
    A,E:J  entered values: A=25, E=539, F=248, G=291, H=0.8685275081, I=0.8336148649, J=0.9797297297
[33] B="Baseline" | C="2B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=2, E=14, F=9, G=5, H=0.02535377358, I=0.02880184332, J=0.02073732719
[34] B="Baseline" | C="4B" | D="Don't know of any risks"
    A,E:J  entered values: A=4, E=339, F=98, G=241, H=0.794600939, I=0.6533333333, J=1.603333333
[35] B="Baseline" | C="7B" | D="Don't know of any risks"
    A,E:J  entered values: A=7, E=396, F=294, G=102, H=0.9383886256, I=0.9333333333, J=0.3238095238
[36] B="Baseline" | C="29B" | D="Fever"
    A,E:I  entered values: A=29, E=40, F=39, G=1, H=0.06009244992, I=0.06280587276
    J  entered values: J=0.0008156606852  fmt 0.00E+00
[37] B="Baseline" | C="25B" | D="Other"
    A,E:J  entered values: A=25, E=10, F=6, G=4, H=0.01618122977, I=0.02027027027, J=0.01351351351
[38] B="Baseline" | C="6B" | D="Fever"
    A,E:J  entered values: A=6, E=8, F=5, G=3, H=0.01882460973, I=0.04121863799, J=0.03225806452
[39] B="Baseline" | C="17B" | D="Fever"
    A,E:J  entered values: A=17, E=70, F=62, G=8, H=0.1570048309, I=0.2124542125, J=0.02564102564
[40] B="Baseline" | C="16B" | D="Don't know of any risks"
    A,E:J  entered values: A=16, E=386, F=235, G=151, H=0.9368932039, I=0.9288537549, J=0.5968379447
[41] B="Baseline" | C="20B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=20, E=7, F=3, G=4, H=0.01473063973, I=0.01378446115, J=0.03007518797
[42] B="Control" | C="24A" | D="Don't know of any risks"
    A,E:G,I  entered values: A=24, E=465, F=202, G=263, I=0.941588785
    H,J  entered values: H=0.9507186858, J=1.221962617  fmt 0.00E+00
[43] B="Baseline" | C="31B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=31, E=4, F=3, G=1, H=0.005473453749, I=0.008706467662, J=0.003731343284
[44] B="Baseline" | C="24B" | D="Severe pain"
    A,E:J  entered values: A=24, E=48, F=24, G=24, H=0.05545399147, I=0.05575539568, J=0.05335731415
[45] B="Baseline" | C="27B" | D="Severe pain"
    A,E:J  entered values: A=27, E=48, F=41, G=7, H=0.06254367575, I=0.06474519632, J=0.01002506266
[46] B="Baseline" | C="3B" | D="Other"
    A,E:J  entered values: A=3, E=7, F=2, G=5, H=0.01214574899, I=0.007843137255, J=0.01568627451
[47] B="Baseline" | C="14B" | D="Other"
    A,E:J  entered values: A=14, E=6, F=1, G=5, H=0.01348039216, I=0.004, J=0.018
[48] B="Baseline" | C="18B" | D="Fever"
    A,E:J  entered values: A=18, E=72, F=61, G=11, H=0.1408730159, I=0.1442307692, J=0.02644230769
[49] B="Baseline" | C="30B" | D="Don't know of any risks"
    A,E:J  entered values: A=30, E=517, F=260, G=257, H=0.9033391916, I=0.8940972222, J=0.890625
[50] B="Baseline" | C="15B" | D="Fever"
    A,E:I  entered values: A=15, E=26, F=26, G=0, H=0.08277027027, I=0.1060606061
[51] B="Baseline" | C="15B" | D="Severe pain"
    A,E:G,I  entered values: A=15, E=4, F=4, G=0, I=0.01298701299
    H  entered values: H=0.01013513514  fmt 0.00E+00
[52] B="Baseline" | C="7B" | D="Fever"
    A,E:J  entered values: A=7, E=15, F=13, G=2, H=0.02488151659, I=0.03015873016, J=0.003174603175
[53] B="Baseline" | C="25B" | D="Severe pain"
    A,E:J  entered values: A=25, E=58, F=36, G=22, H=0.0508360302, I=0.06503378378, J=0.0411036036
[54] B="Baseline" | C="2B" | D="Severe pain"
    A,E:J  entered values: A=2, E=7, F=6, G=1, H=0.008844339623, I=0.01497695853, J=0.002304147465
[55] B="Baseline" | C="8B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=8, E=16, F=7, G=9, H=0.02835249042, I=0.02792321117, J=0.03664921466
[56] B="Baseline" | C="10B" | D="Allergic reaction"
    A,E:J  entered values: A=10, E=2, F=1, G=1, H=0.002314814815, I=0.001945525292, J=0.001945525292
[57] B="Baseline" | C="18B" | D="Don't know of any risks"
    A,E:J  entered values: A=18, E=422, F=347, G=75, H=0.8373015873, I=0.8341346154, J=0.1802884615
[58] B="Baseline" | C="10B" | D="Fever"
    A,E:J  entered values: A=10, E=20, F=18, G=2, H=0.04513888889, I=0.06809338521, J=0.007782101167
[59] B="Baseline" | C="27B" | D="Don't know of any risks"
    A,E:J  entered values: A=27, E=401, F=334, G=67, H=0.8385744235, I=0.8345864662, J=0.1679197995
[60] B="Baseline" | C="4B" | D="Other"
    A,E:J  entered values: A=4, E=17, F=9, G=8, H=0.02816901408, I=0.04666666667, J=0.03333333333
[61] B="Baseline" | C="25B" | D="Fever"
    A,E:J  entered values: A=25, E=36, F=20, G=16, H=0.02777777778, I=0.03040540541, J=0.02759009009
[62] B="Baseline" | C="21B" | D="Fever"
    A,E:J  entered values: A=21, E=19, F=13, G=6, H=0.03804347826, I=0.03550295858, J=0.01627218935
[63] B="Baseline" | C="29B" | D="Severe pain"
    A,E:I  entered values: A=29, E=34, F=34, G=0, H=0.05161787365, I=0.05464926591
[64] B="Baseline" | C="1B" | D="Fever"
    A,E:G,I:J  entered values: A=1, E=22, F=13, G=9, I=0.0378250591, J=0.01979905437
    H  entered values: H=0.03224206349  fmt 0.00E+00
[65] B="Baseline" | C="26B" | D="Allergic reaction"
    A,E:I  entered values: A=26, E=7, F=6, G=1, H=0.008305647841, I=0.008858267717
    J  entered values: J=0.0009842519685  fmt 0.00E+00
[66] B="Baseline" | C="27B" | D="Fever"
    A,E:J  entered values: A=27, E=58, F=48, G=10, H=0.08350803634, I=0.08228905597, J=0.01754385965
[67] B="Baseline" | C="16B" | D="Severe pain"
    A,E:J  entered values: A=16, E=8, F=5, G=3, H=0.01537216828, I=0.01515151515, J=0.009881422925
[68] B="Baseline" | C="6B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=6, E=5, F=1, G=4, H=0.01193755739, I=0.01075268817, J=0.03584229391
[69] B="Baseline" | C="11B" | D="Severe pain"
    A,E:J  entered values: A=11, E=23, F=21, G=2, H=0.04078762307, I=0.05095238095, J=0.004285714286
[70] B="Baseline" | C="29B" | D="Other"
    A,E:J  entered values: A=29, E=3, F=2, G=1, H=0.003852080123, I=0.002446982055, J=0.00163132137
[71] B="Baseline" | C="5B" | D="Severe pain"
    A,E:J  entered values: A=5, E=16, F=12, G=4, H=0.02745098039, I=0.04480286738, J=0.01792114695
[72] B="Baseline" | C="23B" | D="Severe pain"
    A,E:I  entered values: A=23, E=7, F=7, G=0, H=0.007779349364, I=0.008295625943
[73] B="Baseline" | C="5B" | D="Other medical side effects"
    A,E:H,J  entered values: A=5, E=2, F=0, G=2, H=0.001960784314, J=0.004480286738
    I  EMPTY (no value, no formula)
[74] B="Baseline" | C="14B" | D="Fever"
    A,E:J  entered values: A=14, E=43, F=35, G=8, H=0.09620098039, I=0.132, J=0.025
[75] B="Baseline" | C="3B" | D="Fever"
    A,E:J  entered values: A=3, E=17, F=3, G=14, H=0.03002699055, I=0.01176470588, J=0.04640522876
[76] B="Baseline" | C="13B" | D="Fever"
    A,E:J  entered values: A=13, E=22, F=20, G=2, H=0.05225988701, I=0.06875, J=0.008333333333
[77] B="Baseline" | C="13B" | D="Allergic reaction"
    A,E:G,I  entered values: A=13, E=1, F=1, G=0, I=0.001388888889
    H  entered values: H=0.0009416195857  fmt 0.00E+00
[78] B="Baseline" | C="18B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=18, E=5, F=5, G=0, H=0.006944444444, I=0.008413461538
[79] B="Baseline" | C="10B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=10, E=7, F=5, G=2, H=0.01041666667, I=0.01167315175, J=0.005836575875
[80] B="Baseline" | C="22B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=22, E=1, F=1, G=0, H=0.002109704641, I=0.002247191011
[81] B="Baseline" | C="26B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=26, E=3, F=2, G=1, H=0.003322259136, I=0.002952755906
    J  entered values: J=0.0009842519685  fmt 0.00E+00
[82] B="Baseline" | C="3B" | D="Severe pain"
    A,E:J  entered values: A=3, E=5, F=1, G=4, H=0.006747638327, I=0.003921568627, J=0.009150326797
[83] B="Baseline" | C="31B" | D="Allergic reaction"
    A,E:G  entered values: A=31, E=1, F=0, G=1
    H,J  entered values: H=0.0004105090312, J=0.0009328358209  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[84] B="Baseline" | C="31B" | D="Other"
    A,E:G,I  entered values: A=31, E=36, F=18, G=18, I=0.06094527363
    H,J  entered values: H=0.0535030104, J=0.06063432836  fmt 0.00E+00
[85] B="Baseline" | C="26B" | D="Other"
    A,E:G,I:J  entered values: A=26, E=17, F=15, G=2, I=0.02755905512, J=0.003937007874
    H  entered values: H=0.02657807309  fmt 0.00E+00
[86] B="Baseline" | C="18B" | D="Allergic reaction"
    A,E:G,I  entered values: A=18, E=2, F=2, G=0, I=0.002403846154
    H  entered values: H=0.001984126984  fmt 0.00E+00
[87] B="Baseline" | C="2B" | D="Fever"
    A,E:G,I  entered values: A=2, E=32, F=29, G=3, I=0.106374808
    H,J  entered values: H=0.05915880503, J=0.009216589862  fmt 0.00E+00
[88] B="Baseline" | C="21B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=21, E=7, F=4, G=3, H=0.01413043478, I=0.01035502959, J=0.008875739645
[89] B="Baseline" | C="4B" | D="Severe pain"
    A,E:I  entered values: A=4, E=37, F=28, G=9, H=0.0813771518, I=0.18
    J  entered values: J=0.05111111111  fmt 0.00E+00
[90] B="Baseline" | C="14B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=14, E=3, F=2, G=1, H=0.00612745098, I=0.008, J=0.002
[91] B="Baseline" | C="31B" | D="Severe pain"
    A,E:J  entered values: A=31, E=4, F=2, G=2, H=0.004652435687, I=0.003109452736, J=0.007462686567
[92] B="Baseline" | C="9B" | D="Severe pain"
    A,E:J  entered values: A=9, E=20, F=10, G=10, H=0.03436426117, I=0.05868544601, J=0.05868544601
[93] B="Baseline" | C="28B" | D="Violate other traditions"
    A,E:H,J  entered values: A=28, E=1, F=0, G=1, H=0.001545595054, J=0.001972386588
    I  EMPTY (no value, no formula)
[94] B="Baseline" | C="8B" | D="Severe pain"
    A,E:J  entered values: A=8, E=14, F=5, G=9, H=0.02260536398, I=0.02006980803, J=0.03141361257
[95] B="Baseline" | C="11B" | D="Fever"
    A,E:J  entered values: A=11, E=23, F=22, G=1, H=0.04184247539, I=0.05523809524, J=0.001428571429
[96] B="Baseline" | C="13B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=13, E=6, F=2, G=4, H=0.0131826742, I=0.002777777778, J=0.01666666667
[97] B="Baseline" | C="4B" | D="Infertility"
    A,E:H,J  entered values: A=4, E=2, F=0, G=2, H=0.00234741784, J=0.006666666667
    I  EMPTY (no value, no formula)
[98] B="Baseline" | C="25B" | D="Fainting"
    A,E:G,I  entered values: A=25, E=5, F=3, G=2, I=0.003096846847
    H,J  entered values: H=0.002562028047, J=0.002252252252  fmt 0.00E+00
[99] B="Baseline" | C="13B" | D="Other medical side effects"
    A,E:J  entered values: A=13, E=3, F=2, G=1, H=0.0065913371, I=0.005555555556, J=0.004166666667
[100] B="Baseline" | C="24B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=24, E=12, F=7, G=5, H=0.01157830591, I=0.01438848921, J=0.008393285372
[101] B="Baseline" | C="20B" | D="Fever"
    A,E:J  entered values: A=20, E=3, F=1, G=2, H=0.003367003367, I=0.002506265664, J=0.007518796992
[102] B="Baseline" | C="30B" | D="Fever"
    A,E:J  entered values: A=30, E=15, F=12, G=3, H=0.01933216169, I=0.03125, J=0.006944444444
[103] B="Baseline" | C="4B" | D="Fever"
    A,E:J  entered values: A=4, E=37, F=16, G=21, H=0.06611893584, I=0.07888888889, J=0.1088888889
[104] B="Baseline" | C="1B" | D="Other"
    A,E:H,J  entered values: A=1, E=3, F=0, G=3, H=0.003472222222, J=0.006205673759
    I  EMPTY (no value, no formula)
[105] B="Baseline" | C="29B" | D="Allergic reaction"
    A,E:G,I  entered values: A=29, E=1, F=1, G=0, I=0.00163132137
    H  entered values: H=0.001540832049  fmt 0.00E+00
[106] B="Baseline" | C="31B" | D="Other medical side effects"
    A,E:I  entered values: A=31, E=1, F=1, G=0, H=0.001642036125, I=0.003731343284
[107] B="Baseline" | C="6B" | D="Allergic reaction"
    A,E:J  entered values: A=6, E=2, F=1, G=1, H=0.001836547291, I=0.003584229391, J=0.003584229391
[108] B="Baseline" | C="7B" | D="Severe pain"
    A,E:J  entered values: A=7, E=7, F=6, G=1, H=0.01066350711, I=0.0126984127, J=0.001587301587
[109] B="Baseline" | C="18B" | D="Severe pain"
    A,E:J  entered values: A=18, E=7, F=6, G=1, H=0.009920634921, I=0.009615384615, J=0.002403846154
[110] B="Baseline" | C="5B" | D="Fever"
    A,E:J  entered values: A=5, E=25, F=20, G=5, H=0.04666666667, I=0.08243727599, J=0.02419354839
[111] B="Baseline" | C="6B" | D="Severe pain"
    A,E:J  entered values: A=6, E=13, F=1, G=12, H=0.03213957759, I=0.003584229391, J=0.1218637993
[112] B="Baseline" | C="26B" | D="Fever"
    A,E:J  entered values: A=26, E=23, F=18, G=5, H=0.03073089701, I=0.02952755906, J=0.00688976378
[113] B="Baseline" | C="30B" | D="Other"
    A,E:J  entered values: A=30, E=37, F=20, G=17, H=0.06326889279, I=0.06944444444, J=0.05555555556
[114] B="Baseline" | C="5B" | D="Other"
    A,E:H,J  entered values: A=5, E=2, F=0, G=2, H=0.003137254902, J=0.007168458781
    I  EMPTY (no value, no formula)
[115] B="Baseline" | C="14B" | D="Other medical side effects"
    A,E:J  entered values: A=14, E=2, F=1, G=1, H=0.00306372549, I=0.004, J=0.001
[116] B="Baseline" | C="28B" | D="Allergic reaction"
    A,E:G  entered values: A=28, E=1, F=1, G=0
    H:I  entered values: H=0.0005151983514, I=0.0006574621959  fmt 0.00E+00
[117] B="Control" | C="24A" | D="Fainting"
    A,E:G,J  entered values: A=24, E=1, F=0, G=1, J=0.004672897196
    H  entered values: H=0.00205338809  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[118] B="Baseline" | C="29B" | D="Other medical side effects"
    A,E:I  entered values: A=29, E=1, F=1, G=0, H=0.001540832049, I=0.00163132137
[119] B="Baseline" | C="12B" | D="Other medical side effects"
    A,E:I  entered values: A=12, E=1, F=1, G=0, H=0.002808988764, I=0.004166666667
[120] B="Baseline" | C="3B" | D="Violate religions traditions"
    A,E:G,J  entered values: A=3, E=1, F=0, G=1, J=0.001960784314
    H  entered values: H=0.001012145749  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[121] B="Baseline" | C="16B" | D="Other"
    A,E:J  entered values: A=16, E=6, F=3, G=3, H=0.01334951456, I=0.01185770751, J=0.009881422925
[122] B="Baseline" | C="1B" | D="Severe pain"
    A,E:J  entered values: A=1, E=16, F=8, G=8, H=0.01884920635, I=0.018321513, J=0.01536643026
[123] B="Baseline" | C="31B" | D="Fever"
    A,E:J  entered values: A=31, E=4, F=2, G=2, H=0.005747126437, I=0.005597014925, J=0.007462686567
[124] B="Baseline" | C="4B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=4, E=11, F=7, G=4, H=0.01564945227, I=0.02888888889, J=0.01555555556
[125] B="Baseline" | C="7B" | D="Allergic reaction"
    A,E:J  entered values: A=7, E=2, F=1, G=1, H=0.002369668246, I=0.001587301587, J=0.001587301587
[126] B="Baseline" | C="11B" | D="Redness and swelling at injection site"
    A,E:G  entered values: A=11, E=3, F=3, G=0
    H:I  entered values: H=0.004922644163, I=0.006666666667  fmt 0.00E+00
[127] B="Baseline" | C="30B" | D="Severe pain"
    A,E:G,J  entered values: A=30, E=1, F=0, G=1, J=0.001736111111
    H  entered values: H=0.0008787346221  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[128] B="Control" | C="24A" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.00205338809, I=0.002336448598, J=0.002336448598
[129] B="Baseline" | C="6B" | D="Other"
    A,E:G,I  entered values: A=6, E=2, F=2, G=0, I=0.01612903226
    H  entered values: H=0.004132231405  fmt 0.00E+00
[130] B="Baseline" | C="9B" | D="Other"
    A,E:G,I:J  entered values: A=9, E=19, F=7, G=12, I=0.03521126761, J=0.05281690141
    H  entered values: H=0.02577319588  fmt 0.00E+00
[131] B="Baseline" | C="16B" | D="Fever"
    A,E:J  entered values: A=16, E=10, F=7, G=3, H=0.01779935275, I=0.02305665349, J=0.005928853755
[132] B="Baseline" | C="24B" | D="Fever"
    A,E:G,J  entered values: A=24, E=35, F=19, G=16, J=0.03177458034
    H:I  entered values: H=0.0380865326, I=0.04316546763  fmt 0.00E+00
[133] B="Baseline" | C="25B" | D="Other medical side effects"
    A,E:J  entered values: A=25, E=4, F=3, G=1, H=0.006472491909, I=0.01013513514, J=0.003378378378
[134] B="Baseline" | C="26B" | D="Infertility"
    A,E:I  entered values: A=26, E=1, F=1, G=0, H=0.001661129568, I=0.001968503937
[135] B="Baseline" | C="25B" | D="Infertility"
    A,E:I  entered values: A=25, E=1, F=1, G=0, H=0.001618122977, I=0.003378378378
[136] B="Baseline" | C="21B" | D="Severe pain"
    A,E:I  entered values: A=21, E=11, F=8, G=3, H=0.01956521739, I=0.01923076923
    J  entered values: J=0.007396449704  fmt 0.00E+00
[137] B="Baseline" | C="27B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=27, E=8, F=8, G=0, H=0.009084556254, I=0.01086048454
[138] B="Baseline" | C="27B" | D="Other"
    A,E:I  entered values: A=27, E=3, F=3, G=0, H=0.006289308176, I=0.007518796992
[139] B="Baseline" | C="9B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=9, E=11, F=4, G=7, H=0.01890034364, I=0.0234741784, J=0.04107981221
[140] B="Baseline" | C="1B" | D="Redness and swelling at injection site"
    A,E:H,J  entered values: A=1, E=9, F=5, G=4, H=0.009755291005, J=0.007387706856
    I  entered values: I=0.01004728132  fmt 0.00E+00
[141] B="Baseline" | C="26B" | D="Severe pain"
    A,E:J  entered values: A=26, E=14, F=11, G=3, H=0.01744186047, I=0.01476377953, J=0.005905511811
[142] B="Baseline" | C="17B" | D="Allergic reaction"
    A,E:H  entered values: A=17, E=4, F=4, G=0, H=0.006843800322
    I  entered values: I=0.01037851038  fmt 0.00E+00
[143] B="Baseline" | C="28B" | D="Severe pain"
    A,E:G,I:J  entered values: A=28, E=7, F=5, G=2, I=0.007560815253, J=0.003944773176
    H  entered values: H=0.009015971149  fmt 0.00E+00
[144] B="Baseline" | C="2B" | D="Fainting"
    A,E:G,I  entered values: A=2, E=4, F=4, G=0, I=0.007296466974
    H  entered values: H=0.00373427673  fmt 0.00E+00
[145] B="Baseline" | C="24B" | D="Infertility"
    A,E:H,J  entered values: A=24, E=1, F=0, G=1, H=0.001828153565, J=0.003597122302
    I  EMPTY (no value, no formula)
[146] B="Baseline" | C="19B" | D="Severe pain"
    A,E:H  entered values: A=19, E=5, F=5, G=0, H=0.008771929825
    I  entered values: I=0.015625  fmt 0.00E+00
[147] B="Baseline" | C="3B" | D="Redness and swelling at injection site"
    A,E:G,I:J  entered values: A=3, E=9, F=2, G=7, I=0.007843137255, J=0.02091503268
    H  entered values: H=0.01484480432  fmt 0.00E+00
[148] B="Baseline" | C="30B" | D="Allergic reaction"
    A,E:J  entered values: A=30, E=2, F=1, G=1, H=0.001757469244, I=0.001736111111, J=0.001736111111
[149] B="Baseline" | C="10B" | D="Other medical side effects"
    A,E:H,J  entered values: A=10, E=3, F=0, G=3, H=0.006944444444, J=0.01167315175
    I  EMPTY (no value, no formula)
[150] B="Baseline" | C="23B" | D="Fainting"
    A,E:G  entered values: A=23, E=1, F=1, G=0
    H:I  entered values: H=0.0007072135785, I=0.000754147813  fmt 0.00E+00
[151] B="Baseline" | C="8B" | D="Allergic reaction"
    A,E:J  entered values: A=8, E=3, F=1, G=2, H=0.004597701149, I=0.005235602094, J=0.005235602094
[152] B="Baseline" | C="25B" | D="Redness and swelling at injection site"
    A,E:G,I:J  entered values: A=25, E=30, F=21, G=9, I=0.03406531532, J=0.01858108108
    H  entered values: H=0.02521574973  fmt 0.00E+00
[153] B="Baseline" | C="24B" | D="Allergic reaction"
    A,E:I  entered values: A=24, E=1, F=1, G=0, H=0.001828153565, I=0.003597122302
[154] B="Baseline" | C="23B" | D="Redness and swelling at injection site"
    A,E:G,I:J  entered values: A=23, E=8, F=7, G=1, I=0.009803921569, J=0.001508295626
    H  entered values: H=0.01060820368  fmt 0.00E+00
[155] B="Baseline" | C="28B" | D="Other"
    A,E:I  entered values: A=28, E=6, F=6, G=0, H=0.00772797527, I=0.009861932939
[156] B="Baseline" | C="21B" | D="Allergic reaction"
    A,E:I  entered values: A=21, E=1, F=1, G=0, H=0.002173913043, I=0.002958579882
[157] B="Baseline" | C="10B" | D="Severe pain"
    A,E:J  entered values: A=10, E=6, F=5, G=1, H=0.01157407407, I=0.01556420233, J=0.003891050584
[158] B="Baseline" | C="4B" | D="Allergic reaction"
    A,E:J  entered values: A=4, E=5, F=3, G=2, H=0.004694835681, I=0.008888888889, J=0.004444444444
[159] B="Baseline" | C="12B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=12, E=6, F=6, G=0, H=0.01404494382, I=0.02083333333
[160] B="Baseline" | C="9B" | D="Other medical side effects"
    A,E:G  entered values: A=9, E=1, F=1, G=0
    H:I  entered values: H=0.001030927835, I=0.003521126761  fmt 0.00E+00
[161] B="Control" | C="24A" | D="Severe pain"
    A,E:J  entered values: A=24, E=3, F=2, G=1, H=0.004106776181, I=0.007009345794, J=0.002336448598
[162] B="Baseline" | C="24B" | D="Fainting"
    A,E:I  entered values: A=24, E=2, F=2, G=0, H=0.002742230347, I=0.005395683453
[163] B="Baseline" | C="10B" | D="Violate religions traditions"
    A,E:I  entered values: A=10, E=1, F=1, G=0, H=0.001157407407, I=0.001945525292
[164] B="Baseline" | C="6B" | D="Infertility"
    A,E:H,J  entered values: A=6, E=1, F=0, G=1, H=0.001377410468, J=0.005376344086
    I  EMPTY (no value, no formula)
[165] B="Baseline" | C="18B" | D="Fainting"
    A,E:G,I  entered values: A=18, E=1, F=1, G=0, I=0.001201923077
    H  entered values: H=0.0009920634921  fmt 0.00E+00
[166] B="Baseline" | C="19B" | D="Fever"
    A,E:J  entered values: A=19, E=7, F=4, G=3, H=0.01503759398, I=0.01339285714, J=0.01339285714
[167] B="Baseline" | C="23B" | D="Allergic reaction"
    A,E:G  entered values: A=23, E=1, F=1, G=0
    H:I  entered values: H=0.0007072135785, I=0.000754147813  fmt 0.00E+00
[168] B="Baseline" | C="8B" | D="Fainting"
    A,E:H,J  entered values: A=8, E=1, F=0, G=1, H=0.001149425287, J=0.002617801047
    I  EMPTY (no value, no formula)
[169] B="Baseline" | C="31B" | D="Violate religions traditions"
    A,E:G  entered values: A=31, E=1, F=0, G=1
    H,J  entered values: H=0.0004105090312, J=0.0009328358209  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[170] B="Baseline" | C="28B" | D="Fever"
    A,E:G,I:J  entered values: A=28, E=10, F=9, G=1, I=0.01446416831, J=0.001972386588
    H  entered values: H=0.01287995878  fmt 0.00E+00
[171] B="Baseline" | C="29B" | D="Infertility"
    A,E:G  entered values: A=29, E=1, F=1, G=0
    H:I  entered values: H=0.0007704160247, I=0.0008156606852  fmt 0.00E+00
[172] B="Baseline" | C="13B" | D="Severe pain"
    A,E:J  entered values: A=13, E=10, F=9, G=1, H=0.01647834275, I=0.02013888889, J=0.004166666667
[173] B="Baseline" | C="24B" | D="HIV/AIDS"
    A,E:G,I  entered values: A=24, E=1, F=1, G=0, I=0.001798561151
    H  entered values: H=0.0009140767824  fmt 0.00E+00
[174] B="Baseline" | C="10B" | D="Violate other traditions"
    A,E:G  entered values: A=10, E=1, F=1, G=0
    H:I  entered values: H=0.001157407407, I=0.001945525292  fmt 0.00E+00
[175] B="Baseline" | C="19B" | D="Allergic reaction"
    A,E:G,J  entered values: A=19, E=1, F=0, G=1, J=0.004464285714
    H  entered values: H=0.002506265664  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[176] B="Baseline" | C="1B" | D="Fainting"
    A,E:G,I  entered values: A=1, E=1, F=1, G=0, I=0.001773049645
    H  entered values: H=0.0009920634921  fmt 0.00E+00
[177] B="Baseline" | C="9B" | D="Allergic reaction"
    A,E:H,J  entered values: A=9, E=1, F=0, G=1, H=0.001030927835, J=0.003521126761
    I  EMPTY (no value, no formula)
[178] B="Baseline" | C="1B" | D="Infertility"
    A,E:H,J  entered values: A=1, E=5, F=0, G=5, H=0.008928571429, J=0.01595744681
    I  EMPTY (no value, no formula)
[179] B="Control" | C="24A" | D="Risk of getting COVID-19"
    A,E:G,J  entered values: A=24, E=1, F=0, G=1, J=0.002336448598
    H  entered values: H=0.001026694045  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[180] B="Baseline" | C="5B" | D="Violate other traditions"
    A,E:G,J  entered values: A=5, E=1, F=0, G=1, J=0.005376344086
    H  entered values: H=0.002352941176  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[181] B="Baseline" | C="17B" | D="Other medical side effects"
    A,E:H,J  entered values: A=17, E=1, F=0, G=1, H=0.002415458937, J=0.003663003663
    I  EMPTY (no value, no formula)
[182] B="Baseline" | C="19B" | D="Don't know of any risks"
    A,E:J  entered values: A=19, E=385, F=216, G=169, H=0.9636591479, I=0.9642857143, J=0.7522321429
[183] B="Baseline" | C="20B" | D="Risk of getting COVID-19"
    A,E:G,I  entered values: A=20, E=1, F=1, G=0, I=0.003759398496
    H  entered values: H=0.001262626263  fmt 0.00E+00
[184] B="Baseline" | C="23B" | D="Other"
    A,E:H,J  entered values: A=23, E=2, F=1, G=1, H=0.002121640736, J=0.001508295626
    I  entered values: I=0.000754147813  fmt 0.00E+00
[185] B="Baseline" | C="16B" | D="Other medical side effects"
    A,E:I  entered values: A=16, E=1, F=1, G=0, H=0.002427184466, I=0.00395256917
[186] B="Baseline" | C="6B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=6, E=3, F=0, G=3, H=0.006887052342, J=0.02688172043
    I  EMPTY (no value, no formula)
[187] B="Baseline" | C="8B" | D="Fever"
    A,E:J  entered values: A=8, E=14, F=9, G=5, H=0.02950191571, I=0.04363001745, J=0.02356020942
[188] B="Baseline" | C="22B" | D="Fever"
    A,E:I  entered values: A=22, E=1, F=1, G=0, H=0.002109704641, I=0.002247191011
[189] B="Baseline" | C="19B" | D="Other"
    A,E:J  entered values: A=19, E=2, F=1, G=1, H=0.005012531328, I=0.004464285714, J=0.004464285714
[190] B="Baseline" | C="22B" | D="Severe pain"
    A,E:I  entered values: A=22, E=2, F=2, G=0, H=0.003164556962, I=0.003370786517
[191] B="Baseline" | C="30B" | D="Other medical side effects"
    A,E:H,J  entered values: A=30, E=2, F=0, G=2, H=0.003514938489, J=0.006944444444
    I  EMPTY (no value, no formula)
[192] B="Baseline" | C="13B" | D="Fainting"
    A,E:G,I  entered values: A=13, E=1, F=1, G=0, I=0.001388888889
    H  entered values: H=0.0009416195857  fmt 0.00E+00
[193] B="Baseline" | C="1B" | D="Violate religions traditions"
    A,E:G,J  entered values: A=1, E=1, F=0, G=1, J=0.001773049645
    H  entered values: H=0.0009920634921  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[194] B="Baseline" | C="15B" | D="Other medical side effects"
    A,E:I  entered values: A=15, E=1, F=1, G=0, H=0.003378378378, I=0.004329004329
[195] B="Baseline" | C="12B" | D="Severe pain"
    A,E:G,I  entered values: A=12, E=6, F=4, G=2, I=0.01458333333
    H,J  entered values: H=0.0154494382, J=0.008333333333  fmt 0.00E+00
[196] B="Baseline" | C="16B" | D="Fainting"
    A,E:G,I  entered values: A=16, E=2, F=1, G=1, I=0.00395256917
    H,J  entered values: H=0.003640776699, J=0.001976284585  fmt 0.00E+00
[197] B="Baseline" | C="11B" | D="Allergic reaction"
    A,E:H,J  entered values: A=11, E=2, F=0, G=2, H=0.004219409283, J=0.005714285714
    I  EMPTY (no value, no formula)
[198] B="Baseline" | C="20B" | D="Other"
    A,E:H  entered values: A=20, E=1, F=0, G=1, H=0.002525252525
    J  entered values: J=0.007518796992  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[199] B="Baseline" | C="3B" | D="Infertility"
    A,E:H,J  entered values: A=3, E=1, F=0, G=1, H=0.001012145749, J=0.001960784314
    I  EMPTY (no value, no formula)
[200] B="Baseline" | C="10B" | D="Infertility"
    A,E:H,J  entered values: A=10, E=1, F=0, G=1, H=0.002314814815, J=0.003891050584
    I  EMPTY (no value, no formula)
[201] B="Baseline" | C="17B" | D="Severe pain"
    A,E:J  entered values: A=17, E=12, F=10, G=2, H=0.02375201288, I=0.02869352869, J=0.007326007326
[202] B="Baseline" | C="12B" | D="Violate religions traditions"
    A,E:I  entered values: A=12, E=1, F=1, G=0, H=0.001404494382, I=0.002083333333
[203] B="Baseline" | C="19B" | D="Other medical side effects"
    A,E:I  entered values: A=19, E=1, F=1, G=0, H=0.001253132832, I=0.002232142857
[204] B="Baseline" | C="2B" | D="Other"
    A,E:G,I  entered values: A=2, E=1, F=1, G=0, I=0.00153609831
    H  entered values: H=0.000786163522  fmt 0.00E+00
[205] B="Baseline" | C="16B" | D="Infertility"
    A,E:G,I  entered values: A=16, E=1, F=1, G=0, I=0.00395256917
    H  entered values: H=0.002427184466  fmt 0.00E+00
[206] B="Baseline" | C="3B" | D="Allergic reaction"
    A,E:G  entered values: A=3, E=1, F=0, G=1
    H,J  entered values: H=0.001012145749, J=0.001960784314  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[207] B="Baseline" | C="4B" | D="Other medical side effects"
    A,E:J  entered values: A=4, E=2, F=1, G=1, H=0.00234741784, I=0.003333333333, J=0.003333333333
[208] B="Baseline" | C="25B" | D="Allergic reaction"
    A,E:G,J  entered values: A=25, E=1, F=0, G=1, J=0.001689189189
    H  entered values: H=0.0008090614887  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[209] B="Baseline" | C="18B" | D="Other"
    A,E:H,J  entered values: A=18, E=1, F=0, G=1, H=0.001984126984, J=0.002403846154
    I  EMPTY (no value, no formula)
[210] B="Baseline" | C="21B" | D="Other"
    A,E:I  entered values: A=21, E=1, F=1, G=0, H=0.002173913043, I=0.002958579882
[211] B="Baseline" | C="8B" | D="Other"
    A,E:G,J  entered values: A=8, E=2, F=0, G=2, J=0.01047120419
    H  entered values: H=0.004597701149  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[212] B="Baseline" | C="8B" | D="Don't know of any risks"
    A,E:G,J  entered values: A=8, E=397, F=173, G=224, J=1.167539267
    H:I  entered values: H=0.9091954023, I=0.9031413613  fmt 0.00E+00
[213] B="Baseline" | C="22B" | D="Other"
    A,E:H,J  entered values: A=22, E=1, F=0, G=1, H=0.002109704641, J=0.002247191011
    I  EMPTY (no value, no formula)
[214] B="Baseline" | C="26B" | D="Other medical side effects"
    A,E:I  entered values: A=26, E=4, F=4, G=0, H=0.006644518272, I=0.007874015748
[215] B="Control" | C="24A" | D="Violate religions traditions"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.00205338809, I=0.002336448598, J=0.002336448598
[216] B="Baseline" | C="17B" | D="Other"
    A,E:G,J  entered values: A=17, E=3, F=2, G=1, J=0.001831501832
    H:I  entered values: H=0.003623188406, I=0.003663003663  fmt 0.00E+00
[217] B="Baseline" | C="15B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=15, E=1, F=1, G=0, H=0.003378378378, I=0.004329004329
[218] B="Baseline" | C="19B" | D="Redness and swelling at injection site"
    A,E:G  entered values: A=19, E=2, F=0, G=2
    H,J  entered values: H=0.003759398496, J=0.006696428571  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[219] B="Baseline" | C="22B" | D="Allergic reaction"
    A,E:I  entered values: A=22, E=1, F=1, G=0, H=0.001054852321, I=0.001123595506
[220] B="Baseline" | C="5B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=5, E=9, F=5, G=4, H=0.0137254902, I=0.01523297491, J=0.01612903226
[221] B="Baseline" | C="14B" | D="Allergic reaction"
    A,E:G,J  entered values: A=14, E=1, F=0, G=1, J=0.001
    H  entered values: H=0.000612745098  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[222] B="Baseline" | C="28B" | D="Redness and swelling at injection site"
    A,E:G,J  entered values: A=28, E=2, F=1, G=1, J=0.001972386588
    H:I  entered values: H=0.003091190108, I=0.001972386588  fmt 0.00E+00
[223] B="Baseline" | C="5B" | D="Allergic reaction"
    A,E:G  entered values: A=5, E=1, F=0, G=1
    H,J  entered values: H=0.002352941176, J=0.005376344086  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[224] B="Baseline" | C="9B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=9, E=1, F=0, G=1, H=0.00206185567, J=0.007042253521
    I  EMPTY (no value, no formula)
[225] B="Baseline" | C="20B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.002525252525, J=0.007518796992
    I  EMPTY (no value, no formula)
[226] B="Baseline" | C="4B" | D="Violate religions traditions"
    A,E:H  entered values: A=4, E=3, F=0, G=3, H=0.004694835681
    J  entered values: J=0.01333333333  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[227] B="Baseline" | C="2B" | D="Other medical side effects"
    A,E:G  entered values: A=2, E=1, F=0, G=1
    H,J  entered values: H=0.002358490566, J=0.004608294931  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[228] B="Control" | C="24A" | D="Fever"
    A,E:G,I:J  entered values: A=24, E=8, F=5, G=3, I=0.02102803738, J=0.01168224299
    H  entered values: H=0.01437371663  fmt 0.00E+00
[229] B="Baseline" | C="15B" | D="Other"
    A,E:G,I  entered values: A=15, E=6, F=6, G=0, I=0.02164502165
    H  entered values: H=0.01689189189  fmt 0.00E+00
[230] B="Baseline" | C="1B" | D="Violate other traditions"
    A,E:G,I  entered values: A=1, E=1, F=1, G=0, I=0.001773049645
    H  entered values: H=0.0009920634921  fmt 0.00E+00
[231] B="Baseline" | C="12B" | D="Fever"
    A,E:G,I:J  entered values: A=12, E=41, F=39, G=2, I=0.1604166667, J=0.008333333333
    H  entered values: H=0.1137640449  fmt 0.00E+00
[232] B="Baseline" | C="30B" | D="Redness and swelling at injection site"
    A,E:G,J  entered values: A=30, E=5, F=1, G=4, J=0.01215277778
    H:I  entered values: H=0.007908611599, I=0.003472222222  fmt 0.00E+00
[233] B="Baseline" | C="31B" | D="Violate other traditions"
    A,E:G  entered values: A=31, E=1, F=0, G=1
    H,J  entered values: H=0.0004105090312, J=0.0009328358209  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[234] B="Control" | C="24A" | D="Other"
    A,E:G,J  entered values: A=24, E=13, F=6, G=7, J=0.02803738318
    H:I  entered values: H=0.02361396304, I=0.02570093458  fmt 0.00E+00
[235] B="Baseline" | C="26B" | D="Fainting"
    A,E:G  entered values: A=26, E=1, F=1, G=0
    H:I  entered values: H=0.0008305647841, I=0.0009842519685  fmt 0.00E+00
[236] B="Baseline" | C="1B" | D="Allergic reaction"
    A,E:G  entered values: A=1, E=3, F=2, G=1
    H:J  entered values: H=0.003472222222, I=0.005319148936, J=0.0008865248227  fmt 0.00E+00
[237] B="Baseline" | C="10B" | D="Other"
    A,E:G,J  entered values: A=10, E=2, F=1, G=1, J=0.003891050584
    H:I  entered values: H=0.00462962963, I=0.003891050584  fmt 0.00E+00
[238] B="Baseline" | C="15B" | D="Infertility"
    A,E:G,J  entered values: A=15, E=1, F=0, G=1, J=0.004329004329
    H  entered values: H=0.003378378378  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[239] B="Baseline" | C="20B" | D="Allergic reaction"
    A,E:G,J  entered values: A=20, E=1, F=0, G=1, J=0.003759398496
    H  entered values: H=0.001262626263  fmt 0.00E+00
    I  EMPTY (no value, no formula)
[240] B="Baseline" | C="29B" | D="Redness and swelling at injection site"
    A,E:G  entered values: A=29, E=3, F=3, G=0
    H:I  entered values: H=0.003852080123, I=0.004078303426  fmt 0.00E+00
[241] B="Baseline" | C="32B" | D="Don't know of any risks"
    A,E:J  entered values: A=32, E=452, F=266, G=186, H=0.9405010438, I=0.9379432624, J=0.6595744681
[242] B="Baseline" | C="32B" | D="Other"
    A,E:J  entered values: A=32, E=5, F=2, G=3, H=0.009394572025, I=0.005319148936, J=0.01063829787
[243] B="Baseline" | C="32B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=32, E=5, F=3, G=2, H=0.008350730689, I=0.008865248227, J=0.005319148936
[244] B="Baseline" | C="32B" | D="Fever"
    A,E:J  entered values: A=32, E=10, F=6, G=4, H=0.01983298539, I=0.0195035461, J=0.01418439716
[245] B="Baseline" | C="32B" | D="Infertility"
    A,E:I  entered values: A=32, E=1, F=1, G=0, H=0.001043841336, I=0.001773049645
[246] B="Baseline" | C="32B" | D="Allergic reaction"
    A,E:J  entered values: A=32, E=2, F=1, G=1, H=0.002087682672, I=0.001773049645, J=0.001773049645
[247] B="Baseline" | C="32B" | D="Other medical side effects"
    A,E:H,J  entered values: A=32, E=1, F=0, G=1, H=0.002087682672, J=0.003546099291
    I  EMPTY (no value, no formula)
[248] B="Baseline" | C="32B" | D="Severe pain"
    A,E:J  entered values: A=32, E=9, F=8, G=1, H=0.01670146138, I=0.02482269504, J=0.003546099291
[249] B="Baseline" | C="33B" | D="Don't know of any risks"
    A,E:J  entered values: A=33, E=552, F=394, G=158, H=0.9345238095, I=0.9233490566, J=0.3726415094
[250] B="Baseline" | C="33B" | D="Fever"
    A,E:J  entered values: A=33, E=31, F=28, G=3, H=0.03514739229, I=0.04402515723, J=0.004716981132
[251] B="Baseline" | C="33B" | D="Allergic reaction"
    A,E:J  entered values: A=33, E=6, F=5, G=1, H=0.004818594104, I=0.005503144654, J=0.001179245283
[252] B="Baseline" | C="33B" | D="Severe pain"
    A,E:J  entered values: A=33, E=20, F=18, G=2, H=0.0164399093, I=0.02044025157, J=0.002358490566
[253] B="Baseline" | C="33B" | D="Other"
    A,E:J  entered values: A=33, E=2, F=1, G=1, H=0.002267573696, I=0.000786163522, J=0.002358490566
[254] B="Baseline" | C="33B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=33, E=5, F=3, G=2, H=0.006802721088, I=0.005896226415, J=0.003537735849
[255] B="Baseline" | C="34B" | D="Don't know of any risks"
    A,E:J  entered values: A=34, E=414, F=330, G=84, H=0.8266533066, I=0.8163771712, J=0.2071960298
[256] B="Baseline" | C="34B" | D="Severe pain"
    A,E:J  entered values: A=34, E=26, F=24, G=2, H=0.04074816299, I=0.04673283706, J=0.003722084367
[257] B="Baseline" | C="34B" | D="Fever"
    A,E:J  entered values: A=34, E=48, F=42, G=6, H=0.08917835671, I=0.09677419355, J=0.01364764268
[258] B="Baseline" | C="34B" | D="Allergic reaction"
    A,E:J  entered values: A=34, E=4, F=3, G=1, H=0.006012024048, I=0.004962779156, J=0.002481389578
[259] B="Baseline" | C="34B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=34, E=5, F=5, G=0, H=0.004676018704, I=0.005789909016
[260] B="Baseline" | C="34B" | D="Other"
    A,E:J  entered values: A=34, E=14, F=11, G=3, H=0.02471609886, I=0.02315963606, J=0.007444168734
[261] B="Baseline" | C="34B" | D="Violate other traditions"
    A,E:H,J  entered values: A=34, E=1, F=0, G=1, H=0.001002004008, J=0.001240694789
    I  EMPTY (no value, no formula)
[262] B="Baseline" | C="34B" | D="Other medical side effects"
    A,E:I  entered values: A=34, E=2, F=2, G=0, H=0.004008016032, I=0.004962779156
[263] B="Baseline" | C="34B" | D="HIV/AIDS"
    A,E:I  entered values: A=34, E=1, F=1, G=0, H=0.001002004008, I=0.001240694789
[264] B="Baseline" | C="34B" | D="Infertility"
    A,E:H,J  entered values: A=34, E=1, F=0, G=1, H=0.002004008016, J=0.002481389578
    I  EMPTY (no value, no formula)
[265] B="Baseline" | C="35B" | D="Violate religions traditions"
    A,E:I  entered values: A=35, E=1, F=1, G=0, H=0.0009523809524, I=0.001547987616
[266] B="Baseline" | C="35B" | D="Don't know of any risks"
    A,E:J  entered values: A=35, E=479, F=285, G=194, H=0.9114285714, I=0.8808049536, J=0.600619195
[267] B="Baseline" | C="35B" | D="Severe pain"
    A,E:J  entered values: A=35, E=22, F=19, G=3, H=0.03253968254, I=0.04747162023, J=0.005417956656
[268] B="Baseline" | C="35B" | D="Fever"
    A,E:J  entered values: A=35, E=29, F=23, G=6, H=0.04587301587, I=0.05985552116, J=0.01470588235
[269] B="Baseline" | C="35B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=35, E=3, F=3, G=0, H=0.003174603175, I=0.00515995872
[270] B="Baseline" | C="35B" | D="Other medical side effects"
    A,E:H,J  entered values: A=35, E=1, F=0, G=1, H=0.0004761904762, J=0.000773993808
    I  EMPTY (no value, no formula)
[271] B="Baseline" | C="35B" | D="Allergic reaction"
    A,E:J  entered values: A=35, E=3, F=2, G=1, H=0.003174603175, I=0.002063983488, J=0.003095975232
[272] B="Baseline" | C="35B" | D="Other"
    A,E:J  entered values: A=35, E=2, F=1, G=1, H=0.002380952381, I=0.003095975232, J=0.000773993808
[273] B="Baseline" | C="36B" | D="Don't know of any risks"
    A,E:J  entered values: A=36, E=433, F=303, G=130, H=0.8368932039, I=0.811827957, J=0.3467741935
[274] B="Baseline" | C="36B" | D="Severe pain"
    A,E:J  entered values: A=36, E=48, F=44, G=4, H=0.07766990291, I=0.09677419355, J=0.01075268817
[275] B="Baseline" | C="36B" | D="Fever"
    A,E:J  entered values: A=36, E=35, F=31, G=4, H=0.05404530744, I=0.06406810036, J=0.01075268817
[276] B="Baseline" | C="36B" | D="Allergic reaction"
    A,E:I  entered values: A=36, E=3, F=3, G=0, H=0.003883495146, I=0.005376344086
[277] B="Baseline" | C="36B" | D="Other"
    A,E:J  entered values: A=36, E=11, F=6, G=5, H=0.01812297735, I=0.01164874552, J=0.01344086022
[278] B="Baseline" | C="36B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=36, E=7, F=5, G=2, H=0.009385113269, I=0.0103046595, J=0.002688172043
```
