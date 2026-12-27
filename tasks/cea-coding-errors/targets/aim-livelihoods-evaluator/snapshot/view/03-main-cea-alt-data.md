# Main CEA - Alt Data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Establishing a livelihoods non-profit evaluator"
[2] A="Cost-effectiveness Analysis"
[3] A="• This CEA examines the cost-effectivess of a charity evaluator. • The evaluator would identify high-value opportunities and influence donors to move funds to charities delivering interventions which increase the incomes of beneficiaries. • We model the non-profit's first five years in operation given the high levels of uncertainty involved."
[5] B="Value" | C="Units" | D="Description" | E="Source"
[6] A="Assumptions"
[7] A="Discount rate" | C="%" | E="AIM assumption"
    B  entered values: B=0.04  fmt 0%
[8] A="One year of doubled consumption to DALYs" | C="Ratio" | E="AIM assumption"
    B  =1/2.5   <- as written in B8  fmt #,##0.000
        values: B=0.4
[10] A="Tractability"
[11] A="Probability of success" | C="%" | E="Probability of success"
    B  ='Probability of Success'!$B$7   <- as written in B11  fmt 0%
        values: B=0.5573717949
[12] A="Last year charity runs if unsuccessful" | C="years" | E="Subjective assumption"
    B  entered values: B=3  fmt #,##0
[13] A="If charity is unsuccessful, what % of successful money moved will be moved" | C="%" | E="Subjective assumption"
    B  entered values: B=0.2  fmt 0%
[15] A="Operating costs"
[16] A="• Tab reference evaluator financials includes the analysis of GiveWell, Giving Green, and Animal Charity Evaluator financials - we use the average spend for each of the first five years and apply a multiplier to account for our expectation that this organization will need to pay higher salaries."
[17] A="Multiplier" | C="Multiplier" | D="Inflation factor to account for hiring of development economists/senior researchers"
    B  entered values: B=1.5
