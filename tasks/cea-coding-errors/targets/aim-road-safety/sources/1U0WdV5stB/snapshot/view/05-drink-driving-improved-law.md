# Drink driving - Improved law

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
    B  entered values: B=2.6  fmt #,##0.00
[9] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[10] A="% likelihood each year of government passing law without our intervention" | C="Our best guess. This is quite low as there are no other organizations known to be working on a similar intervention in Egypt (only iRAP working in Egypt, which focuses on road design) and Egypt lacks quite a few road traffic safety laws"
    B  entered values: B=0.075  fmt 0.00%
[11] A="Total annual DALYs lost due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=1485395.6  fmt #,##0.00
[12] A="Total annual deaths due to road traffic injuries" | C="2017 GBD compare"
    B  entered values: B=26945.54  fmt #,##0.00
[13] A="% of road traffic injuries from drink driving" | C="2018 WHO report"
    B  =AVERAGE(0.05,0.35)   <- as written in B13  fmt 0%
        values: B=0.2
[14] A="Total annual DALYs lost due to drink driving"
    B  =B11*B13   <- as written in B14  fmt #,##0.00
        values: B=297079.12
[15] A="Total annual deaths due to drink driving"
    B  =B12*B13   <- as written in B15  fmt #,##0.00
        values: B=5389.108
[16] A="% reduction in fatalities due to BAC reduction" | C="See calculations tab"
    B  =Calculations!B60   <- as written in B16  fmt 0.0%
        values: B=0.08426666667
[17] A="Enforcement: Expected reduction in drink-driving" | C="Average of expected enforcement from other CEAs"
    B  =AVERAGE('Speed limit-Improved law (witho'!B18,'Child restraints - New law'!B18,'Seat belts - Improved law'!B16)   <- as written in B17  fmt 0%
        values: B=0.517081
[18] A="% already under BAC limit" | C="https://www.racfoundation.org/assets/rac_foundation/content/downloadables/saving_lives_by_lowering_legal_drink-drive_limit_Allsop_December_2015.pdf - Page 16/28"
    B  entered values: B=0.92  fmt 0%
[19] A="Probability of success" | C="https://docs.google.com/document/d/1Wq8u4ourOiSnlJrYm_qVKQ1Vu_oilu-usb0P8HoafMs/edit#"
    B  entered values: B=0.4762  fmt 0%
[20] A="Total annual DALYs averted"
    B  =B14*B16*B17*(1-B18)*B19   <- as written in B20  fmt #,##0.00
        values: B=493.1350844
[21] A="Total annual deaths averted"
    B  =B15*B16*B17*(1-B18)   <- as written in B21  fmt #,##0.00
        values: B=18.78543556
[22] A="Growth considerations"
[23] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=EG"
    B  entered values: B=3547.9  fmt #,##0.00
[24] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B24  fmt 0.00%
        values: B=0.057
[25] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=EG"
    B  =363069245.17*1000   <- as written in B25  fmt #,##0
        values: B=3.630692452e+11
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
        values: B=3616050.489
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
        values: E=493.1350844, F=493.1350844, G=493.1350844, H=493.1350844, I=493.1350844, J=493.1350844, K=493.1350844, L=493.1350844, M=493.1350844, N=493.1350844, O=493.1350844, P=493.1350844, Q=493.1350844, R=493.1350844, S=493.1350844, T=493.1350844, U=493.1350844, V=493.1350844, W=493.1350844, X=493.1350844, Y=493.1350844, Z=493.1350844, AA=493.1350844, AB=493.1350844, AC=493.1350844, AD=493.1350844, AE=493.1350844, AF=493.1350844, AG=493.1350844, AH=493.1350844, AI=493.1350844, AJ=493.1350844, AK=493.1350844, AL=493.1350844, AM=493.1350844, AN=493.1350844, AO=493.1350844, AP=493.1350844, AQ=493.1350844, AR=493.1350844, AS=493.1350844, AT=493.1350844, AU=493.1350844, AV=493.1350844, AW=493.1350844, AX=493.1350844, AY=493.1350844
