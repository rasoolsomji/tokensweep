# Seat belts - Improved law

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
[6] A="Stopping point if charity is unsuccessful" | C="If after 4 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=4
[7] A="Ongoing cost of road traffic safety enforcement for government" | C="See calculations tab"
    B  =Calculations!B14   <- as written in B7  fmt [$$]#,##0.00
        values: B=1416294.54
[8] A="Time taken for campaign to be a success on average" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#heading=h.oqfws4gyo8zy"
    B  entered values: B=3  fmt #,##0
[9] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This is quite low as there are no other organizations known to be working on a similar intervention in Egypt (only iRAP working in Egypt, which focuses on road design) and Egypt lacks quite a few road traffic safety laws"
    B  entered values: B=0.075  fmt 0.00%
[11] A="Total annual DALYs lost due to motorvehicle injuries" | C="2017 GBD compare"
    B  entered values: B=909932.67  fmt #,##0.00
[12] A="Total annual deaths due to motorvehicle injuries" | C="2017 GBD compare"
    B  entered values: B=16809.73  fmt #,##0.00
[13] A="% of motorvehicle users affected by rear seat-belt law" | C="In Egypt there is, on average, 1.5 passengers in a car (including the driver) (source). Assuming a 50% chance of other passengers being in the rear seat, we have 0.25 of every 1.5 (so 1/6) are in a rear seat."
    B  =1/6   <- as written in B13  fmt 0%
        values: B=0.1666666667
[14] A="% reduction in fatalities due to seat-belt use in rear seat" | C="WHO and ROSPA"
    B  entered values: B=0.25  fmt 0%
[15] A="Probability of success" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#"
    B  entered values: B=0.4762  fmt 0%
[16] A="Enforcement: Expected seat-belt wearing rate" | C="See calculations tab"
    B  entered values: B=0.54  fmt 0%
[17] A="% of rear seat occupants already wearing seat-belt without law" | C="Best guess based on the lowest % of people who wear rear seat belts where they are required by law (source)"
    B  entered values: B=0.05  fmt 0%
[18] A="Total annual DALYs averted" | C="Calculation: DALYs lost * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B11*B13*B14*B15*B16*(1-B17)   <- as written in B18  fmt #,##0.00
        values: B=9261.999913
[19] A="Total annual deaths averted" | C="Calculation: Death rate * % of motorvehicle users affected by rear seat-belt law * % reduction in fatalities due to seat-belt use in rear seat * probability of success * expected seat-belt wearing rate * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B12*B13*B14*B15*B16*(1-B17)   <- as written in B19  fmt #,##0.00
        values: B=171.1024595
[20] A="Growth considerations"
[21] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=EG"
    B  entered values: B=3547.9  fmt #,##0.00
[22] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B22  fmt 0.00%
        values: B=0.057
[23] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=EG"
    B  =363069245.17*1000   <- as written in B23  fmt #,##0.00
        values: B=3.630692452e+11
[24] A="Road traffic injuries economic impact (% of GDP)" | C="WHO: "Low- and middle income countries lose approximately 3% of GDP as a result of road traffic crashes""
    B  entered values: B=0.03  fmt 0.0%
[25] A="% of road traffic injuries from motorvehicles" | C="45% in 2016 (from WHO 2018 report), ~61.82% from GBD compare 2017"
    B  =AVERAGE(0.45,0.6182)   <- as written in B25  fmt 0%
        values: B=0.5341
[26] A="Motorvehicle injuries economic impact (% of GDP)" | C="Calculation: Road traffic injuries economic impact (% of GDP) * % of road traffic injuries from motorvehicles"
    B  =B24*B25   <- as written in B26  fmt 0.0%
        values: B=0.016023
[27] A="Economic benefits" | C="Calculation: Motorvehicle injuries economic impact (% of GDP) * Country GDP * Expected seat-belt wearing rate * % reduction in fatalities due to rear seat belt use * probability of success * % of motorvehicle users affected by rear sear-belt law * (1-% of rear seat occupants already wearing seat-belt without law)"
    B  =B26*B23*B14*B16*B15*B13*(1-B17)   <- as written in B27  fmt #,##0.00
        values: B=59214601.3