[18] A="Operating costs total Year _"
[19] C="USD (2023)"
    A  entered values: A=1
    B  =HLOOKUP(A19,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B19  fmt #,##0
        values: B=137404.647
[20] C="USD (2023)"
    A  entered values: A=2
    B  =HLOOKUP(A20,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B20  fmt #,##0
        values: B=274028.3025
[21] C="USD (2023)"
    A  entered values: A=3
    B  =HLOOKUP(A21,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B21  fmt #,##0
        values: B=580595.4008
[22] C="USD (2023)"
    A  entered values: A=4
    B  =HLOOKUP(A22,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B22  fmt #,##0
        values: B=739634.3816
[23] C="USD (2023)"
    A  entered values: A=5
    B  =HLOOKUP(A23,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B23  fmt #,##0
        values: B=949946.123
[24] C="USD (2023)"
    A  entered values: A=6
    B  =HLOOKUP(A24,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B24  fmt #,##0
        values: B=1329599.682
[25] C="USD (2023)"
    A  entered values: A=7
    B  =HLOOKUP(A25,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B25  fmt #,##0
        values: B=1780973.099
[26] C="USD (2023)"
    A  entered values: A=8
    B  =HLOOKUP(A26,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B26  fmt #,##0
        values: B=2560653.217
[27] C="USD (2023)"
    A  entered values: A=9
    B  =HLOOKUP(A27,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B27  fmt #,##0
        values: B=4526614.693
[28] C="USD (2023)"
    A  entered values: A=10
    B  =HLOOKUP(A28,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B28  fmt #,##0
        values: B=6916477.129
[29] C="USD (2023)"
    A  entered values: A=11
    B  =HLOOKUP(A29,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B29  fmt #,##0
        values: B=6077644.545
[30] C="USD (2023)"
    A  entered values: A=12
    B  =HLOOKUP(A30,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B30  fmt #,##0
        values: B=8211899.991
[31] C="USD (2023)"
    A  entered values: A=13
    B  =HLOOKUP(A31,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B31  fmt #,##0
        values: B=10634940.67
[32] C="USD (2023)"
    A  entered values: A=14
    B  =HLOOKUP(A32,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B32  fmt #,##0
        values: B=15123038.14
[33] C="USD (2023)"
    A  entered values: A=15
    B  =HLOOKUP(A33,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B33  fmt #,##0
        values: B=18841504.5
[34] C="USD (2023)"
    A  entered values: A=16
    B  =HLOOKUP(A34,'Reference Evaluator Financials'!$E$46:$T$56,10,0)*$B$17   <- as written in B34  fmt #,##0
        values: B=22015345.5
[36] A="Impact - shifting money to more effective interventions"
[37] A="• We attempt to estimate the value of shifting donations to more effective interventions - we conservatively assume that shifts will - on average - move money from Give Directly - (pre-GiveWell 2024 update) to a more effective intervention."
[38] A="Income doublings per USD donated to GiveDirectly" | C="Consumption Doublings" | D="Note we still use GiveWell's pre-Novemember 2024 update numbers"
    B  entered values: B=0.0069971428  fmt 0.000
[39] A="Presumed cost-effectiveness ratio of identified opportunties" | C="Multiplier" | D="Considering the update to GiveWell's analysis of cost-effectiveness for GiveDirectly we subjectively assume that the evaluator will comfortably find opportunities for funding in the 3x bar - we think this is a conservative assumption. For example, Founders Pledge estimated that Imagine Worldwide - a Malawian education charity - is 10.9 times as cost-effective as GiveDirectly, and believes TaRL Afr…"
    B  entered values: B=3
[40] A="Income doublings per USD donated to new opporuntities identified" | C="Consumption Doublings"
    B  =B38*B39   <- as written in B40  fmt 0.000
        values: B=0.0209914284
[42] A="Money moved"
[43] A="• Tab reference evaluator financials includes the analysis of GiveWell, Giving Green, and Animal Charity Evaluator financials - we use the average money moved for each of the first five years and apply some discounts to account for uncertainty and conservatism."
[44] A="True effect size" | C="%" | D="Subjective Input. Have used Coville & Vivalt's 2017 figure as taken from Rosie Bettle's Replicability and generalisability. It's probably not super relevant as a discount for this situation, but I thought it was a better external validity base than picking a number out of a hat." | E="Coville & Vivalt's 2017"
    B  entered values: B=0.69  fmt 0%
[45] A="New money raised as % total money moved" | C="%" | D="From AIM's Effective Giving Incubation Report: 'Further, we find good evidence that the percentage of money raised that is counterfactual (i.e. would not have otherwise been donated) is about 50% of the total raised'. Maybe charity evaluators raise less new funding than effective giving organizations. If they are 50%, maybe 35% is a reasonable assumption." | E="https://9475dbf4-555e-4808-9886-5f8ee815cc82.usrfiles.com/ugd/9475db_d06fa170d29349318fe61cd87f1d5faa.pdf"
    B  entered values: B=0.35  fmt 0%
[46] A="Money moved totals Year _"
[47] C="USD (2023)"
    A  entered values: A=1
    B  =HLOOKUP(A47,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B47  fmt #,##0
        values: B=98300.6189
[48] C="USD (2023)"
    A  entered values: A=2
    B  =HLOOKUP(A48,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B48  fmt #,##0
        values: B=696947.39
[49] C="USD (2023)"
    A  entered values: A=3
    B  =HLOOKUP(A49,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B49  fmt #,##0
        values: B=1876493.103
[50] C="USD (2023)"
    A  entered values: A=4
    B  =HLOOKUP(A50,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B50  fmt #,##0
        values: B=4024644.909
[51] C="USD (2023)"
    A  entered values: A=5
    B  =HLOOKUP(A51,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B51  fmt #,##0
        values: B=4919777.705
[52] C="USD (2023)"
    A  entered values: A=6
    B  =HLOOKUP(A52,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B52  fmt #,##0
        values: B=6965410.138
[53] C="USD (2023)"
    A  entered values: A=7
    B  =HLOOKUP(A53,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B53  fmt #,##0
        values: B=11661285.79
[54] C="USD (2023)"
    A  entered values: A=8
    B  =HLOOKUP(A54,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B54  fmt #,##0
        values: B=18395853.22
[55] C="USD (2023)"
    A  entered values: A=9
    B  =HLOOKUP(A55,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B55  fmt #,##0
        values: B=53649614.96
[56] C="USD (2023)"
    A  entered values: A=10
    B  =HLOOKUP(A56,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B56  fmt #,##0
        values: B=48322149.79
[57] C="USD (2023)"
    A  entered values: A=11
    B  =HLOOKUP(A57,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B57  fmt #,##0
        values: B=60880673.26
[58] C="USD (2023)"
    A  entered values: A=12
    B  =HLOOKUP(A58,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B58  fmt #,##0
        values: B=116573196.5
[59] C="USD (2023)"
    A  entered values: A=13
    B  =HLOOKUP(A59,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B59  fmt #,##0
        values: B=123502838.2
[60] C="USD (2023)"
    A  entered values: A=14
    B  =HLOOKUP(A60,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B60  fmt #,##0
        values: B=195191674.8
[61] C="USD (2023)"
    A  entered values: A=15
    B  =HLOOKUP(A61,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B61  fmt #,##0
        values: B=396855537.9
[62] C="USD (2023)"
    A  entered values: A=16
    B  =HLOOKUP(A62,'Reference Evaluator Financials'!$E$21:$T$31,10,0)*$B$44   <- as written in B62  fmt #,##0
        values: B=303971071.9
[64] A="Results (Timeline)"
[65] A="Year"
    C:R  entered values: C=1, D=2, E=3, F=4, G=5, H=6, I=7, J=8, K=9, L=10, M=11, N=12, O=13, P=14, Q=15, R=16
[66] A="Operating costs (if succesful)" | B="USD (2023)"
    C:R  =VLOOKUP(C65,$A$19:$B$34,2)   <- as written in C66  fmt #,##0
        values: C=137404.647, D=274028.3025, E=580595.4008, F=739634.3816, G=949946.123, H=1329599.682, I=1780973.099, J=2560653.217, K=4526614.693, L=6916477.129, M=6077644.545, N=8211899.991, O=10634940.67, P=15123038.14, Q=18841504.5, R=22015345.5
[67] A="Money Raised (if succesful)" | B="USD (2023)"
    C:R  =VLOOKUP(C65,$A$47:$B$62,2)   <- as written in C67  fmt #,##0
        values: C=98300.6189, D=696947.39, E=1876493.103, F=4024644.909, G=4919777.705, H=6965410.138, I=11661285.79, J=18395853.22, K=53649614.96, L=48322149.79, M=60880673.26, N=116573196.5, O=123502838.2, P=195191674.8, Q=396855537.9, R=303971071.9
[68] A="Of that - "new money"" | B="USD (2023)"
    C:R  =C67*$B$45   <- as written in C68  fmt #,##0
        values: C=34405.21661, D=243931.5865, E=656772.586, F=1408625.718, G=1721922.197, H=2437893.548, I=4081450.028, J=6438548.628, K=18777365.24, L=16912752.43, M=21308235.64, N=40800618.78, O=43225993.37, P=68317086.17, Q=138899438.3, R=106389875.2
[69] A="Of that - "shifted money"" | B="USD (2023)"
    C:R  =C67-C68   <- as written in C69  fmt #,##0
        values: C=63895.40228, D=453015.8035, E=1219720.517, F=2616019.191, G=3197855.508, H=4527516.59, I=7579835.767, J=11957304.59, K=34872249.73, L=31409397.37, M=39572437.62, N=75772577.73, O=80276844.83, P=126874588.6, Q=257956099.6, R=197581196.7
[70] A="So, Income doublings (if succesful)" | B="Income Doublings"
    C:R  =SUM(C71:C72)   <- as written in C70  fmt #,##0
        values: C=1616.385149, D=11460.10497, E=30855.71198, F=66178.3856, G=80897.30979, H=114534.2281, I=191749.8526, J=302488.268, K=882175.9401, L=794574.9089, M=1001078.297, N=1916846.361, O=2030792.438, P=3209592.451, Q=6525608.943, R=4998283.143
[71] A="From "new money"" | B="Income Doublings"
    C:R  =C68*$B$40   <- as written in C71  fmt #,##0
        values: C=722.2146411, D=5120.472433, E=13786.59471, F=29569.06591, G=36145.6065, H=51174.86787, I=85675.46604, J=135154.3325, K=394163.7179, L=355022.8316, M=447290.3028, N=856463.2678, O=907375.3448, P=1434073.223, Q=2915697.613, R=2233275.447
[72] A="From "shifted money"" | B="Income Doublings"
    C:R  =C69*($B$40-$B$38)   <- as written in C72  fmt #,##0
        values: C=894.1705081, D=6339.632536, E=17069.11726, F=36609.31969, G=44751.70329, H=63359.36022, I=106074.3865, J=167333.9355, K=488012.2222, L=439552.0773, M=553787.994, N=1060383.093, O=1123417.094, P=1775519.228, Q=3609911.33, R=2765007.696
[74] A="Operating costs (if unsuccesful)" | B="USD (2023)"
    C:E  =VLOOKUP(C65,$A$19:$B$34,2)   <- as written in C74  fmt #,##0
        values: C=137404.647, D=274028.3025, E=580595.4008
[75] A="Money Raised (if unsuccesful)" | B="USD (2023)"
    C:E  =VLOOKUP(C65,$A$47:$B$62,2)*$B$13   <- as written in C75  fmt #,##0
        values: C=19660.12378, D=139389.478, E=375298.6206
[76] A="Of that - "new money"" | B="USD (2023)"
    C:E  =C75*$B$45   <- as written in C76  fmt #,##0
        values: C=6881.043323, D=48786.3173, E=131354.5172
[77] A="Of that - "shifted money"" | B="USD (2023)"
    C:E  =C75-C76   <- as written in C77  fmt #,##0
        values: C=12779.08046, D=90603.1607, E=243944.1034
[78] A="So, Income doublings (if unsuccesful)" | B="Income Doublings"
    C:E  =SUM(C79:C80)   <- as written in C78  fmt #,##0
        values: C=323.2770298, D=2292.020994, E=6171.142396
[79] A="From "new money"" | B="Income Doublings"
    C:E  =C76*$B$40   <- as written in C79  fmt #,##0
        values: C=144.4429282, D=1024.094487, E=2757.318943
[80] A="From "shifted money"" | B="Income Doublings"
    C:E  =C77*($B$40-$B$38)   <- as written in C80  fmt #,##0
        values: C=178.8341016, D=1267.926507, E=3413.823453
[82] A="Results (Overall)"
[83] A="Assuming Success"
[84] A="NPV Costs" | C="USD (2023)"
    B  =NPV($B$7,66:66)   <- as written in B84  fmt #,##0
        values: B=60856243.14
[85] A="NPV Benefits" | C="Income Doublings"
    B  =NPV($B$7,70:70)   <- as written in B85  fmt #,##0
        values: B=12989192.63
[86] A="USD / Income Doubling" | C="USD/income doubling"
    B  =B84/B85   <- as written in B86  fmt #,##0
        values: B=4.685144403
[87] A="Income Doublings per 1000 USD" | C="Income Doublings/ USD 1000"
    B  =B85/(B84/1000)   <- as written in B87  fmt #,##0
        values: B=213.4405931
[88] A="USD / DALY EQ" | C="USD/DALY Equivalent"
    B  =B84/(B85*$B$8)   <- as written in B88  fmt #,##0
        values: B=11.71286101
[90]
    A  ="Expected "&"- "&ROUND(B11*100,0)&"%"   <- as written in A90  fmt 0.00%
        values: A=Expected - 56%
[91] A="NPV Costs" | C="USD (2023)"
    B  =NPV($B$7,$66:$66)*$B$11+ NPV($B$7,$74:$74)*(1-$B$11)   <- as written in B91  fmt #,##0.00
        values: B=34318636.63
[92] A="NPV Benefits" | C="Income Doublings"
    B  =NPV($B$7,$70:$70)*B11+ NPV($B$7,$78:$78)*(1-B11)   <- as written in B92  fmt #,##0.00
        values: B=7243313.485
[93] A="USD / Income Doubling" | C="USD/income doubling"
    B  =B91/B92   <- as written in B93  fmt #,##0
        values: B=4.737974782
[94] A="Income Doublings per 1000 USD" | C="Income Doublings/ USD 1000"
    B  =B92/(B91/1000)   <- as written in B94  fmt #,##0
        values: B=211.0606422
[95] A="USD / DALY EQ" | C="USD/DALY Equivalent"
    B  =B91/(B92*$B$8)   <- as written in B95  fmt #,##0
        values: B=11.84493695
```
