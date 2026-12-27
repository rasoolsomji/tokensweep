# Uncertainty

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="INSTRUCTIONS:" [note] | B="0. This is optional" [note] | C="1. Fill columns I to K of 'Main CEA'" [note] | E="2. Run script" [note] | F="3. Look at '[impact]/$1000' results" [note]
[2] A="INSTRUCTIONS:"
[4] A="INPUTS Headings:" | C="R1: Number reached per year, at scale, assume success, ignore counterfactuals" | D="R1: Impact per year, at scale, assume success, ignore counterfactuals" | E="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)" | G="← Note you can edit anything in this box if you want to model something different. By default this set to model only the first interm cost-effectiveness result."
    B  =Transpose('Main CEA'!A87:A90)   <- as written in B4
        values: B=R1: Cost per year, at scale, assume succ…
[5] A="Numbers:" | G="← These cells need to pull data from column K of the main tab"
    B  =Transpose('Main CEA'!K87:K90)   <- as written in B5  fmt [$$]#,##0
        values: B=#REF!
    C:E  entered values: C=#REF!, D=#REF!, E=#REF!  fmt #,##0
[6] A="Units:" | C="people/year" | D="Consumption doublings/year" | E="Consumption doublings/$1000"
    B  =Transpose('Main CEA'!C87:C90)   <- as written in B6
        values: B=$/year
[8] A="RESULTS"
[9] A="Mean"
    B:F  =IFERROR(AVERAGE(B15:B1014),"")   <- as written in B9  fmt [$$]#,##0
        values: B=, C=, D=, E=, F=
[10] A="Standard deviation"
    B:F  =IFERROR(stdev(B15:B1014),"")   <- as written in B10  fmt [$$]#,##0
        values: B=, C=, D=, E=, F=
[11] A="Credible interval upper"
    B:F  =IFERROR(percentile(B$15:B$1014, 0.95),"")   <- as written in B11  fmt [$$]#,##0
        values: B=, C=, D=, E=, F=
[12] A="Credible interval lower"
    B:F  =IFERROR(percentile(B$15:B$1014, 0.05),"")   <- as written in B12  fmt [$$]#,##0
        values: B=, C=, D=, E=, F=
[14] A="CALCULATIONS"
[15]
    A  entered values: A=1
[16]
    A  entered values: A=2
[17]
    A  entered values: A=3
[18]
    A  entered values: A=4
[19]
    A  entered values: A=5
[20]
    A  entered values: A=6
[21]
    A  entered values: A=7
[22]
    A  entered values: A=8
[23]
    A  entered values: A=9
[24]
    A  entered values: A=10
[25]
    A  entered values: A=11
[26]
    A  entered values: A=12
[27]
    A  entered values: A=13
[28]
    A  entered values: A=14
[29]
    A  entered values: A=15
[30]
    A  entered values: A=16
[31]
    A  entered values: A=17
[32]
    A  entered values: A=18
[33]
    A  entered values: A=19
[34]
    A  entered values: A=20
[35]
    A  entered values: A=21
[36]
    A  entered values: A=22
[37]
    A  entered values: A=23
[38]
    A  entered values: A=24
[39]
    A  entered values: A=25
[40]
    A  entered values: A=26
[41]
    A  entered values: A=27
[42]
    A  entered values: A=28
[43]
    A  entered values: A=29
[44]
    A  entered values: A=30
[45]
    A  entered values: A=31
[46]
    A  entered values: A=32
[47]
    A  entered values: A=33
[48]
    A  entered values: A=34
[49]
    A  entered values: A=35
[50]
    A  entered values: A=36
[51]
    A  entered values: A=37
[52]
    A  entered values: A=38
[53]
    A  entered values: A=39
[54]
    A  entered values: A=40
[55]
    A  entered values: A=41
[56]
    A  entered values: A=42
[57]
    A  entered values: A=43
[58]
    A  entered values: A=44
[59]
    A  entered values: A=45
[60]
    A  entered values: A=46
[61]
    A  entered values: A=47
[62]
    A  entered values: A=48
[63]
    A  entered values: A=49
[64]
    A  entered values: A=50
[65]
    A  entered values: A=51
[66]
    A  entered values: A=52
[67]
    A  entered values: A=53
[68]
    A  entered values: A=54
[69]
    A  entered values: A=55
[70]
    A  entered values: A=56
[71]
    A  entered values: A=57
[72]
    A  entered values: A=58
[73]
    A  entered values: A=59
[74]
    A  entered values: A=60
[75]
    A  entered values: A=61
[76]
    A  entered values: A=62
[77]
    A  entered values: A=63
[78]
    A  entered values: A=64
[79]
    A  entered values: A=65
[80]
    A  entered values: A=66
[81]
    A  entered values: A=67
[82]
    A  entered values: A=68
[83]
    A  entered values: A=69
[84]
    A  entered values: A=70
[85]
    A  entered values: A=71
[86]
    A  entered values: A=72
[87]
    A  entered values: A=73
