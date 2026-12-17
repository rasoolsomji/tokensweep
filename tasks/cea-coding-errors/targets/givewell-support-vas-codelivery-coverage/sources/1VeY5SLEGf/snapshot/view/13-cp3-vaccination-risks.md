# CP3. Vaccination Risks

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Risk" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="12B" | D="Don't know of any risks"
    A,E:J  entered values: A=12, E=304, F=192, G=112, H=0.8525280899, I=0.7979166667, J=0.4666666667
[3] B="Baseline" | C="14B" | D="Severe pain"
    A,E:J  entered values: A=14, E=16, F=9, G=7, H=0.0300245098, I=0.028, J=0.021
[4] B="Baseline" | C="14B" | D="Fever"
    A,E:J  entered values: A=14, E=43, F=35, G=8, H=0.09620098039, I=0.132, J=0.025
[5] B="Baseline" | C="18B" | D="Don't know of any risks"
    A,E:J  entered values: A=18, E=422, F=347, G=75, H=0.8373015873, I=0.8341346154, J=0.1802884615
[6] B="Control" | C="24A" | D="Don't know of any risks"
    A,E:J  entered values: A=24, E=465, F=202, G=263, H=0.9507186858, I=0.941588785, J=1.221962617
[7] B="Baseline" | C="25B" | D="Severe pain"
    A,E:J  entered values: A=25, E=58, F=36, G=22, H=0.0508360302, I=0.06503378378, J=0.0411036036
[8] B="Baseline" | C="5B" | D="Don't know of any risks"
    A,E:J  entered values: A=5, E=384, F=160, G=224, H=0.9023529412, I=0.8575268817, J=1.204301075
[9] B="Baseline" | C="8B" | D="Fever"
    A,E:J  entered values: A=8, E=14, F=9, G=5, H=0.02950191571, I=0.04363001745, J=0.02356020942
[10] B="Baseline" | C="17B" | D="Don't know of any risks"
    A,E:J  entered values: A=17, E=327, F=198, G=129, H=0.788647343, I=0.7234432234, J=0.4725274725
[11] B="Baseline" | C="1B" | D="Don't know of any risks"
    A,E:J  entered values: A=1, E=465, F=262, G=203, H=0.9203042328, I=0.9249408983, J=0.719858156
[12] B="Baseline" | C="26B" | D="Don't know of any risks"
    A,E:J  entered values: A=26, E=545, F=460, G=85, H=0.9044850498, I=0.905511811, J=0.1663385827
[13] B="Baseline" | C="2B" | D="Fever"
    A,E:J  entered values: A=2, E=32, F=29, G=3, H=0.05915880503, I=0.106374808, J=0.009216589862
[14] B="Baseline" | C="2B" | D="Don't know of any risks"
    A,E:J  entered values: A=2, E=382, F=183, G=199, H=0.8997641509, I=0.8410138249, J=0.9170506912
[15] B="Baseline" | C="7B" | D="Don't know of any risks"
    A,E:J  entered values: A=7, E=396, F=294, G=102, H=0.9383886256, I=0.9333333333, J=0.3238095238
[16] B="Baseline" | C="14B" | D="Don't know of any risks"
    A,E:J  entered values: A=14, E=347, F=206, G=141, H=0.8504901961, I=0.824, J=0.564
[17] B="Baseline" | C="25B" | D="Don't know of any risks"
    A,E:J  entered values: A=25, E=539, F=248, G=291, H=0.8685275081, I=0.8336148649, J=0.9797297297
[18] B="Baseline" | C="3B" | D="Don't know of any risks"
    A,E:J  entered values: A=3, E=461, F=247, G=214, H=0.9331983806, I=0.968627451, J=0.8392156863
[19] B="Baseline" | C="4B" | D="Don't know of any risks"
    A,E:J  entered values: A=4, E=341, F=98, G=243, H=0.7955607477, I=0.6533333333, J=1.616666667
[20] B="Baseline" | C="7B" | D="Fever"
    A,E:J  entered values: A=7, E=15, F=13, G=2, H=0.02488151659, I=0.03015873016, J=0.003174603175
[21] B="Baseline" | C="9B" | D="Don't know of any risks"
    A,E:J  entered values: A=9, E=414, F=116, G=298, H=0.8525773196, I=0.8169014085, J=2.095070423
