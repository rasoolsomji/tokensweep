# CEA - Mongolia (50% tax increas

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
    B  =B7*B24   <- as written in B8  fmt "$"#,##0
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
[17] A="Tobacco excise tax rate increase" | C="We assume a 50% tax increase will be achieved"
    B  entered values: B=0.5  fmt 0.00%
[18] A="Price increase" | C="Calculation - ( (new price - old price) / old price)" | G="CORRECTED – cell was:" | I="Calculation - excise tax rate * tax rate increase"
    B  =((1+B16*(1+B17))-(1+B16))/(1+B16)   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1607869742
    H  =B16*B17   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.237
[19] A="New counterfactual tobacco consumption level" | C="Calculation - (reduction by initial level * price increase * elasticity) - trend in tobacco consumption"
    B  =(B13-(B13*B18*-B15))+B14   <- as written in B19  fmt 0.00%
        values: B=0.1981134328
[20] A="Probability of success" | C="See calculations tab"
    B  =Calculations!C8   <- as written in B20  fmt 0.00%
        values: B=0.2714471243
[21] A="DALYs averted"
    B  =(B12*((B13-B19)/B13))*B20   <- as written in B21  fmt #,##0
        values: B=3592.541974
[22] A="Growth considerations"
[23] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=MN"
    B  entered values: B=4007.3  fmt "$"#,##0
[24] A="Country population" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=MN"
    B  entered values: B=3278292  fmt #,##0
[25] A="Country growth rate" | C="IMF World Economic Outlook 2021 predicted growth 2023-2026 average. See Future growth rates tab."
    B  =(INDEX('Future growth rates'!A:A,MATCH(B$1,'Future growth rates'!C:C,0)))/100   <- as written in B25  fmt 0.00%
        values: B=0.0525
[26] A="Country GDP" | C="https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=MN"
    B  =13137128.66*1000   <- as written in B26  fmt "$"#,##0
        values: B=1.313712866e+10
[27] A="Tobacco economic impact (% of GDP)" | C=""The estimated total economic costs of smoking in LMICs range from 1.1% to 1.7% of GDP" - Tobacconomics"
    B  =AVERAGE(0.011,0.017)   <- as written in B27  fmt 0.00%
        values: B=0.014
[28] A="Economic benefits"
    B  =B27*B26*((B13-B19)/B13)   <- as written in B28  fmt "$"#,##0
        values: B=18297150.38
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
        values: E=44494.1468, F=44494.1468, G=44494.1468, H=44494.1468, I=44494.1468, J=44494.1468, K=44494.1468, L=44494.1468, M=44494.1468, N=44494.1468, O=44494.1468, P=44494.1468, Q=44494.1468, R=44494.1468, S=44494.1468, T=44494.1468, U=44494.1468, V=44494.1468, W=44494.1468, X=44494.1468, Y=44494.1468, Z=44494.1468, AA=44494.1468, AB=44494.1468, AC=44494.1468, AD=44494.1468, AE=44494.1468, AF=44494.1468, AG=44494.1468, AH=44494.1468, AI=44494.1468, AJ=44494.1468, AK=44494.1468, AL=44494.1468, AM=44494.1468, AN=44494.1468, AO=44494.1468, AP=44494.1468, AQ=44494.1468, AR=44494.1468, AS=44494.1468, AT=44494.1468, AU=44494.1468, AV=44494.1468, AW=44494.1468, AX=44494.1468, AY=44494.1468
[35] A="Health benefit (DALYs)" [note]
    B:D  entered values: B=0, C=0, D=0  fmt #,##0.00
    E:AY  =$B$21   <- as written in E35  fmt #,##0.00
        values: E=3592.541974, F=3592.541974, G=3592.541974, H=3592.541974, I=3592.541974, J=3592.541974, K=3592.541974, L=3592.541974, M=3592.541974, N=3592.541974, O=3592.541974, P=3592.541974, Q=3592.541974, R=3592.541974, S=3592.541974, T=3592.541974, U=3592.541974, V=3592.541974, W=3592.541974, X=3592.541974, Y=3592.541974, Z=3592.541974, AA=3592.541974, AB=3592.541974, AC=3592.541974, AD=3592.541974, AE=3592.541974, AF=3592.541974, AG=3592.541974, AH=3592.541974, AI=3592.541974, AJ=3592.541974, AK=3592.541974, AL=3592.541974, AM=3592.541974, AN=3592.541974, AO=3592.541974, AP=3592.541974, AQ=3592.541974, AR=3592.541974, AS=3592.541974, AT=3592.541974, AU=3592.541974, AV=3592.541974, AW=3592.541974, AX=3592.541974, AY=3592.541974
