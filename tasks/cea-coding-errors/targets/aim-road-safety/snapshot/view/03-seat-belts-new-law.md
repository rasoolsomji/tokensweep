# Seat belts - New law

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Mexico"
[2] A="Inputs" | B="Expected" | C="Description"
[3] A="Fixed charity costs" | C="Fixed costs of starting the charity. $125k set up costs assumed."
    B  ='Seat belts - Improved law'!B3   <- as written in B3  fmt "$"#,##0
        values: B=125000
[4] A="Ongoing charity costs" | C="Costs roughly based on 4 staff members plus additional buffer."
    B  ='Seat belts - Improved law'!B4   <- as written in B4  fmt "$"#,##0
        values: B=225000
[5] A="Charity years operating" | C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=7
[6] A="Stopping point if charity is unsuccessful" | C="If after 4 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=4
[7] A="Ongoing cost of road traffic safety enforcement for government" | C="See calculations tab"
    B  =Calculations!B14   <- as written in B7  fmt [$$]#,##0.00
        values: B=1416294.54
[8] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[9] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are a few known organizations working on policy in Mexico - Bloomberg and FICVI, and potentially OISEVI (source)"
    B  entered values: B=0.2  fmt 0.00%
[11] A="Total annual DALYs lost due to motorvehicle injuries" | C="2017 GBD compare"
    B  entered values: B=411202.81  fmt #,##0.00
[12] A="Total annual deaths due to motorvehicle injuries" | C="2017 GBD compare"
    B  entered values: B=7151.13  fmt #,##0.00
[13] A="% of motorvehicle users affected by front seat-belt law" | C="Calculation: 1 - % of motorvehicle users affected by rear seat-belt law"
    B  =1-B18   <- as written in B13  fmt 0%
        values: B=0.85
[14] A="% reduction in fatalities due to seat-belt use in front seat" | C="WHO and ROSPA"
    B  entered values: B=0.45  fmt 0%
[15] A="% of front seat occupants already wearing seat-belt without law" | C="Data from 2016 - Source: 2018 WHO report"
    B  entered values: B=0.49  fmt 0%
[16] A="Expected increase in front seat-belt usage after law introduced" | C="See calculations tab"
    B  =Calculations!B37   <- as written in B16  fmt 0%
        values: B=0.3
[17] A="Enforcement: Expected front seat-belt wearing rate" | C="Calculation: % of front seat occupants already wearing seat-belt without law + expected increase in front seat-belt usage after law introduced"
    B  =Calculations!C23   <- as written in B17  fmt 0%
        values: B=0.7558677171
[18] A="% of motorvehicle users affected by rear seat-belt law" | C="In Mexico there is, on average, 1.3 passengers in a car (including the driver) (source). Assuming a 50% chance of other passengers being in the rear seat, we have 0.25 of every 1.3 are in a rear seat."
    B  =0.5*(1.3-1)   <- as written in B18  fmt 0%
        values: B=0.15
[19] A="% reduction in fatalities due to seat-belt use in rear seat" | C="WHO and ROSPA"
    B  entered values: B=0.25  fmt 0%
[20] A="% of rear seat occupants already wearing seat-belt without law" | C="Data from 2016 - Source: 2018 WHO report"
    B  entered values: B=0.06  fmt 0%
[21] A="Expected increase in rear seat-belt usage after law introduced" | C="Using ratio of current front:rear seat-belt wearing rate"
    B  =B22-B20   <- as written in B21  fmt 0%
        values: B=0.1470270443
[22] A="Enforcement: Expected rear seat-belt wearing rate" | C="See calculations tab"
    B  =Calculations!C30   <- as written in B22  fmt 0%
        values: B=0.2070270443
[23] A="Probability of success" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#"
    B  entered values: B=0.4762  fmt 0%
[24] A="Total annual DALYs averted"
    B  =((B11*B13*B14*B16)+(B11*B18*B19*B21))*B23   <- as written in B24  fmt #,##0.00
        values: B=23549.37334
[25] A="Total annual deaths averted"
    B  =((B12*B13*B14*B16)+(B12*B18*B19*B21))*B23   <- as written in B25  fmt #,##0.00
        values: B=409.5415354
