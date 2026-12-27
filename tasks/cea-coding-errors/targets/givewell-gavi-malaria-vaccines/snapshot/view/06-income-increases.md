# Income increases

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    I:AK  =Inputs!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3]
    I:AK  =Inputs!I3   <- as written in I3
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[4] A="Supplemental calculations for long-term income increases" | H="Overall"
[5] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:AK  =CEA!I5   <- as written in I5  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[6] A="Malaria incidence among the vaccine-eligible population"
[8] C="Malaria incidence among people under age 15"
[9]
    E:AK  =Inputs!E107   <- as written in E9
        values: E=Malaria incidence among people under 5 y…, F=per 100k, G=input, H=-, I=54249.66641, J=97534.70117, K=71846.82537, L=65951.68891, M=68994.39054, N=87411.93667, O=44598.52247, P=81455.54156, Q=83147.27727, R=6417.00267, S=15983.72862, T=41167.99695, U=66075.75, V=20711.98497, W=13477.20222, X=93568.65644, Y=59093.09357, Z=54482.23132, AA=80222.01447, AB=52739.86283, AC=79093.60172, AD=47811.30196, AE=6312.604, AF=82183.91, AG=65089.28344, AH=15544.52387, AI=60491.7432, AJ=62958.34, AK=43308.24383
[10] E="% of population in high- to moderate- burden areas (HMBAs)" | F="%" | G="input"
    I:AK  =Inputs!I102   <- as written in I10  fmt 0.0%
        values: I=1, J=1, K=1, L=0.9304902086, M=1, N=1, O=0.8932677673, P=1, Q=1, R=0, S=0, T=1, U=1, V=0, W=0.03882696346, X=0.6589346436, Y=1, Z=0.868015492, AA=1, AB=0.9719900125, AC=1, AD=0.6027519871, AE=0, AF=1, AG=1, AH=0, AI=1, AJ=1, AK=0.8930337188
[11] E="Incidence "floor" for countries with <50% of population in HMBAs, under 5 years" [note] | F="per 100k" | G="calc"
    H  =MINIFS(I9:AK9, I10:AK10, ">.5")   <- as written in H11  fmt #,##0.00
        values: H=41167.99695
[12] E="Malaria incidence among people under 5 years old, adjusted for differences in within-country incidence" | F="per 100k" | G="calc"
    I:AK  =IF(I10>0.5, I9, MAX(I9, $H11))   <- as written in I12  fmt #,##0
        values: I=54249.66641, J=97534.70117, K=71846.82537, L=65951.68891, M=68994.39054, N=87411.93667, O=44598.52247, P=81455.54156, Q=83147.27727, R=41167.99695, S=41167.99695, T=41167.99695, U=66075.75, V=41167.99695, W=41167.99695, X=93568.65644, Y=59093.09357, Z=54482.23132, AA=80222.01447, AB=52739.86283, AC=79093.60172, AD=47811.30196, AE=41167.99695, AF=82183.91, AG=65089.28344, AH=41167.99695, AI=60491.7432, AJ=62958.34, AK=43308.24383
[13] E="Adjustment for within-country targeting to date" [note] | F="%" | G="input"
    I:AK  =Inputs!I108   <- as written in I13  fmt 0%
        values: I=0, J=0, K=-0.05, L=-0.1, M=0, N=-0.05, O=-0.1, P=0, Q=-0.05, R=-0.05, S=-0.05, T=0, U=0, V=-0.1, W=0, X=-0.05, Y=-0.1, Z=-0.1, AA=-0.05, AB=-0.1, AC=0, AD=-0.001522751926, AE=0, AF=-0.05, AG=-0.05, AH=0, AI=-0.05, AJ=-0.05, AK=0
[14] E="Adjustment for other GiveWell grants" [note] | F="%" | G="input"
    I:AK  =Inputs!I109   <- as written in I14  fmt 0%
        values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.1, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05, AK=-0.05
