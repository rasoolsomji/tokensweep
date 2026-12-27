# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD 2019 data, number of deaths by age bracket" | B="Jigawa" | C="Katsina" | D="Zamfara" | E="Source: Institute for Health Metrics and Evaluation (IHME). Used with permission. All rights reserved. Commercial organizations wishing to acquire a license to access and download IHME data should contact services@healthdata.org."
[2] A="Lower respiratory infections"
[3] A="Under 5 years"
    B:D  entered values: B=8197.00448, C=11609.23649, D=5319.322348  fmt #,##0
[4] A="Early neonatal (0 to 6 days)"
    B:D  entered values: B=1017.116515, C=1730.565264, D=595.4516764  fmt #,##0
[5] A="Late neonatal (7 to 27 days)"
    B:D  entered values: B=762.7171683, C=1145.936014, D=455.4319917  fmt #,##0
[6] A="Under 1 year"
    B:D  entered values: B=4800.909927, C=7363.778712, D=3062.081647  fmt #,##0
[7] A="1 to 4 years"
    B:D  entered values: B=3396.094553, C=4245.457783, D=2257.240701  fmt #,##0
[8] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B4+B5)/B3   <- as written in B8  fmt 0%
        values: B=0.2171322082, C=0.2477769559, D=0.1975596889
[9] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B6/B3   <- as written in B9  fmt 0%
        values: B=0.5856907775, C=0.6343034461, D=0.5756525825
[10] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B8*1.1   <- as written in B10  fmt 0%
        values: B=0.238845429, C=0.2725546515, D=0.2173156578
[11] A="Meningitis"
[12] A="Under 5 years"
    B:D  entered values: B=2347.003211, C=3180.231123, D=2061.882954  fmt #,##0
[13] A="Early neonatal (0 to 6 days)"
    B:D  entered values: B=74.98837455, C=121.5787089, D=58.48746352  fmt #,##0
[14] A="Late neonatal (7 to 27 days)"
    B:D  entered values: B=103.0252828, C=151.4487914, D=82.84169871  fmt #,##0
[15] A="Under 1 year"
    B:D  entered values: B=992.6846089, C=1482.258103, D=871.2421618  fmt #,##0
[16] A="1 to 4 years"
    B:D  entered values: B=1354.318603, C=1697.973021, D=1190.640792  fmt #,##0
[17] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B13+B14)/B12   <- as written in B17  fmt 0%
        values: B=0.07584721509, C=0.0858514648, D=0.06854373666
[18] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B15/B12   <- as written in B18  fmt 0%
        values: B=0.4229583514, C=0.4660850252, D=0.422546857
[19] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B17*1.1   <- as written in B19  fmt 0%
        values: B=0.08343193659, C=0.09443661128, D=0.07539811033
[20] A="Whooping cough"
[21] A="Under 5 years"
    B:D  entered values: B=1145.995409, C=1939.490099, D=1176.299507  fmt #,##0
[22] A="Early neonatal (0 to 6 days)" | B:D="Unavailable"
[23] A="Late neonatal (7 to 27 days)" | B:D="Unavailable"
[24] A="Under 1 year"
    B:D  entered values: B=348.561351, C=635.5364114, D=380.2755619  fmt #,##0
[25] A="1 to 4 years"
    B:D  entered values: B=797.434058, C=1303.953688, D=796.0239451  fmt #,##0
[26] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[27] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B24/B21   <- as written in B27  fmt 0%
        values: B=0.304155975, C=0.3276822149, D=0.3232812389
[28] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B27*0.15   <- as written in B28  fmt 0%
        values: B=0.04562339625, C=0.04915233223, D=0.04849218583
[29] A="Diphtheria"
[30] A="Under 5 years"
    B:D  entered values: B=204.6697655, C=266.6070842, D=409.808352  fmt #,##0
[31] A="Early neonatal (0 to 6 days)" | B:D="Unavailable"
[32] A="Late neonatal (7 to 27 days)" | B:D="Unavailable"
[33] A="Under 1 year"
    B:D  entered values: B=28.78719606, C=41.54017683, D=59.56155718  fmt #,##0
[34] A="1 to 4 years"
    B:D  entered values: B=175.8825694, C=225.0669074, D=350.2467948  fmt #,##0
[35] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[36] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B33/B30   <- as written in B36  fmt 0%
        values: B=0.1406519228, C=0.1558104765, D=0.1453400276
[37] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B36*0.15   <- as written in B37  fmt 0%
        values: B=0.02109778842, C=0.02337157148, D=0.02180100414
[38] A="Tetanus"
[39] A="Under 5 years"
    B:D  entered values: B=176.0661395, C=280.186515, D=147.2614143  fmt #,##0