[26] A="Growth considerations"
[27] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=MX"
    B  entered values: B=8346.7  fmt #,##0.00
[28] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B28  fmt 0.00%
        values: B=0.02025
[29] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=MX"
    B  =1076163.32*1000000   <- as written in B29  fmt #,##0
        values: B=1.07616332e+12
[30] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[31] A="% of road traffic injuries from motorvehicles" | C="11% in 2019 (source), ~38.22% from GBD compare 2017"
    B  =AVERAGE(0.11,0.3822)   <- as written in B31  fmt 0%
        values: B=0.2461
[32] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B30*B31   <- as written in B32  fmt 0.0%
        values: B=0.007383
[33] A="Economic benefits"
    B  =B29*((B13*B14*B16)+(B18*B19*B21))*B23*B32   <- as written in B33  fmt #,##0.00
        values: B=455024032.5
[34] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[36] A="Calculations"
[37] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[38] A="Charity costs" [note]
    B  =$B$3   <- as written in B38  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C38  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$23   <- as written in F38  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=107145, G=107145, H=107145
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[39] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$7*$B$23   <- as written in E39  fmt [$$]#,##0.00
        values: E=674439.4599, F=674439.4599, G=674439.4599, H=674439.4599, I=674439.4599, J=674439.4599, K=674439.4599, L=674439.4599, M=674439.4599, N=674439.4599, O=674439.4599, P=674439.4599, Q=674439.4599, R=674439.4599, S=674439.4599, T=674439.4599, U=674439.4599, V=674439.4599, W=674439.4599, X=674439.4599, Y=674439.4599, Z=674439.4599, AA=674439.4599, AB=674439.4599, AC=674439.4599, AD=674439.4599, AE=674439.4599, AF=674439.4599, AG=674439.4599, AH=674439.4599, AI=674439.4599, AJ=674439.4599, AK=674439.4599, AL=674439.4599, AM=674439.4599, AN=674439.4599, AO=674439.4599, AP=674439.4599, AQ=674439.4599, AR=674439.4599, AS=674439.4599, AT=674439.4599, AU=674439.4599, AV=674439.4599, AW=674439.4599, AX=674439.4599, AY=674439.4599
[40] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$24   <- as written in E40  fmt #,##0.00
        values: E=23549.37334, F=23549.37334, G=23549.37334, H=23549.37334, I=23549.37334, J=23549.37334, K=23549.37334, L=23549.37334, M=23549.37334, N=23549.37334, O=23549.37334, P=23549.37334, Q=23549.37334, R=23549.37334, S=23549.37334, T=23549.37334, U=23549.37334, V=23549.37334, W=23549.37334, X=23549.37334, Y=23549.37334, Z=23549.37334, AA=23549.37334, AB=23549.37334, AC=23549.37334, AD=23549.37334, AE=23549.37334, AF=23549.37334, AG=23549.37334, AH=23549.37334, AI=23549.37334, AJ=23549.37334, AK=23549.37334, AL=23549.37334, AM=23549.37334, AN=23549.37334, AO=23549.37334, AP=23549.37334, AQ=23549.37334, AR=23549.37334, AS=23549.37334, AT=23549.37334, AU=23549.37334, AV=23549.37334, AW=23549.37334, AX=23549.37334, AY=23549.37334
[41] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E37), E40*($B$27*$B$34*(1+$B$28)^E37), 0)   <- as written in E41  fmt [$$]#,##0.00
        values: E=596318941.1, F=608394399.6, G=620714386.2, H=633283852.5, I=646107850.6, J=659191534.5, K=672540163.1, L=686159101.4, M=700053823.2, N=714229913.1, O=728693068.9, P=743449103.5, Q=758503947.9, R=773863652.8, S=789534391.8, T=805522463.2, U=821834293.1, V=838476437.5, W=855455585.4, X=872778561, Y=890452326.9, Z=908483986.5, AA=926880787.2, AB=945650123.1, AC=964799538.1, AD=984336728.8, AE=1004269548, AF=1024606006, AG=1045354277, AH=1066522702, AI=1088119786, AJ=1110154212, AK=1132634835, AL=1155570690, AM=1178970997, AN=1202845159, AO=1227202774, AP=1252053630, AQ=1277407716, AR=1303275222, AS=1329666546, AT=1356592293, AU=1384063287, AV=1412090569, AW=1440685403, AX=1469859282, AY=1499623932
