# Speed limits - Improved law (wi

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Brazil"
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
[8] A="Cost of speed bumps" | C="See calculations tab for cost per speed bump. 5000 speed bumps assumed because the UK has 42000 speed bumps, Brazil has about 25% more cars that the UK, and because speed bumps are already fairly common in Brazil."
    B  =Calculations!C70*5000   <- as written in B8  fmt [$$]#,##0.00
        values: B=32375000
[9] A="Cost of speed cameras" | C="Brazil already enforces current speed limits with "automated" enforcement - this includes fixed cameras are installed in a specific location and mobile cameras are installed in police vehicles, and are operated by trained police officers - so could just use existing infrastructure. Source: WHO 2018 report and 2017 managing speed report"
    B  entered values: B=0  fmt [$$]#,##0.00
[10] A="Total annual costs for governments"
    B  =B7+B8+B9   <- as written in B10  fmt [$$]#,##0.00
        values: B=33791294.54
[11] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[12] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[13] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are a few known organizations working on policy in Brazil - Bloomberg and FICVI, and potentially OISEVI (source)"
    B  entered values: B=0.2  fmt 0.00%
[14] A="Total annual DALYs lost due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=2390360.91  fmt #,##0.00
[15] A="Total annual deaths due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=46281.89  fmt #,##0.00
[16] A="% of road traffic accidents due to speeding" | C="https://extranet.who.int/roadsafety/death-on-the-roads/#speed"
    B  entered values: B=0.4  fmt 0%
[17] A="Total annual DALYs lost due to speeding"
    B  =B14*B16   <- as written in B17  fmt #,##0.00
        values: B=956144.364
[18] A="Total annual deaths due to speed"
    B  =B15*B16   <- as written in B18  fmt #,##0.00
        values: B=18512.756
[19] A="Current speed limit (km/h)" | C="WHO 2018 global status report"
    B  entered values: B=80  fmt #,##0
[20] A="Proposed speed limit (km/h)" | C="WHO 2018 global status report"
    B  entered values: B=50  fmt #,##0
[21] A="Reduction in speed due of speed limits" | C="2nd edition of The Handbook of Road Safety Measures ("Traffic Control", page 445)"
    B  entered values: B=0.25  fmt 0%
[22] A="Reduction in speed due to speed bumps" | C="https://www.mdpi.com/2313-576X/4/1/10/pdf"
    B  entered values: B=0.2  fmt 0%
[23] A="Reduction in speed due to speed cameras" | C="Not using any new speed cameras."
    B  entered values: B=0  fmt 0%
[24] A="% reduction in fatalities" | C="Calculated using the "Power Model of Speed" formula from Elvik, Christensen, and Amundsen (2004)"
    B  =1-(((B19-((B19-B20)*(B21+B22)))/B19)^4)   <- as written in B24  fmt 0%
        values: B=0.5225513901
[25] A="Probability of success" | C="Decreased probability of success compared to other CEAs due to increase in costs to government"
    B  entered values: B=0.05  fmt 0%
[26] A="Total annual DALYs averted" | C="Calculation: DALYs lost * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B17*B24*B25   <- as written in B26  fmt #,##0.00
        values: B=24981.72833
[27] A="Total annual deaths averted" | C="Calculation: Death rate * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B18*B24*B25   <- as written in B27  fmt #,##0.00
        values: B=483.6933191
[28] A="Growth considerations"
[29] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=BR"
    B  entered values: B=6796.84  fmt #,##0.00
[30] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B30  fmt 0.00%
        values: B=0.02025
[31] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=BR"
    B  =1444733.26*1000000   <- as written in B31  fmt #,##0
        values: B=1.44473326e+12
[32] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[33] A="% of road traffic injuries from speeding" | C="45% in 2016 (from WHO 2018 report), ~61.82% from GBD compare 2017"
    B  =B16   <- as written in B33  fmt 0%
        values: B=0.4
[34] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B32*B33   <- as written in B34  fmt 0%
        values: B=0.012
