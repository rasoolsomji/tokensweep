# Calcs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? This sheet calculates the weighted baseline burden of malaria/TB/HIV in the countries GF has supported programs in, based on 2019 Global Burden of Disease (GBD) data."
[3] B="Global Fund spend" | E="Baseline burden (deaths per 100,000 life years)" | I="Notes"
[4] A="Countries" | B="Malaria" | C="HIV" | D="Tuberculosis" | E="Malaria" | F="HIV/Aids" | G="Tuberculosis"
[5] A="Afghanistan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A5)   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=132412702.4, C=32715081.34, D=80726984.97
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A5)   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0, G=0
[6] A="Albania"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A6)   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=5443975.72, D=1263059.64
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A6)   <- as written in E6  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.060523943, G=0.406290932
[7] A="Algeria"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A7)   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=15378612.01, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A7)   <- as written in E7  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.000196901, F=0.629791626, G=1.06375237
[8] A="Angola"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=138206929.7, C=115793701.5, D=33952534.7
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A8)   <- as written in E8  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=35.7825711, F=55.74867995, G=38.99312698
[9] A="Argentina"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A9)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=28402468.32, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A9)   <- as written in E9  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=3.938760377, G=1.611185253
[10] A="Armenia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A10)   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=35722735.5, D=26941431.52
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A10)   <- as written in E10  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.631726478, G=2.411180989
[11] A="Azerbaijan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A11)   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5473491.93, C=54059027.76, D=55645591.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.361001177, G=6.187364857
[12] A="Bangladesh"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=145934428.7, C=154309950, D=489848719.2
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A12)   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.069102072, F=0.225107977, G=18.26346283
[13] A="Belarus"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A13)   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=69594870.08, D=47313159.94
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A13)   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=3.091385456, G=3.138123254
[14] A="Belize"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A14)   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=9038318.49, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A14)   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=19.51619443, G=3.564273405
[15] A="Benin"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A15)   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=193684674.7, C=214471370, D=37847945.24
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A15)   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=104.7231113, F=16.05483434, G=20.71663263
[16] A="Bhutan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9541226.51, C=5902892.9, D=5968980.58
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A16)   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=4.06400518, G=14.2115134
[17] A="Bolivia (Plurinational State)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A17)   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36501397.56, C=61123246.33, D=35575789.56
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A17)   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=6.094672028, G=12.90288038
[18] A="Bosnia and Herzegovina"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A18)   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=40860882, D=20131147.53
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A18)   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.051917765, G=3.644848308
[19] A="Botswana"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A19)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5505386.81, C=8269612, D=8200122.69
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A19)   <- as written in E19  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.616124736, F=239.9813438, G=34.61209069
[20] A="Brazil"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A20)   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=17225825.23, C=0, D=21348358.64
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A20)   <- as written in E20  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.054378546, F=7.181984245, G=2.531388229
[21] A="Bulgaria"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A21)   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=50345665.35, D=32454392.68
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A21)   <- as written in E21  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.662106307, G=1.750861991
[22] A="Burkina Faso"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A22)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=498543062.8, C=210379049.6, D=53172502.51
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A22)   <- as written in E22  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=115.9219534, F=13.03958308, G=33.27979171
[23] A="Burundi"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A23)   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=253902558.3, C=143635541.4, D=19677168.04
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A23)   <- as written in E23  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=60.99935271, F=17.15685957, G=73.07494948
[24] A="Cabo Verde"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A24)   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2193887.08, C=9171163.12, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A24)   <- as written in E24  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=1.513872234, F=9.683345244, G=10.71397384
[25] A="Cambodia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A25)   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=134494653.8, C=243508271.6, D=49915648.24
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A25)   <- as written in E25  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.344366635, F=8.525807363, G=36.41245477
[26] A="Cameroon"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A26)   <- as written in B26  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=361998941.4, C=501600660.1, D=45246892.08
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A26)   <- as written in E26  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=77.8362988, F=79.62461953, G=22.51215735
[27] A="Central African Republic"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A27)   <- as written in B27  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=142453081.7, C=53849215.1, D=7162721.95
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A27)   <- as written in E27  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=80.14531381, F=104.6556981, G=162.9747319
[28] A="Chad"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A28)   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=288394384.7, C=143571683.1, D=17617925.64
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A28)   <- as written in E28  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=43.87011996, F=28.63199331, G=42.62645459
[29] A="Chile"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A29)   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=28835307, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A29)   <- as written in E29  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.703583777, G=2.507234588
[30] A="China"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A30)   <- as written in B30  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=113620575.9, C=323230663.9, D=365410186.6
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A30)   <- as written in E30  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.231944876, G=2.570816528
[31] A="Colombia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A31)   <- as written in B31  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=27789942.2, C=75842998.89, D=8151941.36
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A31)   <- as written in E31  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.11553821, F=5.127375198, G=1.901152406
[32] A="Comoros"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A32)   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=27820484.38, C=11868003.8, D=3005163.84
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A32)   <- as written in E32  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=24.42681057, F=0.259694308, G=46.01069256
[33] A="Congo"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A33)   <- as written in B33  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=54474809.02, C=61385644.33, D=6304877.33
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A33)   <- as written in E33  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=39.92005965, F=81.18309727, G=37.23799114
[34] A="Congo (Democratic Republic)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A34)   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1492475801, C=538399114.9, D=159252670.6
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A34)   <- as written in E34  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=65.19888812, F=11.67730457, G=52.6343571
[35] A="Costa Rica"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A35)   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=14271772.96, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A35)   <- as written in E35  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=3.087156349, G=0.990417627
[36] A="Côte d'Ivoire"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A36)   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=514036316.7, C=275259624.1, D=68476986.32
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A36)   <- as written in E36  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=112.3271668, F=52.10900749, G=27.0759964
[37] A="Croatia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=4944323.74, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A37)   <- as written in E37  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.176867498, G=1.256773687
[38] A="Cuba"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A38)   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=139747702.7, D=7426441.59
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A38)   <- as written in E38  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.971080326, G=0.372271878
[39] A="Djibouti"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A39)   <- as written in B39  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=12531655.32, C=19404402.41, D=4880284.24
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A39)   <- as written in E39  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=8.03496753, F=75.07664767, G=36.32517377
[40] A="Dominican Republic"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A40)   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7143689.54, C=168431344.9, D=35718549.66
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A40)   <- as written in E40  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.045467059, F=12.51702671, G=6.899711981
[41] A="Ecuador"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A41)   <- as written in B41  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7858627.99, C=47590160.81, D=22254783.17
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A41)   <- as written in E41  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.005579342, F=6.864254235, G=4.177201309
[42] A="Egypt"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A42)   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=9259337.15, D=13667350.7
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A42)   <- as written in E42  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.05644589, G=0.899939207
[43] A="El Salvador"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A43)   <- as written in B43  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1855321.47, C=109859076.2, D=24103473.69
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A43)   <- as written in E43  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.007106646, F=10.87333361, G=1.429465451
[44] A="Equatorial Guinea"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A44)   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=22205169.87, C=7648737.63, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A44)   <- as written in E44  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=54.10294497, F=149.147195, G=13.61180651
[45] A="Eritrea"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A45)   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=126440443, C=161937730.4, D=30053441.47
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A45)   <- as written in E45  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=4.924947625, F=20.5365335, G=69.63746069
[46] A="Estonia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A46)   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=10978484.06, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A46)   <- as written in E46  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.593381726, G=1.856037235
[47] A="Eswatini"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A47)   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16494696.54, C=192644814.2, D=35109281.23
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A47)   <- as written in E47  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.797045784, F=290.809127, G=55.78593243
[48] A="Ethiopia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A48)   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=774177517.7, C=1695111519, D=248568556.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A48)   <- as written in E48  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=12.17912534, F=24.71475379, G=27.76628967
[49] A="Fiji"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A49)   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=0, D=11573365.31
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A49)   <- as written in E49  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.966567842, G=4.353201176
[50] A="Gabon"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A50)   <- as written in B50  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16482282.23, C=12381416.09, D=7204839.99
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A50)   <- as written in E50  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=40.84594509, F=63.72470844, G=27.07520801
[51] A="Gambia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A51)   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=118113012.7, C=60340187.01, D=21094780.47
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A51)   <- as written in E51  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=28.38418585, F=48.0114468, G=32.13783004
[52] A="Georgia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A52)   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3500709.8, C=94117443.96, D=62323833.64
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A52)   <- as written in E52  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.635312218, G=4.78475621
[53] A="Ghana"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A53)   <- as written in B53  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=560404849.6, C=353786416.2, D=85218841.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A53)   <- as written in E53  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=68.48346296, F=46.3623256, G=32.41576646
[54] A="Guatemala"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A54)   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=46027766.95, C=156036621.6, D=17659908.52
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A54)   <- as written in E54  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.001045258, F=3.762079488, G=2.356816171
[55] A="Guinea"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A55)   <- as written in B55  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=228514291.7, C=154605038.3, D=16135775.1
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A55)   <- as written in E55  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=89.66517104, F=31.9306658, G=34.77213418
[56] A="Guinea-Bissau"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A56)   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=88718346.41, C=46831883.27, D=16018755.68
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A56)   <- as written in E56  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=30.70594058, F=52.7359274, G=37.67151109
[57] A="Guyana"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A57)   <- as written in B57  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8321998.82, C=38905285.06, D=4358282.66
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A57)   <- as written in E57  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=2.207374891, F=23.46115809, G=7.855165247
[58] A="Haiti"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A58)   <- as written in B58  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=109911743.2, C=210422459.6, D=34531944.88
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A58)   <- as written in E58  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=3.65556046, F=47.63830108, G=10.36679259
[59] A="Honduras"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A59)   <- as written in B59  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=26378076.54, C=93470584.02, D=15830986.31
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A59)   <- as written in E59  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.008095518, F=0.931207884, G=5.689228647
[60] A="India"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A60)   <- as written in B60  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=254404193.1, C=1381350824, D=1045504831
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A60)   <- as written in E60  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=2.399642776, F=3.329080033, G=30.38984995
[61] A="Indonesia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A61)   <- as written in B61  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=316190836.4, C=413436650.1, D=593242267.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A61)   <- as written in E61  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.24537928, F=2.159380003, G=29.50256251
[62] A="Iran (Islamic Republic)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A62)   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=27041000.45, C=80306059.4, D=18585342.94
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A62)   <- as written in E62  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=5.72e-05, F=1.395822046, G=0.970556274
[63] A="Iraq"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A63)   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=0, D=45815374.65
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A63)   <- as written in E63  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.195105152, G=2.237208338
[64] A="Jamaica"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A64)   <- as written in B64  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=101664768.6, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A64)   <- as written in E64  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=14.87136672, G=0.371552181
[65] A="Jordan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A65)   <- as written in B65  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=8157519.47, D=3696794.84
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A65)   <- as written in E65  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.235000979, G=0.253447253
[66] A="Kazakhstan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A66)   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=68698916.77, D=100181502.2
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A66)   <- as written in E66  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=1.416610104, G=4.177974928
[67] A="Kenya"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A67)   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=433217163.8, C=974517557.8, D=263965712.9
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A67)   <- as written in E67  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=16.02486589, F=101.8055739, G=33.41013432
[68] A="Korea (Democratic Peoples Republic)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A68)   <- as written in B68  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=35351815.25, C=0, D=68972550.07
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A68)   <- as written in E68  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.007961421, F=2.900784282, G=12.35686879
[69] A="Kosovo"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A69)   <- as written in B69  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=12692850.73, D=12183652.02
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A69)   <- as written in E69  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0, G=0
[70] A="Kyrgyzstan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A70)   <- as written in B70  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6386455.84, C=59987663.62, D=38182464.65
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A70)   <- as written in E70  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.601822336, G=6.203031295
[71] A="Lao (Peoples Democratic Republic)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A71)   <- as written in B71  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=63422642.75, C=60085153.52, D=38771108.24
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A71)   <- as written in E71  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.318698217, F=5.222802315, G=29.24496238
[72] A="Lesotho"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A72)   <- as written in B72  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=168709401.9, D=16592135.27
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A72)   <- as written in E72  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=516.0025507, G=124.2025623
[73] A="Liberia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A73)   <- as written in B73  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=156887876, C=86023934.1, D=22463624.2
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A73)   <- as written in E73  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=95.75686289, F=34.48814743, G=22.1743294
[74] A="Madagascar"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A74)   <- as written in B74  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=361435975.3, C=74542087.92, D=45705559.87
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A74)   <- as written in E74  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=22.17948905, F=9.478077735, G=45.96353842
[75] A="Malawi"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A75)   <- as written in B75  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=357803042.9, C=676868846.5, D=8521555.34
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A75)   <- as written in E75  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=38.37025569, F=77.14151198, G=42.62626978
[76] A="Malaysia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A76)   <- as written in B76  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=16303106.61, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A76)   <- as written in E76  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.016849722, F=4.858651562, G=6.36296404
[77] A="Maldives"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A77)   <- as written in B77  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=3908928.7, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A77)   <- as written in E77  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.173347132, G=2.795266451
[78] A="Mali"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A78)   <- as written in B78  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=225693668.2, C=228351301.4, D=25512669.51
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A78)   <- as written in E78  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=82.12535967, F=20.51224307, G=25.7223987
[79] A="Mauritania"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A79)   <- as written in B79  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=15130689.6, C=13181416.85, D=6876468.26
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A79)   <- as written in E79  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=49.75574857, F=0.513699141, G=11.9991966
[80] A="Mauritius"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A80)   <- as written in B80  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=16288812.23, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A80)   <- as written in E80  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=7.158086272, G=1.150615127
[81] A="Mexico"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A81)   <- as written in B81  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=34680258.1, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A81)   <- as written in E81  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.001021413, F=4.029382331, G=2.078067426
[82] A="Moldova"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A82)   <- as written in B82  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=52583760.1, D=61261123.98
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A82)   <- as written in E82  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=4.415579433, G=5.001743075
[83] A="Mongolia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A83)   <- as written in B83  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=24009679.08, D=38363422.04
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A83)   <- as written in E83  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.443817527, G=10.9565177
[84] A="Montenegro"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A84)   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=10282167.47, D=1742804.38
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A84)   <- as written in E84  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.217386997, G=0.691050604
[85] A="Morocco"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A85)   <- as written in B85  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=79633421.68, D=13075418.81
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A85)   <- as written in E85  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=1.374826158, G=10.936551
[86] A="Mozambique"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A86)   <- as written in B86  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=595057172.4, C=1126001751, D=119331851
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A86)   <- as written in E86  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=69.51917837, F=224.5460913, G=70.10341813
[87] A="Myanmar"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A87)   <- as written in B87  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=127580525.1, C=455209045.6, D=284931476.6
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A87)   <- as written in E87  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.537369909, F=8.729182956, G=26.17788188
[88] A="Namibia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A88)   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=29568397.15, C=239549298.8, D=39647823.96
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A88)   <- as written in E88  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=8.002852626, F=156.982109, G=34.56406725
[89] A="Nepal"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A89)   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=51056246.6, C=137716730.5, D=87506142.97
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A89)   <- as written in E89  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.002304504, F=4.713891676, G=24.61868894
[90] A="Nicaragua"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A90)   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40166291.44, C=67604915.52, D=23262123.89
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A90)   <- as written in E90  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.051945933, F=8.619391034, G=2.189716181
[91] A="Niger"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A91)   <- as written in B91  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=312654145.8, C=96554821.87, D=78759399.16
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A91)   <- as written in E91  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=102.2598369, F=6.108993165, G=25.25032431
[92] A="Nigeria"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A92)   <- as written in B92  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1526452046, C=1178193186, D=493593429.2
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A92)   <- as written in E92  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=88.95946593, F=38.29627804, G=21.07685482
[93] A="North Macedonia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A93)   <- as written in B93  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=25710430.75, D=8677100.27
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A93)   <- as written in E93  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.088573782, G=1.74635195
[94] A="Pakistan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A94)   <- as written in B94  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=158388138.2, C=120810074.1, D=571650505.9
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A94)   <- as written in E94  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=1.799120237, F=1.762609708, G=28.01619815
[95] A="Palestine"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A95)   <- as written in B95  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=9876140.25, D=2079052.95
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A95)   <- as written in E95  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.274698142, G=0.49799569
[96] A="Panama"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A96)   <- as written in B96  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=3877866.26, D=553816.54
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A96)   <- as written in E96  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.001040869, F=12.98974943, G=4.526759466
[97] A="Papua New Guinea"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A97)   <- as written in B97  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=194027667.7, C=41843627.47, D=43635791.63
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A97)   <- as written in E97  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=9.406390327, F=38.81380581, G=15.58963413
[98] A="Paraguay"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A98)   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2782935.98, C=39436710.92, D=23039459.07
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A98)   <- as written in E98  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=8.22890717, G=3.487736908
[99] A="Peru"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A99)   <- as written in B99  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=84397650.51, D=98199651.09
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A99)   <- as written in E99  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.056530507, F=7.062872405, G=5.716245323
[100] A="Philippines"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A100)   <- as written in B100  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=112414801.3, C=73151409.21, D=460973549.2
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A100)   <- as written in E100  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.040625317, F=4.656995386, G=26.02139452
[101] A="Romania"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A101)   <- as written in B101  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=37671804.79, D=52041784.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A101)   <- as written in E101  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.739065217, G=4.892350418
[102] A="Russian Federation"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A102)   <- as written in B102  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=292907651.7, D=106558261.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A102)   <- as written in E102  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=12.7330094, G=5.440559795
[103] A="Rwanda"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A103)   <- as written in B103  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=373630608.6, C=1002526033, D=116325699
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A103)   <- as written in E103  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=26.6849346, F=24.15694323, G=31.21130063
[104] A="Sao Tome and Principe"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A104)   <- as written in B104  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=20736826.75, C=3486157.82, D=2843418.22
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A104)   <- as written in E104  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=6.025925097, F=0.141127195, G=9.616320077
[105] A="Senegal"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A105)   <- as written in B105  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=166609154, C=179855756.6, D=28836701.54
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A105)   <- as written in E105  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=44.53215403, F=10.59127155, G=24.66040319
[106] A="Serbia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A106)   <- as written in B106  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=33508374.25, D=9972809.94
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A106)   <- as written in E106  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.547195703, G=1.465069771
[107] A="Sierra Leone"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A107)   <- as written in B107  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=71139673.26, C=149072344.7, D=15214215.44
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A107)   <- as written in E107  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=141.4308738, F=33.77568994, G=30.28628298
[108] A="Solomon Islands"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A108)   <- as written in B108  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13906031.65, C=0, D=8228494.58
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A108)   <- as written in E108  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=13.20556428, F=6.188196414, G=6.655601199
[109] A="Somalia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A109)   <- as written in B109  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=163277193.5, C=122723577.1, D=130567016.6
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A109)   <- as written in E109  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=19.16446496, F=15.67217206, G=99.39748654
[110] A="South Africa"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A110)   <- as written in B110  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=553493737.3, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A110)   <- as written in E110  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.834025238, F=258.7780307, G=35.59109489
[111] A="South Sudan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A111)   <- as written in B111  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=274556009.7, C=119414516.6, D=79596122.69
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A111)   <- as written in E111  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=55.03967996, F=47.30040571, G=47.2593992
[112] A="Sri Lanka"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A112)   <- as written in B112  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=42697944.89, C=24577168.16, D=27448544.9
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A112)   <- as written in E112  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.173836571, G=3.995207058
[113] A="Sudan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A113)   <- as written in B113  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=521164472.7, C=218673547.1, D=95489210.95
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A113)   <- as written in E113  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=5.727917444, F=12.63189206, G=2.719549733
[114] A="Suriname"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A114)   <- as written in B114  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=15566218.99, C=9821314.15, D=3260336
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A114)   <- as written in E114  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.066529877, F=17.43860401, G=1.774730954
[115] A="Syrian Arab Republic"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A115)   <- as written in B115  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=2526007.66, D=8283978.61
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A115)   <- as written in E115  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.099797677, G=0.553699191
[116] A="Tajikistan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A116)   <- as written in B116  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=18221969.29, C=98551286.69, D=85206113.3
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A116)   <- as written in E116  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.632342256, G=7.828162795
[117] A="Tanzania (United Republic)"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A117)   <- as written in B117  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=926443114.7, C=1658471576, D=125211348.7
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A117)   <- as written in E117  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=29.98878211, F=47.80935405, G=35.55108594
[118] A="Thailand"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A118)   <- as written in B118  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82983487.58, C=287390159.6, D=58962474.71
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A118)   <- as written in E118  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.001572409, F=24.55333363, G=11.08900859
[119] A="Timor-Leste"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A119)   <- as written in B119  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36855688.08, C=26791423.69, D=22653627.29
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A119)   <- as written in E119  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.005133442, F=17.79869742, G=22.36653574
[120] A="Togo"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A120)   <- as written in B120  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=185284634.2, C=217167755.9, D=17281822.07
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A120)   <- as written in E120  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=68.62550801, F=43.52272873, G=26.81148311
[121] A="Tunisia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A121)   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=34625743.67, D=4778773.68
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A121)   <- as written in E121  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=1.277219205, G=1.044699812
[122] A="Türkiye"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A122)   <- as written in B122  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=3272762.62, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A122)   <- as written in E122  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0.278052369, G=1.024051293
[123] A="Turkmenistan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A123)   <- as written in B123  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=0, D=33861629.36
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A123)   <- as written in E123  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=2.072911981, G=8.589692578
[124] A="Uganda"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A124)   <- as written in B124  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=802366216.3, C=993483414.5, D=91297245.95
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A124)   <- as written in E124  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=54.93134755, F=50.49452435, G=33.77010262
[125] A="Ukraine"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A125)   <- as written in B125  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=362796745.3, D=60065489.01
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A125)   <- as written in E125  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=15.08339368, G=9.180378485
[126] A="Uruguay"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A126)   <- as written in B126  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0, C=3455733.33, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A126)   <- as written in E126  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=5.162081912, G=1.627456998
[127] A="Uzbekistan"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A127)   <- as written in B127  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5163039.82, C=90348754.37, D=97553945
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A127)   <- as written in E127  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=1.735792614, G=7.259868739
[128] A="Venezuela"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A128)   <- as written in B128  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=30292545.36, C=0, D=0
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A128)   <- as written in E128  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=2.375853034, F=6.591154722, G=2.94247618
[129] A="Viet Nam"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A129)   <- as written in B129  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=62614867.42, C=263921167.5, D=206601391.5
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A129)   <- as written in E129  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0.061680213, F=6.640286061, G=19.38362266
[130] A="Yemen"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A130)   <- as written in B130  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=47058789.22, C=16162251.66, D=16390144.03
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A130)   <- as written in E130  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=16.15545718, F=1.100546596, G=3.267327715
[131] A="Zambia"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A131)   <- as written in B131  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=343098911.9, C=656593575.5, D=48422526.21
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A131)   <- as written in E131  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=26.19275368, F=123.5917314, G=38.68990552
[132] A="Zanzibar"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A132)   <- as written in B132  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=30110012.36, C=3594606.5, D=2276773.81
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A132)   <- as written in E132  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=0, F=0, G=0
[133] A="Zimbabwe"
    B:D  =SUMIFS(ByCountry!$C$6:$C$489,ByCountry!$A$6:$A$489,B$4,ByCountry!$B$6:$B$489,$A133)   <- as written in B133  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=317996462.5, C=1586846080, D=131377024.8
    E:G  =SUMIFS('GBD data'!$N$9:$N$386,'GBD data'!$J$9:$J$386,E$4,'GBD data'!$D$9:$D$386,$A133)   <- as written in E133  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=13.77793656, F=138.0483938, G=69.71724147
