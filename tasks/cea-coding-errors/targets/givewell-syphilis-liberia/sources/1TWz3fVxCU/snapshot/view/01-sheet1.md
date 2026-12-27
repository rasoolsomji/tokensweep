# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="County" [note] | B="County population" [note] | C="District" [note] | D="Facility" [note] | E="Catchment area population" [note] | F="Type of site" [note] | G="Prevalence" [note] | H="County average prevalence" [note]
[2] A="Bomi" | C="Dowein" | D="Jenneh No 3 Clinic" | F="Sentinel Site"
    B,E  entered values: B=82036, E=3984.265
    G  entered values: G=0.022  fmt 0.00%
[3] A="Bomi" | C="Klay" | D="Sasstown Clinic" | F="Satellite Site"
    B,E  entered values: B=82036, E=4379.39
    G  entered values: G=0.022  fmt 0.00%
[4] A="Bomi" | C="Senjeh" | D="Liberia Government Hospital (Bomi)" | F="Sentinel Site"
    B,E  entered values: B=82036, E=23211.19
    G  entered values: G=0.033  fmt 0.00%
    H  =sumproduct(A$2:A$47=A4,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A4,E$2:E$47)   <- as written in H4  fmt 0.00%
        values: H=0.03008628166
[5] A="Bong" | C="Jorquelleh" | D="Charles B Dunbar Hospital" | F="Sentinel Site"
    B,E  entered values: B=328919, E=56604.05
    G  entered values: G=0.01  fmt 0.00%
[6] A="Bong" | C="Kpaai" | D="Zebay Clinic" | F="Satellite Site"
    B,E  entered values: B=328919, E=2706.233
    G  entered values: G=0.005  fmt 0.00%
[7] A="Bong" | C="Kpaai" | D="Palala Clinic" | F="Sentinel Site"
    B,E  entered values: B=328919, E=12548.15
    G  entered values: G=0.005  fmt 0.00%
[8] A="Bong" | C="Suakoko" | D="Phebe Hospital" | F="Sentinel Site"
    B,E  entered values: B=328919, E=30686.62
    G  entered values: G=0.031  fmt 0.00%
    H  =sumproduct(A$2:A$47=A8,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A8,E$2:E$47)   <- as written in H8  fmt 0.00%
        values: H=0.01554046332
[9] A="Gbarpolu" | C="Bopolu" | D="Chief Jallahlon Medical Center" | F="Sentinel Site"
    B,E  entered values: B=83758, E=7513.764
    G  entered values: G=0.038  fmt 0.00%
[10] A="Gbarpolu" | C="Bopolu" | D="Henry Town Clinic" | F="Satellite Site"
    B,E  entered values: B=83758, E=3523.109
    G  entered values: G=0.038  fmt 0.00%
    H  =sumproduct(A$2:A$47=A10,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A10,E$2:E$47)   <- as written in H10  fmt 0.00%
        values: H=0.038
[11] A="Grand Bassa" | C="Buchanan" | D="Liberia Government Hospital (Buchanan)" | F="Sentinel Site"
    B,E  entered values: B=224839, E=24535.02
    G  entered values: G=0.02  fmt 0.00%
[12] A="Grand Bassa" | C="Buchanan" | D="Joriam Clinic" | F="Satellite Site"
    B,E  entered values: B=224839, E=0
    G  entered values: G=0.016  fmt 0.00%
[13] A="Grand Bassa" | C="Buchanan" | D="St Peter Claver Catholic Health Center" | F="Sentinel Site"
    B,E  entered values: B=224839, E=7817.297
    G  entered values: G=0.016  fmt 0.00%
[14] A="Grand Bassa" | C="District #3" | D="Liberia Agriculture Company Hospital" | F="Sentinel Site"
    B,E  entered values: B=224839, E=14338.46
    G  entered values: G=0.022  fmt 0.00%
    H  =sumproduct(A$2:A$47=A14,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A14,E$2:E$47)   <- as written in H14  fmt 0.00%
        values: H=0.01994448008
[15] A="Grand Cape Mount" | C="Garwula" | D="Sinje Health Center" | F="Sentinel Site"
    B,E  entered values: B=129055, E=5713.869
    G  entered values: G=0.057  fmt 0.00%
[16] A="Grand Cape Mount" | C="Gola konneh" | D="Lofa Bridge Clinic" | F="Sentinel Site"
    B,E  entered values: B=129055, E=8824.812
    G  entered values: G=0.069  fmt 0.00%
[17] A="Grand Cape Mount" | C="Gola konneh" | D="Varguaye Clinic" | F="Satellite Site"
    B,E  entered values: B=129055, E=6040.832
    G  entered values: G=0.069  fmt 0.00%
