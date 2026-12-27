# Children vaccinated

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    I:AK  =Inputs!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3]
    I:AK  =Inputs!I3   <- as written in I3
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[4] A="Supplemental calculations for number of children reached by program" | H="Overall"
[5] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:AK  =CEA!I5   <- as written in I5  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[6] A="Doses per child"
[8] C="Vaccination coverage rates"
[9] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E9   <- as written in E9
        values: E=Coverage of the 1st dose of the pentaval…, I=0.664582, J=0.8074, K=0.9423, L=0.8522, M=0.8369, N=0.5102, O=0.84537, P=0.8176, Q=0.76685178, R=0.76495, S=-, T=0.9725, U=0.7884, V=-, W=0.9016, X=0.9121, Y=0.9673, Z=0.9105, AA=0.9581, AB=0.9409741706, AC=0.66574, AD=0.8846099089, AE=0.933331, AF=0.9592, AG=0.768, AH=0.753, AI=0.9647, AJ=0.9569, AK=0.9752
[10] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E10   <- as written in E10
        values: E=Coverage of the 2nd dose of the pentaval…, I=0.57018, J=0.7333, K=0.91425, L=0.8515, M=0.7932, N=0.47215, O=0.7339995899, P=0.7329, Q=0.6857729495, R=0.689575, S=-, T=0.9634, U=0.6863, V=-, W=0.8789, X=0.821, Y=0.927025, Z=0.86615, AA=0.83675, AB=0.8877190129, AC=0.62149, AD=0.8232093365, AE=0.9080395, AF=0.92655, AG=0.596, AH=0.6818, AI=0.93515, AJ=0.91585, AK=0.949875
[11] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E11   <- as written in E11
        values: E=Coverage of the 3rd dose of the pentaval…, I=0.467198, J=0.6592, K=0.8862, L=0.8508, M=0.7495, N=0.4341, O=0.6226291798, P=0.6482, Q=0.6039474802, R=0.5802, S=-, T=0.9543, U=0.5842, V=-, W=0.8562, X=0.7299, Y=0.86175, Z=0.8218, AA=0.7154, AB=0.7962192825, AC=0.5548, AD=0.7618087641, AE=0.873838, AF=0.8939, AG=0.42, AH=0.6106, AI=0.9056, AJ=0.8748, AK=0.89955
[12] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E12   <- as written in E12
        values: E=Coverage of the 1st dose of the measles …, I=0.617476, J=0.5033, K=0.8709, L=0.8656, M=0.6646, N=0.3966, O=0.645, P=0.6255, Q=0.559591846, R=0.61775, S=-, T=0.9489, U=0.6893, V=-, W=0.8049, X=0.7906, Y=0.8971, Z=0.6849, AA=0.7074, AB=0.7461537492, AC=0.55604, AD=0.8155855657, AE=0.83906, AF=0.8923, AG=0.595, AH=0.6611, AI=0.7883, AJ=0.8675, AK=0.88875
[13] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E13   <- as written in E13
        values: E=Coverage of the 2nd dose of the measles …, I=0.409596, J=0, K=0.7221, L=0.8049, M=0.5676, N=0, O=0.5459, P=0.4725, Q=0.2555111291, R=0.50125, S=-, T=0.9256, U=0.5463, V=-, W=0.7078, X=0.4985, Y=0.7189, Z=0.5564, AA=0.6409, AB=0.6114009825, AC=0.31388, AD=0.6506202546, AE=0.710402, AF=0.7797, AG=0.196, AH=0.5404, AI=0.5562, AJ=0.6061, AK=0.7197
[15] D="IHME estimates"
[16] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E16   <- as written in E16
        values: E=Coverage of the 1st dose of the pentaval…, I=0.688, J=0.802, K=0.939, L=0.836, M=0.827, N=0.476, O=0.847, P=0.808, Q=0.775, R=0.817, S=0.878, T=0.965, U=0.792, V=0.953, W=0.898, X=0.913, Y=0.978, Z=0.915, AA=0.983, AB=0.93, AC=0.673, AD=0.878631328, AE=0.949, AF=0.976, AG=0.539, AH=0.72, AI=0.971, AJ=0.947, AK=0.972
[17] E="Coverage of the 2nd dose of the pentavalent vaccine, based on most recent IHME estimates" [note] | F="%" | G="calc" | H="-"
    I:AK  =MEDIAN(I16,I18)   <- as written in I17  fmt 0%
        values: I=0.585, J=0.724, K=0.9075, L=0.835, M=0.771, N=0.4495, O=0.761, P=0.717, Q=0.6805, R=0.7795, S=0.849, T=0.952, U=0.674, V=0.9005, W=0.872, X=0.8, Y=0.9215, Z=0.8645, AA=0.8525, AB=0.88, AC=0.6205, AD=0.8045248016, AE=0.9205, AF=0.9315, AG=0.5365, AH=0.644, AI=0.9395, AJ=0.8905, AK=0.9475