[35] A="Economic benefits" | C="Calculation: Motorvehicle injuries economic impact (% of GDP) * Country GDP * Expected seat-belt wearing rate * % reduction in fatalities due to rear seat belt use * probability of success * % of motorvehicle users affected by rear sear-belt law * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B34*B31*B24*B25   <- as written in B35  fmt #,##0.00
        values: B=452968424
[36] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[38] A="Calculations"
[39] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[40] A="Charity costs" [note]
    B  =$B$3   <- as written in B40  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C40  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$25   <- as written in F40  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=11250, G=11250, H=11250
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[41] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$10*$B$25   <- as written in E41  fmt [$$]#,##0.00
        values: E=1689564.727, F=1689564.727, G=1689564.727, H=1689564.727, I=1689564.727, J=1689564.727, K=1689564.727, L=1689564.727, M=1689564.727, N=1689564.727, O=1689564.727, P=1689564.727, Q=1689564.727, R=1689564.727, S=1689564.727, T=1689564.727, U=1689564.727, V=1689564.727, W=1689564.727, X=1689564.727, Y=1689564.727, Z=1689564.727, AA=1689564.727, AB=1689564.727, AC=1689564.727, AD=1689564.727, AE=1689564.727, AF=1689564.727, AG=1689564.727, AH=1689564.727, AI=1689564.727, AJ=1689564.727, AK=1689564.727, AL=1689564.727, AM=1689564.727, AN=1689564.727, AO=1689564.727, AP=1689564.727, AQ=1689564.727, AR=1689564.727, AS=1689564.727, AT=1689564.727, AU=1689564.727, AV=1689564.727, AW=1689564.727, AX=1689564.727, AY=1689564.727
[42] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$26   <- as written in E42  fmt #,##0.00
        values: E=24981.72833, F=24981.72833, G=24981.72833, H=24981.72833, I=24981.72833, J=24981.72833, K=24981.72833, L=24981.72833, M=24981.72833, N=24981.72833, O=24981.72833, P=24981.72833, Q=24981.72833, R=24981.72833, S=24981.72833, T=24981.72833, U=24981.72833, V=24981.72833, W=24981.72833, X=24981.72833, Y=24981.72833, Z=24981.72833, AA=24981.72833, AB=24981.72833, AC=24981.72833, AD=24981.72833, AE=24981.72833, AF=24981.72833, AG=24981.72833, AH=24981.72833, AI=24981.72833, AJ=24981.72833, AK=24981.72833, AL=24981.72833, AM=24981.72833, AN=24981.72833, AO=24981.72833, AP=24981.72833, AQ=24981.72833, AR=24981.72833, AS=24981.72833, AT=24981.72833, AU=24981.72833, AV=24981.72833, AW=24981.72833, AX=24981.72833, AY=24981.72833
[43] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E39), E42*($B$29*$B$36*(1+$B$30)^E39), 0)   <- as written in E43  fmt [$$]#,##0.00
        values: E=515126595.7, F=525557909.3, G=536200456.9, H=547058516.2, I=558136451.2, J=569438714.3, K=580969848.3, L=592734487.7, M=604737361.1, N=616983292.6, O=629477204.3, P=642224117.7, Q=655229156.1, R=668497546.5, S=682034621.8, T=695845822.9, U=709936700.8, V=724312919, W=738980255.6, X=753944605.8, Y=769211984, Z=784788526.7, AA=800680494.4, AB=816894274.4, AC=833436383.4, AD=850313470.2, AE=867532318, AF=885099847.4, AG=903023119.3, AH=921309337.5, AI=939965851.6, AJ=959000160.1, AK=978419913.3, AL=998232916.6, AM=1018447133, AN=1039070688, AO=1060111869, AP=1081579134, AQ=1103481112, AR=1125826604, AS=1148624593, AT=1171884241, AU=1195614897, AV=1219826099, AW=1244527577, AX=1269729261, AY=1295441278
