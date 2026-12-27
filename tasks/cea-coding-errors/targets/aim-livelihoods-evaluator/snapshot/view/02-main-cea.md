# Main CEA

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
    B  =1/2.5   <- as written in B8  fmt 0%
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
    B  ='Reference Evaluator Financials'!E55*$B$17   <- as written in B19  fmt #,##0.00
        values: B=137404.647
[20] C="USD (2023)"
    A  entered values: A=2
    B  ='Reference Evaluator Financials'!F55*$B$17   <- as written in B20  fmt #,##0.00
        values: B=274028.3025
[21] C="USD (2023)"
    A  entered values: A=3
    B  ='Reference Evaluator Financials'!G55*$B$17   <- as written in B21  fmt #,##0.00
        values: B=580595.4008
[22] C="USD (2023)"
    A  entered values: A=4
    B  ='Reference Evaluator Financials'!H55*$B$17   <- as written in B22  fmt #,##0.00
        values: B=739634.3816
[23] C="USD (2023)"
    A  entered values: A=5
    B  ='Reference Evaluator Financials'!I55*$B$17   <- as written in B23  fmt #,##0.00
        values: B=949946.123
[25] A="Impact - shifting money to more effective interventions"
[26] A="• We attempt to estimate the value of shifting donations to more effective interventions - we conservatively assume that shifts will - on average - move money from Give Directly - (pre-GiveWell 2024 update) to a more effective intervention."
[27] A="Income doublings per USD donated to GiveDirectly" | C="Consumption Doublings" | D="Note we still use GiveWell's pre-Novemember 2024 update numbers"
    B  entered values: B=0.0069971428  fmt 0.000
[28] A="Presumed cost-effectiveness ratio of identified opportunties" | C="Multiplier" | D="Considering the update to GiveWell's analysis of cost-effectiveness for GiveDirectly we subjectively assume that the evaluator will comfortably find opportunities for funding in the 3x bar - we think this is a conservative assumption. For example, Founders Pledge estimated that Imagine Worldwide - a Malawian education charity - is 10.9 times as cost-effective as GiveDirectly, and believes TaRL Afr…"
    B  entered values: B=3
[29] A="Income doublings per USD donated to new opporuntities identified" | C="Consumption Doublings"
    B  =B27*B28   <- as written in B29  fmt 0.000
        values: B=0.0209914284
[31] A="Money moved"
[32] A="• Tab reference evaluator financials includes the analysis of GiveWell, Giving Green, and Animal Charity Evaluator financials - we use the average money moved for each of the first five years and apply some discounts to account for uncertainty and conservatism."
[33] A="True effect size" | C="%" | D="Subjective Input. Have used Coville & Vivalt's 2017 figure as taken from Rosie Bettle's Replicability and generalisability. It's probably not super relevant as a discount for this situation, but I thought it was a better external validity base than picking a number out of a hat." | E="Coville & Vivalt's 2017"
    B  entered values: B=0.69  fmt 0%
[34] A="New money raised as % total money moved" | C="%" | D="From AIM's Effective Giving Incubation Report: 'Further, we find good evidence that the percentage of money raised that is counterfactual (i.e. would not have otherwise been donated) is about 50% of the total raised'. Maybe charity evaluators raise less new funding than effective giving organizations. If they are 50%, maybe 35% is a reasonable assumption." | E="https://9475dbf4-555e-4808-9886-5f8ee815cc82.usrfiles.com/ugd/9475db_d06fa170d29349318fe61cd87f1d5faa.pdf"
    B  entered values: B=0.35  fmt 0%
[35] A="Money moved totals Year _"
[36] C="USD (2023)"
    A  entered values: A=1
    B  ='Reference Evaluator Financials'!E$30*($B$33)   <- as written in B36  fmt #,##0
        values: B=98300.6189
[37] C="USD (2023)"
    A  entered values: A=2
    B  ='Reference Evaluator Financials'!F$30*($B$33)   <- as written in B37  fmt #,##0
        values: B=696947.39
[38] C="USD (2023)"
    A  entered values: A=3
    B  ='Reference Evaluator Financials'!G$30*($B$33)   <- as written in B38  fmt #,##0
        values: B=1876493.103
[39] C="USD (2023)"
    A  entered values: A=4
    B  ='Reference Evaluator Financials'!H$30*($B$33)   <- as written in B39  fmt #,##0
        values: B=4024644.909
[40] C="USD (2023)"
    A  entered values: A=5
    B  ='Reference Evaluator Financials'!I$30*($B$33)   <- as written in B40  fmt #,##0
        values: B=4919777.705
[42] A="Results (Timeline)"
[43] A="Year"
    C:G  entered values: C=1, D=2, E=3, F=4, G=5
[44] A="Operating costs (if succesful)" | B="USD (2023)"
    C:G  =VLOOKUP(C43,$A$19:$B$23,2)   <- as written in C44  fmt #,##0
        values: C=137404.647, D=274028.3025, E=580595.4008, F=739634.3816, G=949946.123
[45] A="Money Raised (if succesful)" | B="USD (2023)"
    C:G  =VLOOKUP(C43,$A$36:$B$40,2)   <- as written in C45  fmt #,##0
        values: C=98300.6189, D=696947.39, E=1876493.103, F=4024644.909, G=4919777.705
