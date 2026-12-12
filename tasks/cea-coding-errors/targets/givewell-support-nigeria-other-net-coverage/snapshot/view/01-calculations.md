# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Overall" | E="National" | F="Abia" | G="Adamawa" | H="Akwa Ibom" | I="Anambra" | J="Bauchi" | K="Bayelsa" | L="Benue" | M="Borno" | N="Cross River" | O="Delta" | P="Ebonyi" | Q="Edo" | R="Ekiti" | S="Enugu" | T="FCT Abuja" | U="Gombe" | V="Imo" | W="Jigawa" | X="Kaduna" | Y="Kano" | Z="Katsina" | AA="Kebbi" | AB="Kogi" | AC="Kwara" | AD="Lagos" | AE="Nasarawa" | AF="Niger" | AG="Ogun" | AH="Ondo" | AI="Osun" | AJ="Oyo" | AK="Plateau" | AL="Rivers" | AM="Sokoto" | AN="Taraba" | AO="Yobe" | AP="Zamfara"
[2] A="2021 MIS"
[3] B="Data from survey"
[4] C="Proportion of people sleeping under ITNs" | D="-"
    E:AP  =FILTER('DHS Data'!$D$2:$D$77,'DHS Data'!$B$2:$B$77=$A$2,'DHS Data'!$C$2:$C$77=E$1)/100   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  fmt 0%
        values: E=0.364, F=0.153, G=0.675, H=0.178, I=0.103, J=0.489, K=0.179, L=0.566, M=0.342, N=0.306, O=0.262, P=0.481, Q=0.123, R=0.099, S=0.098, T=0.286, U=0.633, V=0.074, W=0.634, X=0.571, Y=0.63, Z=0.418, AA=0.382, AB=0.18, AC=0.39, AD=0.096, AE=0.145, AF=0.221, AG=0.217, AH=0.177, AI=0.353, AJ=0.312, AK=0.267, AL=0.105, AM=0.311, AN=0.382, AO=0.427, AP=0.402
[5] C="Proportion of ITNs that are from mass campaigns" | D="-"
    E:AP  =FILTER('DHS Data'!$E$2:$E$77,'DHS Data'!$B$2:$B$77=$A$2,'DHS Data'!$C$2:$C$77=E$1)/100   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  fmt 0%
        values: E=0.759, F=0.702, G=0.935, H=0.943, I=0.541, J=0.784, K=0.221, L=0.93, M=0.504, N=0.664, O=0.715, P=0.919, Q=0.764, R=0.742, S=0.584, T=0.12, U=0.972, V=0.905, W=0.793, X=0.767, Y=0.842, Z=0.652, AA=0.531, AB=0.766, AC=0.852, AD=0.297, AE=0.69, AF=0.766, AG=0.938, AH=0.686, AI=0.939, AJ=0.943, AK=0.822, AL=0.489, AM=0.637, AN=0.68, AO=0.699, AP=0.822
[6] C="Proportion of ITNs that are from routine channels" | D="-"
    E:AP  =SUM(FILTER('DHS Data'!$F$2:$F$77,'DHS Data'!$B$2:$B$77=$A$2,'DHS Data'!$C$2:$C$77=E$1),FILTER('DHS Data'!$G$2:$G$77,'DHS Data'!$B$2:$B$77=$A$2,'DHS Data'!$C$2:$C$77=E$1))/100   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  fmt 0%
        values: E=0.077, F=0.073, G=0.022, H=0.017, I=0.103, J=0.073, K=0.255, L=0.003, M=0.029, N=0.329, O=0.153, P=0.058, Q=0.104, R=0.136, S=0.123, T=0.127, U=0.017, V=0.044, W=0.101, X=0.102, Y=0.039, Z=0.212, AA=0.033, AB=0.021, AC=0.046, AD=0.088, AE=0.084, AF=0.052, AG=0.017, AH=0.191, AI=0.015, AJ=0.018, AK=0.051, AL=0.215, AM=0.085, AN=0.079, AO=0.046, AP=0.059