[18] E="Coverage of the 3rd dose of the pentavalent vaccine, based on most recent IHME estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I17   <- as written in I18  fmt 0%
        values: I=0.482, J=0.646, K=0.876, L=0.834, M=0.715, N=0.423, O=0.675, P=0.626, Q=0.586, R=0.742, S=0.82, T=0.939, U=0.556, V=0.848, W=0.846, X=0.687, Y=0.865, Z=0.814, AA=0.722, AB=0.83, AC=0.568, AD=0.7304182752, AE=0.892, AF=0.887, AG=0.534, AH=0.568, AI=0.908, AJ=0.834, AK=0.923
[19] E="Coverage of the 1st dose of the measles vaccine, based on most recent IHME estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I18   <- as written in I19  fmt 0%
        values: I=0.664, J=0.509, K=0.867, L=0.868, M=0.628, N=0.378, O=0.67, P=0.645, Q=0.632, R=0.705, S=0.79, T=0.957, U=0.719, V=0.788, W=0.807, X=0.778, Y=0.926, Z=0.687, AA=0.732, AB=0.656, AC=0.56, AD=0.8073677006, AE=0.86, AF=0.889, AG=0.458, AH=0.653, AI=0.779, AJ=0.845, AK=0.885
[20] E="Coverage of the 2nd dose of the measles vaccine, based on most recent IHME estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I19   <- as written in I20  fmt 0%
        values: I=0.444, J=0.165, K=0.753, L=0.807, M=0.528, N=0, O=0.557, P=0.465, Q=0.558, R=0.645, S=0.789, T=0.928, U=0.579, V=0.561, W=0.664, X=0.455, Y=0.714, Z=0.572, AA=0.727, AB=0.635, AC=0.335, AD=0.6421725725, AE=0.728, AF=0.801, AG=0.053, AH=0.532, AI=0.546, AJ=0.583, AK=0.712
[22] D="WUENIC estimates"
    AK  =Inputs!AK21   <- as written in AK22  fmt 0%
        values: AK=
[23] E="Coverage of the 1st dose of the pentavalent vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I22   <- as written in I23  fmt 0%
        values: I=0.67, J=0.82, K=0.95, L=0.89, M=0.86, N=0.59, O=0.86, P=0.84, Q=0.82, R=0.84, S=0.84, T=0.99, U=0.78, V=0.9, W=0.91, X=0.91, Y=0.94, Z=0.9, AA=0.9, AB=0.95, AC=0.7, AD=0.8985599312, AE=0.94, AF=0.92, AG=0.76, AH=0.83, AI=0.95, AJ=0.98, AK=0.96
[24] E="Coverage of the 2nd dose of the pentavalent vaccine, based on most recent WHO/UNICEF estimates" [note] | F="%" | G="calc" | H="-"
    I:AK  =MEDIAN(I23,I25)   <- as written in I24  fmt 0%
        values: I=0.595, J=0.755, K=0.93, L=0.89, M=0.845, N=0.525, O=0.785, P=0.77, Q=0.735, R=0.825, S=0.83, T=0.99, U=0.715, V=0.87, W=0.895, X=0.87, Y=0.92, Z=0.87, AA=0.8, AB=0.91, AC=0.66, AD=0.8668065846, AE=0.925, AF=0.915, AG=0.745, AH=0.77, AI=0.925, AJ=0.975, AK=0.935
[25] E="Coverage of the 3rd dose of the pentavalent vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I23   <- as written in I25  fmt 0%
        values: I=0.52, J=0.69, K=0.91, L=0.89, M=0.83, N=0.46, O=0.71, P=0.7, Q=0.65, R=0.81, S=0.82, T=0.99, U=0.65, V=0.84, W=0.88, X=0.83, Y=0.9, Z=0.84, AA=0.7, AB=0.87, AC=0.62, AD=0.8350532381, AE=0.91, AF=0.91, AG=0.73, AH=0.71, AI=0.9, AJ=0.97, AK=0.91
[26] E="Coverage of the 1st dose of the measles vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I24   <- as written in I26  fmt 0%
        values: I=0.71, J=0.49, K=0.88, L=0.86, M=0.75, N=0.44, O=0.68, P=0.58, Q=0.55, R=0.77, S=0.78, T=0.93, U=0.62, V=0.69, W=0.8, X=0.82, Y=0.88, Z=0.68, AA=0.65, AB=0.82, AC=0.56, AD=0.8347605842, AE=0.92, AF=0.9, AG=0.72, AH=0.68, AI=0.81, AJ=0.92, AK=0.92
[27] E="Coverage of the 2nd dose of the measles vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I25   <- as written in I27  fmt 0%
        values: I=0.46, J=0.23, K=0.65, L=0.8, M=0.66, N=-, O=0.52, P=0.49, Q=0.51, R=0.72, S=0.78, T=0.92, U=0.47, V=0.36, W=0.81, X=0.6, Y=0.68, Z=0.52, AA=0.44, AB=0.8, AC=0.35, AD=0.6703315127, AE=0.78, AF=0.73, AG=0.07, AH=0.56, AI=0.58, AJ=0.66, AK=0.79
[28]
    AK  =Inputs!AK15   <- as written in AK28  fmt 0%
        values: AK=
[29] C="Weight to put on different sources of coverage estimates for estimating dropout rates"
    AK  =Inputs!AK27   <- as written in AK29  fmt 0%
        values: AK=
