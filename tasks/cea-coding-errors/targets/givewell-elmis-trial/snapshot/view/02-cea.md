# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="mSupply / eLMIS non-vaccine-commodity program" | B="Laos RCT" | C="Lao People's Democratic Republic" | D="Congo" | E="Sierra Leone" | F="Liberia" | G="South Sudan" | H="Guinea" | I="Angola" | J="Niger" | K="Somalia" | L="Chad" | M="Afghanistan" | N="Myanmar" | O="Nigeria" | P="Papua New Guinea"
[3] A="Costs"
[4] A="Total RCT cost"
    B  entered values: B=3812005  fmt "$"#,##0
[5] A="Number of admin Level 2 regions (used to estimate national program costs)"
    B:P  entered values: B=23, C=148, D=89, E=16, F=136, G=79, H=34, I=161, J=67, K=91, L=70, M=401, N=80, O=774, P=87
[6] A="U5 population per admin Level 2 region (used to estimate national program costs)"
    B  =$C$6   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=5429.077436
    C:P  =C10/C5   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5429.077436, D=8651.968495, E=68543.87007, F=5620.273158, G=17684.99095, H=68889.51316, I=36685.64792, J=81236.31825, K=45235.39879, L=57096.7988, M=15493.10307, N=66852.13624, O=50106.58871, P=18895.80629
[7] A="Population multiplier (used to estimate national program costs)" [note]
    C:P  entered values: C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25
[8] A="Direct program costs"
    B  entered values: B=2069027  fmt "$"#,##0
    C:P  =$B$8*(C5/$B$5)*(((C6-$B$6)/$B$6)*C$7+1)   <- as written in C8  fmt "$"#,##0
        values: C=13313738.96, D=9194430.478, E=5622473.122, F=12341959.92, G=11117403.17, H=11996436.34, I=35329033.58, J=27066780.54, K=23191486.55, L=21279033.54, M=52790423.15, N=27551738.21, O=212873165.7, P=12679580.7
