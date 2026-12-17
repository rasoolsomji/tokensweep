# CP5. Vaccination Sentiment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Sentiment" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="12B" | D="More beneficial"
    A,E:J  entered values: A=12, E=321, F=232, G=89, H=0.9016853933, I=0.9666666667, J=0.3708333333
[3] B="Baseline" | C="14B" | D="More beneficial"
    A,E:J  entered values: A=14, E=346, F=226, G=120, H=0.8480392157, I=0.904, J=0.48
[4] B="Baseline" | C="16B" | D="More beneficial"
    A,E:J  entered values: A=16, E=374, F=243, G=131, H=0.9077669903, I=0.9604743083, J=0.5177865613
[5] B="Baseline" | C="21B" | D="More beneficial"
    A,E:J  entered values: A=21, E=357, F=297, G=60, H=0.7760869565, I=0.8786982249, J=0.1775147929
[6] B="Baseline" | C="22B" | D="More beneficial"
    A,E:J  entered values: A=22, E=468, F=444, G=24, H=0.9873417722, I=0.997752809, J=0.05393258427
[7] B="Control" | C="24A" | D="More beneficial"
    A,E:J  entered values: A=24, E=350, F=164, G=186, H=0.7186858316, I=0.7663551402, J=0.8691588785
[8] B="Baseline" | C="24B" | D="Don't know"
    A,E:J  entered values: A=24, E=280, F=111, G=169, H=0.5118829982, I=0.3992805755, J=0.6079136691
[9] B="Baseline" | C="26B" | D="More beneficial"
    A,E:J  entered values: A=26, E=544, F=476, G=68, H=0.903654485, I=0.937007874, J=0.1338582677
[10] B="Baseline" | C="3B" | D="More beneficial"
    A,E:J  entered values: A=3, E=400, F=238, G=162, H=0.8097165992, I=0.9333333333, J=0.6352941176
[11] B="Baseline" | C="5B" | D="More beneficial"
    A,E:J  entered values: A=5, E=357, F=173, G=184, H=0.84, I=0.9301075269, J=0.9892473118
[12] B="Baseline" | C="9B" | D="More beneficial"
    A,E:J  entered values: A=9, E=282, F=91, G=191, H=0.581443299, I=0.6408450704, J=1.345070423
[13] B="Baseline" | C="15B" | D="Don't know"
    A,E:J  entered values: A=15, E=15, F=2, G=13, H=0.05067567568, I=0.008658008658, J=0.05627705628
[14] B="Baseline" | C="30B" | D="More beneficial"
    A,E:J  entered values: A=30, E=416, F=250, G=166, H=0.7311072056, I=0.8680555556, J=0.5763888889
[15] B="Baseline" | C="6B" | D="More beneficial"
    A,E:J  entered values: A=6, E=234, F=73, G=161, H=0.6446280992, I=0.7849462366, J=1.731182796
[16] B="Baseline" | C="17B" | D="More harmful"
    A,E:J  entered values: A=17, E=12, F=6, G=6, H=0.02898550725, I=0.02197802198, J=0.02197802198
[17] B="Baseline" | C="20B" | D="More beneficial"
    A,E:J  entered values: A=20, E=243, F=98, G=145, H=0.6136363636, I=0.7368421053, J=1.090225564
[18] B="Baseline" | C="8B" | D="Don't know"
    A,E:J  entered values: A=8, E=61, F=4, G=57, H=0.1402298851, I=0.02094240838, J=0.2984293194
[19] B="Baseline" | C="20B" | D="Don't know"
    A,E:J  entered values: A=20, E=139, F=29, G=110, H=0.351010101, I=0.2180451128, J=0.8270676692
[20] B="Baseline" | C="8B" | D="More beneficial"
    A,E:J  entered values: A=8, E=357, F=182, G=175, H=0.8206896552, I=0.9528795812, J=0.9162303665
[21] B="Baseline" | C="23B" | D="More harmful"
    A,E:J  entered values: A=23, E=49, F=47, G=2, H=0.06930693069, I=0.07088989442, J=0.003016591252
[22] B="Baseline" | C="28B" | D="More beneficial"
    A,E:J  entered values: A=28, E=613, F=501, G=112, H=0.9474497682, I=0.9881656805, J=0.2209072978
[23] B="Baseline" | C="7B" | D="More beneficial"
    A,E:J  entered values: A=7, E=386, F=302, G=84, H=0.9146919431, I=0.9587301587, J=0.2666666667