[28] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.00
[30] A="Calculations"
[31] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[32] A="Charity costs" [note]
    B  =$B$3   <- as written in B32  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$15   <- as written in F32  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=107145, G=107145, H=107145
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[33] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$7*$B$15   <- as written in E33  fmt [$$]#,##0.00
        values: E=674439.4599, F=674439.4599, G=674439.4599, H=674439.4599, I=674439.4599, J=674439.4599, K=674439.4599, L=674439.4599, M=674439.4599, N=674439.4599, O=674439.4599, P=674439.4599, Q=674439.4599, R=674439.4599, S=674439.4599, T=674439.4599, U=674439.4599, V=674439.4599, W=674439.4599, X=674439.4599, Y=674439.4599, Z=674439.4599, AA=674439.4599, AB=674439.4599, AC=674439.4599, AD=674439.4599, AE=674439.4599, AF=674439.4599, AG=674439.4599, AH=674439.4599, AI=674439.4599, AJ=674439.4599, AK=674439.4599, AL=674439.4599, AM=674439.4599, AN=674439.4599, AO=674439.4599, AP=674439.4599, AQ=674439.4599, AR=674439.4599, AS=674439.4599, AT=674439.4599, AU=674439.4599, AV=674439.4599, AW=674439.4599, AX=674439.4599, AY=674439.4599
[34] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$18   <- as written in E34  fmt #,##0.00
        values: E=9261.999913, F=9261.999913, G=9261.999913, H=9261.999913, I=9261.999913, J=9261.999913, K=9261.999913, L=9261.999913, M=9261.999913, N=9261.999913, O=9261.999913, P=9261.999913, Q=9261.999913, R=9261.999913, S=9261.999913, T=9261.999913, U=9261.999913, V=9261.999913, W=9261.999913, X=9261.999913, Y=9261.999913, Z=9261.999913, AA=9261.999913, AB=9261.999913, AC=9261.999913, AD=9261.999913, AE=9261.999913, AF=9261.999913, AG=9261.999913, AH=9261.999913, AI=9261.999913, AJ=9261.999913, AK=9261.999913, AL=9261.999913, AM=9261.999913, AN=9261.999913, AO=9261.999913, AP=9261.999913, AQ=9261.999913, AR=9261.999913, AS=9261.999913, AT=9261.999913, AU=9261.999913, AV=9261.999913, AW=9261.999913, AX=9261.999913, AY=9261.999913
[35] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E31), E34*($B$21*$B$28*(1+$B$22)^E31), 0)   <- as written in E35  fmt [$$]#,##0.00
        values: E=114850826.2, F=121397323.3, G=128316970.7, H=135631038, I=143362007.2, J=151533641.6, K=160171059.2, L=169300809.5, M=178950955.7, N=189151160.2, O=199932776.3, P=211328944.5, Q=223374694.4, R=236107051.9, S=249565153.9, T=263790367.7, U=278826418.6, V=294719524.5, W=311518537.4, X=329275094, Y=348043774.4, Z=367882269.5, AA=388851558.9, AB=411016097.7, AC=434444015.3, AD=459207324.2, AE=485382141.7, AF=513048923.7, AG=542292712.4, AH=573203397, AI=605875990.6, AJ=640410922.1, AK=676914344.7, AL=715498462.3, AM=756281874.7, AN=799389941.5, AO=844955168.2, AP=893117612.8, AQ=944025316.7, AR=997834759.7, AS=1054711341, AT=1114829887, AU=1178375191, AV=1245542577, AW=1316538504, AX=1391581199, AY=1470901327