[8] B="Implications"
[9] C="Proportion of people sleeping under non-campaign ITNs" | D="-"
    E:AP  =E4*(1-E5)   <- as written in E9  fmt 0%
        values: E=0.087724, F=0.045594, G=0.043875, H=0.010146, I=0.047277, J=0.105624, K=0.139441, L=0.03962, M=0.169632, N=0.102816, O=0.07467, P=0.038961, Q=0.029028, R=0.025542, S=0.040768, T=0.25168, U=0.017724, V=0.00703, W=0.131238, X=0.133043, Y=0.09954, Z=0.145464, AA=0.179158, AB=0.04212, AC=0.05772, AD=0.067488, AE=0.04495, AF=0.051714, AG=0.013454, AH=0.055578, AI=0.021533, AJ=0.017784, AK=0.047526, AL=0.053655, AM=0.112893, AN=0.12224, AO=0.128527, AP=0.071556
[10] C="Proportion of non-campaign ITNs that are from routine channels" | D="-"
    E:AP  =E6/(1-E5)   <- as written in E10  fmt 0%
        values: E=0.3195020747, F=0.244966443, G=0.3384615385, H=0.298245614, I=0.2244008715, J=0.337962963, K=0.3273427471, L=0.04285714286, M=0.05846774194, N=0.9791666667, O=0.5368421053, P=0.7160493827, Q=0.4406779661, R=0.5271317829, S=0.2956730769, T=0.1443181818, U=0.6071428571, V=0.4631578947, W=0.4879227053, X=0.4377682403, Y=0.246835443, Z=0.6091954023, AA=0.07036247335, AB=0.08974358974, AC=0.3108108108, AD=0.1251778094, AE=0.2709677419, AF=0.2222222222, AG=0.2741935484, AH=0.6082802548, AI=0.2459016393, AJ=0.3157894737, AK=0.2865168539, AL=0.4207436399, AM=0.2341597796, AN=0.246875, AO=0.1528239203, AP=0.3314606742
[11] C="Proportion of people sleeping under non-campaign ITNs from sources other than routine channels" | D="-"
    E:AP  =E9*(1-E10)   <- as written in E11  fmt 0%
        values: E=0.059696, F=0.034425, G=0.029025, H=0.00712, I=0.036668, J=0.069927, K=0.093796, L=0.037922, M=0.159714, N=0.002142, O=0.034584, P=0.011063, Q=0.016236, R=0.012078, S=0.028714, T=0.215358, U=0.006963, V=0.003774, W=0.067204, X=0.074801, Y=0.07497, Z=0.056848, AA=0.166552, AB=0.03834, AC=0.03978, AD=0.05904, AE=0.03277, AF=0.040222, AG=0.009765, AH=0.021771, AI=0.016238, AJ=0.012168, AK=0.033909, AL=0.03108, AM=0.086458, AN=0.092062, AO=0.108885, AP=0.047838
[12] C="Adjustment for higher use among people under age 5" | E:AP="-"
    D  entered values: D=0.11983  fmt 0%
[13] C="Proportion of people under age 5 sleeping under non-campaign ITNs from sources other than routine channels" | D="-"
    E:AP  =E11*(1+$D12)   <- as written in E13  fmt 0%
        values: E=0.06684937168, F=0.03855014775, G=0.03250306575, H=0.0079731896, I=0.04106192644, J=0.07830635241, K=0.1050355747, L=0.04246619326, M=0.1788525286, N=0.00239867586, O=0.03872820072, P=0.01238867929, Q=0.01818155988, R=0.01352530674, S=0.03215479862, T=0.2411643491, U=0.00779737629, V=0.00422623842, W=0.07525705532, X=0.08376440383, Y=0.0839536551, Z=0.06366009584, AA=0.1865099262, AB=0.0429342822, AC=0.0445468374, AD=0.0661147632, AE=0.0366968291, AF=0.04504180226, AG=0.01093513995, AH=0.02437981893, AI=0.01818379954, AJ=0.01362609144, AK=0.03797231547, AL=0.0348043164, AM=0.09681826214, AN=0.1030937895, AO=0.1219326896, AP=0.05357042754
