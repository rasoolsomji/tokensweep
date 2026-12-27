# Child restraints - Improved law

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Brazil"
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
    B  =Calculations!B54   <- as written in B8  fmt "$"#,##0.00
        values: B=135.6398571
[9] A="Number of child seats required for purchase" | C="Calculation: Number of vehicles registered in Sudan * % of road traffic injuries from <10 year olds injured in motorvehicles * Expected increase in child seat use after law introduced and child seats provided * Probability of success"
    B  =935132*B30*B20*B22   <- as written in B9  fmt #,##0.00
        values: B=19337.74995
[10] A="Ongoing cost of child seat provision"
    B  =B8*B9   <- as written in B10  fmt [$$]#,##0.00
        values: B=2622969.641
[11] A="Total annual cost to governments"
    B  =B7+B10   <- as written in B11  fmt [$$]#,##0.00
        values: B=4039264.181
[12] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=2.6  fmt #,##0
[13] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[14] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are a few known organizations working on policy in Brazil - Bloomberg and FICVI, and potentially OISEVI (source)"
    B  entered values: B=0.2  fmt 0.00%
[15] A="Total annual DALYs lost due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=29142.4  fmt #,##0.00
[16] A="Total annual deaths due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=350.58  fmt #,##0.00
[17] A="% of DALYs lost from those aged 5-9" | C="2017 GBD compare"
    B  entered values: B=0.5632  fmt 0%
[18] A="% aged 7.5 and over in the 5-9 age range" | C="Brazil currently requires child seats up to 7.5 (WHO 2018 report)"
    B  =1.5/4   <- as written in B18  fmt 0%
        values: B=0.375
[19] A="% reduction in fatalities due to child seat use" | C="https://www.who.int/roadsafety/projects/manuals/seatbelt/seat-belt.pdf"
    B  =AVERAGE(0.18,0.48)   <- as written in B19  fmt 0%
        values: B=0.33
[20] A="Enforcement: Expected child seat use after introduction of law if child seats provided" | C="See calculations tab"
    B  =Calculations!B46   <- as written in B20  fmt 0%
        values: B=0.761243
[21] A="Expected % of child seats used correctly" | C="https://www.grsproadsafety.org/wp-content/uploads/GRSP-Child-Restraints-Fact-Sheet.pdf"
    B  =AVERAGE(0.2,0.85)   <- as written in B21  fmt 0%
        values: B=0.525
[22] A="Probability of success" | C="Decreased probability of success compared to other CEAs due to increase in costs to government"
    B  entered values: B=0.15  fmt 0%
[23] A="Total annual DALYs averted"
    B  =B15*B19*B20*B22*B21*B17*B18   <- as written in B23  fmt #,##0.00
        values: B=121.7606739
[24] A="Total annual deaths averted"
    B  =B16*B19*B20*B22*B17*B18   <- as written in B24  fmt #,##0.00
        values: B=2.790034423
[25] A="Growth considerations"
[26] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=BR"
    B  entered values: B=6796.84  fmt #,##0.00
[27] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B27  fmt 0.00%
        values: B=0.02025
[28] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=BR"
    B  =1444733.26*1000000   <- as written in B28  fmt #,##0
        values: B=1.44473326e+12
[29] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[30] A="% of road traffic injuries from <10 year olds injured in motorvehicles" | C="18.11% of total DALY burden - 2017 GBD compare"
    B  entered values: B=0.1811  fmt 0%
[31] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B29*B30   <- as written in B31  fmt 0.0%
        values: B=0.005433
[32] A="Economic benefits"
    B  =B28*B19*B20*B22*B31*B21   <- as written in B32  fmt #,##0.00
        values: B=155279881.3
[33] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[35] A="Calculations"
[36] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[37] A="Charity costs" [note]
    B  =$B$3   <- as written in B37  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C37  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$22   <- as written in F37  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=33750, G=33750, H=33750
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[38] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$11*$B$22   <- as written in E38  fmt [$$]#,##0.00
        values: E=605889.6271, F=605889.6271, G=605889.6271, H=605889.6271, I=605889.6271, J=605889.6271, K=605889.6271, L=605889.6271, M=605889.6271, N=605889.6271, O=605889.6271, P=605889.6271, Q=605889.6271, R=605889.6271, S=605889.6271, T=605889.6271, U=605889.6271, V=605889.6271, W=605889.6271, X=605889.6271, Y=605889.6271, Z=605889.6271, AA=605889.6271, AB=605889.6271, AC=605889.6271, AD=605889.6271, AE=605889.6271, AF=605889.6271, AG=605889.6271, AH=605889.6271, AI=605889.6271, AJ=605889.6271, AK=605889.6271, AL=605889.6271, AM=605889.6271, AN=605889.6271, AO=605889.6271, AP=605889.6271, AQ=605889.6271, AR=605889.6271, AS=605889.6271, AT=605889.6271, AU=605889.6271, AV=605889.6271, AW=605889.6271, AX=605889.6271, AY=605889.6271
[39] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$23   <- as written in E39  fmt #,##0.00
        values: E=121.7606739, F=121.7606739, G=121.7606739, H=121.7606739, I=121.7606739, J=121.7606739, K=121.7606739, L=121.7606739, M=121.7606739, N=121.7606739, O=121.7606739, P=121.7606739, Q=121.7606739, R=121.7606739, S=121.7606739, T=121.7606739, U=121.7606739, V=121.7606739, W=121.7606739, X=121.7606739, Y=121.7606739, Z=121.7606739, AA=121.7606739, AB=121.7606739, AC=121.7606739, AD=121.7606739, AE=121.7606739, AF=121.7606739, AG=121.7606739, AH=121.7606739, AI=121.7606739, AJ=121.7606739, AK=121.7606739, AL=121.7606739, AM=121.7606739, AN=121.7606739, AO=121.7606739, AP=121.7606739, AQ=121.7606739, AR=121.7606739, AS=121.7606739, AT=121.7606739, AU=121.7606739, AV=121.7606739, AW=121.7606739, AX=121.7606739, AY=121.7606739
