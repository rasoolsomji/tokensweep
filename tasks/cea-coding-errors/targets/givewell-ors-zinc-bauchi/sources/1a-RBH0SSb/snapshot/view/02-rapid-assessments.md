# Rapid Assessments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="What is this? Raw data from New Incentives' baseline coverage assessments - additional coverage assessment results will be added as they are received" [note]
[3] B="Baseline coverage estimates from New Incentives' rapid assessments"
[4] B="Sources:" | C="New Incentives, Baseline vaccine coverage assessment data, 2023 New Incentives, Replacement Analysis: Coverage changes due to enumeration area replacements, 2023 (unpublished)"
[5] B="Notes:" | C="Qualified' estimates come from coverage surveys that passed quality checks; 'planned' estimates include estimates from surveys that both did and did not pass quality checks. We use qualified throughout the rest of the model, except for cohorts 3 and 4, where ~50% of surveys did not pass quality checks. For those cohorts, we use an average of qualified and planned estimates." [note]
[7] H="Weighted coverage (qualified)" [note] | M="Weighted coverage (planned)" [note] | R="Final coverage estimates (qualified for all cohorts except 3 and 4 where we average with planned)" | W="Cohort contribution to state-level coverage"
[8] C="Cohort" | D="State" | E="LGAs in cohort" | G="Survey period" [note] | H="BCG" | I="PENTA 1" | J="PENTA 2" | K="PENTA 3" | L="Measles" | M="BCG" | N="PENTA 1" | O="PENTA 2" | P="PENTA 3" | Q="Measles" | R="BCG" | S="PENTA 1" | T="PENTA 2" | U="PENTA 3" | V="Measles" | W="Number of LGAs in cohort" | X="Total population in cohort" [note] | Y="Total population from all cohorts in state" | Z="State-level weight"
[9] D="Jigawa" | E="Miga, Malam Madori, Ringim & Kafin Hausa" | G="9/23/2021 - 12/9/2021"
    C  entered values: C=1
    H:L  entered values: H=0.506754473, I=0.441595252, J=0.410631297, K=0.29497411, L=0.282465868  fmt 0.00%
    M:Q  entered values: M=0.5309, N=0.4707, O=0.435, P=0.3035, Q=0.2919  fmt 0.0%
    R:V  =H9   <- as written in R9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.506754473, S=0.441595252, T=0.410631297, U=0.29497411, V=0.282465868
    W:X  entered values: W=4, X=1149628.559  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D9)   <- as written in Y9  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X9/Y9   <- as written in Z9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.2362227009
    F  EMPTY (no value, no formula)
[10] D="Katsina" | E="Charanchi, Ingawa, Kaita, Kusada, Mai'Adua & Sandamu" | G="9/24/2021 - 2/8/2022"
    C  entered values: C=2
    H:L  entered values: H=0.498440971, I=0.444880123, J=0.421705235, K=0.330351679, L=0.282724488  fmt 0.00%
    M:Q  entered values: M=0.4797, N=0.4175, O=0.3755, P=0.2964, Q=0.2407  fmt 0.0%
    R:V  =H10   <- as written in R10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.498440971, S=0.444880123, T=0.421705235, U=0.330351679, V=0.282724488
    W:X  entered values: W=6, X=1341222.111  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D10)   <- as written in Y10  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X10/Y10   <- as written in Z10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.4725490958
    F  EMPTY (no value, no formula)
[11] D="Jigawa" | E="Guri, Gwaram, Kazaure & Garki" | G="11/8/2021 - 3/7/2022"
    C  entered values: C=3
    H:L  entered values: H=0.455881774, I=0.448415501, J=0.40935291, K=0.326020759, L=0.278743467  fmt 0.00%
    M:Q  entered values: M=0.517, N=0.4566, O=0.4284, P=0.3391, Q=0.3351  fmt 0.0%
    R:V  =AVERAGE(H11,M11)   <- as written in R11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.486440887, S=0.4525077505, T=0.418876455, U=0.3325603795, V=0.3069217335
    W:X  entered values: W=4, X=955089.3014  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D11)   <- as written in Y11  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X11/Y11   <- as written in Z11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.1962492777
    F  EMPTY (no value, no formula)
[12] D="Sokoto" | E="Kware, Sokoto North, Sokoto South & Wamakko" | G="12/21/2021 - 4/14/2022"
    C  entered values: C=4
    H:L  entered values: H=0.460388246, I=0.365045783, J=0.355550982, K=0.251820044, L=0.250028674  fmt 0.00%
    M:Q  entered values: M=0.4913, N=0.3848, O=0.3483, P=0.241, Q=0.2595  fmt 0.0%
    R:V  =AVERAGE(H12,M12)   <- as written in R12  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.475844123, S=0.3749228915, T=0.351925491, U=0.246410022, V=0.254764337
    W:X  entered values: W=4, X=1943201.371  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D12)   <- as written in Y12  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X12/Y12   <- as written in Z12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.4362361004
    F  EMPTY (no value, no formula)
[13] D="Katsina" | E="Danja, Funtua, Kankia, Katsina, Mani & Musawa" | G="2/10/2022 - 5/31/2022"
    C  entered values: C=5
    H:L  entered values: H=0.401630887, I=0.404821584, J=0.384276927, K=0.319203069, L=0.297174714  fmt 0.00%
    M:Q  entered values: M=0.4153, N=0.4136, O=0.3863, P=0.3207, Q=0.3296  fmt 0.0%
    R:V  =H13   <- as written in R13  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.401630887, S=0.404821584, T=0.384276927, U=0.319203069, V=0.297174714
    W:X  entered values: W=6, X=1497048.289  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D13)   <- as written in Y13  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X13/Y13   <- as written in Z13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.5274509042
    F  EMPTY (no value, no formula)
[14] D="Sokoto" | E="Bodinga, Dange Shuni, Shagari, Silame & Tambuwal" | G="3/17/2022 - 6/9/2022"
    C  entered values: C=6
    H:L  entered values: H=0.222059461, I=0.144035445, J=0.131044096, K=0.092001564, L=0.148161682  fmt 0.00%
    M:Q  entered values: M=0.2086, N=0.1318, O=0.1149, P=0.0731, Q=0.1506  fmt 0.0%
    R:V  =H14   <- as written in R14  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.222059461, S=0.144035445, T=0.131044096, U=0.092001564, V=0.148161682
    W:X  entered values: W=5, X=1418158.692  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D14)   <- as written in Y14  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X14/Y14   <- as written in Z14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3183674253
    F  EMPTY (no value, no formula)
