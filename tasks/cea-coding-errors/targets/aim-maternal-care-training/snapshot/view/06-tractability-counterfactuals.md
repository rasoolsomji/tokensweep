# Tractability & Counterfactuals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Estimate" | B="Description" | C="Source" | D="Unit" | E="Average / Overall"
    F:O  =Reach!F2   <- as written in F2
        values: F=Ghana, G=Nigeria, H=Pakistan, I=Ethiopia, J=India, K=Chad, L=Guinea-Bissau, M=Sierra Leone, N=Angola, O=Côte d'Ivoire
[3] A="Tractability/probabilty of success"
[4] A="Chance of reaching at-scale delivery / chance of policy success" | B="Default for direct-delivery charities = 100% (so that we model cost-effectiveness assuming success)" | D="%"
    E  entered values: E=1  fmt 0%
[6] A="Counterfactuals"
[7] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | B="Given imporvements in general health service" | D="%"
    E  entered values: E=0.03  fmt 0%
[8] A="Decrease in burden per year" | B="Given improvements in MNH" | D="%" | E="How is this calculated?"
    F:O  entered values: F=0.01883437946, G=0.01199907727, H=0.0119946308, I=0.0207368944, J=0.02885658914, K=0.01461185518, L=0.02013248372, M=0.0187613298, N=0.02519547224, O=0.01853076724  fmt 0.00%
[9] A="Number of years to reach at-scale delivery/policy implementation" | B="Default = 5, 8 for select large countries" | D="Year"
    F:O  entered values: F=5, G=8, H=8, I=5, J=8, K=5, L=5, M=5, N=5, O=5  fmt #,##0.0
[10] B="=1-(1-probability change happens anyway, per year)^number of years to reach at-scale delivery" | D="%"
    A  ="Total probability change happens within "&F9&" years"   <- as written in A10  (pattern 1 of 2 in this row)
        values: A=Total probability change happens within …
    F:O  =1-(1-SUM($E$7,F8))^F9   <- as written in F10  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.2214603732, G=0.2905408095, H=0.2905144659, I=0.2292154359, J=0.3844739353, K=0.2040253446, L=0.2267584561, M=0.2211613675, N=0.2471476171, O=0.2202170298
    C,E  EMPTY (no value, no formula)
```
