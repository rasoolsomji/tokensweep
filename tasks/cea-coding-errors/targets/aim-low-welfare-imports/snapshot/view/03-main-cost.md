# Main - Cost

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CALCULATING BUDGET PER CAMPAIGN" | F="AN ILLUSTRATIVE COMPARISON"
[3] A="Exchange rates" | F="As a comparison, I'll use corporate campaigns"
[4] A="USD -> GBP" | C="Source: Google"
    B  entered values: B=0.74
[5] A="GBP -> USD" | F="Saulius's CEA"
    B  =1/B4   <- as written in B5  fmt 0.00
        values: B=1.351351351
[6] F="Source: EA Forum"
[7] A="THL UK" | F="Source: Guesstimate"
[8] A="Source: ACE"
[9] A="In 2020:" | F="Animal-years improved per GBP"
[10] A="Annual budget (USD)" | C="Animal welfare"
    B  entered values: B=2388506  fmt #,##0.00
[11] A="Campaigns that year" | C="Animal welfare" | G="Mean" | H="Lower" | I="Upper"
    B  entered values: B=3  fmt #,##0
[12] A="Annual budget (GBP)" | F="Per USD"
    B  =B10*B4   <- as written in B12  fmt #,##0.00
        values: B=1767494.44
    G:I  entered values: G=41, H=9.7, I=120
    C:E  EMPTY (no value, no formula)
[13] A="Annual budget per campaign (GBP)" | F="Per GBP"
    B  =B12/B11   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=589164.8133
    G:I  =G12/$B$4   <- as written in G13  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=55.40540541, H=13.10810811, I=162.1621622
    C:E  EMPTY (no value, no formula)
[15] A="HSI UK" | F="Mean years of impact"
[16] A="Source: HSI"
    F  entered values: F=15
[17] A="In 2020:"
[18] A="Costs - animal advocacy (GBP)" | F="Animal-years improved per year per GBP"
    B  entered values: B=1125095  fmt #,##0.00
[19] A="Costs - UK support (GBP)" | G="Mean" | H="Lower" | I="Upper"
    B  entered values: B=330273  fmt #,##0.00
[20] A="Costs - Governance (GBP)" | F="Per GBP"
    B  entered values: B=18468  fmt #,##0.00
    G:I  =G13/$F$16   <- as written in G20  fmt #,##0.00
        values: G=3.693693694, H=0.8738738739, I=10.81081081
    C:E  EMPTY (no value, no formula)
[21] A="Annual budget (GBP)"
    B  =sum(B18:B20)   <- as written in B21  fmt #,##0.00
        values: B=1473836
[22] A="Campaigns that year" | C="Included smaller sub-campaigns"
    B  entered values: B=6
[23] A="Annual budget per campaign (GBP)"
    B  =B21/B22   <- as written in B23  fmt #,##0.00
        values: B=245639.3333
[25] A="AVERAGE"
[26] A="Annual mean budget per campaign (GBP)"
    B  =average(B13,B23)   <- as written in B26  fmt #,##0.00
        values: B=417402.0733
[27] A="Years per campaign" | C="I have no idea"
    B  entered values: B=1.5
[28] A="Total mean budget per campaign (GBP)"
    B  =B26*B27   <- as written in B28  fmt #,##0.00
        values: B=626103.11
[30] A="REALITY CHECK"
[31] A="Note: Imagines 100% of costs are salary, but it's just a reality check"
[32] A="Animal advocate salary (USD)" | C="Source: AAC"
    B  entered values: B=50600  fmt #,##0.00
[33] A="Animal advocate salary (GBP)"
    B  =B32*B4   <- as written in B33  fmt #,##0.00
        values: B=37444
[34] A="Mean staff per campaign"
    B  =B26/B33   <- as written in B34  fmt #,##0.00
        values: B=11.14736869
```