[14] C="Proportion of people under age 5 sleeping under non-campaign ITNs"
    E:AP  =E9*(1+$D12)   <- as written in E14  fmt 0%
        values: E=0.09823596692, F=0.05105752902, G=0.04913254125, H=0.01136179518, I=0.05294220291, J=0.1182809239, K=0.156150215, L=0.0443676646, M=0.1899590026, N=0.1151364413, O=0.0836177061, P=0.04362969663, Q=0.03250642524, R=0.02860269786, S=0.04565322944, T=0.2818388144, U=0.01984786692, V=0.0078724049, W=0.1469642495, X=0.1489855427, Y=0.1114678782, Z=0.1628949511, AA=0.2006265031, AB=0.0471672396, AC=0.0646365876, AD=0.07557508704, AE=0.0503363585, AF=0.05791088862, AG=0.01506619282, AH=0.06223791174, AI=0.02411329939, AJ=0.01991505672, AK=0.05322104058, AL=0.06008447865, AM=0.1264209682, AN=0.1368880192, AO=0.1439283904, AP=0.08013055548
[16] A="2018 DHS"
[17] B="Data from survey"
[18] C="Proportion of people sleeping under ITNs" | D="-"
    E:AP  =FILTER('DHS Data'!$D$3:$D$77,'DHS Data'!$B$3:$B$77=$A$16,'DHS Data'!$C$3:$C$77=E$1)/100   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  fmt 0%
        values: E=0.432, F=0.227, G=0.426, H=0.259, I=0.182, J=0.487, K=0.292, L=0.52, M=0.419, N=0.396, O=0.285, P=0.616, Q=0.277, R=0.222, S=0.199, T=0.238, U=0.409, V=0.248, W=0.871, X=0.543, Y=0.651, Z=0.647, AA=0.816, AB=0.482, AC=0.304, AD=0.128, AE=0.512, AF=0.29, AG=0.359, AH=0.531, AI=0.268, AJ=0.389, AK=0.35, AL=0.213, AM=0.526, AN=0.202, AO=0.537, AP=0.438
[19] C="Proportion of ITNs that are from mass campaigns" | D="-"
    E:AP  =FILTER('DHS Data'!$E$3:$E$77,'DHS Data'!$B$3:$B$77=$A$16,'DHS Data'!$C$3:$C$77=E$1)/100   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  fmt 0%
        values: E=0.723, F=0.401, G=0.929, H=0.9, I=0.75, J=0.862, K=0.878, L=0.442, M=0.226, N=0.71, O=0.437, P=0.84, Q=0.95, R=0.923, S=0.22, T=0.283, U=0.857, V=0.974, W=0.701, X=0.722, Y=0.613, Z=0.847, AA=0.967, AB=0.945, AC=0.82, AD=0.621, AE=0.364, AF=0.572, AG=0.907, AH=0.489, AI=0.961, AJ=0.946, AK=0.863, AL=0.753, AM=0.916, AN=0.415, AO=0.318, AP=0.841
[20] C="Proportion of ITNs that are from routine channels" | D="-"
    E:AP  =SUM(FILTER('DHS Data'!$F$3:$F$77,'DHS Data'!$B$3:$B$77=$A$16,'DHS Data'!$C$3:$C$77=E$1),FILTER('DHS Data'!$G$3:$G$77,'DHS Data'!$B$3:$B$77=$A$16,'DHS Data'!$C$3:$C$77=E$1))/100   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  fmt 0%
        values: E=0.108, F=0.582, G=0.015, H=0.072, I=0.21, J=0.066, K=0.096, L=0.508, M=0.444, N=0.071, O=0.281, P=0.134, Q=0.016, R=0.072, S=0.662, T=0.231, U=0.022, V=0.018, W=0.118, X=0.057, Y=0.097, Z=0.101, AA=0.003, AB=0.021, AC=0.111, AD=0.139, AE=0.02, AF=0.075, AG=0.008, AH=0.019, AI=0.035, AJ=0.03, AK=0.04, AL=0.119, AM=0.006, AN=0.11, AO=0.07, AP=0.021