[30]
    E,I:AK  =Inputs!E28   <- as written in E30
        values: E=GiveWell's estimates, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=0, T=1, U=1, V=0, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1
    F:H  EMPTY (no value, no formula)
[31]
    E,I:AK  =Inputs!E29   <- as written in E31
        values: E=IHME, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0.7, T=0, U=0, V=0.7, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    F:H  EMPTY (no value, no formula)
[32]
    E,I:AK  =Inputs!E30   <- as written in E32
        values: E=WUENIC, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0.3, T=0, U=0, V=0.3, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    F:H  EMPTY (no value, no formula)
[34] C="Best guess of vaccination coverage"
[35] E="Coverage of the 3rd dose of the pentavalent vaccine" | F="%" | G="input" | H="-"
    I:AK  =IF(I$9="-",I18*I$31+I25*I$32,I11*I$30+I18*I$31+I25*I$32)   <- as written in I35  fmt 0%
        values: I=0.467198, J=0.6592, K=0.8862, L=0.8508, M=0.7495, N=0.4341, O=0.6226291798, P=0.6482, Q=0.6039474802, R=0.5802, S=0.82, T=0.9543, U=0.5842, V=0.8456, W=0.8562, X=0.7299, Y=0.86175, Z=0.8218, AA=0.7154, AB=0.7962192825, AC=0.5548, AD=0.7618087641, AE=0.873838, AF=0.8939, AG=0.42, AH=0.6106, AI=0.9056, AJ=0.8748, AK=0.89955
[36] E="Coverage of the 1st dose of the measles vaccine" | F="%" | G="input" | H="-"
    I:AK  =IF(I$9="-",I19*I$31+I26*I$32,I12*I$30+I19*I$31+I26*I$32)   <- as written in I36  fmt 0%
        values: I=0.617476, J=0.5033, K=0.8709, L=0.8656, M=0.6646, N=0.3966, O=0.645, P=0.6255, Q=0.559591846, R=0.61775, S=0.787, T=0.9489, U=0.6893, V=0.7586, W=0.8049, X=0.7906, Y=0.8971, Z=0.6849, AA=0.7074, AB=0.7461537492, AC=0.55604, AD=0.8155855657, AE=0.83906, AF=0.8923, AG=0.595, AH=0.6611, AI=0.7883, AJ=0.8675, AK=0.88875
[38] C="Dropout rates, based on most recent coverage estimates"
[39] E="Dropout rate from the 1st dose to the 2nd dose of the pentavalent vaccine" | F="%" | G="calc" | H="-"
    I:AK  =IF(I$9="-",I$31*(1-I17/I16)+I$32*(1-I24/I23),I$30*(1-I10/I9)+I$31*(1-I17/I16)+I$32*(1-I24/I23))   <- as written in I39  fmt 0%
        values: I=0.1420471815, J=0.09177607134, K=0.02976758994, L=0.0008214034264, M=0.05221651332, N=0.07457859663, O=0.1317416162, P=0.1035958904, Q=0.1057294677, R=0.09853585202, S=0.0266921575, T=0.009357326478, U=0.1295027905, V=0.04856243442, W=0.02517746229, X=0.09987939919, Y=0.04163651401, Z=0.04870950027, AA=0.1266569252, AB=0.05659576997, AC=0.06646738967, AD=0.06940977238, AE=0.02709810346, AF=0.03403878232, AG=0.2239583333, AH=0.09455511288, AI=0.03063128434, AJ=0.04289894451, AK=0.02596903199
[40] E="Dropout rate from the 2nd dose to the 3rd dose of the pentavalent vaccine" | F="%" | G="calc" | H="-"
    I:AK  =IF(I$9="-",I$31*(1-I18/I17)+I$32*(1-I25/I24),I$30*(1-I11/I10)+I$31*(1-I18/I17)+I$32*(1-I25/I24))   <- as written in I40  fmt 0%
        values: I=0.1806131397, J=0.1010500477, K=0.03068088597, L=0.0008220786847, M=0.05509329299, N=0.08058879593, O=0.1517308887, P=0.1155682904, Q=0.1193186015, R=0.1586121887, S=0.02752494075, T=0.009445713099, U=0.14876876, V=0.05115548833, W=0.02582773922, X=0.1109622412, Y=0.07041341927, Z=0.05120360215, AA=0.1450253959, AB=0.1030728519, AC=0.1073066341, AD=0.07458682707, AE=0.0376652117, AF=0.03523824942, AG=0.2953020134, AH=0.1044294515, AI=0.03159920868, AJ=0.04482175029, AK=0.05298065535
[42] C="Malaria vaccine coverage"
[43] E="Best guess of coverage of the 1st dose of the malaria vaccine, relative to Penta3/Measles1" | F="%" | G="input"
    H:AK  =Inputs!H33   <- as written in H43  fmt 0%
        values: H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AD=0.9, AE=0.9, AF=0.9, AG=0.9, AH=0.9, AI=0.9, AJ=0.9, AK=0.9
