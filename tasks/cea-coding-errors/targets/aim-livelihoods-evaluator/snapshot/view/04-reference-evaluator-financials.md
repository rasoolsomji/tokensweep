# Reference Evaluator Financials

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Establishing a livelihoods non-profit evaluator"
[2] A="Analysis of main reference evaluator financials"
[3] A="Key"
[4] A="Beginning year of organization" | B="Typically the first year an organization recorded expenses"
[5] A="Figures taken from charts" | B="Used plotdigitizer.com and rounded to the nearest thousand"
[6] A="Figure subjectively estimated" | B="Method is either obvious or explained in formulas"
[8] A="Money moved" | D="Year ->"
    E  entered values: E=2007
    F:U  =E8+1   <- as written in F8
        values: F=2008, G=2009, H=2010, I=2011, J=2012, K=2013, L=2014, M=2015, N=2016, O=2017, P=2018, Q=2019, R=2020, S=2021, T=2022, U=2023
[10] A="GiveWell" | B="Total money moved, US$ (current)" | C="Source"
    E:T  entered values: E=142000, F=380000, G=639000, H=1546977, I=5055063, J=9647986, K=18086832, L=31980463, M=114228958, N=105164347, O=136639594, P=141340797, Q=152212032, R=243737574, S=518121476, T=425224570  fmt #,##0