[15] E="Malaria incidence among people under 5 years (adjusted for other programs / subnational targeting)"
    I:AK  =I12*(1+I13)*(1+I14)   <- as written in I15  fmt #,##0
        values: I=51537.18309, J=92657.96612, K=64841.75989, L=56388.69402, M=65544.67101, N=78889.27285, O=38131.73671, P=77382.76448, Q=71090.92206, R=37154.11725, S=37154.11725, T=39109.59711, U=62771.9625, V=35198.6374, W=39109.59711, X=84445.71244, Y=50524.59501, Z=46582.30777, AA=72400.36806, AB=45092.58272, AC=75138.92163, AD=45351.57234, AE=39109.59711, AF=74170.97878, AG=58743.07831, AH=39109.59711, AI=54593.79824, AJ=56819.90185, AK=41142.83164
[16] E="Malaria incidence among people under 5 (percentage)" | F="%" | G="calc" | H="-"
    I:AK  =(I15/100000)   <- as written in I16  fmt 0%
        values: I=0.5153718309, J=0.9265796612, K=0.6484175989, L=0.5638869402, M=0.6554467101, N=0.7888927285, O=0.3813173671, P=0.7738276448, Q=0.7109092206, R=0.3715411725, S=0.3715411725, T=0.3910959711, U=0.627719625, V=0.351986374, W=0.3910959711, X=0.8444571244, Y=0.5052459501, Z=0.4658230777, AA=0.7240036806, AB=0.4509258272, AC=0.7513892163, AD=0.4535157234, AE=0.3910959711, AF=0.7417097878, AG=0.5874307831, AH=0.3910959711, AI=0.5459379824, AJ=0.5681990185, AK=0.4114283164
[18] A="Long-term income increases"
[20] C="Malaria incidence reduction"
[21] E="Average five-year effect of vaccination on malaria incidence" [note] | G="supp"
    F,H  ='Vaccine efficacy'!F94   <- as written in F21  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AK  ='Vaccine efficacy'!I101   <- as written in I21  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1060532571, J=0.122468854, K=0.1406586994, L=0.1492053132, M=0.1340537279, N=0.1274961266, O=0.1108438876, P=0.1190220466, Q=0.1182623764, R=0.1142105643, S=0.1415509261, T=0.1466816459, U=0.1114928253, V=0.13511166, W=0.1420117824, X=0.1201050605, Y=0.133434898, Z=0.1350841618, AA=0.1123181235, AB=0.1269405685, AC=0.1250490858, AD=0.1290098484, AE=0.1400595511, AF=0.1394004001, AG=0.08368335271, AH=0.1216578191, AI=0.1404041938, AJ=0.1367925874, AK=0.1380632765
[22] E="Expected reduction in malaria incidence among people under 5" | F="ppt" | G="calc" | H="-"
    I:AK  =I16*I21   <- as written in I22  fmt 0%
        values: I=0.0546568613, J=0.1134771492, K=0.09120557613, L=0.08413492753, M=0.0878650749, N=0.1005807672, O=0.04226669936, P=0.09210255, Q=0.08407381381, R=0.04243392697, S=0.05259199706, T=0.05736660076, U=0.06998623449, V=0.04755746328, W=0.05554023595, X=0.101423574, Y=0.06741744182, Z=0.06292531999, AA=0.08131873483, AB=0.05724078084, AC=0.09396053459, AD=0.05850799471, AE=0.05477672613, AF=0.1033946412, AG=0.04915817741, AH=0.04757988288, AI=0.07665198227, AJ=0.07772541388, AK=0.0568031414
[23] G="supp" | H="-"
    E:F,I:AK  ='Children vaccinated'!E66   <- as written in E23
        values: E=Total additional children vaccinated if …, F=#, I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AD=963759.9968, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
[24] E="Malaria cases averted among people under age 5, in the five year period following vaccination" [note] | F="#" | G="calc" | H="-"
    I:AC,AE:AK  =I22*I23*5   <- as written in I24  fmt #,##0
        values: I=796391.7167, J=311306.9716, K=243850.3571, L=132990.3139, M=282042.1903, N=60886.3283, O=95972.01787, P=732196.2004, Q=1180017.061, R=44765.86669, S=11538.67945, T=558033.5391, U=159066.298, V=5775.952696, W=220235.6937, X=33048.19517, Y=126909.839, Z=175254.5038, AA=431229.8524, AB=161557.5161, AC=1796615.947, AE=3951.448258, AF=206418.4725, AG=86500.69184, AH=290470.2874, AI=72244.73574, AJ=419582.9854, AK=517822.5175
    AD  entered values: AD=304512.1892  fmt #,##0
