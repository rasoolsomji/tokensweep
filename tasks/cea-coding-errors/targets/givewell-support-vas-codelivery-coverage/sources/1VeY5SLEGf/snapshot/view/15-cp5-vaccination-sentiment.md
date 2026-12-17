# CP5. Vaccination Sentiment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cohort" | B="Cohort_Type" | C="Identifier" | D="Vaccination_Sentiment" | E="Observations" | F="Vaccinated_Observations" | G="Not_Vaccinated_Observations" | H="Weighted_Observations" | I="Vaccinated_Weighted_Observations" | J="Not_Vaccinated_Weighted_Observations"
[2] B="Baseline" | C="11B" | D="More beneficial"
    A,E:J  entered values: A=11, E=431, F=330, G=101, H=0.9092827004, I=0.9428571429, J=0.2885714286
[3] B="Baseline" | C="14B" | D="More beneficial"
    A,E:J  entered values: A=14, E=346, F=226, G=120, H=0.8480392157, I=0.904, J=0.48
[4] B="Baseline" | C="16B" | D="More beneficial"
    A,E:J  entered values: A=16, E=374, F=243, G=131, H=0.9077669903, I=0.9604743083, J=0.5177865613
[5] B="Baseline" | C="2B" | D="More beneficial"
    A,E:J  entered values: A=2, E=380, F=208, G=172, H=0.8962264151, I=0.9585253456, J=0.7926267281
[6] B="Baseline" | C="4B" | D="More beneficial"
    A,E:J  entered values: A=4, E=291, F=103, G=188, H=0.6799065421, I=0.6866666667, J=1.253333333
[7] B="Baseline" | C="5B" | D="More beneficial"
    A,E:J  entered values: A=5, E=357, F=173, G=184, H=0.84, I=0.9301075269, J=0.9892473118
[8] B="Baseline" | C="13B" | D="More beneficial"
    A,E:J  entered values: A=13, E=312, F=228, G=84, H=0.8813559322, I=0.95, J=0.35
[9] B="Baseline" | C="18B" | D="More beneficial"
    A,E:J  entered values: A=18, E=463, F=388, G=75, H=0.9186507937, I=0.9326923077, J=0.1802884615
[10] B="Baseline" | C="19B" | D="Don't know"
    A,E:J  entered values: A=19, E=54, F=19, G=35, H=0.1353383459, I=0.08482142857, J=0.15625
[11] B="Baseline" | C="20B" | D="Don't know"
    A,E:J  entered values: A=20, E=139, F=29, G=110, H=0.351010101, I=0.2180451128, J=0.8270676692
[12] B="Baseline" | C="6B" | D="More beneficial"
    A,E:J  entered values: A=6, E=234, F=73, G=161, H=0.6446280992, I=0.7849462366, J=1.731182796
[13] B="Baseline" | C="3B" | D="More beneficial"
    A,E:J  entered values: A=3, E=400, F=238, G=162, H=0.8097165992, I=0.9333333333, J=0.6352941176
[14] B="Baseline" | C="8B" | D="Don't know"
    A,E:J  entered values: A=8, E=61, F=4, G=57, H=0.1402298851, I=0.02094240838, J=0.2984293194
[15] B="Baseline" | C="12B" | D="More beneficial"
    A,E:J  entered values: A=12, E=321, F=232, G=89, H=0.9016853933, I=0.9666666667, J=0.3708333333
[16] B="Baseline" | C="16B" | D="More harmful"
    A,E:J  entered values: A=16, E=4, F=2, G=2, H=0.009708737864, I=0.00790513834, J=0.00790513834
[17] B="Baseline" | C="4B" | D="Don't know"
    A,E:J  entered values: A=4, E=124, F=46, G=78, H=0.2897196262, I=0.3066666667, J=0.52
[18] B="Baseline" | C="7B" | D="More beneficial"
    A,E:J  entered values: A=7, E=386, F=302, G=84, H=0.9146919431, I=0.9587301587, J=0.2666666667
[19] B="Baseline" | C="1B" | D="More beneficial"
    A,E:J  entered values: A=1, E=408, F=263, G=145, H=0.8095238095, I=0.9326241135, J=0.5141843972
[20] B="Baseline" | C="20B" | D="More beneficial"
    A,E:J  entered values: A=20, E=243, F=98, G=145, H=0.6136363636, I=0.7368421053, J=1.090225564
[21] B="Baseline" | C="18B" | D="Don't know"
    A,E:J  entered values: A=18, E=32, F=22, G=10, H=0.06349206349, I=0.05288461538, J=0.02403846154
[22] B="Baseline" | C="15B" | D="More harmful"
    A,E:J  entered values: A=15, E=6, F=1, G=5, H=0.02027027027, I=0.004329004329, J=0.02164502165