[22] B="Baseline" | C="10B" | D="Don't know of any risks"
    A,E:J  entered values: A=10, E=395, F=230, G=165, H=0.9143518519, I=0.8949416342, J=0.6420233463
[23] B="Baseline" | C="11B" | D="Don't know of any risks"
    A,E:J  entered values: A=11, E=431, F=311, G=120, H=0.9082278481, I=0.8871428571, J=0.3428571429
[24] B="Baseline" | C="20B" | D="Don't know of any risks"
    A,E:J  entered values: A=20, E=380, F=128, G=252, H=0.9583333333, I=0.962406015, J=1.890977444
[25] B="Baseline" | C="4B" | D="Severe pain"
    A,E:J  entered values: A=4, E=37, F=28, G=9, H=0.08099688474, I=0.18, J=0.05111111111
[26] B="Baseline" | C="13B" | D="Don't know of any risks"
    A,E:J  entered values: A=13, E=322, F=216, G=106, H=0.9096045198, I=0.9, J=0.4416666667
[27] B="Baseline" | C="6B" | D="Don't know of any risks"
    A,E:J  entered values: A=6, E=335, F=86, G=249, H=0.9228650138, I=0.9247311828, J=2.677419355
[28] B="Baseline" | C="9B" | D="Severe pain"
    A,E:J  entered values: A=9, E=20, F=10, G=10, H=0.03436426117, I=0.05868544601, J=0.05868544601
[29] B="Baseline" | C="15B" | D="Fever"
    A,E:I  entered values: A=15, E=26, F=26, G=0, H=0.08277027027, I=0.1060606061
[30] B="Baseline" | C="4B" | D="Other"
    A,E:J  entered values: A=4, E=17, F=9, G=8, H=0.02803738318, I=0.04666666667, J=0.03333333333
[31] B="Baseline" | C="11B" | D="Severe pain"
    A,E:J  entered values: A=11, E=23, F=21, G=2, H=0.04078762307, I=0.05095238095, J=0.004285714286
[32] B="Baseline" | C="13B" | D="Fever"
    A,E:J  entered values: A=13, E=22, F=20, G=2, H=0.05225988701, I=0.06875, J=0.008333333333
[33] B="Baseline" | C="17B" | D="Fever"
    A,E:J  entered values: A=17, E=70, F=62, G=8, H=0.1570048309, I=0.2124542125, J=0.02564102564
[34] B="Baseline" | C="9B" | D="Fever"
    A,E:J  entered values: A=9, E=40, F=12, G=28, H=0.06426116838, I=0.06220657277, J=0.1572769953
[35] B="Baseline" | C="10B" | D="Severe pain"
    A,E:J  entered values: A=10, E=6, F=5, G=1, H=0.01157407407, I=0.01556420233, J=0.003891050584
[36] B="Baseline" | C="25B" | D="Other"
    A,E:J  entered values: A=25, E=10, F=6, G=4, H=0.01618122977, I=0.02027027027, J=0.01351351351
[37] B="Baseline" | C="25B" | D="Fever"
    A,E:J  entered values: A=25, E=36, F=20, G=16, H=0.02777777778, I=0.03040540541, J=0.02759009009
[38] B="Baseline" | C="17B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=17, E=10, F=8, G=2, H=0.01771336554, I=0.02136752137, J=0.005494505495
[39] B="Baseline" | C="18B" | D="Fever"
    A,E:J  entered values: A=18, E=72, F=61, G=11, H=0.1408730159, I=0.1442307692, J=0.02644230769
[40] B="Baseline" | C="9B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=9, E=11, F=4, G=7, H=0.01890034364, I=0.0234741784, J=0.04107981221
[41] B="Baseline" | C="15B" | D="Don't know of any risks"
    A,E:J  entered values: A=15, E=261, F=197, G=64, H=0.8800675676, I=0.8506493506, J=0.2770562771
[42] B="Baseline" | C="16B" | D="Fainting"
    A,E:J  entered values: A=16, E=2, F=1, G=1, H=0.003640776699, I=0.00395256917, J=0.001976284585
[43] B="Baseline" | C="20B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=20, E=7, F=3, G=4, H=0.01473063973, I=0.01378446115, J=0.03007518797
[44] B="Baseline" | C="19B" | D="Severe pain"
    A,E:I  entered values: A=19, E=5, F=5, G=0, H=0.008771929825, I=0.015625