[46] A="Of that - "new money"" | B="USD (2023)"
    C:G  =C45*$B$34   <- as written in C46  fmt #,##0
        values: C=34405.21661, D=243931.5865, E=656772.586, F=1408625.718, G=1721922.197
[47] A="Of that - "shifted money"" | B="USD (2023)"
    C:G  =C45-C46   <- as written in C47  fmt #,##0
        values: C=63895.40228, D=453015.8035, E=1219720.517, F=2616019.191, G=3197855.508
[48] A="So, Income doublings (if succesful)" | B="Income Doublings"
    C:G  =SUM(C49:C50)   <- as written in C48  fmt #,##0
        values: C=1616.385149, D=11460.10497, E=30855.71198, F=66178.3856, G=80897.30979
[49] A="From "new money"" | B="Income Doublings"
    C:G  =C46*$B$29   <- as written in C49  fmt #,##0
        values: C=722.2146411, D=5120.472433, E=13786.59471, F=29569.06591, G=36145.6065
[50] A="From "shifted money"" | B="Income Doublings"
    C:G  =C47*($B$29-$B$27)   <- as written in C50  fmt #,##0
        values: C=894.1705081, D=6339.632536, E=17069.11726, F=36609.31969, G=44751.70329
[52] A="Operating costs (if unsuccesful)" | B="USD (2023)"
    C:E  =VLOOKUP(C43,$A$19:$B$23,2)   <- as written in C52  fmt #,##0
        values: C=137404.647, D=274028.3025, E=580595.4008
    F:G  entered values: F=0, G=0  fmt #,##0
[53] A="Money Raised (if unsuccesful)" | B="USD (2023)"
    C:E  =VLOOKUP(C43,$A$36:$B$40,2)*$B$13   <- as written in C53  fmt #,##0
        values: C=19660.12378, D=139389.478, E=375298.6206
    F:G  entered values: F=0, G=0  fmt #,##0
[54] A="Of that - "new money"" | B="USD (2023)"
    C:E  =C53*$B$34   <- as written in C54  fmt #,##0
        values: C=6881.043323, D=48786.3173, E=131354.5172
    F:G  entered values: F=0, G=0  fmt #,##0
[55] A="Of that - "shifted money"" | B="USD (2023)"
    C:E  =C53-C54   <- as written in C55  fmt #,##0
        values: C=12779.08046, D=90603.1607, E=243944.1034
    F:G  entered values: F=0, G=0  fmt #,##0
[56] A="So, Income doublings (if unsuccesful)" | B="Income Doublings"
    C:E  =SUM(C57:C58)   <- as written in C56  fmt #,##0
        values: C=323.2770298, D=2292.020994, E=6171.142396
    F:G  entered values: F=0, G=0  fmt #,##0
[57] A="From "new money"" | B="Income Doublings"
    C:E  =C54*$B$29   <- as written in C57  fmt #,##0
        values: C=144.4429282, D=1024.094487, E=2757.318943
    F:G  entered values: F=0, G=0  fmt #,##0
[58] A="From "shifted money"" | B="Income Doublings"
    C:E  =C55*($B$29-$B$27)   <- as written in C58  fmt #,##0
        values: C=178.8341016, D=1267.926507, E=3413.823453
    F:G  entered values: F=0, G=0  fmt #,##0
[60] A="Results (Overall)"
[61] A="Assuming Success - 100%"
[62] A="NPV Costs" | C="USD (2023)"
    B  =NPV($B$7,44:44)   <- as written in B62  fmt #,##0
        values: B=2314650.657
[63] A="NPV Benefits" | C="Income Doublings"
    B  =NPV($B$7,48:48)   <- as written in B63  fmt #,##0
        values: B=162641.5965
[64] A="USD / Income Doubling" | C="USD/income doubling"
    B  =B62/B63   <- as written in B64  fmt #,##0
        values: B=14.23160315
[65] A="Income Doublings per 1000 USD" | C="Income Doublings/ USD 1000"
    B  =B63/(B62/1000)   <- as written in B65  fmt #,##0
        values: B=70.26615267
[66] A="USD / DALY EQ" | C="USD/DALY Equivalent"
    B  =B62/(B63*$B$8)   <- as written in B66  fmt #,##0
        values: B=35.57900789
[68]
    A  ="Expected "&"- "&ROUND(B11*100,0)&"%"   <- as written in A68  fmt 0.00%
        values: A=Expected - 56%
[69] A="NPV Costs" | C="USD (2023)"
    B  =NPV($B$7,$44:$44)*$B$11+ NPV($B$7,$52:$52)*(1-$B$11)   <- as written in B69  fmt #,##0.00
        values: B=1689204.151
[70] A="NPV Benefits" | C="Income Doublings"
    B  =NPV($B$7,$48:$48)*B11+ NPV($B$7,$56:$56)*(1-B11)   <- as written in B70  fmt #,##0.00
        values: B=94155.71382
[71] A="USD / Income Doubling" | C="USD/income doubling"
    B  =B69/B70   <- as written in B71  fmt #,##0
        values: B=17.94053788
[72] A="Income Doublings per 1000 USD" | C="Income Doublings/ USD 1000"
    B  =B70/(B69/1000)   <- as written in B72  fmt #,##0
        values: B=55.73968888
[73] A="USD / DALY EQ" | C="USD/DALY Equivalent"
    B  =B69/(B70*$B$8)   <- as written in B73  fmt #,##0
        values: B=44.85134471
```
