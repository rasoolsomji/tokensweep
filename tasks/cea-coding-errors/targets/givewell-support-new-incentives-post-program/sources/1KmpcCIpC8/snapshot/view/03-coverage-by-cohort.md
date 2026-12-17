# Coverage by cohort

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="New Incentives, Baseline coverage results, August 2024" | D="Weighted coverage (qualified)" | J="Weighted coverage (planned)" | P="Difference between planned and qualified" | Q="Final coverage estimate" | W="Cohort contribution to state-level coverage"
[2] A="Cohort" | B="State" | C="LGAs" | D="BCG" | E="PENTA 1" | F="PENTA 2" | G="PENTA 3" | H="Measles" | I="BCG scar rate" | J="BCG" | K="PENTA 1" | L="PENTA 2" | M="PENTA 3" | N="Measles" | O="BCG scar rate" | Q="BCG" | R="PENTA 1" | S="PENTA 2" | T="PENTA 3" | U="Measles" | V="BCG scar rate" | W="Number of LGAs in cohort" | X="Total population in cohort" [note] | Y="Total population in state" | Z="State-level weight"
[3] B="Jigawa" | C="Miga, Malam Madori, Ringim & Kafin Hausa"
    A  entered values: A=1
    D:O  entered values: D=0.5113, E=0.4393, F=0.4106, G=0.3014, H=0.2827, I=0.3978, J=0.5422, K=0.4795, L=0.4414, M=0.3247, N=0.3163, O=0.4212  fmt 0.0%
    P  =AVERAGE(ABS(J3-D3),ABS(K3-E3),ABS(L3-F3),ABS(M3-G3),ABS(N3-H3))   <- as written in P3  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.03176
    Q:V  =D3   <- as written in Q3  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.5113, R=0.4393, S=0.4106, T=0.3014, U=0.2827, V=0.3978
    W:X  entered values: W=4, X=1149628.559  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B3)   <- as written in Y3  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X3/Y3   <- as written in Z3  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2362227009
[4] B="Katsina" | C="Charanchi, Ingawa, Kaita, Kusada, Mai'Adua & Sandamu"
    A  entered values: A=2
    D:O  entered values: D=0.4709, E=0.4056, F=0.3908, G=0.2995, H=0.2682, I=0.3522, J=0.4875, K=0.4077, L=0.383, M=0.2951, N=0.2131, O=0.337  fmt 0.0%
    P  =AVERAGE(ABS(J4-D4),ABS(K4-E4),ABS(L4-F4),ABS(M4-G4),ABS(N4-H4))   <- as written in P4  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0172
    Q:V  =D4   <- as written in Q4  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4709, R=0.4056, S=0.3908, T=0.2995, U=0.2682, V=0.3522
    W:X  entered values: W=6, X=1341222.111  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B4)   <- as written in Y4  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X4/Y4   <- as written in Z4  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4725490958
[5] B="Jigawa" | C="Guri, Gwaram, Kazaure & Garki"
    A  entered values: A=3
    D:O  entered values: D=0.4857, E=0.4732, F=0.4365, G=0.3467, H=0.3048, I=0.3485, J=0.5388, K=0.4889, L=0.4764, M=0.4157, N=0.372, O=0.395  fmt 0.0%
    P  =AVERAGE(ABS(J5-D5),ABS(K5-E5),ABS(L5-F5),ABS(M5-G5),ABS(N5-H5))   <- as written in P5  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.04898
    Q:V  =AVERAGE(D5,J5)   <- as written in Q5  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.51225, R=0.48105, S=0.45645, T=0.3812, U=0.3384, V=0.37175
    W:X  entered values: W=4, X=955089.3014  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B5)   <- as written in Y5  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X5/Y5   <- as written in Z5  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.1962492777
[6] B="Sokoto" | C="Kware, Sokoto North, Sokoto South & Wamakko"
    A  entered values: A=4
    D:O  entered values: D=0.4634, E=0.3651, F=0.3554, G=0.248, H=0.2287, I=0.4691, J=0.5419, K=0.4376, L=0.4259, M=0.3052, N=0.34, O=0.5226  fmt 0.0%
    P  =AVERAGE(ABS(J6-D6),ABS(K6-E6),ABS(L6-F6),ABS(M6-G6),ABS(N6-H6))   <- as written in P6  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.078
    Q:V  =AVERAGE(D6,J6)   <- as written in Q6  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.50265, R=0.40135, S=0.39065, T=0.2766, U=0.28435, V=0.49585
    W:X  entered values: W=4, X=1943201.371  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B6)   <- as written in Y6  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X6/Y6   <- as written in Z6  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4362361004