[45] B="Baseline" | C="5B" | D="Fever"
    A,E:J  entered values: A=5, E=25, F=20, G=5, H=0.04666666667, I=0.08243727599, J=0.02419354839
[46] B="Baseline" | C="20B" | D="Severe pain"
    A,E:J  entered values: A=20, E=6, F=2, G=4, H=0.01094276094, I=0.01002506266, J=0.02255639098
[47] B="Baseline" | C="20B" | D="Fever"
    A,E:J  entered values: A=20, E=3, F=1, G=2, H=0.003367003367, I=0.002506265664, J=0.007518796992
[48] B="Baseline" | C="11B" | D="Fever"
    A,E:J  entered values: A=11, E=23, F=22, G=1, H=0.04184247539, I=0.05523809524, J=0.001428571429
[49] B="Baseline" | C="13B" | D="Severe pain"
    A,E:J  entered values: A=13, E=10, F=9, G=1, H=0.01647834275, I=0.02013888889, J=0.004166666667
[50] B="Baseline" | C="2B" | D="Other medical side effects"
    A,E:H,J  entered values: A=2, E=1, F=0, G=1, H=0.002358490566, J=0.004608294931
    I  EMPTY (no value, no formula)
[51] B="Baseline" | C="10B" | D="Violate other traditions"
    A,E:I  entered values: A=10, E=1, F=1, G=0, H=0.001157407407, I=0.001945525292
[52] B="Baseline" | C="4B" | D="Fever"
    A,E:J  entered values: A=4, E=37, F=16, G=21, H=0.06580996885, I=0.07888888889, J=0.1088888889
[53] B="Baseline" | C="3B" | D="Severe pain"
    A,E:J  entered values: A=3, E=5, F=1, G=4, H=0.006747638327, I=0.003921568627, J=0.009150326797
[54] B="Baseline" | C="8B" | D="Fainting"
    A,E:H,J  entered values: A=8, E=1, F=0, G=1, H=0.001149425287, J=0.002617801047
    I  EMPTY (no value, no formula)
[55] B="Baseline" | C="7B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=7, E=12, F=9, G=3, H=0.02369668246, I=0.02222222222, J=0.009523809524
[56] B="Baseline" | C="18B" | D="Fainting"
    A,E:I  entered values: A=18, E=1, F=1, G=0, H=0.0009920634921, I=0.001201923077
[57] B="Baseline" | C="16B" | D="Fever"
    A,E:J  entered values: A=16, E=10, F=7, G=3, H=0.01779935275, I=0.02305665349, J=0.005928853755
[58] B="Baseline" | C="16B" | D="Don't know of any risks"
    A,E:J  entered values: A=16, E=386, F=235, G=151, H=0.9368932039, I=0.9288537549, J=0.5968379447
[59] B="Baseline" | C="26B" | D="Other"
    A,E:J  entered values: A=26, E=17, F=15, G=2, H=0.02657807309, I=0.02755905512, J=0.003937007874
[60] B="Baseline" | C="1B" | D="Violate other traditions"
    A,E:I  entered values: A=1, E=1, F=1, G=0, H=0.0009920634921, I=0.001773049645
[61] B="Baseline" | C="2B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=2, E=14, F=9, G=5, H=0.02535377358, I=0.02880184332, J=0.02073732719
[62] B="Baseline" | C="10B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=10, E=7, F=5, G=2, H=0.01041666667, I=0.01167315175, J=0.005836575875
[63] B="Baseline" | C="14B" | D="Other"
    A,E:J  entered values: A=14, E=6, F=1, G=5, H=0.01348039216, I=0.004, J=0.018
[64] B="Baseline" | C="1B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=1, E=9, F=5, G=4, H=0.009755291005, I=0.01004728132, J=0.007387706856
[65] B="Baseline" | C="2B" | D="Severe pain"
    A,E:J  entered values: A=2, E=7, F=6, G=1, H=0.008844339623, I=0.01497695853, J=0.002304147465
[66] B="Baseline" | C="2B" | D="Fainting"
    A,E:I  entered values: A=2, E=4, F=4, G=0, H=0.00373427673, I=0.007296466974
