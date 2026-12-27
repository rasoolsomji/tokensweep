# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note: Probability of death on this sheet refers to the probability that a person in this age bracket will die during a certain age bracket if they are alive when they enter the age bracket." | B="Jigawa" | C="Katsina" | D="Zamfara" | E="Average" | F="Source: Institute for Health Metrics and Evaluation (IHME). Used with permission. All rights reserved. Commercial organizations wishing to acquire a license to access and download IHME data should contact services@healthdata.org."
[2] A="Lower respiratory infections"
[3] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.03280762, C=0.025877411, D=0.026256584  fmt 0.00%
    E  =AVERAGE(B3:D3)   <- as written in E3  fmt 0.00%
        values: E=0.02831387167
[4] A="Percentage of under-5 deaths that occur after the recommended age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B10   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.761154571, C=0.7274453485, D=0.7826843422
    E  =AVERAGE(B4:D4)   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.7570947539
[5] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B3*B4   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.02497166993, C=0.01882440226, D=0.02055061718
    E  =AVERAGE(B5:D5)   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.02144889646
[6] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.000769457, C=0.000580872, D=0.000731762  fmt 0.00%
    E  =AVERAGE(B6:D6)   <- as written in E6  fmt 0.00%
        values: E=0.0006940303333
[7] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=0.004951626, C=0.004163451, D=0.004335735  fmt 0.00%
    E  =AVERAGE(B7:D7)   <- as written in E7  fmt 0.00%
        values: E=0.004483604
[8] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=0.032355169, C=0.02890703, D=0.031848675  fmt 0.00%
    E  =AVERAGE(B8:D8)   <- as written in E8  fmt 0.00%
        values: E=0.031036958