[7] B="Katsina" | C="Danja, Funtua, Kankia, Katsina, Mani & Musawa"
    A  entered values: A=5
    D:O  entered values: D=0.3842, E=0.3782, F=0.3609, G=0.297, H=0.2673, I=0.3477, J=0.4064, K=0.4096, L=0.388, M=0.3312, N=0.2915, O=0.3514  fmt 0.0%
    P  =AVERAGE(ABS(J7-D7),ABS(K7-E7),ABS(L7-F7),ABS(M7-G7),ABS(N7-H7))   <- as written in P7  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02782
    Q:V  =D7   <- as written in Q7  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.3842, R=0.3782, S=0.3609, T=0.297, U=0.2673, V=0.3477
    W:X  entered values: W=6, X=1497048.289  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B7)   <- as written in Y7  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X7/Y7   <- as written in Z7  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.5274509042
[8] B="Sokoto" | C="Bodinga, Dange Shuni, Shagari, Silame & Tambuwal"
    A  entered values: A=6
    D:O  entered values: D=0.2098, E=0.1367, F=0.1248, G=0.0871, H=0.1393, I=0.2135, J=0.2079, K=0.1274, L=0.1177, M=0.0826, N=0.159, O=0.1907  fmt 0.0%
    P  =AVERAGE(ABS(J8-D8),ABS(K8-E8),ABS(L8-F8),ABS(M8-G8),ABS(N8-H8))   <- as written in P8  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0085
    Q:V  =D8   <- as written in Q8  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.2098, R=0.1367, S=0.1248, T=0.0871, U=0.1393, V=0.2135
    W:X  entered values: W=5, X=1418158.692  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B8)   <- as written in Y8  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X8/Y8   <- as written in Z8  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3183674253
[9] B="Zamfara" | C="Gusau"
    A  entered values: A=6
    D:O  entered values: D=0.2098, E=0.1367, F=0.1248, G=0.0871, H=0.1393, I=0.2135, J=0.2079, K=0.1274, L=0.1177, M=0.0826, N=0.159, O=0.1907  fmt 0.0%
    P  =AVERAGE(ABS(J9-D9),ABS(K9-E9),ABS(L9-F9),ABS(M9-G9),ABS(N9-H9))   <- as written in P9  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0085
    Q:V  =D9   <- as written in Q9  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.2098, R=0.1367, S=0.1248, T=0.0871, U=0.1393, V=0.2135
    W:X  entered values: W=1, X=1418158.692  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B9)   <- as written in Y9  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=1418158.692
    Z  =X9/Y9   <- as written in Z9  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=1
[10] B="Jigawa" | C="Gumel, Kiri Kasama, Dutse, Auyo, Biriniwa, Maigatari, Kiyawa & Jahun"
    A  entered values: A=7
    D:O  entered values: D=0.6766, E=0.6404, F=0.5538, G=0.4211, H=0.441, I=0.5056, J=0.6615, K=0.6363, L=0.5525, M=0.4353, N=0.4385, O=0.517  fmt 0.0%
    P  =AVERAGE(ABS(J10-D10),ABS(K10-E10),ABS(L10-F10),ABS(M10-G10),ABS(N10-H10))   <- as written in P10  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00744
    Q:V  =D10   <- as written in Q10  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6766, R=0.6404, S=0.5538, T=0.4211, U=0.441, V=0.5056
    W:X  entered values: W=7, X=1888111.207  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B10)   <- as written in Y10  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X10/Y10   <- as written in Z10  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.387964204
[11] B="Bauchi" | C="Darazo, Katagum, Misau, Ningi, Shira & Zaki"
    A  entered values: A=8
    D:O  entered values: D=0.4017, E=0.3174, F=0.2729, G=0.203, H=0.2003, I=0.3195, J=0.4158, K=0.3241, L=0.2795, M=0.2083, N=0.204, O=0.3319  fmt 0.0%
    P  =AVERAGE(ABS(J11-D11),ABS(K11-E11),ABS(L11-F11),ABS(M11-G11),ABS(N11-H11))   <- as written in P11  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00728
    Q:V  =D11   <- as written in Q11  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4017, R=0.3174, S=0.2729, T=0.203, U=0.2003, V=0.3195
    W:X  entered values: W=6, X=2434220.298  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B11)   <- as written in Y11  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X11/Y11   <- as written in Z11  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3502979999