[67] B="Baseline" | C="10B" | D="Other medical side effects"
    A,E:H,J  entered values: A=10, E=3, F=0, G=3, H=0.006944444444, J=0.01167315175
    I  EMPTY (no value, no formula)
[68] B="Baseline" | C="16B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=16, E=4, F=3, G=1, H=0.008090614887, I=0.009222661397, J=0.00395256917
[69] B="Baseline" | C="6B" | D="Fever"
    A,E:J  entered values: A=6, E=8, F=5, G=3, H=0.01882460973, I=0.04121863799, J=0.03225806452
[70] B="Baseline" | C="18B" | D="Allergic reaction"
    A,E:I  entered values: A=18, E=2, F=2, G=0, H=0.001984126984, I=0.002403846154
[71] B="Baseline" | C="3B" | D="Other"
    A,E:J  entered values: A=3, E=7, F=2, G=5, H=0.01214574899, I=0.007843137255, J=0.01568627451
[72] B="Baseline" | C="1B" | D="Fever"
    A,E:J  entered values: A=1, E=22, F=13, G=9, H=0.03224206349, I=0.0378250591, J=0.01979905437
[73] B="Baseline" | C="16B" | D="Severe pain"
    A,E:J  entered values: A=16, E=8, F=5, G=3, H=0.01537216828, I=0.01515151515, J=0.009881422925
[74] B="Baseline" | C="17B" | D="Allergic reaction"
    A,E:I  entered values: A=17, E=4, F=4, G=0, H=0.006843800322, I=0.01037851038
[75] B="Baseline" | C="3B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=3, E=9, F=2, G=7, H=0.01484480432, I=0.007843137255, J=0.02091503268
[76] B="Baseline" | C="26B" | D="Severe pain"
    A,E:J  entered values: A=26, E=14, F=11, G=3, H=0.01744186047, I=0.01476377953, J=0.005905511811
[77] B="Baseline" | C="25B" | D="Fainting"
    A,E:J  entered values: A=25, E=5, F=3, G=2, H=0.002562028047, I=0.003096846847, J=0.002252252252
[78] B="Baseline" | C="8B" | D="Allergic reaction"
    A,E:J  entered values: A=8, E=3, F=1, G=2, H=0.004597701149, I=0.005235602094, J=0.005235602094
[79] B="Baseline" | C="25B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=25, E=30, F=21, G=9, H=0.02521574973, I=0.03406531532, J=0.01858108108
[80] B="Baseline" | C="18B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=18, E=5, F=5, G=0, H=0.006944444444, I=0.008413461538
[81] B="Baseline" | C="16B" | D="Other"
    A,E:J  entered values: A=16, E=6, F=3, G=3, H=0.01334951456, I=0.01185770751, J=0.009881422925
[82] B="Baseline" | C="26B" | D="Allergic reaction"
    A,E:J  entered values: A=26, E=7, F=6, G=1, H=0.008305647841, I=0.008858267717, J=0.0009842519685
[83] B="Baseline" | C="5B" | D="Severe pain"
    A,E:J  entered values: A=5, E=16, F=12, G=4, H=0.02745098039, I=0.04480286738, J=0.01792114695
[84] B="Baseline" | C="25B" | D="Other medical side effects"
    A,E:J  entered values: A=25, E=4, F=3, G=1, H=0.006472491909, I=0.01013513514, J=0.003378378378
[85] B="Baseline" | C="14B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=14, E=3, F=2, G=1, H=0.00612745098, I=0.008, J=0.002
[86] B="Baseline" | C="14B" | D="Other medical side effects"
    A,E:J  entered values: A=14, E=2, F=1, G=1, H=0.00306372549, I=0.004, J=0.001
[87] B="Baseline" | C="19B" | D="Don't know of any risks"
    A,E:J  entered values: A=19, E=385, F=216, G=169, H=0.9636591479, I=0.9642857143, J=0.7522321429
[88] B="Baseline" | C="10B" | D="Fever"
    A,E:J  entered values: A=10, E=20, F=18, G=2, H=0.04513888889, I=0.06809338521, J=0.007782101167
