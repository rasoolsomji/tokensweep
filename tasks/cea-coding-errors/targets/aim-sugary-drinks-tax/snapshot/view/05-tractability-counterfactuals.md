# Tractability & Counterfactuals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Probabilty of success" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
    G:P  =Results!G2   <- as written in G2
        values: G=Senegal, H=Cuba, I=Germany, J=Trinidad and Tobago, K=Japan, L=Kuwait, M=Jordan, N=Uruguay, O=Algeria, P=Costa Rica
[3] A="Chance of reaching at-scale delivery" | C="Data input" | D="Section 4.3, CEARCH's report on diabetes" | E="%"
    F  entered values: F=0.1  fmt 0%
[4] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="Subjective estimation" | D="The only reliable datapoint we have on this are the expert interviews conducted by CEARCH -- non-profit experts were almost unanimous in claiming that funding is scarce, and 3/5 believed governments wouldn't institute taxes unless pushed to. As well, the general neglectedness of the problem, as only 44 countries have SSB taxes in the way we define them, a lot of them suboptimally designed/enforced…" | E="%"
    F  entered values: F=0.01  fmt 0%
[6] A="Time to scale, etc."
[7] A="Number of years to reach at-scale delivery/policy implementation" | C="Data input" | D="Section 4.7, CEARCH's report on diabetes" | E="Year"
    F  =AVERAGE(2.5,3)   <- as written in F7  fmt #,##0.00
        values: F=2.75
[8] B="=1-(1-probability change happens anyway, per year)^number of years to reach at-scale delivery" | C="Calculation" | E="%"
    A  ="Total probability change happens within "&F7&" years"   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=Total probability change happens within …
    F  =1-(1-F4)^F7   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.02725997694
```