[12] B="Sokoto" | C="Binji, Gwadabawa, Illela, Wurno & Yabo"
    A  entered values: A=9
    D:O  entered values: D=0.2487, E=0.1987, F=0.1888, G=0.1481, H=0.1817, I=0.1917, J=0.2647, K=0.2329, L=0.2209, M=0.1794, N=0.1778, O=0.1998  fmt 0.0%
    P  =AVERAGE(ABS(J12-D12),ABS(K12-E12),ABS(L12-F12),ABS(M12-G12),ABS(N12-H12))   <- as written in P12  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0235
    Q:V  =D12   <- as written in Q12  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.2487, R=0.1987, S=0.1888, T=0.1481, U=0.1817, V=0.1917
    W:X  entered values: W=5, X=1093111.655  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B12)   <- as written in Y12  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X12/Y12   <- as written in Z12  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2453964744
[13] B="Bauchi" | C="Bauchi, Gamawa, Giade, Itas/Gadau, Jama'Are, Toro & Warji"
    A  entered values: A=10
    D:O  entered values: D=0.5961, E=0.5776, F=0.5337, G=0.4566, H=0.4416, I=0.5902, J=0.5786, K=0.5646, L=0.5333, M=0.4514, N=0.4542, O=0.5672  fmt 0.0%
    P  =AVERAGE(ABS(J13-D13),ABS(K13-E13),ABS(L13-F13),ABS(M13-G13),ABS(N13-H13))   <- as written in P13  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00974
    Q:V  =D13   <- as written in Q13  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.5961, R=0.5776, S=0.5337, T=0.4566, U=0.4416, V=0.5902
    W:X  entered values: W=7, X=2500361.901  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B13)   <- as written in Y13  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X13/Y13   <- as written in Z13  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3598161487
[14] B="Jigawa" | C="Gwiwa, Hadejia, Roni, Gagarawa, Buji, Yankwashi & Sule Tankarkar"
    A  entered values: A=11
    D:O  entered values: D=0.6891, E=0.6894, F=0.6291, G=0.4737, H=0.4, I=0.5294, J=0.6818, K=0.6904, L=0.6351, M=0.4889, N=0.4032, O=0.5115  fmt 0.0%
    P  =AVERAGE(ABS(J14-D14),ABS(K14-E14),ABS(L14-F14),ABS(M14-G14),ABS(N14-H14))   <- as written in P14  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00654
    Q:V  =D14   <- as written in Q14  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6891, R=0.6894, S=0.6291, T=0.4737, U=0.4, V=0.5294
    W:X  entered values: W=7, X=873885.9219  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B14)   <- as written in Y14  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X14/Y14   <- as written in Z14  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.1795638175
[15] B="Gombe" | C="Akko, Balanga, Dukku, Gombe, Kwami & Yamaltu/Deba"
    A  entered values: A=12
    D:O  entered values: D=0.6658, E=0.6122, F=0.5805, G=0.4583, H=0.45, I=0.6155, J=0.6586, K=0.5852, L=0.5516, M=0.4285, N=0.4599, O=0.6209  fmt 0.0%
    P  =AVERAGE(ABS(J15-D15),ABS(K15-E15),ABS(L15-F15),ABS(M15-G15),ABS(N15-H15))   <- as written in P15  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02056
    Q:V  =D15   <- as written in Q15  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6658, R=0.6122, S=0.5805, T=0.4583, U=0.45, V=0.6155
    W:X  entered values: W=6, X=2119882.01  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B15)   <- as written in Y15  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X15/Y15   <- as written in Z15  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.6524809845
[16] B="Bauchi" | C="Alkaleri, Bogoro, Dambam, Dass, Ganjuwa, Kirfi & Tafawa-Balewa"
    A  entered values: A=13
    D:O  entered values: D=0.6728, E=0.5989, F=0.5575, G=0.4271, H=0.4198, I=0.595, J=0.6501, K=0.62, L=0.5429, M=0.38, N=0.39, O=0.5762  fmt 0.0%
    P  =AVERAGE(ABS(J16-D16),ABS(K16-E16),ABS(L16-F16),ABS(M16-G16),ABS(N16-H16))   <- as written in P16  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02706
    Q:V  =D16   <- as written in Q16  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6728, R=0.5989, S=0.5575, T=0.4271, U=0.4198, V=0.595
    W:X  entered values: W=7, X=2014416.365  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B16)   <- as written in Y16  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X16/Y16   <- as written in Z16  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2898858514
