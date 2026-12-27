# Value of counterfactual spendin

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[3] A="Moral weights"
[4] A="Value assigned to averting the death of an individual under 5 from malaria" [note] | C="See "Moral weights and discount rate" sheet"
    B  ='Moral weights and discount rate'!B8   <- as written in B4  fmt 0
        values: B=116.2526158
[5] A="Value assigned to averting the death of an individual 5 or older from malaria" [note] | C="See "Moral weights and discount rate" sheet"
    B  ='Moral weights and discount rate'!B9   <- as written in B5  fmt 0
        values: B=73.19140463
[6] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="See "Moral weights and discount rate" sheet"
    B  ='Moral weights and discount rate'!B22   <- as written in B6  fmt 0.00
        values: B=1.442695041
[9] A="Value of counterfactual government health spending"
[10] A="What percent of counterfactual government health spending is spent on programs targeting under-5s?" | C="GiveWell counterfactual value of government funds calculation spreadsheet" | D="These are rough, back-of-the-envelope calculations. As a simplifying modeling assumption, we assume that all health spending is on programs aimed at preventing mortality, rather than morbidity."
    B  entered values: B=0.454  fmt 0%
[11] A="What is the cost per under-5 life saved for marginal government money spent on under-5s?" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=12254.19241  fmt "$"#,##0
[12] A="What % of counterfactual government health spending is spent on programs targeting adults?" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.546  fmt 0%
[13] A="What is the cost per adult life saved for marginal government money spent on adults?" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=30000  fmt "$"#,##0
[14] A="Units of value per government health dollar spent on programs targeting under-5s?" | C="Calculation"
    B  =1/B11*B4   <- as written in B14  fmt #,##0.0000
        values: B=0.009486762726
[15] A="Units of value per government health dollar spent on programs targeting over 5s?" | C="Calculation"
    B  =1/B13*B5   <- as written in B15  fmt #,##0.0000
        values: B=0.002439713488
[16] A="Units of value per government health dollar spent" | C="Calculation"
    B  =B14*B10+B15*B12   <- as written in B16  fmt #,##0.0000
        values: B=0.005639073842
[18] A="Value of counterfactual government education spending"
[19] A="Expenditure on primary education (% of government expenditure on education)" | C="GiveWell counterfactual value of government funds calculation spreadsheet" | D="Estimates based on World Bank data for Uganda"
    B  entered values: B=0.5915504074  fmt 0%
[20] A="Expenditure on secondary education (% of government expenditure on education)" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.2454994965  fmt 0%
[21] A="Expenditure on tertiary education (% of government expenditure on education)" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.1629500961  fmt 0%
[22] A="Value of primary education in terms of increasing future consumption, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=1  fmt 0%
[23] A="Value of secondary education in terms of increasing future consumption, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=0.7  fmt 0%
[24] A="Value of tertiary education in terms of increasing future consumption, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=0.5  fmt 0%
[25] A="Units of value per dollar spent, GiveDirectly" | C="See "GiveDirectly" sheet"
    B  =GiveDirectly!B38   <- as written in B25  fmt #,##0.0000
        values: B=0.003439842022
[26] A="Units of value per government education dollar spent" | C="Calculation"
    B  =sumproduct(B19:B21,B22:B24)*B25   <- as written in B26  fmt #,##0.0000
        values: B=0.002906236883
[28] A="Value of counterfactual government social security spending"
[29] A="In-kind expenditure on social security programs (% of government expenditure on social security)" | C="GiveWell counterfactual value of government funds calculation spreadsheet" | D="Estimates based on World Bank data for Uganda"
    B  entered values: B=0.5325508782  fmt 0%
[30] A="Expenditure on social pension (% of government expenditure on social security)" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.1925638881  fmt 0%
[31] A="Expenditure on conditional cash transfers (% of government expenditure on social security)" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.1848359818  fmt 0%
[32] A="Expenditure on cash transfers (% of government expenditure on social security)" | C="GiveWell counterfactual value of government funds calculation spreadsheet"
    B  entered values: B=0.09004925193  fmt 0%
