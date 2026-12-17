# Inflation adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="Consumer Price Index for All Urban Consumers: All Items in U.S. City Average (CPIAUCSL) | FRED" [note]
[3] A="Date" | B="US All Urban Consumers CPI" | F="Calculations:"
[4] F="Mean Jan - December 2004"
    A  entered values: A=37987  fmt yyyy-mm-dd
    B  entered values: B=186.3
    G  =average(B4:B15)   <- as written in G4  fmt 0.0
        values: G=188.9083333
    C:E  EMPTY (no value, no formula)
[5] F="Mean Jan 2022 - June 2024"
    A  entered values: A=38018  fmt yyyy-mm-dd
    B  entered values: B=186.7
    G  =average(B220:B249)   <- as written in G5  fmt 0.0
        values: G=301.3435333
    C:E  EMPTY (no value, no formula)
[6] F="Inflation factor"
    A  entered values: A=38047  fmt yyyy-mm-dd
    B  entered values: B=187.1
    G  =G5/G4   <- as written in G6  fmt 0.0
        values: G=1.595183908
    C:E  EMPTY (no value, no formula)
[7]
    A  entered values: A=38078  fmt yyyy-mm-dd
    B  entered values: B=187.4
[8]
    A  entered values: A=38108  fmt yyyy-mm-dd
    B  entered values: B=188.2
[9]
    A  entered values: A=38139  fmt yyyy-mm-dd
    B  entered values: B=188.9
[10]
    A  entered values: A=38169  fmt yyyy-mm-dd
    B  entered values: B=189.1
[11]
    A  entered values: A=38200  fmt yyyy-mm-dd
    B  entered values: B=189.2
[12]
    A  entered values: A=38231  fmt yyyy-mm-dd
    B  entered values: B=189.8
[13]
    A  entered values: A=38261  fmt yyyy-mm-dd
    B  entered values: B=190.8
[14]
    A  entered values: A=38292  fmt yyyy-mm-dd
    B  entered values: B=191.7
[15]
    A  entered values: A=38322  fmt yyyy-mm-dd
    B  entered values: B=191.7
[16]
    A  entered values: A=38353  fmt yyyy-mm-dd
    B  entered values: B=191.6
[17]
    A  entered values: A=38384  fmt yyyy-mm-dd
    B  entered values: B=192.4
[18]
    A  entered values: A=38412  fmt yyyy-mm-dd
    B  entered values: B=193.1
[19]
    A  entered values: A=38443  fmt yyyy-mm-dd
    B  entered values: B=193.7
[20]
    A  entered values: A=38473  fmt yyyy-mm-dd
    B  entered values: B=193.6
[21]
    A  entered values: A=38504  fmt yyyy-mm-dd
    B  entered values: B=193.7
[22]
    A  entered values: A=38534  fmt yyyy-mm-dd
    B  entered values: B=194.9
[23]
    A  entered values: A=38565  fmt yyyy-mm-dd
    B  entered values: B=196.1
[24]
    A  entered values: A=38596  fmt yyyy-mm-dd
    B  entered values: B=198.8
[25]
    A  entered values: A=38626  fmt yyyy-mm-dd
    B  entered values: B=199.1
[26]
    A  entered values: A=38657  fmt yyyy-mm-dd
    B  entered values: B=198.1
[27]
    A  entered values: A=38687  fmt yyyy-mm-dd
    B  entered values: B=198.1
[28]
    A  entered values: A=38718  fmt yyyy-mm-dd
    B  entered values: B=199.3
[29]
    A  entered values: A=38749  fmt yyyy-mm-dd
    B  entered values: B=199.4
[30]
    A  entered values: A=38777  fmt yyyy-mm-dd
    B  entered values: B=199.7
[31]
    A  entered values: A=38808  fmt yyyy-mm-dd
    B  entered values: B=200.7
[32]
    A  entered values: A=38838  fmt yyyy-mm-dd
    B  entered values: B=201.3