[17] B="Kano" | C="Tsanyawa, Gabasawa, Dawakin Tofa, Dambatta, Bichi, Makoda, Minjibir & Kunchi"
    A  entered values: A=14
    D:O  entered values: D=0.6074, E=0.562, F=0.4914, G=0.3519, H=0.2731, I=0.4987, J=0.5787, K=0.5417, L=0.458, M=0.322, N=0.2396, O=0.4414  fmt 0.0%
    P  =AVERAGE(ABS(J17-D17),ABS(K17-E17),ABS(L17-F17),ABS(M17-G17),ABS(N17-H17))   <- as written in P17  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02916
    Q:V  =D17   <- as written in Q17  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6074, R=0.562, S=0.4914, T=0.3519, U=0.2731, V=0.4987
    W:X  entered values: W=7, X=2288479.886  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B17)   <- as written in Y17  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X17/Y17   <- as written in Z17  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.163469973
[18] B="Gombe" | C="Billiri, Funakaye, Kaltungo, Nafada & Shomgom"
    A  entered values: A=15
    D:O  entered values: D=0.8188, E=0.7765, F=0.7164, G=0.5754, H=0.557, I=0.7541, J=0.7739, K=0.745, L=0.6789, M=0.5303, N=0.5115, O=0.71  fmt 0.0%
    P  =AVERAGE(ABS(J18-D18),ABS(K18-E18),ABS(L18-F18),ABS(M18-G18),ABS(N18-H18))   <- as written in P18  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0409
    Q:V  =D18   <- as written in Q18  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.8188, R=0.7765, S=0.7164, T=0.5754, U=0.557, V=0.7541
    W:X  entered values: W=5, X=1129073.991  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B18)   <- as written in Y18  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X18/Y18   <- as written in Z18  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3475190155
[19] B="Kano" | C="Rimin Gado, Shanono, Tofa, Gwarzo, Kabo, Madobi, Bagwai & Karaye"
    A  entered values: A=16
    D:O  entered values: D=0.6073, E=0.5767, F=0.5203, G=0.3682, H=0.356, I=0.5103, J=0.5997, K=0.5634, L=0.4999, M=0.3667, N=0.346, O=0.5004  fmt 0.0%
    P  =AVERAGE(ABS(J19-D19),ABS(K19-E19),ABS(L19-F19),ABS(M19-G19),ABS(N19-H19))   <- as written in P19  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01056
    Q:V  =D19   <- as written in Q19  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6073, R=0.5767, S=0.5203, T=0.3682, U=0.356, V=0.5103
    W:X  entered values: W=7, X=1791740.203  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B19)   <- as written in Y19  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X19/Y19   <- as written in Z19  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.1279870208
[20] B="Kaduna" | C="Ikara, Kudan, Makarfi, Sabon Gari, Soba & Zaria"
    A,W  entered values: A=17, W=6
    D:O  entered values: D=0.633, E=0.5921, F=0.5041, G=0.4133, H=0.3322, I=0.5776, J=0.6366, K=0.6092, L=0.5147, M=0.4077, N=0.3167, O=0.5607  fmt 0.0%
    P  =AVERAGE(ABS(J20-D20),ABS(K20-E20),ABS(L20-F20),ABS(M20-G20),ABS(N20-H20))   <- as written in P20  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01048
    Q:V  =D20   <- as written in Q20  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.633, R=0.5921, S=0.5041, T=0.4133, U=0.3322, V=0.5776
    X  entered values: X=2194458.434  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B20)   <- as written in Y20  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X20/Y20   <- as written in Z20  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3109695432
[21] B="Adamawa" | C="Fufore, Ganye, Jada, Song, Toungo"
    A  entered values: A=18
    D:O  entered values: D=0.8032, E=0.7763, F=0.6686, G=0.5716, H=0.4769, I=0.7855, J=0.7937, K=0.7747, L=0.6709, M=0.5669, N=0.477, O=0.7621  fmt 0.0%
    P  =AVERAGE(ABS(J21-D21),ABS(K21-E21),ABS(L21-F21),ABS(M21-G21),ABS(N21-H21))   <- as written in P21  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00364
    Q:V  =D21   <- as written in Q21  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.8032, R=0.7763, S=0.6686, T=0.5716, U=0.4769, V=0.7855
    W:X  entered values: W=5, X=1322205.819  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B21)   <- as written in Y21  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X21/Y21   <- as written in Z21  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3155981229
[22] B="Kano" | C="Ajingi, Gaya, Gezawa, Warawa, Dawakin Kudu, Wudil, Bunkure & Kura"
    A,W  entered values: A=19, W=8
    D:O  entered values: D=0.526, E=0.4855, F=0.4502, G=0.374, H=0.2259, I=0.4589, J=0.5205, K=0.4705, L=0.4336, M=0.3666, N=0.2098, O=0.4587  fmt 0.0%
    P  =AVERAGE(ABS(J22-D22),ABS(K22-E22),ABS(L22-F22),ABS(M22-G22),ABS(N22-H22))   <- as written in P22  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01212
    Q:V  =D22   <- as written in Q22  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.526, R=0.4855, S=0.4502, T=0.374, U=0.2259, V=0.4589
    X  entered values: X=1924705.009  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B22)   <- as written in Y22  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X22/Y22   <- as written in Z22  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.1374849208
