# CEA - Mongolia (75% tax)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Mongolia"
[2] A="Inputs" | B="Expected" | C="Description"
[3] A="Fixed charity costs" | C="Fixed costs of starting the charity. $100k set up costs assumed."
    B  entered values: B=125000  fmt "$"#,##0
[4] A="Ongoing charity costs" | C="Costs roughly based on 4 staff members plus additional buffer."
    B  entered values: B=225000  fmt "$"#,##0
[5] A="Charity years operating" | C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=7
[6] A="Stopping point if charity is unsuccessful" | C="If after 4 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=4
[7] A="Per capita cost of regulation" | C="WHO best buys - https://www.who.int/ncds/management/a_Assessment_of_need_and_intervention_coverage.pdf"
    B  entered values: B=0.05  fmt "$"#,##0.00
[8] A="Ongoing cost of regulation" | C="Cost of regulation per person * number of people"
    B  =B7*B23   <- as written in B8  fmt "$"#,##0
        values: B=163914.6
[9] A="Time taken for campaign to be a success on average" | C="Our best guess so that it is comparable with other CEAs"
    B  entered values: B=3
[10] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[11] A="% likelihood each year of government passing law without our intervention" | C="Our best guess so that it is comparable with other CEAs"
    B  entered values: B=0.075  fmt 0%
[12] A="Total annual DALYs due to tobacco consumption" | C="GBD compare 2019"
    B  entered values: B=133033.69  fmt #,##0
[13] A="Adult daily smoking prevalence" | C="WHO 2019 report"
    B  entered values: B=0.22  fmt 0%
[14] A="Trend in tobacco consumption" | C="WHO global report on trends in prevalence of tobacco use 2000-2025, third edition"
    B  =(0.245-0.266)/5   <- as written in B14  fmt 0.00%
        values: B=-0.0042
[15] A="Price elasticity of tobacco" | C=""Estimates for low- and middle-income countries (LMICs) are more variable and somewhat greater in absolute terms (further from zero), with estimates clustered around –0.5" - The Economics of Tobacco and Tobacco Control"
    B  entered values: B=-0.5  fmt #,##0.00
[16] A="Tobacco excise tax rate" | C="WHO 2019 report"
    B  entered values: B=0.474  fmt 0.00%
[17] A="Price increase" | C="Calculation - ( (new price - old price) / old price)" | G="CORRECTED – cell was:" | I="We are aiming for a 75% excise tax rate"
    B  =(1.75-(1+B16))/(1+B16)   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1872455902
    H  =0.75-B16   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.276
[18] A="New counterfactual tobacco consumption level" | C="Calculation - (reduction by initial level * price increase * elasticity) - trend in tobacco consumption"
    B  =(B13-(B13*B17*-B15))+B14   <- as written in B18  fmt 0.00%
        values: B=0.1952029851
[19] A="Probability of success" | C="See calculations tab"
    B  =Calculations!$C$8   <- as written in B19  fmt 0.00%
        values: B=0.2714471243
[20] A="DALYs averted"
    B  =(B12*((B13-B18)/B13))*B19   <- as written in B20  fmt #,##0
        values: B=4070.273619
[21] A="Growth considerations"
[22] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=MN"
    B  entered values: B=4007.3  fmt "$"#,##0
[23] A="Country population" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=MN"
    B  entered values: B=3278292  fmt #,##0
[24] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B24  fmt 0.00%
        values: B=0.0525
[25] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=MN"
    B  =13137128.66*1000   <- as written in B25  fmt "$"#,##0
        values: B=1.313712866e+10
[26] A="Tobacco economic impact (% of GDP)" | C=""The estimated total economic costs of smoking in LMICs range from 1.1% to 1.7% of GDP" - Tobacconomics"
    B  =AVERAGE(0.011,0.017)   <- as written in B26  fmt 0.00%
        values: B=0.014
[27] A="Economic benefits"
    B  =B26*B25*((B13-B18)/B13)   <- as written in B27  fmt "$"#,##0
        values: B=20730282.07