[15] D="Jigawa" | E="Gumel, Kiri Kasama, Dutse, Auyo, Biriniwa, Maigatari, Kiyawa & Jahun" | G="2/10/2022 - 5/23/2022"
    C  entered values: C=7
    H:L  entered values: H=0.680846289, I=0.646547769, J=0.557405638, K=0.42820238, L=0.446999329  fmt 0.00%
    M:Q  entered values: M=0.6717, N=0.6383, O=0.546, P=0.4331, Q=0.4414  fmt 0.0%
    R:V  =H15   <- as written in R15  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.680846289, S=0.646547769, T=0.557405638, U=0.42820238, V=0.446999329
    W:X  entered values: W=8, X=1888111.207  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D15)   <- as written in Y15  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X15/Y15   <- as written in Z15  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.387964204
    F  EMPTY (no value, no formula)
[16] D="Bauchi" | E="Darazo, Katagum, Misau, Ningi, Shira & Zaki" | G="5/6/2022 - 7/13/2022"
    C  entered values: C=8
    H:L  entered values: H=0.415837566, I=0.32412247, J=0.279489619, K=0.208315409, L=0.20400341  fmt 0.00%
    M:Q  entered values: M=0.4132, N=0.3214, O=0.2768, P=0.2062, Q=0.2021  fmt 0.0%
    R:V  =H16   <- as written in R16  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.415837566, S=0.32412247, T=0.279489619, U=0.208315409, V=0.20400341
    W:X  entered values: W=6, X=2434220.298  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D16)   <- as written in Y16  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X16/Y16   <- as written in Z16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3502979999
    F  EMPTY (no value, no formula)
[17] D="Sokoto" | E="Binji, Gwadabawa, Illela, Wurno & Yabo" | G="6/6/2022 - 9/28/2022"
    C  entered values: C=9
    H:L  entered values: H=0.25576808, I=0.213425637, J=0.200207316, K=0.157862662, L=0.167754884  fmt 0.00%
    M:Q  entered values: M=0.2683, N=0.2036, O=0.1955, P=0.1603, Q=0.1569  fmt 0.0%
    R:V  =H17   <- as written in R17  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.25576808, S=0.213425637, T=0.200207316, U=0.157862662, V=0.167754884
    W:X  entered values: W=5, X=1093111.655  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D17)   <- as written in Y17  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X17/Y17   <- as written in Z17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.2453964744
    F  EMPTY (no value, no formula)
[18] D="Bauchi" | E="Bauchi, Gamawa, Giade, Itas/Gadau, Jama'Are, Toro & Warji" | G="7/7/2022 - 10/12/2022"
    C  entered values: C=10
    H:L  entered values: H=0.586474181, I=0.565231751, J=0.525811716, K=0.444166927, L=0.442914766  fmt 0.00%
    M:Q  entered values: M=0.5873, N=0.5798, O=0.5436, P=0.4503, Q=0.4797  fmt 0.0%
    R:V  =H18   <- as written in R18  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.586474181, S=0.565231751, T=0.525811716, U=0.444166927, V=0.442914766
    W:X  entered values: W=7, X=2500361.901  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D18)   <- as written in Y18  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X18/Y18   <- as written in Z18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3598161487
    F  EMPTY (no value, no formula)
[19] D="Jigawa" | E="Gwiwa, Hadejia, Roni, Gagarawa, Buji, Yankwashi & Sule Tankarkar" | G="5/31/2022 - 8/27/2022"
    C  entered values: C=11
    H:L  entered values: H=0.681784241, I=0.690366771, J=0.635127641, K=0.488935587, L=0.403184273  fmt 0.00%
    M:Q  entered values: M=0.6806, N=0.6888, O=0.6367, P=0.4915, Q=0.3998  fmt 0.0%
    R:V  =H19   <- as written in R19  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.681784241, S=0.690366771, T=0.635127641, U=0.488935587, V=0.403184273
    W:X  entered values: W=7, X=873885.9219  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D19)   <- as written in Y19  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X19/Y19   <- as written in Z19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.1795638175
    F  EMPTY (no value, no formula)
[20] D="Gombe" | E="Akko, Balanga, Dukku, Gombe, Kwami & Yamaltu/Deba" | G="8/15/2022 - 10/7/2022"
    C  entered values: C=12
    H:L  entered values: H=0.660495123, I=0.597474647, J=0.565275607, K=0.44634721, L=0.420473104  fmt 0.00%
    M:Q  entered values: M=0.6434, N=0.5839, O=0.5503, P=0.4209, Q=0.4613  fmt 0.0%
    R:V  =H20   <- as written in R20  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.660495123, S=0.597474647, T=0.565275607, U=0.44634721, V=0.420473104
    W:X  entered values: W=6, X=2119882.01  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D20)   <- as written in Y20  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X20/Y20   <- as written in Z20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.6524809845
    F  EMPTY (no value, no formula)
[21] D="Bauchi" | E="Alkaleri, Bogoro, Dambam, Dass, Ganjuwa, Kirfi & Tafawa-Balewa" | G="9/15/2022 - 12/10/2022"
    C  entered values: C=13
    H:L  entered values: H=0.659414769, I=0.611257157, J=0.544472098, K=0.394088985, L=0.41179369  fmt 0.00%
    M:Q  entered values: M=0.6191, N=0.58, O=0.5196, P=0.3744, Q=0.4038  fmt 0.0%
    R:V  =H21   <- as written in R21  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.659414769, S=0.611257157, T=0.544472098, U=0.394088985, V=0.41179369
    W:X  entered values: W=7, X=2014416.365  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D21)   <- as written in Y21  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X21/Y21   <- as written in Z21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.2898858514
    F  EMPTY (no value, no formula)
[22] D="Kano" | E="Tsanyawa, Gabasawa, Dawakin Tofa, Dambatta, Bichi, Makoda, Minjibir & Kunchi" | G="10/6/2022 - 11/28/2022"
    C  entered values: C=14
    H:L  entered values: H=0.596480946, I=0.544636885, J=0.485043111, K=0.35241985, L=0.273205922  fmt 0.00%
    M:Q  entered values: M=0.6179, N=0.5632, O=0.5044, P=0.3717, Q=0.295  fmt 0.0%
    R:V  =H22   <- as written in R22  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.596480946, S=0.544636885, T=0.485043111, U=0.35241985, V=0.273205922
    W:X  entered values: W=8, X=2288479.886  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D22)   <- as written in Y22  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6004925.098
    Z  =X22/Y22   <- as written in Z22  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3811004881
    F  EMPTY (no value, no formula)
[23] D="Gombe" | E="Billiri, Funakaye, Kaltungo, Nafada & Shomgom" | G="11/24/2022 - 1/16/2022"
    C  entered values: C=15
    H:Q  entered values: H=0.77966372, I=0.753732512, J=0.693027852, K=0.545548342, L=0.512157492, M=0.7737, N=0.7428, O=0.6704, P=0.5245, Q=0.5076  fmt 0.00%
    R:V  =H23   <- as written in R23  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.77966372, S=0.753732512, T=0.693027852, U=0.545548342, V=0.512157492
    W:X  entered values: W=5, X=1129073.991  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D23)   <- as written in Y23  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X23/Y23   <- as written in Z23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3475190155
    F  EMPTY (no value, no formula)