[22] B="Implications"
[23] C="Proportion of people sleeping under non-campaign ITNs" | D="-"
    E:AP  =E18*(1-E19)   <- as written in E23  fmt 0%
        values: E=0.119664, F=0.135973, G=0.030246, H=0.0259, I=0.0455, J=0.067206, K=0.035624, L=0.29016, M=0.324306, N=0.11484, O=0.160455, P=0.09856, Q=0.01385, R=0.017094, S=0.15522, T=0.170646, U=0.058487, V=0.006448, W=0.260429, X=0.150954, Y=0.251937, Z=0.098991, AA=0.026928, AB=0.02651, AC=0.05472, AD=0.048512, AE=0.325632, AF=0.12412, AG=0.033387, AH=0.271341, AI=0.010452, AJ=0.021006, AK=0.04795, AL=0.052611, AM=0.044184, AN=0.11817, AO=0.366234, AP=0.069642
[24] C="Proportion of non-campaign ITNs that are from routine channels" | D="-"
    E:AP  =E20/(1-E19)   <- as written in E24  fmt 0%
        values: E=0.3898916968, F=0.9716193656, G=0.2112676056, H=0.72, I=0.84, J=0.4782608696, K=0.7868852459, L=0.9103942652, M=0.5736434109, N=0.2448275862, O=0.4991119005, P=0.8375, Q=0.32, R=0.9350649351, S=0.8487179487, T=0.3221757322, U=0.1538461538, V=0.6923076923, W=0.3946488294, X=0.2050359712, Y=0.2506459948, Z=0.660130719, AA=0.09090909091, AB=0.3818181818, AC=0.6166666667, AD=0.3667546174, AE=0.03144654088, AF=0.1752336449, AG=0.08602150538, AH=0.03718199609, AI=0.8974358974, AJ=0.5555555556, AK=0.2919708029, AL=0.4817813765, AM=0.07142857143, AN=0.188034188, AO=0.1026392962, AP=0.1320754717
[25] C="Proportion of people sleeping under non-campaign ITNs from sources other than routine channels" | D="-"
    E:AP  =E23*(1-E24)   <- as written in E25  fmt 0%
        values: E=0.073008, F=0.003859, G=0.023856, H=0.007252, I=0.00728, J=0.035064, K=0.007592, L=0.026, M=0.13827, N=0.086724, O=0.08037, P=0.016016, Q=0.009418, R=0.00111, S=0.023482, T=0.115668, U=0.049489, V=0.001984, W=0.157651, X=0.120003, Y=0.18879, Z=0.033644, AA=0.02448, AB=0.016388, AC=0.020976, AD=0.03072, AE=0.315392, AF=0.10237, AG=0.030515, AH=0.261252, AI=0.001072, AJ=0.009336, AK=0.03395, AL=0.027264, AM=0.041028, AN=0.09595, AO=0.328644, AP=0.060444
[26] C="Adjustment for higher use among people under age 5" | E:AP="-"
    D  entered values: D=0.11983  fmt 0%
[27] C="Proportion of people under age 5 sleeping under non-campaign ITNs from sources other than routine channels" | D="-"
    E:AP  =E25*(1+$D26)   <- as written in E27  fmt 0%
        values: E=0.08175654864, F=0.00432142397, G=0.02671466448, H=0.00812100716, I=0.0081523624, J=0.03926571912, K=0.00850174936, L=0.02911558, M=0.1548388941, N=0.09711613692, O=0.0900007371, P=0.01793519728, Q=0.01054655894, R=0.0012430113, S=0.02629584806, T=0.1295284964, U=0.05541926687, V=0.00222174272, W=0.1765423193, X=0.1343829595, Y=0.2114127057, Z=0.03767556052, AA=0.0274134384, AB=0.01835177404, AC=0.02348955408, AD=0.0344011776, AE=0.3531854234, AF=0.1146369971, AG=0.03417161245, AH=0.2925578272, AI=0.00120045776, AJ=0.01045473288, AK=0.0380182285, AL=0.03053104512, AM=0.04594438524, AN=0.1074476885, AO=0.3680254105, AP=0.06768700452