[11] B="Total money moved, US$ (2023)" | C="Calculation"
    E:T  =E10*_xlfn.xlookup(E$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in E11  fmt #,##0
        values: E=201073.2696, F=527869.3423, G=882251.1822, H=2110296.277, I=6756385.619, J=12659115.15, K=23335114.2, L=40554503.53, M=143517335.8, N=130886793, O=167072119.6, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3
[12] B="Total" | C="Calculation"
    E  =sum(E11:V11)   <- as written in E12  fmt #,##0
        values: E=2175016363
[14] A="Giving Green" | B="Total money moved, US$ (current)" | C="Source"
    R:U  entered values: R=195000, S=2076000, T=5510000, U=10879000  fmt #,##0
[15] B="Total money moved, US$ (2023)" | C="Calculation"
    R:U  =R14*_xlfn.xlookup(R$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in R15  fmt #,##0
        values: R=226320.7256, S=2304512.719, T=5708426.485, U=10879000
[16] B="Total" | C="Calculation"
    E  =sum(E15:V15)   <- as written in E16  fmt #,##0
        values: E=19118259.93
[18] A="Animal Charity Evaluators" | B="Money influenced, US$ (current)" | C="Source & Source"
    K:S  entered values: K=0, L=156000, M=1248000, N=3623000, O=6137000, P=6300000, Q=8900000, R=11000000, S=10800000  fmt #,##0
    T  =12*(11073000/15)+N("In the 15 months from Jan 2022 - Mar 2023 ACE moved US$11,073,000")   <- as written in T18  (pattern 1 of 2 in this row)  fmt #,##0
        values: T=8858400
    U  =(11073000-T18)+N("Three of the fifteen months (Jan 2023 - Mar 2023) of the Jan 2022 - Marc 2023 period in which ACE influenced US$11,073,000") + (9/12)*9572000+N("Nine months of the Apr 2023 - Mar 2024 2023 Financial Year in which ACE influenced US$9,572,000")   <- as written in U18  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=9393600
[19] B="Money influenced, US$ (2023)" | C="Calculation"
    K:U  =K18*_xlfn.xlookup(K$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in K19  fmt #,##0
        values: K=0, L=197823.9824, M=1567987.998, N=4509159.849, O=7503839.612, P=7530479.456, Q=10465714.19, R=12766810.16, S=11988794.49, T=9177409.287, U=9393600
[20] B="Total" | C="Calculation"
    E  =sum(E19:V19)   <- as written in E20  fmt #,##0
        values: E=75101619.03
[21] A="Money moved (first five years)"
    E:U  entered values: E=1, F=2, G=3, H=4, I=5, J=6, K=7, L=8, M=9, N=10, O=11, P=12, Q=13, R=14, S=15, T=16, U=17
[23] A="GiveWell" | B="Total money moved, US$ (2023)"
    E:U  =E11   <- as written in E23  fmt #,##0
        values: E=201073.2696, F=527869.3423, G=882251.1822, H=2110296.277, I=6756385.619, J=12659115.15, K=23335114.2, L=40554503.53, M=143517335.8, N=130886793, O=167072119.6, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3, U=
[24] A="Giving Green" | B="Total money moved, US$ (2023)"
    E:U  =R15   <- as written in E24  fmt #,##0
        values: E=226320.7256, F=2304512.719, G=5708426.485, H=10879000, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=
[25] A="Animal Charity Evaluators" | B="Money influenced, US$ (2023)"
    E:U  =K19   <- as written in E25  fmt #,##0
        values: E=0, F=197823.9824, G=1567987.998, H=4509159.849, I=7503839.612, J=7530479.456, K=10465714.19, L=12766810.16, M=11988794.49, N=9177409.287, O=9393600, P=, Q=, R=, S=, T=, U=
[28] A="Min" | B="US$ (2023)"
    E:U  =min(E23:E25)   <- as written in E28  fmt #,##0
        values: E=0, F=197823.9824, G=882251.1822, H=2110296.277, I=6756385.619, J=7530479.456, K=10465714.19, L=12766810.16, M=11988794.49, N=9177409.287, O=9393600, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3, U=0
[29] A="Max" | B="US$ (2023)"
    E:U  =max(E23:E25)   <- as written in E29  fmt #,##0
        values: E=226320.7256, F=2304512.719, G=5708426.485, H=10879000, I=7503839.612, J=12659115.15, K=23335114.2, L=40554503.53, M=143517335.8, N=130886793, O=167072119.6, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3, U=0
[30] A="Mean" | B="US$ (2023)"
    E:U  =average(E23:E25)   <- as written in E30  fmt #,##0
        values: E=142464.6651, F=1010068.681, G=2719555.221, H=5832818.709, I=7130112.616, J=10094797.3, K=16900414.2, L=26660656.84, M=77753065.17, N=70032101.15, O=88232859.8, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3, U=#DIV/0!
[31] A="Median" | B="US$ (2023)"
    E:U  =median(E23:E25)   <- as written in E31  fmt #,##0
        values: E=201073.2696, F=527869.3423, G=1567987.998, H=4509159.849, I=7130112.616, J=10094797.3, K=16900414.2, L=26660656.84, M=77753065.17, N=70032101.15, O=88232859.8, P=168946661.6, Q=178989620.6, R=282886485.2, S=575152953.4, T=440537785.3, U=#NUM!
[33] A="Operating costs" | D="Year ->"
    E  entered values: E=2007
    F:U  =E33+1   <- as written in F33
        values: F=2008, G=2009, H=2010, I=2011, J=2012, K=2013, L=2014, M=2015, N=2016, O=2017, P=2018, Q=2019, R=2020, S=2021, T=2022, U=2023
[35] A="GiveWell" | B="US$ (current)" | C="Source"
    E:T  entered values: E=106000, F=200000, G=253000, H=325000, I=375000, J=560000, K=960000, L=1800000, M=3820493, N=6458056, O=5401854, P=4580051, Q=6029273, R=8686765, S=11315469, T=14166724  fmt #,##0
[36] B="US$ (2023)" | C="Calculation"
    E:T  =E35*_xlfn.xlookup(E$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in E36  fmt #,##0
        values: E=150096.9477, F=277825.9696, G=349310.7184, H=443346.1455, I=501209.3039, J=734775.5772, K=1238564.589, L=2282584.412, M=4800069.847, N=8037650.24, O=6604961.06, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
[37] B="Total" | C="Calculation"
    E  =sum(E36:V36)   <- as written in E37  fmt #,##0
        values: E=75304880.68
[39] A="Giving Green" | B="US$ (current)" | C="Source"
    R:U  entered values: R=60000, S=140000, T=615000, U=592000  fmt #,##0
[40] B="US$ (2023)" | C="Calculation"
    R:U  =R39*_xlfn.xlookup(R$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in R40  fmt #,##0
        values: R=69637.14634, S=155410.299, T=637147.4207, U=592000
[41] B="Total" | C="Calculation"
    E  =sum(E40:V40)   <- as written in E41  fmt #,##0
        values: E=1454194.866
[43] A="Animal Charity Evaluators" | B="US$ (current)" | C="Source & Source"
    K:M,O:S  entered values: K=42688.28, L=90545, M=139074, O=625969, P=868411, Q=966106, R=975014, S=1112914  fmt #,##0
    N  entered values: N=356681
    T  =12*(1428940/15)+N("In the 15 months from Jan 2022 - Mar 2023 ACE spent US$1,428,940")   <- as written in T43  (pattern 1 of 2 in this row)  fmt #,##0
        values: T=1143152
    U  =(1428940*(3/15))+N("Three of the fifteen months (Jan 2023 - Mar 2023) of the Jan 2022 - Marc 2023 period in which ACE spent US$1,428,940") + (9/12)*1617036+N("Nine months of the Apr 2023 - Mar 2024 2023 Financial Year for which ACE spent US$1,617,036")   <- as written in U43  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1498565
[44] B="US$ (2023)" | C="Calculation"
    K:U  =K43*_xlfn.xlookup(K$8,'US GDP deflator'!$E:$E,'US GDP deflator'!$G:$G)   <- as written in K44  fmt #,##0
        values: K=55075.19995, L=114820.3365, M=174732.6625, N=443922.6178, O=765385.5268, P=1038023.999, Q=1136066.21, R=1131619.877, S=1235416.41, T=1184319.265, U=1498565
[45] B="Total" | C="Calculation"
    E  =sum(E44:V44)   <- as written in E45  fmt #,##0
        values: E=8777947.106
[46] A="Operating costs (first five years)"
    E:U  entered values: E=1, F=2, G=3, H=4, I=5, J=6, K=7, L=8, M=9, N=10, O=11, P=12, Q=13, R=14, S=15, T=16, U=17
[48] A="GiveWell" | B="US$ (2023)"
    E:T  =E36   <- as written in E48  fmt #,##0
        values: E=150096.9477, F=277825.9696, G=349310.7184, H=443346.1455, I=501209.3039, J=734775.5772, K=1238564.589, L=2282584.412, M=4800069.847, N=8037650.24, O=6604961.06, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
[49] A="Giving Green" | B="US$ (2023)"
    E:T  =R40   <- as written in E49  fmt #,##0
        values: E=69637.14634, F=155410.299, G=637147.4207, H=592000, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=
[50] A="Animal Charity Evaluators" | B="US$ (2023)"
    E:T  =K44   <- as written in E50  fmt #,##0
        values: E=55075.19995, F=114820.3365, G=174732.6625, H=443922.6178, I=765385.5268, J=1038023.999, K=1136066.21, L=1131619.877, M=1235416.41, N=1184319.265, O=1498565, P=, Q=, R=, S=, T=
[53] A="Min" | B="US$ (2023)"
    E:T  =min(E48:E50)   <- as written in E53  fmt #,##0
        values: E=55075.19995, F=114820.3365, G=174732.6625, H=443346.1455, I=501209.3039, J=734775.5772, K=1136066.21, L=1131619.877, M=1235416.41, N=1184319.265, O=1498565, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
[54] A="Max" | B="US$ (2023)"
    E:T  =max(E48:E50)   <- as written in E54  fmt #,##0
        values: E=150096.9477, F=277825.9696, G=637147.4207, H=592000, I=765385.5268, J=1038023.999, K=1238564.589, L=2282584.412, M=4800069.847, N=8037650.24, O=6604961.06, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
[55] A="Mean" | B="US$ (2023)"
    E:T  =average(E48:E50)   <- as written in E55  fmt #,##0
        values: E=91603.09801, F=182685.535, G=387063.6005, H=493089.5878, I=633297.4153, J=886399.7882, K=1187315.399, L=1707102.145, M=3017743.129, N=4610984.753, O=4051763.03, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
[56] A="Median" | B="US$ (2023)"
    E:T  =median(E48:E50)   <- as written in E56  fmt #,##0
        values: E=69637.14634, F=155410.299, G=349310.7184, H=443922.6178, I=633297.4153, J=886399.7882, K=1187315.399, L=1707102.145, M=3017743.129, N=4610984.753, O=4051763.03, P=5474599.994, Q=7089960.448, R=10082025.43, S=12561003, T=14676897
```