[88]
    A  entered values: A=74
[89]
    A  entered values: A=75
[90]
    A  entered values: A=76
[91]
    A  entered values: A=77
[92]
    A  entered values: A=78
[93]
    A  entered values: A=79
[94]
    A  entered values: A=80
[95]
    A  entered values: A=81
[96]
    A  entered values: A=82
[97]
    A  entered values: A=83
[98]
    A  entered values: A=84
[99]
    A  entered values: A=85
[100]
    A  entered values: A=86
[101]
    A  entered values: A=87
[102]
    A  entered values: A=88
[103]
    A  entered values: A=89
[104]
    A  entered values: A=90
[105]
    A  entered values: A=91
[106]
    A  entered values: A=92
[107]
    A  entered values: A=93
[108]
    A  entered values: A=94
[109]
    A  entered values: A=95
[110]
    A  entered values: A=96
[111]
    A  entered values: A=97
[112]
    A  entered values: A=98
[113]
    A  entered values: A=99
[114]
    A  entered values: A=100
[115]
    A  entered values: A=101
[116]
    A  entered values: A=102
[117]
    A  entered values: A=103
[118]
    A  entered values: A=104
[119]
    A  entered values: A=105
[120]
    A  entered values: A=106
[121]
    A  entered values: A=107
[122]
    A  entered values: A=108
[123]
    A  entered values: A=109
[124]
    A  entered values: A=110
[125]
    A  entered values: A=111
[126]
    A  entered values: A=112
[127]
    A  entered values: A=113
[128]
    A  entered values: A=114
[129]
    A  entered values: A=115
[130]
    A  entered values: A=116
[131]
    A  entered values: A=117
[132]
    A  entered values: A=118
[133]
    A  entered values: A=119
[134]
    A  entered values: A=120
[135]
    A  entered values: A=121
[136]
    A  entered values: A=122
[137]
    A  entered values: A=123
[138]
    A  entered values: A=124
[139]
    A  entered values: A=125
[140]
    A  entered values: A=126
[141]
    A  entered values: A=127
[142]
    A  entered values: A=128
[143]
    A  entered values: A=129
[144]
    A  entered values: A=130
[145]
    A  entered values: A=131
[146]
    A  entered values: A=132
[147]
    A  entered values: A=133
[148]
    A  entered values: A=134
[149]
    A  entered values: A=135
[150]
    A  entered values: A=136
[151]
    A  entered values: A=137
[152]
    A  entered values: A=138
[153]
    A  entered values: A=139
[154]
    A  entered values: A=140
[155]
    A  entered values: A=141
[156]
    A  entered values: A=142
[157]
    A  entered values: A=143
[158]
    A  entered values: A=144
[159]
    A  entered values: A=145
[160]
    A  entered values: A=146
[161]
    A  entered values: A=147
[162]
    A  entered values: A=148
[163]
    A  entered values: A=149
[164]
    A  entered values: A=150
[165]
    A  entered values: A=151
[166]
    A  entered values: A=152
[167]
    A  entered values: A=153
[168]
    A  entered values: A=154
[169]
    A  entered values: A=155
[170]
    A  entered values: A=156
[171]
    A  entered values: A=157
[172]
    A  entered values: A=158
[173]
    A  entered values: A=159
[174]
    A  entered values: A=160
[175]
    A  entered values: A=161
[176]
    A  entered values: A=162
[177]
    A  entered values: A=163
[178]
    A  entered values: A=164
[179]
    A  entered values: A=165
[180]
    A  entered values: A=166
[181]
    A  entered values: A=167
[182]
    A  entered values: A=168
[183]
    A  entered values: A=169
[184]
    A  entered values: A=170
[185]
    A  entered values: A=171
[186]
    A  entered values: A=172
[187]
    A  entered values: A=173
[188]
    A  entered values: A=174
[189]
    A  entered values: A=175
[190]
    A  entered values: A=176
[191]
    A  entered values: A=177
[192]
    A  entered values: A=178
[193]
    A  entered values: A=179
[194]
    A  entered values: A=180
[195]
    A  entered values: A=181
[196]
    A  entered values: A=182
[197]
    A  entered values: A=183
[198]
    A  entered values: A=184
[199]
    A  entered values: A=185
[200]
    A  entered values: A=186
[201]
    A  entered values: A=187
[202]
    A  entered values: A=188
[203]
    A  entered values: A=189
[204]
    A  entered values: A=190
[205]
    A  entered values: A=191
[206]
    A  entered values: A=192
[207]
    A  entered values: A=193
[208]
    A  entered values: A=194
[209]
    A  entered values: A=195
[210]
    A  entered values: A=196
[211]
    A  entered values: A=197
[212]
    A  entered values: A=198
[213]
    A  entered values: A=199
[214]
    A  entered values: A=200
[215]
    A  entered values: A=201
[216]
    A  entered values: A=202
[217]
    A  entered values: A=203
[218]
    A  entered values: A=204
[219]
    A  entered values: A=205
[220]
    A  entered values: A=206