[18] A="Grand Cape Mount" | C="Tewor" | D="Bo Water Side Clinic" | F="Satellite Site"
    B,E  entered values: B=129055, E=3553.995
    G  entered values: G=0.057  fmt 0.00%
    H  =sumproduct(A$2:A$47=A18,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A18,E$2:E$47)   <- as written in H18  fmt 0.00%
        values: H=0.06439170319
[19] A="Grand Gedeh" | C="B'Hai" | D="Toe Town Clinic" | F="Sentinel Site"
    B,E  entered values: B=126146, E=13879.43
    G  entered values: G=0.041  fmt 0.00%
[20] A="Grand Gedeh" | C="Tchien" | D="Martha Tubman Memorial Hospital" | F="Sentinel Site"
    B,E  entered values: B=126146, E=17556.97
    G  entered values: G=0.036  fmt 0.00%
    H  =sumproduct(A$2:A$47=A20,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A20,E$2:E$47)   <- as written in H20  fmt 0.00%
        values: H=0.03820754126
[21] A="Grand Kru" | C="Barclayville" | D="Barclayville Health Center" | F="Sentinel Site"
    B,E  entered values: B=57106, E=5903.444
    G  entered values: G=0.055  fmt 0.00%
[22] A="Grand Kru" | C="Barclayville" | D="Rally Time Hospital" | F="Satellite Site"
    B,E  entered values: B=57106, E=4089.703
    G  entered values: G=0.055  fmt 0.00%
    H  =sumproduct(A$2:A$47=A22,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A22,E$2:E$47)   <- as written in H22  fmt 0.00%
        values: H=0.055
[23] A="Lofa" | C="Foya" | D="Foya Boma Hospital" | F="Sentinel Site"
    B,E  entered values: B=270114, E=14206.39
    G  entered values: G=0.004  fmt 0.00%
[24] A="Lofa" | C="Kolahun" | D="Kolahun Hospital" | F="Sentinel Site"
    B,E  entered values: B=270114, E=14966.82
    G  entered values: G=0.015  fmt 0.00%
[25] A="Lofa" | C="Voinjama" | D="Tellewoyan Memorial Hospital" | F="Sentinel Site"
    B,E  entered values: B=270114, E=21648.8
    G  entered values: G=0.006  fmt 0.00%
[26] A="Lofa" | C="Zorzor" | D="Curran Lutheran Hospital" | F="Sentinel Site"
    B,E  entered values: B=270114, E=6463.648
    G  entered values: G=0.004  fmt 0.00%
    H  =sumproduct(A$2:A$47=A26,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A26,E$2:E$47)   <- as written in H26  fmt 0.00%
        values: H=0.00762975005
[27] A="Margibi" | C="Firestone" | D="Du-Side Hospital" | F="Sentinel Site"
    B,E  entered values: B=199689, E=8554.296
    G  entered values: G=0.091  fmt 0.00%
[28] A="Margibi" | C="Kakata" | D="Ch Rennie Hospital" | F="Sentinel Site"
    B,E  entered values: B=199689, E=18299.29
    G  entered values: G=0.034  fmt 0.00%
    H  =sumproduct(A$2:A$47=A28,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A28,E$2:E$47)   <- as written in H28  fmt 0.00%
        values: H=0.05215753293
[29] A="Maryland" | C="Harper" | D="Jj Dossen Hospital" | F="Sentinel Site"
    B,E  entered values: B=136404, E=26354.09
    G  entered values: G=0.065  fmt 0.00%
[30] A="Maryland" | C="Pleebo" | D="Pleebo Health Center" | F="Sentinel Site"
    B,E  entered values: B=136404, E=37240.79
    G  entered values: G=0.082  fmt 0.00%
    H  =sumproduct(A$2:A$47=A30,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A30,E$2:E$47)   <- as written in H30  fmt 0.00%
        values: H=0.07495510063
[31] A="Montserrado" | C="Bushrod" | D="Redemption Hospital" | F="Sentinel Site"
    B,E  entered values: B=1144806, E=7327.385
    G  entered values: G=0.008  fmt 0.00%
[32] A="Montserrado" | C="Bushrod" | D="Star Of The Sea Health Center" | F="Sentinel Site"
    B,E  entered values: B=1144806, E=31480.06
    G  entered values: G=0.038  fmt 0.00%
[33] A="Montserrado" | C="Central Monrovia" | D="Jf Kennedy Medical Center" | F="Sentinel Site"
    B,E  entered values: B=1144806, E=3826.641
    G  entered values: G=0.018  fmt 0.00%
