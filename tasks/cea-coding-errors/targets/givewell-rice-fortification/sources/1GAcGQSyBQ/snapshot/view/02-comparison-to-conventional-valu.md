# Comparison to conventional valu

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights and discount rate" | F="unit" | G="type" | H="GiveWell" | I="Conventional" [note] | K="GW discussion" | L="Notes"
[2] A="Moral weights"
[4] C="Consumption Increases"
[5] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | K="Approaches to Moral Weights: How GiveWell Compares to Other Actors" | L="We don't think there is a conventional method for comparing health improvements and consumption improvements in cost-effectiveness analyses. Some sources very roughly suggest that averting a DALY is about as valuable as providing a cash transfer of 2.5x annual GDP per capita. We extrapolate from that and assume that a DALY may be valued at 2.5x annual per capita consumption in a given population. …"
    H  ='GiveWells moral weights and dis'!H5   <- as written in H5  (pattern 1 of 2 in this row)  fmt 0
        values: H=1
    I  =1/2.5   <- as written in I5  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=0.4
[7] C="Averting deaths"
[8] E="Value assigned to averting the death of an individual under 5 from malaria" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCH…"
    H  ='GiveWells moral weights and dis'!H8   <- as written in H8  fmt 0
        values: H=116.2526158
    I  entered values: I=36.53  fmt 0
[9] E="Value assigned to averting the death of an individual 5 or older from malaria" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 30, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBC…"
    H  ='GiveWells moral weights and dis'!H9   <- as written in H9  fmt 0
        values: H=73.19140463
    I  entered values: I=29.77  fmt 0
[10] E="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCH…"
    H  ='GiveWells moral weights and dis'!H10   <- as written in H10  fmt 0
        values: H=118.7325895
    I  entered values: I=36.53  fmt 0
[11] E="Value assigned to averting the death of an individual under 5 from vaccine-preventable diseases" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCH…"
    H  ='GiveWells moral weights and dis'!H11   <- as written in H11  fmt 0
        values: H=116.2526158
    I  entered values: I=36.53  fmt 0
[12] E="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCH…"
    H  ='GiveWells moral weights and dis'!H12   <- as written in H12  fmt 0
        values: H=133.7
    I  entered values: I=36.9  fmt 0
[13] E="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 30, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBC…"
    H  ='GiveWells moral weights and dis'!H13   <- as written in H13  fmt 0
        values: H=103.5857143
    I  entered values: I=29.77  fmt 0
[14] E="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases" | F="UoV" | G="input" | K="Lopez et al. 2006" | L="This number is the average of male and female life expectancy at age 60, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). See Lopez et al. 2006, Table 5.1, Pg. 402. To experiment with different discounts and different age-weights, see the "YLL per death" sheet at: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBC…"
    H  ='GiveWells moral weights and dis'!H14   <- as written in H14  fmt 0
        values: H=42.44
    I  entered values: I=11.85  fmt 0
[16] A="Derived value assignments"
[18] E="Value assigned to increasing consumption by 10% for one person for one year" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H18   <- as written in H18  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.1375035237
    I  =I5*(ln(1.1)/ln(2))   <- as written in I18  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=0.0550014095
[19] E="Value assigned to increasing consumption by 25% for one person for one year" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H19   <- as written in H19  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.3219280949
    I  =I5*(ln(1.25)/ln(2))   <- as written in I19  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=0.128771238
[20] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H20   <- as written in H20  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=1.442695041
    I  =I5/ln(2)   <- as written in I20  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=0.5770780164
[21] E="Value assigned to increasing consumption by 10% for 100 people for one year" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H21   <- as written in H21  (pattern 1 of 2 in this row)  fmt 0.0
        values: H=13.75035237
    I  =100*I5*(ln(1.1)/ln(2))   <- as written in I21  (pattern 2 of 2 in this row)  fmt 0.0
        values: I=5.50014095
[22] E="Value assigned to increasing consumption by 25% for 100 people for one year" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H22   <- as written in H22  (pattern 1 of 2 in this row)  fmt 0.0
        values: H=32.19280949
    I  =100*I5*(ln(1.25)/ln(2))   <- as written in I22  (pattern 2 of 2 in this row)  fmt 0.0
        values: I=12.8771238
[24] A="Implications"
[26] E="Value of an age 5+ life saved relative to an under-5 life saved" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H26   <- as written in H26  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.629589314
    I  =iferror(I9/I8, " ")   <- as written in I26  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.8149466192
[27] E="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)" | F="UoV" | G="calc"
    H  ='GiveWells moral weights and dis'!H27   <- as written in H27  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.008601956981
    I  =iferror(I5/I8, " ")   <- as written in I27  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.01094990419
[28]
    H:I  =iferror(H8/#REF!, " ")   <- as written in H28  fmt 0%
        values: H=, I=
[29] A="Discount rate"
[31] C="Discount rate components"
[32] E="Improving circumstances over time" | F="%" | G="input"
    H  ='GiveWells moral weights and dis'!H32   <- as written in H32  fmt 0.0%
        values: H=0.017
[33] E="Compounding non-monetary benefits" | F="%" | G="input"
    H  ='GiveWells moral weights and dis'!H33   <- as written in H33  fmt 0.0%
        values: H=0.009
[34] E="Temporal uncertainty" | F="%" | G="input"
    H  ='GiveWells moral weights and dis'!H34   <- as written in H34  fmt 0.0%
        values: H=0.014
[35] E="Pure time preference (donors)" | F="%" | G="input"
    H  ='GiveWells moral weights and dis'!H35   <- as written in H35  fmt 0.0%
        values: H=0
[36] E="Pure time preference (program participants)" | F="%" | G="input"
    H  ='GiveWells moral weights and dis'!H36   <- as written in H36  fmt 0.0%
        values: H=0
[37] D="Overall discount rate" | F="%" | G="calc" | K="Haacker et al. 2019" | L="Our discount rate of 4% is broadly consistent with recommendations we have seen in the academic literature. For example, see Haacker et al. 2019."
    H  ='GiveWells moral weights and dis'!H37   <- as written in H37  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.04
    I  =H37   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.04
```