[37] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E33), E36*($B$23*$B$30*(1+$B$24)^E33), 0)   <- as written in E37  fmt [$$]#,##0.00
        values: E=6114982.983, F=6463537.013, G=6831958.623, H=7221380.264, I=7632998.939, J=8068079.879, K=8527960.432, L=9014054.176, M=9527855.264, N=10070943.01, O=10644986.77, P=11251751.01, Q=11893100.82, R=12571007.57, S=13287555, T=14044945.63, U=14845507.53, V=15691701.46, W=16586128.45, X=17531537.77, Y=18530835.42, Z=19587093.04, AA=20703557.34, AB=21883660.11, AC=23131028.74, AD=24449497.38, AE=25843118.73, AF=27316176.49, AG=28873198.55, AH=30518970.87, AI=32258552.21, AJ=34097289.69, AK=36040835.2, AL=38095162.81, AM=40266587.09, AN=42561782.55, AO=44987804.15, AP=47552108.99, AQ=50262579.2, AR=53127546.22, AS=56155816.35, AT=59356697.88, AU=62740029.66, AV=66316211.36, AW=70096235.4, AX=74091720.82, AY=78314948.91
[38] A="Economic benefit" [note]
    B:C  =if(isnumber(B33), if(B33<=round($B$8,0), 0, $B$29*((1+$B$24)^B33)*$B$19), 0)   <- as written in B38  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0
    D  entered values: D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E33), if(E33<=round($B$8-1,0), 0, $B$29*((1+$B$24)^E33)*$B$19), 0)   <- as written in E38  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=2149432.573, F=2271950.23, G=2401451.393, H=2538334.122, I=2683019.167, J=2835951.259, K=2997600.481, L=3168463.709, M=3349066.14, N=3539962.91, O=3741740.796, P=3955020.021, Q=4180456.163, R=4418742.164, S=4670610.467, T=4936835.264, U=5218234.874, V=5515674.262, W=5830067.695, X=6162381.553, Y=6513637.302, Z=6884914.628, AA=7277354.762, AB=7692163.983, AC=8130617.33, AD=8594062.518, AE=9083924.081, AF=9601707.754, AG=10149005.1, AH=10727498.39, AI=11338965.79, AJ=11985286.84, AK=12668448.19, AL=13390549.74, AM=14153811.08, AN=14960578.31, AO=15813331.27, AP=16714691.15, AQ=17667428.55, AR=18674471.98, AS=19738916.88, AT=20864035.14, AU=22053285.15, AV=23310322.4, AW=24639010.78, AX=26043434.39, AY=27527910.15
[40] A="Outputs"
[41] A="Charity – Discounted costs"
    B  =NPV($B$9,34:34)   <- as written in B41  fmt [$$]#,##0.00
        values: B=974737.6031
[42] A="Government – discounted costs"
    B  =NPV($B$9,35:35)   <- as written in B42  fmt [$$]#,##0.00
        values: B=12616802.09
[43] A="Total (charity and gov) – Discounted costs"
    B  =SUM(B41:B42)   <- as written in B43  fmt [$$]#,##0.00
        values: B=13591539.7
[45] A="Discounted health benefit (DALYS)"
    B  =NPV($B$9+$B$10,36:36)   <- as written in B45  fmt #,##0.00
        values: B=3074.89483
[46] A="Discounted health benefit"
    B  =NPV($B$9+$B$10,37:37)   <- as written in B46  fmt [$$]#,##0.00
        values: B=69881023.83
[47] A="Discounted income benefit"
    B  =NPV($B$9+$B$10,38:38)   <- as written in B47  fmt [$$]#,##0.00
        values: B=24563363.34
[48] A="Total discounted benefit"
    B  =SUM(B46:B47)   <- as written in B48  fmt [$$]#,##0.00
        values: B=94444387.18
[50] A="Total discounted benefits minus government costs"
    B  =B48-B42   <- as written in B50  fmt [$$]#,##0.00
        values: B=81827585.08
[51] A="Total discounted benefits minus government and charity costs"
    B  =B48-B43   <- as written in B51  fmt [$$]#,##0.00
        values: B=80852847.48
[53] A="Total DALYs averted (if campaign is successful)"
    B  =B45/B19   <- as written in B53  fmt #,##0.00
        values: B=6457.15
[54] A="Total DALYs averted (expected)"
    B  =B45   <- as written in B54  fmt #,##0.00
        values: B=3074.89483
[56] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B47   <- as written in B56  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=24563363.34
    D  =B47/B46*B54   <- as written in D56  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=1080.833606
[58] A="Charity cost per life DALY averted (expected)"
    B  =B41/B45   <- as written in B58  fmt [$$]#,##0.00
        values: B=316.9986803
[59] A="Charity + gov cost per life DALY averted (expected)"
    B  =B43/B45   <- as written in B59  fmt [$$]#,##0.00
        values: B=4420.164086
[61] A="Charity – benefit-cost ratio"
    B  =B50/B41   <- as written in B61  fmt #,##0.00
        values: B=83.94832088
[62] A="Total (charity and gov) – benefit-cost ratio"
    B  =B48/B43   <- as written in B62  fmt #,##0.00
        values: B=6.948762928
```
