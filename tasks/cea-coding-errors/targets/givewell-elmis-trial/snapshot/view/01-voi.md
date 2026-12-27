# VOI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="6x bar for future opportunities" | C="8x bar for future opportunities" | D="10x bar for future opportunities" | E="12x bar for future opportunities" | G="Notes"
[2] A="Costs"
[3] A="Total grant cost (millions)"
    B:E  =CEA!$B$4/1000000   <- as written in B3  fmt "$"#,##0.0
        values: B=3.812005, C=3.812005, D=3.812005, E=3.812005
[4] A="Grant cost going toward direct benefit (millions)" | G="This is just the cost of implementing the program. This is used to determine direct benefit of the program (i.e., cost-effectiveness of delivering the program, excluding any information or option value)"
    B:E  =CEA!$B$8/1000000   <- as written in B4  fmt "$"#,##0.0
        values: B=2.069027, C=2.069027, D=2.069027, E=2.069027
[6] A="Generic parameters"
[7] A="Cost-effectiveness of counterfactual opportunity GiveWell could fund"
    B:E  entered values: B=6, C=8, D=10, E=12
[8] A="Weight on different scenario" | G="This is an assumption based on GiveWell's forecasts of future funds raised."
    B:E  entered values: B=0.25, C=0.5, D=0.15, E=0.1  fmt 0%
[9] A="Units of value per dollar, benchmark" | G="GiveWell, Cost-Effectiveness Benchmark"
    B:E  entered values: B=0.00333, C=0.00333, D=0.00333, E=0.00333  fmt #,##0.000000
[10] A="Discount rate" | G="GiveWell's moral weights and discount rate"
    B:E  entered values: B=0.04, C=0.04, D=0.04, E=0.04  fmt 0%
[12] A="Optionality/information value"
[13] A="Probability the trial fails" | G="This is an assumption of the probability that the trial fails for some logistical reason, such as pandemic, political instability, half the treatment group getting lost of follow-up etc."
    B:E  entered values: B=0.1, C=0.1, D=0.1, E=0.1  fmt 0%
[14] A="Probability that we conclude program is above/below bar after the trial (assuming no failure)" | G="Assumption"
    B:E  entered values: B=0.6, C=0.5, D=0.4, E=0.3  fmt 0%
[15] A="Probability that we conclude program is above/below bar after the trial" | G="Calculation"
    B:E  =B14*(1-B13)   <- as written in B15  fmt 0%
        values: B=0.54, C=0.45, D=0.36, E=0.27
[16] A="How long would we have to wait to see results? (years)" | G="Assumption of long it will take for us to get information from the study"
    B:E  entered values: B=2, C=2, D=2, E=2  fmt #,##0
[17] A="Change in funding to program per year if this trial updates us (millions)" | G="This is the amount of funding we would expect to move toward or away from this program if the trial updates us to believe the program is above or below our funding bar. We exclude Nigeria from this calculation because it is a major outlier (in terms of its size in comparison to other countries we might fund this program in). Additionally we divide by two as we assume that future funding of similar…"
    B:E  =AVERAGEIFS(CEA!$8:$8, CEA!$41:$41,">"&B$7,CEA!$1:$1, "<>Nigeria")/1000000/2   <- as written in B17  fmt "$"#,##0
        values: B=9.685903345, C=8.356134438, D=8.356134438, E=8.245590443
[18] A="Best guess on CE of this reallocated funding (x GiveWell's benchmark)" | G="Assumption"
    B:E  entered values: B=7, C=9, D=11, E=15
[19] A="How long we would fund the program if above our bar after the trial (years)" | G="Assumption"
    B:E  entered values: B=10, C=10, D=10, E=10
[20] A="Increase in units of value from trial in this scenario per year" | G="Calculation"
    B:E  =(B18-B$7)*B$9*B17*10^6   <- as written in B20  fmt #,##0
        values: B=32254.05814, C=27825.92768, D=27825.92768, E=82373.44852