[33]
    A  entered values: A=38869  fmt yyyy-mm-dd
    B  entered values: B=201.8
[34]
    A  entered values: A=38899  fmt yyyy-mm-dd
    B  entered values: B=202.9
[35]
    A  entered values: A=38930  fmt yyyy-mm-dd
    B  entered values: B=203.8
[36]
    A  entered values: A=38961  fmt yyyy-mm-dd
    B  entered values: B=202.8
[37]
    A  entered values: A=38991  fmt yyyy-mm-dd
    B  entered values: B=201.9
[38]
    A  entered values: A=39022  fmt yyyy-mm-dd
    B  entered values: B=202
[39]
    A  entered values: A=39052  fmt yyyy-mm-dd
    B  entered values: B=203.1
[40]
    A  entered values: A=39083  fmt yyyy-mm-dd
    B  entered values: B=203.437
[41]
    A  entered values: A=39114  fmt yyyy-mm-dd
    B  entered values: B=204.226
[42]
    A  entered values: A=39142  fmt yyyy-mm-dd
    B  entered values: B=205.288
[43]
    A  entered values: A=39173  fmt yyyy-mm-dd
    B  entered values: B=205.904
[44]
    A  entered values: A=39203  fmt yyyy-mm-dd
    B  entered values: B=206.755
[45]
    A  entered values: A=39234  fmt yyyy-mm-dd
    B  entered values: B=207.234
[46]
    A  entered values: A=39264  fmt yyyy-mm-dd
    B  entered values: B=207.603
[47]
    A  entered values: A=39295  fmt yyyy-mm-dd
    B  entered values: B=207.667
[48]
    A  entered values: A=39326  fmt yyyy-mm-dd
    B  entered values: B=208.547
[49]
    A  entered values: A=39356  fmt yyyy-mm-dd
    B  entered values: B=209.19
[50]
    A  entered values: A=39387  fmt yyyy-mm-dd
    B  entered values: B=210.834
[51]
    A  entered values: A=39417  fmt yyyy-mm-dd
    B  entered values: B=211.445
[52]
    A  entered values: A=39448  fmt yyyy-mm-dd
    B  entered values: B=212.174
[53]
    A  entered values: A=39479  fmt yyyy-mm-dd
    B  entered values: B=212.687
[54]
    A  entered values: A=39508  fmt yyyy-mm-dd
    B  entered values: B=213.448
[55]
    A  entered values: A=39539  fmt yyyy-mm-dd
    B  entered values: B=213.942
[56]
    A  entered values: A=39569  fmt yyyy-mm-dd
    B  entered values: B=215.208
[57]
    A  entered values: A=39600  fmt yyyy-mm-dd
    B  entered values: B=217.463
[58]
    A  entered values: A=39630  fmt yyyy-mm-dd
    B  entered values: B=219.016
[59]
    A  entered values: A=39661  fmt yyyy-mm-dd
    B  entered values: B=218.69
[60]
    A  entered values: A=39692  fmt yyyy-mm-dd
    B  entered values: B=218.877
[61]
    A  entered values: A=39722  fmt yyyy-mm-dd
    B  entered values: B=216.995
[62]
    A  entered values: A=39753  fmt yyyy-mm-dd
    B  entered values: B=213.153
[63]
    A  entered values: A=39783  fmt yyyy-mm-dd
    B  entered values: B=211.398
[64]
    A  entered values: A=39814  fmt yyyy-mm-dd
    B  entered values: B=211.933
[65]
    A  entered values: A=39845  fmt yyyy-mm-dd
    B  entered values: B=212.705
[66]
    A  entered values: A=39873  fmt yyyy-mm-dd
    B  entered values: B=212.495
[67]
    A  entered values: A=39904  fmt yyyy-mm-dd
    B  entered values: B=212.709
[68]
    A  entered values: A=39934  fmt yyyy-mm-dd
    B  entered values: B=213.022
