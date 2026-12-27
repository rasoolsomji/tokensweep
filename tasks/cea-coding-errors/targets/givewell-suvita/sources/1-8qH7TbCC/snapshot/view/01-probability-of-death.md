# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note: Probability of death on this sheet refers to the probability that a person in this age bracket will die during a certain age bracket if they are alive when they enter the age bracket." | B="India" | C="Bihar" | D="Maharashtra"
[3] A="Lower respiratory infections"
[4] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$3&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B4  fmt 0.00%
        values: B=0.005468758135, C=0.007365890274, D=0.002147890947
[5] A="Percentage of under-5 deaths that occur after the recommended age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B10   <- as written in B5  fmt 0%
        values: B=0.5162500844, C=0.5136427049, D=0.4484017333
[6] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B4*B5   <- as written in B6  fmt 0.00%
        values: B=0.002823246849, C=0.003783435804, D=0.0009631180237
[7] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$3&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B7  fmt 0.00%
        values: B=0.0003480659066, C=0.0004091686904, D=0.0002601118587
[8] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$3&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B8  fmt 0.00%
        values: B=0.001265747744, C=0.001307352954, D=0.001037143438
[9] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$3&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B9  fmt 0.00%
        values: B=0.0143309657, C=0.01213025124, D=0.01216676991
[10] A="S. pneumoniae"
[11] A="Percentage of LRTI deaths caused by pathogens addressed by the PCV vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.5041559064, C=0.5041559064, D=0.5041559064  fmt 0%
[12] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B6*B$11   <- as written in B12  fmt 0.00%
        values: B=0.001423356574, C=0.001907441507, D=0.0004855616402
[13] A="Probability of death for people aged 5 to 14"
    B:D  =B7*B$11   <- as written in B13  fmt 0.00%
        values: B=0.0001754794826, C=0.000206284812, D=0.0001311369299
[14] A="Probability of death for people aged 15 to 49"
    B:D  =B8*B$11   <- as written in B14  fmt 0.00%
        values: B=0.0006381342013, C=0.0006591097133, D=0.0005228819899
[15] A="Probability of death for people aged 50 to 74"
    B:D  =B9*B$11   <- as written in B15  fmt 0.00%
        values: B=0.007225041, C=0.006115537807, D=0.006133948913
[16] A="H. influenzae type B"
[17] A="Percentage of LRTI deaths caused by pathogens addressed by the HiB vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.02817152146, C=0.02817152146, D=0.02817152146  fmt 0%
[18] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B6*B$17   <- as written in B18  fmt 0.00%
        values: B=7.953515917e-05, C=0.0001065851429, D=2.713250007e-05
[19] A="Probability of death for people aged 5 to 14"
    B:D  =B7*B$17   <- as written in B19  fmt 0.00%
        values: B=9.805546157e-06, C=1.152690454e-05, D=7.32774681e-06
[20] A="Probability of death for people aged 15 to 49"
    B:D  =B8*B$17   <- as written in B20  fmt 0.00%
        values: B=3.565803974e-05, C=3.683012179e-05, D=2.921790861e-05
[21] A="Probability of death for people aged 50 to 74"
    B:D  =B9*B$17   <- as written in B21  fmt 0.00%
        values: B=0.0004037251076, C=0.000341727633, D=0.0003427564196
[22] A="Meningitis"
[23] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$22&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B23  fmt 0.00%
        values: B=0.0004371588466, C=0.0004839743222, D=0.0002460331037
[24] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B19   <- as written in B24  fmt 0%
        values: B=0.8186800988, C=0.5109616945, D=0.8297874445
[25] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B23*B24   <- as written in B25  fmt 0.00%
        values: B=0.0003578932477, C=0.0002472923398, D=0.0002041551804
[26] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$22&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B26  fmt 0.00%
        values: B=0.0001460017794, C=2.320773273e-05, D=0.0001277466246
[27] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$22&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B27  fmt 0.00%
        values: B=0.0004249616435, C=8.582147158e-05, D=0.0003759244933
[28] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$22&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B28  fmt 0.00%
        values: B=0.0007919417951, C=0.0001324806877, D=0.0007039183153
