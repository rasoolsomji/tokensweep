# Speed limit-Improved law (witho

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Egypt"
[2] A="Inputs" | B="Expected" | C="Description"
[3] A="Fixed charity costs" | C="Fixed costs of starting the charity. $125k set up costs assumed."
    B  entered values: B=125000  fmt "$"#,##0
[4] A="Ongoing charity costs" | C="Costs roughly based on 4 staff members plus additional buffer."
    B  entered values: B=225000  fmt "$"#,##0
[5] A="Charity years operating" | C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=7
[6] A="Stopping point if charity is unsuccessful" | C="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=4
[7] A="Ongoing cost of road traffic safety enforcement for government" | C="See calculations tab"
    B  =Calculations!B14   <- as written in B7  fmt [$$]#,##0.00
        values: B=1416294.54
[8] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[9] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This is quite low as there are no other organizations known to be working on a similar intervention in Egypt (only iRAP working in Egypt, which focuses on road design) and Egypt lacks quite a few road traffic safety laws"
    B  entered values: B=0.075  fmt 0.00%
[11] A="Total annual DALYs lost due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=1485395.6  fmt #,##0.00
[12] A="Total annual deaths due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=26945.54  fmt #,##0.00
[13] A="% of road traffic accidents due to speeding" | C="https://extranet.who.int/roadsafety/death-on-the-roads/#speed"
    B  entered values: B=0.4  fmt 0%
[14] A="Total annual DALYs lost due to speeding"
    B  =B11*B13   <- as written in B14  fmt #,##0.00
        values: B=594158.24
[15] A="Total annual deaths due to speed"
    B  =B12*B13   <- as written in B15  fmt #,##0.00
        values: B=10778.216
[16] A="Current speed limit"
    B  entered values: B=80  fmt #,##0
[17] A="Proposed speed limit"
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
        values: B=92091.92012
[22] A="Total annual deaths averted" | C="Calculation: Death rate * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B15*B19*B20   <- as written in B22  fmt #,##0.00
        values: B=1670.576187
[23] A="Growth considerations"
[24] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=EG"
    B  entered values: B=3547.9  fmt #,##0.00
[25] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B25  fmt 0.00%
        values: B=0.057
[26] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=EG"
    B  =363069245.17*1000   <- as written in B26  fmt #,##0
        values: B=3.630692452e+11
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
        values: B=675289678.9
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
        values: E=92091.92012, F=92091.92012, G=92091.92012, H=92091.92012, I=92091.92012, J=92091.92012, K=92091.92012, L=92091.92012, M=92091.92012, N=92091.92012, O=92091.92012, P=92091.92012, Q=92091.92012, R=92091.92012, S=92091.92012, T=92091.92012, U=92091.92012, V=92091.92012, W=92091.92012, X=92091.92012, Y=92091.92012, Z=92091.92012, AA=92091.92012, AB=92091.92012, AC=92091.92012, AD=92091.92012, AE=92091.92012, AF=92091.92012, AG=92091.92012, AH=92091.92012, AI=92091.92012, AJ=92091.92012, AK=92091.92012, AL=92091.92012, AM=92091.92012, AN=92091.92012, AO=92091.92012, AP=92091.92012, AQ=92091.92012, AR=92091.92012, AS=92091.92012, AT=92091.92012, AU=92091.92012, AV=92091.92012, AW=92091.92012, AX=92091.92012, AY=92091.92012
[38] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), E37*($B$24*$B$31*(1+$B$25)^E34), 0)   <- as written in E38  fmt [$$]#,##0.00
        values: E=1141959966, F=1207051684, G=1275853630, H=1348577287, I=1425446193, J=1506696626, K=1592578333, L=1683355298, M=1779306550, N=1880727024, O=1987928464, P=2101240387, Q=2221011089, R=2347608721, S=2481422418, T=2622863496, U=2772366715, V=2930391618, W=3097423940, X=3273977104, Y=3460593799, Z=3657847646, AA=3866344962, AB=4086726625, AC=4319670042, AD=4565891235, AE=4826147035, AF=5101237416, AG=5392007949, AH=5699352402, AI=6024215489, AJ=6367595771, AK=6730548730, AL=7114190008, AM=7519698838, AN=7948321672, AO=8401376008, AP=8880254440, AQ=9386428943, AR=9921455393, AS=1.048697835e+10, AT=1.108473612e+10, AU=1.171656608e+10, AV=1.238441034e+10, AW=1.309032173e+10, AX=1.383647007e+10, AY=1.462514886e+10