[45] C="Adjustments to dropout rates for malaria vaccines"
[46] E="Adjustment for dropout between the 1st and 2nd dose" | F="%" | G="input"
    H:AK  =Inputs!H36   <- as written in H46  fmt 0%
        values: H=-0.2, I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.2, R=-0.2, S=-0.2, T=-0.2, U=-0.2, V=-0.2, W=-0.2, X=-0.2, Y=-0.2, Z=-0.2, AA=-0.2, AB=-0.2, AC=-0.2, AD=-0.2, AE=-0.2, AF=-0.2, AG=-0.2, AH=-0.2, AI=-0.2, AJ=-0.2, AK=-0.2
[47] E="Adjustment for dropout between the 2nd and 3rd dose" | F="%" | G="input"
    H:AK  =Inputs!H37   <- as written in H47  fmt 0%
        values: H=-0.2, I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.2, R=-0.2, S=-0.2, T=-0.2, U=-0.2, V=-0.2, W=-0.2, X=-0.2, Y=-0.2, Z=-0.2, AA=-0.2, AB=-0.2, AC=-0.2, AD=-0.2, AE=-0.2, AF=-0.2, AG=-0.2, AH=-0.2, AI=-0.2, AJ=-0.2, AK=-0.2
[48] E="Adjustment for dropout between the 3rd and 4th dose" | F="%" | G="input"
    H:AK  =Inputs!H38   <- as written in H48  fmt 0%
        values: H=-0.4, I=-0.4, J=-0.4, K=-0.4, L=-0.4, M=-0.4, N=-0.4, O=-0.4, P=-0.4, Q=-0.4, R=-0.4, S=-0.4, T=-0.4, U=-0.4, V=-0.4, W=-0.4, X=-0.4, Y=-0.4, Z=-0.4, AA=-0.4, AB=-0.4, AC=-0.4, AD=-0.4, AE=-0.4, AF=-0.4, AG=-0.4, AH=-0.4, AI=-0.4, AJ=-0.4, AK=-0.4
[50] C="Estimated malaria vaccine doses received per child"
[51] E="Among target population, percentage who would receive at least one dose" | F="%" | G="calc" | H="-"
    I:AK  =I43*AVERAGE(I35,I36)   <- as written in I51  fmt 0%
        values: I=0.4881033, J=0.523125, K=0.790695, L=0.77238, M=0.636345, N=0.373815, O=0.5704331309, P=0.573165, Q=0.5235926968, R=0.5390775, S=0.72315, T=0.85644, U=0.573075, V=0.72189, W=0.747495, X=0.684225, Y=0.7914825, Z=0.678015, AA=0.64026, AB=0.6940678643, AC=0.499878, AD=0.7098274484, AE=0.7708041, AF=0.80379, AG=0.45675, AH=0.572265, AI=0.762255, AJ=0.784035, AK=0.804735
[52] E="Among children vaccinated, percentage who would receive two doses (relative to those who receive one)" | F="%" | G="calc" | H="-"
    I:AK  =(1-I39)*(1+I46)   <- as written in I52  fmt 0%
        values: I=0.6863622548, J=0.7265791429, K=0.776185928, L=0.7993428773, M=0.7582267893, N=0.7403371227, O=0.694606707, P=0.7171232877, Q=0.7154164259, R=0.7211713184, S=0.778646274, T=0.7925141388, U=0.6963977676, V=0.7611500525, W=0.7798580302, X=0.7200964806, Y=0.7666907888, Z=0.7610323998, AA=0.6986744599, AB=0.754723384, AC=0.7468260883, AD=0.7444721821, AE=0.7783215172, AF=0.7727689741, AG=0.6208333333, AH=0.7243559097, AI=0.7754949725, AJ=0.7656808444, AK=0.7792247744
[53] E="Share of population who receive two or more malaria vaccine doses" | F="%" | G="calc" | H="-"
    I:AK  =I51*I52   <- as written in I53  fmt 0%
        values: I=0.3350156815, J=0.3800917141, K=0.6137263324, L=0.6173964515, M=0.4824938263, N=0.2767491215, O=0.3962266786, P=0.4110299692, Q=0.3745868157, R=0.3887672314, S=0.563078053, T=0.678740809, U=0.3990881507, V=0.5494666114, W=0.5829399783, X=0.4927080145, Y=0.6068223422, Z=0.5159913825, AA=0.4473333097, AB=0.5238292473, AC=0.3733219313, AD=0.5284467894, AE=0.5999334166, AF=0.6211439737, AG=0.283565625, AH=0.4145235347, AI=0.5911249203, AJ=0.6003205808, AK=0.6270694488
[54] E="2+ dose coverage more than 60%?" | F="#" | G="binary" | H="-"
    I:AK  =IF(I53>60%,1,0)   <- as written in I54
        values: I=0, J=0, K=1, L=1, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=1, U=0, V=0, W=0, X=0, Y=1, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=1, AG=0, AH=0, AI=0, AJ=1, AK=1
[55] E="Among children vaccinated, percentage who would receive three doses (relative to those who receive two)" | F="%" | G="calc" | H="-"
    I:AK  =(1-I40)*(1+I47)   <- as written in I55  fmt 0%
        values: I=0.6555094882, J=0.7191599618, K=0.7754552912, L=0.7993423371, M=0.7559253656, N=0.7355289633, O=0.678615289, P=0.7075453677, Q=0.7045451188, R=0.6731102491, S=0.7779800474, T=0.7924434295, U=0.680984992, V=0.7590756093, W=0.7793378086, X=0.7112302071, Y=0.7436692646, Z=0.7590371183, AA=0.6839796833, AB=0.7175417185, AC=0.7141546928, AD=0.7403305383, AE=0.7698678306, AF=0.7718094005, AG=0.5637583893, AH=0.7164564388, AI=0.7747206331, AJ=0.7641425998, AK=0.7576154757