[24] B="Baseline" | C="27B" | D="More beneficial"
    A,E:J  entered values: A=27, E=423, F=377, G=46, H=0.8867924528, I=0.9448621554, J=0.1152882206
[25] B="Baseline" | C="13B" | D="More beneficial"
    A,E:J  entered values: A=13, E=312, F=228, G=84, H=0.8813559322, I=0.95, J=0.35
[26] B="Baseline" | C="4B" | D="More beneficial"
    A,E:J  entered values: A=4, E=291, F=103, G=188, H=0.6830985915, I=0.6866666667, J=1.253333333
[27] B="Baseline" | C="6B" | D="Don't know"
    A,E:J  entered values: A=6, E=126, F=20, G=106, H=0.347107438, I=0.2150537634, J=1.139784946
[28] B="Baseline" | C="25B" | D="More beneficial"
    A,E:J  entered values: A=25, E=398, F=206, G=192, H=0.644012945, I=0.6959459459, J=0.6486486486
[29] B="Baseline" | C="30B" | D="Don't know"
    A,E:J  entered values: A=30, E=99, F=21, G=78, H=0.1739894552, I=0.07291666667, J=0.2708333333
[30] B="Baseline" | C="31B" | D="More beneficial"
    A,E:J  entered values: A=31, E=452, F=230, G=222, H=0.7422003284, I=0.8582089552, J=0.828358209
[31] B="Baseline" | C="10B" | D="More beneficial"
    A,E:J  entered values: A=10, E=371, F=246, G=125, H=0.8587962963, I=0.9571984436, J=0.486381323
[32] B="Baseline" | C="10B" | D="Don't know"
    A,E:J  entered values: A=10, E=57, F=10, G=47, H=0.1319444444, I=0.03891050584, J=0.1828793774
[33] B="Baseline" | C="9B" | D="Don't know"
    A,E:J  entered values: A=9, E=154, F=34, G=120, H=0.3175257732, I=0.2394366197, J=0.8450704225
[34] B="Baseline" | C="17B" | D="Don't know"
    A,E:J  entered values: A=17, E=43, F=14, G=29, H=0.1038647343, I=0.05128205128, J=0.1062271062
[35] B="Baseline" | C="18B" | D="More beneficial"
    A,E:J  entered values: A=18, E=463, F=388, G=75, H=0.9186507937, I=0.9326923077, J=0.1802884615
[36] B="Baseline" | C="1B" | D="More beneficial"
    A,E:J  entered values: A=1, E=408, F=263, G=145, H=0.8095238095, I=0.9326241135, J=0.5141843972
[37] B="Baseline" | C="31B" | D="Don't know"
    A,E:J  entered values: A=31, E=149, F=38, G=111, H=0.2446633826, I=0.1417910448, J=0.4141791045
[38] B="Control" | C="24A" | D="More harmful"
    A,E:J  entered values: A=24, E=21, F=6, G=15, H=0.0431211499, I=0.02803738318, J=0.07009345794
[39] B="Baseline" | C="27B" | D="Don't know"
    A,E:J  entered values: A=27, E=40, F=11, G=29, H=0.08385744235, I=0.02756892231, J=0.07268170426
[40] B="Baseline" | C="4B" | D="Don't know"
    A,E:J  entered values: A=4, E=122, F=46, G=76, H=0.2863849765, I=0.3066666667, J=0.5066666667
[41] B="Baseline" | C="18B" | D="Don't know"
    A,E:J  entered values: A=18, E=32, F=22, G=10, H=0.06349206349, I=0.05288461538, J=0.02403846154
[42] B="Baseline" | C="2B" | D="More beneficial"
    A,E:J  entered values: A=2, E=380, F=208, G=172, H=0.8962264151, I=0.9585253456, J=0.7926267281
[43] B="Baseline" | C="12B" | D="Don't know"
    A,E:J  entered values: A=12, E=33, F=8, G=25, H=0.09269662921, I=0.03333333333, J=0.1041666667
[44] B="Baseline" | C="25B" | D="More harmful"
    A,E:H,J  entered values: A=25, E=9, F=0, G=9, H=0.0145631068, J=0.03040540541
    I  EMPTY (no value, no formula)
[45] B="Baseline" | C="19B" | D="Don't know"
    A,E:J  entered values: A=19, E=54, F=19, G=35, H=0.1353383459, I=0.08482142857, J=0.15625