[39] A="Economic benefit" [note]
    B:D  =if(isnumber(B34), if(B34<=round($B$8,0), 0, $B$30*((1+$B$25)^B34)*$B$20), 0)   <- as written in B39  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E34), if(E34<=round($B$8-1,0), 0, $B$30*((1+$B$25)^E34)*$B$20), 0)   <- as written in E39  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=401401926.3, F=424281836.1, G=448465900.8, H=474028457.1, I=501048079.2, J=529607819.7, K=559795465.4, L=591703806.9, M=625430923.9, N=661080486.6, O=698762074.3, P=738591512.6, Q=780691228.8, R=825190628.8, S=872226494.6, T=921943404.8, U=974494178.9, V=1030040347, W=1088752647, X=1150811548, Y=1216407806, Z=1285743051, AA=1359030405, AB=1436495138, AC=1518375361, AD=1604922756, AE=1696403353, AF=1793098345, AG=1895304950, AH=2003337332, AI=2117527560, AJ=2238226631, AK=2365805549, AL=2500656466, AM=2643193884, AN=2793855936, AO=2953105724, AP=3121432750, AQ=3299354417, AR=3487417619, AS=3686200423, AT=3896313847, AU=4118403736, AV=4353152749, AW=4601282456, AX=4863555556, AY=5140778223
[41] A="Outputs"
[42] A="Charity – Discounted costs"
    B  =NPV($B$9,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=974737.6031
[43] A="Government – discounted costs"
    B  =NPV($B$9,36:36)   <- as written in B43  fmt [$$]#,##0.00
        values: B=12616802.09
[44] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B42:B43)   <- as written in B44  fmt [$$]#,##0.00
        values: B=13591539.7
[46] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,37:37)   <- as written in B46  fmt #,##0.00
        values: B=574230.0194
[47] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,38:38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=1.305013143e+10
[48] A="Discounted income benefit"
    B  =NPV($B$9+$B$10,39:39)   <- as written in B48  fmt [$$]#,##0.00
        values: B=4587155460
[49] A="Total discounted benefit"
    B  =SUM(B47:B48)   <- as written in B49  fmt [$$]#,##0.00
        values: B=1.763728689e+10
[51] A="Total discounted benefits minus government costs"
    B  =B49-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=1.762467009e+10
[52] A="Total discounted benefits minus government and charity costs"
    B  =B49-B44   <- as written in B52  fmt [$$]#,##0.00
        values: B=1.762369535e+10
[54] A="Total DALYs averted (if campaign is successful)"
    B  =B46/B20   <- as written in B54  fmt #,##0.00
        values: B=1205858.923
[55] A="Total DALYs averted (expected)"
    B  =B46   <- as written in B55  fmt #,##0.00
        values: B=574230.0194
[57] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B48   <- as written in B57  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=4587155460
    D  =B48/B47*B55   <- as written in D57  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=201843.3594
[59] A="Charity cost per life DALY averted (expected)"
    B  =B42/B46   <- as written in B59  fmt [$$]#,##0.00
        values: B=1.697468907
[60] A="Charity + gov cost per life DALY averted (expected)"
    B  =B44/B46   <- as written in B60  fmt [$$]#,##0.00
        values: B=23.66915563
[62] A="Charity – benefit-cost ratio"
    B  =B51/B42   <- as written in B62  fmt #,##0.00
        values: B=18081.45088
[63] A="Total (charity and gov) – benefit-cost ratio"
    B  =B49/B44   <- as written in B63  fmt #,##0.00
        values: B=1297.666584
```