[56] E="Among children vaccinated, percentage who would receive four doses (relative to those who receive three)" | F="%" | G="calc" | H="-"
    I:AK  =((I55)*(1+I48))   <- as written in I56  fmt 0%
        values: I=0.3933056929, J=0.4314959771, K=0.4652731747, L=0.4796054022, M=0.4535552194, N=0.441317378, O=0.4071691734, P=0.4245272206, Q=0.4227270713, R=0.4038661494, S=0.4667880284, T=0.4754660577, U=0.4085909952, V=0.4554453656, W=0.4676026852, X=0.4267381242, Y=0.4462015587, Z=0.455422271, AA=0.41038781, AB=0.4305250311, AC=0.4284928157, AD=0.444198323, AE=0.4619206984, AF=0.4630856403, AG=0.3382550336, AH=0.4298738633, AI=0.4648323798, AJ=0.4584855599, AK=0.4545692854
[57] E="Total number of doses a vaccinated child will receive, on average" | F="#" | G="calc" | H="-"
    I:AK  =1+100%*I52+100%*I52*I55+100%*I52*I55*I56   <- as written in I57  fmt #,##0.0
        values: I=2.313234131, J=2.47457391, K=2.658130167, L=2.744734683, M=2.59135066, N=2.525191218, O=2.357905069, P=2.439924497, Q=2.432532261, R=2.402646983, S=2.667184314, T=2.719140201, U=2.36440293, V=2.602063362, W=2.671827094, X=2.450806644, Y=2.591263397, Z=2.601759752, AA=2.372669368, AB=2.529417797, AC=2.508711811, AD=2.540450018, AE=2.654311268, AF=2.645397667, AG=2.089222595, AH=2.46641677, AI=2.655554483, AJ=2.619025214, AK=2.637933749
[60] A="Additional children vaccinated as a result of the grant"
[62] C="GiveWell costs"
[63] F="$" | G="input"
    E,I:AK  =Inputs!E61   <- as written in E63
        values: E=Grant budget including indirect costs an…, I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AD=11997430.54, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    H  EMPTY (no value, no formula)
[64] E="Estimated number of doses (Gavi)" | F="#" | G="input"
    I:AK  =Inputs!I44   <- as written in I64  fmt #,##0
        values: I=7490126, J=1508580, K=1579304, L=964121, M=1848466, N=339693, O=1189762, P=4310421, Q=7587062, R=563263, S=130040, T=5877874, U=1194193, V=70228, W=2354376, X=177462, Y=1083982, Z=1610269, AA=2796037, AB=1586462, AC=10659774.85, AD=2716759, AE=42550, AF=1173624, AG=816951, AH=3346049, AI=556193, AJ=3141825, AK=5343920
[65] E="Estimated wastage rate" | F="%" | G="input"
    I:AK  =Inputs!I45   <- as written in I65  fmt 0%
        values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1
[66] E="Total additional children vaccinated if we make the grant (at least one dose)" | F="#" | G="calc" | H="-"
    I:AC,AE:AK  =(I64*(1-I65))/I57   <- as written in I66  fmt #,##0
        values: I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
    AD  entered values: AD=963759.9968  fmt #,##0
[67] E="Cost per child vaccinated" | F="$" | G="calc" | H="-"
    I:AK  =I63/I66   <- as written in I67  fmt "$"#,##0.00
        values: I=8.453057617, J=11.25257407, K=13.02029173, L=13.91529672, M=11.7756223, N=12.44042318, O=11.60644606, P=2.325112664, Q=11.97377746, R=11.6557665, S=13.56364106, T=3.630109032, U=11.18693267, V=13.1464766, W=3.114129434, X=12.42523414, Y=13.17688758, Z=12.6199505, AA=11.688613, AB=12.82314607, AC=3.191111267, AD=12.44856664, AE=12.61848848, AF=13.41209695, AG=10.29269433, AH=12.14042818, AI=12.51381709, AJ=12.82908697, AK=11.44102916
[69] A="Additional doses administered as a result of the grant (illustrative)"
[71] C="Malaria vaccine dropout rates"
[72] E="Among children vaccinated, percentage who would receive one dose" | F="%" | G="feed" | H="-"
    I:AK  entered values: I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1  fmt 0%
[73] E="Among children vaccinated, percentage who would receive two doses (relative to those who receive one)" | F="%" | G="feed" | H="-"
    I:AK  =I52   <- as written in I73  fmt 0%
        values: I=0.6863622548, J=0.7265791429, K=0.776185928, L=0.7993428773, M=0.7582267893, N=0.7403371227, O=0.694606707, P=0.7171232877, Q=0.7154164259, R=0.7211713184, S=0.778646274, T=0.7925141388, U=0.6963977676, V=0.7611500525, W=0.7798580302, X=0.7200964806, Y=0.7666907888, Z=0.7610323998, AA=0.6986744599, AB=0.754723384, AC=0.7468260883, AD=0.7444721821, AE=0.7783215172, AF=0.7727689741, AG=0.6208333333, AH=0.7243559097, AI=0.7754949725, AJ=0.7656808444, AK=0.7792247744