[69]
    A  entered values: A=39965  fmt yyyy-mm-dd
    B  entered values: B=214.79
[70]
    A  entered values: A=39995  fmt yyyy-mm-dd
    B  entered values: B=214.726
[71]
    A  entered values: A=40026  fmt yyyy-mm-dd
    B  entered values: B=215.445
[72]
    A  entered values: A=40057  fmt yyyy-mm-dd
    B  entered values: B=215.861
[73]
    A  entered values: A=40087  fmt yyyy-mm-dd
    B  entered values: B=216.509
[74]
    A  entered values: A=40118  fmt yyyy-mm-dd
    B  entered values: B=217.234
[75]
    A  entered values: A=40148  fmt yyyy-mm-dd
    B  entered values: B=217.347
[76]
    A  entered values: A=40179  fmt yyyy-mm-dd
    B  entered values: B=217.488
[77]
    A  entered values: A=40210  fmt yyyy-mm-dd
    B  entered values: B=217.281
[78]
    A  entered values: A=40238  fmt yyyy-mm-dd
    B  entered values: B=217.353
[79]
    A  entered values: A=40269  fmt yyyy-mm-dd
    B  entered values: B=217.403
[80]
    A  entered values: A=40299  fmt yyyy-mm-dd
    B  entered values: B=217.29
[81]
    A  entered values: A=40330  fmt yyyy-mm-dd
    B  entered values: B=217.199
[82]
    A  entered values: A=40360  fmt yyyy-mm-dd
    B  entered values: B=217.605
[83]
    A  entered values: A=40391  fmt yyyy-mm-dd
    B  entered values: B=217.923
[84]
    A  entered values: A=40422  fmt yyyy-mm-dd
    B  entered values: B=218.275
[85]
    A  entered values: A=40452  fmt yyyy-mm-dd
    B  entered values: B=219.035
[86]
    A  entered values: A=40483  fmt yyyy-mm-dd
    B  entered values: B=219.59
[87]
    A  entered values: A=40513  fmt yyyy-mm-dd
    B  entered values: B=220.472
[88]
    A  entered values: A=40544  fmt yyyy-mm-dd
    B  entered values: B=221.187
[89]
    A  entered values: A=40575  fmt yyyy-mm-dd
    B  entered values: B=221.898
[90]
    A  entered values: A=40603  fmt yyyy-mm-dd
    B  entered values: B=223.046
[91]
    A  entered values: A=40634  fmt yyyy-mm-dd
    B  entered values: B=224.093
[92]
    A  entered values: A=40664  fmt yyyy-mm-dd
    B  entered values: B=224.806
[93]
    A  entered values: A=40695  fmt yyyy-mm-dd
    B  entered values: B=224.806
[94]
    A  entered values: A=40725  fmt yyyy-mm-dd
    B  entered values: B=225.395
[95]
    A  entered values: A=40756  fmt yyyy-mm-dd
    B  entered values: B=226.106
[96]
    A  entered values: A=40787  fmt yyyy-mm-dd
    B  entered values: B=226.597
[97]
    A  entered values: A=40817  fmt yyyy-mm-dd
    B  entered values: B=226.75
[98]
    A  entered values: A=40848  fmt yyyy-mm-dd
    B  entered values: B=227.169
[99]
    A  entered values: A=40878  fmt yyyy-mm-dd
    B  entered values: B=227.223
[100]
    A  entered values: A=40909  fmt yyyy-mm-dd
    B  entered values: B=227.842
[101]
    A  entered values: A=40940  fmt yyyy-mm-dd
    B  entered values: B=228.329
[102]
    A  entered values: A=40969  fmt yyyy-mm-dd
    B  entered values: B=228.807
[103]
    A  entered values: A=41000  fmt yyyy-mm-dd
    B  entered values: B=229.187
[104]
    A  entered values: A=41030  fmt yyyy-mm-dd
    B  entered values: B=228.713
