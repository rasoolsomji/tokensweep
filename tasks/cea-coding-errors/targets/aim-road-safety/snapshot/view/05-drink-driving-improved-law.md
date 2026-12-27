# Drink driving - Improved law

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Indonesia"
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
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This estimate is based on the fact that there are no known organizations working on policy in Indonesia (source). Estimate is slightly higher than for Egypt as Indonesia has more of a precedent of passing road safety laws."
    B  entered values: B=0.1  fmt 0.00%
[11] A="Total annual DALYs lost due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=2122403.69  fmt #,##0.00
[12] A="Total annual deaths due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=35625.69  fmt #,##0.00
[13] A="% of road traffic injuries from drink driving" | C="2018 WHO report"
    B  =AVERAGE(0.05,0.35)   <- as written in B13  fmt 0%
        values: B=0.2
[14] A="Total annual DALYs lost due to drink driving"
    B  =B11*B13   <- as written in B14  fmt #,##0.00
        values: B=424480.738
[15] A="Total annual deaths due to drink driving"
    B  =B12*B13   <- as written in B15  fmt #,##0.00
        values: B=7125.138
[16] A="% reduction in fatalities due to BAC reduction" | C="See calculations tab"
    B  =Calculations!B60   <- as written in B16  fmt 0.0%
        values: B=0.08426666667
[17] A="Enforcement: Expected reduction in drink-driving" | C="Average of helmet wearing rate and seat belt wearing rate following introduction of law in Indonesia from 2018 WHO report, as no details could be found on the reduction in drink driving following a BAC limit being introduced"
    B  =AVERAGE(0.69,0.71)   <- as written in B17  fmt 0%
        values: B=0.7
[18] A="% already under BAC limit" | C="https://www.racfoundation.org/assets/rac_foundation/content/downloadables/saving_lives_by_lowering_legal_drink-drive_limit_Allsop_December_2015.pdf - Page 16/28"
    B  entered values: B=0.92  fmt 0%
[19] A="Probability of success" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#"
    B  entered values: B=0.4762  fmt 0%
[20] A="Total annual DALYs averted"
    B  =B14*B16*B17*(1-B18)*B19   <- as written in B20  fmt #,##0.00
        values: B=953.8744599
[21] A="Total annual deaths averted"
    B  =B15*B16*B17*(1-B18)   <- as written in B21  fmt #,##0.00
        values: B=33.62305121
[22] A="Growth considerations"
[23] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=ID"
    B  entered values: B=3869.6  fmt #,##0.00
[24] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B24  fmt 0.00%
        values: B=0.05375
[25] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=ID"
    B  =1058423.84*1000000   <- as written in B25  fmt #,##0
        values: B=1.05842384e+12
[26] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[27] A="% of road traffic injuries from drink driving" | C="2018 WHO report"
    B  =B13   <- as written in B27  fmt 0%
        values: B=0.2
[28] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B26*B27   <- as written in B28  fmt 0.0%
        values: B=0.006
[29] A="Economic benefits"
    B  =B25*B19*B28*B16*B17*(1-B18)   <- as written in B29  fmt #,##0.00
        values: B=14270661.23
[30] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[32] A="Calculations"
[33] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[34] A="Charity costs" [note]
    B  =$B$3   <- as written in B34  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C34  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$19   <- as written in F34  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=107145, G=107145, H=107145
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[35] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$7*$B$19   <- as written in E35  fmt [$$]#,##0.00
        values: E=674439.4599, F=674439.4599, G=674439.4599, H=674439.4599, I=674439.4599, J=674439.4599, K=674439.4599, L=674439.4599, M=674439.4599, N=674439.4599, O=674439.4599, P=674439.4599, Q=674439.4599, R=674439.4599, S=674439.4599, T=674439.4599, U=674439.4599, V=674439.4599, W=674439.4599, X=674439.4599, Y=674439.4599, Z=674439.4599, AA=674439.4599, AB=674439.4599, AC=674439.4599, AD=674439.4599, AE=674439.4599, AF=674439.4599, AG=674439.4599, AH=674439.4599, AI=674439.4599, AJ=674439.4599, AK=674439.4599, AL=674439.4599, AM=674439.4599, AN=674439.4599, AO=674439.4599, AP=674439.4599, AQ=674439.4599, AR=674439.4599, AS=674439.4599, AT=674439.4599, AU=674439.4599, AV=674439.4599, AW=674439.4599, AX=674439.4599, AY=674439.4599
[36] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$20   <- as written in E36  fmt #,##0.00
        values: E=953.8744599, F=953.8744599, G=953.8744599, H=953.8744599, I=953.8744599, J=953.8744599, K=953.8744599, L=953.8744599, M=953.8744599, N=953.8744599, O=953.8744599, P=953.8744599, Q=953.8744599, R=953.8744599, S=953.8744599, T=953.8744599, U=953.8744599, V=953.8744599, W=953.8744599, X=953.8744599, Y=953.8744599, Z=953.8744599, AA=953.8744599, AB=953.8744599, AC=953.8744599, AD=953.8744599, AE=953.8744599, AF=953.8744599, AG=953.8744599, AH=953.8744599, AI=953.8744599, AJ=953.8744599, AK=953.8744599, AL=953.8744599, AM=953.8744599, AN=953.8744599, AO=953.8744599, AP=953.8744599, AQ=953.8744599, AR=953.8744599, AS=953.8744599, AT=953.8744599, AU=953.8744599, AV=953.8744599, AW=953.8744599, AX=953.8744599, AY=953.8744599