[23] B="Kebbi" | C="Fakai, Koko-Besse, Maiyama, Suru & Yauri"
    A,W  entered values: A=20, W=5
    D:O  entered values: D=0.2844, E=0.2492, F=0.1993, G=0.1364, H=0.119, I=0.2749, J=0.2435, K=0.248, L=0.209, M=0.1475, N=0.126, O=0.2261  fmt 0.0%
    P  =AVERAGE(ABS(J23-D23),ABS(K23-E23),ABS(L23-F23),ABS(M23-G23),ABS(N23-H23))   <- as written in P23  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01398
    Q:V  =D23   <- as written in Q23  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.2844, R=0.2492, S=0.1993, T=0.1364, U=0.119, V=0.2749
    X  entered values: X=991975.8425  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B23)   <- as written in Y23  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X23/Y23   <- as written in Z23  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2160006352
[24] B="Taraba" | C="Ibi, Karim Lamido, Kurmi, Sardauna, Zing"
    A,W  entered values: A=21, W=5
    D:O  entered values: D=0.721694158, E=0.705606584, F=0.620512411, G=0.525394696, H=0.460456223, I=0.7632, J=0.7299, K=0.7126, L=0.6223, M=0.5205, N=0.4787, O=0.7745  fmt 0.0%
    P  =AVERAGE(ABS(J24-D24),ABS(K24-E24),ABS(L24-F24),ABS(M24-G24),ABS(N24-H24))   <- as written in P24  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.008025064
    Q:V  =D24   <- as written in Q24  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.721694158, R=0.705606584, S=0.620512411, T=0.525394696, U=0.460456223, V=0.7632
    X  entered values: X=937714.5093  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B24)   <- as written in Y24  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2296729.499
    Z  =X24/Y24   <- as written in Z24  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4082825207
[25] B="Kaduna" | C="Jaba, Jema'A, Kachia, Kaura, Sanga, Zangon Kataf"
    A,W  entered values: A=22, W=6
    D:O  entered values: D=0.9071, E=0.8821, F=0.8186, G=0.7264, H=0.6828, I=0.8382, J=0.922, K=0.9017, L=0.855, M=0.7639, N=0.7037, O=0.8628  fmt 0.0%
    P  =AVERAGE(ABS(J25-D25),ABS(K25-E25),ABS(L25-F25),ABS(M25-G25),ABS(N25-H25))   <- as written in P25  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02586
    Q:V  =D25   <- as written in Q25  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.9071, R=0.8821, S=0.8186, T=0.7264, U=0.6828, V=0.8382
    X  entered values: X=1869964.459  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B25)   <- as written in Y25  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X25/Y25   <- as written in Z25  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.264986561
[26] B="Adamawa" | C="Demsa, Gombi, Guyuk, Lamurde, Numan, Shelleng, Yola South, Yola North"
    A,W  entered values: A=23, W=8
    D:O  entered values: D=0.9307, E=0.8977, F=0.8326, G=0.7455, H=0.6408, I=0.8775, J=0.92, K=0.8851, L=0.8294, M=0.7449, N=0.6362, O=0.8589  fmt 0.0%
    P  =AVERAGE(ABS(J26-D26),ABS(K26-E26),ABS(L26-F26),ABS(M26-G26),ABS(N26-H26))   <- as written in P26  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00634
    Q:V  =D26   <- as written in Q26  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.9307, R=0.8977, S=0.8326, T=0.7455, U=0.6408, V=0.8775
    X  entered values: X=1761649.132  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B26)   <- as written in Y26  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X26/Y26   <- as written in Z26  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4204891185
[27] B="Kebbi" | C="Arewa Dandi, Argungu, Augie, Bagudu, Bunza, Dandi"
    A,W  entered values: A=24, W=6
    D:O  entered values: D=0.4156, E=0.3389, F=0.2322, G=0.1318, H=0.2502, I=0.4114, J=0.4187, K=0.3454, L=0.2363, M=0.1399, N=0.2679, O=0.3928  fmt 0.0%
    P  =AVERAGE(ABS(J27-D27),ABS(K27-E27),ABS(L27-F27),ABS(M27-G27),ABS(N27-H27))   <- as written in P27  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0079
    Q:V  =D27   <- as written in Q27  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4156, R=0.3389, S=0.2322, T=0.1318, U=0.2502, V=0.4114
    X  entered values: X=2521439.396  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B27)   <- as written in Y27  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X27/Y27   <- as written in Z27  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.5490380791
