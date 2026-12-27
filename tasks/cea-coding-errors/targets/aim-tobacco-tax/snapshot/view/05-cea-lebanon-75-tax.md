# CEA - Lebanon (75% tax)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Lebanon"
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
        values: B=341272.1
[9] A="Time taken for campaign to be a success on average" | C="Our best guess so that it is comparable with other CEAs"
    B  entered values: B=3
[10] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0%
[11] A="% likelihood each year of government passing law without our intervention" | C="Our best guess so that it is comparable with other CEAs"
    B  entered values: B=0.075  fmt 0%
[12] A="Total annual DALYs due to tobacco consumption" | C="GBD compare 2019"
    B  entered values: B=224798.51  fmt #,##0
[13] A="Adult daily smoking prevalence" | C="WHO 2019 report"
    B  entered values: B=0.24  fmt 0%
[14] A="Trend in tobacco consumption" | C="WHO global report on trends in prevalence of tobacco use 2000-2025, third edition"
    B  =(0.431-0.425)/5   <- as written in B14  fmt 0.00%
        values: B=0.0012
[15] A="Price elasticity of tobacco" | C=""Estimates for low- and middle-income countries (LMICs) are more variable and somewhat greater in absolute terms (further from zero), with estimates clustered around –0.5" - The Economics of Tobacco and Tobacco Control"
    B  entered values: B=-0.5  fmt #,##0.00
[16] A="Tobacco excise tax rate" | C="WHO 2019 report"
    B  entered values: B=0.456  fmt 0.00%
[17] A="Price increase" | C="Calculation - ( (new price - old price) / old price)" | G="CORRECTED – cell was:" | I="We are aiming for a 75% excise tax rate"
    B  =(1.75-(1+B16))/(1+B16)   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.2019230769
    H  =0.75-B16   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.294
[18] A="New counterfactual tobacco consumption level" | C="Calculation - (reduction by initial level + trend in tobacco consumption * price increase * elasticity)"
    B  =(B13+B14)-((B13+B14)*B17*-B15)   <- as written in B18  fmt 0.00%
        values: B=0.2168480769
[19] A="Probability of success" | C="See calculations tab"
    B  =Calculations!$C$8   <- as written in B19  fmt 0.00%
        values: B=0.2714471243
[20] A="DALYs averted"
    B  =(B12*((B13-B18)/B13))*B19   <- as written in B20  fmt #,##0
        values: B=5886.464139
[21] A="Growth considerations"
[22] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=LB"
    B  entered values: B=4891  fmt "$"#,##0
[23] A="Country population" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=LB"
    B  entered values: B=6825442  fmt #,##0
[24] A="Country growth rate" | C="https://tradingeconomics.com/lebanon/gdp-growth-annual?embed/forecast#:~:text=In%20the%20long%2Dterm%2C%20the,according%20to%20our%20econometric%20models."
    B  entered values: B=0.025  fmt 0.00%
[25] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=LB"
    B  =33383246.86*1000   <- as written in B25  fmt "$"#,##0
        values: B=3.338324686e+10
[26] A="Tobacco economic impact (% of GDP)" | C=""The estimated total economic costs of smoking in LMICs range from 1.1% to 1.7% of GDP" - Tobacconomics"
    B  =AVERAGE(0.011,0.017)   <- as written in B26  fmt 0.00%
        values: B=0.014
[27] A="Economic benefits"
    B  =B26*B25*((B13-B18)/B13)   <- as written in B27  fmt "$"#,##0
        values: B=45085037.86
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
        values: E=92637.33015, F=92637.33015, G=92637.33015, H=92637.33015, I=92637.33015, J=92637.33015, K=92637.33015, L=92637.33015, M=92637.33015, N=92637.33015, O=92637.33015, P=92637.33015, Q=92637.33015, R=92637.33015, S=92637.33015, T=92637.33015, U=92637.33015, V=92637.33015, W=92637.33015, X=92637.33015, Y=92637.33015, Z=92637.33015, AA=92637.33015, AB=92637.33015, AC=92637.33015, AD=92637.33015, AE=92637.33015, AF=92637.33015, AG=92637.33015, AH=92637.33015, AI=92637.33015, AJ=92637.33015, AK=92637.33015, AL=92637.33015, AM=92637.33015, AN=92637.33015, AO=92637.33015, AP=92637.33015, AQ=92637.33015, AR=92637.33015, AS=92637.33015, AT=92637.33015, AU=92637.33015, AV=92637.33015, AW=92637.33015, AX=92637.33015, AY=92637.33015
[34] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$20   <- as written in E34  fmt #,##0.00
        values: E=5886.464139, F=5886.464139, G=5886.464139, H=5886.464139, I=5886.464139, J=5886.464139, K=5886.464139, L=5886.464139, M=5886.464139, N=5886.464139, O=5886.464139, P=5886.464139, Q=5886.464139, R=5886.464139, S=5886.464139, T=5886.464139, U=5886.464139, V=5886.464139, W=5886.464139, X=5886.464139, Y=5886.464139, Z=5886.464139, AA=5886.464139, AB=5886.464139, AC=5886.464139, AD=5886.464139, AE=5886.464139, AF=5886.464139, AG=5886.464139, AH=5886.464139, AI=5886.464139, AJ=5886.464139, AK=5886.464139, AL=5886.464139, AM=5886.464139, AN=5886.464139, AO=5886.464139, AP=5886.464139, AQ=5886.464139, AR=5886.464139, AS=5886.464139, AT=5886.464139, AU=5886.464139, AV=5886.464139, AW=5886.464139, AX=5886.464139, AY=5886.464139