[74] E="Among children vaccinated, percentage who would receive three doses (relative to those who receive two)" | F="%" | G="feed" | H="-"
    I:AK  =I55   <- as written in I74  fmt 0%
        values: I=0.6555094882, J=0.7191599618, K=0.7754552912, L=0.7993423371, M=0.7559253656, N=0.7355289633, O=0.678615289, P=0.7075453677, Q=0.7045451188, R=0.6731102491, S=0.7779800474, T=0.7924434295, U=0.680984992, V=0.7590756093, W=0.7793378086, X=0.7112302071, Y=0.7436692646, Z=0.7590371183, AA=0.6839796833, AB=0.7175417185, AC=0.7141546928, AD=0.7403305383, AE=0.7698678306, AF=0.7718094005, AG=0.5637583893, AH=0.7164564388, AI=0.7747206331, AJ=0.7641425998, AK=0.7576154757
[75] E="Among children vaccinated, percentage who would receive four doses (relative to those who receive three)" | F="%" | G="feed" | H="-"
    I:AK  =I56   <- as written in I75  fmt 0%
        values: I=0.3933056929, J=0.4314959771, K=0.4652731747, L=0.4796054022, M=0.4535552194, N=0.441317378, O=0.4071691734, P=0.4245272206, Q=0.4227270713, R=0.4038661494, S=0.4667880284, T=0.4754660577, U=0.4085909952, V=0.4554453656, W=0.4676026852, X=0.4267381242, Y=0.4462015587, Z=0.455422271, AA=0.41038781, AB=0.4305250311, AC=0.4284928157, AD=0.444198323, AE=0.4619206984, AF=0.4630856403, AG=0.3382550336, AH=0.4298738633, AI=0.4648323798, AJ=0.4584855599, AK=0.4545692854
[77] C="Number of doses administered"
[78] E="% of vaccinated children who receive at least 1 dose" | F="%" | G="calc" | H="-"
    I:AK  =I72   <- as written in I78  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1
[79] E="% of vaccinated children who receive at least 2 doses" | F="%" | G="calc" | H="-"
    I:AK  =I72*I73   <- as written in I79  fmt 0%
        values: I=0.6863622548, J=0.7265791429, K=0.776185928, L=0.7993428773, M=0.7582267893, N=0.7403371227, O=0.694606707, P=0.7171232877, Q=0.7154164259, R=0.7211713184, S=0.778646274, T=0.7925141388, U=0.6963977676, V=0.7611500525, W=0.7798580302, X=0.7200964806, Y=0.7666907888, Z=0.7610323998, AA=0.6986744599, AB=0.754723384, AC=0.7468260883, AD=0.7444721821, AE=0.7783215172, AF=0.7727689741, AG=0.6208333333, AH=0.7243559097, AI=0.7754949725, AJ=0.7656808444, AK=0.7792247744
[80] E="% of vaccinated children who receive at least 3 doses" | F="%" | G="calc" | H="-"
    I:AK  =I72*I73*I74   <- as written in I80  fmt 0%
        values: I=0.4499169704, J=0.5225266287, K=0.6018974849, L=0.6389486036, M=0.5731628629, N=0.5445393963, O=0.4713707313, P=0.5073972603, Q=0.5040431507, R=0.4854278057, S=0.6057712652, T=0.6280226221, U=0.4742364282, V=0.5777704399, W=0.6077728483, X=0.512154369, Y=0.5701643751, Z=0.5776518396, AA=0.4778791358, AB=0.541545514, AC=0.5333493556, AD=0.5511554913, AE=0.599204698, AF=0.5964303586, AG=0.35, AH=0.5189694555, AI=0.600791956, AJ=0.585089351, AK=0.5903527482
[81] E="% of vaccinated children who receive at least 4 doses" | F="%" | G="calc" | H="-"
    I:AK  =I72*I73*I74*I75   <- as written in I81  fmt 0%
        values: I=0.1769549058, J=0.2254681382, K=0.2800467537, L=0.306443202, M=0.259961008, N=0.2403146986, O=0.191927631, P=0.2154039487, Q=0.2130726849, R=0.1960478587, S=0.2827667745, T=0.2986034403, U=0.1937687342, V=0.2631428692, W=0.2841962158, X=0.2185557948, Y=0.2544082329, Z=0.2630755126, AA=0.196115772, AB=0.2331488992, AC=0.2285363671, AD=0.244822345, AE=0.2767850526, AF=0.2761983345, AG=0.1183892617, AH=0.2230914048, AI=0.2792675547, AJ=0.2682550187, AK=0.2683562269
[82] E="# of 1st doses administered" | F="#" | G="calc" | H="-"
    I:AK  =I78*I$66   <- as written in I82  fmt #,##0
        values: I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AD=963759.9968, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