[23] B="Baseline" | C="14B" | D="Don't know"
    A,E:J  entered values: A=14, E=59, F=23, G=36, H=0.1446078431, I=0.092, J=0.144
[24] B="Baseline" | C="8B" | D="More beneficial"
    A,E:J  entered values: A=8, E=357, F=182, G=175, H=0.8206896552, I=0.9528795812, J=0.9162303665
[25] B="Baseline" | C="9B" | D="More beneficial"
    A,E:J  entered values: A=9, E=282, F=91, G=191, H=0.581443299, I=0.6408450704, J=1.345070423
[26] B="Baseline" | C="3B" | D="Don't know"
    A,E:J  entered values: A=3, E=83, F=15, G=68, H=0.1680161943, I=0.05882352941, J=0.2666666667
[27] B="Baseline" | C="12B" | D="Don't know"
    A,E:J  entered values: A=12, E=33, F=8, G=25, H=0.09269662921, I=0.03333333333, J=0.1041666667
[28] B="Control" | C="24A" | D="More beneficial"
    A,E:J  entered values: A=24, E=350, F=164, G=186, H=0.7186858316, I=0.7663551402, J=0.8691588785
[29] B="Baseline" | C="15B" | D="Don't know"
    A,E:J  entered values: A=15, E=15, F=2, G=13, H=0.05067567568, I=0.008658008658, J=0.05627705628
[30] B="Baseline" | C="9B" | D="Don't know"
    A,E:J  entered values: A=9, E=154, F=34, G=120, H=0.3175257732, I=0.2394366197, J=0.8450704225
[31] B="Control" | C="24A" | D="More harmful"
    A,E:J  entered values: A=24, E=21, F=6, G=15, H=0.0431211499, I=0.02803738318, J=0.07009345794
[32] B="Baseline" | C="6B" | D="Don't know"
    A,E:J  entered values: A=6, E=126, F=20, G=106, H=0.347107438, I=0.2150537634, J=1.139784946
[33] B="Baseline" | C="25B" | D="More beneficial"
    A,E:J  entered values: A=25, E=398, F=206, G=192, H=0.644012945, I=0.6959459459, J=0.6486486486
[34] B="Baseline" | C="10B" | D="Don't know"
    A,E:J  entered values: A=10, E=57, F=10, G=47, H=0.1319444444, I=0.03891050584, J=0.1828793774
[35] B="Baseline" | C="10B" | D="More beneficial"
    A,E:J  entered values: A=10, E=371, F=246, G=125, H=0.8587962963, I=0.9571984436, J=0.486381323
[36] B="Baseline" | C="17B" | D="Don't know"
    A,E:J  entered values: A=17, E=43, F=14, G=29, H=0.1038647343, I=0.05128205128, J=0.1062271062
[37] B="Baseline" | C="26B" | D="Don't know"
    A,E:J  entered values: A=26, E=49, F=28, G=21, H=0.08139534884, I=0.05511811024, J=0.04133858268
[38] B="Baseline" | C="11B" | D="Don't know"
    A,E:J  entered values: A=11, E=40, F=19, G=21, H=0.08438818565, I=0.05428571429, J=0.06
[39] B="Baseline" | C="18B" | D="More harmful"
    A,E:J  entered values: A=18, E=9, F=6, G=3, H=0.01785714286, I=0.01442307692, J=0.007211538462
[40] B="Baseline" | C="9B" | D="More harmful"
    A,E:J  entered values: A=9, E=49, F=17, G=32, H=0.1010309278, I=0.1197183099, J=0.2253521127
[41] B="Baseline" | C="8B" | D="More harmful"
    A,E:J  entered values: A=8, E=17, F=5, G=12, H=0.03908045977, I=0.02617801047, J=0.06282722513
[42] B="Baseline" | C="16B" | D="Don't know"
    A,E:J  entered values: A=16, E=34, F=8, G=26, H=0.08252427184, I=0.03162055336, J=0.1027667984
[43] B="Baseline" | C="20B" | D="More harmful"
    A,E:J  entered values: A=20, E=14, F=6, G=8, H=0.03535353535, I=0.04511278195, J=0.06015037594
[44] B="Baseline" | C="17B" | D="More harmful"
    A,E:J  entered values: A=17, E=12, F=6, G=6, H=0.02898550725, I=0.02197802198, J=0.02197802198
[45] B="Control" | C="24A" | D="Don't know"
    A,E:J  entered values: A=24, E=116, F=44, G=72, H=0.2381930185, I=0.2056074766, J=0.3364485981
[46] B="Baseline" | C="12B" | D="More harmful"
    A,E:H,J  entered values: A=12, E=2, F=0, G=2, H=0.005617977528, J=0.008333333333
    I  EMPTY (no value, no formula)