[9] A="S. pneumoniae"
[10] A="Percentage of LRTI deaths caused by pathogens addressed by the PCV vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.5041559064, C=0.5041559064, D=0.5041559064  fmt 0%
[11] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B5*B$10   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01258961489, C=0.009490433585, D=0.01036071503
    E  =AVERAGE(B11:D11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.01081358783
[12] A="Probability of death for people aged 5 to 14"
    B:D  =B6*B$10   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0003879262913, C=0.0002928500496, D=0.0003689221344
    E  =AVERAGE(B12:D12)   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0003498994918
[13] A="Probability of death for people aged 15 to 49"
    B:D  =B7*B$10   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002496391494, C=0.002099028413, D=0.002185886409
    E  =AVERAGE(B13:D13)   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.002260435438
[14] A="Probability of death for people aged 50 to 74"
    B:D  =B8*B$10   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01631204955, C=0.01457364991, D=0.01605669761
    E  =AVERAGE(B14:D14)   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.01564746569
[15] A="H. influenzae type B"
[16] A="Percentage of LRTI deaths caused by pathogens addressed by the HiB vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.02817152146, C=0.02817152146, D=0.02817152146  fmt 0%
[17] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B5*B$16   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0007034899352, C=0.0005303120523, D=0.0005789421528
    E  =AVERAGE(B17:D17)   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0006042480467
[18] A="Probability of death for people aged 5 to 14"
    B:D  =B6*B$16   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=2.167677439e-05, C=1.636404801e-05, D=2.061484888e-05
    E  =AVERAGE(B18:D18)   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=1.955189043e-05
[19] A="Probability of death for people aged 15 to 49"
    B:D  =B7*B$16   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0001394948381, C=0.0001172907492, D=0.0001221442516
    E  =AVERAGE(B19:D19)   <- as written in E19  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0001263099463
[20] A="Probability of death for people aged 50 to 74"
    B:D  =B8*B$16   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0009114943377, C=0.0008143550159, D=0.0008972256312
    E  =AVERAGE(B20:D20)   <- as written in E20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0008743583283
[21] A="Meningitis"
[22] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.008924477, C=0.006774362, D=0.009683449  fmt 0.00%
    E  =AVERAGE(B22:D22)   <- as written in E22  fmt 0.00%
        values: E=0.008460762667
[23] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B19   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9165680634, C=0.9055633887, D=0.9246018897
    E  =AVERAGE(B23:D23)   <- as written in E23  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.9155777806
[24] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B22*B23   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.008179890601, C=0.006134614209, D=0.008953335244
    E  =AVERAGE(B24:D24)   <- as written in E24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.007755946685
[25] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.001118354, C=0.000861105, D=0.001098662  fmt 0.00%
    E  =AVERAGE(B25:D25)   <- as written in E25  fmt 0.00%
        values: E=0.001026040333
[26] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=0.003571623, C=0.002963943, D=0.003117097  fmt 0.00%
    E  =AVERAGE(B26:D26)   <- as written in E26  fmt 0.00%
        values: E=0.003217554333
[27] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=0.007090821, C=0.006363824, D=0.007125886  fmt 0.00%
    E  =AVERAGE(B27:D27)   <- as written in E27  fmt 0.00%
        values: E=0.006860177
[28] A="Pneumococcal meningitis"
[29] A="Percentage of meningitis deaths caused by pathogens addressed by the PCV vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.2672, C=0.2672, D=0.2672  fmt 0%
[30] A="Adjustment for alignment with data from View-Hub" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[31] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B24*B$29*B$30   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002185666769, C=0.001639168917, D=0.002392331177
    E  =AVERAGE(B31:D31)   <- as written in E31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.002072388954
[32] A="Probability of death for people aged 5 to 14"
    B:D  =B25*B$29*B$30   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0002988241888, C=0.000230087256, D=0.0002935624864
    E  =AVERAGE(B32:D32)   <- as written in E32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0002741579771
[33] A="Probability of death for people aged 15 to 49"
    B:D  =B26*B$29*B$30   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0009543376656, C=0.0007919655696, D=0.0008328883184
    E  =AVERAGE(B33:D33)   <- as written in E33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0008597305179
[34] A="Probability of death for people aged 50 to 74"
    B:D  =B27*B$29*B$30   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.001894667371, C=0.001700413773, D=0.001904036739
    E  =AVERAGE(B34:D34)   <- as written in E34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.001833039294
[35] A="H, influenzae type B meningitis"
[36] A="Percentage of meningitis deaths caused by pathogens addressed by the HiB vaccine (etiology adjustment)" [note]
    B:D  entered values: B=0.2189, C=0.2189, D=0.2189  fmt 0%
[37] A="Adjustment for alignment with data from View-Hub" [note]
    B:D  entered values: B=0.1126088691, C=0.1126088691, D=0.1126088691  fmt 0%
[38] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B24*B$36*B$37   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0002016349695, C=0.0001512187399, D=0.000220700443
    E  =AVERAGE(B38:D38)   <- as written in E38  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0001911847175
[39] A="Probability of death for people aged 5 to 14"
    B:D  =B25*B$36*B$37   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=2.756751718e-05, C=2.122630838e-05, D=2.708210778e-05
    E  =AVERAGE(B39:D39)   <- as written in E39  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=2.529197778e-05
[40] A="Probability of death for people aged 15 to 49"
    B:D  =B26*B$36*B$37   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=8.804079784e-05, C=7.306143635e-05, D=7.683669492e-05
    E  =AVERAGE(B40:D40)   <- as written in E40  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=7.931297637e-05
[41] A="Probability of death for people aged 50 to 74"
    B:D  =B27*B$36*B$37   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0001747893152, C=0.0001568687799, D=0.0001756536703
    E  =AVERAGE(B41:D41)   <- as written in E41  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0001691039218
[42] A="Whooping cough"
[43] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.004223315, C=0.003957257, D=0.005362981  fmt 0.00%
    E  =AVERAGE(B43:D43)   <- as written in E43  fmt 0.00%
        values: E=0.004514517667
[44] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B28   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9543766037, C=0.9508476678, D=0.9515078142
    E  =AVERAGE(B44:D44)   <- as written in E44  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.9522440286
[45] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B43*B44   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.004030633026, C=0.003762748589, D=0.005102918329
    E  =AVERAGE(B45:D45)   <- as written in E45  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.004298766648
[46] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.000305772, C=0.00027389, D=0.000362104  fmt 0.00%
    E  =AVERAGE(B46:D46)   <- as written in E46  fmt 0.00%
        values: E=0.000313922
[47] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=7.44e-05, C=7.1e-05, D=8.15e-05  fmt 0.00%
    E  =AVERAGE(B47:D47)   <- as written in E47  fmt 0.00%
        values: E=7.563333333e-05
[48] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=2.42e-05, C=2.38e-05, D=2.97e-05  fmt 0.00%
    E  =AVERAGE(B48:D48)   <- as written in E48  fmt 0.00%
        values: E=2.59e-05
[49] A="Diphtheria"
[50] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.000706458, C=0.000518204, D=0.00174461  fmt 0.00%
    E  =AVERAGE(B50:D50)   <- as written in E50  fmt 0.00%
        values: E=0.0009897573333
[51] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B37   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9789022116, C=0.9766284285, D=0.9781989959
    E  =AVERAGE(B51:D51)   <- as written in E51  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.9779098787
[52] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B50*B51   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0006915532986, C=0.0005060927582, D=0.00170657575
    E  =AVERAGE(B52:D52)   <- as written in E52  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0009680739356
[53] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=8.87e-05, C=7.16e-05, D=0.000205795  fmt 0.00%
    E  =AVERAGE(B53:D53)   <- as written in E53  fmt 0.00%
        values: E=0.0001220316667
[54] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=5.45e-05, C=4.61e-05, D=0.000110593  fmt 0.00%
    E  =AVERAGE(B54:D54)   <- as written in E54  fmt 0.00%
        values: E=7.039766667e-05
[55] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=3.62e-05, C=3.16e-05, D=8.11e-05  fmt 0.00%
    E  =AVERAGE(B55:D55)   <- as written in E55  fmt 0.00%
        values: E=4.963333333e-05
[56] A="Tetanus"
[57] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.000750154, C=0.000653477, D=0.000770543  fmt 0.00%
    E  =AVERAGE(B57:D57)   <- as written in E57  fmt 0.00%
        values: E=0.0007247246667
[58] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B46   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2251106904, C=0.19591061, D=0.2680252842
    E  =AVERAGE(B58:D58)   <- as written in E58  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2296821949
[59] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B57*B58   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0001688676848, C=0.0001280230777, D=0.0002065250066
    E  =AVERAGE(B59:D59)   <- as written in E59  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0001678052564
[60] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=9.4e-05, C=7.68e-05, D=0.000103312  fmt 0.00%
    E  =AVERAGE(B60:D60)   <- as written in E60  fmt 0.00%
        values: E=9.137066667e-05
[61] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=0.000448386, C=0.000377868, D=0.000433023  fmt 0.00%
    E  =AVERAGE(B61:D61)   <- as written in E61  fmt 0.00%
        values: E=0.000419759
[62] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=0.000986531, C=0.000857953, D=0.001054671  fmt 0.00%
    E  =AVERAGE(B62:D62)   <- as written in E62  fmt 0.00%
        values: E=0.000966385
[63] A="Measles"
[64] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.001684986, C=0.001562905, D=0.001982024  fmt 0.00%
    E  =AVERAGE(B64:D64)   <- as written in E64  fmt 0.00%
        values: E=0.001743305
[65] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B55   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8818325849, C=0.8709925623, D=0.8730527258
    E  =AVERAGE(B65:D65)   <- as written in E65  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.8752926243
[66] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B64*B65   <- as written in B66  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.00148587556, C=0.001361278631, D=0.001730411456
    E  =AVERAGE(B66:D66)   <- as written in E66  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.001525855215
[67] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.000252676, C=0.000226414, D=0.000283316  fmt 0.00%
    E  =AVERAGE(B67:D67)   <- as written in E67  fmt 0.00%
        values: E=0.0002541353333
[68] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=4.1e-05, C=3.83e-05, D=4.13e-05  fmt 0.00%
    E  =AVERAGE(B68:D68)   <- as written in E68  fmt 0.00%
        values: E=4.02e-05
[69] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=3.52e-06, C=3.43e-06, D=3.99e-06  fmt 0.00%
    E  =AVERAGE(B69:D69)   <- as written in E69  fmt 0.00%
        values: E=3.646666667e-06
[70] A="Tuberculosis"
[71] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.002063801, C=0.001544124, D=0.001997047  fmt 0.00%
    E  =AVERAGE(B71:D71)   <- as written in E71  fmt 0.00%
        values: E=0.001868324
[72] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B64   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1, C=1, D=1
    E  =AVERAGE(B72:D72)   <- as written in E72  (pattern 2 of 2 in this row)  fmt 0%
        values: E=1
[73] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B71*B72   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002063801, C=0.001544124, D=0.001997047
    E  =AVERAGE(B73:D73)   <- as written in E73  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.001868324
[74] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.000296582, C=0.000217403, D=0.000285094  fmt 0.00%
    E  =AVERAGE(B74:D74)   <- as written in E74  fmt 0.00%
        values: E=0.0002663596667
[75] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=0.009530096, C=0.007922916, D=0.008525393  fmt 0.00%
    E  =AVERAGE(B75:D75)   <- as written in E75  fmt 0.00%
        values: E=0.008659468333
[76] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=0.028009529, C=0.024444004, D=0.027652679  fmt 0.00%
    E  =AVERAGE(B76:D76)   <- as written in E76  fmt 0.00%
        values: E=0.02670207067
[77] A="Diarrheal disease"
[78] A="Probability of death for children under the age of 5"
    B:D  entered values: B=0.038843178, C=0.031600302, D=0.038761685  fmt 0.00%
    E  =AVERAGE(B78:D78)   <- as written in E78  fmt 0.00%
        values: E=0.03640172167
[79] A="Probability of death for people aged 5 to 14"
    B:D  entered values: B=0.002731849, C=0.002461283, D=0.002883592  fmt 0.00%
    E  =AVERAGE(B79:D79)   <- as written in E79  fmt 0.00%
        values: E=0.002692241333
[80] A="Probability of death for people aged 15 to 49"
    B:D  entered values: B=0.016808371, C=0.015975723, D=0.016328678  fmt 0.00%
    E  =AVERAGE(B80:D80)   <- as written in E80  fmt 0.00%
        values: E=0.016370924
[81] A="Probability of death for people aged 50 to 74"
    B:D  entered values: B=0.076177332, C=0.076717426, D=0.084319064  fmt 0.00%
    E  =AVERAGE(B81:D81)   <- as written in E81  fmt 0.00%
        values: E=0.079071274
[82] A="Rotavirus"
[83] A="Percentage of vaccinated infants in years 2021-2023 that will receive the rotavirus vaccine" [note]
    B:D  =5/6   <- as written in B83  fmt 0%
        values: B=0.8333333333, C=0.8333333333, D=0.8333333333
[84] A="Percentage of deaths caused by pathogens addressed by vaccine (etiology adjustment)"
    B:D  =('Deaths before vaccine administe'!B72/'Deaths before vaccine administe'!B66)*B83   <- as written in B84  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3043404935, C=0.2963862345, D=0.3076846791
    E  =AVERAGE(B84:D84)   <- as written in E84  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.3028038024
[85] A="Percentage of under-5 deaths that occur after the recommended age age of vaccination"
    B:D  =1-'Deaths before vaccine administe'!B79   <- as written in B85  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9517752517, C=0.9490128875, D=0.9554833854
    E  =AVERAGE(B85:D85)   <- as written in E85  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.9520905082
[86] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =B78*B84*B85   <- as written in B86  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01125146059, C=0.008888354602, D=0.0113954547
    E  =AVERAGE(B86:D86)   <- as written in E86  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.01051175663
[87] A="Probability of death for people aged 5 to 14"
    B:D  =B79*B$84   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0008314122728, C=0.0007294904005, D=0.0008872370791
    E  =AVERAGE(B87:D87)   <- as written in E87  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0008160465841
[88] A="Probability of death for people aged 15 to 49"
    B:D  =B80*B$84   <- as written in B88  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.005115467925, C=0.004734984384, D=0.00502408405
    E  =AVERAGE(B88:D88)   <- as written in E88  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.004958178786
[89] A="Probability of death for people aged 50 to 74"
    B:D  =B81*B$84   <- as written in B89  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.02318384681, C=0.02273798901, D=0.02594368415
    E  =AVERAGE(B89:D89)   <- as written in E89  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.02395517332
[90] A="Total across vaccine-preventable diseases"
[91] A="Probability of death for children under the age of 5 after the recommended age of vaccination"
    B:D  =SUM(B11,B17,B31,B38,B45,B52,B59,B66,B73,B86)   <- as written in B91  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.03537259772, C=0.02800175495, D=0.03569162104
    E  =AVERAGE(B91:D91)   <- as written in E91  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.03302199124
[92] A="Probability of death for people aged 5 to 14"
    B:D  =SUM(B12,B18,B32,B39,B46,B53,B60,B67,B74,B87)   <- as written in B92  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002605137044, C=0.002156125063, D=0.002837039656
    E  =AVERAGE(B92:D92)   <- as written in E92  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.002532767254
[93] A="Probability of death for people aged 15 to 49"
    B:D  =SUM(B13,B19,B33,B40,B47,B54,B61,B68,B75,B88)   <- as written in B93  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01894211472, C=0.01627251455, D=0.01743364872
    E  =AVERAGE(B93:D93)   <- as written in E93  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.017549426
[94] A="Probability of death for people aged 50 to 74"
    B:D  =SUM(B14,B20,B34,B41,B48,B55,B62,B69,B76,B89)   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.07153682739, C=0.06534406349, D=0.0737994378
    E  =AVERAGE(B94:D94)   <- as written in E94  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.07022677623
[95] A="Percentage of vaccine-preventable deaths that occur in each age bracket"
[96] A="Children under the age of 5 after the recommended age of vaccination"
    B:D  =B91/Sum(B$91:B$94)   <- as written in B96  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2753659723, C=0.2505201585, D=0.2750550282
    E  =AVERAGE(B96:D96)   <- as written in E96  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2669803863
[97] A="People aged 5 to 14"
    B:D  =B92/Sum(B$91:B$94)   <- as written in B97  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02028027743, C=0.01928996213, D=0.02186345142
    E  =AVERAGE(B97:D97)   <- as written in E97  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02047789699
[98] A="People aged 15 to 49"
    B:D  =B93/Sum(B$91:B$94)   <- as written in B98  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1474591682, C=0.1455834798, D=0.1343512175
    E  =AVERAGE(B98:D98)   <- as written in E98  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1424646218
[99] A="People aged 50 to 74"
    B:D  =B94/Sum(B$91:B$94)   <- as written in B99  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5568945821, C=0.5846063996, D=0.5687303029
    E  =AVERAGE(B99:D99)   <- as written in E99  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.5700770949
```
