# CEA - Lebanon (50% tax increase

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
    B  =B7*B24   <- as written in B8  fmt "$"#,##0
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
[17] A="Tobacco excise tax rate increase" | C="We assume a 50% tax increase will be achieved"
    B  entered values: B=0.5  fmt 0.00%
[18] A="Price increase" | C="Calculation - ( (new price - old price) / old price)" | G="CORRECTED – cell was:" | I="Calculation - excise tax rate * tax rate increase"
    B  =((1+B16*(1+B17))-(1+B16))/(1+B16)   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1565934066
    H  =B16*B17   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.228
[19] A="New counterfactual tobacco consumption level" | C="Calculation - (reduction by initial level + trend in tobacco consumption * price increase * elasticity)"
    B  =(B13+B14)-((B13+B14)*B18*-B15)   <- as written in B19  fmt 0.00%
        values: B=0.2223148352
[20] A="Probability of success" | C="See calculations tab"
    B  =Calculations!$C$8   <- as written in B20  fmt 0.00%
        values: B=0.2714471243
[21] A="DALYs averted"
    B  =(B12*((B13-B19)/B13))*B20   <- as written in B21  fmt #,##0
        values: B=4496.520148
[22] A="Growth considerations"
[23] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=LB"
    B  entered values: B=4891  fmt "$"#,##0
[24] A="Country population" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=LB"
    B  entered values: B=6825442  fmt #,##0
[25] A="Country growth rate" | C="https://tradingeconomics.com/lebanon/gdp-growth-annual?embed/forecast#:~:text=In%20the%20long%2Dterm%2C%20the,according%20to%20our%20econometric%20models."
    B  entered values: B=0.025  fmt 0.00%
[26] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=LB"
    B  =33383246.86*1000   <- as written in B26  fmt "$"#,##0
        values: B=3.338324686e+10
[27] A="Tobacco economic impact (% of GDP)" | C=""The estimated total economic costs of smoking in LMICs range from 1.1% to 1.7% of GDP" - Tobacconomics"
    B  =AVERAGE(0.011,0.017)   <- as written in B27  fmt 0.00%
        values: B=0.014
[28] A="Economic benefits"
    B  =B27*B26*((B13-B19)/B13)   <- as written in B28  fmt "$"#,##0
        values: B=34439313.03
[29] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8
[31] A="Calculations"
[32] A="Year"
    B:AY  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=41, AQ=42, AR=43, AS=44, AT=45, AU=46, AV=47, AW=48, AX=49, AY=50
[33] A="Charity costs" [note]
    B  =$B$3   <- as written in B33  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=125000
    C:E  =$B$4   <- as written in C33  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=225000, D=225000, E=225000
    F:H  =$B$4*$B$20   <- as written in F33  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=61075.60297, G=61075.60297, H=61075.60297
    I:AY  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0  fmt [$$]#,##0.00
[34] A="Government costs" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =$B$8*$B$20   <- as written in E34  fmt [$$]#,##0.00
        values: E=92637.33015, F=92637.33015, G=92637.33015, H=92637.33015, I=92637.33015, J=92637.33015, K=92637.33015, L=92637.33015, M=92637.33015, N=92637.33015, O=92637.33015, P=92637.33015, Q=92637.33015, R=92637.33015, S=92637.33015, T=92637.33015, U=92637.33015, V=92637.33015, W=92637.33015, X=92637.33015, Y=92637.33015, Z=92637.33015, AA=92637.33015, AB=92637.33015, AC=92637.33015, AD=92637.33015, AE=92637.33015, AF=92637.33015, AG=92637.33015, AH=92637.33015, AI=92637.33015, AJ=92637.33015, AK=92637.33015, AL=92637.33015, AM=92637.33015, AN=92637.33015, AO=92637.33015, AP=92637.33015, AQ=92637.33015, AR=92637.33015, AS=92637.33015, AT=92637.33015, AU=92637.33015, AV=92637.33015, AW=92637.33015, AX=92637.33015, AY=92637.33015
[35] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$21   <- as written in E35  fmt #,##0.00
        values: E=4496.520148, F=4496.520148, G=4496.520148, H=4496.520148, I=4496.520148, J=4496.520148, K=4496.520148, L=4496.520148, M=4496.520148, N=4496.520148, O=4496.520148, P=4496.520148, Q=4496.520148, R=4496.520148, S=4496.520148, T=4496.520148, U=4496.520148, V=4496.520148, W=4496.520148, X=4496.520148, Y=4496.520148, Z=4496.520148, AA=4496.520148, AB=4496.520148, AC=4496.520148, AD=4496.520148, AE=4496.520148, AF=4496.520148, AG=4496.520148, AH=4496.520148, AI=4496.520148, AJ=4496.520148, AK=4496.520148, AL=4496.520148, AM=4496.520148, AN=4496.520148, AO=4496.520148, AP=4496.520148, AQ=4496.520148, AR=4496.520148, AS=4496.520148, AT=4496.520148, AU=4496.520148, AV=4496.520148, AW=4496.520148, AX=4496.520148, AY=4496.520148