[89] B="Baseline" | C="26B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=26, E=3, F=2, G=1, H=0.003322259136, I=0.002952755906, J=0.0009842519685
[90] B="Baseline" | C="1B" | D="Severe pain"
    A,E:J  entered values: A=1, E=16, F=8, G=8, H=0.01884920635, I=0.018321513, J=0.01536643026
[91] B="Baseline" | C="16B" | D="Other medical side effects"
    A,E:I  entered values: A=16, E=1, F=1, G=0, H=0.002427184466, I=0.00395256917
[92] B="Baseline" | C="4B" | D="Infertility"
    A,E:H,J  entered values: A=4, E=2, F=0, G=2, H=0.002336448598, J=0.006666666667
    I  EMPTY (no value, no formula)
[93] B="Baseline" | C="20B" | D="Risk of getting COVID-19"
    A,E:I  entered values: A=20, E=1, F=1, G=0, H=0.001262626263, I=0.003759398496
[94] B="Baseline" | C="13B" | D="Allergic reaction"
    A,E:I  entered values: A=13, E=1, F=1, G=0, H=0.0009416195857, I=0.001388888889
[95] B="Baseline" | C="18B" | D="Severe pain"
    A,E:J  entered values: A=18, E=7, F=6, G=1, H=0.009920634921, I=0.009615384615, J=0.002403846154
[96] B="Baseline" | C="3B" | D="Fever"
    A,E:J  entered values: A=3, E=17, F=3, G=14, H=0.03002699055, I=0.01176470588, J=0.04640522876
[97] B="Control" | C="24A" | D="Fever"
    A,E:J  entered values: A=24, E=8, F=5, G=3, H=0.01437371663, I=0.02102803738, J=0.01168224299
[98] B="Baseline" | C="15B" | D="Other"
    A,E:I  entered values: A=15, E=6, F=6, G=0, H=0.01689189189, I=0.02164502165
[99] B="Baseline" | C="9B" | D="Other"
    A,E:J  entered values: A=9, E=19, F=7, G=12, H=0.02577319588, I=0.03521126761, J=0.05281690141
[100] B="Baseline" | C="5B" | D="Allergic reaction"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.002352941176, J=0.005376344086
    I  EMPTY (no value, no formula)
[101] B="Baseline" | C="7B" | D="Allergic reaction"
    A,E:J  entered values: A=7, E=2, F=1, G=1, H=0.002369668246, I=0.001587301587, J=0.001587301587
[102] B="Baseline" | C="6B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=6, E=5, F=1, G=4, H=0.01193755739, I=0.01075268817, J=0.03584229391
[103] B="Baseline" | C="1B" | D="Fainting"
    A,E:I  entered values: A=1, E=1, F=1, G=0, H=0.0009920634921, I=0.001773049645
[104] B="Baseline" | C="11B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=11, E=3, F=3, G=0, H=0.004922644163, I=0.006666666667
[105] B="Baseline" | C="26B" | D="Fever"
    A,E:J  entered values: A=26, E=23, F=18, G=5, H=0.03073089701, I=0.02952755906, J=0.00688976378
[106] B="Baseline" | C="1B" | D="Other"
    A,E:H,J  entered values: A=1, E=3, F=0, G=3, H=0.003472222222, J=0.006205673759
    I  EMPTY (no value, no formula)
[107] B="Control" | C="24A" | D="Risk of getting COVID-19"
    A,E:H,J  entered values: A=24, E=1, F=0, G=1, H=0.001026694045, J=0.002336448598
    I  EMPTY (no value, no formula)
[108] B="Baseline" | C="19B" | D="Redness and swelling at injection site"
    A,E:H,J  entered values: A=19, E=2, F=0, G=2, H=0.003759398496, J=0.006696428571
    I  EMPTY (no value, no formula)
[109] B="Baseline" | C="17B" | D="Other"
    A,E:J  entered values: A=17, E=3, F=2, G=1, H=0.003623188406, I=0.003663003663, J=0.001831501832
[110] B="Baseline" | C="20B" | D="Other"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.002525252525, J=0.007518796992
    I  EMPTY (no value, no formula)
[111] B="Baseline" | C="2B" | D="Other"
    A,E:I  entered values: A=2, E=1, F=1, G=0, H=0.000786163522, I=0.00153609831