[221]
    A  entered values: A=207
[222]
    A  entered values: A=208
[223]
    A  entered values: A=209
[224]
    A  entered values: A=210
[225]
    A  entered values: A=211
[226]
    A  entered values: A=212
[227]
    A  entered values: A=213
[228]
    A  entered values: A=214
[229]
    A  entered values: A=215
[230]
    A  entered values: A=216
[231]
    A  entered values: A=217
[232]
    A  entered values: A=218
[233]
    A  entered values: A=219
[234]
    A  entered values: A=220
[235]
    A  entered values: A=221
[236]
    A  entered values: A=222
[237]
    A  entered values: A=223
[238]
    A  entered values: A=224
[239]
    A  entered values: A=225
[240]
    A  entered values: A=226
[241]
    A  entered values: A=227
[242]
    A  entered values: A=228
[243]
    A  entered values: A=229
[244]
    A  entered values: A=230
[245]
    A  entered values: A=231
[246]
    A  entered values: A=232
[247]
    A  entered values: A=233
[248]
    A  entered values: A=234
[249]
    A  entered values: A=235
[250]
    A  entered values: A=236
[251]
    A  entered values: A=237
[252]
    A  entered values: A=238
[253]
    A  entered values: A=239
[254]
    A  entered values: A=240
[255]
    A  entered values: A=241
[256]
    A  entered values: A=242
[257]
    A  entered values: A=243
[258]
    A  entered values: A=244
[259]
    A  entered values: A=245
[260]
    A  entered values: A=246
[261]
    A  entered values: A=247
[262]
    A  entered values: A=248
[263]
    A  entered values: A=249
[264]
    A  entered values: A=250
[265]
    A  entered values: A=251
[266]
    A  entered values: A=252
[267]
    A  entered values: A=253
[268]
    A  entered values: A=254
[269]
    A  entered values: A=255
[270]
    A  entered values: A=256
[271]
    A  entered values: A=257
[272]
    A  entered values: A=258
[273]
    A  entered values: A=259
[274]
    A  entered values: A=260
[275]
    A  entered values: A=261
[276]
    A  entered values: A=262
[277]
    A  entered values: A=263
[278]
    A  entered values: A=264
[279]
    A  entered values: A=265
[280]
    A  entered values: A=266
[281]
    A  entered values: A=267
[282]
    A  entered values: A=268
[283]
    A  entered values: A=269
[284]
    A  entered values: A=270
[285]
    A  entered values: A=271
[286]
    A  entered values: A=272
[287]
    A  entered values: A=273
[288]
    A  entered values: A=274
[289]
    A  entered values: A=275
[290]
    A  entered values: A=276
[291]
    A  entered values: A=277
[292]
    A  entered values: A=278
[293]
    A  entered values: A=279
[294]
    A  entered values: A=280
[295]
    A  entered values: A=281
[296]
    A  entered values: A=282
[297]
    A  entered values: A=283
[298]
    A  entered values: A=284
[299]
    A  entered values: A=285
[300]
    A  entered values: A=286
[301]
    A  entered values: A=287
[302]
    A  entered values: A=288
[303]
    A  entered values: A=289
[304]
    A  entered values: A=290
[305]
    A  entered values: A=291
[306]
    A  entered values: A=292
[307]
    A  entered values: A=293
[308]
    A  entered values: A=294
[309]
    A  entered values: A=295
[310]
    A  entered values: A=296
[311]
    A  entered values: A=297
[312]
    A  entered values: A=298
[313]
    A  entered values: A=299
[314]
    A  entered values: A=300
[315]
    A  entered values: A=301
[316]
    A  entered values: A=302
[317]
    A  entered values: A=303
[318]
    A  entered values: A=304
[319]
    A  entered values: A=305
[320]
    A  entered values: A=306
[321]
    A  entered values: A=307
[322]
    A  entered values: A=308
[323]
    A  entered values: A=309
[324]
    A  entered values: A=310
[325]
    A  entered values: A=311
[326]
    A  entered values: A=312
[327]
    A  entered values: A=313
[328]
    A  entered values: A=314
[329]
    A  entered values: A=315
[330]
    A  entered values: A=316
[331]
    A  entered values: A=317
[332]
    A  entered values: A=318
[333]
    A  entered values: A=319
[334]
    A  entered values: A=320
[335]
    A  entered values: A=321
[336]
    A  entered values: A=322
[337]
    A  entered values: A=323
[338]
    A  entered values: A=324
[339]
    A  entered values: A=325
[340]
    A  entered values: A=326
[341]
    A  entered values: A=327
[342]
    A  entered values: A=328
[343]
    A  entered values: A=329
[344]
    A  entered values: A=330
[345]
    A  entered values: A=331
[346]
    A  entered values: A=332
[347]
    A  entered values: A=333
[348]
    A  entered values: A=334
[349]
    A  entered values: A=335
[350]
    A  entered values: A=336
[351]
    A  entered values: A=337
[352]
    A  entered values: A=338
[353]
    A  entered values: A=339