[33] A="Value of in-kind social security expenditure, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=0.7  fmt 0%
[34] A="Value of expenditure on social pension, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=0.7  fmt 0%
[35] A="Value of expenditure on conditional cash transfers, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=1  fmt 0%
[36] A="Value of expenditure on cash transfers, relative to GiveDirectly" | C="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
    B  entered values: B=1  fmt 0%
[37] A="Units of value per dollar spent, GiveDirectly" | C="See "GiveDirectly" sheet"
    B  =GiveDirectly!B38   <- as written in B37  fmt #,##0.0000
        values: B=0.003439842022
[38] A="Units of value per government social security dollar spent" | C="Calculation"
    B  =sumproduct(B29:B32,B33:B36)*B37   <- as written in B38  fmt 0.0000
        values: B=0.002691557949
[40] A="Counterfactual value of spending by other actors (units of value per dollar spent)"
[41] A="Counterfactual value of government costs spent on deworming" | C="Calculation" | D="Weighted average of 25% health, 70% education, 5% social security" [note]
    B  =0.25*B16+0.7*B26+0.05*B38   <- as written in B41  fmt 0.0000
        values: B=0.003578712176
[42] A="Counterfactual value of government costs spent on malaria, VAS, and immunization programs" | C="Calculation" | D="Weighted average of 80% health, 10% education, 10% social security" [note]
    B  =0.8*B16+0.1*B26+0.1*B38   <- as written in B42  fmt 0.0000
        values: B=0.005071038557
[43] A="Counterfactual value of donated deworming drug costs" | C="Calculation" | D="10% as good as AMF in DRC (before supplemental adjustments)" [note]
    B  =AMF!$B$141*0.1   <- as written in B43  fmt 0.0000
        values: B=0.003931830274
[44] A="Counterfactual value of Global Fund spending" | C="Calculation" | D="Based on the cost-effectiveness of programs that the Global Fund would likely support through reallocated funding" [note]
    B  entered values: B=0.015433  fmt 0.0000
[45] A="Counterfactual value of other philanthropic actors funding VAS and vitamin A capsule procurement (Burkina Faso, Cameroon, Cote d'Ivoire, DRC, and Guinea)" | C="Calculation" | D="50/50 weighted average of (a) our estimate of the value of delivering VAS in Kenya (before supplemental adjustments), and (b) our estimate of the value of domestic government health spending." [note]
    B  =(B16*0.5)+('Helen Keller International'!G109*0.5)   <- as written in B45  fmt 0.0000
        values: B=0.01109007961
[46] A="Counterfactual value of other philanthropic actors funding VAS and vitamin A capsule procurement (other countries)" | C="Calculation" | D="Assumed to be same as 100% government health spending" [note]
    B  =B16   <- as written in B46  fmt 0.0000
        values: B=0.005639073842
[47] A="Counterfactual value of Gavi spending" | C="US allocations to Gavi and Maternal and Child Health" | D="Assumed to be the counterfactual value of other opportunities that Gavi donors (primarily high-income countries and private philanthropy) would fund" [note]
    B  entered values: B=0.007  fmt 0.0000
[48] A="Counterfactual value of other philanthropic actors' costs spent on deworming" | C="Calculation" | D="Putting 3/4 weight on the value of government spending on health programs and 1/4 weight on the weighted average units of value generated per dollar spent on deworming in four DRC provinces." [note]
    B  =(SUMPRODUCT({Sightsavers!H86,Sightsavers!P86,Sightsavers!R86,Sightsavers!S86},{13,10,33,11})/SUM(13,10,33,11))*(1/4)+(B16*(3/4))   <- as written in B48  fmt #,##0.0000
        values: B=0.007443271589
```
