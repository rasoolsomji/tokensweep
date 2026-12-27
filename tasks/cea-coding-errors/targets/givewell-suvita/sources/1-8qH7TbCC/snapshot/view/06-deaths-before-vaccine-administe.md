# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Global Burden of Disease (GBD) 2019 data, number of deaths by age bracket" [note] | B="India" | C="Bihar" | D="Maharashtra"
[2] A="Lower respiratory infections"
[3] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A3&$A$2,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B3  fmt #,##0
        values: B=128511.6301, C=18441.48135, D=3586.480202
[4] A="0 to 6 days (early neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A4&$A$2,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B4  fmt #,##0
        values: B=34343.71658, C=5546.370281, D=1119.780791
[5] A="7 to 27 days (late neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A5&$A$2,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B5  fmt #,##0
        values: B=22172.18364, C=2607.401524, D=678.6703575
[6] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A6&$A$2,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B6  fmt #,##0
        values: B=110004.2755, C=14910.84529, D=2919.844078
[7] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A7&$A$2,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B7  fmt #,##0
        values: B=18507.35468, C=3530.636055, D=666.6361237
[8] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B4+B5)/B3   <- as written in B8  fmt 0%
        values: B=0.4397726505, C=0.4421429956, D=0.5014529697
[9] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B6/B3   <- as written in B9  fmt 0%
        values: B=0.8559869277, C=0.8085492163, D=0.8141252464
[10] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B8*1.1   <- as written in B10  fmt 0%
        values: B=0.4837499156, C=0.4863572951, D=0.5515982667
[11] A="Meningitis"
[12] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A12&$A$11,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B12  fmt #,##0
        values: B=10317.65233, C=1206.52382, D=391.083369
[13] A="0 to 6 days (early neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A13&$A$11,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B13  fmt #,##0
        values: B=760.6599755, C=273.7047554, D=29.45800422
[14] A="7 to 27 days (late neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A14&$A$11,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B14  fmt #,##0
        values: B=940.063389, C=262.6919397, D=31.05772274
[15] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A15&$A$11,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B15  fmt #,##0
        values: B=6655.847417, C=939.6345343, D=198.8657404
[16] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A16&$A$11,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B16  fmt #,##0
        values: B=3661.80491, C=266.8892862, D=192.2176285
[17] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B13+B14)/B12   <- as written in B17  fmt 0%
        values: B=0.1648362739, C=0.4445802777, D=0.1547386868
[18] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B15/B12   <- as written in B18  fmt 0%
        values: B=0.6450932059, C=0.7787948471, D=0.5084996096
[19] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B17*1.1   <- as written in B19  fmt 0%
        values: B=0.1813199012, C=0.4890383055, D=0.1702125555
[20] A="Whooping cough"
[21] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A21&$A$20,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B21  fmt #,##0
        values: B=15774.44586, C=1708.336655, D=823.8935294
[22] A="0 to 6 days (early neonatal)" | B:D="Unavailable"
[23] A="7 to 27 days (late neonatal)" | B:D="Unavailable"
[24] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A24&$A$20,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B24  fmt #,##0
        values: B=8168.261124, C=839.183706, D=387.0536689
[25] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A25&$A$20,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B25  fmt #,##0
        values: B=7606.184732, C=869.1529487, D=436.8398605
[26] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[27] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B24/B21   <- as written in B27  fmt 0%
        values: B=0.5178160424, C=0.4912285314, D=0.4697860282
[28] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B27*0.15   <- as written in B28  fmt 0%
        values: B=0.07767240636, C=0.07368427971, D=0.07046790424
[29] A="Diphtheria"
[30] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A30&$A$29,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B30  fmt #,##0
        values: B=33.58930428, C=3.31599637, D=1.098654486
[31] A="0 to 6 days (early neonatal)" | B:D="Unavailable"
[32] A="7 to 27 days (late neonatal)" | B:D="Unavailable"
[33] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A33&$A$29,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B33  fmt #,##0
        values: B=12.2231158, C=0.9709763434, D=0.2648691213
[34] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A34&$A$29,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B34  fmt #,##0
        values: B=21.36618848, C=2.345020027, D=0.8337853652
[35] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[36] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B33/B30   <- as written in B36  fmt 0%
        values: B=0.3638990464, C=0.2928158644, D=0.241085004
[37] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B36*0.15   <- as written in B37  fmt 0%
        values: B=0.05458485696, C=0.04392237966, D=0.0361627506
[38] A="Tetanus"
[39] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A39&$A$38,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B39  fmt #,##0
        values: B=4625.189725, C=448.9885006, D=87.00469566
[40] A="0 to 6 days (early neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A40&$A$38,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B40  fmt #,##0
        values: B=1774.184374, C=178.8492363, D=37.40014992
[41] A="7 to 27 days (late neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A41&$A$38,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B41  fmt #,##0
        values: B=1814.603976, C=153.6054377, D=32.92290962
[42] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A42&$A$38,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B42  fmt #,##0
        values: B=4329.473498, C=399.6325202, D=79.92952208
[43] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A43&$A$38,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B43  fmt #,##0
        values: B=295.7162275, C=49.35598037, D=7.075173579
[44] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B40+B41)/B39   <- as written in B44  fmt 0%
        values: B=0.7759224083, C=0.7404525363, D=0.8082674045