[28] C="Proportion of people under age 5 sleeping under non-campaign ITNs"
    E:AP  =E23*(1+$D26)   <- as written in E28  fmt 0%
        values: E=0.1340033371, F=0.1522666446, G=0.03387037818, H=0.029003597, I=0.050952265, J=0.07525929498, K=0.03989282392, L=0.3249298728, M=0.363167588, N=0.1286012772, O=0.1796823227, P=0.1103704448, Q=0.0155096455, R=0.01914237402, S=0.1738200126, T=0.1910945102, U=0.06549549721, V=0.00722066384, W=0.2916362071, X=0.1690428178, Y=0.2821266107, Z=0.1108530915, AA=0.03015478224, AB=0.0296866933, AC=0.0612770976, AD=0.05432519296, AE=0.3646524826, AF=0.1389932996, AG=0.03738776421, AH=0.303855792, AI=0.01170446316, AJ=0.02352314898, AK=0.0536958485, AL=0.05891537613, AM=0.04947856872, AN=0.1323303111, AO=0.4101198202, AP=0.07798720086
[30] A="Malaria Consortium baseline M&E" [note]
[31] B="Data from M&E report"
[32] C="Proportion of people sleeping under ITNs" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  entered values: I=0.08, AH=0.137  fmt 0%
[33] C="Average number of ITNs per household" | D:H="-" | J:AG="-" | AI:AP="-"
    I  entered values: I=0.23
    AH  entered values: AH=0.4  fmt 0.00
[34] C="Average number of campaign ITNs per household" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  entered values: I=0.14, AH=0.32
[36] B="Implications"
[37] C="Proportion of ITNs that are non-campaign ITNs" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  =1-(I34/I33)   <- as written in I37  fmt 0%
        values: I=0.3913043478, AH=0.2
[38] C="Proportion of non-campaign ITNs that are from routine channels" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  =AVERAGE(I10,I24)   <- as written in I38  fmt 0%
        values: I=0.5322004357, AH=0.3227311254
[39] C="Proportion of people sleeping under non-campaign ITNs"
    I,AH  =I32*I37   <- as written in I39  fmt 0%
        values: I=0.03130434783, AH=0.0274
[40] C="Proportion of people sleeping under non-campaign ITNs from sources other than routine channels" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  =I32*I37*(1-I38)   <- as written in I40  fmt 0%
        values: I=0.01464416027, AH=0.01855716716
[41] C="Adjustment for higher use among people under age 5" | E:AP="-"
    D  entered values: D=0.11983  fmt 0%
[42] C="Proportion of people under age 5 sleeping under non-campaign ITNs from sources other than routine channels" | D:H="-" | J:AG="-" | AI:AP="-"
    I,AH  =I40*(1+$D41)   <- as written in I42  fmt 0%
        values: I=0.01639897, AH=0.0207808725
[43] C="Proportion of people under age 5 sleeping under non-campaign ITNs"
    I,AH  =I39*(1+$D41)   <- as written in I43  fmt 0%
        values: I=0.03505554783, AH=0.030683342
[45] A="Weights for each source"
[46] C="Weight assigned to the state results of the 2021 MIS survey" | D:E="-"
    F:AP  entered values: F=0.4, G=0.4, H=0.4, I=0.3, J=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4, V=0.4, W=0.4, X=0.4, Y=0.4, Z=0.4, AA=0.4, AB=0.4, AC=0.4, AD=0.4, AE=0.4, AF=0.4, AG=0.4, AH=0.3, AI=0.4, AJ=0.4, AK=0.4, AL=0.4, AM=0.4, AN=0.4, AO=0.4, AP=0.4  fmt 0%