[28] B="Kebbi" | C="Aleiro, Birnin Kebbi, Gwandu, Jega, Kalgo"
    A,W  entered values: A=25, W=5
    D:O  entered values: D=0.4259, E=0.3577, F=0.2658, G=0.1644, H=0.2282, I=0.351, J=0.4311, K=0.3766, L=0.295, M=0.2109, N=0.2474, O=0.3749  fmt 0.0%
    P  =AVERAGE(ABS(J28-D28),ABS(K28-E28),ABS(L28-F28),ABS(M28-G28),ABS(N28-H28))   <- as written in P28  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0238
    Q:V  =D28   <- as written in Q28  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4259, R=0.3577, S=0.2658, T=0.1644, U=0.2282, V=0.351
    X  entered values: X=1079052.009  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B28)   <- as written in Y28  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X28/Y28   <- as written in Z28  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2349612857
[29] B="Kano" | C="Dala, Fagge, Gwale, Kano Municipal, Kumbotso, Nassarawa, Tarauni, Ungogo"
    A,W  entered values: A=26, W=8
    D:O  entered values: D=0.81, E=0.7523, F=0.6313, G=0.4868, H=0.5021, I=0.7456, J=0.8101, K=0.7489, L=0.6193, M=0.4712, N=0.4496, O=0.746  fmt 0.0%
    P  =AVERAGE(ABS(J29-D29),ABS(K29-E29),ABS(L29-F29),ABS(M29-G29),ABS(N29-H29))   <- as written in P29  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01672
    Q:V  =D29   <- as written in Q29  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.81, R=0.7523, S=0.6313, T=0.4868, U=0.5021, V=0.7456
    X  entered values: X=4538190.18  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B29)   <- as written in Y29  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X29/Y29   <- as written in Z29  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3241705688
[30] B="Taraba" | C="Ibi, Donga, Gashaka, Kurmi, Sardauna, Ussa, Wukari"
    A,W  entered values: A=27, W=7
    D:O  entered values: D=0.8011, E=0.7587, F=0.7055, G=0.6005, H=0.5388, I=0.8032, J=0.7854, K=0.7404, L=0.6829, M=0.5924, N=0.532, O=0.803  fmt 0.0%
    P  =AVERAGE(ABS(J30-D30),ABS(K30-E30),ABS(L30-F30),ABS(M30-G30),ABS(N30-H30))   <- as written in P30  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0143
    Q:V  =D30   <- as written in Q30  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.8011, R=0.7587, S=0.7055, T=0.6005, U=0.5388, V=0.8032
    X  entered values: X=1359014.99  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B30)   <- as written in Y30  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2296729.499
    Z  =X30/Y30   <- as written in Z30  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.5917174793
[31] B="Kaduna" | C="Chikun, Kaduna North, Kaduna South, Kauru, Kubau, Lere"
    A,W  entered values: A=28, W=6
    D:O  entered values: D=0.7873, E=0.753, F=0.6902, G=0.6011, H=0.5897, I=0.7896, J=0.7631, K=0.7312, L=0.6561, M=0.5593, N=0.5848, O=0.7693  fmt 0.0%
    P  =AVERAGE(ABS(J31-D31),ABS(K31-E31),ABS(L31-F31),ABS(M31-G31),ABS(N31-H31))   <- as written in P31  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.02536
    Q:V  =D31   <- as written in Q31  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.7873, R=0.753, S=0.6902, T=0.6011, U=0.5897, V=0.7896
    X  entered values: X=2992404.638  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B31)   <- as written in Y31  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X31/Y31   <- as written in Z31  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4240438958
[32] B="Adamawa" | C="Mubi South, Hong, Maiha, Michika, Mubi North"
    A,W  entered values: A=29, W=5
    D:O  entered values: D=0.9352, E=0.9149, F=0.8642, G=0.7666, H=0.672, I=0.8645, J=0.943, K=0.9275, L=0.885, M=0.7724, N=0.71, O=0.8796  fmt 0.0%
    P  =AVERAGE(ABS(J32-D32),ABS(K32-E32),ABS(L32-F32),ABS(M32-G32),ABS(N32-H32))   <- as written in P32  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.017
    Q:V  =D32   <- as written in Q32  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.9352, R=0.9149, S=0.8642, T=0.7666, U=0.672, V=0.8645
    X  entered values: X=1105668.76  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B32)   <- as written in Y32  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X32/Y32   <- as written in Z32  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.2639127587