[25] E="Malaria cases averted among people age 5 to 14, in the five year period following vaccination" [note] | F="#" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt #,##0
[27] C="Long-term income increases for people under age 15"
[28] E="Increase in annual income per malaria case averted among people under age 15" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H147   <- as written in H28  fmt 0.0%
        values: H=0.0058088
[29] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AK="-"
    H  =(ln(1+H28)-ln(1))   <- as written in H29  fmt 0.000
        values: H=0.005791993972
[30] E="Average number of years between getting vaccinated and the beginning of long-term benefits" | F="#" | G="input" | I:AK="-"
    H  =Inputs!H148   <- as written in H30  fmt 0.0
        values: H=15
[31] E="Discount rate for future benefits" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H149   <- as written in H31  fmt 0.0%
        values: H=0.04
[32] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AK="-"
    H  =H29/(1+H31)^H30   <- as written in H32  fmt 0.000
        values: H=0.003216088652
[33] E="Expected number of years long-term benefits of vaccination will last" | F="#" | G="input" | I:AK="-"
    H  =Inputs!H150   <- as written in H33  fmt 0
        values: H=40
[34] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AK="-"
    H  =pv(H31,H33,-H32,0,1)   <- as written in H34  fmt #,##0.00
        values: H=0.06620152811
[35] E="Multiplier for resource sharing within households" | F="#" | G="input" | I:AK="-"
    H  =Inputs!H151   <- as written in H35  fmt 0
        values: H=2
[36] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AK="-"
    H  =H34*H35   <- as written in H36  fmt 0.00
        values: H=0.1324030562
[37] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:AK  =$H$36*I24   <- as written in I37  fmt #,##0
        values: I=105444.6972, J=41217.99447, K=32286.53254, L=17608.32401, M=37343.24797, N=8061.535949, O=12706.98848, P=96945.01468, Q=156237.8653, R=5927.137564, S=1527.756424, T=73885.34604, U=21060.86399, V=764.7537895, W=29159.87893, X=4375.682043, Y=16803.25054, Z=23204.23192, AA=57096.15039, AB=21390.70888, AC=237877.4422, AD=40318.3445, AE=523.1838258, AF=27330.43662, AG=11452.95596, AH=38459.15378, AI=9565.423807, AJ=55554.0696, AK=68561.2839
[38] E="Present value of increase in units of annual ln(income) among people age 5 to 14" [note] | F="ln($)" | G="calc" | H="-"
    I:AK  =$H$36*I25   <- as written in I38  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
[39] E="Total present value of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AK  =sum(I37:I38)   <- as written in I39  fmt #,##0
        values: I=105444.6972, J=41217.99447, K=32286.53254, L=17608.32401, M=37343.24797, N=8061.535949, O=12706.98848, P=96945.01468, Q=156237.8653, R=5927.137564, S=1527.756424, T=73885.34604, U=21060.86399, V=764.7537895, W=29159.87893, X=4375.682043, Y=16803.25054, Z=23204.23192, AA=57096.15039, AB=21390.70888, AC=237877.4422, AD=40318.3445, AE=523.1838258, AF=27330.43662, AG=11452.95596, AH=38459.15378, AI=9565.423807, AJ=55554.0696, AK=68561.2839
[40]
    E:AK  =Inputs!E157   <- as written in E40
        values: E=Value assigned to increasing ln(consumpt…, F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[41] E="Units of value for long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AC,AE:AK  =I39*$H40   <- as written in I41  fmt #,##0
        values: I=152124.5418, J=59464.99621, K=46579.62039, L=25403.44173, M=53874.91866, N=11630.33794, O=18332.30926, P=139862.0919, Q=225403.5935, R=8551.05197, S=2204.086617, T=106594.0223, U=30384.40404, V=1103.3065, W=42068.81273, X=6312.774784, Y=24241.96623, Z=33476.63032, AA=82372.33302, AB=30860.26963, AC=343184.6062, AE=754.794711, AF=39429.48537, AG=16523.12277, AH=55484.83044, AI=13799.98949, AJ=80147.58071, AK=98913.02428
    AD  entered values: AD=58167.07568  fmt #,##0
```