[112] B="Baseline" | C="8B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=8, E=16, F=7, G=9, H=0.02835249042, I=0.02792321117, J=0.03664921466
[113] B="Baseline" | C="6B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=6, E=3, F=0, G=3, H=0.006887052342, J=0.02688172043
    I  EMPTY (no value, no formula)
[114] B="Baseline" | C="6B" | D="Allergic reaction"
    A,E:J  entered values: A=6, E=2, F=1, G=1, H=0.001836547291, I=0.003584229391, J=0.003584229391
[115] B="Baseline" | C="5B" | D="Other"
    A,E:H,J  entered values: A=5, E=2, F=0, G=2, H=0.003137254902, J=0.007168458781
    I  EMPTY (no value, no formula)
[116] B="Baseline" | C="13B" | D="Other medical side effects"
    A,E:J  entered values: A=13, E=3, F=2, G=1, H=0.0065913371, I=0.005555555556, J=0.004166666667
[117] B="Baseline" | C="8B" | D="Severe pain"
    A,E:J  entered values: A=8, E=14, F=5, G=9, H=0.02260536398, I=0.02006980803, J=0.03141361257
[118] B="Control" | C="24A" | D="Fainting"
    A,E:H,J  entered values: A=24, E=1, F=0, G=1, H=0.00205338809, J=0.004672897196
    I  EMPTY (no value, no formula)
[119] B="Baseline" | C="25B" | D="Infertility"
    A,E:I  entered values: A=25, E=1, F=1, G=0, H=0.001618122977, I=0.003378378378
[120] B="Baseline" | C="4B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=4, E=11, F=7, G=4, H=0.01557632399, I=0.02888888889, J=0.01555555556
[121] B="Control" | C="24A" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.00205338809, I=0.002336448598, J=0.002336448598
[122] B="Baseline" | C="6B" | D="Other"
    A,E:I  entered values: A=6, E=2, F=2, G=0, H=0.004132231405, I=0.01612903226
[123] B="Baseline" | C="26B" | D="Infertility"
    A,E:I  entered values: A=26, E=1, F=1, G=0, H=0.001661129568, I=0.001968503937
[124] B="Baseline" | C="3B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=3, E=1, F=0, G=1, H=0.001012145749, J=0.001960784314
    I  EMPTY (no value, no formula)
[125] B="Baseline" | C="12B" | D="Other medical side effects"
    A,E:I  entered values: A=12, E=1, F=1, G=0, H=0.002808988764, I=0.004166666667
[126] B="Baseline" | C="20B" | D="Other medical side effects"
    A,E:J  entered values: A=20, E=2, F=1, G=1, H=0.005050505051, I=0.007518796992, J=0.007518796992
[127] B="Baseline" | C="15B" | D="Severe pain"
    A,E:I  entered values: A=15, E=4, F=4, G=0, H=0.01013513514, I=0.01298701299
[128] B="Baseline" | C="5B" | D="Other medical side effects"
    A,E:H,J  entered values: A=5, E=2, F=0, G=2, H=0.001960784314, J=0.004480286738
    I  EMPTY (no value, no formula)
[129] B="Baseline" | C="10B" | D="Allergic reaction"
    A,E:J  entered values: A=10, E=2, F=1, G=1, H=0.002314814815, I=0.001945525292, J=0.001945525292
[130] B="Baseline" | C="1B" | D="Infertility"
    A,E:H,J  entered values: A=1, E=5, F=0, G=5, H=0.008928571429, J=0.01595744681
    I  EMPTY (no value, no formula)
[131] B="Baseline" | C="1B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=1, E=1, F=0, G=1, H=0.0009920634921, J=0.001773049645
    I  EMPTY (no value, no formula)
[132] B="Baseline" | C="19B" | D="Fever"
    A,E:J  entered values: A=19, E=7, F=4, G=3, H=0.01503759398, I=0.01339285714, J=0.01339285714
[133] B="Baseline" | C="13B" | D="Fainting"
    A,E:I  entered values: A=13, E=1, F=1, G=0, H=0.0009416195857, I=0.001388888889
[134] B="Baseline" | C="19B" | D="Other"
    A,E:J  entered values: A=19, E=2, F=1, G=1, H=0.005012531328, I=0.004464285714, J=0.004464285714
[135] B="Baseline" | C="16B" | D="Infertility"
    A,E:I  entered values: A=16, E=1, F=1, G=0, H=0.002427184466, I=0.00395256917