[354]
    A  entered values: A=340
[355]
    A  entered values: A=341
[356]
    A  entered values: A=342
[357]
    A  entered values: A=343
[358]
    A  entered values: A=344
[359]
    A  entered values: A=345
[360]
    A  entered values: A=346
[361]
    A  entered values: A=347
[362]
    A  entered values: A=348
[363]
    A  entered values: A=349
[364]
    A  entered values: A=350
[365]
    A  entered values: A=351
[366]
    A  entered values: A=352
[367]
    A  entered values: A=353
[368]
    A  entered values: A=354
[369]
    A  entered values: A=355
[370]
    A  entered values: A=356
[371]
    A  entered values: A=357
[372]
    A  entered values: A=358
[373]
    A  entered values: A=359
[374]
    A  entered values: A=360
[375]
    A  entered values: A=361
[376]
    A  entered values: A=362
[377]
    A  entered values: A=363
[378]
    A  entered values: A=364
[379]
    A  entered values: A=365
[380]
    A  entered values: A=366
[381]
    A  entered values: A=367
[382]
    A  entered values: A=368
[383]
    A  entered values: A=369
[384]
    A  entered values: A=370
[385]
    A  entered values: A=371
[386]
    A  entered values: A=372
[387]
    A  entered values: A=373
[388]
    A  entered values: A=374
[389]
    A  entered values: A=375
[390]
    A  entered values: A=376
[391]
    A  entered values: A=377
[392]
    A  entered values: A=378
[393]
    A  entered values: A=379
[394]
    A  entered values: A=380
[395]
    A  entered values: A=381
[396]
    A  entered values: A=382
[397]
    A  entered values: A=383
[398]
    A  entered values: A=384
[399]
    A  entered values: A=385
[400]
    A  entered values: A=386
[401]
    A  entered values: A=387
[402]
    A  entered values: A=388
[403]
    A  entered values: A=389
[404]
    A  entered values: A=390
[405]
    A  entered values: A=391
[406]
    A  entered values: A=392
[407]
    A  entered values: A=393
[408]
    A  entered values: A=394
[409]
    A  entered values: A=395
[410]
    A  entered values: A=396
[411]
    A  entered values: A=397
[412]
    A  entered values: A=398
[413]
    A  entered values: A=399
[414]
    A  entered values: A=400
[415]
    A  entered values: A=401
[416]
    A  entered values: A=402
[417]
    A  entered values: A=403
[418]
    A  entered values: A=404
[419]
    A  entered values: A=405
[420]
    A  entered values: A=406
[421]
    A  entered values: A=407
[422]
    A  entered values: A=408
[423]
    A  entered values: A=409
[424]
    A  entered values: A=410
[425]
    A  entered values: A=411
[426]
    A  entered values: A=412
[427]
    A  entered values: A=413
[428]
    A  entered values: A=414
[429]
    A  entered values: A=415
[430]
    A  entered values: A=416
[431]
    A  entered values: A=417
[432]
    A  entered values: A=418
[433]
    A  entered values: A=419
[434]
    A  entered values: A=420
[435]
    A  entered values: A=421
[436]
    A  entered values: A=422
[437]
    A  entered values: A=423
[438]
    A  entered values: A=424
[439]
    A  entered values: A=425
[440]
    A  entered values: A=426
[441]
    A  entered values: A=427
[442]
    A  entered values: A=428
[443]
    A  entered values: A=429
[444]
    A  entered values: A=430
[445]
    A  entered values: A=431
[446]
    A  entered values: A=432
[447]
    A  entered values: A=433
[448]
    A  entered values: A=434
[449]
    A  entered values: A=435
[450]
    A  entered values: A=436
[451]
    A  entered values: A=437
[452]
    A  entered values: A=438
[453]
    A  entered values: A=439
[454]
    A  entered values: A=440
[455]
    A  entered values: A=441
[456]
    A  entered values: A=442
[457]
    A  entered values: A=443
[458]
    A  entered values: A=444
[459]
    A  entered values: A=445
[460]
    A  entered values: A=446
[461]
    A  entered values: A=447
[462]
    A  entered values: A=448
[463]
    A  entered values: A=449
[464]
    A  entered values: A=450
[465]
    A  entered values: A=451
[466]
    A  entered values: A=452
[467]
    A  entered values: A=453
[468]
    A  entered values: A=454
[469]
    A  entered values: A=455
[470]
    A  entered values: A=456
[471]
    A  entered values: A=457
[472]
    A  entered values: A=458
[473]
    A  entered values: A=459
[474]
    A  entered values: A=460
[475]
    A  entered values: A=461
[476]
    A  entered values: A=462
[477]
    A  entered values: A=463
[478]
    A  entered values: A=464
[479]
    A  entered values: A=465
[480]
    A  entered values: A=466
[481]
    A  entered values: A=467
[482]
    A  entered values: A=468
[483]
    A  entered values: A=469
[484]
    A  entered values: A=470
[485]
    A  entered values: A=471