[24] D="Kano" | E="Rimin Gado, Shanono, Tofa, Gwarzo, Kabo, Madobi, Bagwai & Karaye" | G="11/1/2022 - 12/20/2022"
    C  entered values: C=16
    H:L  entered values: H=0.601469665, I=0.563780789, J=0.505936612, K=0.371471057, L=0.3549699  fmt 0.00%
    M:Q  entered values: M=0.6039, N=0.5632, O=0.5045, P=0.3802, Q=0.3692  fmt 0.0%
    R:V  =H24   <- as written in R24  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.601469665, S=0.563780789, T=0.505936612, U=0.371471057, V=0.3549699
    W:X  entered values: W=8, X=1791740.203  fmt #,##0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D24)   <- as written in Y24  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6004925.098
    Z  =X24/Y24   <- as written in Z24  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.2983784434
    F  EMPTY (no value, no formula)
[25] D="Kaduna" | E="Ikara, Kudan, Makarfi, Sabon Gari, Soba & Zaria" | G="11/2/2022 - 1/25/2023"
    C,W  entered values: C=17, W=6
    H:Q  entered values: H=0.625540427, I=0.590765087, J=0.499717415, K=0.405610533, L=0.313797423, M=0.621, N=0.606, O=0.5168, P=0.4069, Q=0.3254  fmt 0.00%
    R:V  =H25   <- as written in R25  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.625540427, S=0.590765087, T=0.499717415, U=0.405610533, V=0.313797423
    X  entered values: X=2194458.434  fmt 0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D25)   <- as written in Y25  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=2194458.434
    Z  =X25/Y25   <- as written in Z25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=1
    F  EMPTY (no value, no formula)
[26] D="Adamawa" | E="Fufore, Ganye, Jada, Song, Toungo" | G="N/A" [note] | M:Q="N/A"
    C,W  entered values: C=18, W=5
    H:L  entered values: H=0.764516386, I=0.762262618, J=0.680111257, K=0.601526997, L=0.489509366  fmt 0.00%
    R:V  =H26   <- as written in R26  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.764516386, S=0.762262618, T=0.680111257, U=0.601526997, V=0.489509366
    X  entered values: X=1322205.819  fmt 0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D26)   <- as written in Y26  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=1322205.819
    Z  =X26/Y26   <- as written in Z26  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=1
    F  EMPTY (no value, no formula)
[27] D="Kano" | E="Ajingi, Gaya, Gezawa, Warawa, Dawakin Kudu, Wudil, Bunkure & Kura" | G="12/23/2022 - 3/7/2023"
    C,W  entered values: C=19, W=8
    H:Q  entered values: H=0.529320953, I=0.482030044, J=0.446549956, K=0.373436258, L=0.214885248, M=0.5406, N=0.4933, O=0.4503, P=0.3818, Q=0.2389  fmt 0.00%
    R:V  =H27   <- as written in R27  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.529320953, S=0.482030044, T=0.446549956, U=0.373436258, V=0.214885248
    X  entered values: X=1924705.009  fmt 0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D27)   <- as written in Y27  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=6004925.098
    Z  =X27/Y27   <- as written in Z27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=0.3205210685
    F  EMPTY (no value, no formula)
[28] D="Kebbi" | E="Fakai, Koko-Besse, Maiyama, Suru & Yauri" | G="12/29/2022 - 2/15/2023"
    C,W  entered values: C=20, W=5
    H:Q  entered values: H=0.255824866, I=0.251552979, J=0.205936084, K=0.143082084, L=0.136959847, M=0.2621, N=0.2643, O=0.213, P=0.1503, Q=0.1318  fmt 0.00%
    R:V  =H28   <- as written in R28  (pattern 1 of 3 in this row)  fmt 0.0%
        values: R=0.255824866, S=0.251552979, T=0.205936084, U=0.143082084, V=0.136959847
    X  entered values: X=991975.8425  fmt 0
    Y  =SUMIFS($X$9:$X$28,$D$9:$D$28,D28)   <- as written in Y28  (pattern 2 of 3 in this row)  fmt #,##0
        values: Y=991975.8425
    Z  =X28/Y28   <- as written in Z28  (pattern 3 of 3 in this row)  fmt 0.00%
        values: Z=1
    F  EMPTY (no value, no formula)
[29] C="Insert more rapid assessments results here!"
[33] B="BCG scarring estimates from New Incentives' rapid assessments"
[34] B="Source:" | C="New Incentives, Baseline vaccine coverage assessment data, 2023, 'Cohort Coverage' tab"
[35] B="Notes:" | C="We believe that self-reported vaccination coverage may overestimate vaccination coverage as a result of social desirability bias. Because BCG vaccination typically leaves a scar, we can compare the rate of BCG scars detected to the expected scar rate to estimate what we believe true BCG vaccine coverage to be. We then compare that value to the reported value to understand the extent of possible ov…" [note]
[37] B="Cohort" | C="State" | D="BCG coverage (self-reported)" | E="BCG scar rate" | F="Cohort population" | G="% of total population represented" | H="Implied adjustment due to reporting bias"
[38]
    B  entered values: B=1
    C  =D9   <- as written in C38  (pattern 1 of 5 in this row)
        values: C=Jigawa
    D  =R9   <- as written in D38  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.506754473
    E  entered values: E=0.398429019  fmt 0.0%
    F  =X9   <- as written in F38  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1149628.559
    G  =F38/SUM($F$38:$F$57)   <- as written in G38  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03497397001
    H  =(E38/$D$62)/D38   <- as written in H38  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8735964527
[39]
    B  entered values: B=2
    C  =D10   <- as written in C39  (pattern 1 of 5 in this row)
        values: C=Katsina
    D  =R10   <- as written in D39  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.498440971
    E  entered values: E=0.373242973  fmt 0.0%
    F  =X10   <- as written in F39  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1341222.111
    G  =F39/SUM($F$38:$F$57)   <- as written in G39  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.04080262404
    H  =(E39/$D$62)/D39   <- as written in H39  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8320231253
[40]
    B  entered values: B=3
    C  =D11   <- as written in C40  (pattern 1 of 5 in this row)
        values: C=Jigawa
    D  =R11   <- as written in D40  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.486440887
    E  entered values: E=0.324912258  fmt 0.0%
    F  =X11   <- as written in F40  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=955089.3014
    G  =F40/SUM($F$38:$F$57)   <- as written in G40  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02905570179
    H  =(E40/$D$62)/D40   <- as written in H40  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.7421531159
[41]
    B  entered values: B=4
    C  =D12   <- as written in C41  (pattern 1 of 5 in this row)
        values: C=Sokoto
    D  =R12   <- as written in D41  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.475844123
    E  entered values: E=0.48025717  fmt 0.0%
    F  =X12   <- as written in F41  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1943201.371
    G  =F41/SUM($F$38:$F$57)   <- as written in G41  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.05911602139
    H  =(E41/$D$62)/D41   <- as written in H41  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.121415716