[83] E="# of 2nd doses administered" | F="#" | G="calc" | H="-"
    I:AK  =I79*I$66   <- as written in I83  fmt #,##0
        values: I=2000163.205, J=398651.454, K=415047.4648, L=252700.9015, M=486773.4868, N=89632.26342, O=315438.9073, P=1140196.328, Q=2008243.828, R=152160.6007, S=34166.98458, T=1541836.064, U=316557.722, V=18488.65097, W=618479.8149, X=46927.72714, Y=288651.1321, Z=423913.1581, AA=741008.2925, AB=426029.2521, AC=2856006.866, AD=717492.5078, AE=11229.21146, AF=308553.3049, AG=218488.6246, AH=884423.6534, AI=146181.2929, AJ=826670.8107, AK=1420696.548
[84] E="# of 3rd doses administered" | F="#" | G="calc" | H="-"
    I:AK  =I80*I$66   <- as written in I84  fmt #,##0
        values: I=1311125.959, J=286694.1644, K=321850.7527, L=201994.5292, M=367964.4259, N=65927.12579, O=214061.6652, P=806740.63, Q=1414898.386, R=102420.8599, S=26581.23228, T=1221817.859, U=215571.0578, V=14034.284, W=482004.7036, X=33376.41709, Y=214660.9752, Z=321765.822, AA=506834.6172, AB=305693.7617, AC=2039630.706, AD=531181.6146, AE=8645.008665, AF=238144.3413, AG=123174.7951, AH=633651.0211, AI=113249.6638, AJ=631694.3825, AK=1076341.691
[85] E="# of 4th doses administered" | F="#" | G="calc" | H="-"
    I:AK  =I81*I$66   <- as written in I85  fmt #,##0
        values: I=515673.3038, J=123707.3786, K=149748.5215, L=96877.66742, M=166892.1859, N=29094.78629, O=87159.31129, P=342483.3574, Q=598115.851, R=41364.31829, S=12407.80101, T=580932.9204, U=88080.39303, V=6391.849608, W=225386.6937, X=14242.98962, Y=95782.06172, Z=146539.3214, AA=207998.7486, AB=131608.8162, AC=873967.1041, AD=235949.9824, AE=3993.30844, AF=110281.2248, AG=41664.49444, AH=272390.0124, AI=52642.11073, AJ=289622.7526, AK=489271.8733
[86] E="Total doses administered" | F="#" | G="calc" | H="-"
    I:AK  =SUM(I82:I85)   <- as written in I86  fmt #,##0
        values: I=6741113.4, J=1357722, K=1421373.6, L=867708.9, M=1663619.4, N=305723.7, O=1070785.8, P=3879378.9, Q=6828355.8, R=506936.7, S=117036, T=5290086.6, U=1074773.7, V=63205.2, W=2118938.4, X=159715.8, Y=975583.8, Z=1449242.1, AA=2516433.3, AB=1427815.8, AC=9593797.365, AD=2448384.102, AE=38295, AF=1056261.6, AG=735255.9, AH=3011444.1, AI=500573.7, AJ=2827642.5, AK=4809528
[88] C="Share of doses administered as a result of the grant that are..."
[89] E="1st doses administered" | F="%" | G="calc"
    I:AK  =I82/I$86   <- as written in I89  fmt 0%
        values: I=0.4322951951, J=0.4041099747, K=0.3762043005, L=0.3643339395, M=0.3858991434, N=0.3960096143, O=0.4241052844, P=0.4098487479, Q=0.4110942395, R=0.4162076273, S=0.37492722, T=0.3677633097, U=0.4229397567, V=0.3843103957, W=0.3742757165, X=0.4080289248, Y=0.3859121389, Z=0.3843552423, AA=0.4214662243, AB=0.3953478943, AC=0.3986109507, AD=0.3936310468, AE=0.3767455656, AF=0.3780150003, AG=0.478646939, AH=0.405446481, AI=0.3765691897, AJ=0.3818214482, AK=0.3790845772
[90] E="2nd doses administered" | F="%" | G="calc"
    I:AK  =I83/I$86   <- as written in I90  fmt 0%
        values: I=0.2967111049, J=0.293617879, K=0.2920044841, L=0.2912277395, M=0.2925990685, N=0.2931806184, O=0.294586375, P=0.2939120816, Q=0.2941035715, R=0.3001570033, S=0.2919356829, T=0.2914576227, U=0.2945343024, V=0.2925178778, W=0.291881923, X=0.2938201927, Y=0.2958752822, Z=0.2925067924, AA=0.2944676866, AB=0.2983783007, AC=0.297693057, AD=0.2930473643, AE=0.2932291803, AF=0.292118264, AG=0.2971599746, AH=0.2936875546, AI=0.2920275134, AJ=0.2923533688, AK=0.2953920941
[91] E="3rd doses administered" | F="%" | G="calc"
    I:AK  =I84/I$86   <- as written in I91  fmt 0%
        values: I=0.1944969445, J=0.2111582227, K=0.2264364223, L=0.2327906619, M=0.2211830578, N=0.2156428363, O=0.199910818, P=0.2079561318, Q=0.2072092357, R=0.2020387553, S=0.2271201364, T=0.2309636781, U=0.2005734396, V=0.2220431863, W=0.2274746182, X=0.2089737965, Y=0.2200333535, Z=0.2220235128, AA=0.2014099151, AB=0.2140988786, AC=0.2125988937, AD=0.216951913, AE=0.2257477129, AF=0.2254596222, AG=0.1675264286, AH=0.2104143395, AI=0.2262397401, AJ=0.2233996633, AK=0.2237936219
