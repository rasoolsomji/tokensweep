# Child restraints - New law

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
[8] A="Cost of child seat" | C="See calculations tab"
    B  =Calculations!B52   <- as written in B8  fmt "$"#,##0.00
        values: B=50
[9] A="Number of child seats required for purchase" | C="Calculation: Number of vehicles registered in Sudan * % of road traffic injuries from <10 year olds injured in motorvehicles * Expected increase in child seat use after law introduced and child seats provided * Probability of success"
    B  =935132*B28*B18*B20   <- as written in B9  fmt #,##0.00
        values: B=8563.70815
[10] A="Ongoing cost of child seat provision"
    B  =B8*B9   <- as written in B10  fmt [$$]#,##0.00
        values: B=428185.4075
[11] A="Total annual cost to governments"
    B  =B7+B10   <- as written in B11  fmt [$$]#,##0.00
        values: B=1844479.947
[12] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[13] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[14] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This is quite low as there are no other organizations known to be working on a similar intervention in Egypt (only iRAP working in Egypt, which focuses on road design) and Egypt lacks quite a few road traffic safety laws"
    B  entered values: B=0.075  fmt 0.00%
[15] A="Total annual DALYs lost due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=119171.74  fmt #,##0.00
[16] A="Total annual deaths due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=1429.05  fmt #,##0.00
[17] A="% reduction in fatalities due to child seat use" | C="https://www.who.int/roadsafety/projects/manuals/seatbelt/seat-belt.pdf"
    B  =AVERAGE(0.18,0.48)   <- as written in B17  fmt 0%
        values: B=0.33
[18] A="Enforcement: Expected child seat use after introduction of law if child seats provided" | C="See calculations tab"
    B  =Calculations!B46   <- as written in B18  fmt 0%
        values: B=0.761243
[19] A="Expected % of child seats used correctly" | C="https://www.grsproadsafety.org/wp-content/uploads/GRSP-Child-Restraints-Fact-Sheet.pdf"
    B  =AVERAGE(0.2,0.85)   <- as written in B19  fmt 0%
        values: B=0.525
[20] A="Probability of success" | C="Decreased probability of success compared to other CEAs due to increase in costs to government"
    B  entered values: B=0.15  fmt 0%
[21] A="Total annual DALYs averted"
    B  =B15*B17*B18*B20*B19   <- as written in B21  fmt #,##0.00
        values: B=2357.550992
[22] A="Total annual deaths averted"
    B  =B16*B17*B18*B20   <- as written in B22  fmt #,##0.00
        values: B=53.8487883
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
[28] A="% of road traffic injuries from <10 year olds injured in motorvehicles" | C="8.02% of total DALY burden - 2017 GBD compare"
    B  entered values: B=0.0802  fmt 0%
[29] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B27*B28   <- as written in B29  fmt 0.0%
        values: B=0.002406
[30] A="Economic benefits"
    B  =B26*B17*B18*B20*B29*B19   <- as written in B30  fmt #,##0.00
        values: B=17281160.34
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
        values: F=33750, G=33750, H=33750
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[36] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$11*$B$20   <- as written in E36  fmt [$$]#,##0.00
        values: E=276671.9921, F=276671.9921, G=276671.9921, H=276671.9921, I=276671.9921, J=276671.9921, K=276671.9921, L=276671.9921, M=276671.9921, N=276671.9921, O=276671.9921, P=276671.9921, Q=276671.9921, R=276671.9921, S=276671.9921, T=276671.9921, U=276671.9921, V=276671.9921, W=276671.9921, X=276671.9921, Y=276671.9921, Z=276671.9921, AA=276671.9921, AB=276671.9921, AC=276671.9921, AD=276671.9921, AE=276671.9921, AF=276671.9921, AG=276671.9921, AH=276671.9921, AI=276671.9921, AJ=276671.9921, AK=276671.9921, AL=276671.9921, AM=276671.9921, AN=276671.9921, AO=276671.9921, AP=276671.9921, AQ=276671.9921, AR=276671.9921, AS=276671.9921, AT=276671.9921, AU=276671.9921, AV=276671.9921, AW=276671.9921, AX=276671.9921, AY=276671.9921
[37] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$21   <- as written in E37  fmt #,##0.00
        values: E=2357.550992, F=2357.550992, G=2357.550992, H=2357.550992, I=2357.550992, J=2357.550992, K=2357.550992, L=2357.550992, M=2357.550992, N=2357.550992, O=2357.550992, P=2357.550992, Q=2357.550992, R=2357.550992, S=2357.550992, T=2357.550992, U=2357.550992, V=2357.550992, W=2357.550992, X=2357.550992, Y=2357.550992, Z=2357.550992, AA=2357.550992, AB=2357.550992, AC=2357.550992, AD=2357.550992, AE=2357.550992, AF=2357.550992, AG=2357.550992, AH=2357.550992, AI=2357.550992, AJ=2357.550992, AK=2357.550992, AL=2357.550992, AM=2357.550992, AN=2357.550992, AO=2357.550992, AP=2357.550992, AQ=2357.550992, AR=2357.550992, AS=2357.550992, AT=2357.550992, AU=2357.550992, AV=2357.550992, AW=2357.550992, AX=2357.550992, AY=2357.550992
