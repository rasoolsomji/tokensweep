# Tractability & Counterfactuals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
[3] A="Probabilty of success"
[4] A="Chance of reaching at-scale delivery" | B="Default of 100% for direct delivery orgs" | C="Subjective estimation" | D="Based on existing implementations: Kaya Guides, WHO pilots, Friendship Bench success" | E="%"
    F  entered values: F=1  fmt 0%
[6] A="Time to scale, etc."
[7] A="Number of years to reach at-scale delivery/policy implementation" | B="If intervention unsuccessful, organization would run for 4 years before pivoting or shutting down. Allows time for troubleshooting, adaptation, and fair evaluation. Typical CE seed grant supports 3-5 years of operations." | C="Subjective estimation" | D="CE standard assumption, typical nonprofit runway for pilot phase" | E="Year"
    F  entered values: F=5  fmt #,##0.00
[8] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" | B="Zero probability change happens anyway without intervention. Unlike policy changes that might occur regardless, direct service provision represents pure additionality. India's 85% treatment gap has persisted despite policy frameworks (NMHP since 1982), indicating government scaling is slow. No major competing organizations providing identical digital guided self-help at scale in target regions. Lo…" | C="Subjective estimation" | D="85-92% treatment gaps persist; minimal competing interventions (Van Ginneken 2021)" | E="%"
    F  entered values: F=0  fmt 0%
[9] B="=1-(1-probability change happens anyway, per year)^number of years to reach at-scale delivery" | C="Calculation" | E="%"
    A  ="Total probability change happens within "&F7&" years"   <- as written in A9  (pattern 1 of 2 in this row)
        values: A=Total probability change happens within …
    F  =1-(1-F8)^F7   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0
```