[36] A="Economic benefit" [note]
    B:D  =if(isnumber(B31), if(B31<=round($B$8,0), 0, $B$27*((1+$B$22)^B31)*$B$15), 0)   <- as written in B36  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E31), if(E31<=round($B$8-1,0), 0, $B$27*((1+$B$22)^E31)*$B$15), 0)   <- as written in E36  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=35198013.19, F=37204299.95, G=39324945.04, H=41566466.91, I=43935755.53, J=46440093.59, K=49087178.92, L=51885148.12, M=54842601.57, N=57968629.86, O=61272841.76, P=64765393.74, Q=68457021.18, R=72359071.39, S=76483538.46, T=80843100.15, U=85451156.86, V=90321872.8, W=95470219.55, X=100912022.1, Y=106664007.3, Z=112743855.7, AA=119170255.5, AB=125962960.1, AC=133142848.8, AD=140731991.2, AE=148753714.7, AF=157232676.4, AG=166194939, AH=175668050.5, AI=185681129.4, AJ=196264953.7, AK=207452056.1, AL=219276823.3, AM=231775602.2, AN=244986811.6, AO=258951059.8, AP=273711270.2, AQ=289312812.6, AR=305803643, AS=323234450.6, AT=341658814.3, AU=361133366.7, AV=381717968.6, AW=403475892.8, AX=426474018.7, AY=450783037.8
[38] A="Outputs"
[39] A="Charity – Discounted costs"
    B  =NPV($B$9,32:32)   <- as written in B39  fmt [$$]#,##0.00
        values: B=974737.6031
[40] A="Government – discounted costs"
    B  =NPV($B$9+B10,33:33)   <- as written in B40  fmt [$$]#,##0.00
        values: B=4205400.253
[41] A="Total (charity and gov) – Discounted costs"
    B  =NPV($B$9,32:32)+NPV($B$9+B10,33:33)   <- as written in B41  fmt [$$]#,##0.00
        values: B=5180137.856
[43] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,B34:AY34)   <- as written in B43  fmt #,##0
        values: B=57752.28036
[44] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,B35:AY35)   <- as written in B44  fmt [$$]#,##0.00
        values: B=1312496428
[45] A="Discounted income benefit"
    B  =NPV($B$9+B10,36:36)   <- as written in B45  fmt [$$]#,##0.00
        values: B=402237129
[46] A="Total discounted benefit"
    B  =SUM(B44:B45)   <- as written in B46  fmt [$$]#,##0.00
        values: B=1714733557
[48] A="Total discounted benefits minus government costs"
    B  =B46-B40   <- as written in B48  fmt [$$]#,##0.00
        values: B=1710528156
[49] A="Total discounted benefits minus government and charity costs"
    B  =B46-B41   <- as written in B49  fmt [$$]#,##0.00
        values: B=1709553419
[51] A="Total health DALYs averted (if campaign is successful)"
    B  =B43/B15   <- as written in B51  fmt #,##0
        values: B=121277.3632
[52] A="Total health DALYs averted (expected)"
    B  =B43   <- as written in B52  fmt #,##0
        values: B=57752.28036
[54] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B45   <- as written in B54  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=402237129
    D  =B45/B44*B52   <- as written in D54  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=17699.1807
[56] A="Charity cost per (health) DALY averted (expected)"
    B  =B39/B43   <- as written in B56  fmt "$"#,##0
        values: B=16.87790676
[57] A="Charity + gov cost per (health) DALY averted (expected)"
    B  =B41/B43   <- as written in B57  fmt "$"#,##0
        values: B=89.69581502
[59] A="Gov cost per life DALY averted"
    B  =B57-B56   <- as written in B59  fmt "$"#,##0
        values: B=72.81790826
[61] A="Charity – benefit-cost ratio"
    B  =B48/B39   <- as written in B61  fmt 0
        values: B=1754.86013
[62] A="Total (charity and gov) – benefit-cost ratio"
    B  =B46/B41   <- as written in B62  fmt 0
        values: B=331.0208347
[66] A="Charity cost per (health) DALY averted (expected)"
    B  =B56*1/(1+B$45/B$46)   <- as written in B66  fmt "$"#,##0
        values: B=13.67100323
[67] A="Charity + gov cost per (health) DALY averted (expected)"
    B  =B57*1/(1+B$45/B$46)   <- as written in B67  fmt "$"#,##0
        values: B=72.65307212
```
