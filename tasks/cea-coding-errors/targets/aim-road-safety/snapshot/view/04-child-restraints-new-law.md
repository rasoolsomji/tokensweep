# Child restraints - New law

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Sudan"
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
[8] A="Cost of child seat" | C="See calculations tab"
    B  =Calculations!B54   <- as written in B8  fmt "$"#,##0.00
        values: B=135.6398571
[9] A="Number of child seats required for purchase" | C="Calculation: Number of vehicles registered in Sudan * % of road traffic injuries from <10 year olds injured in motorvehicles * Expected increase in child seat use after law introduced and child seats provided * Probability of success"
    B  =935132*B28*B18*B20   <- as written in B9  fmt #,##0.00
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
[14] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are no known organizations working on policy in Sudan (source). Estimate is slightly higher than for Egypt as Sudan has more of a precedent of passing road safety laws."
    B  entered values: B=0.1  fmt 0.00%
[15] A="Total annual DALYs lost due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=122693.67  fmt #,##0.00
[16] A="Total annual deaths due to motorvehicle injuries for those aged <10" | C="2017 GBD compare"
    B  entered values: B=1463.32  fmt #,##0.00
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
        values: B=2427.224637
[22] A="Total annual deaths averted"
    B  =B16*B17*B18*B20   <- as written in B22  fmt #,##0.00
        values: B=55.14013428
[23] A="Growth considerations"
[24] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=SD"
    B  entered values: B=595.5  fmt #,##0.00
[25] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B25  fmt 0.00%
        values: B=0.03725
[26] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=SD"
    B  =26110829.19*1000   <- as written in B26  fmt #,##0
        values: B=2.611082919e+10
[27] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[28] A="% of road traffic injuries from <10 year olds injured in motorvehicles" | C="18.11% of total DALY burden - 2017 GBD compare"
    B  entered values: B=0.1811  fmt 0%
[29] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B27*B28   <- as written in B29  fmt 0.0%
        values: B=0.005433
[30] A="Economic benefits"
    B  =B26*B17*B18*B20*B29*B19   <- as written in B30  fmt #,##0.00
        values: B=2806391.028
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
        values: E=605889.6271, F=605889.6271, G=605889.6271, H=605889.6271, I=605889.6271, J=605889.6271, K=605889.6271, L=605889.6271, M=605889.6271, N=605889.6271, O=605889.6271, P=605889.6271, Q=605889.6271, R=605889.6271, S=605889.6271, T=605889.6271, U=605889.6271, V=605889.6271, W=605889.6271, X=605889.6271, Y=605889.6271, Z=605889.6271, AA=605889.6271, AB=605889.6271, AC=605889.6271, AD=605889.6271, AE=605889.6271, AF=605889.6271, AG=605889.6271, AH=605889.6271, AI=605889.6271, AJ=605889.6271, AK=605889.6271, AL=605889.6271, AM=605889.6271, AN=605889.6271, AO=605889.6271, AP=605889.6271, AQ=605889.6271, AR=605889.6271, AS=605889.6271, AT=605889.6271, AU=605889.6271, AV=605889.6271, AW=605889.6271, AX=605889.6271, AY=605889.6271
[37] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$21   <- as written in E37  fmt #,##0.00
        values: E=2427.224637, F=2427.224637, G=2427.224637, H=2427.224637, I=2427.224637, J=2427.224637, K=2427.224637, L=2427.224637, M=2427.224637, N=2427.224637, O=2427.224637, P=2427.224637, Q=2427.224637, R=2427.224637, S=2427.224637, T=2427.224637, U=2427.224637, V=2427.224637, W=2427.224637, X=2427.224637, Y=2427.224637, Z=2427.224637, AA=2427.224637, AB=2427.224637, AC=2427.224637, AD=2427.224637, AE=2427.224637, AF=2427.224637, AG=2427.224637, AH=2427.224637, AI=2427.224637, AJ=2427.224637, AK=2427.224637, AL=2427.224637, AM=2427.224637, AN=2427.224637, AO=2427.224637, AP=2427.224637, AQ=2427.224637, AR=2427.224637, AS=2427.224637, AT=2427.224637, AU=2427.224637, AV=2427.224637, AW=2427.224637, AX=2427.224637, AY=2427.224637
