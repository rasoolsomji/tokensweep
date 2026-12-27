# Additional calcs for iron absor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Nestel 2004"
[3] A="Total sample size" | C="Nestel 2004" | D=""A total of 3228 people from 1509 households partici-pated in the study." Pg 39."
    B  entered values: B=3228  fmt #,##0
[4] A="Preschool-aged children % of sample" | C="Nestel 2004" | D=""Preschoolers comprised 23% of the sample, primary schoolers 27%, and women 50%." Pg 39."
    B  entered values: B=0.23  fmt 0%
[5] A="Primary school-aged children % of sample" | C="Nestel 2004" | D=""Preschoolers comprised 23% of the sample, primary schoolers 27%, and women 50%." Pg 39."
    B  entered values: B=0.27  fmt 0%
[6] A="Adult women % of sample" | C="Nestel 2004" | D=""Preschoolers comprised 23% of the sample, primary schoolers 27%, and women 50%." Pg 39."
    B  entered values: B=0.5  fmt 0%
[8] A="Baseline mean flour intake (g) in..."
[9] A="Preschool-aged children" | C="Nestel 2004" | D="Pg 45, Table II. Overall estimate across treatment and control groups."
    B  entered values: B=118.6
[10] A="School-aged children" | C="Nestel 2004" | D="Pg 45, Table II. Overall estimate across treatment and control groups."
    B  entered values: B=150.5
[11] A="Adult women" | C="Nestel 2004" | D="Pg 45, Table II. Overall estimate across treatment and control groups."
    B  entered values: B=189.5
[13] A="Additional grams of iron per day consumed in fortfication groups in..."
[14] A="Preschool-aged children" | C="Calculation"
    B  =B9/100*'Adjustment for iron absorption'!$D$8   <- as written in B14  fmt 0.0
        values: B=7.8276
[15] A="School-aged children" | C="Calculation"
    B  =B10/100*'Adjustment for iron absorption'!$D$8   <- as written in B15  fmt 0.0
        values: B=9.933
[16] A="Adult women" | C="Calculation"
    B  =B11/100*'Adjustment for iron absorption'!$D$8   <- as written in B16  fmt 0.0
        values: B=12.507
[18] A="Overall additional grams of iron consumed per day" | C="Calculation"
    B  =AVERAGE.WEIGHTED(B14:B16,B4:B6)   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt 0.0
        values: B=10.735758
[20] A="Dad 2017"
[21] A="Milligrams of wheat flour provided per day" | C="Dad 2017" | D=""One kg of the composite wheat flour based on 143g small bags was given to each individual of the study group for 7 days. Similarly one kg of non-fortified wheat flour based on 143 g small bags was provided to each individual of control group as a placebo. The both groups were instructed to consume one bag per day through preparing bread without sharing to other family members and was provided on …"
    B  entered values: B=143
[22] A="Additional grams of iron consumed per day" | C="Calculation"
    B  =B21/100*'Adjustment for iron absorption'!D7   <- as written in B22  fmt 0.0
        values: B=2.86
```