[29] A="Pneumococcal meningitis"
[30] A="Percentage of meningitis deaths caused by pathogens addressed by the PCV vaccine (etiology adjustment)" [note]
    B:D  =index('India meningitis data'!$A$1:$L$15,match(B$1&"Pneumococcal pneumonia",'India meningitis data'!$E$1:$E$15&'India meningitis data'!$A$1:$A$15,0),match("Value",'India meningitis data'!$A$1:$L$1,0)) / index('India meningitis data'!$A$17:$L$24,match(B$1,'India meningitis data'!$D$17:$D$24,0),match("Value",'India meningitis data'!$A$17:$L$17,0))   <- as written in B30  fmt 0%
        values: B=0.1841278882, C=0.1580676077, D=0.2118227615
[31] A="Adjustment for alignment with data from View-Hub" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[32] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B25*B$30*B$31   <- as written in B32  fmt 0.00%
        values: B=6.589812791e-05, C=3.908890855e-05, D=4.324471409e-05
[33] A="Probability of death for people aged 5 to 14"
    B:D  =B26*B$30*B$31   <- as written in B33  fmt 0.00%
        values: B=2.688299932e-05, C=3.668390793e-06, D=2.705964279e-05
[34] A="Probability of death for people aged 15 to 49"
    B:D  =B27*B$30*B$31   <- as written in B34  fmt 0.00%
        values: B=7.824729e-05, C=1.35655947e-05, D=7.962936429e-05
[35] A="Probability of death for people aged 50 to 74"
    B:D  =B28*B$30*B$31   <- as written in B35  fmt 0.00%
        values: B=0.0001458185703, C=2.094090537e-05, D=0.0001491059214
[36] A="H, influenzae type B meningitis"
[37] A="Percentage of meningitis deaths caused by pathogens addressed by the HiB vaccine (etiology adjustment)" [note]
    B:D  =index('India meningitis data'!$A$1:$L$15,match(B$1&"H influenzae type B",'India meningitis data'!$E$1:$E$15&'India meningitis data'!$A$1:$A$15,0),match("Value",'India meningitis data'!$A$1:$L$1,0)) / index('India meningitis data'!$A$17:$L$24,match(B$1,'India meningitis data'!$D$17:$D$24,0),match("Value",'India meningitis data'!$A$17:$L$17,0))   <- as written in B37  fmt 0.00%
        values: B=0.117941783, C=0.1077978923, D=0.1208113834
[38] A="Adjustment for alignment with data from View-Hub" [note]
    B:D  entered values: B=0.1126088691, C=0.1126088691, D=0.1126088691  fmt 0%
[39] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B25*B$37*B$38   <- as written in B39  fmt 0.00%
        values: B=4.7532843e-06, C=3.0018814e-06, D=2.777415525e-06
[40] A="Probability of death for people aged 5 to 14"
    B:D  =B26*B$37*B$38   <- as written in B40  fmt 0.00%
        values: B=1.93909209e-06, C=2.817186383e-07, D=1.737920428e-06
[41] A="Probability of death for people aged 15 to 49"
    B:D  =B27*B$37*B$38   <- as written in B41  fmt 0.00%
        values: B=5.644039168e-06, C=1.041786735e-06, D=5.114239678e-06
[42] A="Probability of death for people aged 50 to 74"
    B:D  =B28*B$37*B$38   <- as written in B42  fmt 0.00%
        values: B=1.051800928e-05, C=1.608182901e-06, D=9.576409739e-06
[43] A="Whooping cough"
[44] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$43&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B44  fmt 0.00%
        values: B=0.0006653409282, C=0.0007080673392, D=0.0005160848503
[45] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B28   <- as written in B45  fmt 0%
        values: B=0.9223275936, C=0.9263157203, D=0.9295320958
[46] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B44*B45   <- as written in B46  fmt 0.00%
        values: B=0.0006136622973, C=0.0006558939073, D=0.0004797174325
[47] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$43&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B47  fmt 0.00%
        values: B=4.543524532e-05, C=4.737206377e-05, D=3.871155099e-05