[28] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8
[30] A="Calculations"
[31] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[32] A="Charity costs" [note]
    B  =$B$3   <- as written in B32  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$19   <- as written in F32  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=61075.60297, G=61075.60297, H=61075.60297
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[33] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$8*$B$19   <- as written in E33  fmt [$$]#,##0.00
        values: E=44494.1468, F=44494.1468, G=44494.1468, H=44494.1468, I=44494.1468, J=44494.1468, K=44494.1468, L=44494.1468, M=44494.1468, N=44494.1468, O=44494.1468, P=44494.1468, Q=44494.1468, R=44494.1468, S=44494.1468, T=44494.1468, U=44494.1468, V=44494.1468, W=44494.1468, X=44494.1468, Y=44494.1468, Z=44494.1468, AA=44494.1468, AB=44494.1468, AC=44494.1468, AD=44494.1468, AE=44494.1468, AF=44494.1468, AG=44494.1468, AH=44494.1468, AI=44494.1468, AJ=44494.1468, AK=44494.1468, AL=44494.1468, AM=44494.1468, AN=44494.1468, AO=44494.1468, AP=44494.1468, AQ=44494.1468, AR=44494.1468, AS=44494.1468, AT=44494.1468, AU=44494.1468, AV=44494.1468, AW=44494.1468, AX=44494.1468, AY=44494.1468
[34] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$20   <- as written in E34  fmt #,##0.00
        values: E=4070.273619, F=4070.273619, G=4070.273619, H=4070.273619, I=4070.273619, J=4070.273619, K=4070.273619, L=4070.273619, M=4070.273619, N=4070.273619, O=4070.273619, P=4070.273619, Q=4070.273619, R=4070.273619, S=4070.273619, T=4070.273619, U=4070.273619, V=4070.273619, W=4070.273619, X=4070.273619, Y=4070.273619, Z=4070.273619, AA=4070.273619, AB=4070.273619, AC=4070.273619, AD=4070.273619, AE=4070.273619, AF=4070.273619, AG=4070.273619, AH=4070.273619, AI=4070.273619, AJ=4070.273619, AK=4070.273619, AL=4070.273619, AM=4070.273619, AN=4070.273619, AO=4070.273619, AP=4070.273619, AQ=4070.273619, AR=4070.273619, AS=4070.273619, AT=4070.273619, AU=4070.273619, AV=4070.273619, AW=4070.273619, AX=4070.273619, AY=4070.273619
[35] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E31), E34*($B$22*$B$28*(1+$B$24)^E31), 0)   <- as written in E35  fmt [$$]#,##0.00
        values: E=56043069.14, F=58985330.27, G=62082060.11, H=65341368.26, I=68771790.09, J=72382309.07, K=76182380.3, L=80181955.27, M=84391507.92, N=88822062.08, O=93485220.34, P=98393194.41, Q=103558837.1, R=108995676.1, S=114717949.1, T=120740641.4, U=127079525.1, V=133751200.1, W=140773138.1, X=148163727.9, Y=155942323.6, Z=164129295.6, AA=172746083.6, AB=181815253, AC=191360553.8, AD=201406982.8, AE=211980849.4, AF=223109844, AG=234823110.9, AH=247151324.2, AI=260126768.7, AJ=273783424.1, AK=288157053.8, AL=303285299.1, AM=319207777.3, AN=335966185.7, AO=353604410.4, AP=372168641.9, AQ=391707495.7, AR=412272139.2, AS=433916426.5, AT=456697038.9, AU=480673633.4, AV=505908999.2, AW=532469221.6, AX=560423855.8, AY=589846108.2