[46] B="Baseline" | C="26B" | D="Don't know"
    A,E:J  entered values: A=26, E=49, F=28, G=21, H=0.08139534884, I=0.05511811024, J=0.04133858268
[47] B="Baseline" | C="14B" | D="More harmful"
    A,E:J  entered values: A=14, E=3, F=1, G=2, H=0.007352941176, I=0.004, J=0.008
[48] B="Baseline" | C="14B" | D="Don't know"
    A,E:J  entered values: A=14, E=59, F=23, G=36, H=0.1446078431, I=0.092, J=0.144
[49] B="Baseline" | C="30B" | D="More harmful"
    A,E:J  entered values: A=30, E=54, F=17, G=37, H=0.09490333919, I=0.05902777778, J=0.1284722222
[50] B="Baseline" | C="11B" | D="More beneficial"
    A,E:J  entered values: A=11, E=431, F=330, G=101, H=0.9092827004, I=0.9428571429, J=0.2885714286
[51] B="Baseline" | C="11B" | D="More harmful"
    A,E:J  entered values: A=11, E=3, F=1, G=2, H=0.006329113924, I=0.002857142857, J=0.005714285714
[52] B="Baseline" | C="3B" | D="Don't know"
    A,E:J  entered values: A=3, E=83, F=15, G=68, H=0.1680161943, I=0.05882352941, J=0.2666666667
[53] B="Baseline" | C="16B" | D="Don't know"
    A,E:J  entered values: A=16, E=34, F=8, G=26, H=0.08252427184, I=0.03162055336, J=0.1027667984
[54] B="Control" | C="24A" | D="Don't know"
    A,E:J  entered values: A=24, E=116, F=44, G=72, H=0.2381930185, I=0.2056074766, J=0.3364485981
[55] B="Baseline" | C="29B" | D="Don't know"
    A,E:J  entered values: A=29, E=14, F=8, G=6, H=0.02157164869, I=0.01305057096, J=0.009787928222
[56] B="Baseline" | C="28B" | D="Don't know"
    A,E:J  entered values: A=28, E=29, F=4, G=25, H=0.04482225657, I=0.007889546351, J=0.04930966469
[57] B="Baseline" | C="20B" | D="More harmful"
    A,E:J  entered values: A=20, E=14, F=6, G=8, H=0.03535353535, I=0.04511278195, J=0.06015037594
[58] B="Baseline" | C="12B" | D="More harmful"
    A,E:H,J  entered values: A=12, E=2, F=0, G=2, H=0.005617977528, J=0.008333333333
    I  EMPTY (no value, no formula)
[59] B="Baseline" | C="1B" | D="More harmful"
    A,E:J  entered values: A=1, E=6, F=1, G=5, H=0.0119047619, I=0.003546099291, J=0.01773049645
[60] B="Baseline" | C="23B" | D="Don't know"
    A,E:J  entered values: A=23, E=28, F=20, G=8, H=0.0396039604, I=0.03016591252, J=0.01206636501
[61] B="Baseline" | C="27B" | D="More harmful"
    A,E:J  entered values: A=27, E=14, F=11, G=3, H=0.02935010482, I=0.02756892231, J=0.007518796992
[62] B="Baseline" | C="5B" | D="More harmful"
    A,E:J  entered values: A=5, E=17, F=7, G=10, H=0.04, I=0.0376344086, J=0.05376344086
[63] B="Baseline" | C="13B" | D="More harmful"
    A,E:J  entered values: A=13, E=5, F=2, G=3, H=0.01412429379, I=0.008333333333, J=0.0125
[64] B="Baseline" | C="3B" | D="More harmful"
    A,E:J  entered values: A=3, E=11, F=2, G=9, H=0.02226720648, I=0.007843137255, J=0.03529411765
[65] B="Baseline" | C="9B" | D="More harmful"
    A,E:J  entered values: A=9, E=49, F=17, G=32, H=0.1010309278, I=0.1197183099, J=0.2253521127
[66] B="Baseline" | C="11B" | D="Don't know"
    A,E:J  entered values: A=11, E=40, F=19, G=21, H=0.08438818565, I=0.05428571429, J=0.06
[67] B="Baseline" | C="19B" | D="More harmful"
    A,E:J  entered values: A=19, E=8, F=3, G=5, H=0.02005012531, I=0.01339285714, J=0.02232142857
[68] B="Baseline" | C="2B" | D="More harmful"
    A,E:H,J  entered values: A=2, E=4, F=0, G=4, H=0.009433962264, J=0.01843317972
    I  EMPTY (no value, no formula)