[37] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E33), E36*($B$23*$B$30*(1+$B$24)^E33), 0)   <- as written in E37  fmt [$$]#,##0.00
        values: E=12742823.77, F=13427750.55, G=14149492.14, H=14910027.34, I=15711441.31, J=16555931.28, K=17445812.59, L=18383525.01, M=19371639.48, N=20412865.1, O=21510056.6, P=22666222.15, Q=23884531.59, R=25168325.16, S=26521122.64, T=27946632.98, U=29448764.5, V=31031635.59, W=32699586.01, X=34457188.75, Y=36309262.65, Z=38260885.52, AA=40317408.11, AB=42484468.8, AC=44768009, AD=47174289.48, AE=49709907.54, AF=52381815.07, AG=55197337.63, AH=58164194.53, AI=61290519.99, AJ=64584885.44, AK=68056323.03, AL=71714350.39, AM=75568996.72, AN=79630830.3, AO=83910987.43, AP=88421203, AQ=93173842.66, AR=98181936.7, AS=103459215.8, AT=109020148.7, AU=114879981.6, AV=121054780.7, AW=127561475.1, AX=134417904.4, AY=141642866.8
[38] A="Economic benefit" [note]
    B:C  =if(isnumber(B33), if(B33<=round($B$8,0), 0, $B$29*((1+$B$24)^B33)*$B$19), 0)   <- as written in B38  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E33), if(E33<=round($B$8-1,0), 0, $B$29*((1+$B$24)^E33)*$B$19), 0)   <- as written in E38  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=8378838.861, F=8829201.45, G=9303771.028, H=9803848.721, I=10330805.59, J=10886086.39, K=11471213.53, L=12087791.26, M=12737510.04, N=13422151.21, O=14143591.83, P=14903809.89, Q=15704889.68, R=16549027.5, S=17438537.72, T=18375859.13, U=19363561.55, V=20404352.99, W=21501086.96, X=22656770.39, Y=23874571.79, Z=25157830.03, AA=26510063.39, AB=27934979.3, AC=29436484.44, AD=31018695.47, AE=32685950.36, AF=34442820.19, AG=36294121.77, AH=38244930.82, AI=40300595.85, AJ=42466752.88, AK=44749340.84, AL=47154617.91, AM=49689178.63, AN=52359971.98, AO=55174320.47, AP=58139940.2, AQ=61264961.98, AR=64557953.69, AS=68027943.7, AT=71684445.68, AU=75537484.63, AV=79597624.43, AW=83875996.74, AX=88384331.57, AY=93134989.39
[40] A="Outputs"
[41] A="Charity – Discounted costs"
    B  =NPV($B$9,34:34)   <- as written in B41  fmt [$$]#,##0.00
        values: B=974737.6031
[42] A="Government - discounted costs"
    B  =NPV($B$9,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=12616802.09
[43] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B41:B42)   <- as written in B43  fmt [$$]#,##0.00
        values: B=13591539.7
[45] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,36:36)   <- as written in B45  fmt #,##0.00
        values: B=4589.113329
[46] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,37:37)   <- as written in B46  fmt [$$]#,##0.00
        values: B=97250909.27
[47] A="Discounted income benefit"
    B  =NPV($B$9+$B$10,38:38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=63945771.57
[48] A="Total discounted benefit"
    B  =SUM(B46:B47)   <- as written in B48  fmt [$$]#,##0.00
        values: B=161196680.8
[50] A="Total discounted benefits minus government costs"
    B  =B48-B42   <- as written in B50  fmt [$$]#,##0.00
        values: B=148579878.7
[51] A="Total discounted benefits minus government and charity costs"
    B  =B48-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=147605141.1
[53] A="Total DALYs averted (if campaign is successful)"
    B  =B45/B19   <- as written in B53  fmt #,##0.00
        values: B=9636.945252
[54] A="Total DALYs averted (expected)"
    B  =B45   <- as written in B54  fmt #,##0.00
        values: B=4589.113329
[56] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B47   <- as written in B56  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=63945771.57
    D  =B47/B46*B54   <- as written in D56  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=3017.497676
[58] A="Charity cost per life DALY averted (expected)"
    B  =B41/B45   <- as written in B58  fmt [$$]#,##0.00
        values: B=212.4021643
[59] A="Charity + gov cost per life DALY averted (expected)"
    B  =B43/B45   <- as written in B59  fmt [$$]#,##0.00
        values: B=2961.691883
[61] A="Gov cost per life DALY averted"
    B  =B42/B45   <- as written in B61  fmt [$$]#,##0.00
        values: B=2749.289719
[63] A="Charity – benefit-cost ratio"
    B  =B50/B41   <- as written in B63  fmt #,##0.00
        values: B=152.4306421
[64] A="Total (charity and gov) – benefit-cost ratio"
    B  =B48/B43   <- as written in B64  fmt #,##0.00
        values: B=11.86007505
```