[42]
    B  entered values: B=5
    C  =D13   <- as written in C42  (pattern 1 of 5 in this row)
        values: C=Katsina
    D  =R13   <- as written in D42  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.401630887
    E  entered values: E=0.347467214  fmt 0.0%
    F  =X13   <- as written in F42  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1497048.289
    G  =F42/SUM($F$38:$F$57)   <- as written in G42  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.04554316395
    H  =(E42/$D$62)/D42   <- as written in H42  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9612674093
[43]
    B  entered values: B=6
    C  =D14   <- as written in C43  (pattern 1 of 5 in this row)
        values: C=Sokoto
    D  =R14   <- as written in D43  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.222059461
    E  entered values: E=0.225996225  fmt 0.0%
    F  =X14   <- as written in F43  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1418158.692
    G  =F43/SUM($F$38:$F$57)   <- as written in G43  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0431431867
    H  =(E43/$D$62)/D43   <- as written in H43  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.130809359
[44]
    B  entered values: B=7
    C  =D15   <- as written in C44  (pattern 1 of 5 in this row)
        values: C=Jigawa
    D  =R15   <- as written in D44  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.680846289
    E  entered values: E=0.51669493  fmt 0.0%
    F  =X15   <- as written in F44  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1888111.207
    G  =F44/SUM($F$38:$F$57)   <- as written in G44  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.05744006983
    H  =(E44/$D$62)/D44   <- as written in H44  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.843223334
[45]
    B  entered values: B=8
    C  =D16   <- as written in C45  (pattern 1 of 5 in this row)
        values: C=Bauchi
    D  =R16   <- as written in D45  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.415837566
    E  entered values: E=0.33190258  fmt 0.0%
    F  =X16   <- as written in F45  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2434220.298
    G  =F45/SUM($F$38:$F$57)   <- as written in G45  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.07405378636
    H  =(E45/$D$62)/D45   <- as written in H45  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8868382142
[46]
    B  entered values: B=9
    C  =D17   <- as written in C46  (pattern 1 of 5 in this row)
        values: C=Sokoto
    D  =R17   <- as written in D46  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.25576808
    E  entered values: E=0.205837031  fmt 0.0%
    F  =X17   <- as written in F46  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1093111.655
    G  =F46/SUM($F$38:$F$57)   <- as written in G46  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03325461422
    H  =(E46/$D$62)/D46   <- as written in H46  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8941999808
[47]
    B  entered values: B=10
    C  =D18   <- as written in C47  (pattern 1 of 5 in this row)
        values: C=Bauchi
    D  =R18   <- as written in D47  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.586474181
    E  entered values: E=0.572020512  fmt 0.0%
    F  =X18   <- as written in F47  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2500361.901
    G  =F47/SUM($F$38:$F$57)   <- as written in G47  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.07606594446
    H  =(E47/$D$62)/D47   <- as written in H47  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.083727754
[48]
    B  entered values: B=11
    C  =D19   <- as written in C48  (pattern 1 of 5 in this row)
        values: C=Jigawa
    D  =R19   <- as written in D48  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.681784241
    E  entered values: E=0.511533115  fmt 0.0%
    F  =X19   <- as written in F48  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=873885.9219
    G  =F48/SUM($F$38:$F$57)   <- as written in G48  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0265853347
    H  =(E48/$D$62)/D48   <- as written in H48  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8336510198
[49]
    B  entered values: B=12
    C  =D20   <- as written in C49  (pattern 1 of 5 in this row)
        values: C=Gombe
    D  =R20   <- as written in D49  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.660495123
    E  entered values: E=0.601014649  fmt 0.0%
    F  =X20   <- as written in F49  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2119882.01
    G  =F49/SUM($F$38:$F$57)   <- as written in G49  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.06449099517
    H  =(E49/$D$62)/D49   <- as written in H49  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.011050697
[50]
    B  entered values: B=13
    C  =D21   <- as written in C50  (pattern 1 of 5 in this row)
        values: C=Bauchi
    D  =R21   <- as written in D50  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.659414769
    E  entered values: E=0.583158488  fmt 0.0%
    F  =X21   <- as written in F50  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2014416.365
    G  =F50/SUM($F$38:$F$57)   <- as written in G50  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.06128252207
    H  =(E50/$D$62)/D50   <- as written in H50  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9826195985
[51]
    B  entered values: B=14
    C  =D22   <- as written in C51  (pattern 1 of 5 in this row)
        values: C=Kano
    D  =R22   <- as written in D51  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.596480946
    E  entered values: E=0.506464624  fmt 0.0%
    F  =X22   <- as written in F51  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2288479.886
    G  =F51/SUM($F$38:$F$57)   <- as written in G51  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.06962007534
    H  =(E51/$D$62)/D51   <- as written in H51  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9434307582
[52]
    B  entered values: B=15
    C  =D23   <- as written in C52  (pattern 1 of 5 in this row)
        values: C=Gombe
    D  =R23   <- as written in D52  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.77966372
    E  entered values: E=0.720056601  fmt 0.0%
    F  =X23   <- as written in F52  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1129073.991
    G  =F52/SUM($F$38:$F$57)   <- as written in G52  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03434865947
    H  =(E52/$D$62)/D52   <- as written in H52  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.026164062
[53]
    B  entered values: B=16
    C  =D24   <- as written in C53  (pattern 1 of 5 in this row)
        values: C=Kano
    D  =R24   <- as written in D53  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.601469665
    E  entered values: E=0.494939002  fmt 0.0%
    F  =X24   <- as written in F53  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1791740.203
    G  =F53/SUM($F$38:$F$57)   <- as written in G53  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.05450827368
    H  =(E53/$D$62)/D53   <- as written in H53  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9143141482
[54]
    B  entered values: B=17
    C  =D25   <- as written in C54  (pattern 1 of 5 in this row)
        values: C=Kaduna
    D  =R25   <- as written in D54  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.625540427
    E  entered values: E=0.556679396  fmt 0.0%
    F  =X25   <- as written in F54  (pattern 3 of 5 in this row)  fmt 0
        values: F=2194458.434
    G  =F54/SUM($F$38:$F$57)   <- as written in G54  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.06675975718
    H  =(E54/$D$62)/D54   <- as written in H54  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9887972632
[55]
    B  entered values: B=18
    C  =D26   <- as written in C55  (pattern 1 of 5 in this row)
        values: C=Adamawa
    D  =R26   <- as written in D55  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.764516386
    E  entered values: E=0.73840106  fmt 0.0%
    F  =X26   <- as written in F55  (pattern 3 of 5 in this row)  fmt 0
        values: F=1322205.819
    G  =F55/SUM($F$38:$F$57)   <- as written in G55  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.04022411091
    H  =(E55/$D$62)/D55   <- as written in H55  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.07315636