[486]
    A  entered values: A=472
[487]
    A  entered values: A=473
[488]
    A  entered values: A=474
[489]
    A  entered values: A=475
[490]
    A  entered values: A=476
[491]
    A  entered values: A=477
[492]
    A  entered values: A=478
[493]
    A  entered values: A=479
[494]
    A  entered values: A=480
[495]
    A  entered values: A=481
[496]
    A  entered values: A=482
[497]
    A  entered values: A=483
[498]
    A  entered values: A=484
[499]
    A  entered values: A=485
[500]
    A  entered values: A=486
[501]
    A  entered values: A=487
[502]
    A  entered values: A=488
[503]
    A  entered values: A=489
[504]
    A  entered values: A=490
[505]
    A  entered values: A=491
[506]
    A  entered values: A=492
[507]
    A  entered values: A=493
[508]
    A  entered values: A=494
[509]
    A  entered values: A=495
[510]
    A  entered values: A=496
[511]
    A  entered values: A=497
[512]
    A  entered values: A=498
[513]
    A  entered values: A=499
[514]
    A  entered values: A=500
[515]
    A  entered values: A=501
[516]
    A  entered values: A=502
[517]
    A  entered values: A=503
[518]
    A  entered values: A=504
[519]
    A  entered values: A=505
[520]
    A  entered values: A=506
[521]
    A  entered values: A=507
[522]
    A  entered values: A=508
[523]
    A  entered values: A=509
[524]
    A  entered values: A=510
[525]
    A  entered values: A=511
[526]
    A  entered values: A=512
[527]
    A  entered values: A=513
[528]
    A  entered values: A=514
[529]
    A  entered values: A=515
[530]
    A  entered values: A=516
[531]
    A  entered values: A=517
[532]
    A  entered values: A=518
[533]
    A  entered values: A=519
[534]
    A  entered values: A=520
[535]
    A  entered values: A=521
[536]
    A  entered values: A=522
[537]
    A  entered values: A=523
[538]
    A  entered values: A=524
[539]
    A  entered values: A=525
[540]
    A  entered values: A=526
[541]
    A  entered values: A=527
[542]
    A  entered values: A=528
[543]
    A  entered values: A=529
[544]
    A  entered values: A=530
[545]
    A  entered values: A=531
[546]
    A  entered values: A=532
[547]
    A  entered values: A=533
[548]
    A  entered values: A=534
[549]
    A  entered values: A=535
[550]
    A  entered values: A=536
[551]
    A  entered values: A=537
[552]
    A  entered values: A=538
[553]
    A  entered values: A=539
[554]
    A  entered values: A=540
[555]
    A  entered values: A=541
[556]
    A  entered values: A=542
[557]
    A  entered values: A=543
[558]
    A  entered values: A=544
[559]
    A  entered values: A=545
[560]
    A  entered values: A=546
[561]
    A  entered values: A=547
[562]
    A  entered values: A=548
[563]
    A  entered values: A=549
[564]
    A  entered values: A=550
[565]
    A  entered values: A=551
[566]
    A  entered values: A=552
[567]
    A  entered values: A=553
[568]
    A  entered values: A=554
[569]
    A  entered values: A=555
[570]
    A  entered values: A=556
[571]
    A  entered values: A=557
[572]
    A  entered values: A=558
[573]
    A  entered values: A=559
[574]
    A  entered values: A=560
[575]
    A  entered values: A=561
[576]
    A  entered values: A=562
[577]
    A  entered values: A=563
[578]
    A  entered values: A=564
[579]
    A  entered values: A=565
[580]
    A  entered values: A=566
[581]
    A  entered values: A=567
[582]
    A  entered values: A=568
[583]
    A  entered values: A=569
[584]
    A  entered values: A=570
[585]
    A  entered values: A=571
[586]
    A  entered values: A=572
[587]
    A  entered values: A=573
[588]
    A  entered values: A=574
[589]
    A  entered values: A=575
[590]
    A  entered values: A=576
[591]
    A  entered values: A=577
[592]
    A  entered values: A=578
[593]
    A  entered values: A=579
[594]
    A  entered values: A=580
[595]
    A  entered values: A=581
[596]
    A  entered values: A=582
[597]
    A  entered values: A=583
[598]
    A  entered values: A=584
[599]
    A  entered values: A=585
[600]
    A  entered values: A=586
[601]
    A  entered values: A=587
[602]
    A  entered values: A=588
[603]
    A  entered values: A=589
[604]
    A  entered values: A=590
[605]
    A  entered values: A=591
[606]
    A  entered values: A=592
[607]
    A  entered values: A=593
[608]
    A  entered values: A=594
[609]
    A  entered values: A=595
[610]
    A  entered values: A=596
[611]
    A  entered values: A=597
[612]
    A  entered values: A=598
[613]
    A  entered values: A=599
[614]
    A  entered values: A=600
[615]
    A  entered values: A=601
[616]
    A  entered values: A=602
[617]
    A  entered values: A=603
[618]
    A  entered values: A=604