[36] A="Health benefit" [note]
    B:D  entered values: B=0, C=0, D=0  fmt [$$]#,##0.00
    E:AY  =if(isnumber(E32), E35*($B$23*$B$29*(1+$B$25)^E32), 0)   <- as written in E36  fmt [$$]#,##0.00
        values: E=49465244.12, F=52062169.44, G=54795433.33, H=57672193.58, I=60699983.75, J=63886732.89, K=67240786.37, L=70770927.65, M=74486401.36, N=78396937.43, O=82512776.64, P=86844697.42, Q=91404044.03, R=96202756.34, S=101253401, T=106569204.6, U=112164087.8, V=118052702.5, W=124250469.3, X=130773619, Y=137639234, Z=144865293.8, AA=152470721.7, AB=160475434.6, AC=168900394.9, AD=177767665.6, AE=187100468.1, AF=196923242.6, AG=207261712.9, AH=218142952.8, AI=229595457.8, AJ=241649219.4, AK=254335803.4, AL=267688433, AM=281742075.8, AN=296533534.8, AO=312101545.3, AP=328486876.5, AQ=345732437.5, AR=363883390.4, AS=382987268.4, AT=403094100, AU=424256540.3, AV=446530008.7, AW=469972834.1, AX=494646407.9, AY=520615344.3
[37] A="Economic benefit" [note]
    B:D  =if(isnumber(B32), if(B32<=round($B$8,0), 0, $B$26*((1+$B$22)^B32)*$B$16), 0)   <- as written in B37  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=0, C=0, D=0
    E:AY  =if(isnumber(E32), if(E32<=round($B$9-1,0), 0, $B$28*((1+$B$25)^E32)*$B$20), 0)   <- as written in E37  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=6094767.184, F=6414742.461, G=6751516.44, H=7105971.053, I=7479034.534, J=7871683.847, K=8284947.249, L=8719906.979, M=9177702.096, N=9659531.456, O=10166656.86, P=10700406.34, Q=11262177.68, R=11853442, S=12475747.71, T=13130724.46, U=13820087.5, V=14545642.09, W=15309288.3, X=16113025.94, Y=16958959.8, Z=17849305.19, AA=18786393.71, AB=19772679.38, AC=20810745.05, AD=21903309.16, AE=23053232.89, AF=24263527.62, AG=25537362.82, AH=26878074.37, AI=28289173.27, AJ=29774354.87, AK=31337508.5, AL=32982727.7, AM=34714320.9, AN=36536822.75, AO=38455005.94, AP=40473893.75, AQ=42598773.18, AR=44835208.77, AS=47189057.23, AT=49666482.73, AU=52273973.07, AV=55018356.66, AW=57906820.39, AX=60946928.46, AY=64146642.2
[39] A="Outputs" [note]
[40] A="Charity – Discounted costs"
    B  =NPV($B$10,33:33)   <- as written in B40  fmt [$$]#,##0.00
        values: B=865453.6478
[41] A="Government – discounted costs"
    B  =NPV($B$10+$B$11,34:34)   <- as written in B41  fmt [$$]#,##0.00
        values: B=277438.8323
[42] A="Total (charity and gov) – Discounted costs"
    B  =NPV($B$10,33:33)+NPV($B$10+B11,34:34)   <- as written in B42  fmt [$$]#,##0.00
        values: B=1142892.48
[44] A="Discounted health benefit (DALYS)"
    B  =NPV($B$10+$B$11,B35:AY35)   <- as written in B44  fmt #,##0
        values: B=22400.93859
[45] A="Discounted health benefit"
    B  =NPV($B$10+$B$11,B36:AY36)   <- as written in B45  fmt [$$]#,##0.00
        values: B=533005057.1
[46] A="Discounted income benefit"
    B  =NPV($B$10+B11,37:37)   <- as written in B46  fmt [$$]#,##0.00
        values: B=65673217.41
[47] A="Total discounted benefit"
    B  =SUM(B45:B46)   <- as written in B47  fmt [$$]#,##0.00
        values: B=598678274.6
[49] A="Total discounted benefits minus government costs"
    B  =B47-B41   <- as written in B49  fmt [$$]#,##0.00
        values: B=598400835.7
[50] A="Total discounted benefits minus government and charity costs"
    B  =B47-B42   <- as written in B50  fmt [$$]#,##0.00
        values: B=597535382.1
[52] A="Total DALYs averted (if campaign is successful)"
    B  =B44/B20   <- as written in B52  fmt #,##0
        values: B=82524.13301
[53] A="Total DALYs averted (expected)"
    B  =B44   <- as written in B53  fmt #,##0
        values: B=22400.93859
[55] A="+ economic benefits of" | C="or equivelent to" | E="DALYs"
    B  =B46   <- as written in B55  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=65673217.41
    D  =B46/B45*B53   <- as written in D55  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2760.089591
[57] A="Charity cost per life DALY averted (expected)"
    B  =B40/B44   <- as written in B57  fmt "$"#,##0
        values: B=38.63470472
[58] A="Charity + gov cost per life DALY averted (expected)"
    B  =B42/B44   <- as written in B58  fmt "$"#,##0
        values: B=51.01984792
[60] A="Gov cost per life DALY averted"
    B  =B41/B44   <- as written in B60  fmt [$$]#,##0.00
        values: B=12.3851432
[62] A="Charity – benefit-cost ratio"
    B  =B49/B40   <- as written in B62  fmt #,##0.00
        values: B=691.4302542
[63] A="Total (charity and gov) – benefit-cost ratio"
    B  =B47/B42   <- as written in B63  fmt 0.00
        values: B=523.8272935
```