[47] C="Weight assigned to the national results of the 2021 MIS survey" | D:E="-"
    F:AP  entered values: F=0.2, G=0.2, H=0.2, I=0.1, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.2, AG=0.2, AH=0.1, AI=0.2, AJ=0.2, AK=0.2, AL=0.2, AM=0.2, AN=0.2, AO=0.2, AP=0.2  fmt 0%
[48] C="Weight assigned to the state results of the 2018 DHS survey" | D:E="-"
    F:AP  entered values: F=0.25, G=0.25, H=0.25, I=0.15, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.15, AI=0.25, AJ=0.25, AK=0.25, AL=0.25, AM=0.25, AN=0.25, AO=0.25, AP=0.25  fmt 0%
[49] C="Weight assigned to the national results of the 2018 DHS survey" | D:E="-"
    F:AP  entered values: F=0.15, G=0.15, H=0.15, I=0.05, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.15, AH=0.05, AI=0.15, AJ=0.15, AK=0.15, AL=0.15, AM=0.15, AN=0.15, AO=0.15, AP=0.15  fmt 0%
[50] C="Weight assigned to Malaria Consortium's baseline M&E" | D:E="-"
    F:AP  entered values: F=0, G=0, H=0, I=0.4, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0.4, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0  fmt 0%
[51] C="Total weight" | D:E="-"
    F:AP  =SUM(F46:F50)   <- as written in F51  fmt 0%
        values: F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1, AP=1
[53] A="Overall"
[54] C="Proportion of people under age 5 sleeping under non-campaign ITNs from sources other than routine channels" | D:E="-"
    F:AP  =SUMPRODUCT({F13,$E13,F27,$E27,F42},{F46,F47,F48,F49,F50})   <- as written in F54  fmt 0%
        values: F=0.04213377172, G=0.04531324905, H=0.03085288426, I=0.03087378489, J=0.06677232738, K=0.06977302384, L=0.04989872894, M=0.1358840916, N=0.05087186121, O=0.0636248212, P=0.03507262767, Q=0.03554262032, R=0.03135423215, S=0.0450692381, T=0.1544812204, U=0.04260712387, V=0.02787928768, W=0.09987175859, X=0.09273485804, Y=0.1120679951, Z=0.0605162851, AA=0.1070906867, AB=0.04739501302, AC=0.04932448011, AD=0.06067955631, AE=0.1286084441, AF=0.07230932681, AG=0.03855031572, AH=0.07028273335, AI=0.03320699089, AJ=0.03369747643, AK=0.05032683995, AL=0.04718784447, AM=0.0758467578, AN=0.09373279454, AO=0.1664127851, AP=0.06398327878
[55] C="Proportion of people under age 5 sleeping under non-campaign ITNs"
    F:AP  =SUMPRODUCT({F14,$E14,F28,$E28,F43},{F46,F47,F48,F49,F50})   <- as written in F55  fmt 0%
        values: F=0.09823736671, G=0.067868305, H=0.05154331127, I=0.0540714833, J=0.1058748873, K=0.1121809859, L=0.138727228, M=0.206523192, N=0.1179525898, O=0.1181153571, P=0.0847921838, Q=0.05662767542, R=0.0559743666, S=0.1014639889, T=0.2002568473, U=0.06406071502, V=0.04470182187, W=0.1714424455, X=0.1416026155, Y=0.1548664979, Z=0.1326189473, AA=0.1275369908, AB=0.06603626312, AC=0.08092160339, AD=0.08355902701, AE=0.151045358, AF=0.0976603743, AG=0.05512111213, AH=0.09304684267, AI=0.0523191295, AJ=0.05359450389, AK=0.07446007231, AL=0.07851032944, AM=0.1026857234, AN=0.1275854794, AO=0.1998490052, AP=0.09129671636
[58] C="Highlighting indicates that the row is an input for our ITN cost-effectiveness model"
```