[33] B="Kano" | C="Bebeji, Doguwa, Garun Malam, Kibiya, Kiru, Rano, Rogo, Tudun Wada"
    A,W  entered values: A=30, W=8
    D:O  entered values: D=0.4765, E=0.4179, F=0.3396, G=0.2652, H=0.2422, I=0.4042, J=0.4714, K=0.4097, L=0.3369, M=0.2642, N=0.2457, O=0.396  fmt 0.0%
    P  =AVERAGE(ABS(J33-D33),ABS(K33-E33),ABS(L33-F33),ABS(M33-G33),ABS(N33-H33))   <- as written in P33  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.0041
    Q:V  =D33   <- as written in Q33  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4765, R=0.4179, S=0.3396, T=0.2652, U=0.2422, V=0.4042
    X  entered values: X=2246543.539  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B33)   <- as written in Y33  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X33/Y33   <- as written in Z33  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.1604743891
[34] B="Kano" | C="Albasu, Garko, Sumaila, Takai"
    A,W  entered values: A=31, W=4
    D:O  entered values: D=0.4258, E=0.3786, F=0.3202, G=0.2678, H=0.2147, I=0.3403, J=0.408, K=0.3619, L=0.3049, M=0.2464, N=0.1941, O=0.3228  fmt 0.0%
    P  =AVERAGE(ABS(J34-D34),ABS(K34-E34),ABS(L34-F34),ABS(M34-G34),ABS(N34-H34))   <- as written in P34  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01836
    Q:V  =D34   <- as written in Q34  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.4258, R=0.3786, S=0.3202, T=0.2678, U=0.2147, V=0.3403
    X  entered values: X=1209731.064  fmt #,##0
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B34)   <- as written in Y34  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X34/Y34   <- as written in Z34  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.08641312759
[35] B="Niger" | C="Edati, Kontagora, Mokwa, Magama, Borgu"
    A,W  entered values: A=32, W=5
    D:O  entered values: D=0.553042943, E=0.4614771413, F=0.3681940046, G=0.3035343191, H=0.3035453894, I=0.4380059255, J=0.5509367522, K=0.4546169668, L=0.3856118375, M=0.3195459709, N=0.2884761128, O=0.4391316292  fmt 0.00%
    P  =AVERAGE(ABS(J35-D35),ABS(K35-E35),ABS(L35-F35),ABS(M35-G35),ABS(N35-H35))   <- as written in P35  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.01149302533
    Q:V  =D35   <- as written in Q35  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.553042943, R=0.4614771413, S=0.3681940046, T=0.3035343191, U=0.3035453894, V=0.4380059255
    X  entered values: X=1320452  fmt #,##0
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B35)   <- as written in Y35  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X35/Y35   <- as written in Z35  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3091379137
[36] B="Yobe" | C="Damaturu, Fika, Fune, Nangere, Potiskum"
    A,W  entered values: A=33, W=5
    D:O  entered values: D=0.6637456387, E=0.6415055791, F=0.5339217923, G=0.4243942206, H=0.4183429072, I=0.6102970353, J=0.658873343, K=0.6477059856, L=0.5279103656, M=0.41996726, N=0.41937274, O=0.6101480171  fmt 0.00%
    P  =AVERAGE(ABS(J36-D36),ABS(K36-E36),ABS(L36-F36),ABS(M36-G36),ABS(N36-H36))   <- as written in P36  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.004508184461
    Q:V  =D36   <- as written in Q36  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6637456387, R=0.6415055791, S=0.5339217923, T=0.4243942206, U=0.4183429072, V=0.6102970353
    X  entered values: X=1385872.29  fmt #,##0
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B36)   <- as written in Y36  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2391512.907
    Z  =X36/Y36   <- as written in Z36  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.5794960527
