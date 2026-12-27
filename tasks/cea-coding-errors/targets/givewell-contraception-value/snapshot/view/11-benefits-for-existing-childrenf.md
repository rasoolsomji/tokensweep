# Benefits for existing childrenf

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculating the benefits for existing children of fewer unintended births"
[3] A="Estimates of effect on years of schooling for existing children" | B="Bougma et al (2023)" | C="Kugler and Kumar (2017)" | D="Notes Bougma" | E="Notes Kugler and Kumar"
[4] A="Effect of number of children on years of schools (unadjusted)" | D="Refer to Table 4 of Bougma et al (2023), Number of siblings, Instrumented" | E="Refer to Table 4; Column 4 of Kugler and Kumar (2017)"
    B  =0.99   <- as written in B4
        values: B=0.99
    C  entered values: C=0.79
[5] A="Adjustment for internal validity" | D:E="GiveWell guesstimate. The instrumental variables (IVs) have issues (there may be violations of the exclusion restriction where subfecundity or child gender is correlated with the outcome). IV-type studies are also more prone to publication bias since they are not pre-registered, which is why we make a downward adjustment."
    B:C  entered values: B=0.6, C=0.6
[6] A="Effect of number of children on years of schools (adjusted)" | D:E="Calculation"
    B:C  =B4*B5   <- as written in B6  fmt 0.00
        values: B=0.594, C=0.474
[7] A="Average effect of number of children on years of schools (adjusted)" | D:E="Calculation"
    B  =average(B6,C6)   <- as written in B7  fmt 0.00
        values: B=0.534
[10] A="Alternative method" [note] | C="Notes"
[11] A="Increases in household resources for existing household members due to fewer unwanted births"
[12] A="Number of unwanted births averted per year of modern contraception" | C="Refer to "Model" sheet"
    B  =Model!B13   <- as written in B12  fmt 0.000
        values: B=0.04914505053
[13] A="Household size counterfactually (without use of contraception)" | C="Calculation: Refer to "Household size" sheet. Using median of household sizes across 14 LMICs. This might be too low if contraceptive users live in larger than average households."
    B  ='Household size'!B20   <- as written in B13  fmt 0.0
        values: B=4.65
[14] A="Household size with contraception" | C="Calculation: Subtract the number of births averted by contraception from typical household size"
    B  ='Household size'!B20-'Pregnancies averted'!C24   <- as written in B14  fmt 0.0
        values: B=3.855151657
[16] A="Effect from year 0-13 of averted unwanted birth"
[17] A="Number of years this persists" | C="GiveWell guesstimate. This is a rough guess. We assume at some point children start contributing to the household and that benefits in terms of increased consumption are concentrated at younger ages. We assume that having an additional child does not increase overall household resources for the first 13 years of the child’s life. Our logic is that children are unlikely to substantially contribute …"
    B  entered values: B=13
[18] A="Effect on ln(consumption)" | C="Calculation"
    B  =ln(1/B14)-ln(1/B13)   <- as written in B18  fmt #,##0.00
        values: B=0.187456873
[19] A="Discount rate" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=0.04  fmt 0%
[20] A="Units of value per increase in ln(consumption)" | C="Source: GiveWell's moral weights and discount rate"
    B  =1/ln(2)   <- as written in B20  fmt 0.00
        values: B=1.442695041
[21] A="Units of value per household member per averted unwanted birth" | C="Calculation"
    B  =pv(B19,B17,-B18*B20)   <- as written in B21  fmt #,##0.0
        values: B=2.70054957
[22] A="Units of value per averted unwanted birth" | C="Calculation"
    B  =B21*B14   <- as written in B22  fmt #,##0.0
        values: B=10.41102815
[24] A="Effect from year 20-54 of averted unwanted birth"
[25] A="Number of years this persists" | C="Calculation"
    B  =54-20   <- as written in B25  fmt #,##0
        values: B=34
[26] A="Effect on ln(consumption)" | C="Based on James Snowden moral weights calculations. Note: While this spreadsheet is considered out of date, we continue to rely on certain calculation which we have not yet updated."
    B  =-ln(1.14)   <- as written in B26  fmt #,##0.00
        values: B=-0.1310282624
[27] A="Average number of years between intervention and the beginning of this phase" | C="GiveWell guesstimate that household members become net contributors to resources by age 20."
    B  entered values: B=20  fmt #,##0
[28] A="Discount rate" | C="Source: GiveWell's moral weights and discount rate"
    B  =B19   <- as written in B28  fmt 0%
        values: B=0.04
[29] A="Benefit on one year's income (discounted back because of delay)" | C="Calculation"
    B  =(B26)/(1+B28)^B27   <- as written in B29  fmt #,##0.00
        values: B=-0.05979958855
[30] A="Present value of income in terms of ln(consumption)" | C="Calculation"
    B  =pv(B28,B25,-B29,,1)   <- as written in B30  fmt #,##0.00
        values: B=-1.145021333
[31] A="Household size" | C="See above"
    B  =B14   <- as written in B31  fmt #,##0.0
        values: B=3.855151657
[32] A="Units of value per unwanted birth" | C="Calculation"
    B  =B30*B31*B20   <- as written in B32  fmt #,##0.00
        values: B=-6.368389012
[34] A="Effect from year 65-85 of averted unwanted birth"
[35] A="Number of years this persists" | C="Calculation"
    B  =85-65   <- as written in B35  fmt #,##0
        values: B=20
[36] A="Effect on ln(consumption)" | C="Based on James Snowden moral weights calculations. Note: While this spreadsheet is considered out of date, we continue to rely on certain calculation which we have not yet updated."
    B  =ln(1.17)   <- as written in B36  fmt #,##0.00
        values: B=0.1570037488
[37] A="Average number of years between intervention and the beginning of this phase" | C="GiveWell guesstimate that household members become a net drain on household resources by age 65."
    B  =65   <- as written in B37  fmt #,##0
        values: B=65
[38] A="Discount rate" | C="See above."
    B  =B28   <- as written in B38  fmt 0%
        values: B=0.04
[39] A="Benefit on one year's income (discounted back because of delay between intervention and working for income)" | C="Calculation"
    B  =(B36)/(1+B38)^B37   <- as written in B39  fmt #,##0.00
        values: B=0.01226713
[40] A="Present value of income per affected child in terms of ln(consumption)" | C="Calculation"
    B  =pv(B38,B35,-B39,,1)   <- as written in B40  fmt #,##0.00
        values: B=0.1733828721
[41] A="Household size" | C="See above"
    B  =B31   <- as written in B41  fmt #,##0.0
        values: B=3.855151657
[42] A="Units of value per unwanted birth" | C="Calculation"
    B  =B40*B41*B20   <- as written in B42  fmt #,##0.00
        values: B=0.9643222757
[44] A="Effect from years 0-85 of averted unwanted birth"
[45] A="Total units of value per unwanted birth" | C="Calculation"
    B  =B22+B32+B42   <- as written in B45  fmt #,##0.00
        values: B=5.006961414
[46] A="Units of value from more resources for existing children due to fewer unwanted births" | C="Calculation"
    B  =B45*B12   <- as written in B46  fmt 0.00
        values: B=0.2460673717
```