[134] A="Total"
    B:D  =sum(B5:B133)   <- as written in B134  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1.672665236e+10, C=2.472462586e+10, D=8906010859
    E:G  =AVERAGE(E5:E133)   <- as written in E134  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=17.21384603, F=30.70280651, G=19.34149817
[136] A="Global Fund programs"
[137] A="Weighted average of burden"
    E:G  =AVERAGE.WEIGHTED(E5,B5,E6,B6,E7,B7,E8,B8,E9,B9,E10,B10,E11,B11,E12,B12,E13,B13,E14,B14,E15,B15,E16,B16,E17,B17,E18,B18,E19,B19,E20,B20,E21,B21,E22,B22,E23,B23,E24,B24,E25,B25,E26,B26,E27,B27,E28,B28,E29,B29,E30,B30,E31,B31,E32,B32,E33,B33,E34,B34,E35,B35,E36,B36,E37,B37,E38,B38,E39,B39,E40,B40,E41,B41,E42,B42,E43,B43,E44,B44,E45,B45,E46,B46,E47,B47,E48,B48,E49,B49,E50,B50,E51,B51,E52,B52,E53,B53,E54,B54,E55,B55,E56,B56,E57,B57,E58,B58,E59,B59,E60,B60,E61,B61,E62,B62,E63,B63,E64,B64,E65,B65,E66,B66,E67,B67,E68,B68,E69,B69,E70,B70,E71,B71,E72,B72,E73,B73,E74,B74,E75,B75,E76,B76,E77,B77,E78,B78,E79,B79,E80,B80,E81,B81,E82,B82,E83,B83,E84,B84,E85,B85,E86,B86,E87,B87,E88,B88,E89,B89,E90,B90,E91,B91,E92,B92,E93,B93,E94,B94,E95,B95,E96,B96,E97,B97,E98,B98,E99,B99,E100,B100,E101,B101,E102,B102,E103,B103,E104,B104,E105,B105,E106,B106,E107,B107,E108,B108,E109,B109,E110,B110,E111,B111,E112,B112,E11…   <- Google-only formula recovered from the export wrapper, as in E137; the stored result is all the export keeps  fmt 0.0
        values: E=48.37519776, F=60.12143769, G=25.52216701
[139] A="GiveWell programs"
[140] A="AMF in DRC"
    E  =E34   <- as written in E140  fmt 0.0
        values: E=65.19888812
[141] A="SMC in Burkina Faso"
    E  =E22   <- as written in E141  fmt 0.0
        values: E=115.9219534
[142] A="Screen-and-treat in India"
    E  =G60   <- as written in E142  fmt 0.0
        values: E=30.38984995
[144] A="Calculations"
[145] A="Burden adjustment for AMF/IRS CEA" | I="Note: This calculation is weighted according to non-public Global Fund data."
    E  =$E$137/E140*(1-0.43)+0.43   <- as written in E145  fmt 0%
        values: E=0.8529192172
[146] A="Burden adjustment for SMC CEA" | I="Note: This calculation is weighted according to non-public Global Fund data."
    E  =$E$137/E141*(1-0.43)+0.43   <- as written in E146  fmt 0%
        values: E=0.6678657529
[147] A="Burden adjustment for TB CEA" | I="Note: This calculation is weighted according to non-public Global Fund data."
    E  =G137/E142   <- as written in E147  fmt 0%
        values: E=0.839825371
```