[105]
    A  entered values: A=41061  fmt yyyy-mm-dd
    B  entered values: B=228.524
[106]
    A  entered values: A=41091  fmt yyyy-mm-dd
    B  entered values: B=228.59
[107]
    A  entered values: A=41122  fmt yyyy-mm-dd
    B  entered values: B=229.918
[108]
    A  entered values: A=41153  fmt yyyy-mm-dd
    B  entered values: B=231.015
[109]
    A  entered values: A=41183  fmt yyyy-mm-dd
    B  entered values: B=231.638
[110]
    A  entered values: A=41214  fmt yyyy-mm-dd
    B  entered values: B=231.249
[111]
    A  entered values: A=41244  fmt yyyy-mm-dd
    B  entered values: B=231.221
[112]
    A  entered values: A=41275  fmt yyyy-mm-dd
    B  entered values: B=231.679
[113]
    A  entered values: A=41306  fmt yyyy-mm-dd
    B  entered values: B=232.937
[114]
    A  entered values: A=41334  fmt yyyy-mm-dd
    B  entered values: B=232.282
[115]
    A  entered values: A=41365  fmt yyyy-mm-dd
    B  entered values: B=231.797
[116]
    A  entered values: A=41395  fmt yyyy-mm-dd
    B  entered values: B=231.893
[117]
    A  entered values: A=41426  fmt yyyy-mm-dd
    B  entered values: B=232.445
[118]
    A  entered values: A=41456  fmt yyyy-mm-dd
    B  entered values: B=232.9
[119]
    A  entered values: A=41487  fmt yyyy-mm-dd
    B  entered values: B=233.456
[120]
    A  entered values: A=41518  fmt yyyy-mm-dd
    B  entered values: B=233.544
[121]
    A  entered values: A=41548  fmt yyyy-mm-dd
    B  entered values: B=233.669
[122]
    A  entered values: A=41579  fmt yyyy-mm-dd
    B  entered values: B=234.1
[123]
    A  entered values: A=41609  fmt yyyy-mm-dd
    B  entered values: B=234.719
[124]
    A  entered values: A=41640  fmt yyyy-mm-dd
    B  entered values: B=235.288
[125]
    A  entered values: A=41671  fmt yyyy-mm-dd
    B  entered values: B=235.547
[126]
    A  entered values: A=41699  fmt yyyy-mm-dd
    B  entered values: B=236.028
[127]
    A  entered values: A=41730  fmt yyyy-mm-dd
    B  entered values: B=236.468
[128]
    A  entered values: A=41760  fmt yyyy-mm-dd
    B  entered values: B=236.918
[129]
    A  entered values: A=41791  fmt yyyy-mm-dd
    B  entered values: B=237.231
[130]
    A  entered values: A=41821  fmt yyyy-mm-dd
    B  entered values: B=237.498
[131]
    A  entered values: A=41852  fmt yyyy-mm-dd
    B  entered values: B=237.46
[132]
    A  entered values: A=41883  fmt yyyy-mm-dd
    B  entered values: B=237.477
[133]
    A  entered values: A=41913  fmt yyyy-mm-dd
    B  entered values: B=237.43
[134]
    A  entered values: A=41944  fmt yyyy-mm-dd
    B  entered values: B=236.983
[135]
    A  entered values: A=41974  fmt yyyy-mm-dd
    B  entered values: B=236.252
[136]
    A  entered values: A=42005  fmt yyyy-mm-dd
    B  entered values: B=234.747
[137]
    A  entered values: A=42036  fmt yyyy-mm-dd
    B  entered values: B=235.342
[138]
    A  entered values: A=42064  fmt yyyy-mm-dd
    B  entered values: B=235.976
[139]
    A  entered values: A=42095  fmt yyyy-mm-dd
    B  entered values: B=236.222
[140]
    A  entered values: A=42125  fmt yyyy-mm-dd
    B  entered values: B=237.001
