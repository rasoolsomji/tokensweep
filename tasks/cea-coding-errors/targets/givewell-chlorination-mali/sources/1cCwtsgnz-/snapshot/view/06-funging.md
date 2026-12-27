# Funging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Total"
[2] A="Funding for current footprint, at risk of funging" | E="Calc. We estimate this by (i) calculating expected revenue in the next 5 years based on cash at hand and past revenue and (ii) calculating expected revenue in the next 5 years based on cash at hand and DSW's reported expected revenue (iii) subtracting (ii) from (i)."
    B  ='DSW Revenue'!B8+'DSW Revenue'!B18/3*4-'DSW Revenue'!B9   <- as written in B2  fmt "$"#,##0.00
        values: B=10309335.27
[3] B="Kenya" | C="Uganda" | D="Malawi"
[4] A="Spending on current fooprint, by country, %" | E="Calc"
    B  =('Grant size'!E28+'Grant size'!E31)/'Grant size'!C39   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.3228343875
    C  =('Grant size'!D28+'Grant size'!D31)/'Grant size'!C39   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.3700687285
    D  =sum('Grant size'!C28,'Grant size'!C31)/'Grant size'!C39   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.307096884
[5] A="Funding for current footprint at risk of funging, by country, $" | E="Calc"
    B:D  =B4*$B$2   <- as written in B5  fmt "$"#,##0.00
        values: B=3328207.936, C=3815162.594, D=3165964.736
[6] A="Funding for current footprint at risk of funging, by country, as a % of full grant for each country" | E="Calc"
    B  =B5/'Grant size'!E36   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4144566915
    C  =C5/'Grant size'!D36   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1346965268
    D  =D5/'Grant size'!C36   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.114735506
[7] A="Likelihood that DSW would be able to maintain past revenue over the next 5 years" | E="Subjective guess"
    B  entered values: B=0.5  fmt 0%
[8] A="Likelihood of funging full grant, due to funging of current footprint funding, by country" | E="Calc"
    B:D  =B6*$B$7   <- as written in B8  fmt 0%
        values: B=0.2072283457, C=0.06734826338, D=0.057367753
[10] A="Likelihood that other funders would cover 100% of expansion" | E="Subjective guess"
    B  entered values: B=0.075  fmt 0.0%
[11] A="Funding for expansion that would be funged, by country" | E="Calc. For simpicity we calculate this using budget, rather than grant size. This does not affect the result, since we are ultimately interested in a % and both numerator and denominator are calculated using the budget."
    B  =0   <- as written in B11  (pattern 1 of 3 in this row)
        values: B=0
    C  =B10*sum('Grant size'!D26,'Grant size'!D29,'Grant size'!D32)   <- as written in C11  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1433919.057
    D  =B10*sum('Grant size'!C26,'Grant size'!C29,'Grant size'!C32)   <- as written in D11  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=1496607.052
[12] A="Likelihood of funging full grant, due to funging of expansion funding, by country" | E="Calc. For simpicity we calculate this using budget, rather than grant size. This does not affect the result, since we are ultimately interested in a % and both numerator and denominator are calculated using the budget."
    B  entered values: B=0  fmt 0%
    C  =C11/'Grant size'!D36   <- as written in C12  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.05062534346
    D  =D11/'Grant size'!C36   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05423748578
[17] A="Total risk of funging, by country" | E="Calc"
    B:D  =sum(B8,B12)   <- as written in B17  fmt 0%
        values: B=0.2072283457, C=0.1179736068, D=0.1116052388
```