[136] B="Baseline" | C="9B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=9, E=1, F=0, G=1, H=0.00206185567, J=0.007042253521
    I  EMPTY (no value, no formula)
[137] B="Baseline" | C="12B" | D="Severe pain"
    A,E:J  entered values: A=12, E=6, F=4, G=2, H=0.0154494382, I=0.01458333333, J=0.008333333333
[138] B="Baseline" | C="14B" | D="Allergic reaction"
    A,E:H,J  entered values: A=14, E=1, F=0, G=1, H=0.000612745098, J=0.001
    I  EMPTY (no value, no formula)
[139] B="Baseline" | C="17B" | D="Severe pain"
    A,E:J  entered values: A=17, E=12, F=10, G=2, H=0.02375201288, I=0.02869352869, J=0.007326007326
[140] B="Baseline" | C="13B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=13, E=6, F=2, G=4, H=0.0131826742, I=0.002777777778, J=0.01666666667
[141] B="Baseline" | C="8B" | D="Other"
    A,E:H,J  entered values: A=8, E=2, F=0, G=2, H=0.004597701149, J=0.01047120419
    I  EMPTY (no value, no formula)
[142] B="Baseline" | C="4B" | D="Allergic reaction"
    A,E:J  entered values: A=4, E=5, F=3, G=2, H=0.004672897196, I=0.008888888889, J=0.004444444444
[143] B="Baseline" | C="18B" | D="Other"
    A,E:H,J  entered values: A=18, E=1, F=0, G=1, H=0.001984126984, J=0.002403846154
    I  EMPTY (no value, no formula)
[144] B="Baseline" | C="7B" | D="Severe pain"
    A,E:J  entered values: A=7, E=7, F=6, G=1, H=0.01066350711, I=0.0126984127, J=0.001587301587
[145] B="Baseline" | C="5B" | D="Redness and swelling at injection site"
    A,E:J  entered values: A=5, E=9, F=5, G=4, H=0.0137254902, I=0.01523297491, J=0.01612903226
[146] B="Baseline" | C="10B" | D="Infertility"
    A,E:H,J  entered values: A=10, E=1, F=0, G=1, H=0.002314814815, J=0.003891050584
    I  EMPTY (no value, no formula)
[147] B="Baseline" | C="12B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=12, E=6, F=6, G=0, H=0.01404494382, I=0.02083333333
[148] B="Baseline" | C="9B" | D="Other medical side effects"
    A,E:I  entered values: A=9, E=1, F=1, G=0, H=0.001030927835, I=0.003521126761
[149] B="Control" | C="24A" | D="Severe pain"
    A,E:J  entered values: A=24, E=3, F=2, G=1, H=0.004106776181, I=0.007009345794, J=0.002336448598
[150] B="Baseline" | C="10B" | D="Violate religions traditions"
    A,E:I  entered values: A=10, E=1, F=1, G=0, H=0.001157407407, I=0.001945525292
[151] B="Baseline" | C="6B" | D="Infertility"
    A,E:H,J  entered values: A=6, E=1, F=0, G=1, H=0.001377410468, J=0.005376344086
    I  EMPTY (no value, no formula)
[152] B="Baseline" | C="11B" | D="Allergic reaction"
    A,E:H,J  entered values: A=11, E=2, F=0, G=2, H=0.004219409283, J=0.005714285714
    I  EMPTY (no value, no formula)
[153] B="Baseline" | C="15B" | D="Other medical side effects"
    A,E:I  entered values: A=15, E=1, F=1, G=0, H=0.003378378378, I=0.004329004329
[154] B="Baseline" | C="3B" | D="Infertility"
    A,E:H,J  entered values: A=3, E=1, F=0, G=1, H=0.001012145749, J=0.001960784314
    I  EMPTY (no value, no formula)
[155] B="Baseline" | C="8B" | D="Don't know of any risks"
    A,E:J  entered values: A=8, E=397, F=173, G=224, H=0.9091954023, I=0.9031413613, J=1.167539267
[156] B="Baseline" | C="17B" | D="Other medical side effects"
    A,E:H,J  entered values: A=17, E=1, F=0, G=1, H=0.002415458937, J=0.003663003663
    I  EMPTY (no value, no formula)