[21] A="Expected increase in units of value from trial in year 1" | G="Calculation"
    B:E  =B15*B20   <- as written in B21  fmt #,##0
        values: B=17417.1914, C=12521.66746, D=10017.33396, E=22240.8311
[22] A="Discounted expected increase in units of value from trial in year 1" | G="Calculation"
    B:E  =B21/(1+B10)^B16   <- as written in B22  fmt #,##0
        values: B=16103.17252, C=11576.98544, D=9261.588354, E=20562.89858
[23] A="Present-discounted expected value of increase in units of value from trial (pre adjustments)" | G="Calculation"
    B:E  =pv(B10,B19,-B22)   <- as written in B23  fmt #,##0
        values: B=130611.154, C=93899.72237, D=75119.77789, E=166783.5273
[25] A="Adjustments to VoI"
[26] A="Risk that we learn this is above/below our bar and are wrong" | G="Assumption. This captures the possibility that we: i) draw a noisy/biased treatment effect from the trial; ii) update our funding decisions according to the trial; iii) make the wrong ex post decision as a result."
    B  entered values: B=-0.3  fmt 0%
[27] A="Benefit from influencing other funders/value to broader research community" | G="Assumption. This parameter captures the idea that the trial we fund could update the funding decisions of other grantmakers/policymakers as well as our own. We have reduced this slightly from our standard assumptions because our impression is that other funders are already interested in eLMIS systems, and may not directly respond to the findings of this study."
    B  entered values: B=0.2  fmt 0%
[28] A="Adjustment to VoI" | G="Calculation"
    B  =sum(B26:B27)   <- as written in B28  fmt 0%
        values: B=-0.1
[29] A="Present-discounted expected value of increase in units of value from trial (post adjustments)" | G="Calculation"
    B:E  =B23*(1+$B28)   <- as written in B29  fmt #,##0
        values: B=117550.0386, C=84509.75013, D=67607.80011, E=150105.1746
[31] A="Direct benefits"
[32] A="Cost-effectiveness from the program itself during trial period (x benchmark)"
    B:E  =CEA!$B$41   <- as written in B32  fmt #,##0.0
        values: B=0.8280556565, C=0.8280556565, D=0.8280556565, E=0.8280556565
[33] A="Total units of value created by direct benefits" | G="Calculation"
    B:E  =B32*B4*10^6*B9   <- as written in B33  fmt #,##0
        values: B=5705.187471, C=5705.187471, D=5705.187471, E=5705.187471
[35] A="Cost-effectiveness"
[36] A="Total units of value (pre funging)" | G="Calculation"
    B:E  =B29+B33   <- as written in B36  fmt #,##0
        values: B=123255.2261, C=90214.9376, D=73312.98758, E=155810.362
[37] A="Funging adjustment: risk that study would have been funded without us" | G="Assumption"
    B  entered values: B=-0.1  fmt 0%
[38] A="Total units of value (post funging)" | G="Calculation"
    B:E  =B36*(1+$B37)   <- as written in B38  fmt #,##0
        values: B=110929.7035, C=81193.44384, D=65981.68882, E=140229.3258
[39] A="Units of value per $" | G="Calculation"
    B:E  =B38/(B3*10^6)   <- as written in B39  fmt #,##0.0000
        values: B=0.02910009391, C=0.02129940644, D=0.0173089198, E=0.03678623869
[40] A="Total cost-effectiveness from value of information and program itself (x benchmark)" | G="Calculation"
    B:E  =B39/B9   <- as written in B40  fmt #,##0
        values: B=8.738766939, C=6.39621815, D=5.197873814, E=11.04691853
[41] A="Cost-effectiveness (x benchmark)" | G="Calculation"
    B  =sumproduct(B40:E40,B8:E8)   <- as written in B41  fmt #,##0.0
        values: B=7.267173734
```