[141]
    A  entered values: A=42156  fmt yyyy-mm-dd
    B  entered values: B=237.657
[142]
    A  entered values: A=42186  fmt yyyy-mm-dd
    B  entered values: B=238.034
[143]
    A  entered values: A=42217  fmt yyyy-mm-dd
    B  entered values: B=238.033
[144]
    A  entered values: A=42248  fmt yyyy-mm-dd
    B  entered values: B=237.498
[145]
    A  entered values: A=42278  fmt yyyy-mm-dd
    B  entered values: B=237.733
[146]
    A  entered values: A=42309  fmt yyyy-mm-dd
    B  entered values: B=238.017
[147]
    A  entered values: A=42339  fmt yyyy-mm-dd
    B  entered values: B=237.761
[148]
    A  entered values: A=42370  fmt yyyy-mm-dd
    B  entered values: B=237.827
[149]
    A  entered values: A=42401  fmt yyyy-mm-dd
    B  entered values: B=237.514
[150]
    A  entered values: A=42430  fmt yyyy-mm-dd
    B  entered values: B=237.99
[151]
    A  entered values: A=42461  fmt yyyy-mm-dd
    B  entered values: B=238.835
[152]
    A  entered values: A=42491  fmt yyyy-mm-dd
    B  entered values: B=239.44
[153]
    A  entered values: A=42522  fmt yyyy-mm-dd
    B  entered values: B=240.144
[154]
    A  entered values: A=42552  fmt yyyy-mm-dd
    B  entered values: B=240.111
[155]
    A  entered values: A=42583  fmt yyyy-mm-dd
    B  entered values: B=240.595
[156]
    A  entered values: A=42614  fmt yyyy-mm-dd
    B  entered values: B=241.068
[157]
    A  entered values: A=42644  fmt yyyy-mm-dd
    B  entered values: B=241.641
[158]
    A  entered values: A=42675  fmt yyyy-mm-dd
    B  entered values: B=241.993
[159]
    A  entered values: A=42705  fmt yyyy-mm-dd
    B  entered values: B=242.712
[160]
    A  entered values: A=42736  fmt yyyy-mm-dd
    B  entered values: B=243.717
[161]
    A  entered values: A=42767  fmt yyyy-mm-dd
    B  entered values: B=244.028
[162]
    A  entered values: A=42795  fmt yyyy-mm-dd
    B  entered values: B=243.721
[163]
    A  entered values: A=42826  fmt yyyy-mm-dd
    B  entered values: B=244.058
[164]
    A  entered values: A=42856  fmt yyyy-mm-dd
    B  entered values: B=243.926
[165]
    A  entered values: A=42887  fmt yyyy-mm-dd
    B  entered values: B=244.179
[166]
    A  entered values: A=42917  fmt yyyy-mm-dd
    B  entered values: B=244.328
[167]
    A  entered values: A=42948  fmt yyyy-mm-dd
    B  entered values: B=245.304
[168]
    A  entered values: A=42979  fmt yyyy-mm-dd
    B  entered values: B=246.445
[169]
    A  entered values: A=43009  fmt yyyy-mm-dd
    B  entered values: B=246.57
[170]
    A  entered values: A=43040  fmt yyyy-mm-dd
    B  entered values: B=247.333
[171]
    A  entered values: A=43070  fmt yyyy-mm-dd
    B  entered values: B=247.847
[172]
    A  entered values: A=43101  fmt yyyy-mm-dd
    B  entered values: B=248.816
[173]
    A  entered values: A=43132  fmt yyyy-mm-dd
    B  entered values: B=249.475
[174]
    A  entered values: A=43160  fmt yyyy-mm-dd
    B  entered values: B=249.413
[175]
    A  entered values: A=43191  fmt yyyy-mm-dd
    B  entered values: B=249.957
[176]
    A  entered values: A=43221  fmt yyyy-mm-dd
    B  entered values: B=250.64
[177]
    A  entered values: A=43252  fmt yyyy-mm-dd
    B  entered values: B=251.176