[56]
    B  entered values: B=19
    C  =D27   <- as written in C56  (pattern 1 of 5 in this row)
        values: C=Kano
    D  =R27   <- as written in D56  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.529320953
    E  entered values: E=0.468498355  fmt 0.0%
    F  =X27   <- as written in F56  (pattern 3 of 5 in this row)  fmt 0
        values: F=1924705.009
    G  =F56/SUM($F$38:$F$57)   <- as written in G56  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.05855332553
    H  =(E56/$D$62)/D56   <- as written in H56  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9834368446
[57]
    B  entered values: B=20
    C  =D28   <- as written in C57  (pattern 1 of 5 in this row)
        values: C=Kebbi
    D  =R28   <- as written in D57  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.255824866
    E  entered values: E=0.245364912  fmt 0.0%
    F  =X28   <- as written in F57  (pattern 3 of 5 in this row)  fmt 0
        values: F=991975.8425
    G  =F57/SUM($F$38:$F$57)   <- as written in G57  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03017786318
    H  =(E57/$D$62)/D57   <- as written in H57  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.065680926
[58]
    C  =D29   <- as written in C58
        values: C=
[59] B="Calculation of average over-reporting based on BCG scar rates"
[60] B="Percent of children reported to be vaccinated against BCG"
    D  =SUMPRODUCT(D38:D57,G38:G57)   <- as written in D60  fmt 0.0%
        values: D=0.5446663322
[61] B="Percent of children with BCG scars detected"
    D  =SUMPRODUCT(E38:E57,G38:G57)   <- as written in D61  fmt 0.0%
        values: D=0.4739544074
[62] B="Percent of children who receive BCG vaccine who are expected to scar" [note]
    D  entered values: D=0.9  fmt 0%
[63] B="Percent of children we think were vaccinated based on scarring"
    D  =D61/D62   <- as written in D63  fmt 0.0%
        values: D=0.5266160082
[64] B="Implied adjustment due to reporting bias"
    D  =D63/D60   <- as written in D64  fmt 0.0%
        values: D=0.96685985