[40] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E36), E39*($B$26*$B$33*(1+$B$27)^E36), 0)   <- as written in E40  fmt [$$]#,##0.00
        values: E=2510721.462, F=2561563.571, G=2613435.233, H=2666357.297, I=2720351.032, J=2775438.141, K=2831640.763, L=2888981.488, M=2947483.364, N=3007169.902, O=3068065.092, P=3130193.41, Q=3193579.827, R=3258249.818, S=3324229.377, T=3391545.022, U=3460223.809, V=3530293.341, W=3601781.781, X=3674717.862, Y=3749130.899, Z=3825050.8, AA=3902508.078, AB=3981533.867, AC=4062159.928, AD=4144418.666, AE=4228343.144, AF=4313967.093, AG=4401324.926, AH=4490451.756, AI=4581383.404, AJ=4674156.418, AK=4768808.086, AL=4865376.449, AM=4963900.322, AN=5064419.304, AO=5166973.795, AP=5271605.014, AQ=5378355.016, AR=5487266.705, AS=5598383.856, AT=5711751.129, AU=5827414.089, AV=5945419.224, AW=6065813.964, AX=6188646.696, AY=6313966.792
[41] A="Economic benefit" [note]
    B:C  =if(isnumber(B36), if(B36<=round($B$12,0), 0, $B$32*((1+$B$27)^B36)*$B$22), 0)   <- as written in B41  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E36), if(E36<=round($B$12-1,0), 0, $B$32*((1+$B$27)^E36)*$B$22), 0)   <- as written in E41  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=25236717.33, F=25747760.86, G=26269153.02, H=26801103.36, I=27343825.71, J=27897538.18, K=28462463.33, L=29038828.21, M=29626864.48, N=30226808.48, O=30838901.36, P=31463389.11, Q=32100522.74, R=32750558.32, S=33413757.13, T=34090385.71, U=34780716.02, V=35485025.52, W=36203597.29, X=36936720.13, Y=37684688.72, Z=38447803.66, AA=39226371.69, AB=40020705.71, AC=40831125, AD=41657955.29, AE=42501528.88, AF=43362184.84, AG=44240269.08, AH=45136134.53, AI=46050141.26, AJ=46982656.62, AK=47934055.41, AL=48904720.04, AM=49895040.62, AN=50905415.19, AO=51936249.85, AP=52987958.91, AQ=54060965.07, AR=55155699.62, AS=56272602.53, AT=57412122.74, AU=58574718.22, AV=59760856.26, AW=60971013.6, AX=62205676.63, AY=63465341.58
[43] A="Outputs"
[44] A="Charity – Discounted costs"
    B  =NPV($B$13,37:37)   <- as written in B44  fmt [$$]#,##0.00
        values: B=800632.9606
[45] A="Government – discounted costs"
    B  =NPV($B$13,38:38)   <- as written in B45  fmt [$$]#,##0.00
        values: B=11334433.95
[46] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B44:B45)   <- as written in B46  fmt [$$]#,##0.00
        values: B=12135066.92
[48] A="Discounted health benefit (DALYS)"
    B  =NPV($B$13+$B$14,39:39)   <- as written in B48  fmt #,##0.00
        values: B=266.0805237
[49] A="Discounted health benefit"
    B  =NPV($B$13+$B$14,40:40)   <- as written in B49  fmt [$$]#,##0.00
        values: B=5991827.271
[50] A="Discounted income benefit"
    B  =NPV($B$13+$B$14,41:41)   <- as written in B50  fmt [$$]#,##0.00
        values: B=60227330.45
[51] A="Total discounted benefit"
    B  =SUM(B49:B50)   <- as written in B51  fmt [$$]#,##0.00
        values: B=66219157.72
[53] A="Total discounted benefits minus government costs"
    B  =B51-B45   <- as written in B53  fmt [$$]#,##0.00
        values: B=54884723.77
[54] A="Total discounted benefits minus government and charity costs"
    B  =B51-B46   <- as written in B54  fmt [$$]#,##0.00
        values: B=54084090.81
[56] A="Total DALYs averted (if campaign is successful)"
    B  =B48/B22   <- as written in B56  fmt #,##0.00
        values: B=1773.870158
[57] A="Total DALYs averted (expected)"
    B  =B48   <- as written in B57  fmt #,##0.00
        values: B=266.0805237
[59] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B50   <- as written in B59  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=60227330.45
    D  =B50/B49*B57   <- as written in D59  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=2674.529639
[61] A="Charity cost per life DALY averted (expected)"
    B  =B44/B48   <- as written in B61  fmt [$$]#,##0.00
        values: B=3008.987465
[62] A="Charity + gov cost per life DALY averted (expected)"
    B  =B46/B48   <- as written in B62  fmt [$$]#,##0.00
        values: B=45606.74621
[64] A="Charity – benefit-cost ratio"
    B  =B53/B44   <- as written in B64  fmt #,##0.00
        values: B=68.55166658
[65] A="Total (charity and gov) – benefit-cost ratio"
    B  =B51/B46   <- as written in B65  fmt #,##0.00
        values: B=5.456843228
```