[40] A="Early neonatal (0 to 6 days)"
    B:D  entered values: B=49.84636325, C=83.47500313, D=39.96652863  fmt #,##0
[41] A="Late neonatal (7 to 27 days)"
    B:D  entered values: B=74.18251792, C=121.3386368, D=58.02586399  fmt #,##0
[42] A="Under 1 year"
    B:D  entered values: B=138.9672238, C=228.6849536, D=112.4663177  fmt #,##0
[43] A="1 to 4 years"
    B:D  entered values: B=37.09891577, C=51.50156136, D=34.79509662  fmt #,##0
[44] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B40+B41)/B39   <- as written in B44  fmt 0%
        values: B=0.7044448269, C=0.7309903545, D=0.6654315598
[45] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B42/B39   <- as written in B45  fmt 0%
        values: B=0.7892898896, C=0.8161882937, D=0.7637188481
[46] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B44*1.1   <- as written in B46  fmt 0%
        values: B=0.7748893096, C=0.80408939, D=0.7319747158
[47] A="Measles"
[48] A="Under 5 years"
    B:D  entered values: B=485.0961699, C=798.3419216, D=460.9271527  fmt #,##0
[49] A="Early neonatal (0 to 6 days)" | B:D="Unavailable"
[50] A="Late neonatal (7 to 27 days)" | B:D="Unavailable"
[51] A="Under 1 year"
    B:D  entered values: B=76.43008061, C=137.3227276, D=78.01792754  fmt #,##0
[52] A="1 to 4 years"
    B:D  entered values: B=408.6660893, C=661.019194, D=382.9092251  fmt #,##0
[53] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[54] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B51/B48   <- as written in B54  fmt 0%
        values: B=0.1575565534, C=0.1720099169, D=0.1692630323
[55] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B54*0.75   <- as written in B55  fmt 0%
        values: B=0.1181674151, C=0.1290074377, D=0.1269472742
[56] A="Tuberculosis"
[57] A="Under 5 years"
    B:D  entered values: B=549.4944785, C=733.367726, D=430.3154852  fmt #,##0
[58] A="Early neonatal (0 to 6 days)" | B:D="Unavailable"
[59] A="Late neonatal (7 to 27 days)" | B:D="Unavailable"
[60] A="Under 1 year"
    B:D  entered values: B=212.3028421, C=312.6543366, D=166.7749462  fmt #,##0
[61] A="1 to 4 years"
    B:D  entered values: B=337.1916365, C=420.7133894, D=263.5405391  fmt #,##0
[62] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B:D="Unavailable"
[63] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B60/B57   <- as written in B63  fmt 0%
        values: B=0.3863602828, C=0.4263268283, D=0.3875643613
[64] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[65] A="Diarrheal disease"
[66] A="Under 5 years"
    B:D  entered values: B=10111.64371, C=14752.04547, D=8156.621906  fmt #,##0
[67] A="Early neonatal (0 to 6 days)"
    B:D  entered values: B=110.1431725, C=177.7333974, D=83.02678788  fmt #,##0
[68] A="Late neonatal (7 to 27 days)"
    B:D  entered values: B=310.8621079, C=477.1966568, D=235.2251507  fmt #,##0
[69] A="Under 1 year"
    B:D  entered values: B=4632.536764, C=7175.986515, D=3742.98911  fmt #,##0
[70] A="1 to 4 years"
    B:D  entered values: B=5479.106942, C=7576.058954, D=4413.632796  fmt #,##0
[71] A="Rotavirus"
[72] A="Under 5 years"
    B:D  entered values: B=3692.859164, C=5246.76385, D=3011.601112  fmt #,##0
[73] A="Early neonatal (0 to 6 days)"
    B:D  entered values: B=42.401473, C=66.04497278, D=31.90929894  fmt #,##0
[74] A="Late neonatal (7 to 27 days)"
    B:D  entered values: B=119.4959849, C=177.1526077, D=89.96914304  fmt #,##0
[75] A="Under 1 year"
    B:D  entered values: B=1771.348757, C=2649.766199, D=1434.143194  fmt #,##0
[76] A="1 to 4 years"
    B:D  entered values: B=1921.510408, C=2596.997651, D=1577.457918  fmt #,##0
[77] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B:D  =(B73+B74)/B72   <- as written in B77  fmt 0%
        values: B=0.04384068027, C=0.04635192043, D=0.04046964968
[78] A="Percentage of under-5 deaths that occur among children under 1"
    B:D  =B75/B72   <- as written in B78  fmt 0%
        values: B=0.4796686465, C=0.5050286757, D=0.4762062241
[79] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B:D  =B77*1.1   <- as written in B79  fmt 0%
        values: B=0.0482247483, C=0.05098711247, D=0.04451661465
```