[619]
    A  entered values: A=605
[620]
    A  entered values: A=606
[621]
    A  entered values: A=607
[622]
    A  entered values: A=608
[623]
    A  entered values: A=609
[624]
    A  entered values: A=610
[625]
    A  entered values: A=611
[626]
    A  entered values: A=612
[627]
    A  entered values: A=613
[628]
    A  entered values: A=614
[629]
    A  entered values: A=615
[630]
    A  entered values: A=616
[631]
    A  entered values: A=617
[632]
    A  entered values: A=618
[633]
    A  entered values: A=619
[634]
    A  entered values: A=620
[635]
    A  entered values: A=621
[636]
    A  entered values: A=622
[637]
    A  entered values: A=623
[638]
    A  entered values: A=624
[639]
    A  entered values: A=625
[640]
    A  entered values: A=626
[641]
    A  entered values: A=627
[642]
    A  entered values: A=628
[643]
    A  entered values: A=629
[644]
    A  entered values: A=630
[645]
    A  entered values: A=631
[646]
    A  entered values: A=632
[647]
    A  entered values: A=633
[648]
    A  entered values: A=634
[649]
    A  entered values: A=635
[650]
    A  entered values: A=636
[651]
    A  entered values: A=637
[652]
    A  entered values: A=638
[653]
    A  entered values: A=639
[654]
    A  entered values: A=640
[655]
    A  entered values: A=641
[656]
    A  entered values: A=642
[657]
    A  entered values: A=643
[658]
    A  entered values: A=644
[659]
    A  entered values: A=645
[660]
    A  entered values: A=646
[661]
    A  entered values: A=647
[662]
    A  entered values: A=648
[663]
    A  entered values: A=649
[664]
    A  entered values: A=650
[665]
    A  entered values: A=651
[666]
    A  entered values: A=652
[667]
    A  entered values: A=653
[668]
    A  entered values: A=654
[669]
    A  entered values: A=655
[670]
    A  entered values: A=656
[671]
    A  entered values: A=657
[672]
    A  entered values: A=658
[673]
    A  entered values: A=659
[674]
    A  entered values: A=660
[675]
    A  entered values: A=661
[676]
    A  entered values: A=662
[677]
    A  entered values: A=663
[678]
    A  entered values: A=664
[679]
    A  entered values: A=665
[680]
    A  entered values: A=666
[681]
    A  entered values: A=667
[682]
    A  entered values: A=668
[683]
    A  entered values: A=669
[684]
    A  entered values: A=670
[685]
    A  entered values: A=671
[686]
    A  entered values: A=672
[687]
    A  entered values: A=673
[688]
    A  entered values: A=674
[689]
    A  entered values: A=675
[690]
    A  entered values: A=676
[691]
    A  entered values: A=677
[692]
    A  entered values: A=678
[693]
    A  entered values: A=679
[694]
    A  entered values: A=680
[695]
    A  entered values: A=681
[696]
    A  entered values: A=682
[697]
    A  entered values: A=683
[698]
    A  entered values: A=684
[699]
    A  entered values: A=685
[700]
    A  entered values: A=686
[701]
    A  entered values: A=687
[702]
    A  entered values: A=688
[703]
    A  entered values: A=689
[704]
    A  entered values: A=690
[705]
    A  entered values: A=691
[706]
    A  entered values: A=692
[707]
    A  entered values: A=693
[708]
    A  entered values: A=694
[709]
    A  entered values: A=695
[710]
    A  entered values: A=696
[711]
    A  entered values: A=697
[712]
    A  entered values: A=698
[713]
    A  entered values: A=699
[714]
    A  entered values: A=700
[715]
    A  entered values: A=701
[716]
    A  entered values: A=702
[717]
    A  entered values: A=703
[718]
    A  entered values: A=704
[719]
    A  entered values: A=705
[720]
    A  entered values: A=706
[721]
    A  entered values: A=707
[722]
    A  entered values: A=708
[723]
    A  entered values: A=709
[724]
    A  entered values: A=710
[725]
    A  entered values: A=711
[726]
    A  entered values: A=712
[727]
    A  entered values: A=713
[728]
    A  entered values: A=714
[729]
    A  entered values: A=715
[730]
    A  entered values: A=716
[731]
    A  entered values: A=717
[732]
    A  entered values: A=718
[733]
    A  entered values: A=719
[734]
    A  entered values: A=720
[735]
    A  entered values: A=721
[736]
    A  entered values: A=722
[737]
    A  entered values: A=723
[738]
    A  entered values: A=724
[739]
    A  entered values: A=725
[740]
    A  entered values: A=726
[741]
    A  entered values: A=727
[742]
    A  entered values: A=728
[743]
    A  entered values: A=729
[744]
    A  entered values: A=730
[745]
    A  entered values: A=731
[746]
    A  entered values: A=732
[747]
    A  entered values: A=733
[748]
    A  entered values: A=734
[749]
    A  entered values: A=735
[750]
    A  entered values: A=736