[36] A="Economic benefit" [note]
    B:D  =if(isnumber(B31), if(B31<=round($B$8,0), 0, $B$25*((1+$B$21)^B31)*$B$16), 0)   <- as written in B36  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E31), if(E31<=round($B$9-1,0), 0, $B$27*((1+$B$24)^E31)*$B$19), 0)   <- as written in E36  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=6905241.544, F=7267766.725, G=7649324.478, H=8050914.013, I=8473586.998, J=8918450.316, K=9386668.957, L=9879469.078, M=10398141.2, N=10944043.62, O=11518605.91, P=12123332.72, Q=12759807.69, R=13429697.59, S=14134756.71, T=14876831.44, U=15657865.09, V=16479903.01, W=17345097.91, X=18255715.56, Y=19214140.62, Z=20222883, AA=21284584.36, AB=22402025.04, AC=23578131.36, AD=24815983.25, AE=26118822.37, AF=27490060.55, AG=28933288.73, AH=30452286.38, AI=32051031.42, AJ=33733710.57, AK=35504730.37, AL=37368728.72, AM=39330586.98, AN=41395442.79, AO=43568703.54, AP=45856060.48, AQ=48263503.65, AR=50797337.59, AS=53464197.82, AT=56271068.2, AU=59225299.28, AV=62334627.49, AW=65607195.44, AX=69051573.2, AY=72676780.79
[38] A="Outputs" [note]
[39] A="Charity – Discounted costs"
    B  =NPV($B$10,32:32)   <- as written in B39  fmt [$$]#,##0.00
        values: B=865453.6478
[40] A="Government – discounted costs"
    B  =NPV($B$10+$B$11,33:33)   <- as written in B40  fmt [$$]#,##0.00
        values: B=277438.8323
[41] A="Total (charity and gov) – Discounted costs"
    B  =NPV($B$10,32:32)+NPV($B$10+B11,33:33)   <- as written in B41  fmt [$$]#,##0.00
        values: B=1142892.48
[43] A="Discounted health benefit (DALYS)"
    B  =NPV($B$10+$B$11,B34:AY34)   <- as written in B43  fmt #,##0
        values: B=25379.78681
[44] A="Discounted health benefit"
    B  =NPV($B$10+$B$11,B35:AY35)   <- as written in B44  fmt [$$]#,##0.00
        values: B=603883389.2
[45] A="Discounted income benefit"
    B  =NPV($B$10+B11,36:36)   <- as written in B45  fmt [$$]#,##0.00
        values: B=74406358.02
[46] A="Total discounted benefit"
    B  =SUM(B44:B45)   <- as written in B46  fmt [$$]#,##0.00
        values: B=678289747.2
[48] A="Total discounted benefits minus government costs"
    B  =B46-B40   <- as written in B48  fmt [$$]#,##0.00
        values: B=678012308.4
[49] A="Total discounted benefits minus government and charity costs"
    B  =B46-B41   <- as written in B49  fmt [$$]#,##0.00
        values: B=677146854.8
[51] A="Total DALYs averted (if campaign is successful)"
    B  =B43/B19   <- as written in B51  fmt #,##0
        values: B=93498.08686
[52] A="Total DALYs averted (expected)"
    B  =B43   <- as written in B52  fmt #,##0
        values: B=25379.78681
[54] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B45   <- as written in B54  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=74406358.02
    D  =B45/B44*B52   <- as written in D54  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=3127.122781
[56] A="Charity cost per life DALY averted (expected)"
    B  =B39/B43   <- as written in B56  fmt "$"#,##0
        values: B=34.10011496
[57] A="Charity + gov cost per life DALY averted (expected)"
    B  =B41/B43   <- as written in B57  fmt "$"#,##0
        values: B=45.03160286
[59] A="Gov cost per life DALY averted"
    B  =B40/B43   <- as written in B59  fmt [$$]#,##0.00
        values: B=10.9314879
[61] A="Charity – benefit-cost ratio"
    B  =B48/B39   <- as written in B61  fmt #,##0.00
        values: B=783.4183958
[62] A="Total (charity and gov) – benefit-cost ratio"
    B  =B46/B41   <- as written in B62  fmt 0.00
        values: B=593.4851782
```