[69] B="Baseline" | C="15B" | D="More harmful"
    A,E:J  entered values: A=15, E=6, F=1, G=5, H=0.02027027027, I=0.004329004329, J=0.02164502165
[70] B="Baseline" | C="24B" | D="More harmful"
    A,E:H,J  entered values: A=24, E=3, F=0, G=3, H=0.005484460695, J=0.01079136691
    I  EMPTY (no value, no formula)
[71] B="Baseline" | C="8B" | D="More harmful"
    A,E:J  entered values: A=8, E=17, F=5, G=12, H=0.03908045977, I=0.02617801047, J=0.06282722513
[72] B="Baseline" | C="22B" | D="Don't know"
    A,E:H,J  entered values: A=22, E=5, F=0, G=5, H=0.01054852321, J=0.01123595506
    I  EMPTY (no value, no formula)
[73] B="Baseline" | C="26B" | D="More harmful"
    A,E:J  entered values: A=26, E=9, F=4, G=5, H=0.01495016611, I=0.007874015748, J=0.009842519685
[74] B="Baseline" | C="18B" | D="More harmful"
    A,E:J  entered values: A=18, E=9, F=6, G=3, H=0.01785714286, I=0.01442307692, J=0.007211538462
[75] B="Baseline" | C="16B" | D="More harmful"
    A,E:J  entered values: A=16, E=4, F=2, G=2, H=0.009708737864, I=0.00790513834, J=0.00790513834
[76] B="Baseline" | C="6B" | D="More harmful"
    A,E:H,J  entered values: A=6, E=3, F=0, G=3, H=0.00826446281, J=0.03225806452
    I  EMPTY (no value, no formula)
[77] B="Baseline" | C="29B" | D="More harmful"
    A,E:J  entered values: A=29, E=18, F=16, G=2, H=0.02773497689, I=0.02610114192, J=0.003262642741
[78] B="Baseline" | C="21B" | D="More harmful"
    A,E:H,J  entered values: A=21, E=2, F=0, G=2, H=0.004347826087, J=0.005917159763
    I  EMPTY (no value, no formula)
[79] B="Baseline" | C="10B" | D="More harmful"
    A,E:J  entered values: A=10, E=4, F=1, G=3, H=0.009259259259, I=0.003891050584, J=0.01167315175
[80] B="Baseline" | C="15B" | D="More beneficial"
    A,E:J  entered values: A=15, E=275, F=228, G=47, H=0.9290540541, I=0.987012987, J=0.2034632035
[81] B="Baseline" | C="5B" | D="Don't know"
    A,E:J  entered values: A=5, E=51, F=6, G=45, H=0.12, I=0.03225806452, J=0.2419354839
[82] B="Baseline" | C="7B" | D="More harmful"
    A,E:H,J  entered values: A=7, E=2, F=0, G=2, H=0.004739336493, J=0.006349206349
    I  EMPTY (no value, no formula)
[83] B="Baseline" | C="22B" | D="More harmful"
    A,E:I  entered values: A=22, E=1, F=1, G=0, H=0.002109704641, I=0.002247191011
[84] B="Baseline" | C="7B" | D="Don't know"
    A,E:J  entered values: A=7, E=34, F=13, G=21, H=0.08056872038, I=0.04126984127, J=0.06666666667
[85] B="Baseline" | C="31B" | D="More harmful"
    A,E:H,J  entered values: A=31, E=8, F=0, G=8, H=0.013136289, J=0.02985074627
    I  EMPTY (no value, no formula)
[86] B="Baseline" | C="23B" | D="More beneficial"
    A,E:J  entered values: A=23, E=630, F=596, G=34, H=0.8910891089, I=0.8989441931, J=0.05128205128
[87] B="Baseline" | C="24B" | D="More beneficial"
    A,E:J  entered values: A=24, E=264, F=167, G=97, H=0.4826325411, I=0.6007194245, J=0.3489208633
[88] B="Baseline" | C="2B" | D="Don't know"
    A,E:J  entered values: A=2, E=40, F=9, G=31, H=0.09433962264, I=0.04147465438, J=0.1428571429
[89] B="Baseline" | C="4B" | D="More harmful"
    A,E:J  entered values: A=4, E=13, F=1, G=12, H=0.03051643192, I=0.006666666667, J=0.08
[90] B="Baseline" | C="17B" | D="More beneficial"
    A,E:J  entered values: A=17, E=359, F=253, G=106, H=0.8671497585, I=0.9267399267, J=0.3882783883
