# Speed limit-Improved law (witho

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
[8] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[9] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are a few known organizations working on policy in Brazil - Bloomberg and FICVI, and potentially OISEVI (source)"
    B  entered values: B=0.2  fmt 0.00%
[11] A="Total annual DALYs lost due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=2390360.91  fmt #,##0.00
[12] A="Total annual deaths due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=46281.89  fmt #,##0.00
[13] A="% of road traffic accidents due to speeding" | C="https://extranet.who.int/roadsafety/death-on-the-roads/#speed"
    B  entered values: B=0.4  fmt 0%
[14] A="Total annual DALYs lost due to speeding"
    B  =B11*B13   <- as written in B14  fmt #,##0.00
        values: B=956144.364
[15] A="Total annual deaths due to speed"
    B  =B12*B13   <- as written in B15  fmt #,##0.00
        values: B=18512.756
[16] A="Current speed limit (km/h)" | C="WHO 2018 global status report"
    B  entered values: B=80  fmt #,##0
[17] A="Proposed speed limit (km/h)" | C="WHO 2018 global status report"
    B  entered values: B=50  fmt #,##0
[18] A="% reduction in speed of speed limit change" | C="2nd edition of The Handbook of Road Safety Measures ("Traffic Control", page 445)"
    B  entered values: B=0.25  fmt 0%
[19] A="% reduction in fatalities" | C="Calculated using the "Power Model of Speed" formula from Elvik, Christensen, and Amundsen (2004)"
    B  =1-(((B16-((B16-B17)*B18))/B16)^4)   <- as written in B19  fmt 0%
        values: B=0.3254842758
[20] A="Probability of success" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#"
    B  entered values: B=0.4762  fmt 0%
[21] A="Total annual DALYs averted" | C="Calculation: DALYs lost * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B14*B19*B20   <- as written in B21  fmt #,##0.00
        values: B=148198.181
[22] A="Total annual deaths averted" | C="Calculation: Death rate * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B15*B19*B20   <- as written in B22  fmt #,##0.00
        values: B=2869.395949
[23] A="Growth considerations"
[24] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=BR"
    B  entered values: B=6796.84  fmt #,##0.00
[25] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B25  fmt 0.00%
        values: B=0.02025
[26] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=BR"
    B  =1444733.26*1000000   <- as written in B26  fmt #,##0
        values: B=1.44473326e+12
[27] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[28] A="% of road traffic injuries from speeding" | C="45% in 2016 (from WHO 2018 report), ~61.82% from GBD compare 2017"
    B  =B13   <- as written in B28  fmt 0%
        values: B=0.4
[29] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B27*B28   <- as written in B29  fmt 0%
        values: B=0.012
[30] A="Economic benefits" | C="Calculation: Motorvehicle injuries economic impact (% of GDP) * Country GDP * Expected seat-belt wearing rate * % reduction in fatalities due to rear seat belt use * probability of success * % of motorvehicle users affected by rear sear-belt law * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B29*B26*B19*B20   <- as written in B30  fmt #,##0.00
        values: B=2687127792
[31] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[33] A="Calculations"
[34] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[35] A="Charity costs" [note]
    B  =$B$3   <- as written in B35  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C35  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$20   <- as written in F35  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=107145, G=107145, H=107145
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[36] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$7*$B$20   <- as written in E36  fmt [$$]#,##0.00
        values: E=674439.4599, F=674439.4599, G=674439.4599, H=674439.4599, I=674439.4599, J=674439.4599, K=674439.4599, L=674439.4599, M=674439.4599, N=674439.4599, O=674439.4599, P=674439.4599, Q=674439.4599, R=674439.4599, S=674439.4599, T=674439.4599, U=674439.4599, V=674439.4599, W=674439.4599, X=674439.4599, Y=674439.4599, Z=674439.4599, AA=674439.4599, AB=674439.4599, AC=674439.4599, AD=674439.4599, AE=674439.4599, AF=674439.4599, AG=674439.4599, AH=674439.4599, AI=674439.4599, AJ=674439.4599, AK=674439.4599, AL=674439.4599, AM=674439.4599, AN=674439.4599, AO=674439.4599, AP=674439.4599, AQ=674439.4599, AR=674439.4599, AS=674439.4599, AT=674439.4599, AU=674439.4599, AV=674439.4599, AW=674439.4599, AX=674439.4599, AY=674439.4599
[37] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$21   <- as written in E37  fmt #,##0.00
        values: E=148198.181, F=148198.181, G=148198.181, H=148198.181, I=148198.181, J=148198.181, K=148198.181, L=148198.181, M=148198.181, N=148198.181, O=148198.181, P=148198.181, Q=148198.181, R=148198.181, S=148198.181, T=148198.181, U=148198.181, V=148198.181, W=148198.181, X=148198.181, Y=148198.181, Z=148198.181, AA=148198.181, AB=148198.181, AC=148198.181, AD=148198.181, AE=148198.181, AF=148198.181, AG=148198.181, AH=148198.181, AI=148198.181, AJ=148198.181, AK=148198.181, AL=148198.181, AM=148198.181, AN=148198.181, AO=148198.181, AP=148198.181, AQ=148198.181, AR=148198.181, AS=148198.181, AT=148198.181, AU=148198.181, AV=148198.181, AW=148198.181, AX=148198.181, AY=148198.181