[45] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B42/B39   <- as written in B45  fmt 0%
        values: B=0.936063979, C=0.8900729522, D=0.9186805548
[46] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B44*1.1   <- as written in B46  fmt 0%
        values: B=0.8535146491, C=0.81449779, D=0.8890941449
[47] A="Measles"
[48] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A48&$A$47,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B48  fmt #,##0
        values: B=4064.068498, C=686.5818519, D=145.1352478
[49] A="0 to 6 days (early neonatal)" | B:D="Unavailable"
[50] A="7 to 27 days (late neonatal)" | B:D="Unavailable"
[51] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A51&$A$47,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B51  fmt #,##0
        values: B=1252.691678, C=197.809293, D=39.82182179
[52] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A52&$A$47,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B52  fmt #,##0
        values: B=2811.37682, C=488.7725589, D=105.313426
[53] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[54] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B51/B48   <- as written in B54  fmt 0%
        values: B=0.3082358673, C=0.288107372, D=0.2743773302
[55] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B54*0.75   <- as written in B55  fmt 0%
        values: B=0.2311769005, C=0.216080529, D=0.2057829976
[56] A="Tuberculosis"
[57] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A57&$A$56,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B57  fmt #,##0
        values: B=5033.230495, C=585.7726809, D=127.9506897
[58] A="0 to 6 days (early neonatal)" | B:D="Unavailable"
[59] A="7 to 27 days (late neonatal)" | B:D="Unavailable"
[60] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A60&$A$56,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B60  fmt #,##0
        values: B=3071.955612, C=300.8453147, D=58.88892649
[61] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A61&$A$56,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B61  fmt #,##0
        values: B=1961.274883, C=284.9273663, D=69.06176324
[62] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[63] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B60/B57   <- as written in B63  fmt 0%
        values: B=0.610334777, C=0.5135871379, D=0.4602470422
[64] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[65] A="Diarrheal diseases"
[66] A="Under 5"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A66&$A$65,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B66  fmt #,##0
        values: B=55309.61356, C=11545.50478, D=1123.347654
[67] A="0 to 6 days (early neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A67&$A$65,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B67  fmt #,##0
        values: B=3910.271286, C=826.2490255, D=107.0393229
[68] A="7 to 27 days (late neonatal)"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A68&$A$65,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B68  fmt #,##0
        values: B=5574.514338, C=1062.374844, D=133.4982362
[69] A="Under 1"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A69&$A$65,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B69  fmt #,##0
        values: B=38440.2465, C=7461.527268, D=758.1286111
[70] A="1 to 4"
    B:D  =index('India GBD data'!$A$1:$L$239, match(B$1&$A70&$A$65,'India GBD data'!$D$1:$D$239&'India GBD data'!$C$1:$C$239&'India GBD data'!$A$1:$A$239,0),match("Value",'India GBD data'!$A$1:$L$1,0))   <- as written in B70  fmt #,##0
        values: B=16869.36706, C=4083.977509, D=365.2190431
[71] A="Rotavirus" [note]
[72] A="Under 5"
    B:D  =index('India GBD data'!$A$242:$L$277,match(B$1&$A72,'India GBD data'!$E$242:$E$277&'India GBD data'!$D$242:$D$277,0),match("Value",'India GBD data'!$A$242:$L$242,0))   <- as written in B72  fmt #,##0
        values: B=2059.744249, C=194.6871299, D=76.62921422
[73] A="0 to 6 days (early neonatal)"
    B:D  =index('India GBD data'!$A$242:$L$277,match(B$1&$A73,'India GBD data'!$E$242:$E$277&'India GBD data'!$D$242:$D$277,0),match("Value",'India GBD data'!$A$242:$L$242,0))   <- as written in B73  fmt #,##0
        values: B=120.4927427, C=11.01266661, D=5.821905893
[74] A="7 to 27 days (late neonatal)"
    B:D  =index('India GBD data'!$A$242:$L$277,match(B$1&$A74,'India GBD data'!$E$242:$E$277&'India GBD data'!$D$242:$D$277,0),match("Value",'India GBD data'!$A$242:$L$242,0))   <- as written in B74  fmt #,##0
        values: B=178.3514631, C=14.88961425, D=8.078014292
[75] A="Under 1"
    B:D  =index('India GBD data'!$A$242:$L$277,match(B$1&$A75,'India GBD data'!$E$242:$E$277&'India GBD data'!$D$242:$D$277,0),match("Value",'India GBD data'!$A$242:$L$242,0))   <- as written in B75  fmt #,##0
        values: B=1299.373844, C=106.6234672, D=44.33563728
[76] A="1 to 4"
    B:D  =index('India GBD data'!$A$242:$L$277,match(B$1&$A76,'India GBD data'!$E$242:$E$277&'India GBD data'!$D$242:$D$277,0),match("Value",'India GBD data'!$A$242:$L$242,0))   <- as written in B76  fmt #,##0
        values: B=760.3704055, C=88.0636627, D=32.29357694
[77] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B73+B74)/B72   <- as written in B77  fmt 0%
        values: B=0.1450880156, C=0.1330456763, D=0.1813919186
[78] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B75/B72   <- as written in B78  fmt 0%
        values: B=0.6308423215, C=0.5476657201, D=0.5785735601
[79] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B77*1.1   <- as written in B79  fmt 0%
        values: B=0.1595968171, C=0.1463502439, D=0.1995311104
```