[34] A="Montserrado" | C="Commonwealth" | D="Duport Health Center" | F="Sentinel Site"
    B,E  entered values: B=1144806, E=51335.36
    G  entered values: G=0.002  fmt 0.00%
    H  =sumproduct(A$2:A$47=A34,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A34,E$2:E$47)   <- as written in H34  fmt 0.00%
        values: H=0.01517952567
[35] A="Nimba" | C="Gbehlay-Geh" | D="Karnplay Health Center" | F="Sentinel Site"
    B,E  entered values: B=468088, E=18026.64
    G  entered values: G=0.006  fmt 0.00%
[36] A="Nimba" | C="Saclepea Mah" | D="Sacleapea Comprehensive Health Center" | F="Sentinel Site"
    B,E  entered values: B=468088, E=12272.3
    G  entered values: G=0.007  fmt 0.00%
[37] A="Nimba" | C="Sanniquelleh Mahn" | D="Gw Harley Hospital" | F="Sentinel Site"
    B,E  entered values: B=468088, E=21617.91
    G  entered values: G=0.004  fmt 0.00%
[38] A="Nimba" | C="Sanniquelleh Mahn" | D="Ganta Methodist Hospital" | F="Sentinel Site"
    B,E  entered values: B=468088, E=15257.57
    G  entered values: G=0.004  fmt 0.00%
    H  =sumproduct(A$2:A$47=A38,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A38,E$2:E$47)   <- as written in H38  fmt 0.00%
        values: H=0.005084790609
[39] A="River Gee" | C="Gbeapo" | D="Gbeapo Health Center" | F="Satellite Site"
    B,E  entered values: B=67318, E=17514.37
    G  entered values: G=0.048  fmt 0.00%
[40] A="River Gee" | C="Potupo" | D="Fish Town Hospital" | F="Sentinel Site"
    B,E  entered values: B=67318, E=4836.287
    G  entered values: G=0.048  fmt 0.00%
[41] A="River Gee" | C="Sarbo" | D="Sarbo Health Center" | F="Satellite Site"
    B,E  entered values: B=67318, E=3361.225
    G  entered values: G=0.06  fmt 0.00%
[42] A="River Gee" | C="Sarbo" | D="River Gbeh Clinic" | F="Sentinel Site"
    B,E  entered values: B=67318, E=4354.895
    G  entered values: G=0.06  fmt 0.00%
    H  =sumproduct(A$2:A$47=A42,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A42,E$2:E$47)   <- as written in H42  fmt 0.00%
        values: H=0.05107959313
[43] A="Rivercess" | C="Timbo" | D="Open Bible Society Mission Clinic" | F="Satellite Site"
    B,E  entered values: B=65862, E=6146.27
    G  entered values: G=0.008  fmt 0.00%
[44] A="Rivercess" | C="Timbo" | D="St Francis Hospital" | F="Sentinel Site"
    B,E  entered values: B=65862, E=11237.1
    G  entered values: G=0.008  fmt 0.00%
    H  =sumproduct(A$2:A$47=A44,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A44,E$2:E$47)   <- as written in H44  fmt 0.00%
        values: H=0.008
[45] A="Sinoe" | C="Butaw" | D="Butaw Clinic" | F="Satellite Site"
    B,E  entered values: B=104932, E=3622.156
    G  entered values: G=0  fmt 0.00%
[46] A="Sinoe" | C="Greenville" | D="F J Grante Hospital" | F="Sentinel Site"
    B,E  entered values: B=104932, E=13964.63
    G  entered values: G=0  fmt 0.00%
[47] A="Sinoe" | C="Tarjuwon" | D="Juahzon Clinic" | F="Sentinel Site"
    B,E  entered values: B=104932, E=8091.009
    G  entered values: G=0  fmt 0.00%
    H  =sumproduct(A$2:A$47=A47,G$2:G$47,E$2:E$47)/sumif(A$2:A$47,A47,E$2:E$47)   <- as written in H47  fmt 0.00%
        values: H=0
[49] F="Total prevalence, unweighted"
    H  =averageif(F2:F47, "Sentinel Site", G2:G47)   <- as written in H49  fmt 0.00%
        values: H=0.0274
[50] F="Total prevalence, weighted by facility and county population"
    H  =sumproduct(H2:H47,B2:B47)/sumif(H2:H47,"<>",B2:B47)   <- as written in H50  fmt 0.00%
        values: H=0.02233861027
[52] A="Sources:" | B="Liberia Institute of Statistics and Geo-Information Services, 2008 National Population and Housing Census: Preliminary Results"
[53] B="National AIDS and STI Control Program, 2017 HIV Sentinel Surveillance Survey for Women Attending Antenatal Care Services in Liberia (unpublished)"
[54] B="Evidence Action, Data provided by the Liberian Ministry of Health’s Health Information Systems Unit, 2011 and 2018 (unpublished)"
```