[36] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E32), E35*($B$23*$B$29*(1+$B$25)^E32), 0)   <- as written in E36  fmt [$$]#,##0.00
        values: E=67971632.32, F=69670923.13, G=71412696.21, H=73198013.61, I=75027963.95, J=76903663.05, K=78826254.63, L=80796910.99, M=82816833.77, N=84887254.61, O=87009435.98, P=89184671.87, Q=91414288.67, R=93699645.89, S=96042137.04, T=98443190.46, U=100904270.2, V=103426877, W=106012548.9, X=108662862.6, Y=111379434.2, Z=114163920, AA=117018018, AB=119943468.5, AC=122942055.2, AD=126015606.6, AE=129165996.8, AF=132395146.7, AG=135705025.3, AH=139097651, AI=142575092.2, AJ=146139469.6, AK=149792956.3, AL=153537780.2, AM=157376224.7, AN=161310630.3, AO=165343396.1, AP=169476981, AQ=173713905.5, AR=178056753.1, AS=182508172, AT=187070876.3, AU=191747648.2, AV=196541339.4, AW=201454872.9, AX=206491244.7, AY=211653525.8
[37] A="Economic benefit" [note]
    B:D  =if(isnumber(B32), if(B32<=round($B$8,0), 0, $B$26*((1+$B$22)^B32)*$B$16), 0)   <- as written in B37  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E32), if(E32<=round($B$9-1,0), 0, $B$28*((1+$B$25)^E32)*$B$20), 0)   <- as written in E37  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=10318942.36, F=10576915.92, G=10841338.82, H=11112372.29, I=11390181.6, J=11674936.14, K=11966809.54, L=12265979.78, M=12572629.27, N=12886945, O=13209118.63, P=13539346.6, Q=13877830.26, R=14224776.02, S=14580395.42, T=14944905.3, U=15318527.94, V=15701491.13, W=16094028.41, X=16496379.12, Y=16908788.6, Z=17331508.32, AA=17764796.02, AB=18208915.92, AC=18664138.82, AD=19130742.29, AE=19609010.85, AF=20099236.12, AG=20601717.02, AH=21116759.95, AI=21644678.95, AJ=22185795.92, AK=22740440.82, AL=23308951.84, AM=23891675.64, AN=24488967.53, AO=25101191.72, AP=25728721.51, AQ=26371939.55, AR=27031238.04, AS=27707018.99, AT=28399694.46, AU=29109686.82, AV=29837428.99, AW=30583364.72, AX=31347948.84, AY=32131647.56
[39] A="Outputs" [note]
[40] A="Charity – Discounted costs"
    B  =NPV($B$10,33:33)   <- as written in B40  fmt [$$]#,##0.00
        values: B=865453.6478
[41] A="Government – discounted costs"
    B  =NPV($B$10+$B$11,34:34)   <- as written in B41  fmt [$$]#,##0.00
        values: B=577630.8694
[42] A="Total (charity and gov) – Discounted costs"
    B  =NPV($B$10,33:33)+NPV($B$10+B11,34:34)   <- as written in B42  fmt [$$]#,##0.00
        values: B=1443084.517
[44] A="Discounted health benefit (DALYS)"
    B  =NPV($B$10+$B$11,B35:AY35)   <- as written in B44  fmt #,##0
        values: B=28037.60469
[45] A="Discounted health benefit"
    B  =NPV($B$10+$B$11,B36:AY36)   <- as written in B45  fmt [$$]#,##0.00
        values: B=534397564.6
[46] A="Discounted income benefit"
    B  =NPV($B$10+B11,37:37)   <- as written in B46  fmt [$$]#,##0.00
        values: B=81128221.87
[47] A="Total discounted benefit"
    B  =SUM(B45:B46)   <- as written in B47  fmt [$$]#,##0.00
        values: B=615525786.5
[49] A="Total discounted benefits minus government costs"
    B  =B47-B41   <- as written in B49  fmt [$$]#,##0.00
        values: B=614948155.6
[50] A="Total discounted benefits minus government and charity costs"
    B  =B47-B42   <- as written in B50  fmt [$$]#,##0.00
        values: B=614082702
[52] A="Total DALYs averted (if campaign is successful)"
    B  =B44/B20   <- as written in B52  fmt #,##0
        values: B=103289.3782
[53] A="Total DALYs averted (expected)"
    B  =B44   <- as written in B53  fmt #,##0
        values: B=28037.60469
[55] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B46   <- as written in B55  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=81128221.87
    D  =B46/B45*B53   <- as written in D55  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=4256.458421
[57] A="Charity cost per life DALY averted (expected)"
    B  =B40/B44   <- as written in B57  fmt "$"#,##0
        values: B=30.86760289
[58] A="Charity + gov cost per life DALY averted (expected)"
    B  =B42/B44   <- as written in B58  fmt "$"#,##0
        values: B=51.4696078
[60] A="Gov cost per life DALY averted"
    B  =B41/B44   <- as written in B60  fmt [$$]#,##0.00
        values: B=20.6020049
[62] A="Charity – benefit-cost ratio"
    B  =B49/B40   <- as written in B62  fmt #,##0.00
        values: B=710.5500765
[63] A="Total (charity and gov) – benefit-cost ratio"
    B  =B47/B42   <- as written in B63  fmt 0.00
        values: B=426.5348143
```