[751]
    A  entered values: A=737
[752]
    A  entered values: A=738
[753]
    A  entered values: A=739
[754]
    A  entered values: A=740
[755]
    A  entered values: A=741
[756]
    A  entered values: A=742
[757]
    A  entered values: A=743
[758]
    A  entered values: A=744
[759]
    A  entered values: A=745
[760]
    A  entered values: A=746
[761]
    A  entered values: A=747
[762]
    A  entered values: A=748
[763]
    A  entered values: A=749
[764]
    A  entered values: A=750
[765]
    A  entered values: A=751
[766]
    A  entered values: A=752
[767]
    A  entered values: A=753
[768]
    A  entered values: A=754
[769]
    A  entered values: A=755
[770]
    A  entered values: A=756
[771]
    A  entered values: A=757
[772]
    A  entered values: A=758
[773]
    A  entered values: A=759
[774]
    A  entered values: A=760
[775]
    A  entered values: A=761
[776]
    A  entered values: A=762
[777]
    A  entered values: A=763
[778]
    A  entered values: A=764
[779]
    A  entered values: A=765
[780]
    A  entered values: A=766
[781]
    A  entered values: A=767
[782]
    A  entered values: A=768
[783]
    A  entered values: A=769
[784]
    A  entered values: A=770
[785]
    A  entered values: A=771
[786]
    A  entered values: A=772
[787]
    A  entered values: A=773
[788]
    A  entered values: A=774
[789]
    A  entered values: A=775
[790]
    A  entered values: A=776
[791]
    A  entered values: A=777
[792]
    A  entered values: A=778
[793]
    A  entered values: A=779
[794]
    A  entered values: A=780
[795]
    A  entered values: A=781
[796]
    A  entered values: A=782
[797]
    A  entered values: A=783
[798]
    A  entered values: A=784
[799]
    A  entered values: A=785
[800]
    A  entered values: A=786
[801]
    A  entered values: A=787
[802]
    A  entered values: A=788
[803]
    A  entered values: A=789
[804]
    A  entered values: A=790
[805]
    A  entered values: A=791
[806]
    A  entered values: A=792
[807]
    A  entered values: A=793
[808]
    A  entered values: A=794
[809]
    A  entered values: A=795
[810]
    A  entered values: A=796
[811]
    A  entered values: A=797
[812]
    A  entered values: A=798
[813]
    A  entered values: A=799
[814]
    A  entered values: A=800
[815]
    A  entered values: A=801
[816]
    A  entered values: A=802
[817]
    A  entered values: A=803
[818]
    A  entered values: A=804
[819]
    A  entered values: A=805
[820]
    A  entered values: A=806
[821]
    A  entered values: A=807
[822]
    A  entered values: A=808
[823]
    A  entered values: A=809
[824]
    A  entered values: A=810
[825]
    A  entered values: A=811
[826]
    A  entered values: A=812
[827]
    A  entered values: A=813
[828]
    A  entered values: A=814
[829]
    A  entered values: A=815
[830]
    A  entered values: A=816
[831]
    A  entered values: A=817
[832]
    A  entered values: A=818
[833]
    A  entered values: A=819
[834]
    A  entered values: A=820
[835]
    A  entered values: A=821
[836]
    A  entered values: A=822
[837]
    A  entered values: A=823
[838]
    A  entered values: A=824
[839]
    A  entered values: A=825
[840]
    A  entered values: A=826
[841]
    A  entered values: A=827
[842]
    A  entered values: A=828
[843]
    A  entered values: A=829
[844]
    A  entered values: A=830
[845]
    A  entered values: A=831
[846]
    A  entered values: A=832
[847]
    A  entered values: A=833
[848]
    A  entered values: A=834
[849]
    A  entered values: A=835
[850]
    A  entered values: A=836
[851]
    A  entered values: A=837
[852]
    A  entered values: A=838
[853]
    A  entered values: A=839
[854]
    A  entered values: A=840
[855]
    A  entered values: A=841
[856]
    A  entered values: A=842
[857]
    A  entered values: A=843
[858]
    A  entered values: A=844
[859]
    A  entered values: A=845
[860]
    A  entered values: A=846
[861]
    A  entered values: A=847
[862]
    A  entered values: A=848
[863]
    A  entered values: A=849
[864]
    A  entered values: A=850
[865]
    A  entered values: A=851
[866]
    A  entered values: A=852
[867]
    A  entered values: A=853
[868]
    A  entered values: A=854
[869]
    A  entered values: A=855
[870]
    A  entered values: A=856
[871]
    A  entered values: A=857
[872]
    A  entered values: A=858
[873]
    A  entered values: A=859
[874]
    A  entered values: A=860
[875]
    A  entered values: A=861
[876]
    A  entered values: A=862
[877]
    A  entered values: A=863
[878]
    A  entered values: A=864
[879]
    A  entered values: A=865
[880]
    A  entered values: A=866
[881]
    A  entered values: A=867
[882]
    A  entered values: A=868
[883]
    A  entered values: A=869