[38] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), E37*($B$24*$B$31*(1+$B$25)^E34), 0)   <- as written in E38  fmt [$$]#,##0.00
        values: E=29234148.31, F=30900494.76, G=32661822.97, H=34523546.87, I=36491389.05, J=38571398.22, K=40769967.92, L=43093856.09, M=45550205.89, N=48146567.63, O=50890921.98, P=53791704.53, Q=56857831.69, R=60098728.1, S=63524355.6, T=67145243.87, U=70972522.77, V=75017956.57, W=79293980.09, X=83813736.96, Y=88591119.96, Z=93640813.8, AA=98978340.19, AB=104620105.6, AC=110583451.6, AD=116886708.3, AE=123549250.7, AF=130591558, AG=138035276.8, AH=145903287.6, AI=154219775, AJ=163010302.2, AK=172301889.4, AL=182123097.1, AM=192504113.6, AN=203476848.1, AO=215075028.4, AP=227334305, AQ=240292360.4, AR=253989025, AS=268466399.4, AT=283768984.2, AU=299943816.3, AV=317040613.8, AW=335111928.8, AX=354213308.7, AY=374403467.3
[39] A="Economic benefit" [note]
    B:C  =if(isnumber(B34), if(B34<=round($B$12,0), 0, $B$30*((1+$B$25)^B34)*$B$20), 0)   <- as written in B39  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), if(E34<=round($B$12-1,0), 0, $B$30*((1+$B$25)^E34)*$B$20), 0)   <- as written in E39  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=3235669.149, F=3420102.29, G=3615048.121, H=3821105.864, I=4038908.898, J=4269126.705, K=4512466.927, L=4769677.542, M=5041549.162, N=5328917.464, O=5632665.76, P=5953727.708, Q=6293090.187, R=6651796.328, S=7030948.719, T=7431712.796, U=7855320.425, V=8303073.689, W=8776348.889, X=9276600.776, Y=9805367.02, Z=10364272.94, AA=10955036.5, AB=11579473.58, AC=12239503.57, AD=12937155.28, AE=13674573.13, AF=14454023.79, AG=15277903.15, AH=16148743.63, AI=17069222.02, AJ=18042167.67, AK=19070571.23, AL=20157593.79, AM=21306576.64, AN=22521051.5, AO=23804751.44, AP=25161622.27, AQ=26595834.74, AR=28111797.32, AS=29714169.77, AT=31407877.45, AU=33198126.46, AV=35090419.67, AW=37090573.59, AX=39204736.29, AY=41439406.25
[41] A="Outputs"
[42] A="Charity – Discounted costs"
    B  =NPV($B$13,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=800632.9606
[43] A="Government – discounted costs"
    B  =NPV($B$13,36:36)   <- as written in B43  fmt [$$]#,##0.00
        values: B=5175728.849
[44] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B42:B43)   <- as written in B44  fmt [$$]#,##0.00
        values: B=5976361.809
[46] A="Discounted health benefit (DALYS)"
    B  =NPV($B$13+$B$14,37:37)   <- as written in B46  fmt #,##0.00
        values: B=14700.275
[47] A="Discounted health benefit"
    B  =NPV($B$13+$B$14,38:38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=334083058
[48] A="Discounted income benefit"
    B  =NPV($B$13+$B$14,39:39)   <- as written in B48  fmt [$$]#,##0.00
        values: B=36976697
[49] A="Total discounted benefit"
    B  =SUM(B47:B48)   <- as written in B49  fmt [$$]#,##0.00
        values: B=371059755
[51] A="Total discounted benefits minus government costs"
    B  =B49-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=365884026.2
[52] A="Total discounted benefits minus government and charity costs"
    B  =B49-B44   <- as written in B52  fmt [$$]#,##0.00
        values: B=365083393.2
[54] A="Total DALYs averted (if campaign is successful)"
    B  =B46/B20   <- as written in B54  fmt #,##0.00
        values: B=98001.83337
[55] A="Total DALYs averted (expected)"
    B  =B46   <- as written in B55  fmt #,##0.00
        values: B=14700.275
[57] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B48   <- as written in B57  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=36976697
    D  =B48/B47*B55   <- as written in D57  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=1627.04334
[59] A="Charity cost per life DALY averted (expected)"
    B  =B42/B46   <- as written in B59  fmt [$$]#,##0.00
        values: B=54.46380835
[60] A="Charity + gov cost per life DALY averted (expected)"
    B  =B44/B46   <- as written in B60  fmt [$$]#,##0.00
        values: B=406.5476195
[62] A="Charity – benefit-cost ratio"
    B  =B51/B42   <- as written in B62  fmt #,##0.00
        values: B=456.9934592
[63] A="Total (charity and gov) – benefit-cost ratio"
    B  =B49/B44   <- as written in B63  fmt #,##0.00
        values: B=62.08790011
```