[66] B="Summarised baseline coverage estimates from New Incentives' data"
[68] C="Unadjusted coverage estimates" | H="Coverage estimates adjusted for reporting bias" | M="Scope of survey coverage by state"
[69] B="State" | C="BCG" | D="Measles1" | E="PENTA1" | F="PENTA2" | G="PENTA3" | H="BCG" | I="Measles1" | J="PENTA1" | K="PENTA2" | L="PENTA3" | M="# of LGAs surveyed in state" | N="Total # of LGAs in state" [note] | O="% of LGAs surveyed in state" | P="Do we have rapid assessment data?" | Q="Were >60% of LGAs surveyed?"
[70] B="Abia"
    C  =SUMPRODUCT(--($D$9:$D$31=$B70),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C70  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B70),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D70  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B70),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E70  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B70),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F70  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B70),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G70  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C70=0,"N/A",C70*$D$64)   <- as written in H70  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B70)   <- as written in M70  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=17
    O  =IFERROR(M70/N70,"N/A")   <- as written in O70  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H70="N/A",0,1)   <- as written in P70  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O70>0.6,O70<=1),1,0)   <- as written in Q70  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[71] B="Adamawa"
    C  =SUMPRODUCT(--($D$9:$D$31=$B71),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C71  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.764516386
    D  =SUMPRODUCT(--($D$9:$D$31=$B71),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D71  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.489509366
    E  =SUMPRODUCT(--($D$9:$D$31=$B71),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E71  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.762262618
    F  =SUMPRODUCT(--($D$9:$D$31=$B71),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F71  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.680111257
    G  =SUMPRODUCT(--($D$9:$D$31=$B71),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G71  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.601526997
    H:L  =IF(C71=0,"N/A",C71*$D$64)   <- as written in H71  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.7391801983, I=0.4732869522, J=0.7370011205, K=0.6575722679, L=0.5815923021
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B71)   <- as written in M71  (pattern 7 of 10 in this row)
        values: M=5
    N  entered values: N=21
    O  =IFERROR(M71/N71,"N/A")   <- as written in O71  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.2380952381
    P  =IF(H71="N/A",0,1)   <- as written in P71  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O71>0.6,O71<=1),1,0)   <- as written in Q71  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[72] B="Akwa Ibom"
    C  =SUMPRODUCT(--($D$9:$D$31=$B72),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C72  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B72),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D72  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B72),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E72  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B72),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F72  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B72),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G72  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C72=0,"N/A",C72*$D$64)   <- as written in H72  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B72)   <- as written in M72  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=31
    O  =IFERROR(M72/N72,"N/A")   <- as written in O72  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H72="N/A",0,1)   <- as written in P72  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O72>0.6,O72<=1),1,0)   <- as written in Q72  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[73] B="Anambra"
    C  =SUMPRODUCT(--($D$9:$D$31=$B73),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C73  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B73),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D73  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B73),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E73  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B73),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F73  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B73),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G73  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C73=0,"N/A",C73*$D$64)   <- as written in H73  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B73)   <- as written in M73  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=21
    O  =IFERROR(M73/N73,"N/A")   <- as written in O73  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H73="N/A",0,1)   <- as written in P73  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O73>0.6,O73<=1),1,0)   <- as written in Q73  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[74] B="Bauchi"
    C  =SUMPRODUCT(--($D$9:$D$31=$B74),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C74  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.5478449605
    D  =SUMPRODUCT(--($D$9:$D$31=$B74),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D74  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.3502030362
    E  =SUMPRODUCT(--($D$9:$D$31=$B74),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E74  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.4941137661
    F  =SUMPRODUCT(--($D$9:$D$31=$B74),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F74  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.4449349588
    G  =SUMPRODUCT(--($D$9:$D$31=$B74),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G74  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.3470317251
    H:L  =IF(C74=0,"N/A",C74*$D$64)   <- as written in H74  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.5296892963, I=0.3385972551, J=0.4777387618, K=0.4301897475, L=0.3355310417
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B74)   <- as written in M74  (pattern 7 of 10 in this row)
        values: M=20
    N  entered values: N=20
    O  =IFERROR(M74/N74,"N/A")   <- as written in O74  (pattern 8 of 10 in this row)  fmt 0%
        values: O=1
    P  =IF(H74="N/A",0,1)   <- as written in P74  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O74>0.6,O74<=1),1,0)   <- as written in Q74  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=1
[75] B="Bayelsa"
    C  =SUMPRODUCT(--($D$9:$D$31=$B75),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C75  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B75),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D75  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B75),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E75  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B75),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F75  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B75),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G75  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C75=0,"N/A",C75*$D$64)   <- as written in H75  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B75)   <- as written in M75  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=8
    O  =IFERROR(M75/N75,"N/A")   <- as written in O75  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H75="N/A",0,1)   <- as written in P75  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O75>0.6,O75<=1),1,0)   <- as written in Q75  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[76] B="Benue"
    C  =SUMPRODUCT(--($D$9:$D$31=$B76),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C76  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B76),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D76  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B76),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E76  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B76),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F76  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B76),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G76  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C76=0,"N/A",C76*$D$64)   <- as written in H76  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B76)   <- as written in M76  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=23
    O  =IFERROR(M76/N76,"N/A")   <- as written in O76  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H76="N/A",0,1)   <- as written in P76  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O76>0.6,O76<=1),1,0)   <- as written in Q76  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[77] B="Borno"
    C  =SUMPRODUCT(--($D$9:$D$31=$B77),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C77  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B77),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D77  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B77),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E77  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B77),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F77  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B77),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G77  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C77=0,"N/A",C77*$D$64)   <- as written in H77  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B77)   <- as written in M77  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=27
    O  =IFERROR(M77/N77,"N/A")   <- as written in O77  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H77="N/A",0,1)   <- as written in P77  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O77>0.6,O77<=1),1,0)   <- as written in Q77  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[78] B="Cross River"
    C  =SUMPRODUCT(--($D$9:$D$31=$B78),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C78  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B78),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D78  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B78),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E78  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B78),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F78  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B78),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G78  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C78=0,"N/A",C78*$D$64)   <- as written in H78  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B78)   <- as written in M78  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=18
    O  =IFERROR(M78/N78,"N/A")   <- as written in O78  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H78="N/A",0,1)   <- as written in P78  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O78>0.6,O78<=1),1,0)   <- as written in Q78  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[79] B="Delta"
    C  =SUMPRODUCT(--($D$9:$D$31=$B79),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C79  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B79),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D79  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B79),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E79  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B79),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F79  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B79),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G79  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C79=0,"N/A",C79*$D$64)   <- as written in H79  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B79)   <- as written in M79  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=25
    O  =IFERROR(M79/N79,"N/A")   <- as written in O79  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H79="N/A",0,1)   <- as written in P79  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O79>0.6,O79<=1),1,0)   <- as written in Q79  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[80] B="Ebonyi"
    C  =SUMPRODUCT(--($D$9:$D$31=$B80),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C80  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B80),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D80  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B80),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E80  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B80),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F80  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B80),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G80  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C80=0,"N/A",C80*$D$64)   <- as written in H80  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B80)   <- as written in M80  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=12
    O  =IFERROR(M80/N80,"N/A")   <- as written in O80  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H80="N/A",0,1)   <- as written in P80  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O80>0.6,O80<=1),1,0)   <- as written in Q80  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[81] B="Edo"
    C  =SUMPRODUCT(--($D$9:$D$31=$B81),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C81  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B81),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D81  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B81),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E81  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B81),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F81  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B81),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G81  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C81=0,"N/A",C81*$D$64)   <- as written in H81  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B81)   <- as written in M81  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=18
    O  =IFERROR(M81/N81,"N/A")   <- as written in O81  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H81="N/A",0,1)   <- as written in P81  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O81>0.6,O81<=1),1,0)   <- as written in Q81  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[82] B="Ekiti"
    C  =SUMPRODUCT(--($D$9:$D$31=$B82),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C82  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B82),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D82  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B82),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E82  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B82),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F82  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B82),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G82  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C82=0,"N/A",C82*$D$64)   <- as written in H82  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B82)   <- as written in M82  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=16
    O  =IFERROR(M82/N82,"N/A")   <- as written in O82  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H82="N/A",0,1)   <- as written in P82  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O82>0.6,O82<=1),1,0)   <- as written in Q82  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[83] B="Enugu"
    C  =SUMPRODUCT(--($D$9:$D$31=$B83),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C83  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B83),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D83  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B83),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E83  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B83),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F83  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B83),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G83  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C83=0,"N/A",C83*$D$64)   <- as written in H83  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B83)   <- as written in M83  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=17
    O  =IFERROR(M83/N83,"N/A")   <- as written in O83  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H83="N/A",0,1)   <- as written in P83  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O83>0.6,O83<=1),1,0)   <- as written in Q83  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[84] B="FCT"
    C  =SUMPRODUCT(--($D$9:$D$31=$B84),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C84  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B84),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D84  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B84),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E84  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B84),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F84  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B84),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G84  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C84=0,"N/A",C84*$D$64)   <- as written in H84  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B84)   <- as written in M84  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=6
    O  =IFERROR(M84/N84,"N/A")   <- as written in O84  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H84="N/A",0,1)   <- as written in P84  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O84>0.6,O84<=1),1,0)   <- as written in Q84  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[85] B="Gombe"
    C  =SUMPRODUCT(--($D$9:$D$31=$B85),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C85  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.7019084765
    D  =SUMPRODUCT(--($D$9:$D$31=$B85),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D85  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.4523351723
    E  =SUMPRODUCT(--($D$9:$D$31=$B85),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E85  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.6517772264
    F  =SUMPRODUCT(--($D$9:$D$31=$B85),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F85  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.6096719414
    G  =SUMPRODUCT(--($D$9:$D$31=$B85),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G85  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.4808214897
    H:L  =IF(C85=0,"N/A",C85*$D$64)   <- as written in H85  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.6786471243, I=0.4373447168, J=0.6301772314, K=0.5894673218, L=0.4648869934
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B85)   <- as written in M85  (pattern 7 of 10 in this row)
        values: M=11
    N  entered values: N=11
    O  =IFERROR(M85/N85,"N/A")   <- as written in O85  (pattern 8 of 10 in this row)  fmt 0%
        values: O=1
    P  =IF(H85="N/A",0,1)   <- as written in P85  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O85>0.6,O85<=1),1,0)   <- as written in Q85  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=1
[86] B="Imo"
    C  =SUMPRODUCT(--($D$9:$D$31=$B86),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C86  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B86),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D86  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B86),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E86  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B86),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F86  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B86),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G86  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C86=0,"N/A",C86*$D$64)   <- as written in H86  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B86)   <- as written in M86  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=27
    O  =IFERROR(M86/N86,"N/A")   <- as written in O86  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H86="N/A",0,1)   <- as written in P86  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O86>0.6,O86<=1),1,0)   <- as written in Q86  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[87] B="Jigawa"
    C  =SUMPRODUCT(--($D$9:$D$31=$B87),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C87  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.6017383525
    D  =SUMPRODUCT(--($D$9:$D$31=$B87),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D87  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.3727750648
    E  =SUMPRODUCT(--($D$9:$D$31=$B87),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E87  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.5679214257
    F  =SUMPRODUCT(--($D$9:$D$31=$B87),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F87  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.5095040142
    G  =SUMPRODUCT(--($D$9:$D$31=$B87),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G87  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.3888666512
    H:L  =IF(C87=0,"N/A",C87*$D$64)   <- as written in H87  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.5817966533, I=0.3604212432, J=0.5491004244, K=0.4926189747, L=0.3759795521
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B87)   <- as written in M87  (pattern 7 of 10 in this row)
        values: M=23
    N  entered values: N=27
    O  =IFERROR(M87/N87,"N/A")   <- as written in O87  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.8518518519
    P  =IF(H87="N/A",0,1)   <- as written in P87  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O87>0.6,O87<=1),1,0)   <- as written in Q87  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=1
[88] B="Kaduna"
    C  =SUMPRODUCT(--($D$9:$D$31=$B88),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C88  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.625540427
    D  =SUMPRODUCT(--($D$9:$D$31=$B88),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D88  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.313797423
    E  =SUMPRODUCT(--($D$9:$D$31=$B88),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E88  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.590765087
    F  =SUMPRODUCT(--($D$9:$D$31=$B88),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F88  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.499717415
    G  =SUMPRODUCT(--($D$9:$D$31=$B88),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G88  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.405610533
    H:L  =IF(C88=0,"N/A",C88*$D$64)   <- as written in H88  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.6048099234, I=0.3033981293, J=0.5711870434, K=0.4831567049, L=0.3921685391
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B88)   <- as written in M88  (pattern 7 of 10 in this row)
        values: M=6
    N  entered values: N=23
    O  =IFERROR(M88/N88,"N/A")   <- as written in O88  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.2608695652
    P  =IF(H88="N/A",0,1)   <- as written in P88  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O88>0.6,O88<=1),1,0)   <- as written in Q88  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[89] B="Kano"
    C  =SUMPRODUCT(--($D$9:$D$31=$B89),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C89  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.5764432795
    D  =SUMPRODUCT(--($D$9:$D$31=$B89),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D89  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.2789095257
    E  =SUMPRODUCT(--($D$9:$D$31=$B89),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E89  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.5302822017
    F  =SUMPRODUCT(--($D$9:$D$31=$B89),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F89  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.4789394141
    G  =SUMPRODUCT(--($D$9:$D$31=$B89),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G89  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.364840521
    H:L  =IF(C89=0,"N/A",C89*$D$64)   <- as written in H89  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.5573398627, I=0.2696664222, J=0.51270857, K=0.4630672901, L=0.3527496514
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B89)   <- as written in M89  (pattern 7 of 10 in this row)
        values: M=24
    N  entered values: N=44
    O  =IFERROR(M89/N89,"N/A")   <- as written in O89  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.5454545455
    P  =IF(H89="N/A",0,1)   <- as written in P89  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O89>0.6,O89<=1),1,0)   <- as written in Q89  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[90] B="Katsina"
    C  =SUMPRODUCT(--($D$9:$D$31=$B90),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C90  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.4473784047
    D  =SUMPRODUCT(--($D$9:$D$31=$B90),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D90  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.2903462728
    E  =SUMPRODUCT(--($D$9:$D$31=$B90),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E90  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.4237512104
    F  =SUMPRODUCT(--($D$9:$D$31=$B90),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F90  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.4019636401
    G  =SUMPRODUCT(--($D$9:$D$31=$B90),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G90  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.3244713346
    H:L  =IF(C90=0,"N/A",C90*$D$64)   <- as written in H90  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.4325522172, I=0.2807241537, J=0.4097080317, K=0.3886425048, L=0.3137183059
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B90)   <- as written in M90  (pattern 7 of 10 in this row)
        values: M=12
    N  entered values: N=34
    O  =IFERROR(M90/N90,"N/A")   <- as written in O90  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.3529411765
    P  =IF(H90="N/A",0,1)   <- as written in P90  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O90>0.6,O90<=1),1,0)   <- as written in Q90  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[91] B="Kebbi"
    C  =SUMPRODUCT(--($D$9:$D$31=$B91),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C91  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.255824866
    D  =SUMPRODUCT(--($D$9:$D$31=$B91),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D91  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.136959847
    E  =SUMPRODUCT(--($D$9:$D$31=$B91),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E91  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.251552979
    F  =SUMPRODUCT(--($D$9:$D$31=$B91),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F91  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.205936084
    G  =SUMPRODUCT(--($D$9:$D$31=$B91),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G91  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.143082084
    H:L  =IF(C91=0,"N/A",C91*$D$64)   <- as written in H91  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.2473467916, I=0.1324209771, J=0.2432164755, K=0.1991113313, L=0.1383403223
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B91)   <- as written in M91  (pattern 7 of 10 in this row)
        values: M=5
    N  entered values: N=21
    O  =IFERROR(M91/N91,"N/A")   <- as written in O91  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.2380952381
    P  =IF(H91="N/A",0,1)   <- as written in P91  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O91>0.6,O91<=1),1,0)   <- as written in Q91  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[92] B="Kogi"
    C  =SUMPRODUCT(--($D$9:$D$31=$B92),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C92  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B92),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D92  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B92),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E92  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B92),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F92  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B92),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G92  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C92=0,"N/A",C92*$D$64)   <- as written in H92  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B92)   <- as written in M92  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=21
    O  =IFERROR(M92/N92,"N/A")   <- as written in O92  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H92="N/A",0,1)   <- as written in P92  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O92>0.6,O92<=1),1,0)   <- as written in Q92  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[93] B="Kwara"
    C  =SUMPRODUCT(--($D$9:$D$31=$B93),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C93  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B93),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D93  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B93),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E93  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B93),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F93  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B93),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G93  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C93=0,"N/A",C93*$D$64)   <- as written in H93  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B93)   <- as written in M93  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=16
    O  =IFERROR(M93/N93,"N/A")   <- as written in O93  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H93="N/A",0,1)   <- as written in P93  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O93>0.6,O93<=1),1,0)   <- as written in Q93  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[94] B="Lagos"
    C  =SUMPRODUCT(--($D$9:$D$31=$B94),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C94  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B94),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D94  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B94),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E94  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B94),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F94  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B94),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G94  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C94=0,"N/A",C94*$D$64)   <- as written in H94  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B94)   <- as written in M94  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=20
    O  =IFERROR(M94/N94,"N/A")   <- as written in O94  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H94="N/A",0,1)   <- as written in P94  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O94>0.6,O94<=1),1,0)   <- as written in Q94  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[95] B="Nasarawa"
    C  =SUMPRODUCT(--($D$9:$D$31=$B95),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C95  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B95),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D95  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B95),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E95  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B95),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F95  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B95),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G95  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C95=0,"N/A",C95*$D$64)   <- as written in H95  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B95)   <- as written in M95  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=13
    O  =IFERROR(M95/N95,"N/A")   <- as written in O95  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H95="N/A",0,1)   <- as written in P95  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O95>0.6,O95<=1),1,0)   <- as written in Q95  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[96] B="Niger"
    C  =SUMPRODUCT(--($D$9:$D$31=$B96),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C96  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B96),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D96  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B96),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E96  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B96),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F96  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B96),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G96  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C96=0,"N/A",C96*$D$64)   <- as written in H96  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B96)   <- as written in M96  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=25
    O  =IFERROR(M96/N96,"N/A")   <- as written in O96  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H96="N/A",0,1)   <- as written in P96  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O96>0.6,O96<=1),1,0)   <- as written in Q96  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[97] B="Ogun"
    C  =SUMPRODUCT(--($D$9:$D$31=$B97),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C97  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B97),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D97  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B97),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E97  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B97),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F97  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B97),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G97  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C97=0,"N/A",C97*$D$64)   <- as written in H97  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B97)   <- as written in M97  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=20
    O  =IFERROR(M97/N97,"N/A")   <- as written in O97  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H97="N/A",0,1)   <- as written in P97  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O97>0.6,O97<=1),1,0)   <- as written in Q97  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[98] B="Ondo"
    C  =SUMPRODUCT(--($D$9:$D$31=$B98),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C98  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B98),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D98  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B98),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E98  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B98),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F98  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B98),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G98  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C98=0,"N/A",C98*$D$64)   <- as written in H98  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B98)   <- as written in M98  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=18
    O  =IFERROR(M98/N98,"N/A")   <- as written in O98  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H98="N/A",0,1)   <- as written in P98  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O98>0.6,O98<=1),1,0)   <- as written in Q98  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[99] B="Osun"
    C  =SUMPRODUCT(--($D$9:$D$31=$B99),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C99  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B99),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D99  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B99),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E99  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B99),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F99  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B99),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G99  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C99=0,"N/A",C99*$D$64)   <- as written in H99  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B99)   <- as written in M99  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=30
    O  =IFERROR(M99/N99,"N/A")   <- as written in O99  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H99="N/A",0,1)   <- as written in P99  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O99>0.6,O99<=1),1,0)   <- as written in Q99  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[100] B="Oyo"
    C  =SUMPRODUCT(--($D$9:$D$31=$B100),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C100  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B100),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D100  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B100),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E100  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B100),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F100  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B100),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G100  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C100=0,"N/A",C100*$D$64)   <- as written in H100  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B100)   <- as written in M100  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=33
    O  =IFERROR(M100/N100,"N/A")   <- as written in O100  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H100="N/A",0,1)   <- as written in P100  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O100>0.6,O100<=1),1,0)   <- as written in Q100  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[101] B="Plateau"
    C  =SUMPRODUCT(--($D$9:$D$31=$B101),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C101  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B101),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D101  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B101),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E101  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B101),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F101  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B101),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G101  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C101=0,"N/A",C101*$D$64)   <- as written in H101  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B101)   <- as written in M101  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=17
    O  =IFERROR(M101/N101,"N/A")   <- as written in O101  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H101="N/A",0,1)   <- as written in P101  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O101>0.6,O101<=1),1,0)   <- as written in Q101  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[102] B="Rivers"
    C  =SUMPRODUCT(--($D$9:$D$31=$B102),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C102  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B102),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D102  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B102),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E102  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B102),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F102  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B102),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G102  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C102=0,"N/A",C102*$D$64)   <- as written in H102  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B102)   <- as written in M102  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=23
    O  =IFERROR(M102/N102,"N/A")   <- as written in O102  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H102="N/A",0,1)   <- as written in P102  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O102>0.6,O102<=1),1,0)   <- as written in Q102  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[103] B="Sokoto"
    C  =SUMPRODUCT(--($D$9:$D$31=$B103),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C103  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0.3410414685
    D  =SUMPRODUCT(--($D$9:$D$31=$B103),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D103  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0.1994737112
    E  =SUMPRODUCT(--($D$9:$D$31=$B103),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E103  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0.2617849928
    F  =SUMPRODUCT(--($D$9:$D$31=$B103),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F103  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0.2443729447
    G  =SUMPRODUCT(--($D$9:$D$31=$B103),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G103  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0.1755221888
    H:L  =IF(C103=0,"N/A",C103*$D$64)   <- as written in H103  (pattern 6 of 10 in this row)  fmt 0%
        values: H=0.3297393031, I=0.1928631225, J=0.2531093988, K=0.2362743887, L=0.1697053572
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B103)   <- as written in M103  (pattern 7 of 10 in this row)
        values: M=14
    N  entered values: N=23
    O  =IFERROR(M103/N103,"N/A")   <- as written in O103  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0.6086956522
    P  =IF(H103="N/A",0,1)   <- as written in P103  (pattern 9 of 10 in this row)
        values: P=1
    Q  =IF(AND(O103>0.6,O103<=1),1,0)   <- as written in Q103  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=1
[104] B="Taraba"
    C  =SUMPRODUCT(--($D$9:$D$31=$B104),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C104  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B104),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D104  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B104),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E104  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B104),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F104  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B104),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G104  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C104=0,"N/A",C104*$D$64)   <- as written in H104  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B104)   <- as written in M104  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=16
    O  =IFERROR(M104/N104,"N/A")   <- as written in O104  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H104="N/A",0,1)   <- as written in P104  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O104>0.6,O104<=1),1,0)   <- as written in Q104  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[105] B="Yobe"
    C  =SUMPRODUCT(--($D$9:$D$31=$B105),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C105  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B105),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D105  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B105),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E105  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B105),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F105  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B105),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G105  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C105=0,"N/A",C105*$D$64)   <- as written in H105  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B105)   <- as written in M105  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=17
    O  =IFERROR(M105/N105,"N/A")   <- as written in O105  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H105="N/A",0,1)   <- as written in P105  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O105>0.6,O105<=1),1,0)   <- as written in Q105  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