[48] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$43&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B48  fmt 0.00%
        values: B=1.584310366e-05, C=1.809471765e-05, D=1.335626367e-05
[49] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$43&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B49  fmt 0.00%
        values: B=4.573645369e-06, C=5.515990603e-06, D=4.016170664e-06
[50] A="Diphtheria"
[51] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$50&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B51  fmt 0.00%
        values: B=1.414718491e-06, C=1.409463724e-06, D=7.198629307e-07
[52] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B37   <- as written in B52  fmt 0%
        values: B=0.945415143, C=0.9560776203, D=0.9638372494
[53] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B51*B52   <- as written in B53  fmt 0.00%
        values: B=1.337496285e-06, C=1.347556723e-06, D=6.938307071e-07
[54] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$50&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B54  fmt 0.00%
        values: B=7.626984663e-07, C=5.78262829e-07, D=6.445433303e-07
[55] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$50&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B55  fmt 0.00%
        values: B=1.076334622e-06, C=7.72610564e-07, D=9.766870898e-07
[56] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$50&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B56  fmt 0.00%
        values: B=7.086616857e-07, C=5.59930396e-07, D=6.965995858e-07
[57] A="Tetanus"
[58] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$57&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B58  fmt 0.00%
        values: B=0.0001971950142, C=0.0001777846342, D=5.11983444e-05
[59] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B46   <- as written in B59  fmt 0%
        values: B=0.1464853509, C=0.18550221, D=0.1109058551
[60] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B58*B59   <- as written in B60  fmt 0.00%
        values: B=2.888618085e-05, C=3.297944255e-05, D=5.678196165e-06
[61] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$57&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B61  fmt 0.00%
        values: B=6.426344039e-06, C=8.629957684e-06, D=3.233981918e-06
[62] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$57&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B62  fmt 0.00%
        values: B=5.296954101e-05, C=7.113434631e-05, D=2.477244735e-05
[63] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$57&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B63  fmt 0.00%
        values: B=0.0001071882303, C=0.0001680983594, D=4.960876649e-05
[64] A="Measles"
[65] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$64&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B65  fmt 0.00%
        values: B=0.0001712585913, C=0.0002933462439, D=9.481118442e-05
[66] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B55   <- as written in B66  fmt 0%
        values: B=0.7688230995, C=0.783919471, D=0.7942170024
[67] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B65*B66   <- as written in B67  fmt 0.00%
        values: B=0.000131667561, C=0.0002299598323, D=7.530065468e-05
[68] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$64&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B68  fmt 0.00%
        values: B=2.51570647e-05, C=4.18075818e-05, D=1.366063625e-05
[69] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$64&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B69  fmt 0.00%
        values: B=5.844890824e-06, C=1.052607029e-05, D=3.121189408e-06
[70] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$64&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B70  fmt 0.00%
        values: B=4.277201917e-07, C=8.428058589e-07, D=2.519643443e-07
[71] A="Tuberculosis"
[72] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$71&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B72  fmt 0.00%
        values: B=0.0002131895141, C=0.0002431095397, D=8.108497569e-05
[73] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B64   <- as written in B73  fmt 0%
        values: B=1, C=1, D=1
[74] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B72*B73   <- as written in B74  fmt 0.00%
        values: B=0.0002131895141, C=0.0002431095397, D=8.108497569e-05
[75] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$71&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B75  fmt 0.00%
        values: B=0.0001138596986, C=0.0001045575632, D=8.272780617e-05
[76] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$71&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B76  fmt 0.00%
        values: B=0.006480687507, C=0.005009024552, D=0.005267975653
[77] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$71&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B77  fmt 0.00%
        values: B=0.02071637462, C=0.02091045589, D=0.01555792211
[78] A="Diarrheal diseases"
[79] A="Probability of death for children under the age of 5"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$78&"Under 5"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B79  fmt 0.00%
        values: B=0.002345165605, C=0.004713691785, D=0.0006883095801
[80] A="Probability of death for people aged 5 to 14"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$78&"5-14 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B80  fmt 0.00%
        values: B=0.0006354931456, C=0.00108537294, D=0.0003073991481