[37] B="Niger" | C="Gurara, Lapai, Chanchaga, Paikoro, Suleja, Tafa"
    A,W  entered values: A=34, W=6
    D:O  entered values: D=0.7678819821, E=0.7516037639, F=0.6532806826, G=0.4983698571, H=0.4584321764, I=0.7155306591, J=0.7536416756, K=0.7529674057, L=0.6564187642, M=0.4913115649, N=0.4522383504, O=0.7045004744  fmt 0.00%
    P  =AVERAGE(ABS(J37-D37),ABS(K37-E37),ABS(L37-F37),ABS(M37-G37),ABS(N37-H37))   <- as written in P37  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00639882961
    Q:V  =D37   <- as written in Q37  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.7678819821, R=0.7516037639, S=0.6532806826, T=0.4983698571, U=0.4584321764, V=0.7155306591
    X  entered values: X=1456497.02  fmt #,##0
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B37)   <- as written in Y37  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X37/Y37   <- as written in Z37  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3409881239
[38] B="Yobe" | C="Bade, Jakusko, Karasuwa, Machina, Nguru"
    A,W  entered values: A=35, W=5
    D:O  entered values: D=0.6003214724, E=0.5374369615, F=0.4440627517, G=0.3472506604, H=0.2903942515, I=0.5344660301, J=0.5932017102, K=0.5266843455, L=0.4305476841, M=0.3364753059, N=0.2852463237, O=0.5240016215  fmt 0.00%
    P  =AVERAGE(ABS(J38-D38),ABS(K38-E38),ABS(L38-F38),ABS(M38-G38),ABS(N38-H38))   <- as written in P38  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.00946214562
    Q:V  =D38   <- as written in Q38  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.6003214724, R=0.5374369615, S=0.4440627517, T=0.3472506604, U=0.2903942515, V=0.5344660301
    X  entered values: X=1005640.618  fmt #,##0
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B38)   <- as written in Y38  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=2391512.907
    Z  =X38/Y38   <- as written in Z38  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.4205039473
[39] B="Niger" | C="Agaie, Bida, Katcha, Lavun, Gbako, Bosso, Wushishi"
    A,W  entered values: A=36, W=7
    D:O  entered values: D=0.674881395, E=0.6588289169, F=0.5220159572, G=0.3531829381, H=0.3264011528, I=0.5399072742, J=0.678386478, K=0.6664925264, L=0.5360549583, M=0.3623589644, N=0.3237723409, O=0.5482448055  fmt 0.00%
    P  =AVERAGE(ABS(J39-D39),ABS(K39-E39),ABS(L39-F39),ABS(M39-G39),ABS(N39-H39))   <- as written in P39  (pattern 1 of 4 in this row)  fmt 0.0%
        values: P=0.007402506366
    Q:V  =D39   <- as written in Q39  (pattern 2 of 4 in this row)  fmt 0.0%
        values: Q=0.674881395, R=0.6588289169, S=0.5220159572, T=0.3531829381, U=0.3264011528, V=0.5399072742
    X  entered values: X=1494452  fmt #,##0
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B39)   <- as written in Y39  (pattern 3 of 4 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X39/Y39   <- as written in Z39  (pattern 4 of 4 in this row)  fmt 0%
        values: Z=0.3498739624
[41] D="Weighted coverage (qualified)" | J="Weighted coverage (planned)" | P="Difference between planned and qualified" | Q="Final coverage estimate" | W="Cohort contribution to state-level coverage"
[42] A="GW Calcs" | D="BCG" | E="PENTA 1" | F="PENTA 2" | G="PENTA 3" | H="Measles" | I="BCG scar rate" | J="BCG" | K="PENTA 1" | L="PENTA 2" | M="PENTA 3" | N="Measles" | O="BCG scar rate" | Q="BCG" | R="PENTA 1" | S="PENTA 2" | T="PENTA 3" | U="Measles" | V="BCG scar rate" | W="Number of LGAs in cohorts" | X="Total population in cohort" [note] | Y="Total population in state" | Z="State-level weight"
[43] A="32 & 36" [note] | B="Niger" | C="Edati, Kontagora, Mokwa, Magama, Borgu; Agaie, Bida, Katcha, Lavun, Gbako, Bosso, Wushishi"
    D:O,Q:V  =D35*($X$35/($X$35+$X$39))+D39*($X$39/($X$35+$X$39))   <- as written in D43  (pattern 1 of 5 in this row)  fmt 0.00%
        values: D=0.6177278197, E=0.5662525638, F=0.449859143, G=0.3298931143, H=0.3156796723, I=0.4921060562, J=0.618600693, K=0.5671031666, L=0.4654831307, M=0.3422756853, N=0.3072151244, O=0.4970605691, Q=0.6177278197, R=0.5662525638, S=0.449859143, T=0.3298931143, U=0.3156796723, V=0.4921060562
    P  =AVERAGE(ABS(J43-D43),ABS(K43-E43),ABS(L43-F43),ABS(M43-G43),ABS(N43-H43))   <- as written in P43  (pattern 2 of 5 in this row)  fmt 0.0%
        values: P=0.007638916532
    W:X  =W35+W39   <- as written in W43  (pattern 3 of 5 in this row)
        values: W=12, X=2814904
    Y  =Y39   <- as written in Y43  (pattern 4 of 5 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X43/Y43   <- as written in Z43  (pattern 5 of 5 in this row)  fmt 0%
        values: Z=0.6590118761
```