[91] B="Baseline" | C="13B" | D="Don't know"
    A,E:J  entered values: A=13, E=37, F=10, G=27, H=0.104519774, I=0.04166666667, J=0.1125
[92] B="Baseline" | C="19B" | D="More beneficial"
    A,E:J  entered values: A=19, E=337, F=202, G=135, H=0.8446115288, I=0.9017857143, J=0.6026785714
[93] B="Baseline" | C="1B" | D="Don't know"
    A,E:J  entered values: A=1, E=90, F=18, G=72, H=0.1785714286, I=0.06382978723, J=0.2553191489
[94] B="Baseline" | C="29B" | D="More beneficial"
    A,E:J  entered values: A=29, E=617, F=589, G=28, H=0.9506933744, I=0.9608482871, J=0.04567699837
[95] B="Baseline" | C="21B" | D="Don't know"
    A,E:J  entered values: A=21, E=101, F=41, G=60, H=0.2195652174, I=0.1213017751, J=0.1775147929
[96] B="Baseline" | C="25B" | D="Don't know"
    A,E:J  entered values: A=25, E=211, F=90, G=121, H=0.3414239482, I=0.3040540541, J=0.4087837838
[97] B="Baseline" | C="28B" | D="More harmful"
    A,E:J  entered values: A=28, E=5, F=2, G=3, H=0.00772797527, I=0.003944773176, J=0.005917159763
[98] B="Baseline" | C="32B" | D="More beneficial"
    A,E:J  entered values: A=32, E=426, F=271, G=155, H=0.8893528184, I=0.9609929078, J=0.5496453901
[99] B="Baseline" | C="32B" | D="More harmful"
    A,E:H,J  entered values: A=32, E=1, F=0, G=1, H=0.002087682672, J=0.003546099291
    I  EMPTY (no value, no formula)
[100] B="Baseline" | C="32B" | D="Don't know"
    A,E:J  entered values: A=32, E=52, F=11, G=41, H=0.108559499, I=0.0390070922, J=0.1453900709
[101] B="Baseline" | C="33B" | D="More harmful"
    A,E:J  entered values: A=33, E=10, F=5, G=5, H=0.01700680272, I=0.01179245283, J=0.01179245283
[102] B="Baseline" | C="33B" | D="More beneficial"
    A,E:J  entered values: A=33, E=530, F=412, G=118, H=0.9013605442, I=0.9716981132, J=0.2783018868
[103] B="Baseline" | C="33B" | D="Don't know"
    A,E:J  entered values: A=33, E=48, F=7, G=41, H=0.08163265306, I=0.01650943396, J=0.09669811321
[104] B="Baseline" | C="34B" | D="More beneficial"
    A,E:J  entered values: A=34, E=473, F=393, G=80, H=0.9478957916, I=0.9751861042, J=0.1985111663
[105] B="Baseline" | C="34B" | D="Don't know"
    A,E:J  entered values: A=34, E=25, F=10, G=15, H=0.0501002004, I=0.02481389578, J=0.03722084367
[106] B="Baseline" | C="34B" | D="More harmful"
    A,E:H,J  entered values: A=34, E=1, F=0, G=1, H=0.002004008016, J=0.002481389578
    I  EMPTY (no value, no formula)
[107] B="Baseline" | C="35B" | D="Don't know"
    A,E:J  entered values: A=35, E=52, F=11, G=41, H=0.09904761905, I=0.03405572755, J=0.1269349845
[108] B="Baseline" | C="35B" | D="More beneficial"
    A,E:J  entered values: A=35, E=439, F=286, G=153, H=0.8361904762, I=0.8854489164, J=0.4736842105
[109] B="Baseline" | C="35B" | D="More harmful"
    A,E:J  entered values: A=35, E=34, F=26, G=8, H=0.06476190476, I=0.08049535604, J=0.02476780186
[110] B="Baseline" | C="36B" | D="Don't know"
    A,E:J  entered values: A=36, E=37, F=11, G=26, H=0.07184466019, I=0.02956989247, J=0.06989247312
[111] B="Baseline" | C="36B" | D="More harmful"
    A,E:J  entered values: A=36, E=5, F=1, G=4, H=0.009708737864, I=0.002688172043, J=0.01075268817
[112] B="Baseline" | C="36B" | D="More beneficial"
    A,E:J  entered values: A=36, E=473, F=360, G=113, H=0.9184466019, I=0.9677419355, J=0.3037634409
```