[9] A="Scope"
[10] A="Under 5 population"
    B  =INDEX(Population!$H:$H,MATCH("Lao People's Democratic Republic",Population!$C:$C,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=803503.4605
    C:P  =INDEX(Population!$H:$H,MATCH(C$1,Population!$C:$C,0))   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=803503.4605, D=770025.1961, E=1096701.921, F=764357.1495, G=1397114.285, H=2342243.448, I=5906389.314, J=5442833.323, K=4116421.29, L=3996775.916, M=6212734.33, N=5348170.899, O=38782499.66, P=1643935.147
[11] A="Deaths per year, under 5" [note]
    B  =INDEX('Moral weights'!$N:$N, MATCH("<5 years"&"Lao People's Democratic Republic",'Moral weights'!$J:$J&'Moral weights'!$H:$H,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7792.782776
    C:P  =INDEX('Moral weights'!$N:$N, MATCH("<5 years"&C$1,'Moral weights'!$J:$J&'Moral weights'!$H:$H,0))   <- as written in C11  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=7792.782776, D=7663.377195, E=25402.81154, F=14353.35609, G=32423.93683, H=40911.06775, I=71031.57, J=143179.5491, K=75572.86992, L=94207.32772, M=70589.74659, N=46706.98744, O=717728.9236, P=12809.6541
[12] A="Share of population covered in treatment group"
    B  =88/1269   <- as written in B12  fmt 0.00%
        values: B=0.06934594169
    C:P  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0%
[13] A="Deaths per year, under 5, in treated population"
    B:P  =B12*B11   <- as written in B13  fmt #,##0
        values: B=540.39786, C=7792.782776, D=7663.377195, E=25402.81154, F=14353.35609, G=32423.93683, H=40911.06775, I=71031.57, J=143179.5491, K=75572.86992, L=94207.32772, M=70589.74659, N=46706.98744, O=717728.9236, P=12809.6541
[14] A="Effectiveness of program"
[15] A="Mortality reduction from non-vaccine commodities" [note]
    B:P  =AVERAGE(3.9%, 4.1%, 3.6%)   <- as written in B15  fmt 0.0%
        values: B=0.03866666667, C=0.03866666667, D=0.03866666667, E=0.03866666667, F=0.03866666667, G=0.03866666667, H=0.03866666667, I=0.03866666667, J=0.03866666667, K=0.03866666667, L=0.03866666667, M=0.03866666667, N=0.03866666667, O=0.03866666667, P=0.03866666667
[16] A="Internal validity adjustment" [note]
    B:P  entered values: B=-0.4, C=-0.3, D=-0.3, E=-0.3, F=-0.3, G=-0.3, H=-0.3, I=-0.3, J=-0.3, K=-0.3, L=-0.3, M=-0.3, N=-0.3, O=-0.3, P=-0.3  fmt 0%
[17] A="External validity adjustment" [note]
    B:P  entered values: B=-0.2, C=-0.2, D=-0.2, E=-0.2, F=-0.2, G=-0.2, H=-0.2, I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2  fmt 0%
[18] A="Mortality reduction from non-vaccine commodities, after adjustments"
    B:P  =B15*(1+B16)*(1+B17)   <- as written in B18  fmt 0.0%
        values: B=0.01856, C=0.02165333333, D=0.02165333333, E=0.02165333333, F=0.02165333333, G=0.02165333333, H=0.02165333333, I=0.02165333333, J=0.02165333333, K=0.02165333333, L=0.02165333333, M=0.02165333333, N=0.02165333333, O=0.02165333333, P=0.02165333333
[19] A="Deaths under 5 averted from program, annual" [note]
    B:P  =B13*B$18   <- as written in B19  fmt #,##0
        values: B=10.02978428, C=168.739723, D=165.9376609, E=550.0555458, F=310.7980039, G=702.0863121, H=885.8609871, I=1538.070262, J=3100.314504, K=1636.404543, L=2039.90267, M=1528.503313, N=1011.361968, O=15541.22363, P=277.3717101
[20] A="Total years program speed up" [note]
    B:P  entered values: B=5, C=5, D=5, E=5, F=5, G=5, H=5, I=5, J=5, K=5, L=5, M=5, N=5, O=5, P=5  fmt #,##0
[21] A="Discount rate" [note]
    B:P  entered values: B=0.014, C=0.014, D=0.014, E=0.014, F=0.014, G=0.014, H=0.014, I=0.014, J=0.014, K=0.014, L=0.014, M=0.014, N=0.014, O=0.014, P=0.014  fmt 0.0%
[22] A="Deaths under 5 averted, total, discounted"
    B:P  =PV(B$21,B20,-B19,,1)   <- as written in B22  fmt #,##0.0
        values: B=48.78312623, C=820.7206635, D=807.0919204, E=2675.374502, F=1511.667433, G=3414.825706, H=4308.673761, I=7480.906235, J=15079.3905, K=7959.187074, L=9921.731778, M=7434.374256, N=4919.088703, O=75589.80858, P=1349.087754
[23] A="Units of value generated per under-five death averted, based on the distribution of mortality across ages by region"
    B  =INDEX('Moral weights'!$C:$C,match("Lao People's Democratic Republic",'Moral weights'!$A:$A,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0
        values: B=96.42953083
    C:P  =INDEX('Moral weights'!$C:$C,match(C$1,'Moral weights'!$A:$A,0))   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0
        values: C=96.42953083, D=103.0241165, E=104.3319571, F=101.7370457, G=105.4280571, H=105.111231, I=104.1843185, J=109.2741049, K=104.8628511, L=104.5734232, M=97.87902224, N=95.84951576, O=105.7438785, P=99.28178258
[24] A="Units of value conversion"
[25] A="Discounted units of value"
    B:P  =B22*B$23   <- as written in B25  fmt #,##0
        values: B=4704.133975, C=79141.70852, D=83149.93206, E=279127.0579, F=153792.5788, G=360018.4397, H=452890.003, I=779393.1176, J=1647786.899, K=834623.0487, L=1037549.456, M=727669.2832, N=471492.2701, O=7993159.531, P=133939.837
[26] A="Units of value per $"
    B:P  =B25/B8   <- as written in B26  fmt #,##0.0000
        values: B=0.002273597191, C=0.005944363847, D=0.00904351088, E=0.04964488969, F=0.0124609527, G=0.03238332139, H=0.03775204487, I=0.02206098041, J=0.0608785702, K=0.03598833766, L=0.04875923775, M=0.01378411537, N=0.01711297728, O=0.03754892969, P=0.01056342794
[27] A="Units of value per $, GiveWell benchmark" [note]
    B  entered values: B=0.00333  fmt #,##0.0000
    C:P  entered values: C=0.00333, D=0.00333, E=0.00333, F=0.00333, G=0.00333, H=0.00333, I=0.00333, J=0.00333, K=0.00333, L=0.00333, M=0.00333, N=0.00333, O=0.00333, P=0.00333  fmt #,##0.00000
[28] A="Initial CE estimate (x benchmark)"
    B:P  =B26/B27   <- as written in B28  fmt 0.0
        values: B=0.6827619192, C=1.785094248, D=2.715769033, E=14.90837528, F=3.742027837, G=9.724721137, H=11.33695041, I=6.624919041, J=18.28185291, K=10.80730861, L=14.64241374, M=4.139373985, N=5.139032217, O=11.27595486, P=3.172200583
[29] A="Adjustments"
[30] A="Downside adjustments" [note]
    B  entered values: B=0  fmt 0%
    C:P  =AVERAGE(-8%, -4%, -14%, -7%)   <- as written in C30  fmt 0%
        values: C=-0.0825, D=-0.0825, E=-0.0825, F=-0.0825, G=-0.0825, H=-0.0825, I=-0.0825, J=-0.0825, K=-0.0825, L=-0.0825, M=-0.0825, N=-0.0825, O=-0.0825, P=-0.0825
[31] A="Excluded effects:"
[32] A="Mortality benefits to other age groups" [note]
    B:P  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1  fmt 0.0%
[33] A="Morbidity benefits for U5s" [note]
    B:P  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05  fmt 0.0%
[34] A="Morbidity benefits for other age groups"
    B:P  =B32*B33   <- as written in B34  fmt 0.0%
        values: B=0.005, C=0.005, D=0.005, E=0.005, F=0.005, G=0.005, H=0.005, I=0.005, J=0.005, K=0.005, L=0.005, M=0.005, N=0.005, O=0.005, P=0.005
[35] A="Cost savings for government (including time saving for health workers)" [note]
    B:P  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2  fmt 0%
[36] A="Total excluded effects adjustment"
    B:P  =SUM(B32:B35)   <- as written in B36  fmt 0.0%
        values: B=0.355, C=0.355, D=0.355, E=0.355, F=0.355, G=0.355, H=0.355, I=0.355, J=0.355, K=0.355, L=0.355, M=0.355, N=0.355, O=0.355, P=0.355
[37] A="Final estimates"
[38] A="Units of value per $, after initial adjustments"
    B:P  =B26*(1+B30)*(1+B36)   <- as written in B38  fmt #,##0.0000
        values: B=0.003080724194, C=0.007390107439, D=0.01124300577, E=0.06171914742, F=0.01549161216, G=0.04025934994, H=0.04693381409, I=0.0274264866, J=0.07568499946, K=0.04474115123, L=0.06061809386, M=0.01713658453, N=0.02127506727, O=0.04668129876, P=0.01313258566
[39] A="CE estimate (x benchmark), after initial adjustments"
    B:P  =B38/B27   <- as written in B39  fmt 0.0
        values: B=0.9251424005, C=2.219251483, D=3.376278009, E=18.53427851, F=4.652135783, G=12.08989488, H=14.09423846, I=8.236182163, J=22.72822807, K=13.43578115, L=18.20363179, M=5.14612148, N=6.38890909, O=14.01840804, P=3.943719418
[40] A="Leverage and funging adjustment" [note]
    B:P  =LF!H$103   <- as written in B40  fmt 0%
        values: B=-0.1049424866, C=-0.116638597, D=-0.1195039905, E=-0.123998825, F=-0.1210112824, G=-0.1234651599, H=-0.1236834297, I=-0.1227470076, J=-0.1241835679, K=-0.1236189075, L=-0.1239806399, M=-0.1213941667, N=-0.122095583, O=-0.1236763079, P=-0.1202947829
[41] A="Final cost effectiveness (x benchmark)"
    B:P  =B39*(1+B40)   <- as written in B41  fmt #,##0.0
        values: B=0.8280556565, C=1.960401104, D=2.972799314, E=16.23604975, F=4.089174866, G=10.59721407, H=12.35101471, I=7.225215449, J=19.90575561, K=11.77486456, L=15.94673387, M=4.521412351, N=5.60885151, O=12.28466309, P=3.469310547
```