[178]
    A  entered values: A=43282  fmt yyyy-mm-dd
    B  entered values: B=251.482
[179]
    A  entered values: A=43313  fmt yyyy-mm-dd
    B  entered values: B=251.905
[180]
    A  entered values: A=43344  fmt yyyy-mm-dd
    B  entered values: B=252.261
[181]
    A  entered values: A=43374  fmt yyyy-mm-dd
    B  entered values: B=252.777
[182]
    A  entered values: A=43405  fmt yyyy-mm-dd
    B  entered values: B=252.662
[183]
    A  entered values: A=43435  fmt yyyy-mm-dd
    B  entered values: B=252.653
[184]
    A  entered values: A=43466  fmt yyyy-mm-dd
    B  entered values: B=252.55
[185]
    A  entered values: A=43497  fmt yyyy-mm-dd
    B  entered values: B=253.181
[186]
    A  entered values: A=43525  fmt yyyy-mm-dd
    B  entered values: B=254.095
[187]
    A  entered values: A=43556  fmt yyyy-mm-dd
    B  entered values: B=254.943
[188]
    A  entered values: A=43586  fmt yyyy-mm-dd
    B  entered values: B=255.167
[189]
    A  entered values: A=43617  fmt yyyy-mm-dd
    B  entered values: B=255.402
[190]
    A  entered values: A=43647  fmt yyyy-mm-dd
    B  entered values: B=256.087
[191]
    A  entered values: A=43678  fmt yyyy-mm-dd
    B  entered values: B=256.294
[192]
    A  entered values: A=43709  fmt yyyy-mm-dd
    B  entered values: B=256.593
[193]
    A  entered values: A=43739  fmt yyyy-mm-dd
    B  entered values: B=257.229
[194]
    A  entered values: A=43770  fmt yyyy-mm-dd
    B  entered values: B=257.824
[195]
    A  entered values: A=43800  fmt yyyy-mm-dd
    B  entered values: B=258.444
[196]
    A  entered values: A=43831  fmt yyyy-mm-dd
    B  entered values: B=258.82
[197]
    A  entered values: A=43862  fmt yyyy-mm-dd
    B  entered values: B=259.05
[198]
    A  entered values: A=43891  fmt yyyy-mm-dd
    B  entered values: B=257.953
[199]
    A  entered values: A=43922  fmt yyyy-mm-dd
    B  entered values: B=255.902
[200]
    A  entered values: A=43952  fmt yyyy-mm-dd
    B  entered values: B=255.768
[201]
    A  entered values: A=43983  fmt yyyy-mm-dd
    B  entered values: B=257.214
[202]
    A  entered values: A=44013  fmt yyyy-mm-dd
    B  entered values: B=258.723
[203]
    A  entered values: A=44044  fmt yyyy-mm-dd
    B  entered values: B=259.681
[204]
    A  entered values: A=44075  fmt yyyy-mm-dd
    B  entered values: B=260.19
[205]
    A  entered values: A=44105  fmt yyyy-mm-dd
    B  entered values: B=260.352
[206]
    A  entered values: A=44136  fmt yyyy-mm-dd
    B  entered values: B=260.721
[207]
    A  entered values: A=44166  fmt yyyy-mm-dd
    B  entered values: B=261.564
[208]
    A  entered values: A=44197  fmt yyyy-mm-dd
    B  entered values: B=262.2
[209]
    A  entered values: A=44228  fmt yyyy-mm-dd
    B  entered values: B=263.346
[210]
    A  entered values: A=44256  fmt yyyy-mm-dd
    B  entered values: B=265.028
[211]
    A  entered values: A=44287  fmt yyyy-mm-dd
    B  entered values: B=266.727
[212]
    A  entered values: A=44317  fmt yyyy-mm-dd
    B  entered values: B=268.599
[213]
    A  entered values: A=44348  fmt yyyy-mm-dd
    B  entered values: B=270.955