[47] B="Baseline" | C="1B" | D="More harmful"
    A,E:J  entered values: A=1, E=6, F=1, G=5, H=0.0119047619, I=0.003546099291, J=0.01773049645
[48] B="Baseline" | C="25B" | D="More harmful"
    A,E:H,J  entered values: A=25, E=9, F=0, G=9, H=0.0145631068, J=0.03040540541
    I  EMPTY (no value, no formula)
[49] B="Baseline" | C="13B" | D="More harmful"
    A,E:J  entered values: A=13, E=5, F=2, G=3, H=0.01412429379, I=0.008333333333, J=0.0125
[50] B="Baseline" | C="6B" | D="More harmful"
    A,E:H,J  entered values: A=6, E=3, F=0, G=3, H=0.00826446281, J=0.03225806452
    I  EMPTY (no value, no formula)
[51] B="Baseline" | C="5B" | D="More harmful"
    A,E:J  entered values: A=5, E=17, F=7, G=10, H=0.04, I=0.0376344086, J=0.05376344086
[52] B="Baseline" | C="26B" | D="More harmful"
    A,E:J  entered values: A=26, E=9, F=4, G=5, H=0.01495016611, I=0.007874015748, J=0.009842519685
[53] B="Baseline" | C="10B" | D="More harmful"
    A,E:J  entered values: A=10, E=4, F=1, G=3, H=0.009259259259, I=0.003891050584, J=0.01167315175
[54] B="Baseline" | C="26B" | D="More beneficial"
    A,E:J  entered values: A=26, E=544, F=476, G=68, H=0.903654485, I=0.937007874, J=0.1338582677
[55] B="Baseline" | C="11B" | D="More harmful"
    A,E:J  entered values: A=11, E=3, F=1, G=2, H=0.006329113924, I=0.002857142857, J=0.005714285714
[56] B="Baseline" | C="14B" | D="More harmful"
    A,E:J  entered values: A=14, E=3, F=1, G=2, H=0.007352941176, I=0.004, J=0.008
[57] B="Baseline" | C="5B" | D="Don't know"
    A,E:J  entered values: A=5, E=51, F=6, G=45, H=0.12, I=0.03225806452, J=0.2419354839
[58] B="Baseline" | C="19B" | D="More harmful"
    A,E:J  entered values: A=19, E=8, F=3, G=5, H=0.02005012531, I=0.01339285714, J=0.02232142857
[59] B="Baseline" | C="7B" | D="More harmful"
    A,E:H,J  entered values: A=7, E=2, F=0, G=2, H=0.004739336493, J=0.006349206349
    I  EMPTY (no value, no formula)
[60] B="Baseline" | C="7B" | D="Don't know"
    A,E:J  entered values: A=7, E=34, F=13, G=21, H=0.08056872038, I=0.04126984127, J=0.06666666667
[61] B="Baseline" | C="2B" | D="Don't know"
    A,E:J  entered values: A=2, E=40, F=9, G=31, H=0.09433962264, I=0.04147465438, J=0.1428571429
[62] B="Baseline" | C="3B" | D="More harmful"
    A,E:J  entered values: A=3, E=11, F=2, G=9, H=0.02226720648, I=0.007843137255, J=0.03529411765
[63] B="Baseline" | C="4B" | D="More harmful"
    A,E:J  entered values: A=4, E=13, F=1, G=12, H=0.03037383178, I=0.006666666667, J=0.08
[64] B="Baseline" | C="15B" | D="More beneficial"
    A,E:J  entered values: A=15, E=275, F=228, G=47, H=0.9290540541, I=0.987012987, J=0.2034632035
[65] B="Baseline" | C="2B" | D="More harmful"
    A,E:H,J  entered values: A=2, E=4, F=0, G=4, H=0.009433962264, J=0.01843317972
    I  EMPTY (no value, no formula)
[66] B="Baseline" | C="1B" | D="Don't know"
    A,E:J  entered values: A=1, E=90, F=18, G=72, H=0.1785714286, I=0.06382978723, J=0.2553191489
[67] B="Baseline" | C="19B" | D="More beneficial"
    A,E:J  entered values: A=19, E=337, F=202, G=135, H=0.8446115288, I=0.9017857143, J=0.6026785714
[68] B="Baseline" | C="25B" | D="Don't know"
    A,E:J  entered values: A=25, E=211, F=90, G=121, H=0.3414239482, I=0.3040540541, J=0.4087837838
[69] B="Baseline" | C="17B" | D="More beneficial"
    A,E:J  entered values: A=17, E=359, F=253, G=106, H=0.8671497585, I=0.9267399267, J=0.3882783883
[70] B="Baseline" | C="13B" | D="Don't know"
    A,E:J  entered values: A=13, E=37, F=10, G=27, H=0.104519774, I=0.04166666667, J=0.1125
```