[38] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), E37*($B$24*$B$31*(1+$B$25)^E34), 0)   <- as written in E38  fmt [$$]#,##0.00
        values: E=3055866411, F=3117747705, G=3180882096, H=3245294959, I=3311012182, J=3378060178, K=3446465897, L=3516256831, M=3587461032, N=3660107118, O=3734224287, P=3809842329, Q=3886991636, R=3965703217, S=4046008707, T=4127940383, U=4211531176, V=4296814682, W=4383825180, X=4472597640, Y=4563167742, Z=4655571889, AA=4749847219, AB=4846031626, AC=4944163766, AD=5044283082, AE=5146429815, AF=5250645018, AG=5356970580, AH=5465449234, AI=5576124581, AJ=5689041104, AK=5804244186, AL=5921780131, AM=6041696179, AN=6164040527, AO=6288862347, AP=6416211810, AQ=6546140099, AR=6678699436, AS=6813943099, AT=6951925447, AU=7092701938, AV=7236329152, AW=7382864817, AX=7532367830, AY=7684898278
[39] A="Economic benefit" [note]
    B:D  =if(isnumber(B34), if(B34<=round($B$8,0), 0, $B$30*((1+$B$25)^B34)*$B$20), 0)   <- as written in B39  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E34), if(E34<=round($B$8-1,0), 0, $B$30*((1+$B$25)^E34)*$B$20), 0)   <- as written in E39  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=1386449724, F=1414525331, G=1443169469, H=1472393650, I=1502209622, J=1532629367, K=1563665111, L=1595329330, M=1627634749, N=1660594353, O=1694221388, P=1728529371, Q=1763532091, R=1799243616, S=1835678299, T=1872850785, U=1910776013, V=1949469227, W=1988945979, X=2029222135, Y=2070313883, Z=2112237740, AA=2155010554, AB=2198649518, AC=2243172170, AD=2288596407, AE=2334940484, AF=2382223029, AG=2430463045, AH=2479679922, AI=2529893440, AJ=2581123782, AK=2633391539, AL=2686717718, AM=2741123751, AN=2796631507, AO=2853263295, AP=2911041877, AQ=2969990475, AR=3030132782, AS=3091492971, AT=3154095704, AU=3217966142, AV=3283129956, AW=3349613338, AX=3417443008, AY=3486646229
[41] A="Outputs"
[42] A="Charity – Discounted costs"
    B  =NPV($B$9,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=974737.6031
[43] A="Government - discounted costs"
    B  =NPV($B$9,36:36)   <- as written in B43  fmt [$$]#,##0.00
        values: B=12616802.09
[44] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B42:B43)   <- as written in B44  fmt [$$]#,##0.00
        values: B=13591539.7
[46] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,37:37)   <- as written in B46  fmt #,##0.00
        values: B=323853.7398
[47] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,38:38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=7292813630
[48] A="Discounted income benefit"
    B  =NPV($B$9+$B$10,39:39)   <- as written in B48  fmt [$$]#,##0.00
        values: B=3308757022
[49] A="Total discounted benefit"
    B  =SUM(B47:B48)   <- as written in B49  fmt [$$]#,##0.00
        values: B=1.060157065e+10
[51] A="Total discounted benefits minus government costs"
    B  =B49-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=1.058895385e+10
[52] A="Total discounted benefits minus government and charity costs"
    B  =B49-B44   <- as written in B52  fmt [$$]#,##0.00
        values: B=1.058797911e+10
[54] A="Total DALYs averted (if campaign is successful)"
    B  =B46/B20   <- as written in B54  fmt #,##0
        values: B=680079.252
[55] A="Total DALYs averted (expected)"
    B  =B46   <- as written in B55  fmt #,##0
        values: B=323853.7398
[57] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B48   <- as written in B57  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=3308757022
    D  =B48/B47*B55   <- as written in D57  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=146932.7738
[59] A="Charity cost per life DALY averted (expected)"
    B  =B42/B46   <- as written in B59  fmt [$$]#,##0
        values: B=3.009808081
[60] A="Charity + gov cost per life DALY averted (expected)"
    B  =B44/B46   <- as written in B60  fmt [$$]#,##0
        values: B=41.96814187
[62] A="Gov cost per life DALY averted"
    B  =B43/B46   <- as written in B62  fmt [$$]#,##0.00
        values: B=38.95833379
[64] A="Charity – benefit-cost ratio"
    B  =B51/B42   <- as written in B64  fmt #,##0.00
        values: B=10863.3891
[65] A="Total (charity and gov) – benefit-cost ratio"
    B  =B49/B44   <- as written in B65  fmt #,##0.00
        values: B=780.0124848
```
