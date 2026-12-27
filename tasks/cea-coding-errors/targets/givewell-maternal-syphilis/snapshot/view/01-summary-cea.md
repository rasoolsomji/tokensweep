# Summary CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This is a simplified version of the cost-effectiveness analysis. Explicit calculations are in the "CEA" tab."
[2]
    B:C  ='Main CEA'!C1   <- as written in B2
        values: B=Zambia, C=Cameroon
[3] A="Costs"
[4] A="Years over which we're modeling impact"
    B:C  entered values: B=10, C=10  fmt #,##0
[5] A="Average annual cost to GW over 10 years"
    B:C  ='Main CEA'!C5/B$4   <- as written in B5  fmt "$"#,##0
        values: B=704624.9, C=810687
[6] A="Average annual cost to all actors over 10 years"
    B:C  ='Main CEA'!C121/B$4   <- as written in B6  fmt "$"#,##0
        values: B=1416490.861, C=1629696.104
[8] A="Increase in screening and treatment over counterfactual"
[9] A="Number of pregnant women targeted annually"
    B:C  ='Main CEA'!C18   <- as written in B9  fmt #,##0
        values: B=647958.0422, C=626501.2228
[10] A="Prevalence of active syphilis among ANC attendees"
    B:C  ='Main CEA'!C28   <- as written in B10  fmt 0.00%
        values: B=0.03, C=0.0455
[12] A="Intervention scenario"
[13] A="Average screening rate over 10 years"
    B:C  =('Main CEA'!C53/B$4)/B$9   <- as written in B13  fmt 0%
        values: B=0.5827626667, C=0.581286
[14] A="Treatment rate among women screened"
    B:C  ='Main CEA'!C24   <- as written in B14  fmt 0%
        values: B=0.7, C=0.6
[16] A="Counterfactual scenario"
[17] A="Average screening rate over 10 years"
    B:C  =('Main CEA'!C71/B$4)/B$9   <- as written in B17  fmt 0%
        values: B=0.5082613333, C=0.4927296
[18] A="Treatment rate among women screened"
    B:C  ='Main CEA'!C25   <- as written in B18  fmt 0%
        values: B=0.45, C=0.443
[20] A="Number screened and treated"
[21] A="Average annual number of women screened in counterfactual scenario"
    B:C  =B9*B17   <- as written in B21  fmt #,##0
        values: B=329332.0184, C=308695.6969
[22] A="Average annual increase in number of women screened"
    B:C  =(B13-B17)*B9   <- as written in B22  fmt #,##0
        values: B=48273.73808, C=55480.69288
[23] A="Average annual increase in number of women treated"
    B:C  =B10*(B22*B14+B21*(B14-B18))   <- as written in B23  fmt #,##0
        values: B=3483.738638, C=3719.790626
[25] A="Benefits of increased treatment"
[26] A="Pregnancy outcomes"
[27] A="Benefits of subsequent pregnancies as proportion of current pregnancies"
    B:C  entered values: B=0.33, C=0.33  fmt #,##0.00
[28] A="Stillbirths and miscarriages averted"
    B:C  =B$23*'Treatment effects'!$C30*'Treatment effects'!$C36*(1+B$27)   <- as written in B28  fmt #,###
        values: B=1026.317921, C=1095.859414
[29] A="Neonatal deaths averted"
    B:C  =B$23*'Treatment effects'!$C31*'Treatment effects'!$C37*(1+B$27)   <- as written in B29  fmt #,###
        values: B=481.0865256, C=513.6841004
[30] A="Congenital syphilis averted"
    B:C  =B$23*'Treatment effects'!$C32*'Treatment effects'!$C38*(1+B$27)   <- as written in B30  fmt #,###
        values: B=1208.342117, C=1290.217249
[31] A="Low birth weight averted"
    B:C  =B$23*'Treatment effects'!$C33*'Treatment effects'!$C39*(1+B$27)   <- as written in B31  fmt #,###
        values: B=378.6111844, C=404.2652107
[33] A="Moral weights"
[34] A="Units of value - averting stillbirth or miscarriage"
    B:C  ='Main CEA'!C89   <- as written in B34  fmt #,###
        values: B=21, C=21
[35] A="Units of value - averting neonatal death"
    B:C  ='Main CEA'!C90   <- as written in B35  fmt #,###
        values: B=84, C=84
[36] A="Units of value - averting congenital syphilis"
    B:C  ='Main CEA'!C91   <- as written in B36  fmt #,###
        values: B=10, C=10
[37] A="Units of value - averting low birth weight"
    B:C  ='Main CEA'!C92   <- as written in B37  fmt #,###
        values: B=3, C=3
[39] A="Total value generated, before leverage"
    B:C  =sumproduct(B28:B31,B34:B37)   <- as written in B39  fmt #,###
        values: B=75183.19922, C=80277.48025
[41] A="Leverage/funging"
[42] A="Total counterfactual value of spending from partners (including Global Fund, government)"
    B:C  =('Main CEA'!C111+'Main CEA'!C112)/B$4   <- as written in B42  fmt #,##0
        values: B=-3721.753765, C=-4281.80494
[44] A="Impact of grant"
[45] A="Total units of value generated"
    B:C  =B39+B42   <- as written in B45  fmt #,##0
        values: B=71461.44545, C=75995.67531
[46] A="Cost-effectiveness of grant"
    B:C  =(B45/B5)/(335/100000)   <- as written in B46  fmt #,##0.0
        values: B=30.273944, C=27.9827803
[48] A="Annual lives saved (including miscarriages, stillbirths, and neonatal deaths)"
    B:C  =B28+B29   <- as written in B48  fmt #,###
        values: B=1507.404447, C=1609.543515
[49] A="Cost per life saved"
    B:C  =B6/B48   <- as written in B49  fmt "$"#,##0
        values: B=939.6886573, C=1012.520686
[51] A="Overall impact"
[52] A="Cost-effectiveness of overall grant"
    B  =sumproduct(B46:C46,B5:C5)/sum(B5:C5)   <- as written in B52  fmt #,##0
        values: B=29.04817878
```