[884]
    A  entered values: A=870
[885]
    A  entered values: A=871
[886]
    A  entered values: A=872
[887]
    A  entered values: A=873
[888]
    A  entered values: A=874
[889]
    A  entered values: A=875
[890]
    A  entered values: A=876
[891]
    A  entered values: A=877
[892]
    A  entered values: A=878
[893]
    A  entered values: A=879
[894]
    A  entered values: A=880
[895]
    A  entered values: A=881
[896]
    A  entered values: A=882
[897]
    A  entered values: A=883
[898]
    A  entered values: A=884
[899]
    A  entered values: A=885
[900]
    A  entered values: A=886
[901]
    A  entered values: A=887
[902]
    A  entered values: A=888
[903]
    A  entered values: A=889
[904]
    A  entered values: A=890
[905]
    A  entered values: A=891
[906]
    A  entered values: A=892
[907]
    A  entered values: A=893
[908]
    A  entered values: A=894
[909]
    A  entered values: A=895
[910]
    A  entered values: A=896
[911]
    A  entered values: A=897
[912]
    A  entered values: A=898
[913]
    A  entered values: A=899
[914]
    A  entered values: A=900
[915]
    A  entered values: A=901
[916]
    A  entered values: A=902
[917]
    A  entered values: A=903
[918]
    A  entered values: A=904
[919]
    A  entered values: A=905
[920]
    A  entered values: A=906
[921]
    A  entered values: A=907
[922]
    A  entered values: A=908
[923]
    A  entered values: A=909
[924]
    A  entered values: A=910
[925]
    A  entered values: A=911
[926]
    A  entered values: A=912
[927]
    A  entered values: A=913
[928]
    A  entered values: A=914
[929]
    A  entered values: A=915
[930]
    A  entered values: A=916
[931]
    A  entered values: A=917
[932]
    A  entered values: A=918
[933]
    A  entered values: A=919
[934]
    A  entered values: A=920
[935]
    A  entered values: A=921
[936]
    A  entered values: A=922
[937]
    A  entered values: A=923
[938]
    A  entered values: A=924
[939]
    A  entered values: A=925
[940]
    A  entered values: A=926
[941]
    A  entered values: A=927
[942]
    A  entered values: A=928
[943]
    A  entered values: A=929
[944]
    A  entered values: A=930
[945]
    A  entered values: A=931
[946]
    A  entered values: A=932
[947]
    A  entered values: A=933
[948]
    A  entered values: A=934
[949]
    A  entered values: A=935
[950]
    A  entered values: A=936
[951]
    A  entered values: A=937
[952]
    A  entered values: A=938
[953]
    A  entered values: A=939
[954]
    A  entered values: A=940
[955]
    A  entered values: A=941
[956]
    A  entered values: A=942
[957]
    A  entered values: A=943
[958]
    A  entered values: A=944
[959]
    A  entered values: A=945
[960]
    A  entered values: A=946
[961]
    A  entered values: A=947
[962]
    A  entered values: A=948
[963]
    A  entered values: A=949
[964]
    A  entered values: A=950
[965]
    A  entered values: A=951
[966]
    A  entered values: A=952
[967]
    A  entered values: A=953
[968]
    A  entered values: A=954
[969]
    A  entered values: A=955
[970]
    A  entered values: A=956
[971]
    A  entered values: A=957
[972]
    A  entered values: A=958
[973]
    A  entered values: A=959
[974]
    A  entered values: A=960
[975]
    A  entered values: A=961
[976]
    A  entered values: A=962
[977]
    A  entered values: A=963
[978]
    A  entered values: A=964
[979]
    A  entered values: A=965
[980]
    A  entered values: A=966
[981]
    A  entered values: A=967
[982]
    A  entered values: A=968
[983]
    A  entered values: A=969
[984]
    A  entered values: A=970
[985]
    A  entered values: A=971
[986]
    A  entered values: A=972
[987]
    A  entered values: A=973
[988]
    A  entered values: A=974
[989]
    A  entered values: A=975
[990]
    A  entered values: A=976
[991]
    A  entered values: A=977
[992]
    A  entered values: A=978
[993]
    A  entered values: A=979
[994]
    A  entered values: A=980
[995]
    A  entered values: A=981
[996]
    A  entered values: A=982
[997]
    A  entered values: A=983
[998]
    A  entered values: A=984
[999]
    A  entered values: A=985
[1000]
    A  entered values: A=986
[1001]
    A  entered values: A=987
[1002]
    A  entered values: A=988
[1003]
    A  entered values: A=989
[1004]
    A  entered values: A=990
[1005]
    A  entered values: A=991
[1006]
    A  entered values: A=992
[1007]
    A  entered values: A=993
[1008]
    A  entered values: A=994
[1009]
    A  entered values: A=995
[1010]
    A  entered values: A=996
[1011]
    A  entered values: A=997
[1012]
    A  entered values: A=998
[1013]
    A  entered values: A=999
[1014]
    A  entered values: A=1000
```