[106] B="Zamfara"
    C  =SUMPRODUCT(--($D$9:$D$31=$B106),$R$9:$R$31*$Z$9:$Z$31)   <- as written in C106  (pattern 1 of 10 in this row)  fmt 0%
        values: C=0
    D  =SUMPRODUCT(--($D$9:$D$31=$B106),$V$9:$V$31*$Z$9:$Z$31)   <- as written in D106  (pattern 2 of 10 in this row)  fmt 0%
        values: D=0
    E  =SUMPRODUCT(--($D$9:$D$31=$B106),$S$9:$S$31*$Z$9:$Z$31)   <- as written in E106  (pattern 3 of 10 in this row)  fmt 0%
        values: E=0
    F  =SUMPRODUCT(--($D$9:$D$31=$B106),$T$9:$T$31*$Z$9:$Z$31)   <- as written in F106  (pattern 4 of 10 in this row)  fmt 0%
        values: F=0
    G  =SUMPRODUCT(--($D$9:$D$31=$B106),$U$9:$U$31*$Z$9:$Z$31)   <- as written in G106  (pattern 5 of 10 in this row)  fmt 0%
        values: G=0
    H:L  =IF(C106=0,"N/A",C106*$D$64)   <- as written in H106  (pattern 6 of 10 in this row)
        values: H=N/A, I=N/A, J=N/A, K=N/A, L=N/A
    M  =SUMIFS($W$9:$W$31,$D$9:$D$31,B106)   <- as written in M106  (pattern 7 of 10 in this row)
        values: M=0
    N  entered values: N=14
    O  =IFERROR(M106/N106,"N/A")   <- as written in O106  (pattern 8 of 10 in this row)  fmt 0%
        values: O=0
    P  =IF(H106="N/A",0,1)   <- as written in P106  (pattern 9 of 10 in this row)
        values: P=0
    Q  =IF(AND(O106>0.6,O106<=1),1,0)   <- as written in Q106  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=0
```
