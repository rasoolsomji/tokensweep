# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="High incentive" | D="Low incentive"
[2] B="Govt. pays for ZM" | C="Govt. doesn't pay for ZM" | D="Govt. pays for ZM" | E="Govt. doesn't pay for ZM" | F="Notes"
[3] A="Incentive costs (per person enrolled)" | F="Assume incentives are ~100% of variable costs." [note]
    B:E  entered values: B=15, C=15, D=5, E=5  fmt "$"#,##0
[4] A="Costs to run mCCT program in Sindh province" | F="IRD initially told us mCCT program in Sindh adds $500k to $1m annually, but in call on June 2 said it was $2m to $3m annually. I am using the more recent $2m to $3m annual figure (middle of range)." [note]
    B:E  entered values: B=2500000, C=2500000, D=2500000, E=2500000  fmt "$"#,##0
[5] A="Costs to run ZM in Sindh" | F="Taking middle of $2m-$4m range provided by IRD. For "Govt. pays for ZM" scenario, assume this cost is $0." [note]
    B:E  entered values: B=0, C=3000000, D=0, E=3000000  fmt "$"#,##0
[6] A="Cell phone costs" | F="Mentioned in June 29 call that required $4m-$8m procurement for phones. Assume phones last two years so $2m-$4m per year. Take midpoint of $3m." [note]
    B:E  entered values: B=0, C=3000000, D=0, E=3000000  fmt "$"#,##0
[7] A="Number enrolled annually (birth cohort x coverage)" | F="IRD estimated birth cohort of 1.7m. It estimated 100% coverage among birth cohort in Sindh." [note]
    B,D  =1700000*1   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1700000, D=1700000
    C,E  =1700000*0.74   <- as written in C7  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1258000, E=1258000
[8] A="Total costs per person enrolled" | F="Calculation"
    B:E  =B3+((B4+B6+B5)/B7)   <- as written in B8  fmt "$"#,##0.00
        values: B=16.47058824, C=21.75675676, D=6.470588235, E=11.75675676
```