[92] E="4th doses administered" | F="%" | G="calc"
    I:AK  =I85/I$86   <- as written in I92  fmt 0%
        values: I=0.07649675553, J=0.09111392362, K=0.1053547931, L=0.111647659, M=0.1003187303, N=0.09516693108, O=0.08139752254, P=0.08828303866, Q=0.08759295335, R=0.08159661412, S=0.1060169607, T=0.1098153895, U=0.08195250128, V=0.1011285402, W=0.1063677423, X=0.08917708594, Y=0.09817922532, Z=0.1011144524, AA=0.08265617395, AB=0.09217492637, AC=0.09109709856, AD=0.09636967592, AE=0.1042775412, AF=0.1044071135, AG=0.05666665774, AH=0.090451625, AI=0.1051635568, AJ=0.1024255197, AK=0.1017297068
[94] C="Share of costs by doses received (illustrative)"
[95] E="Share of grant costs going to children who receive only 1 dose" | F="%" | G="calc"
    H  =SUMPRODUCT(I95:AK95,I$66:AK$66)/SUM(I$66:AK$66)   <- as written in H95  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1056800315
    I:AK  =(I82-I83)/I$86   <- as written in I95  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1355840903, J=0.1104920956, K=0.08419981638, L=0.07310620002, M=0.09330007488, N=0.1028289959, O=0.1295189094, P=0.1159366664, Q=0.116990668, R=0.116050624, S=0.08299153713, T=0.07630568703, U=0.1284054543, V=0.09179251784, W=0.08239379348, X=0.114208732, Y=0.09003685673, Z=0.09184844989, AA=0.1269985377, AB=0.09696959365, AC=0.1009178936, AD=0.1005836824, AE=0.08351638538, AF=0.08589673631, AG=0.1814869644, AH=0.1117589264, AI=0.08454167628, AJ=0.08946807932, AK=0.08369248304
[96] E="Share of grant costs going to children who receive only 2 doses" | F="%" | G="calc"
    H  =SUMPRODUCT(I96:AK96,I$66:AK$66)/SUM(I$66:AK$66)   <- as written in H96  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1639900389
    I:AK  =(I83-I84)*2/I$86   <- as written in I96  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2044283207, J=0.1649193127, K=0.1311361237, L=0.1168741552, M=0.1428320213, N=0.1550755642, O=0.189351114, P=0.1719118995, Q=0.1737886716, R=0.1962364961, S=0.129631093, T=0.1209878892, U=0.1879217257, V=0.1409493829, W=0.1288146095, X=0.1696927924, Y=0.1516838574, Z=0.1409665593, AA=0.1861155432, AB=0.1685588441, AC=0.1701883267, AD=0.1521909027, AE=0.1349629347, AF=0.1333172836, AG=0.259267092, AH=0.1665464302, AI=0.1315755467, AJ=0.137907411, AK=0.1431969444
[97] E="Share of grant costs going to children who receive only 3 doses" | F="%" | G="calc"
    H  =SUMPRODUCT(I97:AK97,I$66:AK$66)/SUM(I$66:AK$66)   <- as written in H97  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.3606468305
    I:AK  =(I84-I85)*3/I$86   <- as written in I97  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.3540005669, J=0.3601328972, K=0.3632448876, L=0.3634290086, M=0.3625929825, N=0.3614277156, O=0.3555398865, P=0.3590192795, Q=0.3588488471, R=0.3613264234, S=0.3633095271, T=0.3634448658, U=0.3558628149, V=0.3627439385, W=0.3633206278, X=0.3593901317, Y=0.3655623846, Z=0.3627271812, AA=0.3562612233, AB=0.3657718567, AC=0.3645053854, AD=0.3617467112, AE=0.3644105151, AF=0.3631575261, AG=0.3325793127, AH=0.3598881434, AI=0.3632285498, AJ=0.3629224308, AK=0.3661917453
[98] E="Share of grant costs going to children who receive 4 doses" | F="%" | G="calc"
    H  =SUMPRODUCT(I98:AK98,I$66:AK$66)/SUM(I$66:AK$66)   <- as written in H98  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.3696830992
    I:AK  =(I85)*4/I$86   <- as written in I98  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.3059870221, J=0.3644556945, K=0.4214191723, L=0.4465906362, M=0.4012749212, N=0.3806677243, O=0.3255900901, P=0.3531321546, Q=0.3503718134, R=0.3263864565, S=0.4240678428, T=0.439261558, U=0.3278100051, V=0.4045141607, W=0.4254709692, X=0.3567083438, Y=0.3927169013, Z=0.4044578097, AA=0.3306246958, AB=0.3686997055, AC=0.3643883943, AD=0.3854787037, AE=0.4171101648, AF=0.417628454, AG=0.226666631, AH=0.3618065, AI=0.4206542272, AJ=0.4097020788, AK=0.4069188272
```
