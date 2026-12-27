# IHME Coverage Data 2026 release

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GiveWell's manually-combined national and subnational level estimates from IHME's data (based on the July 2026 release here)" [note]
[2] A="ISO3" | B="Year" | C="Country (standard)" [note] | D="Admin1 (standard)" [note] | E="Vaccine_ID" | F="Vaccine_Mean" | G="Vaccine_Lower" | H="Vaccine_Upper" | I="Population under 1 year" | J="Country (original)" | K="Admin1 (original)" | L="Country population under 1 (GW Added)" | M="Gavi status"
[438] A="AGO" | C:D="Angola" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.683, G=0.639, H=0.724
    L  =SUMIFS(I:I,C:C,C438,B:B,B438,E:E,"BCG")   <- as written in L438  fmt #,##0
        values: L=1186276.74
    I  EMPTY (no value, no formula)
[439] A="AGO" | C:D="Angola" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.705, G=0.66, H=0.747
    L  =SUMIFS(I:I,C:C,C439,B:B,B439,E:E,"BCG")   <- as written in L439  fmt #,##0
        values: L=1208643.25
    I  EMPTY (no value, no formula)
[440] A="AGO" | C:D="Angola" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.743, G=0.695, H=0.786
    L  =SUMIFS(I:I,C:C,C440,B:B,B440,E:E,"BCG")   <- as written in L440  fmt #,##0
        values: L=1233023.87
    I  EMPTY (no value, no formula)
[441] A="AGO" | C:D="Angola" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.736, G=0.673, H=0.789
    L  =SUMIFS(I:I,C:C,C441,B:B,B441,E:E,"BCG")   <- as written in L441  fmt #,##0
        values: L=1267934.22
    I  EMPTY (no value, no formula)
[442] A="AGO" | C:D="Angola" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.746, G=0.66, H=0.808
    L  =SUMIFS(I:I,C:C,C442,B:B,B442,E:E,"BCG")   <- as written in L442  fmt #,##0
        values: L=1304705.21
    I  EMPTY (no value, no formula)
[443] A="AGO" | C="Angola" | D="Bengo" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.772, G=0.698, H=0.837, I=15920.46
    L  =SUMIFS(I:I,C:C,C443,B:B,B443,E:E,"BCG")   <- as written in L443  fmt #,##0
        values: L=1186276.74
[444] A="AGO" | C="Angola" | D="Bengo" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.808, G=0.735, H=0.868, I=16226.63
    L  =SUMIFS(I:I,C:C,C444,B:B,B444,E:E,"BCG")   <- as written in L444  fmt #,##0
        values: L=1208643.25
[445] A="AGO" | C="Angola" | D="Bengo" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.835, G=0.723, H=0.913, I=16562.03
    L  =SUMIFS(I:I,C:C,C445,B:B,B445,E:E,"BCG")   <- as written in L445  fmt #,##0
        values: L=1233023.87
[446] A="AGO" | C="Angola" | D="Bengo" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.819, G=0.67, H=0.917, I=17039.8
    L  =SUMIFS(I:I,C:C,C446,B:B,B446,E:E,"BCG")   <- as written in L446  fmt #,##0
        values: L=1267934.22
[447] A="AGO" | C="Angola" | D="Bengo" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.821, G=0.658, H=0.922, I=17533.96
    L  =SUMIFS(I:I,C:C,C447,B:B,B447,E:E,"BCG")   <- as written in L447  fmt #,##0
        values: L=1304705.21
[448] A="AGO" | C="Angola" | D="Benguela" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.666, G=0.598, H=0.726, I=104756.5
    L  =SUMIFS(I:I,C:C,C448,B:B,B448,E:E,"BCG")   <- as written in L448  fmt #,##0
        values: L=1186276.74
[449] A="AGO" | C="Angola" | D="Benguela" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.659, G=0.587, H=0.725, I=106710.5
    L  =SUMIFS(I:I,C:C,C449,B:B,B449,E:E,"BCG")   <- as written in L449  fmt #,##0
        values: L=1208643.25
[450] A="AGO" | C="Angola" | D="Benguela" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.693, G=0.567, H=0.805, I=108848
    L  =SUMIFS(I:I,C:C,C450,B:B,B450,E:E,"BCG")   <- as written in L450  fmt #,##0
        values: L=1233023.87
[451] A="AGO" | C="Angola" | D="Benguela" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.665, G=0.495, H=0.806, I=111911.7
    L  =SUMIFS(I:I,C:C,C451,B:B,B451,E:E,"BCG")   <- as written in L451  fmt #,##0
        values: L=1267934.22
[452] A="AGO" | C="Angola" | D="Benguela" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.666, G=0.463, H=0.82, I=115157.3
    L  =SUMIFS(I:I,C:C,C452,B:B,B452,E:E,"BCG")   <- as written in L452  fmt #,##0
        values: L=1304705.21
[453] A="AGO" | C="Angola" | D="Bié" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.468, G=0.395, H=0.54, I=75599.32
    L  =SUMIFS(I:I,C:C,C453,B:B,B453,E:E,"BCG")   <- as written in L453  fmt #,##0
        values: L=1186276.74
[454] A="AGO" | C="Angola" | D="Bié" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.456, G=0.388, H=0.528, I=77035.77
    L  =SUMIFS(I:I,C:C,C454,B:B,B454,E:E,"BCG")   <- as written in L454  fmt #,##0
        values: L=1208643.25
[455] A="AGO" | C="Angola" | D="Bié" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.529, G=0.378, H=0.662, I=78610.5
    L  =SUMIFS(I:I,C:C,C455,B:B,B455,E:E,"BCG")   <- as written in L455  fmt #,##0
        values: L=1233023.87
[456] A="AGO" | C="Angola" | D="Bié" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.529, G=0.334, H=0.709, I=80856.58
    L  =SUMIFS(I:I,C:C,C456,B:B,B456,E:E,"BCG")   <- as written in L456  fmt #,##0
        values: L=1267934.22
[457] A="AGO" | C="Angola" | D="Bié" | E="BCG" | J="Angola" | K="Hirat" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.545, G=0.333, H=0.73, I=83201.46
    L  =SUMIFS(I:I,C:C,C457,B:B,B457,E:E,"BCG")   <- as written in L457  fmt #,##0
        values: L=1304705.21
[458] A="AGO" | C="Angola" | D="Cabinda" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.862, G=0.787, H=0.92, I=30723.64
    L  =SUMIFS(I:I,C:C,C458,B:B,B458,E:E,"BCG")   <- as written in L458  fmt #,##0
        values: L=1186276.74
[459] A="AGO" | C="Angola" | D="Cabinda" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.829, G=0.744, H=0.894, I=31318.12
    L  =SUMIFS(I:I,C:C,C459,B:B,B459,E:E,"BCG")   <- as written in L459  fmt #,##0
        values: L=1208643.25
[460] A="AGO" | C="Angola" | D="Cabinda" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.84, G=0.699, H=0.929, I=31976.81
    L  =SUMIFS(I:I,C:C,C460,B:B,B460,E:E,"BCG")   <- as written in L460  fmt #,##0
        values: L=1233023.87
[461] A="AGO" | C="Angola" | D="Cabinda" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.815, G=0.612, H=0.938, I=32906.81
    L  =SUMIFS(I:I,C:C,C461,B:B,B461,E:E,"BCG")   <- as written in L461  fmt #,##0
        values: L=1267934.22
[462] A="AGO" | C="Angola" | D="Cabinda" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.808, G=0.579, H=0.94, I=33861.12
    L  =SUMIFS(I:I,C:C,C462,B:B,B462,E:E,"BCG")   <- as written in L462  fmt #,##0
        values: L=1304705.21
[463] A="AGO" | C="Angola" | D="Cuando Cubango" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.533, G=0.451, H=0.604, I=25955.57
    L  =SUMIFS(I:I,C:C,C463,B:B,B463,E:E,"BCG")   <- as written in L463  fmt #,##0
        values: L=1186276.74
[464] A="AGO" | C="Angola" | D="Cuando Cubango" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.578, G=0.495, H=0.65, I=26429.24
    L  =SUMIFS(I:I,C:C,C464,B:B,B464,E:E,"BCG")   <- as written in L464  fmt #,##0
        values: L=1208643.25
[465] A="AGO" | C="Angola" | D="Cuando Cubango" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.612, G=0.492, H=0.717, I=26816.59
    L  =SUMIFS(I:I,C:C,C465,B:B,B465,E:E,"BCG")   <- as written in L465  fmt #,##0
        values: L=1233023.87
[466] A="AGO" | C="Angola" | D="Cuando Cubango" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.581, G=0.413, H=0.711, I=27466.5
    L  =SUMIFS(I:I,C:C,C466,B:B,B466,E:E,"BCG")   <- as written in L466  fmt #,##0
        values: L=1267934.22
[467] A="AGO" | C="Angola" | D="Cuando Cubango" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.577, G=0.402, H=0.716, I=28263.04
    L  =SUMIFS(I:I,C:C,C467,B:B,B467,E:E,"BCG")   <- as written in L467  fmt #,##0
        values: L=1304705.21
[468] A="AGO" | C="Angola" | D="Cuanza Norte" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.761, G=0.681, H=0.827, I=23007.46
    L  =SUMIFS(I:I,C:C,C468,B:B,B468,E:E,"BCG")   <- as written in L468  fmt #,##0
        values: L=1186276.74
[469] A="AGO" | C="Angola" | D="Cuanza Norte" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.774, G=0.699, H=0.831, I=23442.94
    L  =SUMIFS(I:I,C:C,C469,B:B,B469,E:E,"BCG")   <- as written in L469  fmt #,##0
        values: L=1208643.25
[470] A="AGO" | C="Angola" | D="Cuanza Norte" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.781, G=0.653, H=0.874, I=23917.72
    L  =SUMIFS(I:I,C:C,C470,B:B,B470,E:E,"BCG")   <- as written in L470  fmt #,##0
        values: L=1233023.87
[471] A="AGO" | C="Angola" | D="Cuanza Norte" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.75, G=0.601, H=0.874, I=24595.86
    L  =SUMIFS(I:I,C:C,C471,B:B,B471,E:E,"BCG")   <- as written in L471  fmt #,##0
        values: L=1267934.22
[472] A="AGO" | C="Angola" | D="Cuanza Norte" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.738, G=0.556, H=0.873, I=25309.15
    L  =SUMIFS(I:I,C:C,C472,B:B,B472,E:E,"BCG")   <- as written in L472  fmt #,##0
        values: L=1304705.21
[473] A="AGO" | C="Angola" | D="Cuanza Sul" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.622, G=0.561, H=0.685, I=94241.48
    L  =SUMIFS(I:I,C:C,C473,B:B,B473,E:E,"BCG")   <- as written in L473  fmt #,##0
        values: L=1186276.74
[474] A="AGO" | C="Angola" | D="Cuanza Sul" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.675, G=0.617, H=0.728, I=96006.18
    L  =SUMIFS(I:I,C:C,C474,B:B,B474,E:E,"BCG")   <- as written in L474  fmt #,##0
        values: L=1208643.25
[475] A="AGO" | C="Angola" | D="Cuanza Sul" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.702, G=0.584, H=0.808, I=97933.34
    L  =SUMIFS(I:I,C:C,C475,B:B,B475,E:E,"BCG")   <- as written in L475  fmt #,##0
        values: L=1233023.87
[476] A="AGO" | C="Angola" | D="Cuanza Sul" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.672, G=0.508, H=0.805, I=100694.3
    L  =SUMIFS(I:I,C:C,C476,B:B,B476,E:E,"BCG")   <- as written in L476  fmt #,##0
        values: L=1267934.22
[477] A="AGO" | C="Angola" | D="Cuanza Sul" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.666, G=0.484, H=0.825, I=103614.5
    L  =SUMIFS(I:I,C:C,C477,B:B,B477,E:E,"BCG")   <- as written in L477  fmt #,##0
        values: L=1304705.21
[478] A="AGO" | C="Angola" | D="Cunene" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.734, G=0.667, H=0.799, I=46751.71
    L  =SUMIFS(I:I,C:C,C478,B:B,B478,E:E,"BCG")   <- as written in L478  fmt #,##0
        values: L=1186276.74
[479] A="AGO" | C="Angola" | D="Cunene" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.733, G=0.668, H=0.794, I=47632.55
    L  =SUMIFS(I:I,C:C,C479,B:B,B479,E:E,"BCG")   <- as written in L479  fmt #,##0
        values: L=1208643.25
[480] A="AGO" | C="Angola" | D="Cunene" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.752, G=0.64, H=0.838, I=48585.7
    L  =SUMIFS(I:I,C:C,C480,B:B,B480,E:E,"BCG")   <- as written in L480  fmt #,##0
        values: L=1233023.87
[481] A="AGO" | C="Angola" | D="Cunene" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.72, G=0.573, H=0.837, I=49952.8
    L  =SUMIFS(I:I,C:C,C481,B:B,B481,E:E,"BCG")   <- as written in L481  fmt #,##0
        values: L=1267934.22
[482] A="AGO" | C="Angola" | D="Cunene" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.704, G=0.525, H=0.836, I=51401.46
    L  =SUMIFS(I:I,C:C,C482,B:B,B482,E:E,"BCG")   <- as written in L482  fmt #,##0
        values: L=1304705.21
[483] A="AGO" | C="Angola" | D="Huambo" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.556, G=0.482, H=0.622, I=105208.4
    L  =SUMIFS(I:I,C:C,C483,B:B,B483,E:E,"BCG")   <- as written in L483  fmt #,##0
        values: L=1186276.74
[484] A="AGO" | C="Angola" | D="Huambo" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.581, G=0.508, H=0.645, I=107174.4
    L  =SUMIFS(I:I,C:C,C484,B:B,B484,E:E,"BCG")   <- as written in L484  fmt #,##0
        values: L=1208643.25
[485] A="AGO" | C="Angola" | D="Huambo" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.626, G=0.487, H=0.75, I=109328.1
    L  =SUMIFS(I:I,C:C,C485,B:B,B485,E:E,"BCG")   <- as written in L485  fmt #,##0
        values: L=1233023.87
[486] A="AGO" | C="Angola" | D="Huambo" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.606, G=0.425, H=0.762, I=112417.4
    L  =SUMIFS(I:I,C:C,C486,B:B,B486,E:E,"BCG")   <- as written in L486  fmt #,##0
        values: L=1267934.22
[487] A="AGO" | C="Angola" | D="Huambo" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.61, G=0.42, H=0.769, I=115677.6
    L  =SUMIFS(I:I,C:C,C487,B:B,B487,E:E,"BCG")   <- as written in L487  fmt #,##0
        values: L=1304705.21
[488] A="AGO" | C="Angola" | D="Huíla" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.368, G=0.305, H=0.432, I=123109.6
    L  =SUMIFS(I:I,C:C,C488,B:B,B488,E:E,"BCG")   <- as written in L488  fmt #,##0
        values: L=1186276.74
[489] A="AGO" | C="Angola" | D="Huíla" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.384, G=0.32, H=0.448, I=125429.7
    L  =SUMIFS(I:I,C:C,C489,B:B,B489,E:E,"BCG")   <- as written in L489  fmt #,##0
        values: L=1208643.25
[490] A="AGO" | C="Angola" | D="Huíla" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.471, G=0.356, H=0.591, I=127969.7
    L  =SUMIFS(I:I,C:C,C490,B:B,B490,E:E,"BCG")   <- as written in L490  fmt #,##0
        values: L=1233023.87
[491] A="AGO" | C="Angola" | D="Huíla" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.488, G=0.347, H=0.638, I=131601.9
    L  =SUMIFS(I:I,C:C,C491,B:B,B491,E:E,"BCG")   <- as written in L491  fmt #,##0
        values: L=1267934.22
[492] A="AGO" | C="Angola" | D="Huíla" | E="BCG" | J="Angola" | K="Jawzjan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.521, G=0.36, H=0.677, I=135418.5
    L  =SUMIFS(I:I,C:C,C492,B:B,B492,E:E,"BCG")   <- as written in L492  fmt #,##0
        values: L=1304705.21
[493] A="AGO" | C="Angola" | D="Luanda" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.926, G=0.88, H=0.958, I=259469.7
    L  =SUMIFS(I:I,C:C,C493,B:B,B493,E:E,"BCG")   <- as written in L493  fmt #,##0
        values: L=1186276.74
[494] A="AGO" | C="Angola" | D="Luanda" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.941, G=0.896, H=0.968, I=264313.4
    L  =SUMIFS(I:I,C:C,C494,B:B,B494,E:E,"BCG")   <- as written in L494  fmt #,##0
        values: L=1208643.25
[495] A="AGO" | C="Angola" | D="Luanda" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.945, G=0.881, H=0.982, I=269648.2
    L  =SUMIFS(I:I,C:C,C495,B:B,B495,E:E,"BCG")   <- as written in L495  fmt #,##0
        values: L=1233023.87
[496] A="AGO" | C="Angola" | D="Luanda" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.931, G=0.82, H=0.983, I=277266.9
    L  =SUMIFS(I:I,C:C,C496,B:B,B496,E:E,"BCG")   <- as written in L496  fmt #,##0
        values: L=1267934.22
[497] A="AGO" | C="Angola" | D="Luanda" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.928, G=0.793, H=0.986, I=285307.8
    L  =SUMIFS(I:I,C:C,C497,B:B,B497,E:E,"BCG")   <- as written in L497  fmt #,##0
        values: L=1304705.21
[498] A="AGO" | C="Angola" | D="Lunda Norte" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.505, G=0.435, H=0.572, I=40828.35
    L  =SUMIFS(I:I,C:C,C498,B:B,B498,E:E,"BCG")   <- as written in L498  fmt #,##0
        values: L=1186276.74
[499] A="AGO" | C="Angola" | D="Lunda Norte" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.545, G=0.477, H=0.605, I=41611.93
    L  =SUMIFS(I:I,C:C,C499,B:B,B499,E:E,"BCG")   <- as written in L499  fmt #,##0
        values: L=1208643.25
[500] A="AGO" | C="Angola" | D="Lunda Norte" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.588, G=0.48, H=0.708, I=42470.27
    L  =SUMIFS(I:I,C:C,C500,B:B,B500,E:E,"BCG")   <- as written in L500  fmt #,##0
        values: L=1233023.87
[501] A="AGO" | C="Angola" | D="Lunda Norte" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.563, G=0.433, H=0.68, I=43689.83
    L  =SUMIFS(I:I,C:C,C501,B:B,B501,E:E,"BCG")   <- as written in L501  fmt #,##0
        values: L=1267934.22
[502] A="AGO" | C="Angola" | D="Lunda Norte" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.563, G=0.428, H=0.692, I=44956.86
    L  =SUMIFS(I:I,C:C,C502,B:B,B502,E:E,"BCG")   <- as written in L502  fmt #,##0
        values: L=1304705.21
[503] A="AGO" | C="Angola" | D="Lunda Sul" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.713, G=0.625, H=0.783, I=26150.86
    L  =SUMIFS(I:I,C:C,C503,B:B,B503,E:E,"BCG")   <- as written in L503  fmt #,##0
        values: L=1186276.74
[504] A="AGO" | C="Angola" | D="Lunda Sul" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.677, G=0.598, H=0.755, I=26647.87
    L  =SUMIFS(I:I,C:C,C504,B:B,B504,E:E,"BCG")   <- as written in L504  fmt #,##0
        values: L=1208643.25
[505] A="AGO" | C="Angola" | D="Lunda Sul" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.693, G=0.553, H=0.811, I=27193.51
    L  =SUMIFS(I:I,C:C,C505,B:B,B505,E:E,"BCG")   <- as written in L505  fmt #,##0
        values: L=1233023.87
[506] A="AGO" | C="Angola" | D="Lunda Sul" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.66, G=0.477, H=0.807, I=27971.47
    L  =SUMIFS(I:I,C:C,C506,B:B,B506,E:E,"BCG")   <- as written in L506  fmt #,##0
        values: L=1267934.22
[507] A="AGO" | C="Angola" | D="Lunda Sul" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.649, G=0.45, H=0.808, I=28782.66
    L  =SUMIFS(I:I,C:C,C507,B:B,B507,E:E,"BCG")   <- as written in L507  fmt #,##0
        values: L=1304705.21
[508] A="AGO" | C="Angola" | D="Malanje" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.658, G=0.574, H=0.728, I=49573.93
    L  =SUMIFS(I:I,C:C,C508,B:B,B508,E:E,"BCG")   <- as written in L508  fmt #,##0
        values: L=1186276.74
[509] A="AGO" | C="Angola" | D="Malanje" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.645, G=0.571, H=0.711, I=50525.98
    L  =SUMIFS(I:I,C:C,C509,B:B,B509,E:E,"BCG")   <- as written in L509  fmt #,##0
        values: L=1208643.25
[510] A="AGO" | C="Angola" | D="Malanje" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.678, G=0.527, H=0.786, I=51566.11
    L  =SUMIFS(I:I,C:C,C510,B:B,B510,E:E,"BCG")   <- as written in L510  fmt #,##0
        values: L=1233023.87
[511] A="AGO" | C="Angola" | D="Malanje" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.659, G=0.481, H=0.794, I=53045.58
    L  =SUMIFS(I:I,C:C,C511,B:B,B511,E:E,"BCG")   <- as written in L511  fmt #,##0
        values: L=1267934.22
[512] A="AGO" | C="Angola" | D="Malanje" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.658, G=0.463, H=0.811, I=54583.93
    L  =SUMIFS(I:I,C:C,C512,B:B,B512,E:E,"BCG")   <- as written in L512  fmt #,##0
        values: L=1304705.21
[513] A="AGO" | C="Angola" | D="Moxico" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.382, G=0.302, H=0.464, I=38572.42
    L  =SUMIFS(I:I,C:C,C513,B:B,B513,E:E,"BCG")   <- as written in L513  fmt #,##0
        values: L=1186276.74
[514] A="AGO" | C="Angola" | D="Moxico" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.402, G=0.321, H=0.484, I=39312.99
    L  =SUMIFS(I:I,C:C,C514,B:B,B514,E:E,"BCG")   <- as written in L514  fmt #,##0
        values: L=1208643.25
[515] A="AGO" | C="Angola" | D="Moxico" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.473, G=0.358, H=0.581, I=40123.8
    L  =SUMIFS(I:I,C:C,C515,B:B,B515,E:E,"BCG")   <- as written in L515  fmt #,##0
        values: L=1233023.87
[516] A="AGO" | C="Angola" | D="Moxico" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.471, G=0.347, H=0.602, I=41276.95
    L  =SUMIFS(I:I,C:C,C516,B:B,B516,E:E,"BCG")   <- as written in L516  fmt #,##0
        values: L=1267934.22
[517] A="AGO" | C="Angola" | D="Moxico" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.49, G=0.361, H=0.619, I=42474
    L  =SUMIFS(I:I,C:C,C517,B:B,B517,E:E,"BCG")   <- as written in L517  fmt #,##0
        values: L=1304705.21
[518] A="AGO" | C="Angola" | D="Namibe" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.557, G=0.481, H=0.637, I=22417.08
    L  =SUMIFS(I:I,C:C,C518,B:B,B518,E:E,"BCG")   <- as written in L518  fmt #,##0
        values: L=1186276.74
[519] A="AGO" | C="Angola" | D="Namibe" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.602, G=0.513, H=0.677, I=22837.01
    L  =SUMIFS(I:I,C:C,C519,B:B,B519,E:E,"BCG")   <- as written in L519  fmt #,##0
        values: L=1208643.25
[520] A="AGO" | C="Angola" | D="Namibe" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.655, G=0.517, H=0.758, I=23296.7
    L  =SUMIFS(I:I,C:C,C520,B:B,B520,E:E,"BCG")   <- as written in L520  fmt #,##0
        values: L=1233023.87
[521] A="AGO" | C="Angola" | D="Namibe" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.642, G=0.473, H=0.774, I=23954.75
    L  =SUMIFS(I:I,C:C,C521,B:B,B521,E:E,"BCG")   <- as written in L521  fmt #,##0
        values: L=1267934.22
[522] A="AGO" | C="Angola" | D="Namibe" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.654, G=0.452, H=0.802, I=24649.45
    L  =SUMIFS(I:I,C:C,C522,B:B,B522,E:E,"BCG")   <- as written in L522  fmt #,##0
        values: L=1304705.21
[523] A="AGO" | C="Angola" | D="Uíge" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.768, G=0.708, H=0.818, I=77024.26
    L  =SUMIFS(I:I,C:C,C523,B:B,B523,E:E,"BCG")   <- as written in L523  fmt #,##0
        values: L=1186276.74
[524] A="AGO" | C="Angola" | D="Uíge" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.768, G=0.712, H=0.82, I=78495.2
    L  =SUMIFS(I:I,C:C,C524,B:B,B524,E:E,"BCG")   <- as written in L524  fmt #,##0
        values: L=1208643.25
[525] A="AGO" | C="Angola" | D="Uíge" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.769, G=0.652, H=0.855, I=80101.13
    L  =SUMIFS(I:I,C:C,C525,B:B,B525,E:E,"BCG")   <- as written in L525  fmt #,##0
        values: L=1233023.87
[526] A="AGO" | C="Angola" | D="Uíge" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.726, G=0.541, H=0.845, I=82389.48
    L  =SUMIFS(I:I,C:C,C526,B:B,B526,E:E,"BCG")   <- as written in L526  fmt #,##0
        values: L=1267934.22
[527] A="AGO" | C="Angola" | D="Uíge" | E="BCG" | J="Angola" | K="Kabul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.703, G=0.486, H=0.844, I=84778.82
    L  =SUMIFS(I:I,C:C,C527,B:B,B527,E:E,"BCG")   <- as written in L527  fmt #,##0
        values: L=1304705.21
[528] A="AGO" | C="Angola" | D="Zaire" | E="BCG" | J="Angola" | K="Kandahar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.717, G=0.633, H=0.785, I=26966
    L  =SUMIFS(I:I,C:C,C528,B:B,B528,E:E,"BCG")   <- as written in L528  fmt #,##0
        values: L=1186276.74
[529] A="AGO" | C="Angola" | D="Zaire" | E="BCG" | J="Angola" | K="Kandahar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.751, G=0.674, H=0.814, I=27492.84
    L  =SUMIFS(I:I,C:C,C529,B:B,B529,E:E,"BCG")   <- as written in L529  fmt #,##0
        values: L=1208643.25
[530] A="AGO" | C="Angola" | D="Zaire" | E="BCG" | J="Angola" | K="Kandahar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.777, G=0.666, H=0.875, I=28075.66
    L  =SUMIFS(I:I,C:C,C530,B:B,B530,E:E,"BCG")   <- as written in L530  fmt #,##0
        values: L=1233023.87
[531] A="AGO" | C="Angola" | D="Zaire" | E="BCG" | J="Angola" | K="Kandahar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.748, G=0.59, H=0.866, I=28895.61
    L  =SUMIFS(I:I,C:C,C531,B:B,B531,E:E,"BCG")   <- as written in L531  fmt #,##0
        values: L=1267934.22
[532] A="AGO" | C="Angola" | D="Zaire" | E="BCG" | J="Angola" | K="Kandahar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.743, G=0.576, H=0.877, I=29733.6
    L  =SUMIFS(I:I,C:C,C532,B:B,B532,E:E,"BCG")   <- as written in L532  fmt #,##0
        values: L=1304705.21
[773] A="BEN" | C="Benin" | D="Alibori" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.687, G=0.561, H=0.801, I=41567.74
    L  =SUMIFS(I:I,C:C,C773,B:B,B773,E:E,"BCG")   <- as written in L773  fmt #,##0
        values: L=481467.21
[774] A="BEN" | C="Benin" | D="Alibori" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.744, G=0.584, H=0.861, I=41994.25
    L  =SUMIFS(I:I,C:C,C774,B:B,B774,E:E,"BCG")   <- as written in L774  fmt #,##0
        values: L=487418.12
[775] A="BEN" | C="Benin" | D="Alibori" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.975, G=0.945, H=0.991, I=42500.08
    L  =SUMIFS(I:I,C:C,C775,B:B,B775,E:E,"BCG")   <- as written in L775  fmt #,##0
        values: L=494046.97
[776] A="BEN" | C="Benin" | D="Alibori" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.985, G=0.968, H=0.995, I=43349.22
    L  =SUMIFS(I:I,C:C,C776,B:B,B776,E:E,"BCG")   <- as written in L776  fmt #,##0
        values: L=504603.54
[777] A="BEN" | C="Benin" | D="Alibori" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.99, G=0.974, H=0.997, I=44278
    L  =SUMIFS(I:I,C:C,C777,B:B,B777,E:E,"BCG")   <- as written in L777  fmt #,##0
        values: L=515414.91
[778] A="BEN" | C="Benin" | D="Atakora" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.838, G=0.733, H=0.919, I=34511.65
    L  =SUMIFS(I:I,C:C,C778,B:B,B778,E:E,"BCG")   <- as written in L778  fmt #,##0
        values: L=481467.21
[779] A="BEN" | C="Benin" | D="Atakora" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.856, G=0.724, H=0.937, I=34898.24
    L  =SUMIFS(I:I,C:C,C779,B:B,B779,E:E,"BCG")   <- as written in L779  fmt #,##0
        values: L=487418.12
[780] A="BEN" | C="Benin" | D="Atakora" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.988, G=0.972, H=0.996, I=35334.26
    L  =SUMIFS(I:I,C:C,C780,B:B,B780,E:E,"BCG")   <- as written in L780  fmt #,##0
        values: L=494046.97
[781] A="BEN" | C="Benin" | D="Atakora" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.992, G=0.98, H=0.998, I=36057.22
    L  =SUMIFS(I:I,C:C,C781,B:B,B781,E:E,"BCG")   <- as written in L781  fmt #,##0
        values: L=504603.54
[782] A="BEN" | C="Benin" | D="Atakora" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.994, G=0.984, H=0.999, I=36829.77
    L  =SUMIFS(I:I,C:C,C782,B:B,B782,E:E,"BCG")   <- as written in L782  fmt #,##0
        values: L=515414.91
[783] A="BEN" | C="Benin" | D="Atlantique" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.936, G=0.88, H=0.972, I=102309.6
    L  =SUMIFS(I:I,C:C,C783,B:B,B783,E:E,"BCG")   <- as written in L783  fmt #,##0
        values: L=481467.21
[784] A="BEN" | C="Benin" | D="Atlantique" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.942, G=0.874, H=0.979, I=103878.2
    L  =SUMIFS(I:I,C:C,C784,B:B,B784,E:E,"BCG")   <- as written in L784  fmt #,##0
        values: L=487418.12
[785] A="BEN" | C="Benin" | D="Atlantique" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.996, G=0.989, H=0.999, I=105574.1
    L  =SUMIFS(I:I,C:C,C785,B:B,B785,E:E,"BCG")   <- as written in L785  fmt #,##0
        values: L=494046.97
[786] A="BEN" | C="Benin" | D="Atlantique" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.997, G=0.992, H=0.999, I=108090.6
    L  =SUMIFS(I:I,C:C,C786,B:B,B786,E:E,"BCG")   <- as written in L786  fmt #,##0
        values: L=504603.54
[787] A="BEN" | C="Benin" | D="Atlantique" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.998, G=0.993, H=1, I=110406.5
    L  =SUMIFS(I:I,C:C,C787,B:B,B787,E:E,"BCG")   <- as written in L787  fmt #,##0
        values: L=515414.91
[788] A="BEN" | C:D="Benin" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.831, G=0.795, H=0.866
    L  =SUMIFS(I:I,C:C,C788,B:B,B788,E:E,"BCG")   <- as written in L788  fmt #,##0
        values: L=481467.21
    I  EMPTY (no value, no formula)
[789] A="BEN" | C:D="Benin" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.852, G=0.81, H=0.89
    L  =SUMIFS(I:I,C:C,C789,B:B,B789,E:E,"BCG")   <- as written in L789  fmt #,##0
        values: L=487418.12
    I  EMPTY (no value, no formula)
[790] A="BEN" | C:D="Benin" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.987, G=0.982, H=0.992
    L  =SUMIFS(I:I,C:C,C790,B:B,B790,E:E,"BCG")   <- as written in L790  fmt #,##0
        values: L=494046.97
    I  EMPTY (no value, no formula)
[791] A="BEN" | C:D="Benin" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.993, G=0.989, H=0.996
    L  =SUMIFS(I:I,C:C,C791,B:B,B791,E:E,"BCG")   <- as written in L791  fmt #,##0
        values: L=504603.54
    I  EMPTY (no value, no formula)
[792] A="BEN" | C:D="Benin" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.995, G=0.991, H=0.997
    L  =SUMIFS(I:I,C:C,C792,B:B,B792,E:E,"BCG")   <- as written in L792  fmt #,##0
        values: L=515414.91
    I  EMPTY (no value, no formula)
[793] A="BEN" | C="Benin" | D="Borgou" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.602, G=0.46, H=0.739, I=65502.91
    L  =SUMIFS(I:I,C:C,C793,B:B,B793,E:E,"BCG")   <- as written in L793  fmt #,##0
        values: L=481467.21
[794] A="BEN" | C="Benin" | D="Borgou" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.656, G=0.5, H=0.811, I=66247.87
    L  =SUMIFS(I:I,C:C,C794,B:B,B794,E:E,"BCG")   <- as written in L794  fmt #,##0
        values: L=487418.12
[795] A="BEN" | C="Benin" | D="Borgou" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.969, G=0.935, H=0.99, I=67092.1
    L  =SUMIFS(I:I,C:C,C795,B:B,B795,E:E,"BCG")   <- as written in L795  fmt #,##0
        values: L=494046.97
[796] A="BEN" | C="Benin" | D="Borgou" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.984, G=0.961, H=0.995, I=68474.02
    L  =SUMIFS(I:I,C:C,C796,B:B,B796,E:E,"BCG")   <- as written in L796  fmt #,##0
        values: L=504603.54
[797] A="BEN" | C="Benin" | D="Borgou" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.989, G=0.972, H=0.997, I=69941.1
    L  =SUMIFS(I:I,C:C,C797,B:B,B797,E:E,"BCG")   <- as written in L797  fmt #,##0
        values: L=515414.91
[798] A="BEN" | C="Benin" | D="Collines" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.866, G=0.772, H=0.937, I=27225.07
    L  =SUMIFS(I:I,C:C,C798,B:B,B798,E:E,"BCG")   <- as written in L798  fmt #,##0
        values: L=481467.21
[799] A="BEN" | C="Benin" | D="Collines" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.875, G=0.775, H=0.945, I=27528.1
    L  =SUMIFS(I:I,C:C,C799,B:B,B799,E:E,"BCG")   <- as written in L799  fmt #,##0
        values: L=487418.12
[800] A="BEN" | C="Benin" | D="Collines" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.991, G=0.975, H=0.997, I=27861.74
    L  =SUMIFS(I:I,C:C,C800,B:B,B800,E:E,"BCG")   <- as written in L800  fmt #,##0
        values: L=494046.97
[801] A="BEN" | C="Benin" | D="Collines" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.995, G=0.986, H=0.999, I=28417.46
    L  =SUMIFS(I:I,C:C,C801,B:B,B801,E:E,"BCG")   <- as written in L801  fmt #,##0
        values: L=504603.54
[802] A="BEN" | C="Benin" | D="Collines" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.996, G=0.99, H=0.999, I=29026.31
    L  =SUMIFS(I:I,C:C,C802,B:B,B802,E:E,"BCG")   <- as written in L802  fmt #,##0
        values: L=515414.91
[803] A="BEN" | C="Benin" | D="Donga" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.828, G=0.704, H=0.914, I=24050.78
    L  =SUMIFS(I:I,C:C,C803,B:B,B803,E:E,"BCG")   <- as written in L803  fmt #,##0
        values: L=481467.21
[804] A="BEN" | C="Benin" | D="Donga" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.846, G=0.689, H=0.94, I=24350.21
    L  =SUMIFS(I:I,C:C,C804,B:B,B804,E:E,"BCG")   <- as written in L804  fmt #,##0
        values: L=487418.12
[805] A="BEN" | C="Benin" | D="Donga" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.988, G=0.969, H=0.997, I=24702.63
    L  =SUMIFS(I:I,C:C,C805,B:B,B805,E:E,"BCG")   <- as written in L805  fmt #,##0
        values: L=494046.97
[806] A="BEN" | C="Benin" | D="Donga" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.993, G=0.978, H=0.998, I=25257.53
    L  =SUMIFS(I:I,C:C,C806,B:B,B806,E:E,"BCG")   <- as written in L806  fmt #,##0
        values: L=504603.54
[807] A="BEN" | C="Benin" | D="Donga" | E="BCG" | J="Benin" | K="Nangarhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.995, G=0.984, H=0.999, I=25798.68
    L  =SUMIFS(I:I,C:C,C807,B:B,B807,E:E,"BCG")   <- as written in L807  fmt #,##0
        values: L=515414.91
[808] A="BEN" | C="Benin" | D="Kouffo" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.894, G=0.809, H=0.954, I=20904.26
    L  =SUMIFS(I:I,C:C,C808,B:B,B808,E:E,"BCG")   <- as written in L808  fmt #,##0
        values: L=481467.21
[809] A="BEN" | C="Benin" | D="Kouffo" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.903, G=0.781, H=0.967, I=21172.61
    L  =SUMIFS(I:I,C:C,C809,B:B,B809,E:E,"BCG")   <- as written in L809  fmt #,##0
        values: L=487418.12
[810] A="BEN" | C="Benin" | D="Kouffo" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.993, G=0.979, H=0.998, I=21448.94
    L  =SUMIFS(I:I,C:C,C810,B:B,B810,E:E,"BCG")   <- as written in L810  fmt #,##0
        values: L=494046.97
[811] A="BEN" | C="Benin" | D="Kouffo" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.995, G=0.986, H=0.999, I=21907.31
    L  =SUMIFS(I:I,C:C,C811,B:B,B811,E:E,"BCG")   <- as written in L811  fmt #,##0
        values: L=504603.54
[812] A="BEN" | C="Benin" | D="Kouffo" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.997, G=0.988, H=0.999, I=22376.68
    L  =SUMIFS(I:I,C:C,C812,B:B,B812,E:E,"BCG")   <- as written in L812  fmt #,##0
        values: L=515414.91
[813] A="BEN" | C="Benin" | D="Littoral" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.954, G=0.898, H=0.983, I=18772.03
    L  =SUMIFS(I:I,C:C,C813,B:B,B813,E:E,"BCG")   <- as written in L813  fmt #,##0
        values: L=481467.21
[814] A="BEN" | C="Benin" | D="Littoral" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.96, G=0.899, H=0.99, I=18912.49
    L  =SUMIFS(I:I,C:C,C814,B:B,B814,E:E,"BCG")   <- as written in L814  fmt #,##0
        values: L=487418.12
[815] A="BEN" | C="Benin" | D="Littoral" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.997, G=0.991, H=0.999, I=19065.63
    L  =SUMIFS(I:I,C:C,C815,B:B,B815,E:E,"BCG")   <- as written in L815  fmt #,##0
        values: L=494046.97
[816] A="BEN" | C="Benin" | D="Littoral" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.998, G=0.993, H=1, I=19365.64
    L  =SUMIFS(I:I,C:C,C816,B:B,B816,E:E,"BCG")   <- as written in L816  fmt #,##0
        values: L=504603.54
[817] A="BEN" | C="Benin" | D="Littoral" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.998, G=0.995, H=1, I=19780.56
    L  =SUMIFS(I:I,C:C,C817,B:B,B817,E:E,"BCG")   <- as written in L817  fmt #,##0
        values: L=515414.91
[818] A="BEN" | C="Benin" | D="Mono" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.943, G=0.879, H=0.98, I=17964.15
    L  =SUMIFS(I:I,C:C,C818,B:B,B818,E:E,"BCG")   <- as written in L818  fmt #,##0
        values: L=481467.21
[819] A="BEN" | C="Benin" | D="Mono" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.945, G=0.866, H=0.984, I=18195.09
    L  =SUMIFS(I:I,C:C,C819,B:B,B819,E:E,"BCG")   <- as written in L819  fmt #,##0
        values: L=487418.12
[820] A="BEN" | C="Benin" | D="Mono" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.996, G=0.988, H=0.999, I=18444.39
    L  =SUMIFS(I:I,C:C,C820,B:B,B820,E:E,"BCG")   <- as written in L820  fmt #,##0
        values: L=494046.97
[821] A="BEN" | C="Benin" | D="Mono" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.997, G=0.992, H=1, I=18843.11
    L  =SUMIFS(I:I,C:C,C821,B:B,B821,E:E,"BCG")   <- as written in L821  fmt #,##0
        values: L=504603.54
[822] A="BEN" | C="Benin" | D="Mono" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.998, G=0.993, H=1, I=19246.83
    L  =SUMIFS(I:I,C:C,C822,B:B,B822,E:E,"BCG")   <- as written in L822  fmt #,##0
        values: L=515414.91
[823] A="BEN" | C="Benin" | D="Ouémé" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.916, G=0.843, H=0.96, I=66086.23
    L  =SUMIFS(I:I,C:C,C823,B:B,B823,E:E,"BCG")   <- as written in L823  fmt #,##0
        values: L=481467.21
[824] A="BEN" | C="Benin" | D="Ouémé" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.927, G=0.848, H=0.973, I=66828.04
    L  =SUMIFS(I:I,C:C,C824,B:B,B824,E:E,"BCG")   <- as written in L824  fmt #,##0
        values: L=487418.12
[825] A="BEN" | C="Benin" | D="Ouémé" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.994, G=0.986, H=0.999, I=67721.96
    L  =SUMIFS(I:I,C:C,C825,B:B,B825,E:E,"BCG")   <- as written in L825  fmt #,##0
        values: L=494046.97
[826] A="BEN" | C="Benin" | D="Ouémé" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.996, G=0.991, H=0.999, I=69141
    L  =SUMIFS(I:I,C:C,C826,B:B,B826,E:E,"BCG")   <- as written in L826  fmt #,##0
        values: L=504603.54
[827] A="BEN" | C="Benin" | D="Ouémé" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.997, G=0.992, H=0.999, I=70622.38
    L  =SUMIFS(I:I,C:C,C827,B:B,B827,E:E,"BCG")   <- as written in L827  fmt #,##0
        values: L=515414.91
[828] A="BEN" | C="Benin" | D="Plateau" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.824, G=0.728, H=0.898, I=23023.69
    L  =SUMIFS(I:I,C:C,C828,B:B,B828,E:E,"BCG")   <- as written in L828  fmt #,##0
        values: L=481467.21
[829] A="BEN" | C="Benin" | D="Plateau" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.846, G=0.742, H=0.919, I=23328.47
    L  =SUMIFS(I:I,C:C,C829,B:B,B829,E:E,"BCG")   <- as written in L829  fmt #,##0
        values: L=487418.12
[830] A="BEN" | C="Benin" | D="Plateau" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.988, G=0.975, H=0.995, I=23664.96
    L  =SUMIFS(I:I,C:C,C830,B:B,B830,E:E,"BCG")   <- as written in L830  fmt #,##0
        values: L=494046.97
[831] A="BEN" | C="Benin" | D="Plateau" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.993, G=0.984, H=0.998, I=24191.53
    L  =SUMIFS(I:I,C:C,C831,B:B,B831,E:E,"BCG")   <- as written in L831  fmt #,##0
        values: L=504603.54
[832] A="BEN" | C="Benin" | D="Plateau" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.995, G=0.987, H=0.999, I=24709.85
    L  =SUMIFS(I:I,C:C,C832,B:B,B832,E:E,"BCG")   <- as written in L832  fmt #,##0
        values: L=515414.91
[833] A="BEN" | C="Benin" | D="Zou" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.905, G=0.825, H=0.958, I=39549.1
    L  =SUMIFS(I:I,C:C,C833,B:B,B833,E:E,"BCG")   <- as written in L833  fmt #,##0
        values: L=481467.21
[834] A="BEN" | C="Benin" | D="Zou" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.91, G=0.815, H=0.97, I=40084.55
    L  =SUMIFS(I:I,C:C,C834,B:B,B834,E:E,"BCG")   <- as written in L834  fmt #,##0
        values: L=487418.12
[835] A="BEN" | C="Benin" | D="Zou" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.994, G=0.982, H=0.998, I=40636.18
    L  =SUMIFS(I:I,C:C,C835,B:B,B835,E:E,"BCG")   <- as written in L835  fmt #,##0
        values: L=494046.97
[836] A="BEN" | C="Benin" | D="Zou" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.996, G=0.988, H=0.999, I=41508.9
    L  =SUMIFS(I:I,C:C,C836,B:B,B836,E:E,"BCG")   <- as written in L836  fmt #,##0
        values: L=504603.54
[837] A="BEN" | C="Benin" | D="Zou" | E="BCG" | J="Benin" | K="Nimroz" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.997, G=0.99, H=0.999, I=42398.25
    L  =SUMIFS(I:I,C:C,C837,B:B,B837,E:E,"BCG")   <- as written in L837  fmt #,##0
        values: L=515414.91
[1018] A="BFA" | C="Burkina Faso" | D="Boucle du Mouhoun" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.965, G=0.937, H=0.983, I=86966.39
    L  =SUMIFS(I:I,C:C,C1018,B:B,B1018,E:E,"BCG")   <- as written in L1018  fmt #,##0
        values: L=920759.47
[1019] A="BFA" | C="Burkina Faso" | D="Boucle du Mouhoun" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.962, G=0.923, H=0.983, I=89114.08
    L  =SUMIFS(I:I,C:C,C1019,B:B,B1019,E:E,"BCG")   <- as written in L1019  fmt #,##0
        values: L=943402.15
[1020] A="BFA" | C="Burkina Faso" | D="Boucle du Mouhoun" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.957, G=0.904, H=0.983, I=91357.27
    L  =SUMIFS(I:I,C:C,C1020,B:B,B1020,E:E,"BCG")   <- as written in L1020  fmt #,##0
        values: L=967051.35
[1021] A="BFA" | C="Burkina Faso" | D="Boucle du Mouhoun" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.961, G=0.913, H=0.987, I=93963.62
    L  =SUMIFS(I:I,C:C,C1021,B:B,B1021,E:E,"BCG")   <- as written in L1021  fmt #,##0
        values: L=994495.08
[1022] A="BFA" | C="Burkina Faso" | D="Boucle du Mouhoun" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.966, G=0.923, H=0.99, I=96569.72
    L  =SUMIFS(I:I,C:C,C1022,B:B,B1022,E:E,"BCG")   <- as written in L1022  fmt #,##0
        values: L=1022077.52
[1023] A="BFA" | C:D="Burkina Faso" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.962, G=0.941, H=0.978
    L  =SUMIFS(I:I,C:C,C1023,B:B,B1023,E:E,"BCG")   <- as written in L1023  fmt #,##0
        values: L=920759.47
    I  EMPTY (no value, no formula)
[1024] A="BFA" | C:D="Burkina Faso" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.962, G=0.901, H=0.984
    L  =SUMIFS(I:I,C:C,C1024,B:B,B1024,E:E,"BCG")   <- as written in L1024  fmt #,##0
        values: L=943402.15
    I  EMPTY (no value, no formula)
[1025] A="BFA" | C:D="Burkina Faso" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.958, G=0.914, H=0.982
    L  =SUMIFS(I:I,C:C,C1025,B:B,B1025,E:E,"BCG")   <- as written in L1025  fmt #,##0
        values: L=967051.35
    I  EMPTY (no value, no formula)
[1026] A="BFA" | C:D="Burkina Faso" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.962, G=0.929, H=0.983
    L  =SUMIFS(I:I,C:C,C1026,B:B,B1026,E:E,"BCG")   <- as written in L1026  fmt #,##0
        values: L=994495.08
    I  EMPTY (no value, no formula)
[1027] A="BFA" | C:D="Burkina Faso" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.967, G=0.936, H=0.987
    L  =SUMIFS(I:I,C:C,C1027,B:B,B1027,E:E,"BCG")   <- as written in L1027  fmt #,##0
        values: L=1022077.52
    I  EMPTY (no value, no formula)
[1028] A="BFA" | C="Burkina Faso" | D="Cascades" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.974, G=0.947, H=0.989, I=37468.52
    L  =SUMIFS(I:I,C:C,C1028,B:B,B1028,E:E,"BCG")   <- as written in L1028  fmt #,##0
        values: L=920759.47
[1029] A="BFA" | C="Burkina Faso" | D="Cascades" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.975, G=0.943, H=0.992, I=38389.14
    L  =SUMIFS(I:I,C:C,C1029,B:B,B1029,E:E,"BCG")   <- as written in L1029  fmt #,##0
        values: L=943402.15
[1030] A="BFA" | C="Burkina Faso" | D="Cascades" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.972, G=0.931, H=0.992, I=39353.03
    L  =SUMIFS(I:I,C:C,C1030,B:B,B1030,E:E,"BCG")   <- as written in L1030  fmt #,##0
        values: L=967051.35
[1031] A="BFA" | C="Burkina Faso" | D="Cascades" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.973, G=0.931, H=0.993, I=40476.05
    L  =SUMIFS(I:I,C:C,C1031,B:B,B1031,E:E,"BCG")   <- as written in L1031  fmt #,##0
        values: L=994495.08
[1032] A="BFA" | C="Burkina Faso" | D="Cascades" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.976, G=0.932, H=0.994, I=41598.66
    L  =SUMIFS(I:I,C:C,C1032,B:B,B1032,E:E,"BCG")   <- as written in L1032  fmt #,##0
        values: L=1022077.52
[1033] A="BFA" | C="Burkina Faso" | D="Centre" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.988, G=0.97, H=0.996, I=99500.85
    L  =SUMIFS(I:I,C:C,C1033,B:B,B1033,E:E,"BCG")   <- as written in L1033  fmt #,##0
        values: L=920759.47
[1034] A="BFA" | C="Burkina Faso" | D="Centre" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.987, G=0.963, H=0.996, I=101676
    L  =SUMIFS(I:I,C:C,C1034,B:B,B1034,E:E,"BCG")   <- as written in L1034  fmt #,##0
        values: L=943402.15
[1035] A="BFA" | C="Burkina Faso" | D="Centre" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.984, G=0.944, H=0.996, I=103953.9
    L  =SUMIFS(I:I,C:C,C1035,B:B,B1035,E:E,"BCG")   <- as written in L1035  fmt #,##0
        values: L=967051.35
[1036] A="BFA" | C="Burkina Faso" | D="Centre" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.984, G=0.946, H=0.998, I=106626.8
    L  =SUMIFS(I:I,C:C,C1036,B:B,B1036,E:E,"BCG")   <- as written in L1036  fmt #,##0
        values: L=994495.08
[1037] A="BFA" | C="Burkina Faso" | D="Centre" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.987, G=0.957, H=0.998, I=109584.1
    L  =SUMIFS(I:I,C:C,C1037,B:B,B1037,E:E,"BCG")   <- as written in L1037  fmt #,##0
        values: L=1022077.52
[1038] A="BFA" | C="Burkina Faso" | D="Centre-Est" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.968, G=0.935, H=0.986, I=77687.7
    L  =SUMIFS(I:I,C:C,C1038,B:B,B1038,E:E,"BCG")   <- as written in L1038  fmt #,##0
        values: L=920759.47
[1039] A="BFA" | C="Burkina Faso" | D="Centre-Est" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.967, G=0.922, H=0.989, I=79654.06
    L  =SUMIFS(I:I,C:C,C1039,B:B,B1039,E:E,"BCG")   <- as written in L1039  fmt #,##0
        values: L=943402.15
[1040] A="BFA" | C="Burkina Faso" | D="Centre-Est" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.963, G=0.908, H=0.989, I=81704.22
    L  =SUMIFS(I:I,C:C,C1040,B:B,B1040,E:E,"BCG")   <- as written in L1040  fmt #,##0
        values: L=967051.35
[1041] A="BFA" | C="Burkina Faso" | D="Centre-Est" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.966, G=0.898, H=0.992, I=84081.86
    L  =SUMIFS(I:I,C:C,C1041,B:B,B1041,E:E,"BCG")   <- as written in L1041  fmt #,##0
        values: L=994495.08
[1042] A="BFA" | C="Burkina Faso" | D="Centre-Est" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.97, G=0.912, H=0.993, I=86413.89
    L  =SUMIFS(I:I,C:C,C1042,B:B,B1042,E:E,"BCG")   <- as written in L1042  fmt #,##0
        values: L=1022077.52
[1043] A="BFA" | C="Burkina Faso" | D="Centre-Nord" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.95, G=0.901, H=0.98, I=93100.52
    L  =SUMIFS(I:I,C:C,C1043,B:B,B1043,E:E,"BCG")   <- as written in L1043  fmt #,##0
        values: L=920759.47
[1044] A="BFA" | C="Burkina Faso" | D="Centre-Nord" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.95, G=0.886, H=0.983, I=95460.19
    L  =SUMIFS(I:I,C:C,C1044,B:B,B1044,E:E,"BCG")   <- as written in L1044  fmt #,##0
        values: L=943402.15
[1045] A="BFA" | C="Burkina Faso" | D="Centre-Nord" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.945, G=0.862, H=0.982, I=97920.32
    L  =SUMIFS(I:I,C:C,C1045,B:B,B1045,E:E,"BCG")   <- as written in L1045  fmt #,##0
        values: L=967051.35
[1046] A="BFA" | C="Burkina Faso" | D="Centre-Nord" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.95, G=0.874, H=0.987, I=100763.1
    L  =SUMIFS(I:I,C:C,C1046,B:B,B1046,E:E,"BCG")   <- as written in L1046  fmt #,##0
        values: L=994495.08
[1047] A="BFA" | C="Burkina Faso" | D="Centre-Nord" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.957, G=0.881, H=0.99, I=103557.8
    L  =SUMIFS(I:I,C:C,C1047,B:B,B1047,E:E,"BCG")   <- as written in L1047  fmt #,##0
        values: L=1022077.52
[1048] A="BFA" | C="Burkina Faso" | D="Centre-Ouest" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.971, G=0.942, H=0.987, I=80524.89
    L  =SUMIFS(I:I,C:C,C1048,B:B,B1048,E:E,"BCG")   <- as written in L1048  fmt #,##0
        values: L=920759.47
[1049] A="BFA" | C="Burkina Faso" | D="Centre-Ouest" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.969, G=0.929, H=0.989, I=82553.03
    L  =SUMIFS(I:I,C:C,C1049,B:B,B1049,E:E,"BCG")   <- as written in L1049  fmt #,##0
        values: L=943402.15
[1050] A="BFA" | C="Burkina Faso" | D="Centre-Ouest" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.964, G=0.908, H=0.988, I=84663.26
    L  =SUMIFS(I:I,C:C,C1050,B:B,B1050,E:E,"BCG")   <- as written in L1050  fmt #,##0
        values: L=967051.35
[1051] A="BFA" | C="Burkina Faso" | D="Centre-Ouest" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.967, G=0.92, H=0.991, I=87101.04
    L  =SUMIFS(I:I,C:C,C1051,B:B,B1051,E:E,"BCG")   <- as written in L1051  fmt #,##0
        values: L=994495.08
[1052] A="BFA" | C="Burkina Faso" | D="Centre-Ouest" | E="BCG" | J="Burkina Faso" | K="Samangan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.972, G=0.925, H=0.993, I=89516.81
    L  =SUMIFS(I:I,C:C,C1052,B:B,B1052,E:E,"BCG")   <- as written in L1052  fmt #,##0
        values: L=1022077.52
[1053] A="BFA" | C="Burkina Faso" | D="Centre-Sud" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.98, G=0.96, H=0.992, I=36413.38
    L  =SUMIFS(I:I,C:C,C1053,B:B,B1053,E:E,"BCG")   <- as written in L1053  fmt #,##0
        values: L=920759.47
[1054] A="BFA" | C="Burkina Faso" | D="Centre-Sud" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.979, G=0.953, H=0.993, I=37305.48
    L  =SUMIFS(I:I,C:C,C1054,B:B,B1054,E:E,"BCG")   <- as written in L1054  fmt #,##0
        values: L=943402.15
[1055] A="BFA" | C="Burkina Faso" | D="Centre-Sud" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.974, G=0.935, H=0.994, I=38231.63
    L  =SUMIFS(I:I,C:C,C1055,B:B,B1055,E:E,"BCG")   <- as written in L1055  fmt #,##0
        values: L=967051.35
[1056] A="BFA" | C="Burkina Faso" | D="Centre-Sud" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.975, G=0.933, H=0.995, I=39304.93
    L  =SUMIFS(I:I,C:C,C1056,B:B,B1056,E:E,"BCG")   <- as written in L1056  fmt #,##0
        values: L=994495.08
[1057] A="BFA" | C="Burkina Faso" | D="Centre-Sud" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.978, G=0.941, H=0.996, I=40395.06
    L  =SUMIFS(I:I,C:C,C1057,B:B,B1057,E:E,"BCG")   <- as written in L1057  fmt #,##0
        values: L=1022077.52
[1058] A="BFA" | C="Burkina Faso" | D="Est" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.93, G=0.866, H=0.97, I=100327.5
    L  =SUMIFS(I:I,C:C,C1058,B:B,B1058,E:E,"BCG")   <- as written in L1058  fmt #,##0
        values: L=920759.47
[1059] A="BFA" | C="Burkina Faso" | D="Est" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.933, G=0.864, H=0.975, I=102911.7
    L  =SUMIFS(I:I,C:C,C1059,B:B,B1059,E:E,"BCG")   <- as written in L1059  fmt #,##0
        values: L=943402.15
[1060] A="BFA" | C="Burkina Faso" | D="Est" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.928, G=0.855, H=0.973, I=105614.6
    L  =SUMIFS(I:I,C:C,C1060,B:B,B1060,E:E,"BCG")   <- as written in L1060  fmt #,##0
        values: L=967051.35
[1061] A="BFA" | C="Burkina Faso" | D="Est" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.937, G=0.855, H=0.979, I=108740.8
    L  =SUMIFS(I:I,C:C,C1061,B:B,B1061,E:E,"BCG")   <- as written in L1061  fmt #,##0
        values: L=994495.08
[1062] A="BFA" | C="Burkina Faso" | D="Est" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.947, G=0.876, H=0.983, I=111756.7
    L  =SUMIFS(I:I,C:C,C1062,B:B,B1062,E:E,"BCG")   <- as written in L1062  fmt #,##0
        values: L=1022077.52
[1063] A="BFA" | C="Burkina Faso" | D="Haut-Bassins" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.974, G=0.946, H=0.989, I=90337.46
    L  =SUMIFS(I:I,C:C,C1063,B:B,B1063,E:E,"BCG")   <- as written in L1063  fmt #,##0
        values: L=920759.47
[1064] A="BFA" | C="Burkina Faso" | D="Haut-Bassins" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.976, G=0.947, H=0.992, I=92473.09
    L  =SUMIFS(I:I,C:C,C1064,B:B,B1064,E:E,"BCG")   <- as written in L1064  fmt #,##0
        values: L=943402.15
[1065] A="BFA" | C="Burkina Faso" | D="Haut-Bassins" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.973, G=0.935, H=0.991, I=94708.98
    L  =SUMIFS(I:I,C:C,C1065,B:B,B1065,E:E,"BCG")   <- as written in L1065  fmt #,##0
        values: L=967051.35
[1066] A="BFA" | C="Burkina Faso" | D="Haut-Bassins" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.974, G=0.932, H=0.993, I=97318.49
    L  =SUMIFS(I:I,C:C,C1066,B:B,B1066,E:E,"BCG")   <- as written in L1066  fmt #,##0
        values: L=994495.08
[1067] A="BFA" | C="Burkina Faso" | D="Haut-Bassins" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.978, G=0.946, H=0.994, I=100017.6
    L  =SUMIFS(I:I,C:C,C1067,B:B,B1067,E:E,"BCG")   <- as written in L1067  fmt #,##0
        values: L=1022077.52
[1068] A="BFA" | C="Burkina Faso" | D="Nord" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.962, G=0.921, H=0.984, I=84254.1
    L  =SUMIFS(I:I,C:C,C1068,B:B,B1068,E:E,"BCG")   <- as written in L1068  fmt #,##0
        values: L=920759.47
[1069] A="BFA" | C="Burkina Faso" | D="Nord" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.961, G=0.913, H=0.986, I=86380.29
    L  =SUMIFS(I:I,C:C,C1069,B:B,B1069,E:E,"BCG")   <- as written in L1069  fmt #,##0
        values: L=943402.15
[1070] A="BFA" | C="Burkina Faso" | D="Nord" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.956, G=0.886, H=0.986, I=88595.69
    L  =SUMIFS(I:I,C:C,C1070,B:B,B1070,E:E,"BCG")   <- as written in L1070  fmt #,##0
        values: L=967051.35
[1071] A="BFA" | C="Burkina Faso" | D="Nord" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.959, G=0.898, H=0.989, I=91155.76
    L  =SUMIFS(I:I,C:C,C1071,B:B,B1071,E:E,"BCG")   <- as written in L1071  fmt #,##0
        values: L=994495.08
[1072] A="BFA" | C="Burkina Faso" | D="Nord" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.964, G=0.901, H=0.991, I=93683.98
    L  =SUMIFS(I:I,C:C,C1072,B:B,B1072,E:E,"BCG")   <- as written in L1072  fmt #,##0
        values: L=1022077.52
[1073] A="BFA" | C="Burkina Faso" | D="Plateau-Central" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.977, G=0.953, H=0.991, I=46991.51
    L  =SUMIFS(I:I,C:C,C1073,B:B,B1073,E:E,"BCG")   <- as written in L1073  fmt #,##0
        values: L=920759.47
[1074] A="BFA" | C="Burkina Faso" | D="Plateau-Central" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.975, G=0.939, H=0.992, I=48169.45
    L  =SUMIFS(I:I,C:C,C1074,B:B,B1074,E:E,"BCG")   <- as written in L1074  fmt #,##0
        values: L=943402.15
[1075] A="BFA" | C="Burkina Faso" | D="Plateau-Central" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.971, G=0.917, H=0.992, I=49394.13
    L  =SUMIFS(I:I,C:C,C1075,B:B,B1075,E:E,"BCG")   <- as written in L1075  fmt #,##0
        values: L=967051.35
[1076] A="BFA" | C="Burkina Faso" | D="Plateau-Central" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.972, G=0.921, H=0.993, I=50807.56
    L  =SUMIFS(I:I,C:C,C1076,B:B,B1076,E:E,"BCG")   <- as written in L1076  fmt #,##0
        values: L=994495.08
[1077] A="BFA" | C="Burkina Faso" | D="Plateau-Central" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.976, G=0.935, H=0.995, I=52216.72
    L  =SUMIFS(I:I,C:C,C1077,B:B,B1077,E:E,"BCG")   <- as written in L1077  fmt #,##0
        values: L=1022077.52
[1078] A="BFA" | C="Burkina Faso" | D="Sahel" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.88, G=0.772, H=0.943, I=49689.29
    L  =SUMIFS(I:I,C:C,C1078,B:B,B1078,E:E,"BCG")   <- as written in L1078  fmt #,##0
        values: L=920759.47
[1079] A="BFA" | C="Burkina Faso" | D="Sahel" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.89, G=0.785, H=0.951, I=50915.17
    L  =SUMIFS(I:I,C:C,C1079,B:B,B1079,E:E,"BCG")   <- as written in L1079  fmt #,##0
        values: L=943402.15
[1080] A="BFA" | C="Burkina Faso" | D="Sahel" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.887, G=0.759, H=0.953, I=52208.92
    L  =SUMIFS(I:I,C:C,C1080,B:B,B1080,E:E,"BCG")   <- as written in L1080  fmt #,##0
        values: L=967051.35
[1081] A="BFA" | C="Burkina Faso" | D="Sahel" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.901, G=0.772, H=0.962, I=53708.39
    L  =SUMIFS(I:I,C:C,C1081,B:B,B1081,E:E,"BCG")   <- as written in L1081  fmt #,##0
        values: L=994495.08
[1082] A="BFA" | C="Burkina Faso" | D="Sahel" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.917, G=0.802, H=0.973, I=55198
    L  =SUMIFS(I:I,C:C,C1082,B:B,B1082,E:E,"BCG")   <- as written in L1082  fmt #,##0
        values: L=1022077.52
[1083] A="BFA" | C="Burkina Faso" | D="Sud-Ouest" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.975, G=0.951, H=0.989, I=37497.36
    L  =SUMIFS(I:I,C:C,C1083,B:B,B1083,E:E,"BCG")   <- as written in L1083  fmt #,##0
        values: L=920759.47
[1084] A="BFA" | C="Burkina Faso" | D="Sud-Ouest" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.974, G=0.941, H=0.992, I=38400.47
    L  =SUMIFS(I:I,C:C,C1084,B:B,B1084,E:E,"BCG")   <- as written in L1084  fmt #,##0
        values: L=943402.15
[1085] A="BFA" | C="Burkina Faso" | D="Sud-Ouest" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.97, G=0.925, H=0.991, I=39345.4
    L  =SUMIFS(I:I,C:C,C1085,B:B,B1085,E:E,"BCG")   <- as written in L1085  fmt #,##0
        values: L=967051.35
[1086] A="BFA" | C="Burkina Faso" | D="Sud-Ouest" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.972, G=0.93, H=0.991, I=40446.68
    L  =SUMIFS(I:I,C:C,C1086,B:B,B1086,E:E,"BCG")   <- as written in L1086  fmt #,##0
        values: L=994495.08
[1087] A="BFA" | C="Burkina Faso" | D="Sud-Ouest" | E="BCG" | J="Burkina Faso" | K="Sar-e-Pul" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.975, G=0.929, H=0.994, I=41568.48
    L  =SUMIFS(I:I,C:C,C1087,B:B,B1087,E:E,"BCG")   <- as written in L1087  fmt #,##0
        values: L=1022077.52
[1088] A="BDI" | C="Burundi" | D="Bubanza" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.912, G=0.855, H=0.953, I=19804.3
    L  =SUMIFS(I:I,C:C,C1088,B:B,B1088,E:E,"BCG")   <- as written in L1088  fmt #,##0
        values: L=415905.56
[1089] A="BDI" | C="Burundi" | D="Bubanza" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.906, G=0.836, H=0.951, I=19872.73
    L  =SUMIFS(I:I,C:C,C1089,B:B,B1089,E:E,"BCG")   <- as written in L1089  fmt #,##0
        values: L=418229.45
[1090] A="BDI" | C="Burundi" | D="Bubanza" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.878, G=0.758, H=0.952, I=19945.75
    L  =SUMIFS(I:I,C:C,C1090,B:B,B1090,E:E,"BCG")   <- as written in L1090  fmt #,##0
        values: L=420910.16
[1091] A="BDI" | C="Burundi" | D="Bubanza" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.883, G=0.743, H=0.959, I=20077.1
    L  =SUMIFS(I:I,C:C,C1091,B:B,B1091,E:E,"BCG")   <- as written in L1091  fmt #,##0
        values: L=425019.21
[1092] A="BDI" | C="Burundi" | D="Bubanza" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.877, G=0.719, H=0.966, I=20301.17
    L  =SUMIFS(I:I,C:C,C1092,B:B,B1092,E:E,"BCG")   <- as written in L1092  fmt #,##0
        values: L=429762.52
[1093] A="BDI" | C="Burundi" | D="Bujumbura Mairie" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.931, G=0.88, H=0.966, I=24014.27
    L  =SUMIFS(I:I,C:C,C1093,B:B,B1093,E:E,"BCG")   <- as written in L1093  fmt #,##0
        values: L=415905.56
[1094] A="BDI" | C="Burundi" | D="Bujumbura Mairie" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.924, G=0.862, H=0.961, I=24570.96
    L  =SUMIFS(I:I,C:C,C1094,B:B,B1094,E:E,"BCG")   <- as written in L1094  fmt #,##0
        values: L=418229.45
[1095] A="BDI" | C="Burundi" | D="Bujumbura Mairie" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.9, G=0.787, H=0.965, I=25144.5
    L  =SUMIFS(I:I,C:C,C1095,B:B,B1095,E:E,"BCG")   <- as written in L1095  fmt #,##0
        values: L=420910.16
[1096] A="BDI" | C="Burundi" | D="Bujumbura Mairie" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.904, G=0.773, H=0.971, I=25809.04
    L  =SUMIFS(I:I,C:C,C1096,B:B,B1096,E:E,"BCG")   <- as written in L1096  fmt #,##0
        values: L=425019.21
[1097] A="BDI" | C="Burundi" | D="Bujumbura Mairie" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.899, G=0.772, H=0.975, I=26097.08
    L  =SUMIFS(I:I,C:C,C1097,B:B,B1097,E:E,"BCG")   <- as written in L1097  fmt #,##0
        values: L=429762.52
[1098] A="BDI" | C="Burundi" | D="Bujumbura Rural" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.896, G=0.833, H=0.95, I=32529.81
    L  =SUMIFS(I:I,C:C,C1098,B:B,B1098,E:E,"BCG")   <- as written in L1098  fmt #,##0
        values: L=415905.56
[1099] A="BDI" | C="Burundi" | D="Bujumbura Rural" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.889, G=0.811, H=0.944, I=32895.44
    L  =SUMIFS(I:I,C:C,C1099,B:B,B1099,E:E,"BCG")   <- as written in L1099  fmt #,##0
        values: L=418229.45
[1100] A="BDI" | C="Burundi" | D="Bujumbura Rural" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.858, G=0.722, H=0.943, I=33302.34
    L  =SUMIFS(I:I,C:C,C1100,B:B,B1100,E:E,"BCG")   <- as written in L1100  fmt #,##0
        values: L=420910.16
[1101] A="BDI" | C="Burundi" | D="Bujumbura Rural" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.864, G=0.713, H=0.954, I=33831.54
    L  =SUMIFS(I:I,C:C,C1101,B:B,B1101,E:E,"BCG")   <- as written in L1101  fmt #,##0
        values: L=425019.21
[1102] A="BDI" | C="Burundi" | D="Bujumbura Rural" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.86, G=0.697, H=0.96, I=34209.11
    L  =SUMIFS(I:I,C:C,C1102,B:B,B1102,E:E,"BCG")   <- as written in L1102  fmt #,##0
        values: L=429762.52
[1103] A="BDI" | C:D="Burundi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.88, G=0.851, H=0.903
    L  =SUMIFS(I:I,C:C,C1103,B:B,B1103,E:E,"BCG")   <- as written in L1103  fmt #,##0
        values: L=415905.56
    I  EMPTY (no value, no formula)
[1104] A="BDI" | C:D="Burundi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.875, G=0.841, H=0.9
    L  =SUMIFS(I:I,C:C,C1104,B:B,B1104,E:E,"BCG")   <- as written in L1104  fmt #,##0
        values: L=418229.45
    I  EMPTY (no value, no formula)
[1105] A="BDI" | C:D="Burundi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.843, G=0.793, H=0.877
    L  =SUMIFS(I:I,C:C,C1105,B:B,B1105,E:E,"BCG")   <- as written in L1105  fmt #,##0
        values: L=420910.16
    I  EMPTY (no value, no formula)
[1106] A="BDI" | C:D="Burundi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.848, G=0.798, H=0.885
    L  =SUMIFS(I:I,C:C,C1106,B:B,B1106,E:E,"BCG")   <- as written in L1106  fmt #,##0
        values: L=425019.21
    I  EMPTY (no value, no formula)
[1107] A="BDI" | C:D="Burundi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.842, G=0.782, H=0.885
    L  =SUMIFS(I:I,C:C,C1107,B:B,B1107,E:E,"BCG")   <- as written in L1107  fmt #,##0
        values: L=429762.52
    I  EMPTY (no value, no formula)
[1108] A="BDI" | C="Burundi" | D="Bururi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.799, G=0.643, H=0.908, I=27566.4
    L  =SUMIFS(I:I,C:C,C1108,B:B,B1108,E:E,"BCG")   <- as written in L1108  fmt #,##0
        values: L=415905.56
[1109] A="BDI" | C="Burundi" | D="Bururi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.807, G=0.655, H=0.912, I=27695.09
    L  =SUMIFS(I:I,C:C,C1109,B:B,B1109,E:E,"BCG")   <- as written in L1109  fmt #,##0
        values: L=418229.45
[1110] A="BDI" | C="Burundi" | D="Bururi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.77, G=0.575, H=0.914, I=27853.57
    L  =SUMIFS(I:I,C:C,C1110,B:B,B1110,E:E,"BCG")   <- as written in L1110  fmt #,##0
        values: L=420910.16
[1111] A="BDI" | C="Burundi" | D="Bururi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.785, G=0.549, H=0.941, I=28115.34
    L  =SUMIFS(I:I,C:C,C1111,B:B,B1111,E:E,"BCG")   <- as written in L1111  fmt #,##0
        values: L=425019.21
[1112] A="BDI" | C="Burundi" | D="Bururi" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.786, G=0.496, H=0.939, I=28429.11
    L  =SUMIFS(I:I,C:C,C1112,B:B,B1112,E:E,"BCG")   <- as written in L1112  fmt #,##0
        values: L=429762.52
[1113] A="BDI" | C="Burundi" | D="Cankuzo" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.858, G=0.7, H=0.954, I=12399.87
    L  =SUMIFS(I:I,C:C,C1113,B:B,B1113,E:E,"BCG")   <- as written in L1113  fmt #,##0
        values: L=415905.56
[1114] A="BDI" | C="Burundi" | D="Cankuzo" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.85, G=0.655, H=0.957, I=12476.15
    L  =SUMIFS(I:I,C:C,C1114,B:B,B1114,E:E,"BCG")   <- as written in L1114  fmt #,##0
        values: L=418229.45
[1115] A="BDI" | C="Burundi" | D="Cankuzo" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.811, G=0.56, H=0.953, I=12563.06
    L  =SUMIFS(I:I,C:C,C1115,B:B,B1115,E:E,"BCG")   <- as written in L1115  fmt #,##0
        values: L=420910.16
[1116] A="BDI" | C="Burundi" | D="Cankuzo" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.815, G=0.546, H=0.949, I=12689.47
    L  =SUMIFS(I:I,C:C,C1116,B:B,B1116,E:E,"BCG")   <- as written in L1116  fmt #,##0
        values: L=425019.21
[1117] A="BDI" | C="Burundi" | D="Cankuzo" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.808, G=0.54, H=0.956, I=12831.09
    L  =SUMIFS(I:I,C:C,C1117,B:B,B1117,E:E,"BCG")   <- as written in L1117  fmt #,##0
        values: L=429762.52
[1118] A="BDI" | C="Burundi" | D="Cibitoke" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.909, G=0.859, H=0.944, I=27695.37
    L  =SUMIFS(I:I,C:C,C1118,B:B,B1118,E:E,"BCG")   <- as written in L1118  fmt #,##0
        values: L=415905.56
[1119] A="BDI" | C="Burundi" | D="Cibitoke" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.916, G=0.867, H=0.949, I=27866.35
    L  =SUMIFS(I:I,C:C,C1119,B:B,B1119,E:E,"BCG")   <- as written in L1119  fmt #,##0
        values: L=418229.45
[1120] A="BDI" | C="Burundi" | D="Cibitoke" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.894, G=0.792, H=0.954, I=28055.88
    L  =SUMIFS(I:I,C:C,C1120,B:B,B1120,E:E,"BCG")   <- as written in L1120  fmt #,##0
        values: L=420910.16
[1121] A="BDI" | C="Burundi" | D="Cibitoke" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.897, G=0.783, H=0.961, I=28326.51
    L  =SUMIFS(I:I,C:C,C1121,B:B,B1121,E:E,"BCG")   <- as written in L1121  fmt #,##0
        values: L=425019.21
[1122] A="BDI" | C="Burundi" | D="Cibitoke" | E="BCG" | J="Burundi" | K="Takhar" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.889, G=0.743, H=0.967, I=28642.64
    L  =SUMIFS(I:I,C:C,C1122,B:B,B1122,E:E,"BCG")   <- as written in L1122  fmt #,##0
        values: L=429762.52
[1123] A="BDI" | C="Burundi" | D="Gitega" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.875, G=0.717, H=0.962, I=29372.66
    L  =SUMIFS(I:I,C:C,C1123,B:B,B1123,E:E,"BCG")   <- as written in L1123  fmt #,##0
        values: L=415905.56
[1124] A="BDI" | C="Burundi" | D="Gitega" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.865, G=0.694, H=0.965, I=29249.53
    L  =SUMIFS(I:I,C:C,C1124,B:B,B1124,E:E,"BCG")   <- as written in L1124  fmt #,##0
        values: L=418229.45
[1125] A="BDI" | C="Burundi" | D="Gitega" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.833, G=0.646, H=0.955, I=29145.63
    L  =SUMIFS(I:I,C:C,C1125,B:B,B1125,E:E,"BCG")   <- as written in L1125  fmt #,##0
        values: L=420910.16
[1126] A="BDI" | C="Burundi" | D="Gitega" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.837, G=0.595, H=0.96, I=29146.6
    L  =SUMIFS(I:I,C:C,C1126,B:B,B1126,E:E,"BCG")   <- as written in L1126  fmt #,##0
        values: L=425019.21
[1127] A="BDI" | C="Burundi" | D="Gitega" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.835, G=0.602, H=0.958, I=29471.88
    L  =SUMIFS(I:I,C:C,C1127,B:B,B1127,E:E,"BCG")   <- as written in L1127  fmt #,##0
        values: L=429762.52
[1128] A="BDI" | C="Burundi" | D="Karuzi" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.882, G=0.716, H=0.968, I=22660.06
    L  =SUMIFS(I:I,C:C,C1128,B:B,B1128,E:E,"BCG")   <- as written in L1128  fmt #,##0
        values: L=415905.56
[1129] A="BDI" | C="Burundi" | D="Karuzi" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.871, G=0.698, H=0.97, I=22641.93
    L  =SUMIFS(I:I,C:C,C1129,B:B,B1129,E:E,"BCG")   <- as written in L1129  fmt #,##0
        values: L=418229.45
[1130] A="BDI" | C="Burundi" | D="Karuzi" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.836, G=0.615, H=0.963, I=22633.12
    L  =SUMIFS(I:I,C:C,C1130,B:B,B1130,E:E,"BCG")   <- as written in L1130  fmt #,##0
        values: L=420910.16
[1131] A="BDI" | C="Burundi" | D="Karuzi" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.839, G=0.577, H=0.963, I=22691.3
    L  =SUMIFS(I:I,C:C,C1131,B:B,B1131,E:E,"BCG")   <- as written in L1131  fmt #,##0
        values: L=425019.21
[1132] A="BDI" | C="Burundi" | D="Karuzi" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.834, G=0.571, H=0.964, I=22944.54
    L  =SUMIFS(I:I,C:C,C1132,B:B,B1132,E:E,"BCG")   <- as written in L1132  fmt #,##0
        values: L=429762.52
[1133] A="BDI" | C="Burundi" | D="Kayanza" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.919, G=0.82, H=0.973, I=25538.38
    L  =SUMIFS(I:I,C:C,C1133,B:B,B1133,E:E,"BCG")   <- as written in L1133  fmt #,##0
        values: L=415905.56
[1134] A="BDI" | C="Burundi" | D="Kayanza" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.912, G=0.794, H=0.973, I=25498.71
    L  =SUMIFS(I:I,C:C,C1134,B:B,B1134,E:E,"BCG")   <- as written in L1134  fmt #,##0
        values: L=418229.45
[1135] A="BDI" | C="Burundi" | D="Kayanza" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.885, G=0.714, H=0.968, I=25483.14
    L  =SUMIFS(I:I,C:C,C1135,B:B,B1135,E:E,"BCG")   <- as written in L1135  fmt #,##0
        values: L=420910.16
[1136] A="BDI" | C="Burundi" | D="Kayanza" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.89, G=0.734, H=0.969, I=25560.23
    L  =SUMIFS(I:I,C:C,C1136,B:B,B1136,E:E,"BCG")   <- as written in L1136  fmt #,##0
        values: L=425019.21
[1137] A="BDI" | C="Burundi" | D="Kayanza" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.883, G=0.702, H=0.971, I=25845.48
    L  =SUMIFS(I:I,C:C,C1137,B:B,B1137,E:E,"BCG")   <- as written in L1137  fmt #,##0
        values: L=429762.52
[1138] A="BDI" | C="Burundi" | D="Kirundo" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.885, G=0.748, H=0.963, I=35466.77
    L  =SUMIFS(I:I,C:C,C1138,B:B,B1138,E:E,"BCG")   <- as written in L1138  fmt #,##0
        values: L=415905.56
[1139] A="BDI" | C="Burundi" | D="Kirundo" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.881, G=0.73, H=0.965, I=35631.02
    L  =SUMIFS(I:I,C:C,C1139,B:B,B1139,E:E,"BCG")   <- as written in L1139  fmt #,##0
        values: L=418229.45
[1140] A="BDI" | C="Burundi" | D="Kirundo" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.844, G=0.642, H=0.953, I=35817.16
    L  =SUMIFS(I:I,C:C,C1140,B:B,B1140,E:E,"BCG")   <- as written in L1140  fmt #,##0
        values: L=420910.16
[1141] A="BDI" | C="Burundi" | D="Kirundo" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.845, G=0.663, H=0.95, I=36109.94
    L  =SUMIFS(I:I,C:C,C1141,B:B,B1141,E:E,"BCG")   <- as written in L1141  fmt #,##0
        values: L=425019.21
[1142] A="BDI" | C="Burundi" | D="Kirundo" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.833, G=0.62, H=0.954, I=36512.93
    L  =SUMIFS(I:I,C:C,C1142,B:B,B1142,E:E,"BCG")   <- as written in L1142  fmt #,##0
        values: L=429762.52
[1143] A="BDI" | C="Burundi" | D="Makamba" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.82, G=0.657, H=0.923, I=26333.25
    L  =SUMIFS(I:I,C:C,C1143,B:B,B1143,E:E,"BCG")   <- as written in L1143  fmt #,##0
        values: L=415905.56
[1144] A="BDI" | C="Burundi" | D="Makamba" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.827, G=0.651, H=0.933, I=26658.87
    L  =SUMIFS(I:I,C:C,C1144,B:B,B1144,E:E,"BCG")   <- as written in L1144  fmt #,##0
        values: L=418229.45
[1145] A="BDI" | C="Burundi" | D="Makamba" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.79, G=0.574, H=0.934, I=27018.32
    L  =SUMIFS(I:I,C:C,C1145,B:B,B1145,E:E,"BCG")   <- as written in L1145  fmt #,##0
        values: L=420910.16
[1146] A="BDI" | C="Burundi" | D="Makamba" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.801, G=0.554, H=0.943, I=27471.76
    L  =SUMIFS(I:I,C:C,C1146,B:B,B1146,E:E,"BCG")   <- as written in L1146  fmt #,##0
        values: L=425019.21
[1147] A="BDI" | C="Burundi" | D="Makamba" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.798, G=0.533, H=0.941, I=27778.35
    L  =SUMIFS(I:I,C:C,C1147,B:B,B1147,E:E,"BCG")   <- as written in L1147  fmt #,##0
        values: L=429762.52
[1148] A="BDI" | C="Burundi" | D="Muramvya" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.908, G=0.804, H=0.968, I=12208.35
    L  =SUMIFS(I:I,C:C,C1148,B:B,B1148,E:E,"BCG")   <- as written in L1148  fmt #,##0
        values: L=415905.56
[1149] A="BDI" | C="Burundi" | D="Muramvya" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.897, G=0.778, H=0.967, I=12153.46
    L  =SUMIFS(I:I,C:C,C1149,B:B,B1149,E:E,"BCG")   <- as written in L1149  fmt #,##0
        values: L=418229.45
[1150] A="BDI" | C="Burundi" | D="Muramvya" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.865, G=0.689, H=0.959, I=12106.62
    L  =SUMIFS(I:I,C:C,C1150,B:B,B1150,E:E,"BCG")   <- as written in L1150  fmt #,##0
        values: L=420910.16
[1151] A="BDI" | C="Burundi" | D="Muramvya" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.871, G=0.692, H=0.966, I=12103.57
    L  =SUMIFS(I:I,C:C,C1151,B:B,B1151,E:E,"BCG")   <- as written in L1151  fmt #,##0
        values: L=425019.21
[1152] A="BDI" | C="Burundi" | D="Muramvya" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.866, G=0.687, H=0.966, I=12238.65
    L  =SUMIFS(I:I,C:C,C1152,B:B,B1152,E:E,"BCG")   <- as written in L1152  fmt #,##0
        values: L=429762.52
[1153] A="BDI" | C="Burundi" | D="Muyinga" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.894, G=0.769, H=0.965, I=36244.81
    L  =SUMIFS(I:I,C:C,C1153,B:B,B1153,E:E,"BCG")   <- as written in L1153  fmt #,##0
        values: L=415905.56
[1154] A="BDI" | C="Burundi" | D="Muyinga" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.886, G=0.742, H=0.964, I=36513.6
    L  =SUMIFS(I:I,C:C,C1154,B:B,B1154,E:E,"BCG")   <- as written in L1154  fmt #,##0
        values: L=418229.45
[1155] A="BDI" | C="Burundi" | D="Muyinga" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.849, G=0.662, H=0.952, I=36810.6
    L  =SUMIFS(I:I,C:C,C1155,B:B,B1155,E:E,"BCG")   <- as written in L1155  fmt #,##0
        values: L=420910.16
[1156] A="BDI" | C="Burundi" | D="Muyinga" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.85, G=0.655, H=0.954, I=37224.15
    L  =SUMIFS(I:I,C:C,C1156,B:B,B1156,E:E,"BCG")   <- as written in L1156  fmt #,##0
        values: L=425019.21
[1157] A="BDI" | C="Burundi" | D="Muyinga" | E="BCG" | J="Burundi" | K="Uruzgan" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.839, G=0.604, H=0.96, I=37639.58
    L  =SUMIFS(I:I,C:C,C1157,B:B,B1157,E:E,"BCG")   <- as written in L1157  fmt #,##0
        values: L=429762.52
[1158] A="BDI" | C="Burundi" | D="Mwaro" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.874, G=0.698, H=0.964, I=10656.28
    L  =SUMIFS(I:I,C:C,C1158,B:B,B1158,E:E,"BCG")   <- as written in L1158  fmt #,##0
        values: L=415905.56
[1159] A="BDI" | C="Burundi" | D="Mwaro" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.866, G=0.682, H=0.964, I=10607.3
    L  =SUMIFS(I:I,C:C,C1159,B:B,B1159,E:E,"BCG")   <- as written in L1159  fmt #,##0
        values: L=418229.45
[1160] A="BDI" | C="Burundi" | D="Mwaro" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.832, G=0.618, H=0.955, I=10566.05
    L  =SUMIFS(I:I,C:C,C1160,B:B,B1160,E:E,"BCG")   <- as written in L1160  fmt #,##0
        values: L=420910.16
[1161] A="BDI" | C="Burundi" | D="Mwaro" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.838, G=0.592, H=0.965, I=10563.63
    L  =SUMIFS(I:I,C:C,C1161,B:B,B1161,E:E,"BCG")   <- as written in L1161  fmt #,##0
        values: L=425019.21
[1162] A="BDI" | C="Burundi" | D="Mwaro" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.836, G=0.594, H=0.963, I=10681.53
    L  =SUMIFS(I:I,C:C,C1162,B:B,B1162,E:E,"BCG")   <- as written in L1162  fmt #,##0
        values: L=429762.52
[1163] A="BDI" | C="Burundi" | D="Ngozi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.909, G=0.79, H=0.972, I=30894.94
    L  =SUMIFS(I:I,C:C,C1163,B:B,B1163,E:E,"BCG")   <- as written in L1163  fmt #,##0
        values: L=415905.56
[1164] A="BDI" | C="Burundi" | D="Ngozi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.901, G=0.764, H=0.972, I=30858.73
    L  =SUMIFS(I:I,C:C,C1164,B:B,B1164,E:E,"BCG")   <- as written in L1164  fmt #,##0
        values: L=418229.45
[1165] A="BDI" | C="Burundi" | D="Ngozi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.872, G=0.707, H=0.964, I=30845.81
    L  =SUMIFS(I:I,C:C,C1165,B:B,B1165,E:E,"BCG")   <- as written in L1165  fmt #,##0
        values: L=420910.16
[1166] A="BDI" | C="Burundi" | D="Ngozi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.876, G=0.684, H=0.968, I=30935.92
    L  =SUMIFS(I:I,C:C,C1166,B:B,B1166,E:E,"BCG")   <- as written in L1166  fmt #,##0
        values: L=425019.21
[1167] A="BDI" | C="Burundi" | D="Ngozi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.868, G=0.648, H=0.967, I=31281.17
    L  =SUMIFS(I:I,C:C,C1167,B:B,B1167,E:E,"BCG")   <- as written in L1167  fmt #,##0
        values: L=429762.52
[1168] A="BDI" | C="Burundi" | D="Rutana" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.848, G=0.674, H=0.949, I=19319.34
    L  =SUMIFS(I:I,C:C,C1168,B:B,B1168,E:E,"BCG")   <- as written in L1168  fmt #,##0
        values: L=415905.56
[1169] A="BDI" | C="Burundi" | D="Rutana" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.841, G=0.599, H=0.952, I=19554.64
    L  =SUMIFS(I:I,C:C,C1169,B:B,B1169,E:E,"BCG")   <- as written in L1169  fmt #,##0
        values: L=418229.45
[1170] A="BDI" | C="Burundi" | D="Rutana" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.807, G=0.553, H=0.948, I=19815.59
    L  =SUMIFS(I:I,C:C,C1170,B:B,B1170,E:E,"BCG")   <- as written in L1170  fmt #,##0
        values: L=420910.16
[1171] A="BDI" | C="Burundi" | D="Rutana" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.811, G=0.553, H=0.957, I=20149.37
    L  =SUMIFS(I:I,C:C,C1171,B:B,B1171,E:E,"BCG")   <- as written in L1171  fmt #,##0
        values: L=425019.21
[1172] A="BDI" | C="Burundi" | D="Rutana" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.809, G=0.57, H=0.954, I=20374.24
    L  =SUMIFS(I:I,C:C,C1172,B:B,B1172,E:E,"BCG")   <- as written in L1172  fmt #,##0
        values: L=429762.52
[1173] A="BDI" | C="Burundi" | D="Ruyigi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.838, G=0.653, H=0.949, I=23200.7
    L  =SUMIFS(I:I,C:C,C1173,B:B,B1173,E:E,"BCG")   <- as written in L1173  fmt #,##0
        values: L=415905.56
[1174] A="BDI" | C="Burundi" | D="Ruyigi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.829, G=0.614, H=0.946, I=23484.94
    L  =SUMIFS(I:I,C:C,C1174,B:B,B1174,E:E,"BCG")   <- as written in L1174  fmt #,##0
        values: L=418229.45
[1175] A="BDI" | C="Burundi" | D="Ruyigi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.794, G=0.521, H=0.945, I=23803.02
    L  =SUMIFS(I:I,C:C,C1175,B:B,B1175,E:E,"BCG")   <- as written in L1175  fmt #,##0
        values: L=420910.16
[1176] A="BDI" | C="Burundi" | D="Ruyigi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.8, G=0.515, H=0.953, I=24213.74
    L  =SUMIFS(I:I,C:C,C1176,B:B,B1176,E:E,"BCG")   <- as written in L1176  fmt #,##0
        values: L=425019.21
[1177] A="BDI" | C="Burundi" | D="Ruyigi" | E="BCG" | J="Burundi" | K="Wardak" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.8, G=0.515, H=0.948, I=24483.97
    L  =SUMIFS(I:I,C:C,C1177,B:B,B1177,E:E,"BCG")   <- as written in L1177  fmt #,##0
        values: L=429762.52
[1308] A="CMR" | C="Cameroon" | D="Adamaoua" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2021, F=0.743, G=0.588, H=0.853, I=64336.28
    L  =SUMIFS(I:I,C:C,C1308,B:B,B1308,E:E,"BCG")   <- as written in L1308  fmt #,##0
        values: L=1042819.99
[1309] A="CMR" | C="Cameroon" | D="Adamaoua" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2022, F=0.651, G=0.47, H=0.796, I=64699.06
    L  =SUMIFS(I:I,C:C,C1309,B:B,B1309,E:E,"BCG")   <- as written in L1309  fmt #,##0
        values: L=1048791.28
[1310] A="CMR" | C="Cameroon" | D="Adamaoua" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2023, F=0.858, G=0.731, H=0.94, I=65111.59
    L  =SUMIFS(I:I,C:C,C1310,B:B,B1310,E:E,"BCG")   <- as written in L1310  fmt #,##0
        values: L=1055613.13
[1311] A="CMR" | C="Cameroon" | D="Adamaoua" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2024, F=0.873, G=0.741, H=0.946, I=66229.64
    L  =SUMIFS(I:I,C:C,C1311,B:B,B1311,E:E,"BCG")   <- as written in L1311  fmt #,##0
        values: L=1071439.45
[1312] A="CMR" | C="Cameroon" | D="Adamaoua" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2025, F=0.901, G=0.795, H=0.962, I=67262.69
    L  =SUMIFS(I:I,C:C,C1312,B:B,B1312,E:E,"BCG")   <- as written in L1312  fmt #,##0
        values: L=1088151.8
[1313] A="CMR" | C:D="Cameroon" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:H  entered values: B=2021, F=0.829, G=0.794, H=0.86
    L  =SUMIFS(I:I,C:C,C1313,B:B,B1313,E:E,"BCG")   <- as written in L1313  fmt #,##0
        values: L=1042819.99
    I  EMPTY (no value, no formula)
[1314] A="CMR" | C:D="Cameroon" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:H  entered values: B=2022, F=0.749, G=0.693, H=0.797
    L  =SUMIFS(I:I,C:C,C1314,B:B,B1314,E:E,"BCG")   <- as written in L1314  fmt #,##0
        values: L=1048791.28
    I  EMPTY (no value, no formula)
[1315] A="CMR" | C:D="Cameroon" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:H  entered values: B=2023, F=0.91, G=0.876, H=0.934
    L  =SUMIFS(I:I,C:C,C1315,B:B,B1315,E:E,"BCG")   <- as written in L1315  fmt #,##0
        values: L=1055613.13
    I  EMPTY (no value, no formula)
[1316] A="CMR" | C:D="Cameroon" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:H  entered values: B=2024, F=0.919, G=0.88, H=0.946
    L  =SUMIFS(I:I,C:C,C1316,B:B,B1316,E:E,"BCG")   <- as written in L1316  fmt #,##0
        values: L=1071439.45
    I  EMPTY (no value, no formula)
[1317] A="CMR" | C:D="Cameroon" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:H  entered values: B=2025, F=0.936, G=0.896, H=0.962
    L  =SUMIFS(I:I,C:C,C1317,B:B,B1317,E:E,"BCG")   <- as written in L1317  fmt #,##0
        values: L=1088151.8
    I  EMPTY (no value, no formula)
[1318] A="CMR" | C="Cameroon" | D="Centre" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2021, F=0.884, G=0.729, H=0.96, I=174021.1
    L  =SUMIFS(I:I,C:C,C1318,B:B,B1318,E:E,"BCG")   <- as written in L1318  fmt #,##0
        values: L=1042819.99
[1319] A="CMR" | C="Cameroon" | D="Centre" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2022, F=0.812, G=0.576, H=0.939, I=174989.7
    L  =SUMIFS(I:I,C:C,C1319,B:B,B1319,E:E,"BCG")   <- as written in L1319  fmt #,##0
        values: L=1048791.28
[1320] A="CMR" | C="Cameroon" | D="Centre" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2023, F=0.935, G=0.822, H=0.983, I=176107.7
    L  =SUMIFS(I:I,C:C,C1320,B:B,B1320,E:E,"BCG")   <- as written in L1320  fmt #,##0
        values: L=1055613.13
[1321] A="CMR" | C="Cameroon" | D="Centre" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2024, F=0.94, G=0.823, H=0.986, I=179399
    L  =SUMIFS(I:I,C:C,C1321,B:B,B1321,E:E,"BCG")   <- as written in L1321  fmt #,##0
        values: L=1071439.45
[1322] A="CMR" | C="Cameroon" | D="Centre" | E="BCG" | J="Cameroon" | K="Aïn Defla"
    B,F:I  entered values: B=2025, F=0.955, G=0.864, H=0.99, I=182197.3
    L  =SUMIFS(I:I,C:C,C1322,B:B,B1322,E:E,"BCG")   <- as written in L1322  fmt #,##0
        values: L=1088151.8
[1323] A="CMR" | C="Cameroon" | D="Est" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.726, G=0.581, H=0.84, I=59996.31
    L  =SUMIFS(I:I,C:C,C1323,B:B,B1323,E:E,"BCG")   <- as written in L1323  fmt #,##0
        values: L=1042819.99
[1324] A="CMR" | C="Cameroon" | D="Est" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.629, G=0.445, H=0.771, I=60336.13
    L  =SUMIFS(I:I,C:C,C1324,B:B,B1324,E:E,"BCG")   <- as written in L1324  fmt #,##0
        values: L=1048791.28
[1325] A="CMR" | C="Cameroon" | D="Est" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.827, G=0.692, H=0.913, I=60672.15
    L  =SUMIFS(I:I,C:C,C1325,B:B,B1325,E:E,"BCG")   <- as written in L1325  fmt #,##0
        values: L=1055613.13
[1326] A="CMR" | C="Cameroon" | D="Est" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.843, G=0.713, H=0.925, I=61594.3
    L  =SUMIFS(I:I,C:C,C1326,B:B,B1326,E:E,"BCG")   <- as written in L1326  fmt #,##0
        values: L=1071439.45
[1327] A="CMR" | C="Cameroon" | D="Est" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.877, G=0.779, H=0.95, I=62555.05
    L  =SUMIFS(I:I,C:C,C1327,B:B,B1327,E:E,"BCG")   <- as written in L1327  fmt #,##0
        values: L=1088151.8
[1328] A="CMR" | C="Cameroon" | D="Extrême-Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.778, G=0.641, H=0.889, I=230086.1
    L  =SUMIFS(I:I,C:C,C1328,B:B,B1328,E:E,"BCG")   <- as written in L1328  fmt #,##0
        values: L=1042819.99
[1329] A="CMR" | C="Cameroon" | D="Extrême-Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.687, G=0.506, H=0.832, I=231496.8
    L  =SUMIFS(I:I,C:C,C1329,B:B,B1329,E:E,"BCG")   <- as written in L1329  fmt #,##0
        values: L=1048791.28
[1330] A="CMR" | C="Cameroon" | D="Extrême-Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.889, G=0.766, H=0.954, I=233138.1
    L  =SUMIFS(I:I,C:C,C1330,B:B,B1330,E:E,"BCG")   <- as written in L1330  fmt #,##0
        values: L=1055613.13
[1331] A="CMR" | C="Cameroon" | D="Extrême-Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.899, G=0.786, H=0.958, I=234536.8
    L  =SUMIFS(I:I,C:C,C1331,B:B,B1331,E:E,"BCG")   <- as written in L1331  fmt #,##0
        values: L=1071439.45
[1332] A="CMR" | C="Cameroon" | D="Extrême-Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.918, G=0.824, H=0.967, I=238195.1
    L  =SUMIFS(I:I,C:C,C1332,B:B,B1332,E:E,"BCG")   <- as written in L1332  fmt #,##0
        values: L=1088151.8
[1333] A="CMR" | C="Cameroon" | D="Littoral" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.867, G=0.665, H=0.963, I=129507.5
    L  =SUMIFS(I:I,C:C,C1333,B:B,B1333,E:E,"BCG")   <- as written in L1333  fmt #,##0
        values: L=1042819.99
[1334] A="CMR" | C="Cameroon" | D="Littoral" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.795, G=0.491, H=0.941, I=130228.3
    L  =SUMIFS(I:I,C:C,C1334,B:B,B1334,E:E,"BCG")   <- as written in L1334  fmt #,##0
        values: L=1048791.28
[1335] A="CMR" | C="Cameroon" | D="Littoral" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.932, G=0.794, H=0.987, I=131060.3
    L  =SUMIFS(I:I,C:C,C1335,B:B,B1335,E:E,"BCG")   <- as written in L1335  fmt #,##0
        values: L=1055613.13
[1336] A="CMR" | C="Cameroon" | D="Littoral" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.94, G=0.808, H=0.988, I=133510.2
    L  =SUMIFS(I:I,C:C,C1336,B:B,B1336,E:E,"BCG")   <- as written in L1336  fmt #,##0
        values: L=1071439.45
[1337] A="CMR" | C="Cameroon" | D="Littoral" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.954, G=0.845, H=0.992, I=135592.7
    L  =SUMIFS(I:I,C:C,C1337,B:B,B1337,E:E,"BCG")   <- as written in L1337  fmt #,##0
        values: L=1088151.8
[1338] A="CMR" | C="Cameroon" | D="Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.744, G=0.584, H=0.85, I=150271.2
    L  =SUMIFS(I:I,C:C,C1338,B:B,B1338,E:E,"BCG")   <- as written in L1338  fmt #,##0
        values: L=1042819.99
[1339] A="CMR" | C="Cameroon" | D="Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.646, G=0.466, H=0.796, I=151129.3
    L  =SUMIFS(I:I,C:C,C1339,B:B,B1339,E:E,"BCG")   <- as written in L1339  fmt #,##0
        values: L=1048791.28
[1340] A="CMR" | C="Cameroon" | D="Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.874, G=0.768, H=0.941, I=152106.8
    L  =SUMIFS(I:I,C:C,C1340,B:B,B1340,E:E,"BCG")   <- as written in L1340  fmt #,##0
        values: L=1055613.13
[1341] A="CMR" | C="Cameroon" | D="Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.895, G=0.802, H=0.954, I=154429.8
    L  =SUMIFS(I:I,C:C,C1341,B:B,B1341,E:E,"BCG")   <- as written in L1341  fmt #,##0
        values: L=1071439.45
[1342] A="CMR" | C="Cameroon" | D="Nord" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.916, G=0.807, H=0.967, I=156838.6
    L  =SUMIFS(I:I,C:C,C1342,B:B,B1342,E:E,"BCG")   <- as written in L1342  fmt #,##0
        values: L=1088151.8
[1343] A="CMR" | C="Cameroon" | D="Nord-Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.918, G=0.825, H=0.971, I=49428.63
    L  =SUMIFS(I:I,C:C,C1343,B:B,B1343,E:E,"BCG")   <- as written in L1343  fmt #,##0
        values: L=1042819.99
[1344] A="CMR" | C="Cameroon" | D="Nord-Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.861, G=0.698, H=0.954, I=49708.21
    L  =SUMIFS(I:I,C:C,C1344,B:B,B1344,E:E,"BCG")   <- as written in L1344  fmt #,##0
        values: L=1048791.28
[1345] A="CMR" | C="Cameroon" | D="Nord-Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.956, G=0.89, H=0.988, I=50025.73
    L  =SUMIFS(I:I,C:C,C1345,B:B,B1345,E:E,"BCG")   <- as written in L1345  fmt #,##0
        values: L=1055613.13
[1346] A="CMR" | C="Cameroon" | D="Nord-Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.959, G=0.896, H=0.99, I=50892.6
    L  =SUMIFS(I:I,C:C,C1346,B:B,B1346,E:E,"BCG")   <- as written in L1346  fmt #,##0
        values: L=1071439.45
[1347] A="CMR" | C="Cameroon" | D="Nord-Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.967, G=0.915, H=0.992, I=51686.42
    L  =SUMIFS(I:I,C:C,C1347,B:B,B1347,E:E,"BCG")   <- as written in L1347  fmt #,##0
        values: L=1088151.8
[1348] A="CMR" | C="Cameroon" | D="Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2021, F=0.898, G=0.753, H=0.972, I=95389.52
    L  =SUMIFS(I:I,C:C,C1348,B:B,B1348,E:E,"BCG")   <- as written in L1348  fmt #,##0
        values: L=1042819.99
[1349] A="CMR" | C="Cameroon" | D="Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2022, F=0.83, G=0.619, H=0.951, I=95920.45
    L  =SUMIFS(I:I,C:C,C1349,B:B,B1349,E:E,"BCG")   <- as written in L1349  fmt #,##0
        values: L=1048791.28
[1350] A="CMR" | C="Cameroon" | D="Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2023, F=0.946, G=0.859, H=0.989, I=96533.27
    L  =SUMIFS(I:I,C:C,C1350,B:B,B1350,E:E,"BCG")   <- as written in L1350  fmt #,##0
        values: L=1055613.13
[1351] A="CMR" | C="Cameroon" | D="Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2024, F=0.95, G=0.861, H=0.99, I=98336.44
    L  =SUMIFS(I:I,C:C,C1351,B:B,B1351,E:E,"BCG")   <- as written in L1351  fmt #,##0
        values: L=1071439.45
[1352] A="CMR" | C="Cameroon" | D="Ouest" | E="BCG" | J="Cameroon" | K="Aïn Témouchent"
    B,F:I  entered values: B=2025, F=0.96, G=0.881, H=0.993, I=99870.29
    L  =SUMIFS(I:I,C:C,C1352,B:B,B1352,E:E,"BCG")   <- as written in L1352  fmt #,##0
        values: L=1088151.8
[1353] A="CMR" | C="Cameroon" | D="Sud" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2021, F=0.82, G=0.676, H=0.919, I=37085
    L  =SUMIFS(I:I,C:C,C1353,B:B,B1353,E:E,"BCG")   <- as written in L1353  fmt #,##0
        values: L=1042819.99
[1354] A="CMR" | C="Cameroon" | D="Sud" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2022, F=0.739, G=0.546, H=0.873, I=37290.08
    L  =SUMIFS(I:I,C:C,C1354,B:B,B1354,E:E,"BCG")   <- as written in L1354  fmt #,##0
        values: L=1048791.28
[1355] A="CMR" | C="Cameroon" | D="Sud" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2023, F=0.895, G=0.795, H=0.957, I=37525.69
    L  =SUMIFS(I:I,C:C,C1355,B:B,B1355,E:E,"BCG")   <- as written in L1355  fmt #,##0
        values: L=1055613.13
[1356] A="CMR" | C="Cameroon" | D="Sud" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2024, F=0.905, G=0.811, H=0.964, I=38157.51
    L  =SUMIFS(I:I,C:C,C1356,B:B,B1356,E:E,"BCG")   <- as written in L1356  fmt #,##0
        values: L=1071439.45
[1357] A="CMR" | C="Cameroon" | D="Sud" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2025, F=0.926, G=0.846, H=0.976, I=38752.69
    L  =SUMIFS(I:I,C:C,C1357,B:B,B1357,E:E,"BCG")   <- as written in L1357  fmt #,##0
        values: L=1088151.8
[1358] A="CMR" | C="Cameroon" | D="Sud-Ouest" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2021, F=0.897, G=0.766, H=0.966, I=52698.35
    L  =SUMIFS(I:I,C:C,C1358,B:B,B1358,E:E,"BCG")   <- as written in L1358  fmt #,##0
        values: L=1042819.99
[1359] A="CMR" | C="Cameroon" | D="Sud-Ouest" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2022, F=0.836, G=0.636, H=0.948, I=52993.25
    L  =SUMIFS(I:I,C:C,C1359,B:B,B1359,E:E,"BCG")   <- as written in L1359  fmt #,##0
        values: L=1048791.28
[1360] A="CMR" | C="Cameroon" | D="Sud-Ouest" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2023, F=0.944, G=0.859, H=0.984, I=53331.8
    L  =SUMIFS(I:I,C:C,C1360,B:B,B1360,E:E,"BCG")   <- as written in L1360  fmt #,##0
        values: L=1055613.13
[1361] A="CMR" | C="Cameroon" | D="Sud-Ouest" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2024, F=0.948, G=0.864, H=0.986, I=54353.16
    L  =SUMIFS(I:I,C:C,C1361,B:B,B1361,E:E,"BCG")   <- as written in L1361  fmt #,##0
        values: L=1071439.45
[1362] A="CMR" | C="Cameroon" | D="Sud-Ouest" | E="BCG" | J="Cameroon" | K="Alger"
    B,F:I  entered values: B=2025, F=0.96, G=0.899, H=0.99, I=55200.96
    L  =SUMIFS(I:I,C:C,C1362,B:B,B1362,E:E,"BCG")   <- as written in L1362  fmt #,##0
        values: L=1088151.8
[1483] A="CAF" | C="Central African Republic" | D="Bamingui-Bangoran" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2021, F=0.52, G=0.311, H=0.717, I=3857.02
    L  =SUMIFS(I:I,C:C,C1483,B:B,B1483,E:E,"BCG")   <- as written in L1483  fmt #,##0
        values: L=250984.74
[1484] A="CAF" | C="Central African Republic" | D="Bamingui-Bangoran" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2022, F=0.471, G=0.269, H=0.68, I=3910.62
    L  =SUMIFS(I:I,C:C,C1484,B:B,B1484,E:E,"BCG")   <- as written in L1484  fmt #,##0
        values: L=253778.67
[1485] A="CAF" | C="Central African Republic" | D="Bamingui-Bangoran" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2023, F=0.509, G=0.291, H=0.71, I=4022.33
    L  =SUMIFS(I:I,C:C,C1485,B:B,B1485,E:E,"BCG")   <- as written in L1485  fmt #,##0
        values: L=257523.15
[1486] A="CAF" | C="Central African Republic" | D="Bamingui-Bangoran" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2024, F=0.495, G=0.275, H=0.7, I=4130.32
    L  =SUMIFS(I:I,C:C,C1486,B:B,B1486,E:E,"BCG")   <- as written in L1486  fmt #,##0
        values: L=266417.28
[1487] A="CAF" | C="Central African Republic" | D="Bamingui-Bangoran" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2025, F=0.557, G=0.335, H=0.759, I=4299.63
    L  =SUMIFS(I:I,C:C,C1487,B:B,B1487,E:E,"BCG")   <- as written in L1487  fmt #,##0
        values: L=277338.26
[1488] A="CAF" | C="Central African Republic" | D="Bangui" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2021, F=0.544, G=0.402, H=0.682, I=22614.73
    L  =SUMIFS(I:I,C:C,C1488,B:B,B1488,E:E,"BCG")   <- as written in L1488  fmt #,##0
        values: L=250984.74
[1489] A="CAF" | C="Central African Republic" | D="Bangui" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2022, F=0.777, G=0.642, H=0.872, I=22881.07
    L  =SUMIFS(I:I,C:C,C1489,B:B,B1489,E:E,"BCG")   <- as written in L1489  fmt #,##0
        values: L=253778.67
[1490] A="CAF" | C="Central African Republic" | D="Bangui" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2023, F=0.775, G=0.557, H=0.929, I=23292.74
    L  =SUMIFS(I:I,C:C,C1490,B:B,B1490,E:E,"BCG")   <- as written in L1490  fmt #,##0
        values: L=257523.15
[1491] A="CAF" | C="Central African Republic" | D="Bangui" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2024, F=0.744, G=0.425, H=0.934, I=24034.72
    L  =SUMIFS(I:I,C:C,C1491,B:B,B1491,E:E,"BCG")   <- as written in L1491  fmt #,##0
        values: L=266417.28
[1492] A="CAF" | C="Central African Republic" | D="Bangui" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2025, F=0.775, G=0.477, H=0.956, I=25019.95
    L  =SUMIFS(I:I,C:C,C1492,B:B,B1492,E:E,"BCG")   <- as written in L1492  fmt #,##0
        values: L=277338.26
[1493] A="CAF" | C="Central African Republic" | D="Basse-Kotto" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2021, F=0.618, G=0.442, H=0.768, I=15784.54
    L  =SUMIFS(I:I,C:C,C1493,B:B,B1493,E:E,"BCG")   <- as written in L1493  fmt #,##0
        values: L=250984.74
[1494] A="CAF" | C="Central African Republic" | D="Basse-Kotto" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2022, F=0.674, G=0.511, H=0.824, I=15969.8
    L  =SUMIFS(I:I,C:C,C1494,B:B,B1494,E:E,"BCG")   <- as written in L1494  fmt #,##0
        values: L=253778.67
[1495] A="CAF" | C="Central African Republic" | D="Basse-Kotto" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2023, F=0.667, G=0.481, H=0.841, I=16248.84
    L  =SUMIFS(I:I,C:C,C1495,B:B,B1495,E:E,"BCG")   <- as written in L1495  fmt #,##0
        values: L=257523.15
[1496] A="CAF" | C="Central African Republic" | D="Basse-Kotto" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2024, F=0.629, G=0.405, H=0.826, I=16768.88
    L  =SUMIFS(I:I,C:C,C1496,B:B,B1496,E:E,"BCG")   <- as written in L1496  fmt #,##0
        values: L=266417.28
[1497] A="CAF" | C="Central African Republic" | D="Basse-Kotto" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2025, F=0.669, G=0.431, H=0.857, I=17456.27
    L  =SUMIFS(I:I,C:C,C1497,B:B,B1497,E:E,"BCG")   <- as written in L1497  fmt #,##0
        values: L=277338.26
[1498] A="CAF" | C:D="Central African Republic" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:H  entered values: B=2021, F=0.552, G=0.51, H=0.6
    L  =SUMIFS(I:I,C:C,C1498,B:B,B1498,E:E,"BCG")   <- as written in L1498  fmt #,##0
        values: L=250984.74
    I  EMPTY (no value, no formula)
[1499] A="CAF" | C:D="Central African Republic" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:H  entered values: B=2022, F=0.573, G=0.533, H=0.615
    L  =SUMIFS(I:I,C:C,C1499,B:B,B1499,E:E,"BCG")   <- as written in L1499  fmt #,##0
        values: L=253778.67
    I  EMPTY (no value, no formula)
[1500] A="CAF" | C:D="Central African Republic" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:H  entered values: B=2023, F=0.596, G=0.552, H=0.635
    L  =SUMIFS(I:I,C:C,C1500,B:B,B1500,E:E,"BCG")   <- as written in L1500  fmt #,##0
        values: L=257523.15
    I  EMPTY (no value, no formula)
[1501] A="CAF" | C:D="Central African Republic" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:H  entered values: B=2024, F=0.575, G=0.524, H=0.623
    L  =SUMIFS(I:I,C:C,C1501,B:B,B1501,E:E,"BCG")   <- as written in L1501  fmt #,##0
        values: L=266417.28
    I  EMPTY (no value, no formula)
[1502] A="CAF" | C:D="Central African Republic" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:H  entered values: B=2025, F=0.628, G=0.569, H=0.693
    L  =SUMIFS(I:I,C:C,C1502,B:B,B1502,E:E,"BCG")   <- as written in L1502  fmt #,##0
        values: L=277338.26
    I  EMPTY (no value, no formula)
[1503] A="CAF" | C="Central African Republic" | D="Haut-Mbomou" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2021, F=0.508, G=0.282, H=0.743, I=2021.68
    L  =SUMIFS(I:I,C:C,C1503,B:B,B1503,E:E,"BCG")   <- as written in L1503  fmt #,##0
        values: L=250984.74
[1504] A="CAF" | C="Central African Republic" | D="Haut-Mbomou" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2022, F=0.463, G=0.258, H=0.72, I=2043.68
    L  =SUMIFS(I:I,C:C,C1504,B:B,B1504,E:E,"BCG")   <- as written in L1504  fmt #,##0
        values: L=253778.67
[1505] A="CAF" | C="Central African Republic" | D="Haut-Mbomou" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2023, F=0.504, G=0.266, H=0.75, I=2069.34
    L  =SUMIFS(I:I,C:C,C1505,B:B,B1505,E:E,"BCG")   <- as written in L1505  fmt #,##0
        values: L=257523.15
[1506] A="CAF" | C="Central African Republic" | D="Haut-Mbomou" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2024, F=0.493, G=0.267, H=0.749, I=2141.56
    L  =SUMIFS(I:I,C:C,C1506,B:B,B1506,E:E,"BCG")   <- as written in L1506  fmt #,##0
        values: L=266417.28
[1507] A="CAF" | C="Central African Republic" | D="Haut-Mbomou" | E="BCG" | J="Central African Republic" | K="Béchar"
    B,F:I  entered values: B=2025, F=0.556, G=0.307, H=0.779, I=2229.35
    L  =SUMIFS(I:I,C:C,C1507,B:B,B1507,E:E,"BCG")   <- as written in L1507  fmt #,##0
        values: L=277338.26
[1508] A="CAF" | C="Central African Republic" | D="Haute-Kotto" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.542, G=0.315, H=0.759, I=5272.35
    L  =SUMIFS(I:I,C:C,C1508,B:B,B1508,E:E,"BCG")   <- as written in L1508  fmt #,##0
        values: L=250984.74
[1509] A="CAF" | C="Central African Republic" | D="Haute-Kotto" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.489, G=0.243, H=0.711, I=5329.76
    L  =SUMIFS(I:I,C:C,C1509,B:B,B1509,E:E,"BCG")   <- as written in L1509  fmt #,##0
        values: L=253778.67
[1510] A="CAF" | C="Central African Republic" | D="Haute-Kotto" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.52, G=0.265, H=0.742, I=5396.92
    L  =SUMIFS(I:I,C:C,C1510,B:B,B1510,E:E,"BCG")   <- as written in L1510  fmt #,##0
        values: L=257523.15
[1511] A="CAF" | C="Central African Republic" | D="Haute-Kotto" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.504, G=0.27, H=0.724, I=5594.98
    L  =SUMIFS(I:I,C:C,C1511,B:B,B1511,E:E,"BCG")   <- as written in L1511  fmt #,##0
        values: L=266417.28
[1512] A="CAF" | C="Central African Republic" | D="Haute-Kotto" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.566, G=0.308, H=0.778, I=5824.33
    L  =SUMIFS(I:I,C:C,C1512,B:B,B1512,E:E,"BCG")   <- as written in L1512  fmt #,##0
        values: L=277338.26
[1513] A="CAF" | C="Central African Republic" | D="Kemo" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.493, G=0.254, H=0.744, I=7711.26
    L  =SUMIFS(I:I,C:C,C1513,B:B,B1513,E:E,"BCG")   <- as written in L1513  fmt #,##0
        values: L=250984.74
[1514] A="CAF" | C="Central African Republic" | D="Kemo" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.496, G=0.259, H=0.746, I=7798.6
    L  =SUMIFS(I:I,C:C,C1514,B:B,B1514,E:E,"BCG")   <- as written in L1514  fmt #,##0
        values: L=253778.67
[1515] A="CAF" | C="Central African Republic" | D="Kemo" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.532, G=0.268, H=0.765, I=7919.87
    L  =SUMIFS(I:I,C:C,C1515,B:B,B1515,E:E,"BCG")   <- as written in L1515  fmt #,##0
        values: L=257523.15
[1516] A="CAF" | C="Central African Republic" | D="Kemo" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.514, G=0.257, H=0.767, I=8187.43
    L  =SUMIFS(I:I,C:C,C1516,B:B,B1516,E:E,"BCG")   <- as written in L1516  fmt #,##0
        values: L=266417.28
[1517] A="CAF" | C="Central African Republic" | D="Kemo" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.581, G=0.307, H=0.816, I=8523.05
    L  =SUMIFS(I:I,C:C,C1517,B:B,B1517,E:E,"BCG")   <- as written in L1517  fmt #,##0
        values: L=277338.26
[1518] A="CAF" | C="Central African Republic" | D="Lobaye" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.587, G=0.37, H=0.802, I=14010.82
    L  =SUMIFS(I:I,C:C,C1518,B:B,B1518,E:E,"BCG")   <- as written in L1518  fmt #,##0
        values: L=250984.74
[1519] A="CAF" | C="Central African Republic" | D="Lobaye" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.547, G=0.318, H=0.768, I=14163.07
    L  =SUMIFS(I:I,C:C,C1519,B:B,B1519,E:E,"BCG")   <- as written in L1519  fmt #,##0
        values: L=253778.67
[1520] A="CAF" | C="Central African Republic" | D="Lobaye" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.569, G=0.335, H=0.785, I=14342.25
    L  =SUMIFS(I:I,C:C,C1520,B:B,B1520,E:E,"BCG")   <- as written in L1520  fmt #,##0
        values: L=257523.15
[1521] A="CAF" | C="Central African Republic" | D="Lobaye" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.544, G=0.31, H=0.797, I=14861.37
    L  =SUMIFS(I:I,C:C,C1521,B:B,B1521,E:E,"BCG")   <- as written in L1521  fmt #,##0
        values: L=266417.28
[1522] A="CAF" | C="Central African Republic" | D="Lobaye" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.596, G=0.34, H=0.821, I=15470.56
    L  =SUMIFS(I:I,C:C,C1522,B:B,B1522,E:E,"BCG")   <- as written in L1522  fmt #,##0
        values: L=277338.26
[1523] A="CAF" | C="Central African Republic" | D="Mambere-Kadei" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.566, G=0.337, H=0.766, I=22657.8
    L  =SUMIFS(I:I,C:C,C1523,B:B,B1523,E:E,"BCG")   <- as written in L1523  fmt #,##0
        values: L=250984.74
[1524] A="CAF" | C="Central African Republic" | D="Mambere-Kadei" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.513, G=0.288, H=0.73, I=22900.12
    L  =SUMIFS(I:I,C:C,C1524,B:B,B1524,E:E,"BCG")   <- as written in L1524  fmt #,##0
        values: L=253778.67
[1525] A="CAF" | C="Central African Republic" | D="Mambere-Kadei" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.545, G=0.321, H=0.769, I=23238.1
    L  =SUMIFS(I:I,C:C,C1525,B:B,B1525,E:E,"BCG")   <- as written in L1525  fmt #,##0
        values: L=257523.15
[1526] A="CAF" | C="Central African Republic" | D="Mambere-Kadei" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.534, G=0.32, H=0.758, I=24020.84
    L  =SUMIFS(I:I,C:C,C1526,B:B,B1526,E:E,"BCG")   <- as written in L1526  fmt #,##0
        values: L=266417.28
[1527] A="CAF" | C="Central African Republic" | D="Mambere-Kadei" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.589, G=0.367, H=0.806, I=25005.5
    L  =SUMIFS(I:I,C:C,C1527,B:B,B1527,E:E,"BCG")   <- as written in L1527  fmt #,##0
        values: L=277338.26
[1528] A="CAF" | C="Central African Republic" | D="Mbomou" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.575, G=0.435, H=0.695, I=10219.59
    L  =SUMIFS(I:I,C:C,C1528,B:B,B1528,E:E,"BCG")   <- as written in L1528  fmt #,##0
        values: L=250984.74
[1529] A="CAF" | C="Central African Republic" | D="Mbomou" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.544, G=0.398, H=0.685, I=10334.19
    L  =SUMIFS(I:I,C:C,C1529,B:B,B1529,E:E,"BCG")   <- as written in L1529  fmt #,##0
        values: L=253778.67
[1530] A="CAF" | C="Central African Republic" | D="Mbomou" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.559, G=0.378, H=0.741, I=10502.33
    L  =SUMIFS(I:I,C:C,C1530,B:B,B1530,E:E,"BCG")   <- as written in L1530  fmt #,##0
        values: L=257523.15
[1531] A="CAF" | C="Central African Republic" | D="Mbomou" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.535, G=0.332, H=0.744, I=10846.55
    L  =SUMIFS(I:I,C:C,C1531,B:B,B1531,E:E,"BCG")   <- as written in L1531  fmt #,##0
        values: L=266417.28
[1532] A="CAF" | C="Central African Republic" | D="Mbomou" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.586, G=0.365, H=0.789, I=11291.17
    L  =SUMIFS(I:I,C:C,C1532,B:B,B1532,E:E,"BCG")   <- as written in L1532  fmt #,##0
        values: L=277338.26
[1533] A="CAF" | C="Central African Republic" | D="Nana-Gribizi" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2021, F=0.532, G=0.259, H=0.792, I=8662.1
    L  =SUMIFS(I:I,C:C,C1533,B:B,B1533,E:E,"BCG")   <- as written in L1533  fmt #,##0
        values: L=250984.74
[1534] A="CAF" | C="Central African Republic" | D="Nana-Gribizi" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2022, F=0.485, G=0.229, H=0.759, I=8756.28
    L  =SUMIFS(I:I,C:C,C1534,B:B,B1534,E:E,"BCG")   <- as written in L1534  fmt #,##0
        values: L=253778.67
[1535] A="CAF" | C="Central African Republic" | D="Nana-Gribizi" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2023, F=0.522, G=0.266, H=0.782, I=8866.71
    L  =SUMIFS(I:I,C:C,C1535,B:B,B1535,E:E,"BCG")   <- as written in L1535  fmt #,##0
        values: L=257523.15
[1536] A="CAF" | C="Central African Republic" | D="Nana-Gribizi" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2024, F=0.504, G=0.221, H=0.78, I=9191.37
    L  =SUMIFS(I:I,C:C,C1536,B:B,B1536,E:E,"BCG")   <- as written in L1536  fmt #,##0
        values: L=266417.28
[1537] A="CAF" | C="Central African Republic" | D="Nana-Gribizi" | E="BCG" | J="Central African Republic" | K="Béjaïa"
    B,F:I  entered values: B=2025, F=0.573, G=0.3, H=0.843, I=9568.14
    L  =SUMIFS(I:I,C:C,C1537,B:B,B1537,E:E,"BCG")   <- as written in L1537  fmt #,##0
        values: L=277338.26
[1538] A="CAF" | C="Central African Republic" | D="Nana-Mambere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.578, G=0.318, H=0.792, I=13542.49
    L  =SUMIFS(I:I,C:C,C1538,B:B,B1538,E:E,"BCG")   <- as written in L1538  fmt #,##0
        values: L=250984.74
[1539] A="CAF" | C="Central African Republic" | D="Nana-Mambere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.526, G=0.265, H=0.759, I=13688.69
    L  =SUMIFS(I:I,C:C,C1539,B:B,B1539,E:E,"BCG")   <- as written in L1539  fmt #,##0
        values: L=253778.67
[1540] A="CAF" | C="Central African Republic" | D="Nana-Mambere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.563, G=0.298, H=0.801, I=13870.14
    L  =SUMIFS(I:I,C:C,C1540,B:B,B1540,E:E,"BCG")   <- as written in L1540  fmt #,##0
        values: L=257523.15
[1541] A="CAF" | C="Central African Republic" | D="Nana-Mambere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.552, G=0.269, H=0.79, I=14362.21
    L  =SUMIFS(I:I,C:C,C1541,B:B,B1541,E:E,"BCG")   <- as written in L1541  fmt #,##0
        values: L=266417.28
[1542] A="CAF" | C="Central African Republic" | D="Nana-Mambere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.614, G=0.358, H=0.845, I=14950.95
    L  =SUMIFS(I:I,C:C,C1542,B:B,B1542,E:E,"BCG")   <- as written in L1542  fmt #,##0
        values: L=277338.26
[1543] A="CAF" | C="Central African Republic" | D="Ombella M'Poko" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.51, G=0.378, H=0.644, I=47254.22
    L  =SUMIFS(I:I,C:C,C1543,B:B,B1543,E:E,"BCG")   <- as written in L1543  fmt #,##0
        values: L=250984.74
[1544] A="CAF" | C="Central African Republic" | D="Ombella M'Poko" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.688, G=0.552, H=0.797, I=47774.45
    L  =SUMIFS(I:I,C:C,C1544,B:B,B1544,E:E,"BCG")   <- as written in L1544  fmt #,##0
        values: L=253778.67
[1545] A="CAF" | C="Central African Republic" | D="Ombella M'Poko" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.693, G=0.483, H=0.846, I=48425.34
    L  =SUMIFS(I:I,C:C,C1545,B:B,B1545,E:E,"BCG")   <- as written in L1545  fmt #,##0
        values: L=257523.15
[1546] A="CAF" | C="Central African Republic" | D="Ombella M'Poko" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.663, G=0.403, H=0.853, I=50152.08
    L  =SUMIFS(I:I,C:C,C1546,B:B,B1546,E:E,"BCG")   <- as written in L1546  fmt #,##0
        values: L=266417.28
[1547] A="CAF" | C="Central African Republic" | D="Ombella M'Poko" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.703, G=0.45, H=0.885, I=52207.92
    L  =SUMIFS(I:I,C:C,C1547,B:B,B1547,E:E,"BCG")   <- as written in L1547  fmt #,##0
        values: L=277338.26
[1548] A="CAF" | C="Central African Republic" | D="Ouaka" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.551, G=0.353, H=0.736, I=18243.37
    L  =SUMIFS(I:I,C:C,C1548,B:B,B1548,E:E,"BCG")   <- as written in L1548  fmt #,##0
        values: L=250984.74
[1549] A="CAF" | C="Central African Republic" | D="Ouaka" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.524, G=0.323, H=0.727, I=18445.33
    L  =SUMIFS(I:I,C:C,C1549,B:B,B1549,E:E,"BCG")   <- as written in L1549  fmt #,##0
        values: L=253778.67
[1550] A="CAF" | C="Central African Republic" | D="Ouaka" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.551, G=0.335, H=0.748, I=18701.22
    L  =SUMIFS(I:I,C:C,C1550,B:B,B1550,E:E,"BCG")   <- as written in L1550  fmt #,##0
        values: L=257523.15
[1551] A="CAF" | C="Central African Republic" | D="Ouaka" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.532, G=0.304, H=0.757, I=19360.66
    L  =SUMIFS(I:I,C:C,C1551,B:B,B1551,E:E,"BCG")   <- as written in L1551  fmt #,##0
        values: L=266417.28
[1552] A="CAF" | C="Central African Republic" | D="Ouaka" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.591, G=0.36, H=0.788, I=20154.29
    L  =SUMIFS(I:I,C:C,C1552,B:B,B1552,E:E,"BCG")   <- as written in L1552  fmt #,##0
        values: L=277338.26
[1553] A="CAF" | C="Central African Republic" | D="Ouham" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.546, G=0.327, H=0.739, I=21787.18
    L  =SUMIFS(I:I,C:C,C1553,B:B,B1553,E:E,"BCG")   <- as written in L1553  fmt #,##0
        values: L=250984.74
[1554] A="CAF" | C="Central African Republic" | D="Ouham" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.492, G=0.297, H=0.693, I=22030.58
    L  =SUMIFS(I:I,C:C,C1554,B:B,B1554,E:E,"BCG")   <- as written in L1554  fmt #,##0
        values: L=253778.67
[1555] A="CAF" | C="Central African Republic" | D="Ouham" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.527, G=0.326, H=0.729, I=22364.22
    L  =SUMIFS(I:I,C:C,C1555,B:B,B1555,E:E,"BCG")   <- as written in L1555  fmt #,##0
        values: L=257523.15
[1556] A="CAF" | C="Central African Republic" | D="Ouham" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.515, G=0.311, H=0.725, I=23139.96
    L  =SUMIFS(I:I,C:C,C1556,B:B,B1556,E:E,"BCG")   <- as written in L1556  fmt #,##0
        values: L=266417.28
[1557] A="CAF" | C="Central African Republic" | D="Ouham" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.574, G=0.37, H=0.778, I=24088.51
    L  =SUMIFS(I:I,C:C,C1557,B:B,B1557,E:E,"BCG")   <- as written in L1557  fmt #,##0
        values: L=277338.26
[1558] A="CAF" | C="Central African Republic" | D="Ouham Pende" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.566, G=0.337, H=0.783, I=28187.86
    L  =SUMIFS(I:I,C:C,C1558,B:B,B1558,E:E,"BCG")   <- as written in L1558  fmt #,##0
        values: L=250984.74
[1559] A="CAF" | C="Central African Republic" | D="Ouham Pende" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.513, G=0.298, H=0.728, I=28495.31
    L  =SUMIFS(I:I,C:C,C1559,B:B,B1559,E:E,"BCG")   <- as written in L1559  fmt #,##0
        values: L=253778.67
[1560] A="CAF" | C="Central African Republic" | D="Ouham Pende" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.553, G=0.325, H=0.766, I=28871.79
    L  =SUMIFS(I:I,C:C,C1560,B:B,B1560,E:E,"BCG")   <- as written in L1560  fmt #,##0
        values: L=257523.15
[1561] A="CAF" | C="Central African Republic" | D="Ouham Pende" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.545, G=0.32, H=0.763, I=29910.06
    L  =SUMIFS(I:I,C:C,C1561,B:B,B1561,E:E,"BCG")   <- as written in L1561  fmt #,##0
        values: L=266417.28
[1562] A="CAF" | C="Central African Republic" | D="Ouham Pende" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.605, G=0.372, H=0.817, I=31136.14
    L  =SUMIFS(I:I,C:C,C1562,B:B,B1562,E:E,"BCG")   <- as written in L1562  fmt #,##0
        values: L=277338.26
[1563] A="CAF" | C="Central African Republic" | D="Sangha-Mbaere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2021, F=0.529, G=0.245, H=0.78, I=5769.17
    L  =SUMIFS(I:I,C:C,C1563,B:B,B1563,E:E,"BCG")   <- as written in L1563  fmt #,##0
        values: L=250984.74
[1564] A="CAF" | C="Central African Republic" | D="Sangha-Mbaere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2022, F=0.473, G=0.215, H=0.751, I=5831.08
    L  =SUMIFS(I:I,C:C,C1564,B:B,B1564,E:E,"BCG")   <- as written in L1564  fmt #,##0
        values: L=253778.67
[1565] A="CAF" | C="Central African Republic" | D="Sangha-Mbaere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2023, F=0.508, G=0.234, H=0.793, I=5914.55
    L  =SUMIFS(I:I,C:C,C1565,B:B,B1565,E:E,"BCG")   <- as written in L1565  fmt #,##0
        values: L=257523.15
[1566] A="CAF" | C="Central African Republic" | D="Sangha-Mbaere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2024, F=0.49, G=0.212, H=0.781, I=6117.29
    L  =SUMIFS(I:I,C:C,C1566,B:B,B1566,E:E,"BCG")   <- as written in L1566  fmt #,##0
        values: L=266417.28
[1567] A="CAF" | C="Central African Republic" | D="Sangha-Mbaere" | E="BCG" | J="Central African Republic" | K="Biskra"
    B,F:I  entered values: B=2025, F=0.55, G=0.263, H=0.817, I=6368.05
    L  =SUMIFS(I:I,C:C,C1567,B:B,B1567,E:E,"BCG")   <- as written in L1567  fmt #,##0
        values: L=277338.26
[1568] A="CAF" | C="Central African Republic" | D="Vakaga" | E="BCG" | J="Central African Republic" | K="Blida"
    B,F:I  entered values: B=2021, F=0.561, G=0.344, H=0.764, I=3388.56
    L  =SUMIFS(I:I,C:C,C1568,B:B,B1568,E:E,"BCG")   <- as written in L1568  fmt #,##0
        values: L=250984.74
[1569] A="CAF" | C="Central African Republic" | D="Vakaga" | E="BCG" | J="Central African Republic" | K="Blida"
    B,F:I  entered values: B=2022, F=0.513, G=0.302, H=0.721, I=3426.04
    L  =SUMIFS(I:I,C:C,C1569,B:B,B1569,E:E,"BCG")   <- as written in L1569  fmt #,##0
        values: L=253778.67
[1570] A="CAF" | C="Central African Republic" | D="Vakaga" | E="BCG" | J="Central African Republic" | K="Blida"
    B,F:I  entered values: B=2023, F=0.55, G=0.328, H=0.741, I=3476.46
    L  =SUMIFS(I:I,C:C,C1570,B:B,B1570,E:E,"BCG")   <- as written in L1570  fmt #,##0
        values: L=257523.15
[1571] A="CAF" | C="Central African Republic" | D="Vakaga" | E="BCG" | J="Central African Republic" | K="Blida"
    B,F:I  entered values: B=2024, F=0.534, G=0.317, H=0.753, I=3597
    L  =SUMIFS(I:I,C:C,C1571,B:B,B1571,E:E,"BCG")   <- as written in L1571  fmt #,##0
        values: L=266417.28
[1572] A="CAF" | C="Central African Republic" | D="Vakaga" | E="BCG" | J="Central African Republic" | K="Blida"
    B,F:I  entered values: B=2025, F=0.597, G=0.381, H=0.789, I=3744.45
    L  =SUMIFS(I:I,C:C,C1572,B:B,B1572,E:E,"BCG")   <- as written in L1572  fmt #,##0
        values: L=277338.26
[1573] A="TCD" | C="Chad" | D="Barh el Ghazel" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2021, F=0.716, G=0.457, H=0.884, I=18197.51
    L  =SUMIFS(I:I,C:C,C1573,B:B,B1573,E:E,"BCG")   <- as written in L1573  fmt #,##0
        values: L=817785.96
[1574] A="TCD" | C="Chad" | D="Barh el Ghazel" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2022, F=0.765, G=0.522, H=0.912, I=18839.33
    L  =SUMIFS(I:I,C:C,C1574,B:B,B1574,E:E,"BCG")   <- as written in L1574  fmt #,##0
        values: L=847040.12
[1575] A="TCD" | C="Chad" | D="Barh el Ghazel" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2023, F=0.852, G=0.654, H=0.952, I=19507.45
    L  =SUMIFS(I:I,C:C,C1575,B:B,B1575,E:E,"BCG")   <- as written in L1575  fmt #,##0
        values: L=877210.61
[1576] A="TCD" | C="Chad" | D="Barh el Ghazel" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2024, F=0.853, G=0.654, H=0.957, I=20213.74
    L  =SUMIFS(I:I,C:C,C1576,B:B,B1576,E:E,"BCG")   <- as written in L1576  fmt #,##0
        values: L=910133.39
[1577] A="TCD" | C="Chad" | D="Barh el Ghazel" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2025, F=0.864, G=0.674, H=0.96, I=20974.8
    L  =SUMIFS(I:I,C:C,C1577,B:B,B1577,E:E,"BCG")   <- as written in L1577  fmt #,##0
        values: L=944400.25
[1578] A="TCD" | C="Chad" | D="Batha" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2021, F=0.681, G=0.483, H=0.836, I=32805.19
    L  =SUMIFS(I:I,C:C,C1578,B:B,B1578,E:E,"BCG")   <- as written in L1578  fmt #,##0
        values: L=817785.96
[1579] A="TCD" | C="Chad" | D="Batha" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2022, F=0.742, G=0.572, H=0.878, I=33992.28
    L  =SUMIFS(I:I,C:C,C1579,B:B,B1579,E:E,"BCG")   <- as written in L1579  fmt #,##0
        values: L=847040.12
[1580] A="TCD" | C="Chad" | D="Batha" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2023, F=0.839, G=0.683, H=0.93, I=35215.71
    L  =SUMIFS(I:I,C:C,C1580,B:B,B1580,E:E,"BCG")   <- as written in L1580  fmt #,##0
        values: L=877210.61
[1581] A="TCD" | C="Chad" | D="Batha" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2024, F=0.846, G=0.684, H=0.935, I=36605.75
    L  =SUMIFS(I:I,C:C,C1581,B:B,B1581,E:E,"BCG")   <- as written in L1581  fmt #,##0
        values: L=910133.39
[1582] A="TCD" | C="Chad" | D="Batha" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2025, F=0.859, G=0.708, H=0.942, I=37983.97
    L  =SUMIFS(I:I,C:C,C1582,B:B,B1582,E:E,"BCG")   <- as written in L1582  fmt #,##0
        values: L=944400.25
[1583] A="TCD" | C="Chad" | D="Borkou" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2021, F=0.647, G=0.491, H=0.786, I=7610.6
    L  =SUMIFS(I:I,C:C,C1583,B:B,B1583,E:E,"BCG")   <- as written in L1583  fmt #,##0
        values: L=817785.96
[1584] A="TCD" | C="Chad" | D="Borkou" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2022, F=0.705, G=0.526, H=0.836, I=7881.98
    L  =SUMIFS(I:I,C:C,C1584,B:B,B1584,E:E,"BCG")   <- as written in L1584  fmt #,##0
        values: L=847040.12
[1585] A="TCD" | C="Chad" | D="Borkou" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2023, F=0.806, G=0.664, H=0.903, I=8161.98
    L  =SUMIFS(I:I,C:C,C1585,B:B,B1585,E:E,"BCG")   <- as written in L1585  fmt #,##0
        values: L=877210.61
[1586] A="TCD" | C="Chad" | D="Borkou" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2024, F=0.812, G=0.67, H=0.911, I=8458.83
    L  =SUMIFS(I:I,C:C,C1586,B:B,B1586,E:E,"BCG")   <- as written in L1586  fmt #,##0
        values: L=910133.39
[1587] A="TCD" | C="Chad" | D="Borkou" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2025, F=0.826, G=0.685, H=0.92, I=8777.31
    L  =SUMIFS(I:I,C:C,C1587,B:B,B1587,E:E,"BCG")   <- as written in L1587  fmt #,##0
        values: L=944400.25
[1588] A="TCD" | C:D="Chad" | E="BCG" | J="Chad" | K="Blida"
    B,F:H  entered values: B=2021, F=0.796, G=0.764, H=0.827
    L  =SUMIFS(I:I,C:C,C1588,B:B,B1588,E:E,"BCG")   <- as written in L1588  fmt #,##0
        values: L=817785.96
    I  EMPTY (no value, no formula)
[1589] A="TCD" | C:D="Chad" | E="BCG" | J="Chad" | K="Blida"
    B,F:H  entered values: B=2022, F=0.839, G=0.809, H=0.867
    L  =SUMIFS(I:I,C:C,C1589,B:B,B1589,E:E,"BCG")   <- as written in L1589  fmt #,##0
        values: L=847040.12
    I  EMPTY (no value, no formula)
[1590] A="TCD" | C:D="Chad" | E="BCG" | J="Chad" | K="Blida"
    B,F:H  entered values: B=2023, F=0.913, G=0.894, H=0.93
    L  =SUMIFS(I:I,C:C,C1590,B:B,B1590,E:E,"BCG")   <- as written in L1590  fmt #,##0
        values: L=877210.61
    I  EMPTY (no value, no formula)
[1591] A="TCD" | C:D="Chad" | E="BCG" | J="Chad" | K="Blida"
    B,F:H  entered values: B=2024, F=0.916, G=0.894, H=0.935
    L  =SUMIFS(I:I,C:C,C1591,B:B,B1591,E:E,"BCG")   <- as written in L1591  fmt #,##0
        values: L=910133.39
    I  EMPTY (no value, no formula)
[1592] A="TCD" | C:D="Chad" | E="BCG" | J="Chad" | K="Blida"
    B,F:H  entered values: B=2025, F=0.922, G=0.895, H=0.944
    L  =SUMIFS(I:I,C:C,C1592,B:B,B1592,E:E,"BCG")   <- as written in L1592  fmt #,##0
        values: L=944400.25
    I  EMPTY (no value, no formula)
[1593] A="TCD" | C="Chad" | D="Chari-Baguirmi" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2021, F=0.764, G=0.594, H=0.89, I=61918.56
    L  =SUMIFS(I:I,C:C,C1593,B:B,B1593,E:E,"BCG")   <- as written in L1593  fmt #,##0
        values: L=817785.96
[1594] A="TCD" | C="Chad" | D="Chari-Baguirmi" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2022, F=0.821, G=0.668, H=0.929, I=64169.87
    L  =SUMIFS(I:I,C:C,C1594,B:B,B1594,E:E,"BCG")   <- as written in L1594  fmt #,##0
        values: L=847040.12
[1595] A="TCD" | C="Chad" | D="Chari-Baguirmi" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2023, F=0.909, G=0.808, H=0.967, I=66491.52
    L  =SUMIFS(I:I,C:C,C1595,B:B,B1595,E:E,"BCG")   <- as written in L1595  fmt #,##0
        values: L=877210.61
[1596] A="TCD" | C="Chad" | D="Chari-Baguirmi" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2024, F=0.914, G=0.805, H=0.973, I=69029.52
    L  =SUMIFS(I:I,C:C,C1596,B:B,B1596,E:E,"BCG")   <- as written in L1596  fmt #,##0
        values: L=910133.39
[1597] A="TCD" | C="Chad" | D="Chari-Baguirmi" | E="BCG" | J="Chad" | K="Blida"
    B,F:I  entered values: B=2025, F=0.922, G=0.817, H=0.979, I=71628.51
    L  =SUMIFS(I:I,C:C,C1597,B:B,B1597,E:E,"BCG")   <- as written in L1597  fmt #,##0
        values: L=944400.25
[1598] A="TCD" | C="Chad" | D="Ennedi Est" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.593, G=0.326, H=0.823, I=6625.03
    L  =SUMIFS(I:I,C:C,C1598,B:B,B1598,E:E,"BCG")   <- as written in L1598  fmt #,##0
        values: L=817785.96
[1599] A="TCD" | C="Chad" | D="Ennedi Est" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.663, G=0.397, H=0.868, I=6858.21
    L  =SUMIFS(I:I,C:C,C1599,B:B,B1599,E:E,"BCG")   <- as written in L1599  fmt #,##0
        values: L=847040.12
[1600] A="TCD" | C="Chad" | D="Ennedi Est" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.784, G=0.569, H=0.927, I=7101.03
    L  =SUMIFS(I:I,C:C,C1600,B:B,B1600,E:E,"BCG")   <- as written in L1600  fmt #,##0
        values: L=877210.61
[1601] A="TCD" | C="Chad" | D="Ennedi Est" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.793, G=0.546, H=0.93, I=7352.03
    L  =SUMIFS(I:I,C:C,C1601,B:B,B1601,E:E,"BCG")   <- as written in L1601  fmt #,##0
        values: L=910133.39
[1602] A="TCD" | C="Chad" | D="Ennedi Est" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.809, G=0.579, H=0.939, I=7628.84
    L  =SUMIFS(I:I,C:C,C1602,B:B,B1602,E:E,"BCG")   <- as written in L1602  fmt #,##0
        values: L=944400.25
[1603] A="TCD" | C="Chad" | D="Ennedi Ouest" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.606, G=0.401, H=0.77, I=4144.32
    L  =SUMIFS(I:I,C:C,C1603,B:B,B1603,E:E,"BCG")   <- as written in L1603  fmt #,##0
        values: L=817785.96
[1604] A="TCD" | C="Chad" | D="Ennedi Ouest" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.669, G=0.46, H=0.831, I=4283.1
    L  =SUMIFS(I:I,C:C,C1604,B:B,B1604,E:E,"BCG")   <- as written in L1604  fmt #,##0
        values: L=847040.12
[1605] A="TCD" | C="Chad" | D="Ennedi Ouest" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.78, G=0.604, H=0.899, I=4428.11
    L  =SUMIFS(I:I,C:C,C1605,B:B,B1605,E:E,"BCG")   <- as written in L1605  fmt #,##0
        values: L=877210.61
[1606] A="TCD" | C="Chad" | D="Ennedi Ouest" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.789, G=0.611, H=0.905, I=4573.7
    L  =SUMIFS(I:I,C:C,C1606,B:B,B1606,E:E,"BCG")   <- as written in L1606  fmt #,##0
        values: L=910133.39
[1607] A="TCD" | C="Chad" | D="Ennedi Ouest" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.803, G=0.644, H=0.915, I=4745.91
    L  =SUMIFS(I:I,C:C,C1607,B:B,B1607,E:E,"BCG")   <- as written in L1607  fmt #,##0
        values: L=944400.25
[1608] A="TCD" | C="Chad" | D="Guéra" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.792, G=0.593, H=0.906, I=19940.28
    L  =SUMIFS(I:I,C:C,C1608,B:B,B1608,E:E,"BCG")   <- as written in L1608  fmt #,##0
        values: L=817785.96
[1609] A="TCD" | C="Chad" | D="Guéra" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.837, G=0.65, H=0.936, I=20654.83
    L  =SUMIFS(I:I,C:C,C1609,B:B,B1609,E:E,"BCG")   <- as written in L1609  fmt #,##0
        values: L=847040.12
[1610] A="TCD" | C="Chad" | D="Guéra" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.91, G=0.782, H=0.969, I=21388.11
    L  =SUMIFS(I:I,C:C,C1610,B:B,B1610,E:E,"BCG")   <- as written in L1610  fmt #,##0
        values: L=877210.61
[1611] A="TCD" | C="Chad" | D="Guéra" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.913, G=0.798, H=0.971, I=22310.23
    L  =SUMIFS(I:I,C:C,C1611,B:B,B1611,E:E,"BCG")   <- as written in L1611  fmt #,##0
        values: L=910133.39
[1612] A="TCD" | C="Chad" | D="Guéra" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.92, G=0.813, H=0.972, I=23150.22
    L  =SUMIFS(I:I,C:C,C1612,B:B,B1612,E:E,"BCG")   <- as written in L1612  fmt #,##0
        values: L=944400.25
[1613] A="TCD" | C="Chad" | D="Hadjer-Lamis" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.784, G=0.617, H=0.915, I=46205.93
    L  =SUMIFS(I:I,C:C,C1613,B:B,B1613,E:E,"BCG")   <- as written in L1613  fmt #,##0
        values: L=817785.96
[1614] A="TCD" | C="Chad" | D="Hadjer-Lamis" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.832, G=0.68, H=0.936, I=47842.25
    L  =SUMIFS(I:I,C:C,C1614,B:B,B1614,E:E,"BCG")   <- as written in L1614  fmt #,##0
        values: L=847040.12
[1615] A="TCD" | C="Chad" | D="Hadjer-Lamis" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.909, G=0.801, H=0.972, I=49514.22
    L  =SUMIFS(I:I,C:C,C1615,B:B,B1615,E:E,"BCG")   <- as written in L1615  fmt #,##0
        values: L=877210.61
[1616] A="TCD" | C="Chad" | D="Hadjer-Lamis" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.913, G=0.808, H=0.974, I=51301.05
    L  =SUMIFS(I:I,C:C,C1616,B:B,B1616,E:E,"BCG")   <- as written in L1616  fmt #,##0
        values: L=910133.39
[1617] A="TCD" | C="Chad" | D="Hadjer-Lamis" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.918, G=0.804, H=0.976, I=53232.55
    L  =SUMIFS(I:I,C:C,C1617,B:B,B1617,E:E,"BCG")   <- as written in L1617  fmt #,##0
        values: L=944400.25
[1618] A="TCD" | C="Chad" | D="Kanem" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.757, G=0.543, H=0.91, I=26396.3
    L  =SUMIFS(I:I,C:C,C1618,B:B,B1618,E:E,"BCG")   <- as written in L1618  fmt #,##0
        values: L=817785.96
[1619] A="TCD" | C="Chad" | D="Kanem" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.801, G=0.606, H=0.931, I=27355.2
    L  =SUMIFS(I:I,C:C,C1619,B:B,B1619,E:E,"BCG")   <- as written in L1619  fmt #,##0
        values: L=847040.12
[1620] A="TCD" | C="Chad" | D="Kanem" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.879, G=0.737, H=0.965, I=28349.03
    L  =SUMIFS(I:I,C:C,C1620,B:B,B1620,E:E,"BCG")   <- as written in L1620  fmt #,##0
        values: L=877210.61
[1621] A="TCD" | C="Chad" | D="Kanem" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.882, G=0.731, H=0.969, I=29435.96
    L  =SUMIFS(I:I,C:C,C1621,B:B,B1621,E:E,"BCG")   <- as written in L1621  fmt #,##0
        values: L=910133.39
[1622] A="TCD" | C="Chad" | D="Kanem" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.89, G=0.746, H=0.966, I=30544.24
    L  =SUMIFS(I:I,C:C,C1622,B:B,B1622,E:E,"BCG")   <- as written in L1622  fmt #,##0
        values: L=944400.25
[1623] A="TCD" | C="Chad" | D="Lac" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2021, F=0.779, G=0.575, H=0.925, I=28074.73
    L  =SUMIFS(I:I,C:C,C1623,B:B,B1623,E:E,"BCG")   <- as written in L1623  fmt #,##0
        values: L=817785.96
[1624] A="TCD" | C="Chad" | D="Lac" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2022, F=0.826, G=0.648, H=0.948, I=29076
    L  =SUMIFS(I:I,C:C,C1624,B:B,B1624,E:E,"BCG")   <- as written in L1624  fmt #,##0
        values: L=847040.12
[1625] A="TCD" | C="Chad" | D="Lac" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2023, F=0.904, G=0.763, H=0.979, I=30116.77
    L  =SUMIFS(I:I,C:C,C1625,B:B,B1625,E:E,"BCG")   <- as written in L1625  fmt #,##0
        values: L=877210.61
[1626] A="TCD" | C="Chad" | D="Lac" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2024, F=0.908, G=0.766, H=0.979, I=31251.08
    L  =SUMIFS(I:I,C:C,C1626,B:B,B1626,E:E,"BCG")   <- as written in L1626  fmt #,##0
        values: L=910133.39
[1627] A="TCD" | C="Chad" | D="Lac" | E="BCG" | J="Chad" | K="Bordj Bou Arréridj"
    B,F:I  entered values: B=2025, F=0.914, G=0.788, H=0.982, I=32427.69
    L  =SUMIFS(I:I,C:C,C1627,B:B,B1627,E:E,"BCG")   <- as written in L1627  fmt #,##0
        values: L=944400.25
[1628] A="TCD" | C="Chad" | D="Logone Occidental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.853, G=0.588, H=0.967, I=51455.85
    L  =SUMIFS(I:I,C:C,C1628,B:B,B1628,E:E,"BCG")   <- as written in L1628  fmt #,##0
        values: L=817785.96
[1629] A="TCD" | C="Chad" | D="Logone Occidental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.886, G=0.661, H=0.977, I=53303.27
    L  =SUMIFS(I:I,C:C,C1629,B:B,B1629,E:E,"BCG")   <- as written in L1629  fmt #,##0
        values: L=847040.12
[1630] A="TCD" | C="Chad" | D="Logone Occidental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.954, G=0.858, H=0.993, I=55214.39
    L  =SUMIFS(I:I,C:C,C1630,B:B,B1630,E:E,"BCG")   <- as written in L1630  fmt #,##0
        values: L=877210.61
[1631] A="TCD" | C="Chad" | D="Logone Occidental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.957, G=0.856, H=0.993, I=57295.87
    L  =SUMIFS(I:I,C:C,C1631,B:B,B1631,E:E,"BCG")   <- as written in L1631  fmt #,##0
        values: L=910133.39
[1632] A="TCD" | C="Chad" | D="Logone Occidental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.959, G=0.864, H=0.994, I=59453.08
    L  =SUMIFS(I:I,C:C,C1632,B:B,B1632,E:E,"BCG")   <- as written in L1632  fmt #,##0
        values: L=944400.25
[1633] A="TCD" | C="Chad" | D="Logone Oriental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.845, G=0.637, H=0.952, I=60360.55
    L  =SUMIFS(I:I,C:C,C1633,B:B,B1633,E:E,"BCG")   <- as written in L1633  fmt #,##0
        values: L=817785.96
[1634] A="TCD" | C="Chad" | D="Logone Oriental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.882, G=0.72, H=0.966, I=62535.43
    L  =SUMIFS(I:I,C:C,C1634,B:B,B1634,E:E,"BCG")   <- as written in L1634  fmt #,##0
        values: L=847040.12
[1635] A="TCD" | C="Chad" | D="Logone Oriental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.95, G=0.873, H=0.988, I=64774.82
    L  =SUMIFS(I:I,C:C,C1635,B:B,B1635,E:E,"BCG")   <- as written in L1635  fmt #,##0
        values: L=877210.61
[1636] A="TCD" | C="Chad" | D="Logone Oriental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.952, G=0.865, H=0.989, I=67252.41
    L  =SUMIFS(I:I,C:C,C1636,B:B,B1636,E:E,"BCG")   <- as written in L1636  fmt #,##0
        values: L=910133.39
[1637] A="TCD" | C="Chad" | D="Logone Oriental" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.956, G=0.881, H=0.99, I=69784.49
    L  =SUMIFS(I:I,C:C,C1637,B:B,B1637,E:E,"BCG")   <- as written in L1637  fmt #,##0
        values: L=944400.25
[1638] A="TCD" | C="Chad" | D="Mandoul" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.893, G=0.708, H=0.971, I=46100.69
    L  =SUMIFS(I:I,C:C,C1638,B:B,B1638,E:E,"BCG")   <- as written in L1638  fmt #,##0
        values: L=817785.96
[1639] A="TCD" | C="Chad" | D="Mandoul" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.916, G=0.769, H=0.98, I=47758.56
    L  =SUMIFS(I:I,C:C,C1639,B:B,B1639,E:E,"BCG")   <- as written in L1639  fmt #,##0
        values: L=847040.12
[1640] A="TCD" | C="Chad" | D="Mandoul" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.965, G=0.896, H=0.993, I=49468.78
    L  =SUMIFS(I:I,C:C,C1640,B:B,B1640,E:E,"BCG")   <- as written in L1640  fmt #,##0
        values: L=877210.61
[1641] A="TCD" | C="Chad" | D="Mandoul" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.965, G=0.891, H=0.993, I=51351.14
    L  =SUMIFS(I:I,C:C,C1641,B:B,B1641,E:E,"BCG")   <- as written in L1641  fmt #,##0
        values: L=910133.39
[1642] A="TCD" | C="Chad" | D="Mandoul" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.967, G=0.898, H=0.994, I=53284.53
    L  =SUMIFS(I:I,C:C,C1642,B:B,B1642,E:E,"BCG")   <- as written in L1642  fmt #,##0
        values: L=944400.25
[1643] A="TCD" | C="Chad" | D="Mayo-Kebbi Est" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.82, G=0.636, H=0.939, I=58345.9
    L  =SUMIFS(I:I,C:C,C1643,B:B,B1643,E:E,"BCG")   <- as written in L1643  fmt #,##0
        values: L=817785.96
[1644] A="TCD" | C="Chad" | D="Mayo-Kebbi Est" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.863, G=0.672, H=0.958, I=60400.18
    L  =SUMIFS(I:I,C:C,C1644,B:B,B1644,E:E,"BCG")   <- as written in L1644  fmt #,##0
        values: L=847040.12
[1645] A="TCD" | C="Chad" | D="Mayo-Kebbi Est" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.939, G=0.837, H=0.986, I=62506.9
    L  =SUMIFS(I:I,C:C,C1645,B:B,B1645,E:E,"BCG")   <- as written in L1645  fmt #,##0
        values: L=877210.61
[1646] A="TCD" | C="Chad" | D="Mayo-Kebbi Est" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.942, G=0.843, H=0.988, I=64792.83
    L  =SUMIFS(I:I,C:C,C1646,B:B,B1646,E:E,"BCG")   <- as written in L1646  fmt #,##0
        values: L=910133.39
[1647] A="TCD" | C="Chad" | D="Mayo-Kebbi Est" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.948, G=0.855, H=0.989, I=67232.3
    L  =SUMIFS(I:I,C:C,C1647,B:B,B1647,E:E,"BCG")   <- as written in L1647  fmt #,##0
        values: L=944400.25
[1648] A="TCD" | C="Chad" | D="Mayo-Kebbi Ouest" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.884, G=0.719, H=0.961, I=44004.74
    L  =SUMIFS(I:I,C:C,C1648,B:B,B1648,E:E,"BCG")   <- as written in L1648  fmt #,##0
        values: L=817785.96
[1649] A="TCD" | C="Chad" | D="Mayo-Kebbi Ouest" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.913, G=0.777, H=0.976, I=45574.84
    L  =SUMIFS(I:I,C:C,C1649,B:B,B1649,E:E,"BCG")   <- as written in L1649  fmt #,##0
        values: L=847040.12
[1650] A="TCD" | C="Chad" | D="Mayo-Kebbi Ouest" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.963, G=0.887, H=0.991, I=47196.52
    L  =SUMIFS(I:I,C:C,C1650,B:B,B1650,E:E,"BCG")   <- as written in L1650  fmt #,##0
        values: L=877210.61
[1651] A="TCD" | C="Chad" | D="Mayo-Kebbi Ouest" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.965, G=0.902, H=0.992, I=48955.79
    L  =SUMIFS(I:I,C:C,C1651,B:B,B1651,E:E,"BCG")   <- as written in L1651  fmt #,##0
        values: L=910133.39
[1652] A="TCD" | C="Chad" | D="Mayo-Kebbi Ouest" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.967, G=0.893, H=0.993, I=50798.99
    L  =SUMIFS(I:I,C:C,C1652,B:B,B1652,E:E,"BCG")   <- as written in L1652  fmt #,##0
        values: L=944400.25
[1653] A="TCD" | C="Chad" | D="Moyen-Chari" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2021, F=0.854, G=0.686, H=0.949, I=45234.15
    L  =SUMIFS(I:I,C:C,C1653,B:B,B1653,E:E,"BCG")   <- as written in L1653  fmt #,##0
        values: L=817785.96
[1654] A="TCD" | C="Chad" | D="Moyen-Chari" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2022, F=0.884, G=0.752, H=0.962, I=46861.11
    L  =SUMIFS(I:I,C:C,C1654,B:B,B1654,E:E,"BCG")   <- as written in L1654  fmt #,##0
        values: L=847040.12
[1655] A="TCD" | C="Chad" | D="Moyen-Chari" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2023, F=0.944, G=0.863, H=0.984, I=48539.38
    L  =SUMIFS(I:I,C:C,C1655,B:B,B1655,E:E,"BCG")   <- as written in L1655  fmt #,##0
        values: L=877210.61
[1656] A="TCD" | C="Chad" | D="Moyen-Chari" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2024, F=0.944, G=0.84, H=0.985, I=50373.46
    L  =SUMIFS(I:I,C:C,C1656,B:B,B1656,E:E,"BCG")   <- as written in L1656  fmt #,##0
        values: L=910133.39
[1657] A="TCD" | C="Chad" | D="Moyen-Chari" | E="BCG" | J="Chad" | K="Bouira"
    B,F:I  entered values: B=2025, F=0.949, G=0.861, H=0.985, I=52270.04
    L  =SUMIFS(I:I,C:C,C1657,B:B,B1657,E:E,"BCG")   <- as written in L1657  fmt #,##0
        values: L=944400.25
[1658] A="TCD" | C="Chad" | D="Ouaddaï" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.688, G=0.408, H=0.88, I=54447.73
    L  =SUMIFS(I:I,C:C,C1658,B:B,B1658,E:E,"BCG")   <- as written in L1658  fmt #,##0
        values: L=817785.96
[1659] A="TCD" | C="Chad" | D="Ouaddaï" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.749, G=0.494, H=0.911, I=56413.94
    L  =SUMIFS(I:I,C:C,C1659,B:B,B1659,E:E,"BCG")   <- as written in L1659  fmt #,##0
        values: L=847040.12
[1660] A="TCD" | C="Chad" | D="Ouaddaï" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.846, G=0.627, H=0.956, I=58444.44
    L  =SUMIFS(I:I,C:C,C1660,B:B,B1660,E:E,"BCG")   <- as written in L1660  fmt #,##0
        values: L=877210.61
[1661] A="TCD" | C="Chad" | D="Ouaddaï" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.854, G=0.644, H=0.961, I=60666.21
    L  =SUMIFS(I:I,C:C,C1661,B:B,B1661,E:E,"BCG")   <- as written in L1661  fmt #,##0
        values: L=910133.39
[1662] A="TCD" | C="Chad" | D="Ouaddaï" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.869, G=0.673, H=0.965, I=62950.31
    L  =SUMIFS(I:I,C:C,C1662,B:B,B1662,E:E,"BCG")   <- as written in L1662  fmt #,##0
        values: L=944400.25
[1663] A="TCD" | C="Chad" | D="Salamat" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.787, G=0.604, H=0.916, I=22696.76
    L  =SUMIFS(I:I,C:C,C1663,B:B,B1663,E:E,"BCG")   <- as written in L1663  fmt #,##0
        values: L=817785.96
[1664] A="TCD" | C="Chad" | D="Salamat" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.827, G=0.667, H=0.931, I=23509.29
    L  =SUMIFS(I:I,C:C,C1664,B:B,B1664,E:E,"BCG")   <- as written in L1664  fmt #,##0
        values: L=847040.12
[1665] A="TCD" | C="Chad" | D="Salamat" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.9, G=0.783, H=0.967, I=24346.6
    L  =SUMIFS(I:I,C:C,C1665,B:B,B1665,E:E,"BCG")   <- as written in L1665  fmt #,##0
        values: L=877210.61
[1666] A="TCD" | C="Chad" | D="Salamat" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.902, G=0.763, H=0.971, I=25269.17
    L  =SUMIFS(I:I,C:C,C1666,B:B,B1666,E:E,"BCG")   <- as written in L1666  fmt #,##0
        values: L=910133.39
[1667] A="TCD" | C="Chad" | D="Salamat" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.909, G=0.793, H=0.976, I=26220.56
    L  =SUMIFS(I:I,C:C,C1667,B:B,B1667,E:E,"BCG")   <- as written in L1667  fmt #,##0
        values: L=944400.25
[1668] A="TCD" | C="Chad" | D="Sila" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.783, G=0.593, H=0.906, I=27851.96
    L  =SUMIFS(I:I,C:C,C1668,B:B,B1668,E:E,"BCG")   <- as written in L1668  fmt #,##0
        values: L=817785.96
[1669] A="TCD" | C="Chad" | D="Sila" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.824, G=0.643, H=0.936, I=28844.12
    L  =SUMIFS(I:I,C:C,C1669,B:B,B1669,E:E,"BCG")   <- as written in L1669  fmt #,##0
        values: L=847040.12
[1670] A="TCD" | C="Chad" | D="Sila" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.898, G=0.775, H=0.968, I=29866.74
    L  =SUMIFS(I:I,C:C,C1670,B:B,B1670,E:E,"BCG")   <- as written in L1670  fmt #,##0
        values: L=877210.61
[1671] A="TCD" | C="Chad" | D="Sila" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.899, G=0.771, H=0.97, I=30986.63
    L  =SUMIFS(I:I,C:C,C1671,B:B,B1671,E:E,"BCG")   <- as written in L1671  fmt #,##0
        values: L=910133.39
[1672] A="TCD" | C="Chad" | D="Sila" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.908, G=0.785, H=0.975, I=32153.29
    L  =SUMIFS(I:I,C:C,C1672,B:B,B1672,E:E,"BCG")   <- as written in L1672  fmt #,##0
        values: L=944400.25
[1673] A="TCD" | C="Chad" | D="Tandjilé" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.846, G=0.636, H=0.96, I=51463.61
    L  =SUMIFS(I:I,C:C,C1673,B:B,B1673,E:E,"BCG")   <- as written in L1673  fmt #,##0
        values: L=817785.96
[1674] A="TCD" | C="Chad" | D="Tandjilé" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.879, G=0.686, H=0.972, I=53315.3
    L  =SUMIFS(I:I,C:C,C1674,B:B,B1674,E:E,"BCG")   <- as written in L1674  fmt #,##0
        values: L=847040.12
[1675] A="TCD" | C="Chad" | D="Tandjilé" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.948, G=0.855, H=0.99, I=55232.93
    L  =SUMIFS(I:I,C:C,C1675,B:B,B1675,E:E,"BCG")   <- as written in L1675  fmt #,##0
        values: L=877210.61
[1676] A="TCD" | C="Chad" | D="Tandjilé" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.95, G=0.859, H=0.991, I=57329.21
    L  =SUMIFS(I:I,C:C,C1676,B:B,B1676,E:E,"BCG")   <- as written in L1676  fmt #,##0
        values: L=910133.39
[1677] A="TCD" | C="Chad" | D="Tandjilé" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.954, G=0.868, H=0.992, I=59487.68
    L  =SUMIFS(I:I,C:C,C1677,B:B,B1677,E:E,"BCG")   <- as written in L1677  fmt #,##0
        values: L=944400.25
[1678] A="TCD" | C="Chad" | D="Tibesti" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.63, G=0.437, H=0.794, I=1535.76
    L  =SUMIFS(I:I,C:C,C1678,B:B,B1678,E:E,"BCG")   <- as written in L1678  fmt #,##0
        values: L=817785.96
[1679] A="TCD" | C="Chad" | D="Tibesti" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.69, G=0.493, H=0.844, I=1594.22
    L  =SUMIFS(I:I,C:C,C1679,B:B,B1679,E:E,"BCG")   <- as written in L1679  fmt #,##0
        values: L=847040.12
[1680] A="TCD" | C="Chad" | D="Tibesti" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.796, G=0.638, H=0.911, I=1655.33
    L  =SUMIFS(I:I,C:C,C1680,B:B,B1680,E:E,"BCG")   <- as written in L1680  fmt #,##0
        values: L=877210.61
[1681] A="TCD" | C="Chad" | D="Tibesti" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.804, G=0.651, H=0.912, I=1720.85
    L  =SUMIFS(I:I,C:C,C1681,B:B,B1681,E:E,"BCG")   <- as written in L1681  fmt #,##0
        values: L=910133.39
[1682] A="TCD" | C="Chad" | D="Tibesti" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.82, G=0.664, H=0.92, I=1785.64
    L  =SUMIFS(I:I,C:C,C1682,B:B,B1682,E:E,"BCG")   <- as written in L1682  fmt #,##0
        values: L=944400.25
[1683] A="TCD" | C="Chad" | D="Ville de N'Djamena" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2021, F=0.911, G=0.765, H=0.982, I=62457.18
    L  =SUMIFS(I:I,C:C,C1683,B:B,B1683,E:E,"BCG")   <- as written in L1683  fmt #,##0
        values: L=817785.96
[1684] A="TCD" | C="Chad" | D="Ville de N'Djamena" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2022, F=0.943, G=0.828, H=0.99, I=64627.44
    L  =SUMIFS(I:I,C:C,C1684,B:B,B1684,E:E,"BCG")   <- as written in L1684  fmt #,##0
        values: L=847040.12
[1685] A="TCD" | C="Chad" | D="Ville de N'Djamena" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2023, F=0.983, G=0.948, H=0.998, I=66852.65
    L  =SUMIFS(I:I,C:C,C1685,B:B,B1685,E:E,"BCG")   <- as written in L1685  fmt #,##0
        values: L=877210.61
[1686] A="TCD" | C="Chad" | D="Ville de N'Djamena" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2024, F=0.984, G=0.945, H=0.998, I=69151.12
    L  =SUMIFS(I:I,C:C,C1686,B:B,B1686,E:E,"BCG")   <- as written in L1686  fmt #,##0
        values: L=910133.39
[1687] A="TCD" | C="Chad" | D="Ville de N'Djamena" | E="BCG" | J="Chad" | K="Boumerdès"
    B,F:I  entered values: B=2025, F=0.985, G=0.944, H=0.998, I=71754.68
    L  =SUMIFS(I:I,C:C,C1687,B:B,B1687,E:E,"BCG")   <- as written in L1687  fmt #,##0
        values: L=944400.25
[1688] A="TCD" | C="Chad" | D="Wadi Fira" | E="BCG" | J="Chad" | K="Chlef"
    B,F:I  entered values: B=2021, F=0.643, G=0.383, H=0.83, I=39912.63
    L  =SUMIFS(I:I,C:C,C1688,B:B,B1688,E:E,"BCG")   <- as written in L1688  fmt #,##0
        values: L=817785.96
[1689] A="TCD" | C="Chad" | D="Wadi Fira" | E="BCG" | J="Chad" | K="Chlef"
    B,F:I  entered values: B=2022, F=0.707, G=0.48, H=0.878, I=41349.37
    L  =SUMIFS(I:I,C:C,C1689,B:B,B1689,E:E,"BCG")   <- as written in L1689  fmt #,##0
        values: L=847040.12
[1690] A="TCD" | C="Chad" | D="Wadi Fira" | E="BCG" | J="Chad" | K="Chlef"
    B,F:I  entered values: B=2023, F=0.817, G=0.639, H=0.933, I=42837.2
    L  =SUMIFS(I:I,C:C,C1690,B:B,B1690,E:E,"BCG")   <- as written in L1690  fmt #,##0
        values: L=877210.61
[1691] A="TCD" | C="Chad" | D="Wadi Fira" | E="BCG" | J="Chad" | K="Chlef"
    B,F:I  entered values: B=2024, F=0.828, G=0.639, H=0.943, I=44456.81
    L  =SUMIFS(I:I,C:C,C1691,B:B,B1691,E:E,"BCG")   <- as written in L1691  fmt #,##0
        values: L=910133.39
[1692] A="TCD" | C="Chad" | D="Wadi Fira" | E="BCG" | J="Chad" | K="Chlef"
    B,F:I  entered values: B=2025, F=0.843, G=0.649, H=0.951, I=46130.62
    L  =SUMIFS(I:I,C:C,C1692,B:B,B1692,E:E,"BCG")   <- as written in L1692  fmt #,##0
        values: L=944400.25
[1998] A="CIV" | C="Cote d'Ivoire" | D="Abidjan" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2021, F=0.912, G=0.819, H=0.965, I=220474.1
    L  =SUMIFS(I:I,C:C,C1998,B:B,B1998,E:E,"BCG")   <- as written in L1998  fmt #,##0
        values: L=1025199.11
[1999] A="CIV" | C="Cote d'Ivoire" | D="Abidjan" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2022, F=0.907, G=0.767, H=0.972, I=226646.8
    L  =SUMIFS(I:I,C:C,C1999,B:B,B1999,E:E,"BCG")   <- as written in L1999  fmt #,##0
        values: L=1053933.19
[2000] A="CIV" | C="Cote d'Ivoire" | D="Abidjan" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2023, F=0.933, G=0.8, H=0.984, I=233122.8
    L  =SUMIFS(I:I,C:C,C2000,B:B,B2000,E:E,"BCG")   <- as written in L2000  fmt #,##0
        values: L=1084072.77
[2001] A="CIV" | C="Cote d'Ivoire" | D="Abidjan" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2024, F=0.953, G=0.851, H=0.991, I=241261.7
    L  =SUMIFS(I:I,C:C,C2001,B:B,B2001,E:E,"BCG")   <- as written in L2001  fmt #,##0
        values: L=1121951.41
[2002] A="CIV" | C="Cote d'Ivoire" | D="Abidjan" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2025, F=0.959, G=0.856, H=0.995, I=249336.9
    L  =SUMIFS(I:I,C:C,C2002,B:B,B2002,E:E,"BCG")   <- as written in L2002  fmt #,##0
        values: L=1159503.87
[2003] A="CIV" | C="Cote d'Ivoire" | D="Bas-Sassandra" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2021, F=0.909, G=0.835, H=0.957, I=92941.42
    L  =SUMIFS(I:I,C:C,C2003,B:B,B2003,E:E,"BCG")   <- as written in L2003  fmt #,##0
        values: L=1025199.11
[2004] A="CIV" | C="Cote d'Ivoire" | D="Bas-Sassandra" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2022, F=0.898, G=0.792, H=0.957, I=95544.85
    L  =SUMIFS(I:I,C:C,C2004,B:B,B2004,E:E,"BCG")   <- as written in L2004  fmt #,##0
        values: L=1053933.19
[2005] A="CIV" | C="Cote d'Ivoire" | D="Bas-Sassandra" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2023, F=0.926, G=0.835, H=0.974, I=98278.79
    L  =SUMIFS(I:I,C:C,C2005,B:B,B2005,E:E,"BCG")   <- as written in L2005  fmt #,##0
        values: L=1084072.77
[2006] A="CIV" | C="Cote d'Ivoire" | D="Bas-Sassandra" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2024, F=0.948, G=0.871, H=0.985, I=101714.1
    L  =SUMIFS(I:I,C:C,C2006,B:B,B2006,E:E,"BCG")   <- as written in L2006  fmt #,##0
        values: L=1121951.41
[2007] A="CIV" | C="Cote d'Ivoire" | D="Bas-Sassandra" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2025, F=0.952, G=0.877, H=0.987, I=105118.5
    L  =SUMIFS(I:I,C:C,C2007,B:B,B2007,E:E,"BCG")   <- as written in L2007  fmt #,##0
        values: L=1159503.87
[2008] A="CIV" | C="Cote d'Ivoire" | D="Comoé" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2021, F=0.931, G=0.882, H=0.966, I=53946.77
    L  =SUMIFS(I:I,C:C,C2008,B:B,B2008,E:E,"BCG")   <- as written in L2008  fmt #,##0
        values: L=1025199.11
[2009] A="CIV" | C="Cote d'Ivoire" | D="Comoé" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2022, F=0.922, G=0.853, H=0.966, I=55461.92
    L  =SUMIFS(I:I,C:C,C2009,B:B,B2009,E:E,"BCG")   <- as written in L2009  fmt #,##0
        values: L=1053933.19
[2010] A="CIV" | C="Cote d'Ivoire" | D="Comoé" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2023, F=0.943, G=0.878, H=0.979, I=57050.74
    L  =SUMIFS(I:I,C:C,C2010,B:B,B2010,E:E,"BCG")   <- as written in L2010  fmt #,##0
        values: L=1084072.77
[2011] A="CIV" | C="Cote d'Ivoire" | D="Comoé" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2024, F=0.959, G=0.9, H=0.987, I=59049.88
    L  =SUMIFS(I:I,C:C,C2011,B:B,B2011,E:E,"BCG")   <- as written in L2011  fmt #,##0
        values: L=1121951.41
[2012] A="CIV" | C="Cote d'Ivoire" | D="Comoé" | E="BCG" | J="Cote d'Ivoire" | K="Khenchela"
    B,F:I  entered values: B=2025, F=0.962, G=0.906, H=0.987, I=61026.32
    L  =SUMIFS(I:I,C:C,C2012,B:B,B2012,E:E,"BCG")   <- as written in L2012  fmt #,##0
        values: L=1159503.87
[2013] A="CIV" | C:D="Cote d'Ivoire" | E="BCG" | J="Côte d'Ivoire" | K="Khenchela"
    B,F:H  entered values: B=2021, F=0.889, G=0.853, H=0.915
    L  =SUMIFS(I:I,C:C,C2013,B:B,B2013,E:E,"BCG")   <- as written in L2013  fmt #,##0
        values: L=1025199.11
    I  EMPTY (no value, no formula)
[2014] A="CIV" | C:D="Cote d'Ivoire" | E="BCG" | J="Côte d'Ivoire" | K="Khenchela"
    B,F:H  entered values: B=2022, F=0.881, G=0.842, H=0.912
    L  =SUMIFS(I:I,C:C,C2014,B:B,B2014,E:E,"BCG")   <- as written in L2014  fmt #,##0
        values: L=1053933.19
    I  EMPTY (no value, no formula)
[2015] A="CIV" | C:D="Cote d'Ivoire" | E="BCG" | J="Côte d'Ivoire" | K="Khenchela"
    B,F:H  entered values: B=2023, F=0.913, G=0.876, H=0.941
    L  =SUMIFS(I:I,C:C,C2015,B:B,B2015,E:E,"BCG")   <- as written in L2015  fmt #,##0
        values: L=1084072.77
    I  EMPTY (no value, no formula)
[2016] A="CIV" | C:D="Cote d'Ivoire" | E="BCG" | J="Côte d'Ivoire" | K="Khenchela"
    B,F:H  entered values: B=2024, F=0.939, G=0.904, H=0.962
    L  =SUMIFS(I:I,C:C,C2016,B:B,B2016,E:E,"BCG")   <- as written in L2016  fmt #,##0
        values: L=1121951.41
    I  EMPTY (no value, no formula)
[2017] A="CIV" | C:D="Cote d'Ivoire" | E="BCG" | J="Côte d'Ivoire" | K="Khenchela"
    B,F:H  entered values: B=2025, F=0.944, G=0.909, H=0.968
    L  =SUMIFS(I:I,C:C,C2017,B:B,B2017,E:E,"BCG")   <- as written in L2017  fmt #,##0
        values: L=1159503.87
    I  EMPTY (no value, no formula)
[2018] A="CIV" | C="Cote d'Ivoire" | D="Denguélé" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.772, G=0.664, H=0.856, I=15509.83
    L  =SUMIFS(I:I,C:C,C2018,B:B,B2018,E:E,"BCG")   <- as written in L2018  fmt #,##0
        values: L=1025199.11
[2019] A="CIV" | C="Cote d'Ivoire" | D="Denguélé" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.766, G=0.612, H=0.879, I=15949.82
    L  =SUMIFS(I:I,C:C,C2019,B:B,B2019,E:E,"BCG")   <- as written in L2019  fmt #,##0
        values: L=1053933.19
[2020] A="CIV" | C="Cote d'Ivoire" | D="Denguélé" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.824, G=0.666, H=0.929, I=16409.73
    L  =SUMIFS(I:I,C:C,C2020,B:B,B2020,E:E,"BCG")   <- as written in L2020  fmt #,##0
        values: L=1084072.77
[2021] A="CIV" | C="Cote d'Ivoire" | D="Denguélé" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.874, G=0.724, H=0.959, I=16987.21
    L  =SUMIFS(I:I,C:C,C2021,B:B,B2021,E:E,"BCG")   <- as written in L2021  fmt #,##0
        values: L=1121951.41
[2022] A="CIV" | C="Cote d'Ivoire" | D="Denguélé" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.885, G=0.736, H=0.965, I=17555.78
    L  =SUMIFS(I:I,C:C,C2022,B:B,B2022,E:E,"BCG")   <- as written in L2022  fmt #,##0
        values: L=1159503.87
[2023] A="CIV" | C="Cote d'Ivoire" | D="Gôh-Djiboua" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.907, G=0.828, H=0.955, I=73073.52
    L  =SUMIFS(I:I,C:C,C2023,B:B,B2023,E:E,"BCG")   <- as written in L2023  fmt #,##0
        values: L=1025199.11
[2024] A="CIV" | C="Cote d'Ivoire" | D="Gôh-Djiboua" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.895, G=0.786, H=0.96, I=75121.29
    L  =SUMIFS(I:I,C:C,C2024,B:B,B2024,E:E,"BCG")   <- as written in L2024  fmt #,##0
        values: L=1053933.19
[2025] A="CIV" | C="Cote d'Ivoire" | D="Gôh-Djiboua" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.925, G=0.839, H=0.976, I=77268.89
    L  =SUMIFS(I:I,C:C,C2025,B:B,B2025,E:E,"BCG")   <- as written in L2025  fmt #,##0
        values: L=1084072.77
[2026] A="CIV" | C="Cote d'Ivoire" | D="Gôh-Djiboua" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.947, G=0.869, H=0.986, I=79967.89
    L  =SUMIFS(I:I,C:C,C2026,B:B,B2026,E:E,"BCG")   <- as written in L2026  fmt #,##0
        values: L=1121951.41
[2027] A="CIV" | C="Cote d'Ivoire" | D="Gôh-Djiboua" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.953, G=0.875, H=0.989, I=82644.47
    L  =SUMIFS(I:I,C:C,C2027,B:B,B2027,E:E,"BCG")   <- as written in L2027  fmt #,##0
        values: L=1159503.87
[2028] A="CIV" | C="Cote d'Ivoire" | D="Lacs" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.876, G=0.79, H=0.934, I=51707.94
    L  =SUMIFS(I:I,C:C,C2028,B:B,B2028,E:E,"BCG")   <- as written in L2028  fmt #,##0
        values: L=1025199.11
[2029] A="CIV" | C="Cote d'Ivoire" | D="Lacs" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.864, G=0.743, H=0.944, I=53156.2
    L  =SUMIFS(I:I,C:C,C2029,B:B,B2029,E:E,"BCG")   <- as written in L2029  fmt #,##0
        values: L=1053933.19
[2030] A="CIV" | C="Cote d'Ivoire" | D="Lacs" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.901, G=0.794, H=0.966, I=54675.08
    L  =SUMIFS(I:I,C:C,C2030,B:B,B2030,E:E,"BCG")   <- as written in L2030  fmt #,##0
        values: L=1084072.77
[2031] A="CIV" | C="Cote d'Ivoire" | D="Lacs" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.931, G=0.848, H=0.979, I=56584.04
    L  =SUMIFS(I:I,C:C,C2031,B:B,B2031,E:E,"BCG")   <- as written in L2031  fmt #,##0
        values: L=1121951.41
[2032] A="CIV" | C="Cote d'Ivoire" | D="Lacs" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.937, G=0.858, H=0.982, I=58477.95
    L  =SUMIFS(I:I,C:C,C2032,B:B,B2032,E:E,"BCG")   <- as written in L2032  fmt #,##0
        values: L=1159503.87
[2033] A="CIV" | C="Cote d'Ivoire" | D="Lagunes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.902, G=0.834, H=0.95, I=70290.97
    L  =SUMIFS(I:I,C:C,C2033,B:B,B2033,E:E,"BCG")   <- as written in L2033  fmt #,##0
        values: L=1025199.11
[2034] A="CIV" | C="Cote d'Ivoire" | D="Lagunes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.89, G=0.789, H=0.956, I=72258.42
    L  =SUMIFS(I:I,C:C,C2034,B:B,B2034,E:E,"BCG")   <- as written in L2034  fmt #,##0
        values: L=1053933.19
[2035] A="CIV" | C="Cote d'Ivoire" | D="Lagunes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.921, G=0.829, H=0.973, I=74321.3
    L  =SUMIFS(I:I,C:C,C2035,B:B,B2035,E:E,"BCG")   <- as written in L2035  fmt #,##0
        values: L=1084072.77
[2036] A="CIV" | C="Cote d'Ivoire" | D="Lagunes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.943, G=0.872, H=0.984, I=76914.29
    L  =SUMIFS(I:I,C:C,C2036,B:B,B2036,E:E,"BCG")   <- as written in L2036  fmt #,##0
        values: L=1121951.41
[2037] A="CIV" | C="Cote d'Ivoire" | D="Lagunes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.949, G=0.867, H=0.986, I=79488.67
    L  =SUMIFS(I:I,C:C,C2037,B:B,B2037,E:E,"BCG")   <- as written in L2037  fmt #,##0
        values: L=1159503.87
[2038] A="CIV" | C="Cote d'Ivoire" | D="Montagnes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.898, G=0.829, H=0.949, I=104869.8
    L  =SUMIFS(I:I,C:C,C2038,B:B,B2038,E:E,"BCG")   <- as written in L2038  fmt #,##0
        values: L=1025199.11
[2039] A="CIV" | C="Cote d'Ivoire" | D="Montagnes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.888, G=0.782, H=0.951, I=107809.2
    L  =SUMIFS(I:I,C:C,C2039,B:B,B2039,E:E,"BCG")   <- as written in L2039  fmt #,##0
        values: L=1053933.19
[2040] A="CIV" | C="Cote d'Ivoire" | D="Montagnes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.917, G=0.817, H=0.969, I=110893.1
    L  =SUMIFS(I:I,C:C,C2040,B:B,B2040,E:E,"BCG")   <- as written in L2040  fmt #,##0
        values: L=1084072.77
[2041] A="CIV" | C="Cote d'Ivoire" | D="Montagnes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.943, G=0.865, H=0.981, I=114768.5
    L  =SUMIFS(I:I,C:C,C2041,B:B,B2041,E:E,"BCG")   <- as written in L2041  fmt #,##0
        values: L=1121951.41
[2042] A="CIV" | C="Cote d'Ivoire" | D="Montagnes" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.947, G=0.875, H=0.984, I=118609.9
    L  =SUMIFS(I:I,C:C,C2042,B:B,B2042,E:E,"BCG")   <- as written in L2042  fmt #,##0
        values: L=1159503.87
[2043] A="CIV" | C="Cote d'Ivoire" | D="Sassandra-Marahoué" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2021, F=0.886, G=0.794, H=0.94, I=96029.53
    L  =SUMIFS(I:I,C:C,C2043,B:B,B2043,E:E,"BCG")   <- as written in L2043  fmt #,##0
        values: L=1025199.11
[2044] A="CIV" | C="Cote d'Ivoire" | D="Sassandra-Marahoué" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2022, F=0.877, G=0.756, H=0.952, I=98716.24
    L  =SUMIFS(I:I,C:C,C2044,B:B,B2044,E:E,"BCG")   <- as written in L2044  fmt #,##0
        values: L=1053933.19
[2045] A="CIV" | C="Cote d'Ivoire" | D="Sassandra-Marahoué" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2023, F=0.91, G=0.8, H=0.973, I=101534.7
    L  =SUMIFS(I:I,C:C,C2045,B:B,B2045,E:E,"BCG")   <- as written in L2045  fmt #,##0
        values: L=1084072.77
[2046] A="CIV" | C="Cote d'Ivoire" | D="Sassandra-Marahoué" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2024, F=0.938, G=0.844, H=0.981, I=105077.6
    L  =SUMIFS(I:I,C:C,C2046,B:B,B2046,E:E,"BCG")   <- as written in L2046  fmt #,##0
        values: L=1121951.41
[2047] A="CIV" | C="Cote d'Ivoire" | D="Sassandra-Marahoué" | E="BCG" | J="Cote d'Ivoire" | K="Laghouat"
    B,F:I  entered values: B=2025, F=0.945, G=0.864, H=0.987, I=108594.6
    L  =SUMIFS(I:I,C:C,C2047,B:B,B2047,E:E,"BCG")   <- as written in L2047  fmt #,##0
        values: L=1159503.87
[2048] A="CIV" | C="Cote d'Ivoire" | D="Savanes" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2021, F=0.841, G=0.757, H=0.902, I=75434.77
    L  =SUMIFS(I:I,C:C,C2048,B:B,B2048,E:E,"BCG")   <- as written in L2048  fmt #,##0
        values: L=1025199.11
[2049] A="CIV" | C="Cote d'Ivoire" | D="Savanes" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2022, F=0.844, G=0.741, H=0.92, I=77554.46
    L  =SUMIFS(I:I,C:C,C2049,B:B,B2049,E:E,"BCG")   <- as written in L2049  fmt #,##0
        values: L=1053933.19
[2050] A="CIV" | C="Cote d'Ivoire" | D="Savanes" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2023, F=0.886, G=0.791, H=0.949, I=79777.31
    L  =SUMIFS(I:I,C:C,C2050,B:B,B2050,E:E,"BCG")   <- as written in L2050  fmt #,##0
        values: L=1084072.77
[2051] A="CIV" | C="Cote d'Ivoire" | D="Savanes" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2024, F=0.917, G=0.837, H=0.97, I=82568.95
    L  =SUMIFS(I:I,C:C,C2051,B:B,B2051,E:E,"BCG")   <- as written in L2051  fmt #,##0
        values: L=1121951.41
[2052] A="CIV" | C="Cote d'Ivoire" | D="Savanes" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2025, F=0.924, G=0.838, H=0.972, I=85332.59
    L  =SUMIFS(I:I,C:C,C2052,B:B,B2052,E:E,"BCG")   <- as written in L2052  fmt #,##0
        values: L=1159503.87
[2053] A="CIV" | C="Cote d'Ivoire" | D="Vallée du Bandama" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2021, F=0.909, G=0.846, H=0.953, I=67772.59
    L  =SUMIFS(I:I,C:C,C2053,B:B,B2053,E:E,"BCG")   <- as written in L2053  fmt #,##0
        values: L=1025199.11
[2054] A="CIV" | C="Cote d'Ivoire" | D="Vallée du Bandama" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2022, F=0.899, G=0.801, H=0.956, I=69671.85
    L  =SUMIFS(I:I,C:C,C2054,B:B,B2054,E:E,"BCG")   <- as written in L2054  fmt #,##0
        values: L=1053933.19
[2055] A="CIV" | C="Cote d'Ivoire" | D="Vallée du Bandama" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2023, F=0.924, G=0.83, H=0.971, I=71663.6
    L  =SUMIFS(I:I,C:C,C2055,B:B,B2055,E:E,"BCG")   <- as written in L2055  fmt #,##0
        values: L=1084072.77
[2056] A="CIV" | C="Cote d'Ivoire" | D="Vallée du Bandama" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2024, F=0.946, G=0.872, H=0.983, I=74166.68
    L  =SUMIFS(I:I,C:C,C2056,B:B,B2056,E:E,"BCG")   <- as written in L2056  fmt #,##0
        values: L=1121951.41
[2057] A="CIV" | C="Cote d'Ivoire" | D="Vallée du Bandama" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2025, F=0.95, G=0.866, H=0.986, I=76649.09
    L  =SUMIFS(I:I,C:C,C2057,B:B,B2057,E:E,"BCG")   <- as written in L2057  fmt #,##0
        values: L=1159503.87
[2058] A="CIV" | C="Cote d'Ivoire" | D="Woroba" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2021, F=0.755, G=0.627, H=0.85, I=41601.81
    L  =SUMIFS(I:I,C:C,C2058,B:B,B2058,E:E,"BCG")   <- as written in L2058  fmt #,##0
        values: L=1025199.11
[2059] A="CIV" | C="Cote d'Ivoire" | D="Woroba" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2022, F=0.754, G=0.6, H=0.874, I=42768.79
    L  =SUMIFS(I:I,C:C,C2059,B:B,B2059,E:E,"BCG")   <- as written in L2059  fmt #,##0
        values: L=1053933.19
[2060] A="CIV" | C="Cote d'Ivoire" | D="Woroba" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2023, F=0.82, G=0.665, H=0.922, I=43992.64
    L  =SUMIFS(I:I,C:C,C2060,B:B,B2060,E:E,"BCG")   <- as written in L2060  fmt #,##0
        values: L=1084072.77
[2061] A="CIV" | C="Cote d'Ivoire" | D="Woroba" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2024, F=0.873, G=0.741, H=0.954, I=45530.44
    L  =SUMIFS(I:I,C:C,C2061,B:B,B2061,E:E,"BCG")   <- as written in L2061  fmt #,##0
        values: L=1121951.41
[2062] A="CIV" | C="Cote d'Ivoire" | D="Woroba" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2025, F=0.888, G=0.759, H=0.964, I=47054.38
    L  =SUMIFS(I:I,C:C,C2062,B:B,B2062,E:E,"BCG")   <- as written in L2062  fmt #,##0
        values: L=1159503.87
[2063] A="CIV" | C="Cote d'Ivoire" | D="Yamoussoukro" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2021, F=0.942, G=0.863, H=0.98, I=14583.3
    L  =SUMIFS(I:I,C:C,C2063,B:B,B2063,E:E,"BCG")   <- as written in L2063  fmt #,##0
        values: L=1025199.11
[2064] A="CIV" | C="Cote d'Ivoire" | D="Yamoussoukro" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2022, F=0.932, G=0.824, H=0.982, I=14992.01
    L  =SUMIFS(I:I,C:C,C2064,B:B,B2064,E:E,"BCG")   <- as written in L2064  fmt #,##0
        values: L=1053933.19
[2065] A="CIV" | C="Cote d'Ivoire" | D="Yamoussoukro" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2023, F=0.95, G=0.86, H=0.989, I=15420.8
    L  =SUMIFS(I:I,C:C,C2065,B:B,B2065,E:E,"BCG")   <- as written in L2065  fmt #,##0
        values: L=1084072.77
[2066] A="CIV" | C="Cote d'Ivoire" | D="Yamoussoukro" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2024, F=0.964, G=0.897, H=0.993, I=15959.58
    L  =SUMIFS(I:I,C:C,C2066,B:B,B2066,E:E,"BCG")   <- as written in L2066  fmt #,##0
        values: L=1121951.41
[2067] A="CIV" | C="Cote d'Ivoire" | D="Yamoussoukro" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2025, F=0.967, G=0.89, H=0.995, I=16493.76
    L  =SUMIFS(I:I,C:C,C2067,B:B,B2067,E:E,"BCG")   <- as written in L2067  fmt #,##0
        values: L=1159503.87
[2068] A="CIV" | C="Cote d'Ivoire" | D="Zanzan" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2021, F=0.89, G=0.826, H=0.94, I=46962.76
    L  =SUMIFS(I:I,C:C,C2068,B:B,B2068,E:E,"BCG")   <- as written in L2068  fmt #,##0
        values: L=1025199.11
[2069] A="CIV" | C="Cote d'Ivoire" | D="Zanzan" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2022, F=0.878, G=0.782, H=0.946, I=48281.34
    L  =SUMIFS(I:I,C:C,C2069,B:B,B2069,E:E,"BCG")   <- as written in L2069  fmt #,##0
        values: L=1053933.19
[2070] A="CIV" | C="Cote d'Ivoire" | D="Zanzan" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2023, F=0.909, G=0.818, H=0.966, I=49663.29
    L  =SUMIFS(I:I,C:C,C2070,B:B,B2070,E:E,"BCG")   <- as written in L2070  fmt #,##0
        values: L=1084072.77
[2071] A="CIV" | C="Cote d'Ivoire" | D="Zanzan" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2024, F=0.935, G=0.865, H=0.977, I=51400.55
    L  =SUMIFS(I:I,C:C,C2071,B:B,B2071,E:E,"BCG")   <- as written in L2071  fmt #,##0
        values: L=1121951.41
[2072] A="CIV" | C="Cote d'Ivoire" | D="Zanzan" | E="BCG" | J="Cote d'Ivoire" | K="M'Sila"
    B,F:I  entered values: B=2025, F=0.939, G=0.864, H=0.978, I=53120.96
    L  =SUMIFS(I:I,C:C,C2072,B:B,B2072,E:E,"BCG")   <- as written in L2072  fmt #,##0
        values: L=1159503.87
[2178] A="COD" | C="Democratic Republic of the Congo" | D="Bas-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2021, F=0.489, G=0.461, H=0.519, I=46240.89
    L  =SUMIFS(I:I,C:C,C2178,B:B,B2178,E:E,"BCG")   <- as written in L2178  fmt #,##0
        values: L=3141248.35
[2179] A="COD" | C="Democratic Republic of the Congo" | D="Bas-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2022, F=0.563, G=0.53, H=0.593, I=46371.73
    L  =SUMIFS(I:I,C:C,C2179,B:B,B2179,E:E,"BCG")   <- as written in L2179  fmt #,##0
        values: L=3149923.81
[2180] A="COD" | C="Democratic Republic of the Congo" | D="Bas-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2023, F=0.605, G=0.509, H=0.696, I=46508.07
    L  =SUMIFS(I:I,C:C,C2180,B:B,B2180,E:E,"BCG")   <- as written in L2180  fmt #,##0
        values: L=3163149.36
[2181] A="COD" | C="Democratic Republic of the Congo" | D="Bas-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2024, F=0.625, G=0.509, H=0.739, I=47234.18
    L  =SUMIFS(I:I,C:C,C2181,B:B,B2181,E:E,"BCG")   <- as written in L2181  fmt #,##0
        values: L=3208300.2
[2182] A="COD" | C="Democratic Republic of the Congo" | D="Bas-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2025, F=0.621, G=0.493, H=0.739, I=47932
    L  =SUMIFS(I:I,C:C,C2182,B:B,B2182,E:E,"BCG")   <- as written in L2182  fmt #,##0
        values: L=3255698.3
[2183] A="COD" | C:D="Democratic Republic of the Congo" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:H  entered values: B=2021, F=0.69, G=0.653, H=0.726
    L  =SUMIFS(I:I,C:C,C2183,B:B,B2183,E:E,"BCG")   <- as written in L2183  fmt #,##0
        values: L=3141248.35
    I  EMPTY (no value, no formula)
[2184] A="COD" | C:D="Democratic Republic of the Congo" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:H  entered values: B=2022, F=0.758, G=0.719, H=0.79
    L  =SUMIFS(I:I,C:C,C2184,B:B,B2184,E:E,"BCG")   <- as written in L2184  fmt #,##0
        values: L=3149923.81
    I  EMPTY (no value, no formula)
[2185] A="COD" | C:D="Democratic Republic of the Congo" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:H  entered values: B=2023, F=0.779, G=0.731, H=0.815
    L  =SUMIFS(I:I,C:C,C2185,B:B,B2185,E:E,"BCG")   <- as written in L2185  fmt #,##0
        values: L=3163149.36
    I  EMPTY (no value, no formula)
[2186] A="COD" | C:D="Democratic Republic of the Congo" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:H  entered values: B=2024, F=0.787, G=0.72, H=0.831
    L  =SUMIFS(I:I,C:C,C2186,B:B,B2186,E:E,"BCG")   <- as written in L2186  fmt #,##0
        values: L=3208300.2
    I  EMPTY (no value, no formula)
[2187] A="COD" | C:D="Democratic Republic of the Congo" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:H  entered values: B=2025, F=0.778, G=0.691, H=0.835
    L  =SUMIFS(I:I,C:C,C2187,B:B,B2187,E:E,"BCG")   <- as written in L2187  fmt #,##0
        values: L=3255698.3
    I  EMPTY (no value, no formula)
[2188] A="COD" | C="Democratic Republic of the Congo" | D="Équateur" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2021, F=0.722, G=0.698, H=0.747, I=62399.14
    L  =SUMIFS(I:I,C:C,C2188,B:B,B2188,E:E,"BCG")   <- as written in L2188  fmt #,##0
        values: L=3141248.35
[2189] A="COD" | C="Democratic Republic of the Congo" | D="Équateur" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2022, F=0.744, G=0.721, H=0.764, I=62554.11
    L  =SUMIFS(I:I,C:C,C2189,B:B,B2189,E:E,"BCG")   <- as written in L2189  fmt #,##0
        values: L=3149923.81
[2190] A="COD" | C="Democratic Republic of the Congo" | D="Équateur" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2023, F=0.751, G=0.662, H=0.824, I=62797.08
    L  =SUMIFS(I:I,C:C,C2190,B:B,B2190,E:E,"BCG")   <- as written in L2190  fmt #,##0
        values: L=3163149.36
[2191] A="COD" | C="Democratic Republic of the Congo" | D="Équateur" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2024, F=0.751, G=0.646, H=0.847, I=63666.14
    L  =SUMIFS(I:I,C:C,C2191,B:B,B2191,E:E,"BCG")   <- as written in L2191  fmt #,##0
        values: L=3208300.2
[2192] A="COD" | C="Democratic Republic of the Congo" | D="Équateur" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2025, F=0.729, G=0.606, H=0.825, I=64606.72
    L  =SUMIFS(I:I,C:C,C2192,B:B,B2192,E:E,"BCG")   <- as written in L2192  fmt #,##0
        values: L=3255698.3
[2193] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Katanga" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2021, F=0.697, G=0.676, H=0.72, I=156568.4
    L  =SUMIFS(I:I,C:C,C2193,B:B,B2193,E:E,"BCG")   <- as written in L2193  fmt #,##0
        values: L=3141248.35
[2194] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Katanga" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2022, F=0.721, G=0.702, H=0.739, I=156981.2
    L  =SUMIFS(I:I,C:C,C2194,B:B,B2194,E:E,"BCG")   <- as written in L2194  fmt #,##0
        values: L=3149923.81
[2195] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Katanga" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2023, F=0.769, G=0.659, H=0.846, I=157647.8
    L  =SUMIFS(I:I,C:C,C2195,B:B,B2195,E:E,"BCG")   <- as written in L2195  fmt #,##0
        values: L=3163149.36
[2196] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Katanga" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2024, F=0.79, G=0.666, H=0.874, I=159891.9
    L  =SUMIFS(I:I,C:C,C2196,B:B,B2196,E:E,"BCG")   <- as written in L2196  fmt #,##0
        values: L=3208300.2
[2197] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Katanga" | E="BCG" | J="Democratic Republic of the Congo" | K="Mostaganem"
    B,F:I  entered values: B=2025, F=0.792, G=0.651, H=0.881, I=162254.1
    L  =SUMIFS(I:I,C:C,C2197,B:B,B2197,E:E,"BCG")   <- as written in L2197  fmt #,##0
        values: L=3255698.3
[2198] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.894, G=0.876, H=0.91, I=100070.4
    L  =SUMIFS(I:I,C:C,C2198,B:B,B2198,E:E,"BCG")   <- as written in L2198  fmt #,##0
        values: L=3141248.35
[2199] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.884, G=0.87, H=0.899, I=100341.5
    L  =SUMIFS(I:I,C:C,C2199,B:B,B2199,E:E,"BCG")   <- as written in L2199  fmt #,##0
        values: L=3149923.81
[2200] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.881, G=0.83, H=0.92, I=100772.2
    L  =SUMIFS(I:I,C:C,C2200,B:B,B2200,E:E,"BCG")   <- as written in L2200  fmt #,##0
        values: L=3163149.36
[2201] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.872, G=0.803, H=0.924, I=102211.6
    L  =SUMIFS(I:I,C:C,C2201,B:B,B2201,E:E,"BCG")   <- as written in L2201  fmt #,##0
        values: L=3208300.2
[2202] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.855, G=0.756, H=0.923, I=103721.6
    L  =SUMIFS(I:I,C:C,C2202,B:B,B2202,E:E,"BCG")   <- as written in L2202  fmt #,##0
        values: L=3255698.3
[2203] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.487, G=0.458, H=0.513, I=74166.11
    L  =SUMIFS(I:I,C:C,C2203,B:B,B2203,E:E,"BCG")   <- as written in L2203  fmt #,##0
        values: L=3141248.35
[2204] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.618, G=0.586, H=0.648, I=74385.58
    L  =SUMIFS(I:I,C:C,C2204,B:B,B2204,E:E,"BCG")   <- as written in L2204  fmt #,##0
        values: L=3149923.81
[2205] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.658, G=0.561, H=0.753, I=74699.58
    L  =SUMIFS(I:I,C:C,C2205,B:B,B2205,E:E,"BCG")   <- as written in L2205  fmt #,##0
        values: L=3163149.36
[2206] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.677, G=0.542, H=0.787, I=75748.23
    L  =SUMIFS(I:I,C:C,C2206,B:B,B2206,E:E,"BCG")   <- as written in L2206  fmt #,##0
        values: L=3208300.2
[2207] A="COD" | C="Democratic Republic of the Congo" | D="Haut-Uélé" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.678, G=0.54, H=0.804, I=76867.31
    L  =SUMIFS(I:I,C:C,C2207,B:B,B2207,E:E,"BCG")   <- as written in L2207  fmt #,##0
        values: L=3255698.3
[2208] A="COD" | C="Democratic Republic of the Congo" | D="Ituri" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.762, G=0.741, H=0.781, I=145801.8
    L  =SUMIFS(I:I,C:C,C2208,B:B,B2208,E:E,"BCG")   <- as written in L2208  fmt #,##0
        values: L=3141248.35
[2209] A="COD" | C="Democratic Republic of the Congo" | D="Ituri" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.798, G=0.782, H=0.814, I=146229.7
    L  =SUMIFS(I:I,C:C,C2209,B:B,B2209,E:E,"BCG")   <- as written in L2209  fmt #,##0
        values: L=3149923.81
[2210] A="COD" | C="Democratic Republic of the Congo" | D="Ituri" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.804, G=0.702, H=0.88, I=146838.2
    L  =SUMIFS(I:I,C:C,C2210,B:B,B2210,E:E,"BCG")   <- as written in L2210  fmt #,##0
        values: L=3163149.36
[2211] A="COD" | C="Democratic Republic of the Congo" | D="Ituri" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.801, G=0.667, H=0.904, I=148885.9
    L  =SUMIFS(I:I,C:C,C2211,B:B,B2211,E:E,"BCG")   <- as written in L2211  fmt #,##0
        values: L=3208300.2
[2212] A="COD" | C="Democratic Republic of the Congo" | D="Ituri" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.785, G=0.62, H=0.897, I=151085.5
    L  =SUMIFS(I:I,C:C,C2212,B:B,B2212,E:E,"BCG")   <- as written in L2212  fmt #,##0
        values: L=3255698.3
[2213] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.634, G=0.61, H=0.656, I=107182.7
    L  =SUMIFS(I:I,C:C,C2213,B:B,B2213,E:E,"BCG")   <- as written in L2213  fmt #,##0
        values: L=3141248.35
[2214] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.708, G=0.686, H=0.728, I=107474.2
    L  =SUMIFS(I:I,C:C,C2214,B:B,B2214,E:E,"BCG")   <- as written in L2214  fmt #,##0
        values: L=3149923.81
[2215] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.736, G=0.629, H=0.822, I=107924.4
    L  =SUMIFS(I:I,C:C,C2215,B:B,B2215,E:E,"BCG")   <- as written in L2215  fmt #,##0
        values: L=3163149.36
[2216] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.751, G=0.638, H=0.849, I=109445.2
    L  =SUMIFS(I:I,C:C,C2216,B:B,B2216,E:E,"BCG")   <- as written in L2216  fmt #,##0
        values: L=3208300.2
[2217] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.747, G=0.612, H=0.858, I=111062.1
    L  =SUMIFS(I:I,C:C,C2217,B:B,B2217,E:E,"BCG")   <- as written in L2217  fmt #,##0
        values: L=3255698.3
[2218] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.821, G=0.806, H=0.838, I=125956.6
    L  =SUMIFS(I:I,C:C,C2218,B:B,B2218,E:E,"BCG")   <- as written in L2218  fmt #,##0
        values: L=3141248.35
[2219] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.875, G=0.862, H=0.887, I=126297.9
    L  =SUMIFS(I:I,C:C,C2219,B:B,B2219,E:E,"BCG")   <- as written in L2219  fmt #,##0
        values: L=3149923.81
[2220] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.869, G=0.788, H=0.924, I=126826.3
    L  =SUMIFS(I:I,C:C,C2220,B:B,B2220,E:E,"BCG")   <- as written in L2220  fmt #,##0
        values: L=3163149.36
[2221] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.86, G=0.739, H=0.935, I=128615.2
    L  =SUMIFS(I:I,C:C,C2221,B:B,B2221,E:E,"BCG")   <- as written in L2221  fmt #,##0
        values: L=3208300.2
[2222] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.844, G=0.723, H=0.933, I=130515.3
    L  =SUMIFS(I:I,C:C,C2222,B:B,B2222,E:E,"BCG")   <- as written in L2222  fmt #,##0
        values: L=3255698.3
[2223] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Oriental" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2021, F=0.657, G=0.622, H=0.695, I=116620
    L  =SUMIFS(I:I,C:C,C2223,B:B,B2223,E:E,"BCG")   <- as written in L2223  fmt #,##0
        values: L=3141248.35
[2224] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Oriental" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2022, F=0.756, G=0.727, H=0.779, I=116926.5
    L  =SUMIFS(I:I,C:C,C2224,B:B,B2224,E:E,"BCG")   <- as written in L2224  fmt #,##0
        values: L=3149923.81
[2225] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Oriental" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2023, F=0.779, G=0.586, H=0.908, I=117415.3
    L  =SUMIFS(I:I,C:C,C2225,B:B,B2225,E:E,"BCG")   <- as written in L2225  fmt #,##0
        values: L=3163149.36
[2226] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Oriental" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2024, F=0.803, G=0.561, H=0.938, I=119072.7
    L  =SUMIFS(I:I,C:C,C2226,B:B,B2226,E:E,"BCG")   <- as written in L2226  fmt #,##0
        values: L=3208300.2
[2227] A="COD" | C="Democratic Republic of the Congo" | D="Kasaï-Oriental" | E="BCG" | J="Democratic Republic of the Congo" | K="Naâma"
    B,F:I  entered values: B=2025, F=0.8, G=0.533, H=0.943, I=120831.9
    L  =SUMIFS(I:I,C:C,C2227,B:B,B2227,E:E,"BCG")   <- as written in L2227  fmt #,##0
        values: L=3255698.3
[2228] A="COD" | C="Democratic Republic of the Congo" | D="Kinshasa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.969, G=0.961, H=0.975, I=289523.1
    L  =SUMIFS(I:I,C:C,C2228,B:B,B2228,E:E,"BCG")   <- as written in L2228  fmt #,##0
        values: L=3141248.35
[2229] A="COD" | C="Democratic Republic of the Congo" | D="Kinshasa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.965, G=0.959, H=0.97, I=290282.6
    L  =SUMIFS(I:I,C:C,C2229,B:B,B2229,E:E,"BCG")   <- as written in L2229  fmt #,##0
        values: L=3149923.81
[2230] A="COD" | C="Democratic Republic of the Congo" | D="Kinshasa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.96, G=0.909, H=0.987, I=291505.7
    L  =SUMIFS(I:I,C:C,C2230,B:B,B2230,E:E,"BCG")   <- as written in L2230  fmt #,##0
        values: L=3163149.36
[2231] A="COD" | C="Democratic Republic of the Congo" | D="Kinshasa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.954, G=0.87, H=0.989, I=295663.3
    L  =SUMIFS(I:I,C:C,C2231,B:B,B2231,E:E,"BCG")   <- as written in L2231  fmt #,##0
        values: L=3208300.2
[2232] A="COD" | C="Democratic Republic of the Congo" | D="Kinshasa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.941, G=0.802, H=0.989, I=300031.3
    L  =SUMIFS(I:I,C:C,C2232,B:B,B2232,E:E,"BCG")   <- as written in L2232  fmt #,##0
        values: L=3255698.3
[2233] A="COD" | C="Democratic Republic of the Congo" | D="Kongo-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.784, G=0.766, H=0.799, I=204146.1
    L  =SUMIFS(I:I,C:C,C2233,B:B,B2233,E:E,"BCG")   <- as written in L2233  fmt #,##0
        values: L=3141248.35
[2234] A="COD" | C="Democratic Republic of the Congo" | D="Kongo-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.806, G=0.789, H=0.821, I=204686.4
    L  =SUMIFS(I:I,C:C,C2234,B:B,B2234,E:E,"BCG")   <- as written in L2234  fmt #,##0
        values: L=3149923.81
[2235] A="COD" | C="Democratic Republic of the Congo" | D="Kongo-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.836, G=0.748, H=0.898, I=205541
    L  =SUMIFS(I:I,C:C,C2235,B:B,B2235,E:E,"BCG")   <- as written in L2235  fmt #,##0
        values: L=3163149.36
[2236] A="COD" | C="Democratic Republic of the Congo" | D="Kongo-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.849, G=0.751, H=0.922, I=208443.8
    L  =SUMIFS(I:I,C:C,C2236,B:B,B2236,E:E,"BCG")   <- as written in L2236  fmt #,##0
        values: L=3208300.2
[2237] A="COD" | C="Democratic Republic of the Congo" | D="Kongo-Central" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.846, G=0.721, H=0.928, I=211523.2
    L  =SUMIFS(I:I,C:C,C2237,B:B,B2237,E:E,"BCG")   <- as written in L2237  fmt #,##0
        values: L=3255698.3
[2238] A="COD" | C="Democratic Republic of the Congo" | D="Kwango" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.83, G=0.811, H=0.847, I=91513.62
    L  =SUMIFS(I:I,C:C,C2238,B:B,B2238,E:E,"BCG")   <- as written in L2238  fmt #,##0
        values: L=3141248.35
[2239] A="COD" | C="Democratic Republic of the Congo" | D="Kwango" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.845, G=0.825, H=0.862, I=91754.59
    L  =SUMIFS(I:I,C:C,C2239,B:B,B2239,E:E,"BCG")   <- as written in L2239  fmt #,##0
        values: L=3149923.81
[2240] A="COD" | C="Democratic Republic of the Congo" | D="Kwango" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.847, G=0.788, H=0.892, I=92138.13
    L  =SUMIFS(I:I,C:C,C2240,B:B,B2240,E:E,"BCG")   <- as written in L2240  fmt #,##0
        values: L=3163149.36
[2241] A="COD" | C="Democratic Republic of the Congo" | D="Kwango" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.842, G=0.757, H=0.904, I=93443.07
    L  =SUMIFS(I:I,C:C,C2241,B:B,B2241,E:E,"BCG")   <- as written in L2241  fmt #,##0
        values: L=3208300.2
[2242] A="COD" | C="Democratic Republic of the Congo" | D="Kwango" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.823, G=0.721, H=0.902, I=94823.56
    L  =SUMIFS(I:I,C:C,C2242,B:B,B2242,E:E,"BCG")   <- as written in L2242  fmt #,##0
        values: L=3255698.3
[2243] A="COD" | C="Democratic Republic of the Congo" | D="Kwilu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.822, G=0.803, H=0.84, I=234594.1
    L  =SUMIFS(I:I,C:C,C2243,B:B,B2243,E:E,"BCG")   <- as written in L2243  fmt #,##0
        values: L=3141248.35
[2244] A="COD" | C="Democratic Republic of the Congo" | D="Kwilu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.901, G=0.891, H=0.912, I=235235
    L  =SUMIFS(I:I,C:C,C2244,B:B,B2244,E:E,"BCG")   <- as written in L2244  fmt #,##0
        values: L=3149923.81
[2245] A="COD" | C="Democratic Republic of the Congo" | D="Kwilu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.893, G=0.846, H=0.931, I=236243.6
    L  =SUMIFS(I:I,C:C,C2245,B:B,B2245,E:E,"BCG")   <- as written in L2245  fmt #,##0
        values: L=3163149.36
[2246] A="COD" | C="Democratic Republic of the Congo" | D="Kwilu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.88, G=0.807, H=0.934, I=239617.4
    L  =SUMIFS(I:I,C:C,C2246,B:B,B2246,E:E,"BCG")   <- as written in L2246  fmt #,##0
        values: L=3208300.2
[2247] A="COD" | C="Democratic Republic of the Congo" | D="Kwilu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.856, G=0.768, H=0.924, I=243157.4
    L  =SUMIFS(I:I,C:C,C2247,B:B,B2247,E:E,"BCG")   <- as written in L2247  fmt #,##0
        values: L=3255698.3
[2248] A="COD" | C="Democratic Republic of the Congo" | D="Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.71, G=0.688, H=0.733, I=91264.93
    L  =SUMIFS(I:I,C:C,C2248,B:B,B2248,E:E,"BCG")   <- as written in L2248  fmt #,##0
        values: L=3141248.35
[2249] A="COD" | C="Democratic Republic of the Congo" | D="Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.751, G=0.729, H=0.772, I=91512.55
    L  =SUMIFS(I:I,C:C,C2249,B:B,B2249,E:E,"BCG")   <- as written in L2249  fmt #,##0
        values: L=3149923.81
[2250] A="COD" | C="Democratic Republic of the Congo" | D="Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.779, G=0.676, H=0.867, I=91900.86
    L  =SUMIFS(I:I,C:C,C2250,B:B,B2250,E:E,"BCG")   <- as written in L2250  fmt #,##0
        values: L=3163149.36
[2251] A="COD" | C="Democratic Republic of the Congo" | D="Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.794, G=0.678, H=0.891, I=93205.87
    L  =SUMIFS(I:I,C:C,C2251,B:B,B2251,E:E,"BCG")   <- as written in L2251  fmt #,##0
        values: L=3208300.2
[2252] A="COD" | C="Democratic Republic of the Congo" | D="Lomami" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.791, G=0.65, H=0.892, I=94582.86
    L  =SUMIFS(I:I,C:C,C2252,B:B,B2252,E:E,"BCG")   <- as written in L2252  fmt #,##0
        values: L=3255698.3
[2253] A="COD" | C="Democratic Republic of the Congo" | D="Lualaba" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2021, F=0.715, G=0.692, H=0.74, I=87422.2
    L  =SUMIFS(I:I,C:C,C2253,B:B,B2253,E:E,"BCG")   <- as written in L2253  fmt #,##0
        values: L=3141248.35
[2254] A="COD" | C="Democratic Republic of the Congo" | D="Lualaba" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2022, F=0.75, G=0.727, H=0.773, I=87655.56
    L  =SUMIFS(I:I,C:C,C2254,B:B,B2254,E:E,"BCG")   <- as written in L2254  fmt #,##0
        values: L=3149923.81
[2255] A="COD" | C="Democratic Republic of the Congo" | D="Lualaba" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2023, F=0.788, G=0.718, H=0.84, I=88028.78
    L  =SUMIFS(I:I,C:C,C2255,B:B,B2255,E:E,"BCG")   <- as written in L2255  fmt #,##0
        values: L=3163149.36
[2256] A="COD" | C="Democratic Republic of the Congo" | D="Lualaba" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2024, F=0.802, G=0.715, H=0.871, I=89284.14
    L  =SUMIFS(I:I,C:C,C2256,B:B,B2256,E:E,"BCG")   <- as written in L2256  fmt #,##0
        values: L=3208300.2
[2257] A="COD" | C="Democratic Republic of the Congo" | D="Lualaba" | E="BCG" | J="Democratic Republic of the Congo" | K="Oran"
    B,F:I  entered values: B=2025, F=0.801, G=0.71, H=0.871, I=90603.19
    L  =SUMIFS(I:I,C:C,C2257,B:B,B2257,E:E,"BCG")   <- as written in L2257  fmt #,##0
        values: L=3255698.3
[2258] A="COD" | C="Democratic Republic of the Congo" | D="Maï-Ndombe" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.652, G=0.628, H=0.678, I=78576.4
    L  =SUMIFS(I:I,C:C,C2258,B:B,B2258,E:E,"BCG")   <- as written in L2258  fmt #,##0
        values: L=3141248.35
[2259] A="COD" | C="Democratic Republic of the Congo" | D="Maï-Ndombe" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.693, G=0.667, H=0.717, I=78777.87
    L  =SUMIFS(I:I,C:C,C2259,B:B,B2259,E:E,"BCG")   <- as written in L2259  fmt #,##0
        values: L=3149923.81
[2260] A="COD" | C="Democratic Republic of the Congo" | D="Maï-Ndombe" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.714, G=0.642, H=0.783, I=79098.96
    L  =SUMIFS(I:I,C:C,C2260,B:B,B2260,E:E,"BCG")   <- as written in L2260  fmt #,##0
        values: L=3163149.36
[2261] A="COD" | C="Democratic Republic of the Congo" | D="Maï-Ndombe" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.723, G=0.634, H=0.813, I=80212.62
    L  =SUMIFS(I:I,C:C,C2261,B:B,B2261,E:E,"BCG")   <- as written in L2261  fmt #,##0
        values: L=3208300.2
[2262] A="COD" | C="Democratic Republic of the Congo" | D="Maï-Ndombe" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.713, G=0.607, H=0.809, I=81397.65
    L  =SUMIFS(I:I,C:C,C2262,B:B,B2262,E:E,"BCG")   <- as written in L2262  fmt #,##0
        values: L=3255698.3
[2263] A="COD" | C="Democratic Republic of the Congo" | D="Maniema" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.347, G=0.326, H=0.371, I=85933.18
    L  =SUMIFS(I:I,C:C,C2263,B:B,B2263,E:E,"BCG")   <- as written in L2263  fmt #,##0
        values: L=3141248.35
[2264] A="COD" | C="Democratic Republic of the Congo" | D="Maniema" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.464, G=0.439, H=0.488, I=86232.39
    L  =SUMIFS(I:I,C:C,C2264,B:B,B2264,E:E,"BCG")   <- as written in L2264  fmt #,##0
        values: L=3149923.81
[2265] A="COD" | C="Democratic Republic of the Congo" | D="Maniema" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.54, G=0.434, H=0.656, I=86650.46
    L  =SUMIFS(I:I,C:C,C2265,B:B,B2265,E:E,"BCG")   <- as written in L2265  fmt #,##0
        values: L=3163149.36
[2266] A="COD" | C="Democratic Republic of the Congo" | D="Maniema" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.586, G=0.438, H=0.706, I=87927.32
    L  =SUMIFS(I:I,C:C,C2266,B:B,B2266,E:E,"BCG")   <- as written in L2266  fmt #,##0
        values: L=3208300.2
[2267] A="COD" | C="Democratic Republic of the Congo" | D="Maniema" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.596, G=0.45, H=0.73, I=89226.33
    L  =SUMIFS(I:I,C:C,C2267,B:B,B2267,E:E,"BCG")   <- as written in L2267  fmt #,##0
        values: L=3255698.3
[2268] A="COD" | C="Democratic Republic of the Congo" | D="Mongala" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.36, G=0.332, H=0.384, I=69986.06
    L  =SUMIFS(I:I,C:C,C2268,B:B,B2268,E:E,"BCG")   <- as written in L2268  fmt #,##0
        values: L=3141248.35
[2269] A="COD" | C="Democratic Republic of the Congo" | D="Mongala" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.434, G=0.408, H=0.462, I=70182.21
    L  =SUMIFS(I:I,C:C,C2269,B:B,B2269,E:E,"BCG")   <- as written in L2269  fmt #,##0
        values: L=3149923.81
[2270] A="COD" | C="Democratic Republic of the Congo" | D="Mongala" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.507, G=0.381, H=0.618, I=70479.38
    L  =SUMIFS(I:I,C:C,C2270,B:B,B2270,E:E,"BCG")   <- as written in L2270  fmt #,##0
        values: L=3163149.36
[2271] A="COD" | C="Democratic Republic of the Congo" | D="Mongala" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.551, G=0.405, H=0.693, I=71472.92
    L  =SUMIFS(I:I,C:C,C2271,B:B,B2271,E:E,"BCG")   <- as written in L2271  fmt #,##0
        values: L=3208300.2
[2272] A="COD" | C="Democratic Republic of the Congo" | D="Mongala" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.563, G=0.389, H=0.714, I=72528.83
    L  =SUMIFS(I:I,C:C,C2272,B:B,B2272,E:E,"BCG")   <- as written in L2272  fmt #,##0
        values: L=3255698.3
[2273] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.769, G=0.742, H=0.796, I=254043.2
    L  =SUMIFS(I:I,C:C,C2273,B:B,B2273,E:E,"BCG")   <- as written in L2273  fmt #,##0
        values: L=3141248.35
[2274] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.875, G=0.857, H=0.89, I=254784.1
    L  =SUMIFS(I:I,C:C,C2274,B:B,B2274,E:E,"BCG")   <- as written in L2274  fmt #,##0
        values: L=3149923.81
[2275] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.864, G=0.782, H=0.92, I=255912.9
    L  =SUMIFS(I:I,C:C,C2275,B:B,B2275,E:E,"BCG")   <- as written in L2275  fmt #,##0
        values: L=3163149.36
[2276] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.851, G=0.747, H=0.923, I=259586.6
    L  =SUMIFS(I:I,C:C,C2276,B:B,B2276,E:E,"BCG")   <- as written in L2276  fmt #,##0
        values: L=3208300.2
[2277] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.828, G=0.708, H=0.922, I=263421.6
    L  =SUMIFS(I:I,C:C,C2277,B:B,B2277,E:E,"BCG")   <- as written in L2277  fmt #,##0
        values: L=3255698.3
[2278] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.671, G=0.647, H=0.7, I=50722.39
    L  =SUMIFS(I:I,C:C,C2278,B:B,B2278,E:E,"BCG")   <- as written in L2278  fmt #,##0
        values: L=3141248.35
[2279] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.796, G=0.772, H=0.819, I=50852.62
    L  =SUMIFS(I:I,C:C,C2279,B:B,B2279,E:E,"BCG")   <- as written in L2279  fmt #,##0
        values: L=3149923.81
[2280] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.789, G=0.701, H=0.862, I=51016.29
    L  =SUMIFS(I:I,C:C,C2280,B:B,B2280,E:E,"BCG")   <- as written in L2280  fmt #,##0
        values: L=3163149.36
[2281] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.777, G=0.671, H=0.864, I=51781.93
    L  =SUMIFS(I:I,C:C,C2281,B:B,B2281,E:E,"BCG")   <- as written in L2281  fmt #,##0
        values: L=3208300.2
[2282] A="COD" | C="Democratic Republic of the Congo" | D="Nord-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.751, G=0.602, H=0.855, I=52546.94
    L  =SUMIFS(I:I,C:C,C2282,B:B,B2282,E:E,"BCG")   <- as written in L2282  fmt #,##0
        values: L=3255698.3
[2283] A="COD" | C="Democratic Republic of the Congo" | D="Sankuru" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2021, F=0.33, G=0.289, H=0.375, I=78241.19
    L  =SUMIFS(I:I,C:C,C2283,B:B,B2283,E:E,"BCG")   <- as written in L2283  fmt #,##0
        values: L=3141248.35
[2284] A="COD" | C="Democratic Republic of the Congo" | D="Sankuru" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2022, F=0.363, G=0.318, H=0.407, I=78451.39
    L  =SUMIFS(I:I,C:C,C2284,B:B,B2284,E:E,"BCG")   <- as written in L2284  fmt #,##0
        values: L=3149923.81
[2285] A="COD" | C="Democratic Republic of the Congo" | D="Sankuru" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2023, F=0.446, G=0.331, H=0.559, I=78783.1
    L  =SUMIFS(I:I,C:C,C2285,B:B,B2285,E:E,"BCG")   <- as written in L2285  fmt #,##0
        values: L=3163149.36
[2286] A="COD" | C="Democratic Republic of the Congo" | D="Sankuru" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2024, F=0.499, G=0.378, H=0.618, I=79900.05
    L  =SUMIFS(I:I,C:C,C2286,B:B,B2286,E:E,"BCG")   <- as written in L2286  fmt #,##0
        values: L=3208300.2
[2287] A="COD" | C="Democratic Republic of the Congo" | D="Sankuru" | E="BCG" | J="Democratic Republic of the Congo" | K="Ouargla"
    B,F:I  entered values: B=2025, F=0.516, G=0.372, H=0.659, I=81080.47
    L  =SUMIFS(I:I,C:C,C2287,B:B,B2287,E:E,"BCG")   <- as written in L2287  fmt #,##0
        values: L=3255698.3
[2288] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2021, F=0.616, G=0.597, H=0.633, I=228021.7
    L  =SUMIFS(I:I,C:C,C2288,B:B,B2288,E:E,"BCG")   <- as written in L2288  fmt #,##0
        values: L=3141248.35
[2289] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2022, F=0.768, G=0.753, H=0.783, I=228694.3
    L  =SUMIFS(I:I,C:C,C2289,B:B,B2289,E:E,"BCG")   <- as written in L2289  fmt #,##0
        values: L=3149923.81
[2290] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2023, F=0.795, G=0.689, H=0.866, I=229716.6
    L  =SUMIFS(I:I,C:C,C2290,B:B,B2290,E:E,"BCG")   <- as written in L2290  fmt #,##0
        values: L=3163149.36
[2291] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2024, F=0.81, G=0.699, H=0.892, I=233022.4
    L  =SUMIFS(I:I,C:C,C2291,B:B,B2291,E:E,"BCG")   <- as written in L2291  fmt #,##0
        values: L=3208300.2
[2292] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Kivu" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2025, F=0.798, G=0.654, H=0.899, I=236465
    L  =SUMIFS(I:I,C:C,C2292,B:B,B2292,E:E,"BCG")   <- as written in L2292  fmt #,##0
        values: L=3255698.3
[2293] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2021, F=0.578, G=0.551, H=0.605, I=99158.07
    L  =SUMIFS(I:I,C:C,C2293,B:B,B2293,E:E,"BCG")   <- as written in L2293  fmt #,##0
        values: L=3141248.35
[2294] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2022, F=0.661, G=0.637, H=0.685, I=99416.12
    L  =SUMIFS(I:I,C:C,C2294,B:B,B2294,E:E,"BCG")   <- as written in L2294  fmt #,##0
        values: L=3149923.81
[2295] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2023, F=0.689, G=0.564, H=0.803, I=99731.64
    L  =SUMIFS(I:I,C:C,C2295,B:B,B2295,E:E,"BCG")   <- as written in L2295  fmt #,##0
        values: L=3163149.36
[2296] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2024, F=0.695, G=0.527, H=0.825, I=101242.3
    L  =SUMIFS(I:I,C:C,C2296,B:B,B2296,E:E,"BCG")   <- as written in L2296  fmt #,##0
        values: L=3208300.2
[2297] A="COD" | C="Democratic Republic of the Congo" | D="Sud-Ubangi" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2025, F=0.683, G=0.5, H=0.835, I=102738
    L  =SUMIFS(I:I,C:C,C2297,B:B,B2297,E:E,"BCG")   <- as written in L2297  fmt #,##0
        values: L=3255698.3
[2298] A="COD" | C="Democratic Republic of the Congo" | D="Tanganyika" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2021, F=0.638, G=0.608, H=0.667, I=104539.2
    L  =SUMIFS(I:I,C:C,C2298,B:B,B2298,E:E,"BCG")   <- as written in L2298  fmt #,##0
        values: L=3141248.35
[2299] A="COD" | C="Democratic Republic of the Congo" | D="Tanganyika" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2022, F=0.773, G=0.745, H=0.798, I=104826.1
    L  =SUMIFS(I:I,C:C,C2299,B:B,B2299,E:E,"BCG")   <- as written in L2299  fmt #,##0
        values: L=3149923.81
[2300] A="COD" | C="Democratic Republic of the Congo" | D="Tanganyika" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2023, F=0.787, G=0.715, H=0.85, I=105279.7
    L  =SUMIFS(I:I,C:C,C2300,B:B,B2300,E:E,"BCG")   <- as written in L2300  fmt #,##0
        values: L=3163149.36
[2301] A="COD" | C="Democratic Republic of the Congo" | D="Tanganyika" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2024, F=0.791, G=0.702, H=0.86, I=106787.4
    L  =SUMIFS(I:I,C:C,C2301,B:B,B2301,E:E,"BCG")   <- as written in L2301  fmt #,##0
        values: L=3208300.2
[2302] A="COD" | C="Democratic Republic of the Congo" | D="Tanganyika" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2025, F=0.776, G=0.678, H=0.857, I=108365
    L  =SUMIFS(I:I,C:C,C2302,B:B,B2302,E:E,"BCG")   <- as written in L2302  fmt #,##0
        values: L=3255698.3
[2303] A="COD" | C="Democratic Republic of the Congo" | D="Tshopo" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2021, F=0.287, G=0.268, H=0.309, I=94220.36
    L  =SUMIFS(I:I,C:C,C2303,B:B,B2303,E:E,"BCG")   <- as written in L2303  fmt #,##0
        values: L=3141248.35
[2304] A="COD" | C="Democratic Republic of the Congo" | D="Tshopo" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2022, F=0.534, G=0.511, H=0.557, I=94502.53
    L  =SUMIFS(I:I,C:C,C2304,B:B,B2304,E:E,"BCG")   <- as written in L2304  fmt #,##0
        values: L=3149923.81
[2305] A="COD" | C="Democratic Republic of the Congo" | D="Tshopo" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2023, F=0.582, G=0.462, H=0.683, I=94907.1
    L  =SUMIFS(I:I,C:C,C2305,B:B,B2305,E:E,"BCG")   <- as written in L2305  fmt #,##0
        values: L=3163149.36
[2306] A="COD" | C="Democratic Republic of the Congo" | D="Tshopo" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2024, F=0.605, G=0.466, H=0.721, I=96240.42
    L  =SUMIFS(I:I,C:C,C2306,B:B,B2306,E:E,"BCG")   <- as written in L2306  fmt #,##0
        values: L=3208300.2
[2307] A="COD" | C="Democratic Republic of the Congo" | D="Tshopo" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2025, F=0.603, G=0.445, H=0.732, I=97662.24
    L  =SUMIFS(I:I,C:C,C2307,B:B,B2307,E:E,"BCG")   <- as written in L2307  fmt #,##0
        values: L=3255698.3
[2308] A="COD" | C="Democratic Republic of the Congo" | D="Tshuapa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2021, F=0.437, G=0.411, H=0.465, I=64336.51
    L  =SUMIFS(I:I,C:C,C2308,B:B,B2308,E:E,"BCG")   <- as written in L2308  fmt #,##0
        values: L=3141248.35
[2309] A="COD" | C="Democratic Republic of the Congo" | D="Tshuapa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2022, F=0.478, G=0.447, H=0.506, I=64515.06
    L  =SUMIFS(I:I,C:C,C2309,B:B,B2309,E:E,"BCG")   <- as written in L2309  fmt #,##0
        values: L=3149923.81
[2310] A="COD" | C="Democratic Republic of the Congo" | D="Tshuapa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2023, F=0.536, G=0.431, H=0.621, I=64786.23
    L  =SUMIFS(I:I,C:C,C2310,B:B,B2310,E:E,"BCG")   <- as written in L2310  fmt #,##0
        values: L=3163149.36
[2311] A="COD" | C="Democratic Republic of the Congo" | D="Tshuapa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2024, F=0.568, G=0.454, H=0.673, I=65697.61
    L  =SUMIFS(I:I,C:C,C2311,B:B,B2311,E:E,"BCG")   <- as written in L2311  fmt #,##0
        values: L=3208300.2
[2312] A="COD" | C="Democratic Republic of the Congo" | D="Tshuapa" | E="BCG" | J="Democratic Republic of the Congo" | K="Oum el Bouaghi"
    B,F:I  entered values: B=2025, F=0.574, G=0.447, H=0.698, I=66668.2
    L  =SUMIFS(I:I,C:C,C2312,B:B,B2312,E:E,"BCG")   <- as written in L2312  fmt #,##0
        values: L=3255698.3
[2943] A="ETH" | C="Ethiopia" | D="Addis Abeba" | E="BCG" | J="Ethiopia" | K="Bié" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.94, G=0.906, H=0.969, I=42927.91
    L  =SUMIFS(I:I,C:C,C2943,B:B,B2943,E:E,"BCG")   <- as written in L2943  fmt #,##0
        values: L=3331589.03
[2944] A="ETH" | C="Ethiopia" | D="Addis Abeba" | E="BCG" | J="Ethiopia" | K="Bié" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.945, G=0.882, H=0.981, I=40796.5
    L  =SUMIFS(I:I,C:C,C2944,B:B,B2944,E:E,"BCG")   <- as written in L2944  fmt #,##0
        values: L=3361579.03
[2945] A="ETH" | C="Ethiopia" | D="Addis Abeba" | E="BCG" | J="Ethiopia" | K="Bié" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.959, G=0.898, H=0.989, I=38860.77
    L  =SUMIFS(I:I,C:C,C2945,B:B,B2945,E:E,"BCG")   <- as written in L2945  fmt #,##0
        values: L=3397956.72
[2946] A="ETH" | C="Ethiopia" | D="Addis Abeba" | E="BCG" | J="Ethiopia" | K="Bié" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.962, G=0.893, H=0.992, I=37506.05
    L  =SUMIFS(I:I,C:C,C2946,B:B,B2946,E:E,"BCG")   <- as written in L2946  fmt #,##0
        values: L=3459494.09
[2947] A="ETH" | C="Ethiopia" | D="Addis Abeba" | E="BCG" | J="Ethiopia" | K="Bié" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.966, G=0.897, H=0.995, I=36144.04
    L  =SUMIFS(I:I,C:C,C2947,B:B,B2947,E:E,"BCG")   <- as written in L2947  fmt #,##0
        values: L=3518143.28
[2948] A="ETH" | C="Ethiopia" | D="Afar" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.319, G=0.262, H=0.377, I=71510.26
    L  =SUMIFS(I:I,C:C,C2948,B:B,B2948,E:E,"BCG")   <- as written in L2948  fmt #,##0
        values: L=3331589.03
[2949] A="ETH" | C="Ethiopia" | D="Afar" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.376, G=0.275, H=0.483, I=72517.99
    L  =SUMIFS(I:I,C:C,C2949,B:B,B2949,E:E,"BCG")   <- as written in L2949  fmt #,##0
        values: L=3361579.03
[2950] A="ETH" | C="Ethiopia" | D="Afar" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.432, G=0.311, H=0.559, I=73617.97
    L  =SUMIFS(I:I,C:C,C2950,B:B,B2950,E:E,"BCG")   <- as written in L2950  fmt #,##0
        values: L=3397956.72
[2951] A="ETH" | C="Ethiopia" | D="Afar" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.447, G=0.305, H=0.581, I=74947.53
    L  =SUMIFS(I:I,C:C,C2951,B:B,B2951,E:E,"BCG")   <- as written in L2951  fmt #,##0
        values: L=3459494.09
[2952] A="ETH" | C="Ethiopia" | D="Afar" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.478, G=0.331, H=0.63, I=76305.54
    L  =SUMIFS(I:I,C:C,C2952,B:B,B2952,E:E,"BCG")   <- as written in L2952  fmt #,##0
        values: L=3518143.28
[2953] A="ETH" | C="Ethiopia" | D="Amhara" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.827, G=0.786, H=0.862, I=562895.7
    L  =SUMIFS(I:I,C:C,C2953,B:B,B2953,E:E,"BCG")   <- as written in L2953  fmt #,##0
        values: L=3331589.03
[2954] A="ETH" | C="Ethiopia" | D="Amhara" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.843, G=0.784, H=0.892, I=564309.1
    L  =SUMIFS(I:I,C:C,C2954,B:B,B2954,E:E,"BCG")   <- as written in L2954  fmt #,##0
        values: L=3361579.03
[2955] A="ETH" | C="Ethiopia" | D="Amhara" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.855, G=0.794, H=0.91, I=567873.4
    L  =SUMIFS(I:I,C:C,C2955,B:B,B2955,E:E,"BCG")   <- as written in L2955  fmt #,##0
        values: L=3397956.72
[2956] A="ETH" | C="Ethiopia" | D="Amhara" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.842, G=0.762, H=0.909, I=576066.9
    L  =SUMIFS(I:I,C:C,C2956,B:B,B2956,E:E,"BCG")   <- as written in L2956  fmt #,##0
        values: L=3459494.09
[2957] A="ETH" | C="Ethiopia" | D="Amhara" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.866, G=0.785, H=0.928, I=582377.8
    L  =SUMIFS(I:I,C:C,C2957,B:B,B2957,E:E,"BCG")   <- as written in L2957  fmt #,##0
        values: L=3518143.28
[2958] A="ETH" | C="Ethiopia" | D="Benishangul Gumuz" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.843, G=0.783, H=0.893, I=41494.28
    L  =SUMIFS(I:I,C:C,C2958,B:B,B2958,E:E,"BCG")   <- as written in L2958  fmt #,##0
        values: L=3331589.03
[2959] A="ETH" | C="Ethiopia" | D="Benishangul Gumuz" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.863, G=0.781, H=0.925, I=41654.93
    L  =SUMIFS(I:I,C:C,C2959,B:B,B2959,E:E,"BCG")   <- as written in L2959  fmt #,##0
        values: L=3361579.03
[2960] A="ETH" | C="Ethiopia" | D="Benishangul Gumuz" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.891, G=0.809, H=0.947, I=41967.54
    L  =SUMIFS(I:I,C:C,C2960,B:B,B2960,E:E,"BCG")   <- as written in L2960  fmt #,##0
        values: L=3397956.72
[2961] A="ETH" | C="Ethiopia" | D="Benishangul Gumuz" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.902, G=0.817, H=0.954, I=42783.22
    L  =SUMIFS(I:I,C:C,C2961,B:B,B2961,E:E,"BCG")   <- as written in L2961  fmt #,##0
        values: L=3459494.09
[2962] A="ETH" | C="Ethiopia" | D="Benishangul Gumuz" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.903, G=0.816, H=0.957, I=43531.73
    L  =SUMIFS(I:I,C:C,C2962,B:B,B2962,E:E,"BCG")   <- as written in L2962  fmt #,##0
        values: L=3518143.28
[2963] A="ETH" | C="Ethiopia" | D="Central" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.717, G=0.607, H=0.813, I=201701
    L  =SUMIFS(I:I,C:C,C2963,B:B,B2963,E:E,"BCG")   <- as written in L2963  fmt #,##0
        values: L=3331589.03
[2964] A="ETH" | C="Ethiopia" | D="Central" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.741, G=0.573, H=0.862, I=200573.8
    L  =SUMIFS(I:I,C:C,C2964,B:B,B2964,E:E,"BCG")   <- as written in L2964  fmt #,##0
        values: L=3361579.03
[2965] A="ETH" | C="Ethiopia" | D="Central" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.793, G=0.583, H=0.911, I=199850.5
    L  =SUMIFS(I:I,C:C,C2965,B:B,B2965,E:E,"BCG")   <- as written in L2965  fmt #,##0
        values: L=3397956.72
[2966] A="ETH" | C="Ethiopia" | D="Central" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.805, G=0.616, H=0.929, I=200872.1
    L  =SUMIFS(I:I,C:C,C2966,B:B,B2966,E:E,"BCG")   <- as written in L2966  fmt #,##0
        values: L=3459494.09
[2967] A="ETH" | C="Ethiopia" | D="Central" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.824, G=0.624, H=0.942, I=202035
    L  =SUMIFS(I:I,C:C,C2967,B:B,B2967,E:E,"BCG")   <- as written in L2967  fmt #,##0
        values: L=3518143.28
[2968] A="ETH" | C="Ethiopia" | D="Dire Dawa" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.924, G=0.878, H=0.958, I=10171.24
    L  =SUMIFS(I:I,C:C,C2968,B:B,B2968,E:E,"BCG")   <- as written in L2968  fmt #,##0
        values: L=3331589.03
[2969] A="ETH" | C="Ethiopia" | D="Dire Dawa" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.931, G=0.848, H=0.976, I=9994.99
    L  =SUMIFS(I:I,C:C,C2969,B:B,B2969,E:E,"BCG")   <- as written in L2969  fmt #,##0
        values: L=3361579.03
[2970] A="ETH" | C="Ethiopia" | D="Dire Dawa" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.948, G=0.858, H=0.986, I=9846.75
    L  =SUMIFS(I:I,C:C,C2970,B:B,B2970,E:E,"BCG")   <- as written in L2970  fmt #,##0
        values: L=3397956.72
[2971] A="ETH" | C="Ethiopia" | D="Dire Dawa" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.953, G=0.861, H=0.989, I=9825.28
    L  =SUMIFS(I:I,C:C,C2971,B:B,B2971,E:E,"BCG")   <- as written in L2971  fmt #,##0
        values: L=3459494.09
[2972] A="ETH" | C="Ethiopia" | D="Dire Dawa" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.949, G=0.846, H=0.991, I=9794.51
    L  =SUMIFS(I:I,C:C,C2972,B:B,B2972,E:E,"BCG")   <- as written in L2972  fmt #,##0
        values: L=3518143.28
[2973] A="ETH" | C:D="Ethiopia" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.712, G=0.668, H=0.753
    L  =SUMIFS(I:I,C:C,C2973,B:B,B2973,E:E,"BCG")   <- as written in L2973  fmt #,##0
        values: L=3331589.03
    I  EMPTY (no value, no formula)
[2974] A="ETH" | C:D="Ethiopia" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.732, G=0.686, H=0.778
    L  =SUMIFS(I:I,C:C,C2974,B:B,B2974,E:E,"BCG")   <- as written in L2974  fmt #,##0
        values: L=3361579.03
    I  EMPTY (no value, no formula)
[2975] A="ETH" | C:D="Ethiopia" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.772, G=0.723, H=0.821
    L  =SUMIFS(I:I,C:C,C2975,B:B,B2975,E:E,"BCG")   <- as written in L2975  fmt #,##0
        values: L=3397956.72
    I  EMPTY (no value, no formula)
[2976] A="ETH" | C:D="Ethiopia" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.776, G=0.715, H=0.831
    L  =SUMIFS(I:I,C:C,C2976,B:B,B2976,E:E,"BCG")   <- as written in L2976  fmt #,##0
        values: L=3459494.09
    I  EMPTY (no value, no formula)
[2977] A="ETH" | C:D="Ethiopia" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.802, G=0.73, H=0.861
    L  =SUMIFS(I:I,C:C,C2977,B:B,B2977,E:E,"BCG")   <- as written in L2977  fmt #,##0
        values: L=3518143.28
    I  EMPTY (no value, no formula)
[2978] A="ETH" | C="Ethiopia" | D="Gambela" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.779, G=0.698, H=0.85, I=11444.58
    L  =SUMIFS(I:I,C:C,C2978,B:B,B2978,E:E,"BCG")   <- as written in L2978  fmt #,##0
        values: L=3331589.03
[2979] A="ETH" | C="Ethiopia" | D="Gambela" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.779, G=0.665, H=0.876, I=11551.61
    L  =SUMIFS(I:I,C:C,C2979,B:B,B2979,E:E,"BCG")   <- as written in L2979  fmt #,##0
        values: L=3361579.03
[2980] A="ETH" | C="Ethiopia" | D="Gambela" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.736, G=0.591, H=0.847, I=11691.27
    L  =SUMIFS(I:I,C:C,C2980,B:B,B2980,E:E,"BCG")   <- as written in L2980  fmt #,##0
        values: L=3397956.72
[2981] A="ETH" | C="Ethiopia" | D="Gambela" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.775, G=0.604, H=0.891, I=11924.19
    L  =SUMIFS(I:I,C:C,C2981,B:B,B2981,E:E,"BCG")   <- as written in L2981  fmt #,##0
        values: L=3459494.09
[2982] A="ETH" | C="Ethiopia" | D="Gambela" | E="BCG" | J="Ethiopia" | K="Cabinda" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.794, G=0.641, H=0.915, I=12112.91
    L  =SUMIFS(I:I,C:C,C2982,B:B,B2982,E:E,"BCG")   <- as written in L2982  fmt #,##0
        values: L=3518143.28
[2983] A="ETH" | C="Ethiopia" | D="Harari" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.779, G=0.675, H=0.858, I=6664.57
    L  =SUMIFS(I:I,C:C,C2983,B:B,B2983,E:E,"BCG")   <- as written in L2983  fmt #,##0
        values: L=3331589.03
[2984] A="ETH" | C="Ethiopia" | D="Harari" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.797, G=0.613, H=0.919, I=6604.32
    L  =SUMIFS(I:I,C:C,C2984,B:B,B2984,E:E,"BCG")   <- as written in L2984  fmt #,##0
        values: L=3361579.03
[2985] A="ETH" | C="Ethiopia" | D="Harari" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.84, G=0.635, H=0.953, I=6568.28
    L  =SUMIFS(I:I,C:C,C2985,B:B,B2985,E:E,"BCG")   <- as written in L2985  fmt #,##0
        values: L=3397956.72
[2986] A="ETH" | C="Ethiopia" | D="Harari" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.846, G=0.608, H=0.965, I=6608.98
    L  =SUMIFS(I:I,C:C,C2986,B:B,B2986,E:E,"BCG")   <- as written in L2986  fmt #,##0
        values: L=3459494.09
[2987] A="ETH" | C="Ethiopia" | D="Harari" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.864, G=0.64, H=0.974, I=6638.15
    L  =SUMIFS(I:I,C:C,C2987,B:B,B2987,E:E,"BCG")   <- as written in L2987  fmt #,##0
        values: L=3518143.28
[2988] A="ETH" | C="Ethiopia" | D="Oromia" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.684, G=0.639, H=0.73, I=1392622
    L  =SUMIFS(I:I,C:C,C2988,B:B,B2988,E:E,"BCG")   <- as written in L2988  fmt #,##0
        values: L=3331589.03
[2989] A="ETH" | C="Ethiopia" | D="Oromia" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.7, G=0.628, H=0.764, I=1416431
    L  =SUMIFS(I:I,C:C,C2989,B:B,B2989,E:E,"BCG")   <- as written in L2989  fmt #,##0
        values: L=3361579.03
[2990] A="ETH" | C="Ethiopia" | D="Oromia" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.743, G=0.66, H=0.809, I=1441666
    L  =SUMIFS(I:I,C:C,C2990,B:B,B2990,E:E,"BCG")   <- as written in L2990  fmt #,##0
        values: L=3397956.72
[2991] A="ETH" | C="Ethiopia" | D="Oromia" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.749, G=0.66, H=0.826, I=1476420
    L  =SUMIFS(I:I,C:C,C2991,B:B,B2991,E:E,"BCG")   <- as written in L2991  fmt #,##0
        values: L=3459494.09
[2992] A="ETH" | C="Ethiopia" | D="Oromia" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.784, G=0.696, H=0.86, I=1510127
    L  =SUMIFS(I:I,C:C,C2992,B:B,B2992,E:E,"BCG")   <- as written in L2992  fmt #,##0
        values: L=3518143.28
[2993] A="ETH" | C="Ethiopia" | D="Sidama" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.722, G=0.599, H=0.822, I=177161.3
    L  =SUMIFS(I:I,C:C,C2993,B:B,B2993,E:E,"BCG")   <- as written in L2993  fmt #,##0
        values: L=3331589.03
[2994] A="ETH" | C="Ethiopia" | D="Sidama" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.736, G=0.561, H=0.861, I=179438.1
    L  =SUMIFS(I:I,C:C,C2994,B:B,B2994,E:E,"BCG")   <- as written in L2994  fmt #,##0
        values: L=3361579.03
[2995] A="ETH" | C="Ethiopia" | D="Sidama" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.785, G=0.585, H=0.911, I=181880.9
    L  =SUMIFS(I:I,C:C,C2995,B:B,B2995,E:E,"BCG")   <- as written in L2995  fmt #,##0
        values: L=3397956.72
[2996] A="ETH" | C="Ethiopia" | D="Sidama" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.796, G=0.577, H=0.929, I=185778.9
    L  =SUMIFS(I:I,C:C,C2996,B:B,B2996,E:E,"BCG")   <- as written in L2996  fmt #,##0
        values: L=3459494.09
[2997] A="ETH" | C="Ethiopia" | D="Sidama" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.809, G=0.571, H=0.943, I=189655.6
    L  =SUMIFS(I:I,C:C,C2997,B:B,B2997,E:E,"BCG")   <- as written in L2997  fmt #,##0
        values: L=3518143.28
[2998] A="ETH" | C="Ethiopia" | D="Somali" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.579, G=0.508, H=0.647, I=267129.8
    L  =SUMIFS(I:I,C:C,C2998,B:B,B2998,E:E,"BCG")   <- as written in L2998  fmt #,##0
        values: L=3331589.03
[2999] A="ETH" | C="Ethiopia" | D="Somali" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.593, G=0.519, H=0.667, I=270475.2
    L  =SUMIFS(I:I,C:C,C2999,B:B,B2999,E:E,"BCG")   <- as written in L2999  fmt #,##0
        values: L=3361579.03
[3000] A="ETH" | C="Ethiopia" | D="Somali" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.651, G=0.567, H=0.73, I=274358.6
    L  =SUMIFS(I:I,C:C,C3000,B:B,B3000,E:E,"BCG")   <- as written in L3000  fmt #,##0
        values: L=3397956.72
[3001] A="ETH" | C="Ethiopia" | D="Somali" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.658, G=0.569, H=0.741, I=279750.9
    L  =SUMIFS(I:I,C:C,C3001,B:B,B3001,E:E,"BCG")   <- as written in L3001  fmt #,##0
        values: L=3459494.09
[3002] A="ETH" | C="Ethiopia" | D="Somali" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.691, G=0.601, H=0.775, I=285362.5
    L  =SUMIFS(I:I,C:C,C3002,B:B,B3002,E:E,"BCG")   <- as written in L3002  fmt #,##0
        values: L=3518143.28
[3003] A="ETH" | C="Ethiopia" | D="South" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.712, G=0.619, H=0.797, I=309959.5
    L  =SUMIFS(I:I,C:C,C3003,B:B,B3003,E:E,"BCG")   <- as written in L3003  fmt #,##0
        values: L=3331589.03
[3004] A="ETH" | C="Ethiopia" | D="South" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.737, G=0.616, H=0.85, I=310829.9
    L  =SUMIFS(I:I,C:C,C3004,B:B,B3004,E:E,"BCG")   <- as written in L3004  fmt #,##0
        values: L=3361579.03
[3005] A="ETH" | C="Ethiopia" | D="South" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.791, G=0.648, H=0.895, I=312261.7
    L  =SUMIFS(I:I,C:C,C3005,B:B,B3005,E:E,"BCG")   <- as written in L3005  fmt #,##0
        values: L=3397956.72
[3006] A="ETH" | C="Ethiopia" | D="South" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.804, G=0.66, H=0.919, I=316290.3
    L  =SUMIFS(I:I,C:C,C3006,B:B,B3006,E:E,"BCG")   <- as written in L3006  fmt #,##0
        values: L=3459494.09
[3007] A="ETH" | C="Ethiopia" | D="South" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.819, G=0.664, H=0.926, I=320496.2
    L  =SUMIFS(I:I,C:C,C3007,B:B,B3007,E:E,"BCG")   <- as written in L3007  fmt #,##0
        values: L=3518143.28
[3008] A="ETH" | C="Ethiopia" | D="South West" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.725, G=0.599, H=0.82, I=88429.69
    L  =SUMIFS(I:I,C:C,C3008,B:B,B3008,E:E,"BCG")   <- as written in L3008  fmt #,##0
        values: L=3331589.03
[3009] A="ETH" | C="Ethiopia" | D="South West" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.752, G=0.596, H=0.872, I=89107.09
    L  =SUMIFS(I:I,C:C,C3009,B:B,B3009,E:E,"BCG")   <- as written in L3009  fmt #,##0
        values: L=3361579.03
[3010] A="ETH" | C="Ethiopia" | D="South West" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.806, G=0.644, H=0.915, I=89959.74
    L  =SUMIFS(I:I,C:C,C3010,B:B,B3010,E:E,"BCG")   <- as written in L3010  fmt #,##0
        values: L=3397956.72
[3011] A="ETH" | C="Ethiopia" | D="South West" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.813, G=0.667, H=0.923, I=91518.24
    L  =SUMIFS(I:I,C:C,C3011,B:B,B3011,E:E,"BCG")   <- as written in L3011  fmt #,##0
        values: L=3459494.09
[3012] A="ETH" | C="Ethiopia" | D="South West" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.829, G=0.642, H=0.935, I=93016.6
    L  =SUMIFS(I:I,C:C,C3012,B:B,B3012,E:E,"BCG")   <- as written in L3012  fmt #,##0
        values: L=3518143.28
[3013] A="ETH" | C="Ethiopia" | D="Tigray" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.547, G=0.491, H=0.599, I=147477.2
    L  =SUMIFS(I:I,C:C,C3013,B:B,B3013,E:E,"BCG")   <- as written in L3013  fmt #,##0
        values: L=3331589.03
[3014] A="ETH" | C="Ethiopia" | D="Tigray" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.612, G=0.484, H=0.736, I=147294.5
    L  =SUMIFS(I:I,C:C,C3014,B:B,B3014,E:E,"BCG")   <- as written in L3014  fmt #,##0
        values: L=3361579.03
[3015] A="ETH" | C="Ethiopia" | D="Tigray" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.696, G=0.552, H=0.814, I=147553.3
    L  =SUMIFS(I:I,C:C,C3015,B:B,B3015,E:E,"BCG")   <- as written in L3015  fmt #,##0
        values: L=3397956.72
[3016] A="ETH" | C="Ethiopia" | D="Tigray" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.708, G=0.548, H=0.842, I=149201.5
    L  =SUMIFS(I:I,C:C,C3016,B:B,B3016,E:E,"BCG")   <- as written in L3016  fmt #,##0
        values: L=3459494.09
[3017] A="ETH" | C="Ethiopia" | D="Tigray" | E="BCG" | J="Ethiopia" | K="Cuando Cubango" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.733, G=0.552, H=0.862, I=150545.7
    L  =SUMIFS(I:I,C:C,C3017,B:B,B3017,E:E,"BCG")   <- as written in L3017  fmt #,##0
        values: L=3518143.28
[3083] A="GMB" | C="Gambia" | D="Banjul" | E="BCG" | J="Gambia" | K="Cuanza Sul" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.885, G=0.73, H=0.967, I=6011.65
    L  =SUMIFS(I:I,C:C,C3083,B:B,B3083,E:E,"BCG")   <- as written in L3083  fmt #,##0
        values: L=74127.69
[3084] A="GMB" | C="Gambia" | D="Banjul" | E="BCG" | J="Gambia" | K="Cuanza Sul" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.892, G=0.748, H=0.97, I=6023.56
    L  =SUMIFS(I:I,C:C,C3084,B:B,B3084,E:E,"BCG")   <- as written in L3084  fmt #,##0
        values: L=74413.64
[3085] A="GMB" | C="Gambia" | D="Banjul" | E="BCG" | J="Gambia" | K="Cuanza Sul" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.848, G=0.629, H=0.965, I=6048.43
    L  =SUMIFS(I:I,C:C,C3085,B:B,B3085,E:E,"BCG")   <- as written in L3085  fmt #,##0
        values: L=74871.91
[3086] A="GMB" | C="Gambia" | D="Banjul" | E="BCG" | J="Gambia" | K="Cuanza Sul" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.881, G=0.664, H=0.98, I=6131.09
    L  =SUMIFS(I:I,C:C,C3086,B:B,B3086,E:E,"BCG")   <- as written in L3086  fmt #,##0
        values: L=76079.09
[3087] A="GMB" | C="Gambia" | D="Banjul" | E="BCG" | J="Gambia" | K="Cuanza Sul" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.885, G=0.66, H=0.983, I=6229.8
    L  =SUMIFS(I:I,C:C,C3087,B:B,B3087,E:E,"BCG")   <- as written in L3087  fmt #,##0
        values: L=77303.98
[3088] A="GMB" | C:D="Gambia" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.856, G=0.819, H=0.891
    L  =SUMIFS(I:I,C:C,C3088,B:B,B3088,E:E,"BCG")   <- as written in L3088  fmt #,##0
        values: L=74127.69
    I  EMPTY (no value, no formula)
[3089] A="GMB" | C:D="Gambia" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.86, G=0.826, H=0.889
    L  =SUMIFS(I:I,C:C,C3089,B:B,B3089,E:E,"BCG")   <- as written in L3089  fmt #,##0
        values: L=74413.64
    I  EMPTY (no value, no formula)
[3090] A="GMB" | C:D="Gambia" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.816, G=0.778, H=0.847
    L  =SUMIFS(I:I,C:C,C3090,B:B,B3090,E:E,"BCG")   <- as written in L3090  fmt #,##0
        values: L=74871.91
    I  EMPTY (no value, no formula)
[3091] A="GMB" | C:D="Gambia" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.845, G=0.817, H=0.872
    L  =SUMIFS(I:I,C:C,C3091,B:B,B3091,E:E,"BCG")   <- as written in L3091  fmt #,##0
        values: L=76079.09
    I  EMPTY (no value, no formula)
[3092] A="GMB" | C:D="Gambia" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.843, G=0.809, H=0.873
    L  =SUMIFS(I:I,C:C,C3092,B:B,B3092,E:E,"BCG")   <- as written in L3092  fmt #,##0
        values: L=77303.98
    I  EMPTY (no value, no formula)
[3093] A="GMB" | C="Gambia" | D="Lower River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.844, G=0.761, H=0.907, I=2008.29
    L  =SUMIFS(I:I,C:C,C3093,B:B,B3093,E:E,"BCG")   <- as written in L3093  fmt #,##0
        values: L=74127.69
[3094] A="GMB" | C="Gambia" | D="Lower River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.831, G=0.751, H=0.899, I=2016.27
    L  =SUMIFS(I:I,C:C,C3094,B:B,B3094,E:E,"BCG")   <- as written in L3094  fmt #,##0
        values: L=74413.64
[3095] A="GMB" | C="Gambia" | D="Lower River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.788, G=0.638, H=0.909, I=2029.63
    L  =SUMIFS(I:I,C:C,C3095,B:B,B3095,E:E,"BCG")   <- as written in L3095  fmt #,##0
        values: L=74871.91
[3096] A="GMB" | C="Gambia" | D="Lower River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.811, G=0.626, H=0.931, I=2064.21
    L  =SUMIFS(I:I,C:C,C3096,B:B,B3096,E:E,"BCG")   <- as written in L3096  fmt #,##0
        values: L=76079.09
[3097] A="GMB" | C="Gambia" | D="Lower River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.805, G=0.569, H=0.941, I=2097.44
    L  =SUMIFS(I:I,C:C,C3097,B:B,B3097,E:E,"BCG")   <- as written in L3097  fmt #,##0
        values: L=77303.98
[3098] A="GMB" | C="Gambia" | D="Maccarthy Island" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.852, G=0.764, H=0.912, I=8991.62
    L  =SUMIFS(I:I,C:C,C3098,B:B,B3098,E:E,"BCG")   <- as written in L3098  fmt #,##0
        values: L=74127.69
[3099] A="GMB" | C="Gambia" | D="Maccarthy Island" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.86, G=0.769, H=0.925, I=9034.9
    L  =SUMIFS(I:I,C:C,C3099,B:B,B3099,E:E,"BCG")   <- as written in L3099  fmt #,##0
        values: L=74413.64
[3100] A="GMB" | C="Gambia" | D="Maccarthy Island" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.819, G=0.659, H=0.922, I=9100.9
    L  =SUMIFS(I:I,C:C,C3100,B:B,B3100,E:E,"BCG")   <- as written in L3100  fmt #,##0
        values: L=74871.91
[3101] A="GMB" | C="Gambia" | D="Maccarthy Island" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.833, G=0.647, H=0.945, I=9260.15
    L  =SUMIFS(I:I,C:C,C3101,B:B,B3101,E:E,"BCG")   <- as written in L3101  fmt #,##0
        values: L=76079.09
[3102] A="GMB" | C="Gambia" | D="Maccarthy Island" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.822, G=0.589, H=0.948, I=9409.24
    L  =SUMIFS(I:I,C:C,C3102,B:B,B3102,E:E,"BCG")   <- as written in L3102  fmt #,##0
        values: L=77303.98
[3103] A="GMB" | C="Gambia" | D="North Bank" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.861, G=0.771, H=0.921, I=11180.21
    L  =SUMIFS(I:I,C:C,C3103,B:B,B3103,E:E,"BCG")   <- as written in L3103  fmt #,##0
        values: L=74127.69
[3104] A="GMB" | C="Gambia" | D="North Bank" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.858, G=0.777, H=0.921, I=11228.07
    L  =SUMIFS(I:I,C:C,C3104,B:B,B3104,E:E,"BCG")   <- as written in L3104  fmt #,##0
        values: L=74413.64
[3105] A="GMB" | C="Gambia" | D="North Bank" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.813, G=0.672, H=0.92, I=11306.37
    L  =SUMIFS(I:I,C:C,C3105,B:B,B3105,E:E,"BCG")   <- as written in L3105  fmt #,##0
        values: L=74871.91
[3106] A="GMB" | C="Gambia" | D="North Bank" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.838, G=0.684, H=0.939, I=11502.48
    L  =SUMIFS(I:I,C:C,C3106,B:B,B3106,E:E,"BCG")   <- as written in L3106  fmt #,##0
        values: L=76079.09
[3107] A="GMB" | C="Gambia" | D="North Bank" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.832, G=0.648, H=0.944, I=11687.68
    L  =SUMIFS(I:I,C:C,C3107,B:B,B3107,E:E,"BCG")   <- as written in L3107  fmt #,##0
        values: L=77303.98
[3108] A="GMB" | C="Gambia" | D="Upper River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.77, G=0.643, H=0.859, I=9920.48
    L  =SUMIFS(I:I,C:C,C3108,B:B,B3108,E:E,"BCG")   <- as written in L3108  fmt #,##0
        values: L=74127.69
[3109] A="GMB" | C="Gambia" | D="Upper River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.774, G=0.639, H=0.878, I=9966.96
    L  =SUMIFS(I:I,C:C,C3109,B:B,B3109,E:E,"BCG")   <- as written in L3109  fmt #,##0
        values: L=74413.64
[3110] A="GMB" | C="Gambia" | D="Upper River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.73, G=0.498, H=0.883, I=10037.31
    L  =SUMIFS(I:I,C:C,C3110,B:B,B3110,E:E,"BCG")   <- as written in L3110  fmt #,##0
        values: L=74871.91
[3111] A="GMB" | C="Gambia" | D="Upper River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.76, G=0.503, H=0.921, I=10209.48
    L  =SUMIFS(I:I,C:C,C3111,B:B,B3111,E:E,"BCG")   <- as written in L3111  fmt #,##0
        values: L=76079.09
[3112] A="GMB" | C="Gambia" | D="Upper River" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.756, G=0.477, H=0.923, I=10373.86
    L  =SUMIFS(I:I,C:C,C3112,B:B,B3112,E:E,"BCG")   <- as written in L3112  fmt #,##0
        values: L=77303.98
[3113] A="GMB" | C="Gambia" | D="Western" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.882, G=0.737, H=0.957, I=36015.44
    L  =SUMIFS(I:I,C:C,C3113,B:B,B3113,E:E,"BCG")   <- as written in L3113  fmt #,##0
        values: L=74127.69
[3114] A="GMB" | C="Gambia" | D="Western" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.886, G=0.746, H=0.962, I=36143.88
    L  =SUMIFS(I:I,C:C,C3114,B:B,B3114,E:E,"BCG")   <- as written in L3114  fmt #,##0
        values: L=74413.64
[3115] A="GMB" | C="Gambia" | D="Western" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.84, G=0.625, H=0.954, I=36349.27
    L  =SUMIFS(I:I,C:C,C3115,B:B,B3115,E:E,"BCG")   <- as written in L3115  fmt #,##0
        values: L=74871.91
[3116] A="GMB" | C="Gambia" | D="Western" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.873, G=0.672, H=0.971, I=36911.68
    L  =SUMIFS(I:I,C:C,C3116,B:B,B3116,E:E,"BCG")   <- as written in L3116  fmt #,##0
        values: L=76079.09
[3117] A="GMB" | C="Gambia" | D="Western" | E="BCG" | J="Gambia" | K="Cunene" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.875, G=0.66, H=0.974, I=37505.96
    L  =SUMIFS(I:I,C:C,C3117,B:B,B3117,E:E,"BCG")   <- as written in L3117  fmt #,##0
        values: L=77303.98
[3128] A="GHA" | C="Ghana" | D="Ashanti" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.972, G=0.949, H=0.986, I=175725.9
    L  =SUMIFS(I:I,C:C,C3128,B:B,B3128,E:E,"BCG")   <- as written in L3128  fmt #,##0
        values: L=890289.54
[3129] A="GHA" | C="Ghana" | D="Ashanti" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.971, G=0.933, H=0.99, I=174389.3
    L  =SUMIFS(I:I,C:C,C3129,B:B,B3129,E:E,"BCG")   <- as written in L3129  fmt #,##0
        values: L=883552.38
[3130] A="GHA" | C="Ghana" | D="Ashanti" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.972, G=0.917, H=0.992, I=173465.8
    L  =SUMIFS(I:I,C:C,C3130,B:B,B3130,E:E,"BCG")   <- as written in L3130  fmt #,##0
        values: L=878910.91
[3131] A="GHA" | C="Ghana" | D="Ashanti" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.971, G=0.915, H=0.994, I=174059.4
    L  =SUMIFS(I:I,C:C,C3131,B:B,B3131,E:E,"BCG")   <- as written in L3131  fmt #,##0
        values: L=881938.73
[3132] A="GHA" | C="Ghana" | D="Ashanti" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.972, G=0.913, H=0.995, I=174570.3
    L  =SUMIFS(I:I,C:C,C3132,B:B,B3132,E:E,"BCG")   <- as written in L3132  fmt #,##0
        values: L=884527.42
[3133] A="GHA" | C="Ghana" | D="Brong Ahafo" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.969, G=0.956, H=0.979, I=84440.46
    L  =SUMIFS(I:I,C:C,C3133,B:B,B3133,E:E,"BCG")   <- as written in L3133  fmt #,##0
        values: L=890289.54
[3134] A="GHA" | C="Ghana" | D="Brong Ahafo" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.968, G=0.943, H=0.984, I=83798.99
    L  =SUMIFS(I:I,C:C,C3134,B:B,B3134,E:E,"BCG")   <- as written in L3134  fmt #,##0
        values: L=883552.38
[3135] A="GHA" | C="Ghana" | D="Brong Ahafo" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.968, G=0.938, H=0.987, I=83356.5
    L  =SUMIFS(I:I,C:C,C3135,B:B,B3135,E:E,"BCG")   <- as written in L3135  fmt #,##0
        values: L=878910.91
[3136] A="GHA" | C="Ghana" | D="Brong Ahafo" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.966, G=0.921, H=0.988, I=83641.78
    L  =SUMIFS(I:I,C:C,C3136,B:B,B3136,E:E,"BCG")   <- as written in L3136  fmt #,##0
        values: L=881938.73
[3137] A="GHA" | C="Ghana" | D="Brong Ahafo" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.966, G=0.917, H=0.99, I=83887.28
    L  =SUMIFS(I:I,C:C,C3137,B:B,B3137,E:E,"BCG")   <- as written in L3137  fmt #,##0
        values: L=884527.42
[3138] A="GHA" | C="Ghana" | D="Central" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.969, G=0.947, H=0.985, I=83953.14
    L  =SUMIFS(I:I,C:C,C3138,B:B,B3138,E:E,"BCG")   <- as written in L3138  fmt #,##0
        values: L=890289.54
[3139] A="GHA" | C="Ghana" | D="Central" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.969, G=0.933, H=0.989, I=83314.56
    L  =SUMIFS(I:I,C:C,C3139,B:B,B3139,E:E,"BCG")   <- as written in L3139  fmt #,##0
        values: L=883552.38
[3140] A="GHA" | C="Ghana" | D="Central" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.97, G=0.929, H=0.991, I=82873.39
    L  =SUMIFS(I:I,C:C,C3140,B:B,B3140,E:E,"BCG")   <- as written in L3140  fmt #,##0
        values: L=878910.91
[3141] A="GHA" | C="Ghana" | D="Central" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.969, G=0.921, H=0.991, I=83156.99
    L  =SUMIFS(I:I,C:C,C3141,B:B,B3141,E:E,"BCG")   <- as written in L3141  fmt #,##0
        values: L=881938.73
[3142] A="GHA" | C="Ghana" | D="Central" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.97, G=0.925, H=0.991, I=83401.06
    L  =SUMIFS(I:I,C:C,C3142,B:B,B3142,E:E,"BCG")   <- as written in L3142  fmt #,##0
        values: L=884527.42
[3143] A="GHA" | C="Ghana" | D="Eastern" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.956, G=0.925, H=0.977, I=83895.43
    L  =SUMIFS(I:I,C:C,C3143,B:B,B3143,E:E,"BCG")   <- as written in L3143  fmt #,##0
        values: L=890289.54
[3144] A="GHA" | C="Ghana" | D="Eastern" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.957, G=0.909, H=0.983, I=83257.3
    L  =SUMIFS(I:I,C:C,C3144,B:B,B3144,E:E,"BCG")   <- as written in L3144  fmt #,##0
        values: L=883552.38
[3145] A="GHA" | C="Ghana" | D="Eastern" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.961, G=0.91, H=0.987, I=82816.42
    L  =SUMIFS(I:I,C:C,C3145,B:B,B3145,E:E,"BCG")   <- as written in L3145  fmt #,##0
        values: L=878910.91
[3146] A="GHA" | C="Ghana" | D="Eastern" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.961, G=0.903, H=0.988, I=83099.83
    L  =SUMIFS(I:I,C:C,C3146,B:B,B3146,E:E,"BCG")   <- as written in L3146  fmt #,##0
        values: L=881938.73
[3147] A="GHA" | C="Ghana" | D="Eastern" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.962, G=0.903, H=0.99, I=83343.74
    L  =SUMIFS(I:I,C:C,C3147,B:B,B3147,E:E,"BCG")   <- as written in L3147  fmt #,##0
        values: L=884527.42
[3148] A="GHA" | C:D="Ghana" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.963, G=0.945, H=0.975
    L  =SUMIFS(I:I,C:C,C3148,B:B,B3148,E:E,"BCG")   <- as written in L3148  fmt #,##0
        values: L=890289.54
    I  EMPTY (no value, no formula)
[3149] A="GHA" | C:D="Ghana" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.963, G=0.945, H=0.976
    L  =SUMIFS(I:I,C:C,C3149,B:B,B3149,E:E,"BCG")   <- as written in L3149  fmt #,##0
        values: L=883552.38
    I  EMPTY (no value, no formula)
[3150] A="GHA" | C:D="Ghana" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.965, G=0.942, H=0.979
    L  =SUMIFS(I:I,C:C,C3150,B:B,B3150,E:E,"BCG")   <- as written in L3150  fmt #,##0
        values: L=878910.91
    I  EMPTY (no value, no formula)
[3151] A="GHA" | C:D="Ghana" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.964, G=0.936, H=0.98
    L  =SUMIFS(I:I,C:C,C3151,B:B,B3151,E:E,"BCG")   <- as written in L3151  fmt #,##0
        values: L=881938.73
    I  EMPTY (no value, no formula)
[3152] A="GHA" | C:D="Ghana" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.964, G=0.932, H=0.982
    L  =SUMIFS(I:I,C:C,C3152,B:B,B3152,E:E,"BCG")   <- as written in L3152  fmt #,##0
        values: L=884527.42
    I  EMPTY (no value, no formula)
[3153] A="GHA" | C="Ghana" | D="Greater Accra" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.986, G=0.971, H=0.994, I=149875.2
    L  =SUMIFS(I:I,C:C,C3153,B:B,B3153,E:E,"BCG")   <- as written in L3153  fmt #,##0
        values: L=890289.54
[3154] A="GHA" | C="Ghana" | D="Greater Accra" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.986, G=0.963, H=0.996, I=148735.2
    L  =SUMIFS(I:I,C:C,C3154,B:B,B3154,E:E,"BCG")   <- as written in L3154  fmt #,##0
        values: L=883552.38
[3155] A="GHA" | C="Ghana" | D="Greater Accra" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.986, G=0.961, H=0.996, I=147947.6
    L  =SUMIFS(I:I,C:C,C3155,B:B,B3155,E:E,"BCG")   <- as written in L3155  fmt #,##0
        values: L=878910.91
[3156] A="GHA" | C="Ghana" | D="Greater Accra" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.985, G=0.954, H=0.997, I=148453.9
    L  =SUMIFS(I:I,C:C,C3156,B:B,B3156,E:E,"BCG")   <- as written in L3156  fmt #,##0
        values: L=881938.73
[3157] A="GHA" | C="Ghana" | D="Greater Accra" | E="BCG" | J="Ghana" | K="Huambo" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.984, G=0.948, H=0.997, I=148889.7
    L  =SUMIFS(I:I,C:C,C3157,B:B,B3157,E:E,"BCG")   <- as written in L3157  fmt #,##0
        values: L=884527.42
[3158] A="GHA" | C="Ghana" | D="Northern" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.917, G=0.891, H=0.942, I=93221.02
    L  =SUMIFS(I:I,C:C,C3158,B:B,B3158,E:E,"BCG")   <- as written in L3158  fmt #,##0
        values: L=890289.54
[3159] A="GHA" | C="Ghana" | D="Northern" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.92, G=0.868, H=0.956, I=92515.01
    L  =SUMIFS(I:I,C:C,C3159,B:B,B3159,E:E,"BCG")   <- as written in L3159  fmt #,##0
        values: L=883552.38
[3160] A="GHA" | C="Ghana" | D="Northern" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.926, G=0.865, H=0.965, I=92028.42
    L  =SUMIFS(I:I,C:C,C3160,B:B,B3160,E:E,"BCG")   <- as written in L3160  fmt #,##0
        values: L=878910.91
[3161] A="GHA" | C="Ghana" | D="Northern" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.927, G=0.862, H=0.97, I=92345.31
    L  =SUMIFS(I:I,C:C,C3161,B:B,B3161,E:E,"BCG")   <- as written in L3161  fmt #,##0
        values: L=881938.73
[3162] A="GHA" | C="Ghana" | D="Northern" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.93, G=0.857, H=0.973, I=92616.36
    L  =SUMIFS(I:I,C:C,C3162,B:B,B3162,E:E,"BCG")   <- as written in L3162  fmt #,##0
        values: L=884527.42
[3163] A="GHA" | C="Ghana" | D="Upper East" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.966, G=0.945, H=0.983, I=37041.57
    L  =SUMIFS(I:I,C:C,C3163,B:B,B3163,E:E,"BCG")   <- as written in L3163  fmt #,##0
        values: L=890289.54
[3164] A="GHA" | C="Ghana" | D="Upper East" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.963, G=0.925, H=0.986, I=36780.52
    L  =SUMIFS(I:I,C:C,C3164,B:B,B3164,E:E,"BCG")   <- as written in L3164  fmt #,##0
        values: L=883552.38
[3165] A="GHA" | C="Ghana" | D="Upper East" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.963, G=0.911, H=0.989, I=36607.36
    L  =SUMIFS(I:I,C:C,C3165,B:B,B3165,E:E,"BCG")   <- as written in L3165  fmt #,##0
        values: L=878910.91
[3166] A="GHA" | C="Ghana" | D="Upper East" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.961, G=0.9, H=0.99, I=36748.18
    L  =SUMIFS(I:I,C:C,C3166,B:B,B3166,E:E,"BCG")   <- as written in L3166  fmt #,##0
        values: L=881938.73
[3167] A="GHA" | C="Ghana" | D="Upper East" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.96, G=0.897, H=0.992, I=36856.04
    L  =SUMIFS(I:I,C:C,C3167,B:B,B3167,E:E,"BCG")   <- as written in L3167  fmt #,##0
        values: L=884527.42
[3168] A="GHA" | C="Ghana" | D="Upper West" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.959, G=0.933, H=0.975, I=23740.67
    L  =SUMIFS(I:I,C:C,C3168,B:B,B3168,E:E,"BCG")   <- as written in L3168  fmt #,##0
        values: L=890289.54
[3169] A="GHA" | C="Ghana" | D="Upper West" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.957, G=0.917, H=0.982, I=23561.97
    L  =SUMIFS(I:I,C:C,C3169,B:B,B3169,E:E,"BCG")   <- as written in L3169  fmt #,##0
        values: L=883552.38
[3170] A="GHA" | C="Ghana" | D="Upper West" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.957, G=0.903, H=0.986, I=23439.06
    L  =SUMIFS(I:I,C:C,C3170,B:B,B3170,E:E,"BCG")   <- as written in L3170  fmt #,##0
        values: L=878910.91
[3171] A="GHA" | C="Ghana" | D="Upper West" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.954, G=0.882, H=0.986, I=23519.22
    L  =SUMIFS(I:I,C:C,C3171,B:B,B3171,E:E,"BCG")   <- as written in L3171  fmt #,##0
        values: L=881938.73
[3172] A="GHA" | C="Ghana" | D="Upper West" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.952, G=0.875, H=0.987, I=23588.25
    L  =SUMIFS(I:I,C:C,C3172,B:B,B3172,E:E,"BCG")   <- as written in L3172  fmt #,##0
        values: L=884527.42
[3173] A="GHA" | C="Ghana" | D="Volta" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.971, G=0.954, H=0.983, I=78551.28
    L  =SUMIFS(I:I,C:C,C3173,B:B,B3173,E:E,"BCG")   <- as written in L3173  fmt #,##0
        values: L=890289.54
[3174] A="GHA" | C="Ghana" | D="Volta" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.97, G=0.945, H=0.986, I=77960.44
    L  =SUMIFS(I:I,C:C,C3174,B:B,B3174,E:E,"BCG")   <- as written in L3174  fmt #,##0
        values: L=883552.38
[3175] A="GHA" | C="Ghana" | D="Volta" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.971, G=0.94, H=0.988, I=77554.09
    L  =SUMIFS(I:I,C:C,C3175,B:B,B3175,E:E,"BCG")   <- as written in L3175  fmt #,##0
        values: L=878910.91
[3176] A="GHA" | C="Ghana" | D="Volta" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.97, G=0.935, H=0.989, I=77821.48
    L  =SUMIFS(I:I,C:C,C3176,B:B,B3176,E:E,"BCG")   <- as written in L3176  fmt #,##0
        values: L=881938.73
[3177] A="GHA" | C="Ghana" | D="Volta" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.97, G=0.933, H=0.99, I=78049.9
    L  =SUMIFS(I:I,C:C,C3177,B:B,B3177,E:E,"BCG")   <- as written in L3177  fmt #,##0
        values: L=884527.42
[3178] A="GHA" | C="Ghana" | D="Western" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.967, G=0.943, H=0.982, I=79844.87
    L  =SUMIFS(I:I,C:C,C3178,B:B,B3178,E:E,"BCG")   <- as written in L3178  fmt #,##0
        values: L=890289.54
[3179] A="GHA" | C="Ghana" | D="Western" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.966, G=0.931, H=0.986, I=79239.09
    L  =SUMIFS(I:I,C:C,C3179,B:B,B3179,E:E,"BCG")   <- as written in L3179  fmt #,##0
        values: L=883552.38
[3180] A="GHA" | C="Ghana" | D="Western" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.969, G=0.933, H=0.989, I=78822.27
    L  =SUMIFS(I:I,C:C,C3180,B:B,B3180,E:E,"BCG")   <- as written in L3180  fmt #,##0
        values: L=878910.91
[3181] A="GHA" | C="Ghana" | D="Western" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.967, G=0.92, H=0.99, I=79092.64
    L  =SUMIFS(I:I,C:C,C3181,B:B,B3181,E:E,"BCG")   <- as written in L3181  fmt #,##0
        values: L=881938.73
[3182] A="GHA" | C="Ghana" | D="Western" | E="BCG" | J="Ghana" | K="Huíla" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.968, G=0.929, H=0.99, I=79324.79
    L  =SUMIFS(I:I,C:C,C3182,B:B,B3182,E:E,"BCG")   <- as written in L3182  fmt #,##0
        values: L=884527.42
[3323] A="GIN" | C="Guinea" | D="Boké" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.669, G=0.482, H=0.821, I=56603.3
    L  =SUMIFS(I:I,C:C,C3323,B:B,B3323,E:E,"BCG")   <- as written in L3323  fmt #,##0
        values: L=566110.94
[3324] A="GIN" | C="Guinea" | D="Boké" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.614, G=0.407, H=0.795, I=58627.42
    L  =SUMIFS(I:I,C:C,C3324,B:B,B3324,E:E,"BCG")   <- as written in L3324  fmt #,##0
        values: L=586356.15
[3325] A="GIN" | C="Guinea" | D="Boké" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.667, G=0.453, H=0.841, I=60751.62
    L  =SUMIFS(I:I,C:C,C3325,B:B,B3325,E:E,"BCG")   <- as written in L3325  fmt #,##0
        values: L=607605.6
[3326] A="GIN" | C="Guinea" | D="Boké" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.694, G=0.466, H=0.864, I=63310.64
    L  =SUMIFS(I:I,C:C,C3326,B:B,B3326,E:E,"BCG")   <- as written in L3326  fmt #,##0
        values: L=632938.06
[3327] A="GIN" | C="Guinea" | D="Boké" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.704, G=0.487, H=0.867, I=65802.11
    L  =SUMIFS(I:I,C:C,C3327,B:B,B3327,E:E,"BCG")   <- as written in L3327  fmt #,##0
        values: L=657846.12
[3328] A="GIN" | C="Guinea" | D="Conakry" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.83, G=0.563, H=0.973, I=73068.02
    L  =SUMIFS(I:I,C:C,C3328,B:B,B3328,E:E,"BCG")   <- as written in L3328  fmt #,##0
        values: L=566110.94
[3329] A="GIN" | C="Guinea" | D="Conakry" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.806, G=0.495, H=0.968, I=75682.03
    L  =SUMIFS(I:I,C:C,C3329,B:B,B3329,E:E,"BCG")   <- as written in L3329  fmt #,##0
        values: L=586356.15
[3330] A="GIN" | C="Guinea" | D="Conakry" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.819, G=0.527, H=0.972, I=78424.74
    L  =SUMIFS(I:I,C:C,C3330,B:B,B3330,E:E,"BCG")   <- as written in L3330  fmt #,##0
        values: L=607605.6
[3331] A="GIN" | C="Guinea" | D="Conakry" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.832, G=0.543, H=0.975, I=81727.65
    L  =SUMIFS(I:I,C:C,C3331,B:B,B3331,E:E,"BCG")   <- as written in L3331  fmt #,##0
        values: L=632938.06
[3332] A="GIN" | C="Guinea" | D="Conakry" | E="BCG" | J="Guinea" | K="Malanje" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.837, G=0.53, H=0.98, I=84943.88
    L  =SUMIFS(I:I,C:C,C3332,B:B,B3332,E:E,"BCG")   <- as written in L3332  fmt #,##0
        values: L=657846.12
[3333] A="GIN" | C="Guinea" | D="Faranah" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.693, G=0.526, H=0.83, I=52130.84
    L  =SUMIFS(I:I,C:C,C3333,B:B,B3333,E:E,"BCG")   <- as written in L3333  fmt #,##0
        values: L=566110.94
[3334] A="GIN" | C="Guinea" | D="Faranah" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.629, G=0.433, H=0.783, I=53995.12
    L  =SUMIFS(I:I,C:C,C3334,B:B,B3334,E:E,"BCG")   <- as written in L3334  fmt #,##0
        values: L=586356.15
[3335] A="GIN" | C="Guinea" | D="Faranah" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.676, G=0.459, H=0.825, I=55951.33
    L  =SUMIFS(I:I,C:C,C3335,B:B,B3335,E:E,"BCG")   <- as written in L3335  fmt #,##0
        values: L=607605.6
[3336] A="GIN" | C="Guinea" | D="Faranah" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.701, G=0.511, H=0.846, I=58302.56
    L  =SUMIFS(I:I,C:C,C3336,B:B,B3336,E:E,"BCG")   <- as written in L3336  fmt #,##0
        values: L=632938.06
[3337] A="GIN" | C="Guinea" | D="Faranah" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.708, G=0.514, H=0.858, I=60596.94
    L  =SUMIFS(I:I,C:C,C3337,B:B,B3337,E:E,"BCG")   <- as written in L3337  fmt #,##0
        values: L=657846.12
[3338] A="GIN" | C:D="Guinea" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.732, G=0.689, H=0.769
    L  =SUMIFS(I:I,C:C,C3338,B:B,B3338,E:E,"BCG")   <- as written in L3338  fmt #,##0
        values: L=566110.94
    I  EMPTY (no value, no formula)
[3339] A="GIN" | C:D="Guinea" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.676, G=0.627, H=0.718
    L  =SUMIFS(I:I,C:C,C3339,B:B,B3339,E:E,"BCG")   <- as written in L3339  fmt #,##0
        values: L=586356.15
    I  EMPTY (no value, no formula)
[3340] A="GIN" | C:D="Guinea" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.715, G=0.67, H=0.757
    L  =SUMIFS(I:I,C:C,C3340,B:B,B3340,E:E,"BCG")   <- as written in L3340  fmt #,##0
        values: L=607605.6
    I  EMPTY (no value, no formula)
[3341] A="GIN" | C:D="Guinea" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.737, G=0.687, H=0.781
    L  =SUMIFS(I:I,C:C,C3341,B:B,B3341,E:E,"BCG")   <- as written in L3341  fmt #,##0
        values: L=632938.06
    I  EMPTY (no value, no formula)
[3342] A="GIN" | C:D="Guinea" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.743, G=0.684, H=0.797
    L  =SUMIFS(I:I,C:C,C3342,B:B,B3342,E:E,"BCG")   <- as written in L3342  fmt #,##0
        values: L=657846.12
    I  EMPTY (no value, no formula)
[3343] A="GIN" | C="Guinea" | D="Kankan" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.776, G=0.647, H=0.88, I=126576.4
    L  =SUMIFS(I:I,C:C,C3343,B:B,B3343,E:E,"BCG")   <- as written in L3343  fmt #,##0
        values: L=566110.94
[3344] A="GIN" | C="Guinea" | D="Kankan" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.707, G=0.532, H=0.841, I=131111.3
    L  =SUMIFS(I:I,C:C,C3344,B:B,B3344,E:E,"BCG")   <- as written in L3344  fmt #,##0
        values: L=586356.15
[3345] A="GIN" | C="Guinea" | D="Kankan" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.744, G=0.565, H=0.87, I=135869.7
    L  =SUMIFS(I:I,C:C,C3345,B:B,B3345,E:E,"BCG")   <- as written in L3345  fmt #,##0
        values: L=607605.6
[3346] A="GIN" | C="Guinea" | D="Kankan" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.761, G=0.597, H=0.884, I=141599.2
    L  =SUMIFS(I:I,C:C,C3346,B:B,B3346,E:E,"BCG")   <- as written in L3346  fmt #,##0
        values: L=632938.06
[3347] A="GIN" | C="Guinea" | D="Kankan" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.761, G=0.598, H=0.888, I=147171.6
    L  =SUMIFS(I:I,C:C,C3347,B:B,B3347,E:E,"BCG")   <- as written in L3347  fmt #,##0
        values: L=657846.12
[3348] A="GIN" | C="Guinea" | D="Kindia" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.762, G=0.571, H=0.9, I=86431.74
    L  =SUMIFS(I:I,C:C,C3348,B:B,B3348,E:E,"BCG")   <- as written in L3348  fmt #,##0
        values: L=566110.94
[3349] A="GIN" | C="Guinea" | D="Kindia" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.724, G=0.491, H=0.883, I=89522.08
    L  =SUMIFS(I:I,C:C,C3349,B:B,B3349,E:E,"BCG")   <- as written in L3349  fmt #,##0
        values: L=586356.15
[3350] A="GIN" | C="Guinea" | D="Kindia" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.752, G=0.506, H=0.898, I=92764.92
    L  =SUMIFS(I:I,C:C,C3350,B:B,B3350,E:E,"BCG")   <- as written in L3350  fmt #,##0
        values: L=607605.6
[3351] A="GIN" | C="Guinea" | D="Kindia" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.772, G=0.534, H=0.915, I=96562.87
    L  =SUMIFS(I:I,C:C,C3351,B:B,B3351,E:E,"BCG")   <- as written in L3351  fmt #,##0
        values: L=632938.06
[3352] A="GIN" | C="Guinea" | D="Kindia" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.779, G=0.541, H=0.937, I=100362.9
    L  =SUMIFS(I:I,C:C,C3352,B:B,B3352,E:E,"BCG")   <- as written in L3352  fmt #,##0
        values: L=657846.12
[3353] A="GIN" | C="Guinea" | D="Labé" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.616, G=0.373, H=0.812, I=51804.66
    L  =SUMIFS(I:I,C:C,C3353,B:B,B3353,E:E,"BCG")   <- as written in L3353  fmt #,##0
        values: L=566110.94
[3354] A="GIN" | C="Guinea" | D="Labé" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.546, G=0.282, H=0.764, I=53658.63
    L  =SUMIFS(I:I,C:C,C3354,B:B,B3354,E:E,"BCG")   <- as written in L3354  fmt #,##0
        values: L=586356.15
[3355] A="GIN" | C="Guinea" | D="Labé" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.605, G=0.338, H=0.823, I=55604.75
    L  =SUMIFS(I:I,C:C,C3355,B:B,B3355,E:E,"BCG")   <- as written in L3355  fmt #,##0
        values: L=607605.6
[3356] A="GIN" | C="Guinea" | D="Labé" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.635, G=0.366, H=0.848, I=57949.39
    L  =SUMIFS(I:I,C:C,C3356,B:B,B3356,E:E,"BCG")   <- as written in L3356  fmt #,##0
        values: L=632938.06
[3357] A="GIN" | C="Guinea" | D="Labé" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.649, G=0.361, H=0.872, I=60229.87
    L  =SUMIFS(I:I,C:C,C3357,B:B,B3357,E:E,"BCG")   <- as written in L3357  fmt #,##0
        values: L=657846.12
[3358] A="GIN" | C="Guinea" | D="Mamou" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.688, G=0.442, H=0.867, I=37792.44
    L  =SUMIFS(I:I,C:C,C3358,B:B,B3358,E:E,"BCG")   <- as written in L3358  fmt #,##0
        values: L=566110.94
[3359] A="GIN" | C="Guinea" | D="Mamou" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.625, G=0.354, H=0.836, I=39144.36
    L  =SUMIFS(I:I,C:C,C3359,B:B,B3359,E:E,"BCG")   <- as written in L3359  fmt #,##0
        values: L=586356.15
[3360] A="GIN" | C="Guinea" | D="Mamou" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.675, G=0.393, H=0.872, I=40562.86
    L  =SUMIFS(I:I,C:C,C3360,B:B,B3360,E:E,"BCG")   <- as written in L3360  fmt #,##0
        values: L=607605.6
[3361] A="GIN" | C="Guinea" | D="Mamou" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.699, G=0.385, H=0.89, I=42271.14
    L  =SUMIFS(I:I,C:C,C3361,B:B,B3361,E:E,"BCG")   <- as written in L3361  fmt #,##0
        values: L=632938.06
[3362] A="GIN" | C="Guinea" | D="Mamou" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.711, G=0.429, H=0.902, I=43934.64
    L  =SUMIFS(I:I,C:C,C3362,B:B,B3362,E:E,"BCG")   <- as written in L3362  fmt #,##0
        values: L=657846.12
[3363] A="GIN" | C="Guinea" | D="Nzérékoré" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.704, G=0.539, H=0.844, I=81703.54
    L  =SUMIFS(I:I,C:C,C3363,B:B,B3363,E:E,"BCG")   <- as written in L3363  fmt #,##0
        values: L=566110.94
[3364] A="GIN" | C="Guinea" | D="Nzérékoré" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.648, G=0.442, H=0.816, I=84615.21
    L  =SUMIFS(I:I,C:C,C3364,B:B,B3364,E:E,"BCG")   <- as written in L3364  fmt #,##0
        values: L=586356.15
[3365] A="GIN" | C="Guinea" | D="Nzérékoré" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.69, G=0.487, H=0.858, I=87675.68
    L  =SUMIFS(I:I,C:C,C3365,B:B,B3365,E:E,"BCG")   <- as written in L3365  fmt #,##0
        values: L=607605.6
[3366] A="GIN" | C="Guinea" | D="Nzérékoré" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.713, G=0.495, H=0.876, I=91214.61
    L  =SUMIFS(I:I,C:C,C3366,B:B,B3366,E:E,"BCG")   <- as written in L3366  fmt #,##0
        values: L=632938.06
[3367] A="GIN" | C="Guinea" | D="Nzérékoré" | E="BCG" | J="Guinea" | K="Moxico" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.722, G=0.502, H=0.884, I=94804.18
    L  =SUMIFS(I:I,C:C,C3367,B:B,B3367,E:E,"BCG")   <- as written in L3367  fmt #,##0
        values: L=657846.12
[3368] A="GNB" | C="Guinea-Bissau" | D="Bafatá" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.521, G=0.268, H=0.75, I=9675.93
    L  =SUMIFS(I:I,C:C,C3368,B:B,B3368,E:E,"BCG")   <- as written in L3368  fmt #,##0
        values: L=70362.32
[3369] A="GNB" | C="Guinea-Bissau" | D="Bafatá" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.921, G=0.825, H=0.973, I=9717.74
    L  =SUMIFS(I:I,C:C,C3369,B:B,B3369,E:E,"BCG")   <- as written in L3369  fmt #,##0
        values: L=70672.42
[3370] A="GNB" | C="Guinea-Bissau" | D="Bafatá" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.937, G=0.835, H=0.981, I=9769.23
    L  =SUMIFS(I:I,C:C,C3370,B:B,B3370,E:E,"BCG")   <- as written in L3370  fmt #,##0
        values: L=71046.18
[3371] A="GNB" | C="Guinea-Bissau" | D="Bafatá" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.922, G=0.81, H=0.978, I=9891.92
    L  =SUMIFS(I:I,C:C,C3371,B:B,B3371,E:E,"BCG")   <- as written in L3371  fmt #,##0
        values: L=71932.41
[3372] A="GNB" | C="Guinea-Bissau" | D="Bafatá" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.909, G=0.764, H=0.977, I=10018.96
    L  =SUMIFS(I:I,C:C,C3372,B:B,B3372,E:E,"BCG")   <- as written in L3372  fmt #,##0
        values: L=72856.2
[3373] A="GNB" | C="Guinea-Bissau" | D="Biombo" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.522, G=0.243, H=0.785, I=5923.26
    L  =SUMIFS(I:I,C:C,C3373,B:B,B3373,E:E,"BCG")   <- as written in L3373  fmt #,##0
        values: L=70362.32
[3374] A="GNB" | C="Guinea-Bissau" | D="Biombo" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.928, G=0.818, H=0.981, I=5951.25
    L  =SUMIFS(I:I,C:C,C3374,B:B,B3374,E:E,"BCG")   <- as written in L3374  fmt #,##0
        values: L=70672.42
[3375] A="GNB" | C="Guinea-Bissau" | D="Biombo" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.942, G=0.832, H=0.989, I=5984.65
    L  =SUMIFS(I:I,C:C,C3375,B:B,B3375,E:E,"BCG")   <- as written in L3375  fmt #,##0
        values: L=71046.18
[3376] A="GNB" | C="Guinea-Bissau" | D="Biombo" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.927, G=0.782, H=0.989, I=6060.34
    L  =SUMIFS(I:I,C:C,C3376,B:B,B3376,E:E,"BCG")   <- as written in L3376  fmt #,##0
        values: L=71932.41
[3377] A="GNB" | C="Guinea-Bissau" | D="Biombo" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.919, G=0.741, H=0.987, I=6138.17
    L  =SUMIFS(I:I,C:C,C3377,B:B,B3377,E:E,"BCG")   <- as written in L3377  fmt #,##0
        values: L=72856.2
[3378] A="GNB" | C="Guinea-Bissau" | D="Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.613, G=0.281, H=0.882, I=15978.79
    L  =SUMIFS(I:I,C:C,C3378,B:B,B3378,E:E,"BCG")   <- as written in L3378  fmt #,##0
        values: L=70362.32
[3379] A="GNB" | C="Guinea-Bissau" | D="Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.944, G=0.837, H=0.99, I=16046.37
    L  =SUMIFS(I:I,C:C,C3379,B:B,B3379,E:E,"BCG")   <- as written in L3379  fmt #,##0
        values: L=70672.42
[3380] A="GNB" | C="Guinea-Bissau" | D="Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.955, G=0.851, H=0.994, I=16127
    L  =SUMIFS(I:I,C:C,C3380,B:B,B3380,E:E,"BCG")   <- as written in L3380  fmt #,##0
        values: L=71046.18
[3381] A="GNB" | C="Guinea-Bissau" | D="Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.944, G=0.793, H=0.994, I=16323.49
    L  =SUMIFS(I:I,C:C,C3381,B:B,B3381,E:E,"BCG")   <- as written in L3381  fmt #,##0
        values: L=71932.41
[3382] A="GNB" | C="Guinea-Bissau" | D="Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.942, G=0.786, H=0.994, I=16533.13
    L  =SUMIFS(I:I,C:C,C3382,B:B,B3382,E:E,"BCG")   <- as written in L3382  fmt #,##0
        values: L=72856.2
[3383] A="GNB" | C="Guinea-Bissau" | D="Bolama" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.412, G=0.17, H=0.697, I=1579.98
    L  =SUMIFS(I:I,C:C,C3383,B:B,B3383,E:E,"BCG")   <- as written in L3383  fmt #,##0
        values: L=70362.32
[3384] A="GNB" | C="Guinea-Bissau" | D="Bolama" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.869, G=0.702, H=0.968, I=1587.04
    L  =SUMIFS(I:I,C:C,C3384,B:B,B3384,E:E,"BCG")   <- as written in L3384  fmt #,##0
        values: L=70672.42
[3385] A="GNB" | C="Guinea-Bissau" | D="Bolama" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.891, G=0.723, H=0.976, I=1595.43
    L  =SUMIFS(I:I,C:C,C3385,B:B,B3385,E:E,"BCG")   <- as written in L3385  fmt #,##0
        values: L=71046.18
[3386] A="GNB" | C="Guinea-Bissau" | D="Bolama" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.877, G=0.677, H=0.971, I=1615.22
    L  =SUMIFS(I:I,C:C,C3386,B:B,B3386,E:E,"BCG")   <- as written in L3386  fmt #,##0
        values: L=71932.41
[3387] A="GNB" | C="Guinea-Bissau" | D="Bolama" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.866, G=0.654, H=0.973, I=1635.96
    L  =SUMIFS(I:I,C:C,C3387,B:B,B3387,E:E,"BCG")   <- as written in L3387  fmt #,##0
        values: L=72856.2
[3388] A="GNB" | C="Guinea-Bissau" | D="Cacheu" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.406, G=0.233, H=0.619, I=8913.19
    L  =SUMIFS(I:I,C:C,C3388,B:B,B3388,E:E,"BCG")   <- as written in L3388  fmt #,##0
        values: L=70362.32
[3389] A="GNB" | C="Guinea-Bissau" | D="Cacheu" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.888, G=0.786, H=0.954, I=8951.15
    L  =SUMIFS(I:I,C:C,C3389,B:B,B3389,E:E,"BCG")   <- as written in L3389  fmt #,##0
        values: L=70672.42
[3390] A="GNB" | C="Guinea-Bissau" | D="Cacheu" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.911, G=0.804, H=0.971, I=8997.89
    L  =SUMIFS(I:I,C:C,C3390,B:B,B3390,E:E,"BCG")   <- as written in L3390  fmt #,##0
        values: L=71046.18
[3391] A="GNB" | C="Guinea-Bissau" | D="Cacheu" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.891, G=0.759, H=0.971, I=9110.28
    L  =SUMIFS(I:I,C:C,C3391,B:B,B3391,E:E,"BCG")   <- as written in L3391  fmt #,##0
        values: L=71932.41
[3392] A="GNB" | C="Guinea-Bissau" | D="Cacheu" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.879, G=0.705, H=0.971, I=9227.28
    L  =SUMIFS(I:I,C:C,C3392,B:B,B3392,E:E,"BCG")   <- as written in L3392  fmt #,##0
        values: L=72856.2
[3393] A="GNB" | C="Guinea-Bissau" | D="Gabú" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.453, G=0.229, H=0.698, I=9960.65
    L  =SUMIFS(I:I,C:C,C3393,B:B,B3393,E:E,"BCG")   <- as written in L3393  fmt #,##0
        values: L=70362.32
[3394] A="GNB" | C="Guinea-Bissau" | D="Gabú" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.899, G=0.786, H=0.967, I=10005.52
    L  =SUMIFS(I:I,C:C,C3394,B:B,B3394,E:E,"BCG")   <- as written in L3394  fmt #,##0
        values: L=70672.42
[3395] A="GNB" | C="Guinea-Bissau" | D="Gabú" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.919, G=0.796, H=0.978, I=10059.2
    L  =SUMIFS(I:I,C:C,C3395,B:B,B3395,E:E,"BCG")   <- as written in L3395  fmt #,##0
        values: L=71046.18
[3396] A="GNB" | C="Guinea-Bissau" | D="Gabú" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.899, G=0.74, H=0.972, I=10185.29
    L  =SUMIFS(I:I,C:C,C3396,B:B,B3396,E:E,"BCG")   <- as written in L3396  fmt #,##0
        values: L=71932.41
[3397] A="GNB" | C="Guinea-Bissau" | D="Gabú" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.885, G=0.701, H=0.97, I=10316.09
    L  =SUMIFS(I:I,C:C,C3397,B:B,B3397,E:E,"BCG")   <- as written in L3397  fmt #,##0
        values: L=72856.2
[3398] A="GNB" | C:D="Guinea-Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.472, G=0.401, H=0.552
    L  =SUMIFS(I:I,C:C,C3398,B:B,B3398,E:E,"BCG")   <- as written in L3398  fmt #,##0
        values: L=70362.32
    I  EMPTY (no value, no formula)
[3399] A="GNB" | C:D="Guinea-Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.901, G=0.87, H=0.927
    L  =SUMIFS(I:I,C:C,C3399,B:B,B3399,E:E,"BCG")   <- as written in L3399  fmt #,##0
        values: L=70672.42
    I  EMPTY (no value, no formula)
[3400] A="GNB" | C:D="Guinea-Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.921, G=0.893, H=0.945
    L  =SUMIFS(I:I,C:C,C3400,B:B,B3400,E:E,"BCG")   <- as written in L3400  fmt #,##0
        values: L=71046.18
    I  EMPTY (no value, no formula)
[3401] A="GNB" | C:D="Guinea-Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.904, G=0.865, H=0.937
    L  =SUMIFS(I:I,C:C,C3401,B:B,B3401,E:E,"BCG")   <- as written in L3401  fmt #,##0
        values: L=71932.41
    I  EMPTY (no value, no formula)
[3402] A="GNB" | C:D="Guinea-Bissau" | E="BCG" | J="Guinea-Bissau" | K="Namibe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.894, G=0.845, H=0.936
    L  =SUMIFS(I:I,C:C,C3402,B:B,B3402,E:E,"BCG")   <- as written in L3402  fmt #,##0
        values: L=72856.2
    I  EMPTY (no value, no formula)
[3403] A="GNB" | C="Guinea-Bissau" | D="Oio" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.336, G=0.182, H=0.53, I=10915.03
    L  =SUMIFS(I:I,C:C,C3403,B:B,B3403,E:E,"BCG")   <- as written in L3403  fmt #,##0
        values: L=70362.32
[3404] A="GNB" | C="Guinea-Bissau" | D="Oio" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.846, G=0.724, H=0.934, I=10964.69
    L  =SUMIFS(I:I,C:C,C3404,B:B,B3404,E:E,"BCG")   <- as written in L3404  fmt #,##0
        values: L=70672.42
[3405] A="GNB" | C="Guinea-Bissau" | D="Oio" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.879, G=0.751, H=0.956, I=11024.74
    L  =SUMIFS(I:I,C:C,C3405,B:B,B3405,E:E,"BCG")   <- as written in L3405  fmt #,##0
        values: L=71046.18
[3406] A="GNB" | C="Guinea-Bissau" | D="Oio" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.858, G=0.701, H=0.959, I=11164.96
    L  =SUMIFS(I:I,C:C,C3406,B:B,B3406,E:E,"BCG")   <- as written in L3406  fmt #,##0
        values: L=71932.41
[3407] A="GNB" | C="Guinea-Bissau" | D="Oio" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.846, G=0.643, H=0.963, I=11308.35
    L  =SUMIFS(I:I,C:C,C3407,B:B,B3407,E:E,"BCG")   <- as written in L3407  fmt #,##0
        values: L=72856.2
[3408] A="GNB" | C="Guinea-Bissau" | D="Quinara" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.435, G=0.187, H=0.714, I=2955.86
    L  =SUMIFS(I:I,C:C,C3408,B:B,B3408,E:E,"BCG")   <- as written in L3408  fmt #,##0
        values: L=70362.32
[3409] A="GNB" | C="Guinea-Bissau" | D="Quinara" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.881, G=0.707, H=0.968, I=2969.05
    L  =SUMIFS(I:I,C:C,C3409,B:B,B3409,E:E,"BCG")   <- as written in L3409  fmt #,##0
        values: L=70672.42
[3410] A="GNB" | C="Guinea-Bissau" | D="Quinara" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.903, G=0.747, H=0.978, I=2984.7
    L  =SUMIFS(I:I,C:C,C3410,B:B,B3410,E:E,"BCG")   <- as written in L3410  fmt #,##0
        values: L=71046.18
[3411] A="GNB" | C="Guinea-Bissau" | D="Quinara" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.887, G=0.702, H=0.977, I=3021.71
    L  =SUMIFS(I:I,C:C,C3411,B:B,B3411,E:E,"BCG")   <- as written in L3411  fmt #,##0
        values: L=71932.41
[3412] A="GNB" | C="Guinea-Bissau" | D="Quinara" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.878, G=0.676, H=0.975, I=3060.51
    L  =SUMIFS(I:I,C:C,C3412,B:B,B3412,E:E,"BCG")   <- as written in L3412  fmt #,##0
        values: L=72856.2
[3413] A="GNB" | C="Guinea-Bissau" | D="Tombali" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.375, G=0.147, H=0.648, I=4459.63
    L  =SUMIFS(I:I,C:C,C3413,B:B,B3413,E:E,"BCG")   <- as written in L3413  fmt #,##0
        values: L=70362.32
[3414] A="GNB" | C="Guinea-Bissau" | D="Tombali" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.847, G=0.644, H=0.96, I=4479.61
    L  =SUMIFS(I:I,C:C,C3414,B:B,B3414,E:E,"BCG")   <- as written in L3414  fmt #,##0
        values: L=70672.42
[3415] A="GNB" | C="Guinea-Bissau" | D="Tombali" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.876, G=0.687, H=0.976, I=4503.34
    L  =SUMIFS(I:I,C:C,C3415,B:B,B3415,E:E,"BCG")   <- as written in L3415  fmt #,##0
        values: L=71046.18
[3416] A="GNB" | C="Guinea-Bissau" | D="Tombali" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.862, G=0.644, H=0.971, I=4559.2
    L  =SUMIFS(I:I,C:C,C3416,B:B,B3416,E:E,"BCG")   <- as written in L3416  fmt #,##0
        values: L=71932.41
[3417] A="GNB" | C="Guinea-Bissau" | D="Tombali" | E="BCG" | J="Guinea-Bissau" | K="Uíge" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.853, G=0.62, H=0.971, I=4617.75
    L  =SUMIFS(I:I,C:C,C3417,B:B,B3417,E:E,"BCG")   <- as written in L3417  fmt #,##0
        values: L=72856.2
[4418] A="KEN" | C="Kenya" | D="Baringo" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2021, F=0.962, G=0.932, H=0.981, I=19745.24
    L  =SUMIFS(I:I,C:C,C4418,B:B,B4418,E:E,"BCG")   <- as written in L4418  fmt #,##0
        values: L=1216236.67
[4419] A="KEN" | C="Kenya" | D="Baringo" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2022, F=0.959, G=0.912, H=0.985, I=19531.89
    L  =SUMIFS(I:I,C:C,C4419,B:B,B4419,E:E,"BCG")   <- as written in L4419  fmt #,##0
        values: L=1190385.7
[4420] A="KEN" | C="Kenya" | D="Baringo" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2023, F=0.936, G=0.851, H=0.977, I=19325.1
    L  =SUMIFS(I:I,C:C,C4420,B:B,B4420,E:E,"BCG")   <- as written in L4420  fmt #,##0
        values: L=1169529
[4421] A="KEN" | C="Kenya" | D="Baringo" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2024, F=0.919, G=0.814, H=0.975, I=19387.51
    L  =SUMIFS(I:I,C:C,C4421,B:B,B4421,E:E,"BCG")   <- as written in L4421  fmt #,##0
        values: L=1167990.49
[4422] A="KEN" | C="Kenya" | D="Baringo" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2025, F=0.927, G=0.812, H=0.982, I=19473.68
    L  =SUMIFS(I:I,C:C,C4422,B:B,B4422,E:E,"BCG")   <- as written in L4422  fmt #,##0
        values: L=1166583.75
[4423] A="KEN" | C="Kenya" | D="Bomet" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2021, F=0.97, G=0.944, H=0.986, I=20984.77
    L  =SUMIFS(I:I,C:C,C4423,B:B,B4423,E:E,"BCG")   <- as written in L4423  fmt #,##0
        values: L=1216236.67
[4424] A="KEN" | C="Kenya" | D="Bomet" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2022, F=0.97, G=0.93, H=0.99, I=19977.57
    L  =SUMIFS(I:I,C:C,C4424,B:B,B4424,E:E,"BCG")   <- as written in L4424  fmt #,##0
        values: L=1190385.7
[4425] A="KEN" | C="Kenya" | D="Bomet" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2023, F=0.948, G=0.862, H=0.985, I=19096.1
    L  =SUMIFS(I:I,C:C,C4425,B:B,B4425,E:E,"BCG")   <- as written in L4425  fmt #,##0
        values: L=1169529
[4426] A="KEN" | C="Kenya" | D="Bomet" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2024, F=0.931, G=0.82, H=0.982, I=18625.73
    L  =SUMIFS(I:I,C:C,C4426,B:B,B4426,E:E,"BCG")   <- as written in L4426  fmt #,##0
        values: L=1167990.49
[4427] A="KEN" | C="Kenya" | D="Bomet" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2025, F=0.937, G=0.825, H=0.988, I=18205.57
    L  =SUMIFS(I:I,C:C,C4427,B:B,B4427,E:E,"BCG")   <- as written in L4427  fmt #,##0
        values: L=1166583.75
[4428] A="KEN" | C="Kenya" | D="Bungoma" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2021, F=0.975, G=0.95, H=0.99, I=53579.62
    L  =SUMIFS(I:I,C:C,C4428,B:B,B4428,E:E,"BCG")   <- as written in L4428  fmt #,##0
        values: L=1216236.67
[4429] A="KEN" | C="Kenya" | D="Bungoma" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2022, F=0.974, G=0.941, H=0.992, I=53686.17
    L  =SUMIFS(I:I,C:C,C4429,B:B,B4429,E:E,"BCG")   <- as written in L4429  fmt #,##0
        values: L=1190385.7
[4430] A="KEN" | C="Kenya" | D="Bungoma" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2023, F=0.952, G=0.878, H=0.988, I=53885.02
    L  =SUMIFS(I:I,C:C,C4430,B:B,B4430,E:E,"BCG")   <- as written in L4430  fmt #,##0
        values: L=1169529
[4431] A="KEN" | C="Kenya" | D="Bungoma" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2024, F=0.933, G=0.823, H=0.984, I=54792.77
    L  =SUMIFS(I:I,C:C,C4431,B:B,B4431,E:E,"BCG")   <- as written in L4431  fmt #,##0
        values: L=1167990.49
[4432] A="KEN" | C="Kenya" | D="Bungoma" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2025, F=0.938, G=0.84, H=0.987, I=55736.22
    L  =SUMIFS(I:I,C:C,C4432,B:B,B4432,E:E,"BCG")   <- as written in L4432  fmt #,##0
        values: L=1166583.75
[4433] A="KEN" | C="Kenya" | D="Busia" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2021, F=0.809, G=0.687, H=0.896, I=27327.9
    L  =SUMIFS(I:I,C:C,C4433,B:B,B4433,E:E,"BCG")   <- as written in L4433  fmt #,##0
        values: L=1216236.67
[4434] A="KEN" | C="Kenya" | D="Busia" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2022, F=0.797, G=0.635, H=0.922, I=27106.21
    L  =SUMIFS(I:I,C:C,C4434,B:B,B4434,E:E,"BCG")   <- as written in L4434  fmt #,##0
        values: L=1190385.7
[4435] A="KEN" | C="Kenya" | D="Busia" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2023, F=0.682, G=0.434, H=0.884, I=26928.56
    L  =SUMIFS(I:I,C:C,C4435,B:B,B4435,E:E,"BCG")   <- as written in L4435  fmt #,##0
        values: L=1169529
[4436] A="KEN" | C="Kenya" | D="Busia" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2024, F=0.608, G=0.315, H=0.867, I=27095.76
    L  =SUMIFS(I:I,C:C,C4436,B:B,B4436,E:E,"BCG")   <- as written in L4436  fmt #,##0
        values: L=1167990.49
[4437] A="KEN" | C="Kenya" | D="Busia" | E="BCG" | J="Kenya" | K="Bahrain"
    B,F:I  entered values: B=2025, F=0.628, G=0.318, H=0.867, I=27268.33
    L  =SUMIFS(I:I,C:C,C4437,B:B,B4437,E:E,"BCG")   <- as written in L4437  fmt #,##0
        values: L=1166583.75
[4438] A="KEN" | C="Kenya" | D="Elgeyo-Marakwet" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.991, G=0.983, H=0.996, I=12768.11
    L  =SUMIFS(I:I,C:C,C4438,B:B,B4438,E:E,"BCG")   <- as written in L4438  fmt #,##0
        values: L=1216236.67
[4439] A="KEN" | C="Kenya" | D="Elgeyo-Marakwet" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.989, G=0.976, H=0.996, I=12795.02
    L  =SUMIFS(I:I,C:C,C4439,B:B,B4439,E:E,"BCG")   <- as written in L4439  fmt #,##0
        values: L=1190385.7
[4440] A="KEN" | C="Kenya" | D="Elgeyo-Marakwet" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.981, G=0.954, H=0.995, I=12820.62
    L  =SUMIFS(I:I,C:C,C4440,B:B,B4440,E:E,"BCG")   <- as written in L4440  fmt #,##0
        values: L=1169529
[4441] A="KEN" | C="Kenya" | D="Elgeyo-Marakwet" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.975, G=0.939, H=0.994, I=13026.79
    L  =SUMIFS(I:I,C:C,C4441,B:B,B4441,E:E,"BCG")   <- as written in L4441  fmt #,##0
        values: L=1167990.49
[4442] A="KEN" | C="Kenya" | D="Elgeyo-Marakwet" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.978, G=0.939, H=0.996, I=13240.84
    L  =SUMIFS(I:I,C:C,C4442,B:B,B4442,E:E,"BCG")   <- as written in L4442  fmt #,##0
        values: L=1166583.75
[4443] A="KEN" | C="Kenya" | D="Embu" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.997, G=0.994, H=0.999, I=10589.05
    L  =SUMIFS(I:I,C:C,C4443,B:B,B4443,E:E,"BCG")   <- as written in L4443  fmt #,##0
        values: L=1216236.67
[4444] A="KEN" | C="Kenya" | D="Embu" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.997, G=0.993, H=0.999, I=10163.29
    L  =SUMIFS(I:I,C:C,C4444,B:B,B4444,E:E,"BCG")   <- as written in L4444  fmt #,##0
        values: L=1190385.7
[4445] A="KEN" | C="Kenya" | D="Embu" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.994, G=0.984, H=0.999, I=9806.46
    L  =SUMIFS(I:I,C:C,C4445,B:B,B4445,E:E,"BCG")   <- as written in L4445  fmt #,##0
        values: L=1169529
[4446] A="KEN" | C="Kenya" | D="Embu" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.992, G=0.978, H=0.998, I=9637.86
    L  =SUMIFS(I:I,C:C,C4446,B:B,B4446,E:E,"BCG")   <- as written in L4446  fmt #,##0
        values: L=1167990.49
[4447] A="KEN" | C="Kenya" | D="Embu" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.993, G=0.98, H=0.999, I=9454.85
    L  =SUMIFS(I:I,C:C,C4447,B:B,B4447,E:E,"BCG")   <- as written in L4447  fmt #,##0
        values: L=1166583.75
[4448] A="KEN" | C="Kenya" | D="Garissa" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.69, G=0.606, H=0.765, I=39576.29
    L  =SUMIFS(I:I,C:C,C4448,B:B,B4448,E:E,"BCG")   <- as written in L4448  fmt #,##0
        values: L=1216236.67
[4449] A="KEN" | C="Kenya" | D="Garissa" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.664, G=0.523, H=0.792, I=40182.19
    L  =SUMIFS(I:I,C:C,C4449,B:B,B4449,E:E,"BCG")   <- as written in L4449  fmt #,##0
        values: L=1190385.7
[4450] A="KEN" | C="Kenya" | D="Garissa" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.496, G=0.326, H=0.67, I=40834.15
    L  =SUMIFS(I:I,C:C,C4450,B:B,B4450,E:E,"BCG")   <- as written in L4450  fmt #,##0
        values: L=1169529
[4451] A="KEN" | C="Kenya" | D="Garissa" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.421, G=0.25, H=0.62, I=41638.67
    L  =SUMIFS(I:I,C:C,C4451,B:B,B4451,E:E,"BCG")   <- as written in L4451  fmt #,##0
        values: L=1167990.49
[4452] A="KEN" | C="Kenya" | D="Garissa" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.446, G=0.26, H=0.662, I=42441.77
    L  =SUMIFS(I:I,C:C,C4452,B:B,B4452,E:E,"BCG")   <- as written in L4452  fmt #,##0
        values: L=1166583.75
[4453] A="KEN" | C="Kenya" | D="Homa Bay" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.963, G=0.929, H=0.982, I=30099.91
    L  =SUMIFS(I:I,C:C,C4453,B:B,B4453,E:E,"BCG")   <- as written in L4453  fmt #,##0
        values: L=1216236.67
[4454] A="KEN" | C="Kenya" | D="Homa Bay" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.961, G=0.906, H=0.986, I=28904.39
    L  =SUMIFS(I:I,C:C,C4454,B:B,B4454,E:E,"BCG")   <- as written in L4454  fmt #,##0
        values: L=1190385.7
[4455] A="KEN" | C="Kenya" | D="Homa Bay" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.931, G=0.84, H=0.98, I=27888.92
    L  =SUMIFS(I:I,C:C,C4455,B:B,B4455,E:E,"BCG")   <- as written in L4455  fmt #,##0
        values: L=1169529
[4456] A="KEN" | C="Kenya" | D="Homa Bay" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.906, G=0.772, H=0.974, I=27566.21
    L  =SUMIFS(I:I,C:C,C4456,B:B,B4456,E:E,"BCG")   <- as written in L4456  fmt #,##0
        values: L=1167990.49
[4457] A="KEN" | C="Kenya" | D="Homa Bay" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.911, G=0.765, H=0.979, I=27273.6
    L  =SUMIFS(I:I,C:C,C4457,B:B,B4457,E:E,"BCG")   <- as written in L4457  fmt #,##0
        values: L=1166583.75
[4458] A="KEN" | C="Kenya" | D="Isiolo" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.975, G=0.962, H=0.986, I=8784.15
    L  =SUMIFS(I:I,C:C,C4458,B:B,B4458,E:E,"BCG")   <- as written in L4458  fmt #,##0
        values: L=1216236.67
[4459] A="KEN" | C="Kenya" | D="Isiolo" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.973, G=0.949, H=0.987, I=8858.72
    L  =SUMIFS(I:I,C:C,C4459,B:B,B4459,E:E,"BCG")   <- as written in L4459  fmt #,##0
        values: L=1190385.7
[4460] A="KEN" | C="Kenya" | D="Isiolo" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.946, G=0.896, H=0.977, I=8971.54
    L  =SUMIFS(I:I,C:C,C4460,B:B,B4460,E:E,"BCG")   <- as written in L4460  fmt #,##0
        values: L=1169529
[4461] A="KEN" | C="Kenya" | D="Isiolo" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.928, G=0.851, H=0.972, I=9232.11
    L  =SUMIFS(I:I,C:C,C4461,B:B,B4461,E:E,"BCG")   <- as written in L4461  fmt #,##0
        values: L=1167990.49
[4462] A="KEN" | C="Kenya" | D="Isiolo" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.932, G=0.85, H=0.975, I=9481.96
    L  =SUMIFS(I:I,C:C,C4462,B:B,B4462,E:E,"BCG")   <- as written in L4462  fmt #,##0
        values: L=1166583.75
[4463] A="KEN" | C="Kenya" | D="Kajiado" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.948, G=0.914, H=0.972, I=30483.7
    L  =SUMIFS(I:I,C:C,C4463,B:B,B4463,E:E,"BCG")   <- as written in L4463  fmt #,##0
        values: L=1216236.67
[4464] A="KEN" | C="Kenya" | D="Kajiado" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.946, G=0.89, H=0.977, I=30008.36
    L  =SUMIFS(I:I,C:C,C4464,B:B,B4464,E:E,"BCG")   <- as written in L4464  fmt #,##0
        values: L=1190385.7
[4465] A="KEN" | C="Kenya" | D="Kajiado" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.91, G=0.814, H=0.967, I=29670.04
    L  =SUMIFS(I:I,C:C,C4465,B:B,B4465,E:E,"BCG")   <- as written in L4465  fmt #,##0
        values: L=1169529
[4466] A="KEN" | C="Kenya" | D="Kajiado" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.884, G=0.751, H=0.957, I=29896.76
    L  =SUMIFS(I:I,C:C,C4466,B:B,B4466,E:E,"BCG")   <- as written in L4466  fmt #,##0
        values: L=1167990.49
[4467] A="KEN" | C="Kenya" | D="Kajiado" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.895, G=0.779, H=0.965, I=30060.48
    L  =SUMIFS(I:I,C:C,C4467,B:B,B4467,E:E,"BCG")   <- as written in L4467  fmt #,##0
        values: L=1166583.75
[4468] A="KEN" | C="Kenya" | D="Kakamega" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.972, G=0.942, H=0.99, I=50193.74
    L  =SUMIFS(I:I,C:C,C4468,B:B,B4468,E:E,"BCG")   <- as written in L4468  fmt #,##0
        values: L=1216236.67
[4469] A="KEN" | C="Kenya" | D="Kakamega" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.97, G=0.925, H=0.992, I=48593.01
    L  =SUMIFS(I:I,C:C,C4469,B:B,B4469,E:E,"BCG")   <- as written in L4469  fmt #,##0
        values: L=1190385.7
[4470] A="KEN" | C="Kenya" | D="Kakamega" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.944, G=0.844, H=0.989, I=47278.33
    L  =SUMIFS(I:I,C:C,C4470,B:B,B4470,E:E,"BCG")   <- as written in L4470  fmt #,##0
        values: L=1169529
[4471] A="KEN" | C="Kenya" | D="Kakamega" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.921, G=0.791, H=0.985, I=46849.37
    L  =SUMIFS(I:I,C:C,C4471,B:B,B4471,E:E,"BCG")   <- as written in L4471  fmt #,##0
        values: L=1167990.49
[4472] A="KEN" | C="Kenya" | D="Kakamega" | E="BCG" | J="Kenya" | K="Bangladesh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.928, G=0.813, H=0.986, I=46520.2
    L  =SUMIFS(I:I,C:C,C4472,B:B,B4472,E:E,"BCG")   <- as written in L4472  fmt #,##0
        values: L=1166583.75
[4473] A="KEN" | C:D="Kenya" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.95, G=0.927, H=0.967
    L  =SUMIFS(I:I,C:C,C4473,B:B,B4473,E:E,"BCG")   <- as written in L4473  fmt #,##0
        values: L=1216236.67
    I  EMPTY (no value, no formula)
[4474] A="KEN" | C:D="Kenya" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.947, G=0.922, H=0.965
    L  =SUMIFS(I:I,C:C,C4474,B:B,B4474,E:E,"BCG")   <- as written in L4474  fmt #,##0
        values: L=1190385.7
    I  EMPTY (no value, no formula)
[4475] A="KEN" | C:D="Kenya" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.912, G=0.871, H=0.943
    L  =SUMIFS(I:I,C:C,C4475,B:B,B4475,E:E,"BCG")   <- as written in L4475  fmt #,##0
        values: L=1169529
    I  EMPTY (no value, no formula)
[4476] A="KEN" | C:D="Kenya" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.888, G=0.832, H=0.928
    L  =SUMIFS(I:I,C:C,C4476,B:B,B4476,E:E,"BCG")   <- as written in L4476  fmt #,##0
        values: L=1167990.49
    I  EMPTY (no value, no formula)
[4477] A="KEN" | C:D="Kenya" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.897, G=0.841, H=0.937
    L  =SUMIFS(I:I,C:C,C4477,B:B,B4477,E:E,"BCG")   <- as written in L4477  fmt #,##0
        values: L=1166583.75
    I  EMPTY (no value, no formula)
[4478] A="KEN" | C="Kenya" | D="Kericho" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.932, G=0.877, H=0.966, I=23666.8
    L  =SUMIFS(I:I,C:C,C4478,B:B,B4478,E:E,"BCG")   <- as written in L4478  fmt #,##0
        values: L=1216236.67
[4479] A="KEN" | C="Kenya" | D="Kericho" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.931, G=0.851, H=0.975, I=23533.28
    L  =SUMIFS(I:I,C:C,C4479,B:B,B4479,E:E,"BCG")   <- as written in L4479  fmt #,##0
        values: L=1190385.7
[4480] A="KEN" | C="Kenya" | D="Kericho" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.887, G=0.752, H=0.966, I=23520.53
    L  =SUMIFS(I:I,C:C,C4480,B:B,B4480,E:E,"BCG")   <- as written in L4480  fmt #,##0
        values: L=1169529
[4481] A="KEN" | C="Kenya" | D="Kericho" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.859, G=0.662, H=0.958, I=23979.62
    L  =SUMIFS(I:I,C:C,C4481,B:B,B4481,E:E,"BCG")   <- as written in L4481  fmt #,##0
        values: L=1167990.49
[4482] A="KEN" | C="Kenya" | D="Kericho" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.872, G=0.661, H=0.966, I=24389.93
    L  =SUMIFS(I:I,C:C,C4482,B:B,B4482,E:E,"BCG")   <- as written in L4482  fmt #,##0
        values: L=1166583.75
[4483] A="KEN" | C="Kenya" | D="Kiambu" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.976, G=0.958, H=0.988, I=46462.42
    L  =SUMIFS(I:I,C:C,C4483,B:B,B4483,E:E,"BCG")   <- as written in L4483  fmt #,##0
        values: L=1216236.67
[4484] A="KEN" | C="Kenya" | D="Kiambu" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.974, G=0.941, H=0.99, I=45043.95
    L  =SUMIFS(I:I,C:C,C4484,B:B,B4484,E:E,"BCG")   <- as written in L4484  fmt #,##0
        values: L=1190385.7
[4485] A="KEN" | C="Kenya" | D="Kiambu" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.948, G=0.865, H=0.986, I=43797.3
    L  =SUMIFS(I:I,C:C,C4485,B:B,B4485,E:E,"BCG")   <- as written in L4485  fmt #,##0
        values: L=1169529
[4486] A="KEN" | C="Kenya" | D="Kiambu" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.925, G=0.807, H=0.983, I=43474.15
    L  =SUMIFS(I:I,C:C,C4486,B:B,B4486,E:E,"BCG")   <- as written in L4486  fmt #,##0
        values: L=1167990.49
[4487] A="KEN" | C="Kenya" | D="Kiambu" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.931, G=0.808, H=0.986, I=43058.37
    L  =SUMIFS(I:I,C:C,C4487,B:B,B4487,E:E,"BCG")   <- as written in L4487  fmt #,##0
        values: L=1166583.75
[4488] A="KEN" | C="Kenya" | D="Kilifi" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.996, G=0.99, H=0.998, I=40227.1
    L  =SUMIFS(I:I,C:C,C4488,B:B,B4488,E:E,"BCG")   <- as written in L4488  fmt #,##0
        values: L=1216236.67
[4489] A="KEN" | C="Kenya" | D="Kilifi" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.995, G=0.988, H=0.999, I=39483.11
    L  =SUMIFS(I:I,C:C,C4489,B:B,B4489,E:E,"BCG")   <- as written in L4489  fmt #,##0
        values: L=1190385.7
[4490] A="KEN" | C="Kenya" | D="Kilifi" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.991, G=0.975, H=0.998, I=38970.6
    L  =SUMIFS(I:I,C:C,C4490,B:B,B4490,E:E,"BCG")   <- as written in L4490  fmt #,##0
        values: L=1169529
[4491] A="KEN" | C="Kenya" | D="Kilifi" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.986, G=0.96, H=0.997, I=39148.34
    L  =SUMIFS(I:I,C:C,C4491,B:B,B4491,E:E,"BCG")   <- as written in L4491  fmt #,##0
        values: L=1167990.49
[4492] A="KEN" | C="Kenya" | D="Kilifi" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.988, G=0.964, H=0.997, I=39256.06
    L  =SUMIFS(I:I,C:C,C4492,B:B,B4492,E:E,"BCG")   <- as written in L4492  fmt #,##0
        values: L=1166583.75
[4493] A="KEN" | C="Kenya" | D="Kirinyaga" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.95, G=0.906, H=0.979, I=9225.82
    L  =SUMIFS(I:I,C:C,C4493,B:B,B4493,E:E,"BCG")   <- as written in L4493  fmt #,##0
        values: L=1216236.67
[4494] A="KEN" | C="Kenya" | D="Kirinyaga" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.946, G=0.879, H=0.983, I=8909.82
    L  =SUMIFS(I:I,C:C,C4494,B:B,B4494,E:E,"BCG")   <- as written in L4494  fmt #,##0
        values: L=1190385.7
[4495] A="KEN" | C="Kenya" | D="Kirinyaga" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.9, G=0.745, H=0.973, I=8643.45
    L  =SUMIFS(I:I,C:C,C4495,B:B,B4495,E:E,"BCG")   <- as written in L4495  fmt #,##0
        values: L=1169529
[4496] A="KEN" | C="Kenya" | D="Kirinyaga" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.862, G=0.658, H=0.97, I=8526.72
    L  =SUMIFS(I:I,C:C,C4496,B:B,B4496,E:E,"BCG")   <- as written in L4496  fmt #,##0
        values: L=1167990.49
[4497] A="KEN" | C="Kenya" | D="Kirinyaga" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.873, G=0.663, H=0.973, I=8419.23
    L  =SUMIFS(I:I,C:C,C4497,B:B,B4497,E:E,"BCG")   <- as written in L4497  fmt #,##0
        values: L=1166583.75
[4498] A="KEN" | C="Kenya" | D="Kisii" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.932, G=0.876, H=0.969, I=26332.8
    L  =SUMIFS(I:I,C:C,C4498,B:B,B4498,E:E,"BCG")   <- as written in L4498  fmt #,##0
        values: L=1216236.67
[4499] A="KEN" | C="Kenya" | D="Kisii" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.929, G=0.841, H=0.978, I=25023.7
    L  =SUMIFS(I:I,C:C,C4499,B:B,B4499,E:E,"BCG")   <- as written in L4499  fmt #,##0
        values: L=1190385.7
[4500] A="KEN" | C="Kenya" | D="Kisii" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.881, G=0.728, H=0.966, I=23972.9
    L  =SUMIFS(I:I,C:C,C4500,B:B,B4500,E:E,"BCG")   <- as written in L4500  fmt #,##0
        values: L=1169529
[4501] A="KEN" | C="Kenya" | D="Kisii" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.846, G=0.65, H=0.961, I=23469.44
    L  =SUMIFS(I:I,C:C,C4501,B:B,B4501,E:E,"BCG")   <- as written in L4501  fmt #,##0
        values: L=1167990.49
[4502] A="KEN" | C="Kenya" | D="Kisii" | E="BCG" | J="Kenya" | K="Barisal" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.857, G=0.638, H=0.967, I=22971.63
    L  =SUMIFS(I:I,C:C,C4502,B:B,B4502,E:E,"BCG")   <- as written in L4502  fmt #,##0
        values: L=1166583.75
[4503] A="KEN" | C="Kenya" | D="Kisumu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.945, G=0.895, H=0.974, I=27859.78
    L  =SUMIFS(I:I,C:C,C4503,B:B,B4503,E:E,"BCG")   <- as written in L4503  fmt #,##0
        values: L=1216236.67
[4504] A="KEN" | C="Kenya" | D="Kisumu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.941, G=0.866, H=0.981, I=27094.65
    L  =SUMIFS(I:I,C:C,C4504,B:B,B4504,E:E,"BCG")   <- as written in L4504  fmt #,##0
        values: L=1190385.7
[4505] A="KEN" | C="Kenya" | D="Kisumu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.898, G=0.751, H=0.97, I=26425.19
    L  =SUMIFS(I:I,C:C,C4505,B:B,B4505,E:E,"BCG")   <- as written in L4505  fmt #,##0
        values: L=1169529
[4506] A="KEN" | C="Kenya" | D="Kisumu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.865, G=0.66, H=0.958, I=26255.14
    L  =SUMIFS(I:I,C:C,C4506,B:B,B4506,E:E,"BCG")   <- as written in L4506  fmt #,##0
        values: L=1167990.49
[4507] A="KEN" | C="Kenya" | D="Kisumu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.874, G=0.672, H=0.967, I=26082.63
    L  =SUMIFS(I:I,C:C,C4507,B:B,B4507,E:E,"BCG")   <- as written in L4507  fmt #,##0
        values: L=1166583.75
[4508] A="KEN" | C="Kenya" | D="Kitui" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.88, G=0.81, H=0.928, I=24424.72
    L  =SUMIFS(I:I,C:C,C4508,B:B,B4508,E:E,"BCG")   <- as written in L4508  fmt #,##0
        values: L=1216236.67
[4509] A="KEN" | C="Kenya" | D="Kitui" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.876, G=0.77, H=0.945, I=23244.04
    L  =SUMIFS(I:I,C:C,C4509,B:B,B4509,E:E,"BCG")   <- as written in L4509  fmt #,##0
        values: L=1190385.7
[4510] A="KEN" | C="Kenya" | D="Kitui" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.8, G=0.629, H=0.913, I=22271.41
    L  =SUMIFS(I:I,C:C,C4510,B:B,B4510,E:E,"BCG")   <- as written in L4510  fmt #,##0
        values: L=1169529
[4511] A="KEN" | C="Kenya" | D="Kitui" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.751, G=0.555, H=0.895, I=21831.76
    L  =SUMIFS(I:I,C:C,C4511,B:B,B4511,E:E,"BCG")   <- as written in L4511  fmt #,##0
        values: L=1167990.49
[4512] A="KEN" | C="Kenya" | D="Kitui" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.771, G=0.562, H=0.911, I=21389.84
    L  =SUMIFS(I:I,C:C,C4512,B:B,B4512,E:E,"BCG")   <- as written in L4512  fmt #,##0
        values: L=1166583.75
[4513] A="KEN" | C="Kenya" | D="Kwale" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.864, G=0.781, H=0.925, I=24255.5
    L  =SUMIFS(I:I,C:C,C4513,B:B,B4513,E:E,"BCG")   <- as written in L4513  fmt #,##0
        values: L=1216236.67
[4514] A="KEN" | C="Kenya" | D="Kwale" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.858, G=0.722, H=0.943, I=23833.67
    L  =SUMIFS(I:I,C:C,C4514,B:B,B4514,E:E,"BCG")   <- as written in L4514  fmt #,##0
        values: L=1190385.7
[4515] A="KEN" | C="Kenya" | D="Kwale" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.767, G=0.544, H=0.903, I=23547.67
    L  =SUMIFS(I:I,C:C,C4515,B:B,B4515,E:E,"BCG")   <- as written in L4515  fmt #,##0
        values: L=1169529
[4516] A="KEN" | C="Kenya" | D="Kwale" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.712, G=0.441, H=0.893, I=23679.71
    L  =SUMIFS(I:I,C:C,C4516,B:B,B4516,E:E,"BCG")   <- as written in L4516  fmt #,##0
        values: L=1167990.49
[4517] A="KEN" | C="Kenya" | D="Kwale" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.737, G=0.433, H=0.911, I=23789.1
    L  =SUMIFS(I:I,C:C,C4517,B:B,B4517,E:E,"BCG")   <- as written in L4517  fmt #,##0
        values: L=1166583.75
[4518] A="KEN" | C="Kenya" | D="Laikipia" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.946, G=0.908, H=0.971, I=10851.71
    L  =SUMIFS(I:I,C:C,C4518,B:B,B4518,E:E,"BCG")   <- as written in L4518  fmt #,##0
        values: L=1216236.67
[4519] A="KEN" | C="Kenya" | D="Laikipia" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.943, G=0.872, H=0.978, I=10638.19
    L  =SUMIFS(I:I,C:C,C4519,B:B,B4519,E:E,"BCG")   <- as written in L4519  fmt #,##0
        values: L=1190385.7
[4520] A="KEN" | C="Kenya" | D="Laikipia" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.908, G=0.785, H=0.969, I=10449.93
    L  =SUMIFS(I:I,C:C,C4520,B:B,B4520,E:E,"BCG")   <- as written in L4520  fmt #,##0
        values: L=1169529
[4521] A="KEN" | C="Kenya" | D="Laikipia" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.88, G=0.726, H=0.962, I=10446.4
    L  =SUMIFS(I:I,C:C,C4521,B:B,B4521,E:E,"BCG")   <- as written in L4521  fmt #,##0
        values: L=1167990.49
[4522] A="KEN" | C="Kenya" | D="Laikipia" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.891, G=0.728, H=0.969, I=10443.56
    L  =SUMIFS(I:I,C:C,C4522,B:B,B4522,E:E,"BCG")   <- as written in L4522  fmt #,##0
        values: L=1166583.75
[4523] A="KEN" | C="Kenya" | D="Lamu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.948, G=0.897, H=0.977, I=3533.24
    L  =SUMIFS(I:I,C:C,C4523,B:B,B4523,E:E,"BCG")   <- as written in L4523  fmt #,##0
        values: L=1216236.67
[4524] A="KEN" | C="Kenya" | D="Lamu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.94, G=0.872, H=0.98, I=3505.23
    L  =SUMIFS(I:I,C:C,C4524,B:B,B4524,E:E,"BCG")   <- as written in L4524  fmt #,##0
        values: L=1190385.7
[4525] A="KEN" | C="Kenya" | D="Lamu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.873, G=0.737, H=0.962, I=3506.53
    L  =SUMIFS(I:I,C:C,C4525,B:B,B4525,E:E,"BCG")   <- as written in L4525  fmt #,##0
        values: L=1169529
[4526] A="KEN" | C="Kenya" | D="Lamu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.85, G=0.646, H=0.961, I=3559.09
    L  =SUMIFS(I:I,C:C,C4526,B:B,B4526,E:E,"BCG")   <- as written in L4526  fmt #,##0
        values: L=1167990.49
[4527] A="KEN" | C="Kenya" | D="Lamu" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.893, G=0.725, H=0.975, I=3599.45
    L  =SUMIFS(I:I,C:C,C4527,B:B,B4527,E:E,"BCG")   <- as written in L4527  fmt #,##0
        values: L=1166583.75
[4528] A="KEN" | C="Kenya" | D="Machakos" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.969, G=0.943, H=0.987, I=25713.37
    L  =SUMIFS(I:I,C:C,C4528,B:B,B4528,E:E,"BCG")   <- as written in L4528  fmt #,##0
        values: L=1216236.67
[4529] A="KEN" | C="Kenya" | D="Machakos" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.968, G=0.924, H=0.99, I=24822.53
    L  =SUMIFS(I:I,C:C,C4529,B:B,B4529,E:E,"BCG")   <- as written in L4529  fmt #,##0
        values: L=1190385.7
[4530] A="KEN" | C="Kenya" | D="Machakos" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.942, G=0.848, H=0.984, I=24081.81
    L  =SUMIFS(I:I,C:C,C4530,B:B,B4530,E:E,"BCG")   <- as written in L4530  fmt #,##0
        values: L=1169529
[4531] A="KEN" | C="Kenya" | D="Machakos" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.922, G=0.781, H=0.981, I=23851.47
    L  =SUMIFS(I:I,C:C,C4531,B:B,B4531,E:E,"BCG")   <- as written in L4531  fmt #,##0
        values: L=1167990.49
[4532] A="KEN" | C="Kenya" | D="Machakos" | E="BCG" | J="Kenya" | K="Chittagong" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.93, G=0.807, H=0.984, I=23556.08
    L  =SUMIFS(I:I,C:C,C4532,B:B,B4532,E:E,"BCG")   <- as written in L4532  fmt #,##0
        values: L=1166583.75
[4533] A="KEN" | C="Kenya" | D="Makueni" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.986, G=0.972, H=0.995, I=17271.03
    L  =SUMIFS(I:I,C:C,C4533,B:B,B4533,E:E,"BCG")   <- as written in L4533  fmt #,##0
        values: L=1216236.67
[4534] A="KEN" | C="Kenya" | D="Makueni" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.986, G=0.969, H=0.996, I=16609.62
    L  =SUMIFS(I:I,C:C,C4534,B:B,B4534,E:E,"BCG")   <- as written in L4534  fmt #,##0
        values: L=1190385.7
[4535] A="KEN" | C="Kenya" | D="Makueni" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.974, G=0.936, H=0.994, I=16064.8
    L  =SUMIFS(I:I,C:C,C4535,B:B,B4535,E:E,"BCG")   <- as written in L4535  fmt #,##0
        values: L=1169529
[4536] A="KEN" | C="Kenya" | D="Makueni" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.964, G=0.902, H=0.992, I=15795.9
    L  =SUMIFS(I:I,C:C,C4536,B:B,B4536,E:E,"BCG")   <- as written in L4536  fmt #,##0
        values: L=1167990.49
[4537] A="KEN" | C="Kenya" | D="Makueni" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.968, G=0.91, H=0.993, I=15504.93
    L  =SUMIFS(I:I,C:C,C4537,B:B,B4537,E:E,"BCG")   <- as written in L4537  fmt #,##0
        values: L=1166583.75
[4538] A="KEN" | C="Kenya" | D="Mandera" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.705, G=0.641, H=0.762, I=38445.05
    L  =SUMIFS(I:I,C:C,C4538,B:B,B4538,E:E,"BCG")   <- as written in L4538  fmt #,##0
        values: L=1216236.67
[4539] A="KEN" | C="Kenya" | D="Mandera" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.7, G=0.575, H=0.812, I=37287.62
    L  =SUMIFS(I:I,C:C,C4539,B:B,B4539,E:E,"BCG")   <- as written in L4539  fmt #,##0
        values: L=1190385.7
[4540] A="KEN" | C="Kenya" | D="Mandera" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.528, G=0.35, H=0.712, I=36316.7
    L  =SUMIFS(I:I,C:C,C4540,B:B,B4540,E:E,"BCG")   <- as written in L4540  fmt #,##0
        values: L=1169529
[4541] A="KEN" | C="Kenya" | D="Mandera" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.425, G=0.245, H=0.635, I=35584.89
    L  =SUMIFS(I:I,C:C,C4541,B:B,B4541,E:E,"BCG")   <- as written in L4541  fmt #,##0
        values: L=1167990.49
[4542] A="KEN" | C="Kenya" | D="Mandera" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.481, G=0.261, H=0.696, I=34978.54
    L  =SUMIFS(I:I,C:C,C4542,B:B,B4542,E:E,"BCG")   <- as written in L4542  fmt #,##0
        values: L=1166583.75
[4543] A="KEN" | C="Kenya" | D="Marsabit" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.926, G=0.893, H=0.952, I=17842.31
    L  =SUMIFS(I:I,C:C,C4543,B:B,B4543,E:E,"BCG")   <- as written in L4543  fmt #,##0
        values: L=1216236.67
[4544] A="KEN" | C="Kenya" | D="Marsabit" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.917, G=0.862, H=0.954, I=17991.37
    L  =SUMIFS(I:I,C:C,C4544,B:B,B4544,E:E,"BCG")   <- as written in L4544  fmt #,##0
        values: L=1190385.7
[4545] A="KEN" | C="Kenya" | D="Marsabit" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.855, G=0.755, H=0.921, I=18222.78
    L  =SUMIFS(I:I,C:C,C4545,B:B,B4545,E:E,"BCG")   <- as written in L4545  fmt #,##0
        values: L=1169529
[4546] A="KEN" | C="Kenya" | D="Marsabit" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.806, G=0.676, H=0.896, I=18677.22
    L  =SUMIFS(I:I,C:C,C4546,B:B,B4546,E:E,"BCG")   <- as written in L4546  fmt #,##0
        values: L=1167990.49
[4547] A="KEN" | C="Kenya" | D="Marsabit" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.817, G=0.69, H=0.915, I=19103.14
    L  =SUMIFS(I:I,C:C,C4547,B:B,B4547,E:E,"BCG")   <- as written in L4547  fmt #,##0
        values: L=1166583.75
[4548] A="KEN" | C="Kenya" | D="Meru" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.989, G=0.976, H=0.995, I=30553.5
    L  =SUMIFS(I:I,C:C,C4548,B:B,B4548,E:E,"BCG")   <- as written in L4548  fmt #,##0
        values: L=1216236.67
[4549] A="KEN" | C="Kenya" | D="Meru" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.988, G=0.97, H=0.996, I=28736.73
    L  =SUMIFS(I:I,C:C,C4549,B:B,B4549,E:E,"BCG")   <- as written in L4549  fmt #,##0
        values: L=1190385.7
[4550] A="KEN" | C="Kenya" | D="Meru" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.976, G=0.942, H=0.993, I=27285.98
    L  =SUMIFS(I:I,C:C,C4550,B:B,B4550,E:E,"BCG")   <- as written in L4550  fmt #,##0
        values: L=1169529
[4551] A="KEN" | C="Kenya" | D="Meru" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.967, G=0.912, H=0.992, I=26463.17
    L  =SUMIFS(I:I,C:C,C4551,B:B,B4551,E:E,"BCG")   <- as written in L4551  fmt #,##0
        values: L=1167990.49
[4552] A="KEN" | C="Kenya" | D="Meru" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.97, G=0.917, H=0.994, I=25615.89
    L  =SUMIFS(I:I,C:C,C4552,B:B,B4552,E:E,"BCG")   <- as written in L4552  fmt #,##0
        values: L=1166583.75
[4553] A="KEN" | C="Kenya" | D="Migori" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.99, G=0.981, H=0.996, I=35773.33
    L  =SUMIFS(I:I,C:C,C4553,B:B,B4553,E:E,"BCG")   <- as written in L4553  fmt #,##0
        values: L=1216236.67
[4554] A="KEN" | C="Kenya" | D="Migori" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.989, G=0.973, H=0.996, I=34699.57
    L  =SUMIFS(I:I,C:C,C4554,B:B,B4554,E:E,"BCG")   <- as written in L4554  fmt #,##0
        values: L=1190385.7
[4555] A="KEN" | C="Kenya" | D="Migori" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.978, G=0.94, H=0.995, I=33768.78
    L  =SUMIFS(I:I,C:C,C4555,B:B,B4555,E:E,"BCG")   <- as written in L4555  fmt #,##0
        values: L=1169529
[4556] A="KEN" | C="Kenya" | D="Migori" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.969, G=0.915, H=0.993, I=33586.75
    L  =SUMIFS(I:I,C:C,C4556,B:B,B4556,E:E,"BCG")   <- as written in L4556  fmt #,##0
        values: L=1167990.49
[4557] A="KEN" | C="Kenya" | D="Migori" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.971, G=0.908, H=0.995, I=33444.06
    L  =SUMIFS(I:I,C:C,C4557,B:B,B4557,E:E,"BCG")   <- as written in L4557  fmt #,##0
        values: L=1166583.75
[4558] A="KEN" | C="Kenya" | D="Mombasa" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.921, G=0.829, H=0.97, I=23295.76
    L  =SUMIFS(I:I,C:C,C4558,B:B,B4558,E:E,"BCG")   <- as written in L4558  fmt #,##0
        values: L=1216236.67
[4559] A="KEN" | C="Kenya" | D="Mombasa" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.918, G=0.801, H=0.977, I=22510.86
    L  =SUMIFS(I:I,C:C,C4559,B:B,B4559,E:E,"BCG")   <- as written in L4559  fmt #,##0
        values: L=1190385.7
[4560] A="KEN" | C="Kenya" | D="Mombasa" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.86, G=0.656, H=0.961, I=21885.64
    L  =SUMIFS(I:I,C:C,C4560,B:B,B4560,E:E,"BCG")   <- as written in L4560  fmt #,##0
        values: L=1169529
[4561] A="KEN" | C="Kenya" | D="Mombasa" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.82, G=0.563, H=0.956, I=21636
    L  =SUMIFS(I:I,C:C,C4561,B:B,B4561,E:E,"BCG")   <- as written in L4561  fmt #,##0
        values: L=1167990.49
[4562] A="KEN" | C="Kenya" | D="Mombasa" | E="BCG" | J="Kenya" | K="Dhaka" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.839, G=0.608, H=0.972, I=21339.73
    L  =SUMIFS(I:I,C:C,C4562,B:B,B4562,E:E,"BCG")   <- as written in L4562  fmt #,##0
        values: L=1166583.75
[4563] A="KEN" | C="Kenya" | D="Murang'a" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.887, G=0.79, H=0.944, I=15557.95
    L  =SUMIFS(I:I,C:C,C4563,B:B,B4563,E:E,"BCG")   <- as written in L4563  fmt #,##0
        values: L=1216236.67
[4564] A="KEN" | C="Kenya" | D="Murang'a" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.879, G=0.737, H=0.957, I=15079.15
    L  =SUMIFS(I:I,C:C,C4564,B:B,B4564,E:E,"BCG")   <- as written in L4564  fmt #,##0
        values: L=1190385.7
[4565] A="KEN" | C="Kenya" | D="Murang'a" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.796, G=0.566, H=0.936, I=14675.18
    L  =SUMIFS(I:I,C:C,C4565,B:B,B4565,E:E,"BCG")   <- as written in L4565  fmt #,##0
        values: L=1169529
[4566] A="KEN" | C="Kenya" | D="Murang'a" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.736, G=0.419, H=0.918, I=14512.23
    L  =SUMIFS(I:I,C:C,C4566,B:B,B4566,E:E,"BCG")   <- as written in L4566  fmt #,##0
        values: L=1167990.49
[4567] A="KEN" | C="Kenya" | D="Murang'a" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.751, G=0.455, H=0.934, I=14373.86
    L  =SUMIFS(I:I,C:C,C4567,B:B,B4567,E:E,"BCG")   <- as written in L4567  fmt #,##0
        values: L=1166583.75
[4568] A="KEN" | C="Kenya" | D="Nairobi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.996, G=0.993, H=0.998, I=96969.54
    L  =SUMIFS(I:I,C:C,C4568,B:B,B4568,E:E,"BCG")   <- as written in L4568  fmt #,##0
        values: L=1216236.67
[4569] A="KEN" | C="Kenya" | D="Nairobi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.996, G=0.991, H=0.999, I=94704.36
    L  =SUMIFS(I:I,C:C,C4569,B:B,B4569,E:E,"BCG")   <- as written in L4569  fmt #,##0
        values: L=1190385.7
[4570] A="KEN" | C="Kenya" | D="Nairobi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.993, G=0.979, H=0.998, I=92552.3
    L  =SUMIFS(I:I,C:C,C4570,B:B,B4570,E:E,"BCG")   <- as written in L4570  fmt #,##0
        values: L=1169529
[4571] A="KEN" | C="Kenya" | D="Nairobi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.99, G=0.967, H=0.998, I=91855.2
    L  =SUMIFS(I:I,C:C,C4571,B:B,B4571,E:E,"BCG")   <- as written in L4571  fmt #,##0
        values: L=1167990.49
[4572] A="KEN" | C="Kenya" | D="Nairobi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.99, G=0.968, H=0.998, I=91129.12
    L  =SUMIFS(I:I,C:C,C4572,B:B,B4572,E:E,"BCG")   <- as written in L4572  fmt #,##0
        values: L=1166583.75
[4573] A="KEN" | C="Kenya" | D="Nakuru" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.978, G=0.959, H=0.989, I=50112.1
    L  =SUMIFS(I:I,C:C,C4573,B:B,B4573,E:E,"BCG")   <- as written in L4573  fmt #,##0
        values: L=1216236.67
[4574] A="KEN" | C="Kenya" | D="Nakuru" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.977, G=0.948, H=0.992, I=49519.27
    L  =SUMIFS(I:I,C:C,C4574,B:B,B4574,E:E,"BCG")   <- as written in L4574  fmt #,##0
        values: L=1190385.7
[4575] A="KEN" | C="Kenya" | D="Nakuru" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.962, G=0.903, H=0.989, I=48942.72
    L  =SUMIFS(I:I,C:C,C4575,B:B,B4575,E:E,"BCG")   <- as written in L4575  fmt #,##0
        values: L=1169529
[4576] A="KEN" | C="Kenya" | D="Nakuru" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.949, G=0.866, H=0.987, I=49105.47
    L  =SUMIFS(I:I,C:C,C4576,B:B,B4576,E:E,"BCG")   <- as written in L4576  fmt #,##0
        values: L=1167990.49
[4577] A="KEN" | C="Kenya" | D="Nakuru" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.955, G=0.884, H=0.991, I=49284.26
    L  =SUMIFS(I:I,C:C,C4577,B:B,B4577,E:E,"BCG")   <- as written in L4577  fmt #,##0
        values: L=1166583.75
[4578] A="KEN" | C="Kenya" | D="Nandi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.997, G=0.994, H=0.999, I=20953.97
    L  =SUMIFS(I:I,C:C,C4578,B:B,B4578,E:E,"BCG")   <- as written in L4578  fmt #,##0
        values: L=1216236.67
[4579] A="KEN" | C="Kenya" | D="Nandi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.997, G=0.993, H=0.999, I=20185.45
    L  =SUMIFS(I:I,C:C,C4579,B:B,B4579,E:E,"BCG")   <- as written in L4579  fmt #,##0
        values: L=1190385.7
[4580] A="KEN" | C="Kenya" | D="Nandi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.995, G=0.987, H=0.999, I=19494.84
    L  =SUMIFS(I:I,C:C,C4580,B:B,B4580,E:E,"BCG")   <- as written in L4580  fmt #,##0
        values: L=1169529
[4581] A="KEN" | C="Kenya" | D="Nandi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.994, G=0.982, H=0.999, I=19257.02
    L  =SUMIFS(I:I,C:C,C4581,B:B,B4581,E:E,"BCG")   <- as written in L4581  fmt #,##0
        values: L=1167990.49
[4582] A="KEN" | C="Kenya" | D="Nandi" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.995, G=0.983, H=0.999, I=19048.71
    L  =SUMIFS(I:I,C:C,C4582,B:B,B4582,E:E,"BCG")   <- as written in L4582  fmt #,##0
        values: L=1166583.75
[4583] A="KEN" | C="Kenya" | D="Narok" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.982, G=0.971, H=0.99, I=39686.07
    L  =SUMIFS(I:I,C:C,C4583,B:B,B4583,E:E,"BCG")   <- as written in L4583  fmt #,##0
        values: L=1216236.67
[4584] A="KEN" | C="Kenya" | D="Narok" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.981, G=0.963, H=0.992, I=38871.81
    L  =SUMIFS(I:I,C:C,C4584,B:B,B4584,E:E,"BCG")   <- as written in L4584  fmt #,##0
        values: L=1190385.7
[4585] A="KEN" | C="Kenya" | D="Narok" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.967, G=0.925, H=0.987, I=38241.12
    L  =SUMIFS(I:I,C:C,C4585,B:B,B4585,E:E,"BCG")   <- as written in L4585  fmt #,##0
        values: L=1169529
[4586] A="KEN" | C="Kenya" | D="Narok" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.955, G=0.9, H=0.985, I=38318.63
    L  =SUMIFS(I:I,C:C,C4586,B:B,B4586,E:E,"BCG")   <- as written in L4586  fmt #,##0
        values: L=1167990.49
[4587] A="KEN" | C="Kenya" | D="Narok" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.96, G=0.901, H=0.988, I=38465.71
    L  =SUMIFS(I:I,C:C,C4587,B:B,B4587,E:E,"BCG")   <- as written in L4587  fmt #,##0
        values: L=1166583.75
[4588] A="KEN" | C="Kenya" | D="Nyamira" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.996, G=0.992, H=0.998, I=13231.75
    L  =SUMIFS(I:I,C:C,C4588,B:B,B4588,E:E,"BCG")   <- as written in L4588  fmt #,##0
        values: L=1216236.67
[4589] A="KEN" | C="Kenya" | D="Nyamira" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.995, G=0.987, H=0.999, I=12671.9
    L  =SUMIFS(I:I,C:C,C4589,B:B,B4589,E:E,"BCG")   <- as written in L4589  fmt #,##0
        values: L=1190385.7
[4590] A="KEN" | C="Kenya" | D="Nyamira" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.991, G=0.973, H=0.997, I=12263.25
    L  =SUMIFS(I:I,C:C,C4590,B:B,B4590,E:E,"BCG")   <- as written in L4590  fmt #,##0
        values: L=1169529
[4591] A="KEN" | C="Kenya" | D="Nyamira" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.986, G=0.961, H=0.997, I=12146.22
    L  =SUMIFS(I:I,C:C,C4591,B:B,B4591,E:E,"BCG")   <- as written in L4591  fmt #,##0
        values: L=1167990.49
[4592] A="KEN" | C="Kenya" | D="Nyamira" | E="BCG" | J="Kenya" | K="Khulna" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.987, G=0.959, H=0.997, I=12016.25
    L  =SUMIFS(I:I,C:C,C4592,B:B,B4592,E:E,"BCG")   <- as written in L4592  fmt #,##0
        values: L=1166583.75
[4593] A="KEN" | C="Kenya" | D="Nyandarua" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.992, G=0.985, H=0.996, I=10309.89
    L  =SUMIFS(I:I,C:C,C4593,B:B,B4593,E:E,"BCG")   <- as written in L4593  fmt #,##0
        values: L=1216236.67
[4594] A="KEN" | C="Kenya" | D="Nyandarua" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.991, G=0.978, H=0.997, I=9976.57
    L  =SUMIFS(I:I,C:C,C4594,B:B,B4594,E:E,"BCG")   <- as written in L4594  fmt #,##0
        values: L=1190385.7
[4595] A="KEN" | C="Kenya" | D="Nyandarua" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.983, G=0.95, H=0.995, I=9698.49
    L  =SUMIFS(I:I,C:C,C4595,B:B,B4595,E:E,"BCG")   <- as written in L4595  fmt #,##0
        values: L=1169529
[4596] A="KEN" | C="Kenya" | D="Nyandarua" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.974, G=0.926, H=0.994, I=9581.1
    L  =SUMIFS(I:I,C:C,C4596,B:B,B4596,E:E,"BCG")   <- as written in L4596  fmt #,##0
        values: L=1167990.49
[4597] A="KEN" | C="Kenya" | D="Nyandarua" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.977, G=0.929, H=0.995, I=9472.94
    L  =SUMIFS(I:I,C:C,C4597,B:B,B4597,E:E,"BCG")   <- as written in L4597  fmt #,##0
        values: L=1166583.75
[4598] A="KEN" | C="Kenya" | D="Nyeri" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.806, G=0.679, H=0.899, I=9479
    L  =SUMIFS(I:I,C:C,C4598,B:B,B4598,E:E,"BCG")   <- as written in L4598  fmt #,##0
        values: L=1216236.67
[4599] A="KEN" | C="Kenya" | D="Nyeri" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.793, G=0.616, H=0.917, I=9082.25
    L  =SUMIFS(I:I,C:C,C4599,B:B,B4599,E:E,"BCG")   <- as written in L4599  fmt #,##0
        values: L=1190385.7
[4600] A="KEN" | C="Kenya" | D="Nyeri" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.677, G=0.404, H=0.873, I=8744.98
    L  =SUMIFS(I:I,C:C,C4600,B:B,B4600,E:E,"BCG")   <- as written in L4600  fmt #,##0
        values: L=1169529
[4601] A="KEN" | C="Kenya" | D="Nyeri" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.602, G=0.289, H=0.843, I=8576.1
    L  =SUMIFS(I:I,C:C,C4601,B:B,B4601,E:E,"BCG")   <- as written in L4601  fmt #,##0
        values: L=1167990.49
[4602] A="KEN" | C="Kenya" | D="Nyeri" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.618, G=0.319, H=0.886, I=8419.89
    L  =SUMIFS(I:I,C:C,C4602,B:B,B4602,E:E,"BCG")   <- as written in L4602  fmt #,##0
        values: L=1166583.75
[4603] A="KEN" | C="Kenya" | D="Samburu" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.912, G=0.871, H=0.944, I=12284.37
    L  =SUMIFS(I:I,C:C,C4603,B:B,B4603,E:E,"BCG")   <- as written in L4603  fmt #,##0
        values: L=1216236.67
[4604] A="KEN" | C="Kenya" | D="Samburu" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.906, G=0.833, H=0.957, I=12363.97
    L  =SUMIFS(I:I,C:C,C4604,B:B,B4604,E:E,"BCG")   <- as written in L4604  fmt #,##0
        values: L=1190385.7
[4605] A="KEN" | C="Kenya" | D="Samburu" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.841, G=0.706, H=0.928, I=12470.96
    L  =SUMIFS(I:I,C:C,C4605,B:B,B4605,E:E,"BCG")   <- as written in L4605  fmt #,##0
        values: L=1169529
[4606] A="KEN" | C="Kenya" | D="Samburu" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.807, G=0.627, H=0.919, I=12742.87
    L  =SUMIFS(I:I,C:C,C4606,B:B,B4606,E:E,"BCG")   <- as written in L4606  fmt #,##0
        values: L=1167990.49
[4607] A="KEN" | C="Kenya" | D="Samburu" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.817, G=0.633, H=0.937, I=13022.35
    L  =SUMIFS(I:I,C:C,C4607,B:B,B4607,E:E,"BCG")   <- as written in L4607  fmt #,##0
        values: L=1166583.75
[4608] A="KEN" | C="Kenya" | D="Siaya" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.988, G=0.976, H=0.995, I=27298.87
    L  =SUMIFS(I:I,C:C,C4608,B:B,B4608,E:E,"BCG")   <- as written in L4608  fmt #,##0
        values: L=1216236.67
[4609] A="KEN" | C="Kenya" | D="Siaya" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.987, G=0.968, H=0.996, I=26490.26
    L  =SUMIFS(I:I,C:C,C4609,B:B,B4609,E:E,"BCG")   <- as written in L4609  fmt #,##0
        values: L=1190385.7
[4610] A="KEN" | C="Kenya" | D="Siaya" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.975, G=0.938, H=0.994, I=25803.87
    L  =SUMIFS(I:I,C:C,C4610,B:B,B4610,E:E,"BCG")   <- as written in L4610  fmt #,##0
        values: L=1169529
[4611] A="KEN" | C="Kenya" | D="Siaya" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.965, G=0.908, H=0.992, I=25653.8
    L  =SUMIFS(I:I,C:C,C4611,B:B,B4611,E:E,"BCG")   <- as written in L4611  fmt #,##0
        values: L=1167990.49
[4612] A="KEN" | C="Kenya" | D="Siaya" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.967, G=0.905, H=0.993, I=25542.36
    L  =SUMIFS(I:I,C:C,C4612,B:B,B4612,E:E,"BCG")   <- as written in L4612  fmt #,##0
        values: L=1166583.75
[4613] A="KEN" | C="Kenya" | D="Taita Taveta" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.971, G=0.933, H=0.991, I=6571.53
    L  =SUMIFS(I:I,C:C,C4613,B:B,B4613,E:E,"BCG")   <- as written in L4613  fmt #,##0
        values: L=1216236.67
[4614] A="KEN" | C="Kenya" | D="Taita Taveta" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.968, G=0.92, H=0.991, I=6449.85
    L  =SUMIFS(I:I,C:C,C4614,B:B,B4614,E:E,"BCG")   <- as written in L4614  fmt #,##0
        values: L=1190385.7
[4615] A="KEN" | C="Kenya" | D="Taita Taveta" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.939, G=0.846, H=0.984, I=6364.24
    L  =SUMIFS(I:I,C:C,C4615,B:B,B4615,E:E,"BCG")   <- as written in L4615  fmt #,##0
        values: L=1169529
[4616] A="KEN" | C="Kenya" | D="Taita Taveta" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.916, G=0.779, H=0.979, I=6368.16
    L  =SUMIFS(I:I,C:C,C4616,B:B,B4616,E:E,"BCG")   <- as written in L4616  fmt #,##0
        values: L=1167990.49
[4617] A="KEN" | C="Kenya" | D="Taita Taveta" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.923, G=0.782, H=0.981, I=6359.53
    L  =SUMIFS(I:I,C:C,C4617,B:B,B4617,E:E,"BCG")   <- as written in L4617  fmt #,##0
        values: L=1166583.75
[4618] A="KEN" | C="Kenya" | D="Tana River" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.852, G=0.809, H=0.888, I=12346.14
    L  =SUMIFS(I:I,C:C,C4618,B:B,B4618,E:E,"BCG")   <- as written in L4618  fmt #,##0
        values: L=1216236.67
[4619] A="KEN" | C="Kenya" | D="Tana River" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.837, G=0.748, H=0.9, I=12365.02
    L  =SUMIFS(I:I,C:C,C4619,B:B,B4619,E:E,"BCG")   <- as written in L4619  fmt #,##0
        values: L=1190385.7
[4620] A="KEN" | C="Kenya" | D="Tana River" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.723, G=0.588, H=0.835, I=12445.12
    L  =SUMIFS(I:I,C:C,C4620,B:B,B4620,E:E,"BCG")   <- as written in L4620  fmt #,##0
        values: L=1169529
[4621] A="KEN" | C="Kenya" | D="Tana River" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.662, G=0.484, H=0.814, I=12674.38
    L  =SUMIFS(I:I,C:C,C4621,B:B,B4621,E:E,"BCG")   <- as written in L4621  fmt #,##0
        values: L=1167990.49
[4622] A="KEN" | C="Kenya" | D="Tana River" | E="BCG" | J="Kenya" | K="Mymensingh" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.685, G=0.486, H=0.837, I=12889.43
    L  =SUMIFS(I:I,C:C,C4622,B:B,B4622,E:E,"BCG")   <- as written in L4622  fmt #,##0
        values: L=1166583.75
[4623] A="KEN" | C="Kenya" | D="Tharaka-Nithi" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.998, G=0.996, H=0.999, I=8713.84
    L  =SUMIFS(I:I,C:C,C4623,B:B,B4623,E:E,"BCG")   <- as written in L4623  fmt #,##0
        values: L=1216236.67
[4624] A="KEN" | C="Kenya" | D="Tharaka-Nithi" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.998, G=0.995, H=0.999, I=9054.41
    L  =SUMIFS(I:I,C:C,C4624,B:B,B4624,E:E,"BCG")   <- as written in L4624  fmt #,##0
        values: L=1190385.7
[4625] A="KEN" | C="Kenya" | D="Tharaka-Nithi" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.996, G=0.989, H=0.999, I=9419.17
    L  =SUMIFS(I:I,C:C,C4625,B:B,B4625,E:E,"BCG")   <- as written in L4625  fmt #,##0
        values: L=1169529
[4626] A="KEN" | C="Kenya" | D="Tharaka-Nithi" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.994, G=0.983, H=0.999, I=9952.78
    L  =SUMIFS(I:I,C:C,C4626,B:B,B4626,E:E,"BCG")   <- as written in L4626  fmt #,##0
        values: L=1167990.49
[4627] A="KEN" | C="Kenya" | D="Tharaka-Nithi" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.995, G=0.984, H=0.999, I=10468.19
    L  =SUMIFS(I:I,C:C,C4627,B:B,B4627,E:E,"BCG")   <- as written in L4627  fmt #,##0
        values: L=1166583.75
[4628] A="KEN" | C="Kenya" | D="Trans Nzoia" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.988, G=0.977, H=0.995, I=23238.62
    L  =SUMIFS(I:I,C:C,C4628,B:B,B4628,E:E,"BCG")   <- as written in L4628  fmt #,##0
        values: L=1216236.67
[4629] A="KEN" | C="Kenya" | D="Trans Nzoia" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.988, G=0.966, H=0.997, I=22532.23
    L  =SUMIFS(I:I,C:C,C4629,B:B,B4629,E:E,"BCG")   <- as written in L4629  fmt #,##0
        values: L=1190385.7
[4630] A="KEN" | C="Kenya" | D="Trans Nzoia" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.979, G=0.947, H=0.995, I=21965.87
    L  =SUMIFS(I:I,C:C,C4630,B:B,B4630,E:E,"BCG")   <- as written in L4630  fmt #,##0
        values: L=1169529
[4631] A="KEN" | C="Kenya" | D="Trans Nzoia" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.973, G=0.924, H=0.995, I=21849.44
    L  =SUMIFS(I:I,C:C,C4631,B:B,B4631,E:E,"BCG")   <- as written in L4631  fmt #,##0
        values: L=1167990.49
[4632] A="KEN" | C="Kenya" | D="Trans Nzoia" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.976, G=0.927, H=0.996, I=21733.76
    L  =SUMIFS(I:I,C:C,C4632,B:B,B4632,E:E,"BCG")   <- as written in L4632  fmt #,##0
        values: L=1166583.75
[4633] A="KEN" | C="Kenya" | D="Turkana" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.972, G=0.955, H=0.984, I=35630.9
    L  =SUMIFS(I:I,C:C,C4633,B:B,B4633,E:E,"BCG")   <- as written in L4633  fmt #,##0
        values: L=1216236.67
[4634] A="KEN" | C="Kenya" | D="Turkana" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.967, G=0.939, H=0.984, I=35041.32
    L  =SUMIFS(I:I,C:C,C4634,B:B,B4634,E:E,"BCG")   <- as written in L4634  fmt #,##0
        values: L=1190385.7
[4635] A="KEN" | C="Kenya" | D="Turkana" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.946, G=0.895, H=0.974, I=34541.72
    L  =SUMIFS(I:I,C:C,C4635,B:B,B4635,E:E,"BCG")   <- as written in L4635  fmt #,##0
        values: L=1169529
[4636] A="KEN" | C="Kenya" | D="Turkana" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.926, G=0.858, H=0.97, I=34443.07
    L  =SUMIFS(I:I,C:C,C4636,B:B,B4636,E:E,"BCG")   <- as written in L4636  fmt #,##0
        values: L=1167990.49
[4637] A="KEN" | C="Kenya" | D="Turkana" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.926, G=0.866, H=0.971, I=34377.68
    L  =SUMIFS(I:I,C:C,C4637,B:B,B4637,E:E,"BCG")   <- as written in L4637  fmt #,##0
        values: L=1166583.75
[4638] A="KEN" | C="Kenya" | D="Uasin Gishu" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.983, G=0.964, H=0.993, I=27151.17
    L  =SUMIFS(I:I,C:C,C4638,B:B,B4638,E:E,"BCG")   <- as written in L4638  fmt #,##0
        values: L=1216236.67
[4639] A="KEN" | C="Kenya" | D="Uasin Gishu" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.983, G=0.959, H=0.995, I=26488.81
    L  =SUMIFS(I:I,C:C,C4639,B:B,B4639,E:E,"BCG")   <- as written in L4639  fmt #,##0
        values: L=1190385.7
[4640] A="KEN" | C="Kenya" | D="Uasin Gishu" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.971, G=0.92, H=0.993, I=25889.37
    L  =SUMIFS(I:I,C:C,C4640,B:B,B4640,E:E,"BCG")   <- as written in L4640  fmt #,##0
        values: L=1169529
[4641] A="KEN" | C="Kenya" | D="Uasin Gishu" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.961, G=0.894, H=0.991, I=25780.04
    L  =SUMIFS(I:I,C:C,C4641,B:B,B4641,E:E,"BCG")   <- as written in L4641  fmt #,##0
        values: L=1167990.49
[4642] A="KEN" | C="Kenya" | D="Uasin Gishu" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.965, G=0.906, H=0.993, I=25660.01
    L  =SUMIFS(I:I,C:C,C4642,B:B,B4642,E:E,"BCG")   <- as written in L4642  fmt #,##0
        values: L=1166583.75
[4643] A="KEN" | C="Kenya" | D="Vihiga" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.91, G=0.814, H=0.962, I=14328.1
    L  =SUMIFS(I:I,C:C,C4643,B:B,B4643,E:E,"BCG")   <- as written in L4643  fmt #,##0
        values: L=1216236.67
[4644] A="KEN" | C="Kenya" | D="Vihiga" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.905, G=0.778, H=0.972, I=13943.31
    L  =SUMIFS(I:I,C:C,C4644,B:B,B4644,E:E,"BCG")   <- as written in L4644  fmt #,##0
        values: L=1190385.7
[4645] A="KEN" | C="Kenya" | D="Vihiga" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.837, G=0.581, H=0.958, I=13606.98
    L  =SUMIFS(I:I,C:C,C4645,B:B,B4645,E:E,"BCG")   <- as written in L4645  fmt #,##0
        values: L=1169529
[4646] A="KEN" | C="Kenya" | D="Vihiga" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.787, G=0.537, H=0.947, I=13466.75
    L  =SUMIFS(I:I,C:C,C4646,B:B,B4646,E:E,"BCG")   <- as written in L4646  fmt #,##0
        values: L=1167990.49
[4647] A="KEN" | C="Kenya" | D="Vihiga" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.804, G=0.525, H=0.951, I=13356.58
    L  =SUMIFS(I:I,C:C,C4647,B:B,B4647,E:E,"BCG")   <- as written in L4647  fmt #,##0
        values: L=1166583.75
[4648] A="KEN" | C="Kenya" | D="Wajir" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.957, G=0.938, H=0.971, I=38578.61
    L  =SUMIFS(I:I,C:C,C4648,B:B,B4648,E:E,"BCG")   <- as written in L4648  fmt #,##0
        values: L=1216236.67
[4649] A="KEN" | C="Kenya" | D="Wajir" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.954, G=0.922, H=0.975, I=39189.76
    L  =SUMIFS(I:I,C:C,C4649,B:B,B4649,E:E,"BCG")   <- as written in L4649  fmt #,##0
        values: L=1190385.7
[4650] A="KEN" | C="Kenya" | D="Wajir" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.908, G=0.838, H=0.953, I=39834.6
    L  =SUMIFS(I:I,C:C,C4650,B:B,B4650,E:E,"BCG")   <- as written in L4650  fmt #,##0
        values: L=1169529
[4651] A="KEN" | C="Kenya" | D="Wajir" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.862, G=0.761, H=0.932, I=40582.91
    L  =SUMIFS(I:I,C:C,C4651,B:B,B4651,E:E,"BCG")   <- as written in L4651  fmt #,##0
        values: L=1167990.49
[4652] A="KEN" | C="Kenya" | D="Wajir" | E="BCG" | J="Kenya" | K="Rajshahi" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.87, G=0.764, H=0.943, I=41343.04
    L  =SUMIFS(I:I,C:C,C4652,B:B,B4652,E:E,"BCG")   <- as written in L4652  fmt #,##0
        values: L=1166583.75
[4653] A="KEN" | C="Kenya" | D="West Pokot" | E="BCG" | J="Kenya" | K="Rangpur" | M="Accelerated transition phase"
    B,F:I  entered values: B=2021, F=0.961, G=0.934, H=0.978, I=23927.53
    L  =SUMIFS(I:I,C:C,C4653,B:B,B4653,E:E,"BCG")   <- as written in L4653  fmt #,##0
        values: L=1216236.67
[4654] A="KEN" | C="Kenya" | D="West Pokot" | E="BCG" | J="Kenya" | K="Rangpur" | M="Accelerated transition phase"
    B,F:I  entered values: B=2022, F=0.957, G=0.913, H=0.983, I=23601.24
    L  =SUMIFS(I:I,C:C,C4654,B:B,B4654,E:E,"BCG")   <- as written in L4654  fmt #,##0
        values: L=1190385.7
[4655] A="KEN" | C="Kenya" | D="West Pokot" | E="BCG" | J="Kenya" | K="Rangpur" | M="Accelerated transition phase"
    B,F:I  entered values: B=2023, F=0.92, G=0.832, H=0.972, I=23337.38
    L  =SUMIFS(I:I,C:C,C4655,B:B,B4655,E:E,"BCG")   <- as written in L4655  fmt #,##0
        values: L=1169529
[4656] A="KEN" | C="Kenya" | D="West Pokot" | E="BCG" | J="Kenya" | K="Rangpur" | M="Accelerated transition phase"
    B,F:I  entered values: B=2024, F=0.901, G=0.784, H=0.972, I=23409.01
    L  =SUMIFS(I:I,C:C,C4656,B:B,B4656,E:E,"BCG")   <- as written in L4656  fmt #,##0
        values: L=1167990.49
[4657] A="KEN" | C="Kenya" | D="West Pokot" | E="BCG" | J="Kenya" | K="Rangpur" | M="Accelerated transition phase"
    B,F:I  entered values: B=2025, F=0.909, G=0.797, H=0.977, I=23520.41
    L  =SUMIFS(I:I,C:C,C4657,B:B,B4657,E:E,"BCG")   <- as written in L4657  fmt #,##0
        values: L=1166583.75
[4878] A="LBR" | C="Liberia" | D="Bomi" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2021, F=0.843, G=0.621, H=0.956, I=7772.62
    L  =SUMIFS(I:I,C:C,C4878,B:B,B4878,E:E,"BCG")   <- as written in L4878  fmt #,##0
        values: L=166463.85
[4879] A="LBR" | C="Liberia" | D="Bomi" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2022, F=0.739, G=0.433, H=0.92, I=7821.43
    L  =SUMIFS(I:I,C:C,C4879,B:B,B4879,E:E,"BCG")   <- as written in L4879  fmt #,##0
        values: L=167222.04
[4880] A="LBR" | C="Liberia" | D="Bomi" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2023, F=0.887, G=0.673, H=0.973, I=7839.12
    L  =SUMIFS(I:I,C:C,C4880,B:B,B4880,E:E,"BCG")   <- as written in L4880  fmt #,##0
        values: L=167387.66
[4881] A="LBR" | C="Liberia" | D="Bomi" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2024, F=0.896, G=0.71, H=0.983, I=7934.63
    L  =SUMIFS(I:I,C:C,C4881,B:B,B4881,E:E,"BCG")   <- as written in L4881  fmt #,##0
        values: L=169285.04
[4882] A="LBR" | C="Liberia" | D="Bomi" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2025, F=0.897, G=0.701, H=0.982, I=8035.56
    L  =SUMIFS(I:I,C:C,C4882,B:B,B4882,E:E,"BCG")   <- as written in L4882  fmt #,##0
        values: L=171438.47
[4883] A="LBR" | C="Liberia" | D="Bong" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2021, F=0.804, G=0.582, H=0.939, I=14364.16
    L  =SUMIFS(I:I,C:C,C4883,B:B,B4883,E:E,"BCG")   <- as written in L4883  fmt #,##0
        values: L=166463.85
[4884] A="LBR" | C="Liberia" | D="Bong" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2022, F=0.68, G=0.406, H=0.882, I=14372.15
    L  =SUMIFS(I:I,C:C,C4884,B:B,B4884,E:E,"BCG")   <- as written in L4884  fmt #,##0
        values: L=167222.04
[4885] A="LBR" | C="Liberia" | D="Bong" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2023, F=0.857, G=0.64, H=0.96, I=14326.91
    L  =SUMIFS(I:I,C:C,C4885,B:B,B4885,E:E,"BCG")   <- as written in L4885  fmt #,##0
        values: L=167387.66
[4886] A="LBR" | C="Liberia" | D="Bong" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2024, F=0.869, G=0.673, H=0.966, I=14430.96
    L  =SUMIFS(I:I,C:C,C4886,B:B,B4886,E:E,"BCG")   <- as written in L4886  fmt #,##0
        values: L=169285.04
[4887] A="LBR" | C="Liberia" | D="Bong" | E="BCG" | J="Liberia" | K="Belize"
    B,F:I  entered values: B=2025, F=0.871, G=0.676, H=0.969, I=14614.53
    L  =SUMIFS(I:I,C:C,C4887,B:B,B4887,E:E,"BCG")   <- as written in L4887  fmt #,##0
        values: L=171438.47
[4888] A="LBR" | C="Liberia" | D="Gbapolu" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.802, G=0.587, H=0.933, I=3001.38
    L  =SUMIFS(I:I,C:C,C4888,B:B,B4888,E:E,"BCG")   <- as written in L4888  fmt #,##0
        values: L=166463.85
[4889] A="LBR" | C="Liberia" | D="Gbapolu" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.681, G=0.436, H=0.888, I=2970.16
    L  =SUMIFS(I:I,C:C,C4889,B:B,B4889,E:E,"BCG")   <- as written in L4889  fmt #,##0
        values: L=167222.04
[4890] A="LBR" | C="Liberia" | D="Gbapolu" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.849, G=0.661, H=0.965, I=2926.27
    L  =SUMIFS(I:I,C:C,C4890,B:B,B4890,E:E,"BCG")   <- as written in L4890  fmt #,##0
        values: L=167387.66
[4891] A="LBR" | C="Liberia" | D="Gbapolu" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.845, G=0.635, H=0.964, I=2913.87
    L  =SUMIFS(I:I,C:C,C4891,B:B,B4891,E:E,"BCG")   <- as written in L4891  fmt #,##0
        values: L=169285.04
[4892] A="LBR" | C="Liberia" | D="Gbapolu" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.844, G=0.623, H=0.963, I=2950.94
    L  =SUMIFS(I:I,C:C,C4892,B:B,B4892,E:E,"BCG")   <- as written in L4892  fmt #,##0
        values: L=171438.47
[4893] A="LBR" | C="Liberia" | D="Grand Cape Mount" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.844, G=0.655, H=0.95, I=5332.32
    L  =SUMIFS(I:I,C:C,C4893,B:B,B4893,E:E,"BCG")   <- as written in L4893  fmt #,##0
        values: L=166463.85
[4894] A="LBR" | C="Liberia" | D="Grand Cape Mount" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.74, G=0.452, H=0.918, I=5335.19
    L  =SUMIFS(I:I,C:C,C4894,B:B,B4894,E:E,"BCG")   <- as written in L4894  fmt #,##0
        values: L=167222.04
[4895] A="LBR" | C="Liberia" | D="Grand Cape Mount" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.888, G=0.712, H=0.978, I=5318.19
    L  =SUMIFS(I:I,C:C,C4895,B:B,B4895,E:E,"BCG")   <- as written in L4895  fmt #,##0
        values: L=167387.66
[4896] A="LBR" | C="Liberia" | D="Grand Cape Mount" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.889, G=0.711, H=0.981, I=5356.21
    L  =SUMIFS(I:I,C:C,C4896,B:B,B4896,E:E,"BCG")   <- as written in L4896  fmt #,##0
        values: L=169285.04
[4897] A="LBR" | C="Liberia" | D="Grand Cape Mount" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.888, G=0.698, H=0.98, I=5424.35
    L  =SUMIFS(I:I,C:C,C4897,B:B,B4897,E:E,"BCG")   <- as written in L4897  fmt #,##0
        values: L=171438.47
[4898] A="LBR" | C="Liberia" | D="GrandBassa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.731, G=0.46, H=0.897, I=9222.02
    L  =SUMIFS(I:I,C:C,C4898,B:B,B4898,E:E,"BCG")   <- as written in L4898  fmt #,##0
        values: L=166463.85
[4899] A="LBR" | C="Liberia" | D="GrandBassa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.605, G=0.315, H=0.821, I=9199.94
    L  =SUMIFS(I:I,C:C,C4899,B:B,B4899,E:E,"BCG")   <- as written in L4899  fmt #,##0
        values: L=167222.04
[4900] A="LBR" | C="Liberia" | D="GrandBassa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.813, G=0.573, H=0.943, I=9142.35
    L  =SUMIFS(I:I,C:C,C4900,B:B,B4900,E:E,"BCG")   <- as written in L4900  fmt #,##0
        values: L=167387.66
[4901] A="LBR" | C="Liberia" | D="GrandBassa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.829, G=0.566, H=0.958, I=9180.58
    L  =SUMIFS(I:I,C:C,C4901,B:B,B4901,E:E,"BCG")   <- as written in L4901  fmt #,##0
        values: L=169285.04
[4902] A="LBR" | C="Liberia" | D="GrandBassa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.836, G=0.587, H=0.966, I=9297.36
    L  =SUMIFS(I:I,C:C,C4902,B:B,B4902,E:E,"BCG")   <- as written in L4902  fmt #,##0
        values: L=171438.47
[4903] A="LBR" | C="Liberia" | D="GrandGedeh" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.826, G=0.627, H=0.941, I=6920.63
    L  =SUMIFS(I:I,C:C,C4903,B:B,B4903,E:E,"BCG")   <- as written in L4903  fmt #,##0
        values: L=166463.85
[4904] A="LBR" | C="Liberia" | D="GrandGedeh" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.716, G=0.457, H=0.897, I=6999.3
    L  =SUMIFS(I:I,C:C,C4904,B:B,B4904,E:E,"BCG")   <- as written in L4904  fmt #,##0
        values: L=167222.04
[4905] A="LBR" | C="Liberia" | D="GrandGedeh" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.869, G=0.69, H=0.965, I=7054.8
    L  =SUMIFS(I:I,C:C,C4905,B:B,B4905,E:E,"BCG")   <- as written in L4905  fmt #,##0
        values: L=167387.66
[4906] A="LBR" | C="Liberia" | D="GrandGedeh" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.868, G=0.692, H=0.968, I=7182.89
    L  =SUMIFS(I:I,C:C,C4906,B:B,B4906,E:E,"BCG")   <- as written in L4906  fmt #,##0
        values: L=169285.04
[4907] A="LBR" | C="Liberia" | D="GrandGedeh" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.869, G=0.665, H=0.973, I=7274.26
    L  =SUMIFS(I:I,C:C,C4907,B:B,B4907,E:E,"BCG")   <- as written in L4907  fmt #,##0
        values: L=171438.47
[4908] A="LBR" | C="Liberia" | D="GrandKru" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.817, G=0.628, H=0.94, I=3348.14
    L  =SUMIFS(I:I,C:C,C4908,B:B,B4908,E:E,"BCG")   <- as written in L4908  fmt #,##0
        values: L=166463.85
[4909] A="LBR" | C="Liberia" | D="GrandKru" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.715, G=0.445, H=0.906, I=3399.1
    L  =SUMIFS(I:I,C:C,C4909,B:B,B4909,E:E,"BCG")   <- as written in L4909  fmt #,##0
        values: L=167222.04
[4910] A="LBR" | C="Liberia" | D="GrandKru" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.868, G=0.659, H=0.967, I=3439.35
    L  =SUMIFS(I:I,C:C,C4910,B:B,B4910,E:E,"BCG")   <- as written in L4910  fmt #,##0
        values: L=167387.66
[4911] A="LBR" | C="Liberia" | D="GrandKru" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.868, G=0.654, H=0.971, I=3515.38
    L  =SUMIFS(I:I,C:C,C4911,B:B,B4911,E:E,"BCG")   <- as written in L4911  fmt #,##0
        values: L=169285.04
[4912] A="LBR" | C="Liberia" | D="GrandKru" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.871, G=0.673, H=0.973, I=3560.1
    L  =SUMIFS(I:I,C:C,C4912,B:B,B4912,E:E,"BCG")   <- as written in L4912  fmt #,##0
        values: L=171438.47
[4913] A="LBR" | C:D="Liberia" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:H  entered values: B=2021, F=0.828, G=0.757, H=0.885
    L  =SUMIFS(I:I,C:C,C4913,B:B,B4913,E:E,"BCG")   <- as written in L4913  fmt #,##0
        values: L=166463.85
    I  EMPTY (no value, no formula)
[4914] A="LBR" | C:D="Liberia" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:H  entered values: B=2022, F=0.716, G=0.62, H=0.805
    L  =SUMIFS(I:I,C:C,C4914,B:B,B4914,E:E,"BCG")   <- as written in L4914  fmt #,##0
        values: L=167222.04
    I  EMPTY (no value, no formula)
[4915] A="LBR" | C:D="Liberia" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:H  entered values: B=2023, F=0.875, G=0.79, H=0.929
    L  =SUMIFS(I:I,C:C,C4915,B:B,B4915,E:E,"BCG")   <- as written in L4915  fmt #,##0
        values: L=167387.66
    I  EMPTY (no value, no formula)
[4916] A="LBR" | C:D="Liberia" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:H  entered values: B=2024, F=0.885, G=0.822, H=0.935
    L  =SUMIFS(I:I,C:C,C4916,B:B,B4916,E:E,"BCG")   <- as written in L4916  fmt #,##0
        values: L=169285.04
    I  EMPTY (no value, no formula)
[4917] A="LBR" | C:D="Liberia" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:H  entered values: B=2025, F=0.888, G=0.815, H=0.942
    L  =SUMIFS(I:I,C:C,C4917,B:B,B4917,E:E,"BCG")   <- as written in L4917  fmt #,##0
        values: L=171438.47
    I  EMPTY (no value, no formula)
[4918] A="LBR" | C="Liberia" | D="Lofa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2021, F=0.828, G=0.656, H=0.939, I=11621.83
    L  =SUMIFS(I:I,C:C,C4918,B:B,B4918,E:E,"BCG")   <- as written in L4918  fmt #,##0
        values: L=166463.85
[4919] A="LBR" | C="Liberia" | D="Lofa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2022, F=0.707, G=0.453, H=0.891, I=11595.86
    L  =SUMIFS(I:I,C:C,C4919,B:B,B4919,E:E,"BCG")   <- as written in L4919  fmt #,##0
        values: L=167222.04
[4920] A="LBR" | C="Liberia" | D="Lofa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2023, F=0.866, G=0.66, H=0.963, I=11523.62
    L  =SUMIFS(I:I,C:C,C4920,B:B,B4920,E:E,"BCG")   <- as written in L4920  fmt #,##0
        values: L=167387.66
[4921] A="LBR" | C="Liberia" | D="Lofa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2024, F=0.87, G=0.672, H=0.971, I=11569.86
    L  =SUMIFS(I:I,C:C,C4921,B:B,B4921,E:E,"BCG")   <- as written in L4921  fmt #,##0
        values: L=169285.04
[4922] A="LBR" | C="Liberia" | D="Lofa" | E="BCG" | J="Liberia" | K="Cayo"
    B,F:I  entered values: B=2025, F=0.87, G=0.667, H=0.972, I=11717.03
    L  =SUMIFS(I:I,C:C,C4922,B:B,B4922,E:E,"BCG")   <- as written in L4922  fmt #,##0
        values: L=171438.47
[4923] A="LBR" | C="Liberia" | D="Margibi" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.8, G=0.554, H=0.928, I=14919.38
    L  =SUMIFS(I:I,C:C,C4923,B:B,B4923,E:E,"BCG")   <- as written in L4923  fmt #,##0
        values: L=166463.85
[4924] A="LBR" | C="Liberia" | D="Margibi" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.678, G=0.379, H=0.875, I=15026.97
    L  =SUMIFS(I:I,C:C,C4924,B:B,B4924,E:E,"BCG")   <- as written in L4924  fmt #,##0
        values: L=167222.04
[4925] A="LBR" | C="Liberia" | D="Margibi" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.858, G=0.618, H=0.96, I=15084.69
    L  =SUMIFS(I:I,C:C,C4925,B:B,B4925,E:E,"BCG")   <- as written in L4925  fmt #,##0
        values: L=167387.66
[4926] A="LBR" | C="Liberia" | D="Margibi" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.876, G=0.679, H=0.972, I=15298.6
    L  =SUMIFS(I:I,C:C,C4926,B:B,B4926,E:E,"BCG")   <- as written in L4926  fmt #,##0
        values: L=169285.04
[4927] A="LBR" | C="Liberia" | D="Margibi" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.881, G=0.67, H=0.975, I=15493.21
    L  =SUMIFS(I:I,C:C,C4927,B:B,B4927,E:E,"BCG")   <- as written in L4927  fmt #,##0
        values: L=171438.47
[4928] A="LBR" | C="Liberia" | D="Maryland" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.86, G=0.695, H=0.956, I=5438.9
    L  =SUMIFS(I:I,C:C,C4928,B:B,B4928,E:E,"BCG")   <- as written in L4928  fmt #,##0
        values: L=166463.85
[4929] A="LBR" | C="Liberia" | D="Maryland" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.764, G=0.525, H=0.923, I=5413.13
    L  =SUMIFS(I:I,C:C,C4929,B:B,B4929,E:E,"BCG")   <- as written in L4929  fmt #,##0
        values: L=167222.04
[4930] A="LBR" | C="Liberia" | D="Maryland" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.899, G=0.731, H=0.978, I=5365.7
    L  =SUMIFS(I:I,C:C,C4930,B:B,B4930,E:E,"BCG")   <- as written in L4930  fmt #,##0
        values: L=167387.66
[4931] A="LBR" | C="Liberia" | D="Maryland" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.907, G=0.758, H=0.98, I=5374.49
    L  =SUMIFS(I:I,C:C,C4931,B:B,B4931,E:E,"BCG")   <- as written in L4931  fmt #,##0
        values: L=169285.04
[4932] A="LBR" | C="Liberia" | D="Maryland" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.908, G=0.748, H=0.983, I=5442.86
    L  =SUMIFS(I:I,C:C,C4932,B:B,B4932,E:E,"BCG")   <- as written in L4932  fmt #,##0
        values: L=171438.47
[4933] A="LBR" | C="Liberia" | D="Montserrado" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.871, G=0.678, H=0.964, I=52666.19
    L  =SUMIFS(I:I,C:C,C4933,B:B,B4933,E:E,"BCG")   <- as written in L4933  fmt #,##0
        values: L=166463.85
[4934] A="LBR" | C="Liberia" | D="Montserrado" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.77, G=0.483, H=0.93, I=53198.68
    L  =SUMIFS(I:I,C:C,C4934,B:B,B4934,E:E,"BCG")   <- as written in L4934  fmt #,##0
        values: L=167222.04
[4935] A="LBR" | C="Liberia" | D="Montserrado" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.908, G=0.713, H=0.98, I=53562.42
    L  =SUMIFS(I:I,C:C,C4935,B:B,B4935,E:E,"BCG")   <- as written in L4935  fmt #,##0
        values: L=167387.66
[4936] A="LBR" | C="Liberia" | D="Montserrado" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.92, G=0.744, H=0.986, I=54478.06
    L  =SUMIFS(I:I,C:C,C4936,B:B,B4936,E:E,"BCG")   <- as written in L4936  fmt #,##0
        values: L=169285.04
[4937] A="LBR" | C="Liberia" | D="Montserrado" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.923, G=0.764, H=0.987, I=55171.06
    L  =SUMIFS(I:I,C:C,C4937,B:B,B4937,E:E,"BCG")   <- as written in L4937  fmt #,##0
        values: L=171438.47
[4938] A="LBR" | C="Liberia" | D="Nimba" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.825, G=0.647, H=0.93, I=19989.07
    L  =SUMIFS(I:I,C:C,C4938,B:B,B4938,E:E,"BCG")   <- as written in L4938  fmt #,##0
        values: L=166463.85
[4939] A="LBR" | C="Liberia" | D="Nimba" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.705, G=0.446, H=0.884, I=19959.3
    L  =SUMIFS(I:I,C:C,C4939,B:B,B4939,E:E,"BCG")   <- as written in L4939  fmt #,##0
        values: L=167222.04
[4940] A="LBR" | C="Liberia" | D="Nimba" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.869, G=0.666, H=0.962, I=19852.11
    L  =SUMIFS(I:I,C:C,C4940,B:B,B4940,E:E,"BCG")   <- as written in L4940  fmt #,##0
        values: L=167387.66
[4941] A="LBR" | C="Liberia" | D="Nimba" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.878, G=0.69, H=0.967, I=19951.61
    L  =SUMIFS(I:I,C:C,C4941,B:B,B4941,E:E,"BCG")   <- as written in L4941  fmt #,##0
        values: L=169285.04
[4942] A="LBR" | C="Liberia" | D="Nimba" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.88, G=0.679, H=0.97, I=20205.41
    L  =SUMIFS(I:I,C:C,C4942,B:B,B4942,E:E,"BCG")   <- as written in L4942  fmt #,##0
        values: L=171438.47
[4943] A="LBR" | C="Liberia" | D="River Cess" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.804, G=0.588, H=0.937, I=2826.2
    L  =SUMIFS(I:I,C:C,C4943,B:B,B4943,E:E,"BCG")   <- as written in L4943  fmt #,##0
        values: L=166463.85
[4944] A="LBR" | C="Liberia" | D="River Cess" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.686, G=0.382, H=0.89, I=2812.14
    L  =SUMIFS(I:I,C:C,C4944,B:B,B4944,E:E,"BCG")   <- as written in L4944  fmt #,##0
        values: L=167222.04
[4945] A="LBR" | C="Liberia" | D="River Cess" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.856, G=0.636, H=0.964, I=2786.94
    L  =SUMIFS(I:I,C:C,C4945,B:B,B4945,E:E,"BCG")   <- as written in L4945  fmt #,##0
        values: L=167387.66
[4946] A="LBR" | C="Liberia" | D="River Cess" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.863, G=0.626, H=0.968, I=2791.08
    L  =SUMIFS(I:I,C:C,C4946,B:B,B4946,E:E,"BCG")   <- as written in L4946  fmt #,##0
        values: L=169285.04
[4947] A="LBR" | C="Liberia" | D="River Cess" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.866, G=0.651, H=0.973, I=2826.59
    L  =SUMIFS(I:I,C:C,C4947,B:B,B4947,E:E,"BCG")   <- as written in L4947  fmt #,##0
        values: L=171438.47
[4948] A="LBR" | C="Liberia" | D="River Gee" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.844, G=0.682, H=0.953, I=4378.67
    L  =SUMIFS(I:I,C:C,C4948,B:B,B4948,E:E,"BCG")   <- as written in L4948  fmt #,##0
        values: L=166463.85
[4949] A="LBR" | C="Liberia" | D="River Gee" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.75, G=0.516, H=0.919, I=4442.51
    L  =SUMIFS(I:I,C:C,C4949,B:B,B4949,E:E,"BCG")   <- as written in L4949  fmt #,##0
        values: L=167222.04
[4950] A="LBR" | C="Liberia" | D="River Gee" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.885, G=0.734, H=0.973, I=4491.95
    L  =SUMIFS(I:I,C:C,C4950,B:B,B4950,E:E,"BCG")   <- as written in L4950  fmt #,##0
        values: L=167387.66
[4951] A="LBR" | C="Liberia" | D="River Gee" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.883, G=0.696, H=0.973, I=4588.03
    L  =SUMIFS(I:I,C:C,C4951,B:B,B4951,E:E,"BCG")   <- as written in L4951  fmt #,##0
        values: L=169285.04
[4952] A="LBR" | C="Liberia" | D="River Gee" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.886, G=0.705, H=0.976, I=4646.4
    L  =SUMIFS(I:I,C:C,C4952,B:B,B4952,E:E,"BCG")   <- as written in L4952  fmt #,##0
        values: L=171438.47
[4953] A="LBR" | C="Liberia" | D="Sinoe" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2021, F=0.794, G=0.58, H=0.93, I=4662.34
    L  =SUMIFS(I:I,C:C,C4953,B:B,B4953,E:E,"BCG")   <- as written in L4953  fmt #,##0
        values: L=166463.85
[4954] A="LBR" | C="Liberia" | D="Sinoe" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2022, F=0.685, G=0.393, H=0.894, I=4676.18
    L  =SUMIFS(I:I,C:C,C4954,B:B,B4954,E:E,"BCG")   <- as written in L4954  fmt #,##0
        values: L=167222.04
[4955] A="LBR" | C="Liberia" | D="Sinoe" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2023, F=0.847, G=0.651, H=0.966, I=4673.24
    L  =SUMIFS(I:I,C:C,C4955,B:B,B4955,E:E,"BCG")   <- as written in L4955  fmt #,##0
        values: L=167387.66
[4956] A="LBR" | C="Liberia" | D="Sinoe" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2024, F=0.849, G=0.656, H=0.967, I=4718.79
    L  =SUMIFS(I:I,C:C,C4956,B:B,B4956,E:E,"BCG")   <- as written in L4956  fmt #,##0
        values: L=169285.04
[4957] A="LBR" | C="Liberia" | D="Sinoe" | E="BCG" | J="Liberia" | K="Corozal"
    B,F:I  entered values: B=2025, F=0.854, G=0.654, H=0.966, I=4778.81
    L  =SUMIFS(I:I,C:C,C4957,B:B,B4957,E:E,"BCG")   <- as written in L4957  fmt #,##0
        values: L=171438.47
[5093] A="MWI" | C="Malawi" | D="Central Region" | E="BCG" | J="Malawi" | K="Alibori" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.974, G=0.958, H=0.985, I=256490.8
    L  =SUMIFS(I:I,C:C,C5093,B:B,B5093,E:E,"BCG")   <- as written in L5093  fmt #,##0
        values: L=599536.12
[5094] A="MWI" | C="Malawi" | D="Central Region" | E="BCG" | J="Malawi" | K="Alibori" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.957, G=0.94, H=0.969, I=256799
    L  =SUMIFS(I:I,C:C,C5094,B:B,B5094,E:E,"BCG")   <- as written in L5094  fmt #,##0
        values: L=600364.9
[5095] A="MWI" | C="Malawi" | D="Central Region" | E="BCG" | J="Malawi" | K="Alibori" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.98, G=0.972, H=0.987, I=257700.1
    L  =SUMIFS(I:I,C:C,C5095,B:B,B5095,E:E,"BCG")   <- as written in L5095  fmt #,##0
        values: L=602576.31
[5096] A="MWI" | C="Malawi" | D="Central Region" | E="BCG" | J="Malawi" | K="Alibori" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.985, G=0.972, H=0.993, I=261610.4
    L  =SUMIFS(I:I,C:C,C5096,B:B,B5096,E:E,"BCG")   <- as written in L5096  fmt #,##0
        values: L=611820.66
[5097] A="MWI" | C="Malawi" | D="Central Region" | E="BCG" | J="Malawi" | K="Alibori" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.981, G=0.958, H=0.992, I=265488.3
    L  =SUMIFS(I:I,C:C,C5097,B:B,B5097,E:E,"BCG")   <- as written in L5097  fmt #,##0
        values: L=620889.82
[5098] A="MWI" | C:D="Malawi" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.966, G=0.955, H=0.979
    L  =SUMIFS(I:I,C:C,C5098,B:B,B5098,E:E,"BCG")   <- as written in L5098  fmt #,##0
        values: L=599536.12
    I  EMPTY (no value, no formula)
[5099] A="MWI" | C:D="Malawi" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.949, G=0.929, H=0.969
    L  =SUMIFS(I:I,C:C,C5099,B:B,B5099,E:E,"BCG")   <- as written in L5099  fmt #,##0
        values: L=600364.9
    I  EMPTY (no value, no formula)
[5100] A="MWI" | C:D="Malawi" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.976, G=0.962, H=0.987
    L  =SUMIFS(I:I,C:C,C5100,B:B,B5100,E:E,"BCG")   <- as written in L5100  fmt #,##0
        values: L=602576.31
    I  EMPTY (no value, no formula)
[5101] A="MWI" | C:D="Malawi" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.983, G=0.97, H=0.991
    L  =SUMIFS(I:I,C:C,C5101,B:B,B5101,E:E,"BCG")   <- as written in L5101  fmt #,##0
        values: L=611820.66
    I  EMPTY (no value, no formula)
[5102] A="MWI" | C:D="Malawi" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.978, G=0.96, H=0.99
    L  =SUMIFS(I:I,C:C,C5102,B:B,B5102,E:E,"BCG")   <- as written in L5102  fmt #,##0
        values: L=620889.82
    I  EMPTY (no value, no formula)
[5103] A="MWI" | C="Malawi" | D="Northern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.971, G=0.951, H=0.983, I=75865.72
    L  =SUMIFS(I:I,C:C,C5103,B:B,B5103,E:E,"BCG")   <- as written in L5103  fmt #,##0
        values: L=599536.12
[5104] A="MWI" | C="Malawi" | D="Northern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.934, G=0.909, H=0.953, I=75942.5
    L  =SUMIFS(I:I,C:C,C5104,B:B,B5104,E:E,"BCG")   <- as written in L5104  fmt #,##0
        values: L=600364.9
[5105] A="MWI" | C="Malawi" | D="Northern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.972, G=0.96, H=0.981, I=76193.81
    L  =SUMIFS(I:I,C:C,C5105,B:B,B5105,E:E,"BCG")   <- as written in L5105  fmt #,##0
        values: L=602576.31
[5106] A="MWI" | C="Malawi" | D="Northern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.98, G=0.966, H=0.99, I=77335.06
    L  =SUMIFS(I:I,C:C,C5106,B:B,B5106,E:E,"BCG")   <- as written in L5106  fmt #,##0
        values: L=611820.66
[5107] A="MWI" | C="Malawi" | D="Northern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.976, G=0.949, H=0.99, I=78481.42
    L  =SUMIFS(I:I,C:C,C5107,B:B,B5107,E:E,"BCG")   <- as written in L5107  fmt #,##0
        values: L=620889.82
[5108] A="MWI" | C="Malawi" | D="Southern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.958, G=0.934, H=0.974, I=267179.6
    L  =SUMIFS(I:I,C:C,C5108,B:B,B5108,E:E,"BCG")   <- as written in L5108  fmt #,##0
        values: L=599536.12
[5109] A="MWI" | C="Malawi" | D="Southern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.946, G=0.931, H=0.958, I=267623.4
    L  =SUMIFS(I:I,C:C,C5109,B:B,B5109,E:E,"BCG")   <- as written in L5109  fmt #,##0
        values: L=600364.9
[5110] A="MWI" | C="Malawi" | D="Southern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.973, G=0.964, H=0.979, I=268682.4
    L  =SUMIFS(I:I,C:C,C5110,B:B,B5110,E:E,"BCG")   <- as written in L5110  fmt #,##0
        values: L=602576.31
[5111] A="MWI" | C="Malawi" | D="Southern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.981, G=0.967, H=0.99, I=272875.2
    L  =SUMIFS(I:I,C:C,C5111,B:B,B5111,E:E,"BCG")   <- as written in L5111  fmt #,##0
        values: L=611820.66
[5112] A="MWI" | C="Malawi" | D="Southern Region" | E="BCG" | J="Malawi" | K="Atakora" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.976, G=0.953, H=0.99, I=276920.1
    L  =SUMIFS(I:I,C:C,C5112,B:B,B5112,E:E,"BCG")   <- as written in L5112  fmt #,##0
        values: L=620889.82
[5203] A="MLI" | C="Mali" | D="Bamako" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.964, G=0.946, H=0.977, I=151322.2
    L  =SUMIFS(I:I,C:C,C5203,B:B,B5203,E:E,"BCG")   <- as written in L5203  fmt #,##0
        values: L=957505.97
[5204] A="MLI" | C="Mali" | D="Bamako" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.962, G=0.944, H=0.976, I=154611.8
    L  =SUMIFS(I:I,C:C,C5204,B:B,B5204,E:E,"BCG")   <- as written in L5204  fmt #,##0
        values: L=978634.23
[5205] A="MLI" | C="Mali" | D="Bamako" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.928, G=0.853, H=0.971, I=157788.1
    L  =SUMIFS(I:I,C:C,C5205,B:B,B5205,E:E,"BCG")   <- as written in L5205  fmt #,##0
        values: L=999059.41
[5206] A="MLI" | C="Mali" | D="Bamako" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.971, G=0.928, H=0.992, I=161686.7
    L  =SUMIFS(I:I,C:C,C5206,B:B,B5206,E:E,"BCG")   <- as written in L5206  fmt #,##0
        values: L=1024076.81
[5207] A="MLI" | C="Mali" | D="Bamako" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.977, G=0.935, H=0.995, I=165591.2
    L  =SUMIFS(I:I,C:C,C5207,B:B,B5207,E:E,"BCG")   <- as written in L5207  fmt #,##0
        values: L=1048806.76
[5208] A="MLI" | C="Mali" | D="Gao" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.645, G=0.57, H=0.716, I=43812.89
    L  =SUMIFS(I:I,C:C,C5208,B:B,B5208,E:E,"BCG")   <- as written in L5208  fmt #,##0
        values: L=957505.97
[5209] A="MLI" | C="Mali" | D="Gao" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.691, G=0.614, H=0.759, I=44790.9
    L  =SUMIFS(I:I,C:C,C5209,B:B,B5209,E:E,"BCG")   <- as written in L5209  fmt #,##0
        values: L=978634.23
[5210] A="MLI" | C="Mali" | D="Gao" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.598, G=0.474, H=0.718, I=45737.64
    L  =SUMIFS(I:I,C:C,C5210,B:B,B5210,E:E,"BCG")   <- as written in L5210  fmt #,##0
        values: L=999059.41
[5211] A="MLI" | C="Mali" | D="Gao" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.768, G=0.645, H=0.857, I=46894.76
    L  =SUMIFS(I:I,C:C,C5211,B:B,B5211,E:E,"BCG")   <- as written in L5211  fmt #,##0
        values: L=1024076.81
[5212] A="MLI" | C="Mali" | D="Gao" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.821, G=0.704, H=0.895, I=48027.21
    L  =SUMIFS(I:I,C:C,C5212,B:B,B5212,E:E,"BCG")   <- as written in L5212  fmt #,##0
        values: L=1048806.76
[5213] A="MLI" | C="Mali" | D="Kayes" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.745, G=0.704, H=0.781, I=135636.7
    L  =SUMIFS(I:I,C:C,C5213,B:B,B5213,E:E,"BCG")   <- as written in L5213  fmt #,##0
        values: L=957505.97
[5214] A="MLI" | C="Mali" | D="Kayes" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.743, G=0.698, H=0.782, I=138615.3
    L  =SUMIFS(I:I,C:C,C5214,B:B,B5214,E:E,"BCG")   <- as written in L5214  fmt #,##0
        values: L=978634.23
[5215] A="MLI" | C="Mali" | D="Kayes" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.657, G=0.558, H=0.754, I=141498.7
    L  =SUMIFS(I:I,C:C,C5215,B:B,B5215,E:E,"BCG")   <- as written in L5215  fmt #,##0
        values: L=999059.41
[5216] A="MLI" | C="Mali" | D="Kayes" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.811, G=0.712, H=0.881, I=145038.6
    L  =SUMIFS(I:I,C:C,C5216,B:B,B5216,E:E,"BCG")   <- as written in L5216  fmt #,##0
        values: L=1024076.81
[5217] A="MLI" | C="Mali" | D="Kayes" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.86, G=0.768, H=0.925, I=148541.1
    L  =SUMIFS(I:I,C:C,C5217,B:B,B5217,E:E,"BCG")   <- as written in L5217  fmt #,##0
        values: L=1048806.76
[5218] A="MLI" | C="Mali" | D="Kidal" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.547, G=0.416, H=0.677, I=3604.67
    L  =SUMIFS(I:I,C:C,C5218,B:B,B5218,E:E,"BCG")   <- as written in L5218  fmt #,##0
        values: L=957505.97
[5219] A="MLI" | C="Mali" | D="Kidal" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.567, G=0.446, H=0.687, I=3677.29
    L  =SUMIFS(I:I,C:C,C5219,B:B,B5219,E:E,"BCG")   <- as written in L5219  fmt #,##0
        values: L=978634.23
[5220] A="MLI" | C="Mali" | D="Kidal" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.482, G=0.325, H=0.646, I=3748.54
    L  =SUMIFS(I:I,C:C,C5220,B:B,B5220,E:E,"BCG")   <- as written in L5220  fmt #,##0
        values: L=999059.41
[5221] A="MLI" | C="Mali" | D="Kidal" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.673, G=0.509, H=0.813, I=3836.84
    L  =SUMIFS(I:I,C:C,C5221,B:B,B5221,E:E,"BCG")   <- as written in L5221  fmt #,##0
        values: L=1024076.81
[5222] A="MLI" | C="Mali" | D="Kidal" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.744, G=0.576, H=0.873, I=3929.49
    L  =SUMIFS(I:I,C:C,C5222,B:B,B5222,E:E,"BCG")   <- as written in L5222  fmt #,##0
        values: L=1048806.76
[5223] A="MLI" | C="Mali" | D="Koulikoro" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.866, G=0.84, H=0.891, I=169121.4
    L  =SUMIFS(I:I,C:C,C5223,B:B,B5223,E:E,"BCG")   <- as written in L5223  fmt #,##0
        values: L=957505.97
[5224] A="MLI" | C="Mali" | D="Koulikoro" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.87, G=0.842, H=0.897, I=172916.8
    L  =SUMIFS(I:I,C:C,C5224,B:B,B5224,E:E,"BCG")   <- as written in L5224  fmt #,##0
        values: L=978634.23
[5225] A="MLI" | C="Mali" | D="Koulikoro" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.805, G=0.72, H=0.868, I=176587.9
    L  =SUMIFS(I:I,C:C,C5225,B:B,B5225,E:E,"BCG")   <- as written in L5225  fmt #,##0
        values: L=999059.41
[5226] A="MLI" | C="Mali" | D="Koulikoro" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.902, G=0.839, H=0.948, I=181072.9
    L  =SUMIFS(I:I,C:C,C5226,B:B,B5226,E:E,"BCG")   <- as written in L5226  fmt #,##0
        values: L=1024076.81
[5227] A="MLI" | C="Mali" | D="Koulikoro" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.928, G=0.87, H=0.967, I=185445.5
    L  =SUMIFS(I:I,C:C,C5227,B:B,B5227,E:E,"BCG")   <- as written in L5227  fmt #,##0
        values: L=1048806.76
[5228] A="MLI" | C:D="Mali" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.821, G=0.744, H=0.86
    L  =SUMIFS(I:I,C:C,C5228,B:B,B5228,E:E,"BCG")   <- as written in L5228  fmt #,##0
        values: L=957505.97
    I  EMPTY (no value, no formula)
[5229] A="MLI" | C:D="Mali" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.826, G=0.79, H=0.858
    L  =SUMIFS(I:I,C:C,C5229,B:B,B5229,E:E,"BCG")   <- as written in L5229  fmt #,##0
        values: L=978634.23
    I  EMPTY (no value, no formula)
[5230] A="MLI" | C:D="Mali" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.754, G=0.698, H=0.805
    L  =SUMIFS(I:I,C:C,C5230,B:B,B5230,E:E,"BCG")   <- as written in L5230  fmt #,##0
        values: L=999059.41
    I  EMPTY (no value, no formula)
[5231] A="MLI" | C:D="Mali" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.871, G=0.827, H=0.91
    L  =SUMIFS(I:I,C:C,C5231,B:B,B5231,E:E,"BCG")   <- as written in L5231  fmt #,##0
        values: L=1024076.81
    I  EMPTY (no value, no formula)
[5232] A="MLI" | C:D="Mali" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.904, G=0.864, H=0.939
    L  =SUMIFS(I:I,C:C,C5232,B:B,B5232,E:E,"BCG")   <- as written in L5232  fmt #,##0
        values: L=1048806.76
    I  EMPTY (no value, no formula)
[5233] A="MLI" | C="Mali" | D="Mopti" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.785, G=0.738, H=0.832, I=85092.95
    L  =SUMIFS(I:I,C:C,C5233,B:B,B5233,E:E,"BCG")   <- as written in L5233  fmt #,##0
        values: L=957505.97
[5234] A="MLI" | C="Mali" | D="Mopti" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.762, G=0.707, H=0.806, I=86969.96
    L  =SUMIFS(I:I,C:C,C5234,B:B,B5234,E:E,"BCG")   <- as written in L5234  fmt #,##0
        values: L=978634.23
[5235] A="MLI" | C="Mali" | D="Mopti" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.67, G=0.555, H=0.77, I=88783.34
    L  =SUMIFS(I:I,C:C,C5235,B:B,B5235,E:E,"BCG")   <- as written in L5235  fmt #,##0
        values: L=999059.41
[5236] A="MLI" | C="Mali" | D="Mopti" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.823, G=0.722, H=0.901, I=91003.02
    L  =SUMIFS(I:I,C:C,C5236,B:B,B5236,E:E,"BCG")   <- as written in L5236  fmt #,##0
        values: L=1024076.81
[5237] A="MLI" | C="Mali" | D="Mopti" | E="BCG" | J="Mali" | K="Borgou" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.865, G=0.746, H=0.938, I=93200.62
    L  =SUMIFS(I:I,C:C,C5237,B:B,B5237,E:E,"BCG")   <- as written in L5237  fmt #,##0
        values: L=1048806.76
[5238] A="MLI" | C="Mali" | D="Ségou" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.839, G=0.806, H=0.869, I=140401.5
    L  =SUMIFS(I:I,C:C,C5238,B:B,B5238,E:E,"BCG")   <- as written in L5238  fmt #,##0
        values: L=957505.97
[5239] A="MLI" | C="Mali" | D="Ségou" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.849, G=0.82, H=0.878, I=143506.3
    L  =SUMIFS(I:I,C:C,C5239,B:B,B5239,E:E,"BCG")   <- as written in L5239  fmt #,##0
        values: L=978634.23
[5240] A="MLI" | C="Mali" | D="Ségou" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.773, G=0.674, H=0.847, I=146505.2
    L  =SUMIFS(I:I,C:C,C5240,B:B,B5240,E:E,"BCG")   <- as written in L5240  fmt #,##0
        values: L=999059.41
[5241] A="MLI" | C="Mali" | D="Ségou" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.887, G=0.797, H=0.94, I=150176.4
    L  =SUMIFS(I:I,C:C,C5241,B:B,B5241,E:E,"BCG")   <- as written in L5241  fmt #,##0
        values: L=1024076.81
[5242] A="MLI" | C="Mali" | D="Ségou" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.915, G=0.833, H=0.963, I=153802.9
    L  =SUMIFS(I:I,C:C,C5242,B:B,B5242,E:E,"BCG")   <- as written in L5242  fmt #,##0
        values: L=1048806.76
[5243] A="MLI" | C="Mali" | D="Sikasso" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.841, G=0.806, H=0.873, I=182021.4
    L  =SUMIFS(I:I,C:C,C5243,B:B,B5243,E:E,"BCG")   <- as written in L5243  fmt #,##0
        values: L=957505.97
[5244] A="MLI" | C="Mali" | D="Sikasso" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.866, G=0.833, H=0.895, I=186033
    L  =SUMIFS(I:I,C:C,C5244,B:B,B5244,E:E,"BCG")   <- as written in L5244  fmt #,##0
        values: L=978634.23
[5245] A="MLI" | C="Mali" | D="Sikasso" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.795, G=0.71, H=0.859, I=189911.2
    L  =SUMIFS(I:I,C:C,C5245,B:B,B5245,E:E,"BCG")   <- as written in L5245  fmt #,##0
        values: L=999059.41
[5246] A="MLI" | C="Mali" | D="Sikasso" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.899, G=0.838, H=0.943, I=194660.4
    L  =SUMIFS(I:I,C:C,C5246,B:B,B5246,E:E,"BCG")   <- as written in L5246  fmt #,##0
        values: L=1024076.81
[5247] A="MLI" | C="Mali" | D="Sikasso" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.928, G=0.873, H=0.965, I=199361.2
    L  =SUMIFS(I:I,C:C,C5247,B:B,B5247,E:E,"BCG")   <- as written in L5247  fmt #,##0
        values: L=1048806.76
[5248] A="MLI" | C="Mali" | D="Timbuktu" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.555, G=0.48, H=0.632, I=46492.26
    L  =SUMIFS(I:I,C:C,C5248,B:B,B5248,E:E,"BCG")   <- as written in L5248  fmt #,##0
        values: L=957505.97
[5249] A="MLI" | C="Mali" | D="Timbuktu" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.522, G=0.434, H=0.603, I=47512.88
    L  =SUMIFS(I:I,C:C,C5249,B:B,B5249,E:E,"BCG")   <- as written in L5249  fmt #,##0
        values: L=978634.23
[5250] A="MLI" | C="Mali" | D="Timbuktu" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.45, G=0.32, H=0.599, I=48498.79
    L  =SUMIFS(I:I,C:C,C5250,B:B,B5250,E:E,"BCG")   <- as written in L5250  fmt #,##0
        values: L=999059.41
[5251] A="MLI" | C="Mali" | D="Timbuktu" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.657, G=0.489, H=0.796, I=49707.19
    L  =SUMIFS(I:I,C:C,C5251,B:B,B5251,E:E,"BCG")   <- as written in L5251  fmt #,##0
        values: L=1024076.81
[5252] A="MLI" | C="Mali" | D="Timbuktu" | E="BCG" | J="Mali" | K="Collines" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.74, G=0.569, H=0.858, I=50907.54
    L  =SUMIFS(I:I,C:C,C5252,B:B,B5252,E:E,"BCG")   <- as written in L5252  fmt #,##0
        values: L=1048806.76
[5913] A="MOZ" | C="Mozambique" | D="Cabo Delgado" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2021, F=0.872, G=0.823, H=0.908, I=97837.4
    L  =SUMIFS(I:I,C:C,C5913,B:B,B5913,E:E,"BCG")   <- as written in L5913  fmt #,##0
        values: L=1135612.3
[5914] A="MOZ" | C="Mozambique" | D="Cabo Delgado" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2022, F=0.97, G=0.948, H=0.983, I=99060.48
    L  =SUMIFS(I:I,C:C,C5914,B:B,B5914,E:E,"BCG")   <- as written in L5914  fmt #,##0
        values: L=1149758.49
[5915] A="MOZ" | C="Mozambique" | D="Cabo Delgado" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2023, F=0.98, G=0.961, H=0.991, I=100425.4
    L  =SUMIFS(I:I,C:C,C5915,B:B,B5915,E:E,"BCG")   <- as written in L5915  fmt #,##0
        values: L=1165579.37
[5916] A="MOZ" | C="Mozambique" | D="Cabo Delgado" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2024, F=0.968, G=0.936, H=0.986, I=102507.4
    L  =SUMIFS(I:I,C:C,C5916,B:B,B5916,E:E,"BCG")   <- as written in L5916  fmt #,##0
        values: L=1189731.62
[5917] A="MOZ" | C="Mozambique" | D="Cabo Delgado" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2025, F=0.987, G=0.971, H=0.995, I=104652.5
    L  =SUMIFS(I:I,C:C,C5917,B:B,B5917,E:E,"BCG")   <- as written in L5917  fmt #,##0
        values: L=1214628.09
[5918] A="MOZ" | C="Mozambique" | D="Gaza" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2021, F=0.978, G=0.961, H=0.99, I=45931.53
    L  =SUMIFS(I:I,C:C,C5918,B:B,B5918,E:E,"BCG")   <- as written in L5918  fmt #,##0
        values: L=1135612.3
[5919] A="MOZ" | C="Mozambique" | D="Gaza" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2022, F=0.994, G=0.989, H=0.998, I=46506.57
    L  =SUMIFS(I:I,C:C,C5919,B:B,B5919,E:E,"BCG")   <- as written in L5919  fmt #,##0
        values: L=1149758.49
[5920] A="MOZ" | C="Mozambique" | D="Gaza" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2023, F=0.996, G=0.991, H=0.998, I=47147.96
    L  =SUMIFS(I:I,C:C,C5920,B:B,B5920,E:E,"BCG")   <- as written in L5920  fmt #,##0
        values: L=1165579.37
[5921] A="MOZ" | C="Mozambique" | D="Gaza" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2024, F=0.992, G=0.983, H=0.997, I=48125.77
    L  =SUMIFS(I:I,C:C,C5921,B:B,B5921,E:E,"BCG")   <- as written in L5921  fmt #,##0
        values: L=1189731.62
[5922] A="MOZ" | C="Mozambique" | D="Gaza" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2025, F=0.996, G=0.992, H=0.999, I=49132.86
    L  =SUMIFS(I:I,C:C,C5922,B:B,B5922,E:E,"BCG")   <- as written in L5922  fmt #,##0
        values: L=1214628.09
[5923] A="MOZ" | C="Mozambique" | D="Inhambane" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2021, F=0.961, G=0.929, H=0.982, I=46045.19
    L  =SUMIFS(I:I,C:C,C5923,B:B,B5923,E:E,"BCG")   <- as written in L5923  fmt #,##0
        values: L=1135612.3
[5924] A="MOZ" | C="Mozambique" | D="Inhambane" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2022, F=0.991, G=0.982, H=0.996, I=46621.6
    L  =SUMIFS(I:I,C:C,C5924,B:B,B5924,E:E,"BCG")   <- as written in L5924  fmt #,##0
        values: L=1149758.49
[5925] A="MOZ" | C="Mozambique" | D="Inhambane" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2023, F=0.993, G=0.986, H=0.997, I=47264.55
    L  =SUMIFS(I:I,C:C,C5925,B:B,B5925,E:E,"BCG")   <- as written in L5925  fmt #,##0
        values: L=1165579.37
[5926] A="MOZ" | C="Mozambique" | D="Inhambane" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2024, F=0.987, G=0.972, H=0.995, I=48244.95
    L  =SUMIFS(I:I,C:C,C5926,B:B,B5926,E:E,"BCG")   <- as written in L5926  fmt #,##0
        values: L=1189731.62
[5927] A="MOZ" | C="Mozambique" | D="Inhambane" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2025, F=0.994, G=0.987, H=0.998, I=49254.53
    L  =SUMIFS(I:I,C:C,C5927,B:B,B5927,E:E,"BCG")   <- as written in L5927  fmt #,##0
        values: L=1214628.09
[5928] A="MOZ" | C="Mozambique" | D="Manica" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2021, F=0.906, G=0.868, H=0.934, I=97151.75
    L  =SUMIFS(I:I,C:C,C5928,B:B,B5928,E:E,"BCG")   <- as written in L5928  fmt #,##0
        values: L=1135612.3
[5929] A="MOZ" | C="Mozambique" | D="Manica" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2022, F=0.977, G=0.965, H=0.986, I=98364.36
    L  =SUMIFS(I:I,C:C,C5929,B:B,B5929,E:E,"BCG")   <- as written in L5929  fmt #,##0
        values: L=1149758.49
[5930] A="MOZ" | C="Mozambique" | D="Manica" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2023, F=0.984, G=0.972, H=0.992, I=99717.74
    L  =SUMIFS(I:I,C:C,C5930,B:B,B5930,E:E,"BCG")   <- as written in L5930  fmt #,##0
        values: L=1165579.37
[5931] A="MOZ" | C="Mozambique" | D="Manica" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2024, F=0.974, G=0.95, H=0.988, I=101776.1
    L  =SUMIFS(I:I,C:C,C5931,B:B,B5931,E:E,"BCG")   <- as written in L5931  fmt #,##0
        values: L=1189731.62
[5932] A="MOZ" | C="Mozambique" | D="Manica" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2025, F=0.989, G=0.979, H=0.995, I=103905.9
    L  =SUMIFS(I:I,C:C,C5932,B:B,B5932,E:E,"BCG")   <- as written in L5932  fmt #,##0
        values: L=1214628.09
[5933] A="MOZ" | C="Mozambique" | D="Maputo" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2021, F=0.971, G=0.945, H=0.986, I=40758.21
    L  =SUMIFS(I:I,C:C,C5933,B:B,B5933,E:E,"BCG")   <- as written in L5933  fmt #,##0
        values: L=1135612.3
[5934] A="MOZ" | C="Mozambique" | D="Maputo" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2022, F=0.993, G=0.985, H=0.998, I=41268.98
    L  =SUMIFS(I:I,C:C,C5934,B:B,B5934,E:E,"BCG")   <- as written in L5934  fmt #,##0
        values: L=1149758.49
[5935] A="MOZ" | C="Mozambique" | D="Maputo" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2023, F=0.995, G=0.988, H=0.998, I=41832.96
    L  =SUMIFS(I:I,C:C,C5935,B:B,B5935,E:E,"BCG")   <- as written in L5935  fmt #,##0
        values: L=1165579.37
[5936] A="MOZ" | C="Mozambique" | D="Maputo" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2024, F=0.991, G=0.976, H=0.997, I=42699.31
    L  =SUMIFS(I:I,C:C,C5936,B:B,B5936,E:E,"BCG")   <- as written in L5936  fmt #,##0
        values: L=1189731.62
[5937] A="MOZ" | C="Mozambique" | D="Maputo" | E="BCG" | J="Mozambique" | K="Salar Uyuni"
    B,F:I  entered values: B=2025, F=0.996, G=0.988, H=0.999, I=43592.85
    L  =SUMIFS(I:I,C:C,C5937,B:B,B5937,E:E,"BCG")   <- as written in L5937  fmt #,##0
        values: L=1214628.09
[5938] A="MOZ" | C="Mozambique" | D="Maputo City" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.978, G=0.953, H=0.991, I=62674.96
    L  =SUMIFS(I:I,C:C,C5938,B:B,B5938,E:E,"BCG")   <- as written in L5938  fmt #,##0
        values: L=1135612.3
[5939] A="MOZ" | C="Mozambique" | D="Maputo City" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.995, G=0.987, H=0.999, I=63459.55
    L  =SUMIFS(I:I,C:C,C5939,B:B,B5939,E:E,"BCG")   <- as written in L5939  fmt #,##0
        values: L=1149758.49
[5940] A="MOZ" | C="Mozambique" | D="Maputo City" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.996, G=0.99, H=0.999, I=64334.71
    L  =SUMIFS(I:I,C:C,C5940,B:B,B5940,E:E,"BCG")   <- as written in L5940  fmt #,##0
        values: L=1165579.37
[5941] A="MOZ" | C="Mozambique" | D="Maputo City" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.993, G=0.98, H=0.999, I=65669.19
    L  =SUMIFS(I:I,C:C,C5941,B:B,B5941,E:E,"BCG")   <- as written in L5941  fmt #,##0
        values: L=1189731.62
[5942] A="MOZ" | C="Mozambique" | D="Maputo City" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.997, G=0.99, H=0.999, I=67043.4
    L  =SUMIFS(I:I,C:C,C5942,B:B,B5942,E:E,"BCG")   <- as written in L5942  fmt #,##0
        values: L=1214628.09
[5943] A="MOZ" | C:D="Mozambique" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:H  entered values: B=2021, F=0.821, G=0.78, H=0.858
    L  =SUMIFS(I:I,C:C,C5943,B:B,B5943,E:E,"BCG")   <- as written in L5943  fmt #,##0
        values: L=1135612.3
    I  EMPTY (no value, no formula)
[5944] A="MOZ" | C:D="Mozambique" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:H  entered values: B=2022, F=0.958, G=0.946, H=0.969
    L  =SUMIFS(I:I,C:C,C5944,B:B,B5944,E:E,"BCG")   <- as written in L5944  fmt #,##0
        values: L=1149758.49
    I  EMPTY (no value, no formula)
[5945] A="MOZ" | C:D="Mozambique" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:H  entered values: B=2023, F=0.974, G=0.964, H=0.982
    L  =SUMIFS(I:I,C:C,C5945,B:B,B5945,E:E,"BCG")   <- as written in L5945  fmt #,##0
        values: L=1165579.37
    I  EMPTY (no value, no formula)
[5946] A="MOZ" | C:D="Mozambique" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:H  entered values: B=2024, F=0.96, G=0.941, H=0.975
    L  =SUMIFS(I:I,C:C,C5946,B:B,B5946,E:E,"BCG")   <- as written in L5946  fmt #,##0
        values: L=1189731.62
    I  EMPTY (no value, no formula)
[5947] A="MOZ" | C:D="Mozambique" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:H  entered values: B=2025, F=0.984, G=0.975, H=0.991
    L  =SUMIFS(I:I,C:C,C5947,B:B,B5947,E:E,"BCG")   <- as written in L5947  fmt #,##0
        values: L=1214628.09
    I  EMPTY (no value, no formula)
[5948] A="MOZ" | C="Mozambique" | D="Nampula" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.832, G=0.792, H=0.868, I=215123.7
    L  =SUMIFS(I:I,C:C,C5948,B:B,B5948,E:E,"BCG")   <- as written in L5948  fmt #,##0
        values: L=1135612.3
[5949] A="MOZ" | C="Mozambique" | D="Nampula" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.96, G=0.938, H=0.976, I=217816.7
    L  =SUMIFS(I:I,C:C,C5949,B:B,B5949,E:E,"BCG")   <- as written in L5949  fmt #,##0
        values: L=1149758.49
[5950] A="MOZ" | C="Mozambique" | D="Nampula" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.975, G=0.954, H=0.987, I=220820.6
    L  =SUMIFS(I:I,C:C,C5950,B:B,B5950,E:E,"BCG")   <- as written in L5950  fmt #,##0
        values: L=1165579.37
[5951] A="MOZ" | C="Mozambique" | D="Nampula" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.961, G=0.931, H=0.98, I=225401
    L  =SUMIFS(I:I,C:C,C5951,B:B,B5951,E:E,"BCG")   <- as written in L5951  fmt #,##0
        values: L=1189731.62
[5952] A="MOZ" | C="Mozambique" | D="Nampula" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.984, G=0.968, H=0.993, I=230117.8
    L  =SUMIFS(I:I,C:C,C5952,B:B,B5952,E:E,"BCG")   <- as written in L5952  fmt #,##0
        values: L=1214628.09
[5953] A="MOZ" | C="Mozambique" | D="Nassa" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.845, G=0.8, H=0.881, I=81172.36
    L  =SUMIFS(I:I,C:C,C5953,B:B,B5953,E:E,"BCG")   <- as written in L5953  fmt #,##0
        values: L=1135612.3
[5954] A="MOZ" | C="Mozambique" | D="Nassa" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.969, G=0.951, H=0.981, I=82177.85
    L  =SUMIFS(I:I,C:C,C5954,B:B,B5954,E:E,"BCG")   <- as written in L5954  fmt #,##0
        values: L=1149758.49
[5955] A="MOZ" | C="Mozambique" | D="Nassa" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.98, G=0.965, H=0.988, I=83307.35
    L  =SUMIFS(I:I,C:C,C5955,B:B,B5955,E:E,"BCG")   <- as written in L5955  fmt #,##0
        values: L=1165579.37
[5956] A="MOZ" | C="Mozambique" | D="Nassa" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.967, G=0.938, H=0.984, I=85034.3
    L  =SUMIFS(I:I,C:C,C5956,B:B,B5956,E:E,"BCG")   <- as written in L5956  fmt #,##0
        values: L=1189731.62
[5957] A="MOZ" | C="Mozambique" | D="Nassa" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.986, G=0.974, H=0.994, I=86813.75
    L  =SUMIFS(I:I,C:C,C5957,B:B,B5957,E:E,"BCG")   <- as written in L5957  fmt #,##0
        values: L=1214628.09
[5958] A="MOZ" | C="Mozambique" | D="Sofala" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.902, G=0.862, H=0.929, I=105855.1
    L  =SUMIFS(I:I,C:C,C5958,B:B,B5958,E:E,"BCG")   <- as written in L5958  fmt #,##0
        values: L=1135612.3
[5959] A="MOZ" | C="Mozambique" | D="Sofala" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.977, G=0.961, H=0.988, I=107180.2
    L  =SUMIFS(I:I,C:C,C5959,B:B,B5959,E:E,"BCG")   <- as written in L5959  fmt #,##0
        values: L=1149758.49
[5960] A="MOZ" | C="Mozambique" | D="Sofala" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.985, G=0.972, H=0.992, I=108658.3
    L  =SUMIFS(I:I,C:C,C5960,B:B,B5960,E:E,"BCG")   <- as written in L5960  fmt #,##0
        values: L=1165579.37
[5961] A="MOZ" | C="Mozambique" | D="Sofala" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.974, G=0.95, H=0.989, I=110912.2
    L  =SUMIFS(I:I,C:C,C5961,B:B,B5961,E:E,"BCG")   <- as written in L5961  fmt #,##0
        values: L=1189731.62
[5962] A="MOZ" | C="Mozambique" | D="Sofala" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.989, G=0.979, H=0.996, I=113233.1
    L  =SUMIFS(I:I,C:C,C5962,B:B,B5962,E:E,"BCG")   <- as written in L5962  fmt #,##0
        values: L=1214628.09
[5963] A="MOZ" | C="Mozambique" | D="Tete" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.752, G=0.699, H=0.802, I=107924.2
    L  =SUMIFS(I:I,C:C,C5963,B:B,B5963,E:E,"BCG")   <- as written in L5963  fmt #,##0
        values: L=1135612.3
[5964] A="MOZ" | C="Mozambique" | D="Tete" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.944, G=0.921, H=0.962, I=109245.2
    L  =SUMIFS(I:I,C:C,C5964,B:B,B5964,E:E,"BCG")   <- as written in L5964  fmt #,##0
        values: L=1149758.49
[5965] A="MOZ" | C="Mozambique" | D="Tete" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.968, G=0.952, H=0.979, I=110739.3
    L  =SUMIFS(I:I,C:C,C5965,B:B,B5965,E:E,"BCG")   <- as written in L5965  fmt #,##0
        values: L=1165579.37
[5966] A="MOZ" | C="Mozambique" | D="Tete" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.95, G=0.914, H=0.972, I=113027.9
    L  =SUMIFS(I:I,C:C,C5966,B:B,B5966,E:E,"BCG")   <- as written in L5966  fmt #,##0
        values: L=1189731.62
[5967] A="MOZ" | C="Mozambique" | D="Tete" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.979, G=0.964, H=0.99, I=115393.1
    L  =SUMIFS(I:I,C:C,C5967,B:B,B5967,E:E,"BCG")   <- as written in L5967  fmt #,##0
        values: L=1214628.09
[5968] A="MOZ" | C="Mozambique" | D="Zambezia" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.647, G=0.578, H=0.708, I=235137.9
    L  =SUMIFS(I:I,C:C,C5968,B:B,B5968,E:E,"BCG")   <- as written in L5968  fmt #,##0
        values: L=1135612.3
[5969] A="MOZ" | C="Mozambique" | D="Zambezia" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.915, G=0.868, H=0.945, I=238057
    L  =SUMIFS(I:I,C:C,C5969,B:B,B5969,E:E,"BCG")   <- as written in L5969  fmt #,##0
        values: L=1149758.49
[5970] A="MOZ" | C="Mozambique" | D="Zambezia" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.948, G=0.917, H=0.97, I=241330.5
    L  =SUMIFS(I:I,C:C,C5970,B:B,B5970,E:E,"BCG")   <- as written in L5970  fmt #,##0
        values: L=1165579.37
[5971] A="MOZ" | C="Mozambique" | D="Zambezia" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.926, G=0.874, H=0.961, I=246333.5
    L  =SUMIFS(I:I,C:C,C5971,B:B,B5971,E:E,"BCG")   <- as written in L5971  fmt #,##0
        values: L=1189731.62
[5972] A="MOZ" | C="Mozambique" | D="Zambezia" | E="BCG" | J="Mozambique" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.972, G=0.944, H=0.986, I=251488.3
    L  =SUMIFS(I:I,C:C,C5972,B:B,B5972,E:E,"BCG")   <- as written in L5972  fmt #,##0
        values: L=1214628.09
[6288] A="NER" | C="Niger" | D="Agadez" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.882, G=0.777, H=0.943, I=27053.07
    L  =SUMIFS(I:I,C:C,C6288,B:B,B6288,E:E,"BCG")   <- as written in L6288  fmt #,##0
        values: L=1107365.33
[6289] A="NER" | C="Niger" | D="Agadez" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.889, G=0.785, H=0.951, I=28012.49
    L  =SUMIFS(I:I,C:C,C6289,B:B,B6289,E:E,"BCG")   <- as written in L6289  fmt #,##0
        values: L=1146632.36
[6290] A="NER" | C="Niger" | D="Agadez" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.883, G=0.774, H=0.949, I=29021.6
    L  =SUMIFS(I:I,C:C,C6290,B:B,B6290,E:E,"BCG")   <- as written in L6290  fmt #,##0
        values: L=1187663.99
[6291] A="NER" | C="Niger" | D="Agadez" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.865, G=0.744, H=0.937, I=30268.44
    L  =SUMIFS(I:I,C:C,C6291,B:B,B6291,E:E,"BCG")   <- as written in L6291  fmt #,##0
        values: L=1233896.04
[6292] A="NER" | C="Niger" | D="Agadez" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.85, G=0.711, H=0.93, I=31442.76
    L  =SUMIFS(I:I,C:C,C6292,B:B,B6292,E:E,"BCG")   <- as written in L6292  fmt #,##0
        values: L=1281767.53
[6293] A="NER" | C="Niger" | D="Diffa" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.93, G=0.87, H=0.967, I=35981.82
    L  =SUMIFS(I:I,C:C,C6293,B:B,B6293,E:E,"BCG")   <- as written in L6293  fmt #,##0
        values: L=1107365.33
[6294] A="NER" | C="Niger" | D="Diffa" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.935, G=0.881, H=0.968, I=37256.94
    L  =SUMIFS(I:I,C:C,C6294,B:B,B6294,E:E,"BCG")   <- as written in L6294  fmt #,##0
        values: L=1146632.36
[6295] A="NER" | C="Niger" | D="Diffa" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.93, G=0.867, H=0.967, I=38562.46
    L  =SUMIFS(I:I,C:C,C6295,B:B,B6295,E:E,"BCG")   <- as written in L6295  fmt #,##0
        values: L=1187663.99
[6296] A="NER" | C="Niger" | D="Diffa" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.92, G=0.846, H=0.964, I=39147.02
    L  =SUMIFS(I:I,C:C,C6296,B:B,B6296,E:E,"BCG")   <- as written in L6296  fmt #,##0
        values: L=1233896.04
[6297] A="NER" | C="Niger" | D="Diffa" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.907, G=0.818, H=0.959, I=40665.8
    L  =SUMIFS(I:I,C:C,C6297,B:B,B6297,E:E,"BCG")   <- as written in L6297  fmt #,##0
        values: L=1281767.53
[6298] A="NER" | C="Niger" | D="Dosso" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.911, G=0.841, H=0.957, I=120845.9
    L  =SUMIFS(I:I,C:C,C6298,B:B,B6298,E:E,"BCG")   <- as written in L6298  fmt #,##0
        values: L=1107365.33
[6299] A="NER" | C="Niger" | D="Dosso" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.909, G=0.822, H=0.957, I=125130.6
    L  =SUMIFS(I:I,C:C,C6299,B:B,B6299,E:E,"BCG")   <- as written in L6299  fmt #,##0
        values: L=1146632.36
[6300] A="NER" | C="Niger" | D="Dosso" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.903, G=0.801, H=0.961, I=129626.6
    L  =SUMIFS(I:I,C:C,C6300,B:B,B6300,E:E,"BCG")   <- as written in L6300  fmt #,##0
        values: L=1187663.99
[6301] A="NER" | C="Niger" | D="Dosso" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.89, G=0.774, H=0.958, I=135803.7
    L  =SUMIFS(I:I,C:C,C6301,B:B,B6301,E:E,"BCG")   <- as written in L6301  fmt #,##0
        values: L=1233896.04
[6302] A="NER" | C="Niger" | D="Dosso" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.874, G=0.734, H=0.958, I=141072.5
    L  =SUMIFS(I:I,C:C,C6302,B:B,B6302,E:E,"BCG")   <- as written in L6302  fmt #,##0
        values: L=1281767.53
[6303] A="NER" | C="Niger" | D="Maradi" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.941, G=0.889, H=0.974, I=249421.1
    L  =SUMIFS(I:I,C:C,C6303,B:B,B6303,E:E,"BCG")   <- as written in L6303  fmt #,##0
        values: L=1107365.33
[6304] A="NER" | C="Niger" | D="Maradi" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.948, G=0.893, H=0.977, I=258263.9
    L  =SUMIFS(I:I,C:C,C6304,B:B,B6304,E:E,"BCG")   <- as written in L6304  fmt #,##0
        values: L=1146632.36
[6305] A="NER" | C="Niger" | D="Maradi" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.944, G=0.882, H=0.978, I=267453.2
    L  =SUMIFS(I:I,C:C,C6305,B:B,B6305,E:E,"BCG")   <- as written in L6305  fmt #,##0
        values: L=1187663.99
[6306] A="NER" | C="Niger" | D="Maradi" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.933, G=0.865, H=0.973, I=276622.3
    L  =SUMIFS(I:I,C:C,C6306,B:B,B6306,E:E,"BCG")   <- as written in L6306  fmt #,##0
        values: L=1233896.04
[6307] A="NER" | C="Niger" | D="Maradi" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.922, G=0.831, H=0.971, I=287354.4
    L  =SUMIFS(I:I,C:C,C6307,B:B,B6307,E:E,"BCG")   <- as written in L6307  fmt #,##0
        values: L=1281767.53
[6308] A="NER" | C="Niger" | D="Niamey" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.974, G=0.916, H=0.996, I=47627.64
    L  =SUMIFS(I:I,C:C,C6308,B:B,B6308,E:E,"BCG")   <- as written in L6308  fmt #,##0
        values: L=1107365.33
[6309] A="NER" | C="Niger" | D="Niamey" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.974, G=0.9, H=0.997, I=49317.03
    L  =SUMIFS(I:I,C:C,C6309,B:B,B6309,E:E,"BCG")   <- as written in L6309  fmt #,##0
        values: L=1146632.36
[6310] A="NER" | C="Niger" | D="Niamey" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.97, G=0.893, H=0.996, I=51094.13
    L  =SUMIFS(I:I,C:C,C6310,B:B,B6310,E:E,"BCG")   <- as written in L6310  fmt #,##0
        values: L=1187663.99
[6311] A="NER" | C="Niger" | D="Niamey" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.963, G=0.871, H=0.996, I=53290.18
    L  =SUMIFS(I:I,C:C,C6311,B:B,B6311,E:E,"BCG")   <- as written in L6311  fmt #,##0
        values: L=1233896.04
[6312] A="NER" | C="Niger" | D="Niamey" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.958, G=0.856, H=0.995, I=55357.67
    L  =SUMIFS(I:I,C:C,C6312,B:B,B6312,E:E,"BCG")   <- as written in L6312  fmt #,##0
        values: L=1281767.53
[6313] A="NER" | C:D="Niger" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:H  entered values: B=2021, F=0.918, G=0.877, H=0.95
    L  =SUMIFS(I:I,C:C,C6313,B:B,B6313,E:E,"BCG")   <- as written in L6313  fmt #,##0
        values: L=1107365.33
    I  EMPTY (no value, no formula)
[6314] A="NER" | C:D="Niger" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:H  entered values: B=2022, F=0.922, G=0.876, H=0.954
    L  =SUMIFS(I:I,C:C,C6314,B:B,B6314,E:E,"BCG")   <- as written in L6314  fmt #,##0
        values: L=1146632.36
    I  EMPTY (no value, no formula)
[6315] A="NER" | C:D="Niger" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:H  entered values: B=2023, F=0.918, G=0.863, H=0.954
    L  =SUMIFS(I:I,C:C,C6315,B:B,B6315,E:E,"BCG")   <- as written in L6315  fmt #,##0
        values: L=1187663.99
    I  EMPTY (no value, no formula)
[6316] A="NER" | C:D="Niger" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:H  entered values: B=2024, F=0.907, G=0.842, H=0.95
    L  =SUMIFS(I:I,C:C,C6316,B:B,B6316,E:E,"BCG")   <- as written in L6316  fmt #,##0
        values: L=1233896.04
    I  EMPTY (no value, no formula)
[6317] A="NER" | C:D="Niger" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:H  entered values: B=2025, F=0.895, G=0.821, H=0.946
    L  =SUMIFS(I:I,C:C,C6317,B:B,B6317,E:E,"BCG")   <- as written in L6317  fmt #,##0
        values: L=1281767.53
    I  EMPTY (no value, no formula)
[6318] A="NER" | C="Niger" | D="Tahoua" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2021, F=0.865, G=0.753, H=0.937, I=211502.5
    L  =SUMIFS(I:I,C:C,C6318,B:B,B6318,E:E,"BCG")   <- as written in L6318  fmt #,##0
        values: L=1107365.33
[6319] A="NER" | C="Niger" | D="Tahoua" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2022, F=0.864, G=0.728, H=0.942, I=219003.7
    L  =SUMIFS(I:I,C:C,C6319,B:B,B6319,E:E,"BCG")   <- as written in L6319  fmt #,##0
        values: L=1146632.36
[6320] A="NER" | C="Niger" | D="Tahoua" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2023, F=0.871, G=0.748, H=0.947, I=226867.6
    L  =SUMIFS(I:I,C:C,C6320,B:B,B6320,E:E,"BCG")   <- as written in L6320  fmt #,##0
        values: L=1187663.99
[6321] A="NER" | C="Niger" | D="Tahoua" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2024, F=0.866, G=0.753, H=0.943, I=236693
    L  =SUMIFS(I:I,C:C,C6321,B:B,B6321,E:E,"BCG")   <- as written in L6321  fmt #,##0
        values: L=1233896.04
[6322] A="NER" | C="Niger" | D="Tahoua" | E="BCG" | J="Niger" | K="Kgalagadi"
    B,F:I  entered values: B=2025, F=0.851, G=0.693, H=0.942, I=245876
    L  =SUMIFS(I:I,C:C,C6322,B:B,B6322,E:E,"BCG")   <- as written in L6322  fmt #,##0
        values: L=1281767.53
[6323] A="NER" | C="Niger" | D="Tillabery" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.923, G=0.853, H=0.963, I=170334.2
    L  =SUMIFS(I:I,C:C,C6323,B:B,B6323,E:E,"BCG")   <- as written in L6323  fmt #,##0
        values: L=1107365.33
[6324] A="NER" | C="Niger" | D="Tillabery" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.925, G=0.854, H=0.967, I=176375.1
    L  =SUMIFS(I:I,C:C,C6324,B:B,B6324,E:E,"BCG")   <- as written in L6324  fmt #,##0
        values: L=1146632.36
[6325] A="NER" | C="Niger" | D="Tillabery" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.918, G=0.831, H=0.966, I=182709.5
    L  =SUMIFS(I:I,C:C,C6325,B:B,B6325,E:E,"BCG")   <- as written in L6325  fmt #,##0
        values: L=1187663.99
[6326] A="NER" | C="Niger" | D="Tillabery" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.904, G=0.797, H=0.962, I=189556.2
    L  =SUMIFS(I:I,C:C,C6326,B:B,B6326,E:E,"BCG")   <- as written in L6326  fmt #,##0
        values: L=1233896.04
[6327] A="NER" | C="Niger" | D="Tillabery" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.891, G=0.767, H=0.956, I=196910.4
    L  =SUMIFS(I:I,C:C,C6327,B:B,B6327,E:E,"BCG")   <- as written in L6327  fmt #,##0
        values: L=1281767.53
[6328] A="NER" | C="Niger" | D="Zinder" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.937, G=0.881, H=0.969, I=244599.1
    L  =SUMIFS(I:I,C:C,C6328,B:B,B6328,E:E,"BCG")   <- as written in L6328  fmt #,##0
        values: L=1107365.33
[6329] A="NER" | C="Niger" | D="Zinder" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.947, G=0.902, H=0.975, I=253272.6
    L  =SUMIFS(I:I,C:C,C6329,B:B,B6329,E:E,"BCG")   <- as written in L6329  fmt #,##0
        values: L=1146632.36
[6330] A="NER" | C="Niger" | D="Zinder" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.939, G=0.88, H=0.972, I=262328.9
    L  =SUMIFS(I:I,C:C,C6330,B:B,B6330,E:E,"BCG")   <- as written in L6330  fmt #,##0
        values: L=1187663.99
[6331] A="NER" | C="Niger" | D="Zinder" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.925, G=0.855, H=0.965, I=272515.2
    L  =SUMIFS(I:I,C:C,C6331,B:B,B6331,E:E,"BCG")   <- as written in L6331  fmt #,##0
        values: L=1233896.04
[6332] A="NER" | C="Niger" | D="Zinder" | E="BCG" | J="Niger" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.913, G=0.827, H=0.964, I=283088
    L  =SUMIFS(I:I,C:C,C6332,B:B,B6332,E:E,"BCG")   <- as written in L6332  fmt #,##0
        values: L=1281767.53
[6333] A="NGA" | C="Nigeria" | D="Abia" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.947, G=0.92, H=0.967, I=143399.4
    L  =SUMIFS(I:I,C:C,C6333,B:B,B6333,E:E,"BCG")   <- as written in L6333  fmt #,##0
        values: L=7944839.74
[6334] A="NGA" | C="Nigeria" | D="Abia" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.944, G=0.913, H=0.966, I=143226.1
    L  =SUMIFS(I:I,C:C,C6334,B:B,B6334,E:E,"BCG")   <- as written in L6334  fmt #,##0
        values: L=7978229.28
[6335] A="NGA" | C="Nigeria" | D="Abia" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.947, G=0.899, H=0.975, I=143291.2
    L  =SUMIFS(I:I,C:C,C6335,B:B,B6335,E:E,"BCG")   <- as written in L6335  fmt #,##0
        values: L=8026616.36
[6336] A="NGA" | C="Nigeria" | D="Abia" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.946, G=0.907, H=0.971, I=144392.9
    L  =SUMIFS(I:I,C:C,C6336,B:B,B6336,E:E,"BCG")   <- as written in L6336  fmt #,##0
        values: L=8160523.89
[6337] A="NGA" | C="Nigeria" | D="Abia" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.947, G=0.887, H=0.98, I=145755.5
    L  =SUMIFS(I:I,C:C,C6337,B:B,B6337,E:E,"BCG")   <- as written in L6337  fmt #,##0
        values: L=8306029.26
[6338] A="NGA" | C="Nigeria" | D="Adamawa" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.752, G=0.701, H=0.804, I=117514.1
    L  =SUMIFS(I:I,C:C,C6338,B:B,B6338,E:E,"BCG")   <- as written in L6338  fmt #,##0
        values: L=7944839.74
[6339] A="NGA" | C="Nigeria" | D="Adamawa" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.735, G=0.675, H=0.79, I=114704.4
    L  =SUMIFS(I:I,C:C,C6339,B:B,B6339,E:E,"BCG")   <- as written in L6339  fmt #,##0
        values: L=7978229.28
[6340] A="NGA" | C="Nigeria" | D="Adamawa" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.721, G=0.623, H=0.809, I=112437.5
    L  =SUMIFS(I:I,C:C,C6340,B:B,B6340,E:E,"BCG")   <- as written in L6340  fmt #,##0
        values: L=8026616.36
[6341] A="NGA" | C="Nigeria" | D="Adamawa" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.737, G=0.655, H=0.817, I=111666.5
    L  =SUMIFS(I:I,C:C,C6341,B:B,B6341,E:E,"BCG")   <- as written in L6341  fmt #,##0
        values: L=8160523.89
[6342] A="NGA" | C="Nigeria" | D="Adamawa" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.729, G=0.602, H=0.837, I=111223.7
    L  =SUMIFS(I:I,C:C,C6342,B:B,B6342,E:E,"BCG")   <- as written in L6342  fmt #,##0
        values: L=8306029.26
[6343] A="NGA" | C="Nigeria" | D="Akwa Ibom" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.85, G=0.784, H=0.903, I=63963.38
    L  =SUMIFS(I:I,C:C,C6343,B:B,B6343,E:E,"BCG")   <- as written in L6343  fmt #,##0
        values: L=7944839.74
[6344] A="NGA" | C="Nigeria" | D="Akwa Ibom" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.842, G=0.774, H=0.896, I=59817.61
    L  =SUMIFS(I:I,C:C,C6344,B:B,B6344,E:E,"BCG")   <- as written in L6344  fmt #,##0
        values: L=7978229.28
[6345] A="NGA" | C="Nigeria" | D="Akwa Ibom" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.838, G=0.737, H=0.914, I=56130.63
    L  =SUMIFS(I:I,C:C,C6345,B:B,B6345,E:E,"BCG")   <- as written in L6345  fmt #,##0
        values: L=8026616.36
[6346] A="NGA" | C="Nigeria" | D="Akwa Ibom" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.831, G=0.74, H=0.9, I=53456.53
    L  =SUMIFS(I:I,C:C,C6346,B:B,B6346,E:E,"BCG")   <- as written in L6346  fmt #,##0
        values: L=8160523.89
[6347] A="NGA" | C="Nigeria" | D="Akwa Ibom" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.832, G=0.685, H=0.919, I=51053.45
    L  =SUMIFS(I:I,C:C,C6347,B:B,B6347,E:E,"BCG")   <- as written in L6347  fmt #,##0
        values: L=8306029.26
[6348] A="NGA" | C="Nigeria" | D="Anambra" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.914, G=0.876, H=0.943, I=178444.1
    L  =SUMIFS(I:I,C:C,C6348,B:B,B6348,E:E,"BCG")   <- as written in L6348  fmt #,##0
        values: L=7944839.74
[6349] A="NGA" | C="Nigeria" | D="Anambra" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.903, G=0.861, H=0.936, I=174930.9
    L  =SUMIFS(I:I,C:C,C6349,B:B,B6349,E:E,"BCG")   <- as written in L6349  fmt #,##0
        values: L=7978229.28
[6350] A="NGA" | C="Nigeria" | D="Anambra" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.905, G=0.836, H=0.953, I=172099.4
    L  =SUMIFS(I:I,C:C,C6350,B:B,B6350,E:E,"BCG")   <- as written in L6350  fmt #,##0
        values: L=8026616.36
[6351] A="NGA" | C="Nigeria" | D="Anambra" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.906, G=0.844, H=0.95, I=172036.2
    L  =SUMIFS(I:I,C:C,C6351,B:B,B6351,E:E,"BCG")   <- as written in L6351  fmt #,##0
        values: L=8160523.89
[6352] A="NGA" | C="Nigeria" | D="Anambra" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.908, G=0.81, H=0.964, I=172272.2
    L  =SUMIFS(I:I,C:C,C6352,B:B,B6352,E:E,"BCG")   <- as written in L6352  fmt #,##0
        values: L=8306029.26
[6353] A="NGA" | C="Nigeria" | D="Bauchi" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2021, F=0.517, G=0.464, H=0.565, I=311492.4
    L  =SUMIFS(I:I,C:C,C6353,B:B,B6353,E:E,"BCG")   <- as written in L6353  fmt #,##0
        values: L=7944839.74
[6354] A="NGA" | C="Nigeria" | D="Bauchi" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2022, F=0.554, G=0.502, H=0.603, I=314476.1
    L  =SUMIFS(I:I,C:C,C6354,B:B,B6354,E:E,"BCG")   <- as written in L6354  fmt #,##0
        values: L=7978229.28
[6355] A="NGA" | C="Nigeria" | D="Bauchi" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2023, F=0.557, G=0.463, H=0.655, I=318239.8
    L  =SUMIFS(I:I,C:C,C6355,B:B,B6355,E:E,"BCG")   <- as written in L6355  fmt #,##0
        values: L=8026616.36
[6356] A="NGA" | C="Nigeria" | D="Bauchi" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2024, F=0.56, G=0.491, H=0.624, I=323871.5
    L  =SUMIFS(I:I,C:C,C6356,B:B,B6356,E:E,"BCG")   <- as written in L6356  fmt #,##0
        values: L=8160523.89
[6357] A="NGA" | C="Nigeria" | D="Bauchi" | E="BCG" | J="Nigeria" | K="Kgatleng"
    B,F:I  entered values: B=2025, F=0.554, G=0.437, H=0.683, I=329852.3
    L  =SUMIFS(I:I,C:C,C6357,B:B,B6357,E:E,"BCG")   <- as written in L6357  fmt #,##0
        values: L=8306029.26
[6358] A="NGA" | C="Nigeria" | D="Bayelsa" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.775, G=0.702, H=0.839, I=22934.54
    L  =SUMIFS(I:I,C:C,C6358,B:B,B6358,E:E,"BCG")   <- as written in L6358  fmt #,##0
        values: L=7944839.74
[6359] A="NGA" | C="Nigeria" | D="Bayelsa" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.791, G=0.728, H=0.849, I=20999.01
    L  =SUMIFS(I:I,C:C,C6359,B:B,B6359,E:E,"BCG")   <- as written in L6359  fmt #,##0
        values: L=7978229.28
[6360] A="NGA" | C="Nigeria" | D="Bayelsa" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.794, G=0.686, H=0.88, I=19352.44
    L  =SUMIFS(I:I,C:C,C6360,B:B,B6360,E:E,"BCG")   <- as written in L6360  fmt #,##0
        values: L=8026616.36
[6361] A="NGA" | C="Nigeria" | D="Bayelsa" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.788, G=0.666, H=0.879, I=18131.42
    L  =SUMIFS(I:I,C:C,C6361,B:B,B6361,E:E,"BCG")   <- as written in L6361  fmt #,##0
        values: L=8160523.89
[6362] A="NGA" | C="Nigeria" | D="Bayelsa" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.781, G=0.625, H=0.895, I=17051.33
    L  =SUMIFS(I:I,C:C,C6362,B:B,B6362,E:E,"BCG")   <- as written in L6362  fmt #,##0
        values: L=8306029.26
[6363] A="NGA" | C="Nigeria" | D="Benue" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.709, G=0.648, H=0.762, I=321286
    L  =SUMIFS(I:I,C:C,C6363,B:B,B6363,E:E,"BCG")   <- as written in L6363  fmt #,##0
        values: L=7944839.74
[6364] A="NGA" | C="Nigeria" | D="Benue" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.706, G=0.645, H=0.765, I=322672
    L  =SUMIFS(I:I,C:C,C6364,B:B,B6364,E:E,"BCG")   <- as written in L6364  fmt #,##0
        values: L=7978229.28
[6365] A="NGA" | C="Nigeria" | D="Benue" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.7, G=0.602, H=0.786, I=324429
    L  =SUMIFS(I:I,C:C,C6365,B:B,B6365,E:E,"BCG")   <- as written in L6365  fmt #,##0
        values: L=8026616.36
[6366] A="NGA" | C="Nigeria" | D="Benue" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.692, G=0.611, H=0.765, I=329555.4
    L  =SUMIFS(I:I,C:C,C6366,B:B,B6366,E:E,"BCG")   <- as written in L6366  fmt #,##0
        values: L=8160523.89
[6367] A="NGA" | C="Nigeria" | D="Benue" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.685, G=0.537, H=0.809, I=334583.1
    L  =SUMIFS(I:I,C:C,C6367,B:B,B6367,E:E,"BCG")   <- as written in L6367  fmt #,##0
        values: L=8306029.26
[6368] A="NGA" | C="Nigeria" | D="Borno" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.656, G=0.59, H=0.716, I=179284.9
    L  =SUMIFS(I:I,C:C,C6368,B:B,B6368,E:E,"BCG")   <- as written in L6368  fmt #,##0
        values: L=7944839.74
[6369] A="NGA" | C="Nigeria" | D="Borno" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.685, G=0.613, H=0.753, I=177169.6
    L  =SUMIFS(I:I,C:C,C6369,B:B,B6369,E:E,"BCG")   <- as written in L6369  fmt #,##0
        values: L=7978229.28
[6370] A="NGA" | C="Nigeria" | D="Borno" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.661, G=0.571, H=0.747, I=175849.4
    L  =SUMIFS(I:I,C:C,C6370,B:B,B6370,E:E,"BCG")   <- as written in L6370  fmt #,##0
        values: L=8026616.36
[6371] A="NGA" | C="Nigeria" | D="Borno" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.671, G=0.59, H=0.745, I=176573.7
    L  =SUMIFS(I:I,C:C,C6371,B:B,B6371,E:E,"BCG")   <- as written in L6371  fmt #,##0
        values: L=8160523.89
[6372] A="NGA" | C="Nigeria" | D="Borno" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.674, G=0.556, H=0.774, I=177878.8
    L  =SUMIFS(I:I,C:C,C6372,B:B,B6372,E:E,"BCG")   <- as written in L6372  fmt #,##0
        values: L=8306029.26
[6373] A="NGA" | C="Nigeria" | D="Cross River" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.936, G=0.907, H=0.959, I=63090.08
    L  =SUMIFS(I:I,C:C,C6373,B:B,B6373,E:E,"BCG")   <- as written in L6373  fmt #,##0
        values: L=7944839.74
[6374] A="NGA" | C="Nigeria" | D="Cross River" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.931, G=0.892, H=0.957, I=59604.37
    L  =SUMIFS(I:I,C:C,C6374,B:B,B6374,E:E,"BCG")   <- as written in L6374  fmt #,##0
        values: L=7978229.28
[6375] A="NGA" | C="Nigeria" | D="Cross River" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.933, G=0.889, H=0.964, I=56521.21
    L  =SUMIFS(I:I,C:C,C6375,B:B,B6375,E:E,"BCG")   <- as written in L6375  fmt #,##0
        values: L=8026616.36
[6376] A="NGA" | C="Nigeria" | D="Cross River" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.932, G=0.889, H=0.962, I=54435.58
    L  =SUMIFS(I:I,C:C,C6376,B:B,B6376,E:E,"BCG")   <- as written in L6376  fmt #,##0
        values: L=8160523.89
[6377] A="NGA" | C="Nigeria" | D="Cross River" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.932, G=0.869, H=0.968, I=52519.04
    L  =SUMIFS(I:I,C:C,C6377,B:B,B6377,E:E,"BCG")   <- as written in L6377  fmt #,##0
        values: L=8306029.26
[6378] A="NGA" | C="Nigeria" | D="Delta" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.874, G=0.833, H=0.908, I=128672.7
    L  =SUMIFS(I:I,C:C,C6378,B:B,B6378,E:E,"BCG")   <- as written in L6378  fmt #,##0
        values: L=7944839.74
[6379] A="NGA" | C="Nigeria" | D="Delta" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.885, G=0.84, H=0.917, I=123208.7
    L  =SUMIFS(I:I,C:C,C6379,B:B,B6379,E:E,"BCG")   <- as written in L6379  fmt #,##0
        values: L=7978229.28
[6380] A="NGA" | C="Nigeria" | D="Delta" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.886, G=0.817, H=0.935, I=118392.8
    L  =SUMIFS(I:I,C:C,C6380,B:B,B6380,E:E,"BCG")   <- as written in L6380  fmt #,##0
        values: L=8026616.36
[6381] A="NGA" | C="Nigeria" | D="Delta" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.883, G=0.811, H=0.931, I=115606.9
    L  =SUMIFS(I:I,C:C,C6381,B:B,B6381,E:E,"BCG")   <- as written in L6381  fmt #,##0
        values: L=8160523.89
[6382] A="NGA" | C="Nigeria" | D="Delta" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.884, G=0.788, H=0.945, I=113037.5
    L  =SUMIFS(I:I,C:C,C6382,B:B,B6382,E:E,"BCG")   <- as written in L6382  fmt #,##0
        values: L=8306029.26
[6383] A="NGA" | C="Nigeria" | D="Ebonyi" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.961, G=0.943, H=0.977, I=94330.72
    L  =SUMIFS(I:I,C:C,C6383,B:B,B6383,E:E,"BCG")   <- as written in L6383  fmt #,##0
        values: L=7944839.74
[6384] A="NGA" | C="Nigeria" | D="Ebonyi" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.962, G=0.942, H=0.976, I=92821.86
    L  =SUMIFS(I:I,C:C,C6384,B:B,B6384,E:E,"BCG")   <- as written in L6384  fmt #,##0
        values: L=7978229.28
[6385] A="NGA" | C="Nigeria" | D="Ebonyi" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.963, G=0.934, H=0.983, I=91624.44
    L  =SUMIFS(I:I,C:C,C6385,B:B,B6385,E:E,"BCG")   <- as written in L6385  fmt #,##0
        values: L=8026616.36
[6386] A="NGA" | C="Nigeria" | D="Ebonyi" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.963, G=0.936, H=0.981, I=91484.61
    L  =SUMIFS(I:I,C:C,C6386,B:B,B6386,E:E,"BCG")   <- as written in L6386  fmt #,##0
        values: L=8160523.89
[6387] A="NGA" | C="Nigeria" | D="Ebonyi" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.964, G=0.921, H=0.987, I=91391.02
    L  =SUMIFS(I:I,C:C,C6387,B:B,B6387,E:E,"BCG")   <- as written in L6387  fmt #,##0
        values: L=8306029.26
[6388] A="NGA" | C="Nigeria" | D="Edo" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2021, F=0.924, G=0.894, H=0.947, I=104439.6
    L  =SUMIFS(I:I,C:C,C6388,B:B,B6388,E:E,"BCG")   <- as written in L6388  fmt #,##0
        values: L=7944839.74
[6389] A="NGA" | C="Nigeria" | D="Edo" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2022, F=0.938, G=0.909, H=0.957, I=101534.3
    L  =SUMIFS(I:I,C:C,C6389,B:B,B6389,E:E,"BCG")   <- as written in L6389  fmt #,##0
        values: L=7978229.28
[6390] A="NGA" | C="Nigeria" | D="Edo" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2023, F=0.935, G=0.892, H=0.966, I=98855.51
    L  =SUMIFS(I:I,C:C,C6390,B:B,B6390,E:E,"BCG")   <- as written in L6390  fmt #,##0
        values: L=8026616.36
[6391] A="NGA" | C="Nigeria" | D="Edo" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2024, F=0.935, G=0.899, H=0.962, I=97312.59
    L  =SUMIFS(I:I,C:C,C6391,B:B,B6391,E:E,"BCG")   <- as written in L6391  fmt #,##0
        values: L=8160523.89
[6392] A="NGA" | C="Nigeria" | D="Edo" | E="BCG" | J="Nigeria" | K="Kweneng"
    B,F:I  entered values: B=2025, F=0.933, G=0.872, H=0.969, I=95885.28
    L  =SUMIFS(I:I,C:C,C6392,B:B,B6392,E:E,"BCG")   <- as written in L6392  fmt #,##0
        values: L=8306029.26
[6393] A="NGA" | C="Nigeria" | D="Ekiti" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.928, G=0.885, H=0.956, I=48318.42
    L  =SUMIFS(I:I,C:C,C6393,B:B,B6393,E:E,"BCG")   <- as written in L6393  fmt #,##0
        values: L=7944839.74
[6394] A="NGA" | C="Nigeria" | D="Ekiti" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.922, G=0.874, H=0.957, I=45587.56
    L  =SUMIFS(I:I,C:C,C6394,B:B,B6394,E:E,"BCG")   <- as written in L6394  fmt #,##0
        values: L=7978229.28
[6395] A="NGA" | C="Nigeria" | D="Ekiti" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.923, G=0.858, H=0.966, I=43119.23
    L  =SUMIFS(I:I,C:C,C6395,B:B,B6395,E:E,"BCG")   <- as written in L6395  fmt #,##0
        values: L=8026616.36
[6396] A="NGA" | C="Nigeria" | D="Ekiti" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.923, G=0.854, H=0.965, I=41280.53
    L  =SUMIFS(I:I,C:C,C6396,B:B,B6396,E:E,"BCG")   <- as written in L6396  fmt #,##0
        values: L=8160523.89
[6397] A="NGA" | C="Nigeria" | D="Ekiti" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.924, G=0.835, H=0.973, I=39600.82
    L  =SUMIFS(I:I,C:C,C6397,B:B,B6397,E:E,"BCG")   <- as written in L6397  fmt #,##0
        values: L=8306029.26
[6398] A="NGA" | C="Nigeria" | D="Enugu" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.851, G=0.798, H=0.893, I=119201.2
    L  =SUMIFS(I:I,C:C,C6398,B:B,B6398,E:E,"BCG")   <- as written in L6398  fmt #,##0
        values: L=7944839.74
[6399] A="NGA" | C="Nigeria" | D="Enugu" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.823, G=0.758, H=0.882, I=116936.9
    L  =SUMIFS(I:I,C:C,C6399,B:B,B6399,E:E,"BCG")   <- as written in L6399  fmt #,##0
        values: L=7978229.28
[6400] A="NGA" | C="Nigeria" | D="Enugu" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.82, G=0.711, H=0.901, I=115064.9
    L  =SUMIFS(I:I,C:C,C6400,B:B,B6400,E:E,"BCG")   <- as written in L6400  fmt #,##0
        values: L=8026616.36
[6401] A="NGA" | C="Nigeria" | D="Enugu" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.814, G=0.724, H=0.892, I=114777.4
    L  =SUMIFS(I:I,C:C,C6401,B:B,B6401,E:E,"BCG")   <- as written in L6401  fmt #,##0
        values: L=8160523.89
[6402] A="NGA" | C="Nigeria" | D="Enugu" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.813, G=0.669, H=0.915, I=114866.4
    L  =SUMIFS(I:I,C:C,C6402,B:B,B6402,E:E,"BCG")   <- as written in L6402  fmt #,##0
        values: L=8306029.26
[6403] A="NGA" | C="Nigeria" | D="FCT" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.917, G=0.886, H=0.942, I=189925
    L  =SUMIFS(I:I,C:C,C6403,B:B,B6403,E:E,"BCG")   <- as written in L6403  fmt #,##0
        values: L=7944839.74
[6404] A="NGA" | C="Nigeria" | D="FCT" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.92, G=0.89, H=0.944, I=198586.5
    L  =SUMIFS(I:I,C:C,C6404,B:B,B6404,E:E,"BCG")   <- as written in L6404  fmt #,##0
        values: L=7978229.28
[6405] A="NGA" | C="Nigeria" | D="FCT" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.922, G=0.866, H=0.957, I=207639.6
    L  =SUMIFS(I:I,C:C,C6405,B:B,B6405,E:E,"BCG")   <- as written in L6405  fmt #,##0
        values: L=8026616.36
[6406] A="NGA" | C="Nigeria" | D="FCT" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.923, G=0.879, H=0.953, I=219417.4
    L  =SUMIFS(I:I,C:C,C6406,B:B,B6406,E:E,"BCG")   <- as written in L6406  fmt #,##0
        values: L=8160523.89
[6407] A="NGA" | C="Nigeria" | D="FCT" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.923, G=0.844, H=0.967, I=231562.9
    L  =SUMIFS(I:I,C:C,C6407,B:B,B6407,E:E,"BCG")   <- as written in L6407  fmt #,##0
        values: L=8306029.26
[6408] A="NGA" | C="Nigeria" | D="Gombe" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.594, G=0.536, H=0.653, I=141102.6
    L  =SUMIFS(I:I,C:C,C6408,B:B,B6408,E:E,"BCG")   <- as written in L6408  fmt #,##0
        values: L=7944839.74
[6409] A="NGA" | C="Nigeria" | D="Gombe" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.608, G=0.55, H=0.665, I=141126.8
    L  =SUMIFS(I:I,C:C,C6409,B:B,B6409,E:E,"BCG")   <- as written in L6409  fmt #,##0
        values: L=7978229.28
[6410] A="NGA" | C="Nigeria" | D="Gombe" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.627, G=0.486, H=0.732, I=141357.7
    L  =SUMIFS(I:I,C:C,C6410,B:B,B6410,E:E,"BCG")   <- as written in L6410  fmt #,##0
        values: L=8026616.36
[6411] A="NGA" | C="Nigeria" | D="Gombe" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.63, G=0.515, H=0.73, I=143003.9
    L  =SUMIFS(I:I,C:C,C6411,B:B,B6411,E:E,"BCG")   <- as written in L6411  fmt #,##0
        values: L=8160523.89
[6412] A="NGA" | C="Nigeria" | D="Gombe" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.635, G=0.471, H=0.786, I=144885.7
    L  =SUMIFS(I:I,C:C,C6412,B:B,B6412,E:E,"BCG")   <- as written in L6412  fmt #,##0
        values: L=8306029.26
[6413] A="NGA" | C="Nigeria" | D="Imo" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.949, G=0.925, H=0.969, I=310501.8
    L  =SUMIFS(I:I,C:C,C6413,B:B,B6413,E:E,"BCG")   <- as written in L6413  fmt #,##0
        values: L=7944839.74
[6414] A="NGA" | C="Nigeria" | D="Imo" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.947, G=0.919, H=0.97, I=316540.4
    L  =SUMIFS(I:I,C:C,C6414,B:B,B6414,E:E,"BCG")   <- as written in L6414  fmt #,##0
        values: L=7978229.28
[6415] A="NGA" | C="Nigeria" | D="Imo" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.95, G=0.909, H=0.978, I=322805.3
    L  =SUMIFS(I:I,C:C,C6415,B:B,B6415,E:E,"BCG")   <- as written in L6415  fmt #,##0
        values: L=8026616.36
[6416] A="NGA" | C="Nigeria" | D="Imo" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.949, G=0.906, H=0.973, I=332422
    L  =SUMIFS(I:I,C:C,C6416,B:B,B6416,E:E,"BCG")   <- as written in L6416  fmt #,##0
        values: L=8160523.89
[6417] A="NGA" | C="Nigeria" | D="Imo" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.949, G=0.89, H=0.983, I=342716.8
    L  =SUMIFS(I:I,C:C,C6417,B:B,B6417,E:E,"BCG")   <- as written in L6417  fmt #,##0
        values: L=8306029.26
[6418] A="NGA" | C="Nigeria" | D="Jigawa" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.587, G=0.535, H=0.642, I=266477.1
    L  =SUMIFS(I:I,C:C,C6418,B:B,B6418,E:E,"BCG")   <- as written in L6418  fmt #,##0
        values: L=7944839.74
[6419] A="NGA" | C="Nigeria" | D="Jigawa" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.602, G=0.552, H=0.662, I=270423.3
    L  =SUMIFS(I:I,C:C,C6419,B:B,B6419,E:E,"BCG")   <- as written in L6419  fmt #,##0
        values: L=7978229.28
[6420] A="NGA" | C="Nigeria" | D="Jigawa" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.599, G=0.482, H=0.706, I=274925.3
    L  =SUMIFS(I:I,C:C,C6420,B:B,B6420,E:E,"BCG")   <- as written in L6420  fmt #,##0
        values: L=8026616.36
[6421] A="NGA" | C="Nigeria" | D="Jigawa" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.599, G=0.525, H=0.675, I=280787.2
    L  =SUMIFS(I:I,C:C,C6421,B:B,B6421,E:E,"BCG")   <- as written in L6421  fmt #,##0
        values: L=8160523.89
[6422] A="NGA" | C="Nigeria" | D="Jigawa" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.593, G=0.447, H=0.725, I=287095.3
    L  =SUMIFS(I:I,C:C,C6422,B:B,B6422,E:E,"BCG")   <- as written in L6422  fmt #,##0
        values: L=8306029.26
[6423] A="NGA" | C="Nigeria" | D="Kaduna" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2021, F=0.64, G=0.587, H=0.689, I=434803.8
    L  =SUMIFS(I:I,C:C,C6423,B:B,B6423,E:E,"BCG")   <- as written in L6423  fmt #,##0
        values: L=7944839.74
[6424] A="NGA" | C="Nigeria" | D="Kaduna" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2022, F=0.614, G=0.564, H=0.666, I=436546.9
    L  =SUMIFS(I:I,C:C,C6424,B:B,B6424,E:E,"BCG")   <- as written in L6424  fmt #,##0
        values: L=7978229.28
[6425] A="NGA" | C="Nigeria" | D="Kaduna" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2023, F=0.609, G=0.516, H=0.705, I=438454.8
    L  =SUMIFS(I:I,C:C,C6425,B:B,B6425,E:E,"BCG")   <- as written in L6425  fmt #,##0
        values: L=8026616.36
[6426] A="NGA" | C="Nigeria" | D="Kaduna" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2024, F=0.576, G=0.515, H=0.636, I=444184.2
    L  =SUMIFS(I:I,C:C,C6426,B:B,B6426,E:E,"BCG")   <- as written in L6426  fmt #,##0
        values: L=8160523.89
[6427] A="NGA" | C="Nigeria" | D="Kaduna" | E="BCG" | J="Nigeria" | K="Lobatse"
    B,F:I  entered values: B=2025, F=0.609, G=0.469, H=0.733, I=450356.5
    L  =SUMIFS(I:I,C:C,C6427,B:B,B6427,E:E,"BCG")   <- as written in L6427  fmt #,##0
        values: L=8306029.26
[6428] A="NGA" | C="Nigeria" | D="Kano" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.567, G=0.516, H=0.625, I=733996
    L  =SUMIFS(I:I,C:C,C6428,B:B,B6428,E:E,"BCG")   <- as written in L6428  fmt #,##0
        values: L=7944839.74
[6429] A="NGA" | C="Nigeria" | D="Kano" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.578, G=0.524, H=0.634, I=740857.9
    L  =SUMIFS(I:I,C:C,C6429,B:B,B6429,E:E,"BCG")   <- as written in L6429  fmt #,##0
        values: L=7978229.28
[6430] A="NGA" | C="Nigeria" | D="Kano" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.579, G=0.444, H=0.7, I=748664.4
    L  =SUMIFS(I:I,C:C,C6430,B:B,B6430,E:E,"BCG")   <- as written in L6430  fmt #,##0
        values: L=8026616.36
[6431] A="NGA" | C="Nigeria" | D="Kano" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.583, G=0.524, H=0.65, I=764834.2
    L  =SUMIFS(I:I,C:C,C6431,B:B,B6431,E:E,"BCG")   <- as written in L6431  fmt #,##0
        values: L=8160523.89
[6432] A="NGA" | C="Nigeria" | D="Kano" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.588, G=0.421, H=0.74, I=782618.1
    L  =SUMIFS(I:I,C:C,C6432,B:B,B6432,E:E,"BCG")   <- as written in L6432  fmt #,##0
        values: L=8306029.26
[6433] A="NGA" | C="Nigeria" | D="Katsina" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.53, G=0.477, H=0.586, I=465557.2
    L  =SUMIFS(I:I,C:C,C6433,B:B,B6433,E:E,"BCG")   <- as written in L6433  fmt #,##0
        values: L=7944839.74
[6434] A="NGA" | C="Nigeria" | D="Katsina" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.561, G=0.504, H=0.615, I=473527.9
    L  =SUMIFS(I:I,C:C,C6434,B:B,B6434,E:E,"BCG")   <- as written in L6434  fmt #,##0
        values: L=7978229.28
[6435] A="NGA" | C="Nigeria" | D="Katsina" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.56, G=0.45, H=0.662, I=482216
    L  =SUMIFS(I:I,C:C,C6435,B:B,B6435,E:E,"BCG")   <- as written in L6435  fmt #,##0
        values: L=8026616.36
[6436] A="NGA" | C="Nigeria" | D="Katsina" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.503, G=0.436, H=0.574, I=493812.4
    L  =SUMIFS(I:I,C:C,C6436,B:B,B6436,E:E,"BCG")   <- as written in L6436  fmt #,##0
        values: L=8160523.89
[6437] A="NGA" | C="Nigeria" | D="Katsina" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.532, G=0.38, H=0.678, I=505984.1
    L  =SUMIFS(I:I,C:C,C6437,B:B,B6437,E:E,"BCG")   <- as written in L6437  fmt #,##0
        values: L=8306029.26
[6438] A="NGA" | C="Nigeria" | D="Kebbi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.367, G=0.302, H=0.431, I=218575.8
    L  =SUMIFS(I:I,C:C,C6438,B:B,B6438,E:E,"BCG")   <- as written in L6438  fmt #,##0
        values: L=7944839.74
[6439] A="NGA" | C="Nigeria" | D="Kebbi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.332, G=0.273, H=0.388, I=220035
    L  =SUMIFS(I:I,C:C,C6439,B:B,B6439,E:E,"BCG")   <- as written in L6439  fmt #,##0
        values: L=7978229.28
[6440] A="NGA" | C="Nigeria" | D="Kebbi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.326, G=0.241, H=0.427, I=221828.6
    L  =SUMIFS(I:I,C:C,C6440,B:B,B6440,E:E,"BCG")   <- as written in L6440  fmt #,##0
        values: L=8026616.36
[6441] A="NGA" | C="Nigeria" | D="Kebbi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.32, G=0.249, H=0.395, I=224836.2
    L  =SUMIFS(I:I,C:C,C6441,B:B,B6441,E:E,"BCG")   <- as written in L6441  fmt #,##0
        values: L=8160523.89
[6442] A="NGA" | C="Nigeria" | D="Kebbi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.295, G=0.18, H=0.426, I=228070.8
    L  =SUMIFS(I:I,C:C,C6442,B:B,B6442,E:E,"BCG")   <- as written in L6442  fmt #,##0
        values: L=8306029.26
[6443] A="NGA" | C="Nigeria" | D="Kogi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.542, G=0.475, H=0.603, I=80617.06
    L  =SUMIFS(I:I,C:C,C6443,B:B,B6443,E:E,"BCG")   <- as written in L6443  fmt #,##0
        values: L=7944839.74
[6444] A="NGA" | C="Nigeria" | D="Kogi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.469, G=0.393, H=0.544, I=77062.46
    L  =SUMIFS(I:I,C:C,C6444,B:B,B6444,E:E,"BCG")   <- as written in L6444  fmt #,##0
        values: L=7978229.28
[6445] A="NGA" | C="Nigeria" | D="Kogi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.473, G=0.355, H=0.593, I=73973.58
    L  =SUMIFS(I:I,C:C,C6445,B:B,B6445,E:E,"BCG")   <- as written in L6445  fmt #,##0
        values: L=8026616.36
[6446] A="NGA" | C="Nigeria" | D="Kogi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.465, G=0.358, H=0.569, I=72049.36
    L  =SUMIFS(I:I,C:C,C6446,B:B,B6446,E:E,"BCG")   <- as written in L6446  fmt #,##0
        values: L=8160523.89
[6447] A="NGA" | C="Nigeria" | D="Kogi" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.466, G=0.315, H=0.62, I=70250.18
    L  =SUMIFS(I:I,C:C,C6447,B:B,B6447,E:E,"BCG")   <- as written in L6447  fmt #,##0
        values: L=8306029.26
[6448] A="NGA" | C="Nigeria" | D="Kwara" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.574, G=0.502, H=0.629, I=98872.51
    L  =SUMIFS(I:I,C:C,C6448,B:B,B6448,E:E,"BCG")   <- as written in L6448  fmt #,##0
        values: L=7944839.74
[6449] A="NGA" | C="Nigeria" | D="Kwara" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.541, G=0.475, H=0.607, I=96203.75
    L  =SUMIFS(I:I,C:C,C6449,B:B,B6449,E:E,"BCG")   <- as written in L6449  fmt #,##0
        values: L=7978229.28
[6450] A="NGA" | C="Nigeria" | D="Kwara" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.539, G=0.424, H=0.637, I=93569.65
    L  =SUMIFS(I:I,C:C,C6450,B:B,B6450,E:E,"BCG")   <- as written in L6450  fmt #,##0
        values: L=8026616.36
[6451] A="NGA" | C="Nigeria" | D="Kwara" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.54, G=0.425, H=0.635, I=91975.13
    L  =SUMIFS(I:I,C:C,C6451,B:B,B6451,E:E,"BCG")   <- as written in L6451  fmt #,##0
        values: L=8160523.89
[6452] A="NGA" | C="Nigeria" | D="Kwara" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.519, G=0.352, H=0.666, I=90428.08
    L  =SUMIFS(I:I,C:C,C6452,B:B,B6452,E:E,"BCG")   <- as written in L6452  fmt #,##0
        values: L=8306029.26
[6453] A="NGA" | C="Nigeria" | D="Lagos" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.955, G=0.929, H=0.972, I=133148.9
    L  =SUMIFS(I:I,C:C,C6453,B:B,B6453,E:E,"BCG")   <- as written in L6453  fmt #,##0
        values: L=7944839.74
[6454] A="NGA" | C="Nigeria" | D="Lagos" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.956, G=0.931, H=0.974, I=125386.2
    L  =SUMIFS(I:I,C:C,C6454,B:B,B6454,E:E,"BCG")   <- as written in L6454  fmt #,##0
        values: L=7978229.28
[6455] A="NGA" | C="Nigeria" | D="Lagos" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.955, G=0.918, H=0.98, I=118569.2
    L  =SUMIFS(I:I,C:C,C6455,B:B,B6455,E:E,"BCG")   <- as written in L6455  fmt #,##0
        values: L=8026616.36
[6456] A="NGA" | C="Nigeria" | D="Lagos" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.955, G=0.921, H=0.976, I=113869.6
    L  =SUMIFS(I:I,C:C,C6456,B:B,B6456,E:E,"BCG")   <- as written in L6456  fmt #,##0
        values: L=8160523.89
[6457] A="NGA" | C="Nigeria" | D="Lagos" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.953, G=0.896, H=0.983, I=109678.4
    L  =SUMIFS(I:I,C:C,C6457,B:B,B6457,E:E,"BCG")   <- as written in L6457  fmt #,##0
        values: L=8306029.26
[6458] A="NGA" | C="Nigeria" | D="Nasarawa" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2021, F=0.77, G=0.719, H=0.817, I=212073.3
    L  =SUMIFS(I:I,C:C,C6458,B:B,B6458,E:E,"BCG")   <- as written in L6458  fmt #,##0
        values: L=7944839.74
[6459] A="NGA" | C="Nigeria" | D="Nasarawa" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2022, F=0.776, G=0.724, H=0.818, I=216623.1
    L  =SUMIFS(I:I,C:C,C6459,B:B,B6459,E:E,"BCG")   <- as written in L6459  fmt #,##0
        values: L=7978229.28
[6460] A="NGA" | C="Nigeria" | D="Nasarawa" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2023, F=0.777, G=0.684, H=0.854, I=221048.7
    L  =SUMIFS(I:I,C:C,C6460,B:B,B6460,E:E,"BCG")   <- as written in L6460  fmt #,##0
        values: L=8026616.36
[6461] A="NGA" | C="Nigeria" | D="Nasarawa" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2024, F=0.776, G=0.699, H=0.831, I=227892.9
    L  =SUMIFS(I:I,C:C,C6461,B:B,B6461,E:E,"BCG")   <- as written in L6461  fmt #,##0
        values: L=8160523.89
[6462] A="NGA" | C="Nigeria" | D="Nasarawa" | E="BCG" | J="Nigeria" | K="North-East"
    B,F:I  entered values: B=2025, F=0.77, G=0.654, H=0.872, I=234787.8
    L  =SUMIFS(I:I,C:C,C6462,B:B,B6462,E:E,"BCG")   <- as written in L6462  fmt #,##0
        values: L=8306029.26
[6463] A="NGA" | C="Nigeria" | D="Niger" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.481, G=0.432, H=0.531, I=461114
    L  =SUMIFS(I:I,C:C,C6463,B:B,B6463,E:E,"BCG")   <- as written in L6463  fmt #,##0
        values: L=7944839.74
[6464] A="NGA" | C="Nigeria" | D="Niger" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.472, G=0.421, H=0.525, I=471785.5
    L  =SUMIFS(I:I,C:C,C6464,B:B,B6464,E:E,"BCG")   <- as written in L6464  fmt #,##0
        values: L=7978229.28
[6465] A="NGA" | C="Nigeria" | D="Niger" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.474, G=0.381, H=0.566, I=482257
    L  =SUMIFS(I:I,C:C,C6465,B:B,B6465,E:E,"BCG")   <- as written in L6465  fmt #,##0
        values: L=8026616.36
[6466] A="NGA" | C="Nigeria" | D="Niger" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.448, G=0.372, H=0.527, I=497630.8
    L  =SUMIFS(I:I,C:C,C6466,B:B,B6466,E:E,"BCG")   <- as written in L6466  fmt #,##0
        values: L=8160523.89
[6467] A="NGA" | C="Nigeria" | D="Niger" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.439, G=0.32, H=0.559, I=513413.8
    L  =SUMIFS(I:I,C:C,C6467,B:B,B6467,E:E,"BCG")   <- as written in L6467  fmt #,##0
        values: L=8306029.26
[6468] A="NGA" | C:D="Nigeria" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:H  entered values: B=2021, F=0.698, G=0.647, H=0.745
    L  =SUMIFS(I:I,C:C,C6468,B:B,B6468,E:E,"BCG")   <- as written in L6468  fmt #,##0
        values: L=7944839.74
    I  EMPTY (no value, no formula)
[6469] A="NGA" | C:D="Nigeria" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:H  entered values: B=2022, F=0.695, G=0.642, H=0.743
    L  =SUMIFS(I:I,C:C,C6469,B:B,B6469,E:E,"BCG")   <- as written in L6469  fmt #,##0
        values: L=7978229.28
    I  EMPTY (no value, no formula)
[6470] A="NGA" | C:D="Nigeria" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:H  entered values: B=2023, F=0.692, G=0.621, H=0.747
    L  =SUMIFS(I:I,C:C,C6470,B:B,B6470,E:E,"BCG")   <- as written in L6470  fmt #,##0
        values: L=8026616.36
    I  EMPTY (no value, no formula)
[6471] A="NGA" | C:D="Nigeria" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:H  entered values: B=2024, F=0.686, G=0.604, H=0.748
    L  =SUMIFS(I:I,C:C,C6471,B:B,B6471,E:E,"BCG")   <- as written in L6471  fmt #,##0
        values: L=8160523.89
    I  EMPTY (no value, no formula)
[6472] A="NGA" | C:D="Nigeria" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:H  entered values: B=2025, F=0.686, G=0.601, H=0.763
    L  =SUMIFS(I:I,C:C,C6472,B:B,B6472,E:E,"BCG")   <- as written in L6472  fmt #,##0
        values: L=8306029.26
    I  EMPTY (no value, no formula)
[6473] A="NGA" | C="Nigeria" | D="Ogun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.778, G=0.719, H=0.828, I=405142.1
    L  =SUMIFS(I:I,C:C,C6473,B:B,B6473,E:E,"BCG")   <- as written in L6473  fmt #,##0
        values: L=7944839.74
[6474] A="NGA" | C="Nigeria" | D="Ogun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.802, G=0.746, H=0.848, I=415524.6
    L  =SUMIFS(I:I,C:C,C6474,B:B,B6474,E:E,"BCG")   <- as written in L6474  fmt #,##0
        values: L=7978229.28
[6475] A="NGA" | C="Nigeria" | D="Ogun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.805, G=0.713, H=0.879, I=426130.5
    L  =SUMIFS(I:I,C:C,C6475,B:B,B6475,E:E,"BCG")   <- as written in L6475  fmt #,##0
        values: L=8026616.36
[6476] A="NGA" | C="Nigeria" | D="Ogun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.808, G=0.745, H=0.866, I=441875.9
    L  =SUMIFS(I:I,C:C,C6476,B:B,B6476,E:E,"BCG")   <- as written in L6476  fmt #,##0
        values: L=8160523.89
[6477] A="NGA" | C="Nigeria" | D="Ogun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.811, G=0.682, H=0.904, I=457287.9
    L  =SUMIFS(I:I,C:C,C6477,B:B,B6477,E:E,"BCG")   <- as written in L6477  fmt #,##0
        values: L=8306029.26
[6478] A="NGA" | C="Nigeria" | D="Ondo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.762, G=0.693, H=0.821, I=101357.4
    L  =SUMIFS(I:I,C:C,C6478,B:B,B6478,E:E,"BCG")   <- as written in L6478  fmt #,##0
        values: L=7944839.74
[6479] A="NGA" | C="Nigeria" | D="Ondo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.758, G=0.679, H=0.82, I=98571.96
    L  =SUMIFS(I:I,C:C,C6479,B:B,B6479,E:E,"BCG")   <- as written in L6479  fmt #,##0
        values: L=7978229.28
[6480] A="NGA" | C="Nigeria" | D="Ondo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.765, G=0.646, H=0.858, I=95957.11
    L  =SUMIFS(I:I,C:C,C6480,B:B,B6480,E:E,"BCG")   <- as written in L6480  fmt #,##0
        values: L=8026616.36
[6481] A="NGA" | C="Nigeria" | D="Ondo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.764, G=0.644, H=0.85, I=94504.27
    L  =SUMIFS(I:I,C:C,C6481,B:B,B6481,E:E,"BCG")   <- as written in L6481  fmt #,##0
        values: L=8160523.89
[6482] A="NGA" | C="Nigeria" | D="Ondo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.76, G=0.615, H=0.875, I=93064.51
    L  =SUMIFS(I:I,C:C,C6482,B:B,B6482,E:E,"BCG")   <- as written in L6482  fmt #,##0
        values: L=8306029.26
[6483] A="NGA" | C="Nigeria" | D="Osun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.897, G=0.85, H=0.934, I=118485.6
    L  =SUMIFS(I:I,C:C,C6483,B:B,B6483,E:E,"BCG")   <- as written in L6483  fmt #,##0
        values: L=7944839.74
[6484] A="NGA" | C="Nigeria" | D="Osun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.892, G=0.839, H=0.931, I=115508
    L  =SUMIFS(I:I,C:C,C6484,B:B,B6484,E:E,"BCG")   <- as written in L6484  fmt #,##0
        values: L=7978229.28
[6485] A="NGA" | C="Nigeria" | D="Osun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.893, G=0.825, H=0.948, I=112810
    L  =SUMIFS(I:I,C:C,C6485,B:B,B6485,E:E,"BCG")   <- as written in L6485  fmt #,##0
        values: L=8026616.36
[6486] A="NGA" | C="Nigeria" | D="Osun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.895, G=0.829, H=0.943, I=111546.5
    L  =SUMIFS(I:I,C:C,C6486,B:B,B6486,E:E,"BCG")   <- as written in L6486  fmt #,##0
        values: L=8160523.89
[6487] A="NGA" | C="Nigeria" | D="Osun" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.896, G=0.797, H=0.957, I=110390.2
    L  =SUMIFS(I:I,C:C,C6487,B:B,B6487,E:E,"BCG")   <- as written in L6487  fmt #,##0
        values: L=8306029.26
[6488] A="NGA" | C="Nigeria" | D="Oyo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.735, G=0.682, H=0.786, I=178119.2
    L  =SUMIFS(I:I,C:C,C6488,B:B,B6488,E:E,"BCG")   <- as written in L6488  fmt #,##0
        values: L=7944839.74
[6489] A="NGA" | C="Nigeria" | D="Oyo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.714, G=0.659, H=0.768, I=170402.5
    L  =SUMIFS(I:I,C:C,C6489,B:B,B6489,E:E,"BCG")   <- as written in L6489  fmt #,##0
        values: L=7978229.28
[6490] A="NGA" | C="Nigeria" | D="Oyo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.712, G=0.612, H=0.8, I=163195.7
    L  =SUMIFS(I:I,C:C,C6490,B:B,B6490,E:E,"BCG")   <- as written in L6490  fmt #,##0
        values: L=8026616.36
[6491] A="NGA" | C="Nigeria" | D="Oyo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.709, G=0.625, H=0.794, I=158541.4
    L  =SUMIFS(I:I,C:C,C6491,B:B,B6491,E:E,"BCG")   <- as written in L6491  fmt #,##0
        values: L=8160523.89
[6492] A="NGA" | C="Nigeria" | D="Oyo" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.709, G=0.569, H=0.823, I=154254.1
    L  =SUMIFS(I:I,C:C,C6492,B:B,B6492,E:E,"BCG")   <- as written in L6492  fmt #,##0
        values: L=8306029.26
[6493] A="NGA" | C="Nigeria" | D="Plateau" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2021, F=0.707, G=0.643, H=0.762, I=411709.2
    L  =SUMIFS(I:I,C:C,C6493,B:B,B6493,E:E,"BCG")   <- as written in L6493  fmt #,##0
        values: L=7944839.74
[6494] A="NGA" | C="Nigeria" | D="Plateau" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2022, F=0.681, G=0.619, H=0.738, I=423743.1
    L  =SUMIFS(I:I,C:C,C6494,B:B,B6494,E:E,"BCG")   <- as written in L6494  fmt #,##0
        values: L=7978229.28
[6495] A="NGA" | C="Nigeria" | D="Plateau" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2023, F=0.662, G=0.54, H=0.755, I=436388.1
    L  =SUMIFS(I:I,C:C,C6495,B:B,B6495,E:E,"BCG")   <- as written in L6495  fmt #,##0
        values: L=8026616.36
[6496] A="NGA" | C="Nigeria" | D="Plateau" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2024, F=0.673, G=0.587, H=0.743, I=455745.4
    L  =SUMIFS(I:I,C:C,C6496,B:B,B6496,E:E,"BCG")   <- as written in L6496  fmt #,##0
        values: L=8160523.89
[6497] A="NGA" | C="Nigeria" | D="Plateau" | E="BCG" | J="Nigeria" | K="North-West"
    B,F:I  entered values: B=2025, F=0.664, G=0.512, H=0.792, I=476120.5
    L  =SUMIFS(I:I,C:C,C6497,B:B,B6497,E:E,"BCG")   <- as written in L6497  fmt #,##0
        values: L=8306029.26
[6498] A="NGA" | C="Nigeria" | D="Rivers" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2021, F=0.834, G=0.779, H=0.88, I=94154.83
    L  =SUMIFS(I:I,C:C,C6498,B:B,B6498,E:E,"BCG")   <- as written in L6498  fmt #,##0
        values: L=7944839.74
[6499] A="NGA" | C="Nigeria" | D="Rivers" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2022, F=0.807, G=0.747, H=0.858, I=89104
    L  =SUMIFS(I:I,C:C,C6499,B:B,B6499,E:E,"BCG")   <- as written in L6499  fmt #,##0
        values: L=7978229.28
[6500] A="NGA" | C="Nigeria" | D="Rivers" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2023, F=0.803, G=0.686, H=0.898, I=84614.76
    L  =SUMIFS(I:I,C:C,C6500,B:B,B6500,E:E,"BCG")   <- as written in L6500  fmt #,##0
        values: L=8026616.36
[6501] A="NGA" | C="Nigeria" | D="Rivers" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2024, F=0.801, G=0.69, H=0.88, I=81493.77
    L  =SUMIFS(I:I,C:C,C6501,B:B,B6501,E:E,"BCG")   <- as written in L6501  fmt #,##0
        values: L=8160523.89
[6502] A="NGA" | C="Nigeria" | D="Rivers" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2025, F=0.797, G=0.63, H=0.905, I=78669.15
    L  =SUMIFS(I:I,C:C,C6502,B:B,B6502,E:E,"BCG")   <- as written in L6502  fmt #,##0
        values: L=8306029.26
[6503] A="NGA" | C="Nigeria" | D="Sokoto" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2021, F=0.221, G=0.166, H=0.273, I=316759.6
    L  =SUMIFS(I:I,C:C,C6503,B:B,B6503,E:E,"BCG")   <- as written in L6503  fmt #,##0
        values: L=7944839.74
[6504] A="NGA" | C="Nigeria" | D="Sokoto" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2022, F=0.196, G=0.154, H=0.243, I=323597.4
    L  =SUMIFS(I:I,C:C,C6504,B:B,B6504,E:E,"BCG")   <- as written in L6504  fmt #,##0
        values: L=7978229.28
[6505] A="NGA" | C="Nigeria" | D="Sokoto" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2023, F=0.189, G=0.123, H=0.268, I=330722.1
    L  =SUMIFS(I:I,C:C,C6505,B:B,B6505,E:E,"BCG")   <- as written in L6505  fmt #,##0
        values: L=8026616.36
[6506] A="NGA" | C="Nigeria" | D="Sokoto" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2024, F=0.173, G=0.124, H=0.225, I=339837.9
    L  =SUMIFS(I:I,C:C,C6506,B:B,B6506,E:E,"BCG")   <- as written in L6506  fmt #,##0
        values: L=8160523.89
[6507] A="NGA" | C="Nigeria" | D="Sokoto" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2025, F=0.174, G=0.091, H=0.295, I=349349.2
    L  =SUMIFS(I:I,C:C,C6507,B:B,B6507,E:E,"BCG")   <- as written in L6507  fmt #,##0
        values: L=8306029.26
[6508] A="NGA" | C="Nigeria" | D="Taraba" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2021, F=0.611, G=0.56, H=0.667, I=323764.4
    L  =SUMIFS(I:I,C:C,C6508,B:B,B6508,E:E,"BCG")   <- as written in L6508  fmt #,##0
        values: L=7944839.74
[6509] A="NGA" | C="Nigeria" | D="Taraba" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2022, F=0.618, G=0.556, H=0.682, I=334703.4
    L  =SUMIFS(I:I,C:C,C6509,B:B,B6509,E:E,"BCG")   <- as written in L6509  fmt #,##0
        values: L=7978229.28
[6510] A="NGA" | C="Nigeria" | D="Taraba" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2023, F=0.612, G=0.51, H=0.71, I=345888.6
    L  =SUMIFS(I:I,C:C,C6510,B:B,B6510,E:E,"BCG")   <- as written in L6510  fmt #,##0
        values: L=8026616.36
[6511] A="NGA" | C="Nigeria" | D="Taraba" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2024, F=0.619, G=0.521, H=0.711, I=360701.2
    L  =SUMIFS(I:I,C:C,C6511,B:B,B6511,E:E,"BCG")   <- as written in L6511  fmt #,##0
        values: L=8160523.89
[6512] A="NGA" | C="Nigeria" | D="Taraba" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2025, F=0.623, G=0.495, H=0.751, I=375594.5
    L  =SUMIFS(I:I,C:C,C6512,B:B,B6512,E:E,"BCG")   <- as written in L6512  fmt #,##0
        values: L=8306029.26
[6513] A="NGA" | C="Nigeria" | D="Yobe" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2021, F=0.721, G=0.675, H=0.767, I=181668.7
    L  =SUMIFS(I:I,C:C,C6513,B:B,B6513,E:E,"BCG")   <- as written in L6513  fmt #,##0
        values: L=7944839.74
[6514] A="NGA" | C="Nigeria" | D="Yobe" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2022, F=0.752, G=0.701, H=0.796, I=185405.8
    L  =SUMIFS(I:I,C:C,C6514,B:B,B6514,E:E,"BCG")   <- as written in L6514  fmt #,##0
        values: L=7978229.28
[6515] A="NGA" | C="Nigeria" | D="Yobe" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2023, F=0.738, G=0.655, H=0.814, I=189659.3
    L  =SUMIFS(I:I,C:C,C6515,B:B,B6515,E:E,"BCG")   <- as written in L6515  fmt #,##0
        values: L=8026616.36
[6516] A="NGA" | C="Nigeria" | D="Yobe" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2024, F=0.746, G=0.675, H=0.811, I=195643.4
    L  =SUMIFS(I:I,C:C,C6516,B:B,B6516,E:E,"BCG")   <- as written in L6516  fmt #,##0
        values: L=8160523.89
[6517] A="NGA" | C="Nigeria" | D="Yobe" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2025, F=0.755, G=0.645, H=0.852, I=202118.4
    L  =SUMIFS(I:I,C:C,C6517,B:B,B6517,E:E,"BCG")   <- as written in L6517  fmt #,##0
        values: L=8306029.26
[6518] A="NGA" | C="Nigeria" | D="Zamfara" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2021, F=0.322, G=0.262, H=0.389, I=170542.1
    L  =SUMIFS(I:I,C:C,C6518,B:B,B6518,E:E,"BCG")   <- as written in L6518  fmt #,##0
        values: L=7944839.74
[6519] A="NGA" | C="Nigeria" | D="Zamfara" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2022, F=0.295, G=0.234, H=0.362, I=169273.4
    L  =SUMIFS(I:I,C:C,C6519,B:B,B6519,E:E,"BCG")   <- as written in L6519  fmt #,##0
        values: L=7978229.28
[6520] A="NGA" | C="Nigeria" | D="Zamfara" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2023, F=0.295, G=0.198, H=0.395, I=168532.9
    L  =SUMIFS(I:I,C:C,C6520,B:B,B6520,E:E,"BCG")   <- as written in L6520  fmt #,##0
        values: L=8026616.36
[6521] A="NGA" | C="Nigeria" | D="Zamfara" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2024, F=0.211, G=0.162, H=0.262, I=169337.1
    L  =SUMIFS(I:I,C:C,C6521,B:B,B6521,E:E,"BCG")   <- as written in L6521  fmt #,##0
        values: L=8160523.89
[6522] A="NGA" | C="Nigeria" | D="Zamfara" | E="BCG" | J="Nigeria" | K="Orapa"
    B,F:I  entered values: B=2025, F=0.22, G=0.128, H=0.355, I=170361.9
    L  =SUMIFS(I:I,C:C,C6522,B:B,B6522,E:E,"BCG")   <- as written in L6522  fmt #,##0
        values: L=8306029.26
[7543] A="SEN" | C="Senegal" | D="Dakar" | E="BCG" | J="Senegal" | K="Gitega" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.951, G=0.914, H=0.974, I=115886.5
    L  =SUMIFS(I:I,C:C,C7543,B:B,B7543,E:E,"BCG")   <- as written in L7543  fmt #,##0
        values: L=528232.49
[7544] A="SEN" | C="Senegal" | D="Dakar" | E="BCG" | J="Senegal" | K="Gitega" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.936, G=0.891, H=0.965, I=116907.1
    L  =SUMIFS(I:I,C:C,C7544,B:B,B7544,E:E,"BCG")   <- as written in L7544  fmt #,##0
        values: L=535892
[7545] A="SEN" | C="Senegal" | D="Dakar" | E="BCG" | J="Senegal" | K="Gitega" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.935, G=0.857, H=0.977, I=118132.4
    L  =SUMIFS(I:I,C:C,C7545,B:B,B7545,E:E,"BCG")   <- as written in L7545  fmt #,##0
        values: L=544303.35
[7546] A="SEN" | C="Senegal" | D="Dakar" | E="BCG" | J="Senegal" | K="Gitega" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.945, G=0.86, H=0.985, I=120576.7
    L  =SUMIFS(I:I,C:C,C7546,B:B,B7546,E:E,"BCG")   <- as written in L7546  fmt #,##0
        values: L=558028.19
[7547] A="SEN" | C="Senegal" | D="Dakar" | E="BCG" | J="Senegal" | K="Gitega" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.949, G=0.859, H=0.989, I=123686.9
    L  =SUMIFS(I:I,C:C,C7547,B:B,B7547,E:E,"BCG")   <- as written in L7547  fmt #,##0
        values: L=572422.47
[7548] A="SEN" | C="Senegal" | D="Diourbel" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.92, G=0.883, H=0.947, I=61044.9
    L  =SUMIFS(I:I,C:C,C7548,B:B,B7548,E:E,"BCG")   <- as written in L7548  fmt #,##0
        values: L=528232.49
[7549] A="SEN" | C="Senegal" | D="Diourbel" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.924, G=0.883, H=0.95, I=62190.17
    L  =SUMIFS(I:I,C:C,C7549,B:B,B7549,E:E,"BCG")   <- as written in L7549  fmt #,##0
        values: L=535892
[7550] A="SEN" | C="Senegal" | D="Diourbel" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.918, G=0.838, H=0.966, I=63448.86
    L  =SUMIFS(I:I,C:C,C7550,B:B,B7550,E:E,"BCG")   <- as written in L7550  fmt #,##0
        values: L=544303.35
[7551] A="SEN" | C="Senegal" | D="Diourbel" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.927, G=0.837, H=0.978, I=65351.61
    L  =SUMIFS(I:I,C:C,C7551,B:B,B7551,E:E,"BCG")   <- as written in L7551  fmt #,##0
        values: L=558028.19
[7552] A="SEN" | C="Senegal" | D="Diourbel" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.93, G=0.828, H=0.981, I=67037.36
    L  =SUMIFS(I:I,C:C,C7552,B:B,B7552,E:E,"BCG")   <- as written in L7552  fmt #,##0
        values: L=572422.47
[7553] A="SEN" | C="Senegal" | D="Fatick" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.95, G=0.924, H=0.969, I=26562.8
    L  =SUMIFS(I:I,C:C,C7553,B:B,B7553,E:E,"BCG")   <- as written in L7553  fmt #,##0
        values: L=528232.49
[7554] A="SEN" | C="Senegal" | D="Fatick" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.95, G=0.924, H=0.97, I=26801.61
    L  =SUMIFS(I:I,C:C,C7554,B:B,B7554,E:E,"BCG")   <- as written in L7554  fmt #,##0
        values: L=535892
[7555] A="SEN" | C="Senegal" | D="Fatick" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.943, G=0.89, H=0.975, I=27065.47
    L  =SUMIFS(I:I,C:C,C7555,B:B,B7555,E:E,"BCG")   <- as written in L7555  fmt #,##0
        values: L=544303.35
[7556] A="SEN" | C="Senegal" | D="Fatick" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.949, G=0.887, H=0.983, I=27579.99
    L  =SUMIFS(I:I,C:C,C7556,B:B,B7556,E:E,"BCG")   <- as written in L7556  fmt #,##0
        values: L=558028.19
[7557] A="SEN" | C="Senegal" | D="Fatick" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.949, G=0.877, H=0.986, I=28291.42
    L  =SUMIFS(I:I,C:C,C7557,B:B,B7557,E:E,"BCG")   <- as written in L7557  fmt #,##0
        values: L=572422.47
[7558] A="SEN" | C="Senegal" | D="Kaffrine" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.923, G=0.894, H=0.945, I=23493.87
    L  =SUMIFS(I:I,C:C,C7558,B:B,B7558,E:E,"BCG")   <- as written in L7558  fmt #,##0
        values: L=528232.49
[7559] A="SEN" | C="Senegal" | D="Kaffrine" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.934, G=0.908, H=0.953, I=23972.94
    L  =SUMIFS(I:I,C:C,C7559,B:B,B7559,E:E,"BCG")   <- as written in L7559  fmt #,##0
        values: L=535892
[7560] A="SEN" | C="Senegal" | D="Kaffrine" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.927, G=0.866, H=0.965, I=24481.61
    L  =SUMIFS(I:I,C:C,C7560,B:B,B7560,E:E,"BCG")   <- as written in L7560  fmt #,##0
        values: L=544303.35
[7561] A="SEN" | C="Senegal" | D="Kaffrine" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.933, G=0.866, H=0.975, I=25223.35
    L  =SUMIFS(I:I,C:C,C7561,B:B,B7561,E:E,"BCG")   <- as written in L7561  fmt #,##0
        values: L=558028.19
[7562] A="SEN" | C="Senegal" | D="Kaffrine" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.933, G=0.831, H=0.979, I=25873.98
    L  =SUMIFS(I:I,C:C,C7562,B:B,B7562,E:E,"BCG")   <- as written in L7562  fmt #,##0
        values: L=572422.47
[7563] A="SEN" | C="Senegal" | D="Kaolack" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.942, G=0.913, H=0.964, I=39331.86
    L  =SUMIFS(I:I,C:C,C7563,B:B,B7563,E:E,"BCG")   <- as written in L7563  fmt #,##0
        values: L=528232.49
[7564] A="SEN" | C="Senegal" | D="Kaolack" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.942, G=0.911, H=0.964, I=39964.42
    L  =SUMIFS(I:I,C:C,C7564,B:B,B7564,E:E,"BCG")   <- as written in L7564  fmt #,##0
        values: L=535892
[7565] A="SEN" | C="Senegal" | D="Kaolack" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.936, G=0.875, H=0.974, I=40632.35
    L  =SUMIFS(I:I,C:C,C7565,B:B,B7565,E:E,"BCG")   <- as written in L7565  fmt #,##0
        values: L=544303.35
[7566] A="SEN" | C="Senegal" | D="Kaolack" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.942, G=0.865, H=0.979, I=41668
    L  =SUMIFS(I:I,C:C,C7566,B:B,B7566,E:E,"BCG")   <- as written in L7566  fmt #,##0
        values: L=558028.19
[7567] A="SEN" | C="Senegal" | D="Kaolack" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.943, G=0.846, H=0.984, I=42742.82
    L  =SUMIFS(I:I,C:C,C7567,B:B,B7567,E:E,"BCG")   <- as written in L7567  fmt #,##0
        values: L=572422.47
[7568] A="SEN" | C="Senegal" | D="Kédougou" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.859, G=0.81, H=0.902, I=7036.73
    L  =SUMIFS(I:I,C:C,C7568,B:B,B7568,E:E,"BCG")   <- as written in L7568  fmt #,##0
        values: L=528232.49
[7569] A="SEN" | C="Senegal" | D="Kédougou" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.834, G=0.776, H=0.881, I=7257.79
    L  =SUMIFS(I:I,C:C,C7569,B:B,B7569,E:E,"BCG")   <- as written in L7569  fmt #,##0
        values: L=535892
[7570] A="SEN" | C="Senegal" | D="Kédougou" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.831, G=0.721, H=0.91, I=7489.95
    L  =SUMIFS(I:I,C:C,C7570,B:B,B7570,E:E,"BCG")   <- as written in L7570  fmt #,##0
        values: L=544303.35
[7571] A="SEN" | C="Senegal" | D="Kédougou" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.854, G=0.728, H=0.945, I=7795.84
    L  =SUMIFS(I:I,C:C,C7571,B:B,B7571,E:E,"BCG")   <- as written in L7571  fmt #,##0
        values: L=558028.19
[7572] A="SEN" | C="Senegal" | D="Kédougou" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.863, G=0.708, H=0.952, I=7996.93
    L  =SUMIFS(I:I,C:C,C7572,B:B,B7572,E:E,"BCG")   <- as written in L7572  fmt #,##0
        values: L=572422.47
[7573] A="SEN" | C="Senegal" | D="Kolda" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.897, G=0.852, H=0.93, I=27531.13
    L  =SUMIFS(I:I,C:C,C7573,B:B,B7573,E:E,"BCG")   <- as written in L7573  fmt #,##0
        values: L=528232.49
[7574] A="SEN" | C="Senegal" | D="Kolda" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.89, G=0.85, H=0.927, I=28012.61
    L  =SUMIFS(I:I,C:C,C7574,B:B,B7574,E:E,"BCG")   <- as written in L7574  fmt #,##0
        values: L=535892
[7575] A="SEN" | C="Senegal" | D="Kolda" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.888, G=0.809, H=0.944, I=28518.56
    L  =SUMIFS(I:I,C:C,C7575,B:B,B7575,E:E,"BCG")   <- as written in L7575  fmt #,##0
        values: L=544303.35
[7576] A="SEN" | C="Senegal" | D="Kolda" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.902, G=0.804, H=0.96, I=29284.12
    L  =SUMIFS(I:I,C:C,C7576,B:B,B7576,E:E,"BCG")   <- as written in L7576  fmt #,##0
        values: L=558028.19
[7577] A="SEN" | C="Senegal" | D="Kolda" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.908, G=0.794, H=0.966, I=30039.51
    L  =SUMIFS(I:I,C:C,C7577,B:B,B7577,E:E,"BCG")   <- as written in L7577  fmt #,##0
        values: L=572422.47
[7578] A="SEN" | C="Senegal" | D="Louga" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.91, G=0.875, H=0.942, I=32478.59
    L  =SUMIFS(I:I,C:C,C7578,B:B,B7578,E:E,"BCG")   <- as written in L7578  fmt #,##0
        values: L=528232.49
[7579] A="SEN" | C="Senegal" | D="Louga" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.913, G=0.872, H=0.944, I=32857.76
    L  =SUMIFS(I:I,C:C,C7579,B:B,B7579,E:E,"BCG")   <- as written in L7579  fmt #,##0
        values: L=535892
[7580] A="SEN" | C="Senegal" | D="Louga" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.907, G=0.839, H=0.955, I=33287.76
    L  =SUMIFS(I:I,C:C,C7580,B:B,B7580,E:E,"BCG")   <- as written in L7580  fmt #,##0
        values: L=544303.35
[7581] A="SEN" | C="Senegal" | D="Louga" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.917, G=0.841, H=0.964, I=34050.29
    L  =SUMIFS(I:I,C:C,C7581,B:B,B7581,E:E,"BCG")   <- as written in L7581  fmt #,##0
        values: L=558028.19
[7582] A="SEN" | C="Senegal" | D="Louga" | E="BCG" | J="Senegal" | K="Karuzi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.918, G=0.813, H=0.97, I=34928.62
    L  =SUMIFS(I:I,C:C,C7582,B:B,B7582,E:E,"BCG")   <- as written in L7582  fmt #,##0
        values: L=572422.47
[7583] A="SEN" | C="Senegal" | D="Matam" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.89, G=0.85, H=0.925, I=23325.62
    L  =SUMIFS(I:I,C:C,C7583,B:B,B7583,E:E,"BCG")   <- as written in L7583  fmt #,##0
        values: L=528232.49
[7584] A="SEN" | C="Senegal" | D="Matam" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.883, G=0.839, H=0.92, I=23871.1
    L  =SUMIFS(I:I,C:C,C7584,B:B,B7584,E:E,"BCG")   <- as written in L7584  fmt #,##0
        values: L=535892
[7585] A="SEN" | C="Senegal" | D="Matam" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.881, G=0.794, H=0.937, I=24448.07
    L  =SUMIFS(I:I,C:C,C7585,B:B,B7585,E:E,"BCG")   <- as written in L7585  fmt #,##0
        values: L=544303.35
[7586] A="SEN" | C="Senegal" | D="Matam" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.894, G=0.8, H=0.952, I=25257.09
    L  =SUMIFS(I:I,C:C,C7586,B:B,B7586,E:E,"BCG")   <- as written in L7586  fmt #,##0
        values: L=558028.19
[7587] A="SEN" | C="Senegal" | D="Matam" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.896, G=0.791, H=0.961, I=25908.6
    L  =SUMIFS(I:I,C:C,C7587,B:B,B7587,E:E,"BCG")   <- as written in L7587  fmt #,##0
        values: L=572422.47
[7588] A="SEN" | C="Senegal" | D="Saint-Louis" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.927, G=0.889, H=0.956, I=34294.03
    L  =SUMIFS(I:I,C:C,C7588,B:B,B7588,E:E,"BCG")   <- as written in L7588  fmt #,##0
        values: L=528232.49
[7589] A="SEN" | C="Senegal" | D="Saint-Louis" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.928, G=0.889, H=0.958, I=34753.78
    L  =SUMIFS(I:I,C:C,C7589,B:B,B7589,E:E,"BCG")   <- as written in L7589  fmt #,##0
        values: L=535892
[7590] A="SEN" | C="Senegal" | D="Saint-Louis" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.923, G=0.868, H=0.961, I=35248.85
    L  =SUMIFS(I:I,C:C,C7590,B:B,B7590,E:E,"BCG")   <- as written in L7590  fmt #,##0
        values: L=544303.35
[7591] A="SEN" | C="Senegal" | D="Saint-Louis" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.93, G=0.865, H=0.972, I=36071.54
    L  =SUMIFS(I:I,C:C,C7591,B:B,B7591,E:E,"BCG")   <- as written in L7591  fmt #,##0
        values: L=558028.19
[7592] A="SEN" | C="Senegal" | D="Saint-Louis" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.931, G=0.862, H=0.972, I=37002.01
    L  =SUMIFS(I:I,C:C,C7592,B:B,B7592,E:E,"BCG")   <- as written in L7592  fmt #,##0
        values: L=572422.47
[7593] A="SEN" | C="Senegal" | D="Sédhiou" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.867, G=0.819, H=0.909, I=17280.72
    L  =SUMIFS(I:I,C:C,C7593,B:B,B7593,E:E,"BCG")   <- as written in L7593  fmt #,##0
        values: L=528232.49
[7594] A="SEN" | C="Senegal" | D="Sédhiou" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.841, G=0.79, H=0.888, I=17501.78
    L  =SUMIFS(I:I,C:C,C7594,B:B,B7594,E:E,"BCG")   <- as written in L7594  fmt #,##0
        values: L=535892
[7595] A="SEN" | C="Senegal" | D="Sédhiou" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.844, G=0.726, H=0.93, I=17747.99
    L  =SUMIFS(I:I,C:C,C7595,B:B,B7595,E:E,"BCG")   <- as written in L7595  fmt #,##0
        values: L=544303.35
[7596] A="SEN" | C="Senegal" | D="Sédhiou" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.871, G=0.735, H=0.953, I=18168.21
    L  =SUMIFS(I:I,C:C,C7596,B:B,B7596,E:E,"BCG")   <- as written in L7596  fmt #,##0
        values: L=558028.19
[7597] A="SEN" | C="Senegal" | D="Sédhiou" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.883, G=0.749, H=0.966, I=18636.86
    L  =SUMIFS(I:I,C:C,C7597,B:B,B7597,E:E,"BCG")   <- as written in L7597  fmt #,##0
        values: L=572422.47
[7598] A="SEN" | C:D="Senegal" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.921, G=0.902, H=0.937
    L  =SUMIFS(I:I,C:C,C7598,B:B,B7598,E:E,"BCG")   <- as written in L7598  fmt #,##0
        values: L=528232.49
    I  EMPTY (no value, no formula)
[7599] A="SEN" | C:D="Senegal" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.915, G=0.897, H=0.931
    L  =SUMIFS(I:I,C:C,C7599,B:B,B7599,E:E,"BCG")   <- as written in L7599  fmt #,##0
        values: L=535892
    I  EMPTY (no value, no formula)
[7600] A="SEN" | C:D="Senegal" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.912, G=0.89, H=0.931
    L  =SUMIFS(I:I,C:C,C7600,B:B,B7600,E:E,"BCG")   <- as written in L7600  fmt #,##0
        values: L=544303.35
    I  EMPTY (no value, no formula)
[7601] A="SEN" | C:D="Senegal" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.923, G=0.9, H=0.945
    L  =SUMIFS(I:I,C:C,C7601,B:B,B7601,E:E,"BCG")   <- as written in L7601  fmt #,##0
        values: L=558028.19
    I  EMPTY (no value, no formula)
[7602] A="SEN" | C:D="Senegal" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.927, G=0.896, H=0.953
    L  =SUMIFS(I:I,C:C,C7602,B:B,B7602,E:E,"BCG")   <- as written in L7602  fmt #,##0
        values: L=572422.47
    I  EMPTY (no value, no formula)
[7603] A="SEN" | C="Senegal" | D="Tambacounda" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.738, G=0.68, H=0.792, I=28512.84
    L  =SUMIFS(I:I,C:C,C7603,B:B,B7603,E:E,"BCG")   <- as written in L7603  fmt #,##0
        values: L=528232.49
[7604] A="SEN" | C="Senegal" | D="Tambacounda" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.719, G=0.666, H=0.771, I=29142.72
    L  =SUMIFS(I:I,C:C,C7604,B:B,B7604,E:E,"BCG")   <- as written in L7604  fmt #,##0
        values: L=535892
[7605] A="SEN" | C="Senegal" | D="Tambacounda" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.734, G=0.619, H=0.835, I=29806.13
    L  =SUMIFS(I:I,C:C,C7605,B:B,B7605,E:E,"BCG")   <- as written in L7605  fmt #,##0
        values: L=544303.35
[7606] A="SEN" | C="Senegal" | D="Tambacounda" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.777, G=0.643, H=0.876, I=30748.36
    L  =SUMIFS(I:I,C:C,C7606,B:B,B7606,E:E,"BCG")   <- as written in L7606  fmt #,##0
        values: L=558028.19
[7607] A="SEN" | C="Senegal" | D="Tambacounda" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.797, G=0.633, H=0.898, I=31541.52
    L  =SUMIFS(I:I,C:C,C7607,B:B,B7607,E:E,"BCG")   <- as written in L7607  fmt #,##0
        values: L=572422.47
[7608] A="SEN" | C="Senegal" | D="Thiès" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.962, G=0.94, H=0.976, I=72582.13
    L  =SUMIFS(I:I,C:C,C7608,B:B,B7608,E:E,"BCG")   <- as written in L7608  fmt #,##0
        values: L=528232.49
[7609] A="SEN" | C="Senegal" | D="Thiès" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.958, G=0.935, H=0.976, I=73797.16
    L  =SUMIFS(I:I,C:C,C7609,B:B,B7609,E:E,"BCG")   <- as written in L7609  fmt #,##0
        values: L=535892
[7610] A="SEN" | C="Senegal" | D="Thiès" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.953, G=0.905, H=0.981, I=75115.08
    L  =SUMIFS(I:I,C:C,C7610,B:B,B7610,E:E,"BCG")   <- as written in L7610  fmt #,##0
        values: L=544303.35
[7611] A="SEN" | C="Senegal" | D="Thiès" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.957, G=0.896, H=0.986, I=77161.22
    L  =SUMIFS(I:I,C:C,C7611,B:B,B7611,E:E,"BCG")   <- as written in L7611  fmt #,##0
        values: L=558028.19
[7612] A="SEN" | C="Senegal" | D="Thiès" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.957, G=0.888, H=0.988, I=79151.6
    L  =SUMIFS(I:I,C:C,C7612,B:B,B7612,E:E,"BCG")   <- as written in L7612  fmt #,##0
        values: L=572422.47
[7613] A="SEN" | C="Senegal" | D="Ziguinchor" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.936, G=0.899, H=0.966, I=18870.77
    L  =SUMIFS(I:I,C:C,C7613,B:B,B7613,E:E,"BCG")   <- as written in L7613  fmt #,##0
        values: L=528232.49
[7614] A="SEN" | C="Senegal" | D="Ziguinchor" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.931, G=0.882, H=0.962, I=18861.06
    L  =SUMIFS(I:I,C:C,C7614,B:B,B7614,E:E,"BCG")   <- as written in L7614  fmt #,##0
        values: L=535892
[7615] A="SEN" | C="Senegal" | D="Ziguinchor" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.927, G=0.849, H=0.971, I=18880.27
    L  =SUMIFS(I:I,C:C,C7615,B:B,B7615,E:E,"BCG")   <- as written in L7615  fmt #,##0
        values: L=544303.35
[7616] A="SEN" | C="Senegal" | D="Ziguinchor" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.938, G=0.863, H=0.98, I=19091.87
    L  =SUMIFS(I:I,C:C,C7616,B:B,B7616,E:E,"BCG")   <- as written in L7616  fmt #,##0
        values: L=558028.19
[7617] A="SEN" | C="Senegal" | D="Ziguinchor" | E="BCG" | J="Senegal" | K="Kayanza" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.942, G=0.86, H=0.984, I=19584.34
    L  =SUMIFS(I:I,C:C,C7617,B:B,B7617,E:E,"BCG")   <- as written in L7617  fmt #,##0
        values: L=572422.47
[7628] A="SLE" | C="Sierra Leone" | D="Eastern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.93, G=0.834, H=0.98, I=51653.32
    L  =SUMIFS(I:I,C:C,C7628,B:B,B7628,E:E,"BCG")   <- as written in L7628  fmt #,##0
        values: L=237713.09
[7629] A="SLE" | C="Sierra Leone" | D="Eastern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.93, G=0.824, H=0.981, I=51250.27
    L  =SUMIFS(I:I,C:C,C7629,B:B,B7629,E:E,"BCG")   <- as written in L7629  fmt #,##0
        values: L=235861.11
[7630] A="SLE" | C="Sierra Leone" | D="Eastern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.991, G=0.973, H=0.998, I=50887.03
    L  =SUMIFS(I:I,C:C,C7630,B:B,B7630,E:E,"BCG")   <- as written in L7630  fmt #,##0
        values: L=234189.87
[7631] A="SLE" | C="Sierra Leone" | D="Eastern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.994, G=0.982, H=0.999, I=50908.68
    L  =SUMIFS(I:I,C:C,C7631,B:B,B7631,E:E,"BCG")   <- as written in L7631  fmt #,##0
        values: L=234286.75
[7632] A="SLE" | C="Sierra Leone" | D="Eastern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.995, G=0.985, H=0.999, I=50889
    L  =SUMIFS(I:I,C:C,C7632,B:B,B7632,E:E,"BCG")   <- as written in L7632  fmt #,##0
        values: L=234196.2
[7633] A="SLE" | C="Sierra Leone" | D="North Western" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.908, G=0.802, H=0.978, I=45485.72
    L  =SUMIFS(I:I,C:C,C7633,B:B,B7633,E:E,"BCG")   <- as written in L7633  fmt #,##0
        values: L=237713.09
[7634] A="SLE" | C="Sierra Leone" | D="North Western" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.911, G=0.792, H=0.981, I=45132.38
    L  =SUMIFS(I:I,C:C,C7634,B:B,B7634,E:E,"BCG")   <- as written in L7634  fmt #,##0
        values: L=235861.11
[7635] A="SLE" | C="Sierra Leone" | D="North Western" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.989, G=0.97, H=0.998, I=44813.21
    L  =SUMIFS(I:I,C:C,C7635,B:B,B7635,E:E,"BCG")   <- as written in L7635  fmt #,##0
        values: L=234189.87
[7636] A="SLE" | C="Sierra Leone" | D="North Western" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.992, G=0.976, H=0.999, I=44821.31
    L  =SUMIFS(I:I,C:C,C7636,B:B,B7636,E:E,"BCG")   <- as written in L7636  fmt #,##0
        values: L=234286.75
[7637] A="SLE" | C="Sierra Leone" | D="North Western" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.994, G=0.98, H=0.999, I=44803.99
    L  =SUMIFS(I:I,C:C,C7637,B:B,B7637,E:E,"BCG")   <- as written in L7637  fmt #,##0
        values: L=234196.2
[7638] A="SLE" | C="Sierra Leone" | D="Northern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.914, G=0.808, H=0.972, I=47076.44
    L  =SUMIFS(I:I,C:C,C7638,B:B,B7638,E:E,"BCG")   <- as written in L7638  fmt #,##0
        values: L=237713.09
[7639] A="SLE" | C="Sierra Leone" | D="Northern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.917, G=0.803, H=0.975, I=46709.64
    L  =SUMIFS(I:I,C:C,C7639,B:B,B7639,E:E,"BCG")   <- as written in L7639  fmt #,##0
        values: L=235861.11
[7640] A="SLE" | C="Sierra Leone" | D="Northern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.989, G=0.967, H=0.997, I=46378.47
    L  =SUMIFS(I:I,C:C,C7640,B:B,B7640,E:E,"BCG")   <- as written in L7640  fmt #,##0
        values: L=234189.87
[7641] A="SLE" | C="Sierra Leone" | D="Northern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.992, G=0.979, H=0.998, I=46399.07
    L  =SUMIFS(I:I,C:C,C7641,B:B,B7641,E:E,"BCG")   <- as written in L7641  fmt #,##0
        values: L=234286.75
[7642] A="SLE" | C="Sierra Leone" | D="Northern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.994, G=0.981, H=0.999, I=46381.14
    L  =SUMIFS(I:I,C:C,C7642,B:B,B7642,E:E,"BCG")   <- as written in L7642  fmt #,##0
        values: L=234196.2
[7643] A="SLE" | C:D="Sierra Leone" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.925, G=0.879, H=0.959
    L  =SUMIFS(I:I,C:C,C7643,B:B,B7643,E:E,"BCG")   <- as written in L7643  fmt #,##0
        values: L=237713.09
    I  EMPTY (no value, no formula)
[7644] A="SLE" | C:D="Sierra Leone" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.927, G=0.874, H=0.961
    L  =SUMIFS(I:I,C:C,C7644,B:B,B7644,E:E,"BCG")   <- as written in L7644  fmt #,##0
        values: L=235861.11
    I  EMPTY (no value, no formula)
[7645] A="SLE" | C:D="Sierra Leone" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.99, G=0.983, H=0.995
    L  =SUMIFS(I:I,C:C,C7645,B:B,B7645,E:E,"BCG")   <- as written in L7645  fmt #,##0
        values: L=234189.87
    I  EMPTY (no value, no formula)
[7646] A="SLE" | C:D="Sierra Leone" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.994, G=0.987, H=0.997
    L  =SUMIFS(I:I,C:C,C7646,B:B,B7646,E:E,"BCG")   <- as written in L7646  fmt #,##0
        values: L=234286.75
    I  EMPTY (no value, no formula)
[7647] A="SLE" | C:D="Sierra Leone" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.995, G=0.99, H=0.998
    L  =SUMIFS(I:I,C:C,C7647,B:B,B7647,E:E,"BCG")   <- as written in L7647  fmt #,##0
        values: L=234196.2
    I  EMPTY (no value, no formula)
[7648] A="SLE" | C="Sierra Leone" | D="Southern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.924, G=0.815, H=0.977, I=51130
    L  =SUMIFS(I:I,C:C,C7648,B:B,B7648,E:E,"BCG")   <- as written in L7648  fmt #,##0
        values: L=237713.09
[7649] A="SLE" | C="Sierra Leone" | D="Southern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.927, G=0.814, H=0.979, I=50731.39
    L  =SUMIFS(I:I,C:C,C7649,B:B,B7649,E:E,"BCG")   <- as written in L7649  fmt #,##0
        values: L=235861.11
[7650] A="SLE" | C="Sierra Leone" | D="Southern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.99, G=0.972, H=0.998, I=50371.83
    L  =SUMIFS(I:I,C:C,C7650,B:B,B7650,E:E,"BCG")   <- as written in L7650  fmt #,##0
        values: L=234189.87
[7651] A="SLE" | C="Sierra Leone" | D="Southern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.993, G=0.98, H=0.998, I=50397.4
    L  =SUMIFS(I:I,C:C,C7651,B:B,B7651,E:E,"BCG")   <- as written in L7651  fmt #,##0
        values: L=234286.75
[7652] A="SLE" | C="Sierra Leone" | D="Southern" | E="BCG" | J="Sierra Leone" | K="Kirundo" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.995, G=0.982, H=0.999, I=50377.92
    L  =SUMIFS(I:I,C:C,C7652,B:B,B7652,E:E,"BCG")   <- as written in L7652  fmt #,##0
        values: L=234196.2
[7653] A="SLE" | C="Sierra Leone" | D="Western" | E="BCG" | J="Sierra Leone" | K="Makamba" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.95, G=0.864, H=0.99, I=42367.61
    L  =SUMIFS(I:I,C:C,C7653,B:B,B7653,E:E,"BCG")   <- as written in L7653  fmt #,##0
        values: L=237713.09
[7654] A="SLE" | C="Sierra Leone" | D="Western" | E="BCG" | J="Sierra Leone" | K="Makamba" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.952, G=0.853, H=0.992, I=42037.43
    L  =SUMIFS(I:I,C:C,C7654,B:B,B7654,E:E,"BCG")   <- as written in L7654  fmt #,##0
        values: L=235861.11
[7655] A="SLE" | C="Sierra Leone" | D="Western" | E="BCG" | J="Sierra Leone" | K="Makamba" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.994, G=0.98, H=0.999, I=41739.33
    L  =SUMIFS(I:I,C:C,C7655,B:B,B7655,E:E,"BCG")   <- as written in L7655  fmt #,##0
        values: L=234189.87
[7656] A="SLE" | C="Sierra Leone" | D="Western" | E="BCG" | J="Sierra Leone" | K="Makamba" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.996, G=0.985, H=1, I=41760.29
    L  =SUMIFS(I:I,C:C,C7656,B:B,B7656,E:E,"BCG")   <- as written in L7656  fmt #,##0
        values: L=234286.75
[7657] A="SLE" | C="Sierra Leone" | D="Western" | E="BCG" | J="Sierra Leone" | K="Makamba" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.997, G=0.988, H=1, I=41744.15
    L  =SUMIFS(I:I,C:C,C7657,B:B,B7657,E:E,"BCG")   <- as written in L7657  fmt #,##0
        values: L=234196.2
[7823] A="SSD" | C="South Sudan" | D="Central Equatoria" | E="BCG" | J="South Sudan" | K="Ngozi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.702, G=0.55, H=0.832, I=40701.2
    L  =SUMIFS(I:I,C:C,C7823,B:B,B7823,E:E,"BCG")   <- as written in L7823  fmt #,##0
        values: L=297612.67
[7824] A="SSD" | C="South Sudan" | D="Central Equatoria" | E="BCG" | J="South Sudan" | K="Ngozi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.694, G=0.538, H=0.828, I=40794.62
    L  =SUMIFS(I:I,C:C,C7824,B:B,B7824,E:E,"BCG")   <- as written in L7824  fmt #,##0
        values: L=298258.66
[7825] A="SSD" | C="South Sudan" | D="Central Equatoria" | E="BCG" | J="South Sudan" | K="Ngozi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.68, G=0.494, H=0.828, I=40866.53
    L  =SUMIFS(I:I,C:C,C7825,B:B,B7825,E:E,"BCG")   <- as written in L7825  fmt #,##0
        values: L=298738.49
[7826] A="SSD" | C="South Sudan" | D="Central Equatoria" | E="BCG" | J="South Sudan" | K="Ngozi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.645, G=0.44, H=0.811, I=41933.58
    L  =SUMIFS(I:I,C:C,C7826,B:B,B7826,E:E,"BCG")   <- as written in L7826  fmt #,##0
        values: L=306610.48
[7827] A="SSD" | C="South Sudan" | D="Central Equatoria" | E="BCG" | J="South Sudan" | K="Ngozi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.639, G=0.438, H=0.811, I=43337.67
    L  =SUMIFS(I:I,C:C,C7827,B:B,B7827,E:E,"BCG")   <- as written in L7827  fmt #,##0
        values: L=316876.91
[7828] A="SSD" | C="South Sudan" | D="Eastern Equatoria" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.684, G=0.499, H=0.83, I=28904.27
    L  =SUMIFS(I:I,C:C,C7828,B:B,B7828,E:E,"BCG")   <- as written in L7828  fmt #,##0
        values: L=297612.67
[7829] A="SSD" | C="South Sudan" | D="Eastern Equatoria" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.687, G=0.502, H=0.838, I=28967.18
    L  =SUMIFS(I:I,C:C,C7829,B:B,B7829,E:E,"BCG")   <- as written in L7829  fmt #,##0
        values: L=298258.66
[7830] A="SSD" | C="South Sudan" | D="Eastern Equatoria" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.676, G=0.491, H=0.828, I=29013.54
    L  =SUMIFS(I:I,C:C,C7830,B:B,B7830,E:E,"BCG")   <- as written in L7830  fmt #,##0
        values: L=298738.49
[7831] A="SSD" | C="South Sudan" | D="Eastern Equatoria" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.638, G=0.419, H=0.813, I=29779.2
    L  =SUMIFS(I:I,C:C,C7831,B:B,B7831,E:E,"BCG")   <- as written in L7831  fmt #,##0
        values: L=306610.48
[7832] A="SSD" | C="South Sudan" | D="Eastern Equatoria" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.636, G=0.438, H=0.796, I=30776.32
    L  =SUMIFS(I:I,C:C,C7832,B:B,B7832,E:E,"BCG")   <- as written in L7832  fmt #,##0
        values: L=316876.91
[7833] A="SSD" | C="South Sudan" | D="Jungoli" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.572, G=0.42, H=0.71, I=32476.83
    L  =SUMIFS(I:I,C:C,C7833,B:B,B7833,E:E,"BCG")   <- as written in L7833  fmt #,##0
        values: L=297612.67
[7834] A="SSD" | C="South Sudan" | D="Jungoli" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.589, G=0.435, H=0.742, I=32547.22
    L  =SUMIFS(I:I,C:C,C7834,B:B,B7834,E:E,"BCG")   <- as written in L7834  fmt #,##0
        values: L=298258.66
[7835] A="SSD" | C="South Sudan" | D="Jungoli" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.584, G=0.413, H=0.732, I=32598.15
    L  =SUMIFS(I:I,C:C,C7835,B:B,B7835,E:E,"BCG")   <- as written in L7835  fmt #,##0
        values: L=298738.49
[7836] A="SSD" | C="South Sudan" | D="Jungoli" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.555, G=0.388, H=0.719, I=33463.89
    L  =SUMIFS(I:I,C:C,C7836,B:B,B7836,E:E,"BCG")   <- as written in L7836  fmt #,##0
        values: L=306610.48
[7837] A="SSD" | C="South Sudan" | D="Jungoli" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.555, G=0.391, H=0.736, I=34584.38
    L  =SUMIFS(I:I,C:C,C7837,B:B,B7837,E:E,"BCG")   <- as written in L7837  fmt #,##0
        values: L=316876.91
[7838] A="SSD" | C="South Sudan" | D="Lakes" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.584, G=0.381, H=0.776, I=33006.79
    L  =SUMIFS(I:I,C:C,C7838,B:B,B7838,E:E,"BCG")   <- as written in L7838  fmt #,##0
        values: L=297612.67
[7839] A="SSD" | C="South Sudan" | D="Lakes" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.594, G=0.365, H=0.804, I=33077.91
    L  =SUMIFS(I:I,C:C,C7839,B:B,B7839,E:E,"BCG")   <- as written in L7839  fmt #,##0
        values: L=298258.66
[7840] A="SSD" | C="South Sudan" | D="Lakes" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.589, G=0.353, H=0.795, I=33129.37
    L  =SUMIFS(I:I,C:C,C7840,B:B,B7840,E:E,"BCG")   <- as written in L7840  fmt #,##0
        values: L=298738.49
[7841] A="SSD" | C="South Sudan" | D="Lakes" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.559, G=0.322, H=0.785, I=34010.52
    L  =SUMIFS(I:I,C:C,C7841,B:B,B7841,E:E,"BCG")   <- as written in L7841  fmt #,##0
        values: L=306610.48
[7842] A="SSD" | C="South Sudan" | D="Lakes" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.56, G=0.31, H=0.78, I=35149.32
    L  =SUMIFS(I:I,C:C,C7842,B:B,B7842,E:E,"BCG")   <- as written in L7842  fmt #,##0
        values: L=316876.91
[7843] A="SSD" | C="South Sudan" | D="North Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.585, G=0.349, H=0.796, I=38136.91
    L  =SUMIFS(I:I,C:C,C7843,B:B,B7843,E:E,"BCG")   <- as written in L7843  fmt #,##0
        values: L=297612.67
[7844] A="SSD" | C="South Sudan" | D="North Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.599, G=0.33, H=0.805, I=38218.96
    L  =SUMIFS(I:I,C:C,C7844,B:B,B7844,E:E,"BCG")   <- as written in L7844  fmt #,##0
        values: L=298258.66
[7845] A="SSD" | C="South Sudan" | D="North Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.593, G=0.343, H=0.804, I=38278.45
    L  =SUMIFS(I:I,C:C,C7845,B:B,B7845,E:E,"BCG")   <- as written in L7845  fmt #,##0
        values: L=298738.49
[7846] A="SSD" | C="South Sudan" | D="North Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.564, G=0.304, H=0.785, I=39295.72
    L  =SUMIFS(I:I,C:C,C7846,B:B,B7846,E:E,"BCG")   <- as written in L7846  fmt #,##0
        values: L=306610.48
[7847] A="SSD" | C="South Sudan" | D="North Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.559, G=0.291, H=0.802, I=40611.48
    L  =SUMIFS(I:I,C:C,C7847,B:B,B7847,E:E,"BCG")   <- as written in L7847  fmt #,##0
        values: L=316876.91
[7848] A="SSD" | C:D="South Sudan" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.617, G=0.455, H=0.753
    L  =SUMIFS(I:I,C:C,C7848,B:B,B7848,E:E,"BCG")   <- as written in L7848  fmt #,##0
        values: L=297612.67
    I  EMPTY (no value, no formula)
[7849] A="SSD" | C:D="South Sudan" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.627, G=0.44, H=0.786
    L  =SUMIFS(I:I,C:C,C7849,B:B,B7849,E:E,"BCG")   <- as written in L7849  fmt #,##0
        values: L=298258.66
    I  EMPTY (no value, no formula)
[7850] A="SSD" | C:D="South Sudan" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.622, G=0.433, H=0.814
    L  =SUMIFS(I:I,C:C,C7850,B:B,B7850,E:E,"BCG")   <- as written in L7850  fmt #,##0
        values: L=298738.49
    I  EMPTY (no value, no formula)
[7851] A="SSD" | C:D="South Sudan" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.593, G=0.385, H=0.809
    L  =SUMIFS(I:I,C:C,C7851,B:B,B7851,E:E,"BCG")   <- as written in L7851  fmt #,##0
        values: L=306610.48
    I  EMPTY (no value, no formula)
[7852] A="SSD" | C:D="South Sudan" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.593, G=0.372, H=0.819
    L  =SUMIFS(I:I,C:C,C7852,B:B,B7852,E:E,"BCG")   <- as written in L7852  fmt #,##0
        values: L=316876.91
    I  EMPTY (no value, no formula)
[7853] A="SSD" | C="South Sudan" | D="Unity" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.45, G=0.235, H=0.687, I=25750.54
    L  =SUMIFS(I:I,C:C,C7853,B:B,B7853,E:E,"BCG")   <- as written in L7853  fmt #,##0
        values: L=297612.67
[7854] A="SSD" | C="South Sudan" | D="Unity" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.476, G=0.253, H=0.729, I=25805.99
    L  =SUMIFS(I:I,C:C,C7854,B:B,B7854,E:E,"BCG")   <- as written in L7854  fmt #,##0
        values: L=298258.66
[7855] A="SSD" | C="South Sudan" | D="Unity" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.484, G=0.245, H=0.728, I=25846.18
    L  =SUMIFS(I:I,C:C,C7855,B:B,B7855,E:E,"BCG")   <- as written in L7855  fmt #,##0
        values: L=298738.49
[7856] A="SSD" | C="South Sudan" | D="Unity" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.47, G=0.234, H=0.702, I=26533.11
    L  =SUMIFS(I:I,C:C,C7856,B:B,B7856,E:E,"BCG")   <- as written in L7856  fmt #,##0
        values: L=306610.48
[7857] A="SSD" | C="South Sudan" | D="Unity" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.475, G=0.234, H=0.737, I=27421.53
    L  =SUMIFS(I:I,C:C,C7857,B:B,B7857,E:E,"BCG")   <- as written in L7857  fmt #,##0
        values: L=316876.91
[7858] A="SSD" | C="South Sudan" | D="Upper Nile" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.56, G=0.402, H=0.706, I=28690.27
    L  =SUMIFS(I:I,C:C,C7858,B:B,B7858,E:E,"BCG")   <- as written in L7858  fmt #,##0
        values: L=297612.67
[7859] A="SSD" | C="South Sudan" | D="Upper Nile" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.578, G=0.416, H=0.728, I=28752.42
    L  =SUMIFS(I:I,C:C,C7859,B:B,B7859,E:E,"BCG")   <- as written in L7859  fmt #,##0
        values: L=298258.66
[7860] A="SSD" | C="South Sudan" | D="Upper Nile" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.578, G=0.419, H=0.737, I=28799.44
    L  =SUMIFS(I:I,C:C,C7860,B:B,B7860,E:E,"BCG")   <- as written in L7860  fmt #,##0
        values: L=298738.49
[7861] A="SSD" | C="South Sudan" | D="Upper Nile" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.554, G=0.397, H=0.735, I=29551.49
    L  =SUMIFS(I:I,C:C,C7861,B:B,B7861,E:E,"BCG")   <- as written in L7861  fmt #,##0
        values: L=306610.48
[7862] A="SSD" | C="South Sudan" | D="Upper Nile" | E="BCG" | J="South Sudan" | K="Rutana" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.559, G=0.377, H=0.744, I=30540.98
    L  =SUMIFS(I:I,C:C,C7862,B:B,B7862,E:E,"BCG")   <- as written in L7862  fmt #,##0
        values: L=316876.91
[7863] A="SSD" | C="South Sudan" | D="Warap" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.63, G=0.415, H=0.822, I=50393.87
    L  =SUMIFS(I:I,C:C,C7863,B:B,B7863,E:E,"BCG")   <- as written in L7863  fmt #,##0
        values: L=297612.67
[7864] A="SSD" | C="South Sudan" | D="Warap" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.635, G=0.403, H=0.835, I=50502.46
    L  =SUMIFS(I:I,C:C,C7864,B:B,B7864,E:E,"BCG")   <- as written in L7864  fmt #,##0
        values: L=298258.66
[7865] A="SSD" | C="South Sudan" | D="Warap" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.626, G=0.382, H=0.824, I=50581.03
    L  =SUMIFS(I:I,C:C,C7865,B:B,B7865,E:E,"BCG")   <- as written in L7865  fmt #,##0
        values: L=298738.49
[7866] A="SSD" | C="South Sudan" | D="Warap" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.597, G=0.334, H=0.802, I=51926.35
    L  =SUMIFS(I:I,C:C,C7866,B:B,B7866,E:E,"BCG")   <- as written in L7866  fmt #,##0
        values: L=306610.48
[7867] A="SSD" | C="South Sudan" | D="Warap" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.589, G=0.345, H=0.808, I=53665.03
    L  =SUMIFS(I:I,C:C,C7867,B:B,B7867,E:E,"BCG")   <- as written in L7867  fmt #,##0
        values: L=316876.91
[7868] A="SSD" | C="South Sudan" | D="West Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.598, G=0.396, H=0.773, I=8244.51
    L  =SUMIFS(I:I,C:C,C7868,B:B,B7868,E:E,"BCG")   <- as written in L7868  fmt #,##0
        values: L=297612.67
[7869] A="SSD" | C="South Sudan" | D="West Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.609, G=0.413, H=0.783, I=8260.02
    L  =SUMIFS(I:I,C:C,C7869,B:B,B7869,E:E,"BCG")   <- as written in L7869  fmt #,##0
        values: L=298258.66
[7870] A="SSD" | C="South Sudan" | D="West Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.595, G=0.378, H=0.787, I=8276.15
    L  =SUMIFS(I:I,C:C,C7870,B:B,B7870,E:E,"BCG")   <- as written in L7870  fmt #,##0
        values: L=298738.49
[7871] A="SSD" | C="South Sudan" | D="West Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.562, G=0.349, H=0.761, I=8465.58
    L  =SUMIFS(I:I,C:C,C7871,B:B,B7871,E:E,"BCG")   <- as written in L7871  fmt #,##0
        values: L=306610.48
[7872] A="SSD" | C="South Sudan" | D="West Bahr-al-Ghazal" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.555, G=0.335, H=0.745, I=8749.04
    L  =SUMIFS(I:I,C:C,C7872,B:B,B7872,E:E,"BCG")   <- as written in L7872  fmt #,##0
        values: L=316876.91
[7873] A="SSD" | C="South Sudan" | D="West Equatoria" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.605, G=0.436, H=0.748, I=11307.48
    L  =SUMIFS(I:I,C:C,C7873,B:B,B7873,E:E,"BCG")   <- as written in L7873  fmt #,##0
        values: L=297612.67
[7874] A="SSD" | C="South Sudan" | D="West Equatoria" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.612, G=0.45, H=0.762, I=11331.88
    L  =SUMIFS(I:I,C:C,C7874,B:B,B7874,E:E,"BCG")   <- as written in L7874  fmt #,##0
        values: L=298258.66
[7875] A="SSD" | C="South Sudan" | D="West Equatoria" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.606, G=0.428, H=0.76, I=11349.65
    L  =SUMIFS(I:I,C:C,C7875,B:B,B7875,E:E,"BCG")   <- as written in L7875  fmt #,##0
        values: L=298738.49
[7876] A="SSD" | C="South Sudan" | D="West Equatoria" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.579, G=0.392, H=0.755, I=11651.04
    L  =SUMIFS(I:I,C:C,C7876,B:B,B7876,E:E,"BCG")   <- as written in L7876  fmt #,##0
        values: L=306610.48
[7877] A="SSD" | C="South Sudan" | D="West Equatoria" | E="BCG" | J="South Sudan" | K="Ruyigi" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.575, G=0.399, H=0.746, I=12041.16
    L  =SUMIFS(I:I,C:C,C7877,B:B,B7877,E:E,"BCG")   <- as written in L7877  fmt #,##0
        values: L=316876.91
[7933] A="SDN" | C="Sudan" | D="Al Jazirah" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.801, G=0.577, H=0.938, I=107096.1
    L  =SUMIFS(I:I,C:C,C7933,B:B,B7933,E:E,"BCG")   <- as written in L7933  fmt #,##0
        values: L=1030564.97
[7934] A="SDN" | C="Sudan" | D="Al Jazirah" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.811, G=0.569, H=0.944, I=105640
    L  =SUMIFS(I:I,C:C,C7934,B:B,B7934,E:E,"BCG")   <- as written in L7934  fmt #,##0
        values: L=1015074.48
[7935] A="SDN" | C="Sudan" | D="Al Jazirah" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.51, G=0.205, H=0.782, I=104471.4
    L  =SUMIFS(I:I,C:C,C7935,B:B,B7935,E:E,"BCG")   <- as written in L7935  fmt #,##0
        values: L=1003088.99
[7936] A="SDN" | C="Sudan" | D="Al Jazirah" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.531, G=0.233, H=0.803, I=102099.8
    L  =SUMIFS(I:I,C:C,C7936,B:B,B7936,E:E,"BCG")   <- as written in L7936  fmt #,##0
        values: L=986223.14
[7937] A="SDN" | C="Sudan" | D="Al Jazirah" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.734, G=0.439, H=0.915, I=98609.23
    L  =SUMIFS(I:I,C:C,C7937,B:B,B7937,E:E,"BCG")   <- as written in L7937  fmt #,##0
        values: L=952506.29
[7938] A="SDN" | C="Sudan" | D="Al Qadarif" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.771, G=0.574, H=0.904, I=75683.48
    L  =SUMIFS(I:I,C:C,C7938,B:B,B7938,E:E,"BCG")   <- as written in L7938  fmt #,##0
        values: L=1030564.97
[7939] A="SDN" | C="Sudan" | D="Al Qadarif" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.785, G=0.584, H=0.909, I=75635.3
    L  =SUMIFS(I:I,C:C,C7939,B:B,B7939,E:E,"BCG")   <- as written in L7939  fmt #,##0
        values: L=1015074.48
[7940] A="SDN" | C="Sudan" | D="Al Qadarif" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.471, G=0.256, H=0.707, I=75796.08
    L  =SUMIFS(I:I,C:C,C7940,B:B,B7940,E:E,"BCG")   <- as written in L7940  fmt #,##0
        values: L=1003088.99
[7941] A="SDN" | C="Sudan" | D="Al Qadarif" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.494, G=0.261, H=0.724, I=75080.75
    L  =SUMIFS(I:I,C:C,C7941,B:B,B7941,E:E,"BCG")   <- as written in L7941  fmt #,##0
        values: L=986223.14
[7942] A="SDN" | C="Sudan" | D="Al Qadarif" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.703, G=0.465, H=0.875, I=72513.9
    L  =SUMIFS(I:I,C:C,C7942,B:B,B7942,E:E,"BCG")   <- as written in L7942  fmt #,##0
        values: L=952506.29
[7943] A="SDN" | C="Sudan" | D="Blue Nile" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.806, G=0.639, H=0.928, I=31471.2
    L  =SUMIFS(I:I,C:C,C7943,B:B,B7943,E:E,"BCG")   <- as written in L7943  fmt #,##0
        values: L=1030564.97
[7944] A="SDN" | C="Sudan" | D="Blue Nile" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.819, G=0.641, H=0.938, I=30960.34
    L  =SUMIFS(I:I,C:C,C7944,B:B,B7944,E:E,"BCG")   <- as written in L7944  fmt #,##0
        values: L=1015074.48
[7945] A="SDN" | C="Sudan" | D="Blue Nile" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.517, G=0.274, H=0.753, I=30558.5
    L  =SUMIFS(I:I,C:C,C7945,B:B,B7945,E:E,"BCG")   <- as written in L7945  fmt #,##0
        values: L=1003088.99
[7946] A="SDN" | C="Sudan" | D="Blue Nile" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.532, G=0.294, H=0.758, I=30060.46
    L  =SUMIFS(I:I,C:C,C7946,B:B,B7946,E:E,"BCG")   <- as written in L7946  fmt #,##0
        values: L=986223.14
[7947] A="SDN" | C="Sudan" | D="Blue Nile" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.736, G=0.486, H=0.903, I=29032.76
    L  =SUMIFS(I:I,C:C,C7947,B:B,B7947,E:E,"BCG")   <- as written in L7947  fmt #,##0
        values: L=952506.29
[7948] A="SDN" | C="Sudan" | D="Central Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.654, G=0.415, H=0.839, I=24108.66
    L  =SUMIFS(I:I,C:C,C7948,B:B,B7948,E:E,"BCG")   <- as written in L7948  fmt #,##0
        values: L=1030564.97
[7949] A="SDN" | C="Sudan" | D="Central Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.674, G=0.422, H=0.855, I=23732.28
    L  =SUMIFS(I:I,C:C,C7949,B:B,B7949,E:E,"BCG")   <- as written in L7949  fmt #,##0
        values: L=1015074.48
[7950] A="SDN" | C="Sudan" | D="Central Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.362, G=0.151, H=0.611, I=23459.98
    L  =SUMIFS(I:I,C:C,C7950,B:B,B7950,E:E,"BCG")   <- as written in L7950  fmt #,##0
        values: L=1003088.99
[7951] A="SDN" | C="Sudan" | D="Central Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.388, G=0.184, H=0.628, I=23081.74
    L  =SUMIFS(I:I,C:C,C7951,B:B,B7951,E:E,"BCG")   <- as written in L7951  fmt #,##0
        values: L=986223.14
[7952] A="SDN" | C="Sudan" | D="Central Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.602, G=0.366, H=0.803, I=22292.63
    L  =SUMIFS(I:I,C:C,C7952,B:B,B7952,E:E,"BCG")   <- as written in L7952  fmt #,##0
        values: L=952506.29
[7953] A="SDN" | C="Sudan" | D="East Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.689, G=0.475, H=0.868, I=39058.6
    L  =SUMIFS(I:I,C:C,C7953,B:B,B7953,E:E,"BCG")   <- as written in L7953  fmt #,##0
        values: L=1030564.97
[7954] A="SDN" | C="Sudan" | D="East Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.708, G=0.484, H=0.885, I=38483.21
    L  =SUMIFS(I:I,C:C,C7954,B:B,B7954,E:E,"BCG")   <- as written in L7954  fmt #,##0
        values: L=1015074.48
[7955] A="SDN" | C="Sudan" | D="East Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.388, G=0.177, H=0.657, I=38047.79
    L  =SUMIFS(I:I,C:C,C7955,B:B,B7955,E:E,"BCG")   <- as written in L7955  fmt #,##0
        values: L=1003088.99
[7956] A="SDN" | C="Sudan" | D="East Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.413, G=0.195, H=0.684, I=37430.92
    L  =SUMIFS(I:I,C:C,C7956,B:B,B7956,E:E,"BCG")   <- as written in L7956  fmt #,##0
        values: L=986223.14
[7957] A="SDN" | C="Sudan" | D="East Darfur" | E="BCG" | J="Sudan" | K="Batdâmbâng" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.622, G=0.384, H=0.837, I=36151.24
    L  =SUMIFS(I:I,C:C,C7957,B:B,B7957,E:E,"BCG")   <- as written in L7957  fmt #,##0
        values: L=952506.29
[7958] A="SDN" | C="Sudan" | D="Kassala" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.693, G=0.435, H=0.875, I=44773.42
    L  =SUMIFS(I:I,C:C,C7958,B:B,B7958,E:E,"BCG")   <- as written in L7958  fmt #,##0
        values: L=1030564.97
[7959] A="SDN" | C="Sudan" | D="Kassala" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.717, G=0.465, H=0.883, I=44016.42
    L  =SUMIFS(I:I,C:C,C7959,B:B,B7959,E:E,"BCG")   <- as written in L7959  fmt #,##0
        values: L=1015074.48
[7960] A="SDN" | C="Sudan" | D="Kassala" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.397, G=0.169, H=0.67, I=43378.01
    L  =SUMIFS(I:I,C:C,C7960,B:B,B7960,E:E,"BCG")   <- as written in L7960  fmt #,##0
        values: L=1003088.99
[7961] A="SDN" | C="Sudan" | D="Kassala" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.426, G=0.194, H=0.691, I=42282.55
    L  =SUMIFS(I:I,C:C,C7961,B:B,B7961,E:E,"BCG")   <- as written in L7961  fmt #,##0
        values: L=986223.14
[7962] A="SDN" | C="Sudan" | D="Kassala" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.642, G=0.362, H=0.861, I=40837
    L  =SUMIFS(I:I,C:C,C7962,B:B,B7962,E:E,"BCG")   <- as written in L7962  fmt #,##0
        values: L=952506.29
[7963] A="SDN" | C="Sudan" | D="Khartoum" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.851, G=0.627, H=0.961, I=163239.5
    L  =SUMIFS(I:I,C:C,C7963,B:B,B7963,E:E,"BCG")   <- as written in L7963  fmt #,##0
        values: L=1030564.97
[7964] A="SDN" | C="Sudan" | D="Khartoum" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.853, G=0.606, H=0.962, I=162472.8
    L  =SUMIFS(I:I,C:C,C7964,B:B,B7964,E:E,"BCG")   <- as written in L7964  fmt #,##0
        values: L=1015074.48
[7965] A="SDN" | C="Sudan" | D="Khartoum" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.576, G=0.256, H=0.851, I=162204.7
    L  =SUMIFS(I:I,C:C,C7965,B:B,B7965,E:E,"BCG")   <- as written in L7965  fmt #,##0
        values: L=1003088.99
[7966] A="SDN" | C="Sudan" | D="Khartoum" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.592, G=0.274, H=0.865, I=160103.3
    L  =SUMIFS(I:I,C:C,C7966,B:B,B7966,E:E,"BCG")   <- as written in L7966  fmt #,##0
        values: L=986223.14
[7967] A="SDN" | C="Sudan" | D="Khartoum" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.782, G=0.54, H=0.943, I=154629.7
    L  =SUMIFS(I:I,C:C,C7967,B:B,B7967,E:E,"BCG")   <- as written in L7967  fmt #,##0
        values: L=952506.29
[7968] A="SDN" | C="Sudan" | D="North Darfur" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.683, G=0.472, H=0.833, I=58104.83
    L  =SUMIFS(I:I,C:C,C7968,B:B,B7968,E:E,"BCG")   <- as written in L7968  fmt #,##0
        values: L=1030564.97
[7969] A="SDN" | C="Sudan" | D="North Darfur" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.703, G=0.511, H=0.849, I=56073.38
    L  =SUMIFS(I:I,C:C,C7969,B:B,B7969,E:E,"BCG")   <- as written in L7969  fmt #,##0
        values: L=1015074.48
[7970] A="SDN" | C="Sudan" | D="North Darfur" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.385, G=0.215, H=0.59, I=54344.82
    L  =SUMIFS(I:I,C:C,C7970,B:B,B7970,E:E,"BCG")   <- as written in L7970  fmt #,##0
        values: L=1003088.99
[7971] A="SDN" | C="Sudan" | D="North Darfur" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.406, G=0.23, H=0.607, I=53452.8
    L  =SUMIFS(I:I,C:C,C7971,B:B,B7971,E:E,"BCG")   <- as written in L7971  fmt #,##0
        values: L=986223.14
[7972] A="SDN" | C="Sudan" | D="North Darfur" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.615, G=0.423, H=0.791, I=51625.36
    L  =SUMIFS(I:I,C:C,C7972,B:B,B7972,E:E,"BCG")   <- as written in L7972  fmt #,##0
        values: L=952506.29
[7973] A="SDN" | C="Sudan" | D="North Kurdufan" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.72, G=0.505, H=0.863, I=55552
    L  =SUMIFS(I:I,C:C,C7973,B:B,B7973,E:E,"BCG")   <- as written in L7973  fmt #,##0
        values: L=1030564.97
[7974] A="SDN" | C="Sudan" | D="North Kurdufan" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.735, G=0.532, H=0.868, I=53582.31
    L  =SUMIFS(I:I,C:C,C7974,B:B,B7974,E:E,"BCG")   <- as written in L7974  fmt #,##0
        values: L=1015074.48
[7975] A="SDN" | C="Sudan" | D="North Kurdufan" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.411, G=0.203, H=0.618, I=51896.68
    L  =SUMIFS(I:I,C:C,C7975,B:B,B7975,E:E,"BCG")   <- as written in L7975  fmt #,##0
        values: L=1003088.99
[7976] A="SDN" | C="Sudan" | D="North Kurdufan" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.435, G=0.233, H=0.632, I=51019.33
    L  =SUMIFS(I:I,C:C,C7976,B:B,B7976,E:E,"BCG")   <- as written in L7976  fmt #,##0
        values: L=986223.14
[7977] A="SDN" | C="Sudan" | D="North Kurdufan" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.652, G=0.429, H=0.819, I=49275.09
    L  =SUMIFS(I:I,C:C,C7977,B:B,B7977,E:E,"BCG")   <- as written in L7977  fmt #,##0
        values: L=952506.29
[7978] A="SDN" | C="Sudan" | D="Northern" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.784, G=0.598, H=0.904, I=17315.31
    L  =SUMIFS(I:I,C:C,C7978,B:B,B7978,E:E,"BCG")   <- as written in L7978  fmt #,##0
        values: L=1030564.97
[7979] A="SDN" | C="Sudan" | D="Northern" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.794, G=0.606, H=0.909, I=17033.85
    L  =SUMIFS(I:I,C:C,C7979,B:B,B7979,E:E,"BCG")   <- as written in L7979  fmt #,##0
        values: L=1015074.48
[7980] A="SDN" | C="Sudan" | D="Northern" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.49, G=0.286, H=0.693, I=16810.92
    L  =SUMIFS(I:I,C:C,C7980,B:B,B7980,E:E,"BCG")   <- as written in L7980  fmt #,##0
        values: L=1003088.99
[7981] A="SDN" | C="Sudan" | D="Northern" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.507, G=0.293, H=0.717, I=16497.84
    L  =SUMIFS(I:I,C:C,C7981,B:B,B7981,E:E,"BCG")   <- as written in L7981  fmt #,##0
        values: L=986223.14
[7982] A="SDN" | C="Sudan" | D="Northern" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.7, G=0.479, H=0.856, I=15933.82
    L  =SUMIFS(I:I,C:C,C7982,B:B,B7982,E:E,"BCG")   <- as written in L7982  fmt #,##0
        values: L=952506.29
[7983] A="SDN" | C="Sudan" | D="Red Sea" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.735, G=0.514, H=0.878, I=27586.62
    L  =SUMIFS(I:I,C:C,C7983,B:B,B7983,E:E,"BCG")   <- as written in L7983  fmt #,##0
        values: L=1030564.97
[7984] A="SDN" | C="Sudan" | D="Red Sea" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.755, G=0.547, H=0.893, I=26526.83
    L  =SUMIFS(I:I,C:C,C7984,B:B,B7984,E:E,"BCG")   <- as written in L7984  fmt #,##0
        values: L=1015074.48
[7985] A="SDN" | C="Sudan" | D="Red Sea" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.447, G=0.225, H=0.684, I=25620.24
    L  =SUMIFS(I:I,C:C,C7985,B:B,B7985,E:E,"BCG")   <- as written in L7985  fmt #,##0
        values: L=1003088.99
[7986] A="SDN" | C="Sudan" | D="Red Sea" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.475, G=0.241, H=0.707, I=25162.51
    L  =SUMIFS(I:I,C:C,C7986,B:B,B7986,E:E,"BCG")   <- as written in L7986  fmt #,##0
        values: L=986223.14
[7987] A="SDN" | C="Sudan" | D="Red Sea" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.69, G=0.461, H=0.87, I=24302.26
    L  =SUMIFS(I:I,C:C,C7987,B:B,B7987,E:E,"BCG")   <- as written in L7987  fmt #,##0
        values: L=952506.29
[7988] A="SDN" | C="Sudan" | D="River Nile" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.796, G=0.606, H=0.907, I=30029.99
    L  =SUMIFS(I:I,C:C,C7988,B:B,B7988,E:E,"BCG")   <- as written in L7988  fmt #,##0
        values: L=1030564.97
[7989] A="SDN" | C="Sudan" | D="River Nile" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.805, G=0.609, H=0.919, I=29239.01
    L  =SUMIFS(I:I,C:C,C7989,B:B,B7989,E:E,"BCG")   <- as written in L7989  fmt #,##0
        values: L=1015074.48
[7990] A="SDN" | C="Sudan" | D="River Nile" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.498, G=0.26, H=0.718, I=28517.4
    L  =SUMIFS(I:I,C:C,C7990,B:B,B7990,E:E,"BCG")   <- as written in L7990  fmt #,##0
        values: L=1003088.99
[7991] A="SDN" | C="Sudan" | D="River Nile" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.518, G=0.295, H=0.714, I=27462.72
    L  =SUMIFS(I:I,C:C,C7991,B:B,B7991,E:E,"BCG")   <- as written in L7991  fmt #,##0
        values: L=986223.14
[7992] A="SDN" | C="Sudan" | D="River Nile" | E="BCG" | J="Sudan" | K="Cambodia" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.723, G=0.509, H=0.864, I=26523.83
    L  =SUMIFS(I:I,C:C,C7992,B:B,B7992,E:E,"BCG")   <- as written in L7992  fmt #,##0
        values: L=952506.29
[7993] A="SDN" | C="Sudan" | D="Sennar" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.743, G=0.517, H=0.913, I=55568.24
    L  =SUMIFS(I:I,C:C,C7993,B:B,B7993,E:E,"BCG")   <- as written in L7993  fmt #,##0
        values: L=1030564.97
[7994] A="SDN" | C="Sudan" | D="Sennar" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.763, G=0.526, H=0.925, I=55273.18
    L  =SUMIFS(I:I,C:C,C7994,B:B,B7994,E:E,"BCG")   <- as written in L7994  fmt #,##0
        values: L=1015074.48
[7995] A="SDN" | C="Sudan" | D="Sennar" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.449, G=0.204, H=0.708, I=55143.61
    L  =SUMIFS(I:I,C:C,C7995,B:B,B7995,E:E,"BCG")   <- as written in L7995  fmt #,##0
        values: L=1003088.99
[7996] A="SDN" | C="Sudan" | D="Sennar" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.476, G=0.213, H=0.748, I=54408.35
    L  =SUMIFS(I:I,C:C,C7996,B:B,B7996,E:E,"BCG")   <- as written in L7996  fmt #,##0
        values: L=986223.14
[7997] A="SDN" | C="Sudan" | D="Sennar" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.692, G=0.43, H=0.889, I=52548.24
    L  =SUMIFS(I:I,C:C,C7997,B:B,B7997,E:E,"BCG")   <- as written in L7997  fmt #,##0
        values: L=952506.29
[7998] A="SDN" | C="Sudan" | D="South Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.686, G=0.445, H=0.846, I=104113.4
    L  =SUMIFS(I:I,C:C,C7998,B:B,B7998,E:E,"BCG")   <- as written in L7998  fmt #,##0
        values: L=1030564.97
[7999] A="SDN" | C="Sudan" | D="South Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.708, G=0.489, H=0.864, I=102184
    L  =SUMIFS(I:I,C:C,C7999,B:B,B7999,E:E,"BCG")   <- as written in L7999  fmt #,##0
        values: L=1015074.48
[8000] A="SDN" | C="Sudan" | D="South Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.391, G=0.177, H=0.597, I=100637.6
    L  =SUMIFS(I:I,C:C,C8000,B:B,B8000,E:E,"BCG")   <- as written in L8000  fmt #,##0
        values: L=1003088.99
[8001] A="SDN" | C="Sudan" | D="South Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.416, G=0.201, H=0.643, I=99003.21
    L  =SUMIFS(I:I,C:C,C8001,B:B,B8001,E:E,"BCG")   <- as written in L8001  fmt #,##0
        values: L=986223.14
[8002] A="SDN" | C="Sudan" | D="South Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.633, G=0.403, H=0.825, I=95618.5
    L  =SUMIFS(I:I,C:C,C8002,B:B,B8002,E:E,"BCG")   <- as written in L8002  fmt #,##0
        values: L=952506.29
[8003] A="SDN" | C="Sudan" | D="South Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.705, G=0.527, H=0.851, I=36465.69
    L  =SUMIFS(I:I,C:C,C8003,B:B,B8003,E:E,"BCG")   <- as written in L8003  fmt #,##0
        values: L=1030564.97
[8004] A="SDN" | C="Sudan" | D="South Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.725, G=0.527, H=0.871, I=36419.06
    L  =SUMIFS(I:I,C:C,C8004,B:B,B8004,E:E,"BCG")   <- as written in L8004  fmt #,##0
        values: L=1015074.48
[8005] A="SDN" | C="Sudan" | D="South Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.405, G=0.205, H=0.624, I=36463.52
    L  =SUMIFS(I:I,C:C,C8005,B:B,B8005,E:E,"BCG")   <- as written in L8005  fmt #,##0
        values: L=1003088.99
[8006] A="SDN" | C="Sudan" | D="South Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.432, G=0.243, H=0.649, I=36032.56
    L  =SUMIFS(I:I,C:C,C8006,B:B,B8006,E:E,"BCG")   <- as written in L8006  fmt #,##0
        values: L=986223.14
[8007] A="SDN" | C="Sudan" | D="South Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.655, G=0.449, H=0.834, I=34800.68
    L  =SUMIFS(I:I,C:C,C8007,B:B,B8007,E:E,"BCG")   <- as written in L8007  fmt #,##0
        values: L=952506.29
[8008] A="SDN" | C:D="Sudan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.751, G=0.706, H=0.792
    L  =SUMIFS(I:I,C:C,C8008,B:B,B8008,E:E,"BCG")   <- as written in L8008  fmt #,##0
        values: L=1030564.97
    I  EMPTY (no value, no formula)
[8009] A="SDN" | C:D="Sudan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.765, G=0.72, H=0.805
    L  =SUMIFS(I:I,C:C,C8009,B:B,B8009,E:E,"BCG")   <- as written in L8009  fmt #,##0
        values: L=1015074.48
    I  EMPTY (no value, no formula)
[8010] A="SDN" | C:D="Sudan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.457, G=0.389, H=0.525
    L  =SUMIFS(I:I,C:C,C8010,B:B,B8010,E:E,"BCG")   <- as written in L8010  fmt #,##0
        values: L=1003088.99
    I  EMPTY (no value, no formula)
[8011] A="SDN" | C:D="Sudan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.479, G=0.408, H=0.559
    L  =SUMIFS(I:I,C:C,C8011,B:B,B8011,E:E,"BCG")   <- as written in L8011  fmt #,##0
        values: L=986223.14
    I  EMPTY (no value, no formula)
[8012] A="SDN" | C:D="Sudan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.687, G=0.605, H=0.763
    L  =SUMIFS(I:I,C:C,C8012,B:B,B8012,E:E,"BCG")   <- as written in L8012  fmt #,##0
        values: L=952506.29
    I  EMPTY (no value, no formula)
[8013] A="SDN" | C="Sudan" | D="West Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.684, G=0.412, H=0.88, I=31770.84
    L  =SUMIFS(I:I,C:C,C8013,B:B,B8013,E:E,"BCG")   <- as written in L8013  fmt #,##0
        values: L=1030564.97
[8014] A="SDN" | C="Sudan" | D="West Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.7, G=0.412, H=0.896, I=31307.62
    L  =SUMIFS(I:I,C:C,C8014,B:B,B8014,E:E,"BCG")   <- as written in L8014  fmt #,##0
        values: L=1015074.48
[8015] A="SDN" | C="Sudan" | D="West Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.382, G=0.146, H=0.653, I=30933.82
    L  =SUMIFS(I:I,C:C,C8015,B:B,B8015,E:E,"BCG")   <- as written in L8015  fmt #,##0
        values: L=1003088.99
[8016] A="SDN" | C="Sudan" | D="West Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.406, G=0.17, H=0.694, I=30446.27
    L  =SUMIFS(I:I,C:C,C8016,B:B,B8016,E:E,"BCG")   <- as written in L8016  fmt #,##0
        values: L=986223.14
[8017] A="SDN" | C="Sudan" | D="West Darfur" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.615, G=0.327, H=0.831, I=29405.38
    L  =SUMIFS(I:I,C:C,C8017,B:B,B8017,E:E,"BCG")   <- as written in L8017  fmt #,##0
        values: L=952506.29
[8018] A="SDN" | C="Sudan" | D="West Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.674, G=0.489, H=0.823, I=61706.9
    L  =SUMIFS(I:I,C:C,C8018,B:B,B8018,E:E,"BCG")   <- as written in L8018  fmt #,##0
        values: L=1030564.97
[8019] A="SDN" | C="Sudan" | D="West Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.697, G=0.509, H=0.844, I=60360.99
    L  =SUMIFS(I:I,C:C,C8019,B:B,B8019,E:E,"BCG")   <- as written in L8019  fmt #,##0
        values: L=1015074.48
[8020] A="SDN" | C="Sudan" | D="West Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.371, G=0.203, H=0.551, I=59279.46
    L  =SUMIFS(I:I,C:C,C8020,B:B,B8020,E:E,"BCG")   <- as written in L8020  fmt #,##0
        values: L=1003088.99
[8021] A="SDN" | C="Sudan" | D="West Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.396, G=0.219, H=0.584, I=58417.85
    L  =SUMIFS(I:I,C:C,C8021,B:B,B8021,E:E,"BCG")   <- as written in L8021  fmt #,##0
        values: L=986223.14
[8022] A="SDN" | C="Sudan" | D="West Kurdufan" | E="BCG" | J="Sudan" | K="Kâmpóng Cham" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.613, G=0.417, H=0.785, I=56420.67
    L  =SUMIFS(I:I,C:C,C8022,B:B,B8022,E:E,"BCG")   <- as written in L8022  fmt #,##0
        values: L=952506.29
[8023] A="SDN" | C="Sudan" | D="White Nile" | E="BCG" | J="Sudan" | K="Kâmpóng Chhnang" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.768, G=0.556, H=0.913, I=66920.19
    L  =SUMIFS(I:I,C:C,C8023,B:B,B8023,E:E,"BCG")   <- as written in L8023  fmt #,##0
        values: L=1030564.97
[8024] A="SDN" | C="Sudan" | D="White Nile" | E="BCG" | J="Sudan" | K="Kâmpóng Chhnang" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.784, G=0.595, H=0.926, I=66133.9
    L  =SUMIFS(I:I,C:C,C8024,B:B,B8024,E:E,"BCG")   <- as written in L8024  fmt #,##0
        values: L=1015074.48
[8025] A="SDN" | C="Sudan" | D="White Nile" | E="BCG" | J="Sudan" | K="Kâmpóng Chhnang" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.475, G=0.228, H=0.726, I=65524.46
    L  =SUMIFS(I:I,C:C,C8025,B:B,B8025,E:E,"BCG")   <- as written in L8025  fmt #,##0
        values: L=1003088.99
[8026] A="SDN" | C="Sudan" | D="White Nile" | E="BCG" | J="Sudan" | K="Kâmpóng Chhnang" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.501, G=0.227, H=0.745, I=64180.18
    L  =SUMIFS(I:I,C:C,C8026,B:B,B8026,E:E,"BCG")   <- as written in L8026  fmt #,##0
        values: L=986223.14
[8027] A="SDN" | C="Sudan" | D="White Nile" | E="BCG" | J="Sudan" | K="Kâmpóng Chhnang" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.713, G=0.449, H=0.893, I=61986
    L  =SUMIFS(I:I,C:C,C8027,B:B,B8027,E:E,"BCG")   <- as written in L8027  fmt #,##0
        values: L=952506.29
[8798] A="TGO" | C="Togo" | D="Centrale" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.985, G=0.968, H=0.994, I=23717.38
    L  =SUMIFS(I:I,C:C,C8798,B:B,B8798,E:E,"BCG")   <- as written in L8798  fmt #,##0
        values: L=232041.4
[8799] A="TGO" | C="Togo" | D="Centrale" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.96, G=0.909, H=0.987, I=23400.75
    L  =SUMIFS(I:I,C:C,C8799,B:B,B8799,E:E,"BCG")   <- as written in L8799  fmt #,##0
        values: L=228735.17
[8800] A="TGO" | C="Togo" | D="Centrale" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.97, G=0.932, H=0.992, I=23157.79
    L  =SUMIFS(I:I,C:C,C8800,B:B,B8800,E:E,"BCG")   <- as written in L8800  fmt #,##0
        values: L=226132.15
[8801] A="TGO" | C="Togo" | D="Centrale" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.992, G=0.979, H=0.998, I=23206.18
    L  =SUMIFS(I:I,C:C,C8801,B:B,B8801,E:E,"BCG")   <- as written in L8801  fmt #,##0
        values: L=226359.24
[8802] A="TGO" | C="Togo" | D="Centrale" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.994, G=0.984, H=0.999, I=23274.97
    L  =SUMIFS(I:I,C:C,C8802,B:B,B8802,E:E,"BCG")   <- as written in L8802  fmt #,##0
        values: L=227030.25
[8803] A="TGO" | C="Togo" | D="Kara" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.971, G=0.943, H=0.988, I=31201.72
    L  =SUMIFS(I:I,C:C,C8803,B:B,B8803,E:E,"BCG")   <- as written in L8803  fmt #,##0
        values: L=232041.4
[8804] A="TGO" | C="Togo" | D="Kara" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.927, G=0.847, H=0.974, I=30498.05
    L  =SUMIFS(I:I,C:C,C8804,B:B,B8804,E:E,"BCG")   <- as written in L8804  fmt #,##0
        values: L=228735.17
[8805] A="TGO" | C="Togo" | D="Kara" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.947, G=0.857, H=0.983, I=29913.07
    L  =SUMIFS(I:I,C:C,C8805,B:B,B8805,E:E,"BCG")   <- as written in L8805  fmt #,##0
        values: L=226132.15
[8806] A="TGO" | C="Togo" | D="Kara" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.985, G=0.954, H=0.996, I=29723.46
    L  =SUMIFS(I:I,C:C,C8806,B:B,B8806,E:E,"BCG")   <- as written in L8806  fmt #,##0
        values: L=226359.24
[8807] A="TGO" | C="Togo" | D="Kara" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.99, G=0.969, H=0.997, I=29811.57
    L  =SUMIFS(I:I,C:C,C8807,B:B,B8807,E:E,"BCG")   <- as written in L8807  fmt #,##0
        values: L=227030.25
[8808] A="TGO" | C="Togo" | D="Maritime" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.996, G=0.991, H=0.999, I=87757.42
    L  =SUMIFS(I:I,C:C,C8808,B:B,B8808,E:E,"BCG")   <- as written in L8808  fmt #,##0
        values: L=232041.4
[8809] A="TGO" | C="Togo" | D="Maritime" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.988, G=0.97, H=0.997, I=86722.42
    L  =SUMIFS(I:I,C:C,C8809,B:B,B8809,E:E,"BCG")   <- as written in L8809  fmt #,##0
        values: L=228735.17
[8810] A="TGO" | C="Togo" | D="Maritime" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.991, G=0.976, H=0.998, I=85928.53
    L  =SUMIFS(I:I,C:C,C8810,B:B,B8810,E:E,"BCG")   <- as written in L8810  fmt #,##0
        values: L=226132.15
[8811] A="TGO" | C="Togo" | D="Maritime" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.997, G=0.992, H=1, I=86188.13
    L  =SUMIFS(I:I,C:C,C8811,B:B,B8811,E:E,"BCG")   <- as written in L8811  fmt #,##0
        values: L=226359.24
[8812] A="TGO" | C="Togo" | D="Maritime" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.998, G=0.994, H=1, I=86443.62
    L  =SUMIFS(I:I,C:C,C8812,B:B,B8812,E:E,"BCG")   <- as written in L8812  fmt #,##0
        values: L=227030.25
[8813] A="TGO" | C="Togo" | D="Plateaux" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.988, G=0.975, H=0.995, I=49929.89
    L  =SUMIFS(I:I,C:C,C8813,B:B,B8813,E:E,"BCG")   <- as written in L8813  fmt #,##0
        values: L=232041.4
[8814] A="TGO" | C="Togo" | D="Plateaux" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.965, G=0.917, H=0.989, I=48990.19
    L  =SUMIFS(I:I,C:C,C8814,B:B,B8814,E:E,"BCG")   <- as written in L8814  fmt #,##0
        values: L=228735.17
[8815] A="TGO" | C="Togo" | D="Plateaux" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.975, G=0.939, H=0.993, I=48209.14
    L  =SUMIFS(I:I,C:C,C8815,B:B,B8815,E:E,"BCG")   <- as written in L8815  fmt #,##0
        values: L=226132.15
[8816] A="TGO" | C="Togo" | D="Plateaux" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.993, G=0.982, H=0.998, I=48036.26
    L  =SUMIFS(I:I,C:C,C8816,B:B,B8816,E:E,"BCG")   <- as written in L8816  fmt #,##0
        values: L=226359.24
[8817] A="TGO" | C="Togo" | D="Plateaux" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.995, G=0.985, H=0.999, I=48178.66
    L  =SUMIFS(I:I,C:C,C8817,B:B,B8817,E:E,"BCG")   <- as written in L8817  fmt #,##0
        values: L=227030.25
[8818] A="TGO" | C="Togo" | D="Savanes" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.986, G=0.974, H=0.995, I=39434.99
    L  =SUMIFS(I:I,C:C,C8818,B:B,B8818,E:E,"BCG")   <- as written in L8818  fmt #,##0
        values: L=232041.4
[8819] A="TGO" | C="Togo" | D="Savanes" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.96, G=0.906, H=0.985, I=39123.76
    L  =SUMIFS(I:I,C:C,C8819,B:B,B8819,E:E,"BCG")   <- as written in L8819  fmt #,##0
        values: L=228735.17
[8820] A="TGO" | C="Togo" | D="Savanes" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.969, G=0.925, H=0.991, I=38923.62
    L  =SUMIFS(I:I,C:C,C8820,B:B,B8820,E:E,"BCG")   <- as written in L8820  fmt #,##0
        values: L=226132.15
[8821] A="TGO" | C="Togo" | D="Savanes" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.991, G=0.971, H=0.998, I=39205.21
    L  =SUMIFS(I:I,C:C,C8821,B:B,B8821,E:E,"BCG")   <- as written in L8821  fmt #,##0
        values: L=226359.24
[8822] A="TGO" | C="Togo" | D="Savanes" | E="BCG" | J="Togo" | K="Est" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.994, G=0.982, H=0.999, I=39321.43
    L  =SUMIFS(I:I,C:C,C8822,B:B,B8822,E:E,"BCG")   <- as written in L8822  fmt #,##0
        values: L=227030.25
[8823] A="TGO" | C:D="Togo" | E="BCG" | J="Togo" | K="Extrême-Nord" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.988, G=0.98, H=0.993
    L  =SUMIFS(I:I,C:C,C8823,B:B,B8823,E:E,"BCG")   <- as written in L8823  fmt #,##0
        values: L=232041.4
    I  EMPTY (no value, no formula)
[8824] A="TGO" | C:D="Togo" | E="BCG" | J="Togo" | K="Extrême-Nord" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.967, G=0.942, H=0.983
    L  =SUMIFS(I:I,C:C,C8824,B:B,B8824,E:E,"BCG")   <- as written in L8824  fmt #,##0
        values: L=228735.17
    I  EMPTY (no value, no formula)
[8825] A="TGO" | C:D="Togo" | E="BCG" | J="Togo" | K="Extrême-Nord" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.976, G=0.954, H=0.988
    L  =SUMIFS(I:I,C:C,C8825,B:B,B8825,E:E,"BCG")   <- as written in L8825  fmt #,##0
        values: L=226132.15
    I  EMPTY (no value, no formula)
[8826] A="TGO" | C:D="Togo" | E="BCG" | J="Togo" | K="Extrême-Nord" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.993, G=0.986, H=0.997
    L  =SUMIFS(I:I,C:C,C8826,B:B,B8826,E:E,"BCG")   <- as written in L8826  fmt #,##0
        values: L=226359.24
    I  EMPTY (no value, no formula)
[8827] A="TGO" | C:D="Togo" | E="BCG" | J="Togo" | K="Extrême-Nord" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.995, G=0.989, H=0.998
    L  =SUMIFS(I:I,C:C,C8827,B:B,B8827,E:E,"BCG")   <- as written in L8827  fmt #,##0
        values: L=227030.25
    I  EMPTY (no value, no formula)
[9013] A="UGA" | C="Uganda" | D="Abim" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.902, G=0.786, H=0.962, I=5827.93
    L  =SUMIFS(I:I,C:C,C9013,B:B,B9013,E:E,"BCG")   <- as written in L9013  fmt #,##0
        values: L=1616524.19
[9014] A="UGA" | C="Uganda" | D="Abim" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.866, G=0.675, H=0.958, I=5881.21
    L  =SUMIFS(I:I,C:C,C9014,B:B,B9014,E:E,"BCG")   <- as written in L9014  fmt #,##0
        values: L=1631296.62
[9015] A="UGA" | C="Uganda" | D="Abim" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.922, G=0.773, H=0.982, I=5940.48
    L  =SUMIFS(I:I,C:C,C9015,B:B,B9015,E:E,"BCG")   <- as written in L9015  fmt #,##0
        values: L=1647780.69
[9016] A="UGA" | C="Uganda" | D="Abim" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.921, G=0.759, H=0.985, I=6052.92
    L  =SUMIFS(I:I,C:C,C9016,B:B,B9016,E:E,"BCG")   <- as written in L9016  fmt #,##0
        values: L=1679061.51
[9017] A="UGA" | C="Uganda" | D="Abim" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.852, G=0.59, H=0.967, I=6163.98
    L  =SUMIFS(I:I,C:C,C9017,B:B,B9017,E:E,"BCG")   <- as written in L9017  fmt #,##0
        values: L=1709867.88
[9018] A="UGA" | C="Uganda" | D="Adjumani" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.924, G=0.819, H=0.978, I=9798.82
    L  =SUMIFS(I:I,C:C,C9018,B:B,B9018,E:E,"BCG")   <- as written in L9018  fmt #,##0
        values: L=1616524.19
[9019] A="UGA" | C="Uganda" | D="Adjumani" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.892, G=0.726, H=0.97, I=9887.19
    L  =SUMIFS(I:I,C:C,C9019,B:B,B9019,E:E,"BCG")   <- as written in L9019  fmt #,##0
        values: L=1631296.62
[9020] A="UGA" | C="Uganda" | D="Adjumani" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.938, G=0.827, H=0.986, I=9985.31
    L  =SUMIFS(I:I,C:C,C9020,B:B,B9020,E:E,"BCG")   <- as written in L9020  fmt #,##0
        values: L=1647780.69
[9021] A="UGA" | C="Uganda" | D="Adjumani" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.935, G=0.824, H=0.987, I=10182.02
    L  =SUMIFS(I:I,C:C,C9021,B:B,B9021,E:E,"BCG")   <- as written in L9021  fmt #,##0
        values: L=1679061.51
[9022] A="UGA" | C="Uganda" | D="Adjumani" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.877, G=0.675, H=0.972, I=10368.84
    L  =SUMIFS(I:I,C:C,C9022,B:B,B9022,E:E,"BCG")   <- as written in L9022  fmt #,##0
        values: L=1709867.88
[9023] A="UGA" | C="Uganda" | D="Agago" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.914, G=0.802, H=0.97, I=9606.49
    L  =SUMIFS(I:I,C:C,C9023,B:B,B9023,E:E,"BCG")   <- as written in L9023  fmt #,##0
        values: L=1616524.19
[9024] A="UGA" | C="Uganda" | D="Agago" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.882, G=0.722, H=0.966, I=9694.31
    L  =SUMIFS(I:I,C:C,C9024,B:B,B9024,E:E,"BCG")   <- as written in L9024  fmt #,##0
        values: L=1631296.62
[9025] A="UGA" | C="Uganda" | D="Agago" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.932, G=0.8, H=0.984, I=9792.01
    L  =SUMIFS(I:I,C:C,C9025,B:B,B9025,E:E,"BCG")   <- as written in L9025  fmt #,##0
        values: L=1647780.69
[9026] A="UGA" | C="Uganda" | D="Agago" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.93, G=0.795, H=0.985, I=9977.35
    L  =SUMIFS(I:I,C:C,C9026,B:B,B9026,E:E,"BCG")   <- as written in L9026  fmt #,##0
        values: L=1679061.51
[9027] A="UGA" | C="Uganda" | D="Agago" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.867, G=0.63, H=0.972, I=10160.41
    L  =SUMIFS(I:I,C:C,C9027,B:B,B9027,E:E,"BCG")   <- as written in L9027  fmt #,##0
        values: L=1709867.88
[9028] A="UGA" | C="Uganda" | D="Alebtong" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.929, G=0.852, H=0.976, I=9997.61
    L  =SUMIFS(I:I,C:C,C9028,B:B,B9028,E:E,"BCG")   <- as written in L9028  fmt #,##0
        values: L=1616524.19
[9029] A="UGA" | C="Uganda" | D="Alebtong" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.902, G=0.783, H=0.972, I=10089
    L  =SUMIFS(I:I,C:C,C9029,B:B,B9029,E:E,"BCG")   <- as written in L9029  fmt #,##0
        values: L=1631296.62
[9030] A="UGA" | C="Uganda" | D="Alebtong" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.944, G=0.854, H=0.988, I=10190.69
    L  =SUMIFS(I:I,C:C,C9030,B:B,B9030,E:E,"BCG")   <- as written in L9030  fmt #,##0
        values: L=1647780.69
[9031] A="UGA" | C="Uganda" | D="Alebtong" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.94, G=0.834, H=0.988, I=10383.58
    L  =SUMIFS(I:I,C:C,C9031,B:B,B9031,E:E,"BCG")   <- as written in L9031  fmt #,##0
        values: L=1679061.51
[9032] A="UGA" | C="Uganda" | D="Alebtong" | E="BCG" | J="Uganda" | K="Sud" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.882, G=0.676, H=0.977, I=10574.09
    L  =SUMIFS(I:I,C:C,C9032,B:B,B9032,E:E,"BCG")   <- as written in L9032  fmt #,##0
        values: L=1709867.88
[9033] A="UGA" | C="Uganda" | D="Amolatar" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.929, G=0.823, H=0.981, I=6467.98
    L  =SUMIFS(I:I,C:C,C9033,B:B,B9033,E:E,"BCG")   <- as written in L9033  fmt #,##0
        values: L=1616524.19
[9034] A="UGA" | C="Uganda" | D="Amolatar" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.904, G=0.762, H=0.98, I=6527.11
    L  =SUMIFS(I:I,C:C,C9034,B:B,B9034,E:E,"BCG")   <- as written in L9034  fmt #,##0
        values: L=1631296.62
[9035] A="UGA" | C="Uganda" | D="Amolatar" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.944, G=0.837, H=0.991, I=6592.89
    L  =SUMIFS(I:I,C:C,C9035,B:B,B9035,E:E,"BCG")   <- as written in L9035  fmt #,##0
        values: L=1647780.69
[9036] A="UGA" | C="Uganda" | D="Amolatar" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.941, G=0.832, H=0.989, I=6717.68
    L  =SUMIFS(I:I,C:C,C9036,B:B,B9036,E:E,"BCG")   <- as written in L9036  fmt #,##0
        values: L=1679061.51
[9037] A="UGA" | C="Uganda" | D="Amolatar" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.884, G=0.692, H=0.978, I=6840.94
    L  =SUMIFS(I:I,C:C,C9037,B:B,B9037,E:E,"BCG")   <- as written in L9037  fmt #,##0
        values: L=1709867.88
[9038] A="UGA" | C="Uganda" | D="Amudat" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.865, G=0.754, H=0.93, I=4626.21
    L  =SUMIFS(I:I,C:C,C9038,B:B,B9038,E:E,"BCG")   <- as written in L9038  fmt #,##0
        values: L=1616524.19
[9039] A="UGA" | C="Uganda" | D="Amudat" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.83, G=0.664, H=0.933, I=4667.5
    L  =SUMIFS(I:I,C:C,C9039,B:B,B9039,E:E,"BCG")   <- as written in L9039  fmt #,##0
        values: L=1631296.62
[9040] A="UGA" | C="Uganda" | D="Amudat" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.898, G=0.765, H=0.968, I=4714.29
    L  =SUMIFS(I:I,C:C,C9040,B:B,B9040,E:E,"BCG")   <- as written in L9040  fmt #,##0
        values: L=1647780.69
[9041] A="UGA" | C="Uganda" | D="Amudat" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.899, G=0.756, H=0.972, I=4803.44
    L  =SUMIFS(I:I,C:C,C9041,B:B,B9041,E:E,"BCG")   <- as written in L9041  fmt #,##0
        values: L=1679061.51
[9042] A="UGA" | C="Uganda" | D="Amudat" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.821, G=0.628, H=0.95, I=4891.57
    L  =SUMIFS(I:I,C:C,C9042,B:B,B9042,E:E,"BCG")   <- as written in L9042  fmt #,##0
        values: L=1709867.88
[9043] A="UGA" | C="Uganda" | D="Amuria" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.945, G=0.889, H=0.983, I=9227.63
    L  =SUMIFS(I:I,C:C,C9043,B:B,B9043,E:E,"BCG")   <- as written in L9043  fmt #,##0
        values: L=1616524.19
[9044] A="UGA" | C="Uganda" | D="Amuria" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.921, G=0.823, H=0.981, I=9311.99
    L  =SUMIFS(I:I,C:C,C9044,B:B,B9044,E:E,"BCG")   <- as written in L9044  fmt #,##0
        values: L=1631296.62
[9045] A="UGA" | C="Uganda" | D="Amuria" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.955, G=0.888, H=0.991, I=9405.84
    L  =SUMIFS(I:I,C:C,C9045,B:B,B9045,E:E,"BCG")   <- as written in L9045  fmt #,##0
        values: L=1647780.69
[9046] A="UGA" | C="Uganda" | D="Amuria" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.952, G=0.859, H=0.99, I=9583.87
    L  =SUMIFS(I:I,C:C,C9046,B:B,B9046,E:E,"BCG")   <- as written in L9046  fmt #,##0
        values: L=1679061.51
[9047] A="UGA" | C="Uganda" | D="Amuria" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.903, G=0.718, H=0.982, I=9759.71
    L  =SUMIFS(I:I,C:C,C9047,B:B,B9047,E:E,"BCG")   <- as written in L9047  fmt #,##0
        values: L=1709867.88
[9048] A="UGA" | C="Uganda" | D="Amuru" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.935, G=0.856, H=0.979, I=8896.3
    L  =SUMIFS(I:I,C:C,C9048,B:B,B9048,E:E,"BCG")   <- as written in L9048  fmt #,##0
        values: L=1616524.19
[9049] A="UGA" | C="Uganda" | D="Amuru" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.908, G=0.795, H=0.973, I=8977
    L  =SUMIFS(I:I,C:C,C9049,B:B,B9049,E:E,"BCG")   <- as written in L9049  fmt #,##0
        values: L=1631296.62
[9050] A="UGA" | C="Uganda" | D="Amuru" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.945, G=0.851, H=0.987, I=9066.68
    L  =SUMIFS(I:I,C:C,C9050,B:B,B9050,E:E,"BCG")   <- as written in L9050  fmt #,##0
        values: L=1647780.69
[9051] A="UGA" | C="Uganda" | D="Amuru" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.941, G=0.821, H=0.987, I=9242.3
    L  =SUMIFS(I:I,C:C,C9051,B:B,B9051,E:E,"BCG")   <- as written in L9051  fmt #,##0
        values: L=1679061.51
[9052] A="UGA" | C="Uganda" | D="Amuru" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.887, G=0.709, H=0.973, I=9411.87
    L  =SUMIFS(I:I,C:C,C9052,B:B,B9052,E:E,"BCG")   <- as written in L9052  fmt #,##0
        values: L=1709867.88
[9053] A="UGA" | C="Uganda" | D="Apac" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.936, G=0.848, H=0.981, I=7788.79
    L  =SUMIFS(I:I,C:C,C9053,B:B,B9053,E:E,"BCG")   <- as written in L9053  fmt #,##0
        values: L=1616524.19
[9054] A="UGA" | C="Uganda" | D="Apac" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.912, G=0.782, H=0.977, I=7860
    L  =SUMIFS(I:I,C:C,C9054,B:B,B9054,E:E,"BCG")   <- as written in L9054  fmt #,##0
        values: L=1631296.62
[9055] A="UGA" | C="Uganda" | D="Apac" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.949, G=0.866, H=0.992, I=7939.21
    L  =SUMIFS(I:I,C:C,C9055,B:B,B9055,E:E,"BCG")   <- as written in L9055  fmt #,##0
        values: L=1647780.69
[9056] A="UGA" | C="Uganda" | D="Apac" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.945, G=0.836, H=0.99, I=8089.49
    L  =SUMIFS(I:I,C:C,C9056,B:B,B9056,E:E,"BCG")   <- as written in L9056  fmt #,##0
        values: L=1679061.51
[9057] A="UGA" | C="Uganda" | D="Apac" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.889, G=0.689, H=0.98, I=8237.91
    L  =SUMIFS(I:I,C:C,C9057,B:B,B9057,E:E,"BCG")   <- as written in L9057  fmt #,##0
        values: L=1709867.88
[9058] A="UGA" | C="Uganda" | D="Arua" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.897, G=0.832, H=0.941, I=33536.55
    L  =SUMIFS(I:I,C:C,C9058,B:B,B9058,E:E,"BCG")   <- as written in L9058  fmt #,##0
        values: L=1616524.19
[9059] A="UGA" | C="Uganda" | D="Arua" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.869, G=0.784, H=0.925, I=33846.79
    L  =SUMIFS(I:I,C:C,C9059,B:B,B9059,E:E,"BCG")   <- as written in L9059  fmt #,##0
        values: L=1631296.62
[9060] A="UGA" | C="Uganda" | D="Arua" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.926, G=0.847, H=0.974, I=34194.15
    L  =SUMIFS(I:I,C:C,C9060,B:B,B9060,E:E,"BCG")   <- as written in L9060  fmt #,##0
        values: L=1647780.69
[9061] A="UGA" | C="Uganda" | D="Arua" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.925, G=0.808, H=0.979, I=34847.81
    L  =SUMIFS(I:I,C:C,C9061,B:B,B9061,E:E,"BCG")   <- as written in L9061  fmt #,##0
        values: L=1679061.51
[9062] A="UGA" | C="Uganda" | D="Arua" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.857, G=0.652, H=0.959, I=35487.17
    L  =SUMIFS(I:I,C:C,C9062,B:B,B9062,E:E,"BCG")   <- as written in L9062  fmt #,##0
        values: L=1709867.88
[9063] A="UGA" | C="Uganda" | D="Budaka" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2021, F=0.931, G=0.869, H=0.97, I=11099.85
    L  =SUMIFS(I:I,C:C,C9063,B:B,B9063,E:E,"BCG")   <- as written in L9063  fmt #,##0
        values: L=1616524.19
[9064] A="UGA" | C="Uganda" | D="Budaka" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2022, F=0.903, G=0.786, H=0.967, I=11201.32
    L  =SUMIFS(I:I,C:C,C9064,B:B,B9064,E:E,"BCG")   <- as written in L9064  fmt #,##0
        values: L=1631296.62
[9065] A="UGA" | C="Uganda" | D="Budaka" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2023, F=0.948, G=0.861, H=0.987, I=11314.22
    L  =SUMIFS(I:I,C:C,C9065,B:B,B9065,E:E,"BCG")   <- as written in L9065  fmt #,##0
        values: L=1647780.69
[9066] A="UGA" | C="Uganda" | D="Budaka" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2024, F=0.944, G=0.845, H=0.99, I=11528.37
    L  =SUMIFS(I:I,C:C,C9066,B:B,B9066,E:E,"BCG")   <- as written in L9066  fmt #,##0
        values: L=1679061.51
[9067] A="UGA" | C="Uganda" | D="Budaka" | E="BCG" | J="Uganda" | K="Sud-Ouest" | M="Preparatory transition phase"
    B,F:I  entered values: B=2025, F=0.89, G=0.71, H=0.977, I=11739.89
    L  =SUMIFS(I:I,C:C,C9067,B:B,B9067,E:E,"BCG")   <- as written in L9067  fmt #,##0
        values: L=1709867.88
[9068] A="UGA" | C="Uganda" | D="Bududa" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.959, G=0.91, H=0.986, I=8265.97
    L  =SUMIFS(I:I,C:C,C9068,B:B,B9068,E:E,"BCG")   <- as written in L9068  fmt #,##0
        values: L=1616524.19
[9069] A="UGA" | C="Uganda" | D="Bududa" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.94, G=0.868, H=0.984, I=8341.54
    L  =SUMIFS(I:I,C:C,C9069,B:B,B9069,E:E,"BCG")   <- as written in L9069  fmt #,##0
        values: L=1631296.62
[9070] A="UGA" | C="Uganda" | D="Bududa" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.966, G=0.906, H=0.993, I=8425.61
    L  =SUMIFS(I:I,C:C,C9070,B:B,B9070,E:E,"BCG")   <- as written in L9070  fmt #,##0
        values: L=1647780.69
[9071] A="UGA" | C="Uganda" | D="Bududa" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.962, G=0.882, H=0.993, I=8585.09
    L  =SUMIFS(I:I,C:C,C9071,B:B,B9071,E:E,"BCG")   <- as written in L9071  fmt #,##0
        values: L=1679061.51
[9072] A="UGA" | C="Uganda" | D="Bududa" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.92, G=0.769, H=0.984, I=8742.6
    L  =SUMIFS(I:I,C:C,C9072,B:B,B9072,E:E,"BCG")   <- as written in L9072  fmt #,##0
        values: L=1709867.88
[9073] A="UGA" | C="Uganda" | D="Bugiri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.913, G=0.826, H=0.962, I=19494.87
    L  =SUMIFS(I:I,C:C,C9073,B:B,B9073,E:E,"BCG")   <- as written in L9073  fmt #,##0
        values: L=1616524.19
[9074] A="UGA" | C="Uganda" | D="Bugiri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.882, G=0.733, H=0.962, I=19673.09
    L  =SUMIFS(I:I,C:C,C9074,B:B,B9074,E:E,"BCG")   <- as written in L9074  fmt #,##0
        values: L=1631296.62
[9075] A="UGA" | C="Uganda" | D="Bugiri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.936, G=0.826, H=0.984, I=19871.36
    L  =SUMIFS(I:I,C:C,C9075,B:B,B9075,E:E,"BCG")   <- as written in L9075  fmt #,##0
        values: L=1647780.69
[9076] A="UGA" | C="Uganda" | D="Bugiri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.935, G=0.824, H=0.987, I=20247.49
    L  =SUMIFS(I:I,C:C,C9076,B:B,B9076,E:E,"BCG")   <- as written in L9076  fmt #,##0
        values: L=1679061.51
[9077] A="UGA" | C="Uganda" | D="Bugiri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.88, G=0.679, H=0.974, I=20618.98
    L  =SUMIFS(I:I,C:C,C9077,B:B,B9077,E:E,"BCG")   <- as written in L9077  fmt #,##0
        values: L=1709867.88
[9078] A="UGA" | C="Uganda" | D="Bugweri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.911, G=0.836, H=0.958, I=7631.57
    L  =SUMIFS(I:I,C:C,C9078,B:B,B9078,E:E,"BCG")   <- as written in L9078  fmt #,##0
        values: L=1616524.19
[9079] A="UGA" | C="Uganda" | D="Bugweri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.879, G=0.744, H=0.959, I=7701.33
    L  =SUMIFS(I:I,C:C,C9079,B:B,B9079,E:E,"BCG")   <- as written in L9079  fmt #,##0
        values: L=1631296.62
[9080] A="UGA" | C="Uganda" | D="Bugweri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.936, G=0.823, H=0.983, I=7778.95
    L  =SUMIFS(I:I,C:C,C9080,B:B,B9080,E:E,"BCG")   <- as written in L9080  fmt #,##0
        values: L=1647780.69
[9081] A="UGA" | C="Uganda" | D="Bugweri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.934, G=0.827, H=0.984, I=7926.19
    L  =SUMIFS(I:I,C:C,C9081,B:B,B9081,E:E,"BCG")   <- as written in L9081  fmt #,##0
        values: L=1679061.51
[9082] A="UGA" | C="Uganda" | D="Bugweri" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.878, G=0.687, H=0.972, I=8071.62
    L  =SUMIFS(I:I,C:C,C9082,B:B,B9082,E:E,"BCG")   <- as written in L9082  fmt #,##0
        values: L=1709867.88
[9083] A="UGA" | C="Uganda" | D="Buhweju" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.901, G=0.794, H=0.96, I=5547.65
    L  =SUMIFS(I:I,C:C,C9083,B:B,B9083,E:E,"BCG")   <- as written in L9083  fmt #,##0
        values: L=1616524.19
[9084] A="UGA" | C="Uganda" | D="Buhweju" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.868, G=0.728, H=0.958, I=5598.37
    L  =SUMIFS(I:I,C:C,C9084,B:B,B9084,E:E,"BCG")   <- as written in L9084  fmt #,##0
        values: L=1631296.62
[9085] A="UGA" | C="Uganda" | D="Buhweju" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.927, G=0.798, H=0.981, I=5654.79
    L  =SUMIFS(I:I,C:C,C9085,B:B,B9085,E:E,"BCG")   <- as written in L9085  fmt #,##0
        values: L=1647780.69
[9086] A="UGA" | C="Uganda" | D="Buhweju" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.925, G=0.797, H=0.983, I=5761.83
    L  =SUMIFS(I:I,C:C,C9086,B:B,B9086,E:E,"BCG")   <- as written in L9086  fmt #,##0
        values: L=1679061.51
[9087] A="UGA" | C="Uganda" | D="Buhweju" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.859, G=0.62, H=0.97, I=5867.54
    L  =SUMIFS(I:I,C:C,C9087,B:B,B9087,E:E,"BCG")   <- as written in L9087  fmt #,##0
        values: L=1709867.88
[9088] A="UGA" | C="Uganda" | D="Buikwe" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.897, G=0.786, H=0.959, I=16709.96
    L  =SUMIFS(I:I,C:C,C9088,B:B,B9088,E:E,"BCG")   <- as written in L9088  fmt #,##0
        values: L=1616524.19
[9089] A="UGA" | C="Uganda" | D="Buikwe" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.864, G=0.685, H=0.961, I=16862.71
    L  =SUMIFS(I:I,C:C,C9089,B:B,B9089,E:E,"BCG")   <- as written in L9089  fmt #,##0
        values: L=1631296.62
[9090] A="UGA" | C="Uganda" | D="Buikwe" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.929, G=0.813, H=0.984, I=17032.66
    L  =SUMIFS(I:I,C:C,C9090,B:B,B9090,E:E,"BCG")   <- as written in L9090  fmt #,##0
        values: L=1647780.69
[9091] A="UGA" | C="Uganda" | D="Buikwe" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.93, G=0.807, H=0.987, I=17355.06
    L  =SUMIFS(I:I,C:C,C9091,B:B,B9091,E:E,"BCG")   <- as written in L9091  fmt #,##0
        values: L=1679061.51
[9092] A="UGA" | C="Uganda" | D="Buikwe" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.87, G=0.665, H=0.975, I=17673.48
    L  =SUMIFS(I:I,C:C,C9092,B:B,B9092,E:E,"BCG")   <- as written in L9092  fmt #,##0
        values: L=1709867.88
[9093] A="UGA" | C="Uganda" | D="Bukedea" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.948, G=0.883, H=0.982, I=11359.55
    L  =SUMIFS(I:I,C:C,C9093,B:B,B9093,E:E,"BCG")   <- as written in L9093  fmt #,##0
        values: L=1616524.19
[9094] A="UGA" | C="Uganda" | D="Bukedea" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.924, G=0.812, H=0.976, I=11463.39
    L  =SUMIFS(I:I,C:C,C9094,B:B,B9094,E:E,"BCG")   <- as written in L9094  fmt #,##0
        values: L=1631296.62
[9095] A="UGA" | C="Uganda" | D="Bukedea" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.956, G=0.862, H=0.991, I=11578.93
    L  =SUMIFS(I:I,C:C,C9095,B:B,B9095,E:E,"BCG")   <- as written in L9095  fmt #,##0
        values: L=1647780.69
[9096] A="UGA" | C="Uganda" | D="Bukedea" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.953, G=0.845, H=0.99, I=11798.09
    L  =SUMIFS(I:I,C:C,C9096,B:B,B9096,E:E,"BCG")   <- as written in L9096  fmt #,##0
        values: L=1679061.51
[9097] A="UGA" | C="Uganda" | D="Bukedea" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.903, G=0.712, H=0.982, I=12014.56
    L  =SUMIFS(I:I,C:C,C9097,B:B,B9097,E:E,"BCG")   <- as written in L9097  fmt #,##0
        values: L=1709867.88
[9098] A="UGA" | C="Uganda" | D="Bukomansimbi" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2021, F=0.881, G=0.764, H=0.947, I=5336.68
    L  =SUMIFS(I:I,C:C,C9098,B:B,B9098,E:E,"BCG")   <- as written in L9098  fmt #,##0
        values: L=1616524.19
[9099] A="UGA" | C="Uganda" | D="Bukomansimbi" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2022, F=0.847, G=0.681, H=0.948, I=5385.47
    L  =SUMIFS(I:I,C:C,C9099,B:B,B9099,E:E,"BCG")   <- as written in L9099  fmt #,##0
        values: L=1631296.62
[9100] A="UGA" | C="Uganda" | D="Bukomansimbi" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2023, F=0.918, G=0.784, H=0.98, I=5439.74
    L  =SUMIFS(I:I,C:C,C9100,B:B,B9100,E:E,"BCG")   <- as written in L9100  fmt #,##0
        values: L=1647780.69
[9101] A="UGA" | C="Uganda" | D="Bukomansimbi" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2024, F=0.918, G=0.791, H=0.982, I=5542.71
    L  =SUMIFS(I:I,C:C,C9101,B:B,B9101,E:E,"BCG")   <- as written in L9101  fmt #,##0
        values: L=1679061.51
[9102] A="UGA" | C="Uganda" | D="Bukomansimbi" | E="BCG" | J="Uganda" | K="Canada"
    B,F:I  entered values: B=2025, F=0.852, G=0.625, H=0.967, I=5644.4
    L  =SUMIFS(I:I,C:C,C9102,B:B,B9102,E:E,"BCG")   <- as written in L9102  fmt #,##0
        values: L=1709867.88
[9103] A="UGA" | C="Uganda" | D="Bukwo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2021, F=0.932, G=0.835, H=0.981, I=4914.2
    L  =SUMIFS(I:I,C:C,C9103,B:B,B9103,E:E,"BCG")   <- as written in L9103  fmt #,##0
        values: L=1616524.19
[9104] A="UGA" | C="Uganda" | D="Bukwo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2022, F=0.906, G=0.766, H=0.978, I=4958.63
    L  =SUMIFS(I:I,C:C,C9104,B:B,B9104,E:E,"BCG")   <- as written in L9104  fmt #,##0
        values: L=1631296.62
[9105] A="UGA" | C="Uganda" | D="Bukwo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2023, F=0.945, G=0.846, H=0.99, I=5008.48
    L  =SUMIFS(I:I,C:C,C9105,B:B,B9105,E:E,"BCG")   <- as written in L9105  fmt #,##0
        values: L=1647780.69
[9106] A="UGA" | C="Uganda" | D="Bukwo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2024, F=0.942, G=0.814, H=0.992, I=5103.24
    L  =SUMIFS(I:I,C:C,C9106,B:B,B9106,E:E,"BCG")   <- as written in L9106  fmt #,##0
        values: L=1679061.51
[9107] A="UGA" | C="Uganda" | D="Bukwo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2025, F=0.886, G=0.683, H=0.981, I=5196.87
    L  =SUMIFS(I:I,C:C,C9107,B:B,B9107,E:E,"BCG")   <- as written in L9107  fmt #,##0
        values: L=1709867.88
[9108] A="UGA" | C="Uganda" | D="Bulambuli" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2021, F=0.95, G=0.894, H=0.982, I=6771.5
    L  =SUMIFS(I:I,C:C,C9108,B:B,B9108,E:E,"BCG")   <- as written in L9108  fmt #,##0
        values: L=1616524.19
[9109] A="UGA" | C="Uganda" | D="Bulambuli" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2022, F=0.928, G=0.83, H=0.978, I=6833.41
    L  =SUMIFS(I:I,C:C,C9109,B:B,B9109,E:E,"BCG")   <- as written in L9109  fmt #,##0
        values: L=1631296.62
[9110] A="UGA" | C="Uganda" | D="Bulambuli" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2023, F=0.959, G=0.883, H=0.99, I=6902.28
    L  =SUMIFS(I:I,C:C,C9110,B:B,B9110,E:E,"BCG")   <- as written in L9110  fmt #,##0
        values: L=1647780.69
[9111] A="UGA" | C="Uganda" | D="Bulambuli" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2024, F=0.955, G=0.862, H=0.99, I=7032.92
    L  =SUMIFS(I:I,C:C,C9111,B:B,B9111,E:E,"BCG")   <- as written in L9111  fmt #,##0
        values: L=1679061.51
[9112] A="UGA" | C="Uganda" | D="Bulambuli" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2025, F=0.907, G=0.712, H=0.981, I=7161.96
    L  =SUMIFS(I:I,C:C,C9112,B:B,B9112,E:E,"BCG")   <- as written in L9112  fmt #,##0
        values: L=1709867.88
[9113] A="UGA" | C="Uganda" | D="Buliisa" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2021, F=0.926, G=0.864, H=0.967, I=6470.52
    L  =SUMIFS(I:I,C:C,C9113,B:B,B9113,E:E,"BCG")   <- as written in L9113  fmt #,##0
        values: L=1616524.19
[9114] A="UGA" | C="Uganda" | D="Buliisa" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2022, F=0.914, G=0.835, H=0.964, I=6529.67
    L  =SUMIFS(I:I,C:C,C9114,B:B,B9114,E:E,"BCG")   <- as written in L9114  fmt #,##0
        values: L=1631296.62
[9115] A="UGA" | C="Uganda" | D="Buliisa" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2023, F=0.951, G=0.879, H=0.984, I=6595.48
    L  =SUMIFS(I:I,C:C,C9115,B:B,B9115,E:E,"BCG")   <- as written in L9115  fmt #,##0
        values: L=1647780.69
[9116] A="UGA" | C="Uganda" | D="Buliisa" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2024, F=0.947, G=0.855, H=0.985, I=6720.32
    L  =SUMIFS(I:I,C:C,C9116,B:B,B9116,E:E,"BCG")   <- as written in L9116  fmt #,##0
        values: L=1679061.51
[9117] A="UGA" | C="Uganda" | D="Buliisa" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2025, F=0.892, G=0.714, H=0.972, I=6843.62
    L  =SUMIFS(I:I,C:C,C9117,B:B,B9117,E:E,"BCG")   <- as written in L9117  fmt #,##0
        values: L=1709867.88
[9118] A="UGA" | C="Uganda" | D="Bundibugyo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2021, F=0.909, G=0.869, H=0.938, I=11539.21
    L  =SUMIFS(I:I,C:C,C9118,B:B,B9118,E:E,"BCG")   <- as written in L9118  fmt #,##0
        values: L=1616524.19
[9119] A="UGA" | C="Uganda" | D="Bundibugyo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2022, F=0.872, G=0.814, H=0.917, I=11648.51
    L  =SUMIFS(I:I,C:C,C9119,B:B,B9119,E:E,"BCG")   <- as written in L9119  fmt #,##0
        values: L=1631296.62
[9120] A="UGA" | C="Uganda" | D="Bundibugyo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2023, F=0.93, G=0.853, H=0.974, I=11771.43
    L  =SUMIFS(I:I,C:C,C9120,B:B,B9120,E:E,"BCG")   <- as written in L9120  fmt #,##0
        values: L=1647780.69
[9121] A="UGA" | C="Uganda" | D="Bundibugyo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2024, F=0.926, G=0.836, H=0.98, I=12000.5
    L  =SUMIFS(I:I,C:C,C9121,B:B,B9121,E:E,"BCG")   <- as written in L9121  fmt #,##0
        values: L=1679061.51
[9122] A="UGA" | C="Uganda" | D="Bundibugyo" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2025, F=0.862, G=0.663, H=0.965, I=12220.67
    L  =SUMIFS(I:I,C:C,C9122,B:B,B9122,E:E,"BCG")   <- as written in L9122  fmt #,##0
        values: L=1709867.88
[9123] A="UGA" | C="Uganda" | D="Bunyangabu" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2021, F=0.887, G=0.789, H=0.945, I=7572.8
    L  =SUMIFS(I:I,C:C,C9123,B:B,B9123,E:E,"BCG")   <- as written in L9123  fmt #,##0
        values: L=1616524.19
[9124] A="UGA" | C="Uganda" | D="Bunyangabu" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2022, F=0.847, G=0.71, H=0.927, I=7642.03
    L  =SUMIFS(I:I,C:C,C9124,B:B,B9124,E:E,"BCG")   <- as written in L9124  fmt #,##0
        values: L=1631296.62
[9125] A="UGA" | C="Uganda" | D="Bunyangabu" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2023, F=0.919, G=0.817, H=0.977, I=7719.05
    L  =SUMIFS(I:I,C:C,C9125,B:B,B9125,E:E,"BCG")   <- as written in L9125  fmt #,##0
        values: L=1647780.69
[9126] A="UGA" | C="Uganda" | D="Bunyangabu" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2024, F=0.918, G=0.796, H=0.98, I=7865.15
    L  =SUMIFS(I:I,C:C,C9126,B:B,B9126,E:E,"BCG")   <- as written in L9126  fmt #,##0
        values: L=1679061.51
[9127] A="UGA" | C="Uganda" | D="Bunyangabu" | E="BCG" | J="Uganda" | K="Boa Vista"
    B,F:I  entered values: B=2025, F=0.849, G=0.606, H=0.965, I=8009.46
    L  =SUMIFS(I:I,C:C,C9127,B:B,B9127,E:E,"BCG")   <- as written in L9127  fmt #,##0
        values: L=1709867.88
[9128] A="UGA" | C="Uganda" | D="Bushenyi" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2021, F=0.918, G=0.834, H=0.971, I=7571.72
    L  =SUMIFS(I:I,C:C,C9128,B:B,B9128,E:E,"BCG")   <- as written in L9128  fmt #,##0
        values: L=1616524.19
[9129] A="UGA" | C="Uganda" | D="Bushenyi" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2022, F=0.891, G=0.744, H=0.971, I=7640.94
    L  =SUMIFS(I:I,C:C,C9129,B:B,B9129,E:E,"BCG")   <- as written in L9129  fmt #,##0
        values: L=1631296.62
[9130] A="UGA" | C="Uganda" | D="Bushenyi" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2023, F=0.94, G=0.834, H=0.986, I=7717.95
    L  =SUMIFS(I:I,C:C,C9130,B:B,B9130,E:E,"BCG")   <- as written in L9130  fmt #,##0
        values: L=1647780.69
[9131] A="UGA" | C="Uganda" | D="Bushenyi" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2024, F=0.936, G=0.82, H=0.987, I=7864.03
    L  =SUMIFS(I:I,C:C,C9131,B:B,B9131,E:E,"BCG")   <- as written in L9131  fmt #,##0
        values: L=1679061.51
[9132] A="UGA" | C="Uganda" | D="Bushenyi" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2025, F=0.873, G=0.633, H=0.974, I=8008.32
    L  =SUMIFS(I:I,C:C,C9132,B:B,B9132,E:E,"BCG")   <- as written in L9132  fmt #,##0
        values: L=1709867.88
[9133] A="UGA" | C="Uganda" | D="Busia" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2021, F=0.937, G=0.88, H=0.974, I=15527.66
    L  =SUMIFS(I:I,C:C,C9133,B:B,B9133,E:E,"BCG")   <- as written in L9133  fmt #,##0
        values: L=1616524.19
[9134] A="UGA" | C="Uganda" | D="Busia" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2022, F=0.911, G=0.793, H=0.974, I=15661.7
    L  =SUMIFS(I:I,C:C,C9134,B:B,B9134,E:E,"BCG")   <- as written in L9134  fmt #,##0
        values: L=1631296.62
[9135] A="UGA" | C="Uganda" | D="Busia" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2023, F=0.95, G=0.876, H=0.989, I=15817.54
    L  =SUMIFS(I:I,C:C,C9135,B:B,B9135,E:E,"BCG")   <- as written in L9135  fmt #,##0
        values: L=1647780.69
[9136] A="UGA" | C="Uganda" | D="Busia" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2024, F=0.947, G=0.848, H=0.99, I=16116.29
    L  =SUMIFS(I:I,C:C,C9136,B:B,B9136,E:E,"BCG")   <- as written in L9136  fmt #,##0
        values: L=1679061.51
[9137] A="UGA" | C="Uganda" | D="Busia" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2025, F=0.899, G=0.737, H=0.979, I=16411.98
    L  =SUMIFS(I:I,C:C,C9137,B:B,B9137,E:E,"BCG")   <- as written in L9137  fmt #,##0
        values: L=1709867.88
[9138] A="UGA" | C="Uganda" | D="Butaleja" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2021, F=0.921, G=0.854, H=0.963, I=13543.4
    L  =SUMIFS(I:I,C:C,C9138,B:B,B9138,E:E,"BCG")   <- as written in L9138  fmt #,##0
        values: L=1616524.19
[9139] A="UGA" | C="Uganda" | D="Butaleja" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2022, F=0.892, G=0.772, H=0.966, I=13667.21
    L  =SUMIFS(I:I,C:C,C9139,B:B,B9139,E:E,"BCG")   <- as written in L9139  fmt #,##0
        values: L=1631296.62
[9140] A="UGA" | C="Uganda" | D="Butaleja" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2023, F=0.943, G=0.862, H=0.986, I=13804.95
    L  =SUMIFS(I:I,C:C,C9140,B:B,B9140,E:E,"BCG")   <- as written in L9140  fmt #,##0
        values: L=1647780.69
[9141] A="UGA" | C="Uganda" | D="Butaleja" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2024, F=0.94, G=0.838, H=0.987, I=14066.25
    L  =SUMIFS(I:I,C:C,C9141,B:B,B9141,E:E,"BCG")   <- as written in L9141  fmt #,##0
        values: L=1679061.51
[9142] A="UGA" | C="Uganda" | D="Butaleja" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2025, F=0.884, G=0.689, H=0.974, I=14324.33
    L  =SUMIFS(I:I,C:C,C9142,B:B,B9142,E:E,"BCG")   <- as written in L9142  fmt #,##0
        values: L=1709867.88
[9143] A="UGA" | C="Uganda" | D="Butambala" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2021, F=0.891, G=0.802, H=0.95, I=3738.11
    L  =SUMIFS(I:I,C:C,C9143,B:B,B9143,E:E,"BCG")   <- as written in L9143  fmt #,##0
        values: L=1616524.19
[9144] A="UGA" | C="Uganda" | D="Butambala" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2022, F=0.857, G=0.697, H=0.948, I=3772.28
    L  =SUMIFS(I:I,C:C,C9144,B:B,B9144,E:E,"BCG")   <- as written in L9144  fmt #,##0
        values: L=1631296.62
[9145] A="UGA" | C="Uganda" | D="Butambala" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2023, F=0.925, G=0.806, H=0.983, I=3810.3
    L  =SUMIFS(I:I,C:C,C9145,B:B,B9145,E:E,"BCG")   <- as written in L9145  fmt #,##0
        values: L=1647780.69
[9146] A="UGA" | C="Uganda" | D="Butambala" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2024, F=0.924, G=0.782, H=0.983, I=3882.42
    L  =SUMIFS(I:I,C:C,C9146,B:B,B9146,E:E,"BCG")   <- as written in L9146  fmt #,##0
        values: L=1679061.51
[9147] A="UGA" | C="Uganda" | D="Butambala" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2025, F=0.861, G=0.631, H=0.97, I=3953.65
    L  =SUMIFS(I:I,C:C,C9147,B:B,B9147,E:E,"BCG")   <- as written in L9147  fmt #,##0
        values: L=1709867.88
[9148] A="UGA" | C="Uganda" | D="Butebo" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2021, F=0.939, G=0.876, H=0.976, I=7842.4
    L  =SUMIFS(I:I,C:C,C9148,B:B,B9148,E:E,"BCG")   <- as written in L9148  fmt #,##0
        values: L=1616524.19
[9149] A="UGA" | C="Uganda" | D="Butebo" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2022, F=0.912, G=0.803, H=0.97, I=7914.1
    L  =SUMIFS(I:I,C:C,C9149,B:B,B9149,E:E,"BCG")   <- as written in L9149  fmt #,##0
        values: L=1631296.62
[9150] A="UGA" | C="Uganda" | D="Butebo" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2023, F=0.951, G=0.859, H=0.99, I=7993.86
    L  =SUMIFS(I:I,C:C,C9150,B:B,B9150,E:E,"BCG")   <- as written in L9150  fmt #,##0
        values: L=1647780.69
[9151] A="UGA" | C="Uganda" | D="Butebo" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2024, F=0.948, G=0.847, H=0.989, I=8145.17
    L  =SUMIFS(I:I,C:C,C9151,B:B,B9151,E:E,"BCG")   <- as written in L9151  fmt #,##0
        values: L=1679061.51
[9152] A="UGA" | C="Uganda" | D="Butebo" | E="BCG" | J="Uganda" | K="Brava"
    B,F:I  entered values: B=2025, F=0.896, G=0.713, H=0.978, I=8294.61
    L  =SUMIFS(I:I,C:C,C9152,B:B,B9152,E:E,"BCG")   <- as written in L9152  fmt #,##0
        values: L=1709867.88
[9153] A="UGA" | C="Uganda" | D="Buvuma" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.877, G=0.749, H=0.96, I=6458.31
    L  =SUMIFS(I:I,C:C,C9153,B:B,B9153,E:E,"BCG")   <- as written in L9153  fmt #,##0
        values: L=1616524.19
[9154] A="UGA" | C="Uganda" | D="Buvuma" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.848, G=0.665, H=0.956, I=6517.35
    L  =SUMIFS(I:I,C:C,C9154,B:B,B9154,E:E,"BCG")   <- as written in L9154  fmt #,##0
        values: L=1631296.62
[9155] A="UGA" | C="Uganda" | D="Buvuma" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.916, G=0.796, H=0.982, I=6583.04
    L  =SUMIFS(I:I,C:C,C9155,B:B,B9155,E:E,"BCG")   <- as written in L9155  fmt #,##0
        values: L=1647780.69
[9156] A="UGA" | C="Uganda" | D="Buvuma" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.918, G=0.788, H=0.985, I=6707.64
    L  =SUMIFS(I:I,C:C,C9156,B:B,B9156,E:E,"BCG")   <- as written in L9156  fmt #,##0
        values: L=1679061.51
[9157] A="UGA" | C="Uganda" | D="Buvuma" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.857, G=0.63, H=0.969, I=6830.71
    L  =SUMIFS(I:I,C:C,C9157,B:B,B9157,E:E,"BCG")   <- as written in L9157  fmt #,##0
        values: L=1709867.88
[9158] A="UGA" | C="Uganda" | D="Buyende" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.922, G=0.849, H=0.971, I=21072.57
    L  =SUMIFS(I:I,C:C,C9158,B:B,B9158,E:E,"BCG")   <- as written in L9158  fmt #,##0
        values: L=1616524.19
[9159] A="UGA" | C="Uganda" | D="Buyende" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.894, G=0.756, H=0.969, I=21265.21
    L  =SUMIFS(I:I,C:C,C9159,B:B,B9159,E:E,"BCG")   <- as written in L9159  fmt #,##0
        values: L=1631296.62
[9160] A="UGA" | C="Uganda" | D="Buyende" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.942, G=0.855, H=0.986, I=21479.53
    L  =SUMIFS(I:I,C:C,C9160,B:B,B9160,E:E,"BCG")   <- as written in L9160  fmt #,##0
        values: L=1647780.69
[9161] A="UGA" | C="Uganda" | D="Buyende" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.938, G=0.818, H=0.987, I=21886.09
    L  =SUMIFS(I:I,C:C,C9161,B:B,B9161,E:E,"BCG")   <- as written in L9161  fmt #,##0
        values: L=1679061.51
[9162] A="UGA" | C="Uganda" | D="Buyende" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.88, G=0.677, H=0.973, I=22287.64
    L  =SUMIFS(I:I,C:C,C9162,B:B,B9162,E:E,"BCG")   <- as written in L9162  fmt #,##0
        values: L=1709867.88
[9163] A="UGA" | C="Uganda" | D="Dokolo" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.946, G=0.887, H=0.983, I=7590.21
    L  =SUMIFS(I:I,C:C,C9163,B:B,B9163,E:E,"BCG")   <- as written in L9163  fmt #,##0
        values: L=1616524.19
[9164] A="UGA" | C="Uganda" | D="Dokolo" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.922, G=0.799, H=0.982, I=7659.6
    L  =SUMIFS(I:I,C:C,C9164,B:B,B9164,E:E,"BCG")   <- as written in L9164  fmt #,##0
        values: L=1631296.62
[9165] A="UGA" | C="Uganda" | D="Dokolo" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.954, G=0.867, H=0.992, I=7736.79
    L  =SUMIFS(I:I,C:C,C9165,B:B,B9165,E:E,"BCG")   <- as written in L9165  fmt #,##0
        values: L=1647780.69
[9166] A="UGA" | C="Uganda" | D="Dokolo" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.95, G=0.839, H=0.99, I=7883.23
    L  =SUMIFS(I:I,C:C,C9166,B:B,B9166,E:E,"BCG")   <- as written in L9166  fmt #,##0
        values: L=1679061.51
[9167] A="UGA" | C="Uganda" | D="Dokolo" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.899, G=0.716, H=0.984, I=8027.87
    L  =SUMIFS(I:I,C:C,C9167,B:B,B9167,E:E,"BCG")   <- as written in L9167  fmt #,##0
        values: L=1709867.88
[9168] A="UGA" | C="Uganda" | D="Gomba" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.879, G=0.792, H=0.951, I=6861.7
    L  =SUMIFS(I:I,C:C,C9168,B:B,B9168,E:E,"BCG")   <- as written in L9168  fmt #,##0
        values: L=1616524.19
[9169] A="UGA" | C="Uganda" | D="Gomba" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.846, G=0.679, H=0.944, I=6924.42
    L  =SUMIFS(I:I,C:C,C9169,B:B,B9169,E:E,"BCG")   <- as written in L9169  fmt #,##0
        values: L=1631296.62
[9170] A="UGA" | C="Uganda" | D="Gomba" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.916, G=0.801, H=0.976, I=6994.21
    L  =SUMIFS(I:I,C:C,C9170,B:B,B9170,E:E,"BCG")   <- as written in L9170  fmt #,##0
        values: L=1647780.69
[9171] A="UGA" | C="Uganda" | D="Gomba" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.915, G=0.763, H=0.981, I=7126.6
    L  =SUMIFS(I:I,C:C,C9171,B:B,B9171,E:E,"BCG")   <- as written in L9171  fmt #,##0
        values: L=1679061.51
[9172] A="UGA" | C="Uganda" | D="Gomba" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.849, G=0.658, H=0.964, I=7257.35
    L  =SUMIFS(I:I,C:C,C9172,B:B,B9172,E:E,"BCG")   <- as written in L9172  fmt #,##0
        values: L=1709867.88
[9173] A="UGA" | C="Uganda" | D="Gulu" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.956, G=0.885, H=0.988, I=10868.27
    L  =SUMIFS(I:I,C:C,C9173,B:B,B9173,E:E,"BCG")   <- as written in L9173  fmt #,##0
        values: L=1616524.19
[9174] A="UGA" | C="Uganda" | D="Gulu" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.934, G=0.827, H=0.986, I=10967.63
    L  =SUMIFS(I:I,C:C,C9174,B:B,B9174,E:E,"BCG")   <- as written in L9174  fmt #,##0
        values: L=1631296.62
[9175] A="UGA" | C="Uganda" | D="Gulu" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.962, G=0.885, H=0.993, I=11078.17
    L  =SUMIFS(I:I,C:C,C9175,B:B,B9175,E:E,"BCG")   <- as written in L9175  fmt #,##0
        values: L=1647780.69
[9176] A="UGA" | C="Uganda" | D="Gulu" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.958, G=0.875, H=0.993, I=11287.85
    L  =SUMIFS(I:I,C:C,C9176,B:B,B9176,E:E,"BCG")   <- as written in L9176  fmt #,##0
        values: L=1679061.51
[9177] A="UGA" | C="Uganda" | D="Gulu" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.913, G=0.749, H=0.986, I=11494.95
    L  =SUMIFS(I:I,C:C,C9177,B:B,B9177,E:E,"BCG")   <- as written in L9177  fmt #,##0
        values: L=1709867.88
[9178] A="UGA" | C="Uganda" | D="Hoima" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.937, G=0.859, H=0.979, I=15237.95
    L  =SUMIFS(I:I,C:C,C9178,B:B,B9178,E:E,"BCG")   <- as written in L9178  fmt #,##0
        values: L=1616524.19
[9179] A="UGA" | C="Uganda" | D="Hoima" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.921, G=0.829, H=0.976, I=15377.25
    L  =SUMIFS(I:I,C:C,C9179,B:B,B9179,E:E,"BCG")   <- as written in L9179  fmt #,##0
        values: L=1631296.62
[9180] A="UGA" | C="Uganda" | D="Hoima" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.955, G=0.889, H=0.989, I=15532.23
    L  =SUMIFS(I:I,C:C,C9180,B:B,B9180,E:E,"BCG")   <- as written in L9180  fmt #,##0
        values: L=1647780.69
[9181] A="UGA" | C="Uganda" | D="Hoima" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.95, G=0.857, H=0.989, I=15826.22
    L  =SUMIFS(I:I,C:C,C9181,B:B,B9181,E:E,"BCG")   <- as written in L9181  fmt #,##0
        values: L=1679061.51
[9182] A="UGA" | C="Uganda" | D="Hoima" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.898, G=0.708, H=0.979, I=16116.59
    L  =SUMIFS(I:I,C:C,C9182,B:B,B9182,E:E,"BCG")   <- as written in L9182  fmt #,##0
        values: L=1709867.88
[9183] A="UGA" | C="Uganda" | D="Ibanda" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2021, F=0.892, G=0.788, H=0.952, I=9136.1
    L  =SUMIFS(I:I,C:C,C9183,B:B,B9183,E:E,"BCG")   <- as written in L9183  fmt #,##0
        values: L=1616524.19
[9184] A="UGA" | C="Uganda" | D="Ibanda" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2022, F=0.856, G=0.699, H=0.946, I=9219.62
    L  =SUMIFS(I:I,C:C,C9184,B:B,B9184,E:E,"BCG")   <- as written in L9184  fmt #,##0
        values: L=1631296.62
[9185] A="UGA" | C="Uganda" | D="Ibanda" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2023, F=0.923, G=0.799, H=0.977, I=9312.54
    L  =SUMIFS(I:I,C:C,C9185,B:B,B9185,E:E,"BCG")   <- as written in L9185  fmt #,##0
        values: L=1647780.69
[9186] A="UGA" | C="Uganda" | D="Ibanda" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2024, F=0.919, G=0.775, H=0.98, I=9488.8
    L  =SUMIFS(I:I,C:C,C9186,B:B,B9186,E:E,"BCG")   <- as written in L9186  fmt #,##0
        values: L=1679061.51
[9187] A="UGA" | C="Uganda" | D="Ibanda" | E="BCG" | J="Uganda" | K="Cabo Verde"
    B,F:I  entered values: B=2025, F=0.85, G=0.592, H=0.968, I=9662.9
    L  =SUMIFS(I:I,C:C,C9187,B:B,B9187,E:E,"BCG")   <- as written in L9187  fmt #,##0
        values: L=1709867.88
[9188] A="UGA" | C="Uganda" | D="Iganga" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2021, F=0.914, G=0.845, H=0.963, I=15510.91
    L  =SUMIFS(I:I,C:C,C9188,B:B,B9188,E:E,"BCG")   <- as written in L9188  fmt #,##0
        values: L=1616524.19
[9189] A="UGA" | C="Uganda" | D="Iganga" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2022, F=0.883, G=0.749, H=0.961, I=15652.7
    L  =SUMIFS(I:I,C:C,C9189,B:B,B9189,E:E,"BCG")   <- as written in L9189  fmt #,##0
        values: L=1631296.62
[9190] A="UGA" | C="Uganda" | D="Iganga" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2023, F=0.939, G=0.837, H=0.985, I=15810.46
    L  =SUMIFS(I:I,C:C,C9190,B:B,B9190,E:E,"BCG")   <- as written in L9190  fmt #,##0
        values: L=1647780.69
[9191] A="UGA" | C="Uganda" | D="Iganga" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2024, F=0.936, G=0.828, H=0.986, I=16109.72
    L  =SUMIFS(I:I,C:C,C9191,B:B,B9191,E:E,"BCG")   <- as written in L9191  fmt #,##0
        values: L=1679061.51
[9192] A="UGA" | C="Uganda" | D="Iganga" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2025, F=0.882, G=0.689, H=0.975, I=16405.29
    L  =SUMIFS(I:I,C:C,C9192,B:B,B9192,E:E,"BCG")   <- as written in L9192  fmt #,##0
        values: L=1709867.88
[9193] A="UGA" | C="Uganda" | D="Isingiro" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2021, F=0.898, G=0.805, H=0.96, I=23512.51
    L  =SUMIFS(I:I,C:C,C9193,B:B,B9193,E:E,"BCG")   <- as written in L9193  fmt #,##0
        values: L=1616524.19
[9194] A="UGA" | C="Uganda" | D="Isingiro" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2022, F=0.869, G=0.721, H=0.954, I=23725.9
    L  =SUMIFS(I:I,C:C,C9194,B:B,B9194,E:E,"BCG")   <- as written in L9194  fmt #,##0
        values: L=1631296.62
[9195] A="UGA" | C="Uganda" | D="Isingiro" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2023, F=0.93, G=0.837, H=0.979, I=23964.54
    L  =SUMIFS(I:I,C:C,C9195,B:B,B9195,E:E,"BCG")   <- as written in L9195  fmt #,##0
        values: L=1647780.69
[9196] A="UGA" | C="Uganda" | D="Isingiro" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2024, F=0.928, G=0.83, H=0.979, I=24417.87
    L  =SUMIFS(I:I,C:C,C9196,B:B,B9196,E:E,"BCG")   <- as written in L9196  fmt #,##0
        values: L=1679061.51
[9197] A="UGA" | C="Uganda" | D="Isingiro" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2025, F=0.869, G=0.684, H=0.967, I=24865.87
    L  =SUMIFS(I:I,C:C,C9197,B:B,B9197,E:E,"BCG")   <- as written in L9197  fmt #,##0
        values: L=1709867.88
[9198] A="UGA" | C="Uganda" | D="Jinja" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2021, F=0.913, G=0.829, H=0.966, I=18065.86
    L  =SUMIFS(I:I,C:C,C9198,B:B,B9198,E:E,"BCG")   <- as written in L9198  fmt #,##0
        values: L=1616524.19
[9199] A="UGA" | C="Uganda" | D="Jinja" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2022, F=0.882, G=0.729, H=0.965, I=18231.01
    L  =SUMIFS(I:I,C:C,C9199,B:B,B9199,E:E,"BCG")   <- as written in L9199  fmt #,##0
        values: L=1631296.62
[9200] A="UGA" | C="Uganda" | D="Jinja" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2023, F=0.938, G=0.824, H=0.986, I=18414.75
    L  =SUMIFS(I:I,C:C,C9200,B:B,B9200,E:E,"BCG")   <- as written in L9200  fmt #,##0
        values: L=1647780.69
[9201] A="UGA" | C="Uganda" | D="Jinja" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2024, F=0.937, G=0.817, H=0.987, I=18763.31
    L  =SUMIFS(I:I,C:C,C9201,B:B,B9201,E:E,"BCG")   <- as written in L9201  fmt #,##0
        values: L=1679061.51
[9202] A="UGA" | C="Uganda" | D="Jinja" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2025, F=0.881, G=0.684, H=0.975, I=19107.56
    L  =SUMIFS(I:I,C:C,C9202,B:B,B9202,E:E,"BCG")   <- as written in L9202  fmt #,##0
        values: L=1709867.88
[9203] A="UGA" | C="Uganda" | D="Kaabong" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2021, F=0.849, G=0.722, H=0.933, I=6284.36
    L  =SUMIFS(I:I,C:C,C9203,B:B,B9203,E:E,"BCG")   <- as written in L9203  fmt #,##0
        values: L=1616524.19
[9204] A="UGA" | C="Uganda" | D="Kaabong" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2022, F=0.807, G=0.612, H=0.925, I=6341.19
    L  =SUMIFS(I:I,C:C,C9204,B:B,B9204,E:E,"BCG")   <- as written in L9204  fmt #,##0
        values: L=1631296.62
[9205] A="UGA" | C="Uganda" | D="Kaabong" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2023, F=0.875, G=0.726, H=0.956, I=6404.42
    L  =SUMIFS(I:I,C:C,C9205,B:B,B9205,E:E,"BCG")   <- as written in L9205  fmt #,##0
        values: L=1647780.69
[9206] A="UGA" | C="Uganda" | D="Kaabong" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2024, F=0.869, G=0.707, H=0.959, I=6528.95
    L  =SUMIFS(I:I,C:C,C9206,B:B,B9206,E:E,"BCG")   <- as written in L9206  fmt #,##0
        values: L=1679061.51
[9207] A="UGA" | C="Uganda" | D="Kaabong" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2025, F=0.788, G=0.538, H=0.928, I=6648.74
    L  =SUMIFS(I:I,C:C,C9207,B:B,B9207,E:E,"BCG")   <- as written in L9207  fmt #,##0
        values: L=1709867.88
[9208] A="UGA" | C="Uganda" | D="Kabale" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2021, F=0.924, G=0.846, H=0.973, I=7780.36
    L  =SUMIFS(I:I,C:C,C9208,B:B,B9208,E:E,"BCG")   <- as written in L9208  fmt #,##0
        values: L=1616524.19
[9209] A="UGA" | C="Uganda" | D="Kabale" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2022, F=0.925, G=0.84, H=0.973, I=7843.2
    L  =SUMIFS(I:I,C:C,C9209,B:B,B9209,E:E,"BCG")   <- as written in L9209  fmt #,##0
        values: L=1631296.62
[9210] A="UGA" | C="Uganda" | D="Kabale" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2023, F=0.956, G=0.902, H=0.985, I=7918.93
    L  =SUMIFS(I:I,C:C,C9210,B:B,B9210,E:E,"BCG")   <- as written in L9210  fmt #,##0
        values: L=1647780.69
[9211] A="UGA" | C="Uganda" | D="Kabale" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2024, F=0.951, G=0.895, H=0.983, I=8065.5
    L  =SUMIFS(I:I,C:C,C9211,B:B,B9211,E:E,"BCG")   <- as written in L9211  fmt #,##0
        values: L=1679061.51
[9212] A="UGA" | C="Uganda" | D="Kabale" | E="BCG" | J="Uganda" | K="Maio"
    B,F:I  entered values: B=2025, F=0.901, G=0.757, H=0.973, I=8213.48
    L  =SUMIFS(I:I,C:C,C9212,B:B,B9212,E:E,"BCG")   <- as written in L9212  fmt #,##0
        values: L=1709867.88
[9213] A="UGA" | C="Uganda" | D="Kabarole" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2021, F=0.902, G=0.821, H=0.956, I=12112.43
    L  =SUMIFS(I:I,C:C,C9213,B:B,B9213,E:E,"BCG")   <- as written in L9213  fmt #,##0
        values: L=1616524.19
[9214] A="UGA" | C="Uganda" | D="Kabarole" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2022, F=0.869, G=0.749, H=0.939, I=12223.16
    L  =SUMIFS(I:I,C:C,C9214,B:B,B9214,E:E,"BCG")   <- as written in L9214  fmt #,##0
        values: L=1631296.62
[9215] A="UGA" | C="Uganda" | D="Kabarole" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2023, F=0.93, G=0.841, H=0.977, I=12346.35
    L  =SUMIFS(I:I,C:C,C9215,B:B,B9215,E:E,"BCG")   <- as written in L9215  fmt #,##0
        values: L=1647780.69
[9216] A="UGA" | C="Uganda" | D="Kabarole" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2024, F=0.928, G=0.813, H=0.982, I=12580.04
    L  =SUMIFS(I:I,C:C,C9216,B:B,B9216,E:E,"BCG")   <- as written in L9216  fmt #,##0
        values: L=1679061.51
[9217] A="UGA" | C="Uganda" | D="Kabarole" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2025, F=0.868, G=0.67, H=0.969, I=12810.85
    L  =SUMIFS(I:I,C:C,C9217,B:B,B9217,E:E,"BCG")   <- as written in L9217  fmt #,##0
        values: L=1709867.88
[9218] A="UGA" | C="Uganda" | D="Kaberamaido" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2021, F=0.951, G=0.884, H=0.983, I=10648.88
    L  =SUMIFS(I:I,C:C,C9218,B:B,B9218,E:E,"BCG")   <- as written in L9218  fmt #,##0
        values: L=1616524.19
[9219] A="UGA" | C="Uganda" | D="Kaberamaido" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2022, F=0.928, G=0.816, H=0.982, I=10746.23
    L  =SUMIFS(I:I,C:C,C9219,B:B,B9219,E:E,"BCG")   <- as written in L9219  fmt #,##0
        values: L=1631296.62
[9220] A="UGA" | C="Uganda" | D="Kaberamaido" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2023, F=0.958, G=0.881, H=0.991, I=10854.54
    L  =SUMIFS(I:I,C:C,C9220,B:B,B9220,E:E,"BCG")   <- as written in L9220  fmt #,##0
        values: L=1647780.69
[9221] A="UGA" | C="Uganda" | D="Kaberamaido" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2024, F=0.954, G=0.854, H=0.991, I=11059.99
    L  =SUMIFS(I:I,C:C,C9221,B:B,B9221,E:E,"BCG")   <- as written in L9221  fmt #,##0
        values: L=1679061.51
[9222] A="UGA" | C="Uganda" | D="Kaberamaido" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2025, F=0.906, G=0.731, H=0.983, I=11262.92
    L  =SUMIFS(I:I,C:C,C9222,B:B,B9222,E:E,"BCG")   <- as written in L9222  fmt #,##0
        values: L=1709867.88
[9223] A="UGA" | C="Uganda" | D="Kagadi" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2021, F=0.926, G=0.863, H=0.971, I=20065.72
    L  =SUMIFS(I:I,C:C,C9223,B:B,B9223,E:E,"BCG")   <- as written in L9223  fmt #,##0
        values: L=1616524.19
[9224] A="UGA" | C="Uganda" | D="Kagadi" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2022, F=0.899, G=0.797, H=0.96, I=20249.15
    L  =SUMIFS(I:I,C:C,C9224,B:B,B9224,E:E,"BCG")   <- as written in L9224  fmt #,##0
        values: L=1631296.62
[9225] A="UGA" | C="Uganda" | D="Kagadi" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2023, F=0.945, G=0.866, H=0.984, I=20453.23
    L  =SUMIFS(I:I,C:C,C9225,B:B,B9225,E:E,"BCG")   <- as written in L9225  fmt #,##0
        values: L=1647780.69
[9226] A="UGA" | C="Uganda" | D="Kagadi" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2024, F=0.941, G=0.842, H=0.985, I=20840.37
    L  =SUMIFS(I:I,C:C,C9226,B:B,B9226,E:E,"BCG")   <- as written in L9226  fmt #,##0
        values: L=1679061.51
[9227] A="UGA" | C="Uganda" | D="Kagadi" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2025, F=0.886, G=0.689, H=0.972, I=21222.74
    L  =SUMIFS(I:I,C:C,C9227,B:B,B9227,E:E,"BCG")   <- as written in L9227  fmt #,##0
        values: L=1709867.88
[9228] A="UGA" | C="Uganda" | D="Kakumiro" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2021, F=0.933, G=0.855, H=0.976, I=25107.21
    L  =SUMIFS(I:I,C:C,C9228,B:B,B9228,E:E,"BCG")   <- as written in L9228  fmt #,##0
        values: L=1616524.19
[9229] A="UGA" | C="Uganda" | D="Kakumiro" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2022, F=0.912, G=0.797, H=0.971, I=25336.73
    L  =SUMIFS(I:I,C:C,C9229,B:B,B9229,E:E,"BCG")   <- as written in L9229  fmt #,##0
        values: L=1631296.62
[9230] A="UGA" | C="Uganda" | D="Kakumiro" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2023, F=0.95, G=0.861, H=0.988, I=25592.09
    L  =SUMIFS(I:I,C:C,C9230,B:B,B9230,E:E,"BCG")   <- as written in L9230  fmt #,##0
        values: L=1647780.69
[9231] A="UGA" | C="Uganda" | D="Kakumiro" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2024, F=0.945, G=0.848, H=0.989, I=26076.49
    L  =SUMIFS(I:I,C:C,C9231,B:B,B9231,E:E,"BCG")   <- as written in L9231  fmt #,##0
        values: L=1679061.51
[9232] A="UGA" | C="Uganda" | D="Kakumiro" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2025, F=0.891, G=0.702, H=0.975, I=26554.93
    L  =SUMIFS(I:I,C:C,C9232,B:B,B9232,E:E,"BCG")   <- as written in L9232  fmt #,##0
        values: L=1709867.88
[9233] A="UGA" | C="Uganda" | D="Kalangala" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2021, F=0.859, G=0.719, H=0.957, I=2978.61
    L  =SUMIFS(I:I,C:C,C9233,B:B,B9233,E:E,"BCG")   <- as written in L9233  fmt #,##0
        values: L=1616524.19
[9234] A="UGA" | C="Uganda" | D="Kalangala" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2022, F=0.832, G=0.636, H=0.949, I=3005.84
    L  =SUMIFS(I:I,C:C,C9234,B:B,B9234,E:E,"BCG")   <- as written in L9234  fmt #,##0
        values: L=1631296.62
[9235] A="UGA" | C="Uganda" | D="Kalangala" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2023, F=0.904, G=0.751, H=0.977, I=3036.13
    L  =SUMIFS(I:I,C:C,C9235,B:B,B9235,E:E,"BCG")   <- as written in L9235  fmt #,##0
        values: L=1647780.69
[9236] A="UGA" | C="Uganda" | D="Kalangala" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2024, F=0.909, G=0.761, H=0.98, I=3093.6
    L  =SUMIFS(I:I,C:C,C9236,B:B,B9236,E:E,"BCG")   <- as written in L9236  fmt #,##0
        values: L=1679061.51
[9237] A="UGA" | C="Uganda" | D="Kalangala" | E="BCG" | J="Uganda" | K="Mosteiros"
    B,F:I  entered values: B=2025, F=0.846, G=0.608, H=0.963, I=3150.36
    L  =SUMIFS(I:I,C:C,C9237,B:B,B9237,E:E,"BCG")   <- as written in L9237  fmt #,##0
        values: L=1709867.88
[9238] A="UGA" | C="Uganda" | D="Kaliro" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2021, F=0.915, G=0.841, H=0.966, I=12219.31
    L  =SUMIFS(I:I,C:C,C9238,B:B,B9238,E:E,"BCG")   <- as written in L9238  fmt #,##0
        values: L=1616524.19
[9239] A="UGA" | C="Uganda" | D="Kaliro" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2022, F=0.885, G=0.726, H=0.964, I=12331.02
    L  =SUMIFS(I:I,C:C,C9239,B:B,B9239,E:E,"BCG")   <- as written in L9239  fmt #,##0
        values: L=1631296.62
[9240] A="UGA" | C="Uganda" | D="Kaliro" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2023, F=0.938, G=0.844, H=0.985, I=12455.3
    L  =SUMIFS(I:I,C:C,C9240,B:B,B9240,E:E,"BCG")   <- as written in L9240  fmt #,##0
        values: L=1647780.69
[9241] A="UGA" | C="Uganda" | D="Kaliro" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2024, F=0.935, G=0.814, H=0.985, I=12691.05
    L  =SUMIFS(I:I,C:C,C9241,B:B,B9241,E:E,"BCG")   <- as written in L9241  fmt #,##0
        values: L=1679061.51
[9242] A="UGA" | C="Uganda" | D="Kaliro" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2025, F=0.877, G=0.666, H=0.971, I=12923.9
    L  =SUMIFS(I:I,C:C,C9242,B:B,B9242,E:E,"BCG")   <- as written in L9242  fmt #,##0
        values: L=1709867.88
[9243] A="UGA" | C="Uganda" | D="Kalungu" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2021, F=0.879, G=0.767, H=0.948, I=6665.78
    L  =SUMIFS(I:I,C:C,C9243,B:B,B9243,E:E,"BCG")   <- as written in L9243  fmt #,##0
        values: L=1616524.19
[9244] A="UGA" | C="Uganda" | D="Kalungu" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2022, F=0.844, G=0.672, H=0.943, I=6726.71
    L  =SUMIFS(I:I,C:C,C9244,B:B,B9244,E:E,"BCG")   <- as written in L9244  fmt #,##0
        values: L=1631296.62
[9245] A="UGA" | C="Uganda" | D="Kalungu" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2023, F=0.917, G=0.792, H=0.98, I=6794.51
    L  =SUMIFS(I:I,C:C,C9245,B:B,B9245,E:E,"BCG")   <- as written in L9245  fmt #,##0
        values: L=1647780.69
[9246] A="UGA" | C="Uganda" | D="Kalungu" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2024, F=0.918, G=0.773, H=0.983, I=6923.11
    L  =SUMIFS(I:I,C:C,C9246,B:B,B9246,E:E,"BCG")   <- as written in L9246  fmt #,##0
        values: L=1679061.51
[9247] A="UGA" | C="Uganda" | D="Kalungu" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2025, F=0.852, G=0.607, H=0.967, I=7050.13
    L  =SUMIFS(I:I,C:C,C9247,B:B,B9247,E:E,"BCG")   <- as written in L9247  fmt #,##0
        values: L=1709867.88
[9248] A="UGA" | C="Uganda" | D="Kampala" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2021, F=0.913, G=0.865, H=0.948, I=49904.34
    L  =SUMIFS(I:I,C:C,C9248,B:B,B9248,E:E,"BCG")   <- as written in L9248  fmt #,##0
        values: L=1616524.19
[9249] A="UGA" | C="Uganda" | D="Kampala" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2022, F=0.885, G=0.774, H=0.957, I=50360.55
    L  =SUMIFS(I:I,C:C,C9249,B:B,B9249,E:E,"BCG")   <- as written in L9249  fmt #,##0
        values: L=1631296.62
[9250] A="UGA" | C="Uganda" | D="Kampala" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2023, F=0.944, G=0.866, H=0.984, I=50868.11
    L  =SUMIFS(I:I,C:C,C9250,B:B,B9250,E:E,"BCG")   <- as written in L9250  fmt #,##0
        values: L=1647780.69
[9251] A="UGA" | C="Uganda" | D="Kampala" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2024, F=0.944, G=0.843, H=0.987, I=51830.94
    L  =SUMIFS(I:I,C:C,C9251,B:B,B9251,E:E,"BCG")   <- as written in L9251  fmt #,##0
        values: L=1679061.51
[9252] A="UGA" | C="Uganda" | D="Kampala" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2025, F=0.891, G=0.682, H=0.976, I=52781.9
    L  =SUMIFS(I:I,C:C,C9252,B:B,B9252,E:E,"BCG")   <- as written in L9252  fmt #,##0
        values: L=1709867.88
[9253] A="UGA" | C="Uganda" | D="Kamuli" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2021, F=0.914, G=0.822, H=0.966, I=21895.04
    L  =SUMIFS(I:I,C:C,C9253,B:B,B9253,E:E,"BCG")   <- as written in L9253  fmt #,##0
        values: L=1616524.19
[9254] A="UGA" | C="Uganda" | D="Kamuli" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2022, F=0.882, G=0.718, H=0.963, I=22095.2
    L  =SUMIFS(I:I,C:C,C9254,B:B,B9254,E:E,"BCG")   <- as written in L9254  fmt #,##0
        values: L=1631296.62
[9255] A="UGA" | C="Uganda" | D="Kamuli" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2023, F=0.937, G=0.838, H=0.985, I=22317.88
    L  =SUMIFS(I:I,C:C,C9255,B:B,B9255,E:E,"BCG")   <- as written in L9255  fmt #,##0
        values: L=1647780.69
[9256] A="UGA" | C="Uganda" | D="Kamuli" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2024, F=0.934, G=0.806, H=0.984, I=22740.31
    L  =SUMIFS(I:I,C:C,C9256,B:B,B9256,E:E,"BCG")   <- as written in L9256  fmt #,##0
        values: L=1679061.51
[9257] A="UGA" | C="Uganda" | D="Kamuli" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2025, F=0.876, G=0.651, H=0.972, I=23157.54
    L  =SUMIFS(I:I,C:C,C9257,B:B,B9257,E:E,"BCG")   <- as written in L9257  fmt #,##0
        values: L=1709867.88
[9258] A="UGA" | C="Uganda" | D="Kamwenge" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2021, F=0.878, G=0.764, H=0.943, I=22298.71
    L  =SUMIFS(I:I,C:C,C9258,B:B,B9258,E:E,"BCG")   <- as written in L9258  fmt #,##0
        values: L=1616524.19
[9259] A="UGA" | C="Uganda" | D="Kamwenge" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2022, F=0.842, G=0.692, H=0.938, I=22502.55
    L  =SUMIFS(I:I,C:C,C9259,B:B,B9259,E:E,"BCG")   <- as written in L9259  fmt #,##0
        values: L=1631296.62
[9260] A="UGA" | C="Uganda" | D="Kamwenge" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2023, F=0.914, G=0.814, H=0.975, I=22729.35
    L  =SUMIFS(I:I,C:C,C9260,B:B,B9260,E:E,"BCG")   <- as written in L9260  fmt #,##0
        values: L=1647780.69
[9261] A="UGA" | C="Uganda" | D="Kamwenge" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2024, F=0.911, G=0.769, H=0.976, I=23159.57
    L  =SUMIFS(I:I,C:C,C9261,B:B,B9261,E:E,"BCG")   <- as written in L9261  fmt #,##0
        values: L=1679061.51
[9262] A="UGA" | C="Uganda" | D="Kamwenge" | E="BCG" | J="Uganda" | K="Paúl"
    B,F:I  entered values: B=2025, F=0.84, G=0.605, H=0.96, I=23584.48
    L  =SUMIFS(I:I,C:C,C9262,B:B,B9262,E:E,"BCG")   <- as written in L9262  fmt #,##0
        values: L=1709867.88
[9263] A="UGA" | C="Uganda" | D="Kanungu" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2021, F=0.926, G=0.857, H=0.965, I=9317.11
    L  =SUMIFS(I:I,C:C,C9263,B:B,B9263,E:E,"BCG")   <- as written in L9263  fmt #,##0
        values: L=1616524.19
[9264] A="UGA" | C="Uganda" | D="Kanungu" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2022, F=0.922, G=0.848, H=0.969, I=9403.67
    L  =SUMIFS(I:I,C:C,C9264,B:B,B9264,E:E,"BCG")   <- as written in L9264  fmt #,##0
        values: L=1631296.62
[9265] A="UGA" | C="Uganda" | D="Kanungu" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2023, F=0.953, G=0.894, H=0.987, I=9501.07
    L  =SUMIFS(I:I,C:C,C9265,B:B,B9265,E:E,"BCG")   <- as written in L9265  fmt #,##0
        values: L=1647780.69
[9266] A="UGA" | C="Uganda" | D="Kanungu" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2024, F=0.947, G=0.861, H=0.988, I=9683.57
    L  =SUMIFS(I:I,C:C,C9266,B:B,B9266,E:E,"BCG")   <- as written in L9266  fmt #,##0
        values: L=1679061.51
[9267] A="UGA" | C="Uganda" | D="Kanungu" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2025, F=0.894, G=0.735, H=0.976, I=9861.24
    L  =SUMIFS(I:I,C:C,C9267,B:B,B9267,E:E,"BCG")   <- as written in L9267  fmt #,##0
        values: L=1709867.88
[9268] A="UGA" | C="Uganda" | D="Kapchorwa" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2021, F=0.947, G=0.873, H=0.983, I=4670.38
    L  =SUMIFS(I:I,C:C,C9268,B:B,B9268,E:E,"BCG")   <- as written in L9268  fmt #,##0
        values: L=1616524.19
[9269] A="UGA" | C="Uganda" | D="Kapchorwa" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2022, F=0.924, G=0.806, H=0.98, I=4713.07
    L  =SUMIFS(I:I,C:C,C9269,B:B,B9269,E:E,"BCG")   <- as written in L9269  fmt #,##0
        values: L=1631296.62
[9270] A="UGA" | C="Uganda" | D="Kapchorwa" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2023, F=0.957, G=0.87, H=0.991, I=4760.57
    L  =SUMIFS(I:I,C:C,C9270,B:B,B9270,E:E,"BCG")   <- as written in L9270  fmt #,##0
        values: L=1647780.69
[9271] A="UGA" | C="Uganda" | D="Kapchorwa" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2024, F=0.953, G=0.857, H=0.991, I=4850.68
    L  =SUMIFS(I:I,C:C,C9271,B:B,B9271,E:E,"BCG")   <- as written in L9271  fmt #,##0
        values: L=1679061.51
[9272] A="UGA" | C="Uganda" | D="Kapchorwa" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2025, F=0.903, G=0.691, H=0.983, I=4939.68
    L  =SUMIFS(I:I,C:C,C9272,B:B,B9272,E:E,"BCG")   <- as written in L9272  fmt #,##0
        values: L=1709867.88
[9273] A="UGA" | C="Uganda" | D="Kapelebyong" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2021, F=0.931, G=0.854, H=0.976, I=4446.26
    L  =SUMIFS(I:I,C:C,C9273,B:B,B9273,E:E,"BCG")   <- as written in L9273  fmt #,##0
        values: L=1616524.19
[9274] A="UGA" | C="Uganda" | D="Kapelebyong" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2022, F=0.903, G=0.777, H=0.973, I=4486.91
    L  =SUMIFS(I:I,C:C,C9274,B:B,B9274,E:E,"BCG")   <- as written in L9274  fmt #,##0
        values: L=1631296.62
[9275] A="UGA" | C="Uganda" | D="Kapelebyong" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2023, F=0.944, G=0.858, H=0.987, I=4532.13
    L  =SUMIFS(I:I,C:C,C9275,B:B,B9275,E:E,"BCG")   <- as written in L9275  fmt #,##0
        values: L=1647780.69
[9276] A="UGA" | C="Uganda" | D="Kapelebyong" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2024, F=0.942, G=0.833, H=0.989, I=4617.91
    L  =SUMIFS(I:I,C:C,C9276,B:B,B9276,E:E,"BCG")   <- as written in L9276  fmt #,##0
        values: L=1679061.51
[9277] A="UGA" | C="Uganda" | D="Kapelebyong" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2025, F=0.887, G=0.669, H=0.977, I=4702.64
    L  =SUMIFS(I:I,C:C,C9277,B:B,B9277,E:E,"BCG")   <- as written in L9277  fmt #,##0
        values: L=1709867.88
[9278] A="UGA" | C="Uganda" | D="Kasese" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2021, F=0.869, G=0.802, H=0.918, I=32774.25
    L  =SUMIFS(I:I,C:C,C9278,B:B,B9278,E:E,"BCG")   <- as written in L9278  fmt #,##0
        values: L=1616524.19
[9279] A="UGA" | C="Uganda" | D="Kasese" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2022, F=0.815, G=0.708, H=0.89, I=33082.59
    L  =SUMIFS(I:I,C:C,C9279,B:B,B9279,E:E,"BCG")   <- as written in L9279  fmt #,##0
        values: L=1631296.62
[9280] A="UGA" | C="Uganda" | D="Kasese" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2023, F=0.899, G=0.793, H=0.96, I=33428.01
    L  =SUMIFS(I:I,C:C,C9280,B:B,B9280,E:E,"BCG")   <- as written in L9280  fmt #,##0
        values: L=1647780.69
[9281] A="UGA" | C="Uganda" | D="Kasese" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2024, F=0.902, G=0.774, H=0.971, I=34074.63
    L  =SUMIFS(I:I,C:C,C9281,B:B,B9281,E:E,"BCG")   <- as written in L9281  fmt #,##0
        values: L=1679061.51
[9282] A="UGA" | C="Uganda" | D="Kasese" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2025, F=0.825, G=0.604, H=0.953, I=34699.81
    L  =SUMIFS(I:I,C:C,C9282,B:B,B9282,E:E,"BCG")   <- as written in L9282  fmt #,##0
        values: L=1709867.88
[9283] A="UGA" | C="Uganda" | D="Kassanda" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2021, F=0.895, G=0.76, H=0.969, I=12293.47
    L  =SUMIFS(I:I,C:C,C9283,B:B,B9283,E:E,"BCG")   <- as written in L9283  fmt #,##0
        values: L=1616524.19
[9284] A="UGA" | C="Uganda" | D="Kassanda" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2022, F=0.868, G=0.691, H=0.964, I=12405.86
    L  =SUMIFS(I:I,C:C,C9284,B:B,B9284,E:E,"BCG")   <- as written in L9284  fmt #,##0
        values: L=1631296.62
[9285] A="UGA" | C="Uganda" | D="Kassanda" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2023, F=0.929, G=0.792, H=0.984, I=12530.89
    L  =SUMIFS(I:I,C:C,C9285,B:B,B9285,E:E,"BCG")   <- as written in L9285  fmt #,##0
        values: L=1647780.69
[9286] A="UGA" | C="Uganda" | D="Kassanda" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2024, F=0.925, G=0.786, H=0.984, I=12768.07
    L  =SUMIFS(I:I,C:C,C9286,B:B,B9286,E:E,"BCG")   <- as written in L9286  fmt #,##0
        values: L=1679061.51
[9287] A="UGA" | C="Uganda" | D="Kassanda" | E="BCG" | J="Uganda" | K="Porto Novo"
    B,F:I  entered values: B=2025, F=0.864, G=0.651, H=0.972, I=13002.33
    L  =SUMIFS(I:I,C:C,C9287,B:B,B9287,E:E,"BCG")   <- as written in L9287  fmt #,##0
        values: L=1709867.88
[9288] A="UGA" | C="Uganda" | D="Katakwi" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2021, F=0.939, G=0.871, H=0.98, I=6834.3
    L  =SUMIFS(I:I,C:C,C9288,B:B,B9288,E:E,"BCG")   <- as written in L9288  fmt #,##0
        values: L=1616524.19
[9289] A="UGA" | C="Uganda" | D="Katakwi" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2022, F=0.914, G=0.805, H=0.977, I=6896.78
    L  =SUMIFS(I:I,C:C,C9289,B:B,B9289,E:E,"BCG")   <- as written in L9289  fmt #,##0
        values: L=1631296.62
[9290] A="UGA" | C="Uganda" | D="Katakwi" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2023, F=0.95, G=0.871, H=0.989, I=6966.29
    L  =SUMIFS(I:I,C:C,C9290,B:B,B9290,E:E,"BCG")   <- as written in L9290  fmt #,##0
        values: L=1647780.69
[9291] A="UGA" | C="Uganda" | D="Katakwi" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2024, F=0.947, G=0.848, H=0.99, I=7098.14
    L  =SUMIFS(I:I,C:C,C9291,B:B,B9291,E:E,"BCG")   <- as written in L9291  fmt #,##0
        values: L=1679061.51
[9292] A="UGA" | C="Uganda" | D="Katakwi" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2025, F=0.894, G=0.711, H=0.98, I=7228.38
    L  =SUMIFS(I:I,C:C,C9292,B:B,B9292,E:E,"BCG")   <- as written in L9292  fmt #,##0
        values: L=1709867.88
[9293] A="UGA" | C="Uganda" | D="Kayunga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2021, F=0.908, G=0.812, H=0.958, I=15053.35
    L  =SUMIFS(I:I,C:C,C9293,B:B,B9293,E:E,"BCG")   <- as written in L9293  fmt #,##0
        values: L=1616524.19
[9294] A="UGA" | C="Uganda" | D="Kayunga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2022, F=0.877, G=0.724, H=0.962, I=15190.96
    L  =SUMIFS(I:I,C:C,C9294,B:B,B9294,E:E,"BCG")   <- as written in L9294  fmt #,##0
        values: L=1631296.62
[9295] A="UGA" | C="Uganda" | D="Kayunga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2023, F=0.935, G=0.833, H=0.983, I=15344.06
    L  =SUMIFS(I:I,C:C,C9295,B:B,B9295,E:E,"BCG")   <- as written in L9295  fmt #,##0
        values: L=1647780.69
[9296] A="UGA" | C="Uganda" | D="Kayunga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2024, F=0.932, G=0.794, H=0.983, I=15634.49
    L  =SUMIFS(I:I,C:C,C9296,B:B,B9296,E:E,"BCG")   <- as written in L9296  fmt #,##0
        values: L=1679061.51
[9297] A="UGA" | C="Uganda" | D="Kayunga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2025, F=0.873, G=0.635, H=0.969, I=15921.35
    L  =SUMIFS(I:I,C:C,C9297,B:B,B9297,E:E,"BCG")   <- as written in L9297  fmt #,##0
        values: L=1709867.88
[9298] A="UGA" | C="Uganda" | D="Kibaale" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2021, F=0.917, G=0.833, H=0.97, I=11139.62
    L  =SUMIFS(I:I,C:C,C9298,B:B,B9298,E:E,"BCG")   <- as written in L9298  fmt #,##0
        values: L=1616524.19
[9299] A="UGA" | C="Uganda" | D="Kibaale" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2022, F=0.895, G=0.761, H=0.964, I=11241.45
    L  =SUMIFS(I:I,C:C,C9299,B:B,B9299,E:E,"BCG")   <- as written in L9299  fmt #,##0
        values: L=1631296.62
[9300] A="UGA" | C="Uganda" | D="Kibaale" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2023, F=0.941, G=0.852, H=0.984, I=11354.75
    L  =SUMIFS(I:I,C:C,C9300,B:B,B9300,E:E,"BCG")   <- as written in L9300  fmt #,##0
        values: L=1647780.69
[9301] A="UGA" | C="Uganda" | D="Kibaale" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2024, F=0.937, G=0.819, H=0.986, I=11569.67
    L  =SUMIFS(I:I,C:C,C9301,B:B,B9301,E:E,"BCG")   <- as written in L9301  fmt #,##0
        values: L=1679061.51
[9302] A="UGA" | C="Uganda" | D="Kibaale" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2025, F=0.879, G=0.648, H=0.972, I=11781.94
    L  =SUMIFS(I:I,C:C,C9302,B:B,B9302,E:E,"BCG")   <- as written in L9302  fmt #,##0
        values: L=1709867.88
[9303] A="UGA" | C="Uganda" | D="Kiboga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2021, F=0.899, G=0.768, H=0.973, I=6548.18
    L  =SUMIFS(I:I,C:C,C9303,B:B,B9303,E:E,"BCG")   <- as written in L9303  fmt #,##0
        values: L=1616524.19
[9304] A="UGA" | C="Uganda" | D="Kiboga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2022, F=0.874, G=0.685, H=0.972, I=6608.04
    L  =SUMIFS(I:I,C:C,C9304,B:B,B9304,E:E,"BCG")   <- as written in L9304  fmt #,##0
        values: L=1631296.62
[9305] A="UGA" | C="Uganda" | D="Kiboga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2023, F=0.933, G=0.776, H=0.986, I=6674.64
    L  =SUMIFS(I:I,C:C,C9305,B:B,B9305,E:E,"BCG")   <- as written in L9305  fmt #,##0
        values: L=1647780.69
[9306] A="UGA" | C="Uganda" | D="Kiboga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2024, F=0.928, G=0.778, H=0.986, I=6800.97
    L  =SUMIFS(I:I,C:C,C9306,B:B,B9306,E:E,"BCG")   <- as written in L9306  fmt #,##0
        values: L=1679061.51
[9307] A="UGA" | C="Uganda" | D="Kiboga" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2025, F=0.867, G=0.629, H=0.976, I=6925.75
    L  =SUMIFS(I:I,C:C,C9307,B:B,B9307,E:E,"BCG")   <- as written in L9307  fmt #,##0
        values: L=1709867.88
[9308] A="UGA" | C="Uganda" | D="Kibuku" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2021, F=0.924, G=0.851, H=0.968, I=11519.5
    L  =SUMIFS(I:I,C:C,C9308,B:B,B9308,E:E,"BCG")   <- as written in L9308  fmt #,##0
        values: L=1616524.19
[9309] A="UGA" | C="Uganda" | D="Kibuku" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2022, F=0.895, G=0.783, H=0.965, I=11624.8
    L  =SUMIFS(I:I,C:C,C9309,B:B,B9309,E:E,"BCG")   <- as written in L9309  fmt #,##0
        values: L=1631296.62
[9310] A="UGA" | C="Uganda" | D="Kibuku" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2023, F=0.944, G=0.848, H=0.986, I=11741.96
    L  =SUMIFS(I:I,C:C,C9310,B:B,B9310,E:E,"BCG")   <- as written in L9310  fmt #,##0
        values: L=1647780.69
[9311] A="UGA" | C="Uganda" | D="Kibuku" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2024, F=0.941, G=0.828, H=0.988, I=11964.21
    L  =SUMIFS(I:I,C:C,C9311,B:B,B9311,E:E,"BCG")   <- as written in L9311  fmt #,##0
        values: L=1679061.51
[9312] A="UGA" | C="Uganda" | D="Kibuku" | E="BCG" | J="Uganda" | K="Praia"
    B,F:I  entered values: B=2025, F=0.886, G=0.687, H=0.976, I=12183.73
    L  =SUMIFS(I:I,C:C,C9312,B:B,B9312,E:E,"BCG")   <- as written in L9312  fmt #,##0
        values: L=1709867.88
[9313] A="UGA" | C="Uganda" | D="Kikuube" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2021, F=0.936, G=0.874, H=0.973, I=17271.54
    L  =SUMIFS(I:I,C:C,C9313,B:B,B9313,E:E,"BCG")   <- as written in L9313  fmt #,##0
        values: L=1616524.19
[9314] A="UGA" | C="Uganda" | D="Kikuube" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2022, F=0.913, G=0.826, H=0.967, I=17429.43
    L  =SUMIFS(I:I,C:C,C9314,B:B,B9314,E:E,"BCG")   <- as written in L9314  fmt #,##0
        values: L=1631296.62
[9315] A="UGA" | C="Uganda" | D="Kikuube" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2023, F=0.95, G=0.881, H=0.985, I=17605.1
    L  =SUMIFS(I:I,C:C,C9315,B:B,B9315,E:E,"BCG")   <- as written in L9315  fmt #,##0
        values: L=1647780.69
[9316] A="UGA" | C="Uganda" | D="Kikuube" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2024, F=0.945, G=0.855, H=0.986, I=17938.32
    L  =SUMIFS(I:I,C:C,C9316,B:B,B9316,E:E,"BCG")   <- as written in L9316  fmt #,##0
        values: L=1679061.51
[9317] A="UGA" | C="Uganda" | D="Kikuube" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2025, F=0.891, G=0.714, H=0.975, I=18267.44
    L  =SUMIFS(I:I,C:C,C9317,B:B,B9317,E:E,"BCG")   <- as written in L9317  fmt #,##0
        values: L=1709867.88
[9318] A="UGA" | C="Uganda" | D="Kiruhura" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2021, F=0.882, G=0.779, H=0.945, I=15445.34
    L  =SUMIFS(I:I,C:C,C9318,B:B,B9318,E:E,"BCG")   <- as written in L9318  fmt #,##0
        values: L=1616524.19
[9319] A="UGA" | C="Uganda" | D="Kiruhura" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2022, F=0.851, G=0.714, H=0.942, I=15586.53
    L  =SUMIFS(I:I,C:C,C9319,B:B,B9319,E:E,"BCG")   <- as written in L9319  fmt #,##0
        values: L=1631296.62
[9320] A="UGA" | C="Uganda" | D="Kiruhura" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2023, F=0.917, G=0.811, H=0.976, I=15743.62
    L  =SUMIFS(I:I,C:C,C9320,B:B,B9320,E:E,"BCG")   <- as written in L9320  fmt #,##0
        values: L=1647780.69
[9321] A="UGA" | C="Uganda" | D="Kiruhura" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2024, F=0.913, G=0.778, H=0.979, I=16041.62
    L  =SUMIFS(I:I,C:C,C9321,B:B,B9321,E:E,"BCG")   <- as written in L9321  fmt #,##0
        values: L=1679061.51
[9322] A="UGA" | C="Uganda" | D="Kiruhura" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2025, F=0.846, G=0.619, H=0.961, I=16335.94
    L  =SUMIFS(I:I,C:C,C9322,B:B,B9322,E:E,"BCG")   <- as written in L9322  fmt #,##0
        values: L=1709867.88
[9323] A="UGA" | C="Uganda" | D="Kiryandongo" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2021, F=0.944, G=0.881, H=0.982, I=13310.53
    L  =SUMIFS(I:I,C:C,C9323,B:B,B9323,E:E,"BCG")   <- as written in L9323  fmt #,##0
        values: L=1616524.19
[9324] A="UGA" | C="Uganda" | D="Kiryandongo" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2022, F=0.925, G=0.816, H=0.98, I=13432.21
    L  =SUMIFS(I:I,C:C,C9324,B:B,B9324,E:E,"BCG")   <- as written in L9324  fmt #,##0
        values: L=1631296.62
[9325] A="UGA" | C="Uganda" | D="Kiryandongo" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2023, F=0.957, G=0.886, H=0.991, I=13567.58
    L  =SUMIFS(I:I,C:C,C9325,B:B,B9325,E:E,"BCG")   <- as written in L9325  fmt #,##0
        values: L=1647780.69
[9326] A="UGA" | C="Uganda" | D="Kiryandongo" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2024, F=0.953, G=0.863, H=0.99, I=13824.39
    L  =SUMIFS(I:I,C:C,C9326,B:B,B9326,E:E,"BCG")   <- as written in L9326  fmt #,##0
        values: L=1679061.51
[9327] A="UGA" | C="Uganda" | D="Kiryandongo" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2025, F=0.904, G=0.748, H=0.979, I=14078.03
    L  =SUMIFS(I:I,C:C,C9327,B:B,B9327,E:E,"BCG")   <- as written in L9327  fmt #,##0
        values: L=1709867.88
[9328] A="UGA" | C="Uganda" | D="Kisoro" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2021, F=0.942, G=0.897, H=0.97, I=13458.38
    L  =SUMIFS(I:I,C:C,C9328,B:B,B9328,E:E,"BCG")   <- as written in L9328  fmt #,##0
        values: L=1616524.19
[9329] A="UGA" | C="Uganda" | D="Kisoro" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2022, F=0.955, G=0.92, H=0.976, I=13590.67
    L  =SUMIFS(I:I,C:C,C9329,B:B,B9329,E:E,"BCG")   <- as written in L9329  fmt #,##0
        values: L=1631296.62
[9330] A="UGA" | C="Uganda" | D="Kisoro" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2023, F=0.972, G=0.94, H=0.989, I=13747.27
    L  =SUMIFS(I:I,C:C,C9330,B:B,B9330,E:E,"BCG")   <- as written in L9330  fmt #,##0
        values: L=1647780.69
[9331] A="UGA" | C="Uganda" | D="Kisoro" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2024, F=0.967, G=0.924, H=0.989, I=14029.37
    L  =SUMIFS(I:I,C:C,C9331,B:B,B9331,E:E,"BCG")   <- as written in L9331  fmt #,##0
        values: L=1679061.51
[9332] A="UGA" | C="Uganda" | D="Kisoro" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2025, F=0.928, G=0.82, H=0.978, I=14286.78
    L  =SUMIFS(I:I,C:C,C9332,B:B,B9332,E:E,"BCG")   <- as written in L9332  fmt #,##0
        values: L=1709867.88
[9333] A="UGA" | C="Uganda" | D="Kitgum" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2021, F=0.918, G=0.797, H=0.977, I=7775.64
    L  =SUMIFS(I:I,C:C,C9333,B:B,B9333,E:E,"BCG")   <- as written in L9333  fmt #,##0
        values: L=1616524.19
[9334] A="UGA" | C="Uganda" | D="Kitgum" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2022, F=0.887, G=0.715, H=0.969, I=7846.67
    L  =SUMIFS(I:I,C:C,C9334,B:B,B9334,E:E,"BCG")   <- as written in L9334  fmt #,##0
        values: L=1631296.62
[9335] A="UGA" | C="Uganda" | D="Kitgum" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2023, F=0.934, G=0.806, H=0.985, I=7925.68
    L  =SUMIFS(I:I,C:C,C9335,B:B,B9335,E:E,"BCG")   <- as written in L9335  fmt #,##0
        values: L=1647780.69
[9336] A="UGA" | C="Uganda" | D="Kitgum" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2024, F=0.929, G=0.79, H=0.987, I=8076.05
    L  =SUMIFS(I:I,C:C,C9336,B:B,B9336,E:E,"BCG")   <- as written in L9336  fmt #,##0
        values: L=1679061.51
[9337] A="UGA" | C="Uganda" | D="Kitgum" | E="BCG" | J="Uganda" | K="Ribeira Brava"
    B,F:I  entered values: B=2025, F=0.87, G=0.628, H=0.97, I=8224.22
    L  =SUMIFS(I:I,C:C,C9337,B:B,B9337,E:E,"BCG")   <- as written in L9337  fmt #,##0
        values: L=1709867.88
[9338] A="UGA" | C="Uganda" | D="Koboko" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2021, F=0.906, G=0.854, H=0.947, I=10145.27
    L  =SUMIFS(I:I,C:C,C9338,B:B,B9338,E:E,"BCG")   <- as written in L9338  fmt #,##0
        values: L=1616524.19
[9339] A="UGA" | C="Uganda" | D="Koboko" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2022, F=0.875, G=0.778, H=0.934, I=10238.68
    L  =SUMIFS(I:I,C:C,C9339,B:B,B9339,E:E,"BCG")   <- as written in L9339  fmt #,##0
        values: L=1631296.62
[9340] A="UGA" | C="Uganda" | D="Koboko" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2023, F=0.93, G=0.847, H=0.974, I=10343.66
    L  =SUMIFS(I:I,C:C,C9340,B:B,B9340,E:E,"BCG")   <- as written in L9340  fmt #,##0
        values: L=1647780.69
[9341] A="UGA" | C="Uganda" | D="Koboko" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2024, F=0.928, G=0.826, H=0.98, I=10546.7
    L  =SUMIFS(I:I,C:C,C9341,B:B,B9341,E:E,"BCG")   <- as written in L9341  fmt #,##0
        values: L=1679061.51
[9342] A="UGA" | C="Uganda" | D="Koboko" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2025, F=0.861, G=0.633, H=0.963, I=10740.21
    L  =SUMIFS(I:I,C:C,C9342,B:B,B9342,E:E,"BCG")   <- as written in L9342  fmt #,##0
        values: L=1709867.88
[9343] A="UGA" | C="Uganda" | D="Kole" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2021, F=0.943, G=0.876, H=0.98, I=10755.16
    L  =SUMIFS(I:I,C:C,C9343,B:B,B9343,E:E,"BCG")   <- as written in L9343  fmt #,##0
        values: L=1616524.19
[9344] A="UGA" | C="Uganda" | D="Kole" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2022, F=0.919, G=0.804, H=0.977, I=10853.48
    L  =SUMIFS(I:I,C:C,C9344,B:B,B9344,E:E,"BCG")   <- as written in L9344  fmt #,##0
        values: L=1631296.62
[9345] A="UGA" | C="Uganda" | D="Kole" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2023, F=0.953, G=0.863, H=0.99, I=10962.87
    L  =SUMIFS(I:I,C:C,C9345,B:B,B9345,E:E,"BCG")   <- as written in L9345  fmt #,##0
        values: L=1647780.69
[9346] A="UGA" | C="Uganda" | D="Kole" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2024, F=0.949, G=0.836, H=0.99, I=11170.38
    L  =SUMIFS(I:I,C:C,C9346,B:B,B9346,E:E,"BCG")   <- as written in L9346  fmt #,##0
        values: L=1679061.51
[9347] A="UGA" | C="Uganda" | D="Kole" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2025, F=0.896, G=0.672, H=0.978, I=11375.32
    L  =SUMIFS(I:I,C:C,C9347,B:B,B9347,E:E,"BCG")   <- as written in L9347  fmt #,##0
        values: L=1709867.88
[9348] A="UGA" | C="Uganda" | D="Kotido" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2021, F=0.859, G=0.727, H=0.937, I=6767.27
    L  =SUMIFS(I:I,C:C,C9348,B:B,B9348,E:E,"BCG")   <- as written in L9348  fmt #,##0
        values: L=1616524.19
[9349] A="UGA" | C="Uganda" | D="Kotido" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2022, F=0.819, G=0.596, H=0.936, I=6829.13
    L  =SUMIFS(I:I,C:C,C9349,B:B,B9349,E:E,"BCG")   <- as written in L9349  fmt #,##0
        values: L=1631296.62
[9350] A="UGA" | C="Uganda" | D="Kotido" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2023, F=0.894, G=0.734, H=0.969, I=6897.96
    L  =SUMIFS(I:I,C:C,C9350,B:B,B9350,E:E,"BCG")   <- as written in L9350  fmt #,##0
        values: L=1647780.69
[9351] A="UGA" | C="Uganda" | D="Kotido" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2024, F=0.891, G=0.692, H=0.976, I=7028.53
    L  =SUMIFS(I:I,C:C,C9351,B:B,B9351,E:E,"BCG")   <- as written in L9351  fmt #,##0
        values: L=1679061.51
[9352] A="UGA" | C="Uganda" | D="Kotido" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2025, F=0.811, G=0.505, H=0.955, I=7157.48
    L  =SUMIFS(I:I,C:C,C9352,B:B,B9352,E:E,"BCG")   <- as written in L9352  fmt #,##0
        values: L=1709867.88
[9353] A="UGA" | C="Uganda" | D="Kumi" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2021, F=0.953, G=0.899, H=0.984, I=10693.82
    L  =SUMIFS(I:I,C:C,C9353,B:B,B9353,E:E,"BCG")   <- as written in L9353  fmt #,##0
        values: L=1616524.19
[9354] A="UGA" | C="Uganda" | D="Kumi" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2022, F=0.93, G=0.834, H=0.979, I=10791.58
    L  =SUMIFS(I:I,C:C,C9354,B:B,B9354,E:E,"BCG")   <- as written in L9354  fmt #,##0
        values: L=1631296.62
[9355] A="UGA" | C="Uganda" | D="Kumi" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2023, F=0.96, G=0.881, H=0.992, I=10900.34
    L  =SUMIFS(I:I,C:C,C9355,B:B,B9355,E:E,"BCG")   <- as written in L9355  fmt #,##0
        values: L=1647780.69
[9356] A="UGA" | C="Uganda" | D="Kumi" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2024, F=0.957, G=0.87, H=0.991, I=11106.67
    L  =SUMIFS(I:I,C:C,C9356,B:B,B9356,E:E,"BCG")   <- as written in L9356  fmt #,##0
        values: L=1679061.51
[9357] A="UGA" | C="Uganda" | D="Kumi" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2025, F=0.91, G=0.737, H=0.983, I=11310.44
    L  =SUMIFS(I:I,C:C,C9357,B:B,B9357,E:E,"BCG")   <- as written in L9357  fmt #,##0
        values: L=1709867.88
[9358] A="UGA" | C="Uganda" | D="Kwania" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2021, F=0.938, G=0.856, H=0.98, I=7704.26
    L  =SUMIFS(I:I,C:C,C9358,B:B,B9358,E:E,"BCG")   <- as written in L9358  fmt #,##0
        values: L=1616524.19
[9359] A="UGA" | C="Uganda" | D="Kwania" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2022, F=0.913, G=0.775, H=0.976, I=7774.69
    L  =SUMIFS(I:I,C:C,C9359,B:B,B9359,E:E,"BCG")   <- as written in L9359  fmt #,##0
        values: L=1631296.62
[9360] A="UGA" | C="Uganda" | D="Kwania" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2023, F=0.949, G=0.856, H=0.99, I=7853.05
    L  =SUMIFS(I:I,C:C,C9360,B:B,B9360,E:E,"BCG")   <- as written in L9360  fmt #,##0
        values: L=1647780.69
[9361] A="UGA" | C="Uganda" | D="Kwania" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2024, F=0.945, G=0.834, H=0.989, I=8001.69
    L  =SUMIFS(I:I,C:C,C9361,B:B,B9361,E:E,"BCG")   <- as written in L9361  fmt #,##0
        values: L=1679061.51
[9362] A="UGA" | C="Uganda" | D="Kwania" | E="BCG" | J="Uganda" | K="Ribeira Grande"
    B,F:I  entered values: B=2025, F=0.89, G=0.682, H=0.981, I=8148.5
    L  =SUMIFS(I:I,C:C,C9362,B:B,B9362,E:E,"BCG")   <- as written in L9362  fmt #,##0
        values: L=1709867.88
[9363] A="UGA" | C="Uganda" | D="Kween" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2021, F=0.934, G=0.86, H=0.977, I=4181.22
    L  =SUMIFS(I:I,C:C,C9363,B:B,B9363,E:E,"BCG")   <- as written in L9363  fmt #,##0
        values: L=1616524.19
[9364] A="UGA" | C="Uganda" | D="Kween" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2022, F=0.908, G=0.795, H=0.973, I=4219.45
    L  =SUMIFS(I:I,C:C,C9364,B:B,B9364,E:E,"BCG")   <- as written in L9364  fmt #,##0
        values: L=1631296.62
[9365] A="UGA" | C="Uganda" | D="Kween" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2023, F=0.947, G=0.865, H=0.989, I=4261.97
    L  =SUMIFS(I:I,C:C,C9365,B:B,B9365,E:E,"BCG")   <- as written in L9365  fmt #,##0
        values: L=1647780.69
[9366] A="UGA" | C="Uganda" | D="Kween" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2024, F=0.944, G=0.836, H=0.989, I=4342.64
    L  =SUMIFS(I:I,C:C,C9366,B:B,B9366,E:E,"BCG")   <- as written in L9366  fmt #,##0
        values: L=1679061.51
[9367] A="UGA" | C="Uganda" | D="Kween" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2025, F=0.888, G=0.691, H=0.978, I=4422.32
    L  =SUMIFS(I:I,C:C,C9367,B:B,B9367,E:E,"BCG")   <- as written in L9367  fmt #,##0
        values: L=1709867.88
[9368] A="UGA" | C="Uganda" | D="Kyankwanzi" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2021, F=0.925, G=0.808, H=0.98, I=12990.3
    L  =SUMIFS(I:I,C:C,C9368,B:B,B9368,E:E,"BCG")   <- as written in L9368  fmt #,##0
        values: L=1616524.19
[9369] A="UGA" | C="Uganda" | D="Kyankwanzi" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2022, F=0.904, G=0.755, H=0.977, I=13109.05
    L  =SUMIFS(I:I,C:C,C9369,B:B,B9369,E:E,"BCG")   <- as written in L9369  fmt #,##0
        values: L=1631296.62
[9370] A="UGA" | C="Uganda" | D="Kyankwanzi" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2023, F=0.947, G=0.846, H=0.989, I=13241.17
    L  =SUMIFS(I:I,C:C,C9370,B:B,B9370,E:E,"BCG")   <- as written in L9370  fmt #,##0
        values: L=1647780.69
[9371] A="UGA" | C="Uganda" | D="Kyankwanzi" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2024, F=0.941, G=0.821, H=0.988, I=13491.8
    L  =SUMIFS(I:I,C:C,C9371,B:B,B9371,E:E,"BCG")   <- as written in L9371  fmt #,##0
        values: L=1679061.51
[9372] A="UGA" | C="Uganda" | D="Kyankwanzi" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2025, F=0.886, G=0.66, H=0.976, I=13739.34
    L  =SUMIFS(I:I,C:C,C9372,B:B,B9372,E:E,"BCG")   <- as written in L9372  fmt #,##0
        values: L=1709867.88
[9373] A="UGA" | C="Uganda" | D="Kyegegwa" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2021, F=0.891, G=0.789, H=0.951, I=22524.07
    L  =SUMIFS(I:I,C:C,C9373,B:B,B9373,E:E,"BCG")   <- as written in L9373  fmt #,##0
        values: L=1616524.19
[9374] A="UGA" | C="Uganda" | D="Kyegegwa" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2022, F=0.861, G=0.696, H=0.951, I=22729.98
    L  =SUMIFS(I:I,C:C,C9374,B:B,B9374,E:E,"BCG")   <- as written in L9374  fmt #,##0
        values: L=1631296.62
[9375] A="UGA" | C="Uganda" | D="Kyegegwa" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2023, F=0.925, G=0.818, H=0.979, I=22959.07
    L  =SUMIFS(I:I,C:C,C9375,B:B,B9375,E:E,"BCG")   <- as written in L9375  fmt #,##0
        values: L=1647780.69
[9376] A="UGA" | C="Uganda" | D="Kyegegwa" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2024, F=0.922, G=0.799, H=0.982, I=23393.64
    L  =SUMIFS(I:I,C:C,C9376,B:B,B9376,E:E,"BCG")   <- as written in L9376  fmt #,##0
        values: L=1679061.51
[9377] A="UGA" | C="Uganda" | D="Kyegegwa" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2025, F=0.857, G=0.619, H=0.967, I=23822.85
    L  =SUMIFS(I:I,C:C,C9377,B:B,B9377,E:E,"BCG")   <- as written in L9377  fmt #,##0
        values: L=1709867.88
[9378] A="UGA" | C="Uganda" | D="Kyenjojo" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2021, F=0.893, G=0.801, H=0.952, I=23786.37
    L  =SUMIFS(I:I,C:C,C9378,B:B,B9378,E:E,"BCG")   <- as written in L9378  fmt #,##0
        values: L=1616524.19
[9379] A="UGA" | C="Uganda" | D="Kyenjojo" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2022, F=0.864, G=0.737, H=0.947, I=24003.81
    L  =SUMIFS(I:I,C:C,C9379,B:B,B9379,E:E,"BCG")   <- as written in L9379  fmt #,##0
        values: L=1631296.62
[9380] A="UGA" | C="Uganda" | D="Kyenjojo" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2023, F=0.927, G=0.834, H=0.978, I=24245.74
    L  =SUMIFS(I:I,C:C,C9380,B:B,B9380,E:E,"BCG")   <- as written in L9380  fmt #,##0
        values: L=1647780.69
[9381] A="UGA" | C="Uganda" | D="Kyenjojo" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2024, F=0.924, G=0.812, H=0.98, I=24704.66
    L  =SUMIFS(I:I,C:C,C9381,B:B,B9381,E:E,"BCG")   <- as written in L9381  fmt #,##0
        values: L=1679061.51
[9382] A="UGA" | C="Uganda" | D="Kyenjojo" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2025, F=0.862, G=0.644, H=0.964, I=25157.93
    L  =SUMIFS(I:I,C:C,C9382,B:B,B9382,E:E,"BCG")   <- as written in L9382  fmt #,##0
        values: L=1709867.88
[9383] A="UGA" | C="Uganda" | D="Kyotara" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2021, F=0.872, G=0.767, H=0.939, I=7717.16
    L  =SUMIFS(I:I,C:C,C9383,B:B,B9383,E:E,"BCG")   <- as written in L9383  fmt #,##0
        values: L=1616524.19
[9384] A="UGA" | C="Uganda" | D="Kyotara" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2022, F=0.837, G=0.658, H=0.946, I=7787.65
    L  =SUMIFS(I:I,C:C,C9384,B:B,B9384,E:E,"BCG")   <- as written in L9384  fmt #,##0
        values: L=1631296.62
[9385] A="UGA" | C="Uganda" | D="Kyotara" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2023, F=0.911, G=0.783, H=0.977, I=7866.11
    L  =SUMIFS(I:I,C:C,C9385,B:B,B9385,E:E,"BCG")   <- as written in L9385  fmt #,##0
        values: L=1647780.69
[9386] A="UGA" | C="Uganda" | D="Kyotara" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2024, F=0.914, G=0.768, H=0.98, I=8014.98
    L  =SUMIFS(I:I,C:C,C9386,B:B,B9386,E:E,"BCG")   <- as written in L9386  fmt #,##0
        values: L=1679061.51
[9387] A="UGA" | C="Uganda" | D="Kyotara" | E="BCG" | J="Uganda" | K="Ribeira Grande de Santiago"
    B,F:I  entered values: B=2025, F=0.849, G=0.635, H=0.96, I=8162.03
    L  =SUMIFS(I:I,C:C,C9387,B:B,B9387,E:E,"BCG")   <- as written in L9387  fmt #,##0
        values: L=1709867.88
[9388] A="UGA" | C="Uganda" | D="Lamwo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2021, F=0.889, G=0.756, H=0.968, I=5270.76
    L  =SUMIFS(I:I,C:C,C9388,B:B,B9388,E:E,"BCG")   <- as written in L9388  fmt #,##0
        values: L=1616524.19
[9389] A="UGA" | C="Uganda" | D="Lamwo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2022, F=0.856, G=0.658, H=0.955, I=5318.69
    L  =SUMIFS(I:I,C:C,C9389,B:B,B9389,E:E,"BCG")   <- as written in L9389  fmt #,##0
        values: L=1631296.62
[9390] A="UGA" | C="Uganda" | D="Lamwo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2023, F=0.906, G=0.77, H=0.973, I=5371.98
    L  =SUMIFS(I:I,C:C,C9390,B:B,B9390,E:E,"BCG")   <- as written in L9390  fmt #,##0
        values: L=1647780.69
[9391] A="UGA" | C="Uganda" | D="Lamwo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2024, F=0.9, G=0.742, H=0.974, I=5475.26
    L  =SUMIFS(I:I,C:C,C9391,B:B,B9391,E:E,"BCG")   <- as written in L9391  fmt #,##0
        values: L=1679061.51
[9392] A="UGA" | C="Uganda" | D="Lamwo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2025, F=0.835, G=0.606, H=0.954, I=5575.71
    L  =SUMIFS(I:I,C:C,C9392,B:B,B9392,E:E,"BCG")   <- as written in L9392  fmt #,##0
        values: L=1709867.88
[9393] A="UGA" | C="Uganda" | D="Lira" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2021, F=0.94, G=0.863, H=0.98, I=15951.68
    L  =SUMIFS(I:I,C:C,C9393,B:B,B9393,E:E,"BCG")   <- as written in L9393  fmt #,##0
        values: L=1616524.19
[9394] A="UGA" | C="Uganda" | D="Lira" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2022, F=0.916, G=0.802, H=0.977, I=16097.5
    L  =SUMIFS(I:I,C:C,C9394,B:B,B9394,E:E,"BCG")   <- as written in L9394  fmt #,##0
        values: L=1631296.62
[9395] A="UGA" | C="Uganda" | D="Lira" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2023, F=0.952, G=0.863, H=0.99, I=16259.74
    L  =SUMIFS(I:I,C:C,C9395,B:B,B9395,E:E,"BCG")   <- as written in L9395  fmt #,##0
        values: L=1647780.69
[9396] A="UGA" | C="Uganda" | D="Lira" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2024, F=0.948, G=0.827, H=0.988, I=16567.51
    L  =SUMIFS(I:I,C:C,C9396,B:B,B9396,E:E,"BCG")   <- as written in L9396  fmt #,##0
        values: L=1679061.51
[9397] A="UGA" | C="Uganda" | D="Lira" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2025, F=0.895, G=0.674, H=0.98, I=16871.48
    L  =SUMIFS(I:I,C:C,C9397,B:B,B9397,E:E,"BCG")   <- as written in L9397  fmt #,##0
        values: L=1709867.88
[9398] A="UGA" | C="Uganda" | D="Luuka" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2021, F=0.907, G=0.826, H=0.961, I=10585.37
    L  =SUMIFS(I:I,C:C,C9398,B:B,B9398,E:E,"BCG")   <- as written in L9398  fmt #,##0
        values: L=1616524.19
[9399] A="UGA" | C="Uganda" | D="Luuka" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2022, F=0.874, G=0.708, H=0.962, I=10682.14
    L  =SUMIFS(I:I,C:C,C9399,B:B,B9399,E:E,"BCG")   <- as written in L9399  fmt #,##0
        values: L=1631296.62
[9400] A="UGA" | C="Uganda" | D="Luuka" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2023, F=0.933, G=0.831, H=0.982, I=10789.8
    L  =SUMIFS(I:I,C:C,C9400,B:B,B9400,E:E,"BCG")   <- as written in L9400  fmt #,##0
        values: L=1647780.69
[9401] A="UGA" | C="Uganda" | D="Luuka" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2024, F=0.931, G=0.816, H=0.984, I=10994.03
    L  =SUMIFS(I:I,C:C,C9401,B:B,B9401,E:E,"BCG")   <- as written in L9401  fmt #,##0
        values: L=1679061.51
[9402] A="UGA" | C="Uganda" | D="Luuka" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2025, F=0.871, G=0.653, H=0.97, I=11195.74
    L  =SUMIFS(I:I,C:C,C9402,B:B,B9402,E:E,"BCG")   <- as written in L9402  fmt #,##0
        values: L=1709867.88
[9403] A="UGA" | C="Uganda" | D="Luwero" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2021, F=0.888, G=0.768, H=0.955, I=19578.66
    L  =SUMIFS(I:I,C:C,C9403,B:B,B9403,E:E,"BCG")   <- as written in L9403  fmt #,##0
        values: L=1616524.19
[9404] A="UGA" | C="Uganda" | D="Luwero" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2022, F=0.86, G=0.677, H=0.96, I=19757.64
    L  =SUMIFS(I:I,C:C,C9404,B:B,B9404,E:E,"BCG")   <- as written in L9404  fmt #,##0
        values: L=1631296.62
[9405] A="UGA" | C="Uganda" | D="Luwero" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2023, F=0.926, G=0.805, H=0.984, I=19956.77
    L  =SUMIFS(I:I,C:C,C9405,B:B,B9405,E:E,"BCG")   <- as written in L9405  fmt #,##0
        values: L=1647780.69
[9406] A="UGA" | C="Uganda" | D="Luwero" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2024, F=0.925, G=0.786, H=0.984, I=20334.51
    L  =SUMIFS(I:I,C:C,C9406,B:B,B9406,E:E,"BCG")   <- as written in L9406  fmt #,##0
        values: L=1679061.51
[9407] A="UGA" | C="Uganda" | D="Luwero" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2025, F=0.861, G=0.618, H=0.968, I=20707.59
    L  =SUMIFS(I:I,C:C,C9407,B:B,B9407,E:E,"BCG")   <- as written in L9407  fmt #,##0
        values: L=1709867.88
[9408] A="UGA" | C="Uganda" | D="Lwengo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2021, F=0.892, G=0.809, H=0.945, I=11065.84
    L  =SUMIFS(I:I,C:C,C9408,B:B,B9408,E:E,"BCG")   <- as written in L9408  fmt #,##0
        values: L=1616524.19
[9409] A="UGA" | C="Uganda" | D="Lwengo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2022, F=0.857, G=0.703, H=0.949, I=11167
    L  =SUMIFS(I:I,C:C,C9409,B:B,B9409,E:E,"BCG")   <- as written in L9409  fmt #,##0
        values: L=1631296.62
[9410] A="UGA" | C="Uganda" | D="Lwengo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2023, F=0.924, G=0.814, H=0.98, I=11279.54
    L  =SUMIFS(I:I,C:C,C9410,B:B,B9410,E:E,"BCG")   <- as written in L9410  fmt #,##0
        values: L=1647780.69
[9411] A="UGA" | C="Uganda" | D="Lwengo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2024, F=0.925, G=0.823, H=0.983, I=11493.04
    L  =SUMIFS(I:I,C:C,C9411,B:B,B9411,E:E,"BCG")   <- as written in L9411  fmt #,##0
        values: L=1679061.51
[9412] A="UGA" | C="Uganda" | D="Lwengo" | E="BCG" | J="Uganda" | K="Sal"
    B,F:I  entered values: B=2025, F=0.861, G=0.644, H=0.97, I=11703.91
    L  =SUMIFS(I:I,C:C,C9412,B:B,B9412,E:E,"BCG")   <- as written in L9412  fmt #,##0
        values: L=1709867.88
[9413] A="UGA" | C="Uganda" | D="Lyantonde" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2021, F=0.89, G=0.781, H=0.952, I=4316.66
    L  =SUMIFS(I:I,C:C,C9413,B:B,B9413,E:E,"BCG")   <- as written in L9413  fmt #,##0
        values: L=1616524.19
[9414] A="UGA" | C="Uganda" | D="Lyantonde" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2022, F=0.858, G=0.711, H=0.954, I=4356.12
    L  =SUMIFS(I:I,C:C,C9414,B:B,B9414,E:E,"BCG")   <- as written in L9414  fmt #,##0
        values: L=1631296.62
[9415] A="UGA" | C="Uganda" | D="Lyantonde" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2023, F=0.921, G=0.804, H=0.981, I=4400.03
    L  =SUMIFS(I:I,C:C,C9415,B:B,B9415,E:E,"BCG")   <- as written in L9415  fmt #,##0
        values: L=1647780.69
[9416] A="UGA" | C="Uganda" | D="Lyantonde" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2024, F=0.92, G=0.792, H=0.985, I=4483.31
    L  =SUMIFS(I:I,C:C,C9416,B:B,B9416,E:E,"BCG")   <- as written in L9416  fmt #,##0
        values: L=1679061.51
[9417] A="UGA" | C="Uganda" | D="Lyantonde" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2025, F=0.856, G=0.638, H=0.967, I=4565.57
    L  =SUMIFS(I:I,C:C,C9417,B:B,B9417,E:E,"BCG")   <- as written in L9417  fmt #,##0
        values: L=1709867.88
[9418] A="UGA" | C="Uganda" | D="Manafwa" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2021, F=0.952, G=0.904, H=0.981, I=7213.85
    L  =SUMIFS(I:I,C:C,C9418,B:B,B9418,E:E,"BCG")   <- as written in L9418  fmt #,##0
        values: L=1616524.19
[9419] A="UGA" | C="Uganda" | D="Manafwa" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2022, F=0.931, G=0.848, H=0.979, I=7279.8
    L  =SUMIFS(I:I,C:C,C9419,B:B,B9419,E:E,"BCG")   <- as written in L9419  fmt #,##0
        values: L=1631296.62
[9420] A="UGA" | C="Uganda" | D="Manafwa" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2023, F=0.962, G=0.899, H=0.991, I=7353.17
    L  =SUMIFS(I:I,C:C,C9420,B:B,B9420,E:E,"BCG")   <- as written in L9420  fmt #,##0
        values: L=1647780.69
[9421] A="UGA" | C="Uganda" | D="Manafwa" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2024, F=0.958, G=0.882, H=0.992, I=7492.35
    L  =SUMIFS(I:I,C:C,C9421,B:B,B9421,E:E,"BCG")   <- as written in L9421  fmt #,##0
        values: L=1679061.51
[9422] A="UGA" | C="Uganda" | D="Manafwa" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2025, F=0.911, G=0.76, H=0.981, I=7629.81
    L  =SUMIFS(I:I,C:C,C9422,B:B,B9422,E:E,"BCG")   <- as written in L9422  fmt #,##0
        values: L=1709867.88
[9423] A="UGA" | C="Uganda" | D="Maracha" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2021, F=0.899, G=0.834, H=0.94, I=8164.84
    L  =SUMIFS(I:I,C:C,C9423,B:B,B9423,E:E,"BCG")   <- as written in L9423  fmt #,##0
        values: L=1616524.19
[9424] A="UGA" | C="Uganda" | D="Maracha" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2022, F=0.873, G=0.789, H=0.931, I=8241.37
    L  =SUMIFS(I:I,C:C,C9424,B:B,B9424,E:E,"BCG")   <- as written in L9424  fmt #,##0
        values: L=1631296.62
[9425] A="UGA" | C="Uganda" | D="Maracha" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2023, F=0.93, G=0.849, H=0.976, I=8328.19
    L  =SUMIFS(I:I,C:C,C9425,B:B,B9425,E:E,"BCG")   <- as written in L9425  fmt #,##0
        values: L=1647780.69
[9426] A="UGA" | C="Uganda" | D="Maracha" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2024, F=0.929, G=0.819, H=0.982, I=8489.83
    L  =SUMIFS(I:I,C:C,C9426,B:B,B9426,E:E,"BCG")   <- as written in L9426  fmt #,##0
        values: L=1679061.51
[9427] A="UGA" | C="Uganda" | D="Maracha" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2025, F=0.86, G=0.645, H=0.963, I=8645.6
    L  =SUMIFS(I:I,C:C,C9427,B:B,B9427,E:E,"BCG")   <- as written in L9427  fmt #,##0
        values: L=1709867.88
[9428] A="UGA" | C="Uganda" | D="Masaka" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2021, F=0.89, G=0.792, H=0.948, I=11776.02
    L  =SUMIFS(I:I,C:C,C9428,B:B,B9428,E:E,"BCG")   <- as written in L9428  fmt #,##0
        values: L=1616524.19
[9429] A="UGA" | C="Uganda" | D="Masaka" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2022, F=0.858, G=0.711, H=0.952, I=11883.68
    L  =SUMIFS(I:I,C:C,C9429,B:B,B9429,E:E,"BCG")   <- as written in L9429  fmt #,##0
        values: L=1631296.62
[9430] A="UGA" | C="Uganda" | D="Masaka" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2023, F=0.924, G=0.792, H=0.981, I=12003.45
    L  =SUMIFS(I:I,C:C,C9430,B:B,B9430,E:E,"BCG")   <- as written in L9430  fmt #,##0
        values: L=1647780.69
[9431] A="UGA" | C="Uganda" | D="Masaka" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2024, F=0.927, G=0.808, H=0.983, I=12230.65
    L  =SUMIFS(I:I,C:C,C9431,B:B,B9431,E:E,"BCG")   <- as written in L9431  fmt #,##0
        values: L=1679061.51
[9432] A="UGA" | C="Uganda" | D="Masaka" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2025, F=0.866, G=0.655, H=0.969, I=12455.05
    L  =SUMIFS(I:I,C:C,C9432,B:B,B9432,E:E,"BCG")   <- as written in L9432  fmt #,##0
        values: L=1709867.88
[9433] A="UGA" | C="Uganda" | D="Masindi" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2021, F=0.94, G=0.854, H=0.98, I=13156.94
    L  =SUMIFS(I:I,C:C,C9433,B:B,B9433,E:E,"BCG")   <- as written in L9433  fmt #,##0
        values: L=1616524.19
[9434] A="UGA" | C="Uganda" | D="Masindi" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2022, F=0.924, G=0.813, H=0.978, I=13277.22
    L  =SUMIFS(I:I,C:C,C9434,B:B,B9434,E:E,"BCG")   <- as written in L9434  fmt #,##0
        values: L=1631296.62
[9435] A="UGA" | C="Uganda" | D="Masindi" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2023, F=0.957, G=0.877, H=0.99, I=13411.04
    L  =SUMIFS(I:I,C:C,C9435,B:B,B9435,E:E,"BCG")   <- as written in L9435  fmt #,##0
        values: L=1647780.69
[9436] A="UGA" | C="Uganda" | D="Masindi" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2024, F=0.953, G=0.861, H=0.989, I=13664.88
    L  =SUMIFS(I:I,C:C,C9436,B:B,B9436,E:E,"BCG")   <- as written in L9436  fmt #,##0
        values: L=1679061.51
[9437] A="UGA" | C="Uganda" | D="Masindi" | E="BCG" | J="Uganda" | K="Santa Catarina"
    B,F:I  entered values: B=2025, F=0.903, G=0.73, H=0.977, I=13915.59
    L  =SUMIFS(I:I,C:C,C9437,B:B,B9437,E:E,"BCG")   <- as written in L9437  fmt #,##0
        values: L=1709867.88
[9438] A="UGA" | C="Uganda" | D="Mayuge" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2021, F=0.897, G=0.806, H=0.956, I=23952.72
    L  =SUMIFS(I:I,C:C,C9438,B:B,B9438,E:E,"BCG")   <- as written in L9438  fmt #,##0
        values: L=1616524.19
[9439] A="UGA" | C="Uganda" | D="Mayuge" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2022, F=0.864, G=0.701, H=0.957, I=24171.69
    L  =SUMIFS(I:I,C:C,C9439,B:B,B9439,E:E,"BCG")   <- as written in L9439  fmt #,##0
        values: L=1631296.62
[9440] A="UGA" | C="Uganda" | D="Mayuge" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2023, F=0.928, G=0.822, H=0.982, I=24415.31
    L  =SUMIFS(I:I,C:C,C9440,B:B,B9440,E:E,"BCG")   <- as written in L9440  fmt #,##0
        values: L=1647780.69
[9441] A="UGA" | C="Uganda" | D="Mayuge" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2024, F=0.927, G=0.806, H=0.983, I=24877.44
    L  =SUMIFS(I:I,C:C,C9441,B:B,B9441,E:E,"BCG")   <- as written in L9441  fmt #,##0
        values: L=1679061.51
[9442] A="UGA" | C="Uganda" | D="Mayuge" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2025, F=0.868, G=0.665, H=0.968, I=25333.87
    L  =SUMIFS(I:I,C:C,C9442,B:B,B9442,E:E,"BCG")   <- as written in L9442  fmt #,##0
        values: L=1709867.88
[9443] A="UGA" | C="Uganda" | D="Mbale" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2021, F=0.949, G=0.897, H=0.98, I=21216.87
    L  =SUMIFS(I:I,C:C,C9443,B:B,B9443,E:E,"BCG")   <- as written in L9443  fmt #,##0
        values: L=1616524.19
[9444] A="UGA" | C="Uganda" | D="Mbale" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2022, F=0.927, G=0.833, H=0.979, I=21410.83
    L  =SUMIFS(I:I,C:C,C9444,B:B,B9444,E:E,"BCG")   <- as written in L9444  fmt #,##0
        values: L=1631296.62
[9445] A="UGA" | C="Uganda" | D="Mbale" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2023, F=0.96, G=0.899, H=0.991, I=21626.62
    L  =SUMIFS(I:I,C:C,C9445,B:B,B9445,E:E,"BCG")   <- as written in L9445  fmt #,##0
        values: L=1647780.69
[9446] A="UGA" | C="Uganda" | D="Mbale" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2024, F=0.956, G=0.86, H=0.992, I=22035.96
    L  =SUMIFS(I:I,C:C,C9446,B:B,B9446,E:E,"BCG")   <- as written in L9446  fmt #,##0
        values: L=1679061.51
[9447] A="UGA" | C="Uganda" | D="Mbale" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2025, F=0.908, G=0.743, H=0.981, I=22440.27
    L  =SUMIFS(I:I,C:C,C9447,B:B,B9447,E:E,"BCG")   <- as written in L9447  fmt #,##0
        values: L=1709867.88
[9448] A="UGA" | C="Uganda" | D="Mbarara" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2021, F=0.917, G=0.832, H=0.965, I=17707.2
    L  =SUMIFS(I:I,C:C,C9448,B:B,B9448,E:E,"BCG")   <- as written in L9448  fmt #,##0
        values: L=1616524.19
[9449] A="UGA" | C="Uganda" | D="Mbarara" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2022, F=0.891, G=0.753, H=0.964, I=17869.07
    L  =SUMIFS(I:I,C:C,C9449,B:B,B9449,E:E,"BCG")   <- as written in L9449  fmt #,##0
        values: L=1631296.62
[9450] A="UGA" | C="Uganda" | D="Mbarara" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2023, F=0.942, G=0.856, H=0.983, I=18049.16
    L  =SUMIFS(I:I,C:C,C9450,B:B,B9450,E:E,"BCG")   <- as written in L9450  fmt #,##0
        values: L=1647780.69
[9451] A="UGA" | C="Uganda" | D="Mbarara" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2024, F=0.939, G=0.844, H=0.985, I=18390.8
    L  =SUMIFS(I:I,C:C,C9451,B:B,B9451,E:E,"BCG")   <- as written in L9451  fmt #,##0
        values: L=1679061.51
[9452] A="UGA" | C="Uganda" | D="Mbarara" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2025, F=0.883, G=0.68, H=0.974, I=18728.22
    L  =SUMIFS(I:I,C:C,C9452,B:B,B9452,E:E,"BCG")   <- as written in L9452  fmt #,##0
        values: L=1709867.88
[9453] A="UGA" | C="Uganda" | D="Mitooma" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2021, F=0.923, G=0.85, H=0.97, I=6566.42
    L  =SUMIFS(I:I,C:C,C9453,B:B,B9453,E:E,"BCG")   <- as written in L9453  fmt #,##0
        values: L=1616524.19
[9454] A="UGA" | C="Uganda" | D="Mitooma" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2022, F=0.904, G=0.797, H=0.969, I=6626.45
    L  =SUMIFS(I:I,C:C,C9454,B:B,B9454,E:E,"BCG")   <- as written in L9454  fmt #,##0
        values: L=1631296.62
[9455] A="UGA" | C="Uganda" | D="Mitooma" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2023, F=0.946, G=0.872, H=0.986, I=6693.24
    L  =SUMIFS(I:I,C:C,C9455,B:B,B9455,E:E,"BCG")   <- as written in L9455  fmt #,##0
        values: L=1647780.69
[9456] A="UGA" | C="Uganda" | D="Mitooma" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2024, F=0.941, G=0.831, H=0.987, I=6819.93
    L  =SUMIFS(I:I,C:C,C9456,B:B,B9456,E:E,"BCG")   <- as written in L9456  fmt #,##0
        values: L=1679061.51
[9457] A="UGA" | C="Uganda" | D="Mitooma" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2025, F=0.882, G=0.671, H=0.975, I=6945.05
    L  =SUMIFS(I:I,C:C,C9457,B:B,B9457,E:E,"BCG")   <- as written in L9457  fmt #,##0
        values: L=1709867.88
[9458] A="UGA" | C="Uganda" | D="Mityana" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2021, F=0.897, G=0.811, H=0.96, I=13240.84
    L  =SUMIFS(I:I,C:C,C9458,B:B,B9458,E:E,"BCG")   <- as written in L9458  fmt #,##0
        values: L=1616524.19
[9459] A="UGA" | C="Uganda" | D="Mityana" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2022, F=0.867, G=0.713, H=0.956, I=13361.88
    L  =SUMIFS(I:I,C:C,C9459,B:B,B9459,E:E,"BCG")   <- as written in L9459  fmt #,##0
        values: L=1631296.62
[9460] A="UGA" | C="Uganda" | D="Mityana" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2023, F=0.93, G=0.83, H=0.983, I=13496.55
    L  =SUMIFS(I:I,C:C,C9460,B:B,B9460,E:E,"BCG")   <- as written in L9460  fmt #,##0
        values: L=1647780.69
[9461] A="UGA" | C="Uganda" | D="Mityana" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2024, F=0.928, G=0.813, H=0.984, I=13752.02
    L  =SUMIFS(I:I,C:C,C9461,B:B,B9461,E:E,"BCG")   <- as written in L9461  fmt #,##0
        values: L=1679061.51
[9462] A="UGA" | C="Uganda" | D="Mityana" | E="BCG" | J="Uganda" | K="Santa Catarina do Fogo"
    B,F:I  entered values: B=2025, F=0.867, G=0.685, H=0.971, I=14004.33
    L  =SUMIFS(I:I,C:C,C9462,B:B,B9462,E:E,"BCG")   <- as written in L9462  fmt #,##0
        values: L=1709867.88
[9463] A="UGA" | C="Uganda" | D="Moroto" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.849, G=0.717, H=0.934, I=4500.59
    L  =SUMIFS(I:I,C:C,C9463,B:B,B9463,E:E,"BCG")   <- as written in L9463  fmt #,##0
        values: L=1616524.19
[9464] A="UGA" | C="Uganda" | D="Moroto" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.811, G=0.609, H=0.924, I=4541.45
    L  =SUMIFS(I:I,C:C,C9464,B:B,B9464,E:E,"BCG")   <- as written in L9464  fmt #,##0
        values: L=1631296.62
[9465] A="UGA" | C="Uganda" | D="Moroto" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.884, G=0.701, H=0.969, I=4587.15
    L  =SUMIFS(I:I,C:C,C9465,B:B,B9465,E:E,"BCG")   <- as written in L9465  fmt #,##0
        values: L=1647780.69
[9466] A="UGA" | C="Uganda" | D="Moroto" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.886, G=0.722, H=0.971, I=4673.95
    L  =SUMIFS(I:I,C:C,C9466,B:B,B9466,E:E,"BCG")   <- as written in L9466  fmt #,##0
        values: L=1679061.51
[9467] A="UGA" | C="Uganda" | D="Moroto" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.803, G=0.548, H=0.947, I=4759.7
    L  =SUMIFS(I:I,C:C,C9467,B:B,B9467,E:E,"BCG")   <- as written in L9467  fmt #,##0
        values: L=1709867.88
[9468] A="UGA" | C="Uganda" | D="Moyo" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.913, G=0.808, H=0.972, I=3669.09
    L  =SUMIFS(I:I,C:C,C9468,B:B,B9468,E:E,"BCG")   <- as written in L9468  fmt #,##0
        values: L=1616524.19
[9469] A="UGA" | C="Uganda" | D="Moyo" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.881, G=0.722, H=0.963, I=3701.45
    L  =SUMIFS(I:I,C:C,C9469,B:B,B9469,E:E,"BCG")   <- as written in L9469  fmt #,##0
        values: L=1631296.62
[9470] A="UGA" | C="Uganda" | D="Moyo" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.928, G=0.805, H=0.983, I=3737.27
    L  =SUMIFS(I:I,C:C,C9470,B:B,B9470,E:E,"BCG")   <- as written in L9470  fmt #,##0
        values: L=1647780.69
[9471] A="UGA" | C="Uganda" | D="Moyo" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.925, G=0.793, H=0.982, I=3815.51
    L  =SUMIFS(I:I,C:C,C9471,B:B,B9471,E:E,"BCG")   <- as written in L9471  fmt #,##0
        values: L=1679061.51
[9472] A="UGA" | C="Uganda" | D="Moyo" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.863, G=0.648, H=0.968, I=3885.52
    L  =SUMIFS(I:I,C:C,C9472,B:B,B9472,E:E,"BCG")   <- as written in L9472  fmt #,##0
        values: L=1709867.88
[9473] A="UGA" | C="Uganda" | D="Mpigi" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.892, G=0.817, H=0.944, I=11335.15
    L  =SUMIFS(I:I,C:C,C9473,B:B,B9473,E:E,"BCG")   <- as written in L9473  fmt #,##0
        values: L=1616524.19
[9474] A="UGA" | C="Uganda" | D="Mpigi" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.86, G=0.718, H=0.942, I=11438.77
    L  =SUMIFS(I:I,C:C,C9474,B:B,B9474,E:E,"BCG")   <- as written in L9474  fmt #,##0
        values: L=1631296.62
[9475] A="UGA" | C="Uganda" | D="Mpigi" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.927, G=0.826, H=0.98, I=11554.06
    L  =SUMIFS(I:I,C:C,C9475,B:B,B9475,E:E,"BCG")   <- as written in L9475  fmt #,##0
        values: L=1647780.69
[9476] A="UGA" | C="Uganda" | D="Mpigi" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.927, G=0.807, H=0.982, I=11772.75
    L  =SUMIFS(I:I,C:C,C9476,B:B,B9476,E:E,"BCG")   <- as written in L9476  fmt #,##0
        values: L=1679061.51
[9477] A="UGA" | C="Uganda" | D="Mpigi" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.866, G=0.658, H=0.966, I=11988.75
    L  =SUMIFS(I:I,C:C,C9477,B:B,B9477,E:E,"BCG")   <- as written in L9477  fmt #,##0
        values: L=1709867.88
[9478] A="UGA" | C="Uganda" | D="Mubende" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.899, G=0.774, H=0.965, I=26409.92
    L  =SUMIFS(I:I,C:C,C9478,B:B,B9478,E:E,"BCG")   <- as written in L9478  fmt #,##0
        values: L=1616524.19
[9479] A="UGA" | C="Uganda" | D="Mubende" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.874, G=0.701, H=0.962, I=26651.35
    L  =SUMIFS(I:I,C:C,C9479,B:B,B9479,E:E,"BCG")   <- as written in L9479  fmt #,##0
        values: L=1631296.62
[9480] A="UGA" | C="Uganda" | D="Mubende" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.932, G=0.831, H=0.983, I=26919.95
    L  =SUMIFS(I:I,C:C,C9480,B:B,B9480,E:E,"BCG")   <- as written in L9480  fmt #,##0
        values: L=1647780.69
[9481] A="UGA" | C="Uganda" | D="Mubende" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.928, G=0.805, H=0.983, I=27429.49
    L  =SUMIFS(I:I,C:C,C9481,B:B,B9481,E:E,"BCG")   <- as written in L9481  fmt #,##0
        values: L=1679061.51
[9482] A="UGA" | C="Uganda" | D="Mubende" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.868, G=0.636, H=0.969, I=27932.75
    L  =SUMIFS(I:I,C:C,C9482,B:B,B9482,E:E,"BCG")   <- as written in L9482  fmt #,##0
        values: L=1709867.88
[9483] A="UGA" | C="Uganda" | D="Mukono" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2021, F=0.893, G=0.824, H=0.946, I=26621.4
    L  =SUMIFS(I:I,C:C,C9483,B:B,B9483,E:E,"BCG")   <- as written in L9483  fmt #,##0
        values: L=1616524.19
[9484] A="UGA" | C="Uganda" | D="Mukono" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2022, F=0.861, G=0.734, H=0.949, I=26864.77
    L  =SUMIFS(I:I,C:C,C9484,B:B,B9484,E:E,"BCG")   <- as written in L9484  fmt #,##0
        values: L=1631296.62
[9485] A="UGA" | C="Uganda" | D="Mukono" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2023, F=0.928, G=0.828, H=0.98, I=27135.53
    L  =SUMIFS(I:I,C:C,C9485,B:B,B9485,E:E,"BCG")   <- as written in L9485  fmt #,##0
        values: L=1647780.69
[9486] A="UGA" | C="Uganda" | D="Mukono" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2024, F=0.929, G=0.816, H=0.985, I=27649.15
    L  =SUMIFS(I:I,C:C,C9486,B:B,B9486,E:E,"BCG")   <- as written in L9486  fmt #,##0
        values: L=1679061.51
[9487] A="UGA" | C="Uganda" | D="Mukono" | E="BCG" | J="Uganda" | K="Santa Cruz"
    B,F:I  entered values: B=2025, F=0.868, G=0.672, H=0.97, I=28156.44
    L  =SUMIFS(I:I,C:C,C9487,B:B,B9487,E:E,"BCG")   <- as written in L9487  fmt #,##0
        values: L=1709867.88
[9488] A="UGA" | C="Uganda" | D="Nabilatuk" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2021, F=0.886, G=0.788, H=0.95, I=3043.25
    L  =SUMIFS(I:I,C:C,C9488,B:B,B9488,E:E,"BCG")   <- as written in L9488  fmt #,##0
        values: L=1616524.19
[9489] A="UGA" | C="Uganda" | D="Nabilatuk" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2022, F=0.851, G=0.676, H=0.947, I=3071.07
    L  =SUMIFS(I:I,C:C,C9489,B:B,B9489,E:E,"BCG")   <- as written in L9489  fmt #,##0
        values: L=1631296.62
[9490] A="UGA" | C="Uganda" | D="Nabilatuk" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2023, F=0.911, G=0.76, H=0.977, I=3102.03
    L  =SUMIFS(I:I,C:C,C9490,B:B,B9490,E:E,"BCG")   <- as written in L9490  fmt #,##0
        values: L=1647780.69
[9491] A="UGA" | C="Uganda" | D="Nabilatuk" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2024, F=0.911, G=0.754, H=0.98, I=3160.74
    L  =SUMIFS(I:I,C:C,C9491,B:B,B9491,E:E,"BCG")   <- as written in L9491  fmt #,##0
        values: L=1679061.51
[9492] A="UGA" | C="Uganda" | D="Nabilatuk" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2025, F=0.835, G=0.584, H=0.962, I=3218.73
    L  =SUMIFS(I:I,C:C,C9492,B:B,B9492,E:E,"BCG")   <- as written in L9492  fmt #,##0
        values: L=1709867.88
[9493] A="UGA" | C="Uganda" | D="Nakapiripirit" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2021, F=0.888, G=0.779, H=0.954, I=4410.41
    L  =SUMIFS(I:I,C:C,C9493,B:B,B9493,E:E,"BCG")   <- as written in L9493  fmt #,##0
        values: L=1616524.19
[9494] A="UGA" | C="Uganda" | D="Nakapiripirit" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2022, F=0.855, G=0.68, H=0.95, I=4450.73
    L  =SUMIFS(I:I,C:C,C9494,B:B,B9494,E:E,"BCG")   <- as written in L9494  fmt #,##0
        values: L=1631296.62
[9495] A="UGA" | C="Uganda" | D="Nakapiripirit" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2023, F=0.912, G=0.765, H=0.977, I=4495.59
    L  =SUMIFS(I:I,C:C,C9495,B:B,B9495,E:E,"BCG")   <- as written in L9495  fmt #,##0
        values: L=1647780.69
[9496] A="UGA" | C="Uganda" | D="Nakapiripirit" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2024, F=0.912, G=0.743, H=0.98, I=4580.68
    L  =SUMIFS(I:I,C:C,C9496,B:B,B9496,E:E,"BCG")   <- as written in L9496  fmt #,##0
        values: L=1679061.51
[9497] A="UGA" | C="Uganda" | D="Nakapiripirit" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2025, F=0.838, G=0.601, H=0.96, I=4664.73
    L  =SUMIFS(I:I,C:C,C9497,B:B,B9497,E:E,"BCG")   <- as written in L9497  fmt #,##0
        values: L=1709867.88
[9498] A="UGA" | C="Uganda" | D="Nakaseke" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2021, F=0.879, G=0.748, H=0.954, I=8717.56
    L  =SUMIFS(I:I,C:C,C9498,B:B,B9498,E:E,"BCG")   <- as written in L9498  fmt #,##0
        values: L=1616524.19
[9499] A="UGA" | C="Uganda" | D="Nakaseke" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2022, F=0.853, G=0.667, H=0.957, I=8797.25
    L  =SUMIFS(I:I,C:C,C9499,B:B,B9499,E:E,"BCG")   <- as written in L9499  fmt #,##0
        values: L=1631296.62
[9500] A="UGA" | C="Uganda" | D="Nakaseke" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2023, F=0.92, G=0.786, H=0.983, I=8885.91
    L  =SUMIFS(I:I,C:C,C9500,B:B,B9500,E:E,"BCG")   <- as written in L9500  fmt #,##0
        values: L=1647780.69
[9501] A="UGA" | C="Uganda" | D="Nakaseke" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2024, F=0.919, G=0.773, H=0.983, I=9054.11
    L  =SUMIFS(I:I,C:C,C9501,B:B,B9501,E:E,"BCG")   <- as written in L9501  fmt #,##0
        values: L=1679061.51
[9502] A="UGA" | C="Uganda" | D="Nakaseke" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2025, F=0.853, G=0.614, H=0.965, I=9220.22
    L  =SUMIFS(I:I,C:C,C9502,B:B,B9502,E:E,"BCG")   <- as written in L9502  fmt #,##0
        values: L=1709867.88
[9503] A="UGA" | C="Uganda" | D="Nakasongola" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2021, F=0.905, G=0.765, H=0.974, I=8268.97
    L  =SUMIFS(I:I,C:C,C9503,B:B,B9503,E:E,"BCG")   <- as written in L9503  fmt #,##0
        values: L=1616524.19
[9504] A="UGA" | C="Uganda" | D="Nakasongola" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2022, F=0.881, G=0.715, H=0.969, I=8344.57
    L  =SUMIFS(I:I,C:C,C9504,B:B,B9504,E:E,"BCG")   <- as written in L9504  fmt #,##0
        values: L=1631296.62
[9505] A="UGA" | C="Uganda" | D="Nakasongola" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2023, F=0.933, G=0.809, H=0.986, I=8428.67
    L  =SUMIFS(I:I,C:C,C9505,B:B,B9505,E:E,"BCG")   <- as written in L9505  fmt #,##0
        values: L=1647780.69
[9506] A="UGA" | C="Uganda" | D="Nakasongola" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2024, F=0.93, G=0.807, H=0.986, I=8588.2
    L  =SUMIFS(I:I,C:C,C9506,B:B,B9506,E:E,"BCG")   <- as written in L9506  fmt #,##0
        values: L=1679061.51
[9507] A="UGA" | C="Uganda" | D="Nakasongola" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2025, F=0.871, G=0.649, H=0.968, I=8745.78
    L  =SUMIFS(I:I,C:C,C9507,B:B,B9507,E:E,"BCG")   <- as written in L9507  fmt #,##0
        values: L=1709867.88
[9508] A="UGA" | C="Uganda" | D="Namayingo" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2021, F=0.912, G=0.821, H=0.966, I=11182.6
    L  =SUMIFS(I:I,C:C,C9508,B:B,B9508,E:E,"BCG")   <- as written in L9508  fmt #,##0
        values: L=1616524.19
[9509] A="UGA" | C="Uganda" | D="Namayingo" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2022, F=0.883, G=0.738, H=0.966, I=11284.25
    L  =SUMIFS(I:I,C:C,C9509,B:B,B9509,E:E,"BCG")   <- as written in L9509  fmt #,##0
        values: L=1631296.62
[9510] A="UGA" | C="Uganda" | D="Namayingo" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2023, F=0.936, G=0.825, H=0.985, I=11397.83
    L  =SUMIFS(I:I,C:C,C9510,B:B,B9510,E:E,"BCG")   <- as written in L9510  fmt #,##0
        values: L=1647780.69
[9511] A="UGA" | C="Uganda" | D="Namayingo" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2024, F=0.935, G=0.803, H=0.987, I=11613.53
    L  =SUMIFS(I:I,C:C,C9511,B:B,B9511,E:E,"BCG")   <- as written in L9511  fmt #,##0
        values: L=1679061.51
[9512] A="UGA" | C="Uganda" | D="Namayingo" | E="BCG" | J="Uganda" | K="São Domingos"
    B,F:I  entered values: B=2025, F=0.881, G=0.678, H=0.974, I=11826.6
    L  =SUMIFS(I:I,C:C,C9512,B:B,B9512,E:E,"BCG")   <- as written in L9512  fmt #,##0
        values: L=1709867.88
[9513] A="UGA" | C="Uganda" | D="Namisindwa" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2021, F=0.96, G=0.908, H=0.987, I=9006.46
    L  =SUMIFS(I:I,C:C,C9513,B:B,B9513,E:E,"BCG")   <- as written in L9513  fmt #,##0
        values: L=1616524.19
[9514] A="UGA" | C="Uganda" | D="Namisindwa" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2022, F=0.941, G=0.865, H=0.983, I=9086.38
    L  =SUMIFS(I:I,C:C,C9514,B:B,B9514,E:E,"BCG")   <- as written in L9514  fmt #,##0
        values: L=1631296.62
[9515] A="UGA" | C="Uganda" | D="Namisindwa" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2023, F=0.966, G=0.908, H=0.993, I=9177.34
    L  =SUMIFS(I:I,C:C,C9515,B:B,B9515,E:E,"BCG")   <- as written in L9515  fmt #,##0
        values: L=1647780.69
[9516] A="UGA" | C="Uganda" | D="Namisindwa" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2024, F=0.962, G=0.888, H=0.993, I=9350.85
    L  =SUMIFS(I:I,C:C,C9516,B:B,B9516,E:E,"BCG")   <- as written in L9516  fmt #,##0
        values: L=1679061.51
[9517] A="UGA" | C="Uganda" | D="Namisindwa" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2025, F=0.92, G=0.769, H=0.984, I=9522.42
    L  =SUMIFS(I:I,C:C,C9517,B:B,B9517,E:E,"BCG")   <- as written in L9517  fmt #,##0
        values: L=1709867.88
[9518] A="UGA" | C="Uganda" | D="Namutumba" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2021, F=0.91, G=0.821, H=0.966, I=13555.85
    L  =SUMIFS(I:I,C:C,C9518,B:B,B9518,E:E,"BCG")   <- as written in L9518  fmt #,##0
        values: L=1616524.19
[9519] A="UGA" | C="Uganda" | D="Namutumba" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2022, F=0.879, G=0.725, H=0.961, I=13679.78
    L  =SUMIFS(I:I,C:C,C9519,B:B,B9519,E:E,"BCG")   <- as written in L9519  fmt #,##0
        values: L=1631296.62
[9520] A="UGA" | C="Uganda" | D="Namutumba" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2023, F=0.936, G=0.838, H=0.984, I=13817.65
    L  =SUMIFS(I:I,C:C,C9520,B:B,B9520,E:E,"BCG")   <- as written in L9520  fmt #,##0
        values: L=1647780.69
[9521] A="UGA" | C="Uganda" | D="Namutumba" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2024, F=0.934, G=0.827, H=0.985, I=14079.19
    L  =SUMIFS(I:I,C:C,C9521,B:B,B9521,E:E,"BCG")   <- as written in L9521  fmt #,##0
        values: L=1679061.51
[9522] A="UGA" | C="Uganda" | D="Namutumba" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2025, F=0.877, G=0.682, H=0.972, I=14337.5
    L  =SUMIFS(I:I,C:C,C9522,B:B,B9522,E:E,"BCG")   <- as written in L9522  fmt #,##0
        values: L=1709867.88
[9523] A="UGA" | C="Uganda" | D="Napak" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2021, F=0.886, G=0.793, H=0.953, I=5646.88
    L  =SUMIFS(I:I,C:C,C9523,B:B,B9523,E:E,"BCG")   <- as written in L9523  fmt #,##0
        values: L=1616524.19
[9524] A="UGA" | C="Uganda" | D="Napak" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2022, F=0.851, G=0.698, H=0.942, I=5698.5
    L  =SUMIFS(I:I,C:C,C9524,B:B,B9524,E:E,"BCG")   <- as written in L9524  fmt #,##0
        values: L=1631296.62
[9525] A="UGA" | C="Uganda" | D="Napak" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2023, F=0.911, G=0.77, H=0.976, I=5755.94
    L  =SUMIFS(I:I,C:C,C9525,B:B,B9525,E:E,"BCG")   <- as written in L9525  fmt #,##0
        values: L=1647780.69
[9526] A="UGA" | C="Uganda" | D="Napak" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2024, F=0.912, G=0.772, H=0.978, I=5864.89
    L  =SUMIFS(I:I,C:C,C9526,B:B,B9526,E:E,"BCG")   <- as written in L9526  fmt #,##0
        values: L=1679061.51
[9527] A="UGA" | C="Uganda" | D="Napak" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2025, F=0.837, G=0.619, H=0.96, I=5972.49
    L  =SUMIFS(I:I,C:C,C9527,B:B,B9527,E:E,"BCG")   <- as written in L9527  fmt #,##0
        values: L=1709867.88
[9528] A="UGA" | C="Uganda" | D="Nebbi" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2021, F=0.857, G=0.769, H=0.919, I=10471.28
    L  =SUMIFS(I:I,C:C,C9528,B:B,B9528,E:E,"BCG")   <- as written in L9528  fmt #,##0
        values: L=1616524.19
[9529] A="UGA" | C="Uganda" | D="Nebbi" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2022, F=0.815, G=0.712, H=0.895, I=10568.04
    L  =SUMIFS(I:I,C:C,C9529,B:B,B9529,E:E,"BCG")   <- as written in L9529  fmt #,##0
        values: L=1631296.62
[9530] A="UGA" | C="Uganda" | D="Nebbi" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2023, F=0.897, G=0.795, H=0.962, I=10676.37
    L  =SUMIFS(I:I,C:C,C9530,B:B,B9530,E:E,"BCG")   <- as written in L9530  fmt #,##0
        values: L=1647780.69
[9531] A="UGA" | C="Uganda" | D="Nebbi" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2024, F=0.897, G=0.749, H=0.971, I=10880.35
    L  =SUMIFS(I:I,C:C,C9531,B:B,B9531,E:E,"BCG")   <- as written in L9531  fmt #,##0
        values: L=1679061.51
[9532] A="UGA" | C="Uganda" | D="Nebbi" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2025, F=0.815, G=0.558, H=0.95, I=11079.97
    L  =SUMIFS(I:I,C:C,C9532,B:B,B9532,E:E,"BCG")   <- as written in L9532  fmt #,##0
        values: L=1709867.88
[9533] A="UGA" | C="Uganda" | D="Ngora" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2021, F=0.953, G=0.9, H=0.984, I=6344.82
    L  =SUMIFS(I:I,C:C,C9533,B:B,B9533,E:E,"BCG")   <- as written in L9533  fmt #,##0
        values: L=1616524.19
[9534] A="UGA" | C="Uganda" | D="Ngora" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2022, F=0.932, G=0.838, H=0.981, I=6402.82
    L  =SUMIFS(I:I,C:C,C9534,B:B,B9534,E:E,"BCG")   <- as written in L9534  fmt #,##0
        values: L=1631296.62
[9535] A="UGA" | C="Uganda" | D="Ngora" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2023, F=0.961, G=0.887, H=0.992, I=6467.35
    L  =SUMIFS(I:I,C:C,C9535,B:B,B9535,E:E,"BCG")   <- as written in L9535  fmt #,##0
        values: L=1647780.69
[9536] A="UGA" | C="Uganda" | D="Ngora" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2024, F=0.958, G=0.867, H=0.992, I=6589.76
    L  =SUMIFS(I:I,C:C,C9536,B:B,B9536,E:E,"BCG")   <- as written in L9536  fmt #,##0
        values: L=1679061.51
[9537] A="UGA" | C="Uganda" | D="Ngora" | E="BCG" | J="Uganda" | K="São Filipe"
    B,F:I  entered values: B=2025, F=0.913, G=0.738, H=0.983, I=6710.67
    L  =SUMIFS(I:I,C:C,C9537,B:B,B9537,E:E,"BCG")   <- as written in L9537  fmt #,##0
        values: L=1709867.88
[9538] A="UGA" | C="Uganda" | D="Ntoroko" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2021, F=0.924, G=0.873, H=0.96, I=3330.23
    L  =SUMIFS(I:I,C:C,C9538,B:B,B9538,E:E,"BCG")   <- as written in L9538  fmt #,##0
        values: L=1616524.19
[9539] A="UGA" | C="Uganda" | D="Ntoroko" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2022, F=0.888, G=0.826, H=0.938, I=3360.2
    L  =SUMIFS(I:I,C:C,C9539,B:B,B9539,E:E,"BCG")   <- as written in L9539  fmt #,##0
        values: L=1631296.62
[9540] A="UGA" | C="Uganda" | D="Ntoroko" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2023, F=0.937, G=0.868, H=0.978, I=3394.09
    L  =SUMIFS(I:I,C:C,C9540,B:B,B9540,E:E,"BCG")   <- as written in L9540  fmt #,##0
        values: L=1647780.69
[9541] A="UGA" | C="Uganda" | D="Ntoroko" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2024, F=0.933, G=0.84, H=0.98, I=3458.44
    L  =SUMIFS(I:I,C:C,C9541,B:B,B9541,E:E,"BCG")   <- as written in L9541  fmt #,##0
        values: L=1679061.51
[9542] A="UGA" | C="Uganda" | D="Ntoroko" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2025, F=0.876, G=0.717, H=0.966, I=3521.9
    L  =SUMIFS(I:I,C:C,C9542,B:B,B9542,E:E,"BCG")   <- as written in L9542  fmt #,##0
        values: L=1709867.88
[9543] A="UGA" | C="Uganda" | D="Ntungamo" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2021, F=0.911, G=0.827, H=0.961, I=19468.21
    L  =SUMIFS(I:I,C:C,C9543,B:B,B9543,E:E,"BCG")   <- as written in L9543  fmt #,##0
        values: L=1616524.19
[9544] A="UGA" | C="Uganda" | D="Ntungamo" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2022, F=0.895, G=0.775, H=0.962, I=19642.08
    L  =SUMIFS(I:I,C:C,C9544,B:B,B9544,E:E,"BCG")   <- as written in L9544  fmt #,##0
        values: L=1631296.62
[9545] A="UGA" | C="Uganda" | D="Ntungamo" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2023, F=0.942, G=0.87, H=0.984, I=19838.31
    L  =SUMIFS(I:I,C:C,C9545,B:B,B9545,E:E,"BCG")   <- as written in L9545  fmt #,##0
        values: L=1647780.69
[9546] A="UGA" | C="Uganda" | D="Ntungamo" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2024, F=0.938, G=0.855, H=0.982, I=20212.11
    L  =SUMIFS(I:I,C:C,C9546,B:B,B9546,E:E,"BCG")   <- as written in L9546  fmt #,##0
        values: L=1679061.51
[9547] A="UGA" | C="Uganda" | D="Ntungamo" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2025, F=0.88, G=0.688, H=0.968, I=20582.95
    L  =SUMIFS(I:I,C:C,C9547,B:B,B9547,E:E,"BCG")   <- as written in L9547  fmt #,##0
        values: L=1709867.88
[9548] A="UGA" | C="Uganda" | D="Nwoya" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2021, F=0.939, G=0.869, H=0.978, I=11998.87
    L  =SUMIFS(I:I,C:C,C9548,B:B,B9548,E:E,"BCG")   <- as written in L9548  fmt #,##0
        values: L=1616524.19
[9549] A="UGA" | C="Uganda" | D="Nwoya" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2022, F=0.918, G=0.817, H=0.972, I=12108.56
    L  =SUMIFS(I:I,C:C,C9549,B:B,B9549,E:E,"BCG")   <- as written in L9549  fmt #,##0
        values: L=1631296.62
[9550] A="UGA" | C="Uganda" | D="Nwoya" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2023, F=0.95, G=0.865, H=0.987, I=12230.59
    L  =SUMIFS(I:I,C:C,C9550,B:B,B9550,E:E,"BCG")   <- as written in L9550  fmt #,##0
        values: L=1647780.69
[9551] A="UGA" | C="Uganda" | D="Nwoya" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2024, F=0.945, G=0.858, H=0.99, I=12462.09
    L  =SUMIFS(I:I,C:C,C9551,B:B,B9551,E:E,"BCG")   <- as written in L9551  fmt #,##0
        values: L=1679061.51
[9552] A="UGA" | C="Uganda" | D="Nwoya" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2025, F=0.892, G=0.722, H=0.976, I=12690.74
    L  =SUMIFS(I:I,C:C,C9552,B:B,B9552,E:E,"BCG")   <- as written in L9552  fmt #,##0
        values: L=1709867.88
[9553] A="UGA" | C="Uganda" | D="Omoro" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2021, F=0.954, G=0.89, H=0.986, I=7832.98
    L  =SUMIFS(I:I,C:C,C9553,B:B,B9553,E:E,"BCG")   <- as written in L9553  fmt #,##0
        values: L=1616524.19
[9554] A="UGA" | C="Uganda" | D="Omoro" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2022, F=0.931, G=0.829, H=0.982, I=7904.59
    L  =SUMIFS(I:I,C:C,C9554,B:B,B9554,E:E,"BCG")   <- as written in L9554  fmt #,##0
        values: L=1631296.62
[9555] A="UGA" | C="Uganda" | D="Omoro" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2023, F=0.959, G=0.881, H=0.992, I=7984.26
    L  =SUMIFS(I:I,C:C,C9555,B:B,B9555,E:E,"BCG")   <- as written in L9555  fmt #,##0
        values: L=1647780.69
[9556] A="UGA" | C="Uganda" | D="Omoro" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2024, F=0.955, G=0.865, H=0.991, I=8135.38
    L  =SUMIFS(I:I,C:C,C9556,B:B,B9556,E:E,"BCG")   <- as written in L9556  fmt #,##0
        values: L=1679061.51
[9557] A="UGA" | C="Uganda" | D="Omoro" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2025, F=0.907, G=0.726, H=0.984, I=8284.65
    L  =SUMIFS(I:I,C:C,C9557,B:B,B9557,E:E,"BCG")   <- as written in L9557  fmt #,##0
        values: L=1709867.88
[9558] A="UGA" | C="Uganda" | D="Otuke" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2021, F=0.913, G=0.82, H=0.966, I=5577.48
    L  =SUMIFS(I:I,C:C,C9558,B:B,B9558,E:E,"BCG")   <- as written in L9558  fmt #,##0
        values: L=1616524.19
[9559] A="UGA" | C="Uganda" | D="Otuke" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2022, F=0.881, G=0.718, H=0.964, I=5628.47
    L  =SUMIFS(I:I,C:C,C9559,B:B,B9559,E:E,"BCG")   <- as written in L9559  fmt #,##0
        values: L=1631296.62
[9560] A="UGA" | C="Uganda" | D="Otuke" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2023, F=0.932, G=0.822, H=0.985, I=5685.19
    L  =SUMIFS(I:I,C:C,C9560,B:B,B9560,E:E,"BCG")   <- as written in L9560  fmt #,##0
        values: L=1647780.69
[9561] A="UGA" | C="Uganda" | D="Otuke" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2024, F=0.929, G=0.794, H=0.984, I=5792.8
    L  =SUMIFS(I:I,C:C,C9561,B:B,B9561,E:E,"BCG")   <- as written in L9561  fmt #,##0
        values: L=1679061.51
[9562] A="UGA" | C="Uganda" | D="Otuke" | E="BCG" | J="Uganda" | K="São Lourenço dos Órgãos"
    B,F:I  entered values: B=2025, F=0.865, G=0.626, H=0.972, I=5899.08
    L  =SUMIFS(I:I,C:C,C9562,B:B,B9562,E:E,"BCG")   <- as written in L9562  fmt #,##0
        values: L=1709867.88
[9563] A="UGA" | C="Uganda" | D="Oyam" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2021, F=0.949, G=0.879, H=0.983, I=17343.59
    L  =SUMIFS(I:I,C:C,C9563,B:B,B9563,E:E,"BCG")   <- as written in L9563  fmt #,##0
        values: L=1616524.19
[9564] A="UGA" | C="Uganda" | D="Oyam" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2022, F=0.926, G=0.81, H=0.979, I=17502.14
    L  =SUMIFS(I:I,C:C,C9564,B:B,B9564,E:E,"BCG")   <- as written in L9564  fmt #,##0
        values: L=1631296.62
[9565] A="UGA" | C="Uganda" | D="Oyam" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2023, F=0.956, G=0.87, H=0.991, I=17678.53
    L  =SUMIFS(I:I,C:C,C9565,B:B,B9565,E:E,"BCG")   <- as written in L9565  fmt #,##0
        values: L=1647780.69
[9566] A="UGA" | C="Uganda" | D="Oyam" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2024, F=0.952, G=0.853, H=0.99, I=18013.15
    L  =SUMIFS(I:I,C:C,C9566,B:B,B9566,E:E,"BCG")   <- as written in L9566  fmt #,##0
        values: L=1679061.51
[9567] A="UGA" | C="Uganda" | D="Oyam" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2025, F=0.901, G=0.69, H=0.981, I=18343.64
    L  =SUMIFS(I:I,C:C,C9567,B:B,B9567,E:E,"BCG")   <- as written in L9567  fmt #,##0
        values: L=1709867.88
[9568] A="UGA" | C="Uganda" | D="Pader" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2021, F=0.928, G=0.827, H=0.977, I=7089.69
    L  =SUMIFS(I:I,C:C,C9568,B:B,B9568,E:E,"BCG")   <- as written in L9568  fmt #,##0
        values: L=1616524.19
[9569] A="UGA" | C="Uganda" | D="Pader" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2022, F=0.9, G=0.769, H=0.971, I=7154.51
    L  =SUMIFS(I:I,C:C,C9569,B:B,B9569,E:E,"BCG")   <- as written in L9569  fmt #,##0
        values: L=1631296.62
[9570] A="UGA" | C="Uganda" | D="Pader" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2023, F=0.943, G=0.838, H=0.988, I=7226.61
    L  =SUMIFS(I:I,C:C,C9570,B:B,B9570,E:E,"BCG")   <- as written in L9570  fmt #,##0
        values: L=1647780.69
[9571] A="UGA" | C="Uganda" | D="Pader" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2024, F=0.939, G=0.825, H=0.985, I=7363.4
    L  =SUMIFS(I:I,C:C,C9571,B:B,B9571,E:E,"BCG")   <- as written in L9571  fmt #,##0
        values: L=1679061.51
[9572] A="UGA" | C="Uganda" | D="Pader" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2025, F=0.883, G=0.679, H=0.973, I=7498.5
    L  =SUMIFS(I:I,C:C,C9572,B:B,B9572,E:E,"BCG")   <- as written in L9572  fmt #,##0
        values: L=1709867.88
[9573] A="UGA" | C="Uganda" | D="Pakwach" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2021, F=0.905, G=0.802, H=0.96, I=7548.01
    L  =SUMIFS(I:I,C:C,C9573,B:B,B9573,E:E,"BCG")   <- as written in L9573  fmt #,##0
        values: L=1616524.19
[9574] A="UGA" | C="Uganda" | D="Pakwach" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2022, F=0.879, G=0.744, H=0.952, I=7617.84
    L  =SUMIFS(I:I,C:C,C9574,B:B,B9574,E:E,"BCG")   <- as written in L9574  fmt #,##0
        values: L=1631296.62
[9575] A="UGA" | C="Uganda" | D="Pakwach" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2023, F=0.929, G=0.832, H=0.98, I=7695.93
    L  =SUMIFS(I:I,C:C,C9575,B:B,B9575,E:E,"BCG")   <- as written in L9575  fmt #,##0
        values: L=1647780.69
[9576] A="UGA" | C="Uganda" | D="Pakwach" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2024, F=0.925, G=0.798, H=0.985, I=7843.02
    L  =SUMIFS(I:I,C:C,C9576,B:B,B9576,E:E,"BCG")   <- as written in L9576  fmt #,##0
        values: L=1679061.51
[9577] A="UGA" | C="Uganda" | D="Pakwach" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2025, F=0.859, G=0.641, H=0.968, I=7986.92
    L  =SUMIFS(I:I,C:C,C9577,B:B,B9577,E:E,"BCG")   <- as written in L9577  fmt #,##0
        values: L=1709867.88
[9578] A="UGA" | C="Uganda" | D="Pallisa" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2021, F=0.929, G=0.853, H=0.975, I=12688.48
    L  =SUMIFS(I:I,C:C,C9578,B:B,B9578,E:E,"BCG")   <- as written in L9578  fmt #,##0
        values: L=1616524.19
[9579] A="UGA" | C="Uganda" | D="Pallisa" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2022, F=0.903, G=0.774, H=0.971, I=12804.48
    L  =SUMIFS(I:I,C:C,C9579,B:B,B9579,E:E,"BCG")   <- as written in L9579  fmt #,##0
        values: L=1631296.62
[9580] A="UGA" | C="Uganda" | D="Pallisa" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2023, F=0.947, G=0.842, H=0.988, I=12933.53
    L  =SUMIFS(I:I,C:C,C9580,B:B,B9580,E:E,"BCG")   <- as written in L9580  fmt #,##0
        values: L=1647780.69
[9581] A="UGA" | C="Uganda" | D="Pallisa" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2024, F=0.944, G=0.833, H=0.988, I=13178.33
    L  =SUMIFS(I:I,C:C,C9581,B:B,B9581,E:E,"BCG")   <- as written in L9581  fmt #,##0
        values: L=1679061.51
[9582] A="UGA" | C="Uganda" | D="Pallisa" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2025, F=0.89, G=0.691, H=0.977, I=13420.12
    L  =SUMIFS(I:I,C:C,C9582,B:B,B9582,E:E,"BCG")   <- as written in L9582  fmt #,##0
        values: L=1709867.88
[9583] A="UGA" | C="Uganda" | D="Rakai" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2021, F=0.878, G=0.768, H=0.945, I=14645.8
    L  =SUMIFS(I:I,C:C,C9583,B:B,B9583,E:E,"BCG")   <- as written in L9583  fmt #,##0
        values: L=1616524.19
[9584] A="UGA" | C="Uganda" | D="Rakai" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2022, F=0.843, G=0.682, H=0.948, I=14779.64
    L  =SUMIFS(I:I,C:C,C9584,B:B,B9584,E:E,"BCG")   <- as written in L9584  fmt #,##0
        values: L=1631296.62
[9585] A="UGA" | C="Uganda" | D="Rakai" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2023, F=0.914, G=0.787, H=0.974, I=14928.58
    L  =SUMIFS(I:I,C:C,C9585,B:B,B9585,E:E,"BCG")   <- as written in L9585  fmt #,##0
        values: L=1647780.69
[9586] A="UGA" | C="Uganda" | D="Rakai" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2024, F=0.915, G=0.778, H=0.979, I=15211.13
    L  =SUMIFS(I:I,C:C,C9586,B:B,B9586,E:E,"BCG")   <- as written in L9586  fmt #,##0
        values: L=1679061.51
[9587] A="UGA" | C="Uganda" | D="Rakai" | E="BCG" | J="Uganda" | K="São Miguel"
    B,F:I  entered values: B=2025, F=0.852, G=0.646, H=0.96, I=15490.21
    L  =SUMIFS(I:I,C:C,C9587,B:B,B9587,E:E,"BCG")   <- as written in L9587  fmt #,##0
        values: L=1709867.88
[9588] A="UGA" | C="Uganda" | D="Rubanda" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2021, F=0.934, G=0.87, H=0.974, I=7927.86
    L  =SUMIFS(I:I,C:C,C9588,B:B,B9588,E:E,"BCG")   <- as written in L9588  fmt #,##0
        values: L=1616524.19
[9589] A="UGA" | C="Uganda" | D="Rubanda" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2022, F=0.936, G=0.866, H=0.978, I=7998.92
    L  =SUMIFS(I:I,C:C,C9589,B:B,B9589,E:E,"BCG")   <- as written in L9589  fmt #,##0
        values: L=1631296.62
[9590] A="UGA" | C="Uganda" | D="Rubanda" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2023, F=0.962, G=0.905, H=0.99, I=8078.95
    L  =SUMIFS(I:I,C:C,C9590,B:B,B9590,E:E,"BCG")   <- as written in L9590  fmt #,##0
        values: L=1647780.69
[9591] A="UGA" | C="Uganda" | D="Rubanda" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2024, F=0.957, G=0.898, H=0.988, I=8231.28
    L  =SUMIFS(I:I,C:C,C9591,B:B,B9591,E:E,"BCG")   <- as written in L9591  fmt #,##0
        values: L=1679061.51
[9592] A="UGA" | C="Uganda" | D="Rubanda" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2025, F=0.912, G=0.774, H=0.978, I=8382.3
    L  =SUMIFS(I:I,C:C,C9592,B:B,B9592,E:E,"BCG")   <- as written in L9592  fmt #,##0
        values: L=1709867.88
[9593] A="UGA" | C="Uganda" | D="Rubirizi" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2021, F=0.889, G=0.765, H=0.955, I=5142.96
    L  =SUMIFS(I:I,C:C,C9593,B:B,B9593,E:E,"BCG")   <- as written in L9593  fmt #,##0
        values: L=1616524.19
[9594] A="UGA" | C="Uganda" | D="Rubirizi" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2022, F=0.848, G=0.686, H=0.953, I=5189.98
    L  =SUMIFS(I:I,C:C,C9594,B:B,B9594,E:E,"BCG")   <- as written in L9594  fmt #,##0
        values: L=1631296.62
[9595] A="UGA" | C="Uganda" | D="Rubirizi" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2023, F=0.918, G=0.796, H=0.979, I=5242.28
    L  =SUMIFS(I:I,C:C,C9595,B:B,B9595,E:E,"BCG")   <- as written in L9595  fmt #,##0
        values: L=1647780.69
[9596] A="UGA" | C="Uganda" | D="Rubirizi" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2024, F=0.916, G=0.771, H=0.982, I=5341.51
    L  =SUMIFS(I:I,C:C,C9596,B:B,B9596,E:E,"BCG")   <- as written in L9596  fmt #,##0
        values: L=1679061.51
[9597] A="UGA" | C="Uganda" | D="Rubirizi" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2025, F=0.843, G=0.57, H=0.97, I=5439.51
    L  =SUMIFS(I:I,C:C,C9597,B:B,B9597,E:E,"BCG")   <- as written in L9597  fmt #,##0
        values: L=1709867.88
[9598] A="UGA" | C="Uganda" | D="Rukiga" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2021, F=0.922, G=0.839, H=0.969, I=3500.79
    L  =SUMIFS(I:I,C:C,C9598,B:B,B9598,E:E,"BCG")   <- as written in L9598  fmt #,##0
        values: L=1616524.19
[9599] A="UGA" | C="Uganda" | D="Rukiga" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2022, F=0.918, G=0.828, H=0.969, I=3530.12
    L  =SUMIFS(I:I,C:C,C9599,B:B,B9599,E:E,"BCG")   <- as written in L9599  fmt #,##0
        values: L=1631296.62
[9600] A="UGA" | C="Uganda" | D="Rukiga" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2023, F=0.953, G=0.893, H=0.986, I=3564.59
    L  =SUMIFS(I:I,C:C,C9600,B:B,B9600,E:E,"BCG")   <- as written in L9600  fmt #,##0
        values: L=1647780.69
[9601] A="UGA" | C="Uganda" | D="Rukiga" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2024, F=0.948, G=0.884, H=0.985, I=3630.94
    L  =SUMIFS(I:I,C:C,C9601,B:B,B9601,E:E,"BCG")   <- as written in L9601  fmt #,##0
        values: L=1679061.51
[9602] A="UGA" | C="Uganda" | D="Rukiga" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2025, F=0.896, G=0.755, H=0.971, I=3697.55
    L  =SUMIFS(I:I,C:C,C9602,B:B,B9602,E:E,"BCG")   <- as written in L9602  fmt #,##0
        values: L=1709867.88
[9603] A="UGA" | C="Uganda" | D="Rukungiri" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2021, F=0.925, G=0.86, H=0.964, I=10900.68
    L  =SUMIFS(I:I,C:C,C9603,B:B,B9603,E:E,"BCG")   <- as written in L9603  fmt #,##0
        values: L=1616524.19
[9604] A="UGA" | C="Uganda" | D="Rukungiri" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2022, F=0.914, G=0.835, H=0.967, I=11000.33
    L  =SUMIFS(I:I,C:C,C9604,B:B,B9604,E:E,"BCG")   <- as written in L9604  fmt #,##0
        values: L=1631296.62
[9605] A="UGA" | C="Uganda" | D="Rukungiri" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2023, F=0.951, G=0.887, H=0.985, I=11111.19
    L  =SUMIFS(I:I,C:C,C9605,B:B,B9605,E:E,"BCG")   <- as written in L9605  fmt #,##0
        values: L=1647780.69
[9606] A="UGA" | C="Uganda" | D="Rukungiri" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2024, F=0.945, G=0.861, H=0.987, I=11321.51
    L  =SUMIFS(I:I,C:C,C9606,B:B,B9606,E:E,"BCG")   <- as written in L9606  fmt #,##0
        values: L=1679061.51
[9607] A="UGA" | C="Uganda" | D="Rukungiri" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2025, F=0.89, G=0.721, H=0.973, I=11529.23
    L  =SUMIFS(I:I,C:C,C9607,B:B,B9607,E:E,"BCG")   <- as written in L9607  fmt #,##0
        values: L=1709867.88
[9608] A="UGA" | C="Uganda" | D="Serere" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2021, F=0.949, G=0.885, H=0.982, I=14264.2
    L  =SUMIFS(I:I,C:C,C9608,B:B,B9608,E:E,"BCG")   <- as written in L9608  fmt #,##0
        values: L=1616524.19
[9609] A="UGA" | C="Uganda" | D="Serere" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2022, F=0.928, G=0.816, H=0.978, I=14394.6
    L  =SUMIFS(I:I,C:C,C9609,B:B,B9609,E:E,"BCG")   <- as written in L9609  fmt #,##0
        values: L=1631296.62
[9610] A="UGA" | C="Uganda" | D="Serere" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2023, F=0.959, G=0.871, H=0.992, I=14539.67
    L  =SUMIFS(I:I,C:C,C9610,B:B,B9610,E:E,"BCG")   <- as written in L9610  fmt #,##0
        values: L=1647780.69
[9611] A="UGA" | C="Uganda" | D="Serere" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2024, F=0.956, G=0.866, H=0.991, I=14814.88
    L  =SUMIFS(I:I,C:C,C9611,B:B,B9611,E:E,"BCG")   <- as written in L9611  fmt #,##0
        values: L=1679061.51
[9612] A="UGA" | C="Uganda" | D="Serere" | E="BCG" | J="Uganda" | K="São Salvador do Mundo"
    B,F:I  entered values: B=2025, F=0.908, G=0.741, H=0.98, I=15086.69
    L  =SUMIFS(I:I,C:C,C9612,B:B,B9612,E:E,"BCG")   <- as written in L9612  fmt #,##0
        values: L=1709867.88
[9613] A="UGA" | C="Uganda" | D="Sheema" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2021, F=0.918, G=0.842, H=0.969, I=6763.83
    L  =SUMIFS(I:I,C:C,C9613,B:B,B9613,E:E,"BCG")   <- as written in L9613  fmt #,##0
        values: L=1616524.19
[9614] A="UGA" | C="Uganda" | D="Sheema" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2022, F=0.892, G=0.776, H=0.967, I=6825.66
    L  =SUMIFS(I:I,C:C,C9614,B:B,B9614,E:E,"BCG")   <- as written in L9614  fmt #,##0
        values: L=1631296.62
[9615] A="UGA" | C="Uganda" | D="Sheema" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2023, F=0.941, G=0.852, H=0.985, I=6894.46
    L  =SUMIFS(I:I,C:C,C9615,B:B,B9615,E:E,"BCG")   <- as written in L9615  fmt #,##0
        values: L=1647780.69
[9616] A="UGA" | C="Uganda" | D="Sheema" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2024, F=0.938, G=0.83, H=0.986, I=7024.95
    L  =SUMIFS(I:I,C:C,C9616,B:B,B9616,E:E,"BCG")   <- as written in L9616  fmt #,##0
        values: L=1679061.51
[9617] A="UGA" | C="Uganda" | D="Sheema" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2025, F=0.878, G=0.633, H=0.973, I=7153.84
    L  =SUMIFS(I:I,C:C,C9617,B:B,B9617,E:E,"BCG")   <- as written in L9617  fmt #,##0
        values: L=1709867.88
[9618] A="UGA" | C="Uganda" | D="Sironko" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2021, F=0.954, G=0.903, H=0.983, I=10238.74
    L  =SUMIFS(I:I,C:C,C9618,B:B,B9618,E:E,"BCG")   <- as written in L9618  fmt #,##0
        values: L=1616524.19
[9619] A="UGA" | C="Uganda" | D="Sironko" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2022, F=0.933, G=0.852, H=0.981, I=10332.33
    L  =SUMIFS(I:I,C:C,C9619,B:B,B9619,E:E,"BCG")   <- as written in L9619  fmt #,##0
        values: L=1631296.62
[9620] A="UGA" | C="Uganda" | D="Sironko" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2023, F=0.962, G=0.899, H=0.992, I=10436.47
    L  =SUMIFS(I:I,C:C,C9620,B:B,B9620,E:E,"BCG")   <- as written in L9620  fmt #,##0
        values: L=1647780.69
[9621] A="UGA" | C="Uganda" | D="Sironko" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2024, F=0.957, G=0.866, H=0.991, I=10634.01
    L  =SUMIFS(I:I,C:C,C9621,B:B,B9621,E:E,"BCG")   <- as written in L9621  fmt #,##0
        values: L=1679061.51
[9622] A="UGA" | C="Uganda" | D="Sironko" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2025, F=0.911, G=0.753, H=0.982, I=10829.12
    L  =SUMIFS(I:I,C:C,C9622,B:B,B9622,E:E,"BCG")   <- as written in L9622  fmt #,##0
        values: L=1709867.88
[9623] A="UGA" | C="Uganda" | D="Soroti" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2021, F=0.959, G=0.904, H=0.987, I=13623.44
    L  =SUMIFS(I:I,C:C,C9623,B:B,B9623,E:E,"BCG")   <- as written in L9623  fmt #,##0
        values: L=1616524.19
[9624] A="UGA" | C="Uganda" | D="Soroti" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2022, F=0.939, G=0.849, H=0.983, I=13747.98
    L  =SUMIFS(I:I,C:C,C9624,B:B,B9624,E:E,"BCG")   <- as written in L9624  fmt #,##0
        values: L=1631296.62
[9625] A="UGA" | C="Uganda" | D="Soroti" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2023, F=0.965, G=0.893, H=0.993, I=13886.54
    L  =SUMIFS(I:I,C:C,C9625,B:B,B9625,E:E,"BCG")   <- as written in L9625  fmt #,##0
        values: L=1647780.69
[9626] A="UGA" | C="Uganda" | D="Soroti" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2024, F=0.962, G=0.883, H=0.992, I=14149.38
    L  =SUMIFS(I:I,C:C,C9626,B:B,B9626,E:E,"BCG")   <- as written in L9626  fmt #,##0
        values: L=1679061.51
[9627] A="UGA" | C="Uganda" | D="Soroti" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2025, F=0.92, G=0.769, H=0.986, I=14408.98
    L  =SUMIFS(I:I,C:C,C9627,B:B,B9627,E:E,"BCG")   <- as written in L9627  fmt #,##0
        values: L=1709867.88
[9628] A="UGA" | C="Uganda" | D="Ssembabule" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2021, F=0.878, G=0.785, H=0.941, I=11640.69
    L  =SUMIFS(I:I,C:C,C9628,B:B,B9628,E:E,"BCG")   <- as written in L9628  fmt #,##0
        values: L=1616524.19
[9629] A="UGA" | C="Uganda" | D="Ssembabule" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2022, F=0.845, G=0.69, H=0.942, I=11747.11
    L  =SUMIFS(I:I,C:C,C9629,B:B,B9629,E:E,"BCG")   <- as written in L9629  fmt #,##0
        values: L=1631296.62
[9630] A="UGA" | C="Uganda" | D="Ssembabule" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2023, F=0.915, G=0.792, H=0.976, I=11865.5
    L  =SUMIFS(I:I,C:C,C9630,B:B,B9630,E:E,"BCG")   <- as written in L9630  fmt #,##0
        values: L=1647780.69
[9631] A="UGA" | C="Uganda" | D="Ssembabule" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2024, F=0.915, G=0.786, H=0.98, I=12090.09
    L  =SUMIFS(I:I,C:C,C9631,B:B,B9631,E:E,"BCG")   <- as written in L9631  fmt #,##0
        values: L=1679061.51
[9632] A="UGA" | C="Uganda" | D="Ssembabule" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2025, F=0.848, G=0.624, H=0.966, I=12311.91
    L  =SUMIFS(I:I,C:C,C9632,B:B,B9632,E:E,"BCG")   <- as written in L9632  fmt #,##0
        values: L=1709867.88
[9633] A="UGA" | C="Uganda" | D="Tororo" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2021, F=0.937, G=0.878, H=0.972, I=23117.03
    L  =SUMIFS(I:I,C:C,C9633,B:B,B9633,E:E,"BCG")   <- as written in L9633  fmt #,##0
        values: L=1616524.19
[9634] A="UGA" | C="Uganda" | D="Tororo" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2022, F=0.91, G=0.798, H=0.971, I=23324.15
    L  =SUMIFS(I:I,C:C,C9634,B:B,B9634,E:E,"BCG")   <- as written in L9634  fmt #,##0
        values: L=1631296.62
[9635] A="UGA" | C="Uganda" | D="Tororo" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2023, F=0.951, G=0.875, H=0.988, I=23558.15
    L  =SUMIFS(I:I,C:C,C9635,B:B,B9635,E:E,"BCG")   <- as written in L9635  fmt #,##0
        values: L=1647780.69
[9636] A="UGA" | C="Uganda" | D="Tororo" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2024, F=0.947, G=0.864, H=0.989, I=24003.72
    L  =SUMIFS(I:I,C:C,C9636,B:B,B9636,E:E,"BCG")   <- as written in L9636  fmt #,##0
        values: L=1679061.51
[9637] A="UGA" | C="Uganda" | D="Tororo" | E="BCG" | J="Uganda" | K="São Vicente"
    B,F:I  entered values: B=2025, F=0.898, G=0.753, H=0.978, I=24444.13
    L  =SUMIFS(I:I,C:C,C9637,B:B,B9637,E:E,"BCG")   <- as written in L9637  fmt #,##0
        values: L=1709867.88
[9638] A="UGA" | C:D="Uganda" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:H  entered values: B=2021, F=0.914, G=0.875, H=0.942
    L  =SUMIFS(I:I,C:C,C9638,B:B,B9638,E:E,"BCG")   <- as written in L9638  fmt #,##0
        values: L=1616524.19
    I  EMPTY (no value, no formula)
[9639] A="UGA" | C:D="Uganda" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:H  entered values: B=2022, F=0.886, G=0.838, H=0.921
    L  =SUMIFS(I:I,C:C,C9639,B:B,B9639,E:E,"BCG")   <- as written in L9639  fmt #,##0
        values: L=1631296.62
    I  EMPTY (no value, no formula)
[9640] A="UGA" | C:D="Uganda" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:H  entered values: B=2023, F=0.938, G=0.91, H=0.959
    L  =SUMIFS(I:I,C:C,C9640,B:B,B9640,E:E,"BCG")   <- as written in L9640  fmt #,##0
        values: L=1647780.69
    I  EMPTY (no value, no formula)
[9641] A="UGA" | C:D="Uganda" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:H  entered values: B=2024, F=0.935, G=0.904, H=0.957
    L  =SUMIFS(I:I,C:C,C9641,B:B,B9641,E:E,"BCG")   <- as written in L9641  fmt #,##0
        values: L=1679061.51
    I  EMPTY (no value, no formula)
[9642] A="UGA" | C:D="Uganda" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:H  entered values: B=2025, F=0.877, G=0.821, H=0.92
    L  =SUMIFS(I:I,C:C,C9642,B:B,B9642,E:E,"BCG")   <- as written in L9642  fmt #,##0
        values: L=1709867.88
    I  EMPTY (no value, no formula)
[9643] A="UGA" | C="Uganda" | D="Wakiso" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2021, F=0.905, G=0.863, H=0.938, I=119245.4
    L  =SUMIFS(I:I,C:C,C9643,B:B,B9643,E:E,"BCG")   <- as written in L9643  fmt #,##0
        values: L=1616524.19
[9644] A="UGA" | C="Uganda" | D="Wakiso" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2022, F=0.877, G=0.763, H=0.952, I=120335.5
    L  =SUMIFS(I:I,C:C,C9644,B:B,B9644,E:E,"BCG")   <- as written in L9644  fmt #,##0
        values: L=1631296.62
[9645] A="UGA" | C="Uganda" | D="Wakiso" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2023, F=0.939, G=0.865, H=0.981, I=121548.3
    L  =SUMIFS(I:I,C:C,C9645,B:B,B9645,E:E,"BCG")   <- as written in L9645  fmt #,##0
        values: L=1647780.69
[9646] A="UGA" | C="Uganda" | D="Wakiso" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2024, F=0.938, G=0.843, H=0.985, I=123848.9
    L  =SUMIFS(I:I,C:C,C9646,B:B,B9646,E:E,"BCG")   <- as written in L9646  fmt #,##0
        values: L=1679061.51
[9647] A="UGA" | C="Uganda" | D="Wakiso" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2025, F=0.882, G=0.693, H=0.971, I=126121.2
    L  =SUMIFS(I:I,C:C,C9647,B:B,B9647,E:E,"BCG")   <- as written in L9647  fmt #,##0
        values: L=1709867.88
[9648] A="UGA" | C="Uganda" | D="Yumbe" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2021, F=0.918, G=0.827, H=0.968, I=20488.53
    L  =SUMIFS(I:I,C:C,C9648,B:B,B9648,E:E,"BCG")   <- as written in L9648  fmt #,##0
        values: L=1616524.19
[9649] A="UGA" | C="Uganda" | D="Yumbe" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2022, F=0.886, G=0.747, H=0.957, I=20675.2
    L  =SUMIFS(I:I,C:C,C9649,B:B,B9649,E:E,"BCG")   <- as written in L9649  fmt #,##0
        values: L=1631296.62
[9650] A="UGA" | C="Uganda" | D="Yumbe" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2023, F=0.935, G=0.826, H=0.981, I=20882.78
    L  =SUMIFS(I:I,C:C,C9650,B:B,B9650,E:E,"BCG")   <- as written in L9650  fmt #,##0
        values: L=1647780.69
[9651] A="UGA" | C="Uganda" | D="Yumbe" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2024, F=0.932, G=0.808, H=0.984, I=21282.07
    L  =SUMIFS(I:I,C:C,C9651,B:B,B9651,E:E,"BCG")   <- as written in L9651  fmt #,##0
        values: L=1679061.51
[9652] A="UGA" | C="Uganda" | D="Yumbe" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2025, F=0.868, G=0.626, H=0.969, I=21672.54
    L  =SUMIFS(I:I,C:C,C9652,B:B,B9652,E:E,"BCG")   <- as written in L9652  fmt #,##0
        values: L=1709867.88
[9653] A="UGA" | C="Uganda" | D="Zombo" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2021, F=0.832, G=0.752, H=0.897, I=11087.98
    L  =SUMIFS(I:I,C:C,C9653,B:B,B9653,E:E,"BCG")   <- as written in L9653  fmt #,##0
        values: L=1616524.19
[9654] A="UGA" | C="Uganda" | D="Zombo" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2022, F=0.78, G=0.684, H=0.86, I=11192.81
    L  =SUMIFS(I:I,C:C,C9654,B:B,B9654,E:E,"BCG")   <- as written in L9654  fmt #,##0
        values: L=1631296.62
[9655] A="UGA" | C="Uganda" | D="Zombo" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2023, F=0.876, G=0.761, H=0.951, I=11311.17
    L  =SUMIFS(I:I,C:C,C9655,B:B,B9655,E:E,"BCG")   <- as written in L9655  fmt #,##0
        values: L=1647780.69
[9656] A="UGA" | C="Uganda" | D="Zombo" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2024, F=0.88, G=0.733, H=0.966, I=11531.14
    L  =SUMIFS(I:I,C:C,C9656,B:B,B9656,E:E,"BCG")   <- as written in L9656  fmt #,##0
        values: L=1679061.51
[9657] A="UGA" | C="Uganda" | D="Zombo" | E="BCG" | J="Uganda" | K="Tarrafal"
    B,F:I  entered values: B=2025, F=0.795, G=0.541, H=0.944, I=11742.7
    L  =SUMIFS(I:I,C:C,C9657,B:B,B9657,E:E,"BCG")   <- as written in L9657  fmt #,##0
        values: L=1709867.88
[10338] A="ZMB" | C="Zambia" | D="Central" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.982, G=0.971, H=0.99, I=100482.7
    L  =SUMIFS(I:I,C:C,C10338,B:B,B10338,E:E,"BCG")   <- as written in L10338  fmt #,##0
        values: L=633901.8
[10339] A="ZMB" | C="Zambia" | D="Central" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.97, G=0.957, H=0.98, I=100574.1
    L  =SUMIFS(I:I,C:C,C10339,B:B,B10339,E:E,"BCG")   <- as written in L10339  fmt #,##0
        values: L=634592.81
[10340] A="ZMB" | C="Zambia" | D="Central" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.951, G=0.93, H=0.966, I=100901.5
    L  =SUMIFS(I:I,C:C,C10340,B:B,B10340,E:E,"BCG")   <- as written in L10340  fmt #,##0
        values: L=636730.26
[10341] A="ZMB" | C="Zambia" | D="Central" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.952, G=0.923, H=0.974, I=102557.1
    L  =SUMIFS(I:I,C:C,C10341,B:B,B10341,E:E,"BCG")   <- as written in L10341  fmt #,##0
        values: L=647268.25
[10342] A="ZMB" | C="Zambia" | D="Central" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.95, G=0.91, H=0.975, I=104371.8
    L  =SUMIFS(I:I,C:C,C10342,B:B,B10342,E:E,"BCG")   <- as written in L10342  fmt #,##0
        values: L=658721.02
[10343] A="ZMB" | C="Zambia" | D="Copperbelt" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.985, G=0.974, H=0.992, I=70712.15
    L  =SUMIFS(I:I,C:C,C10343,B:B,B10343,E:E,"BCG")   <- as written in L10343  fmt #,##0
        values: L=633901.8
[10344] A="ZMB" | C="Zambia" | D="Copperbelt" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.959, G=0.938, H=0.975, I=70785.43
    L  =SUMIFS(I:I,C:C,C10344,B:B,B10344,E:E,"BCG")   <- as written in L10344  fmt #,##0
        values: L=634592.81
[10345] A="ZMB" | C="Zambia" | D="Copperbelt" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.936, G=0.902, H=0.963, I=71022.2
    L  =SUMIFS(I:I,C:C,C10345,B:B,B10345,E:E,"BCG")   <- as written in L10345  fmt #,##0
        values: L=636730.26
[10346] A="ZMB" | C="Zambia" | D="Copperbelt" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.941, G=0.881, H=0.973, I=72194.87
    L  =SUMIFS(I:I,C:C,C10346,B:B,B10346,E:E,"BCG")   <- as written in L10346  fmt #,##0
        values: L=647268.25
[10347] A="ZMB" | C="Zambia" | D="Copperbelt" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.942, G=0.877, H=0.979, I=73472.27
    L  =SUMIFS(I:I,C:C,C10347,B:B,B10347,E:E,"BCG")   <- as written in L10347  fmt #,##0
        values: L=658721.02
[10348] A="ZMB" | C="Zambia" | D="Eastern" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.955, G=0.925, H=0.974, I=65129.63
    L  =SUMIFS(I:I,C:C,C10348,B:B,B10348,E:E,"BCG")   <- as written in L10348  fmt #,##0
        values: L=633901.8
[10349] A="ZMB" | C="Zambia" | D="Eastern" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.933, G=0.904, H=0.953, I=65187.13
    L  =SUMIFS(I:I,C:C,C10349,B:B,B10349,E:E,"BCG")   <- as written in L10349  fmt #,##0
        values: L=634592.81
[10350] A="ZMB" | C="Zambia" | D="Eastern" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.914, G=0.88, H=0.942, I=65398.83
    L  =SUMIFS(I:I,C:C,C10350,B:B,B10350,E:E,"BCG")   <- as written in L10350  fmt #,##0
        values: L=636730.26
[10351] A="ZMB" | C="Zambia" | D="Eastern" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.919, G=0.865, H=0.957, I=66473.14
    L  =SUMIFS(I:I,C:C,C10351,B:B,B10351,E:E,"BCG")   <- as written in L10351  fmt #,##0
        values: L=647268.25
[10352] A="ZMB" | C="Zambia" | D="Eastern" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.918, G=0.849, H=0.963, I=67649.31
    L  =SUMIFS(I:I,C:C,C10352,B:B,B10352,E:E,"BCG")   <- as written in L10352  fmt #,##0
        values: L=658721.02
[10353] A="ZMB" | C="Zambia" | D="Luapula" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.978, G=0.966, H=0.987, I=47512.61
    L  =SUMIFS(I:I,C:C,C10353,B:B,B10353,E:E,"BCG")   <- as written in L10353  fmt #,##0
        values: L=633901.8
[10354] A="ZMB" | C="Zambia" | D="Luapula" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.95, G=0.928, H=0.964, I=47559.71
    L  =SUMIFS(I:I,C:C,C10354,B:B,B10354,E:E,"BCG")   <- as written in L10354  fmt #,##0
        values: L=634592.81
[10355] A="ZMB" | C="Zambia" | D="Luapula" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.934, G=0.905, H=0.956, I=47717.63
    L  =SUMIFS(I:I,C:C,C10355,B:B,B10355,E:E,"BCG")   <- as written in L10355  fmt #,##0
        values: L=636730.26
[10356] A="ZMB" | C="Zambia" | D="Luapula" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.94, G=0.902, H=0.967, I=48503.98
    L  =SUMIFS(I:I,C:C,C10356,B:B,B10356,E:E,"BCG")   <- as written in L10356  fmt #,##0
        values: L=647268.25
[10357] A="ZMB" | C="Zambia" | D="Luapula" | E="BCG" | J="Zambia" | K="Ennedi Est" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.94, G=0.89, H=0.971, I=49362.21
    L  =SUMIFS(I:I,C:C,C10357,B:B,B10357,E:E,"BCG")   <- as written in L10357  fmt #,##0
        values: L=658721.02
[10358] A="ZMB" | C="Zambia" | D="Lusaka" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.988, G=0.975, H=0.995, I=96657.71
    L  =SUMIFS(I:I,C:C,C10358,B:B,B10358,E:E,"BCG")   <- as written in L10358  fmt #,##0
        values: L=633901.8
[10359] A="ZMB" | C="Zambia" | D="Lusaka" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.981, G=0.966, H=0.99, I=96746.27
    L  =SUMIFS(I:I,C:C,C10359,B:B,B10359,E:E,"BCG")   <- as written in L10359  fmt #,##0
        values: L=634592.81
[10360] A="ZMB" | C="Zambia" | D="Lusaka" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.967, G=0.942, H=0.981, I=97061.56
    L  =SUMIFS(I:I,C:C,C10360,B:B,B10360,E:E,"BCG")   <- as written in L10360  fmt #,##0
        values: L=636730.26
[10361] A="ZMB" | C="Zambia" | D="Lusaka" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.968, G=0.93, H=0.989, I=98654.29
    L  =SUMIFS(I:I,C:C,C10361,B:B,B10361,E:E,"BCG")   <- as written in L10361  fmt #,##0
        values: L=647268.25
[10362] A="ZMB" | C="Zambia" | D="Lusaka" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.965, G=0.909, H=0.99, I=100399.9
    L  =SUMIFS(I:I,C:C,C10362,B:B,B10362,E:E,"BCG")   <- as written in L10362  fmt #,##0
        values: L=658721.02
[10363] A="ZMB" | C="Zambia" | D="Muchiga" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.961, G=0.94, H=0.977, I=41322.18
    L  =SUMIFS(I:I,C:C,C10363,B:B,B10363,E:E,"BCG")   <- as written in L10363  fmt #,##0
        values: L=633901.8
[10364] A="ZMB" | C="Zambia" | D="Muchiga" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.945, G=0.922, H=0.963, I=41457.39
    L  =SUMIFS(I:I,C:C,C10364,B:B,B10364,E:E,"BCG")   <- as written in L10364  fmt #,##0
        values: L=634592.81
[10365] A="ZMB" | C="Zambia" | D="Muchiga" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.931, G=0.902, H=0.954, I=41691.64
    L  =SUMIFS(I:I,C:C,C10365,B:B,B10365,E:E,"BCG")   <- as written in L10365  fmt #,##0
        values: L=636730.26
[10366] A="ZMB" | C="Zambia" | D="Muchiga" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.934, G=0.89, H=0.962, I=42480.07
    L  =SUMIFS(I:I,C:C,C10366,B:B,B10366,E:E,"BCG")   <- as written in L10366  fmt #,##0
        values: L=647268.25
[10367] A="ZMB" | C="Zambia" | D="Muchiga" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.932, G=0.884, H=0.967, I=43231.7
    L  =SUMIFS(I:I,C:C,C10367,B:B,B10367,E:E,"BCG")   <- as written in L10367  fmt #,##0
        values: L=658721.02
[10368] A="ZMB" | C="Zambia" | D="North-Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.969, G=0.952, H=0.981, I=40847.33
    L  =SUMIFS(I:I,C:C,C10368,B:B,B10368,E:E,"BCG")   <- as written in L10368  fmt #,##0
        values: L=633901.8
[10369] A="ZMB" | C="Zambia" | D="North-Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.946, G=0.924, H=0.963, I=40884.24
    L  =SUMIFS(I:I,C:C,C10369,B:B,B10369,E:E,"BCG")   <- as written in L10369  fmt #,##0
        values: L=634592.81
[10370] A="ZMB" | C="Zambia" | D="North-Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.919, G=0.891, H=0.943, I=41016.81
    L  =SUMIFS(I:I,C:C,C10370,B:B,B10370,E:E,"BCG")   <- as written in L10370  fmt #,##0
        values: L=636730.26
[10371] A="ZMB" | C="Zambia" | D="North-Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.925, G=0.886, H=0.955, I=41689.43
    L  =SUMIFS(I:I,C:C,C10371,B:B,B10371,E:E,"BCG")   <- as written in L10371  fmt #,##0
        values: L=647268.25
[10372] A="ZMB" | C="Zambia" | D="North-Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.924, G=0.878, H=0.959, I=42427.07
    L  =SUMIFS(I:I,C:C,C10372,B:B,B10372,E:E,"BCG")   <- as written in L10372  fmt #,##0
        values: L=658721.02
[10373] A="ZMB" | C="Zambia" | D="Northern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.968, G=0.946, H=0.981, I=60257.65
    L  =SUMIFS(I:I,C:C,C10373,B:B,B10373,E:E,"BCG")   <- as written in L10373  fmt #,##0
        values: L=633901.8
[10374] A="ZMB" | C="Zambia" | D="Northern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.946, G=0.92, H=0.963, I=60317.54
    L  =SUMIFS(I:I,C:C,C10374,B:B,B10374,E:E,"BCG")   <- as written in L10374  fmt #,##0
        values: L=634592.81
[10375] A="ZMB" | C="Zambia" | D="Northern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.927, G=0.893, H=0.951, I=60518.53
    L  =SUMIFS(I:I,C:C,C10375,B:B,B10375,E:E,"BCG")   <- as written in L10375  fmt #,##0
        values: L=636730.26
[10376] A="ZMB" | C="Zambia" | D="Northern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.932, G=0.889, H=0.962, I=61516.16
    L  =SUMIFS(I:I,C:C,C10376,B:B,B10376,E:E,"BCG")   <- as written in L10376  fmt #,##0
        values: L=647268.25
[10377] A="ZMB" | C="Zambia" | D="Northern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.931, G=0.877, H=0.964, I=62604.62
    L  =SUMIFS(I:I,C:C,C10377,B:B,B10377,E:E,"BCG")   <- as written in L10377  fmt #,##0
        values: L=658721.02
[10378] A="ZMB" | C="Zambia" | D="Southern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.98, G=0.963, H=0.99, I=66548.57
    L  =SUMIFS(I:I,C:C,C10378,B:B,B10378,E:E,"BCG")   <- as written in L10378  fmt #,##0
        values: L=633901.8
[10379] A="ZMB" | C="Zambia" | D="Southern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.968, G=0.948, H=0.982, I=66609.3
    L  =SUMIFS(I:I,C:C,C10379,B:B,B10379,E:E,"BCG")   <- as written in L10379  fmt #,##0
        values: L=634592.81
[10380] A="ZMB" | C="Zambia" | D="Southern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.948, G=0.914, H=0.97, I=66823.87
    L  =SUMIFS(I:I,C:C,C10380,B:B,B10380,E:E,"BCG")   <- as written in L10380  fmt #,##0
        values: L=636730.26
[10381] A="ZMB" | C="Zambia" | D="Southern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.95, G=0.911, H=0.975, I=67916.42
    L  =SUMIFS(I:I,C:C,C10381,B:B,B10381,E:E,"BCG")   <- as written in L10381  fmt #,##0
        values: L=647268.25
[10382] A="ZMB" | C="Zambia" | D="Southern" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.948, G=0.907, H=0.976, I=69118.12
    L  =SUMIFS(I:I,C:C,C10382,B:B,B10382,E:E,"BCG")   <- as written in L10382  fmt #,##0
        values: L=658721.02
[10383] A="ZMB" | C="Zambia" | D="Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2021, F=0.967, G=0.945, H=0.982, I=44431.27
    L  =SUMIFS(I:I,C:C,C10383,B:B,B10383,E:E,"BCG")   <- as written in L10383  fmt #,##0
        values: L=633901.8
[10384] A="ZMB" | C="Zambia" | D="Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2022, F=0.952, G=0.923, H=0.972, I=44471.7
    L  =SUMIFS(I:I,C:C,C10384,B:B,B10384,E:E,"BCG")   <- as written in L10384  fmt #,##0
        values: L=634592.81
[10385] A="ZMB" | C="Zambia" | D="Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2023, F=0.93, G=0.893, H=0.958, I=44577.69
    L  =SUMIFS(I:I,C:C,C10385,B:B,B10385,E:E,"BCG")   <- as written in L10385  fmt #,##0
        values: L=636730.26
[10386] A="ZMB" | C="Zambia" | D="Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2024, F=0.934, G=0.892, H=0.964, I=45282.79
    L  =SUMIFS(I:I,C:C,C10386,B:B,B10386,E:E,"BCG")   <- as written in L10386  fmt #,##0
        values: L=647268.25
[10387] A="ZMB" | C="Zambia" | D="Western" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:I  entered values: B=2025, F=0.93, G=0.877, H=0.964, I=46084.02
    L  =SUMIFS(I:I,C:C,C10387,B:B,B10387,E:E,"BCG")   <- as written in L10387  fmt #,##0
        values: L=658721.02
[10388] A="ZMB" | C:D="Zambia" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.975, G=0.965, H=0.983
    L  =SUMIFS(I:I,C:C,C10388,B:B,B10388,E:E,"BCG")   <- as written in L10388  fmt #,##0
        values: L=633901.8
    I  EMPTY (no value, no formula)
[10389] A="ZMB" | C:D="Zambia" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.957, G=0.942, H=0.972
    L  =SUMIFS(I:I,C:C,C10389,B:B,B10389,E:E,"BCG")   <- as written in L10389  fmt #,##0
        values: L=634592.81
    I  EMPTY (no value, no formula)
[10390] A="ZMB" | C:D="Zambia" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.938, G=0.914, H=0.961
    L  =SUMIFS(I:I,C:C,C10390,B:B,B10390,E:E,"BCG")   <- as written in L10390  fmt #,##0
        values: L=636730.26
    I  EMPTY (no value, no formula)
[10391] A="ZMB" | C:D="Zambia" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.942, G=0.916, H=0.967
    L  =SUMIFS(I:I,C:C,C10391,B:B,B10391,E:E,"BCG")   <- as written in L10391  fmt #,##0
        values: L=647268.25
    I  EMPTY (no value, no formula)
[10392] A="ZMB" | C:D="Zambia" | E="BCG" | J="Zambia" | K="Ennedi Ouest" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.941, G=0.905, H=0.967
    L  =SUMIFS(I:I,C:C,C10392,B:B,B10392,E:E,"BCG")   <- as written in L10392  fmt #,##0
        values: L=658721.02
    I  EMPTY (no value, no formula)
[10883] A="AGO" | C:D="Angola" | E="DTP1" | J="Angola" | K="Tibesti" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.651, G=0.618, H=0.68
    L  =SUMIFS(I:I,C:C,C10883,B:B,B10883,E:E,"BCG")   <- as written in L10883  fmt #,##0
        values: L=1186276.74
    I  EMPTY (no value, no formula)
[10884] A="AGO" | C:D="Angola" | E="DTP1" | J="Angola" | K="Tibesti" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.641, G=0.606, H=0.675
    L  =SUMIFS(I:I,C:C,C10884,B:B,B10884,E:E,"BCG")   <- as written in L10884  fmt #,##0
        values: L=1208643.25
    I  EMPTY (no value, no formula)
[10885] A="AGO" | C:D="Angola" | E="DTP1" | J="Angola" | K="Tibesti" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.705, G=0.669, H=0.739
    L  =SUMIFS(I:I,C:C,C10885,B:B,B10885,E:E,"BCG")   <- as written in L10885  fmt #,##0
        values: L=1233023.87
    I  EMPTY (no value, no formula)
[10886] A="AGO" | C:D="Angola" | E="DTP1" | J="Angola" | K="Tibesti" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.694, G=0.645, H=0.734
    L  =SUMIFS(I:I,C:C,C10886,B:B,B10886,E:E,"BCG")   <- as written in L10886  fmt #,##0
        values: L=1267934.22
    I  EMPTY (no value, no formula)
[10887] A="AGO" | C:D="Angola" | E="DTP1" | J="Angola" | K="Tibesti" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.688, G=0.62, H=0.745
    L  =SUMIFS(I:I,C:C,C10887,B:B,B10887,E:E,"BCG")   <- as written in L10887  fmt #,##0
        values: L=1304705.21
    I  EMPTY (no value, no formula)
[11233] A="BEN" | C:D="Benin" | E="DTP1" | J="Benin" | K="Boyacá"
    B,F:H  entered values: B=2021, F=0.807, G=0.782, H=0.825
    L  =SUMIFS(I:I,C:C,C11233,B:B,B11233,E:E,"BCG")   <- as written in L11233  fmt #,##0
        values: L=481467.21
    I  EMPTY (no value, no formula)
[11234] A="BEN" | C:D="Benin" | E="DTP1" | J="Benin" | K="Boyacá"
    B,F:H  entered values: B=2022, F=0.799, G=0.774, H=0.821
    L  =SUMIFS(I:I,C:C,C11234,B:B,B11234,E:E,"BCG")   <- as written in L11234  fmt #,##0
        values: L=487418.12
    I  EMPTY (no value, no formula)
[11235] A="BEN" | C:D="Benin" | E="DTP1" | J="Benin" | K="Boyacá"
    B,F:H  entered values: B=2023, F=0.797, G=0.765, H=0.825
    L  =SUMIFS(I:I,C:C,C11235,B:B,B11235,E:E,"BCG")   <- as written in L11235  fmt #,##0
        values: L=494046.97
    I  EMPTY (no value, no formula)
[11236] A="BEN" | C:D="Benin" | E="DTP1" | J="Benin" | K="Boyacá"
    B,F:H  entered values: B=2024, F=0.792, G=0.747, H=0.829
    L  =SUMIFS(I:I,C:C,C11236,B:B,B11236,E:E,"BCG")   <- as written in L11236  fmt #,##0
        values: L=504603.54
    I  EMPTY (no value, no formula)
[11237] A="BEN" | C:D="Benin" | E="DTP1" | J="Benin" | K="Boyacá"
    B,F:H  entered values: B=2025, F=0.802, G=0.745, H=0.847
    L  =SUMIFS(I:I,C:C,C11237,B:B,B11237,E:E,"BCG")   <- as written in L11237  fmt #,##0
        values: L=515414.91
    I  EMPTY (no value, no formula)
[11468] A="BFA" | C:D="Burkina Faso" | E="DTP1" | J="Burkina Faso" | K="Chocó"
    B,F:H  entered values: B=2021, F=0.953, G=0.931, H=0.972
    L  =SUMIFS(I:I,C:C,C11468,B:B,B11468,E:E,"BCG")   <- as written in L11468  fmt #,##0
        values: L=920759.47
    I  EMPTY (no value, no formula)
[11469] A="BFA" | C:D="Burkina Faso" | E="DTP1" | J="Burkina Faso" | K="Chocó"
    B,F:H  entered values: B=2022, F=0.933, G=0.875, H=0.968
    L  =SUMIFS(I:I,C:C,C11469,B:B,B11469,E:E,"BCG")   <- as written in L11469  fmt #,##0
        values: L=943402.15
    I  EMPTY (no value, no formula)
[11470] A="BFA" | C:D="Burkina Faso" | E="DTP1" | J="Burkina Faso" | K="Chocó"
    B,F:H  entered values: B=2023, F=0.925, G=0.872, H=0.961
    L  =SUMIFS(I:I,C:C,C11470,B:B,B11470,E:E,"BCG")   <- as written in L11470  fmt #,##0
        values: L=967051.35
    I  EMPTY (no value, no formula)
[11471] A="BFA" | C:D="Burkina Faso" | E="DTP1" | J="Burkina Faso" | K="Chocó"
    B,F:H  entered values: B=2024, F=0.927, G=0.875, H=0.968
    L  =SUMIFS(I:I,C:C,C11471,B:B,B11471,E:E,"BCG")   <- as written in L11471  fmt #,##0
        values: L=994495.08
    I  EMPTY (no value, no formula)
[11472] A="BFA" | C:D="Burkina Faso" | E="DTP1" | J="Burkina Faso" | K="Chocó"
    B,F:H  entered values: B=2025, F=0.939, G=0.883, H=0.976
    L  =SUMIFS(I:I,C:C,C11472,B:B,B11472,E:E,"BCG")   <- as written in L11472  fmt #,##0
        values: L=1022077.52
    I  EMPTY (no value, no formula)
[11548] A="BDI" | C:D="Burundi" | E="DTP1" | J="Burundi" | K="Cundinamarca"
    B,F:H  entered values: B=2021, F=0.88, G=0.853, H=0.907
    L  =SUMIFS(I:I,C:C,C11548,B:B,B11548,E:E,"BCG")   <- as written in L11548  fmt #,##0
        values: L=415905.56
    I  EMPTY (no value, no formula)
[11549] A="BDI" | C:D="Burundi" | E="DTP1" | J="Burundi" | K="Cundinamarca"
    B,F:H  entered values: B=2022, F=0.863, G=0.836, H=0.892
    L  =SUMIFS(I:I,C:C,C11549,B:B,B11549,E:E,"BCG")   <- as written in L11549  fmt #,##0
        values: L=418229.45
    I  EMPTY (no value, no formula)
[11550] A="BDI" | C:D="Burundi" | E="DTP1" | J="Burundi" | K="Cundinamarca"
    B,F:H  entered values: B=2023, F=0.835, G=0.804, H=0.867
    L  =SUMIFS(I:I,C:C,C11550,B:B,B11550,E:E,"BCG")   <- as written in L11550  fmt #,##0
        values: L=420910.16
    I  EMPTY (no value, no formula)
[11551] A="BDI" | C:D="Burundi" | E="DTP1" | J="Burundi" | K="Cundinamarca"
    B,F:H  entered values: B=2024, F=0.845, G=0.807, H=0.878
    L  =SUMIFS(I:I,C:C,C11551,B:B,B11551,E:E,"BCG")   <- as written in L11551  fmt #,##0
        values: L=425019.21
    I  EMPTY (no value, no formula)
[11552] A="BDI" | C:D="Burundi" | E="DTP1" | J="Burundi" | K="Cundinamarca"
    B,F:H  entered values: B=2025, F=0.836, G=0.784, H=0.878
    L  =SUMIFS(I:I,C:C,C11552,B:B,B11552,E:E,"BCG")   <- as written in L11552  fmt #,##0
        values: L=429762.52
    I  EMPTY (no value, no formula)
[11758] A="CMR" | C:D="Cameroon" | E="DTP1" | J="Cameroon" | K="Meta"
    B,F:H  entered values: B=2021, F=0.747, G=0.703, H=0.779
    L  =SUMIFS(I:I,C:C,C11758,B:B,B11758,E:E,"BCG")   <- as written in L11758  fmt #,##0
        values: L=1042819.99
    I  EMPTY (no value, no formula)
[11759] A="CMR" | C:D="Cameroon" | E="DTP1" | J="Cameroon" | K="Meta"
    B,F:H  entered values: B=2022, F=0.75, G=0.706, H=0.79
    L  =SUMIFS(I:I,C:C,C11759,B:B,B11759,E:E,"BCG")   <- as written in L11759  fmt #,##0
        values: L=1048791.28
    I  EMPTY (no value, no formula)
[11760] A="CMR" | C:D="Cameroon" | E="DTP1" | J="Cameroon" | K="Meta"
    B,F:H  entered values: B=2023, F=0.792, G=0.743, H=0.836
    L  =SUMIFS(I:I,C:C,C11760,B:B,B11760,E:E,"BCG")   <- as written in L11760  fmt #,##0
        values: L=1055613.13
    I  EMPTY (no value, no formula)
[11761] A="CMR" | C:D="Cameroon" | E="DTP1" | J="Cameroon" | K="Meta"
    B,F:H  entered values: B=2024, F=0.79, G=0.725, H=0.847
    L  =SUMIFS(I:I,C:C,C11761,B:B,B11761,E:E,"BCG")   <- as written in L11761  fmt #,##0
        values: L=1071439.45
    I  EMPTY (no value, no formula)
[11762] A="CMR" | C:D="Cameroon" | E="DTP1" | J="Cameroon" | K="Meta"
    B,F:H  entered values: B=2025, F=0.827, G=0.759, H=0.884
    L  =SUMIFS(I:I,C:C,C11762,B:B,B11762,E:E,"BCG")   <- as written in L11762  fmt #,##0
        values: L=1088151.8
    I  EMPTY (no value, no formula)
[11943] A="CAF" | C:D="Central African Republic" | E="DTP1" | J="Central African Republic" | K="Risaralda"
    B,F:H  entered values: B=2021, F=0.458, G=0.42, H=0.505
    L  =SUMIFS(I:I,C:C,C11943,B:B,B11943,E:E,"BCG")   <- as written in L11943  fmt #,##0
        values: L=250984.74
    I  EMPTY (no value, no formula)
[11944] A="CAF" | C:D="Central African Republic" | E="DTP1" | J="Central African Republic" | K="Risaralda"
    B,F:H  entered values: B=2022, F=0.455, G=0.419, H=0.499
    L  =SUMIFS(I:I,C:C,C11944,B:B,B11944,E:E,"BCG")   <- as written in L11944  fmt #,##0
        values: L=253778.67
    I  EMPTY (no value, no formula)
[11945] A="CAF" | C:D="Central African Republic" | E="DTP1" | J="Central African Republic" | K="Risaralda"
    B,F:H  entered values: B=2023, F=0.495, G=0.457, H=0.537
    L  =SUMIFS(I:I,C:C,C11945,B:B,B11945,E:E,"BCG")   <- as written in L11945  fmt #,##0
        values: L=257523.15
    I  EMPTY (no value, no formula)
[11946] A="CAF" | C:D="Central African Republic" | E="DTP1" | J="Central African Republic" | K="Risaralda"
    B,F:H  entered values: B=2024, F=0.488, G=0.445, H=0.535
    L  =SUMIFS(I:I,C:C,C11946,B:B,B11946,E:E,"BCG")   <- as written in L11946  fmt #,##0
        values: L=266417.28
    I  EMPTY (no value, no formula)
[11947] A="CAF" | C:D="Central African Republic" | E="DTP1" | J="Central African Republic" | K="Risaralda"
    B,F:H  entered values: B=2025, F=0.476, G=0.417, H=0.534
    L  =SUMIFS(I:I,C:C,C11947,B:B,B11947,E:E,"BCG")   <- as written in L11947  fmt #,##0
        values: L=277338.26
    I  EMPTY (no value, no formula)
[12033] A="TCD" | C:D="Chad" | E="DTP1" | J="Chad" | K="Santander"
    B,F:H  entered values: B=2021, F=0.751, G=0.726, H=0.773
    L  =SUMIFS(I:I,C:C,C12033,B:B,B12033,E:E,"BCG")   <- as written in L12033  fmt #,##0
        values: L=817785.96
    I  EMPTY (no value, no formula)
[12034] A="TCD" | C:D="Chad" | E="DTP1" | J="Chad" | K="Santander"
    B,F:H  entered values: B=2022, F=0.804, G=0.783, H=0.824
    L  =SUMIFS(I:I,C:C,C12034,B:B,B12034,E:E,"BCG")   <- as written in L12034  fmt #,##0
        values: L=847040.12
    I  EMPTY (no value, no formula)
[12035] A="TCD" | C:D="Chad" | E="DTP1" | J="Chad" | K="Santander"
    B,F:H  entered values: B=2023, F=0.829, G=0.811, H=0.85
    L  =SUMIFS(I:I,C:C,C12035,B:B,B12035,E:E,"BCG")   <- as written in L12035  fmt #,##0
        values: L=877210.61
    I  EMPTY (no value, no formula)
[12036] A="TCD" | C:D="Chad" | E="DTP1" | J="Chad" | K="Santander"
    B,F:H  entered values: B=2024, F=0.833, G=0.811, H=0.857
    L  =SUMIFS(I:I,C:C,C12036,B:B,B12036,E:E,"BCG")   <- as written in L12036  fmt #,##0
        values: L=910133.39
    I  EMPTY (no value, no formula)
[12037] A="TCD" | C:D="Chad" | E="DTP1" | J="Chad" | K="Santander"
    B,F:H  entered values: B=2025, F=0.847, G=0.818, H=0.879
    L  =SUMIFS(I:I,C:C,C12037,B:B,B12037,E:E,"BCG")   <- as written in L12037  fmt #,##0
        values: L=944400.25
    I  EMPTY (no value, no formula)
[12458] A="CIV" | C:D="Cote d'Ivoire" | E="DTP1" | J="Côte d'Ivoire" | K="Cuvette" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.765, G=0.737, H=0.794
    L  =SUMIFS(I:I,C:C,C12458,B:B,B12458,E:E,"BCG")   <- as written in L12458  fmt #,##0
        values: L=1025199.11
    I  EMPTY (no value, no formula)
[12459] A="CIV" | C:D="Cote d'Ivoire" | E="DTP1" | J="Côte d'Ivoire" | K="Cuvette" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.765, G=0.738, H=0.793
    L  =SUMIFS(I:I,C:C,C12459,B:B,B12459,E:E,"BCG")   <- as written in L12459  fmt #,##0
        values: L=1053933.19
    I  EMPTY (no value, no formula)
[12460] A="CIV" | C:D="Cote d'Ivoire" | E="DTP1" | J="Côte d'Ivoire" | K="Cuvette" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.79, G=0.761, H=0.818
    L  =SUMIFS(I:I,C:C,C12460,B:B,B12460,E:E,"BCG")   <- as written in L12460  fmt #,##0
        values: L=1084072.77
    I  EMPTY (no value, no formula)
[12461] A="CIV" | C:D="Cote d'Ivoire" | E="DTP1" | J="Côte d'Ivoire" | K="Cuvette" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.798, G=0.764, H=0.83
    L  =SUMIFS(I:I,C:C,C12461,B:B,B12461,E:E,"BCG")   <- as written in L12461  fmt #,##0
        values: L=1121951.41
    I  EMPTY (no value, no formula)
[12462] A="CIV" | C:D="Cote d'Ivoire" | E="DTP1" | J="Côte d'Ivoire" | K="Cuvette" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.808, G=0.767, H=0.847
    L  =SUMIFS(I:I,C:C,C12462,B:B,B12462,E:E,"BCG")   <- as written in L12462  fmt #,##0
        values: L=1159503.87
    I  EMPTY (no value, no formula)
[12628] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP1" | J="Democratic Republic of the Congo" | K="Niari" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.766, G=0.745, H=0.787
    L  =SUMIFS(I:I,C:C,C12628,B:B,B12628,E:E,"BCG")   <- as written in L12628  fmt #,##0
        values: L=3141248.35
    I  EMPTY (no value, no formula)
[12629] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP1" | J="Democratic Republic of the Congo" | K="Niari" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.757, G=0.729, H=0.783
    L  =SUMIFS(I:I,C:C,C12629,B:B,B12629,E:E,"BCG")   <- as written in L12629  fmt #,##0
        values: L=3149923.81
    I  EMPTY (no value, no formula)
[12630] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP1" | J="Democratic Republic of the Congo" | K="Niari" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.762, G=0.724, H=0.796
    L  =SUMIFS(I:I,C:C,C12630,B:B,B12630,E:E,"BCG")   <- as written in L12630  fmt #,##0
        values: L=3163149.36
    I  EMPTY (no value, no formula)
[12631] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP1" | J="Democratic Republic of the Congo" | K="Niari" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.786, G=0.735, H=0.829
    L  =SUMIFS(I:I,C:C,C12631,B:B,B12631,E:E,"BCG")   <- as written in L12631  fmt #,##0
        values: L=3208300.2
    I  EMPTY (no value, no formula)
[12632] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP1" | J="Democratic Republic of the Congo" | K="Niari" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.775, G=0.708, H=0.835
    L  =SUMIFS(I:I,C:C,C12632,B:B,B12632,E:E,"BCG")   <- as written in L12632  fmt #,##0
        values: L=3255698.3
    I  EMPTY (no value, no formula)
[13418] A="ETH" | C:D="Ethiopia" | E="DTP1" | J="Ethiopia" | K="Sassandra-Marahoué" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.728, G=0.684, H=0.768
    L  =SUMIFS(I:I,C:C,C13418,B:B,B13418,E:E,"BCG")   <- as written in L13418  fmt #,##0
        values: L=3331589.03
    I  EMPTY (no value, no formula)
[13419] A="ETH" | C:D="Ethiopia" | E="DTP1" | J="Ethiopia" | K="Sassandra-Marahoué" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.754, G=0.709, H=0.795
    L  =SUMIFS(I:I,C:C,C13419,B:B,B13419,E:E,"BCG")   <- as written in L13419  fmt #,##0
        values: L=3361579.03
    I  EMPTY (no value, no formula)
[13420] A="ETH" | C:D="Ethiopia" | E="DTP1" | J="Ethiopia" | K="Sassandra-Marahoué" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.788, G=0.737, H=0.834
    L  =SUMIFS(I:I,C:C,C13420,B:B,B13420,E:E,"BCG")   <- as written in L13420  fmt #,##0
        values: L=3397956.72
    I  EMPTY (no value, no formula)
[13421] A="ETH" | C:D="Ethiopia" | E="DTP1" | J="Ethiopia" | K="Sassandra-Marahoué" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.789, G=0.729, H=0.847
    L  =SUMIFS(I:I,C:C,C13421,B:B,B13421,E:E,"BCG")   <- as written in L13421  fmt #,##0
        values: L=3459494.09
    I  EMPTY (no value, no formula)
[13422] A="ETH" | C:D="Ethiopia" | E="DTP1" | J="Ethiopia" | K="Sassandra-Marahoué" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.817, G=0.752, H=0.878
    L  =SUMIFS(I:I,C:C,C13422,B:B,B13422,E:E,"BCG")   <- as written in L13422  fmt #,##0
        values: L=3518143.28
    I  EMPTY (no value, no formula)
[13533] A="GMB" | C:D="Gambia" | E="DTP1" | J="Gambia" | K="Woroba" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.857, G=0.819, H=0.89
    L  =SUMIFS(I:I,C:C,C13533,B:B,B13533,E:E,"BCG")   <- as written in L13533  fmt #,##0
        values: L=74127.69
    I  EMPTY (no value, no formula)
[13534] A="GMB" | C:D="Gambia" | E="DTP1" | J="Gambia" | K="Woroba" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.893, G=0.868, H=0.915
    L  =SUMIFS(I:I,C:C,C13534,B:B,B13534,E:E,"BCG")   <- as written in L13534  fmt #,##0
        values: L=74413.64
    I  EMPTY (no value, no formula)
[13535] A="GMB" | C:D="Gambia" | E="DTP1" | J="Gambia" | K="Woroba" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.892, G=0.868, H=0.914
    L  =SUMIFS(I:I,C:C,C13535,B:B,B13535,E:E,"BCG")   <- as written in L13535  fmt #,##0
        values: L=74871.91
    I  EMPTY (no value, no formula)
[13536] A="GMB" | C:D="Gambia" | E="DTP1" | J="Gambia" | K="Woroba" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.888, G=0.863, H=0.911
    L  =SUMIFS(I:I,C:C,C13536,B:B,B13536,E:E,"BCG")   <- as written in L13536  fmt #,##0
        values: L=76079.09
    I  EMPTY (no value, no formula)
[13537] A="GMB" | C:D="Gambia" | E="DTP1" | J="Gambia" | K="Woroba" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.878, G=0.85, H=0.904
    L  =SUMIFS(I:I,C:C,C13537,B:B,B13537,E:E,"BCG")   <- as written in L13537  fmt #,##0
        values: L=77303.98
    I  EMPTY (no value, no formula)
[13593] A="GHA" | C:D="Ghana" | E="DTP1" | J="Ghana" | K="Zanzan" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.971, G=0.958, H=0.982
    L  =SUMIFS(I:I,C:C,C13593,B:B,B13593,E:E,"BCG")   <- as written in L13593  fmt #,##0
        values: L=890289.54
    I  EMPTY (no value, no formula)
[13594] A="GHA" | C:D="Ghana" | E="DTP1" | J="Ghana" | K="Zanzan" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.971, G=0.956, H=0.981
    L  =SUMIFS(I:I,C:C,C13594,B:B,B13594,E:E,"BCG")   <- as written in L13594  fmt #,##0
        values: L=883552.38
    I  EMPTY (no value, no formula)
[13595] A="GHA" | C:D="Ghana" | E="DTP1" | J="Ghana" | K="Zanzan" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.97, G=0.952, H=0.981
    L  =SUMIFS(I:I,C:C,C13595,B:B,B13595,E:E,"BCG")   <- as written in L13595  fmt #,##0
        values: L=878910.91
    I  EMPTY (no value, no formula)
[13596] A="GHA" | C:D="Ghana" | E="DTP1" | J="Ghana" | K="Zanzan" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.969, G=0.951, H=0.981
    L  =SUMIFS(I:I,C:C,C13596,B:B,B13596,E:E,"BCG")   <- as written in L13596  fmt #,##0
        values: L=881938.73
    I  EMPTY (no value, no formula)
[13597] A="GHA" | C:D="Ghana" | E="DTP1" | J="Ghana" | K="Zanzan" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.965, G=0.943, H=0.979
    L  =SUMIFS(I:I,C:C,C13597,B:B,B13597,E:E,"BCG")   <- as written in L13597  fmt #,##0
        values: L=884527.42
    I  EMPTY (no value, no formula)
[13783] A="GIN" | C:D="Guinea" | E="DTP1" | J="Guinea" | K="Ciudad de la Habana"
    B,F:H  entered values: B=2021, F=0.68, G=0.624, H=0.732
    L  =SUMIFS(I:I,C:C,C13783,B:B,B13783,E:E,"BCG")   <- as written in L13783  fmt #,##0
        values: L=566110.94
    I  EMPTY (no value, no formula)
[13784] A="GIN" | C:D="Guinea" | E="DTP1" | J="Guinea" | K="Ciudad de la Habana"
    B,F:H  entered values: B=2022, F=0.738, G=0.677, H=0.783
    L  =SUMIFS(I:I,C:C,C13784,B:B,B13784,E:E,"BCG")   <- as written in L13784  fmt #,##0
        values: L=586356.15
    I  EMPTY (no value, no formula)
[13785] A="GIN" | C:D="Guinea" | E="DTP1" | J="Guinea" | K="Ciudad de la Habana"
    B,F:H  entered values: B=2023, F=0.733, G=0.665, H=0.784
    L  =SUMIFS(I:I,C:C,C13785,B:B,B13785,E:E,"BCG")   <- as written in L13785  fmt #,##0
        values: L=607605.6
    I  EMPTY (no value, no formula)
[13786] A="GIN" | C:D="Guinea" | E="DTP1" | J="Guinea" | K="Ciudad de la Habana"
    B,F:H  entered values: B=2024, F=0.783, G=0.71, H=0.833
    L  =SUMIFS(I:I,C:C,C13786,B:B,B13786,E:E,"BCG")   <- as written in L13786  fmt #,##0
        values: L=632938.06
    I  EMPTY (no value, no formula)
[13787] A="GIN" | C:D="Guinea" | E="DTP1" | J="Guinea" | K="Ciudad de la Habana"
    B,F:H  entered values: B=2025, F=0.792, G=0.706, H=0.851
    L  =SUMIFS(I:I,C:C,C13787,B:B,B13787,E:E,"BCG")   <- as written in L13787  fmt #,##0
        values: L=657846.12
    I  EMPTY (no value, no formula)
[13843] A="GNB" | C:D="Guinea-Bissau" | E="DTP1" | J="Guinea-Bissau" | K="Granma"
    B,F:H  entered values: B=2021, F=0.955, G=0.935, H=0.97
    L  =SUMIFS(I:I,C:C,C13843,B:B,B13843,E:E,"BCG")   <- as written in L13843  fmt #,##0
        values: L=70362.32
    I  EMPTY (no value, no formula)
[13844] A="GNB" | C:D="Guinea-Bissau" | E="DTP1" | J="Guinea-Bissau" | K="Granma"
    B,F:H  entered values: B=2022, F=0.955, G=0.933, H=0.971
    L  =SUMIFS(I:I,C:C,C13844,B:B,B13844,E:E,"BCG")   <- as written in L13844  fmt #,##0
        values: L=70672.42
    I  EMPTY (no value, no formula)
[13845] A="GNB" | C:D="Guinea-Bissau" | E="DTP1" | J="Guinea-Bissau" | K="Granma"
    B,F:H  entered values: B=2023, F=0.959, G=0.936, H=0.975
    L  =SUMIFS(I:I,C:C,C13845,B:B,B13845,E:E,"BCG")   <- as written in L13845  fmt #,##0
        values: L=71046.18
    I  EMPTY (no value, no formula)
[13846] A="GNB" | C:D="Guinea-Bissau" | E="DTP1" | J="Guinea-Bissau" | K="Granma"
    B,F:H  entered values: B=2024, F=0.951, G=0.923, H=0.972
    L  =SUMIFS(I:I,C:C,C13846,B:B,B13846,E:E,"BCG")   <- as written in L13846  fmt #,##0
        values: L=71932.41
    I  EMPTY (no value, no formula)
[13847] A="GNB" | C:D="Guinea-Bissau" | E="DTP1" | J="Guinea-Bissau" | K="Granma"
    B,F:H  entered values: B=2025, F=0.953, G=0.921, H=0.974
    L  =SUMIFS(I:I,C:C,C13847,B:B,B13847,E:E,"BCG")   <- as written in L13847  fmt #,##0
        values: L=72856.2
    I  EMPTY (no value, no formula)
[14918] A="KEN" | C:D="Kenya" | E="DTP1" | J="Kenya" | K="Mongala" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.951, G=0.927, H=0.968
    L  =SUMIFS(I:I,C:C,C14918,B:B,B14918,E:E,"BCG")   <- as written in L14918  fmt #,##0
        values: L=1216236.67
    I  EMPTY (no value, no formula)
[14919] A="KEN" | C:D="Kenya" | E="DTP1" | J="Kenya" | K="Mongala" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.946, G=0.919, H=0.966
    L  =SUMIFS(I:I,C:C,C14919,B:B,B14919,E:E,"BCG")   <- as written in L14919  fmt #,##0
        values: L=1190385.7
    I  EMPTY (no value, no formula)
[14920] A="KEN" | C:D="Kenya" | E="DTP1" | J="Kenya" | K="Mongala" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.931, G=0.894, H=0.957
    L  =SUMIFS(I:I,C:C,C14920,B:B,B14920,E:E,"BCG")   <- as written in L14920  fmt #,##0
        values: L=1169529
    I  EMPTY (no value, no formula)
[14921] A="KEN" | C:D="Kenya" | E="DTP1" | J="Kenya" | K="Mongala" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.912, G=0.861, H=0.949
    L  =SUMIFS(I:I,C:C,C14921,B:B,B14921,E:E,"BCG")   <- as written in L14921  fmt #,##0
        values: L=1167990.49
    I  EMPTY (no value, no formula)
[14922] A="KEN" | C:D="Kenya" | E="DTP1" | J="Kenya" | K="Mongala" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.898, G=0.828, H=0.945
    L  =SUMIFS(I:I,C:C,C14922,B:B,B14922,E:E,"BCG")   <- as written in L14922  fmt #,##0
        values: L=1166583.75
    I  EMPTY (no value, no formula)
[15358] A="LBR" | C:D="Liberia" | E="DTP1" | J="Liberia" | K="Djibouti" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.847, G=0.761, H=0.904
    L  =SUMIFS(I:I,C:C,C15358,B:B,B15358,E:E,"BCG")   <- as written in L15358  fmt #,##0
        values: L=166463.85
    I  EMPTY (no value, no formula)
[15359] A="LBR" | C:D="Liberia" | E="DTP1" | J="Liberia" | K="Djibouti" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.918, G=0.86, H=0.953
    L  =SUMIFS(I:I,C:C,C15359,B:B,B15359,E:E,"BCG")   <- as written in L15359  fmt #,##0
        values: L=167222.04
    I  EMPTY (no value, no formula)
[15360] A="LBR" | C:D="Liberia" | E="DTP1" | J="Liberia" | K="Djibouti" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.918, G=0.853, H=0.956
    L  =SUMIFS(I:I,C:C,C15360,B:B,B15360,E:E,"BCG")   <- as written in L15360  fmt #,##0
        values: L=167387.66
    I  EMPTY (no value, no formula)
[15361] A="LBR" | C:D="Liberia" | E="DTP1" | J="Liberia" | K="Djibouti" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.91, G=0.832, H=0.955
    L  =SUMIFS(I:I,C:C,C15361,B:B,B15361,E:E,"BCG")   <- as written in L15361  fmt #,##0
        values: L=169285.04
    I  EMPTY (no value, no formula)
[15362] A="LBR" | C:D="Liberia" | E="DTP1" | J="Liberia" | K="Djibouti" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.913, G=0.827, H=0.96
    L  =SUMIFS(I:I,C:C,C15362,B:B,B15362,E:E,"BCG")   <- as written in L15362  fmt #,##0
        values: L=171438.47
    I  EMPTY (no value, no formula)
[15543] A="MWI" | C:D="Malawi" | E="DTP1" | J="Malawi" | K="Azua"
    B,F:H  entered values: B=2021, F=0.977, G=0.965, H=0.985
    L  =SUMIFS(I:I,C:C,C15543,B:B,B15543,E:E,"BCG")   <- as written in L15543  fmt #,##0
        values: L=599536.12
    I  EMPTY (no value, no formula)
[15544] A="MWI" | C:D="Malawi" | E="DTP1" | J="Malawi" | K="Azua"
    B,F:H  entered values: B=2022, F=0.956, G=0.931, H=0.973
    L  =SUMIFS(I:I,C:C,C15544,B:B,B15544,E:E,"BCG")   <- as written in L15544  fmt #,##0
        values: L=600364.9
    I  EMPTY (no value, no formula)
[15545] A="MWI" | C:D="Malawi" | E="DTP1" | J="Malawi" | K="Azua"
    B,F:H  entered values: B=2023, F=0.978, G=0.963, H=0.988
    L  =SUMIFS(I:I,C:C,C15545,B:B,B15545,E:E,"BCG")   <- as written in L15545  fmt #,##0
        values: L=602576.31
    I  EMPTY (no value, no formula)
[15546] A="MWI" | C:D="Malawi" | E="DTP1" | J="Malawi" | K="Azua"
    B,F:H  entered values: B=2024, F=0.978, G=0.962, H=0.988
    L  =SUMIFS(I:I,C:C,C15546,B:B,B15546,E:E,"BCG")   <- as written in L15546  fmt #,##0
        values: L=611820.66
    I  EMPTY (no value, no formula)
[15547] A="MWI" | C:D="Malawi" | E="DTP1" | J="Malawi" | K="Azua"
    B,F:H  entered values: B=2025, F=0.978, G=0.959, H=0.989
    L  =SUMIFS(I:I,C:C,C15547,B:B,B15547,E:E,"BCG")   <- as written in L15547  fmt #,##0
        values: L=620889.82
    I  EMPTY (no value, no formula)
[15673] A="MLI" | C:D="Mali" | E="DTP1" | J="Mali" | K="Distrito Nacional"
    B,F:H  entered values: B=2021, F=0.826, G=0.755, H=0.862
    L  =SUMIFS(I:I,C:C,C15673,B:B,B15673,E:E,"BCG")   <- as written in L15673  fmt #,##0
        values: L=957505.97
    I  EMPTY (no value, no formula)
[15674] A="MLI" | C:D="Mali" | E="DTP1" | J="Mali" | K="Distrito Nacional"
    B,F:H  entered values: B=2022, F=0.829, G=0.793, H=0.859
    L  =SUMIFS(I:I,C:C,C15674,B:B,B15674,E:E,"BCG")   <- as written in L15674  fmt #,##0
        values: L=978634.23
    I  EMPTY (no value, no formula)
[15675] A="MLI" | C:D="Mali" | E="DTP1" | J="Mali" | K="Distrito Nacional"
    B,F:H  entered values: B=2023, F=0.833, G=0.79, H=0.868
    L  =SUMIFS(I:I,C:C,C15675,B:B,B15675,E:E,"BCG")   <- as written in L15675  fmt #,##0
        values: L=999059.41
    I  EMPTY (no value, no formula)
[15676] A="MLI" | C:D="Mali" | E="DTP1" | J="Mali" | K="Distrito Nacional"
    B,F:H  entered values: B=2024, F=0.878, G=0.838, H=0.911
    L  =SUMIFS(I:I,C:C,C15676,B:B,B15676,E:E,"BCG")   <- as written in L15676  fmt #,##0
        values: L=1024076.81
    I  EMPTY (no value, no formula)
[15677] A="MLI" | C:D="Mali" | E="DTP1" | J="Mali" | K="Distrito Nacional"
    B,F:H  entered values: B=2025, F=0.915, G=0.879, H=0.944
    L  =SUMIFS(I:I,C:C,C15677,B:B,B15677,E:E,"BCG")   <- as written in L15677  fmt #,##0
        values: L=1048806.76
    I  EMPTY (no value, no formula)
[16388] A="MOZ" | C:D="Mozambique" | E="DTP1" | J="Mozambique" | K="San Cristóbal"
    B,F:H  entered values: B=2021, F=0.759, G=0.722, H=0.8
    L  =SUMIFS(I:I,C:C,C16388,B:B,B16388,E:E,"BCG")   <- as written in L16388  fmt #,##0
        values: L=1135612.3
    I  EMPTY (no value, no formula)
[16389] A="MOZ" | C:D="Mozambique" | E="DTP1" | J="Mozambique" | K="San Cristóbal"
    B,F:H  entered values: B=2022, F=0.78, G=0.735, H=0.819
    L  =SUMIFS(I:I,C:C,C16389,B:B,B16389,E:E,"BCG")   <- as written in L16389  fmt #,##0
        values: L=1149758.49
    I  EMPTY (no value, no formula)
[16390] A="MOZ" | C:D="Mozambique" | E="DTP1" | J="Mozambique" | K="San Cristóbal"
    B,F:H  entered values: B=2023, F=0.866, G=0.825, H=0.896
    L  =SUMIFS(I:I,C:C,C16390,B:B,B16390,E:E,"BCG")   <- as written in L16390  fmt #,##0
        values: L=1165579.37
    I  EMPTY (no value, no formula)
[16391] A="MOZ" | C:D="Mozambique" | E="DTP1" | J="Mozambique" | K="San Cristóbal"
    B,F:H  entered values: B=2024, F=0.978, G=0.968, H=0.985
    L  =SUMIFS(I:I,C:C,C16391,B:B,B16391,E:E,"BCG")   <- as written in L16391  fmt #,##0
        values: L=1189731.62
    I  EMPTY (no value, no formula)
[16392] A="MOZ" | C:D="Mozambique" | E="DTP1" | J="Mozambique" | K="San Cristóbal"
    B,F:H  entered values: B=2025, F=0.983, G=0.973, H=0.989
    L  =SUMIFS(I:I,C:C,C16392,B:B,B16392,E:E,"BCG")   <- as written in L16392  fmt #,##0
        values: L=1214628.09
    I  EMPTY (no value, no formula)
[16758] A="NER" | C:D="Niger" | E="DTP1" | J="Niger" | K="Cañar"
    B,F:H  entered values: B=2021, F=0.924, G=0.88, H=0.951
    L  =SUMIFS(I:I,C:C,C16758,B:B,B16758,E:E,"BCG")   <- as written in L16758  fmt #,##0
        values: L=1107365.33
    I  EMPTY (no value, no formula)
[16759] A="NER" | C:D="Niger" | E="DTP1" | J="Niger" | K="Cañar"
    B,F:H  entered values: B=2022, F=0.93, G=0.889, H=0.957
    L  =SUMIFS(I:I,C:C,C16759,B:B,B16759,E:E,"BCG")   <- as written in L16759  fmt #,##0
        values: L=1146632.36
    I  EMPTY (no value, no formula)
[16760] A="NER" | C:D="Niger" | E="DTP1" | J="Niger" | K="Cañar"
    B,F:H  entered values: B=2023, F=0.927, G=0.887, H=0.957
    L  =SUMIFS(I:I,C:C,C16760,B:B,B16760,E:E,"BCG")   <- as written in L16760  fmt #,##0
        values: L=1187663.99
    I  EMPTY (no value, no formula)
[16761] A="NER" | C:D="Niger" | E="DTP1" | J="Niger" | K="Cañar"
    B,F:H  entered values: B=2024, F=0.923, G=0.88, H=0.958
    L  =SUMIFS(I:I,C:C,C16761,B:B,B16761,E:E,"BCG")   <- as written in L16761  fmt #,##0
        values: L=1233896.04
    I  EMPTY (no value, no formula)
[16762] A="NER" | C:D="Niger" | E="DTP1" | J="Niger" | K="Cañar"
    B,F:H  entered values: B=2025, F=0.93, G=0.886, H=0.964
    L  =SUMIFS(I:I,C:C,C16762,B:B,B16762,E:E,"BCG")   <- as written in L16762  fmt #,##0
        values: L=1281767.53
    I  EMPTY (no value, no formula)
[16913] A="NGA" | C:D="Nigeria" | E="DTP1" | J="Nigeria" | K="Ecuador"
    B,F:H  entered values: B=2021, F=0.672, G=0.618, H=0.719
    L  =SUMIFS(I:I,C:C,C16913,B:B,B16913,E:E,"BCG")   <- as written in L16913  fmt #,##0
        values: L=7944839.74
    I  EMPTY (no value, no formula)
[16914] A="NGA" | C:D="Nigeria" | E="DTP1" | J="Nigeria" | K="Ecuador"
    B,F:H  entered values: B=2022, F=0.67, G=0.613, H=0.722
    L  =SUMIFS(I:I,C:C,C16914,B:B,B16914,E:E,"BCG")   <- as written in L16914  fmt #,##0
        values: L=7978229.28
    I  EMPTY (no value, no formula)
[16915] A="NGA" | C:D="Nigeria" | E="DTP1" | J="Nigeria" | K="Ecuador"
    B,F:H  entered values: B=2023, F=0.675, G=0.611, H=0.738
    L  =SUMIFS(I:I,C:C,C16915,B:B,B16915,E:E,"BCG")   <- as written in L16915  fmt #,##0
        values: L=8026616.36
    I  EMPTY (no value, no formula)
[16916] A="NGA" | C:D="Nigeria" | E="DTP1" | J="Nigeria" | K="Ecuador"
    B,F:H  entered values: B=2024, F=0.671, G=0.596, H=0.742
    L  =SUMIFS(I:I,C:C,C16916,B:B,B16916,E:E,"BCG")   <- as written in L16916  fmt #,##0
        values: L=8160523.89
    I  EMPTY (no value, no formula)
[16917] A="NGA" | C:D="Nigeria" | E="DTP1" | J="Nigeria" | K="Ecuador"
    B,F:H  entered values: B=2025, F=0.673, G=0.589, H=0.759
    L  =SUMIFS(I:I,C:C,C16917,B:B,B16917,E:E,"BCG")   <- as written in L16917  fmt #,##0
        values: L=8306029.26
    I  EMPTY (no value, no formula)
[18043] A="SEN" | C:D="Senegal" | E="DTP1" | J="Senegal" | K="Bur Sa`id"
    B,F:H  entered values: B=2021, F=0.9, G=0.867, H=0.926
    L  =SUMIFS(I:I,C:C,C18043,B:B,B18043,E:E,"BCG")   <- as written in L18043  fmt #,##0
        values: L=528232.49
    I  EMPTY (no value, no formula)
[18044] A="SEN" | C:D="Senegal" | E="DTP1" | J="Senegal" | K="Bur Sa`id"
    B,F:H  entered values: B=2022, F=0.907, G=0.874, H=0.933
    L  =SUMIFS(I:I,C:C,C18044,B:B,B18044,E:E,"BCG")   <- as written in L18044  fmt #,##0
        values: L=535892
    I  EMPTY (no value, no formula)
[18045] A="SEN" | C:D="Senegal" | E="DTP1" | J="Senegal" | K="Bur Sa`id"
    B,F:H  entered values: B=2023, F=0.904, G=0.864, H=0.935
    L  =SUMIFS(I:I,C:C,C18045,B:B,B18045,E:E,"BCG")   <- as written in L18045  fmt #,##0
        values: L=544303.35
    I  EMPTY (no value, no formula)
[18046] A="SEN" | C:D="Senegal" | E="DTP1" | J="Senegal" | K="Bur Sa`id"
    B,F:H  entered values: B=2024, F=0.952, G=0.926, H=0.97
    L  =SUMIFS(I:I,C:C,C18046,B:B,B18046,E:E,"BCG")   <- as written in L18046  fmt #,##0
        values: L=558028.19
    I  EMPTY (no value, no formula)
[18047] A="SEN" | C:D="Senegal" | E="DTP1" | J="Senegal" | K="Bur Sa`id"
    B,F:H  entered values: B=2025, F=0.949, G=0.916, H=0.97
    L  =SUMIFS(I:I,C:C,C18047,B:B,B18047,E:E,"BCG")   <- as written in L18047  fmt #,##0
        values: L=572422.47
    I  EMPTY (no value, no formula)
[18088] A="SLE" | C:D="Sierra Leone" | E="DTP1" | J="Sierra Leone" | K="Egypt"
    B,F:H  entered values: B=2021, F=0.925, G=0.883, H=0.954
    L  =SUMIFS(I:I,C:C,C18088,B:B,B18088,E:E,"BCG")   <- as written in L18088  fmt #,##0
        values: L=237713.09
    I  EMPTY (no value, no formula)
[18089] A="SLE" | C:D="Sierra Leone" | E="DTP1" | J="Sierra Leone" | K="Egypt"
    B,F:H  entered values: B=2022, F=0.899, G=0.838, H=0.941
    L  =SUMIFS(I:I,C:C,C18089,B:B,B18089,E:E,"BCG")   <- as written in L18089  fmt #,##0
        values: L=235861.11
    I  EMPTY (no value, no formula)
[18090] A="SLE" | C:D="Sierra Leone" | E="DTP1" | J="Sierra Leone" | K="Egypt"
    B,F:H  entered values: B=2023, F=0.969, G=0.945, H=0.983
    L  =SUMIFS(I:I,C:C,C18090,B:B,B18090,E:E,"BCG")   <- as written in L18090  fmt #,##0
        values: L=234189.87
    I  EMPTY (no value, no formula)
[18091] A="SLE" | C:D="Sierra Leone" | E="DTP1" | J="Sierra Leone" | K="Egypt"
    B,F:H  entered values: B=2024, F=0.973, G=0.952, H=0.987
    L  =SUMIFS(I:I,C:C,C18091,B:B,B18091,E:E,"BCG")   <- as written in L18091  fmt #,##0
        values: L=234286.75
    I  EMPTY (no value, no formula)
[18092] A="SLE" | C:D="Sierra Leone" | E="DTP1" | J="Sierra Leone" | K="Egypt"
    B,F:H  entered values: B=2025, F=0.976, G=0.953, H=0.989
    L  =SUMIFS(I:I,C:C,C18092,B:B,B18092,E:E,"BCG")   <- as written in L18092  fmt #,##0
        values: L=234196.2
    I  EMPTY (no value, no formula)
[18293] A="SSD" | C:D="South Sudan" | E="DTP1" | J="South Sudan" | K="Ahuachapán"
    B,F:H  entered values: B=2021, F=0.572, G=0.393, H=0.741
    L  =SUMIFS(I:I,C:C,C18293,B:B,B18293,E:E,"BCG")   <- as written in L18293  fmt #,##0
        values: L=297612.67
    I  EMPTY (no value, no formula)
[18294] A="SSD" | C:D="South Sudan" | E="DTP1" | J="South Sudan" | K="Ahuachapán"
    B,F:H  entered values: B=2022, F=0.584, G=0.387, H=0.755
    L  =SUMIFS(I:I,C:C,C18294,B:B,B18294,E:E,"BCG")   <- as written in L18294  fmt #,##0
        values: L=298258.66
    I  EMPTY (no value, no formula)
[18295] A="SSD" | C:D="South Sudan" | E="DTP1" | J="South Sudan" | K="Ahuachapán"
    B,F:H  entered values: B=2023, F=0.577, G=0.362, H=0.782
    L  =SUMIFS(I:I,C:C,C18295,B:B,B18295,E:E,"BCG")   <- as written in L18295  fmt #,##0
        values: L=298738.49
    I  EMPTY (no value, no formula)
[18296] A="SSD" | C:D="South Sudan" | E="DTP1" | J="South Sudan" | K="Ahuachapán"
    B,F:H  entered values: B=2024, F=0.541, G=0.314, H=0.767
    L  =SUMIFS(I:I,C:C,C18296,B:B,B18296,E:E,"BCG")   <- as written in L18296  fmt #,##0
        values: L=306610.48
    I  EMPTY (no value, no formula)
[18297] A="SSD" | C:D="South Sudan" | E="DTP1" | J="South Sudan" | K="Ahuachapán"
    B,F:H  entered values: B=2025, F=0.539, G=0.294, H=0.769
    L  =SUMIFS(I:I,C:C,C18297,B:B,B18297,E:E,"BCG")   <- as written in L18297  fmt #,##0
        values: L=316876.91
    I  EMPTY (no value, no formula)
[18453] A="SDN" | C:D="Sudan" | E="DTP1" | J="Sudan" | K="La Libertad"
    B,F:H  entered values: B=2021, F=0.803, G=0.775, H=0.828
    L  =SUMIFS(I:I,C:C,C18453,B:B,B18453,E:E,"BCG")   <- as written in L18453  fmt #,##0
        values: L=1030564.97
    I  EMPTY (no value, no formula)
[18454] A="SDN" | C:D="Sudan" | E="DTP1" | J="Sudan" | K="La Libertad"
    B,F:H  entered values: B=2022, F=0.818, G=0.793, H=0.843
    L  =SUMIFS(I:I,C:C,C18454,B:B,B18454,E:E,"BCG")   <- as written in L18454  fmt #,##0
        values: L=1015074.48
    I  EMPTY (no value, no formula)
[18455] A="SDN" | C:D="Sudan" | E="DTP1" | J="Sudan" | K="La Libertad"
    B,F:H  entered values: B=2023, F=0.442, G=0.392, H=0.492
    L  =SUMIFS(I:I,C:C,C18455,B:B,B18455,E:E,"BCG")   <- as written in L18455  fmt #,##0
        values: L=1003088.99
    I  EMPTY (no value, no formula)
[18456] A="SDN" | C:D="Sudan" | E="DTP1" | J="Sudan" | K="La Libertad"
    B,F:H  entered values: B=2024, F=0.416, G=0.355, H=0.481
    L  =SUMIFS(I:I,C:C,C18456,B:B,B18456,E:E,"BCG")   <- as written in L18456  fmt #,##0
        values: L=986223.14
    I  EMPTY (no value, no formula)
[18457] A="SDN" | C:D="Sudan" | E="DTP1" | J="Sudan" | K="La Libertad"
    B,F:H  entered values: B=2025, F=0.72, G=0.65, H=0.778
    L  =SUMIFS(I:I,C:C,C18457,B:B,B18457,E:E,"BCG")   <- as written in L18457  fmt #,##0
        values: L=952506.29
    I  EMPTY (no value, no formula)
[19308] A="TGO" | C:D="Togo" | E="DTP1" | J="Togo" | K="Addis Ababa" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.933, G=0.901, H=0.956
    L  =SUMIFS(I:I,C:C,C19308,B:B,B19308,E:E,"BCG")   <- as written in L19308  fmt #,##0
        values: L=232041.4
    I  EMPTY (no value, no formula)
[19309] A="TGO" | C:D="Togo" | E="DTP1" | J="Togo" | K="Addis Ababa" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.94, G=0.906, H=0.964
    L  =SUMIFS(I:I,C:C,C19309,B:B,B19309,E:E,"BCG")   <- as written in L19309  fmt #,##0
        values: L=228735.17
    I  EMPTY (no value, no formula)
[19310] A="TGO" | C:D="Togo" | E="DTP1" | J="Togo" | K="Addis Ababa" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.961, G=0.936, H=0.978
    L  =SUMIFS(I:I,C:C,C19310,B:B,B19310,E:E,"BCG")   <- as written in L19310  fmt #,##0
        values: L=226132.15
    I  EMPTY (no value, no formula)
[19311] A="TGO" | C:D="Togo" | E="DTP1" | J="Togo" | K="Addis Ababa" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.966, G=0.942, H=0.983
    L  =SUMIFS(I:I,C:C,C19311,B:B,B19311,E:E,"BCG")   <- as written in L19311  fmt #,##0
        values: L=226359.24
    I  EMPTY (no value, no formula)
[19312] A="TGO" | C:D="Togo" | E="DTP1" | J="Togo" | K="Addis Ababa" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.971, G=0.945, H=0.986
    L  =SUMIFS(I:I,C:C,C19312,B:B,B19312,E:E,"BCG")   <- as written in L19312  fmt #,##0
        values: L=227030.25
    I  EMPTY (no value, no formula)
[20198] A="UGA" | C:D="Uganda" | E="DTP1" | J="Uganda" | K="Lower River" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.944, G=0.928, H=0.958
    L  =SUMIFS(I:I,C:C,C20198,B:B,B20198,E:E,"BCG")   <- as written in L20198  fmt #,##0
        values: L=1616524.19
    I  EMPTY (no value, no formula)
[20199] A="UGA" | C:D="Uganda" | E="DTP1" | J="Uganda" | K="Lower River" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.907, G=0.88, H=0.93
    L  =SUMIFS(I:I,C:C,C20199,B:B,B20199,E:E,"BCG")   <- as written in L20199  fmt #,##0
        values: L=1631296.62
    I  EMPTY (no value, no formula)
[20200] A="UGA" | C:D="Uganda" | E="DTP1" | J="Uganda" | K="Lower River" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.922, G=0.897, H=0.943
    L  =SUMIFS(I:I,C:C,C20200,B:B,B20200,E:E,"BCG")   <- as written in L20200  fmt #,##0
        values: L=1647780.69
    I  EMPTY (no value, no formula)
[20201] A="UGA" | C:D="Uganda" | E="DTP1" | J="Uganda" | K="Lower River" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.952, G=0.934, H=0.965
    L  =SUMIFS(I:I,C:C,C20201,B:B,B20201,E:E,"BCG")   <- as written in L20201  fmt #,##0
        values: L=1679061.51
    I  EMPTY (no value, no formula)
[20202] A="UGA" | C:D="Uganda" | E="DTP1" | J="Uganda" | K="Lower River" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.947, G=0.924, H=0.964
    L  =SUMIFS(I:I,C:C,C20202,B:B,B20202,E:E,"BCG")   <- as written in L20202  fmt #,##0
        values: L=1709867.88
    I  EMPTY (no value, no formula)
[20948] A="ZMB" | C:D="Zambia" | E="DTP1" | J="Zambia" | K="Alta Verapaz"
    B,F:H  entered values: B=2021, F=0.973, G=0.958, H=0.983
    L  =SUMIFS(I:I,C:C,C20948,B:B,B20948,E:E,"BCG")   <- as written in L20948  fmt #,##0
        values: L=633901.8
    I  EMPTY (no value, no formula)
[20949] A="ZMB" | C:D="Zambia" | E="DTP1" | J="Zambia" | K="Alta Verapaz"
    B,F:H  entered values: B=2022, F=0.97, G=0.952, H=0.983
    L  =SUMIFS(I:I,C:C,C20949,B:B,B20949,E:E,"BCG")   <- as written in L20949  fmt #,##0
        values: L=634592.81
    I  EMPTY (no value, no formula)
[20950] A="ZMB" | C:D="Zambia" | E="DTP1" | J="Zambia" | K="Alta Verapaz"
    B,F:H  entered values: B=2023, F=0.968, G=0.944, H=0.982
    L  =SUMIFS(I:I,C:C,C20950,B:B,B20950,E:E,"BCG")   <- as written in L20950  fmt #,##0
        values: L=636730.26
    I  EMPTY (no value, no formula)
[20951] A="ZMB" | C:D="Zambia" | E="DTP1" | J="Zambia" | K="Alta Verapaz"
    B,F:H  entered values: B=2024, F=0.968, G=0.943, H=0.984
    L  =SUMIFS(I:I,C:C,C20951,B:B,B20951,E:E,"BCG")   <- as written in L20951  fmt #,##0
        values: L=647268.25
    I  EMPTY (no value, no formula)
[20952] A="ZMB" | C:D="Zambia" | E="DTP1" | J="Zambia" | K="Alta Verapaz"
    B,F:H  entered values: B=2025, F=0.972, G=0.947, H=0.987
    L  =SUMIFS(I:I,C:C,C20952,B:B,B20952,E:E,"BCG")   <- as written in L20952  fmt #,##0
        values: L=658721.02
    I  EMPTY (no value, no formula)
[21443] A="AGO" | C:D="Angola" | E="DTP3" | J="Angola" | K="Quiché"
    B,F:H  entered values: B=2021, F=0.423, G=0.388, H=0.459
    L  =SUMIFS(I:I,C:C,C21443,B:B,B21443,E:E,"BCG")   <- as written in L21443  fmt #,##0
        values: L=1186276.74
    I  EMPTY (no value, no formula)
[21444] A="AGO" | C:D="Angola" | E="DTP3" | J="Angola" | K="Quiché"
    B,F:H  entered values: B=2022, F=0.423, G=0.389, H=0.461
    L  =SUMIFS(I:I,C:C,C21444,B:B,B21444,E:E,"BCG")   <- as written in L21444  fmt #,##0
        values: L=1208643.25
    I  EMPTY (no value, no formula)
[21445] A="AGO" | C:D="Angola" | E="DTP3" | J="Angola" | K="Quiché"
    B,F:H  entered values: B=2023, F=0.462, G=0.417, H=0.506
    L  =SUMIFS(I:I,C:C,C21445,B:B,B21445,E:E,"BCG")   <- as written in L21445  fmt #,##0
        values: L=1233023.87
    I  EMPTY (no value, no formula)
[21446] A="AGO" | C:D="Angola" | E="DTP3" | J="Angola" | K="Quiché"
    B,F:H  entered values: B=2024, F=0.482, G=0.429, H=0.531
    L  =SUMIFS(I:I,C:C,C21446,B:B,B21446,E:E,"BCG")   <- as written in L21446  fmt #,##0
        values: L=1267934.22
    I  EMPTY (no value, no formula)
[21447] A="AGO" | C:D="Angola" | E="DTP3" | J="Angola" | K="Quiché"
    B,F:H  entered values: B=2025, F=0.482, G=0.418, H=0.54
    L  =SUMIFS(I:I,C:C,C21447,B:B,B21447,E:E,"BCG")   <- as written in L21447  fmt #,##0
        values: L=1304705.21
    I  EMPTY (no value, no formula)
[21793] A="BEN" | C:D="Benin" | E="DTP3" | J="Benin" | K="Faranah" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.663, G=0.628, H=0.697
    L  =SUMIFS(I:I,C:C,C21793,B:B,B21793,E:E,"BCG")   <- as written in L21793  fmt #,##0
        values: L=481467.21
    I  EMPTY (no value, no formula)
[21794] A="BEN" | C:D="Benin" | E="DTP3" | J="Benin" | K="Faranah" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.661, G=0.625, H=0.694
    L  =SUMIFS(I:I,C:C,C21794,B:B,B21794,E:E,"BCG")   <- as written in L21794  fmt #,##0
        values: L=487418.12
    I  EMPTY (no value, no formula)
[21795] A="BEN" | C:D="Benin" | E="DTP3" | J="Benin" | K="Faranah" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.653, G=0.609, H=0.688
    L  =SUMIFS(I:I,C:C,C21795,B:B,B21795,E:E,"BCG")   <- as written in L21795  fmt #,##0
        values: L=494046.97
    I  EMPTY (no value, no formula)
[21796] A="BEN" | C:D="Benin" | E="DTP3" | J="Benin" | K="Faranah" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.641, G=0.587, H=0.687
    L  =SUMIFS(I:I,C:C,C21796,B:B,B21796,E:E,"BCG")   <- as written in L21796  fmt #,##0
        values: L=504603.54
    I  EMPTY (no value, no formula)
[21797] A="BEN" | C:D="Benin" | E="DTP3" | J="Benin" | K="Faranah" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.646, G=0.572, H=0.706
    L  =SUMIFS(I:I,C:C,C21797,B:B,B21797,E:E,"BCG")   <- as written in L21797  fmt #,##0
        values: L=515414.91
    I  EMPTY (no value, no formula)
[22028] A="BFA" | C:D="Burkina Faso" | E="DTP3" | J="Burkina Faso" | K="Biombo" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.885, G=0.848, H=0.913
    L  =SUMIFS(I:I,C:C,C22028,B:B,B22028,E:E,"BCG")   <- as written in L22028  fmt #,##0
        values: L=920759.47
    I  EMPTY (no value, no formula)
[22029] A="BFA" | C:D="Burkina Faso" | E="DTP3" | J="Burkina Faso" | K="Biombo" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.867, G=0.802, H=0.912
    L  =SUMIFS(I:I,C:C,C22029,B:B,B22029,E:E,"BCG")   <- as written in L22029  fmt #,##0
        values: L=943402.15
    I  EMPTY (no value, no formula)
[22030] A="BFA" | C:D="Burkina Faso" | E="DTP3" | J="Burkina Faso" | K="Biombo" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.852, G=0.793, H=0.897
    L  =SUMIFS(I:I,C:C,C22030,B:B,B22030,E:E,"BCG")   <- as written in L22030  fmt #,##0
        values: L=967051.35
    I  EMPTY (no value, no formula)
[22031] A="BFA" | C:D="Burkina Faso" | E="DTP3" | J="Burkina Faso" | K="Biombo" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.857, G=0.794, H=0.907
    L  =SUMIFS(I:I,C:C,C22031,B:B,B22031,E:E,"BCG")   <- as written in L22031  fmt #,##0
        values: L=994495.08
    I  EMPTY (no value, no formula)
[22032] A="BFA" | C:D="Burkina Faso" | E="DTP3" | J="Burkina Faso" | K="Biombo" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.876, G=0.814, H=0.923
    L  =SUMIFS(I:I,C:C,C22032,B:B,B22032,E:E,"BCG")   <- as written in L22032  fmt #,##0
        values: L=1022077.52
    I  EMPTY (no value, no formula)
[22108] A="BDI" | C:D="Burundi" | E="DTP3" | J="Burundi" | K="Cacheu" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.876, G=0.849, H=0.902
    L  =SUMIFS(I:I,C:C,C22108,B:B,B22108,E:E,"BCG")   <- as written in L22108  fmt #,##0
        values: L=415905.56
    I  EMPTY (no value, no formula)
[22109] A="BDI" | C:D="Burundi" | E="DTP3" | J="Burundi" | K="Cacheu" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.86, G=0.833, H=0.888
    L  =SUMIFS(I:I,C:C,C22109,B:B,B22109,E:E,"BCG")   <- as written in L22109  fmt #,##0
        values: L=418229.45
    I  EMPTY (no value, no formula)
[22110] A="BDI" | C:D="Burundi" | E="DTP3" | J="Burundi" | K="Cacheu" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.833, G=0.802, H=0.864
    L  =SUMIFS(I:I,C:C,C22110,B:B,B22110,E:E,"BCG")   <- as written in L22110  fmt #,##0
        values: L=420910.16
    I  EMPTY (no value, no formula)
[22111] A="BDI" | C:D="Burundi" | E="DTP3" | J="Burundi" | K="Cacheu" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.843, G=0.805, H=0.876
    L  =SUMIFS(I:I,C:C,C22111,B:B,B22111,E:E,"BCG")   <- as written in L22111  fmt #,##0
        values: L=425019.21
    I  EMPTY (no value, no formula)
[22112] A="BDI" | C:D="Burundi" | E="DTP3" | J="Burundi" | K="Cacheu" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.834, G=0.783, H=0.874
    L  =SUMIFS(I:I,C:C,C22112,B:B,B22112,E:E,"BCG")   <- as written in L22112  fmt #,##0
        values: L=429762.52
    I  EMPTY (no value, no formula)
[22318] A="CMR" | C:D="Cameroon" | E="DTP3" | J="Cameroon" | K="Barima/Waini (Region n1)"
    B,F:H  entered values: B=2021, F=0.634, G=0.586, H=0.675
    L  =SUMIFS(I:I,C:C,C22318,B:B,B22318,E:E,"BCG")   <- as written in L22318  fmt #,##0
        values: L=1042819.99
    I  EMPTY (no value, no formula)
[22319] A="CMR" | C:D="Cameroon" | E="DTP3" | J="Cameroon" | K="Barima/Waini (Region n1)"
    B,F:H  entered values: B=2022, F=0.632, G=0.576, H=0.677
    L  =SUMIFS(I:I,C:C,C22319,B:B,B22319,E:E,"BCG")   <- as written in L22319  fmt #,##0
        values: L=1048791.28
    I  EMPTY (no value, no formula)
[22320] A="CMR" | C:D="Cameroon" | E="DTP3" | J="Cameroon" | K="Barima/Waini (Region n1)"
    B,F:H  entered values: B=2023, F=0.663, G=0.607, H=0.717
    L  =SUMIFS(I:I,C:C,C22320,B:B,B22320,E:E,"BCG")   <- as written in L22320  fmt #,##0
        values: L=1055613.13
    I  EMPTY (no value, no formula)
[22321] A="CMR" | C:D="Cameroon" | E="DTP3" | J="Cameroon" | K="Barima/Waini (Region n1)"
    B,F:H  entered values: B=2024, F=0.671, G=0.612, H=0.735
    L  =SUMIFS(I:I,C:C,C22321,B:B,B22321,E:E,"BCG")   <- as written in L22321  fmt #,##0
        values: L=1071439.45
    I  EMPTY (no value, no formula)
[22322] A="CMR" | C:D="Cameroon" | E="DTP3" | J="Cameroon" | K="Barima/Waini (Region n1)"
    B,F:H  entered values: B=2025, F=0.715, G=0.647, H=0.786
    L  =SUMIFS(I:I,C:C,C22322,B:B,B22322,E:E,"BCG")   <- as written in L22322  fmt #,##0
        values: L=1088151.8
    I  EMPTY (no value, no formula)
[22503] A="CAF" | C:D="Central African Republic" | E="DTP3" | J="Central African Republic" | K="Guyana"
    B,F:H  entered values: B=2021, F=0.331, G=0.3, H=0.37
    L  =SUMIFS(I:I,C:C,C22503,B:B,B22503,E:E,"BCG")   <- as written in L22503  fmt #,##0
        values: L=250984.74
    I  EMPTY (no value, no formula)
[22504] A="CAF" | C:D="Central African Republic" | E="DTP3" | J="Central African Republic" | K="Guyana"
    B,F:H  entered values: B=2022, F=0.371, G=0.337, H=0.409
    L  =SUMIFS(I:I,C:C,C22504,B:B,B22504,E:E,"BCG")   <- as written in L22504  fmt #,##0
        values: L=253778.67
    I  EMPTY (no value, no formula)
[22505] A="CAF" | C:D="Central African Republic" | E="DTP3" | J="Central African Republic" | K="Guyana"
    B,F:H  entered values: B=2023, F=0.423, G=0.388, H=0.465
    L  =SUMIFS(I:I,C:C,C22505,B:B,B22505,E:E,"BCG")   <- as written in L22505  fmt #,##0
        values: L=257523.15
    I  EMPTY (no value, no formula)
[22506] A="CAF" | C:D="Central African Republic" | E="DTP3" | J="Central African Republic" | K="Guyana"
    B,F:H  entered values: B=2024, F=0.425, G=0.384, H=0.472
    L  =SUMIFS(I:I,C:C,C22506,B:B,B22506,E:E,"BCG")   <- as written in L22506  fmt #,##0
        values: L=266417.28
    I  EMPTY (no value, no formula)
[22507] A="CAF" | C:D="Central African Republic" | E="DTP3" | J="Central African Republic" | K="Guyana"
    B,F:H  entered values: B=2025, F=0.423, G=0.367, H=0.478
    L  =SUMIFS(I:I,C:C,C22507,B:B,B22507,E:E,"BCG")   <- as written in L22507  fmt #,##0
        values: L=277338.26
    I  EMPTY (no value, no formula)
[22593] A="TCD" | C:D="Chad" | E="DTP3" | J="Chad" | K="Pomeroon/Supenaam (Region n2)"
    B,F:H  entered values: B=2021, F=0.55, G=0.515, H=0.577
    L  =SUMIFS(I:I,C:C,C22593,B:B,B22593,E:E,"BCG")   <- as written in L22593  fmt #,##0
        values: L=817785.96
    I  EMPTY (no value, no formula)
[22594] A="TCD" | C:D="Chad" | E="DTP3" | J="Chad" | K="Pomeroon/Supenaam (Region n2)"
    B,F:H  entered values: B=2022, F=0.595, G=0.566, H=0.623
    L  =SUMIFS(I:I,C:C,C22594,B:B,B22594,E:E,"BCG")   <- as written in L22594  fmt #,##0
        values: L=847040.12
    I  EMPTY (no value, no formula)
[22595] A="TCD" | C:D="Chad" | E="DTP3" | J="Chad" | K="Pomeroon/Supenaam (Region n2)"
    B,F:H  entered values: B=2023, F=0.652, G=0.628, H=0.676
    L  =SUMIFS(I:I,C:C,C22595,B:B,B22595,E:E,"BCG")   <- as written in L22595  fmt #,##0
        values: L=877210.61
    I  EMPTY (no value, no formula)
[22596] A="TCD" | C:D="Chad" | E="DTP3" | J="Chad" | K="Pomeroon/Supenaam (Region n2)"
    B,F:H  entered values: B=2024, F=0.656, G=0.63, H=0.682
    L  =SUMIFS(I:I,C:C,C22596,B:B,B22596,E:E,"BCG")   <- as written in L22596  fmt #,##0
        values: L=910133.39
    I  EMPTY (no value, no formula)
[22597] A="TCD" | C:D="Chad" | E="DTP3" | J="Chad" | K="Pomeroon/Supenaam (Region n2)"
    B,F:H  entered values: B=2025, F=0.675, G=0.644, H=0.704
    L  =SUMIFS(I:I,C:C,C22597,B:B,B22597,E:E,"BCG")   <- as written in L22597  fmt #,##0
        values: L=944400.25
    I  EMPTY (no value, no formula)
[23018] A="CIV" | C:D="Cote d'Ivoire" | E="DTP3" | J="Côte d'Ivoire" | K="Sud" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.611, G=0.583, H=0.644
    L  =SUMIFS(I:I,C:C,C23018,B:B,B23018,E:E,"BCG")   <- as written in L23018  fmt #,##0
        values: L=1025199.11
    I  EMPTY (no value, no formula)
[23019] A="CIV" | C:D="Cote d'Ivoire" | E="DTP3" | J="Côte d'Ivoire" | K="Sud" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.603, G=0.573, H=0.636
    L  =SUMIFS(I:I,C:C,C23019,B:B,B23019,E:E,"BCG")   <- as written in L23019  fmt #,##0
        values: L=1053933.19
    I  EMPTY (no value, no formula)
[23020] A="CIV" | C:D="Cote d'Ivoire" | E="DTP3" | J="Côte d'Ivoire" | K="Sud" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.615, G=0.583, H=0.646
    L  =SUMIFS(I:I,C:C,C23020,B:B,B23020,E:E,"BCG")   <- as written in L23020  fmt #,##0
        values: L=1084072.77
    I  EMPTY (no value, no formula)
[23021] A="CIV" | C:D="Cote d'Ivoire" | E="DTP3" | J="Côte d'Ivoire" | K="Sud" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.617, G=0.582, H=0.654
    L  =SUMIFS(I:I,C:C,C23021,B:B,B23021,E:E,"BCG")   <- as written in L23021  fmt #,##0
        values: L=1121951.41
    I  EMPTY (no value, no formula)
[23022] A="CIV" | C:D="Cote d'Ivoire" | E="DTP3" | J="Côte d'Ivoire" | K="Sud" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.626, G=0.578, H=0.671
    L  =SUMIFS(I:I,C:C,C23022,B:B,B23022,E:E,"BCG")   <- as written in L23022  fmt #,##0
        values: L=1159503.87
    I  EMPTY (no value, no formula)
[23188] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP3" | J="Democratic Republic of the Congo" | K="Choluteca"
    B,F:H  entered values: B=2021, F=0.568, G=0.546, H=0.592
    L  =SUMIFS(I:I,C:C,C23188,B:B,B23188,E:E,"BCG")   <- as written in L23188  fmt #,##0
        values: L=3141248.35
    I  EMPTY (no value, no formula)
[23189] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP3" | J="Democratic Republic of the Congo" | K="Choluteca"
    B,F:H  entered values: B=2022, F=0.563, G=0.538, H=0.589
    L  =SUMIFS(I:I,C:C,C23189,B:B,B23189,E:E,"BCG")   <- as written in L23189  fmt #,##0
        values: L=3149923.81
    I  EMPTY (no value, no formula)
[23190] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP3" | J="Democratic Republic of the Congo" | K="Choluteca"
    B,F:H  entered values: B=2023, F=0.548, G=0.513, H=0.585
    L  =SUMIFS(I:I,C:C,C23190,B:B,B23190,E:E,"BCG")   <- as written in L23190  fmt #,##0
        values: L=3163149.36
    I  EMPTY (no value, no formula)
[23191] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP3" | J="Democratic Republic of the Congo" | K="Choluteca"
    B,F:H  entered values: B=2024, F=0.599, G=0.55, H=0.649
    L  =SUMIFS(I:I,C:C,C23191,B:B,B23191,E:E,"BCG")   <- as written in L23191  fmt #,##0
        values: L=3208300.2
    I  EMPTY (no value, no formula)
[23192] A="COD" | C:D="Democratic Republic of the Congo" | E="DTP3" | J="Democratic Republic of the Congo" | K="Choluteca"
    B,F:H  entered values: B=2025, F=0.586, G=0.517, H=0.654
    L  =SUMIFS(I:I,C:C,C23192,B:B,B23192,E:E,"BCG")   <- as written in L23192  fmt #,##0
        values: L=3255698.3
    I  EMPTY (no value, no formula)
[23978] A="ETH" | C:D="Ethiopia" | E="DTP3" | J="Ethiopia" | K="Bihar"
    B,F:H  entered values: B=2021, F=0.648, G=0.598, H=0.695
    L  =SUMIFS(I:I,C:C,C23978,B:B,B23978,E:E,"BCG")   <- as written in L23978  fmt #,##0
        values: L=3331589.03
    I  EMPTY (no value, no formula)
[23979] A="ETH" | C:D="Ethiopia" | E="DTP3" | J="Ethiopia" | K="Bihar"
    B,F:H  entered values: B=2022, F=0.671, G=0.613, H=0.724
    L  =SUMIFS(I:I,C:C,C23979,B:B,B23979,E:E,"BCG")   <- as written in L23979  fmt #,##0
        values: L=3361579.03
    I  EMPTY (no value, no formula)
[23980] A="ETH" | C:D="Ethiopia" | E="DTP3" | J="Ethiopia" | K="Bihar"
    B,F:H  entered values: B=2023, F=0.707, G=0.647, H=0.765
    L  =SUMIFS(I:I,C:C,C23980,B:B,B23980,E:E,"BCG")   <- as written in L23980  fmt #,##0
        values: L=3397956.72
    I  EMPTY (no value, no formula)
[23981] A="ETH" | C:D="Ethiopia" | E="DTP3" | J="Ethiopia" | K="Bihar"
    B,F:H  entered values: B=2024, F=0.709, G=0.644, H=0.781
    L  =SUMIFS(I:I,C:C,C23981,B:B,B23981,E:E,"BCG")   <- as written in L23981  fmt #,##0
        values: L=3459494.09
    I  EMPTY (no value, no formula)
[23982] A="ETH" | C:D="Ethiopia" | E="DTP3" | J="Ethiopia" | K="Bihar"
    B,F:H  entered values: B=2025, F=0.742, G=0.677, H=0.817
    L  =SUMIFS(I:I,C:C,C23982,B:B,B23982,E:E,"BCG")   <- as written in L23982  fmt #,##0
        values: L=3518143.28
    I  EMPTY (no value, no formula)
[24093] A="GMB" | C:D="Gambia" | E="DTP3" | J="Gambia" | K="Gujarat"
    B,F:H  entered values: B=2021, F=0.803, G=0.761, H=0.84
    L  =SUMIFS(I:I,C:C,C24093,B:B,B24093,E:E,"BCG")   <- as written in L24093  fmt #,##0
        values: L=74127.69
    I  EMPTY (no value, no formula)
[24094] A="GMB" | C:D="Gambia" | E="DTP3" | J="Gambia" | K="Gujarat"
    B,F:H  entered values: B=2022, F=0.802, G=0.754, H=0.843
    L  =SUMIFS(I:I,C:C,C24094,B:B,B24094,E:E,"BCG")   <- as written in L24094  fmt #,##0
        values: L=74413.64
    I  EMPTY (no value, no formula)
[24095] A="GMB" | C:D="Gambia" | E="DTP3" | J="Gambia" | K="Gujarat"
    B,F:H  entered values: B=2023, F=0.826, G=0.785, H=0.865
    L  =SUMIFS(I:I,C:C,C24095,B:B,B24095,E:E,"BCG")   <- as written in L24095  fmt #,##0
        values: L=74871.91
    I  EMPTY (no value, no formula)
[24096] A="GMB" | C:D="Gambia" | E="DTP3" | J="Gambia" | K="Gujarat"
    B,F:H  entered values: B=2024, F=0.828, G=0.786, H=0.862
    L  =SUMIFS(I:I,C:C,C24096,B:B,B24096,E:E,"BCG")   <- as written in L24096  fmt #,##0
        values: L=76079.09
    I  EMPTY (no value, no formula)
[24097] A="GMB" | C:D="Gambia" | E="DTP3" | J="Gambia" | K="Gujarat"
    B,F:H  entered values: B=2025, F=0.82, G=0.776, H=0.856
    L  =SUMIFS(I:I,C:C,C24097,B:B,B24097,E:E,"BCG")   <- as written in L24097  fmt #,##0
        values: L=77303.98
    I  EMPTY (no value, no formula)
[24153] A="GHA" | C:D="Ghana" | E="DTP3" | J="Ghana" | K="Himachal Pradesh"
    B,F:H  entered values: B=2021, F=0.898, G=0.87, H=0.922
    L  =SUMIFS(I:I,C:C,C24153,B:B,B24153,E:E,"BCG")   <- as written in L24153  fmt #,##0
        values: L=890289.54
    I  EMPTY (no value, no formula)
[24154] A="GHA" | C:D="Ghana" | E="DTP3" | J="Ghana" | K="Himachal Pradesh"
    B,F:H  entered values: B=2022, F=0.928, G=0.906, H=0.947
    L  =SUMIFS(I:I,C:C,C24154,B:B,B24154,E:E,"BCG")   <- as written in L24154  fmt #,##0
        values: L=883552.38
    I  EMPTY (no value, no formula)
[24155] A="GHA" | C:D="Ghana" | E="DTP3" | J="Ghana" | K="Himachal Pradesh"
    B,F:H  entered values: B=2023, F=0.936, G=0.914, H=0.954
    L  =SUMIFS(I:I,C:C,C24155,B:B,B24155,E:E,"BCG")   <- as written in L24155  fmt #,##0
        values: L=878910.91
    I  EMPTY (no value, no formula)
[24156] A="GHA" | C:D="Ghana" | E="DTP3" | J="Ghana" | K="Himachal Pradesh"
    B,F:H  entered values: B=2024, F=0.942, G=0.92, H=0.96
    L  =SUMIFS(I:I,C:C,C24156,B:B,B24156,E:E,"BCG")   <- as written in L24156  fmt #,##0
        values: L=881938.73
    I  EMPTY (no value, no formula)
[24157] A="GHA" | C:D="Ghana" | E="DTP3" | J="Ghana" | K="Himachal Pradesh"
    B,F:H  entered values: B=2025, F=0.939, G=0.911, H=0.96
    L  =SUMIFS(I:I,C:C,C24157,B:B,B24157,E:E,"BCG")   <- as written in L24157  fmt #,##0
        values: L=884527.42
    I  EMPTY (no value, no formula)
[24343] A="GIN" | C:D="Guinea" | E="DTP3" | J="Guinea" | K="Kerala"
    B,F:H  entered values: B=2021, F=0.466, G=0.413, H=0.517
    L  =SUMIFS(I:I,C:C,C24343,B:B,B24343,E:E,"BCG")   <- as written in L24343  fmt #,##0
        values: L=566110.94
    I  EMPTY (no value, no formula)
[24344] A="GIN" | C:D="Guinea" | E="DTP3" | J="Guinea" | K="Kerala"
    B,F:H  entered values: B=2022, F=0.485, G=0.433, H=0.536
    L  =SUMIFS(I:I,C:C,C24344,B:B,B24344,E:E,"BCG")   <- as written in L24344  fmt #,##0
        values: L=586356.15
    I  EMPTY (no value, no formula)
[24345] A="GIN" | C:D="Guinea" | E="DTP3" | J="Guinea" | K="Kerala"
    B,F:H  entered values: B=2023, F=0.502, G=0.437, H=0.555
    L  =SUMIFS(I:I,C:C,C24345,B:B,B24345,E:E,"BCG")   <- as written in L24345  fmt #,##0
        values: L=607605.6
    I  EMPTY (no value, no formula)
[24346] A="GIN" | C:D="Guinea" | E="DTP3" | J="Guinea" | K="Kerala"
    B,F:H  entered values: B=2024, F=0.547, G=0.48, H=0.606
    L  =SUMIFS(I:I,C:C,C24346,B:B,B24346,E:E,"BCG")   <- as written in L24346  fmt #,##0
        values: L=632938.06
    I  EMPTY (no value, no formula)
[24347] A="GIN" | C:D="Guinea" | E="DTP3" | J="Guinea" | K="Kerala"
    B,F:H  entered values: B=2025, F=0.556, G=0.484, H=0.625
    L  =SUMIFS(I:I,C:C,C24347,B:B,B24347,E:E,"BCG")   <- as written in L24347  fmt #,##0
        values: L=657846.12
    I  EMPTY (no value, no formula)
[24403] A="GNB" | C:D="Guinea-Bissau" | E="DTP3" | J="Guinea-Bissau" | K="Madhya Pradesh"
    B,F:H  entered values: B=2021, F=0.778, G=0.735, H=0.816
    L  =SUMIFS(I:I,C:C,C24403,B:B,B24403,E:E,"BCG")   <- as written in L24403  fmt #,##0
        values: L=70362.32
    I  EMPTY (no value, no formula)
[24404] A="GNB" | C:D="Guinea-Bissau" | E="DTP3" | J="Guinea-Bissau" | K="Madhya Pradesh"
    B,F:H  entered values: B=2022, F=0.843, G=0.805, H=0.873
    L  =SUMIFS(I:I,C:C,C24404,B:B,B24404,E:E,"BCG")   <- as written in L24404  fmt #,##0
        values: L=70672.42
    I  EMPTY (no value, no formula)
[24405] A="GNB" | C:D="Guinea-Bissau" | E="DTP3" | J="Guinea-Bissau" | K="Madhya Pradesh"
    B,F:H  entered values: B=2023, F=0.853, G=0.816, H=0.882
    L  =SUMIFS(I:I,C:C,C24405,B:B,B24405,E:E,"BCG")   <- as written in L24405  fmt #,##0
        values: L=71046.18
    I  EMPTY (no value, no formula)
[24406] A="GNB" | C:D="Guinea-Bissau" | E="DTP3" | J="Guinea-Bissau" | K="Madhya Pradesh"
    B,F:H  entered values: B=2024, F=0.849, G=0.808, H=0.881
    L  =SUMIFS(I:I,C:C,C24406,B:B,B24406,E:E,"BCG")   <- as written in L24406  fmt #,##0
        values: L=71932.41
    I  EMPTY (no value, no formula)
[24407] A="GNB" | C:D="Guinea-Bissau" | E="DTP3" | J="Guinea-Bissau" | K="Madhya Pradesh"
    B,F:H  entered values: B=2025, F=0.848, G=0.801, H=0.884
    L  =SUMIFS(I:I,C:C,C24407,B:B,B24407,E:E,"BCG")   <- as written in L24407  fmt #,##0
        values: L=72856.2
    I  EMPTY (no value, no formula)
[25478] A="KEN" | C:D="Kenya" | E="DTP3" | J="Kenya" | K="Jawa Timur"
    B,F:H  entered values: B=2021, F=0.865, G=0.823, H=0.896
    L  =SUMIFS(I:I,C:C,C25478,B:B,B25478,E:E,"BCG")   <- as written in L25478  fmt #,##0
        values: L=1216236.67
    I  EMPTY (no value, no formula)
[25479] A="KEN" | C:D="Kenya" | E="DTP3" | J="Kenya" | K="Jawa Timur"
    B,F:H  entered values: B=2022, F=0.849, G=0.8, H=0.886
    L  =SUMIFS(I:I,C:C,C25479,B:B,B25479,E:E,"BCG")   <- as written in L25479  fmt #,##0
        values: L=1190385.7
    I  EMPTY (no value, no formula)
[25480] A="KEN" | C:D="Kenya" | E="DTP3" | J="Kenya" | K="Jawa Timur"
    B,F:H  entered values: B=2023, F=0.859, G=0.81, H=0.895
    L  =SUMIFS(I:I,C:C,C25480,B:B,B25480,E:E,"BCG")   <- as written in L25480  fmt #,##0
        values: L=1169529
    I  EMPTY (no value, no formula)
[25481] A="KEN" | C:D="Kenya" | E="DTP3" | J="Kenya" | K="Jawa Timur"
    B,F:H  entered values: B=2024, F=0.859, G=0.806, H=0.899
    L  =SUMIFS(I:I,C:C,C25481,B:B,B25481,E:E,"BCG")   <- as written in L25481  fmt #,##0
        values: L=1167990.49
    I  EMPTY (no value, no formula)
[25482] A="KEN" | C:D="Kenya" | E="DTP3" | J="Kenya" | K="Jawa Timur"
    B,F:H  entered values: B=2025, F=0.846, G=0.781, H=0.892
    L  =SUMIFS(I:I,C:C,C25482,B:B,B25482,E:E,"BCG")   <- as written in L25482  fmt #,##0
        values: L=1166583.75
    I  EMPTY (no value, no formula)
[25918] A="LBR" | C:D="Liberia" | E="DTP3" | J="Liberia" | K="Papua"
    B,F:H  entered values: B=2021, F=0.62, G=0.538, H=0.706
    L  =SUMIFS(I:I,C:C,C25918,B:B,B25918,E:E,"BCG")   <- as written in L25918  fmt #,##0
        values: L=166463.85
    I  EMPTY (no value, no formula)
[25919] A="LBR" | C:D="Liberia" | E="DTP3" | J="Liberia" | K="Papua"
    B,F:H  entered values: B=2022, F=0.684, G=0.598, H=0.764
    L  =SUMIFS(I:I,C:C,C25919,B:B,B25919,E:E,"BCG")   <- as written in L25919  fmt #,##0
        values: L=167222.04
    I  EMPTY (no value, no formula)
[25920] A="LBR" | C:D="Liberia" | E="DTP3" | J="Liberia" | K="Papua"
    B,F:H  entered values: B=2023, F=0.689, G=0.597, H=0.775
    L  =SUMIFS(I:I,C:C,C25920,B:B,B25920,E:E,"BCG")   <- as written in L25920  fmt #,##0
        values: L=167387.66
    I  EMPTY (no value, no formula)
[25921] A="LBR" | C:D="Liberia" | E="DTP3" | J="Liberia" | K="Papua"
    B,F:H  entered values: B=2024, F=0.681, G=0.576, H=0.78
    L  =SUMIFS(I:I,C:C,C25921,B:B,B25921,E:E,"BCG")   <- as written in L25921  fmt #,##0
        values: L=169285.04
    I  EMPTY (no value, no formula)
[25922] A="LBR" | C:D="Liberia" | E="DTP3" | J="Liberia" | K="Papua"
    B,F:H  entered values: B=2025, F=0.687, G=0.576, H=0.797
    L  =SUMIFS(I:I,C:C,C25922,B:B,B25922,E:E,"BCG")   <- as written in L25922  fmt #,##0
        values: L=171438.47
    I  EMPTY (no value, no formula)
[26103] A="MWI" | C:D="Malawi" | E="DTP3" | J="Malawi" | K="Sulawesi Selatan"
    B,F:H  entered values: B=2021, F=0.862, G=0.837, H=0.884
    L  =SUMIFS(I:I,C:C,C26103,B:B,B26103,E:E,"BCG")   <- as written in L26103  fmt #,##0
        values: L=599536.12
    I  EMPTY (no value, no formula)
[26104] A="MWI" | C:D="Malawi" | E="DTP3" | J="Malawi" | K="Sulawesi Selatan"
    B,F:H  entered values: B=2022, F=0.82, G=0.782, H=0.847
    L  =SUMIFS(I:I,C:C,C26104,B:B,B26104,E:E,"BCG")   <- as written in L26104  fmt #,##0
        values: L=600364.9
    I  EMPTY (no value, no formula)
[26105] A="MWI" | C:D="Malawi" | E="DTP3" | J="Malawi" | K="Sulawesi Selatan"
    B,F:H  entered values: B=2023, F=0.852, G=0.82, H=0.879
    L  =SUMIFS(I:I,C:C,C26105,B:B,B26105,E:E,"BCG")   <- as written in L26105  fmt #,##0
        values: L=602576.31
    I  EMPTY (no value, no formula)
[26106] A="MWI" | C:D="Malawi" | E="DTP3" | J="Malawi" | K="Sulawesi Selatan"
    B,F:H  entered values: B=2024, F=0.869, G=0.838, H=0.898
    L  =SUMIFS(I:I,C:C,C26106,B:B,B26106,E:E,"BCG")   <- as written in L26106  fmt #,##0
        values: L=611820.66
    I  EMPTY (no value, no formula)
[26107] A="MWI" | C:D="Malawi" | E="DTP3" | J="Malawi" | K="Sulawesi Selatan"
    B,F:H  entered values: B=2025, F=0.865, G=0.827, H=0.898
    L  =SUMIFS(I:I,C:C,C26107,B:B,B26107,E:E,"BCG")   <- as written in L26107  fmt #,##0
        values: L=620889.82
    I  EMPTY (no value, no formula)
[26233] A="MLI" | C:D="Mali" | E="DTP3" | J="Mali" | K="Sulawesi Utara"
    B,F:H  entered values: B=2021, F=0.723, G=0.651, H=0.777
    L  =SUMIFS(I:I,C:C,C26233,B:B,B26233,E:E,"BCG")   <- as written in L26233  fmt #,##0
        values: L=957505.97
    I  EMPTY (no value, no formula)
[26234] A="MLI" | C:D="Mali" | E="DTP3" | J="Mali" | K="Sulawesi Utara"
    B,F:H  entered values: B=2022, F=0.726, G=0.678, H=0.767
    L  =SUMIFS(I:I,C:C,C26234,B:B,B26234,E:E,"BCG")   <- as written in L26234  fmt #,##0
        values: L=978634.23
    I  EMPTY (no value, no formula)
[26235] A="MLI" | C:D="Mali" | E="DTP3" | J="Mali" | K="Sulawesi Utara"
    B,F:H  entered values: B=2023, F=0.728, G=0.677, H=0.775
    L  =SUMIFS(I:I,C:C,C26235,B:B,B26235,E:E,"BCG")   <- as written in L26235  fmt #,##0
        values: L=999059.41
    I  EMPTY (no value, no formula)
[26236] A="MLI" | C:D="Mali" | E="DTP3" | J="Mali" | K="Sulawesi Utara"
    B,F:H  entered values: B=2024, F=0.772, G=0.714, H=0.819
    L  =SUMIFS(I:I,C:C,C26236,B:B,B26236,E:E,"BCG")   <- as written in L26236  fmt #,##0
        values: L=1024076.81
    I  EMPTY (no value, no formula)
[26237] A="MLI" | C:D="Mali" | E="DTP3" | J="Mali" | K="Sulawesi Utara"
    B,F:H  entered values: B=2025, F=0.814, G=0.759, H=0.862
    L  =SUMIFS(I:I,C:C,C26237,B:B,B26237,E:E,"BCG")   <- as written in L26237  fmt #,##0
        values: L=1048806.76
    I  EMPTY (no value, no formula)
[26948] A="MOZ" | C:D="Mozambique" | E="DTP3" | J="Mozambique" | K="Khuzestan"
    B,F:H  entered values: B=2021, F=0.525, G=0.487, H=0.564
    L  =SUMIFS(I:I,C:C,C26948,B:B,B26948,E:E,"BCG")   <- as written in L26948  fmt #,##0
        values: L=1135612.3
    I  EMPTY (no value, no formula)
[26949] A="MOZ" | C:D="Mozambique" | E="DTP3" | J="Mozambique" | K="Khuzestan"
    B,F:H  entered values: B=2022, F=0.511, G=0.47, H=0.552
    L  =SUMIFS(I:I,C:C,C26949,B:B,B26949,E:E,"BCG")   <- as written in L26949  fmt #,##0
        values: L=1149758.49
    I  EMPTY (no value, no formula)
[26950] A="MOZ" | C:D="Mozambique" | E="DTP3" | J="Mozambique" | K="Khuzestan"
    B,F:H  entered values: B=2023, F=0.636, G=0.596, H=0.674
    L  =SUMIFS(I:I,C:C,C26950,B:B,B26950,E:E,"BCG")   <- as written in L26950  fmt #,##0
        values: L=1165579.37
    I  EMPTY (no value, no formula)
[26951] A="MOZ" | C:D="Mozambique" | E="DTP3" | J="Mozambique" | K="Khuzestan"
    B,F:H  entered values: B=2024, F=0.722, G=0.69, H=0.75
    L  =SUMIFS(I:I,C:C,C26951,B:B,B26951,E:E,"BCG")   <- as written in L26951  fmt #,##0
        values: L=1189731.62
    I  EMPTY (no value, no formula)
[26952] A="MOZ" | C:D="Mozambique" | E="DTP3" | J="Mozambique" | K="Khuzestan"
    B,F:H  entered values: B=2025, F=0.722, G=0.689, H=0.757
    L  =SUMIFS(I:I,C:C,C26952,B:B,B26952,E:E,"BCG")   <- as written in L26952  fmt #,##0
        values: L=1214628.09
    I  EMPTY (no value, no formula)
[27318] A="NER" | C:D="Niger" | E="DTP3" | J="Niger" | K="Sistan & Baluchestan"
    B,F:H  entered values: B=2021, F=0.798, G=0.737, H=0.849
    L  =SUMIFS(I:I,C:C,C27318,B:B,B27318,E:E,"BCG")   <- as written in L27318  fmt #,##0
        values: L=1107365.33
    I  EMPTY (no value, no formula)
[27319] A="NER" | C:D="Niger" | E="DTP3" | J="Niger" | K="Sistan & Baluchestan"
    B,F:H  entered values: B=2022, F=0.804, G=0.746, H=0.858
    L  =SUMIFS(I:I,C:C,C27319,B:B,B27319,E:E,"BCG")   <- as written in L27319  fmt #,##0
        values: L=1146632.36
    I  EMPTY (no value, no formula)
[27320] A="NER" | C:D="Niger" | E="DTP3" | J="Niger" | K="Sistan & Baluchestan"
    B,F:H  entered values: B=2023, F=0.823, G=0.763, H=0.872
    L  =SUMIFS(I:I,C:C,C27320,B:B,B27320,E:E,"BCG")   <- as written in L27320  fmt #,##0
        values: L=1187663.99
    I  EMPTY (no value, no formula)
[27321] A="NER" | C:D="Niger" | E="DTP3" | J="Niger" | K="Sistan & Baluchestan"
    B,F:H  entered values: B=2024, F=0.816, G=0.75, H=0.87
    L  =SUMIFS(I:I,C:C,C27321,B:B,B27321,E:E,"BCG")   <- as written in L27321  fmt #,##0
        values: L=1233896.04
    I  EMPTY (no value, no formula)
[27322] A="NER" | C:D="Niger" | E="DTP3" | J="Niger" | K="Sistan & Baluchestan"
    B,F:H  entered values: B=2025, F=0.83, G=0.763, H=0.884
    L  =SUMIFS(I:I,C:C,C27322,B:B,B27322,E:E,"BCG")   <- as written in L27322  fmt #,##0
        values: L=1281767.53
    I  EMPTY (no value, no formula)
[27473] A="NGA" | C:D="Nigeria" | E="DTP3" | J="Nigeria" | K="Zanjan"
    B,F:H  entered values: B=2021, F=0.561, G=0.501, H=0.611
    L  =SUMIFS(I:I,C:C,C27473,B:B,B27473,E:E,"BCG")   <- as written in L27473  fmt #,##0
        values: L=7944839.74
    I  EMPTY (no value, no formula)
[27474] A="NGA" | C:D="Nigeria" | E="DTP3" | J="Nigeria" | K="Zanjan"
    B,F:H  entered values: B=2022, F=0.562, G=0.497, H=0.621
    L  =SUMIFS(I:I,C:C,C27474,B:B,B27474,E:E,"BCG")   <- as written in L27474  fmt #,##0
        values: L=7978229.28
    I  EMPTY (no value, no formula)
[27475] A="NGA" | C:D="Nigeria" | E="DTP3" | J="Nigeria" | K="Zanjan"
    B,F:H  entered values: B=2023, F=0.567, G=0.496, H=0.634
    L  =SUMIFS(I:I,C:C,C27475,B:B,B27475,E:E,"BCG")   <- as written in L27475  fmt #,##0
        values: L=8026616.36
    I  EMPTY (no value, no formula)
[27476] A="NGA" | C:D="Nigeria" | E="DTP3" | J="Nigeria" | K="Zanjan"
    B,F:H  entered values: B=2024, F=0.566, G=0.48, H=0.641
    L  =SUMIFS(I:I,C:C,C27476,B:B,B27476,E:E,"BCG")   <- as written in L27476  fmt #,##0
        values: L=8160523.89
    I  EMPTY (no value, no formula)
[27477] A="NGA" | C:D="Nigeria" | E="DTP3" | J="Nigeria" | K="Zanjan"
    B,F:H  entered values: B=2025, F=0.568, G=0.483, H=0.656
    L  =SUMIFS(I:I,C:C,C27477,B:B,B27477,E:E,"BCG")   <- as written in L27477  fmt #,##0
        values: L=8306029.26
    I  EMPTY (no value, no formula)
[28603] A="SEN" | C:D="Senegal" | E="DTP3" | J="Senegal" | K="Trelawny"
    B,F:H  entered values: B=2021, F=0.829, G=0.793, H=0.86
    L  =SUMIFS(I:I,C:C,C28603,B:B,B28603,E:E,"BCG")   <- as written in L28603  fmt #,##0
        values: L=528232.49
    I  EMPTY (no value, no formula)
[28604] A="SEN" | C:D="Senegal" | E="DTP3" | J="Senegal" | K="Trelawny"
    B,F:H  entered values: B=2022, F=0.852, G=0.79, H=0.892
    L  =SUMIFS(I:I,C:C,C28604,B:B,B28604,E:E,"BCG")   <- as written in L28604  fmt #,##0
        values: L=535892
    I  EMPTY (no value, no formula)
[28605] A="SEN" | C:D="Senegal" | E="DTP3" | J="Senegal" | K="Trelawny"
    B,F:H  entered values: B=2023, F=0.794, G=0.747, H=0.838
    L  =SUMIFS(I:I,C:C,C28605,B:B,B28605,E:E,"BCG")   <- as written in L28605  fmt #,##0
        values: L=544303.35
    I  EMPTY (no value, no formula)
[28606] A="SEN" | C:D="Senegal" | E="DTP3" | J="Senegal" | K="Trelawny"
    B,F:H  entered values: B=2024, F=0.895, G=0.863, H=0.921
    L  =SUMIFS(I:I,C:C,C28606,B:B,B28606,E:E,"BCG")   <- as written in L28606  fmt #,##0
        values: L=558028.19
    I  EMPTY (no value, no formula)
[28607] A="SEN" | C:D="Senegal" | E="DTP3" | J="Senegal" | K="Trelawny"
    B,F:H  entered values: B=2025, F=0.892, G=0.855, H=0.922
    L  =SUMIFS(I:I,C:C,C28607,B:B,B28607,E:E,"BCG")   <- as written in L28607  fmt #,##0
        values: L=572422.47
    I  EMPTY (no value, no formula)
[28648] A="SLE" | C:D="Sierra Leone" | E="DTP3" | J="Sierra Leone" | K="Westmoreland"
    B,F:H  entered values: B=2021, F=0.822, G=0.766, H=0.866
    L  =SUMIFS(I:I,C:C,C28648,B:B,B28648,E:E,"BCG")   <- as written in L28648  fmt #,##0
        values: L=237713.09
    I  EMPTY (no value, no formula)
[28649] A="SLE" | C:D="Sierra Leone" | E="DTP3" | J="Sierra Leone" | K="Westmoreland"
    B,F:H  entered values: B=2022, F=0.805, G=0.735, H=0.86
    L  =SUMIFS(I:I,C:C,C28649,B:B,B28649,E:E,"BCG")   <- as written in L28649  fmt #,##0
        values: L=235861.11
    I  EMPTY (no value, no formula)
[28650] A="SLE" | C:D="Sierra Leone" | E="DTP3" | J="Sierra Leone" | K="Westmoreland"
    B,F:H  entered values: B=2023, F=0.866, G=0.807, H=0.91
    L  =SUMIFS(I:I,C:C,C28650,B:B,B28650,E:E,"BCG")   <- as written in L28650  fmt #,##0
        values: L=234189.87
    I  EMPTY (no value, no formula)
[28651] A="SLE" | C:D="Sierra Leone" | E="DTP3" | J="Sierra Leone" | K="Westmoreland"
    B,F:H  entered values: B=2024, F=0.881, G=0.828, H=0.918
    L  =SUMIFS(I:I,C:C,C28651,B:B,B28651,E:E,"BCG")   <- as written in L28651  fmt #,##0
        values: L=234286.75
    I  EMPTY (no value, no formula)
[28652] A="SLE" | C:D="Sierra Leone" | E="DTP3" | J="Sierra Leone" | K="Westmoreland"
    B,F:H  entered values: B=2025, F=0.887, G=0.832, H=0.926
    L  =SUMIFS(I:I,C:C,C28652,B:B,B28652,E:E,"BCG")   <- as written in L28652  fmt #,##0
        values: L=234196.2
    I  EMPTY (no value, no formula)
[28853] A="SSD" | C:D="South Sudan" | E="DTP3" | J="South Sudan" | K="Irbid"
    B,F:H  entered values: B=2021, F=0.563, G=0.388, H=0.718
    L  =SUMIFS(I:I,C:C,C28853,B:B,B28853,E:E,"BCG")   <- as written in L28853  fmt #,##0
        values: L=297612.67
    I  EMPTY (no value, no formula)
[28854] A="SSD" | C:D="South Sudan" | E="DTP3" | J="South Sudan" | K="Irbid"
    B,F:H  entered values: B=2022, F=0.574, G=0.374, H=0.749
    L  =SUMIFS(I:I,C:C,C28854,B:B,B28854,E:E,"BCG")   <- as written in L28854  fmt #,##0
        values: L=298258.66
    I  EMPTY (no value, no formula)
[28855] A="SSD" | C:D="South Sudan" | E="DTP3" | J="South Sudan" | K="Irbid"
    B,F:H  entered values: B=2023, F=0.57, G=0.358, H=0.776
    L  =SUMIFS(I:I,C:C,C28855,B:B,B28855,E:E,"BCG")   <- as written in L28855  fmt #,##0
        values: L=298738.49
    I  EMPTY (no value, no formula)
[28856] A="SSD" | C:D="South Sudan" | E="DTP3" | J="South Sudan" | K="Irbid"
    B,F:H  entered values: B=2024, F=0.536, G=0.311, H=0.764
    L  =SUMIFS(I:I,C:C,C28856,B:B,B28856,E:E,"BCG")   <- as written in L28856  fmt #,##0
        values: L=306610.48
    I  EMPTY (no value, no formula)
[28857] A="SSD" | C:D="South Sudan" | E="DTP3" | J="South Sudan" | K="Irbid"
    B,F:H  entered values: B=2025, F=0.534, G=0.292, H=0.766
    L  =SUMIFS(I:I,C:C,C28857,B:B,B28857,E:E,"BCG")   <- as written in L28857  fmt #,##0
        values: L=316876.91
    I  EMPTY (no value, no formula)
[29013] A="SDN" | C:D="Sudan" | E="DTP3" | J="Sudan" | K="Madaba"
    B,F:H  entered values: B=2021, F=0.666, G=0.629, H=0.703
    L  =SUMIFS(I:I,C:C,C29013,B:B,B29013,E:E,"BCG")   <- as written in L29013  fmt #,##0
        values: L=1030564.97
    I  EMPTY (no value, no formula)
[29014] A="SDN" | C:D="Sudan" | E="DTP3" | J="Sudan" | K="Madaba"
    B,F:H  entered values: B=2022, F=0.687, G=0.641, H=0.724
    L  =SUMIFS(I:I,C:C,C29014,B:B,B29014,E:E,"BCG")   <- as written in L29014  fmt #,##0
        values: L=1015074.48
    I  EMPTY (no value, no formula)
[29015] A="SDN" | C:D="Sudan" | E="DTP3" | J="Sudan" | K="Madaba"
    B,F:H  entered values: B=2023, F=0.349, G=0.298, H=0.397
    L  =SUMIFS(I:I,C:C,C29015,B:B,B29015,E:E,"BCG")   <- as written in L29015  fmt #,##0
        values: L=1003088.99
    I  EMPTY (no value, no formula)
[29016] A="SDN" | C:D="Sudan" | E="DTP3" | J="Sudan" | K="Madaba"
    B,F:H  entered values: B=2024, F=0.305, G=0.249, H=0.359
    L  =SUMIFS(I:I,C:C,C29016,B:B,B29016,E:E,"BCG")   <- as written in L29016  fmt #,##0
        values: L=986223.14
    I  EMPTY (no value, no formula)
[29017] A="SDN" | C:D="Sudan" | E="DTP3" | J="Sudan" | K="Madaba"
    B,F:H  entered values: B=2025, F=0.568, G=0.492, H=0.64
    L  =SUMIFS(I:I,C:C,C29017,B:B,B29017,E:E,"BCG")   <- as written in L29017  fmt #,##0
        values: L=952506.29
    I  EMPTY (no value, no formula)
[29868] A="TGO" | C:D="Togo" | E="DTP3" | J="Togo" | K="Kwale" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.869, G=0.829, H=0.896
    L  =SUMIFS(I:I,C:C,C29868,B:B,B29868,E:E,"BCG")   <- as written in L29868  fmt #,##0
        values: L=232041.4
    I  EMPTY (no value, no formula)
[29869] A="TGO" | C:D="Togo" | E="DTP3" | J="Togo" | K="Kwale" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.878, G=0.837, H=0.908
    L  =SUMIFS(I:I,C:C,C29869,B:B,B29869,E:E,"BCG")   <- as written in L29869  fmt #,##0
        values: L=228735.17
    I  EMPTY (no value, no formula)
[29870] A="TGO" | C:D="Togo" | E="DTP3" | J="Togo" | K="Kwale" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.899, G=0.858, H=0.928
    L  =SUMIFS(I:I,C:C,C29870,B:B,B29870,E:E,"BCG")   <- as written in L29870  fmt #,##0
        values: L=226132.15
    I  EMPTY (no value, no formula)
[29871] A="TGO" | C:D="Togo" | E="DTP3" | J="Togo" | K="Kwale" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.902, G=0.861, H=0.934
    L  =SUMIFS(I:I,C:C,C29871,B:B,B29871,E:E,"BCG")   <- as written in L29871  fmt #,##0
        values: L=226359.24
    I  EMPTY (no value, no formula)
[29872] A="TGO" | C:D="Togo" | E="DTP3" | J="Togo" | K="Kwale" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.908, G=0.861, H=0.943
    L  =SUMIFS(I:I,C:C,C29872,B:B,B29872,E:E,"BCG")   <- as written in L29872  fmt #,##0
        values: L=227030.25
    I  EMPTY (no value, no formula)
[30758] A="UGA" | C:D="Uganda" | E="DTP3" | J="Uganda" | K="Vihiga" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.782, G=0.735, H=0.82
    L  =SUMIFS(I:I,C:C,C30758,B:B,B30758,E:E,"BCG")   <- as written in L30758  fmt #,##0
        values: L=1616524.19
    I  EMPTY (no value, no formula)
[30759] A="UGA" | C:D="Uganda" | E="DTP3" | J="Uganda" | K="Vihiga" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.764, G=0.713, H=0.803
    L  =SUMIFS(I:I,C:C,C30759,B:B,B30759,E:E,"BCG")   <- as written in L30759  fmt #,##0
        values: L=1631296.62
    I  EMPTY (no value, no formula)
[30760] A="UGA" | C:D="Uganda" | E="DTP3" | J="Uganda" | K="Vihiga" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.786, G=0.737, H=0.825
    L  =SUMIFS(I:I,C:C,C30760,B:B,B30760,E:E,"BCG")   <- as written in L30760  fmt #,##0
        values: L=1647780.69
    I  EMPTY (no value, no formula)
[30761] A="UGA" | C:D="Uganda" | E="DTP3" | J="Uganda" | K="Vihiga" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.827, G=0.781, H=0.869
    L  =SUMIFS(I:I,C:C,C30761,B:B,B30761,E:E,"BCG")   <- as written in L30761  fmt #,##0
        values: L=1679061.51
    I  EMPTY (no value, no formula)
[30762] A="UGA" | C:D="Uganda" | E="DTP3" | J="Uganda" | K="Vihiga" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.834, G=0.785, H=0.878
    L  =SUMIFS(I:I,C:C,C30762,B:B,B30762,E:E,"BCG")   <- as written in L30762  fmt #,##0
        values: L=1709867.88
    I  EMPTY (no value, no formula)
[31508] A="ZMB" | C:D="Zambia" | E="DTP3" | J="Zambia" | K="Louang Namtha" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.924, G=0.895, H=0.947
    L  =SUMIFS(I:I,C:C,C31508,B:B,B31508,E:E,"BCG")   <- as written in L31508  fmt #,##0
        values: L=633901.8
    I  EMPTY (no value, no formula)
[31509] A="ZMB" | C:D="Zambia" | E="DTP3" | J="Zambia" | K="Louang Namtha" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.895, G=0.849, H=0.931
    L  =SUMIFS(I:I,C:C,C31509,B:B,B31509,E:E,"BCG")   <- as written in L31509  fmt #,##0
        values: L=634592.81
    I  EMPTY (no value, no formula)
[31510] A="ZMB" | C:D="Zambia" | E="DTP3" | J="Zambia" | K="Louang Namtha" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.892, G=0.84, H=0.931
    L  =SUMIFS(I:I,C:C,C31510,B:B,B31510,E:E,"BCG")   <- as written in L31510  fmt #,##0
        values: L=636730.26
    I  EMPTY (no value, no formula)
[31511] A="ZMB" | C:D="Zambia" | E="DTP3" | J="Zambia" | K="Louang Namtha" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.915, G=0.874, H=0.947
    L  =SUMIFS(I:I,C:C,C31511,B:B,B31511,E:E,"BCG")   <- as written in L31511  fmt #,##0
        values: L=647268.25
    I  EMPTY (no value, no formula)
[31512] A="ZMB" | C:D="Zambia" | E="DTP3" | J="Zambia" | K="Louang Namtha" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.923, G=0.883, H=0.954
    L  =SUMIFS(I:I,C:C,C31512,B:B,B31512,E:E,"BCG")   <- as written in L31512  fmt #,##0
        values: L=658721.02
    I  EMPTY (no value, no formula)
[32003] A="AGO" | C:D="Angola" | E="MCV1" | J="Angola" | K="Leribe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.524, G=0.47, H=0.587
    L  =SUMIFS(I:I,C:C,C32003,B:B,B32003,E:E,"BCG")   <- as written in L32003  fmt #,##0
        values: L=1186276.74
    I  EMPTY (no value, no formula)
[32004] A="AGO" | C:D="Angola" | E="MCV1" | J="Angola" | K="Leribe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.522, G=0.465, H=0.578
    L  =SUMIFS(I:I,C:C,C32004,B:B,B32004,E:E,"BCG")   <- as written in L32004  fmt #,##0
        values: L=1208643.25
    I  EMPTY (no value, no formula)
[32005] A="AGO" | C:D="Angola" | E="MCV1" | J="Angola" | K="Leribe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.605, G=0.546, H=0.666
    L  =SUMIFS(I:I,C:C,C32005,B:B,B32005,E:E,"BCG")   <- as written in L32005  fmt #,##0
        values: L=1233023.87
    I  EMPTY (no value, no formula)
[32006] A="AGO" | C:D="Angola" | E="MCV1" | J="Angola" | K="Leribe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.62, G=0.552, H=0.688
    L  =SUMIFS(I:I,C:C,C32006,B:B,B32006,E:E,"BCG")   <- as written in L32006  fmt #,##0
        values: L=1267934.22
    I  EMPTY (no value, no formula)
[32007] A="AGO" | C:D="Angola" | E="MCV1" | J="Angola" | K="Leribe" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.664, G=0.585, H=0.746
    L  =SUMIFS(I:I,C:C,C32007,B:B,B32007,E:E,"BCG")   <- as written in L32007  fmt #,##0
        values: L=1304705.21
    I  EMPTY (no value, no formula)
[32353] A="BEN" | C:D="Benin" | E="MCV1" | J="Benin" | K="Bong" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.563, G=0.519, H=0.616
    L  =SUMIFS(I:I,C:C,C32353,B:B,B32353,E:E,"BCG")   <- as written in L32353  fmt #,##0
        values: L=481467.21
    I  EMPTY (no value, no formula)
[32354] A="BEN" | C:D="Benin" | E="MCV1" | J="Benin" | K="Bong" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.538, G=0.488, H=0.592
    L  =SUMIFS(I:I,C:C,C32354,B:B,B32354,E:E,"BCG")   <- as written in L32354  fmt #,##0
        values: L=487418.12
    I  EMPTY (no value, no formula)
[32355] A="BEN" | C:D="Benin" | E="MCV1" | J="Benin" | K="Bong" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.525, G=0.467, H=0.584
    L  =SUMIFS(I:I,C:C,C32355,B:B,B32355,E:E,"BCG")   <- as written in L32355  fmt #,##0
        values: L=494046.97
    I  EMPTY (no value, no formula)
[32356] A="BEN" | C:D="Benin" | E="MCV1" | J="Benin" | K="Bong" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.509, G=0.438, H=0.581
    L  =SUMIFS(I:I,C:C,C32356,B:B,B32356,E:E,"BCG")   <- as written in L32356  fmt #,##0
        values: L=504603.54
    I  EMPTY (no value, no formula)
[32357] A="BEN" | C:D="Benin" | E="MCV1" | J="Benin" | K="Bong" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.509, G=0.413, H=0.596
    L  =SUMIFS(I:I,C:C,C32357,B:B,B32357,E:E,"BCG")   <- as written in L32357  fmt #,##0
        values: L=515414.91
    I  EMPTY (no value, no formula)
[32588] A="BFA" | C:D="Burkina Faso" | E="MCV1" | J="Burkina Faso" | K="Lofa" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.88, G=0.804, H=0.933
    L  =SUMIFS(I:I,C:C,C32588,B:B,B32588,E:E,"BCG")   <- as written in L32588  fmt #,##0
        values: L=920759.47
    I  EMPTY (no value, no formula)
[32589] A="BFA" | C:D="Burkina Faso" | E="MCV1" | J="Burkina Faso" | K="Lofa" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.869, G=0.772, H=0.931
    L  =SUMIFS(I:I,C:C,C32589,B:B,B32589,E:E,"BCG")   <- as written in L32589  fmt #,##0
        values: L=943402.15
    I  EMPTY (no value, no formula)
[32590] A="BFA" | C:D="Burkina Faso" | E="MCV1" | J="Burkina Faso" | K="Lofa" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.85, G=0.735, H=0.937
    L  =SUMIFS(I:I,C:C,C32590,B:B,B32590,E:E,"BCG")   <- as written in L32590  fmt #,##0
        values: L=967051.35
    I  EMPTY (no value, no formula)
[32591] A="BFA" | C:D="Burkina Faso" | E="MCV1" | J="Burkina Faso" | K="Lofa" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.852, G=0.724, H=0.948
    L  =SUMIFS(I:I,C:C,C32591,B:B,B32591,E:E,"BCG")   <- as written in L32591  fmt #,##0
        values: L=994495.08
    I  EMPTY (no value, no formula)
[32592] A="BFA" | C:D="Burkina Faso" | E="MCV1" | J="Burkina Faso" | K="Lofa" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.867, G=0.723, H=0.962
    L  =SUMIFS(I:I,C:C,C32592,B:B,B32592,E:E,"BCG")   <- as written in L32592  fmt #,##0
        values: L=1022077.52
    I  EMPTY (no value, no formula)
[32668] A="BDI" | C:D="Burundi" | E="MCV1" | J="Burundi" | K="Maryland" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.901, G=0.862, H=0.934
    L  =SUMIFS(I:I,C:C,C32668,B:B,B32668,E:E,"BCG")   <- as written in L32668  fmt #,##0
        values: L=415905.56
    I  EMPTY (no value, no formula)
[32669] A="BDI" | C:D="Burundi" | E="MCV1" | J="Burundi" | K="Maryland" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.892, G=0.846, H=0.925
    L  =SUMIFS(I:I,C:C,C32669,B:B,B32669,E:E,"BCG")   <- as written in L32669  fmt #,##0
        values: L=418229.45
    I  EMPTY (no value, no formula)
[32670] A="BDI" | C:D="Burundi" | E="MCV1" | J="Burundi" | K="Maryland" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.869, G=0.817, H=0.909
    L  =SUMIFS(I:I,C:C,C32670,B:B,B32670,E:E,"BCG")   <- as written in L32670  fmt #,##0
        values: L=420910.16
    I  EMPTY (no value, no formula)
[32671] A="BDI" | C:D="Burundi" | E="MCV1" | J="Burundi" | K="Maryland" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.873, G=0.819, H=0.915
    L  =SUMIFS(I:I,C:C,C32671,B:B,B32671,E:E,"BCG")   <- as written in L32671  fmt #,##0
        values: L=425019.21
    I  EMPTY (no value, no formula)
[32672] A="BDI" | C:D="Burundi" | E="MCV1" | J="Burundi" | K="Maryland" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.868, G=0.806, H=0.922
    L  =SUMIFS(I:I,C:C,C32672,B:B,B32672,E:E,"BCG")   <- as written in L32672  fmt #,##0
        values: L=429762.52
    I  EMPTY (no value, no formula)
[32878] A="CMR" | C:D="Cameroon" | E="MCV1" | J="Cameroon" | K="Libya"
    B,F:H  entered values: B=2021, F=0.545, G=0.486, H=0.596
    L  =SUMIFS(I:I,C:C,C32878,B:B,B32878,E:E,"BCG")   <- as written in L32878  fmt #,##0
        values: L=1042819.99
    I  EMPTY (no value, no formula)
[32879] A="CMR" | C:D="Cameroon" | E="MCV1" | J="Cameroon" | K="Libya"
    B,F:H  entered values: B=2022, F=0.562, G=0.503, H=0.615
    L  =SUMIFS(I:I,C:C,C32879,B:B,B32879,E:E,"BCG")   <- as written in L32879  fmt #,##0
        values: L=1048791.28
    I  EMPTY (no value, no formula)
[32880] A="CMR" | C:D="Cameroon" | E="MCV1" | J="Cameroon" | K="Libya"
    B,F:H  entered values: B=2023, F=0.59, G=0.531, H=0.649
    L  =SUMIFS(I:I,C:C,C32880,B:B,B32880,E:E,"BCG")   <- as written in L32880  fmt #,##0
        values: L=1055613.13
    I  EMPTY (no value, no formula)
[32881] A="CMR" | C:D="Cameroon" | E="MCV1" | J="Cameroon" | K="Libya"
    B,F:H  entered values: B=2024, F=0.585, G=0.51, H=0.656
    L  =SUMIFS(I:I,C:C,C32881,B:B,B32881,E:E,"BCG")   <- as written in L32881  fmt #,##0
        values: L=1071439.45
    I  EMPTY (no value, no formula)
[32882] A="CMR" | C:D="Cameroon" | E="MCV1" | J="Cameroon" | K="Libya"
    B,F:H  entered values: B=2025, F=0.628, G=0.519, H=0.714
    L  =SUMIFS(I:I,C:C,C32882,B:B,B32882,E:E,"BCG")   <- as written in L32882  fmt #,##0
        values: L=1088151.8
    I  EMPTY (no value, no formula)
[33063] A="CAF" | C:D="Central African Republic" | E="MCV1" | J="Central African Republic" | K="Analamanga" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.354, G=0.297, H=0.415
    L  =SUMIFS(I:I,C:C,C33063,B:B,B33063,E:E,"BCG")   <- as written in L33063  fmt #,##0
        values: L=250984.74
    I  EMPTY (no value, no formula)
[33064] A="CAF" | C:D="Central African Republic" | E="MCV1" | J="Central African Republic" | K="Analamanga" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.356, G=0.3, H=0.415
    L  =SUMIFS(I:I,C:C,C33064,B:B,B33064,E:E,"BCG")   <- as written in L33064  fmt #,##0
        values: L=253778.67
    I  EMPTY (no value, no formula)
[33065] A="CAF" | C:D="Central African Republic" | E="MCV1" | J="Central African Republic" | K="Analamanga" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.382, G=0.33, H=0.44
    L  =SUMIFS(I:I,C:C,C33065,B:B,B33065,E:E,"BCG")   <- as written in L33065  fmt #,##0
        values: L=257523.15
    I  EMPTY (no value, no formula)
[33066] A="CAF" | C:D="Central African Republic" | E="MCV1" | J="Central African Republic" | K="Analamanga" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.37, G=0.313, H=0.43
    L  =SUMIFS(I:I,C:C,C33066,B:B,B33066,E:E,"BCG")   <- as written in L33066  fmt #,##0
        values: L=266417.28
    I  EMPTY (no value, no formula)
[33067] A="CAF" | C:D="Central African Republic" | E="MCV1" | J="Central African Republic" | K="Analamanga" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.378, G=0.303, H=0.464
    L  =SUMIFS(I:I,C:C,C33067,B:B,B33067,E:E,"BCG")   <- as written in L33067  fmt #,##0
        values: L=277338.26
    I  EMPTY (no value, no formula)
[33153] A="TCD" | C:D="Chad" | E="MCV1" | J="Chad" | K="Anosy" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.529, G=0.456, H=0.608
    L  =SUMIFS(I:I,C:C,C33153,B:B,B33153,E:E,"BCG")   <- as written in L33153  fmt #,##0
        values: L=817785.96
    I  EMPTY (no value, no formula)
[33154] A="TCD" | C:D="Chad" | E="MCV1" | J="Chad" | K="Anosy" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.558, G=0.49, H=0.621
    L  =SUMIFS(I:I,C:C,C33154,B:B,B33154,E:E,"BCG")   <- as written in L33154  fmt #,##0
        values: L=847040.12
    I  EMPTY (no value, no formula)
[33155] A="TCD" | C:D="Chad" | E="MCV1" | J="Chad" | K="Anosy" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.626, G=0.563, H=0.673
    L  =SUMIFS(I:I,C:C,C33155,B:B,B33155,E:E,"BCG")   <- as written in L33155  fmt #,##0
        values: L=877210.61
    I  EMPTY (no value, no formula)
[33156] A="TCD" | C:D="Chad" | E="MCV1" | J="Chad" | K="Anosy" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.648, G=0.58, H=0.704
    L  =SUMIFS(I:I,C:C,C33156,B:B,B33156,E:E,"BCG")   <- as written in L33156  fmt #,##0
        values: L=910133.39
    I  EMPTY (no value, no formula)
[33157] A="TCD" | C:D="Chad" | E="MCV1" | J="Chad" | K="Anosy" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.67, G=0.588, H=0.744
    L  =SUMIFS(I:I,C:C,C33157,B:B,B33157,E:E,"BCG")   <- as written in L33157  fmt #,##0
        values: L=944400.25
    I  EMPTY (no value, no formula)
[33578] A="CIV" | C:D="Cote d'Ivoire" | E="MCV1" | J="Côte d'Ivoire" | K="Madagascar" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.64, G=0.59, H=0.694
    L  =SUMIFS(I:I,C:C,C33578,B:B,B33578,E:E,"BCG")   <- as written in L33578  fmt #,##0
        values: L=1025199.11
    I  EMPTY (no value, no formula)
[33579] A="CIV" | C:D="Cote d'Ivoire" | E="MCV1" | J="Côte d'Ivoire" | K="Madagascar" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.611, G=0.561, H=0.669
    L  =SUMIFS(I:I,C:C,C33579,B:B,B33579,E:E,"BCG")   <- as written in L33579  fmt #,##0
        values: L=1053933.19
    I  EMPTY (no value, no formula)
[33580] A="CIV" | C:D="Cote d'Ivoire" | E="MCV1" | J="Côte d'Ivoire" | K="Madagascar" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.641, G=0.591, H=0.692
    L  =SUMIFS(I:I,C:C,C33580,B:B,B33580,E:E,"BCG")   <- as written in L33580  fmt #,##0
        values: L=1084072.77
    I  EMPTY (no value, no formula)
[33581] A="CIV" | C:D="Cote d'Ivoire" | E="MCV1" | J="Côte d'Ivoire" | K="Madagascar" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.65, G=0.601, H=0.698
    L  =SUMIFS(I:I,C:C,C33581,B:B,B33581,E:E,"BCG")   <- as written in L33581  fmt #,##0
        values: L=1121951.41
    I  EMPTY (no value, no formula)
[33582] A="CIV" | C:D="Cote d'Ivoire" | E="MCV1" | J="Côte d'Ivoire" | K="Madagascar" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.645, G=0.578, H=0.718
    L  =SUMIFS(I:I,C:C,C33582,B:B,B33582,E:E,"BCG")   <- as written in L33582  fmt #,##0
        values: L=1159503.87
    I  EMPTY (no value, no formula)
[33748] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV1" | J="Democratic Republic of the Congo" | K="Vakinankaratra" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.598, G=0.574, H=0.621
    L  =SUMIFS(I:I,C:C,C33748,B:B,B33748,E:E,"BCG")   <- as written in L33748  fmt #,##0
        values: L=3141248.35
    I  EMPTY (no value, no formula)
[33749] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV1" | J="Democratic Republic of the Congo" | K="Vakinankaratra" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.589, G=0.558, H=0.619
    L  =SUMIFS(I:I,C:C,C33749,B:B,B33749,E:E,"BCG")   <- as written in L33749  fmt #,##0
        values: L=3149923.81
    I  EMPTY (no value, no formula)
[33750] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV1" | J="Democratic Republic of the Congo" | K="Vakinankaratra" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.555, G=0.507, H=0.606
    L  =SUMIFS(I:I,C:C,C33750,B:B,B33750,E:E,"BCG")   <- as written in L33750  fmt #,##0
        values: L=3163149.36
    I  EMPTY (no value, no formula)
[33751] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV1" | J="Democratic Republic of the Congo" | K="Vakinankaratra" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.577, G=0.5, H=0.656
    L  =SUMIFS(I:I,C:C,C33751,B:B,B33751,E:E,"BCG")   <- as written in L33751  fmt #,##0
        values: L=3208300.2
    I  EMPTY (no value, no formula)
[33752] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV1" | J="Democratic Republic of the Congo" | K="Vakinankaratra" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.632, G=0.527, H=0.732
    L  =SUMIFS(I:I,C:C,C33752,B:B,B33752,E:E,"BCG")   <- as written in L33752  fmt #,##0
        values: L=3255698.3
    I  EMPTY (no value, no formula)
[34538] A="ETH" | C:D="Ethiopia" | E="MCV1" | J="Ethiopia" | K="Gao" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.602, G=0.549, H=0.651
    L  =SUMIFS(I:I,C:C,C34538,B:B,B34538,E:E,"BCG")   <- as written in L34538  fmt #,##0
        values: L=3331589.03
    I  EMPTY (no value, no formula)
[34539] A="ETH" | C:D="Ethiopia" | E="MCV1" | J="Ethiopia" | K="Gao" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.618, G=0.555, H=0.669
    L  =SUMIFS(I:I,C:C,C34539,B:B,B34539,E:E,"BCG")   <- as written in L34539  fmt #,##0
        values: L=3361579.03
    I  EMPTY (no value, no formula)
[34540] A="ETH" | C:D="Ethiopia" | E="MCV1" | J="Ethiopia" | K="Gao" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.656, G=0.584, H=0.721
    L  =SUMIFS(I:I,C:C,C34540,B:B,B34540,E:E,"BCG")   <- as written in L34540  fmt #,##0
        values: L=3397956.72
    I  EMPTY (no value, no formula)
[34541] A="ETH" | C:D="Ethiopia" | E="MCV1" | J="Ethiopia" | K="Gao" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.67, G=0.585, H=0.738
    L  =SUMIFS(I:I,C:C,C34541,B:B,B34541,E:E,"BCG")   <- as written in L34541  fmt #,##0
        values: L=3459494.09
    I  EMPTY (no value, no formula)
[34542] A="ETH" | C:D="Ethiopia" | E="MCV1" | J="Ethiopia" | K="Gao" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.705, G=0.604, H=0.791
    L  =SUMIFS(I:I,C:C,C34542,B:B,B34542,E:E,"BCG")   <- as written in L34542  fmt #,##0
        values: L=3518143.28
    I  EMPTY (no value, no formula)
[34653] A="GMB" | C:D="Gambia" | E="MCV1" | J="Gambia" | K="Koulikoro" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.793, G=0.729, H=0.844
    L  =SUMIFS(I:I,C:C,C34653,B:B,B34653,E:E,"BCG")   <- as written in L34653  fmt #,##0
        values: L=74127.69
    I  EMPTY (no value, no formula)
[34654] A="GMB" | C:D="Gambia" | E="MCV1" | J="Gambia" | K="Koulikoro" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.737, G=0.668, H=0.803
    L  =SUMIFS(I:I,C:C,C34654,B:B,B34654,E:E,"BCG")   <- as written in L34654  fmt #,##0
        values: L=74413.64
    I  EMPTY (no value, no formula)
[34655] A="GMB" | C:D="Gambia" | E="MCV1" | J="Gambia" | K="Koulikoro" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.799, G=0.746, H=0.846
    L  =SUMIFS(I:I,C:C,C34655,B:B,B34655,E:E,"BCG")   <- as written in L34655  fmt #,##0
        values: L=74871.91
    I  EMPTY (no value, no formula)
[34656] A="GMB" | C:D="Gambia" | E="MCV1" | J="Gambia" | K="Koulikoro" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.804, G=0.754, H=0.852
    L  =SUMIFS(I:I,C:C,C34656,B:B,B34656,E:E,"BCG")   <- as written in L34656  fmt #,##0
        values: L=76079.09
    I  EMPTY (no value, no formula)
[34657] A="GMB" | C:D="Gambia" | E="MCV1" | J="Gambia" | K="Koulikoro" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.79, G=0.727, H=0.848
    L  =SUMIFS(I:I,C:C,C34657,B:B,B34657,E:E,"BCG")   <- as written in L34657  fmt #,##0
        values: L=77303.98
    I  EMPTY (no value, no formula)
[34713] A="GHA" | C:D="Ghana" | E="MCV1" | J="Ghana" | K="Mopti" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.897, G=0.849, H=0.931
    L  =SUMIFS(I:I,C:C,C34713,B:B,B34713,E:E,"BCG")   <- as written in L34713  fmt #,##0
        values: L=890289.54
    I  EMPTY (no value, no formula)
[34714] A="GHA" | C:D="Ghana" | E="MCV1" | J="Ghana" | K="Mopti" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.93, G=0.892, H=0.957
    L  =SUMIFS(I:I,C:C,C34714,B:B,B34714,E:E,"BCG")   <- as written in L34714  fmt #,##0
        values: L=883552.38
    I  EMPTY (no value, no formula)
[34715] A="GHA" | C:D="Ghana" | E="MCV1" | J="Ghana" | K="Mopti" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.923, G=0.868, H=0.955
    L  =SUMIFS(I:I,C:C,C34715,B:B,B34715,E:E,"BCG")   <- as written in L34715  fmt #,##0
        values: L=878910.91
    I  EMPTY (no value, no formula)
[34716] A="GHA" | C:D="Ghana" | E="MCV1" | J="Ghana" | K="Mopti" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.948, G=0.903, H=0.975
    L  =SUMIFS(I:I,C:C,C34716,B:B,B34716,E:E,"BCG")   <- as written in L34716  fmt #,##0
        values: L=881938.73
    I  EMPTY (no value, no formula)
[34717] A="GHA" | C:D="Ghana" | E="MCV1" | J="Ghana" | K="Mopti" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.957, G=0.919, H=0.98
    L  =SUMIFS(I:I,C:C,C34717,B:B,B34717,E:E,"BCG")   <- as written in L34717  fmt #,##0
        values: L=884527.42
    I  EMPTY (no value, no formula)
[34903] A="GIN" | C:D="Guinea" | E="MCV1" | J="Guinea" | K="Marshall Islands"
    B,F:H  entered values: B=2021, F=0.615, G=0.551, H=0.679
    L  =SUMIFS(I:I,C:C,C34903,B:B,B34903,E:E,"BCG")   <- as written in L34903  fmt #,##0
        values: L=566110.94
    I  EMPTY (no value, no formula)
[34904] A="GIN" | C:D="Guinea" | E="MCV1" | J="Guinea" | K="Marshall Islands"
    B,F:H  entered values: B=2022, F=0.544, G=0.474, H=0.614
    L  =SUMIFS(I:I,C:C,C34904,B:B,B34904,E:E,"BCG")   <- as written in L34904  fmt #,##0
        values: L=586356.15
    I  EMPTY (no value, no formula)
[34905] A="GIN" | C:D="Guinea" | E="MCV1" | J="Guinea" | K="Marshall Islands"
    B,F:H  entered values: B=2023, F=0.617, G=0.54, H=0.682
    L  =SUMIFS(I:I,C:C,C34905,B:B,B34905,E:E,"BCG")   <- as written in L34905  fmt #,##0
        values: L=607605.6
    I  EMPTY (no value, no formula)
[34906] A="GIN" | C:D="Guinea" | E="MCV1" | J="Guinea" | K="Marshall Islands"
    B,F:H  entered values: B=2024, F=0.708, G=0.625, H=0.776
    L  =SUMIFS(I:I,C:C,C34906,B:B,B34906,E:E,"BCG")   <- as written in L34906  fmt #,##0
        values: L=632938.06
    I  EMPTY (no value, no formula)
[34907] A="GIN" | C:D="Guinea" | E="MCV1" | J="Guinea" | K="Marshall Islands"
    B,F:H  entered values: B=2025, F=0.719, G=0.616, H=0.807
    L  =SUMIFS(I:I,C:C,C34907,B:B,B34907,E:E,"BCG")   <- as written in L34907  fmt #,##0
        values: L=657846.12
    I  EMPTY (no value, no formula)
[34963] A="GNB" | C:D="Guinea-Bissau" | E="MCV1" | J="Guinea-Bissau" | K="Adrar" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.737, G=0.676, H=0.796
    L  =SUMIFS(I:I,C:C,C34963,B:B,B34963,E:E,"BCG")   <- as written in L34963  fmt #,##0
        values: L=70362.32
    I  EMPTY (no value, no formula)
[34964] A="GNB" | C:D="Guinea-Bissau" | E="MCV1" | J="Guinea-Bissau" | K="Adrar" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.827, G=0.783, H=0.868
    L  =SUMIFS(I:I,C:C,C34964,B:B,B34964,E:E,"BCG")   <- as written in L34964  fmt #,##0
        values: L=70672.42
    I  EMPTY (no value, no formula)
[34965] A="GNB" | C:D="Guinea-Bissau" | E="MCV1" | J="Guinea-Bissau" | K="Adrar" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.819, G=0.771, H=0.861
    L  =SUMIFS(I:I,C:C,C34965,B:B,B34965,E:E,"BCG")   <- as written in L34965  fmt #,##0
        values: L=71046.18
    I  EMPTY (no value, no formula)
[34966] A="GNB" | C:D="Guinea-Bissau" | E="MCV1" | J="Guinea-Bissau" | K="Adrar" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.805, G=0.75, H=0.852
    L  =SUMIFS(I:I,C:C,C34966,B:B,B34966,E:E,"BCG")   <- as written in L34966  fmt #,##0
        values: L=71932.41
    I  EMPTY (no value, no formula)
[34967] A="GNB" | C:D="Guinea-Bissau" | E="MCV1" | J="Guinea-Bissau" | K="Adrar" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.788, G=0.712, H=0.855
    L  =SUMIFS(I:I,C:C,C34967,B:B,B34967,E:E,"BCG")   <- as written in L34967  fmt #,##0
        values: L=72856.2
    I  EMPTY (no value, no formula)
[36038] A="KEN" | C:D="Kenya" | E="MCV1" | J="Kenya" | K="Mexico"
    B,F:H  entered values: B=2021, F=0.865, G=0.815, H=0.903
    L  =SUMIFS(I:I,C:C,C36038,B:B,B36038,E:E,"BCG")   <- as written in L36038  fmt #,##0
        values: L=1216236.67
    I  EMPTY (no value, no formula)
[36039] A="KEN" | C:D="Kenya" | E="MCV1" | J="Kenya" | K="Mexico"
    B,F:H  entered values: B=2022, F=0.85, G=0.801, H=0.886
    L  =SUMIFS(I:I,C:C,C36039,B:B,B36039,E:E,"BCG")   <- as written in L36039  fmt #,##0
        values: L=1190385.7
    I  EMPTY (no value, no formula)
[36040] A="KEN" | C:D="Kenya" | E="MCV1" | J="Kenya" | K="Mexico"
    B,F:H  entered values: B=2023, F=0.833, G=0.79, H=0.874
    L  =SUMIFS(I:I,C:C,C36040,B:B,B36040,E:E,"BCG")   <- as written in L36040  fmt #,##0
        values: L=1169529
    I  EMPTY (no value, no formula)
[36041] A="KEN" | C:D="Kenya" | E="MCV1" | J="Kenya" | K="Mexico"
    B,F:H  entered values: B=2024, F=0.817, G=0.754, H=0.866
    L  =SUMIFS(I:I,C:C,C36041,B:B,B36041,E:E,"BCG")   <- as written in L36041  fmt #,##0
        values: L=1167990.49
    I  EMPTY (no value, no formula)
[36042] A="KEN" | C:D="Kenya" | E="MCV1" | J="Kenya" | K="Mexico"
    B,F:H  entered values: B=2025, F=0.807, G=0.721, H=0.865
    L  =SUMIFS(I:I,C:C,C36042,B:B,B36042,E:E,"BCG")   <- as written in L36042  fmt #,##0
        values: L=1166583.75
    I  EMPTY (no value, no formula)
[36478] A="LBR" | C:D="Liberia" | E="MCV1" | J="Liberia" | K="Tabasco"
    B,F:H  entered values: B=2021, F=0.685, G=0.557, H=0.79
    L  =SUMIFS(I:I,C:C,C36478,B:B,B36478,E:E,"BCG")   <- as written in L36478  fmt #,##0
        values: L=166463.85
    I  EMPTY (no value, no formula)
[36479] A="LBR" | C:D="Liberia" | E="MCV1" | J="Liberia" | K="Tabasco"
    B,F:H  entered values: B=2022, F=0.787, G=0.684, H=0.875
    L  =SUMIFS(I:I,C:C,C36479,B:B,B36479,E:E,"BCG")   <- as written in L36479  fmt #,##0
        values: L=167222.04
    I  EMPTY (no value, no formula)
[36480] A="LBR" | C:D="Liberia" | E="MCV1" | J="Liberia" | K="Tabasco"
    B,F:H  entered values: B=2023, F=0.796, G=0.673, H=0.891
    L  =SUMIFS(I:I,C:C,C36480,B:B,B36480,E:E,"BCG")   <- as written in L36480  fmt #,##0
        values: L=167387.66
    I  EMPTY (no value, no formula)
[36481] A="LBR" | C:D="Liberia" | E="MCV1" | J="Liberia" | K="Tabasco"
    B,F:H  entered values: B=2024, F=0.776, G=0.621, H=0.884
    L  =SUMIFS(I:I,C:C,C36481,B:B,B36481,E:E,"BCG")   <- as written in L36481  fmt #,##0
        values: L=169285.04
    I  EMPTY (no value, no formula)
[36482] A="LBR" | C:D="Liberia" | E="MCV1" | J="Liberia" | K="Tabasco"
    B,F:H  entered values: B=2025, F=0.778, G=0.599, H=0.892
    L  =SUMIFS(I:I,C:C,C36482,B:B,B36482,E:E,"BCG")   <- as written in L36482  fmt #,##0
        values: L=171438.47
    I  EMPTY (no value, no formula)
[36663] A="MWI" | C:D="Malawi" | E="MCV1" | J="Malawi" | K="Zacatecas"
    B,F:H  entered values: B=2021, F=0.927, G=0.891, H=0.952
    L  =SUMIFS(I:I,C:C,C36663,B:B,B36663,E:E,"BCG")   <- as written in L36663  fmt #,##0
        values: L=599536.12
    I  EMPTY (no value, no formula)
[36664] A="MWI" | C:D="Malawi" | E="MCV1" | J="Malawi" | K="Zacatecas"
    B,F:H  entered values: B=2022, F=0.88, G=0.825, H=0.922
    L  =SUMIFS(I:I,C:C,C36664,B:B,B36664,E:E,"BCG")   <- as written in L36664  fmt #,##0
        values: L=600364.9
    I  EMPTY (no value, no formula)
[36665] A="MWI" | C:D="Malawi" | E="MCV1" | J="Malawi" | K="Zacatecas"
    B,F:H  entered values: B=2023, F=0.91, G=0.865, H=0.943
    L  =SUMIFS(I:I,C:C,C36665,B:B,B36665,E:E,"BCG")   <- as written in L36665  fmt #,##0
        values: L=602576.31
    I  EMPTY (no value, no formula)
[36666] A="MWI" | C:D="Malawi" | E="MCV1" | J="Malawi" | K="Zacatecas"
    B,F:H  entered values: B=2024, F=0.926, G=0.883, H=0.957
    L  =SUMIFS(I:I,C:C,C36666,B:B,B36666,E:E,"BCG")   <- as written in L36666  fmt #,##0
        values: L=611820.66
    I  EMPTY (no value, no formula)
[36667] A="MWI" | C:D="Malawi" | E="MCV1" | J="Malawi" | K="Zacatecas"
    B,F:H  entered values: B=2025, F=0.926, G=0.87, H=0.962
    L  =SUMIFS(I:I,C:C,C36667,B:B,B36667,E:E,"BCG")   <- as written in L36667  fmt #,##0
        values: L=620889.82
    I  EMPTY (no value, no formula)
[36793] A="MLI" | C:D="Mali" | E="MCV1" | J="Mali" | K="Basarabeasca"
    B,F:H  entered values: B=2021, F=0.697, G=0.601, H=0.756
    L  =SUMIFS(I:I,C:C,C36793,B:B,B36793,E:E,"BCG")   <- as written in L36793  fmt #,##0
        values: L=957505.97
    I  EMPTY (no value, no formula)
[36794] A="MLI" | C:D="Mali" | E="MCV1" | J="Mali" | K="Basarabeasca"
    B,F:H  entered values: B=2022, F=0.689, G=0.629, H=0.742
    L  =SUMIFS(I:I,C:C,C36794,B:B,B36794,E:E,"BCG")   <- as written in L36794  fmt #,##0
        values: L=978634.23
    I  EMPTY (no value, no formula)
[36795] A="MLI" | C:D="Mali" | E="MCV1" | J="Mali" | K="Basarabeasca"
    B,F:H  entered values: B=2023, F=0.697, G=0.631, H=0.753
    L  =SUMIFS(I:I,C:C,C36795,B:B,B36795,E:E,"BCG")   <- as written in L36795  fmt #,##0
        values: L=999059.41
    I  EMPTY (no value, no formula)
[36796] A="MLI" | C:D="Mali" | E="MCV1" | J="Mali" | K="Basarabeasca"
    B,F:H  entered values: B=2024, F=0.677, G=0.597, H=0.745
    L  =SUMIFS(I:I,C:C,C36796,B:B,B36796,E:E,"BCG")   <- as written in L36796  fmt #,##0
        values: L=1024076.81
    I  EMPTY (no value, no formula)
[36797] A="MLI" | C:D="Mali" | E="MCV1" | J="Mali" | K="Basarabeasca"
    B,F:H  entered values: B=2025, F=0.687, G=0.587, H=0.773
    L  =SUMIFS(I:I,C:C,C36797,B:B,B36797,E:E,"BCG")   <- as written in L36797  fmt #,##0
        values: L=1048806.76
    I  EMPTY (no value, no formula)
[37508] A="MOZ" | C:D="Mozambique" | E="MCV1" | J="Mozambique" | K="Leova"
    B,F:H  entered values: B=2021, F=0.664, G=0.631, H=0.7
    L  =SUMIFS(I:I,C:C,C37508,B:B,B37508,E:E,"BCG")   <- as written in L37508  fmt #,##0
        values: L=1135612.3
    I  EMPTY (no value, no formula)
[37509] A="MOZ" | C:D="Mozambique" | E="MCV1" | J="Mozambique" | K="Leova"
    B,F:H  entered values: B=2022, F=0.685, G=0.648, H=0.721
    L  =SUMIFS(I:I,C:C,C37509,B:B,B37509,E:E,"BCG")   <- as written in L37509  fmt #,##0
        values: L=1149758.49
    I  EMPTY (no value, no formula)
[37510] A="MOZ" | C:D="Mozambique" | E="MCV1" | J="Mozambique" | K="Leova"
    B,F:H  entered values: B=2023, F=0.705, G=0.667, H=0.74
    L  =SUMIFS(I:I,C:C,C37510,B:B,B37510,E:E,"BCG")   <- as written in L37510  fmt #,##0
        values: L=1165579.37
    I  EMPTY (no value, no formula)
[37511] A="MOZ" | C:D="Mozambique" | E="MCV1" | J="Mozambique" | K="Leova"
    B,F:H  entered values: B=2024, F=0.731, G=0.694, H=0.771
    L  =SUMIFS(I:I,C:C,C37511,B:B,B37511,E:E,"BCG")   <- as written in L37511  fmt #,##0
        values: L=1189731.62
    I  EMPTY (no value, no formula)
[37512] A="MOZ" | C:D="Mozambique" | E="MCV1" | J="Mozambique" | K="Leova"
    B,F:H  entered values: B=2025, F=0.732, G=0.678, H=0.787
    L  =SUMIFS(I:I,C:C,C37512,B:B,B37512,E:E,"BCG")   <- as written in L37512  fmt #,##0
        values: L=1214628.09
    I  EMPTY (no value, no formula)
[37878] A="NER" | C:D="Niger" | E="MCV1" | J="Niger" | K="Străşeni"
    B,F:H  entered values: B=2021, F=0.632, G=0.561, H=0.698
    L  =SUMIFS(I:I,C:C,C37878,B:B,B37878,E:E,"BCG")   <- as written in L37878  fmt #,##0
        values: L=1107365.33
    I  EMPTY (no value, no formula)
[37879] A="NER" | C:D="Niger" | E="MCV1" | J="Niger" | K="Străşeni"
    B,F:H  entered values: B=2022, F=0.536, G=0.457, H=0.609
    L  =SUMIFS(I:I,C:C,C37879,B:B,B37879,E:E,"BCG")   <- as written in L37879  fmt #,##0
        values: L=1146632.36
    I  EMPTY (no value, no formula)
[37880] A="NER" | C:D="Niger" | E="MCV1" | J="Niger" | K="Străşeni"
    B,F:H  entered values: B=2023, F=0.642, G=0.561, H=0.715
    L  =SUMIFS(I:I,C:C,C37880,B:B,B37880,E:E,"BCG")   <- as written in L37880  fmt #,##0
        values: L=1187663.99
    I  EMPTY (no value, no formula)
[37881] A="NER" | C:D="Niger" | E="MCV1" | J="Niger" | K="Străşeni"
    B,F:H  entered values: B=2024, F=0.635, G=0.533, H=0.717
    L  =SUMIFS(I:I,C:C,C37881,B:B,B37881,E:E,"BCG")   <- as written in L37881  fmt #,##0
        values: L=1233896.04
    I  EMPTY (no value, no formula)
[37882] A="NER" | C:D="Niger" | E="MCV1" | J="Niger" | K="Străşeni"
    B,F:H  entered values: B=2025, F=0.656, G=0.543, H=0.755
    L  =SUMIFS(I:I,C:C,C37882,B:B,B37882,E:E,"BCG")   <- as written in L37882  fmt #,##0
        values: L=1281767.53
    I  EMPTY (no value, no formula)
[38033] A="NGA" | C:D="Nigeria" | E="MCV1" | J="Nigeria" | K="Ungheni"
    B,F:H  entered values: B=2021, F=0.577, G=0.508, H=0.644
    L  =SUMIFS(I:I,C:C,C38033,B:B,B38033,E:E,"BCG")   <- as written in L38033  fmt #,##0
        values: L=7944839.74
    I  EMPTY (no value, no formula)
[38034] A="NGA" | C:D="Nigeria" | E="MCV1" | J="Nigeria" | K="Ungheni"
    B,F:H  entered values: B=2022, F=0.557, G=0.486, H=0.628
    L  =SUMIFS(I:I,C:C,C38034,B:B,B38034,E:E,"BCG")   <- as written in L38034  fmt #,##0
        values: L=7978229.28
    I  EMPTY (no value, no formula)
[38035] A="NGA" | C:D="Nigeria" | E="MCV1" | J="Nigeria" | K="Ungheni"
    B,F:H  entered values: B=2023, F=0.557, G=0.479, H=0.633
    L  =SUMIFS(I:I,C:C,C38035,B:B,B38035,E:E,"BCG")   <- as written in L38035  fmt #,##0
        values: L=8026616.36
    I  EMPTY (no value, no formula)
[38036] A="NGA" | C:D="Nigeria" | E="MCV1" | J="Nigeria" | K="Ungheni"
    B,F:H  entered values: B=2024, F=0.555, G=0.453, H=0.643
    L  =SUMIFS(I:I,C:C,C38036,B:B,B38036,E:E,"BCG")   <- as written in L38036  fmt #,##0
        values: L=8160523.89
    I  EMPTY (no value, no formula)
[38037] A="NGA" | C:D="Nigeria" | E="MCV1" | J="Nigeria" | K="Ungheni"
    B,F:H  entered values: B=2025, F=0.56, G=0.428, H=0.664
    L  =SUMIFS(I:I,C:C,C38037,B:B,B38037,E:E,"BCG")   <- as written in L38037  fmt #,##0
        values: L=8306029.26
    I  EMPTY (no value, no formula)
[39163] A="SEN" | C:D="Senegal" | E="MCV1" | J="Senegal" | K="Oriental"
    B,F:H  entered values: B=2021, F=0.859, G=0.817, H=0.896
    L  =SUMIFS(I:I,C:C,C39163,B:B,B39163,E:E,"BCG")   <- as written in L39163  fmt #,##0
        values: L=528232.49
    I  EMPTY (no value, no formula)
[39164] A="SEN" | C:D="Senegal" | E="MCV1" | J="Senegal" | K="Oriental"
    B,F:H  entered values: B=2022, F=0.795, G=0.744, H=0.837
    L  =SUMIFS(I:I,C:C,C39164,B:B,B39164,E:E,"BCG")   <- as written in L39164  fmt #,##0
        values: L=535892
    I  EMPTY (no value, no formula)
[39165] A="SEN" | C:D="Senegal" | E="MCV1" | J="Senegal" | K="Oriental"
    B,F:H  entered values: B=2023, F=0.718, G=0.654, H=0.777
    L  =SUMIFS(I:I,C:C,C39165,B:B,B39165,E:E,"BCG")   <- as written in L39165  fmt #,##0
        values: L=544303.35
    I  EMPTY (no value, no formula)
[39166] A="SEN" | C:D="Senegal" | E="MCV1" | J="Senegal" | K="Oriental"
    B,F:H  entered values: B=2024, F=0.848, G=0.794, H=0.893
    L  =SUMIFS(I:I,C:C,C39166,B:B,B39166,E:E,"BCG")   <- as written in L39166  fmt #,##0
        values: L=558028.19
    I  EMPTY (no value, no formula)
[39167] A="SEN" | C:D="Senegal" | E="MCV1" | J="Senegal" | K="Oriental"
    B,F:H  entered values: B=2025, F=0.86, G=0.789, H=0.911
    L  =SUMIFS(I:I,C:C,C39167,B:B,B39167,E:E,"BCG")   <- as written in L39167  fmt #,##0
        values: L=572422.47
    I  EMPTY (no value, no formula)
[39208] A="SLE" | C:D="Sierra Leone" | E="MCV1" | J="Sierra Leone" | K="Rabat - Salé - Zemmour - Zaer"
    B,F:H  entered values: B=2021, F=0.829, G=0.762, H=0.878
    L  =SUMIFS(I:I,C:C,C39208,B:B,B39208,E:E,"BCG")   <- as written in L39208  fmt #,##0
        values: L=237713.09
    I  EMPTY (no value, no formula)
[39209] A="SLE" | C:D="Sierra Leone" | E="MCV1" | J="Sierra Leone" | K="Rabat - Salé - Zemmour - Zaer"
    B,F:H  entered values: B=2022, F=0.842, G=0.779, H=0.887
    L  =SUMIFS(I:I,C:C,C39209,B:B,B39209,E:E,"BCG")   <- as written in L39209  fmt #,##0
        values: L=235861.11
    I  EMPTY (no value, no formula)
[39210] A="SLE" | C:D="Sierra Leone" | E="MCV1" | J="Sierra Leone" | K="Rabat - Salé - Zemmour - Zaer"
    B,F:H  entered values: B=2023, F=0.887, G=0.837, H=0.92
    L  =SUMIFS(I:I,C:C,C39210,B:B,B39210,E:E,"BCG")   <- as written in L39210  fmt #,##0
        values: L=234189.87
    I  EMPTY (no value, no formula)
[39211] A="SLE" | C:D="Sierra Leone" | E="MCV1" | J="Sierra Leone" | K="Rabat - Salé - Zemmour - Zaer"
    B,F:H  entered values: B=2024, F=0.888, G=0.832, H=0.927
    L  =SUMIFS(I:I,C:C,C39211,B:B,B39211,E:E,"BCG")   <- as written in L39211  fmt #,##0
        values: L=234286.75
    I  EMPTY (no value, no formula)
[39212] A="SLE" | C:D="Sierra Leone" | E="MCV1" | J="Sierra Leone" | K="Rabat - Salé - Zemmour - Zaer"
    B,F:H  entered values: B=2025, F=0.889, G=0.82, H=0.936
    L  =SUMIFS(I:I,C:C,C39212,B:B,B39212,E:E,"BCG")   <- as written in L39212  fmt #,##0
        values: L=234196.2
    I  EMPTY (no value, no formula)
[39413] A="SSD" | C:D="South Sudan" | E="MCV1" | J="South Sudan" | K="Gaza" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.475, G=0.302, H=0.647
    L  =SUMIFS(I:I,C:C,C39413,B:B,B39413,E:E,"BCG")   <- as written in L39413  fmt #,##0
        values: L=297612.67
    I  EMPTY (no value, no formula)
[39414] A="SSD" | C:D="South Sudan" | E="MCV1" | J="South Sudan" | K="Gaza" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.482, G=0.289, H=0.674
    L  =SUMIFS(I:I,C:C,C39414,B:B,B39414,E:E,"BCG")   <- as written in L39414  fmt #,##0
        values: L=298258.66
    I  EMPTY (no value, no formula)
[39415] A="SSD" | C:D="South Sudan" | E="MCV1" | J="South Sudan" | K="Gaza" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.479, G=0.249, H=0.694
    L  =SUMIFS(I:I,C:C,C39415,B:B,B39415,E:E,"BCG")   <- as written in L39415  fmt #,##0
        values: L=298738.49
    I  EMPTY (no value, no formula)
[39416] A="SSD" | C:D="South Sudan" | E="MCV1" | J="South Sudan" | K="Gaza" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.456, G=0.216, H=0.706
    L  =SUMIFS(I:I,C:C,C39416,B:B,B39416,E:E,"BCG")   <- as written in L39416  fmt #,##0
        values: L=306610.48
    I  EMPTY (no value, no formula)
[39417] A="SSD" | C:D="South Sudan" | E="MCV1" | J="South Sudan" | K="Gaza" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.458, G=0.208, H=0.743
    L  =SUMIFS(I:I,C:C,C39417,B:B,B39417,E:E,"BCG")   <- as written in L39417  fmt #,##0
        values: L=316876.91
    I  EMPTY (no value, no formula)
[39573] A="SDN" | C:D="Sudan" | E="MCV1" | J="Sudan" | K="Mozambique" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.76, G=0.692, H=0.819
    L  =SUMIFS(I:I,C:C,C39573,B:B,B39573,E:E,"BCG")   <- as written in L39573  fmt #,##0
        values: L=1030564.97
    I  EMPTY (no value, no formula)
[39574] A="SDN" | C:D="Sudan" | E="MCV1" | J="Sudan" | K="Mozambique" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.759, G=0.699, H=0.816
    L  =SUMIFS(I:I,C:C,C39574,B:B,B39574,E:E,"BCG")   <- as written in L39574  fmt #,##0
        values: L=1015074.48
    I  EMPTY (no value, no formula)
[39575] A="SDN" | C:D="Sudan" | E="MCV1" | J="Sudan" | K="Mozambique" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.452, G=0.382, H=0.527
    L  =SUMIFS(I:I,C:C,C39575,B:B,B39575,E:E,"BCG")   <- as written in L39575  fmt #,##0
        values: L=1003088.99
    I  EMPTY (no value, no formula)
[39576] A="SDN" | C:D="Sudan" | E="MCV1" | J="Sudan" | K="Mozambique" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.442, G=0.372, H=0.528
    L  =SUMIFS(I:I,C:C,C39576,B:B,B39576,E:E,"BCG")   <- as written in L39576  fmt #,##0
        values: L=986223.14
    I  EMPTY (no value, no formula)
[39577] A="SDN" | C:D="Sudan" | E="MCV1" | J="Sudan" | K="Mozambique" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.653, G=0.564, H=0.747
    L  =SUMIFS(I:I,C:C,C39577,B:B,B39577,E:E,"BCG")   <- as written in L39577  fmt #,##0
        values: L=952506.29
    I  EMPTY (no value, no formula)
[40428] A="TGO" | C:D="Togo" | E="MCV1" | J="Togo" | K="Yangon" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.793, G=0.74, H=0.84
    L  =SUMIFS(I:I,C:C,C40428,B:B,B40428,E:E,"BCG")   <- as written in L40428  fmt #,##0
        values: L=232041.4
    I  EMPTY (no value, no formula)
[40429] A="TGO" | C:D="Togo" | E="MCV1" | J="Togo" | K="Yangon" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.797, G=0.742, H=0.845
    L  =SUMIFS(I:I,C:C,C40429,B:B,B40429,E:E,"BCG")   <- as written in L40429  fmt #,##0
        values: L=228735.17
    I  EMPTY (no value, no formula)
[40430] A="TGO" | C:D="Togo" | E="MCV1" | J="Togo" | K="Yangon" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.792, G=0.742, H=0.847
    L  =SUMIFS(I:I,C:C,C40430,B:B,B40430,E:E,"BCG")   <- as written in L40430  fmt #,##0
        values: L=226132.15
    I  EMPTY (no value, no formula)
[40431] A="TGO" | C:D="Togo" | E="MCV1" | J="Togo" | K="Yangon" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.779, G=0.717, H=0.845
    L  =SUMIFS(I:I,C:C,C40431,B:B,B40431,E:E,"BCG")   <- as written in L40431  fmt #,##0
        values: L=226359.24
    I  EMPTY (no value, no formula)
[40432] A="TGO" | C:D="Togo" | E="MCV1" | J="Togo" | K="Yangon" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.779, G=0.696, H=0.868
    L  =SUMIFS(I:I,C:C,C40432,B:B,B40432,E:E,"BCG")   <- as written in L40432  fmt #,##0
        values: L=227030.25
    I  EMPTY (no value, no formula)
[41318] A="UGA" | C:D="Uganda" | E="MCV1" | J="Uganda" | K="Netherlands"
    B,F:H  entered values: B=2021, F=0.833, G=0.784, H=0.872
    L  =SUMIFS(I:I,C:C,C41318,B:B,B41318,E:E,"BCG")   <- as written in L41318  fmt #,##0
        values: L=1616524.19
    I  EMPTY (no value, no formula)
[41319] A="UGA" | C:D="Uganda" | E="MCV1" | J="Uganda" | K="Netherlands"
    B,F:H  entered values: B=2022, F=0.848, G=0.806, H=0.889
    L  =SUMIFS(I:I,C:C,C41319,B:B,B41319,E:E,"BCG")   <- as written in L41319  fmt #,##0
        values: L=1631296.62
    I  EMPTY (no value, no formula)
[41320] A="UGA" | C:D="Uganda" | E="MCV1" | J="Uganda" | K="Netherlands"
    B,F:H  entered values: B=2023, F=0.847, G=0.794, H=0.892
    L  =SUMIFS(I:I,C:C,C41320,B:B,B41320,E:E,"BCG")   <- as written in L41320  fmt #,##0
        values: L=1647780.69
    I  EMPTY (no value, no formula)
[41321] A="UGA" | C:D="Uganda" | E="MCV1" | J="Uganda" | K="Netherlands"
    B,F:H  entered values: B=2024, F=0.85, G=0.792, H=0.905
    L  =SUMIFS(I:I,C:C,C41321,B:B,B41321,E:E,"BCG")   <- as written in L41321  fmt #,##0
        values: L=1679061.51
    I  EMPTY (no value, no formula)
[41322] A="UGA" | C:D="Uganda" | E="MCV1" | J="Uganda" | K="Netherlands"
    B,F:H  entered values: B=2025, F=0.845, G=0.768, H=0.913
    L  =SUMIFS(I:I,C:C,C41322,B:B,B41322,E:E,"BCG")   <- as written in L41322  fmt #,##0
        values: L=1709867.88
    I  EMPTY (no value, no formula)
[42068] A="ZMB" | C:D="Zambia" | E="MCV1" | J="Zambia" | K="Dosso" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0.906, G=0.867, H=0.936
    L  =SUMIFS(I:I,C:C,C42068,B:B,B42068,E:E,"BCG")   <- as written in L42068  fmt #,##0
        values: L=633901.8
    I  EMPTY (no value, no formula)
[42069] A="ZMB" | C:D="Zambia" | E="MCV1" | J="Zambia" | K="Dosso" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.92, G=0.886, H=0.945
    L  =SUMIFS(I:I,C:C,C42069,B:B,B42069,E:E,"BCG")   <- as written in L42069  fmt #,##0
        values: L=634592.81
    I  EMPTY (no value, no formula)
[42070] A="ZMB" | C:D="Zambia" | E="MCV1" | J="Zambia" | K="Dosso" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.864, G=0.813, H=0.908
    L  =SUMIFS(I:I,C:C,C42070,B:B,B42070,E:E,"BCG")   <- as written in L42070  fmt #,##0
        values: L=636730.26
    I  EMPTY (no value, no formula)
[42071] A="ZMB" | C:D="Zambia" | E="MCV1" | J="Zambia" | K="Dosso" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.891, G=0.833, H=0.929
    L  =SUMIFS(I:I,C:C,C42071,B:B,B42071,E:E,"BCG")   <- as written in L42071  fmt #,##0
        values: L=647268.25
    I  EMPTY (no value, no formula)
[42072] A="ZMB" | C:D="Zambia" | E="MCV1" | J="Zambia" | K="Dosso" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.885, G=0.802, H=0.932
    L  =SUMIFS(I:I,C:C,C42072,B:B,B42072,E:E,"BCG")   <- as written in L42072  fmt #,##0
        values: L=658721.02
    I  EMPTY (no value, no formula)
[42563] A="AGO" | C:D="Angola" | E="MCV2" | J="Angola" | K="Borno" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.351, G=0.299, H=0.399
    L  =SUMIFS(I:I,C:C,C42563,B:B,B42563,E:E,"BCG")   <- as written in L42563  fmt #,##0
        values: L=1186276.74
    I  EMPTY (no value, no formula)
[42564] A="AGO" | C:D="Angola" | E="MCV2" | J="Angola" | K="Borno" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.361, G=0.305, H=0.417
    L  =SUMIFS(I:I,C:C,C42564,B:B,B42564,E:E,"BCG")   <- as written in L42564  fmt #,##0
        values: L=1208643.25
    I  EMPTY (no value, no formula)
[42565] A="AGO" | C:D="Angola" | E="MCV2" | J="Angola" | K="Borno" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.419, G=0.366, H=0.479
    L  =SUMIFS(I:I,C:C,C42565,B:B,B42565,E:E,"BCG")   <- as written in L42565  fmt #,##0
        values: L=1233023.87
    I  EMPTY (no value, no formula)
[42566] A="AGO" | C:D="Angola" | E="MCV2" | J="Angola" | K="Borno" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.412, G=0.352, H=0.476
    L  =SUMIFS(I:I,C:C,C42566,B:B,B42566,E:E,"BCG")   <- as written in L42566  fmt #,##0
        values: L=1267934.22
    I  EMPTY (no value, no formula)
[42567] A="AGO" | C:D="Angola" | E="MCV2" | J="Angola" | K="Borno" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.444, G=0.374, H=0.523
    L  =SUMIFS(I:I,C:C,C42567,B:B,B42567,E:E,"BCG")   <- as written in L42567  fmt #,##0
        values: L=1304705.21
    I  EMPTY (no value, no formula)
[42913] A="BEN" | C:D="Benin" | E="MCV2" | J="Benin" | K="Jigawa" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C42913,B:B,B42913,E:E,"BCG")   <- as written in L42913  fmt #,##0
        values: L=481467.21
    I  EMPTY (no value, no formula)
[42914] A="BEN" | C:D="Benin" | E="MCV2" | J="Benin" | K="Jigawa" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C42914,B:B,B42914,E:E,"BCG")   <- as written in L42914  fmt #,##0
        values: L=487418.12
    I  EMPTY (no value, no formula)
[42915] A="BEN" | C:D="Benin" | E="MCV2" | J="Benin" | K="Jigawa" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C42915,B:B,B42915,E:E,"BCG")   <- as written in L42915  fmt #,##0
        values: L=494046.97
    I  EMPTY (no value, no formula)
[42916] A="BEN" | C:D="Benin" | E="MCV2" | J="Benin" | K="Jigawa" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C42916,B:B,B42916,E:E,"BCG")   <- as written in L42916  fmt #,##0
        values: L=504603.54
    I  EMPTY (no value, no formula)
[42917] A="BEN" | C:D="Benin" | E="MCV2" | J="Benin" | K="Jigawa" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.165, G=0.094, H=0.262
    L  =SUMIFS(I:I,C:C,C42917,B:B,B42917,E:E,"BCG")   <- as written in L42917  fmt #,##0
        values: L=515414.91
    I  EMPTY (no value, no formula)
[43148] A="BFA" | C:D="Burkina Faso" | E="MCV2" | J="Burkina Faso" | K="Lagos" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.701, G=0.602, H=0.776
    L  =SUMIFS(I:I,C:C,C43148,B:B,B43148,E:E,"BCG")   <- as written in L43148  fmt #,##0
        values: L=920759.47
    I  EMPTY (no value, no formula)
[43149] A="BFA" | C:D="Burkina Faso" | E="MCV2" | J="Burkina Faso" | K="Lagos" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.695, G=0.544, H=0.797
    L  =SUMIFS(I:I,C:C,C43149,B:B,B43149,E:E,"BCG")   <- as written in L43149  fmt #,##0
        values: L=943402.15
    I  EMPTY (no value, no formula)
[43150] A="BFA" | C:D="Burkina Faso" | E="MCV2" | J="Burkina Faso" | K="Lagos" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.697, G=0.549, H=0.813
    L  =SUMIFS(I:I,C:C,C43150,B:B,B43150,E:E,"BCG")   <- as written in L43150  fmt #,##0
        values: L=967051.35
    I  EMPTY (no value, no formula)
[43151] A="BFA" | C:D="Burkina Faso" | E="MCV2" | J="Burkina Faso" | K="Lagos" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.729, G=0.587, H=0.846
    L  =SUMIFS(I:I,C:C,C43151,B:B,B43151,E:E,"BCG")   <- as written in L43151  fmt #,##0
        values: L=994495.08
    I  EMPTY (no value, no formula)
[43152] A="BFA" | C:D="Burkina Faso" | E="MCV2" | J="Burkina Faso" | K="Lagos" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.753, G=0.599, H=0.878
    L  =SUMIFS(I:I,C:C,C43152,B:B,B43152,E:E,"BCG")   <- as written in L43152  fmt #,##0
        values: L=1022077.52
    I  EMPTY (no value, no formula)
[43228] A="BDI" | C:D="Burundi" | E="MCV2" | J="Burundi" | K="Niger" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.842, G=0.789, H=0.887
    L  =SUMIFS(I:I,C:C,C43228,B:B,B43228,E:E,"BCG")   <- as written in L43228  fmt #,##0
        values: L=415905.56
    I  EMPTY (no value, no formula)
[43229] A="BDI" | C:D="Burundi" | E="MCV2" | J="Burundi" | K="Niger" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.841, G=0.782, H=0.887
    L  =SUMIFS(I:I,C:C,C43229,B:B,B43229,E:E,"BCG")   <- as written in L43229  fmt #,##0
        values: L=418229.45
    I  EMPTY (no value, no formula)
[43230] A="BDI" | C:D="Burundi" | E="MCV2" | J="Burundi" | K="Niger" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.811, G=0.746, H=0.866
    L  =SUMIFS(I:I,C:C,C43230,B:B,B43230,E:E,"BCG")   <- as written in L43230  fmt #,##0
        values: L=420910.16
    I  EMPTY (no value, no formula)
[43231] A="BDI" | C:D="Burundi" | E="MCV2" | J="Burundi" | K="Niger" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.812, G=0.747, H=0.874
    L  =SUMIFS(I:I,C:C,C43231,B:B,B43231,E:E,"BCG")   <- as written in L43231  fmt #,##0
        values: L=425019.21
    I  EMPTY (no value, no formula)
[43232] A="BDI" | C:D="Burundi" | E="MCV2" | J="Burundi" | K="Niger" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.807, G=0.727, H=0.874
    L  =SUMIFS(I:I,C:C,C43232,B:B,B43232,E:E,"BCG")   <- as written in L43232  fmt #,##0
        values: L=429762.52
    I  EMPTY (no value, no formula)
[43438] A="CMR" | C:D="Cameroon" | E="MCV2" | J="Cameroon" | K="Plateau" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.259, G=0.218, H=0.303
    L  =SUMIFS(I:I,C:C,C43438,B:B,B43438,E:E,"BCG")   <- as written in L43438  fmt #,##0
        values: L=1042819.99
    I  EMPTY (no value, no formula)
[43439] A="CMR" | C:D="Cameroon" | E="MCV2" | J="Cameroon" | K="Plateau" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.312, G=0.272, H=0.354
    L  =SUMIFS(I:I,C:C,C43439,B:B,B43439,E:E,"BCG")   <- as written in L43439  fmt #,##0
        values: L=1048791.28
    I  EMPTY (no value, no formula)
[43440] A="CMR" | C:D="Cameroon" | E="MCV2" | J="Cameroon" | K="Plateau" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.382, G=0.326, H=0.436
    L  =SUMIFS(I:I,C:C,C43440,B:B,B43440,E:E,"BCG")   <- as written in L43440  fmt #,##0
        values: L=1055613.13
    I  EMPTY (no value, no formula)
[43441] A="CMR" | C:D="Cameroon" | E="MCV2" | J="Cameroon" | K="Plateau" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.431, G=0.361, H=0.5
    L  =SUMIFS(I:I,C:C,C43441,B:B,B43441,E:E,"BCG")   <- as written in L43441  fmt #,##0
        values: L=1071439.45
    I  EMPTY (no value, no formula)
[43442] A="CMR" | C:D="Cameroon" | E="MCV2" | J="Cameroon" | K="Plateau" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.528, G=0.435, H=0.62
    L  =SUMIFS(I:I,C:C,C43442,B:B,B43442,E:E,"BCG")   <- as written in L43442  fmt #,##0
        values: L=1088151.8
    I  EMPTY (no value, no formula)
[43608] A="CAF" | C:D="Central African Republic" | E="MCV2" | J="Central African Republic" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43608,B:B,B43608,E:E,"BCG")   <- as written in L43608  fmt #,##0
        values: L=250984.74
    I  EMPTY (no value, no formula)
[43609] A="CAF" | C:D="Central African Republic" | E="MCV2" | J="Central African Republic" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43609,B:B,B43609,E:E,"BCG")   <- as written in L43609  fmt #,##0
        values: L=253778.67
    I  EMPTY (no value, no formula)
[43610] A="CAF" | C:D="Central African Republic" | E="MCV2" | J="Central African Republic" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43610,B:B,B43610,E:E,"BCG")   <- as written in L43610  fmt #,##0
        values: L=257523.15
    I  EMPTY (no value, no formula)
[43611] A="CAF" | C:D="Central African Republic" | E="MCV2" | J="Central African Republic" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43611,B:B,B43611,E:E,"BCG")   <- as written in L43611  fmt #,##0
        values: L=266417.28
    I  EMPTY (no value, no formula)
[43612] A="CAF" | C:D="Central African Republic" | E="MCV2" | J="Central African Republic" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43612,B:B,B43612,E:E,"BCG")   <- as written in L43612  fmt #,##0
        values: L=277338.26
    I  EMPTY (no value, no formula)
[43628] A="TCD" | C:D="Chad" | E="MCV2" | J="Chad" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C43628,B:B,B43628,E:E,"BCG")   <- as written in L43628  fmt #,##0
        values: L=817785.96
    I  EMPTY (no value, no formula)
[43629] A="TCD" | C:D="Chad" | E="MCV2" | J="Chad" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.036, G=0.021, H=0.055
    L  =SUMIFS(I:I,C:C,C43629,B:B,B43629,E:E,"BCG")   <- as written in L43629  fmt #,##0
        values: L=847040.12
    I  EMPTY (no value, no formula)
[43630] A="TCD" | C:D="Chad" | E="MCV2" | J="Chad" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.291, G=0.223, H=0.358
    L  =SUMIFS(I:I,C:C,C43630,B:B,B43630,E:E,"BCG")   <- as written in L43630  fmt #,##0
        values: L=877210.61
    I  EMPTY (no value, no formula)
[43631] A="TCD" | C:D="Chad" | E="MCV2" | J="Chad" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.477, G=0.406, H=0.537
    L  =SUMIFS(I:I,C:C,C43631,B:B,B43631,E:E,"BCG")   <- as written in L43631  fmt #,##0
        values: L=910133.39
    I  EMPTY (no value, no formula)
[43632] A="TCD" | C:D="Chad" | E="MCV2" | J="Chad" | K="Zamfara" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.557, G=0.47, H=0.629
    L  =SUMIFS(I:I,C:C,C43632,B:B,B43632,E:E,"BCG")   <- as written in L43632  fmt #,##0
        values: L=944400.25
    I  EMPTY (no value, no formula)
[44053] A="CIV" | C:D="Cote d'Ivoire" | E="MCV2" | J="Côte d'Ivoire" | K="Sindh" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C44053,B:B,B44053,E:E,"BCG")   <- as written in L44053  fmt #,##0
        values: L=1025199.11
    I  EMPTY (no value, no formula)
[44054] A="CIV" | C:D="Cote d'Ivoire" | E="MCV2" | J="Côte d'Ivoire" | K="Sindh" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.144, G=0.103, H=0.193
    L  =SUMIFS(I:I,C:C,C44054,B:B,B44054,E:E,"BCG")   <- as written in L44054  fmt #,##0
        values: L=1053933.19
    I  EMPTY (no value, no formula)
[44055] A="CIV" | C:D="Cote d'Ivoire" | E="MCV2" | J="Côte d'Ivoire" | K="Sindh" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.282, G=0.221, H=0.337
    L  =SUMIFS(I:I,C:C,C44055,B:B,B44055,E:E,"BCG")   <- as written in L44055  fmt #,##0
        values: L=1084072.77
    I  EMPTY (no value, no formula)
[44056] A="CIV" | C:D="Cote d'Ivoire" | E="MCV2" | J="Côte d'Ivoire" | K="Sindh" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.443, G=0.373, H=0.501
    L  =SUMIFS(I:I,C:C,C44056,B:B,B44056,E:E,"BCG")   <- as written in L44056  fmt #,##0
        values: L=1121951.41
    I  EMPTY (no value, no formula)
[44057] A="CIV" | C:D="Cote d'Ivoire" | E="MCV2" | J="Côte d'Ivoire" | K="Sindh" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.465, G=0.388, H=0.537
    L  =SUMIFS(I:I,C:C,C44057,B:B,B44057,E:E,"BCG")   <- as written in L44057  fmt #,##0
        values: L=1159503.87
    I  EMPTY (no value, no formula)
[44223] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV2" | J="Democratic Republic of the Congo" | K="Chiriquí"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C44223,B:B,B44223,E:E,"BCG")   <- as written in L44223  fmt #,##0
        values: L=3141248.35
    I  EMPTY (no value, no formula)
[44224] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV2" | J="Democratic Republic of the Congo" | K="Chiriquí"
    B,F:H  entered values: B=2022, F=0.086, G=0.045, H=0.164
    L  =SUMIFS(I:I,C:C,C44224,B:B,B44224,E:E,"BCG")   <- as written in L44224  fmt #,##0
        values: L=3149923.81
    I  EMPTY (no value, no formula)
[44225] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV2" | J="Democratic Republic of the Congo" | K="Chiriquí"
    B,F:H  entered values: B=2023, F=0.239, G=0.151, H=0.35
    L  =SUMIFS(I:I,C:C,C44225,B:B,B44225,E:E,"BCG")   <- as written in L44225  fmt #,##0
        values: L=3163149.36
    I  EMPTY (no value, no formula)
[44226] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV2" | J="Democratic Republic of the Congo" | K="Chiriquí"
    B,F:H  entered values: B=2024, F=0.473, G=0.385, H=0.56
    L  =SUMIFS(I:I,C:C,C44226,B:B,B44226,E:E,"BCG")   <- as written in L44226  fmt #,##0
        values: L=3208300.2
    I  EMPTY (no value, no formula)
[44227] A="COD" | C:D="Democratic Republic of the Congo" | E="MCV2" | J="Democratic Republic of the Congo" | K="Chiriquí"
    B,F:H  entered values: B=2025, F=0.558, G=0.446, H=0.657
    L  =SUMIFS(I:I,C:C,C44227,B:B,B44227,E:E,"BCG")   <- as written in L44227  fmt #,##0
        values: L=3255698.3
    I  EMPTY (no value, no formula)
[45013] A="ETH" | C:D="Ethiopia" | E="MCV2" | J="Ethiopia" | K="Milne Bay" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.525, G=0.459, H=0.578
    L  =SUMIFS(I:I,C:C,C45013,B:B,B45013,E:E,"BCG")   <- as written in L45013  fmt #,##0
        values: L=3331589.03
    I  EMPTY (no value, no formula)
[45014] A="ETH" | C:D="Ethiopia" | E="MCV2" | J="Ethiopia" | K="Milne Bay" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.553, G=0.483, H=0.61
    L  =SUMIFS(I:I,C:C,C45014,B:B,B45014,E:E,"BCG")   <- as written in L45014  fmt #,##0
        values: L=3361579.03
    I  EMPTY (no value, no formula)
[45015] A="ETH" | C:D="Ethiopia" | E="MCV2" | J="Ethiopia" | K="Milne Bay" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.57, G=0.482, H=0.641
    L  =SUMIFS(I:I,C:C,C45015,B:B,B45015,E:E,"BCG")   <- as written in L45015  fmt #,##0
        values: L=3397956.72
    I  EMPTY (no value, no formula)
[45016] A="ETH" | C:D="Ethiopia" | E="MCV2" | J="Ethiopia" | K="Milne Bay" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.595, G=0.495, H=0.681
    L  =SUMIFS(I:I,C:C,C45016,B:B,B45016,E:E,"BCG")   <- as written in L45016  fmt #,##0
        values: L=3459494.09
    I  EMPTY (no value, no formula)
[45017] A="ETH" | C:D="Ethiopia" | E="MCV2" | J="Ethiopia" | K="Milne Bay" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.645, G=0.542, H=0.736
    L  =SUMIFS(I:I,C:C,C45017,B:B,B45017,E:E,"BCG")   <- as written in L45017  fmt #,##0
        values: L=3518143.28
    I  EMPTY (no value, no formula)
[45078] A="GMB" | C:D="Gambia" | E="MCV2" | J="Gambia" | K="National Capital District" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.675, G=0.591, H=0.736
    L  =SUMIFS(I:I,C:C,C45078,B:B,B45078,E:E,"BCG")   <- as written in L45078  fmt #,##0
        values: L=74127.69
    I  EMPTY (no value, no formula)
[45079] A="GMB" | C:D="Gambia" | E="MCV2" | J="Gambia" | K="National Capital District" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.531, G=0.415, H=0.613
    L  =SUMIFS(I:I,C:C,C45079,B:B,B45079,E:E,"BCG")   <- as written in L45079  fmt #,##0
        values: L=74413.64
    I  EMPTY (no value, no formula)
[45080] A="GMB" | C:D="Gambia" | E="MCV2" | J="Gambia" | K="National Capital District" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.722, G=0.654, H=0.779
    L  =SUMIFS(I:I,C:C,C45080,B:B,B45080,E:E,"BCG")   <- as written in L45080  fmt #,##0
        values: L=74871.91
    I  EMPTY (no value, no formula)
[45081] A="GMB" | C:D="Gambia" | E="MCV2" | J="Gambia" | K="National Capital District" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.802, G=0.753, H=0.849
    L  =SUMIFS(I:I,C:C,C45081,B:B,B45081,E:E,"BCG")   <- as written in L45081  fmt #,##0
        values: L=76079.09
    I  EMPTY (no value, no formula)
[45082] A="GMB" | C:D="Gambia" | E="MCV2" | J="Gambia" | K="National Capital District" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.789, G=0.726, H=0.846
    L  =SUMIFS(I:I,C:C,C45082,B:B,B45082,E:E,"BCG")   <- as written in L45082  fmt #,##0
        values: L=77303.98
    I  EMPTY (no value, no formula)
[45113] A="GHA" | C:D="Ghana" | E="MCV2" | J="Ghana" | K="New Ireland" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0.768, G=0.707, H=0.822
    L  =SUMIFS(I:I,C:C,C45113,B:B,B45113,E:E,"BCG")   <- as written in L45113  fmt #,##0
        values: L=890289.54
    I  EMPTY (no value, no formula)
[45114] A="GHA" | C:D="Ghana" | E="MCV2" | J="Ghana" | K="New Ireland" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.808, G=0.748, H=0.858
    L  =SUMIFS(I:I,C:C,C45114,B:B,B45114,E:E,"BCG")   <- as written in L45114  fmt #,##0
        values: L=883552.38
    I  EMPTY (no value, no formula)
[45115] A="GHA" | C:D="Ghana" | E="MCV2" | J="Ghana" | K="New Ireland" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.779, G=0.708, H=0.844
    L  =SUMIFS(I:I,C:C,C45115,B:B,B45115,E:E,"BCG")   <- as written in L45115  fmt #,##0
        values: L=878910.91
    I  EMPTY (no value, no formula)
[45116] A="GHA" | C:D="Ghana" | E="MCV2" | J="Ghana" | K="New Ireland" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.862, G=0.807, H=0.909
    L  =SUMIFS(I:I,C:C,C45116,B:B,B45116,E:E,"BCG")   <- as written in L45116  fmt #,##0
        values: L=881938.73
    I  EMPTY (no value, no formula)
[45117] A="GHA" | C:D="Ghana" | E="MCV2" | J="Ghana" | K="New Ireland" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.928, G=0.889, H=0.956
    L  =SUMIFS(I:I,C:C,C45117,B:B,B45117,E:E,"BCG")   <- as written in L45117  fmt #,##0
        values: L=884527.42
    I  EMPTY (no value, no formula)
[45303] A="GIN" | C:D="Guinea" | E="MCV2" | J="Guinea" | K="Western" | M="Accelerated transition phase"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C45303,B:B,B45303,E:E,"BCG")   <- as written in L45303  fmt #,##0
        values: L=566110.94
    I  EMPTY (no value, no formula)
[45304] A="GIN" | C:D="Guinea" | E="MCV2" | J="Guinea" | K="Western" | M="Accelerated transition phase"
    B,F:H  entered values: B=2022, F=0.405, G=0.304, H=0.479
    L  =SUMIFS(I:I,C:C,C45304,B:B,B45304,E:E,"BCG")   <- as written in L45304  fmt #,##0
        values: L=586356.15
    I  EMPTY (no value, no formula)
[45305] A="GIN" | C:D="Guinea" | E="MCV2" | J="Guinea" | K="Western" | M="Accelerated transition phase"
    B,F:H  entered values: B=2023, F=0.492, G=0.409, H=0.556
    L  =SUMIFS(I:I,C:C,C45305,B:B,B45305,E:E,"BCG")   <- as written in L45305  fmt #,##0
        values: L=607605.6
    I  EMPTY (no value, no formula)
[45306] A="GIN" | C:D="Guinea" | E="MCV2" | J="Guinea" | K="Western" | M="Accelerated transition phase"
    B,F:H  entered values: B=2024, F=0.565, G=0.475, H=0.639
    L  =SUMIFS(I:I,C:C,C45306,B:B,B45306,E:E,"BCG")   <- as written in L45306  fmt #,##0
        values: L=632938.06
    I  EMPTY (no value, no formula)
[45307] A="GIN" | C:D="Guinea" | E="MCV2" | J="Guinea" | K="Western" | M="Accelerated transition phase"
    B,F:H  entered values: B=2025, F=0.579, G=0.476, H=0.685
    L  =SUMIFS(I:I,C:C,C45307,B:B,B45307,E:E,"BCG")   <- as written in L45307  fmt #,##0
        values: L=657846.12
    I  EMPTY (no value, no formula)
[45363] A="GNB" | C:D="Guinea-Bissau" | E="MCV2" | J="Guinea-Bissau" | K="Alto Paraguay"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C45363,B:B,B45363,E:E,"BCG")   <- as written in L45363  fmt #,##0
        values: L=70362.32
    I  EMPTY (no value, no formula)
[45364] A="GNB" | C:D="Guinea-Bissau" | E="MCV2" | J="Guinea-Bissau" | K="Alto Paraguay"
    B,F:H  entered values: B=2022, F=0.056, G=0.036, H=0.083
    L  =SUMIFS(I:I,C:C,C45364,B:B,B45364,E:E,"BCG")   <- as written in L45364  fmt #,##0
        values: L=70672.42
    I  EMPTY (no value, no formula)
[45365] A="GNB" | C:D="Guinea-Bissau" | E="MCV2" | J="Guinea-Bissau" | K="Alto Paraguay"
    B,F:H  entered values: B=2023, F=0.35, G=0.288, H=0.412
    L  =SUMIFS(I:I,C:C,C45365,B:B,B45365,E:E,"BCG")   <- as written in L45365  fmt #,##0
        values: L=71046.18
    I  EMPTY (no value, no formula)
[45366] A="GNB" | C:D="Guinea-Bissau" | E="MCV2" | J="Guinea-Bissau" | K="Alto Paraguay"
    B,F:H  entered values: B=2024, F=0.522, G=0.455, H=0.585
    L  =SUMIFS(I:I,C:C,C45366,B:B,B45366,E:E,"BCG")   <- as written in L45366  fmt #,##0
        values: L=71932.41
    I  EMPTY (no value, no formula)
[45367] A="GNB" | C:D="Guinea-Bissau" | E="MCV2" | J="Guinea-Bissau" | K="Alto Paraguay"
    B,F:H  entered values: B=2025, F=0.561, G=0.478, H=0.638
    L  =SUMIFS(I:I,C:C,C45367,B:B,B45367,E:E,"BCG")   <- as written in L45367  fmt #,##0
        values: L=72856.2
    I  EMPTY (no value, no formula)
[46438] A="KEN" | C:D="Kenya" | E="MCV2" | J="Kenya" | K="La Libertad"
    B,F:H  entered values: B=2021, F=0.615, G=0.554, H=0.674
    L  =SUMIFS(I:I,C:C,C46438,B:B,B46438,E:E,"BCG")   <- as written in L46438  fmt #,##0
        values: L=1216236.67
    I  EMPTY (no value, no formula)
[46439] A="KEN" | C:D="Kenya" | E="MCV2" | J="Kenya" | K="La Libertad"
    B,F:H  entered values: B=2022, F=0.577, G=0.507, H=0.647
    L  =SUMIFS(I:I,C:C,C46439,B:B,B46439,E:E,"BCG")   <- as written in L46439  fmt #,##0
        values: L=1190385.7
    I  EMPTY (no value, no formula)
[46440] A="KEN" | C:D="Kenya" | E="MCV2" | J="Kenya" | K="La Libertad"
    B,F:H  entered values: B=2023, F=0.603, G=0.529, H=0.672
    L  =SUMIFS(I:I,C:C,C46440,B:B,B46440,E:E,"BCG")   <- as written in L46440  fmt #,##0
        values: L=1169529
    I  EMPTY (no value, no formula)
[46441] A="KEN" | C:D="Kenya" | E="MCV2" | J="Kenya" | K="La Libertad"
    B,F:H  entered values: B=2024, F=0.637, G=0.559, H=0.71
    L  =SUMIFS(I:I,C:C,C46441,B:B,B46441,E:E,"BCG")   <- as written in L46441  fmt #,##0
        values: L=1167990.49
    I  EMPTY (no value, no formula)
[46442] A="KEN" | C:D="Kenya" | E="MCV2" | J="Kenya" | K="La Libertad"
    B,F:H  entered values: B=2025, F=0.664, G=0.58, H=0.754
    L  =SUMIFS(I:I,C:C,C46442,B:B,B46442,E:E,"BCG")   <- as written in L46442  fmt #,##0
        values: L=1166583.75
    I  EMPTY (no value, no formula)
[46878] A="LBR" | C:D="Liberia" | E="MCV2" | J="Liberia" | K="Tacna"
    B,F:H  entered values: B=2021, F=0.339, G=0.252, H=0.421
    L  =SUMIFS(I:I,C:C,C46878,B:B,B46878,E:E,"BCG")   <- as written in L46878  fmt #,##0
        values: L=166463.85
    I  EMPTY (no value, no formula)
[46879] A="LBR" | C:D="Liberia" | E="MCV2" | J="Liberia" | K="Tacna"
    B,F:H  entered values: B=2022, F=0.466, G=0.375, H=0.547
    L  =SUMIFS(I:I,C:C,C46879,B:B,B46879,E:E,"BCG")   <- as written in L46879  fmt #,##0
        values: L=167222.04
    I  EMPTY (no value, no formula)
[46880] A="LBR" | C:D="Liberia" | E="MCV2" | J="Liberia" | K="Tacna"
    B,F:H  entered values: B=2023, F=0.479, G=0.381, H=0.57
    L  =SUMIFS(I:I,C:C,C46880,B:B,B46880,E:E,"BCG")   <- as written in L46880  fmt #,##0
        values: L=167387.66
    I  EMPTY (no value, no formula)
[46881] A="LBR" | C:D="Liberia" | E="MCV2" | J="Liberia" | K="Tacna"
    B,F:H  entered values: B=2024, F=0.441, G=0.328, H=0.543
    L  =SUMIFS(I:I,C:C,C46881,B:B,B46881,E:E,"BCG")   <- as written in L46881  fmt #,##0
        values: L=169285.04
    I  EMPTY (no value, no formula)
[46882] A="LBR" | C:D="Liberia" | E="MCV2" | J="Liberia" | K="Tacna"
    B,F:H  entered values: B=2025, F=0.455, G=0.315, H=0.574
    L  =SUMIFS(I:I,C:C,C46882,B:B,B46882,E:E,"BCG")   <- as written in L46882  fmt #,##0
        values: L=171438.47
    I  EMPTY (no value, no formula)
[47063] A="MWI" | C:D="Malawi" | E="MCV2" | J="Malawi" | K="Aklan"
    B,F:H  entered values: B=2021, F=0.752, G=0.678, H=0.818
    L  =SUMIFS(I:I,C:C,C47063,B:B,B47063,E:E,"BCG")   <- as written in L47063  fmt #,##0
        values: L=599536.12
    I  EMPTY (no value, no formula)
[47064] A="MWI" | C:D="Malawi" | E="MCV2" | J="Malawi" | K="Aklan"
    B,F:H  entered values: B=2022, F=0.664, G=0.586, H=0.751
    L  =SUMIFS(I:I,C:C,C47064,B:B,B47064,E:E,"BCG")   <- as written in L47064  fmt #,##0
        values: L=600364.9
    I  EMPTY (no value, no formula)
[47065] A="MWI" | C:D="Malawi" | E="MCV2" | J="Malawi" | K="Aklan"
    B,F:H  entered values: B=2023, F=0.685, G=0.598, H=0.775
    L  =SUMIFS(I:I,C:C,C47065,B:B,B47065,E:E,"BCG")   <- as written in L47065  fmt #,##0
        values: L=602576.31
    I  EMPTY (no value, no formula)
[47066] A="MWI" | C:D="Malawi" | E="MCV2" | J="Malawi" | K="Aklan"
    B,F:H  entered values: B=2024, F=0.722, G=0.63, H=0.809
    L  =SUMIFS(I:I,C:C,C47066,B:B,B47066,E:E,"BCG")   <- as written in L47066  fmt #,##0
        values: L=611820.66
    I  EMPTY (no value, no formula)
[47067] A="MWI" | C:D="Malawi" | E="MCV2" | J="Malawi" | K="Aklan"
    B,F:H  entered values: B=2025, F=0.714, G=0.612, H=0.804
    L  =SUMIFS(I:I,C:C,C47067,B:B,B47067,E:E,"BCG")   <- as written in L47067  fmt #,##0
        values: L=620889.82
    I  EMPTY (no value, no formula)
[47193] A="MLI" | C:D="Mali" | E="MCV2" | J="Mali" | K="Apayao"
    B,F:H  entered values: B=2021, F=0.367, G=0.297, H=0.431
    L  =SUMIFS(I:I,C:C,C47193,B:B,B47193,E:E,"BCG")   <- as written in L47193  fmt #,##0
        values: L=957505.97
    I  EMPTY (no value, no formula)
[47194] A="MLI" | C:D="Mali" | E="MCV2" | J="Mali" | K="Apayao"
    B,F:H  entered values: B=2022, F=0.43, G=0.373, H=0.494
    L  =SUMIFS(I:I,C:C,C47194,B:B,B47194,E:E,"BCG")   <- as written in L47194  fmt #,##0
        values: L=978634.23
    I  EMPTY (no value, no formula)
[47195] A="MLI" | C:D="Mali" | E="MCV2" | J="Mali" | K="Apayao"
    B,F:H  entered values: B=2023, F=0.458, G=0.391, H=0.525
    L  =SUMIFS(I:I,C:C,C47195,B:B,B47195,E:E,"BCG")   <- as written in L47195  fmt #,##0
        values: L=999059.41
    I  EMPTY (no value, no formula)
[47196] A="MLI" | C:D="Mali" | E="MCV2" | J="Mali" | K="Apayao"
    B,F:H  entered values: B=2024, F=0.492, G=0.412, H=0.58
    L  =SUMIFS(I:I,C:C,C47196,B:B,B47196,E:E,"BCG")   <- as written in L47196  fmt #,##0
        values: L=1024076.81
    I  EMPTY (no value, no formula)
[47197] A="MLI" | C:D="Mali" | E="MCV2" | J="Mali" | K="Apayao"
    B,F:H  entered values: B=2025, F=0.572, G=0.489, H=0.672
    L  =SUMIFS(I:I,C:C,C47197,B:B,B47197,E:E,"BCG")   <- as written in L47197  fmt #,##0
        values: L=1048806.76
    I  EMPTY (no value, no formula)
[47908] A="MOZ" | C:D="Mozambique" | E="MCV2" | J="Mozambique" | K="Davao Occidental"
    B,F:H  entered values: B=2021, F=0.644, G=0.61, H=0.681
    L  =SUMIFS(I:I,C:C,C47908,B:B,B47908,E:E,"BCG")   <- as written in L47908  fmt #,##0
        values: L=1135612.3
    I  EMPTY (no value, no formula)
[47909] A="MOZ" | C:D="Mozambique" | E="MCV2" | J="Mozambique" | K="Davao Occidental"
    B,F:H  entered values: B=2022, F=0.652, G=0.541, H=0.702
    L  =SUMIFS(I:I,C:C,C47909,B:B,B47909,E:E,"BCG")   <- as written in L47909  fmt #,##0
        values: L=1149758.49
    I  EMPTY (no value, no formula)
[47910] A="MOZ" | C:D="Mozambique" | E="MCV2" | J="Mozambique" | K="Davao Occidental"
    B,F:H  entered values: B=2023, F=0.698, G=0.661, H=0.735
    L  =SUMIFS(I:I,C:C,C47910,B:B,B47910,E:E,"BCG")   <- as written in L47910  fmt #,##0
        values: L=1165579.37
    I  EMPTY (no value, no formula)
[47911] A="MOZ" | C:D="Mozambique" | E="MCV2" | J="Mozambique" | K="Davao Occidental"
    B,F:H  entered values: B=2024, F=0.726, G=0.688, H=0.765
    L  =SUMIFS(I:I,C:C,C47911,B:B,B47911,E:E,"BCG")   <- as written in L47911  fmt #,##0
        values: L=1189731.62
    I  EMPTY (no value, no formula)
[47912] A="MOZ" | C:D="Mozambique" | E="MCV2" | J="Mozambique" | K="Davao Occidental"
    B,F:H  entered values: B=2025, F=0.727, G=0.675, H=0.783
    L  =SUMIFS(I:I,C:C,C47912,B:B,B47912,E:E,"BCG")   <- as written in L47912  fmt #,##0
        values: L=1214628.09
    I  EMPTY (no value, no formula)
[48278] A="NER" | C:D="Niger" | E="MCV2" | J="Niger" | K="Kalinga"
    B,F:H  entered values: B=2021, F=0.524, G=0.445, H=0.592
    L  =SUMIFS(I:I,C:C,C48278,B:B,B48278,E:E,"BCG")   <- as written in L48278  fmt #,##0
        values: L=1107365.33
    I  EMPTY (no value, no formula)
[48279] A="NER" | C:D="Niger" | E="MCV2" | J="Niger" | K="Kalinga"
    B,F:H  entered values: B=2022, F=0.358, G=0.281, H=0.431
    L  =SUMIFS(I:I,C:C,C48279,B:B,B48279,E:E,"BCG")   <- as written in L48279  fmt #,##0
        values: L=1146632.36
    I  EMPTY (no value, no formula)
[48280] A="NER" | C:D="Niger" | E="MCV2" | J="Niger" | K="Kalinga"
    B,F:H  entered values: B=2023, F=0.544, G=0.461, H=0.617
    L  =SUMIFS(I:I,C:C,C48280,B:B,B48280,E:E,"BCG")   <- as written in L48280  fmt #,##0
        values: L=1187663.99
    I  EMPTY (no value, no formula)
[48281] A="NER" | C:D="Niger" | E="MCV2" | J="Niger" | K="Kalinga"
    B,F:H  entered values: B=2024, F=0.602, G=0.503, H=0.68
    L  =SUMIFS(I:I,C:C,C48281,B:B,B48281,E:E,"BCG")   <- as written in L48281  fmt #,##0
        values: L=1233896.04
    I  EMPTY (no value, no formula)
[48282] A="NER" | C:D="Niger" | E="MCV2" | J="Niger" | K="Kalinga"
    B,F:H  entered values: B=2025, F=0.635, G=0.522, H=0.733
    L  =SUMIFS(I:I,C:C,C48282,B:B,B48282,E:E,"BCG")   <- as written in L48282  fmt #,##0
        values: L=1281767.53
    I  EMPTY (no value, no formula)
[48433] A="NGA" | C:D="Nigeria" | E="MCV2" | J="Nigeria" | K="Leyte"
    B,F:H  entered values: B=2021, F=0.348, G=0.295, H=0.403
    L  =SUMIFS(I:I,C:C,C48433,B:B,B48433,E:E,"BCG")   <- as written in L48433  fmt #,##0
        values: L=7944839.74
    I  EMPTY (no value, no formula)
[48434] A="NGA" | C:D="Nigeria" | E="MCV2" | J="Nigeria" | K="Leyte"
    B,F:H  entered values: B=2022, F=0.361, G=0.299, H=0.424
    L  =SUMIFS(I:I,C:C,C48434,B:B,B48434,E:E,"BCG")   <- as written in L48434  fmt #,##0
        values: L=7978229.28
    I  EMPTY (no value, no formula)
[48435] A="NGA" | C:D="Nigeria" | E="MCV2" | J="Nigeria" | K="Leyte"
    B,F:H  entered values: B=2023, F=0.356, G=0.277, H=0.428
    L  =SUMIFS(I:I,C:C,C48435,B:B,B48435,E:E,"BCG")   <- as written in L48435  fmt #,##0
        values: L=8026616.36
    I  EMPTY (no value, no formula)
[48436] A="NGA" | C:D="Nigeria" | E="MCV2" | J="Nigeria" | K="Leyte"
    B,F:H  entered values: B=2024, F=0.339, G=0.25, H=0.423
    L  =SUMIFS(I:I,C:C,C48436,B:B,B48436,E:E,"BCG")   <- as written in L48436  fmt #,##0
        values: L=8160523.89
    I  EMPTY (no value, no formula)
[48437] A="NGA" | C:D="Nigeria" | E="MCV2" | J="Nigeria" | K="Leyte"
    B,F:H  entered values: B=2025, F=0.335, G=0.221, H=0.43
    L  =SUMIFS(I:I,C:C,C48437,B:B,B48437,E:E,"BCG")   <- as written in L48437  fmt #,##0
        values: L=8306029.26
    I  EMPTY (no value, no formula)
[49563] A="SEN" | C:D="Senegal" | E="MCV2" | J="Senegal" | K="Sulu"
    B,F:H  entered values: B=2021, F=0.718, G=0.669, H=0.769
    L  =SUMIFS(I:I,C:C,C49563,B:B,B49563,E:E,"BCG")   <- as written in L49563  fmt #,##0
        values: L=528232.49
    I  EMPTY (no value, no formula)
[49564] A="SEN" | C:D="Senegal" | E="MCV2" | J="Senegal" | K="Sulu"
    B,F:H  entered values: B=2022, F=0.674, G=0.618, H=0.728
    L  =SUMIFS(I:I,C:C,C49564,B:B,B49564,E:E,"BCG")   <- as written in L49564  fmt #,##0
        values: L=535892
    I  EMPTY (no value, no formula)
[49565] A="SEN" | C:D="Senegal" | E="MCV2" | J="Senegal" | K="Sulu"
    B,F:H  entered values: B=2023, F=0.587, G=0.509, H=0.658
    L  =SUMIFS(I:I,C:C,C49565,B:B,B49565,E:E,"BCG")   <- as written in L49565  fmt #,##0
        values: L=544303.35
    I  EMPTY (no value, no formula)
[49566] A="SEN" | C:D="Senegal" | E="MCV2" | J="Senegal" | K="Sulu"
    B,F:H  entered values: B=2024, F=0.744, G=0.676, H=0.806
    L  =SUMIFS(I:I,C:C,C49566,B:B,B49566,E:E,"BCG")   <- as written in L49566  fmt #,##0
        values: L=558028.19
    I  EMPTY (no value, no formula)
[49567] A="SEN" | C:D="Senegal" | E="MCV2" | J="Senegal" | K="Sulu"
    B,F:H  entered values: B=2025, F=0.728, G=0.647, H=0.799
    L  =SUMIFS(I:I,C:C,C49567,B:B,B49567,E:E,"BCG")   <- as written in L49567  fmt #,##0
        values: L=572422.47
    I  EMPTY (no value, no formula)
[49608] A="SLE" | C:D="Sierra Leone" | E="MCV2" | J="Sierra Leone" | K="Surigao del Norte"
    B,F:H  entered values: B=2021, F=0.647, G=0.582, H=0.699
    L  =SUMIFS(I:I,C:C,C49608,B:B,B49608,E:E,"BCG")   <- as written in L49608  fmt #,##0
        values: L=237713.09
    I  EMPTY (no value, no formula)
[49609] A="SLE" | C:D="Sierra Leone" | E="MCV2" | J="Sierra Leone" | K="Surigao del Norte"
    B,F:H  entered values: B=2022, F=0.68, G=0.629, H=0.722
    L  =SUMIFS(I:I,C:C,C49609,B:B,B49609,E:E,"BCG")   <- as written in L49609  fmt #,##0
        values: L=235861.11
    I  EMPTY (no value, no formula)
[49610] A="SLE" | C:D="Sierra Leone" | E="MCV2" | J="Sierra Leone" | K="Surigao del Norte"
    B,F:H  entered values: B=2023, F=0.761, G=0.659, H=0.813
    L  =SUMIFS(I:I,C:C,C49610,B:B,B49610,E:E,"BCG")   <- as written in L49610  fmt #,##0
        values: L=234189.87
    I  EMPTY (no value, no formula)
[49611] A="SLE" | C:D="Sierra Leone" | E="MCV2" | J="Sierra Leone" | K="Surigao del Norte"
    B,F:H  entered values: B=2024, F=0.806, G=0.753, H=0.849
    L  =SUMIFS(I:I,C:C,C49611,B:B,B49611,E:E,"BCG")   <- as written in L49611  fmt #,##0
        values: L=234286.75
    I  EMPTY (no value, no formula)
[49612] A="SLE" | C:D="Sierra Leone" | E="MCV2" | J="Sierra Leone" | K="Surigao del Norte"
    B,F:H  entered values: B=2025, F=0.801, G=0.734, H=0.858
    L  =SUMIFS(I:I,C:C,C49612,B:B,B49612,E:E,"BCG")   <- as written in L49612  fmt #,##0
        values: L=234196.2
    I  EMPTY (no value, no formula)
[49813] A="SSD" | C:D="South Sudan" | E="MCV2" | J="South Sudan" | K="Zamboanga del Sur"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C49813,B:B,B49813,E:E,"BCG")   <- as written in L49813  fmt #,##0
        values: L=297612.67
    I  EMPTY (no value, no formula)
[49814] A="SSD" | C:D="South Sudan" | E="MCV2" | J="South Sudan" | K="Zamboanga del Sur"
    B,F:H  entered values: B=2022, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C49814,B:B,B49814,E:E,"BCG")   <- as written in L49814  fmt #,##0
        values: L=298258.66
    I  EMPTY (no value, no formula)
[49815] A="SSD" | C:D="South Sudan" | E="MCV2" | J="South Sudan" | K="Zamboanga del Sur"
    B,F:H  entered values: B=2023, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C49815,B:B,B49815,E:E,"BCG")   <- as written in L49815  fmt #,##0
        values: L=298738.49
    I  EMPTY (no value, no formula)
[49816] A="SSD" | C:D="South Sudan" | E="MCV2" | J="South Sudan" | K="Zamboanga del Sur"
    B,F:H  entered values: B=2024, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C49816,B:B,B49816,E:E,"BCG")   <- as written in L49816  fmt #,##0
        values: L=306610.48
    I  EMPTY (no value, no formula)
[49817] A="SSD" | C:D="South Sudan" | E="MCV2" | J="South Sudan" | K="Zamboanga del Sur"
    B,F:H  entered values: B=2025, F=0.053, G=0.015, H=0.121
    L  =SUMIFS(I:I,C:C,C49817,B:B,B49817,E:E,"BCG")   <- as written in L49817  fmt #,##0
        values: L=316876.91
    I  EMPTY (no value, no formula)
[49973] A="SDN" | C:D="Sudan" | E="MCV2" | J="Sudan" | K="Qatar"
    B,F:H  entered values: B=2021, F=0.588, G=0.509, H=0.654
    L  =SUMIFS(I:I,C:C,C49973,B:B,B49973,E:E,"BCG")   <- as written in L49973  fmt #,##0
        values: L=1030564.97
    I  EMPTY (no value, no formula)
[49974] A="SDN" | C:D="Sudan" | E="MCV2" | J="Sudan" | K="Qatar"
    B,F:H  entered values: B=2022, F=0.6, G=0.522, H=0.661
    L  =SUMIFS(I:I,C:C,C49974,B:B,B49974,E:E,"BCG")   <- as written in L49974  fmt #,##0
        values: L=1015074.48
    I  EMPTY (no value, no formula)
[49975] A="SDN" | C:D="Sudan" | E="MCV2" | J="Sudan" | K="Qatar"
    B,F:H  entered values: B=2023, F=0.335, G=0.267, H=0.403
    L  =SUMIFS(I:I,C:C,C49975,B:B,B49975,E:E,"BCG")   <- as written in L49975  fmt #,##0
        values: L=1003088.99
    I  EMPTY (no value, no formula)
[49976] A="SDN" | C:D="Sudan" | E="MCV2" | J="Sudan" | K="Qatar"
    B,F:H  entered values: B=2024, F=0.344, G=0.274, H=0.428
    L  =SUMIFS(I:I,C:C,C49976,B:B,B49976,E:E,"BCG")   <- as written in L49976  fmt #,##0
        values: L=986223.14
    I  EMPTY (no value, no formula)
[49977] A="SDN" | C:D="Sudan" | E="MCV2" | J="Sudan" | K="Qatar"
    B,F:H  entered values: B=2025, F=0.532, G=0.438, H=0.628
    L  =SUMIFS(I:I,C:C,C49977,B:B,B49977,E:E,"BCG")   <- as written in L49977  fmt #,##0
        values: L=952506.29
    I  EMPTY (no value, no formula)
[50858] A="TGO" | C:D="Togo" | E="MCV2" | J="Togo" | K="Kédougou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2021, F=0.583, G=0.515, H=0.641
    L  =SUMIFS(I:I,C:C,C50858,B:B,B50858,E:E,"BCG")   <- as written in L50858  fmt #,##0
        values: L=232041.4
    I  EMPTY (no value, no formula)
[50859] A="TGO" | C:D="Togo" | E="MCV2" | J="Togo" | K="Kédougou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2022, F=0.598, G=0.539, H=0.653
    L  =SUMIFS(I:I,C:C,C50859,B:B,B50859,E:E,"BCG")   <- as written in L50859  fmt #,##0
        values: L=228735.17
    I  EMPTY (no value, no formula)
[50860] A="TGO" | C:D="Togo" | E="MCV2" | J="Togo" | K="Kédougou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2023, F=0.608, G=0.553, H=0.667
    L  =SUMIFS(I:I,C:C,C50860,B:B,B50860,E:E,"BCG")   <- as written in L50860  fmt #,##0
        values: L=226132.15
    I  EMPTY (no value, no formula)
[50861] A="TGO" | C:D="Togo" | E="MCV2" | J="Togo" | K="Kédougou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2024, F=0.557, G=0.48, H=0.632
    L  =SUMIFS(I:I,C:C,C50861,B:B,B50861,E:E,"BCG")   <- as written in L50861  fmt #,##0
        values: L=226359.24
    I  EMPTY (no value, no formula)
[50862] A="TGO" | C:D="Togo" | E="MCV2" | J="Togo" | K="Kédougou" | M="Preparatory transition phase"
    B,F:H  entered values: B=2025, F=0.546, G=0.441, H=0.642
    L  =SUMIFS(I:I,C:C,C50862,B:B,B50862,E:E,"BCG")   <- as written in L50862  fmt #,##0
        values: L=227030.25
    I  EMPTY (no value, no formula)
[51748] A="UGA" | C:D="Uganda" | E="MCV2" | J="Uganda" | K="Bay" | M="Initial self-financing"
    B,F:H  entered values: B=2021, F=0, G=0, H=0
    L  =SUMIFS(I:I,C:C,C51748,B:B,B51748,E:E,"BCG")   <- as written in L51748  fmt #,##0
        values: L=1616524.19
    I  EMPTY (no value, no formula)
[51749] A="UGA" | C:D="Uganda" | E="MCV2" | J="Uganda" | K="Bay" | M="Initial self-financing"
    B,F:H  entered values: B=2022, F=0.339, G=0.233, H=0.45
    L  =SUMIFS(I:I,C:C,C51749,B:B,B51749,E:E,"BCG")   <- as written in L51749  fmt #,##0
        values: L=1631296.62
    I  EMPTY (no value, no formula)
[51750] A="UGA" | C:D="Uganda" | E="MCV2" | J="Uganda" | K="Bay" | M="Initial self-financing"
    B,F:H  entered values: B=2023, F=0.32, G=0.233, H=0.411
    L  =SUMIFS(I:I,C:C,C51750,B:B,B51750,E:E,"BCG")   <- as written in L51750  fmt #,##0
        values: L=1647780.69
    I  EMPTY (no value, no formula)
[51751] A="UGA" | C:D="Uganda" | E="MCV2" | J="Uganda" | K="Bay" | M="Initial self-financing"
    B,F:H  entered values: B=2024, F=0.45, G=0.343, H=0.552
    L  =SUMIFS(I:I,C:C,C51751,B:B,B51751,E:E,"BCG")   <- as written in L51751  fmt #,##0
        values: L=1679061.51
    I  EMPTY (no value, no formula)
[51752] A="UGA" | C:D="Uganda" | E="MCV2" | J="Uganda" | K="Bay" | M="Initial self-financing"
    B,F:H  entered values: B=2025, F=0.583, G=0.472, H=0.693
    L  =SUMIFS(I:I,C:C,C51752,B:B,B51752,E:E,"BCG")   <- as written in L51752  fmt #,##0
        values: L=1709867.88
    I  EMPTY (no value, no formula)
[52498] A="ZMB" | C:D="Zambia" | E="MCV2" | J="Zambia" | K="North West"
    B,F:H  entered values: B=2021, F=0.833, G=0.788, H=0.866
    L  =SUMIFS(I:I,C:C,C52498,B:B,B52498,E:E,"BCG")   <- as written in L52498  fmt #,##0
        values: L=633901.8
    I  EMPTY (no value, no formula)
[52499] A="ZMB" | C:D="Zambia" | E="MCV2" | J="Zambia" | K="North West"
    B,F:H  entered values: B=2022, F=0.645, G=0.572, H=0.714
    L  =SUMIFS(I:I,C:C,C52499,B:B,B52499,E:E,"BCG")   <- as written in L52499  fmt #,##0
        values: L=634592.81
    I  EMPTY (no value, no formula)
[52500] A="ZMB" | C:D="Zambia" | E="MCV2" | J="Zambia" | K="North West"
    B,F:H  entered values: B=2023, F=0.679, G=0.612, H=0.744
    L  =SUMIFS(I:I,C:C,C52500,B:B,B52500,E:E,"BCG")   <- as written in L52500  fmt #,##0
        values: L=636730.26
    I  EMPTY (no value, no formula)
[52501] A="ZMB" | C:D="Zambia" | E="MCV2" | J="Zambia" | K="North West"
    B,F:H  entered values: B=2024, F=0.716, G=0.645, H=0.78
    L  =SUMIFS(I:I,C:C,C52501,B:B,B52501,E:E,"BCG")   <- as written in L52501  fmt #,##0
        values: L=647268.25
    I  EMPTY (no value, no formula)
[52502] A="ZMB" | C:D="Zambia" | E="MCV2" | J="Zambia" | K="North West"
    B,F:H  entered values: B=2025, F=0.712, G=0.625, H=0.787
    L  =SUMIFS(I:I,C:C,C52502,B:B,B52502,E:E,"BCG")   <- as written in L52502  fmt #,##0
        values: L=658721.02
    I  EMPTY (no value, no formula)
```
