# Counterfactual non-philanthropi

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Inputs for value of counterfactual government health spending"
[3] A="What percent of counterfactual government health spending is spent on programs targeting under-5s?" | B="What proportion of government funding spent on our programs would otherwise have been spent on programs aimed at preventing child deaths"
    C  entered values: C=0.454  fmt 0%
    D  =$C3   <- as written in D3  fmt 0%
        values: D=0.454
[4] A="What is the cost per under-5 life saved for marginal government money spent on under-5s?" | B="How much government spending does it take to prevent one child death?"
    C  entered values: C=12254.19241  fmt "$"#,##0
    D  =$C4   <- as written in D4  fmt #,##0
        values: D=12254.19241
[5] A="For every $10,000 spent on health by the government, how many under 5 deaths are prevented?"
    D  =10000*D3/D4   <- as written in D5  fmt 0.00
        values: D=0.3704854509
[6] A="What % of counterfactual government health spending is spent on programs targeting adults?" | B="What proportion of government funding spent on our programs would otherwise have been spent on programs aimed at preventing adult deaths"
    C  entered values: C=0.546  fmt 0%
    D  =$C6   <- as written in D6  fmt 0%
        values: D=0.546
[7] A="What is the cost per adult life saved for marginal government money spent on adults?" | B="How much government spending does it take to prevent one adult death?"
    C  entered values: C=30000  fmt "$"#,##0
    D  =$C7   <- as written in D7  fmt #,##0
        values: D=30000
[8] A="For every $10,000 spent on health by the government, how many adult deaths are prevented?"
    D  =10000*D6/D7   <- as written in D8  fmt 0.00
        values: D=0.182
[10] A="Inputs for value of counterfactual education spending"
[11] A="What is the cost per unit increase in ln(consumption) from government spending on education?" | B="How much does it cost the government to increase ln(income) by one unit through education?"
    C  entered values: C=448.2386391  fmt "$"#,##0
    D  =$C11   <- as written in D11  fmt "$"#,##0
        values: D=448.2386391
[12] A="For every $10,000 spent, how many units of increase in ln(consumption) are achieved?"
    D  =10000/D11   <- as written in D12  fmt 0
        values: D=22.3095448
[14] A="Inputs for value of counterfactual social security spending"
[15] A="What is the cost per unit increase in ln(income) from government spending on social security?" | B="How much does it cost the government to increase ln(income) by one unit through social security?"
    C  entered values: C=483.9901982  fmt "$"#,##0
    D  =$C15   <- as written in D15  fmt "$"#,##0
        values: D=483.9901982
[16] A="For every $10,000 spent, how many units of increase in ln(consumption) are achieved?"
    D  =10000/D15   <- as written in D16  fmt 0
        values: D=20.66157546
[18] A="Moral weights"
[19] A="Value assigned to averting the death of an individual under 5 from malaria" | C="From "Moral weights" tab"
    D  =index('Moral weights and discount rate'!$A$1:$E$22,match($A19,'Moral weights and discount rate'!$A$1:$A$22,0),match("Active",'Moral weights and discount rate'!$A$1:$E$1,0))   <- as written in D19  fmt 0
        values: D=116.9
[20] A="Value assigned to averting the death of an individual 5 or older from malaria" | C="From "Moral weights" tab"
    D  =index('Moral weights and discount rate'!$A$1:$E$22,match($A20,'Moral weights and discount rate'!$A$1:$A$22,0),match("Active",'Moral weights and discount rate'!$A$1:$E$1,0))   <- as written in D20  fmt 0
        values: D=83.1
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="From "Moral weights" tab"
    D  =index('Moral weights and discount rate'!$A$1:$E$22,match($A21,'Moral weights and discount rate'!$A$1:$A$22,0),match("Active",'Moral weights and discount rate'!$A$1:$E$1,0))   <- as written in D21  fmt 0.00
        values: D=1.442695041
[22] A="Value assigned to averting the death of an under 5 (in under-5 life saved equivalents)"
    D  =D19/D$19   <- as written in D22  fmt 0%
        values: D=1
[23] A="Value assigned to averting the death of an individual 5 or older (in under-5 life saved equivalents)"
    D  =D20/D$19   <- as written in D23  fmt 0%
        values: D=0.7108639863
[24] A="Value assigned to increasing ln(consumption) by one unit for one person for one year (in under-5 life saved equivalents)"
    D  =D21/D$19   <- as written in D24  fmt 0%
        values: D=0.01234127494
[26] A="Cost-effectiveness of different broad categories of spending (under 5 lives saved equivalents)"
[27] A="Cost-effectiveness of counterfactual government health spending" | B="How cost-effective are government funds spent on health (in under-5 child life saved equivalents)?" | C="Calculated from above"
    D  =10000/((D5*D22)+(D8*D23))   <- as written in D27  fmt "$"#,##0
        values: D=20005.49365
[28] A="Cost-effectiveness of counterfactual government education spending" | B="How cost-effective are government funds spent on education (in under-5 child life saved equivalents)?" | C="Calculated from above"
    D  =10000/(D12*D24)   <- as written in D28  fmt "$"#,##0
        values: D=36320.28629
[29] A="Cost-effectiveness of counterfactual government social security spending" | B="How cost-effective are government funds spent on social security (in under-5 child life saved equivalents)?" | C="Calculated from above"
    D  =10000/(D16*D24)   <- as written in D29  fmt "$"#,##0
        values: D=39217.19599
[31] A="Counterfactual value of different entities' funds: cost per under 5 life saved equivalent"
[32] A="Counterfactual value of government costs spent on deworming" | B="This input is used for deworming charities" | C="Weighted average of 25% health, 70% education, 5% social security" [note]
    D  =25%*D27+70%*D28+5%*D29   <- as written in D32  fmt "$"#,##0
        values: D=32386.43361
[33] A="Counterfactual value of government costs spent on malaria, VAS, and immunization programs" | B="This input is used for AMF, Malaria Consortium and HKI" | C="Weighted average of 80% health, 10% education, 10% social security" [note]
    D  =80%*D27+10%*D28+10%*D29   <- as written in D33  fmt "$"#,##0
        values: D=23558.14315
[34] A="Counterfactual value of donated deworming drug costs" | B="This input is used for all deworming charities. In the absence of donating drugs to deworming campaigns, pharmaceutical companies might donate to other activities or reinvest in their business. How valuable is the alternative use for these funds?" | C="10% as good as AMF in 2020 version 2 CEA" [note]
    D  ='Moral weights and discount rate'!B8/(0.0544312601146322*0.1)   <- as written in D34  fmt "$"#,##0
        values: D=21476.62938
[35] A="Counterfactual value of Global Fund spending" | B="This input is used for AMF and Malaria Consortium. If the Global Fund funded the programs our charities currently fund, how valuable is what they otherwise would have funded?" | C="38% as good as AMF in 2020 version 1 CEA" [note]
    D  ='Moral weights and discount rate'!B8/0.020132236379234   <- as written in D35  fmt "$"#,##0
        values: D=5806.607761
[36] A="Counterfactual value of other philanthropic actors funding VAS and vitamin A capsule procurement" | B="This input is used for HKI" | C="Assumed to be same as 100% government health spending"
    D  =D27   <- as written in D36  fmt "$"#,##0
        values: D=20005.49365
[37] A="Counterfactual value of Gavi spending" | B="This input is used for New Incentives" | C="Based on Gavi's spending on HPV vaccines" [note]
    D  entered values: D=6540  fmt "$"#,##0
```