[44] A="Economic benefit" [note]
    B:D  =if(isnumber(B39), if(B39<=round($B$11,0), 0, $B$35*((1+$B$30)^B39)*$B$25), 0)   <- as written in B44  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E39), if(E39<=round($B$11-1,0), 0, $B$35*((1+$B$30)^E39)), 0)   <- as written in E44  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=490788460.1, F=500726926.4, G=510866646.6, H=521211696.2, I=531766233.1, J=542534499.3, K=553520822.9, L=564729619.6, M=576165394.4, N=587832743.6, O=599736356.7, P=611881017.9, Q=624271608.5, R=636913108.6, S=649810599, T=662969263.6, U=676394391.2, V=690091377.6, W=704065728, X=718323059, Y=732869101, Z=747709700.3, AA=762850821.7, AB=778298550.8, AC=794059096.5, AD=810138793.2, AE=826544103.8, AF=843281621.9, AG=860358074.7, AH=877780325.7, AI=895555377.3, AJ=913690373.7, AK=932192603.8, AL=951069504, AM=970328661.5, AN=989977816.9, AO=1010024868, AP=1030477871, AQ=1051345048, AR=1072634785, AS=1094355640, AT=1116516341, AU=1139125797, AV=1162193095, AW=1185727505, AX=1209738487, AY=1234235691
[46] A="Outputs"
[47] A="Charity – Discounted costs"
    B  =NPV($B$12,40:40)   <- as written in B47  fmt [$$]#,##0.00
        values: B=747259.3731
[48] A="Government - discounted costs"
    B  =NPV($B$12,41:41)   <- as written in B48  fmt [$$]#,##0.00
        values: B=31606845.46
[49] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B47:B48)   <- as written in B49  fmt [$$]#,##0.00
        values: B=32354104.84
[51] A="Discounted health benefit (DALYS)"
    B  =NPV($B$12+$B$13,42:42)   <- as written in B51  fmt #,##0.00
        values: B=54591.9396
[52] A="Discounted health benefit"
    B  =NPV($B$12+$B$13,43:43)   <- as written in B52  fmt [$$]#,##0.00
        values: B=1229347672
[53] A="Discounted income benefit"
    B  =NPV($B$12+$B$13,44:44)   <- as written in B53  fmt [$$]#,##0.00
        values: B=1171264803
[54] A="Total discounted benefit"
    B  =SUM(B52:B53)   <- as written in B54  fmt [$$]#,##0.00
        values: B=2400612476
[56] A="Total discounted benefits minus government costs"
    B  =B54-B48   <- as written in B56  fmt [$$]#,##0.00
        values: B=2369005630
[57] A="Total discounted benefits minus government and charity costs"
    B  =B54-B49   <- as written in B57  fmt [$$]#,##0.00
        values: B=2368258371
[59] A="Total DALYs averted (if campaign is successful)"
    B  =B26/B25   <- as written in B59  fmt #,##0
        values: B=499634.5665
[60] A="Total DALYs averted (expected)"
    B  =B26   <- as written in B60  fmt #,##0
        values: B=24981.72833
[62] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B53   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1171264803
    D  =B53/B52*B60   <- as written in D62  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=23801.41906
[64] A="Charity cost per life DALY averted (expected)"
    B  =B47/B51   <- as written in B64  fmt #,##0
        values: B=13.68808983
[65] A="Charity + gov cost per life DALY averted (expected)"
    B  =B49/B51   <- as written in B65  fmt #,##0
        values: B=592.653514
[67] A="Gov cost per life DALY averted"
    B  =B48/B51   <- as written in B67  fmt [$$]#,##0.00
        values: B=578.9654241
[69] A="Charity – benefit-cost ratio"
    B  =B56/B47   <- as written in B69  fmt #,##0.00
        values: B=3170.258836
[70] A="Total (charity and gov) – benefit-cost ratio"
    B  =B54/B49   <- as written in B70  fmt #,##0.00
        values: B=74.19808051
```