[35] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E31), E34*($B$22*$B$28*(1+$B$24)^E31), 0)   <- as written in E35  fmt [$$]#,##0.00
        values: E=88982716.17, F=91207284.07, G=93487466.17, H=95824652.83, I=98220269.15, J=100675775.9, K=103192670.3, L=105772487, M=108416799.2, N=111127219.2, O=113905399.7, P=116753034.7, Q=119671860.5, R=122663657, S=125730248.5, T=128873504.7, U=132095342.3, V=135397725.8, W=138782669, X=142252235.7, Y=145808541.6, Z=149453755.2, AA=153190099, AB=157019851.5, AC=160945347.8, AD=164968981.5, AE=169093206, AF=173320536.2, AG=177653549.6, AH=182094888.3, AI=186647260.5, AJ=191313442, AK=196096278.1, AL=200998685, AM=206023652.2, AN=211174243.5, AO=216453599.6, AP=221864939.5, AQ=227411563, AR=233096852.1, AS=238924273.4, AT=244897380.3, AU=251019814.8, AV=257295310.1, AW=263727692.9, AX=270320885.2, AY=277078907.3
[36] A="Economic benefit" [note]
    B:D  =if(isnumber(B31), if(B31<=round($B$8,0), 0, $B$25*((1+$B$21)^B31)*$B$16), 0)   <- as written in B36  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E31), if(E31<=round($B$9-1,0), 0, $B$27*((1+$B$24)^E31)*$B$19), 0)   <- as written in E36  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=13508687.2, F=13846404.38, G=14192564.49, H=14547378.6, I=14911063.06, J=15283839.64, K=15665935.63, L=16057584.02, M=16459023.62, N=16870499.21, O=17292261.69, P=17724568.24, Q=18167682.44, R=18621874.5, S=19087421.37, T=19564606.9, U=20053722.07, V=20555065.12, W=21068941.75, X=21595665.3, Y=22135556.93, Z=22688945.85, AA=23256169.5, AB=23837573.74, AC=24433513.08, AD=25044350.91, AE=25670459.68, AF=26312221.17, AG=26970026.7, AH=27644277.37, AI=28335384.3, AJ=29043768.91, AK=29769863.13, AL=30514109.71, AM=31276962.45, AN=32058886.51, AO=32860358.68, AP=33681867.64, AQ=34523914.33, AR=35387012.19, AS=36271687.5, AT=37178479.69, AU=38107941.68, AV=39060640.22, AW=40037156.23, AX=41038085.13, AY=42064037.26
[38] A="Outputs" [note]
[39] A="Charity – Discounted costs"
    B  =NPV($B$10,32:32)   <- as written in B39  fmt [$$]#,##0.00
        values: B=865453.6478
[40] A="Government – discounted costs"
    B  =NPV($B$10+$B$11,33:33)   <- as written in B40  fmt [$$]#,##0.00
        values: B=577630.8694
[41] A="Total (charity and gov) – Discounted costs"
    B  =NPV($B$10,32:32)+NPV($B$10+B11,33:33)   <- as written in B41  fmt [$$]#,##0.00
        values: B=1443084.517
[43] A="Discounted health benefit (DALYS)"
    B  =NPV($B$10+$B$11,B34:AY34)   <- as written in B43  fmt #,##0
        values: B=36704.46237
[44] A="Discounted health benefit"
    B  =NPV($B$10+$B$11,B35:AY35)   <- as written in B44  fmt [$$]#,##0.00
        values: B=699588125.1
[45] A="Discounted income benefit"
    B  =NPV($B$10+B11,36:36)   <- as written in B45  fmt [$$]#,##0.00
        values: B=106206211.2
[46] A="Total discounted benefit"
    B  =SUM(B44:B45)   <- as written in B46  fmt [$$]#,##0.00
        values: B=805794336.3
[48] A="Total discounted benefits minus government costs"
    B  =B46-B40   <- as written in B48  fmt [$$]#,##0.00
        values: B=805216705.5
[49] A="Total discounted benefits minus government and charity costs"
    B  =B46-B41   <- as written in B49  fmt [$$]#,##0.00
        values: B=804351251.8
[51] A="Total DALYs averted (if campaign is successful)"
    B  =B43/B19   <- as written in B51  fmt #,##0
        values: B=135217.7241
[52] A="Total DALYs averted (expected)"
    B  =B43   <- as written in B52  fmt #,##0
        values: B=36704.46237
[54] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B45   <- as written in B54  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=106206211.2
    D  =B45/B44*B52   <- as written in D54  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=5572.195615
[56] A="Charity cost per life DALY averted (expected)"
    B  =B39/B43   <- as written in B56  fmt "$"#,##0
        values: B=23.57897629
[57] A="Charity + gov cost per life DALY averted (expected)"
    B  =B41/B43   <- as written in B57  fmt "$"#,##0
        values: B=39.31632353
[59] A="Gov cost per life DALY averted"
    B  =B40/B43   <- as written in B59  fmt [$$]#,##0.00
        values: B=15.73734724
[61] A="Charity – benefit-cost ratio"
    B  =B48/B39   <- as written in B61  fmt #,##0.00
        values: B=930.3984188
[62] A="Total (charity and gov) – benefit-cost ratio"
    B  =B46/B41   <- as written in B62  fmt 0.00
        values: B=558.3833287
```
