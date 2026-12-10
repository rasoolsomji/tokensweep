# GiveWells moral weights and dis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights and discount rate" | F="unit" | G="type" | H="GiveWell" [note] | J="GW discussion" | K="Notes"
[2] A="Moral weights"
[4] C="Consumption Increases" | J="GW's 2020 write-up on moral weights" | K="Our model accounts for changes in the natural log of consumption. The logarithmic model captures the idea that money has diminishing value as you get more and more of it. For example, our model considers a 50% increase in income as a little better than 50% as good as an 100% increase in income."
[5] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input"
    H  entered values: H=1  fmt 0
[7] C="Averting deaths"
[8] E="Value assigned to averting the death of an individual under 5 from malaria" | F="UoV" | G="input" | J="GW's analysis of moral weights for malaria"
    H  entered values: H=116.2526158  fmt 0
[9] E="Value assigned to averting the death of an individual 5 or older from malaria" | F="UoV" | G="input" | J="GW's analysis of moral weights for malaria"
    H  entered values: H=73.19140463  fmt 0
[10] E="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" | F="UoV" | G="input" | J="GW's analysis of moral weights for vitamin A supplementation"
    H  entered values: H=118.7325895  fmt 0
[11] E="Value assigned to averting the death of an individual under 5 from vaccine-preventable diseases" | F="UoV" | G="input" | K="We use the same value we calculated for malaria because we have not attempted to calculate the age distribution of mortalities among children under 5 for all vaccine-preventable diseases. We would guess that this age distribution of mortalities is similar to the age distribution of mortalities for deaths caused by malaria among children under 5."
    H  =H8   <- as written in H11  fmt 0
        values: H=116.2526158
[12] E="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases" | F="UoV" | G="input" | J="GW's analysis of moral weights for New Incentives"
    H  entered values: H=133.7  fmt 0
[13] E="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases" | F="UoV" | G="input" | J="GW's analysis of moral weights for New Incentives"
    H  entered values: H=103.5857143  fmt 0
[14] E="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases" | F="UoV" | G="input" | J="GW's analysis of moral weights for New Incentives"
    H  entered values: H=42.44  fmt 0
[16] A="Derived value assignments"
[18] E="Value assigned to increasing consumption by 10% for one person for one year" | F="UoV" | G="calc"
    H  =if(H5>0,H5*(ln(1.1)/ln(2)),"")   <- as written in H18  fmt 0.00
        values: H=0.1375035237
[19] E="Value assigned to increasing consumption by 25% for one person for one year" | F="UoV" | G="calc"
    H  =if(H5>0,H5*(ln(1.25)/ln(2)),"")   <- as written in H19  fmt 0.00
        values: H=0.3219280949
[20] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="calc"
    H  =if(H5>0,H5/ln(2),"")   <- as written in H20  fmt 0.00
        values: H=1.442695041
[21] E="Value assigned to increasing consumption by 10% for 100 people for one year" | F="UoV" | G="calc"
    H  =if(H5>0,100*H5*(ln(1.1)/ln(2)),"")   <- as written in H21  fmt 0.0
        values: H=13.75035237
[22] E="Value assigned to increasing consumption by 25% for 100 people for one year" | F="UoV" | G="calc"
    H  =if(H5>0,100*H5*(ln(1.25)/ln(2)),"")   <- as written in H22  fmt 0.0
        values: H=32.19280949
[24] A="Implications"
[26] E="Value of an over-5 life saved relative to an under-5 life saved" | F="UoV" | G="calc"
    H  =iferror(H9/H8, " ")   <- as written in H26  fmt 0%
        values: H=0.629589314
[27] E="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)" | F="UoV" | G="calc"
    H  =iferror(H5/H8, " ")   <- as written in H27  fmt 0%
        values: H=0.008601956981
[28]
    H  =iferror(H8/#REF!, " ")   <- as written in H28  fmt 0%
        values: H=
[29] A="Discount rate"
[31] C="Discount rate components" | J="GW's write-up on discount rates"
[32] E="Improving circumstances over time" | F="%" | G="input"
    H  entered values: H=0.017  fmt 0.0%
[33] E="Compounding non-monetary benefits" | F="%" | G="input"
    H  entered values: H=0.009  fmt 0.0%
[34] E="Temporal uncertainty" | F="%" | G="input"
    H  entered values: H=0.014  fmt 0.0%
[35] E="Pure time preference (donors)" | F="%" | G="input"
    H  entered values: H=0  fmt 0.0%
[36] E="Pure time preference (program participants)" | F="%" | G="input"
    H  entered values: H=0  fmt 0.0%
[37] E="Overall discount rate" | F="%" | G="calc"
    H  =sum(H32:H36)   <- as written in H37  fmt 0.0%
        values: H=0.04
```