[38] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), E37*($B$24*$B$31*(1+$B$25)^E34), 0)   <- as written in E38  fmt [$$]#,##0.00
        values: E=4684718.965, F=4859224.747, G=5040230.869, H=5227979.469, I=5422721.704, J=5624718.087, K=5834238.836, L=6051564.233, M=6276985, N=6510802.692, O=6753330.092, P=7004891.638, Q=7265823.851, R=7536475.79, S=7817209.513, T=8108400.567, U=8410438.488, V=8723727.322, W=9048686.165, X=9385749.724, Y=9735368.902, Z=10098011.39, AA=10474162.32, AB=10864324.86, AC=11269020.97, AD=11688792, AE=12124199.5, AF=12575825.93, AG=13044275.45, AH=13530174.71, AI=14034173.71, AJ=14556946.68, AK=15099192.95, AL=15661637.89, AM=16245033.9, AN=16850161.41, AO=17477829.92, AP=18128879.09, AQ=18804179.83, AR=19504635.53, AS=20231183.2, AT=20984794.78, AU=21766478.38, AV=22577279.7, AW=23418283.37, AX=24290614.43, AY=25195439.82
[39] A="Economic benefit" [note]
    B:C  =if(isnumber(B34), if(B34<=round($B$12,0), 0, $B$30*((1+$B$25)^B34)*$B$20), 0)   <- as written in B39  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E34), if(E34<=round($B$12-1,0), 0, $B$30*((1+$B$25)^E34)*$B$20), 0)   <- as written in E39  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=487273.9746, F=505424.9302, G=524252.0088, H=543780.3962, I=564036.2159, J=585046.565, K=606839.5495, L=629444.3227, M=652891.1238, N=677211.3181, O=702437.4397, P=728603.2344, Q=755743.7048, R=783895.1578, S=813095.2525, T=843383.0506, U=874799.0693, V=907385.3346, W=941185.4383, X=976244.5959, Y=1012609.707, Z=1050329.419, AA=1089454.19, AB=1130036.358, AC=1172130.212, AD=1215792.063, AE=1261080.317, AF=1308055.559, AG=1356780.629, AH=1407320.707, AI=1459743.403, AJ=1514118.845, AK=1570519.772, AL=1629021.634, AM=1689702.689, AN=1752644.115, AO=1817930.108, AP=1885648.004, AQ=1955888.393, AR=2028745.235, AS=2104315.995, AT=2182701.766, AU=2264007.407, AV=2348341.683, AW=2435817.41, AX=2526551.609, AY=2620665.656
[41] A="Outputs"
[42] A="Charity – Discounted costs"
    B  =NPV($B$13,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=800632.9606
[43] A="Government - discounted costs"
    B  =NPV($B$13+B14,36:36)   <- as written in B43  fmt [$$]#,##0.00
        values: B=2914949.797
[44] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B43,B42)   <- as written in B44  fmt [$$]#,##0.00
        values: B=3715582.758
[46] A="Discounted health benefit (DALYS)"
    B  =NPV($B$13+$B$14,B37:AY37)   <- as written in B46  fmt #,##0
        values: B=11677.43702
[47] A="Discounted health benefit"
    B  =NPV($B$13+$B$14,B38:AY38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=30410997.98
[48] A="Discounted income benefit"
    B  =NPV($B$13+B14,39:39)   <- as written in B48  fmt [$$]#,##0.00
        values: B=3163154.069
[49] A="Total discounted benefit"
    B  =SUM(B47:B48)   <- as written in B49  fmt [$$]#,##0.00
        values: B=33574152.05
[51] A="Total discounted benefits minus government costs"
    B  =B49-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=30659202.25
[52] A="Total discounted benefits minus government and charity costs"
    B  =B49-B44   <- as written in B52  fmt [$$]#,##0.00
        values: B=29858569.29
[54] A="Total DALYs averted (if campaign is successful)"
    B  =B46/B20   <- as written in B54  fmt #,##0
        values: B=77849.58016
[55] A="Total DALYs averted (expected)"
    B  =B46   <- as written in B55  fmt #,##0
        values: B=11677.43702
[57] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B48   <- as written in B57  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=3163154.069
    D  =B48/B47*B55   <- as written in D57  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1214.610993
[59] A="Charity cost per life DALY averted (expected)"
    B  =B42/B46   <- as written in B59  fmt "$"#,##0
        values: B=68.56238736
[60] A="Charity + gov cost per life DALY averted (expected)"
    B  =B44/B46   <- as written in B60  fmt "$"#,##0
        values: B=318.1847824
[62] A="Gov cost per life DALY averted"
    B  =B43/B46   <- as written in B62  fmt [$$]#,##0.00
        values: B=249.622395
[64] A="Charity – benefit-cost ratio"
    B  =B51/B42   <- as written in B64  fmt 0.00
        values: B=38.29370481
[65] A="Total (charity and gov) – benefit-cost ratio"
    B  =B49/B44   <- as written in B65  fmt 0.00
        values: B=9.036039361
```