[214]
    A  entered values: A=44378  fmt yyyy-mm-dd
    B  entered values: B=272.184
[215]
    A  entered values: A=44409  fmt yyyy-mm-dd
    B  entered values: B=273.092
[216]
    A  entered values: A=44440  fmt yyyy-mm-dd
    B  entered values: B=274.214
[217]
    A  entered values: A=44470  fmt yyyy-mm-dd
    B  entered values: B=276.59
[218]
    A  entered values: A=44501  fmt yyyy-mm-dd
    B  entered values: B=278.524
[219]
    A  entered values: A=44531  fmt yyyy-mm-dd
    B  entered values: B=280.126
[220]
    A  entered values: A=44562  fmt yyyy-mm-dd
    B  entered values: B=282.39
[221]
    A  entered values: A=44593  fmt yyyy-mm-dd
    B  entered values: B=284.535
[222]
    A  entered values: A=44621  fmt yyyy-mm-dd
    B  entered values: B=287.553
[223]
    A  entered values: A=44652  fmt yyyy-mm-dd
    B  entered values: B=288.764
[224]
    A  entered values: A=44682  fmt yyyy-mm-dd
    B  entered values: B=291.359
[225]
    A  entered values: A=44713  fmt yyyy-mm-dd
    B  entered values: B=294.996
[226]
    A  entered values: A=44743  fmt yyyy-mm-dd
    B  entered values: B=294.977
[227]
    A  entered values: A=44774  fmt yyyy-mm-dd
    B  entered values: B=295.209
[228]
    A  entered values: A=44805  fmt yyyy-mm-dd
    B  entered values: B=296.341
[229]
    A  entered values: A=44835  fmt yyyy-mm-dd
    B  entered values: B=297.863
[230]
    A  entered values: A=44866  fmt yyyy-mm-dd
    B  entered values: B=298.648
[231]
    A  entered values: A=44896  fmt yyyy-mm-dd
    B  entered values: B=298.812
[232]
    A  entered values: A=44927  fmt yyyy-mm-dd
    B  entered values: B=300.356
[233]
    A  entered values: A=44958  fmt yyyy-mm-dd
    B  entered values: B=301.509
[234]
    A  entered values: A=44986  fmt yyyy-mm-dd
    B  entered values: B=301.744
[235]
    A  entered values: A=45017  fmt yyyy-mm-dd
    B  entered values: B=303.032
[236]
    A  entered values: A=45047  fmt yyyy-mm-dd
    B  entered values: B=303.365
[237]
    A  entered values: A=45078  fmt yyyy-mm-dd
    B  entered values: B=304.003
[238]
    A  entered values: A=45108  fmt yyyy-mm-dd
    B  entered values: B=304.628
[239]
    A  entered values: A=45139  fmt yyyy-mm-dd
    B  entered values: B=306.187
[240]
    A  entered values: A=45170  fmt yyyy-mm-dd
    B  entered values: B=307.288
[241]
    A  entered values: A=45200  fmt yyyy-mm-dd
    B  entered values: B=307.531
[242]
    A  entered values: A=45231  fmt yyyy-mm-dd
    B  entered values: B=308.024
[243]
    A  entered values: A=45261  fmt yyyy-mm-dd
    B  entered values: B=308.742
[244]
    A  entered values: A=45292  fmt yyyy-mm-dd
    B  entered values: B=309.685
[245]
    A  entered values: A=45323  fmt yyyy-mm-dd
    B  entered values: B=311.054
[246]
    A  entered values: A=45352  fmt yyyy-mm-dd
    B  entered values: B=312.23
[247]
    A  entered values: A=45383  fmt yyyy-mm-dd
    B  entered values: B=313.207
[248]
    A  entered values: A=45413  fmt yyyy-mm-dd
    B  entered values: B=313.225
[249]
    A  entered values: A=45444  fmt yyyy-mm-dd
    B  entered values: B=313.049
```