[157] B="Baseline" | C="3B" | D="Allergic reaction"
    A,E:H,J  entered values: A=3, E=1, F=0, G=1, H=0.001012145749, J=0.001960784314
    I  EMPTY (no value, no formula)
[158] B="Baseline" | C="4B" | D="Other medical side effects"
    A,E:J  entered values: A=4, E=2, F=1, G=1, H=0.002336448598, I=0.003333333333, J=0.003333333333
[159] B="Baseline" | C="4B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=4, E=3, F=0, G=3, H=0.004672897196, J=0.01333333333
    I  EMPTY (no value, no formula)
[160] B="Baseline" | C="26B" | D="Other medical side effects"
    A,E:I  entered values: A=26, E=4, F=4, G=0, H=0.006644518272, I=0.007874015748
[161] B="Control" | C="24A" | D="Violate religions traditions"
    A,E:J  entered values: A=24, E=2, F=1, G=1, H=0.00205338809, I=0.002336448598, J=0.002336448598
[162] B="Baseline" | C="15B" | D="Redness and swelling at injection site"
    A,E:I  entered values: A=15, E=1, F=1, G=0, H=0.003378378378, I=0.004329004329
[163] B="Baseline" | C="6B" | D="Severe pain"
    A,E:J  entered values: A=6, E=13, F=1, G=12, H=0.03213957759, I=0.003584229391, J=0.1218637993
[164] B="Baseline" | C="20B" | D="Violate religions traditions"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.002525252525, J=0.007518796992
    I  EMPTY (no value, no formula)
[165] B="Baseline" | C="5B" | D="Violate other traditions"
    A,E:H,J  entered values: A=5, E=1, F=0, G=1, H=0.002352941176, J=0.005376344086
    I  EMPTY (no value, no formula)
[166] B="Baseline" | C="19B" | D="Allergic reaction"
    A,E:H,J  entered values: A=19, E=1, F=0, G=1, H=0.002506265664, J=0.004464285714
    I  EMPTY (no value, no formula)
[167] B="Baseline" | C="12B" | D="Violate religions traditions"
    A,E:I  entered values: A=12, E=1, F=1, G=0, H=0.001404494382, I=0.002083333333
[168] B="Baseline" | C="25B" | D="Allergic reaction"
    A,E:H,J  entered values: A=25, E=1, F=0, G=1, H=0.0008090614887, J=0.001689189189
    I  EMPTY (no value, no formula)
[169] B="Baseline" | C="19B" | D="Other medical side effects"
    A,E:I  entered values: A=19, E=1, F=1, G=0, H=0.001253132832, I=0.002232142857
[170] B="Baseline" | C="9B" | D="Allergic reaction"
    A,E:H,J  entered values: A=9, E=1, F=0, G=1, H=0.001030927835, J=0.003521126761
    I  EMPTY (no value, no formula)
[171] B="Baseline" | C="1B" | D="Allergic reaction"
    A,E:J  entered values: A=1, E=3, F=2, G=1, H=0.003472222222, I=0.005319148936, J=0.0008865248227
[172] B="Baseline" | C="12B" | D="Fever"
    A,E:J  entered values: A=12, E=41, F=39, G=2, H=0.1137640449, I=0.1604166667, J=0.008333333333
[173] B="Baseline" | C="10B" | D="Other"
    A,E:J  entered values: A=10, E=2, F=1, G=1, H=0.00462962963, I=0.003891050584, J=0.003891050584
[174] B="Control" | C="24A" | D="Other"
    A,E:J  entered values: A=24, E=13, F=6, G=7, H=0.02361396304, I=0.02570093458, J=0.02803738318
[175] B="Baseline" | C="26B" | D="Fainting"
    A,E:I  entered values: A=26, E=1, F=1, G=0, H=0.0008305647841, I=0.0009842519685
[176] B="Baseline" | C="15B" | D="Infertility"
    A,E:H,J  entered values: A=15, E=1, F=0, G=1, H=0.003378378378, J=0.004329004329
    I  EMPTY (no value, no formula)
[177] B="Baseline" | C="20B" | D="Allergic reaction"
    A,E:H,J  entered values: A=20, E=1, F=0, G=1, H=0.001262626263, J=0.003759398496
    I  EMPTY (no value, no formula)
```