[42] A="Economic benefit" [note]
    B:C  =if(isnumber(B37), if(B37<=round($B$8,0), 0, $B$33*((1+$B$28)^B37)*$B$23), 0)   <- as written in B42  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E37), if(E37<=round($B$8-1,0), 0, $B$33*((1+$B$28)^E37)*$B$23), 0)   <- as written in E42  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=234774075.9, F=239528250.9, G=244378698, H=249327366.7, I=254376245.8, J=259527364.8, K=264782793.9, L=270144645.5, M=275615074.6, N=281196279.9, O=286890504.5, P=292700037.2, Q=298627213, R=304674414.1, S=310844070.9, T=317138663.4, U=323560721.3, V=330112825.9, W=336797610.6, X=343617762.3, Y=350576021.9, Z=357675186.4, AA=364918108.9, AB=372307700.6, AC=379846931.6, AD=387538831.9, AE=395386493.3, AF=403393069.8, AG=411561779.4, AH=419895905.4, AI=428398797.5, AJ=437073873.2, AK=445924619.1, AL=454954592.7, AM=464167423.2, AN=473566813.5, AO=483156541.4, AP=492940461.4, AQ=502922505.8, AR=513106686.5, AS=523497096.9, AT=534097913.1, AU=544913395.8, AV=555947892.1, AW=567205836.9, AX=578691755.1, AY=590410263.2
[44] A="Outputs"
[45] A="Charity – Discounted costs"
    B  =NPV($B$9,38:38)   <- as written in B45  fmt [$$]#,##0.00
        values: B=974737.6031
[46] A="Government - discounted costs"
    B  =NPV($B$9+B10,39:39)   <- as written in B46  fmt [$$]#,##0.00
        values: B=1473835.508
[47] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B46,B45)   <- as written in B47  fmt [$$]#,##0.00
        values: B=2448573.111
[49] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,B40:AY40)   <- as written in B49  fmt #,##0
        values: B=51461.85044
[50] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,B41:AY41)   <- as written in B50  fmt [$$]#,##0.00
        values: B=1423112897
[51] A="Discounted income benefit"
    B  =NPV($B$9+B10,42:42)   <- as written in B51  fmt [$$]#,##0.00
        values: B=560287444.1
[52] A="Total discounted benefit"
    B  =SUM(B50:B51)   <- as written in B52  fmt [$$]#,##0.00
        values: B=1983400341
[54] A="Total discounted benefits minus government costs"
    B  =B52-B46   <- as written in B54  fmt [$$]#,##0.00
        values: B=1981926506
[55] A="Total discounted benefits minus government and charity costs"
    B  =B52-B47   <- as written in B55  fmt [$$]#,##0.00
        values: B=1980951768
[57] A="Total DALYs averted (if campaign is successful)"
    B  =B49/B23   <- as written in B57  fmt #,##0
        values: B=108067.7246
[58] A="Total DALYs averted (expected)"
    B  =B49   <- as written in B58  fmt #,##0
        values: B=51461.85044
[60] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B51   <- as written in B60  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=560287444.1
    D  =B51/B50*B58   <- as written in D60  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=20260.81607
[62] A="Charity cost per life DALY averted (expected)"
    B  =B45/B49   <- as written in B62  fmt "$"#,##0
        values: B=18.94097462
[63] A="Charity + gov cost per life DALY averted (expected)"
    B  =B47/B49   <- as written in B63  fmt "$"#,##0
        values: B=47.58035496
[65] A="Gov cost per life DALY averted"
    B  =B46/B49   <- as written in B65  fmt [$$]#,##0.00
        values: B=28.63938034
[67] A="Charity – benefit-cost ratio"
    B  =B54/B45   <- as written in B67  fmt 0.00
        values: B=2033.292344
[68] A="Total (charity and gov) – benefit-cost ratio"
    B  =B52/B47   <- as written in B68  fmt 0.00
        values: B=810.02292
```