[81] A="Probability of death for people aged 15 to 49"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$78&"15-49 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B81  fmt 0.00%
        values: B=0.002403930127, C=0.004534564706, D=0.001162323981
[82] A="Probability of death for people aged 50 to 74"
    B:D  =index('India probability of death data'!$A$1:$F$757,match(B$1&$A$78&"50 to 74 years"&"Both",'India probability of death data'!$A$1:$A$757&'India probability of death data'!$D$1:$D$757&'India probability of death data'!$B$1:$B$757&'India probability of death data'!$C$1:$C$757,0),match("val",'India probability of death data'!$A$1:$F$1,0))   <- as written in B82  fmt 0.00%
        values: B=0.02212224223, C=0.04174926747, D=0.01120111157
[83] A="Rotavirus"
[84] A="Percentage of vaccinated infants in years 2021-2023 that will receive the rotavirus vaccine" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[85] A="Percentage of deaths caused by pathogens addressed by vaccine (etiology adjustment)"
    B:D  =('Deaths before vaccine administe'!B72/'Deaths before vaccine administe'!B66)*B84   <- as written in B85  fmt 0%
        values: B=0.03724025747, C=0.01686259143, D=0.06821504806
[86] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B79   <- as written in B86  fmt 0%
        values: B=0.8404031829, C=0.8536497561, D=0.8004688896
[87] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B79*B85*B86   <- as written in B87  fmt 0.00%
        values: B=7.339625139e-05, C=6.785240096e-05, D=3.758447267e-05
[88] A="Probability of death for people aged 5 to 14"
    B:D  =B80*B$85   <- as written in B88  fmt 0.00%
        values: B=2.366592836e-05, C=1.830220043e-05, D=2.096924766e-05
[89] A="Probability of death for people aged 15 to 49"
    B:D  =B81*B$85   <- as written in B89  fmt 0.00%
        values: B=8.952297687e-05, C=7.646451194e-05, D=7.928798623e-05
[90] A="Probability of death for people aged 50 to 74"
    B:D  =B82*B$85   <- as written in B90  fmt 0.00%
        values: B=0.0008238379965, C=0.0007040008397, D=0.0007640843643
[91] A="Total across vaccine-preventable diseases"
[92] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =SUM(B12,B18,B32,B39,B46,B53,B60,B67,B74,B87)   <- as written in B92  fmt 0.00%
        values: B=0.002635682446, C=0.003287260119, D=0.001238775832
[93] A="Probability of death for people aged 5 to 14"
    B:D  =SUM(B13,B19,B33,B40,B47,B54,B61,B68,B75,B88)   <- as written in B93  fmt 0.00%
        values: B=0.0004294140997, C=0.0004430094556, D=0.0003272100062
[94] A="Probability of death for people aged 15 to 49"
    B:D  =SUM(B14,B20,B34,B41,B48,B55,B62,B69,B76,B89)   <- as written in B94  fmt 0.00%
        values: B=0.007403627924, C=0.005896564026, D=0.00602633373
[95] A="Probability of death for people aged 50 to 74"
    B:D  =SUM(B15,B21,B35,B42,B49,B56,B63,B70,B77,B90)   <- as written in B95  fmt 0.00%
        values: B=0.02943821356, C=0.02826928834, D=0.02301196764
[96] A="Percentage of vaccine-preventable deaths that occur in each age bracket"
[97] A="Children under the age of 5 after the recommended age of vaccination"
    B:D  =B92/Sum(B$92:B$95)   <- as written in B97  fmt 0%
        values: B=0.06604571978, C=0.08674397144, D=0.04047719928
[98] A="People aged 5 to 14"
    B:D  =B93/Sum(B$92:B$95)   <- as written in B98  fmt 0%
        values: B=0.01076038706, C=0.01169010001, D=0.01069163951
[99] A="People aged 15 to 49"
    B:D  =B94/Sum(B$92:B$95)   <- as written in B99  fmt 0%
        values: B=0.1855223249, C=0.1555980856, D=0.1969114225
[100] A="People aged 50 to 74"
    B:D  =B95/Sum(B$92:B$95)   <- as written in B100  fmt 0%
        values: B=0.7376715682, C=0.745967843, D=0.7519197387
```
